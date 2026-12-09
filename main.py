import os

# Fixed entry text, revised for a sharper punchline.

ENTRY = "I am so lazy my houseplants water each other out of pity and have started leaving me notes."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
