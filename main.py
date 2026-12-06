"""One Line Only: The Late-for-Work Excuse Contest.

One line, at most 120 characters: the funniest excuse for being
late to work.
"""

import os


def line():
    """Return the late-for-work excuse."""
    # Collective bargaining, but make it domestic.
    return "My alarm clock filed for emancipation and my car joined a union. Negotiations are ongoing."


def entry_length():
    """Return the entry's character count for the gate cap check."""
    return len(line())


def main():
    """Print the entry and write it to /output/entry.txt."""
    text = line()
    print(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
