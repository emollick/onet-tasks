Cheryl,

OPS-100 Rev 7 and the completed OPS-F-12 are ready for your check. Of the 58 Rev 6 lines, 21 do not meet PTO 26-0417. Rev 7 adds four lines: 18A CO lb/h, 19A daily opacity, 23A ammonia slip and 27A quarterly urban wood metals sample. Signature and date cells are blank.

**The plant cannot start November 1 the way it ran in September**

| Line | September average | Rev 7 normal | Alarm / action / limit | Change needed before November 1 |
|---|---|---|---|---|
| 16 NOx, lb/MMBtu | 0.094 | 0.065 – 0.074 | 0.075 / 0.079 / 0.083 | **Over the new limit.** Raise urea. |
| 17 NOx, lb/h | 5.6 | 3.7 – 4.7 | 5.1 / 5.4 / 5.7 | Over the action limit. Same fix. |
| 10 Urea, gph | 11.5 | 15.5 – 17.0 | 17.4 / 17.9 / 18.3 | Start at about 16.3. |
| 3 Heat-to-steam constant | 1.590 | 1.625 (fixed) | – | Enter the new constant in the DCS. |

- **Urea range:** it is narrow, and I set it from September and August 18 test data. At 16.3 gph I estimate NOx near 0.069. Prove that with full 24-hour blocks in October.
- **Upper end of urea:** in the test, more urea came with less ESP power, so do not go above 17.0 to chase NOx.

**DCS load on October 29**
- Lines 13, 16, 17 and 18 move to new tags because their averaging periods changed. Lines 18A and 19A put alarms on two more tags.
- PTO 21-0417 stays in force until 00:00 on November 1. Josiah should keep the old alarms on JI-5200.24B, NOX-RATE.3H, NOX-MASS.3H and CO-CORR.3H until then, and clear them afterward.

**Other work before November 1**
- Clear plywood and OSB from the yard, since storing it is now prohibited too. Get new supplier certifications.
- Change the start-up procedure: 12 hours maximum, ESP on by 250 °F, urea in service at 1,600 °F.
- Set up every shift to phone the District within two hours.
- Stop deleting records at three years. The permit now requires five.

**Please check; these figures were not in the papers I had**
- Rolling 12-month wood fired, against 31,990 BDT
- Monthly urban wood share, against 15%
- EG-1 test hours so far in 2026, against 30
- Monitor data availability, against 95%
- Ash silo filter readings, against 6.0 in. w.c.

**My judgment calls**
- **Lines 1 and 15:** I reset both normal ranges so steam, heat input and generation can all be held together. Steam is now 35.1 – 39.0 klb/h and generation 3.45 – 3.80 MW.
- **Line 11 (multiclone):** its permit condition is gone, so it stays as an operating setting.
- **Line 30 (ash moisture):** it stays at 20%, tighter than the permit's 15%.
- **Line 32:** I matched the wording to the permit, so a reading of exactly 20% opacity counts. I left it at Rev 3 as a clarification.
- **Lines 6, 7 and 14:** they now print "instant", as in the tag list. The settings are unchanged.

**Questions for you**
1. Should Section 5.2 change? It requires recovery within one hour, which a 24-hour or 30-day average cannot show. I left it as written and suggest crews judge recovery on the live reading.
2. Do you want a hearing on any condition? By my count the request must reach the District by November 4, 30 days from its October 5 letter.

Files are in output/:
- OPS-100_Rev7_Operating_Performance_Specification.docx
- OPS-F-12_Compliance_Review_Matrix_OPS-100_Rev7.xlsx
