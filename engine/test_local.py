import sys
from pathlib import Path
import threading
from bridge import *
from job import BASE, build, validate, submit, CATALOG, SIZES
from vault import protect
from types import SimpleNamespace
import tempfile

MODEL="qwen2.5-1.5b-instruct"

def check():
    scope = dict(vars(sys.modules["common"]))
    exec((BASE/"remote.py").read_text("utf-8-sig").rsplit("run()",1)[0],scope)
    a,b = X25519PrivateKey.generate(),X25519PrivateKey.generate()
    scope["box"] = cipher(b,a.public_key().public_bytes_raw().hex())
    box = cipher(a,b.public_key().public_bytes_raw().hex())
    class Fake:
        status_code=200
        headers={"content-type":"text/event-stream"}
        def __enter__(self): return self
        def __exit__(self,*args): pass
        def iter_content(self,size):
            yield b"data: test\n\n"
    class Backend:
        def post(self,url,**kw):
            assert json.loads(kw["data"])["model"]==MODEL
            return Fake()
    scope["requests"]=Backend()
    with ThreadingHTTPServer(("127.0.0.1",0),scope["Gate"]) as gate, ThreadingHTTPServer(("127.0.0.1",0),Local) as local:
        for server in (gate,local):
            threading.Thread(target=server.serve_forever,daemon=True).start()
        local.model=MODEL
        local.remote=f"http://127.0.0.1:{gate.server_port}"
        local.box,local.token=box,"test"
        url=f"http://127.0.0.1:{local.server_port}/v1/messages?beta=true"
        assert requests.post(url,json={}).status_code==403
        assert requests.post(local.remote+"/submit",data=b"bad").status_code==403
        assert list(send(local.remote,box,"/ping"))[-1]==b"{}"
        assert requests.post(url,json={},headers={"Authorization":"Bearer test"}).content==b"data: test\n\n"
        assert list(send(local.remote,box,"/stop"))[-1]==b"{}"
        assert scope["stop"].is_set()
        local.shutdown()
        gate.shutdown()
        print("Yerel şifreleme, kimlik doğrulama, örnek akış ve kapatma testi geçti.")


def scripts():
    for acc in ("NvidiaTeslaT4","NvidiaL4","TpuV5E8","TpuV6E8"):
        c = dict(repo="Qwen/Qwen2.5-1.5B-Instruct",acc=acc,context=8192,
                 parser="hermes",token="TEST_DO_NOT_SEND")
        with tempfile.TemporaryDirectory() as folder:
            api=SimpleNamespace(kernels_push=lambda *a,**kw: SimpleNamespace(error=None))
            submit(api,"test",c,"ab"*32,Path(folder),"test")
            script = Path(folder,"run.py").read_text(encoding="utf-8")
            compile(script,"job","exec")
            assert "TEST_DO_NOT_SEND" not in script
            meta=json.loads(Path(folder,"kernel-metadata.json").read_text())
            assert meta["is_private"] and meta["enable_tpu"]!=meta["enable_gpu"]
            assert ("vllm-tpu" in script)==acc.startswith("Tpu")
    for bad in ("../secret","a/b;exit","a/b/c"):
        try:
            validate(dict(c,repo=bad))
        except ValueError:
            continue
        raise AssertionError("Invalid model accepted")
    print("Job configuration checks passed.")

def catalog():
    import worker
    from unittest.mock import patch
    assert len(CATALOG)>=90
    for m in CATALOG.values():
        c=dict(repo=m["repo"],acc="NvidiaTeslaT4" if m["kind"]!="text" else "TpuV5E8",
               parser=m.get("parser",""),context=2048,token="DO_NOT_UPLOAD",seed=1,steps=12,
               frames=17,prompt="Sample 'prompt'\n# embedded",size=SIZES.get(m["arch"],["512x512"])[0])
        script=build(c,"ab"*32)
        compile(script,"test","exec")
        assert "DO_NOT_UPLOAD" not in script
        if m["kind"]!="text":
            assert "cloudflared" not in script and "studio.mp4" in script
            try:
                validate(dict(c,acc="TpuV5E8"))
            except ValueError:
                continue
            raise AssertionError("TPU accepted for media")
        for cap in [65536,131072]:
            expected=m["yarn"] or m["cap"]>=cap
            try:
                script=build(dict(c,context=cap),"ab"*32)
            except ValueError:
                assert not expected
            else:
                assert expected and f"CONTEXT={cap}" in script and f"YARN={m['yarn']}" in script
    for kind,suffix,header in [("video","mp4",b"0000ftypisom"),("image","png",b"\x89PNG")]:
        def output(ref,path,**kw):
            (Path(path)/("studio."+suffix)).write_bytes(header)
        with tempfile.TemporaryDirectory() as tmp, patch.object(worker,"home",Path(tmp)),patch.object(worker,"emit") as log:
            worker.fetch_output(SimpleNamespace(kernels_output=output),"tester/job",kind)
            assert log.call_args.args[0]=="output"
    print(f"{len(CATALOG)} model scripts, context limits and simulated output downloads passed.")

if __name__=="__main__":
    scripts()
    catalog()
    assert protect(protect(b"example"),False)==b"example"
    check()
