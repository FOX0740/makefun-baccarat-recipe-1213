"""Write an original inspired-by home fragrance recipe to /output/entry.txt."""

import os

ENTRY = """Rouge at Home (original inspired-by blend, not the proprietary formula)
Makes 10 ml at about 18%.

You need (perfumery suppliers): ambroxan 10% in DPG, woody-amber/amberwood accord, jasmine absolute 10%, saffron tincture/accord, cedarwood oil, fir balsam absolute 10%, IFRA-compliant oakmoss accord, ethyl maltol 10% (sugar-cane sweetness), perfumer's alcohol.

In a glass vial, base first (drops): ambroxan 28, amberwood 18, cedarwood 6, fir balsam 5, oakmoss 2, ethyl maltol 8. Swirl. Add heart/top: jasmine 14, saffron 9. Rest 24 hours, sniff on a blotter: +2 jasmine if too woody, +3 ambroxan if too faint.

Top to 10 ml with perfumer's alcohol (about 1.8 ml concentrate = 18%; softer 15%: 1.5 ml concentrate + 8.5 ml alcohol). Shake and macerate dark/cool 2-4 weeks, shaking every few days; sweetness rounds out, saffron settles.

Patch-test first. Spray 1-2 mists on pulse points, do not rub; projection is strong. Store upright away from heat/light; use within a year.
"""


def main() -> None:
    # Gate check: UTF-8 text, 1-1000 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    # Read back and verify exactly what was written.
    with open("/output/entry.txt", encoding="utf-8") as fh:
        assert fh.read() == ENTRY


if __name__ == "__main__":
    main()
