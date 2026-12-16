from __future__ import annotations

from .colours import C, color
from .deps import HAVE_JMESPATH, HAVE_TOML, HAVE_YAML

# ═══════════════════════════════════════════════════════════════
# Banner
# ═══════════════════════════════════════════════════════════════


def banner():
    print(color(r"""
  ██████╗ ██████╗  █████╗ ██████╗ ███████╗███████╗
 ██╔═══██╗██╔══██╗██╔══██╗██╔══██╗██╔════╝██╔════╝
 ██║   ██║██████╔╝███████║██████╔╝███████╗█████╗  
 ██║   ██║██╔═══╝ ██╔══██║██╔══██╗╚════██║██╔══╝  
 ╚██████╔╝██║     ██║  ██║██║  ██║███████║███████╗
  ╚═════╝ ╚═╝     ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚══════╝
""", C.CYAN))
    print(color("       Owl Data Formatter & Parser", C.MAGENTA + C.BOLD) +
          color("  v1.0", C.CYAN))
    print(color("       JSON · XML · YAML · TOML · CSV · Diff"
                " · Query · Schema", C.WHITE))
    print()
    print("  " + color("Developer: ", C.DIM) +
          color("khaled.s.haddad", C.CYAN) +
          color("   |   Website: ", C.DIM) +
          color("owlsec.org", C.CYAN))

    # Optional dep status
    deps = [
        ("pyyaml",   HAVE_YAML,     "YAML"),
        ("toml",     HAVE_TOML,     "TOML"),
        ("jmespath", HAVE_JMESPATH, "JMESPath"),
    ]
    parts = []
    for pkg, have, lbl in deps:
        clr = C.GREEN if have else C.RED
        parts.append(color(f"{'✔' if have else '✘'} {lbl}", clr))
    print("  " + color("Modules: ", C.DIM) +
          "  ".join(parts))
    print(color("  " + "─" * 64, C.CYAN))
    print()
