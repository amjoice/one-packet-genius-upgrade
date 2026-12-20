import os

ENTRY = (
    "Whisk a yolk and a spoon of Kewpie mayo with the seasoning, "
    "then stream in hot broth: it emulsifies into silky, golden, "
    "tonkotsu-rich cream clinging to every springy noodle."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
