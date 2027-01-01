"""Module entrypoint `python -m theia_biophysics`."""
from __future__ import annotations

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
