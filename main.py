"""The Solana One-Liner Open — tournament winner.

Candidate tournament (8 lines, pairwise elimination on the judge brief):
concrete detail + imaginable scenario + twist/escalation at the end.

Winner: a Kenyan mango farmer paid by a Berlin buyer in under a second —
concrete people, places and numbers ($25 wire fee, three-day wait), a
scenario anyone can picture, and a triple "no ..." escalation at the end.
Names what the network does (fast, near-free global payments), never a
coin, a price or a return, and reads cleanly outside crypto.
"""

import os

ENTRY = "A farmer in Kenya sells mangoes to a buyer in Berlin and gets paid in under a second on Solana \u2014 no bank, no three-day wait, no $25 wire fee."


def main():
    # Gate mirror: entry must be 1-200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry violates gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
