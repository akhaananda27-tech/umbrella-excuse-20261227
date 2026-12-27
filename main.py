import os
from pathlib import Path


def main() -> None:
    source = Path(__file__).parent / "entry.txt"
    text = source.read_text(encoding="utf-8").strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
