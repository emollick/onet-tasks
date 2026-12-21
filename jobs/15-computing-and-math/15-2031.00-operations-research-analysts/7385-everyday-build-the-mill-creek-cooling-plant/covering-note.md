The availability workbook and the one-page block diagram for Mill Creek are done and ready for Scott's check on Wednesday. Every tag and availability on the diagram matches the workbook. The plant as built should expect **14.46 short hours a year**, an availability of 0.998349.

| Load | Hours per year | Availability | Short hours |
|---|---|---|---|
| Up to 1,200 tons | 5,087 | 0.999207 | 4.04 |
| Over 1,200 to 1,800 tons | 1,634 | 0.999073 | 1.52 |
| Over 1,800 to 2,400 tons | 1,030 | 0.998690 | 1.35 |
| Over 2,400 to 3,600 tons | 1,009 | 0.992507 | 7.56 |

**Most hours owned per year:**
- NET-1: 4.12
- CH-1: 3.59
- CH-2: 2.95
- CH-4: 2.33
- loss of both utility services together: 2.12
- CH-3: 1.42

**The two MS-04 rules**
- **Small counts:** the transformers, SWGR-1 and HDR-1 have no failures on record. The PLC pair has one (25-1020). All of these take both MTBF and MTTR from the library; everything else is valued from the record.
- **Shared events:** the losses of both services on 05/20/2025 and 12/28/2025 are counted once each, as their own block in series. They are out of the UTIL-A and UTIL-B counts. I tagged the block SE-UTIL, which is not on the plant register.

**Record items Scott may ask about**
- 25-1040 and 25-1042 (CH-1) are one outage, and so are 25-1044 and 25-1045 (CT-4).
- DP-2 was still out on 26-1060 when the record ended. It is cut off at 65.5 hours, so the real repair was longer than the model shows.

**Changing a repair time:** Deepa types it in a yellow what-if cell, on Unit values for one unit or Group values for a whole pool. The year and the ranking then move, and the Results sheet says a what-if is in use. The diagram is fixed at the issued values and will not follow.

I rebuilt the model separately and it gave the same figures, both as issued and after seven test changes. I recalculated the workbook in LibreOffice, not Excel, so open it once in Excel before it goes out.

**To finish before issue**
- "Drawn by" on the diagram is blank for you to fill in.
- I dated both files 05/14/2026, Rev 0. Change that if you issue under another date.

Files are in /work/output:
- 26-017_availability_workbook_rev0.xlsx
- 26-017_reliability_block_diagram_rev0.pdf
