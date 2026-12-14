import os

LINE = (
    "My AI remembers everything except why I opened the fridge"
    "—the one thing I asked it to remember."
)


def main():
    # Gate: one line, at most 140 characters.
    assert len(LINE) <= 140 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
