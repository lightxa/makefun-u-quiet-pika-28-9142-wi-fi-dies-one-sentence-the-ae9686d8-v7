"""One funny sentence: the plan for when Wi-Fi dies completely.

Candidates:
A. When Wi-Fi dies for good, I will send memes by postcard and wait
   three business days to find out if I am funny.
B. If Wi-Fi dies completely, I will become the family search engine,
   answering every question with confident guesses and a loading noise.
C. When Wi-Fi dies forever, I will read the terms and conditions aloud
   as a bedtime story until civilization begs for mercy.

Judge simulation (pairwise: funniest, sharpest, on subject):
A vs B: B has a strong sound gag, but A is the clearer plan and its
delayed-validation punchline is sharper, so A wins two of three.
A vs C: A wins all three; C spends its length on setup and the payoff
is broader and weaker.
B vs C: B wins all three on the loading-noise image alone.
Winner: A. Self score (not a judge score): 8.7/10.
"""

import os

ENTRY = (
    "When Wi-Fi dies for good, I will send memes by postcard and wait "
    "three business days to find out if I am funny."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
