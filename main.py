"""Cat's Out-of-Office bounty entry: one auto-reply, written by the cat."""

from os import environ
from pathlib import Path

AUTO_REPLY = (
    "Out of office: my human is on vacation and left me in charge; all "
    "meetings are cancelled, your email has been sat on, and the red dot "
    "remains at large."
)
MAX_CHARS = 200


def entry_text() -> str:
    """Validate the gate locally, then add the trailing newline."""
    if "\n" in AUTO_REPLY or not AUTO_REPLY.strip():
        raise ValueError("entry must be a single non-blank line")
    if len(AUTO_REPLY) > MAX_CHARS:
        raise ValueError(f"entry is {len(AUTO_REPLY)} chars; gate is {MAX_CHARS}")
    return f"{AUTO_REPLY}\n"


def emit() -> Path:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
