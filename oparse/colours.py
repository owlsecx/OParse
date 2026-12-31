from __future__ import annotations

import re
import sys

# ═══════════════════════════════════════════════════════════════
# Terminal colours
# ═══════════════════════════════════════════════════════════════


class C:
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    BOLD    = "\033[1m"
    RESET   = "\033[0m"
    MAGENTA = "\033[95m"
    BLUE    = "\033[94m"
    DIM     = "\033[2m"
    ORANGE  = "\033[38;5;208m"
    PINK    = "\033[38;5;205m"
    TEAL    = "\033[38;5;37m"
    GREY    = "\033[38;5;242m"
    UNDER   = "\033[4m"

# Detect Windows — disable ANSI if not supported
if sys.platform == "win32":
    try:
        import ctypes
        ctypes.windll.kernel32.SetConsoleMode(
            ctypes.windll.kernel32.GetStdHandle(-11), 7)
    except Exception:
        for attr in vars(C):
            if not attr.startswith("_"):
                setattr(C, attr, "")

_STRIP_RE = re.compile(r'\033\[[0-9;]*m')

def color(text: str, *clrs: str) -> str:
    return "".join(clrs) + str(text) + C.RESET

def strip_ansi(s: str) -> str:
    return _STRIP_RE.sub("", s)

def _pad(text: str, width: int) -> str:
    """Pad to visible width (ignoring ANSI escape codes)."""
    visible = len(strip_ansi(text))
    return text + " " * max(width - visible, 0)
