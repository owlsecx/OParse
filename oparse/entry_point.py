from __future__ import annotations

from .interrupt import single_interrupt
import sys

from .colours import C, color
from .cli import _cli_main
from .menu import main_menu


def main():
    single_interrupt()
    try:
        if len(sys.argv) > 1:
            try:
                if _cli_main():
                    sys.exit(0)
            except (OSError, ValueError, LookupError) as e:
                print(f"[ERROR] {e}", file=sys.stderr)
                sys.exit(1)
        main_menu()
    except (KeyboardInterrupt, EOFError):
        print(color(
            "\n\n  [✔]  Terminated"
            " — owlsec.org  🦉\n", C.YELLOW))
    except SystemExit:
        raise
    except Exception as e:
        print(color(f"\n  [✘]  Fatal: {e}", C.RED))
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
