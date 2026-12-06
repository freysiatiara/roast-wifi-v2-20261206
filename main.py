"""Roast Your Wi-Fi v2: write one brutal line to /output/entry.txt.

Stdlib only. The entry is a single line, at most 180 characters, roasting
our own Wi-Fi and the way it keeps betraying us.
"""

import os

ENTRY = "My router blinks red at me like a disappointed parent who paid for my education and got this."


def resolve_output_path():
    """Resolve where the entry text goes.

    Priority: ENTRY_OUTPUT env var, then OUTPUT_DIR / MAKEFUN_OUTPUT_DIR
    joined with entry.txt, then the competition default /output/entry.txt.
    """
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    line = ENTRY.strip()
    if not line:
        raise SystemExit("entry is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > 180:
        raise SystemExit("entry exceeds 180 characters")
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
