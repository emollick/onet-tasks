Frances, the workbook is done. 22 of the 24 units pass. Two units fail, and one order average fails.

| Serial or order | Failed on | Result | Limit | Outside by |
|---|---|---|---|---|
| **48213-07** | Ratio, tap D, phase 2 | −2.49% | ±0.50% | 1.99 points |
| **48213-07** | Ratio, tap E, phase 2 | +2.59% | ±0.50% | 2.09 points |
| **48240-03** | Total loss at 85 °C | 12,166 W | 12,031 W | 135 W (1.1%) |
| **48227** (order average) | No-load loss at 20 °C | 970 W | 950 W | 20 W (2.1%) |

**Omar, for the trucks**
- **48213, Monday:** nine units pass. Hold 48213-07. The order averages pass.
- **48240, Tuesday:** five units pass. Hold 48240-03. The order averages pass.
- **48227, Tuesday:** all eight units pass, but the order average does not. Wait for Frances's answer to the question below before releasing this one.

**Frances, one decision before Tuesday:** can 48227 ship with its no-load average over the guarantee? WI-T-118 says the average doesn't change the unit results, but it doesn't say whether the order can go. Holding back the worst unit doesn't fix it. Six of the eight are over 950 W, and without 48227-04 the average is still 961 W.

**Likely causes**
- **48213-07:** phase 2 reads tap E's ratio on D and tap D's ratio on E, on both runs. That fits two leads swapped at the tap switch.
- **48240-03:** stray loss is 26% of its load loss. The other five 1500s run 17 to 20%.

**How I worked it**
- **Runs not used:** I used the repeat runs for 48213-07 (ratio, taps D and E), 48227-05 (LV resistance) and 48240-05 (load loss). The earlier runs stay in the raw data, marked "Not used".
- **No unit pass/fail on two items:** WI-T-118 sets no unit limit for load loss, and unit efficiency is report only. 48227-04 (99.39%) and 48240-03 (99.45%) are under their order minimums, but both order averages pass.
- **Reduced current on the 1500s:** load loss was run at about 72% of rated current and corrected to full. WI-T-118 allows 50% or more.

**For Henry:** on the Calc sheet, each serial is one column, reading down from raw reading to result. Each step shows how it is worked and its WI-T-118 section. The formulas are live, and the front sheet prints on one landscape page.

The workbook is `output/Bay2_wk47_Test_Results_48213_48227_48240.xlsx`.
