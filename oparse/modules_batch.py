from __future__ import annotations

from pathlib import Path
import csv
import os

from .banner import banner
from .colours import C, _pad, color
from .config import _CFG, _HISTORY
from .conversions import json_to_csv, json_to_xml, json_to_yaml, xml_to_json, yaml_to_json
from .detect import _detect_format
from .io_helpers import _record_history, _save
from .json_engine import json_format, json_minify
from .ui_primitives import _prompt, _prompt_bool, _prompt_int, clear, err, nfo, ok, print_header, row, section, ts_compact, warn
from .xml_engine import xml_format, xml_minify
from . import config as state

# ═══════════════════════════════════════════════════════════════
# Interactive modules — batch / history / settings
# ═══════════════════════════════════════════════════════════════


def module_batch():
    clear(); banner()
    print_header("Batch Convert", "Transform all files in a folder")

    folder = _prompt("Folder path")
    if not folder or not os.path.isdir(folder):
        err("Directory not found."); return

    ops = [
        ("1", "Format/Validate"),
        ("2", "JSON → XML"),
        ("3", "XML → JSON"),
        ("4", "JSON → YAML"),
        ("5", "YAML → JSON"),
        ("6", "JSON → CSV"),
        ("7", "Minify"),
    ]
    for num, desc in ops:
        print("  " + color(f"[{num}]", C.CYAN) +
              "  " + color(desc, C.WHITE))
    print()
    op = _prompt("Operation", "1")

    exts_map = {
        "1": (".json", ".xml", ".yaml", ".yml"),
        "2": (".json",),
        "3": (".xml",),
        "4": (".json",),
        "5": (".yaml", ".yml"),
        "6": (".json",),
        "7": (".json", ".xml"),
    }
    exts  = exts_map.get(op, (".json",))
    files = [os.path.join(folder, f)
             for f in sorted(os.listdir(folder))
             if f.lower().endswith(exts)]

    if not files:
        warn(f"No matching files in {folder}")
        return

    nfo(f"Found {len(files)} file(s) — processing …")
    print()
    cfg  = _CFG
    rows = []

    for fp in files:
        fname   = os.path.basename(fp)
        status  = "ERROR"
        result  = ""
        out_ext = "txt"
        success = False

        try:
            raw = Path(fp).read_text(
                encoding="utf-8", errors="ignore")
            fmt = _detect_format(raw)

            if op == "1":
                if fmt == "json":
                    success, result = json_format(
                        raw, cfg.indent,
                        cfg.ensure_ascii, cfg.sort_keys)
                    out_ext = "json"
                elif fmt == "xml":
                    success, result = xml_format(raw)
                    out_ext = "xml"
                else:
                    success, result = yaml_to_json(
                        raw, cfg.indent)
                    out_ext = "json"
            elif op == "2":
                success, result = json_to_xml(
                    raw, cfg.xml_root_tag,
                    cfg.xml_item_tag)
                out_ext = "xml"
            elif op == "3":
                success, result = xml_to_json(
                    raw, cfg.indent)
                out_ext = "json"
            elif op == "4":
                success, result = json_to_yaml(raw)
                out_ext = "yaml"
            elif op == "5":
                success, result = yaml_to_json(
                    raw, cfg.indent)
                out_ext = "json"
            elif op == "6":
                success, result = json_to_csv(raw)
                out_ext = "csv"
            elif op == "7":
                if fmt == "json":
                    success, result = json_minify(raw)
                    out_ext = "json"
                else:
                    success, result = xml_minify(raw)
                    out_ext = "xml"

            if success:
                status   = "OK"
                out_path = _save(result, out_ext,
                                 cfg.output_dir)
                ok(f"{fname:<42} → "
                   f"{os.path.basename(out_path)}")
            else:
                err(f"{fname:<42}   {result[:50]}")

        except Exception as e:
            result = str(e)
            err(f"{fname:<42}   FATAL: {e}")

        rows.append({
            "file":   fname,
            "status": status,
            "size":   os.path.getsize(fp),
            "error":  "" if success else result[:120],
        })

    # CSV summary
    os.makedirs(cfg.output_dir, exist_ok=True)
    csv_path = os.path.join(
        cfg.output_dir,
        f"oparse_batch_{ts_compact()}.csv")
    with open(csv_path, "w", newline="",
              encoding="utf-8") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["file","status","size","error"])
        w.writeheader()
        w.writerows(rows)

    ok_c  = sum(1 for r in rows if r["status"] == "OK")
    err_c = len(rows) - ok_c
    section("Batch Summary")
    row("Total",   len(rows))
    row("Success", ok_c,  val_color=C.GREEN)
    row("Errors",  err_c, val_color=C.RED if err_c else C.DIM)
    ok(f"CSV summary → {csv_path}")
    _record_history("Batch", f"op={op}",
                    ok_c, csv_path)

def module_history():
    clear(); banner()
    print_header("Operation History",
                 "Recent conversions this session")
    print()
    if not _HISTORY:
        nfo("No operations performed yet.")
        return

    col_widths = [20, 16, 10, 8, 0]
    hdr_row = [
        color("TIMESTAMP",   C.YELLOW),
        color("OPERATION",   C.YELLOW),
        color("FORMAT",      C.YELLOW),
        color("SIZE",        C.YELLOW),
        color("OUTPUT PATH", C.YELLOW),
    ]
    print("  " + "  ".join(
        _pad(h, col_widths[i])
        for i, h in enumerate(hdr_row)))
    print("  " + color("─" * 72, C.DIM))

    for rec in reversed(_HISTORY[-30:]):
        fields = [
            rec.get("ts",   ""),
            rec.get("op",   ""),
            rec.get("fmt",  ""),
            f"{rec.get('size', 0):,}",
            rec.get("path", ""),
        ]
        line = "  "
        for i, f in enumerate(fields):
            clr = [C.DIM, C.CYAN, C.MAGENTA,
                   C.YELLOW, C.DIM][i]
            w   = col_widths[i] if i < len(col_widths) - 1 \
                  else 0
            cell = color(str(f)[:w] if w else str(f),
                         clr)
            line += _pad(cell, w) + "  "
        print(line)

def module_settings():
    clear(); banner()
    print_header("Settings")
    print()
    cfg = _CFG

    section("Current Configuration")
    entries = [
        ("indent",         cfg.indent),
        ("output_dir",     cfg.output_dir),
        ("save_output",    cfg.save_output),
        ("ensure_ascii",   cfg.ensure_ascii),
        ("sort_keys",      cfg.sort_keys),
        ("xml_root_tag",   cfg.xml_root_tag),
        ("xml_item_tag",   cfg.xml_item_tag),
        ("show_preview",   cfg.show_preview),
        ("csv_delimiter",  cfg.csv_delimiter),
        ("auto_detect",    cfg.auto_detect),
    ]
    for k, v in entries:
        vc = C.GREEN if v is True else \
             C.RED   if v is False else C.WHITE
        row(k, v, val_color=vc)

    print()
    if not _prompt_bool("Edit settings?"):
        return

    cfg.indent       = _prompt_int(
        "Indent spaces", cfg.indent)
    cfg.output_dir   = _prompt(
        "Output directory", cfg.output_dir)
    cfg.save_output  = _prompt_bool(
        "Save output to file?", cfg.save_output)
    cfg.ensure_ascii = _prompt_bool(
        "Ensure ASCII encoding?", cfg.ensure_ascii)
    cfg.sort_keys    = _prompt_bool(
        "Sort JSON keys?", cfg.sort_keys)
    cfg.xml_root_tag = _prompt(
        "XML root tag", cfg.xml_root_tag)
    cfg.xml_item_tag = _prompt(
        "XML list item tag", cfg.xml_item_tag)
    cfg.show_preview = _prompt_int(
        "Preview lines", cfg.show_preview)
    cfg.csv_delimiter= _prompt(
        "CSV delimiter", cfg.csv_delimiter)
    cfg.auto_detect  = _prompt_bool(
        "Auto-detect format?", cfg.auto_detect)

    cfg.save()
    print()
    ok("Settings saved to ~/.oparse_config.json")
