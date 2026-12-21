Danielle,

The reduction workbook and the LF-32 report for TR-26-0417 are ready for your review. **The pump does not meet the test request: four of six pumps meet every limit.**

| Pump | Hours | Result | Limits not met |
|---|---|---|---|
| DV-0214 | 1,000.3 | Not met | Head loss 6.2 / 6.5 / 7.0 % at 2000 / 3000 / 4000 rpm (limit 5.0); efficiency loss 3.6 / 3.9 / 4.4 points (limit 3.0) |
| DV-0211 | 611.7 | Not met | Leak rate 0.305 g/h (limit 0.10); total weep 52.2 g (limit 40) |
| DV-0203, DV-0205, DV-0207, DV-0216 | 1,000.3 | Met | None |

All six met the baseline requirements. DV-0216 came closest to a limit without going over, at 2.8 points of efficiency loss at 4000 rpm. DV-0211 is reported at 611.7 h and left out of the group means, per ETP-118 2.2.

**To trace a point:** start on the Points sheet. Each row names its three raw rows, and raw row numbers match the CSV line numbers. A separate calculation outside the workbook gave the same head, power, efficiency and loss values.

**Readings left out:** 4 of 867 scans, all voided in the run log. These are DV-0207 baseline 4000 rpm point 8 (8R used) and DV-0216 post 3000 rpm point 4 scan 2.

**Please check these in your review:**
1. **DV-0205 baseline, 3000 rpm, point 1.** It was retaken after a DAQ restart. The first reading is not in the export and the retake has no R suffix. I used the retake and reported it as a departure from 4.4.
2. **Coolant at 51 % on 11/04.** I used the 50/50 density table without correction. The effect of about 0.1 point on head loss is my own estimate, not from ETP-118. It changes no result.
3. **Spindle bearing replaced 10/28.** Tares rose for the five November pumps. Each run uses its own tare.
4. **Names on the form.** I filled in your name as reviewer and Vincent Montgomery's as approver. Signatures and their dates are blank.

The report is three pages plus one page of plots. It gives no causes or design comments. It does state the result by build lot: 3 of 3 pumps met from 26-231, and 1 of 3 from 26-238. Strike that line if you would rather leave it to Nadia.

Files are in output/:
- TR-26-0417_Reduction_Workbook.xlsx
- LTR-26-0417_Lab_Test_Report.docx

Kevin
