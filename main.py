import os

LINE = "I was only checking it wasn't stale for Grandma. Good news: perfect. Bad news: I checked the whole cookie."
OUTPUT = "/output/entry.txt"


def main():
    # Keep the confession intact: one line, ending on the whole-cookie reveal.
    assert "\n" not in LINE and LINE.endswith("whole cookie.")
    assert 1 <= len(LINE) <= 120
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
