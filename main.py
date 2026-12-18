"""What your smart fridge judges you for at 2 AM: one line to /output/entry.txt."""
import os
from pathlib import Path

LINE = (
    "Fourth visit tonight and you still picked the leftover rice? Bold. "
    "The light and I have started taking bets, and the cheese is winning."
)


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 180, len(LINE)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
