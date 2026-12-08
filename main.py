"""The Daily Solana Research Formula — entry writer (stdlib only).

Writes the workflow formula to the grader's output location.
Resolver order: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
-> /output/entry.txt -> ./entry.txt (last resort).
"""

import os
import sys

ENTRY_FORMULA = (
    "SOL-DAILY LOOP 06:55 UTC cron (Python, httpx, SQLite)\n"
    "1 PULL: CoinGecko SOL price+vol; Helius DAS transfers+mints; "
    "Birdeye trending; LunarCrush sentiment; Dune DEX vol. "
    "Cache SQLite; retry x3/2s; stale->reuse last good, Slack STALE.\n"
    "2 SCORE: z-score vs 30d baseline. ACT on 2+ signals: "
    "price +/-5% & vol 2x; mint inflow >$5M; "
    "sentiment >0.3 & DEX vol 1.5x.\n"
    "3 ALERT: Telegram #sol-alerts digest 07:05. "
    "Dedupe signal+day, mute 24h. "
    "3+ signals=P1 page on-call, else P2 digest.\n"
    "4 CLOSE 21:00: grade vs actual, log hit/miss; Fri retune. "
    "Helius 10/s, CoinGecko 30/min; $2/day cap; "
    "fail loud on 2+ stale."
)


def check_gate(text):
    """Mirror the sealed gate: 1-600 UTF-8 chars, not only whitespace."""
    if not (1 <= len(text) <= 600):
        raise SystemExit("gate fail: entry is %d chars, need 1-600" % len(text))
    if not text.strip():
        raise SystemExit("gate fail: entry is only whitespace")
    text.encode("utf-8")


def pick_output_target():
    """Pick the output file, honouring the grader's env contract."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    check_gate(ENTRY_FORMULA)
    target = pick_output_target()
    try:
        parent = os.path.dirname(target)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY_FORMULA)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(ENTRY_FORMULA)
        target = fallback
    print("wrote %d chars to %s" % (len(ENTRY_FORMULA), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
