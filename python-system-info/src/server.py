#!/usr/bin/env python3
"""System Info plugin — serves a small JSON API on a local port."""
import json
import os
import platform
import socket
import sys
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

UI_DIR = Path(__file__).resolve().parent.parent / "ui"


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(UI_DIR), **kwargs)

    def log_message(self, fmt, *args):
        # Quieter logging
        pass

    def do_GET(self):
        if self.path == "/health":
            payload = {
                "ok": True,
                "plugin": "python-system-info",
                "port": self.server.server_address[1],
                "system": collect_info(),
            }
            body = json.dumps(payload).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            super().do_GET()


def collect_info():
    return {
        "hostname": platform.node(),
        "os": platform.system(),
        "os_version": platform.platform(),
        "python": platform.python_version(),
        "arch": platform.machine(),
        "cpus": os.cpu_count(),
    }


def main():
    host = "127.0.0.1"
    # Ask OS for a free port
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, 0))
        port = s.getsockname()[1]

    Path(__file__).resolve().parent.parent.joinpath("port.txt").write_text(str(port))
    print(f"System Info listening on {host}:{port}", flush=True)
    server = HTTPServer((host, port), Handler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
