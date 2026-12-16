from __future__ import annotations

from pathlib import Path
from typing import List, Optional
import json
import os

# ═══════════════════════════════════════════════════════════════
# Configuration & path safety
# ═══════════════════════════════════════════════════════════════


CONFIG_FILE = Path.home() / ".oparse_config.json"

# ─── PATH SAFETY (v2) ──────────────────────────────────────────────────────
def safe_out_dir(path: str) -> Path:
    p = Path(path).expanduser().resolve()
    p.mkdir(parents=True, exist_ok=True)
    return p

def safe_join(base: Path, name: str) -> Path:
    clean = Path(str(name)).name
    if not clean or clean in (".", ".."):
        raise ValueError(f"Unsafe filename: {name!r}")
    out = (base / clean).resolve()
    base_r = base.resolve()
    if out != base_r and not str(out).startswith(str(base_r) + os.sep):
        raise ValueError("Path escape blocked")
    return out

def safe_read_file(path: str, max_bytes: int = 50 * 1024 * 1024) -> str:
    p = Path(path).expanduser().resolve()
    if not p.is_file():
        raise FileNotFoundError(f"Not a file: {p}")
    size = p.stat().st_size
    if size > max_bytes:
        raise ValueError(f"File too large ({size} > {max_bytes})")
    return p.read_text(encoding="utf-8", errors="ignore")


class OParseConfig:
    def __init__(self):
        self.indent:        int  = 2
        self.output_dir:    str  = "oparse_results"
        self.save_output:   bool = True
        self.ensure_ascii:  bool = False
        self.xml_root_tag:  str  = "root"
        self.xml_item_tag:  str  = "item"
        self.show_preview:  int  = 80
        self.sort_keys:     bool = False
        self.csv_delimiter: str  = ","
        self.auto_detect:   bool = True
        self.color_output:  bool = True

    def to_dict(self) -> dict:
        return {k: v for k, v in self.__dict__.items()}

    def from_dict(self, d: dict):
        for k, v in d.items():
            if hasattr(self, k):
                setattr(self, k, v)

    def save(self):
        try:
            CONFIG_FILE.write_text(
                json.dumps(self.to_dict(), indent=2),
                encoding="utf-8")
        except Exception:
            pass

    def load(self):
        try:
            if CONFIG_FILE.exists():
                self.from_dict(
                    json.loads(
                        CONFIG_FILE.read_text("utf-8")))
        except Exception:
            pass


_CFG          = OParseConfig()
_CFG.load()
_LAST_OUTPUT: Optional[str] = None
_HISTORY:     List[dict]    = []   # {ts, op, fmt, size, path}
