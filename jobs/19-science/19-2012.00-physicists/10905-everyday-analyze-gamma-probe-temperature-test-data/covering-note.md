The TR-26-018 report (six pages), the analysis workbook and the gain table are done. The table keeps the blank's format and needs no editing to load. There is one firmware question to settle with Kenneth before Friday, below.

**Kenneth's question: store one table per probe.** The common table keeps all three units within ±1.0 % only from −10 to +50 °C. Below that it fails:

| Crystal temperature | SN 0114 | SN 0116 | SN 0121 |
|---|---|---|---|
| −20 °C | +0.57 % | +0.81 % | **−1.62 %** |
| −30 °C | **+1.20 %** | **+1.57 %** | **−2.97 %** |

- **Uncertainty (k = 2):** about ±0.4 % for SN 0114 and 0116, and ±0.6 % for SN 0121. At −10 °C, SN 0121 is inside the limit by less than that.
- **Own tables:** every unit stays within ±0.3 %.

**SN 0121 misses the resolution limit at −30 °C.** It measures 8.47 ± 0.06 % against 8.0 %. The broadening is abrupt, reversible and similar at all energies, with no loss of peak counts. The data do not identify the cause. It is the only unit from its PMT lot, so lot and unit cannot be separated. The report proposes a tube swap and more units from that lot.

Requirements 7.2, 7.4 and 7.5 are met by all three units.

**Question for Kenneth**
- What does firmware 4.2 do outside −30 to +50 °C? The crystals reached −30.9 and +50.8 °C, just past the table ends. I assumed it extends the last segment. If it holds the end value instead, SN 0121 is −1.01 % out at −30.9 °C, a marginal miss even with its own table.

**Points reviewers may raise**
- **R06 is excluded.** It had 1 h of soak and the crystals were still cooling. R07 replaces it.
- **Gain drift:** all three units drifted down over the week, SN 0121 by 0.5 %. This meets 7.4, but it is the largest part of the uncertainty. Counting error is under 0.01 %.
- **Cold end of SN 0121's table:** it rests on a single accepted run.

The prepared-by and approved-by lines are blank for signature. Don't open and re-save the CSV in Excel, because it will strip the leading zeros from the serial numbers.

Files are in output/:
- TR-26-018_PR-220_temperature_test.pdf
- TR-26-018_analysis.xlsx
- gain_table.csv
