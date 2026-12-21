The run sheet (all four tabs) and the one-page customer data sheet for job 26-0417 are ready. Design 26-0417-D1 meets every Rev B limit as designed and in all four ±2 % cases. This is a first draft: the calculations have not had an independent check, so please have someone check them before release.

**Design:** 8 layers, 599.8 nm total, thinnest layer 18.4 nm, SiO2 outermost. These are within the PS-204 rules.

| Requirement, per surface | Limit (%) | As designed (%) | Worst ±2 % case (%) |
|---|---|---|---|
| 450–700 nm, 0°, average | 0.75 | 0.40 | 0.49 |
| 450–700 nm, 0°, any λ | 1.75 | 0.64 | 1.08 |
| 450–700 nm, 30°, average | 1.00 | 0.51 | 0.55 |
| 450–700 nm, 30°, any λ | 2.00 | 0.94 | 1.22 |
| 905 ±10 nm, 0°, any λ | 1.25 | 0.39 | 0.79 |
| 905 ±10 nm, 30°, any λ | 2.00 | 0.72 | 1.31 |

**Isabella**
- **Tooling factors:** the new values are Ta2O5 0.8731 and SiO2 0.9327. The two runs of each material agree within 0.3 %, and the fitted thicknesses match the stylus steps within 1.1 nm.
- **N-SF11 witness glass:** this glass absorbs in the blue. I corrected for it using the uncoated disc scan. Without the correction, the SiO2 index at 450 nm comes out falsely high (1.509 instead of 1.477).

**Arjun**
- **Loads:** there are two, S1 then S2, with all 22 pieces in each. Estimated time is 3 h 17 min per run.
- **Controller:** leave its tooling at 100 %, because the set points already include the tooling factors.
- **Hold:** please do not coat on Thursday until Mr. Huang's approval is in. Check the S1 witness before coating S2.

**Nathan**
- **Before sending:** the data sheet needs Dr. Singh's signature and date. It does not disclose layer count, thicknesses or film constants.
- **If Mr. Huang asks about the chart:** reflectance climbs steeply below about 440 nm, reaching about 44 % at 400 nm. That is outside his specified bands, and the data sheet says so.

I dated the run sheet 17 August 2026. Please change that if it is signed on another day.

Files are in output/:
- F-231_26-0417-D1_run_sheet.xlsx
- 26-0417-D1_customer_data_sheet.pdf
