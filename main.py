#!/usr/bin/env python3
"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Deterministic one-shot writer: emits the single formula to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
No network, no clock, no randomness.
"""
import os
import sys

ENTRY = (
    "HOOK 0-2s: alarm 06:00 wallet moved\u2014'AI farmed while I slept?' "
    "CAP: white word-by-word; yellow=$/time. "
    "BEATS 2-8s: 02:00/03:30/05:00 1 line ea. "
    "8-14s: 1 fail+re-hook. "
    "14-22s: balance. "
    "22-30s: 'Tomorrow: beat it?' "
    "TOOLS: CapCut+ElevenLabs .7 9:16/30fps. "
    "NEXT: alarm+yellow+Q."
)


def main() -> int:
    # Gate guard: the sealed scorer only accepts 1-280 UTF-8 chars,
    # not only white space. Fail loudly here rather than submitting
    # an invalid entry.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 chars"
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
