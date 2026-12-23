"""What the lab's servers share: one handler on port 443 (the lab's certificate) and on port 80."""
import ssl
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PAGES = Path(__file__).parent / "pages"
TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css"}


class Handler(BaseHTTPRequestHandler):
    @property
    def site(self) -> str:
        return self.headers.get("Host", "").split(":")[0]

    def reply(self, body: bytes | str = b"", kind: str = "text/plain", status: int = 200, headers: dict = {}):
        body = body.encode() if isinstance(body, str) else body
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for name, value in headers.items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(body)

    def page(self, name: str, headers: dict = {}, **values: str):
        text = (PAGES / name).read_text()
        for key, value in values.items():
            text = text.replace("{{" + key + "}}", value)
        self.reply(text, TYPES[Path(name).suffix], headers=headers)

    def log_request(self, *args):
        pass  # the panel asks five times a second; errors are still printed

    def body(self) -> bytes:
        return self.rfile.read(int(self.headers.get("Content-Length") or 0))


def serve(handler: type[Handler]) -> None:
    tls = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    tls.load_cert_chain("/certs/site.pem", "/certs/site.key")
    https = ThreadingHTTPServer(("0.0.0.0", 443), handler)
    https.socket = tls.wrap_socket(https.socket, server_side=True, do_handshake_on_connect=False)
    threading.Thread(target=https.serve_forever, daemon=True).start()
    ThreadingHTTPServer(("0.0.0.0", 80), handler).serve_forever()
