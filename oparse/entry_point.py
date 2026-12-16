from __future__ import annotations

import signal
import sys

from .colours import C, color
from .cli import _cli_main
from .menu import main_menu


def main():
    signal.signal(
        signal.SIGINT,
        lambda s, f: (
            print(color(
                "\n\n  [!]  Interrupted"
                " — owlsec.org  🦉\n", C.ORANGE)),
            sys.exit(0)
        ))
    try:
        if len(sys.argv) > 1 and _cli_main():
            sys.exit(0)
        main_menu()
    except KeyboardInterrupt:
        print(color(
            "\n\n  [✔]  Terminated"
            " — owlsec.org  🦉\n", C.YELLOW))
    except SystemExit:
        pass
    except Exception as e:
        print(color(f"\n  [✘]  Fatal: {e}", C.RED))
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
