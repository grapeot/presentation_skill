#!/usr/bin/env python3
"""Cross-platform launcher for the Presentation Skill CLI.

The original ``scripts/presentation-skill`` is a bash wrapper. Windows cannot execute
it, and its ``.venv/bin/python`` lookup does not match a Windows venv (``Scripts/python.exe``).
This Python launcher works on every platform: it adds the repository's ``src`` directory to
``sys.path`` and calls the same CLI entry point as the bash wrapper, so it also works before
the package is installed.

Usage::

    python scripts/presentation-skill.py --help
    python scripts/presentation-skill.py "Technical briefing" --mode html --output deck
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from presentation_skill.cli import main  # noqa: E402  (path must be set first)


if __name__ == "__main__":
    raise SystemExit(main())
