**Subject:** RE: WIR-03 requalification data

Good morning Margaret,

WIR-03 did not meet the protocol, so it does not qualify for return to service. Seven of the nine criteria were met. AC-2 and AC-3 were not. The workbook is attached.

**What failed:** Air at L11 fell below 1.00 °C in both mapping runs. L11 is the right rack, rear, top shelf, in line with the Unit B discharge.

| Test | Lowest at L11 | Limit | Cold excursions |
|---|---|---|---|
| T1 empty | 0.51 °C | 1.00 °C | 12 |
| T2 loaded | 0.47 °C | 1.00 °C | 36 |

All 48 came at the end of a compressor run with Unit B in lead, and none with Unit A in lead. Simulated product in T2 stayed between 2.04 and 5.11 °C. The six warm excursions in T2 all followed door openings and are permitted.

**Probable cause:** The controller's Unit B return-air reading is about 1.2 °C too high.
- **Effect:** Unit B stops when the panel shows 3.0 °C, but the air is really near 2 °C by then.
- **Link to the repair:** that sensor was replaced on 04/02. Unit A, which was not worked on, reads correctly.
- **What we can't tell yet:** whether the fault is the sensor, its wiring or a controller setting. The cause sheet gives Brandon six checks at the unit, with what to expect from each.
- **Please don't raise the Unit B set points:** that would only hide the error.

**For you, Christina and Cynthia:**
- **Retest:** T1 and T2 need at least a full Unit B turn once the reading is corrected. I estimate L11 would then bottom out near 1.6 °C. The front top shelves will run warmer, and one T2 door opening would have come right up to the 15 min limit.
- **Door-open test:** T3 ran with Unit A in lead only, so Unit B's recovery is untested. The protocol doesn't require it, but it is worth deciding before the retest.
- **EMS probe:** it never read below 2.9 °C in Unit B's turns, so its low alarm would not catch this fault.
- **Logger VL-2107 (L04 in T1):** its battery was changed before the post-study check. I counted it as passing; Cynthia may want to take a view.

The controller clock runs an hour behind local time, so I added 1 h to all its event times.

The results are live formulas back to the raw exports, and "Notes and trace" follows one reading all the way through for Cynthia. The prepared-by and checked-by lines are blank for signature.

Wei

Files are in /work/output:
- WIR-03_requalification_analysis.xlsx
