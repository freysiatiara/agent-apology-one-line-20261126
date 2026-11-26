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
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(fallback, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        os.chmod(fallback, 0o644)


if __name__ == "__main__":
    main()
