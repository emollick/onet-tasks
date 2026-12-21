Leticia, the ES-07 compliance check is done in one workbook. Five of the 16 monuments have a HOLD: three horizontal and two vertical. The other 11 are ACCEPT for both.

| Monument | Horizontal | Vertical | Reason for HOLD |
|---|---|---|---|
| FV-4A | HOLD | ACCEPT | The two FV-4A to FV-4B vectors differ by 17.2 mm, limit 10.4 (5.5.1). Local accuracy is 0.042 ft, limit 0.025 (5.6.4). |
| FV-4B | HOLD | ACCEPT | Same two failures as FV-4A. Only one occupation counts because the other has 58 min of data, minimum 90 (5.4.2, 5.4.6). Network accuracy is 0.041 ft, limit 0.035 (5.6.3). |
| FV-5B, FV-6A | ACCEPT | HOLD | Forward and backward level runs between them differ by 14.3 mm, limit 10.5 (5.7.2). |
| FV-6B | HOLD | ACCEPT | Its two occupations started 2 h 14 min apart by time of day, minimum 3 h (5.4.6). |

No whole-network test failed.

**For Dylan's Monday start**
- Pairs 1, 2, 3, 7 and 8 are fully cleared.
- Between FV-3B (S-202.066) and FV-7A (S-207.020), about 5 miles, only FV-5A is cleared for both.
- Re-running the failed level section could move accepted elevations by up to about 0.013 ft. A GNSS readjustment could shift accepted positions too; I did not estimate that.

**For your letter to Luz**
- **FV-6B:** The report says session S10 was added partly to fix FV-6A's late S05 start. FV-6B had the same late start and was not re-observed.
- **FV-7 pair:** The monuments are 743 ft apart, minimum 800 (5.3.2). This does not change their status, but you will need to decide whether to accept the spacing.
- **FV-2A and FV-7A:** Each has one rejected occupation, for antenna height and PDOP. Each still has two good ones, so no HOLD.

**Taken from the report**
- The data file does not have the chi-square sums, the equipment check dates, the static dual-frequency statement, or which control was held.
- I recomputed the constrained chi-square sum from their vectors and got 121.35 against their 121.31.
- The minimally constrained figure can't be checked without a readjustment, so I took it as reported.

The formulas are live and trace back to unaltered copies of Flint River's tabs. "Checked by" and the date on the record are blank for you to fill in.

Files are in /work/output:
- ES-26-0871_Walden-Byron_Control_Compliance_Check.xlsx
