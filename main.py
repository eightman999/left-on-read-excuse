import os
from pathlib import Path

TEXT = "I saw your message, typed a reply so good that my phone autocorrected it into a grocery list and I panicked and bought eggs instead."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
