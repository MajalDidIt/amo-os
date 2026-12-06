#!/bin/zsh
# Local launcher for Amo Command Center. Double-click in Finder.
set -euo pipefail
export HF_HUB_OFFLINE=1
export TRANSFORMERS_OFFLINE=1
export GRADIO_ANALYTICS_ENABLED=False

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

if [[ ! -x ".venv/bin/python" ]]; then
  echo "The local environment is missing. Re-run the Command Center setup."
  read -r "?Press Return to close..."
  exit 1
fi

PORT="${PORT:-8766}"
if lsof -nP -iTCP:"$PORT" -sTCP:LISTEN >/dev/null 2>&1; then
  # A listening socket alone cannot identify the app. Send no credentials
  # and do not follow redirects or use a configured proxy for this probe.
  if /usr/bin/curl -q --noproxy '*' -fsS --max-time 2 --max-filesize 4096 \
      "http://127.0.0.1:${PORT}/api/office/features" 2>/dev/null |
      .venv/bin/python -c 'import json, sys; data = json.load(sys.stdin); sys.exit(not (isinstance(data, dict) and data.get("project_labels") is True and data.get("accessibility_audit") is True))' 2>/dev/null; then
    open "http://127.0.0.1:${PORT}"
    echo "Amo Command Center is already responding at http://127.0.0.1:${PORT}"
    exit 0
  fi
  echo "Port ${PORT} is occupied, but Amo Office did not answer its local check. The browser was not opened. Check the listener before restarting or entering a key." >&2
  exit 1
fi

if ! curl -fsS --max-time 2 http://127.0.0.1:11434/api/tags >/dev/null 2>&1; then
  if [[ -x /usr/local/bin/ollama ]]; then
    mkdir -p runtime
    OLLAMA_NO_CLOUD=1 /usr/bin/sandbox-exec -f "$SCRIPT_DIR/offline.sb" /usr/local/bin/ollama serve >>runtime/ollama.log 2>&1 &
  fi
fi
/usr/bin/sandbox-exec -f "$SCRIPT_DIR/offline.sb" .venv/bin/python server.py &
SERVER_PID=$!
trap 'kill "$SERVER_PID" 2>/dev/null || true' EXIT INT TERM

sleep 1
open "http://127.0.0.1:${PORT}"
echo "Amo Command Center is running at http://127.0.0.1:${PORT}"
echo "Close this window to stop the local server."
wait "$SERVER_PID"
