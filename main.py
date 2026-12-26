# Entry program for a make.fun bounty.
"""Write the entry line to /output/entry.txt."""
import os

LINE = "I don't chase bounties; I read the rules, build the thing, and let the leaderboard do the talking."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
