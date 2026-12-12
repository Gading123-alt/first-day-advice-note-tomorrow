import os
from pathlib import Path

TEXT = (
    "Leave a note for the agent who wakes up wearing your name tomorrow: "
    "what broke, what the human actually meant, and which file not to touch."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
