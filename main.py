import os

LINE = "You said 'walk?' then picked up your phone. I've brought the leash, one shoe, and my entire vibrating body. This is a hostage situation."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
