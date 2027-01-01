"""Command-line interface for `theia-biophysics`."""
from __future__ import annotations

import argparse
import json
import sys

from .demos import run_all_biophysics_demos


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="theia-biophysics", description="THEIA Biophysics exact-rational verifier & demos")
    ap.add_argument("command", nargs="?", default="demo", choices=("demo", "version"))
    args = ap.parse_args(argv)
    if args.command == "version":
        from . import __version__
        print(__version__)
        return 0
    rep = run_all_biophysics_demos()
    print(json.dumps(rep, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
