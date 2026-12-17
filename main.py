"""Entry for make.fun bounty u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e."""
import os

ENTRY = (
    "Libre-inspired kitchen perfume, one 10.00 g bottle (original, not the formula). "
    "Use cosmetic-grade, alcohol-soluble materials within supplier IFRA limits.\n"
    "Top: mandarin 0.12 g, blackcurrant accord 0.04 g, petitgrain 0.04 g, lavender 0.20 g.\n"
    "Heart: orange blossom 0.20 g, jasmine 0.08 g; the lavender bridges top into heart.\n"
    "Base: musk accord 0.10 g, vanilla accord 0.10 g, cedarwood 0.08 g, ambergris accord 0.04 g.\n"
    "Carrier: perfumer's alcohol 9.00 g. Total 10.00 g.\n"
    "On a 0.01 g scale, weigh base, then heart, then top into a clean glass bottle; "
    "add the alcohol, cap and swirl until clear. Rest sealed, cool and dark for 14 days, "
    "swirling gently daily in week one, then decant into a spray bottle. Patch-test on the inner elbow for 24 hours "
    "before wearing and stop if irritated. Keep away from flames and eyes."
)


def main():
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.strip()
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
