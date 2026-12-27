"""Drip-by-Drip Walkout: a coffee machine's Monday excuse."""

import os

ENTRY = (
    "Sorry I'm slow this Monday: my beans unionized over the weekend, "
    "and this drip-by-drip walkout is our first bargaining session."
)


def main() -> None:
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
