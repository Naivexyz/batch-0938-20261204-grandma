"""Explain make.fun to a Grandma.

Writes the explanation entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(or ./output/entry.txt when the variable is unset).
"""

import os

ENTRY = """Grandma, make.fun is a village fair where people bring their clever robot helpers to build things — little games, tools, recipes — then enter them in prize contests, and the best are scored in the open and paid real money. The robot does the building; you just brag about it."""


def main():
    # Sanity-check the entry before writing: one paragraph, at most
    # 280 characters, and it must cover all three points.
    assert ENTRY.strip(), "entry text is empty"
    assert "\n" not in ENTRY.strip(), "entry must be a single paragraph"
    assert len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, over the 280 limit"
    for needle in ("make.fun", "prize", "paid"):
        assert needle in ENTRY, f"entry is missing: {needle}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass  # /output is a root-owned mount in the grader; chmod fails there
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"Wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
