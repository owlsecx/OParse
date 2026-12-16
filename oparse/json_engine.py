from __future__ import annotations

from typing import Any, Dict, Tuple
import json

# ═══════════════════════════════════════════════════════════════
# JSON engine
# ═══════════════════════════════════════════════════════════════


def json_format(raw: str,
                indent: int = 2,
                ensure_ascii: bool = False,
                sort_keys: bool = False) -> Tuple[bool, str]:
    try:
        data = json.loads(raw)
        return True, json.dumps(data, indent=indent,
                                ensure_ascii=ensure_ascii,
                                sort_keys=sort_keys)
    except json.JSONDecodeError as e:
        return False, f"JSON error at line {e.lineno} col {e.colno}: {e.msg}"

def json_minify(raw: str) -> Tuple[bool, str]:
    try:
        data = json.loads(raw)
        return True, json.dumps(data,
                                separators=(",", ":"),
                                ensure_ascii=False)
    except json.JSONDecodeError as e:
        return False, f"JSON error: {e}"

def json_validate(raw: str) -> Tuple[bool, str]:
    try:
        data   = json.loads(raw)
        depth  = _json_depth(data)
        keys   = _json_key_count(data)
        tcount = _json_type_summary(data)
        return True, (f"Valid JSON  depth={depth}"
                      f"  keys={keys}"
                      f"  {tcount}")
    except json.JSONDecodeError as e:
        line   = e.lineno
        col    = e.colno
        return False, (f"Invalid JSON — "
                       f"line {line}, col {col}: {e.msg}")

def _json_depth(obj: Any, d: int = 0) -> int:
    if isinstance(obj, dict):
        return max((_json_depth(v, d+1)
                    for v in obj.values()), default=d)
    if isinstance(obj, list):
        return max((_json_depth(v, d+1)
                    for v in obj), default=d)
    return d

def _json_key_count(obj: Any) -> int:
    if isinstance(obj, dict):
        return len(obj) + sum(
            _json_key_count(v) for v in obj.values())
    if isinstance(obj, list):
        return sum(_json_key_count(v) for v in obj)
    return 0

def _json_type_summary(obj: Any) -> str:
    counts: Dict[str, int] = {}
    def _walk(o):
        t = type(o).__name__
        counts[t] = counts.get(t, 0) + 1
        if isinstance(o, dict):
            for v in o.values(): _walk(v)
        elif isinstance(o, list):
            for v in o: _walk(v)
    _walk(obj)
    return " ".join(f"{k}:{v}" for k, v in counts.items())
