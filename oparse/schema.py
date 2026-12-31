from __future__ import annotations

from typing import Any

from .colours import C, color

# ═══════════════════════════════════════════════════════════════
# Schema inspector
# ═══════════════════════════════════════════════════════════════


def infer_schema(obj: Any,
                 path: str = "$") -> dict:
    """Infer a simplified JSON-Schema-like structure."""
    if obj is None:
        return {"type": "null", "path": path}
    if isinstance(obj, bool):
        return {"type": "boolean", "path": path}
    if isinstance(obj, int):
        return {"type": "integer", "path": path}
    if isinstance(obj, float):
        return {"type": "number", "path": path}
    if isinstance(obj, str):
        return {"type": "string",
                "maxLength": len(obj),
                "path": path}
    if isinstance(obj, list):
        schema: dict = {"type":  "array",
                        "path":  path,
                        "count": len(obj)}
        if obj:
            # Infer items from first element
            schema["items"] = infer_schema(
                obj[0], path + "[*]")
        return schema
    if isinstance(obj, dict):
        props = {k: infer_schema(v, f"{path}.{k}")
                 for k, v in obj.items()}
        return {"type":       "object",
                "path":       path,
                "required":   list(obj.keys()),
                "properties": props}
    return {"type": type(obj).__name__, "path": path}

def _print_schema(schema: dict,
                  depth: int = 0):
    indent_str = "  " * depth
    t = schema.get("type", "?")
    p = schema.get("path", "")
    clr = {
        "object":  C.CYAN,
        "array":   C.MAGENTA,
        "string":  C.GREEN,
        "integer": C.YELLOW,
        "number":  C.YELLOW,
        "boolean": C.BLUE,
        "null":    C.RED,
    }.get(t, C.WHITE)

    label = color(p, C.DIM) + "  " + color(t, clr)
    if t == "string" and "maxLength" in schema:
        label += color(f"  (maxLen={schema['maxLength']})",
                       C.GREY)
    if t == "array" and "count" in schema:
        label += color(f"  [{schema['count']} items]",
                       C.GREY)
    print(f"  {indent_str}{label}")

    if t == "object":
        for sub in schema.get("properties", {}).values():
            _print_schema(sub, depth + 1)
    elif t == "array" and "items" in schema:
        _print_schema(schema["items"], depth + 1)
