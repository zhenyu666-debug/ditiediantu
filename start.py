#!/usr/bin/env python3
"""Beijing Metro PWA - Cross-platform one-click launcher.

Double-click this file on Windows / macOS / Linux. It starts the
local HTTP server and opens the app in your default browser.

Requires Python 3.6+. Get it from https://www.python.org/downloads/
"""
import http.server
import socketserver
import socket
import sys
import threading
import webbrowser

PORT = 8080


def find_free_port(start=8080, end=8089):
    for p in range(start, end + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", p))
                return p
            except OSError:
                continue
    return start


def open_browser_delayed(url, delay=3):
    def _open():
        import time
        time.sleep(delay)
        try:
            webbrowser.open(url)
        except Exception as e:
            print(f"[WARN] Failed to open browser: {e}")
            print(f"        Please visit: {url}")

    threading.Thread(target=_open, daemon=True).start()


def main():
    port = find_free_port(PORT, PORT + 9)
    url = f"http://localhost:{port}/"

    print()
    print("=" * 60)
    print("  Beijing Metro PWA - Real-time Passenger Flow")
    print("=" * 60)
    print()
    print(f"  [OK] Server started on port {port}")
    print(f"  [OK] URL: {url}")
    print(f"  [OK] Browser will open in 3 seconds...")
    print()
    print("  Close this window to stop the server.")
    print("=" * 60)
    print()

    open_browser_delayed(url, 3)

    handler = http.server.SimpleHTTPRequestHandler
    try:
        with socketserver.TCPServer(("127.0.0.1", port), handler) as httpd:
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[INFO] Stopped")
    except OSError as e:
        print(f"[ERROR] Port {port} in use: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
