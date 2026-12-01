"""Entry program for the 'Pitch a Game in One Line' make.fun competition."""

import os
import sys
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
    if not 1 <= len(PITCH) <= 140:
        raise SystemExit("pitch must be 1-140 characters")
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
            if path != "/output/entry.txt":
                print(
                    f"warning: /output unavailable, writing to {path}",
                    file=sys.stderr,
                )
            print(f"Wrote {len(PITCH)} characters to {path}")
            return 0
        except OSError:
            continue

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
