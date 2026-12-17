import builtins
import json, sys, os, re, threading, tempfile, time, queue, subprocess, shutil, secrets
from pathlib import Path
from bridge import Local, ThreadingHTTPServer, send, cipher, X25519PrivateKey
from job import validate, submit, CATALOG
from vault import protect
import requests

home = Path(os.environ["LOCALAPPDATA"])/"KaggleAIStudio"
vault = home/"token.bin"
lock = threading.Lock()
stop = threading.Event()
secret = ""
session = None
current = None
history = []
chat_lock = threading.Lock()

def emit(kind,text):
    with lock:
        print(json.dumps([kind,str(text)]),flush=True)

def error(e):
    msg = str(e) or type(e).__name__
    if secret:
        msg = msg.replace(secret,"***")
    return re.sub(r"KGAT_\S+|https://[\w-]+\.trycloudflare\.com","***",msg)[:500]

def background(fn,*args):
    thread = threading.Thread(target=fn,args=args,daemon=True)
    thread.start()
    return thread

def authenticate(c):
    global secret
    secret = c.get("token","").strip()
    if not secret and vault.exists():
        secret = protect(vault.read_bytes(),False).decode()
    if not re.fullmatch(r"KGAT_[A-Za-z0-9._=-]+",secret):
        raise ValueError("Kaggle Settings → API bölümünden KGAT_ ile başlayan bir token girin.")
    for k in list(os.environ):
        if k.startswith("KAGGLE_"):
            del os.environ[k]
    os.environ["KAGGLE_CONFIG_DIR"]=str(home/"config")
    os.environ["KAGGLE_API_TOKEN"]=secret
    try:
        # Frozen Python runs without site.exit, which the Kaggle CLI calls.
        if not hasattr(builtins,"exit"):
            builtins.exit = sys.exit
        from kaggle.api.kaggle_api_extended import KaggleApi
        api = KaggleApi()
        try:
            api.authenticate()
        except SystemExit:
            raise ValueError("Kaggle tokeni reddedildi. Yeni bir API tokeni oluşturun.") from None
        user = api.config_values.get(api.CONFIG_NAME_USER)
        if not user or api.config_values.get(api.CONFIG_NAME_TOKEN)!=secret:
            raise ValueError("Kaggle tokeni doğrulanamadı.")
    finally:
        os.environ.pop("KAGGLE_API_TOKEN",None)
    if c.get("save"):
        vault.write_bytes(protect(secret.encode()))
        emit("saved","yes")
    emit("account",user)
    try:
        stats = api.quota_view()
        for name,q in [("gpu",stats.gpu_quota),("tpu",stats.tpu_quota)]:
            if q and q.total_time_allowed is not None:
                total = q.total_time_allowed.total_seconds()/3600
                used = q.time_used.total_seconds()/3600 if q.time_used else 0
                emit(name,f"{used:.1f} / {total:g} sa")
    except Exception:
        emit("log","Kota bilgisi alınamadı. Kaggle üzerinden kontrol edin.")
    return api,user

def search_models(query):
    try:
        if not 2<=len(query)<=96:
            raise ValueError("En az iki karakter yazın.")
        r=requests.get("https://huggingface.co/api/models",params=dict(search=query,
            filter="text-generation",sort="downloads",direction=-1,limit=50),timeout=15)
        r.raise_for_status()
        ids=[m["id"] for m in r.json() if not m.get("gated") and not m.get("private")
             and m.get("library_name") in ("transformers",None) and
             not any(t in m["id"].lower() for t in ("gguf","gptq","awq","-mlx","-fp8","reranker","-base","-4bit","-8bit","embedding","-w4a"))]
        emit("results",json.dumps(ids))
    except Exception as ex:
        emit("results","[]")
        emit("log",error(ex))

def fetch_output(api,ref,kind):
    ext="mp4" if kind=="video" else "png"
    name="studio."+ext
    folder=home/"Outputs"/ref.split("/")[-1]
    folder.mkdir(parents=True,exist_ok=True)
    emit("state","Çıktı indiriliyor")
    for attempt in range(4):
        try:
            api.kernels_output(ref,str(folder),file_pattern="^"+re.escape(name)+"$",force=True)
            path=folder/name
            with path.open("rb") as f:
                head=f.read(12)
            if (ext=="mp4" and head[4:8]==b"ftyp") or (ext=="png" and head.startswith(b"\x89PNG")):
                emit("output",str(path))
                return
        except Exception:
            if attempt==3:
                break
        if stop.wait(5):
            return
    raise RuntimeError("Çıktı indirilemedi. Kaggle Output bölümünü açın.")

def wait_ready(api,ref,kind="text"):
    events = queue.Queue()
    token = stop
    def watch():
        while not token.is_set():
            try:
                for event in api.kernels_logs_stream(ref):
                    if token.is_set():
                        return
                    events.put(event.get("data") or "")
            except Exception:
                pass
            token.wait(12)
    background(watch)
    last,seen = "",set()
    start = time.monotonic()
    poll = start
    failures = 0
    while not stop.is_set() and time.monotonic()-start < 7200:
        if time.monotonic()>=poll:
            poll = time.monotonic()+25
            try:
                result = api.kernels_status(ref)
                failures = 0
            except Exception as ex:
                failures+=1
                if failures>=5:
                    raise
                emit("log","Durum sorgusu yeniden denenecek. "+error(ex))
                continue
            status=str(result.status).split(".")[-1]
            if status!=last:
                emit("state",{"QUEUED":"Sırada","RUNNING":"Çalışıyor"}.get(status,status))
                last=status
            if status=="COMPLETE" and kind!="text":
                return fetch_output(api,ref,kind)
            if any(s in status for s in ("ERROR","FAIL","COMPLETE","CANCEL","STOP")):
                raise RuntimeError(result.failure_message or "Kaggle çalışması bitti. Günlükleri kontrol edin.")
        try:
            line=events.get(timeout=1)
        except queue.Empty:
            continue
        m=re.search(r"STUDIO> READY ([a-f0-9]{64}) (https://[a-z0-9-]+\.trycloudflare\.com)",line)
        if m and kind=="text":
            return m[1],m[2]
        if ("STUDIO>" in line or "Error:" in line) and line not in seen and "READY" not in line:
            emit("log",error(line.strip().replace("STUDIO> ","")))
            seen.add(line)
    if not stop.is_set():
        raise TimeoutError("Zaman aşımı. Kaggle oturumunu kontrol edin.")

def claude():
    try:
        s=session
        if not s:
            raise ValueError("Model hazır değil.")
        exe = shutil.which("claude.exe") or str(Path.home()/".local/bin/claude.exe")
        env={k:v for k,v in os.environ.items() if not k.startswith(("ANTHROPIC_","KAGGLE_","CLAUDE_CODE_USE_","_PYI_"))}
        env.update(ANTHROPIC_BASE_URL=s.url,ANTHROPIC_AUTH_TOKEN=s.token,ANTHROPIC_MODEL=s.model,
                   CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1",CLAUDE_CODE_MAX_OUTPUT_TOKENS="2048",API_TIMEOUT_MS="900000")
        for name in ("OPUS","SONNET","HAIKU"):
            env[f"ANTHROPIC_DEFAULT_{name}_MODEL"]=s.model
        work=home/"Workspace"
        work.mkdir(exist_ok=True)
        subprocess.Popen([exe,"--setting-sources","","--model",s.model],env=env,cwd=work,
                         creationflags=subprocess.CREATE_NEW_CONSOLE,close_fds=True)
        emit("log","Claude Code açıldı. "+str(work))
    except Exception as ex:
        emit("log","Claude Code başlatılamadı. "+error(ex))

def chat(s,text,limit,system):
    if not chat_lock.acquire(False):
        return
    try:
        messages=history[-12:]+[{"role":"user","content":text}]
        body=dict(model=s.model,max_tokens=max(32,min(int(limit),4096)),messages=messages)
        if system.strip():
            body["system"]=system[:12000]
        response=requests.post(s.url+"/v1/messages",headers={"x-api-key":s.token},
            json=body,timeout=920)
        if not response.ok:
            raise ValueError("Model hatası "+str(response.status_code)+" "+response.text[:240])
        reply="".join(i.get("text","") for i in response.json()["content"] if i["type"]=="text")
        if not reply:
            raise ValueError("Boş yanıt. Bağlam veya çıktı sınırını kontrol edin.")
        if s is session:
            history.extend([messages[-1],dict(role="assistant",content=reply)])
            emit("reply",reply)
    except Exception as ex:
        if s is session:
            emit("chatError",error(ex))
    finally:
        chat_lock.release()

def run(c):
    global session,secret
    try:
        emit("state","Doğrulanıyor")
        if c["action"]=="start":
            validate(c)
        api,user=authenticate(c)
        if c["action"]=="check" or stop.is_set():
            return
        key=X25519PrivateKey.generate()
        emit("state","Yükleniyor")
        with tempfile.TemporaryDirectory() as temp:
            ref=submit(api,user,c,key.public_key().public_bytes_raw().hex(),Path(temp),secrets.token_hex(6))
        emit("ref","https://www.kaggle.com/code/"+ref)
        ready=wait_ready(api,ref,CATALOG.get(c["repo"],{}).get("kind","text"))
        if not ready or stop.is_set():
            return
        peer,url=ready
        box=cipher(key,peer)
        emit("state","Bağlanıyor")
        for _ in range(15):
            try:
                if list(send(url,box,"/ping",timeout=8))==[b"200 application/json",b"{}"]:
                    break
            except Exception:
                pass
            if stop.wait(3):
                return
        else:
            raise RuntimeError("Tünel doğrulanamadı.")
        with ThreadingHTTPServer(("127.0.0.1",0),Local) as s:
            s.box,s.remote,s.token=box,url,secrets.token_hex(32)
            s.model=c["repo"].split("/")[1].lower()
            s.url=f"http://127.0.0.1:{s.server_port}"
            background(s.serve_forever)
            try:
                test=requests.post(s.url+"/v1/messages",headers={"x-api-key":s.token},json=dict(model=s.model,
                    max_tokens=24,messages=[dict(role="user",content="Say OK")]),timeout=180)
                test.raise_for_status()
                if not test.json().get("content"):
                    raise RuntimeError("Model testi başarısız.")
                if stop.is_set():
                    return
                history.clear()
                session=s
                emit("ready",s.model)
                if c.get("auto"):
                    claude()
                while not stop.wait(30):
                    if time.monotonic()-s.activity>840:
                        emit("log","14 dakika işlem yapılmadı.")
                        break
                    list(send(url,box,"/ping",timeout=15))
            finally:
                session=None
                s.shutdown()
                try:
                    list(send(url,box,"/stop",timeout=10))
                    emit("log","Kapatma isteği gönderildi. Kaggle durumunu kontrol edin.")
                except Exception:
                    emit("log","Kaggle sayfasından oturumu durdurun.")
    except (Exception,SystemExit) as ex:
        msg=error(ex)
        if "maximum batch" in msg.lower() and "session count" in msg.lower():
            msg+=" — Hesabın eşzamanlı oturum sınırına ulaştı. Kaggle üzerinde önceki işi kontrol et. Pencereyi kapatmak uzaktaki işi durdurmaz."
            emit("sessions","")
        emit("error",msg)
    finally:
        secret=""
        stop.set()
        emit("done","")

def main():
    global current, stop
    home.mkdir(exist_ok=True)
    language_file=home/"language.txt"
    try:
        preferred=language_file.read_text("ascii").strip()
    except (OSError, UnicodeError):
        preferred="tr"
    emit("language",preferred if preferred in ("tr","en") else "tr")
    emit("saved","yes" if vault.exists() else "no")
    emit("catalog",json.dumps(list(CATALOG.values())))
    prefs=home/"settings.json"
    try:
        emit("prefs",json.dumps(json.loads(prefs.read_text("utf-8"))))
    except (OSError,ValueError):
        pass
    emit("boot","")
    for line in sys.stdin:
        c=json.loads(line)
        action=c["action"]
        if action=="language":
            if c.get("value") in ("tr","en"):
                try:
                    language_file.write_text(c["value"],encoding="ascii")
                except OSError:
                    emit("log","Dil tercihi kaydedilemedi.")
        elif action=="search":
            background(search_models,c["query"].strip())
        elif action=="outputs":
            folder=home/"Outputs"
            folder.mkdir(exist_ok=True)
            os.startfile(str(folder))
        elif action=="stop":
            stop.set()
        elif action=="claude":
            claude()
        elif action=="chat" and session:
            background(chat,session,c["text"],c["limit"],c["system"])
        elif action=="clear":
            history.clear()
        elif action=="forget":
            vault.unlink(missing_ok=True)
            emit("saved","no")
        elif action in ("check","start") and not (current and current.is_alive()):
            if action=="start":
                try:
                    validate(c)
                    prefs.write_text(json.dumps({k:c[k] for k in ("acc","repo","parser","context","auto","limit")}),"utf-8")
                except (KeyError,ValueError,OSError):
                    pass
            stop=threading.Event()
            current=background(run,c)
    stop.set()
    if current:
        current.join(12)

if __name__=="__main__":
    main()
