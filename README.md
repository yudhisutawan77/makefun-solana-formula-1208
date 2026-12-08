# The Daily Solana Research Formula

![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)
![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/yudhisutawan77/makefun-solana-formula-1208/rank.svg)
![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/yudhisutawan77/makefun-solana-formula-1208/reward.svg)

Entry for [The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) on [make.fun](https://make.fun).

`main.py` (Python stdlib only) writes a practical daily Solana market-research
and alerting workflow formula to `/output/entry.txt`: a 06:55 UTC loop that
pulls CoinGecko, Helius, Birdeye, LunarCrush and Dune data, scores signals
against a 30-day baseline, alerts via Telegram with dedup and severity
routing, and self-grades every evening. Entry text is 597 characters, inside
the 1–600 character gate.

Run: `python3 main.py` (honours `ENTRY_OUT`, then `MAKEFUN_OUTPUT_DIR`,
then `/output/entry.txt`).
