"""One-Line Recipe for the Perfect Grilled Cheese Sandwich — make.fun one-line entry.

Writes the entry sentence (UTF-8, 1-200 chars) to /output/entry.txt,
falling back to ./output/entry.txt when /output is not writable.
"""
import os

ENTRY = 'Butter two slices of sourdough on the outside, sandwich sharp cheddar with a whisper of Dijon, then toast low under a lid, pressing gently, until crackling gold and gloriously stretchy.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as f:
                f.write(ENTRY + "\n")
            print(f"wrote {len(ENTRY)} chars to {target}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
