Angela,

The November carbon risk report (two pages) and its supporting workbook are ready. One item is out of line: WA-EY27 cover is below its band.

| | November | October | Status |
|---|---|---|---|
| WA-EY27 cover (band 40% to 80%) | 37.2% | 44.4% | **Outside** |
| Other five cover buckets | In band | In band | Within |
| Net ten-day VaR (limit $750k) | $607k, 80.9% | $618k, 82.3% | Warning |
| Largest net stress loss, S5 (limit $3,000k) | $2,155k, 71.8% | $2,384k, 79.5% | Within |
| Unrealized gain | $2,003k | $1,443k | n/a |

- **WA-EY27:** Rev 4 adds 5,500 allowances to Kelso's 2027 forecast; on Rev 3, cover would be 42.8%. Getting back to 40% takes 1,170 allowances, or 2 Dec-27 lots.
- **VaR:** Rev 4 also keeps VaR on Warning. On Rev 3 volumes it would be $585k.

**Please check before it goes to Joseph**
1. **The recommendations are my judgment.** The report recommends 3 WCA lots, because with 2 a 5.4% fall in WCA would breach the band again. It also offers 2 Dec-27 EUA lots as an optional way to clear the VaR Warning.
2. **I added a paragraph on December expiries.** All 153 Dec-26 futures lots expire before the next report, starting with EUA on December 14. Taking delivery of all of them would need about $7.5 million. I assumed they can be delivered or rolled; please confirm the plan.

**Question for you (not in the report)**
- Do the 2028 buckets move to the 80% to 105% band at the January month-end? Section 7 read literally says they do. On November 30 figures all three would fall short: CA-EY27 by 37 lots, WA-EY27 by 18 and EU-EY27 by 23. You may want to raise this on Tuesday.

**For Nicholas**
- Start at the "Report tables" sheet, which follows the report's order. "Commentary support" covers the figures in the text.
- Valuation, cover, VaR, stress, sensitivities and limits are live formulas. The scenario P&L by position and the what-if VaR figures are pasted from a Python run.
- As a method check, I re-ran October and got net ten-day VaR of $616k against the published $618k. It is approximate, because October's vols, curves and offset marks, and 21 of its scenarios, weren't in the files.
- Some totals differ by 1 from their rounded parts; the report has a note on this.

Files are in output/:
- carbon_risk_report_2026-11.pdf
- carbon_risk_workbook_2026-11.xlsx
