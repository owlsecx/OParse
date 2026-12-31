from __future__ import annotations

from .banner import banner
from .colours import C, color
from .config import _CFG
from .conversions import csv_to_json, json_to_csv, json_to_toml, json_to_xml, json_to_yaml, toml_to_json, xml_to_json, yaml_to_json
from .detect import _detect_format
from .highlight import _print_preview
from .io_helpers import _read_input, _record_history, _save
from .json_engine import json_format, json_minify, json_validate
from .ui_primitives import _prompt, clear, err, nfo, ok, print_header, section
from .xml_engine import xml_format, xml_minify, xml_validate
from . import config as state

# ═══════════════════════════════════════════════════════════════
# Interactive modules — convert
# ═══════════════════════════════════════════════════════════════


def module_format_validate():
    clear(); banner()
    print_header("Format / Validate",
                 "JSON · XML · YAML · TOML")

    raw = _read_input()
    if raw is None: return

    fmt = _detect_format(raw) if _CFG.auto_detect \
          else _prompt("Format [json/xml/yaml/toml]",
                       "json")
    nfo(f"Detected: {fmt.upper()}")
    print()

    cfg = _CFG
    result = ""
    success = False

    if fmt == "json":
        vok, vmsg = json_validate(raw)
        (ok if vok else err)(vmsg)
        if not vok: return
        success, result = json_format(
            raw, cfg.indent,
            cfg.ensure_ascii, cfg.sort_keys)
    elif fmt == "xml":
        vok, vmsg = xml_validate(raw)
        (ok if vok else err)(vmsg)
        if not vok: return
        success, result = xml_format(raw)
    elif fmt == "toml":
        success, result = toml_to_json(raw, cfg.indent)
        if success:
            ok("Valid TOML — showing as JSON")
        else:
            err(result); return
    else:  # yaml
        success, result = yaml_to_json(raw, cfg.indent)
        if success:
            ok("Valid YAML")
            yaml_ok, yr = json_to_yaml(result)
            if yaml_ok:
                result = yr; fmt = "yaml"
        else:
            err(result); return

    section("Formatted Output")
    _print_preview(result, cfg.show_preview, fmt)
    state._LAST_OUTPUT = result

    if cfg.save_output:
        ext  = {"json":"json","xml":"xml",
                "yaml":"yaml","toml":"toml"}.get(fmt,"txt")
        path = _save(result, ext, cfg.output_dir)
        ok(f"Saved → {path}")
        _record_history("Format/Validate", fmt,
                        len(result), path)

def module_json_to_xml():
    clear(); banner()
    print_header("JSON → XML")

    raw = _read_input("JSON")
    if raw is None: return

    cfg     = _CFG
    success, result = json_to_xml(
        raw, cfg.xml_root_tag, cfg.xml_item_tag)
    if not success:
        err(result); return

    ok("Conversion successful")
    section("XML Output")
    _print_preview(result, cfg.show_preview, "xml")
    state._LAST_OUTPUT = result

    if cfg.save_output:
        path = _save(result, "xml", cfg.output_dir)
        ok(f"Saved → {path}")
        _record_history("JSON→XML", "xml",
                        len(result), path)

def module_xml_to_json():
    clear(); banner()
    print_header("XML → JSON")

    raw = _read_input("XML")
    if raw is None: return

    cfg     = _CFG
    success, result = xml_to_json(
        raw, cfg.indent, cfg.sort_keys)
    if not success:
        err(result); return

    ok("Conversion successful")
    section("JSON Output")
    _print_preview(result, cfg.show_preview, "json")
    state._LAST_OUTPUT = result

    if cfg.save_output:
        path = _save(result, "json", cfg.output_dir)
        ok(f"Saved → {path}")
        _record_history("XML→JSON", "json",
                        len(result), path)

def module_json_to_yaml():
    clear(); banner()
    print_header("JSON → YAML")

    raw = _read_input("JSON")
    if raw is None: return

    success, result = json_to_yaml(raw)
    if not success:
        err(result); return

    ok("Conversion successful")
    section("YAML Output")
    _print_preview(result, _CFG.show_preview, "yaml")
    state._LAST_OUTPUT = result

    if _CFG.save_output:
        path = _save(result, "yaml", _CFG.output_dir)
        ok(f"Saved → {path}")
        _record_history("JSON→YAML", "yaml",
                        len(result), path)

def module_yaml_to_json():
    clear(); banner()
    print_header("YAML → JSON")

    raw = _read_input("YAML")
    if raw is None: return

    success, result = yaml_to_json(
        raw, _CFG.indent, _CFG.sort_keys)
    if not success:
        err(result); return

    ok("Conversion successful")
    section("JSON Output")
    _print_preview(result, _CFG.show_preview, "json")
    state._LAST_OUTPUT = result

    if _CFG.save_output:
        path = _save(result, "json", _CFG.output_dir)
        ok(f"Saved → {path}")
        _record_history("YAML→JSON", "json",
                        len(result), path)

def module_json_to_toml():
    clear(); banner()
    print_header("JSON → TOML")

    raw = _read_input("JSON")
    if raw is None: return

    success, result = json_to_toml(raw)
    if not success:
        err(result); return

    ok("Conversion successful")
    section("TOML Output")
    _print_preview(result, _CFG.show_preview, "toml")
    state._LAST_OUTPUT = result

    if _CFG.save_output:
        path = _save(result, "toml", _CFG.output_dir)
        ok(f"Saved → {path}")
        _record_history("JSON→TOML", "toml",
                        len(result), path)

def module_toml_to_json():
    clear(); banner()
    print_header("TOML → JSON")

    raw = _read_input("TOML")
    if raw is None: return

    success, result = toml_to_json(raw, _CFG.indent)
    if not success:
        err(result); return

    ok("Conversion successful")
    section("JSON Output")
    _print_preview(result, _CFG.show_preview, "json")
    state._LAST_OUTPUT = result

    if _CFG.save_output:
        path = _save(result, "json", _CFG.output_dir)
        ok(f"Saved → {path}")
        _record_history("TOML→JSON", "json",
                        len(result), path)

def module_csv_convert():
    clear(); banner()
    print_header("JSON ↔ CSV")
    print()

    for k, d, clr in [
        ("1", "JSON → CSV", C.CYAN),
        ("2", "CSV  → JSON", C.GREEN),
    ]:
        print("  " + color(f"[{k}]", clr) +
              "  " + color(d, C.WHITE))
    print()
    direction = _prompt("Direction", "1")

    if direction == "1":
        raw = _read_input("JSON")
        if raw is None: return
        success, result = json_to_csv(raw)
        ext = "csv"
        label = "CSV Output"
    else:
        raw = _read_input("CSV")
        if raw is None: return
        success, result = csv_to_json(
            raw, _CFG.csv_delimiter, _CFG.indent)
        ext = "json"
        label = "JSON Output"

    if not success:
        err(result); return

    ok("Conversion successful")
    section(label)
    _print_preview(result, _CFG.show_preview,
                   ext if ext == "json" else "")
    state._LAST_OUTPUT = result

    if _CFG.save_output:
        path = _save(result, ext, _CFG.output_dir)
        ok(f"Saved → {path}")
        _record_history(f"CSV↔JSON", ext,
                        len(result), path)

def module_minify():
    clear(); banner()
    print_header("Minify", "JSON · XML")

    raw = _read_input()
    if raw is None: return

    fmt = _detect_format(raw)
    nfo(f"Detected: {fmt.upper()}")

    if fmt == "json":
        success, result = json_minify(raw)
    elif fmt == "xml":
        success, result = xml_minify(raw)
    else:
        err("Minify supports JSON and XML only.")
        return

    if not success:
        err(result); return

    orig = len(raw.encode())
    comp = len(result.encode())
    ratio = (1 - comp / max(orig, 1)) * 100
    ok(f"Minified  {orig:,} → {comp:,} bytes"
       f"  ({ratio:.1f}% reduction)")
    print()
    print("  " + color(result[:240],
                       C.DIM + C.WHITE))
    if len(result) > 240:
        nfo(f"… {len(result) - 240} more chars"
            f" — see saved file")
    state._LAST_OUTPUT = result

    if _CFG.save_output:
        ext  = "json" if fmt == "json" else "xml"
        path = _save(result, ext, _CFG.output_dir)
        ok(f"Saved → {path}")
        _record_history("Minify", fmt,
                        len(result), path)
