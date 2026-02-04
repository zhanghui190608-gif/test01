#!/usr/bin/env python3
import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/hello":
            self.send_error(404, "Not Found")
            return
        payload = {"message": "新你好"}
        body = json.dumps(payload).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        self.send_error(405, "Method Not Allowed")

    def do_PUT(self):
        self.send_error(405, "Method Not Allowed")

    def do_DELETE(self):
        self.send_error(405, "Method Not Allowed")

    def do_PATCH(self):
        self.send_error(405, "Method Not Allowed")

    def do_HEAD(self):
        self.send_error(405, "Method Not Allowed")

    def do_OPTIONS(self):
        self.send_error(405, "Method Not Allowed")

    def log_message(self, format, *args):
        return


def parse_port(argv):
    if len(argv) <= 1:
        return 8000
    try:
        port = int(argv[1])
    except ValueError:
        raise ValueError("Port must be an integer")
    if not (1 <= port <= 65535):
        raise ValueError("Port must be between 1 and 65535")
    return port


def main():
    try:
        port = parse_port(sys.argv)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    server_address = ("", port)
    try:
        httpd = HTTPServer(server_address, Handler)
    except OSError as exc:
        print(f"Error: failed to start server on port {port}: {exc}", file=sys.stderr)
        sys.exit(1)

    print(f"Server running on http://localhost:{port}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
