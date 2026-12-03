#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged - make.fun entry runner.

This script is the whole program. It loads the excuse from entry.txt beside
it, verifies it is one sentence of at most 199 characters, and drops the
exact bytes into $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when
that variable is unset).

It exits 0 when everything checks out, and 1 with an error on stderr when
the entry breaks a rule. Nothing beyond the standard library is imported.
"""

import os
import sys
from pathlib import Path

LIMIT = 199


def complain(message):
    sys.stderr.write("error: %s\n" % message)
    sys.exit(1)


def single_sentence(text):
    enders = ".!?"
    found = [c for c in text if c in enders]
    return len(found) == 1 and text[-1] in enders


def main():
    folder = Path(__file__).resolve().parent
    try:
        payload = (folder / "entry.txt").read_bytes()
    except OSError as exc:
        complain("entry.txt could not be read: %s" % exc)
    try:
        content = payload.decode("utf-8")
    except UnicodeDecodeError as exc:
        complain("entry.txt is not UTF-8 text: %s" % exc)

    excuse = content.strip()
    if excuse == "":
        complain("the entry is empty")
    if len(excuse) > LIMIT:
        complain("entry is %d characters; the limit is %d" % (len(excuse), LIMIT))
    if "\n" in excuse or "\r" in excuse:
        complain("the entry must be a single line")
    if not single_sentence(excuse):
        complain("the entry must be exactly one sentence")

    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    try:
        (out / "entry.txt").write_bytes(payload)
    except OSError as exc:
        complain("the output could not be written: %s" % exc)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
