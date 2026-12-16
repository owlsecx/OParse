from __future__ import annotations

import json

from .banner import banner
from .colours import C, color
from .config import _CFG
from .deps import HAVE_JMESPATH
from .diff import json_diff
from .encoding import encode_decode
from .highlight import _print_preview
from .io_helpers import _read_input, _record_history, _save
from .query import json_query
from .schema import _print_schema, infer_schema
from .ui_primitives import _prompt, clear, err, nfo, ok, print_header, section, tip
from . import config as state

# ═══════════════════════════════════════════════════════════════
# Interactive modules — analyze
# ═══════════════════════════════════════════════════════════════


def module_diff():
    clear(); banner()
    print_header("JSON Diff", "Deep object comparison")

    nfo("Enter FIRST JSON object:")
    raw_a = _read_input("JSON A")
    if raw_a is None: return

    nfo("Enter SECOND JSON object:")
    raw_b = _read_input("JSON B")
    if raw_b is None: return

    success, diffs = json_diff(raw_a, raw_b)
    if not success:
        err(diffs[0].get("msg", "Parse error"))
        return

    if not diffs:
        ok("Objects are IDENTICAL — no differences.")
        state._LAST_OUTPUT = "[]"
        return

    section(f"Differences  ({len(diffs)} found)")
    print()
    op_clr = {
        "ADD":  C.GREEN,
        "DEL":  C.RED,
        "CHNG": C.ORANGE,
        "TYPE": C.MAGENTA,
    }
    for d in diffs:
        op   = d.get("op",   "?")
        path = d.get("path", "")
        clr  = op_clr.get(op, C.DIM)
        extra = ""
        if op == "CHNG":
            extra = (color(str(d.get("from",""))[:30],
                           C.RED) +
                     color(" → ", C.DIM) +
                     color(str(d.get("to",""))[:30],
                           C.GREEN))
        elif op == "TYPE":
            extra = (color(d.get("from",""), C.RED) +
                     color(" → ", C.DIM) +
                     color(d.get("to",""),   C.GREEN))
        elif op == "ADD":
            extra = color(
                json.dumps(d.get("value",""))[:50],
                C.GREEN)
        elif op == "DEL":
            extra = color(
                json.dumps(d.get("value",""))[:50],
                C.RED)

        print("  " +
              color(op.ljust(5), clr + C.BOLD) + "  " +
              color(path, C.CYAN) + "  " + extra)

    state._LAST_OUTPUT = json.dumps(diffs, indent=2)
    if _CFG.save_output:
        path = _save(state._LAST_OUTPUT, "json",
                     _CFG.output_dir)
        ok(f"Diff saved → {path}")
        _record_history("Diff", "json",
                        len(state._LAST_OUTPUT), path)

def module_query():
    clear(); banner()
    print_header("JMESPath Query", "Filter and extract JSON")

    if not HAVE_JMESPATH:
        err("jmespath not installed.")
        tip("pip install jmespath")
        return

    raw = _read_input("JSON")
    if raw is None: return

    print()
    nfo("Examples:")
    nfo("  people[?age > `30`].name")
    nfo("  items[*].{id: id, val: value}")
    nfo("  length(items)")
    print()
    expr = _prompt("JMESPath expression")
    if not expr:
        err("No expression entered.")
        return

    success, result = json_query(raw, expr, _CFG.indent)
    if not success:
        err(result); return

    ok("Query successful")
    section("Result")
    _print_preview(result, _CFG.show_preview, "json")
    state._LAST_OUTPUT = result

    if _CFG.save_output:
        path = _save(result, "json", _CFG.output_dir)
        ok(f"Saved → {path}")
        _record_history("Query", "json",
                        len(result), path)

def module_schema():
    clear(); banner()
    print_header("Schema Inspector", "Infer structure from JSON")

    raw = _read_input("JSON")
    if raw is None: return

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        err(f"JSON error: {e}"); return

    schema = infer_schema(data)
    section("Inferred Schema")
    print()
    _print_schema(schema)

    schema_json = json.dumps(schema, indent=2,
                              default=str)
    state._LAST_OUTPUT = schema_json

    if _CFG.save_output:
        path = _save(schema_json, "json",
                     _CFG.output_dir)
        ok(f"\nSchema saved → {path}")
        _record_history("Schema", "json",
                        len(schema_json), path)

def module_encode():
    clear(); banner()
    print_header("Encode / Decode",
                 "Base64 · Hash · URL · Hex")

    ops = [
        ("1",  "Base64 Encode",   "b64enc", C.CYAN),
        ("2",  "Base64 Decode",   "b64dec", C.CYAN),
        ("3",  "MD5 Hash",        "md5",    C.YELLOW),
        ("4",  "SHA-1 Hash",      "sha1",   C.YELLOW),
        ("5",  "SHA-256 Hash",    "sha256", C.YELLOW),
        ("6",  "SHA-512 Hash",    "sha512", C.YELLOW),
        ("7",  "URL Encode",      "urlenc", C.GREEN),
        ("8",  "URL Decode",      "urldec", C.GREEN),
        ("9",  "Hex Encode",      "hexenc", C.MAGENTA),
        ("10", "Hex Decode",      "hexdec", C.MAGENTA),
    ]
    for k, d, _, clr in ops:
        print("  " + color(f"[{k:>2}]", clr) +
              "  " + color(d, C.WHITE))
    print()
    choice = _prompt("Operation", "1")
    op_map = {k: op for k, _, op, _ in ops}
    op = op_map.get(choice)
    if not op:
        err("Invalid choice."); return

    raw = _read_input("data")
    if raw is None: return

    success, result = encode_decode(raw.strip(), op)
    if not success:
        err(result); return

    ok("Done")
    section("Result")
    print("  " + color(result, C.GREEN))
    state._LAST_OUTPUT = result

    if _CFG.save_output:
        path = _save(result, "txt", _CFG.output_dir)
        ok(f"Saved → {path}")
        _record_history("Encode/Decode", op,
                        len(result), path)
