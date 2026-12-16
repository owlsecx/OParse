from __future__ import annotations

from datetime import datetime
from typing import Any, List, Tuple
import os

from .colours import C, _pad, color

# ═══════════════════════════════════════════════════════════════
# UI primitives
# ═══════════════════════════════════════════════════════════════


def clear():
    os.system("cls" if os.name == "nt" else "clear")

def pause():
    input(color("\n  [↩]  Press Enter to continue …", C.YELLOW))

def now_str()     -> str: return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
def ts_compact()  -> str: return datetime.now().strftime("%Y%m%d_%H%M%S")

def print_header(title: str, sub: str = ""):
    w = 68
    print()
    print(color("╔" + "═" * w + "╗", C.CYAN))
    inner = f"  {title}"
    if sub:
        inner += f"  {color('·', C.DIM)}  {color(sub, C.DIM)}"
    print(color("║", C.CYAN) +
          _pad(inner, w) + color("║", C.CYAN))
    print(color("╚" + "═" * w + "╝", C.CYAN))
    print()

def section(title: str):
    print()
    print(color("  ┌─ ", C.CYAN) +
          color(title, C.YELLOW + C.BOLD))

def row(key: str, val: Any,
        width: int = 24, val_color: str = ""):
    vc  = val_color or C.WHITE
    pad = width - len(str(key))
    print("  " + color("│", C.CYAN) + "  " +
          color(str(key) + ":" + " " * max(pad, 1), C.TEAL) +
          color(str(val), vc))

def ok(msg:  str): print("  " + color("✔", C.GREEN)  + "  " + color(msg, C.WHITE))
def err(msg: str): print("  " + color("✘", C.RED)    + "  " + color(msg, C.RED))
def warn(msg:str): print("  " + color("!", C.ORANGE)  + "  " + color(msg, C.YELLOW))
def nfo(msg: str): print("  " + color("·", C.CYAN)   + "  " + color(msg, C.DIM + C.WHITE))
def tip(msg: str): print("  " + color("→", C.MAGENTA) + "  " + color(msg, C.DIM + C.WHITE))

def _prompt(label: str, default: str = "") -> str:
    hint = color(f" [{default}]", C.DIM) if default else ""
    val  = input(color("  [»] ", C.YELLOW) +
                 color(label, C.WHITE) + hint +
                 color(": ", C.WHITE)).strip()
    return val if val else default

def _prompt_int(label: str, default: int) -> int:
    raw = _prompt(label, str(default))
    try:    return max(0, int(raw))
    except: return default

def _prompt_bool(label: str, default: bool = False) -> bool:
    d   = "Y/n" if default else "y/N"
    raw = input(color("  [»] ", C.YELLOW) +
                color(f"{label} ", C.WHITE) +
                color(f"[{d}]: ", C.DIM)).strip().lower()
    if not raw: return default
    return raw in ("y", "yes", "1", "true")

def _prompt_choice(label: str,
                   choices: List[Tuple[str, str, str]],
                   default: str = "") -> str:
    """Present a numbered/keyed list, return chosen key."""
    print()
    for key, desc, clr in choices:
        print("  " + color(f"[{key}]", clr) +
              "  " + color(desc, C.WHITE))
    print()
    return _prompt(label, default).upper()
