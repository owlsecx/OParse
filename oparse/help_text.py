from __future__ import annotations

from .colours import C, color, strip_ansi

# ═══════════════════════════════════════════════════════════════
# Help & usage
# ═══════════════════════════════════════════════════════════════


def show_help():
    W = 64
    def hdr(t):
        print(color("║", C.CYAN) +
              color(f"  ┌─ {t}", C.YELLOW) +
              " " * max(W - 5 - len(t), 0) +
              color("║", C.CYAN))
    def ln(t):
        raw  = strip_ansi(t)
        pad  = W - 4 - len(raw)
        print(color("║", C.CYAN) + "  │  " + t +
              " " * max(pad, 0) + color("║", C.CYAN))
    def bl():
        print(color("║", C.CYAN) +
              " " * W + color("║", C.CYAN))

    print()
    print(color("╔" + "═" * W + "╗", C.CYAN))
    print(color("║", C.CYAN) +
          color("            OParse v1.0  —  Help & Usage", C.BOLD + C.WHITE) +
          " " * (W - 42) + color("║", C.CYAN))
    print(color("╠" + "═" * W + "╣", C.CYAN))
    bl()

    hdr("MODES")
    for k, d in [
        (" 1", "Format / Validate   — pretty-print + validate"),
        (" 2", "JSON → XML          — convert JSON to XML"),
        (" 3", "XML  → JSON         — convert XML to JSON"),
        (" 4", "JSON → YAML         — requires pyyaml"),
        (" 5", "YAML → JSON         — requires pyyaml"),
        (" 6", "JSON → TOML         — requires toml"),
        (" 7", "TOML → JSON         — requires toml"),
        (" 8", "JSON ↔ CSV          — bidirectional"),
        (" 9", "Minify              — compress JSON or XML"),
        ("10", "Diff                — deep compare two objects"),
        ("11", "Query (JMESPath)    — filter/extract JSON"),
        ("12", "Schema Inspector    — infer JSON schema"),
        ("13", "Encode / Decode     — Base64 + hash"),
        ("14", "Batch Convert       — transform a folder"),
        ("15", "History             — recent operations"),
        ("16", "Settings            — configure OParse"),
    ]:
        ln(color(f"[{k}]", C.CYAN) + "  " + color(d, C.WHITE))
    bl()

    hdr("INPUT SOURCES")
    for d in [
        "F — Load from file (.json .xml .yaml .toml .csv)",
        "P — Paste inline (end with '---' on its own line)",
        "C — Use last result (pipeline operations)",
    ]:
        ln(color(d, C.DIM + C.WHITE))
    bl()

    hdr("OUTPUT")
    for d in [
        "oparse_<ts>.<ext>       — single conversion",
        "oparse_batch_<ts>.csv   — batch summary",
        "Config: ~/.oparse_config.json",
    ]:
        ln(color(d, C.DIM + C.WHITE))
    bl()

    hdr("TIPS")
    for d in [
        "Chain ops: convert JSON→YAML, then choose [C] for next op",
        "JMESPath:  people[?age > `30`].name",
        "Install:   pip install pyyaml toml jmespath",
    ]:
        ln(color(d, C.DIM + C.WHITE))
    bl()
    print(color("╚" + "═" * W + "╝", C.CYAN))
    print()
