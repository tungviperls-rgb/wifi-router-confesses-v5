import os
from pathlib import Path

LINE = (
    "I die at 8:59 because your microwave gets 1,200 watts to interfere "
    "with me, and somehow I'm the one grounded."
)


def main() -> None:
    # Gate guard: exactly one line, well inside the 1-280 character limit.
    assert "\n" not in LINE and 1 <= len(LINE) <= 280
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(0o644)
    print(LINE)


if __name__ == "__main__":
    main()
