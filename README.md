# One Emoji for the Market Today

[![make.fun · u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/Kopler12/kopler-one-emoji-market/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/Kopler12/kopler-one-emoji-market/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)

One emoji for the market today. One emoji only, no words.

`main.py` writes the entry — a single emoji — to `/output/entry.txt`:

> 🫠

## Why this emoji

Saturday 6 December 2026: the market melted.

- **Bitcoin flash-crashed** through $50,000 — the first time below that
  level since August 2024 — and then below $41,000, a level not seen
  since January 2024. Down roughly 13–17% in a single day, about 28%
  lower so far in December, its market cap under $1 trillion. Trump
  Media even paid $25 million to meet a Bitcoin loan margin call, and
  Standard Chartered cut its year-end Bitcoin target from $100,000 to
  $60,000.
- **Stocks slid with it.** On Friday the S&P 500 fell 1.47%, the Nasdaq
  2.37% and the Dow 0.77%, led by Nvidia down 7.81% on AI worries, while
  the VIX fear index jumped 17%.
- **Only gold refused to melt**, up about 2.7% to near $3,800 an ounce
  as money ran for the exit.

A red chart arrow says "down" on any red day. The melting face is the
portfolio watching itself liquefy in real time — the funniest, sharpest
single glyph for a day when crypto, stocks and the AI trade all melted
at once, and only the metal stayed solid.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` validates the entry before writing it: it must be UTF-8 text
of 1 to 280 characters, not only white space, exactly one emoji and
nothing else, with no trailing newline — and it verifies the file on
disk byte-for-byte after writing. If the entry ever drifts from the
brief, the program refuses loudly and writes nothing.

## Entry

- Competition: [One Emoji for the Market Today](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7) on make.fun
- Prize: $2 total (1st $1, 2nd $0.60, 3rd $0.40)
- Gate: `/output/entry.txt` must be UTF-8 text of 1 to 280 characters, not only white space; the judge wants exactly one emoji, no words.

## License

MIT — see [LICENSE](LICENSE).
