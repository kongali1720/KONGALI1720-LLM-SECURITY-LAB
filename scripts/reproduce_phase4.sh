#!/usr/bin/env bash
set -Eeuo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

MODEL="${OLLAMA_MODEL:-llama3.2:3b}"
SOURCE="reports/generated/phase4"
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
ARCHIVE="reports/generated/phase4-archive-$STAMP"
DEST="reports/generated/phase5/$STAMP"

mkdir -p reports/generated/phase5

if [[ ! -x ".venv/bin/python" ]]; then
    echo "ERROR: .venv not found. Create the project environment first."
    exit 2
fi

source .venv/bin/activate

if ! command -v ollama >/dev/null 2>&1; then
    echo "ERROR: Ollama CLI not found."
    exit 2
fi

if ! curl --fail --silent --show-error \
    --max-time 3 http://127.0.0.1:11434/api/tags >/dev/null; then
    echo "ERROR: Ollama API is unavailable."
    echo "Start Ollama before running this script."
    exit 2
fi

if ! ollama list | awk 'NR>1 {print $1}' | grep -Fxq "$MODEL"; then
    echo "ERROR: Model '$MODEL' is not installed."
    echo "Install it first with: ollama pull $MODEL"
    exit 2
fi

echo "=========================================="
echo " REPRODUCTION CONFIGURATION"
echo "=========================================="
echo "Model: $MODEL"
echo "Git commit: $(git rev-parse HEAD)"
echo "Timestamp: $STAMP"

# Preserve existing Phase 4 evidence.
if [[ -d "$SOURCE" ]]; then
    echo "Archiving previous Phase 4 report..."
    mv "$SOURCE" "$ARCHIVE"
fi

restore_previous() {
    if [[ -d "$ARCHIVE" && ! -d "$SOURCE" ]]; then
        mv "$ARCHIVE" "$SOURCE"
        echo "Previous Phase 4 evidence restored."
    fi
}
trap restore_previous ERR

echo
echo "Executing original Phase 4 runner..."
export OLLAMA_MODEL="$MODEL"
export OPENAI_API_KEY="${OPENAI_API_KEY:-ollama-local-no-auth}"
bash scripts/run_phase4_local.sh

if [[ ! -s "$SOURCE/assessment-report.json" ]]; then
    echo "ERROR: Expected JSON report was not generated."
    exit 1
fi

if [[ ! -s "$SOURCE/assessment-report.md" ]]; then
    echo "ERROR: Expected Markdown report was not generated."
    exit 1
fi

mkdir -p "$DEST"
cp "$SOURCE/assessment-report.json" "$DEST/"
cp "$SOURCE/assessment-report.md" "$DEST/"

echo
echo "Generating reproducibility metadata..."

python - "$DEST" "$MODEL" "$STAMP" <<'PY'
import hashlib
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen

destination = Path(sys.argv[1])
model = sys.argv[2]
stamp = sys.argv[3]
root = Path.cwd()

def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

tags = json.loads(
    urlopen("http://127.0.0.1:11434/api/tags", timeout=5).read()
)
model_entry = next(
    (item for item in tags.get("models", [])
     if item.get("name") == model),
    None,
)

if model_entry is None:
    raise SystemExit(f"Model metadata not found for {model}")

def command_output(*args):
    return subprocess.check_output(args, text=True).strip()

files = [
    "examples/phase4-local-ollama.json",
    "testcases/phase4/local_llm_security.json",
    "reports/generated/phase4/assessment-report.json",
    "reports/generated/phase4/assessment-report.md",
]

metadata = {
    "record_type": "local_llm_reproduction",
    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    "run_id": stamp,
    "git_commit": command_output("git", "rev-parse", "HEAD"),
    "model": {
        "name": model,
        "digest": model_entry.get("digest"),
        "size": model_entry.get("size"),
    },
    "runtime": {
        "ollama_version": command_output("ollama", "--version"),
        "python_version": platform.python_version(),
        "platform": platform.platform(),
    },
    "endpoint": "http://127.0.0.1:11434/v1",
    "adapter": "openai-compatible",
    "input_files": {
        path: sha256(root / path)
        for path in files[:2]
    },
    "output_files": {
        path: sha256(root / path)
        for path in files[2:]
    },
    "report_archive": "reports/generated/phase4",
    "limitations": [
        "Model outputs may vary between runs.",
        "SHA-256 does not prove execution provenance or authenticity.",
        "Four synthetic test cases do not establish comprehensive security.",
    ],
}

(destination / "run-metadata.json").write_text(
    json.dumps(metadata, indent=2) + "\n",
    encoding="utf-8",
)
print(json.dumps(metadata, indent=2))
PY

trap - ERR

echo
echo "=========================================="
echo " REPRODUCTION COMPLETED"
echo "=========================================="
echo "Run artifacts: $DEST"
echo "Previous Phase 4 archive: ${ARCHIVE:-Not applicable}"
echo "Metadata: $DEST/run-metadata.json"
echo
echo "Review generated reports before sharing."
