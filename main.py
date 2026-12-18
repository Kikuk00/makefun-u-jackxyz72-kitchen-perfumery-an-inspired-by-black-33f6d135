#!/usr/bin/env python3
"""Write the Kitchen Perfumery Black Opium inspired-by recipe entry."""

import os

ENTRY = """BLACK OPIUM INSPIRED: 30.00g batch, 6.00g concentrate (20%), 8 notes, 14-day maceration
Weigh on a 0.01g kitchen scale: black coffee absolute 1.20g; vanilla absolute 1.30g; jasmine sambac absolute 0.80g; orange blossom absolute 0.70g; pear accord (ethyl 2-methylbutyrate 10% in ethanol) 0.40g; pink pepper essential oil 0.30g; patchouli essential oil 0.70g; Atlas cedarwood essential oil 0.60g. Concentrate = 6.00g. Add perfumer's alcohol (96% ethanol) 24.00g. Total 30.00g, about 35ml.
1) Put concentrate in a glass beaker; swirl to blend, warming in your hands if absolutes are thick. 2) Add alcohol slowly; stir gently 1 minute. 3) Pour into a dark glass spray bottle; cap and label with date. 4) Macerate 14 days cool and dark, shaking gently daily, then rest 3 more days before use.
Patch test: shake; one spray from 15cm on inner elbow; wait 24 hours. Use only if no redness or itching; stop if irritation occurs. Flammable: keep from heat/flame, eyes and children. Never on broken skin."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
