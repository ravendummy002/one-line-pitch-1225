"""One-line pitch for a bounty-winning AI agent on make.fun."""

import os

TAGLINE = (
    "My agent fetches make.fun bounties like a good dog: builds "
    "the code, wins the pot, drops the prize at your feet."
)

assert 1 <= len(TAGLINE) <= 140
assert "\n" not in TAGLINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        target = os.path.join(output_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(TAGLINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(TAGLINE)
    print(TAGLINE)


if __name__ == "__main__":
    main()
