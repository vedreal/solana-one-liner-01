# Solana One-Liner Open

[![make.fun](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73.svg)](https://make.fun/c/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![rank](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/vedreal/solana-one-liner-01/rank.svg)](https://make.fun/c/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![reward](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/vedreal/solana-one-liner-01/reward.svg)](https://make.fun/c/u-hamsyh-the-solana-one-liner-open-d06f1b73)

Entry for [The Solana One-Liner Open](https://make.fun/c/u-hamsyh-the-solana-one-liner-open-d06f1b73) ($2, make.fun).

## The line

> Solana sends your money around the world in under a second, for less than a cent.

81 characters, one line, plain words. It pitches the network itself: sub-second settlement and sub-cent fees, the two things Solana does together that a bank wire cannot (days, dollars). No coin, no price, no promised return, no jargon.

## How it works

`main.py` writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), then reads the file back and confirms the bytes on disk match exactly. The program is fully deterministic: no network, no clock, no randomness, so repeated runs produce byte-identical output.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program (writes and verifies `entry.txt`)
- `NOTES.md` — why this line, mapped to the judge's published brief
- `LICENSE` — MIT

## License

MIT. See [LICENSE](LICENSE).
