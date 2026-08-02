import http.server
import socketserver
import os

PORT = 8080
DIRECTORY = "/root/music-studio-marketplace/frontend"

class ReuseTCPServer(socketserver.TCPServer):
    allow_reuse_address = True

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def log_message(self, format, *args):
        return

with ReuseTCPServer(("0.0.0.0", PORT), Handler) as httpd:
    print(f"Serving at 0.0.0.0:{PORT}")
    httpd.serve_forever()
