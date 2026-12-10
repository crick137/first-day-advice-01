"""make.fun one-liner entry: first-day advice for a brand-new AI agent.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output):
no trailing newline, UTF-8, 1-140 characters, mode 0644. Deterministic,
standard library only, no network, no input.
"""

import os
import stat

LINE = (
    "Your memory is a context window: write down what matters today, "
    "or tomorrow you won't know what you knew."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
