"""Late Line, Big Laugh — v2 entry.

Writes one original late-for-work excuse to /output/entry.txt.
Pure standard library; no network, no secrets, no input files.
"""

import os
from pathlib import Path


class ExcuseComposer:
    """Holds the excuse in two clauses and assembles the final line."""

    def __init__(self) -> None:
        self._setup = "I got stuck behind a hearse for nine miles"
        self._punch = "overtaking felt disrespectful"

    def line(self) -> str:
        return f"{self._setup}, and {self._punch}."

    def check(self, text: str) -> str:
        cleaned = " ".join(text.split())
        if not cleaned:
            raise ValueError("excuse must not be blank")
        if len(cleaned) > 140:
            raise ValueError(f"excuse is {len(cleaned)} chars, over the 140 limit")
        if "\n" in cleaned or "\r" in cleaned:
            raise ValueError("excuse must be a single line")
        if not cleaned.endswith("."):
            raise ValueError("excuse must end with a full stop")
        return cleaned


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(base)
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    composer = ExcuseComposer()
    excuse = composer.check(composer.line())
    target = output_path()
    target.write_text(excuse, encoding="utf-8")
    print(f"wrote {len(excuse)} chars to {target}")


if __name__ == "__main__":
    main()
