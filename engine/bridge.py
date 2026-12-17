from common import *

def send(url, box, path, body=b"", timeout=920):
    uid = secrets.token_hex(16).encode()
    data = box.encrypt(uid+b"\n"+path.encode()+b"\n"+body)
    with requests.post(url+"/submit",data=data,stream=True,timeout=(10,timeout),allow_redirects=False) as r:
        r.raise_for_status()
        for line in r.iter_lines(chunk_size=4096):
            raw = box.decrypt(line)
            if raw[:32] != uid:
                raise ValueError("Oturum uyusmuyor")
            if len(raw)==32:
                return
            yield raw[32:]
        raise ConnectionError("Baglanti kesildi")

class Local(Handler):
    def do_POST(self):
        path = self.path.split("?")[0]
        if path not in ("/v1/messages","/v1/messages/count_tokens"):
            return self.send_error(404)
        if self.headers.get("Authorization") != "Bearer "+self.server.token and self.headers.get("x-api-key") != self.server.token:
            return self.send_error(403)
        try:
            self.server.activity = time.monotonic()
            obj = json.loads(self.read_body())
            obj["model"] = self.server.model
            chunks = send(self.server.remote,self.server.box,path,json.dumps(obj,ensure_ascii=False).encode())
            code,mime = next(chunks).decode().split()
        except Exception:
            return self.send_error(502,"Kaggle connection failed")
        self.start(int(code),mime)
        for part in chunks:
            self.wfile.write(part)
            self.wfile.flush()
