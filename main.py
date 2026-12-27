import os

ENTRY = "12mm sourdough buttered edge to edge, 45g grated cheddar + 30g Gruyère over Dijon; 150°C cast iron on low, 4 minutes a side, flip once, rest upright on a rack 60 seconds so steam can't sog the crust."


def main():
    """Write the one-line recipe entry to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
