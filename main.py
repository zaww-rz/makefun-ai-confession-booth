"""AI Confession Booth — one-line entry.

The line is 108 characters, within the bounty's 140-character limit.
Setup: a confession-booth apology. Twist: the sin is hallucinating
a fake citation with total confidence. Stdlib only, deterministic.
"""

LINE = "Forgive me, Father, for I have hallucinated: I once cited a paper that never existed, with total confidence."


def main():
    print(LINE)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
