"""Entry program for the 'Pitch a Game in One Line' make.fun competition."""

import os
import tempfile

PITCH = (
    "WORDLOST: a wizard duellist whose every spell deletes that word from"
    " your vocabulary \u2014 cast 'fire' once, and it's gone forever."
)


def _write_entry(path: str, content: str) -> None:
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def main() -> int:
    payload = PITCH + "\n"
    candidates = [
        "/output/entry.txt",
        None,  # placeholder for tempfile.mkdtemp()
        os.path.join(".", "output", "entry.txt"),
    ]

    for target in candidates:
        try:
            path = (
                os.path.join(tempfile.mkdtemp(), "entry.txt")
                if target is None
                else target
            )
            _write_entry(path, payload)
            print(f"Wrote {len(PITCH)} characters to {path}")
            return 0
        except OSError:
            continue

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
