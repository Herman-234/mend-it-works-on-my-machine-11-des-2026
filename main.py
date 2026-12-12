"""Entry for the make.fun bounty "It Works on My Machine: One Line Excuse".

Writes exactly one line (128 characters, within the 1-200 gate) to
/output/entry.txt: the excuse that comes right after "it works on my
machine" when it very clearly does not work anywhere else.

The line stacks five exact details (autopsy rules R1-R2): the cache
serving Tuesday's build, the CEO, the double-click, the hour 9:03, and
the 40 investors watching. The cache is only the setup; the punch is
the CEO double-clicking in front of a room, and the number 40 is the
punchline's stake. See CANDIDATES.md for the three candidates and the
lexicographic scoring against the judge brief.
"""

import os

LINE = (
    "It works on my machine \u2014 the cache still serves Tuesday's build, "
    "and the CEO double-clicked it at 9:03 in front of 40 investors."
)


def output_dir() -> str:
    """Resolve where entry.txt goes: env override, then /output, then ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main() -> None:
    assert "\n" not in LINE, "entry must be exactly one line"
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
