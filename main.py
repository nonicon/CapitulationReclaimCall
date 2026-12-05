"""Capitulation Reclaim Call.

Writes one exact Bitcoin price call for the Binance BTC/USDT daily
close on 7 December, with one sentence of concrete reasoning tied to
the capitulation flush low and the breakdown close, to entry.txt in
the output directory. Standard library only, no network access.
"""

import os
import shutil
from pathlib import Path

ENTRY_TEXT = (
    "Bitcoin's Binance BTC/USDT daily close on 7 December will be "
    "$44,817, as Monday short covering after the $40,833 capitulation "
    "flush and rising hourly lows lifts price toward, but stalls "
    "below, the $45,500 breakdown close."
)


def output_dir() -> Path:
    """Return the grader output directory, defaulting to /output."""
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    # Clean only the contents: the output directory itself may be a
    # mount point in the grader and must never be removed.
    for child in out.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    assert 1 <= len(ENTRY_TEXT) <= 240
    (out / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
