#!/usr/bin/env bash
set -Eeuo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PYTHON="${PYTHON:-python3}"
PIDS=()

stop_servers() {
  echo "Stopping Python servers..."
  for pid in "${PIDS[@]}"; do
    kill "$pid" 2>/dev/null || true
  done
  wait 2>/dev/null || true
}

trap stop_servers EXIT INT TERM

for port in 5001 5002; do
  "$PYTHON" "$SCRIPT_DIR/src/app.py" "$port" &
  PIDS+=("$!")
done

echo "Started Python servers on ports 5001 and 5002. Press Ctrl+C to stop."
wait
