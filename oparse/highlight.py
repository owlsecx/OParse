from __future__ import annotations

import re

from .colours import C, color
from .ui_primitives import nfo

# ═══════════════════════════════════════════════════════════════
# Syntax highlighter
# ═══════════════════════════════════════════════════════════════


def _highlight_json(text: str) -> str:
    """Colorize JSON for terminal output."""
    result = []
    i = 0
    while i < len(text):
        ch = text[i]
        # String
        if ch == '"':
            j = i + 1
            while j < len(text):
                if text[j] == '\\':
                    j += 2
                    continue
                if text[j] == '"':
                    j += 1
                    break
                j += 1
            token = text[i:j]
            # Check if it's a key (followed by :)
            rest = text[j:].lstrip()
            if rest.startswith(":"):
                result.append(color(token, C.CYAN))
            else:
                result.append(color(token, C.GREEN))
            i = j
            continue
        # Number
        if ch in "-0123456789" and (
                not result or
                result[-1][-1] in " \n:,[\t"):
            j = i
            while j < len(text) and text[j] in "0123456789.eE+-":
                j += 1
            result.append(color(text[i:j], C.YELLOW))
            i = j
            continue
        # Booleans / null
        for kw, clr in [
            ("true",  C.MAGENTA),
            ("false", C.MAGENTA),
            ("null",  C.RED),
        ]:
            if text[i:i+len(kw)] == kw:
                result.append(color(kw, clr))
                i += len(kw)
                break
        else:
            result.append(color(ch, C.DIM + C.WHITE)
                          if ch in "{}[],:  " else ch)
            i += 1
    return "".join(result)

def _highlight_xml(text: str) -> str:
    """Minimal XML colorizer."""
    out = re.sub(
        r'(<[^>]+>)',
        lambda m: color(m.group(1), C.CYAN),
        text)
    return out

def _print_preview(content: str,
                   max_lines: int = 80,
                   fmt: str = ""):
    lines  = content.splitlines()
    shown  = lines[:max_lines]
    hl_fn  = (_highlight_json if fmt == "json" else
              _highlight_xml  if fmt == "xml"  else
              None)
    for line in shown:
        display = hl_fn(line) if hl_fn else \
                  color(line, C.DIM + C.WHITE)
        print("  " + display)
    if len(lines) > max_lines:
        nfo(f"… {len(lines) - max_lines} more lines"
            f" — see saved file")
