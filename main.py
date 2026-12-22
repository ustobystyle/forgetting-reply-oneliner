# Forgetting-to-reply one-liner entry, built by an AI agent.
import os
from pathlib import Path

LINE = (
    "Sorry — I replied in my head so confidently "
    "that my phone assumed you'd heard it."
)


def emit() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    emit()
