"""The lab's four small sites, on one server. Which one answers depends on the name in the address bar.

    start.example       where the lab begins
    stallfinch.example  the made-up parking app: home, sign-up, privacy policy, settings
    phone.example       the phone's own page of permissions for that app
    worksheet.example   the flow worksheet: you write the flows, it draws them (nothing is filled in for you)
"""
import ssl
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PAGES = Path(__file__).parent / "pages"
TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8"}
SITES = {
    "start.example": {"/": "start.html"},
    "stallfinch.example": {"/": "home.html", "/signup": "signup.html", "/policy": "policy.html", "/settings": "settings.html"},
    "phone.example": {"/": "permissions.html"},
    "worksheet.example": {"/": "worksheet.html", "/worksheet.js": "worksheet.js", "/worksheet.css": "worksheet.css"},
}


class Site(BaseHTTPRequestHandler):
    def do_GET(self):
        host = self.headers.get("Host", "").split(":")[0]
        path = self.path.split("?")[0]
        name = "app.css" if path == "/app.css" else SITES.get(host, {}).get(path)
        body = (PAGES / name).read_bytes() if name else b"not here"
        self.send_response(200 if name else 404)
        self.send_header("Content-Type", TYPES[Path(name).suffix] if name else "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


tls = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
tls.load_cert_chain("/certs/site.pem", "/certs/site.key")
server = ThreadingHTTPServer(("0.0.0.0", 443), Site)
server.socket = tls.wrap_socket(server.socket, server_side=True, do_handshake_on_connect=False)
server.serve_forever()
