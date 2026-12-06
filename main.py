"""Call the Bitcoin number — u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.

Writes one Bitcoin price call to /output/entry.txt: a definite price number
for 00:00 UTC on 8 December 2026 plus one sentence of reasoning.

Live data snapshot at build time (2026-12-06 ~19:10 Asia/Bangkok / 12:10 UTC):
  - Spot: $45,090 CoinGecko (+5.22% 24h), $45,072.60 Kraken last.
  - 48h: $51,929 -> $44,970 (-13.4%) — a sharp flush, not a grind.
  - 24h low: $41,334 (CoinGecko hourly min); spot is +9.1% off that low.
  - Kraken 24h high: $45,345.60; 24h low $40,702.60; open $43,027.80.

The call rides WITH the live 24h bounce (not against it): the $41,334 low
held, dip buyers plus short-covering already lifted spot 9% in a day, and a
4H close above the $45,345 24h high opens the next shelf. Invalidation is a
4H close below $43,000 (back under the day's open: the bounce failed).
"""

ENTRY = (
    "Bitcoin prints $47,850 at 00:00 UTC on 8 December 2026: after the "
    "$41,334 low held, dip buyers and short-covering lifted spot 9% in a "
    "day, and a 4H close above $45,345 opens the $47,500\u2013$48,000 shelf; "
    "invalidated by a 4H close below $43,000."
)


def validate(text: str) -> None:
    """Gate: one definite number for the named moment + one reason sentence."""
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert "$47,850" in text, "entry must state one definite price number"
    assert "00:00 UTC on 8 December 2026" in text, "entry must name the moment"
    assert "invalidated by" in text.lower(), "entry must state an invalidation level"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be the number plus exactly one reason sentence"
    )


def main() -> None:
    import os

    text = ENTRY.strip()
    validate(text)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
