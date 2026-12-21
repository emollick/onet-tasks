Rachel, the March register is corrected and ready to load. I checked all 168 lines against the contract list and change notices 021 to 038. I also rebuilt the batch separately from those two sources, and it matches the corrected register on every line.

| | Lines | Amount | Tax | Total |
|---|---|---|---|---|
| As run | 168 | 166,180.98 | 12,494.53 | 178,675.51 |
| Net corrections | (1) | (2,238.84) | (309.47) | (2,548.31) |
| **Corrected** | **167** | **163,942.14** | **12,185.06** | **176,127.20** |

I changed 22 lines, removed 3 and added 2:

- **Removed:**
  - M-1294 was billed twice, under the old and new agent.
  - M-1315 is quarterly and not due until April.
  - M-1482 ended 2/28.
- **Added:**
  - M-1980 is a new contract that was never keyed.
  - M-1112 needed a February charge for Car 3, which went back in service 2/17.
- **Largest fix on a single line:** the M-1191 suspension credit was keyed as a charge, an $813.10 swing.

**It isn't only the temp's keying.** 13 of the 27 corrections trace to change notices. The other 14 are missed, early or over-cap increases, tax codes, a missing PO, a missing prepay discount, a transposed price and the off-cycle M-1315 line.

**For Samir:** seven posted invoices have the same mistakes, a net $233.23 under-billed. None of it goes through this run.
- **M-1492:** January and February were billed at the old price.
- **M-1560:** February was billed at the old price.
- **M-1964:** January and February were billed with no tax.
- **M-1973:** January and February were billed at the NYC rate instead of Westchester.

Two things to act on:
1. **Check the billing system setup for those four contracts.** They were wrong in posted billing and again in March, so the setup itself looks wrong. If it isn't fixed, April will likely repeat them.
2. **M-1964 (Mott Haven Youth Alliance) will see sales tax for the first time, $35.46.** Their exemption certificate was requested 1/6 but isn't in as of the 2/2 log, and no later notice shows it. The one on file belongs to the prior owner. You may want someone to call them before Friday.

I also updated the batch control tab from the original file so it agrees with the new totals.

The workbook is `output/MNT-2603_prebill_corrected.xlsx`.
