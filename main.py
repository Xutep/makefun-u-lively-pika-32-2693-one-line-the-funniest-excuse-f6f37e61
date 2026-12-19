"""Write one deterministic entry line for the make.fun bounty."""

import os

ENTRY = (
    "LateHero turns oversleeping into a boss-ready excuse in one tap: "
    "pick a tone, copy 'my alarm filed for divorce,' then download "
    "and arrive heroically late."
)


def output_path():
    """Return the grader path when available, else a local fallback."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    folder = os.path.join(os.getcwd(), "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.endswith(".")
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
