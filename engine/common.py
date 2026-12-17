import base64
import json
import secrets
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import requests
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey, X25519PublicKey
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes

LIMIT = 16 * 1024 * 1024

def cipher(key, peer):
    shared = key.exchange(X25519PublicKey.from_public_bytes(bytes.fromhex(peer)))
    raw = HKDF(algorithm=hashes.SHA256(), length=32, salt=None, info=b"kaggle-qwen-v1").derive(shared)
    return Fernet(base64.urlsafe_b64encode(raw))

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def setup(self):
        super().setup()
        self.connection.settimeout(120)

    def read_body(self):
        length = int(self.headers.get("Content-Length", 0))
        if not 0 < length <= LIMIT:
            raise ValueError("Boyut")
        return self.rfile.read(length)

    def start(self, status, mime):
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Cache-Control", "no-store, no-transform")
        self.end_headers()
