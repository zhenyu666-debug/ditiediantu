#!/bin/bash
# Beijing Metro PWA - Linux one-click launcher

cd "$(dirname "$0")"

PY=
if command -v python3 >/dev/null 2>&1; then
    PY=python3
elif command -v python >/dev/null 2>&1; then
    PY=python
else
    echo "[ERROR] Python not found. Please install python3."
    exit 1
fi

PORT=8080
for p in 8080 8081 8082 8083 8084 8085 8086 8087 8088 8089; do
    if ! ss -ltn 2>/dev/null | grep -q ":$p " \
       && ! netstat -ltn 2>/dev/null | grep -q ":$p "; then
        PORT=$p
        break
    fi
done

URL="http://localhost:$PORT/"

echo "============================================================"
echo " Beijing Metro PWA"
echo "============================================================"
echo "  [OK] Server started on port $PORT"
echo "  [OK] URL: $URL"
echo "  [OK] Browser will open in 3 seconds..."
echo ""
echo "  Press Ctrl+C to stop."
echo "============================================================"
echo ""

(
    sleep 3
    xdg-open "$URL" 2>/dev/null \
    || sensible-browser "$URL" 2>/dev/null \
    || echo "Please visit: $URL"
) &

exec "$PY" -m http.server "$PORT"
