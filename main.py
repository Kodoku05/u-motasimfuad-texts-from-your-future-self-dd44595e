import os
from pathlib import Path


TEXT = "future you, 2034: fix autocorrect before you email your boss. 'per my last email' went out as 'per my last llama.' we own a llama now. he lives in the garage. his name is Per."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
