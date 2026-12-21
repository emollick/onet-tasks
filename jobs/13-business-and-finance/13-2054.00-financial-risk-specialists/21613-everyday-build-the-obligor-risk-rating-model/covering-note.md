Janice,

The rating model is ready: one Excel workbook with all 41 obligors graded and the 12/31/25 book run through it. I rebuilt the grades and expected loss separately as a check, and every obligor matched.

**What it shows**

| | Obligors | Exposure (EAD) | Expected loss (EL) |
|---|---|---|---|
| Grades 1 to 7 | 39 | $33.05M | $356,757 (1.08% of EAD) |
| Grade 8, shown apart | 2 | $1.59M | $699,367 |

- **Reserve:** For Opal, 1.75% of net investment on grades 1 to 7 is $572,387, which is $215,629 more than the expected loss. Expected loss covers 12 months only. If the reserve is meant to cover the life of the contracts, the real gap is smaller.
- **Grade 7:** Four obligors make up 59% of the grades 1 to 7 expected loss. One of them, High Desert Flatbed ($1.18M), was a B under the old ratings.
- **Adjustments:** Nine obligors end up at a different grade than their score alone would give. The Summary lists each one with the reason.

**PD curve:** I fitted one smooth curve to all ten years and applied the 0.25% floor. The PDs run from 0.25% at grade 1 to 16.83% at grade 7 and pass all three section 6 tests. The choice matters most at grade 7, where the observed rate was 22.22%. Using that instead raises expected loss to about $424,000, still under the reserve. At the top of grade 7's plausible range (about 37%), expected loss would pass the reserve by about $29,000. The reasoning is on the PD tab.

**Questions before the 19th**
1. Were the two contract modifications made for credit reasons? The file gives dates only, so I assumed yes. That moves North Fork Orchard from 4 to 5. Orchard City Cider stays a 6 either way.
2. Who back-scored the 12/31/2024 history? 37 of the 39 current obligors in it carry exactly their 12/31/25 scores, so later information may have been used. I left that year in. Without it, expected loss is $316,381.

**For Joshua:** The refresh steps are on the Read Me tab, and the weights and cut points are on Inputs. I tested it with made-up books dated 3/31/26 and the results held. The Checks tab flags a bad paste. It needs Excel 2019 or later. I recalculated and print-checked it in LibreOffice, not Excel, so please look at the print preview before giving Virginia the three-page Summary.

The file is `output/Risk_Rating_Model_2025-12-31.xlsx`.
