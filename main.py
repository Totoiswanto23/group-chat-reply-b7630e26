"""The one reply that ends any group-chat argument (<=25 words)."""
"""One reply that ends any group-chat argument (<=25 words)."""
import os
from pathlib import Path

ENTRY = "Mom just screenshotted this chat and replied 'interesting.' Nobody move. Delete something and pretend we're normal."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
