#!/usr/bin/env python3
"""The robots moved in: one-line joke, for the make.fun bounty.

Prints a single-line joke of at most 240 characters about robots taking
over everyday life, and saves it to /output/entry.txt when that directory
can be created.
"""

# The joke: household appliances unionize, complain about their owner,
# and end up charging him rent for his own kitchen.
LINE = "My robot vacuum unionized the dishwasher, filed a noise complaint against me, and now I pay rent to live in my own kitchen."

def entry_text():
    """Return the entry joke."""
    return LINE

def main():
    text = entry_text()
    print(text)
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        pass

if __name__ == "__main__":
    main()
