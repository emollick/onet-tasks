Ms. Morgan,

I've completed the DVT2 workbook and the CHARDB load file for HWV-26-0217. **DVT2 does not meet HRS-6400 Section 5.** Of the 33 requirement lines, 30 are Pass, 2 are Marginal and 1 is Fail.

**Outcome of the DVT1 items, plus one new item**

| Item | Requirement | DVT2 result | Outcome |
|---|---|---|---|
| OI-1 | 3V3_IO ripple (112) | Max 34.9 mVpp against 33; 5 of 10 units over, only at -40 °C, 30 V; Cpk 0.06 | **Open, Fail** |
| OI-2 | 0V85_CORE undershoot (123a) | Max 18.0 mV against 25; Cpk 3.39 | Closed |
| OI-3 | 2V5_VPP to 1V2_DDR gap (144) | Min 1.38 ms against 0.50; Cpk 5.37 | Closed |
| OI-4 | 0V85_CORE DC voltage (106) | Inside limits; Cpk 1.24, same as DVT1 | **Open, Marginal** |
| OI-5, new | 0V85_CORE to 1V8_AUX gap (142) | Min 0.56 ms against 0.50; Cpk 0.79 at -40 °C; DVT1 Cpk was 6.95 | **Open, Marginal** |

**For the February 17 review**
- **OI-1 blocks exit.** TP-6418 requires a verified fix for every Fail. The larger C318 cut ripple by about 24 %, but the rise at cold is unchanged. I propose a different capacitor type or added ceramics.
- **OI-5 is most likely a side effect of the OI-2 fix.** The added capacitance slows the 0V85_CORE ramp by about 54 %, which uses up the gap. I propose delaying 1V8_AUX by about 0.4 ms.
- **OI-4 and OI-5 need Mr. Hernandez's disposition.** For OI-4 I propose raising the set point by about 4 mV.
- **The proposed changes are estimates from the DVT2 data.** They have not been tested on hardware.

**Data used**
- Results come from the 30 Valid runs, with each bench's own shunt value. The two Void and two Correlation runs are excluded.
- Four overload readings were dropped; every condition kept at least three good scans.
- The load file has 3,810 rows, 5 of them out of limits. I recalculated every row separately from the raw files, and it agrees with the workbook.

**Before you issue it**
- "Prepared by" on the Summary sheet is blank for you to fill in.
- OI-5 has no owner yet. OI-1 and OI-4 keep their DVT1 owners, B. Zhou and R. Hall.
- The Plots sheet shows only the three lines not at Pass, following the DVT1 rule, so 123a and 144 no longer appear there.

Files are in output/:
- CPB640_DVT2_characterization_summary.xlsx
- CPB640_DVT2_chardb_load.csv
