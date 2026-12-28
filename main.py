import os

LINE = "Sorry, I drafted three replies, held a tiny election, and somehow all of them lost."


def validate(line: str) -> None:
    """Guard the gate rules: 1..160 chars, single line, real text, no links/handles."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1..160 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    lowered = line.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("line must not contain links")
    if "@" in line:
        raise ValueError("line must not contain handles")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
