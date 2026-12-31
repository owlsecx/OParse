from __future__ import annotations

import sys

from .banner import banner
from .colours import C, color
from .help_text import show_help
from .modules_analyze import module_diff, module_encode, module_query, module_schema
from .modules_batch import module_batch, module_history, module_settings
from .modules_convert import module_csv_convert, module_format_validate, module_json_to_toml, module_json_to_xml, module_json_to_yaml, module_minify, module_toml_to_json, module_xml_to_json, module_yaml_to_json
from .modules_transform import module_flatten, module_keypath, module_ndjson
from .ui_primitives import clear, err, now_str, pause

# ═══════════════════════════════════════════════════════════════
# Main menu
# ═══════════════════════════════════════════════════════════════


MENU_ITEMS = [
    (" 1", "Format / Validate  ",
     "JSON · XML · YAML · TOML",       C.GREEN),
    (" 2", "JSON → XML         ",
     "Convert JSON to pretty XML",      C.CYAN),
    (" 3", "XML  → JSON        ",
     "Convert XML to JSON",             C.YELLOW),
    (" 4", "JSON → YAML        ",
     "Requires pyyaml",                 C.MAGENTA),
    (" 5", "YAML → JSON        ",
     "Requires pyyaml",                 C.BLUE),
    (" 6", "JSON → TOML        ",
     "Requires toml",                   C.ORANGE),
    (" 7", "TOML → JSON        ",
     "Requires toml",                   C.ORANGE),
    (" 8", "JSON ↔ CSV         ",
     "Bidirectional conversion",        C.TEAL),
    (" 9", "Minify             ",
     "Compress JSON or XML",            C.PINK),
    ("10", "Diff               ",
     "Deep compare two JSON objects",   C.RED),
    ("11", "Query (JMESPath)   ",
     "Filter/extract from JSON",        C.CYAN),
    ("12", "Schema Inspector   ",
     "Infer JSON schema",               C.MAGENTA),
    ("13", "Encode / Decode    ",
     "Base64 · Hash · URL · Hex",       C.BLUE),
    ("14", "Batch Convert      ",
     "Transform all files in folder",   C.DIM + C.WHITE),
    ("15", "History            ",
     "Recent operations (session)",     C.DIM + C.WHITE),
    ("16", "Settings           ",
     "Configure OParse",                C.DIM + C.WHITE),
    ("17", "Flatten / Unflatten",
     "Dotted-key JSON transform",       C.GREEN),
    ("18", "NDJSON Tools       ",
     "Parse / emit newline-JSON",       C.CYAN),
    ("19", "KeyPath / Pointer  ",
     "a.b.0 or RFC6901 /a/b",           C.MAGENTA),
]

MODULE_MAP = {
    "1":  module_format_validate,
    "2":  module_json_to_xml,
    "3":  module_xml_to_json,
    "4":  module_json_to_yaml,
    "5":  module_yaml_to_json,
    "6":  module_json_to_toml,
    "7":  module_toml_to_json,
    "8":  module_csv_convert,
    "9":  module_minify,
    "10": module_diff,
    "11": module_query,
    "12": module_schema,
    "13": module_encode,
    "14": module_batch,
    "15": module_history,
    "16": module_settings,
    "17": module_flatten,
    "18": module_ndjson,
    "19": module_keypath,
}

def main_menu():
    while True:
        clear()
        banner()
        print(color("  " + now_str(), C.DIM))
        print()

        for num, name, desc, clr in MENU_ITEMS:
            print("  " + color(f"[{num}]", clr) +
                  "  " +
                  color(name, C.WHITE) +
                  color("— " + desc, C.DIM))

        print()
        print("  " + color("[H]", C.YELLOW) +
              "  " + color("Help           ", C.WHITE) +
              color("— All modes, tips, shortcuts", C.DIM))
        print("  " + color("[0]", C.RED) +
              "  " + color("Exit", C.WHITE))
        print()
        print(color("  " + "─" * 64, C.CYAN))

        choice = input(
            color("\n  [»] Select option: ",
                  C.YELLOW)).strip().upper()

        if choice == "0":
            print(color(
                "\n  [✔]  Goodbye — owlsec.org  🦉\n",
                C.GREEN))
            sys.exit(0)
        elif choice == "H":
            clear(); banner(); show_help(); pause()
        elif choice in MODULE_MAP:
            MODULE_MAP[choice]()
            pause()
        else:
            err("Invalid option.")
            pause()
