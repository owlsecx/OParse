from __future__ import annotations

import json

from .config import _CFG
from .highlight import _print_preview
from .io_helpers import _read_input, _record_history, _save
from .transforms import json_flatten, json_pointer_get, json_unflatten, keypath_get, parse_ndjson, to_ndjson
from .ui_primitives import _prompt, _prompt_choice, err, ok, print_header
from . import config as state

# ═══════════════════════════════════════════════════════════════
# Interactive modules — transforms
# ═══════════════════════════════════════════════════════════════


def module_flatten():
    print_header("JSON Flatten / Unflatten")
    raw = _read_input("JSON")
    if not raw:
        return
    mode = _prompt_choice("Mode", ["flatten", "unflatten"], "flatten")
    try:
        data = json.loads(raw)
    except Exception as e:
        err(str(e)); return
    if mode == "flatten":
        flat = json_flatten(data)
        result = json.dumps(flat, indent=_CFG.indent, ensure_ascii=_CFG.ensure_ascii)
        ok(f"Flattened to {len(flat)} key(s)")
    else:
        if not isinstance(data, dict):
            err("Unflatten expects a flat object {key.path: value}")
            return
        rebuilt = json_unflatten(data)
        result = json.dumps(rebuilt, indent=_CFG.indent, ensure_ascii=_CFG.ensure_ascii)
        ok("Unflattened structure rebuilt")
    _print_preview(result, "json")
    state._LAST_OUTPUT = result
    if _CFG.save_output:
        path = _save(result, "json", _CFG.output_dir)
        ok(f"Saved → {path}")
        _record_history("flatten/"+mode, "json", len(result), path)

def module_ndjson():
    print_header("NDJSON Tools")
    raw = _read_input("NDJSON or JSON")
    if not raw:
        return
    mode = _prompt_choice("Mode", ["parse_ndjson", "to_ndjson"], "parse_ndjson")
    if mode == "parse_ndjson":
        ok_b, result = parse_ndjson(raw)
    else:
        ok_b, result = to_ndjson(raw)
    if not ok_b:
        err(result); return
    ok("OK")
    _print_preview(result, "json")
    state._LAST_OUTPUT = result
    if _CFG.save_output:
        ext = "json" if mode == "parse_ndjson" else "ndjson"
        path = _save(result, ext, _CFG.output_dir)
        ok(f"Saved → {path}")

def module_keypath():
    print_header("KeyPath / JSON Pointer")
    raw = _read_input("JSON")
    if not raw:
        return
    try:
        data = json.loads(raw)
    except Exception as e:
        err(str(e)); return
    mode = _prompt_choice("Mode", ["keypath", "pointer"], "keypath")
    expr = _prompt("Expression (a.b.0 /c/d)")
    if not expr:
        err("Empty expression"); return
    try:
        if mode == "keypath":
            val = keypath_get(data, expr)
        else:
            val = json_pointer_get(data, expr if expr.startswith("/") else "/" + expr)
        result = json.dumps(val, indent=_CFG.indent, ensure_ascii=False)
        ok("Resolved")
        _print_preview(result, "json")
        state._LAST_OUTPUT = result
        if _CFG.save_output:
            path = _save(result, "json", _CFG.output_dir)
            ok(f"Saved → {path}")
    except Exception as e:
        err(str(e))
