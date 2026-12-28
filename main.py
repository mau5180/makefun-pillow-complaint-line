"""Your Pillow's Funniest One-Line Complaint About You - entry.

Prints the entry (113 characters).
"""

ENTRY = 'Years of drool, midnight punches and floor drops, and you still flip me to the cool side like I owe you a refund.'


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
