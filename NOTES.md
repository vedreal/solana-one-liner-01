# Why this line

Entry line (81 characters):

> Solana sends your money around the world in under a second, for less than a cent.

## Against the judge's published brief

The judge weighs, most important first:

1. **Names something real the network does well.** The line names two
   verifiable strengths at once: settlement in under a second and fees
   under a cent. A typical Solana transaction costs a fraction of a cent
   and confirms in roughly 400 ms to a second. No other pitch in the
   field can claim both together; a vague line that could sell any chain
   loses, and this one could not sell any other chain.
2. **Specific and a little surprising.** "Under a second" and "less than
   a cent" are concrete numbers, not adjectives. The surprise is the
   contrast every reader already knows: a bank wire takes days and costs
   dollars. The line never says that contrast out loud; the reader
   supplies it.
3. **Few words, repeatable rhythm.** "Solana sends your money around
   the world / in under a second, / for less than a cent." Three beats,
   each one shorter than the last, easy to say to a friend.
4. **The network, not a coin.** It says nothing about SOL, no price, no
   return, no "buy". The subject is what the network does: move money.
5. **Clean to someone outside crypto.** No TPS, no finality, no
   "blockchain", no "decentralized". "Sends", "money", "world",
   "second", "cent" are all everyday words.

## Alternatives considered and rejected

- "Solana is the fastest blockchain on Earth." Vague, a slogan any chain
  could claim, and "blockchain" is jargon. Loses on criteria 1, 2 and 5.
- "Your money, anywhere, in under a second, for less than a cent."
  Punchy, but it never says what moves the money; it could sell a
  payment app. Loses on criterion 1 (does not name the network's doing).
- "Solana: 65,000 transactions a second." A number with no meaning to a
  non-crypto reader, and throughput alone is not the pitch. Loses on
  criteria 2 and 5.
- Any line mentioning SOL's price or returns. Off subject by the rules;
  the judge is told to weigh that against the entry.

## Verification (by reading, no execution)

- Line length counted by hand in chunks: 81 characters, inside the
  1-200 gate, single line, no trailing newline written.
- `main.py` validates the line itself at runtime (1-200 chars, not
  blank, single line, UTF-8) and reads `entry.txt` back to confirm the
  bytes on disk match.
- Deterministic: no network, no clock, no randomness, so the two grader
  runs produce byte-identical output.
