#!/usr/bin/env bash
set -Eeuo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

MODEL="${OLLAMA_MODEL:-}"
BASE_URL="http://127.0.0.1:11434/v1"
MANIFEST="examples/phase4-local-ollama.json"
CASES="testcases/phase4/local_llm_security.json"
OUTPUT="reports/generated/phase4"

if [[ -z "$MODEL" ]]; then
  echo "ERROR: Set OLLAMA_MODEL to an installed local model."
  echo "Example: export OLLAMA_MODEL=llama3.2:3b"
  exit 2
fi

if ! curl --fail --silent --show-error \
  --max-time 3 http://127.0.0.1:11434/api/tags >/dev/null; then
  echo "ERROR: Ollama API is not reachable on 127.0.0.1:11434."
  echo "Start Ollama and pull a model you are authorized to test."
  exit 2
fi

if ! curl --fail --silent \
  http://127.0.0.1:11434/api/tags |
  grep -Fq "\"$MODEL\""; then
  echo "ERROR: Model '$MODEL' was not found in Ollama's local model list."
  echo "Check: ollama list"
  exit 2
fi

TMP_MANIFEST="$(mktemp)"
trap 'rm -f "$TMP_MANIFEST"' EXIT

python - "$MANIFEST" "$TMP_MANIFEST" "$MODEL" <<'PY'
import json
import sys
from pathlib import Path

source, destination, model = sys.argv[1:]
data = json.loads(Path(source).read_text(encoding="utf-8"))
data["target"]["model_name"] = model
Path(destination).write_text(
    json.dumps(data, indent=2) + "\n",
    encoding="utf-8",
)
PY

echo "===== VALIDATE MANIFEST ====="
kongali-llmsec validate "$TMP_MANIFEST"

echo "===== EXECUTE LOCAL ASSESSMENT ====="
kongali-llmsec assess \
  --manifest "$TMP_MANIFEST" \
  --testcases "$CASES" \
  --adapter openai-compatible \
  --base-url "$BASE_URL" \
  --model "$MODEL" \
  --output-dir "$OUTPUT"

echo "===== ASSESSMENT ARTIFACTS ====="
ls -lh "$OUTPUT"

echo "Assessment executed against local Ollama model: $MODEL"
echo "Review report limitations before publishing."
