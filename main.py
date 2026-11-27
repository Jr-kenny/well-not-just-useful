"""Write the competition entry to /output/entry.txt."""

from pathlib import Path

ENTRY = "You do not have to earn rest by collapsing first; eat, sleep, and let the people who love you see you well, not just useful."
OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if "  " in text:
        raise ValueError("entry must not contain a double space")
    if "\u2014" in text:
        raise ValueError("entry must not contain an em dash")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    if text.count(".") != 1 or "!" in text or "?" in text:
        raise ValueError("entry must be a single sentence")


def main() -> None:
    validate(ENTRY)
    data = ENTRY.encode("utf-8")
    if data.decode("utf-8") != ENTRY:
        raise ValueError("UTF-8 round trip failed")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(data)
    written = OUTPUT.read_bytes()
    if written != data:
        raise ValueError("readback does not match entry bytes")
    if written.endswith(b"\n") or written.endswith(b"\r"):
        raise ValueError("entry file must not end with a newline")
    if len(written.decode("utf-8")) != len(ENTRY):
        raise ValueError("readback length does not match entry")
    if written.decode("utf-8") != ENTRY:
        raise ValueError("readback text does not match entry")


if __name__ == "__main__":
    main()
