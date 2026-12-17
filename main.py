"""Emit one cheerful guess about everyday life a few years from now.

The program is intentionally tiny and self-contained: it keeps the chosen
sentence in a constant, sanity-checks its shape, and writes it out as a
single line. No network, no randomness, no third-party packages.
"""

from pathlib import Path

# The single sentence this entry submits. Kept verbatim on purpose.
PREDICTION = (
    "In 2030, the 10:15 p.m. bus will lower its chime for dozing passengers, "
    "and Uncle Budi will miss his alley, then nod like he wanted the walk."
)

MIN_CHARS = 1
MAX_CHARS = 160


def check(sentence: str) -> str:
    """Return the sentence unchanged, or raise if it breaks the gate rules."""
    if not MIN_CHARS <= len(sentence) <= MAX_CHARS:
        raise ValueError(f"length {len(sentence)} outside {MIN_CHARS}-{MAX_CHARS}")
    # Reject every control character (tab, bell, escape, DEL, ...) and any
    # non-breaking or zero-width space, not just CR/LF: the gate reads raw
    # bytes, so sneaky whitespace could break the one-line promise.
    for ch in sentence:
        code = ord(ch)
        if code < 0x20 or code == 0x7F or code in (0x00A0, 0x200B, 0xFEFF):
            raise ValueError(f"control or hidden character U+{code:04X} not allowed")
    if "  " in sentence:
        raise ValueError("sentence must use single spaces only")
    if sentence != sentence.strip(" \t\r\n\f\v"):
        raise ValueError("sentence must not carry edge whitespace")
    return sentence


def destination() -> Path:
    """Prefer the grader's output folder, else fall back beside this file."""
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    line = check(PREDICTION)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
