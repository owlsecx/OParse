from __future__ import annotations

from typing import Tuple
import base64
import hashlib
import urllib.parse

# ═══════════════════════════════════════════════════════════════
# Encode / decode
# ═══════════════════════════════════════════════════════════════


def encode_decode(raw: str,
                  op: str) -> Tuple[bool, str]:
    """
    op: b64enc, b64dec, md5, sha1, sha256, sha512,
        urlenc, urldec, hexenc, hexdec
    """
    try:
        if op == "b64enc":
            return True, base64.b64encode(
                raw.encode()).decode()
        if op == "b64dec":
            return True, base64.b64decode(
                raw.encode()).decode("utf-8",
                                    errors="replace")
        if op in ("md5", "sha1", "sha256", "sha512"):
            h = hashlib.new(op)
            h.update(raw.encode())
            return True, h.hexdigest()
        if op == "urlenc":
            import urllib.parse
            return True, urllib.parse.quote(
                raw, safe="")
        if op == "urldec":
            import urllib.parse
            return True, urllib.parse.unquote(raw)
        if op == "hexenc":
            return True, raw.encode().hex()
        if op == "hexdec":
            return True, bytes.fromhex(raw).decode(
                "utf-8", errors="replace")
        return False, f"Unknown operation: {op}"
    except Exception as e:
        return False, f"Error: {e}"
