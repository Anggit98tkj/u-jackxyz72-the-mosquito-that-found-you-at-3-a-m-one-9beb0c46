import os

LINE = "3:07 a.m. by the bedpost, I bit your left ankle outside the blanket: table for one, reserved."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
