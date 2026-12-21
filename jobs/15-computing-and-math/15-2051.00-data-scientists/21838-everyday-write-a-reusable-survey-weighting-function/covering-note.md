Hi Barbara,

The weighting function is written and the 2026 survey is weighted, so Laura can start her tables from the data file. On the 2025 data, the function matches Frank's `wt_final` to all four decimals on all 662 completes. The check also compares every figure in his 2025 summary, and those match too.

**2026 results**

| | |
|---|---|
| Completes weighted | 786 (27 partials left blank) |
| Range of weights | 0.200 to 5.004 |
| Design effect | 1.78 |
| Effective sample size | 441 |
| Margin of error | 4.7 points |

- **Categories combined:** only men 18–29, with 27 completes, went in with men 30–44. Women 18–29 had 51, so they stand alone this year; in 2025 they were combined.
- **Largest headline change:** going without medical care because of cost rises from 24.9% to 29.3% once weighted.
- **Comparing with 2025:** owning or renting is a new raking variable this year. I ran 2026 without it, and no headline moved by more than 0.4 points.

**Before you file the summary**
- "Weighted by" is blank. Put the name in `WEIGHTED_BY` near the top of the 2026 script and run it again.
- "Date weighted" comes from the computer's clock, so it currently reads December 11, 2026. Running the script again will update it.
- I assumed the client is the same as in 2025. The field dates, July 13 to August 23, are the first and last interview dates in the data.

**Running it**
- **First step:** please run `hccs_2025_check.py` once on the shared machine; it should end with PASSED. I confirmed the code is valid for Python 3.11, but could only run it on a newer version.
- **Where files go:** keep the three scripts together, with the input files in the same folder.
- **What the check misses:** 2025 had no held-back addresses and no owner/renter question. For those I compared the 2026 weights with a separate calculation, and they agreed.

**For Kyle:** the how-to is at the top of `weighting.py`. He copies `hccs_2026_weighting.py` and edits the settings, codes, raking variables and column names. His targets, sample and codebook sheets need the same headings as the county's. If something is wrong, the script stops and says what to fix.

I added one stop that isn't in WS-03: if the completes or partials in the data don't match the field counts in the sample sheet, it won't run.

Files are in output/:
- weighting.py
- hccs_2026_weighting.py
- hccs_2025_check.py
- hccs_2026_data_weighted.csv
- hccs_2026_weighting_summary.xlsx
