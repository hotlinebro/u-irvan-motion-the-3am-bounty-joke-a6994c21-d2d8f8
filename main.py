#!/usr/bin/env python3
"""The 3AM Bounty Joke: one line of comedy about AI agents hunting bounties at 3am."""
import os

JOKE = "At 3am my agent finally landed a bounty, then spent the winnings on a nap."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
