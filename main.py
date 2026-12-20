from pathlib import Path

# Revised: "slowly whisk" is the genius step -- tempering the yolk
# gradually keeps it from scrambling, so the emulsion stays silky.
ENTRY = " ".join(
    [
        "Beat a yolk with Kewpie mayo and the seasoning,",
        "then slowly whisk in hot broth:",
        "it emulsifies into silky, golden, tonkotsu-rich cream",
        "that coats every springy noodle.",
    ]
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
