#!/usr/bin/env python3
"""Beijing Metro PWA - Single-file Windows executable launcher.

PyInstaller bundles this script together with all PWA assets (index.html,
manifest.json, sw.js, icons/*) into a single .exe. When run:

1. Extract bundled assets to a temp directory
2. Start a local HTTP server on a free port in 8080-8089
3. Open the user's default browser
4. Wait for the user to close the console window (which stops the server)
5. Clean up the temp directory

No Python install required on the target machine.
"""
import http.server
import socketserver
import socket
import sys
import os
import threading
import webbrowser
import shutil
import tempfile
import atexit
import time

APP_NAME = "ditiediantu"
DEFAULT_PORT = 8080


def get_resource_dir():
    """Locate the bundled PWA assets directory.

    PyInstaller --onefile extracts assets to a temp dir and passes its
    path via sys._MEIPASS. In dev (no PyInstaller), use the script dir.
    """
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return sys._MEIPASS
    return os.path.dirname(os.path.abspath(__file__))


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
        time.sleep(delay)
        try:
            webbrowser.open(url)
        except Exception as e:
            print(f"[WARN] Failed to open browser: {e}")
            print(f"        Please visit: {url}")
    threading.Thread(target=_open, daemon=True).start()


def serve_from_dir(directory, port):
    """Start an HTTP server serving from `directory` on the given port."""
    os.chdir(directory)
    handler = http.server.SimpleHTTPRequestHandler

    class QuietHandler(handler):
        def log_message(self, fmt, *args):
            pass  # suppress per-request logs; keep startup banner instead

    socketserver.TCPServer.allow_reuse_address = True
    try:
        httpd = socketserver.TCPServer(("127.0.0.1", port), QuietHandler)
        return httpd
    except OSError as e:
        raise RuntimeError(f"Cannot bind to port {port}: {e}") from e


def print_banner(port, url, work_dir):
    print()
    print("=" * 64)
    print(f"  Beijing Metro PWA - Real-time Passenger Flow v1.1.0")
    print("=" * 64)
    print()
    print(f"  [OK] Server started on port {port}")
    print(f"  [OK] URL: {url}")
    print(f"  [OK] Browser will open automatically in 3 seconds...")
    print()
    print(f"  Data dir: {work_dir}")
    print()
    print("  CLOSE THIS WINDOW to stop the server.")
    print("=" * 64)
    print()


def main():
    work_dir = get_resource_dir()
    port = find_free_port(DEFAULT_PORT, DEFAULT_PORT + 9)
    url = f"http://localhost:{port}/"

    print_banner(port, url, work_dir)

    try:
        httpd = serve_from_dir(work_dir, port)
    except RuntimeError as e:
        print(f"[ERROR] {e}")
        input("Press Enter to exit...")
        return 1

    open_browser_delayed(url, 3)

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[INFO] Stopped")
    finally:
        try:
            httpd.shutdown()
        except Exception:
            pass

    return 0


if __name__ == "__main__":
    sys.exit(main())