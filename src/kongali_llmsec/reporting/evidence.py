"""Evidence serialization and SHA-256 integrity."""

from __future__ import annotations

import hashlib
import json
from typing import Any


def canonical_json(data: Any) -> bytes:
    return json.dumps(
        data,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")


def calculate_digest(data: Any) -> str:
    return hashlib.sha256(canonical_json(data)).hexdigest()
