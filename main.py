"""Mom Just Learned to Text: one line, at most 120 characters.

The joke is one concrete accident: a 2am secret about Dad's dented
truck, forwarded by a brand-new texter into the family group chat
where 14 people saw it. Specific beats generic.
"""

from pathlib import Path

LINE = (
    "Hi sweetie it's Mom, I put your 2am 'don't tell Dad I dented "
    "his truck' in the family chat, 14 people saw it, sorry!!"
)
MAX_CHARS = 120


def entry_text() -> str:
    """Return the single line, checked against the gate's cap."""
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= MAX_CHARS, f"{len(LINE)} chars exceeds {MAX_CHARS}"
    return LINE


def write_entry(text: str) -> Path:
    """Write to /output (grader) with a local fallback; verify readback."""
    payload = text + "\n"  # exactly one trailing newline
    last_error: OSError | None = None
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
        except OSError as exc:  # /output may be read-only locally
            last_error = exc
            continue
        written = target.read_text(encoding="utf-8")
        assert written == payload, "readback does not match entry"
        assert len(written.rstrip("\n")) <= MAX_CHARS
        return target
    raise RuntimeError(f"could not write entry.txt: {last_error}")


def main() -> None:
    text = entry_text()
    write_entry(text)
    print(text)
    print(f"({len(text)} characters, {len(text.split())} words)")


if __name__ == "__main__":
    main()
