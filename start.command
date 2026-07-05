#!/bin/bash
# Beijing Metro PWA - macOS one-click launcher (double-click to run)

cd "$(dirname "$0")"

PY=
if command -v python3 >/dev/null 2>&1; then
    PY=python3
elif command -v python >/dev/null 2>&1; then
    PY=python
else
    osascript -e 'display dialog "Python not found.\n\nPlease install Python from:\nhttps://www.python.org/downloads/" buttons {"OK"} default button 1 with icon caution'
    exit 1
fi

PORT=8080
for p in 8080 8081 8082 8083 8084 8085 8086 8087 8088 8089; do
    if ! lsof -iTCP:$p -sTCP:LISTEN >/dev/null 2>&1; then
        PORT=$p
        break
    fi
done

URL="http://localhost:$PORT/"

osascript <<EOF
tell application "Terminal"
    activate
    do script "cd '$PWD' && clear && echo '============================================================' && echo ' Beijing Metro PWA' && echo '============================================================' && echo 'URL: $URL' && echo 'Close this window to stop.' && echo '' && '$PY' -m http.server $PORT"
end tell
EOF

sleep 3
open "$URL"
