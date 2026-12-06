#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open - make.fun entry.

Writes one fixed forecast line (at most 140 characters) about how
chaotic the 2027 economic crisis will be, to /output/entry.txt.

The line is a single concrete scene: a pawn shop in 2027 paying four
dollars for a wedding ring, with one spoken line from the clerk.
Nothing here reads input, touches the network, reads the clock, or
uses randomness, so every run writes byte-identical output.

Usage:
    python3 main.py            # writes /output/entry.txt
    python3 main.py <outdir>   # writes <outdir>/entry.txt (local test)
"""

import os
import sys

# One scene (a pawn shop counter), one number ($4 for a wedding
# ring), one thing a person would say out loud when it happens
# ("Keep the box - the box is worth more."). A wedding ring is the
# last thing a family pawns, so a $4 offer says the crisis has
# reached the household's final reserve - and the clerk's line
# lands because the box outvaluing the ring is the joke that
# hurts.
# The $4 is set below what a gold ring's scrap metal would fetch today, so the punchline is the ring's collapse in value, not the shop's greed.
FORECAST = (
    "In 2027, pawn shops pay $4 for a wedding ring, and the clerk "
    "says, 'Keep the box \u2014 the box is worth more.'"
)
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 140


def forecast():
    """Return the forecast line after checking its shape.

    The line must be non-empty, exactly one line, at most 140
    characters, and free of leading or trailing whitespace.
    Anything else raises ValueError.
    """
    text = FORECAST
    if not text:
        raise ValueError("forecast is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "forecast is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("forecast must be a single line")
    if text != text.strip():
        raise ValueError("forecast must not start or end with whitespace")
    return text


def write_forecast(out_dir):
    """Write the forecast to entry.txt inside out_dir, then verify.

    The file gets one trailing newline and mode 0644 so a grader
    running as another user can still read it. After writing, the
    file is read back and compared with the expected content.
    Returns the path written.
    """
    text = forecast()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    content = text + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(content)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        if handle.read() != content:
            raise OSError("read-back check failed for " + path)
    return path


def main(argv):
    """Entry point: pick the output directory, write, report."""
    out_dir = argv[1] if len(argv) > 1 else "/output"
    try:
        path = write_forecast(out_dir)
    except (ValueError, OSError) as exc:
        print("error: " + str(exc), file=sys.stderr)
        return 1
    print("wrote " + path + " (" + str(len(forecast())) + " chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
