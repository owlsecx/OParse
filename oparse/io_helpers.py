from __future__ import annotations

from typing import Optional
import os
import re

from .colours import C, color
from .config import _HISTORY, safe_join, safe_out_dir, safe_read_file
from .ui_primitives import _prompt, err, nfo, now_str, ts_compact, warn
from . import config as state

# ═══════════════════════════════════════════════════════════════
# Input / output helpers
# ═══════════════════════════════════════════════════════════════


def _save(content: str, ext: str,
          out_dir: str) -> str:
    base = safe_out_dir(out_dir)
    ext = re.sub(r"[^A-Za-z0-9._-]", "", ext) or "txt"
    path = safe_join(base, f"oparse_{ts_compact()}.{ext}")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return str(path)

def _read_input(label: str = "data") -> Optional[str]:
    print()
    choices = [
        ("F", "Load from file", C.CYAN),
        ("P", "Paste inline",   C.GREEN),
    ]
    if state._LAST_OUTPUT:
        choices.append(("C", "Use last result",C.MAGENTA))

    for k, d, clr in choices:
        print("  " + color(f"[{k}]", clr) +
              "  " + color(d, C.WHITE))
    print()
    src = input(
        color("  [»] Source ", C.YELLOW) +
        color(f"[{'F/P/C' if state._LAST_OUTPUT else 'F/P'}]: ",
              C.DIM)).strip().upper()

    if src == "C":
        if state._LAST_OUTPUT:
            nfo("Using last result as input.")
            return state._LAST_OUTPUT
        warn("No previous result available.")
        return None

    if src == "F":
        path = _prompt(f"Path to {label} file")
        if not path or not os.path.isfile(path):
            err("File not found.")
            return None
        try:
            return safe_read_file(path)
        except Exception as e:
            err(f"Cannot read file: {e}")
            return None

    # Paste
    nfo("Paste below — end with a line containing only '---':")
    lines = []
    while True:
        try:
            line = input(color("  > ", C.DIM))
        except EOFError:
            break
        if line.strip() == "---":
            break
        lines.append(line)
    raw = "\n".join(lines).strip()
    if not raw:
        err("No data provided.")
        return None
    return raw

def _record_history(op: str, fmt: str,
                    size: int, path: str = ""):
    _HISTORY.append({
        "ts":   now_str(),
        "op":   op,
        "fmt":  fmt,
        "size": size,
        "path": path,
    })
