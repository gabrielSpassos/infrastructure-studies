#!/usr/bin/env python3
"""Tiny HTTP server that reports the port on which it is listening."""

import argparse
from http.server import BaseHTTPRequestHandler, HTTPServer


class PortHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = f"Hello from the Python server running on port {self.server.server_port}!\n"
        payload = body.encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, format_string, *args):
        print(f"[{self.server.server_port}] {self.address_string()} - {format_string % args}")


def main():
    parser = argparse.ArgumentParser(description="Return the listening port in every HTTP response.")
    parser.add_argument("port", type=int, help="TCP port to listen on")
    args = parser.parse_args()

    server = HTTPServer(("127.0.0.1", args.port), PortHandler)
    print(f"Listening on http://127.0.0.1:{args.port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
        print(f"Stopped server on port {args.port}", flush=True)


if __name__ == "__main__":
    main()
