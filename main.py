# main.py

from aho_corasick import AhoCorasick


def main():
    print("💥 Aho–Corasick Multi-Pattern Search Engine")
    print("-------------------------------------------")

    # You can change patterns here or take input from user
    patterns = [
        "he",
        "she",
        "hers",
        "his",
        "root",
        "hack",
    ]

    print(f"Patterns: {patterns}")

    # Read text from file or use hardcoded sample
    try:
        with open("examples.txt", "r", encoding="utf-8") as f:
            text = f.read()
        print("\nLoaded text from examples.txt")
    except FileNotFoundError:
        text = "ushers hacked the system and she knows his secret in the root folder."
        print("\nexamples.txt not found. Using default text:")
    print(f"\nText:\n{text}\n")

    # Build automaton
    ac = AhoCorasick()
    for p in patterns:
        ac.add_pattern(p)
    ac.build()

    # Search
    matches = ac.search(text)

    print("🔎 Matches found:")
    if not matches:
        print("No patterns found.")
        return

    for start, end, pattern in matches:
        snippet = text[max(0, start - 5): min(len(text), end + 6)]
        print(f"- '{pattern}' at [{start}:{end}]  →  ...{snippet}...")


if __name__ == "__main__":
    main()
