"""Rewrite the absolute paths that the runs wrote, relative to this repository.

Portun's AgentDojo harness ran from a checkout of the Portun repository and wrote the path of
each program it checked as an absolute path of that machine: into the checker's reports
(``attempt-N.check.txt``, ``attempt-N.check.json``), the feedback sent back to the planner
(``attempt-N.feedback.md``) and the audit logs (``audit.jsonl``). Every such path points into
``<checkout>/benchmarks/agentdojo/runs/``, the folder that is ``runs/`` here.

This script replaces ``<checkout>/benchmarks/agentdojo/runs/`` with ``runs/`` in every file
under ``runs/``, byte for byte, and changes nothing else. It then refuses to finish if the
checkout's path is still anywhere, in any spelling (``/`` or ``\\`` separators, JSON-escaped
backslashes, any letter case).

Usage::

    python relativize.py <checkout> [<runs folder>]

``<checkout>`` is the absolute path of the Portun checkout the runs were made in; the default
runs folder is ``runs`` next to this script. Running it twice changes nothing the second time.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS_IN_CHECKOUT = "benchmarks/agentdojo/runs/"


def spellings(checkout: str) -> re.Pattern[bytes]:
    """The checkout's path with any separator spelling, ignoring case."""
    parts = [re.escape(part) for part in re.split(r"[\\/]+", checkout.strip("\\/")) if part]
    separator = rb"(?:/|\\\\|\\)"
    return re.compile(separator.join(part.encode() for part in parts), re.IGNORECASE)


def main(argv: list[str]) -> int:
    if not 1 <= len(argv) <= 2:
        print(__doc__.split("Usage::")[1].strip().splitlines()[0].strip(), file=sys.stderr)
        return 2
    checkout = argv[0].replace("\\", "/").rstrip("/")
    runs = Path(argv[1]) if len(argv) == 2 else HERE / "runs"
    old = f"{checkout}/{RUNS_IN_CHECKOUT}".encode()
    leftover = spellings(checkout)
    changed = replaced = 0
    remaining: list[Path] = []
    for path in sorted(p for p in runs.rglob("*") if p.is_file()):
        data = path.read_bytes()
        count = data.count(old)
        if count:
            data = data.replace(old, b"runs/")
            path.write_bytes(data)
            changed += 1
            replaced += count
        if leftover.search(data):
            remaining.append(path)
    print(f"{replaced} paths rewritten in {changed} files")
    if remaining:
        print(f"the checkout's path is still in {len(remaining)} files:", file=sys.stderr)
        for path in remaining[:20]:
            print(f"  {path}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
