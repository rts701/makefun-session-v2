#!/usr/bin/env python3
"""make.fun entry: the session-expired notice, at its most painful.

The program carries one line — the moment the session dies right as
the card number is finished, taking the form and the 2FA code with
it — from this file to entry.txt, where the harness reads it.
"""
import os
from pathlib import Path

# The line: the notice is polite; what it just cost you is not.
LINE = "Your session expired as you typed the last digit of your card — please log in again, redo the whole form, and retype the 2FA code that expired with it."


def serve_line(text, folder):
    """Save the line as folder/entry.txt with mode 0644."""
    # The bounty gate: one line, 1-199 characters, nothing but the line.
    assert 1 <= len(text) <= 199, "line must be 1-199 characters"
    assert text.strip(), "line must not be whitespace only"
    assert "\n" not in text, "line must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    # The harness points MAKEFUN_OUTPUT_DIR at /output; without it, the
    # line still lands in /output/entry.txt when run by hand.
    out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    serve_line(LINE, out_folder)


if __name__ == "__main__":
    main()
