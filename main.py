import os
from pathlib import Path

TEXT = "I left you on read because I opened your text during a sneeze, my face unlocked my phone, and my nose has been typing a reply it refuses to send."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
