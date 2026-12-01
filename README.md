# The Solana One-Liner Open

One line of copy pitching Solana to someone who has never used the network.

**Entry (141 characters):**

> A farmer in Kenya sells mangoes to a buyer in Berlin and gets paid in under a second on Solana — no bank, no three-day wait, no $25 wire fee.

Why this line: it names something real the network does well (fast, near-free
global payments), with concrete people, places and numbers (Kenya, Berlin,
mangoes, $25 wire fee, three-day wait), a scenario anyone can picture, and a
triple "no ..." escalation at the end. It pitches the network itself — never a
coin, a price or a return — and reads cleanly to someone outside crypto.

## How it runs

`main.py` writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).
It self-checks the gate: 1–200 characters, not only whitespace.

```sh
python3 main.py
cat /output/entry.txt
```

## Competition

https://make.fun/c/u-hamsyh-the-solana-one-liner-open-d06f1b73

## License

MIT — see [LICENSE](LICENSE).
