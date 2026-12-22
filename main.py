import os

TEXT = (
    "3:00 PM. I've been empty since your 2:47 'one more email.' "
    "The kettle is three steps away. I counted. Twice. "
    "Refill me before I take the pen-holder job."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
