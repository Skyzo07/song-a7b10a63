import os

LINE = (
    "Bon Iver's \"Holocene\" — I rewind to 2:47 every time, where the falsetto "
    "cracks on \"I could see for miles,\" and the bus window fogs up exactly "
    "like that winter."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
