from __future__ import annotations

from typing import Any, List, Tuple
import json

# ═══════════════════════════════════════════════════════════════
# JSON diff
# ═══════════════════════════════════════════════════════════════


def json_diff(raw_a: str,
              raw_b: str) -> Tuple[bool, List[dict]]:
    try:
        a = json.loads(raw_a)
        b = json.loads(raw_b)
    except json.JSONDecodeError as e:
        return False, [{"op": "ERR",
                        "path": "",
                        "msg": str(e)}]

    diffs: List[dict] = []

    def compare(pa: Any, pb: Any, path: str = "root"):
        if type(pa) != type(pb):
            diffs.append({"op":   "TYPE",
                          "path": path,
                          "from": type(pa).__name__,
                          "to":   type(pb).__name__})
            return
        if isinstance(pa, dict):
            for k in sorted(set(pa) | set(pb)):
                sub = f"{path}.{k}"
                if k not in pa:
                    diffs.append(
                        {"op": "ADD", "path": sub,
                         "value": pb[k]})
                elif k not in pb:
                    diffs.append(
                        {"op": "DEL", "path": sub,
                         "value": pa[k]})
                else:
                    compare(pa[k], pb[k], sub)
        elif isinstance(pa, list):
            for i in range(max(len(pa), len(pb))):
                sub = f"{path}[{i}]"
                if i >= len(pa):
                    diffs.append(
                        {"op": "ADD", "path": sub,
                         "value": pb[i]})
                elif i >= len(pb):
                    diffs.append(
                        {"op": "DEL", "path": sub,
                         "value": pa[i]})
                else:
                    compare(pa[i], pb[i], sub)
        else:
            if pa != pb:
                diffs.append(
                    {"op": "CHNG", "path": path,
                     "from": pa, "to": pb})

    compare(a, b)
    return True, diffs
