from __future__ import annotations

import argparse
import json
import sys

from .config import _CFG, safe_read_file
from .io_helpers import _save
from .transforms import json_flatten, keypath_get, parse_ndjson

# ═══════════════════════════════════════════════════════════════
# Command-line interface
# ═══════════════════════════════════════════════════════════════


def _cli_main(argv=None):
    """Non-interactive CLI for scripting / --help tests."""
    p = argparse.ArgumentParser(prog="OParse", description="OParse v2.0.0 — Data Formatter & Parser")
    p.add_argument("--version", action="version", version="OParse v2.0.0")
    p.add_argument("--flatten", metavar="FILE", help="Flatten JSON file to dotted keys")
    p.add_argument("--ndjson", metavar="FILE", help="Parse NDJSON file to JSON array")
    p.add_argument("--keypath", nargs=2, metavar=("FILE", "PATH"), help="Extract keypath from JSON file")
    p.add_argument("--output", "-o", default="oparse_results", help="Output directory")
    args = p.parse_args(argv)
    if not any([args.flatten, args.ndjson, args.keypath]):
        return False
    global _CFG
    _CFG.output_dir = args.output
    if args.flatten:
        raw = safe_read_file(args.flatten)
        data = json.loads(raw)
        result = json.dumps(json_flatten(data), indent=2, ensure_ascii=False)
        path = _save(result, "json", args.output)
        print(path)
    elif args.ndjson:
        raw = safe_read_file(args.ndjson)
        ok_b, result = parse_ndjson(raw)
        if not ok_b:
            print(result, file=sys.stderr); sys.exit(1)
        path = _save(result, "json", args.output)
        print(path)
    elif args.keypath:
        raw = safe_read_file(args.keypath[0])
        data = json.loads(raw)
        missing = object()
        val = keypath_get(data, args.keypath[1], missing)
        if val is missing:
            raise ValueError(f"no such key: {args.keypath[1]}")
        print(json.dumps(val, indent=2, ensure_ascii=False))
    return True
