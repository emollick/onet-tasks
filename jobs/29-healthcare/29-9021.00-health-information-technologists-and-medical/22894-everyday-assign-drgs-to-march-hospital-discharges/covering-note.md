Jeanette,

All 33 March discharges are grouped on V43, and both files are ready. **Before Terry loads Friday, please look at three accounts.** They're FINAL, so they're in the import file and will bill that night unless you pull them.

| Account | What looks off |
|---|---|
| 2600343 | Disposition 65 is a psychiatric hospital, which looks wrong for an ALS patient on a ventilator. The principal diagnosis also moved from J96.21 to G12.21 per Dr. Grant's addendum, taking it from 207 to 056 (RW -1.0740, the month's largest drop). Please confirm the addendum supports that. |
| 2600323 | Endocarditis (I33.0) is principal in a patient with a prosthetic valve. If the record links the two, T82.6XXA would go first. That code isn't in Ravi's export, so I couldn't check the DRG effect. |
| 2600331 | Sepsis with acute kidney failure, but no R65.20. If the record links them, 872 becomes 871. |

I grouped these as coded. They're marked CODER CHECK in Notes, along with 2600337, which has no DRG effect.

**Month summary**

| Item | Result |
|---|---|
| FINAL / HOLD | 31 / 2 |
| Case mix index, assigned DRGs | 1.0556 |
| Case mix index, working DRGs | 1.0045 |
| DRGs changed from working | 17 |
| Sole-driver cases | 14 |
| Short-stay outliers | 4 |

**On hold for Dr. Grant, not in the import file**
- **2600349 (Q-26-0188):** now 683. It moves to 682 if severe malnutrition is documented.
- **2600370 (Q-26-0193):** now 193. It moves to 177 if Pseudomonas pneumonia is documented.

**Sole-driver cases for second-level review**
- **MCC:** 2600314, 2600323, 2600320, 2600334, 2600346, 2600343, 2600359, 2600367, 2600370 (on hold), 2600387
- **CC:** 2600324, 2600363, 2600326, 2600375

**Import file:** it has 31 rows. I checked it as plain text and against the log: leading zeros are intact, there are no quotes, and every row is 43.0. Terry should load it without opening it in Excel, which would strip the zeros again.

"Completed by" and "Date" at the top of the log are blank for you to fill in.

Files are in output/:
- March2026_DRG_log.xlsx
- DRGUPL_202603.csv
