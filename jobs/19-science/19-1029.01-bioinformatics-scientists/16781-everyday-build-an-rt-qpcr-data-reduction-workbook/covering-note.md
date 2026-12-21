Gary,

The workbook is attached with SB-2531 loaded. The SB-2531 numbers agree with my separate calculation, and no acceptance check fails. I tested it in LibreOffice, not Excel 2019. Please have Omar open it on a bench PC, re-paste one plate and print Results before Fatima uses it.

**Check against the separate calculation:** I redid SB-2531 from the raw exports in Python. Every curve, sample status and Ct, M value, fold change, interval, p value and call agrees, to better than 1 part in a billion. I ran the same comparison on made-up studies of up to 12 plates, 8 groups and 4 reference genes, with failed plates and REPEATs, and those agree too.

**Acceptance checks**

| Check | SB-2531 |
|---|---|
| 6.1 Standard curves | Pass, 8 of 8 plates; efficiency 91.5 to 98.2%, R² at least 0.9995 |
| 6.2 NTC and NRT | Pass; the late wells on P1 to P3 are more than 15 cycles after the latest sample |
| 6.3 Reference genes | Pass; highest M is 0.160 |
| 6.4 Positive control | Pass; *cyp1a* is UP, 48.6-fold |
| 6.5 Solvent control | Pass; nothing called |

**Calls in the WAF groups**

| Gene | W10 | W100 | W1000 |
|---|---|---|---|
| *cyp1a* | NC | NC (1.71) | UP (6.38) |
| *gstp1* | NC | NC (1.34) | UP (3.04) |
| *hsp70l* | NC | NC | NC |
| *cyp19a1b* | NC | UP (2.20) | UP (7.67) |
| *vtg1* | NC | NC | UP (17.89) |

**For Fatima's report**
- ***cyp1a* and *gstp1* at W100:** both are statistically significant (adjusted p 0.009 and 0.042) but under 2-fold, so the SOP calls them NC.
- ***hsp70l*, 2531-W100-3:** this pool is a REPEAT, so W100 is tested on 3 pools. The run log blames a loose tip and says a repeat needs a fresh dilution. Whether to rerun it is your decision.
- ***vtg1* at W1000:** treat 17.9-fold as approximate. One control pool is ND, and all four control pools read later than the lowest standard in the fit. The SOP has no limit for that.
- ***vtg1* positive control:** NQ, because 3 of 4 pools are ND. It is not the marker gene, so 6.4 is unaffected.

**What I added or decided**
- **Input check:** the workbook compares each export's gene and sample names with Setup. It withholds that gene's results if they don't match.
- **Where the SOP is silent:** my readings are listed on the Instructions sheet, for example ties in rule 4.6 and fold change left out when n<3. Please confirm them with Omar. No tie or n<3 case occurs in SB-2531.
- **Locking:** everything except the input cells is locked with no password. The one exception is the chart on Results, which Fatima needs to be able to copy.
- **Pasting:** the bench must use Paste Special > Values, because an ordinary paste can lock the cells.

Kai

Attachment: `output/MB-014_qPCR_Workbook_SB-2531.xlsx`
