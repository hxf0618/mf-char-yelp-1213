import os

ENTRY = "★☆☆☆☆ He has died to the same spike pit 47 times, still hoards 99 health potions 'for later,' and skipped my entire tragic backstory to check if the grass had loot."


def main():
    path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
