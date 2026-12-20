#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

for pidfile in "$ROOT_DIR/data/llama.pid" "$ROOT_DIR/data/web.pid"; do
  if [[ -f "$pidfile" ]]; then
    PID=$(cat "$pidfile" 2>/dev/null || true)
    if [[ -n "$PID" ]] && kill -0 "$PID" 2>/dev/null; then
      kill "$PID" 2>/dev/null || true
      echo "Stopped PID $PID ($(basename "$pidfile"))"
    fi
    rm -f "$pidfile"
  fi
done
echo "SteelAI Offline stopped."
