from __future__ import annotations

from typing import Any, Dict, Tuple
import json

# ═══════════════════════════════════════════════════════════════
# Flatten / NDJSON / keypath / pointer
# ═══════════════════════════════════════════════════════════════


def json_flatten(obj: Any, parent: str = "", sep: str = ".") -> Dict[str, Any]:
    """Flatten nested JSON into dotted key paths."""
    items: Dict[str, Any] = {}
    if isinstance(obj, (dict, list)) and not obj and parent:
        items[parent] = obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            key = f"{parent}{sep}{k}" if parent else str(k)
            items.update(json_flatten(v, key, sep))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            key = f"{parent}{sep}{i}" if parent else str(i)
            items.update(json_flatten(v, key, sep))
    else:
        items[parent] = obj
    return items

def json_unflatten(flat: Dict[str, Any], sep: str = ".") -> Any:
    """Rebuild nested structure from dotted keys (best-effort)."""
    root: Any = {}
    for path, val in flat.items():
        parts = str(path).split(sep)
        cur = root
        for i, part in enumerate(parts[:-1]):
            nxt = parts[i + 1]
            want_list = nxt.isdigit()
            if part.isdigit():
                idx = int(part)
                while len(cur) <= idx:
                    cur.append({} if not want_list else [])
                cur = cur[idx]
            else:
                if part not in cur or not isinstance(cur[part], (dict, list)):
                    cur[part] = [] if want_list else {}
                cur = cur[part]
        last = parts[-1]
        if last.isdigit() and isinstance(cur, list):
            idx = int(last)
            while len(cur) <= idx:
                cur.append(None)
            cur[idx] = val
        elif isinstance(cur, dict):
            cur[last] = val
    return root

def keypath_get(obj: Any, path: str, default: Any = None) -> Any:
    """Simple a.b.0.c getter without jmespath."""
    cur = obj
    for part in path.replace("[", ".").replace("]", "").split("."):
        if part == "":
            continue
        if isinstance(cur, dict):
            if part not in cur:
                return default
            cur = cur[part]
        elif isinstance(cur, list) and part.isdigit():
            idx = int(part)
            if idx >= len(cur):
                return default
            cur = cur[idx]
        else:
            return default
    return cur

def parse_ndjson(raw: str) -> Tuple[bool, str]:
    """Validate & pretty-print NDJSON (one JSON object per line)."""
    rows = []
    for i, line in enumerate(raw.splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError as e:
            return False, f"Line {i}: {e}"
    return True, json.dumps(rows, indent=2, ensure_ascii=False)

def to_ndjson(raw: str) -> Tuple[bool, str]:
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        return False, str(e)
    if isinstance(data, list):
        lines = [json.dumps(x, ensure_ascii=False) for x in data]
    else:
        lines = [json.dumps(data, ensure_ascii=False)]
    return True, "\n".join(lines)

def json_pointer_get(obj: Any, pointer: str) -> Any:
    """RFC 6901 JSON Pointer resolver."""
    if pointer == "" or pointer == "/":
        return obj
    if not pointer.startswith("/"):
        raise ValueError("JSON Pointer must start with /")
    cur = obj
    for raw in pointer[1:].split("/"):
        part = raw.replace("~1", "/").replace("~0", "~")
        if isinstance(cur, dict):
            if part not in cur:
                raise KeyError(pointer)
            cur = cur[part]
        elif isinstance(cur, list):
            if not part.isdigit():
                raise KeyError(pointer)
            cur = cur[int(part)]
        else:
            raise KeyError(pointer)
    return cur
