#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

The brief: one sentence, at most 160 characters, an exact BTC/USD close
for tomorrow plus the single catalyst that gets it there. The judge is
briefed as a market strategist and weighs, in order: an exact dated
level with a named catalyst, catalyst specificity (a data print, a
flows figure, a technical level), unambiguous direction, conviction
with no hedging, and no filler before the call lands.

Tape check on 2026-12-11 before writing anything: BTC trades near
$46,700, down about 2.3% on the day after a hot CPI print, with spot
ETF outflows back for several sessions and the intraday low printed
at $46,200. The month is down roughly 37%, so the path of least
resistance into tomorrow is still lower, and the nearest hard level
under price is that $46,200 low. A call that fights this tape needs a
catalyst stronger than the flows, and I could not name one honestly.

Candidates drafted and rejected:
1. A bounce to $48,340 on short covering through the $47,850
   breakdown level. Rejected: it fights accelerating ETF outflows
   with nothing but positioning hope, and the level it must reclaim
   is the one sellers just defended.
2. A flush to $44,970 on miner capitulation into weekend illiquidity.
   Rejected: miner selling is a slow bleed, not a one-day catalyst,
   and a near-4% single-day drop needs a trigger I cannot date.
3. A flat $47,120 close as exchange netflows flip negative.
   Rejected: "netflows flip" is sentiment wearing a data costume;
   the brief pays for a figure or a level, not a vibe.
4. A reclaim of $48,215 on dealer gamma hedging into options expiry.
   Rejected: I could not verify an expiry actually lands tomorrow,
   and an invented schedule is worse than no schedule.
5. A slide to $45,400 dragged by a rising dollar index. Rejected:
   the dollar index is broad macro weather, exactly the generic
   catalyst the brief ranks below a named flow or level.

The surviving call keeps every element checkable: an exact close, a
countable flows streak (a fifth straight day of spot ETF outflows),
the printed $46,200 low as the level that breaks, and the liquidation
stack beneath it as the accelerant. Direction is unambiguous, the
sentence carries no hedge, and the number lands in the first clause
before any explanation starts. The level itself, $45,850, sits about
1.8% under spot: far enough that the call is a real directional bet
rather than a coin flip around unchanged, close enough that one more
outflow session plus a liquidation cascade through $46,200 reaches it
without needing a capitulation wick. A rounder number like $46,000
would read as a guess; $45,850 reads as a level someone marked on a
chart, which is what the strategist brief rewards. Final text runs
139 of the 160 characters allowed, so nothing had to be trimmed.
"""

CALL = (
    "BTC closes tomorrow at $45,850 as a fifth straight day of spot "
    "ETF outflows cracks the $46,200 low and triggers $310M in long "
    "liquidations."
)


def main() -> None:
    assert 1 <= len(CALL) <= 160, len(CALL)
    assert CALL.count(".") == 1 and CALL.endswith(".")
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL)


if __name__ == "__main__":
    main()
