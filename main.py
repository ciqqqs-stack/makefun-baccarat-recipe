#!/usr/bin/env python3
"""Write one short DIY recipe recreating the Baccarat Rouge 540 scent
at home, from its public notes, to /output/entry.txt.

Original inspired-by blend built from the published note list
(saffron and jasmine on top; amberwood and ambergris in the heart;
fir balsam, cedar, sugar cane, ambroxan and oakmoss in the base),
not a copy of the commercial formula. Python 3 stdlib only.
"""

import os

ENTRY = """BR540 at Home — original inspired-by blend

Makes 10 ml eau de parfum. From a DIY perfumery supplier: saffron absolute 10%, jasmine absolute, amberwood 10%, ambergris tincture 3%, fir balsam absolute, cedarwood oil, sugar-cane accord, ambroxan, oakmoss absolute 10%, perfumer's alcohol, amber bottle.

Blend the concentrate (21 drops, ~1 ml), base first: amberwood 3, ambroxan 3, fir balsam 3, cedarwood 2, oakmoss 2 (kept low — IFRA limit). Then the heart: ambergris tincture 2, jasmine 2. Top last: saffron 3, sugar-cane accord 1. Swirl after each layer. The saffron-amberwood-balsam spine: leathery spice over warm amber, sweetened by resin.

Dilute with 9 ml perfumer's alcohol (~10% eau de parfum). Macerate 4 weeks cool and dark, shaking twice a week; sniff at 2 weeks — ready when the saffron has softened and the base rounds out.

Wear: 1 spray on pulse points (wrists, neck) — it projects strongly; do not rub. Patch-test first. Store cool and dark, date-labelled; use within 12 months."""

assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of gate range"
assert ENTRY.strip(), "entry must not be only whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
