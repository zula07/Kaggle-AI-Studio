# Appended to common.py within a clean Python environment on Kaggle.
import os, sys, subprocess, hashlib, re, threading, shutil
from pathlib import Path
from urllib.request import urlopen

def announce(msg):
    print("STUDIO> " + msg, flush=True)

seen = {}
lock = threading.Lock()
stop = threading.Event()
last = time.monotonic()

class Gate(Handler):
    def do_POST(self):
        global last
        try:
            if self.path != "/submit":
                raise ValueError()
            raw = box.decrypt(self.read_body(), ttl=120)
            uid, path, body = raw.split(b"\n", 2)
            if len(uid) != 32 or path not in (b"/v1/messages", b"/v1/messages/count_tokens", b"/stop", b"/ping"):
                raise ValueError()
            with lock:
                now = time.monotonic()
                for k in list(seen):
                    if seen[k] < now - 240:
                        del seen[k]
                if uid in seen:
                    raise ValueError()
                seen[uid] = last = now
        except (ValueError, InvalidToken):
            return self.send_error(403)
        self.start(200, "application/octet-stream")
        def frame(data):
            self.wfile.write(box.encrypt(uid + data) + b"\n")
            self.wfile.flush()
        if path in (b"/stop", b"/ping"):
            if path == b"/stop":
                stop.set()
            frame(b"200 application/json")
            frame(b"{}")
            frame(b"")
            return
        with requests.post("http://127.0.0.1:8000" + path.decode(), data=body,
                headers={"Content-Type":"application/json","anthropic-version":"2023-06-01"},
                stream=True, timeout=900) as resp:
            mime = "text/event-stream" if "text/event-stream" in resp.headers.get("content-type","") else "application/json"
            frame(f"{resp.status_code} {mime}".encode())
            for chunk in resp.iter_content(4096):
                if chunk:
                    frame(chunk)
            frame(b"")

def tunnel_binary():
    release = requests.get("https://api.github.com/repos/cloudflare/cloudflared/releases/latest", timeout=30)
    release.raise_for_status()
    asset = next(a for a in release.json()["assets"] if a["name"] == "cloudflared-linux-amd64")
    data = urlopen(asset["browser_download_url"], timeout=90).read()
    if "sha256:" + hashlib.sha256(data).hexdigest() != asset.get("digest"):
        raise RuntimeError("Cloudflared SHA256 kontrolu gecmedi")
    p = Path(sys.executable).parent / "cloudflared"
    p.write_bytes(data)
    p.chmod(0o700)
    return str(p)

def run():
    global box, last
    private = X25519PrivateKey.generate()
    box = cipher(private, CLIENT)
    announce("Donanım ve model denetleniyor")
    if TPU:
        check = "import jax; assert len(jax.devices('tpu')) == 8"
        parallel = 8
    else:
        check = "import torch; assert torch.cuda.is_available()"
        parallel = int(subprocess.check_output([sys.executable, "-c", "import torch;print(torch.cuda.device_count())"]))
    subprocess.run([sys.executable, "-c", check],check=True)
    announce("Model yükleniyor. Boş disk (GiB) " + str(shutil.disk_usage('/tmp').free >> 30))
    args = [str(Path(sys.executable).parent / "vllm"),"serve",REPO,
            "--served-model-name",MODEL,"--host","127.0.0.1","--port","8000",
            "--tensor-parallel-size",str(parallel),"--max-model-len",str(CONTEXT),
            "--dtype","bfloat16" if TPU else "half","--max-num-seqs","1" if CONTEXT>32768 else "2"]
    if YARN:
        scaling=dict(rope_type="yarn",factor=CONTEXT/32768,original_max_position_embeddings=32768)
        args += ["--hf-overrides",json.dumps({"rope_scaling":scaling})]
    if PARSER:
        args += ["--enable-auto-tool-choice","--tool-call-parser",PARSER]
    if PARSER == "qwen4":
        args += ["--reasoning-parser","qwen4"]
    engine = subprocess.Popen(args)
    tunnel = None
    try:
        while engine.poll() is None:
            try:
                if requests.get("http://127.0.0.1:8000/health",timeout=5).ok:
                    break
            except requests.RequestException:
                pass
            time.sleep(5)
        if engine.poll() is not None:
            raise RuntimeError("vLLM baslatilamadi")
        test = requests.post("http://127.0.0.1:8000/v1/messages",json=dict(model=MODEL,max_tokens=8,
            messages=[dict(role="user",content="Say OK")]),headers={"anthropic-version":"2023-06-01"},timeout=600)
        test.raise_for_status()
        assert test.json().get('content'), 'Empty model response'
        gate = ThreadingHTTPServer(("127.0.0.1",0), Gate)
        threading.Thread(target=gate.serve_forever,daemon=True).start()
        tunnel = subprocess.Popen([tunnel_binary(),"tunnel","--protocol","http2","--url",
            f"http://127.0.0.1:{gate.server_port}"],stderr=subprocess.PIPE,stdout=subprocess.DEVNULL,text=True)
        def monitor():
            for line in tunnel.stderr:
                match = re.search(r"https://[a-z0-9-]+\.trycloudflare\.com",line)
                if match:
                    announce("READY " + private.public_key().public_bytes_raw().hex() + " " + match[0])
        threading.Thread(target=monitor,daemon=True).start()
        last = time.monotonic()
        while engine.poll() is None and tunnel.poll() is None and time.monotonic()-last < 900 and not stop.wait(3):
            pass
    finally:
        if tunnel:
            tunnel.terminate()
        engine.terminate()

run()
