import os

LINE = (
    "Ho ho—sorry! The elves made the gift tags out of gingerbread, "
    "I ate 300 of them, and yours now just tastes like a kid named Tim."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
