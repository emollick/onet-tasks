Rosemary,

BS-118 Rev A (8 pages, both layout drawings inside) and the calculation workbook are done. Both doors meet both limits, but the margins are thin. One coat weight won't work for both, so I specified two.

| | D24 | D30 | Limit |
|---|---|---|---|
| Dew point margin, end of life, worst case | 2.12 K | 2.16 K | 2.0 K or more |
| Power, new film, worst case | 54.5 W | 81.0 W | 56 W / 84 W |
| Nominal sheet resistance | 33.8 Ω/sq | 20.9 Ω/sq | – |
| Silver coat weight | 53.0 mg/m² | 72.5 mg/m² | 90 mg/m² |
| Busbar | BB-6 | BB-10 | – |

**Materials:** NW-40 ink, TC-210 overcoat at 110 nm and OCA-22-100 adhesive. No other ink and overcoat set we have aged passes every rule.

**Why two coats:** D24 needs 32.9 to 34.7 Ω/sq and D30 needs 20.2 to 21.6. With D24's coat, D30's margin falls to 0.36 K. With D30's coat, D24 draws 88.1 W.

**Where it could go wrong**
- **Contact resistance:** we only have 24-hour readings. If it grew to ED-07's 1 % limit, with tail resistance and bar placement also against us, D24 would fall to 1.98 K. I suggest an aged contact test.
- **Ageing:** I allowed 9 %, and D24 runs out of margin at 11.9 %. D24's coat is also lighter than any coupon Soo-ah aged.
- **Ink:** this lot has never been coated, so Matthew must check the set-up web first. The 3.23 L left over would not cover a full repeat of D30.

**To close before Judy signs** (listed on page 1)
- We need supplier statements on PFAS and RoHS. Our records certify RoHS for the busbar foil only.
- We hold no outgassing data for the DT-25 tape or the busbar adhesive, and both sit inside the sealed unit.
- Bruckner needs to agree the tail end: 6 mm foil, with the last 10 mm bare.

**My assumptions, please check**
- I dated it 07/16/2026 and left "Prepared by" blank.
- The film size tolerance (+0/−1 mm), the 2 % set-up aim and the size check are mine, not ED-07's.
- I had no laser or laminator settings, so the spec points to Line 2's current recipes.

The workbook recalculates when you change an input; I tested it with other inks, bars and limits. A last cosmetic tidy of the workbook's cell spacing didn't get done; no numbers are affected.

Files are in output/:
- BS-118_RevA_build_specification.pdf
- BS-118_RevA_calculations.xlsx
