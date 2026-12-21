Kathryn,

The RM-07 check workbook is done. The ETRM overstates the portfolio by $137,875, and 22 of 38 deal lines break. Shirley should book the check-model totals, not run ME0731-02:

| Book | Book this | ETRM | ETRM minus check | Lines that break |
|---|---|---|---|---|
| LOAD | $619,194 | $679,895 | $60,701 | 10 of 17 |
| HYDRO | $757,546 | $759,540 | $1,995 | 4 of 6 |
| GENGAS | $246,921 | $313,496 | $66,575 | 5 of 10 |
| CAPACITY | $3,417,402 | $3,426,007 | $8,605 | 3 of 5 |
| **Total** | **$5,041,063** | **$5,178,938** | **$137,875** | **22 of 38** |

Don't take comfort from the small HYDRO and CAPACITY differences. The errors offset each other, and without netting they come to about $805,000.

Every break is traced, and each re-run comes back inside tolerance. Net effect of each cause on the ETRM total:

- **T1, 2027 holidays (+$56,303):** The ETRM has no 2027 NERC holidays loaded.
- **T2, Sumas gas vols (–$125,975):** The ETRM is still using the June 30 vols.
- **T3, TB-26-0015 (+$155,965):** The signed June amendment, which cuts Nov and Dec volume, was never entered.
- **T4, TB-26-0062 (+$51,962):** This deal was confirmed July 31 but is not in the ETRM. It is worth a $51,962 loss, and I included it in LOAD.
- **T5, discount interpolation (–$380):** The ETRM does not interpolate the way RM-07 says. No deal breaks because of it.

With all five applied, my model matches every ETRM line to within a cent.

**My calls where RM-07 is silent**
- A book shows "Break" if any line in it breaks, because RM-07 has no book-level tolerance.
- Where T1 and T2 hit the same deal, I shared their small joint effect equally. The largest is $836.
- Heat rate options use Kirk. A separate numerical check puts all four deals inside tolerance.

**Worth asking Carl:** Did the June 30 run have the same holiday gap? Most of the affected 2027 deals were already on the books. I had no June extract to test.

**For August:** The steps are on the Control tab. Set the five causes to N before you start, and rewrite the cause wording, which is typed. I tested the roll with made-up August files and it worked. I recalculated the workbook in LibreOffice, not Excel, so please open it once in Excel before Thursday.

The workbook is `output/RM-07_Independent_Check_2026-07-31.xlsx`. The front tab prints on one page, and Carl's tickets are on the Breaks tab.

Oscar
