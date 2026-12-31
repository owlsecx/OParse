from __future__ import annotations

import re

# ═══════════════════════════════════════════════════════════════
# Format detection
# ═══════════════════════════════════════════════════════════════


def _detect_format(raw: str) -> str:
    s = raw.strip()
    if s.startswith(("{", "[")):
        return "json"
    if s.startswith("<"):
        return "xml"
    if re.match(r'^[a-zA-Z_][a-zA-Z0-9_-]*\s*=', s):
        return "toml"
    return "yaml"
