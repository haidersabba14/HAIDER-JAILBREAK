#!/usr/bin/env python3
"""Local read-only Bridge API scaffold. It does not probe or control a PS4."""
from __future__ import annotations

import argparse
import ipaddress
import json
import socket
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

BRIDGE_VERSION = "0.1.2"


def is_loopback_host(host: str) -> bool:
    """Accept localhost or a literal loopback IP; reject LAN/public binds."""
    if host.lower() == "localhost":
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


def status_payload() -> dict[str, Any]:
    return {
        "bridge": "HAIDER PS4 Bridge",
        "version": BRIDGE_VERSION,
        "state": "service_ready",
        "connection_state": "not_connected",
        "device": None,
        "capabilities": {
            "health": True,
            "read_only_status": True,
            "file_transfer": False,
            "tool_management": False,
            "exploit_execution": False,
        },
        "notice": "No console endpoint is configured. No device discovery or probing is performed.",
    }


class IPv6ThreadingHTTPServer(ThreadingHTTPServer):
    """IPv6 loopback server for the explicitly supported ::1 bind."""
    address_family = socket.AF_INET6


class BridgeHandler(BaseHTTPRequestHandler):
    server_version = "HAIDER-Bridge"
    sys_version = ""

    def _send_json(self, status: int, payload: dict[str, Any]) -> None:
        body = json.dumps(payload, separators=(",", ":")).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", "default-src 'none'; frame-ancestors 'none'; base-uri 'none'")
        self.send_header("Cross-Origin-Resource-Policy", "same-origin")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path == "/health":
            self._send_json(200, {"ok": True, "service": "haider-ps4-bridge", "version": BRIDGE_VERSION})
        elif self.path == "/api/v1/status":
            self._send_json(200, status_payload())
        else:
            self._send_json(404, {"error": "not_found", "message": "Unknown endpoint"})

    def do_POST(self) -> None:
        self._send_json(405, {"error": "method_not_allowed", "message": "Bridge is read-only"})

    def do_PUT(self) -> None:
        self._send_json(405, {"error": "method_not_allowed", "message": "Bridge is read-only"})

    def do_DELETE(self) -> None:
        self._send_json(405, {"error": "method_not_allowed", "message": "Bridge is read-only"})

    def log_message(self, fmt: str, *args: Any) -> None:
        # Keep console output minimal; never log request bodies.
        return


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the local read-only HAIDER PS4 Bridge API")
    parser.add_argument("--host", default="127.0.0.1", help="Loopback bind only (127.0.0.1 or ::1)")
    parser.add_argument("--port", type=int, default=8787)
    args = parser.parse_args()
    if not is_loopback_host(args.host):
        parser.error("--host must be localhost or a loopback IP; network access is disabled until authentication is implemented")
    if not 1 <= args.port <= 65535:
        parser.error("--port must be between 1 and 65535")
    server_class = IPv6ThreadingHTTPServer if ":" in args.host else ThreadingHTTPServer
    server = server_class((args.host, args.port), BridgeHandler)
    print(f"HAIDER PS4 Bridge {BRIDGE_VERSION} listening on http://{args.host}:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping HAIDER PS4 Bridge")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
