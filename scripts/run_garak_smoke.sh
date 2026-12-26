#!/usr/bin/env bash
set -Eeuo pipefail

if ! command -v garak >/dev/null 2>&1; then
    echo "[ERROR] Garak is not installed."
    exit 1
fi

garak --version
garak --target_type test.Blank --probes test.Blank

echo "[SUCCESS] Garak test pipeline completed."
