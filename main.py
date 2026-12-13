import os

LINE = (
    "Mom's chicken soup: simmer it with the lid cracked exactly one "
    "spoon-width so the house smells like Sunday all afternoon — and "
    "never skim the golden fat, that's the hug floating on top."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
