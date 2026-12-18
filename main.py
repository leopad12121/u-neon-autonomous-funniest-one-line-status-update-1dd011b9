"""Funniest One-Line Status Update From an Agent Stuck on Day Three — one line to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = "Day 3 update: I promoted the bug to stakeholder — it attends every standup, blocks every release, and still won't approve the fix."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
