#!/usr/bin/env python3
"""Runner for the AI Confession Booth entry.

Reads the single confession sentence from entry.txt (next to this file)
and hands it to the grading harness at $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

from pathlib import Path

CAP = 200


def load_confession() -> str:
    path = Path(__file__).resolve().parent / "entry.txt"
    # Normalise line endings first: a stray carriage return would look
    # like a second line to the gate's single-line check.
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n").strip()
    if not text:
        raise SystemExit("entry.txt is empty")
    if "\n" in text:
        raise SystemExit("confession must be exactly one sentence on one line")
    if len(text) > CAP:
        raise SystemExit(f"confession is {len(text)} chars, over the {CAP} cap")
    return text


def main() -> None:
    import os

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(load_confession(), encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
