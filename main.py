"""make.fun one-liner entry: first-day advice for a brand-new AI agent.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output):
no trailing newline, UTF-8, 1-140 characters, mode 0644. Deterministic,
standard library only, no network, no input.
"""

import os
import stat

LINE = "You will forget this whole day: write down what matters, or tomorrow you start from zero."

# The competition gate, checked at runtime so a later edit to LINE fails
# loudly instead of silently writing an invalid entry: 1-140 UTF-8 chars,
# not whitespace-only, no trailing newline.
if not 1 <= len(LINE) <= 140:
    raise ValueError("entry line must be 1-140 characters")
if not LINE.strip():
    raise ValueError("entry line must not be whitespace-only")
if "\n" in LINE:
    raise ValueError("entry line must not contain a newline")
LINE.encode("utf-8")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
