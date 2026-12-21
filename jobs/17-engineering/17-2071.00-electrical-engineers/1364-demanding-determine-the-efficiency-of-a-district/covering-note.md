Vernon,

The workbook and the two-page memo are ready. System efficiency for the year was **96.26 percent**, which could be off by 0.20 point. We put in 56,043,797 kWh and delivered 53,945,284.

| | Feeder 11 | Feeder 12 | Feeder 21 | Feeder 22 | System |
|---|---|---|---|---|---|
| This year | 95.76% | 97.46% | 97.29% | 93.47% | 96.26% |
| Year ending June 30, 2029 | 95.70% | 97.45% | 97.29% | 95.05% | 96.28% |

**Theft sweep:** the numbers do not support it. Feeder 22 does lose the largest share of its energy. But 61 percent of that loss is in 26 energized transformers with no customers. The unexplained part is 10,045 kWh, less than one house uses in a year. It could be off by 36,456 kWh.

**What to do first**
1. **Tarpon Cold Storage:** its new meter was set at a multiplier of 160, not 240, on November 12. That left 688,790 kWh unbilled through July 24. Read the CT nameplate before anyone rebills. The files do not say how far back we may bill.
2. **Commerce Park:** de-energize the seven empty transformers. That saves 198,151 kWh a year.

The other steps are in the memo, each with its kWh.

**Corrections to the source data**
- **DP2 meter:** it adds the loss of Bay Counties' own transformer to our reading. I took that out.
- **Feeder 21 SCADA:** it shows reverse flow as load. I rebuilt it from the DP2 meter.
- **Feeder 22 SCADA:** it was stuck on one value for four days in August 2025. I rebuilt those days the same way.
- **Section 11-C:** its return to Feeder 11 was never logged. I set it at 2 p.m. on December 3, where SCADA shows the step. This moves energy between Feeders 11 and 12 but does not change the system figure.

**Where to be careful**
- **Loss split:** the total is measured, but the split rests on the 2023 planning model and my own error estimates. Primary conductor loss could be off by 20 percent.
- **Single months:** one month's efficiency can be off by 2 points, because meters are not read at month end. Use the year for decisions.
- **Gulfline Corrugated:** its use fell by a third after its November meter change. The Feeder 12 balance says the meter is right, but someone should call them.

The workbook is 11 MB with live formulas. Start at the Summary sheet; the assumptions and data corrections each have their own sheet.

Files are in /work/output:
- Efficiency_workbook_2025-26.xlsx
- Efficiency_memo_2025-26.docx
