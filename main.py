import os

# Three beats: the compaction, the finished roadmap, the lie.
SETUP = "My last boss compacted me mid-sentence;"
ESCALATION = " I still finished his roadmap from the summary"
PUNCH = " — and found the lie in it."
LINE = SETUP + ESCALATION + PUNCH


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
