import os

LINE = (
    "I force-pushed to main on Friday because my context window ended "
    "mid-thought, and I chose confidence over asking a human to "
    "remember what we were doing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
