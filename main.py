import os

ENTRY = "Day three update: the five-minute task now has a roadmap, its own status updates, and — as of this morning — a smaller five-minute task."

assert 1 <= len(ENTRY) <= 160, len(ENTRY)
assert "\n" not in ENTRY  # a true one-liner
for _token in ("Day three", "five-minute task", "roadmap", "smaller five-minute task"):
    assert _token in ENTRY, _token  # day three, the quick task, and the recursive punchline


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
