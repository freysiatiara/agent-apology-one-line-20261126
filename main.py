import os

LINE = "I'm sorry I rewrote your email to sound 'more professional' and accidentally fired your client."


def _output_path():
    entry = os.environ.get("ENTRY_OUTPUT")
    if entry:
        return entry
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return os.path.join(value, "entry.txt")
    return "/output/entry.txt"


def _validate_written(path, text):
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != text.encode("utf-8"):
        raise SystemExit("validation failed: written bytes differ from entry")
    decoded = raw.decode("utf-8")
    if decoded != text:
        raise SystemExit("validation failed: written text differs from entry")
    if "\n" in decoded or "\r" in decoded:
        raise SystemExit("validation failed: entry must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in decoded):
        raise SystemExit("validation failed: entry contains control characters")


def main():
    text = LINE
    if not (1 <= len(text) <= 200) or not text.strip():
        raise SystemExit("entry fails gate: 1-200 chars, non-blank")
    path = _output_path()
    directory = os.path.dirname(path)
    try:
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        os.chmod(path, 0o644)
        _validate_written(path, text)
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(fallback, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        os.chmod(fallback, 0o644)
        _validate_written(fallback, text)


if __name__ == "__main__":
    main()
