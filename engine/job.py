"""Private Kaggle job generator. Only validated settings and a public key leave the PC."""
from pathlib import Path
import re
import json

BASE = Path(__file__).resolve().parent
ACC = {"NvidiaTeslaT4", "NvidiaL4", "TpuV5E8", "TpuV6E8"}

CATALOG = {m["repo"]:m for m in json.loads((BASE/"catalog.json").read_text("utf-8"))}
SIZES = {
    "WanPipeline": ("576x320","832x480","480x832"),
    "CogVideoXPipeline": ("720x480",),
    "LTXPipeline": ("512x320","768x512"),
}

def validate(c):
    if c["acc"] not in ACC or c["context"] not in (2048,4096,8192,16384,32768,65536,131072):
        raise ValueError("Donanım veya bağlam seçimi geçersiz.")
    if c["parser"] not in ("","hermes","qwen4","qwen3_coder"):
        raise ValueError("Araç ayrıştırıcı geçersiz.")
    if not re.fullmatch(r"[A-Za-z0-9][\w.-]{0,95}/[A-Za-z0-9][\w.-]{0,95}",c["repo"],re.ASCII) or ".." in c["repo"]:
        raise ValueError("Hugging Face model kimliği bekleniyor.")
    model=CATALOG.get(c["repo"],{})
    if model.get("kind","text")!="text":
        if not c["acc"].startswith("Nvidia"):
            raise ValueError("Video ve görsel üretimi için NVIDIA GPU seçin.")
        if not isinstance(c.get("prompt"),str) or not 1<=len(c["prompt"].strip())<=2000:
            raise ValueError("1–2000 karakterlik üretim komutu girin.")
        if c.get("size") not in SIZES.get(model["arch"],("512x512","768x768","1024x1024")):
            raise ValueError("Çözünürlük geçersiz.")
        if model["kind"]=="video" and c.get("frames") not in (17,33,49,81):
            raise ValueError("Kare sayısı geçersiz.")
        if model["arch"]=="CogVideoXPipeline" and c["frames"]>49:
            raise ValueError("CogVideoX için en fazla 49 kare seçin.")
        if any(type(c.get(k)) is not int or not a<=c[k]<=b for k,a,b in
               (("seed",0,2147483647),("steps",1,80))):
            raise ValueError("Adım veya tohum değeri geçersiz.")
        return
    cap=model.get("cap")
    if cap and c["context"]>cap and not model.get("yarn"):
        raise ValueError(f"Modelin yapılandırılmış bağlam sınırı {cap} token.")
    if "qwen4-35b" in c["repo"].lower() and c["acc"].startswith("Nvidia"):
        raise ValueError("Bu GPU seçimi Qwen4 35B tam ağırlıkları için yetersiz. Küçük bir model seçin.")

def build(c,pub):
    validate(c)
    model=CATALOG.get(c["repo"],{})
    if model.get("kind","text")!="text":
        opts={key:c[key] for key in ("repo","prompt","size","steps","seed")}
        opts.update(kind=model["kind"],frames=c.get("frames",17) if model["kind"]=="video" else 0)
        return "OPTIONS="+repr(opts)+"\n"+(BASE/"media.py").read_text("utf-8-sig")
    tpu = c["acc"].startswith("Tpu")
    params = dict(CLIENT=pub,REPO=c["repo"],MODEL=c["repo"].split("/")[1].lower(),TPU=tpu,
                  CONTEXT=c["context"],PARSER=c["parser"],YARN=bool(model.get("yarn") and c["context"]>32768))
    code = (BASE/"common.py").read_text("utf-8-sig")+"\n"
    code += "\n".join(f"{k}={v!r}" for k,v in params.items())+"\n"
    code += (BASE/"remote.py").read_text("utf-8-sig")
    compile(code,"inference","exec")
    return f"""import subprocess, sys, os, tempfile
from pathlib import Path
print("STUDIO> Donanım kontrol ediliyor",flush=True)
if {tpu}:
    subprocess.run([sys.executable,"-c","import jax; print(jax.devices('tpu')); assert len(jax.devices('tpu'))==8"],check=True)
else:
    subprocess.run(["nvidia-smi","-L"],check=True)
with tempfile.TemporaryDirectory(dir="/tmp") as tmp:
    os.environ.update(HF_HOME=tmp+"/hf",UV_CACHE_DIR=tmp+"/cache",VLLM_NO_USAGE_STATS="1")
    print("STUDIO> vLLM kuruluyor",flush=True)
    subprocess.run([sys.executable,"-m","pip","install","-q","--target",tmp+"/tools","uv"],check=True)
    uv=tmp+"/tools/bin/uv"
    py=tmp+"/env/bin/python"
    subprocess.run([uv,"venv",tmp+"/env","--python","3.12"],check=True)
    subprocess.run([uv,"pip","install","--python",py,"{'vllm-tpu' if tpu else 'vllm'}","cryptography","requests"],check=True)
    app=Path(tmp)/"app.py"
    app.write_text({code!r},encoding="utf-8")
    subprocess.run([py,str(app)],check=True)
"""

def submit(api,user,c,pub,folder,tag):
    ref = f"{user}/studio-run-{tag}"
    meta = dict(id=ref,title="Studio Run "+tag,code_file="run.py",language="python",kernel_type="script",
                is_private=True,enable_internet=True,enable_tpu=c["acc"].startswith("Tpu"),
                enable_gpu=c["acc"].startswith("Nvidia"))
    (folder/"kernel-metadata.json").write_text(json.dumps(meta))
    (folder/"run.py").write_text(build(c,pub),encoding="utf-8")
    res = api.kernels_push(str(folder),timeout="7200",acc=c["acc"])
    if not res or res.error:
        raise RuntimeError(res.error if res else "Kaggle yüklemesi başarısız.")
    return ref
