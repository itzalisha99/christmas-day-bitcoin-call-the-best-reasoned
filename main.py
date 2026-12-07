"""Christmas Day Bitcoin Call: the best-reasoned BTC forecast.

Writes one tight Bitcoin outlook to /output/entry.txt: where BTC stands now,
the few drivers that matter into the end of 2026, and one Christmas Day price
call with a range and a stated confidence. Gate: UTF-8 text, 1-800 chars.
"""

import os

ENTRY = (
    "Bitcoin trades $47,486 on 7 Dec, up 7.3% in 24 hours, after the 2 Dec "
    "post-quantum panic cut it from $58,935 to a $40,833 low on 5 Dec. The "
    "panic had no present cause: the NSA/CISA warning is about a future "
    "threat, and no quantum computer that can attack Bitcoin exists "
    "(earliest plausible ~2030). The selling was concentrated, not "
    "structural: a record $715.6M of spot ETF outflows hit on 3 Dec, then "
    "buyers stepped in - BTC is up 16% off the low in two days and has "
    "reclaimed the 4 Dec close of $45,500. With 18 days to Christmas the "
    "bounce should extend but not retrace the whole crash; the Fed decision "
    "on 9 Dec is the next risk. Call: $54,000 on Christmas Day, range "
    "$50,000-$58,000, confidence 55%. Wrong if: BTC closes a day below "
    "$42,000, or the Fed surprises hawkish on 9 Dec."
)


def verify_written(path):
    """Read the file back and prove it is the gate-valid entry we meant."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    assert text == ENTRY, "entry.txt differs from ENTRY"
    assert 1 <= len(text) <= 800, f"gate: {len(text)} chars, need 1-800"
    assert text.strip(), "gate: entry is only whitespace"
    assert "Christmas Day" in text and "$54,000" in text, "call missing"
    print(f"verified: {len(text)} chars, call present, gate OK")
    return True


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")
    verify_written(path)


if __name__ == "__main__":
    main()
