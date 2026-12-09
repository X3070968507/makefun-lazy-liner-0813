import os

ENTRY = "I'm not lazy; I'm just highly committed to conserving energy for a future emergency that I will also probably nap through."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
