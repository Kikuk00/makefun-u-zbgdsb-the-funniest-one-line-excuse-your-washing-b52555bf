"""Washing machine's first-person excuse (gate: one line, <=160 chars).
The grudge is specific: left argyle sock, Tuesday 6 a.m. load, wet towels,
slammed door, and the insult to its 1,200-rpm spin cycle as the punchline.
"""
import os
from pathlib import Path

TEXT = "I kept the left argyle sock from Tuesday's 6 a.m. load because you stuff me with wet towels, slam my door, and call my 1,200-rpm spin cycle 'that noise again.'"

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
