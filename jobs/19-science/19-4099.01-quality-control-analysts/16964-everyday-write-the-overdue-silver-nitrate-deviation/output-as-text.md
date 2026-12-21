# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DEV-26-019\_Chloride\_Recalculation.xlsx

[Open the file](output/DEV-26-019_Chloride_Recalculation.xlsx) · Excel workbook, 88 KB

**Sheet: Read me**

| DEV-26-019 chloride recalculation |   |
|---|---|
| Attachment B to the deviation report. Titrant VS-26-031, titrator TIT-02, results of 2026-09-30 to 2026-11-17. |   |
| What it does | Recalculates every chloride result obtained with VS-26-031 since its last acceptable standardization (SOP-QC-021, 8.2 and 8.3) and compares it with the limit. |
| How to check it | 1. Compare Export with the titrator file. 2. Compare Standardization with the tracker sheets. 3. Read Checks: every line should say OK. 4. Follow any result back from Results to Runs to Export. |
| Recalculated (as-found N) | The worst case. Treats the titrant as 0.0991 N on every day, although it was still at full strength until about October 22. |
| Corrected by check std | The best estimate for a day. Mean result divided by the check standard recovery of that day. |
| Value that should stand | Reported value where the check standard was at its baseline. Otherwise the retest, or the check standard correction where there was no retest. |
| Baseline | Mean +/- 3 SD of the check standard over the 13 days the titrant was in its amber bottle. |
| Colors | Blue text: typed or pasted from a source record. Black text: formula. Yellow: reported value does not stand, or a key figure. |
| Export sheet | The titrator file as received. Dates are stored as dates; nothing else was changed and no row was removed. |
| Sheet | Contents |
| Results | One row per reported result. Source of Attachment A. |
| Certificates | Lots 6J021 to 6L005: value reported, value that should stand. |
| Check standard | Daily recovery, baseline, trend chart, test of the proposed alert limit. |
| Runs | Run-by-run calculation. |
| Standardization | Initial, as-found and replacement titrant. |
| Limits | Specifications, label values and formulas. |
| Export | TIT-02\_CL-AG\_export\_2026-09-30\_to\_2026-11-17.csv |
| Checks | Completeness and agreement checks. |
| Main figures |   |
| Assigned N, 2026-09-29 | 0.1003 |
| As-found N, 2026-11-13 | 0.0991 |
| Change, % | -1.1964 |
| Results reviewed | 35 |
| Reported values that do not stand | 18 |
| Checks not OK | 0 |

**Sheet: Results**

| Results recalculated, one row per reported result (source of Attachment A) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| % of label for concentrates and stability, % w/w for raw materials. Means of two determinations, rounded to 0.1. Yellow rows: the reported value does not stand. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Date tested | Type | Lot / sample | Product / material | Limit low | Limit high | Reported | Within limit? | Recalculated (as-found N) | Within limit? | Check std that day, % | Corrected by check std | Within limit? | Retest (VS-26-038) | Within limit? |
| 1 | 2026-09-30 | BULK | 6J021 | AC-2025 | 98 | 102 | 100.4 | Yes | 99.2 | Yes | 100.04 | 100.4 | Yes | N/A |   |
| 2 | 2026-10-01 | FP | 6J021 | AC-2025 | 95 | 105 | 100.6 | Yes | 99.4 | Yes | 99.99 | 100.6 | Yes | N/A |   |
| 3 | 2026-10-02 | BULK | 6K001 | AC-1025 | 98 | 102 | 99.7 | Yes | 98.5 | Yes | 100.05 | 99.7 | Yes | N/A |   |
| 4 | 2026-10-05 | FP | 6K001 | AC-1025 | 95 | 105 | 99.8 | Yes | 98.6 | Yes | 99.94 | 99.9 | Yes | N/A |   |
| 5 | 2026-10-06 | BULK | 6K002 | AC-2025 | 98 | 102 | 101.1 | Yes | 99.9 | Yes | 100.04 | 101 | Yes | N/A |   |
| 6 | 2026-10-07 | FP | 6K002 | AC-2025 | 95 | 105 | 100.9 | Yes | 99.6 | Yes | 100.06 | 100.8 | Yes | N/A |   |
| 7 | 2026-10-08 | RM | RM-26-118 | KCl | 99 | 100.5 | 99.8 | Yes | 98.6 | NO | 100.03 | 99.8 | Yes | N/A |   |
| 8 | 2026-10-09 | BULK | 6K003 | AC-3025 | 98 | 102 | 99.6 | Yes | 98.4 | Yes | 100.05 | 99.6 | Yes | N/A |   |
| 9 | 2026-10-12 | FP | 6K003 | AC-3025 | 95 | 105 | 99.4 | Yes | 98.2 | Yes | 99.96 | 99.4 | Yes | N/A |   |
| 10 | 2026-10-13 | BULK | 6K004 | AC-2025 | 98 | 102 | 100.2 | Yes | 99 | Yes | 100 | 100.2 | Yes | N/A |   |
| 11 | 2026-10-14 | FP | 6K004 | AC-2025 | 95 | 105 | 100.1 | Yes | 98.9 | Yes | 99.96 | 100.2 | Yes | N/A |   |
| 12 | 2026-10-14 | STAB | STB-24-02 | AC-2025 | 95 | 105 | 99.5 | Yes | 98.3 | Yes | 99.96 | 99.5 | Yes | N/A |   |
| 13 | 2026-10-16 | BULK | 6K005 | AC-2225 | 98 | 102 | 101.6 | Yes | 100.3 | Yes | 100.03 | 101.5 | Yes | N/A |   |
| 14 | 2026-10-19 | FP | 6K005 | AC-2225 | 95 | 105 | 101.4 | Yes | 100.2 | Yes | 100.04 | 101.4 | Yes | N/A |   |
| 15 | 2026-10-21 | BULK | 6K006 | AC-2025 | 98 | 102 | 99.9 | Yes | 98.7 | Yes | 100.08 | 99.8 | Yes | N/A |   |
| 16 | 2026-10-22 | FP | 6K006 | AC-2025 | 95 | 105 | 99.9 | Yes | 98.7 | Yes | 100.04 | 99.8 | Yes | N/A |   |
| 17 | 2026-10-22 | RM | RM-26-127 | NaCl | 99 | 100.5 | 100.3 | Yes | 99.1 | Yes | 100.04 | 100.2 | Yes | N/A |   |
| 18 | 2026-10-23 | BULK | 6K007 | AC-1025 | 98 | 102 | 100.7 | Yes | 99.5 | Yes | 100.26 | 100.4 | Yes | N/A |   |
| 19 | 2026-10-26 | FP | 6K007 | AC-1025 | 95 | 105 | 100.7 | Yes | 99.5 | Yes | 100.35 | 100.3 | Yes | N/A |   |
| 20 | 2026-10-27 | BULK | 6K008 | AC-2025 | 98 | 102 | 99.8 | Yes | 98.6 | Yes | 100.42 | 99.4 | Yes | N/A |   |
| 21 | 2026-10-28 | FP | 6K008 | AC-2025 | 95 | 105 | 100.1 | Yes | 98.9 | Yes | 100.39 | 99.7 | Yes | N/A |   |
| 22 | 2026-10-29 | BULK | 6K009 | AC-3025 | 98 | 102 | 101.2 | Yes | 100 | Yes | 100.4 | 100.8 | Yes | N/A |   |
| 23 | 2026-10-30 | FP | 6K009 | AC-3025 | 95 | 105 | 101.2 | Yes | 100 | Yes | 100.52 | 100.7 | Yes | 100.7 | Yes |
| 24 | 2026-11-02 | BULK | 6L001 | AC-2025 | 98 | 102 | 100.3 | Yes | 99.1 | Yes | 100.67 | 99.7 | Yes | N/A |   |
| 25 | 2026-11-03 | FP | 6L001 | AC-2025 | 95 | 105 | 100.1 | Yes | 98.9 | Yes | 100.72 | 99.4 | Yes | 99.4 | Yes |
| 26 | 2026-11-04 | BULK | 6L002 | AC-2225 | 98 | 102 | 98.4 | Yes | 97.2 | NO | 100.79 | 97.6 | NO | N/A |   |
| 27 | 2026-11-04 | RM | RM-26-136 | NaCl | 99 | 100.5 | 100.3 | Yes | 99.1 | Yes | 100.79 | 99.5 | Yes | 99.5 | Yes |
| 28 | 2026-11-05 | FP | 6L002 | AC-2225 | 95 | 105 | 98.5 | Yes | 97.4 | Yes | 100.87 | 97.7 | Yes | 97.7 | Yes |
| 29 | 2026-11-06 | BULK | 6L003 | AC-2025 | 98 | 102 | 101.1 | Yes | 99.9 | Yes | 100.87 | 100.2 | Yes | N/A |   |
| 30 | 2026-11-09 | FP | 6L003 | AC-2025 | 95 | 105 | 101.4 | Yes | 100.2 | Yes | 100.96 | 100.4 | Yes | 100.3 | Yes |
| 31 | 2026-11-09 | STAB | STB-25-03 | AC-2025 | 95 | 105 | 100.2 | Yes | 99 | Yes | 100.96 | 99.2 | Yes | 99.2 | Yes |
| 32 | 2026-11-10 | BULK | 6L004 | AC-1025 | 98 | 102 | 99.8 | Yes | 98.6 | Yes | 101.09 | 98.7 | Yes | N/A |   |
| 33 | 2026-11-11 | FP | 6L004 | AC-1025 | 95 | 105 | 100.2 | Yes | 99 | Yes | 101.21 | 99 | Yes | 99 | Yes |
| 34 | 2026-11-12 | BULK | 6L005 | AC-2025 | 98 | 102 | 101.4 | Yes | 100.1 | Yes | 101.19 | 100.2 | Yes | N/A |   |
| 35 | 2026-11-12 | RM | RM-26-144 | KCl | 99 | 100.5 | 100.8 | NO | 99.6 | Yes | 101.19 | 99.6 | Yes | 99.7 | Yes |
| 36 | 2026-11-16 | FP | 6L005 | AC-2025 | 95 | 105 | 100.3 | Yes | N/A |   | 99.99 | 100.3 | Yes | N/A |   |
| Row 36 (6L005 finished product) was tested with the new titrant VS-26-038 and is listed for completeness. The other 35 rows were tested with VS-26-031. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Retests of 6K009 to 6L004 were run on finished-product retains, so they are shown on the FP rows. No bulk sample was retested. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RM-26-144: the disposition is made in OOS-26-006, not here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Certificates**

| Finished product certificates |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Chloride value on the certificate is taken to be the reported finished-product result. Proposed values are for the Quality Manager to decide (SOP-QA-012, 4.3). |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Product | Filled | Status | Released | Shipped | Consignees | Reported chloride, % | Value that should stand, % | Basis | Change | Action on certificate |
| 6J021 | AC-2025 | 18 x 55 gal | Released | 2026-10-02 | 2026-10-06 | South Flores Kidney Center (10); Rio Frio Renal Care, Uvalde (8) | 100.6 | 100.6 | Reported value stands | 0 | None. Reported value stands |
| 6K001 | AC-1025 | 240 cs 4 x 1 gal | Released | 2026-10-06 | 2026-10-08 | Guadalupe Valley Dialysis, Seguin (240 cs) | 99.8 | 99.8 | Reported value stands | 0 | None. Reported value stands |
| 6K002 | AC-2025 | 18 x 55 gal | Released | 2026-10-08 | 2026-10-13 | Medina Lake Dialysis (6); South Flores Kidney Center (12) | 100.9 | 100.9 | Reported value stands | 0 | None. Reported value stands |
| 6K003 | AC-3025 | 236 cs 4 x 1 gal | Released | 2026-10-13 | 2026-10-15 | Kerr County Dialysis (120 cs); Guadalupe Valley Dialysis, Seguin (116 cs) | 99.4 | 99.4 | Reported value stands | 0 | None. Reported value stands |
| 6K004 | AC-2025 | 18 x 55 gal | Released | 2026-10-15 | 2026-10-20 | South Flores Kidney Center (18) | 100.1 | 100.1 | Reported value stands | 0 | None. Reported value stands |
| 6K005 | AC-2225 | 17 x 55 gal | Released | 2026-10-20 | 2026-10-22 | Rio Frio Renal Care, Uvalde (9); Medina Lake Dialysis (8) | 101.4 | 101.4 | Reported value stands | 0 | None. Reported value stands |
| 6K006 | AC-2025 | 240 cs 4 x 1 gal | Released | 2026-10-23 | 2026-10-27 | Kerr County Dialysis (240 cs) | 99.9 | 99.9 | Reported value stands | 0 | None. Reported value stands |
| 6K007 | AC-1025 | 18 x 55 gal | Released | 2026-10-27 | 2026-10-29 | Guadalupe Valley Dialysis, Seguin (18) | 100.7 | 100.3 | Corrected by check std | -0.4 | Retest the retain, then replace with the measured value (expect column I) |
| 6K008 | AC-2025 | 18 x 55 gal | Released | 2026-10-29 | 2026-11-03 | South Flores Kidney Center (18) | 100.1 | 99.7 | Corrected by check std | -0.4 | Retest the retain, then replace with the measured value (expect column I) |
| 6K009 | AC-3025 | 238 cs 4 x 1 gal | Released | 2026-11-02 | 2026-11-05 | Kerr County Dialysis (238 cs) | 101.2 | 100.7 | Retest | -0.5 | Replace with the value in column I |
| 6L001 | AC-2025 | 18 x 55 gal | Released | 2026-11-04 | 2026-11-06 | South Flores Kidney Center (12); Medina Lake Dialysis (6) | 100.1 | 99.4 | Retest | -0.7 | Replace with the value in column I |
| 6L002 | AC-2225 | 18 x 55 gal | Released | 2026-11-06 | 2026-11-10 | Rio Frio Renal Care, Uvalde (10); Medina Lake Dialysis (8) | 98.5 | 97.7 | Retest | -0.8 | Replace with the value in column I |
| 6L003 | AC-2025 | 240 cs 4 x 1 gal | Released - on hold 11/13 | 2026-11-11 | N/A | None shipped. Whse hold HD-26-031 | 101.4 | 100.3 | Retest | -1.1 | Replace with the value in column I |
| 6L004 | AC-1025 | 18 x 55 gal | Quarantine | N/A | N/A | None shipped | 100.2 | 99 | Retest | -1.2 | First issue: use the value in column I |
| 6L005 | AC-2025 | 18 x 55 gal | Quarantine | N/A | N/A | None shipped. FP tested 11/16 | 100.3 | 100.3 | Reported value stands | 0 | First issue: use the value in column I |

**Sheet: Check standard**

| Daily check standard recovery |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Recovery of a 0.1000 N sodium chloride standard. It shows the size of the titrant error on each day. |   |   |   |   |   |   |   |   |   |   |   |
| Date | Titrant | Bottle | Recovery in export, % | Recovery recomputed, % | Logbook value, % | Agrees with logbook? | Implied titrant strength, N | Outside baseline (mean +/- 3 SD)? | Outside proposed 0.3 % alert? | SOP low limit | SOP high limit |
| 2026-09-30 | VS-26-031 | Amber | 100.04 | 100.039 | 100 | Yes | 0.1003 | No | No | 98 | 102 |
| 2026-10-01 | VS-26-031 | Amber | 99.99 | 99.9891 | 100 | Yes | 0.1003 | No | No | 98 | 102 |
| 2026-10-02 | VS-26-031 | Amber | 100.05 | 100.049 | 100 | Yes | 0.1003 | No | No | 98 | 102 |
| 2026-10-05 | VS-26-031 | Amber | 99.94 | 99.9389 | 99.9 | Yes | 0.1004 | No | No | 98 | 102 |
| 2026-10-06 | VS-26-031 | Amber | 100.04 | 100.039 | 100 | Yes | 0.1003 | No | No | 98 | 102 |
| 2026-10-07 | VS-26-031 | Amber | 100.06 | 100.059 | 100.1 | Yes | 0.1002 | No | No | 98 | 102 |
| 2026-10-08 | VS-26-031 | Amber | 100.03 | 100.029 | 100 | Yes | 0.1003 | No | No | 98 | 102 |
| 2026-10-09 | VS-26-031 | Amber | 100.05 | 100.049 | 100 | Yes | 0.1003 | No | No | 98 | 102 |
| 2026-10-12 | VS-26-031 | Amber | 99.96 | 99.959 | 100 | Yes | 0.1003 | No | No | 98 | 102 |
| 2026-10-13 | VS-26-031 | Amber | 100 | 99.9991 | 100 | Yes | 0.1003 | No | No | 98 | 102 |
| 2026-10-14 | VS-26-031 | Amber | 99.96 | 99.959 | 100 | Yes | 0.1003 | No | No | 98 | 102 |
| 2026-10-16 | VS-26-031 | Amber | 100.03 | 100.029 | 100 | Yes | 0.1003 | No | No | 98 | 102 |
| 2026-10-19 | VS-26-031 | Amber | 100.04 | 100.039 | 100 | Yes | 0.1003 | No | No | 98 | 102 |
| 2026-10-21 | VS-26-031 | Clear | 100.08 | 100.079 | 100.1 | Yes | 0.1002 | No | No | 98 | 102 |
| 2026-10-22 | VS-26-031 | Clear | 100.04 | 100.039 | 100 | Yes | 0.1003 | No | No | 98 | 102 |
| 2026-10-23 | VS-26-031 | Clear | 100.26 | 100.26 | 100.3 | Yes | 0.1 | Yes | No | 98 | 102 |
| 2026-10-26 | VS-26-031 | Clear | 100.35 | 100.35 | 100.3 | Yes | 0.1 | Yes | Yes | 98 | 102 |
| 2026-10-27 | VS-26-031 | Clear | 100.42 | 100.42 | 100.4 | Yes | 0.0999 | Yes | Yes | 98 | 102 |
| 2026-10-28 | VS-26-031 | Clear | 100.39 | 100.39 | 100.4 | Yes | 0.0999 | Yes | Yes | 98 | 102 |
| 2026-10-29 | VS-26-031 | Clear | 100.4 | 100.4 | 100.4 | Yes | 0.0999 | Yes | Yes | 98 | 102 |
| 2026-10-30 | VS-26-031 | Clear | 100.52 | 100.521 | 100.5 | Yes | 0.0998 | Yes | Yes | 98 | 102 |
| 2026-11-02 | VS-26-031 | Clear | 100.67 | 100.671 | 100.7 | Yes | 0.0996 | Yes | Yes | 98 | 102 |
| 2026-11-03 | VS-26-031 | Clear | 100.72 | 100.721 | 100.7 | Yes | 0.0996 | Yes | Yes | 98 | 102 |
| 2026-11-04 | VS-26-031 | Clear | 100.79 | 100.791 | 100.8 | Yes | 0.0995 | Yes | Yes | 98 | 102 |
| 2026-11-05 | VS-26-031 | Clear | 100.87 | 100.872 | 100.9 | Yes | 0.0994 | Yes | Yes | 98 | 102 |
| 2026-11-06 | VS-26-031 | Clear | 100.87 | 100.872 | 100.9 | Yes | 0.0994 | Yes | Yes | 98 | 102 |
| 2026-11-09 | VS-26-031 | Clear | 100.96 | 100.962 | 101 | Yes | 0.0993 | Yes | Yes | 98 | 102 |
| 2026-11-10 | VS-26-031 | Clear | 101.09 | 101.092 | 101.1 | Yes | 0.0992 | Yes | Yes | 98 | 102 |
| 2026-11-11 | VS-26-031 | Clear | 101.21 | 101.213 | 101.2 | Yes | 0.0991 | Yes | Yes | 98 | 102 |
| 2026-11-12 | VS-26-031 | Clear | 101.19 | 101.193 | 101.2 | Yes | 0.0991 | Yes | Yes | 98 | 102 |
| 2026-11-16 | VS-26-038 | Amber | 99.99 | 99.9899 | 100 | Yes | 0.1001 | No | No | 98 | 102 |
| 2026-11-17 | VS-26-038 | Amber | 99.96 | 99.9599 | 100 | Yes | 0.1001 | No | No | 98 | 102 |
| Baseline: 13 days of use from the amber bottle, 2026-09-30 to 2026-10-19 |   |   |   |   |   |   |   |   |   |   |   |
| Mean, % |   | 100.014 |   |   |   |   |   |   |   |   |   |
| SD, % |   | 0.0402 |   |   |   |   |   |   |   |   |   |
| Proposed alert, +/- % |   | 0.3 |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Runs**

| Run-level recalculation |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every row reads the Export sheet. Column L repeats the titrator calculation; column N applies the as-found concentration to VS-26-031 runs. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Type | Lot / sample | Material | Rep | Titrant | N used | V - B, mL | Label, MW or check factor | Result in export, % | Recomputed with N used, % | Difference | Recalculated, as-found N, % |
| 2872 | 2026-09-30 | BLANK | BLK | DI water | 1 | VS-26-031 | 0.1003 |   |   |   |   |   |   |
| 2873 | 2026-09-30 | CHECK | CS-NACL-0.1N | NaCl 0.1000 N | 1 | VS-26-031 | 0.1003 | 9.974 | 100 | 100.04 | 100.039 | -0.0008 |   |
| 2874 | 2026-09-30 | BULK | 6J021 | AC-2025 | 1 | VS-26-031 | 0.1003 | 9.785 | 102.407 | 100.51 | 100.505 | -0.0046 | 99.303 |
| 2875 | 2026-09-30 | BULK | 6J021 | AC-2025 | 2 | VS-26-031 | 0.1003 | 9.772 | 102.407 | 100.37 | 100.372 | 0.0019 | 99.171 |
| 2876 | 2026-10-01 | BLANK | BLK | DI water | 1 | VS-26-031 | 0.1003 |   |   |   |   |   |   |
| 2877 | 2026-10-01 | CHECK | CS-NACL-0.1N | NaCl 0.1000 N | 1 | VS-26-031 | 0.1003 | 9.969 | 100 | 99.99 | 99.9891 | -0.0009 |   |
| 2878 | 2026-10-01 | FP | 6J021 | AC-2025 | 1 | VS-26-031 | 0.1003 | 9.786 | 102.407 | 100.52 | 100.516 | -0.0043 | 99.3131 |
| 2879 | 2026-10-01 | FP | 6J021 | AC-2025 | 2 | VS-26-031 | 0.1003 | 9.795 | 102.407 | 100.61 | 100.608 | -0.0019 | 99.4045 |
| 2880 | 2026-10-02 | BLANK | BLK | DI water | 1 | VS-26-031 | 0.1003 |   |   |   |   |   |   |
| 2881 | 2026-10-02 | CHECK | CS-NACL-0.1N | NaCl 0.1000 N | 1 | VS-26-031 | 0.1003 | 9.975 | 100 | 100.05 | 100.049 | -0.0007 |   |
| 2882 | 2026-10-02 | BULK | 6K001 | AC-1025 | 1 | VS-26-031 | 0.1003 | 9.62 | 103.359 | 99.73 | 99.7298 | -0.0002 | 98.5366 |
| 2883 | 2026-10-02 | BULK | 6K001 | AC-1025 | 2 | VS-26-031 | 0.1003 | 9.619 | 103.359 | 99.72 | 99.7195 | -0.0005 | 98.5264 |
| 2884 | 2026-10-05 | BLANK | BLK | DI water | 1 | VS-26-031 | 0.1003 |   |   |   |   |   |   |
| 2885 | 2026-10-05 | CHECK | CS-NACL-0.1N | NaCl 0.1000 N | 1 | VS-26-031 | 0.1003 | 9.964 | 100 | 99.94 | 99.9389 | -0.0011 |   |
| 2886 | 2026-10-05 | FP | 6K001 | AC-1025 | 1 | VS-26-031 | 0.1003 | 9.628 | 103.359 | 99.81 | 99.8128 | 0.0028 | 98.6186 |
| 2887 | 2026-10-05 | FP | 6K001 | AC-1025 | 2 | VS-26-031 | 0.1003 | 9.628 | 103.359 | 99.81 | 99.8128 | 0.0028 | 98.6186 |
| 2888 | 2026-10-06 | BLANK | BLK | DI water | 1 | VS-26-031 | 0.1003 |   |   |   |   |   |   |
| 2889 | 2026-10-06 | CHECK | CS-NACL-0.1N | NaCl 0.1000 N | 1 | VS-26-031 | 0.1003 | 9.974 | 100 | 100.04 | 100.039 | -0.0008 |   |
| 2890 | 2026-10-06 | BULK | 6K002 | AC-2025 | 1 | VS-26-031 | 0.1003 | 9.848 | 102.407 | 101.15 | 101.153 | 0.0025 | 99.9423 |
| 2891 | 2026-10-06 | BULK | 6K002 | AC-2025 | 2 | VS-26-031 | 0.1003 | 9.833 | 102.407 | 101 | 100.999 | -0.0015 | 99.7901 |
| 2892 | 2026-10-07 | BLANK | BLK | DI water | 1 | VS-26-031 | 0.1003 |   |   |   |   |   |   |
| 2893 | 2026-10-07 | CHECK | CS-NACL-0.1N | NaCl 0.1000 N | 1 | VS-26-031 | 0.1003 | 9.976 | 100 | 100.06 | 100.059 | -0.0007 |   |
| 2894 | 2026-10-07 | FP | 6K002 | AC-2025 | 1 | VS-26-031 | 0.1003 | 9.811 | 102.407 | 100.77 | 100.772 | 0.0025 | 99.5668 |
| 2895 | 2026-10-07 | FP | 6K002 | AC-2025 | 2 | VS-26-031 | 0.1003 | 9.827 | 102.407 | 100.94 | 100.937 | -0.0032 | 99.7292 |
| 2896 | 2026-10-08 | BLANK | BLK | DI water | 1 | VS-26-031 | 0.1003 |   |   |   |   |   |   |
| 2897 | 2026-10-08 | CHECK | CS-NACL-0.1N | NaCl 0.1000 N | 1 | VS-26-031 | 0.1003 | 9.973 | 100 | 100.03 | 100.029 | -0.0008 |   |
| 2898 | 2026-10-08 | RM | RM-26-118 | KCl | 1 | VS-26-031 | 0.1003 | 10.303 | 96.5799 | 99.8 | 99.8048 | 0.0048 | 98.6107 |
| 2899 | 2026-10-08 | RM | RM-26-118 | KCl | 2 | VS-26-031 | 0.1003 | 10.621 | 93.6911 | 99.81 | 99.8078 | -0.0022 | 98.6137 |
| 2900 | 2026-10-09 | BLANK | BLK | DI water | 1 | VS-26-031 | 0.1003 |   |   |   |   |   |   |
| 2901 | 2026-10-09 | CHECK | CS-NACL-0.1N | NaCl 0.1000 N | 1 | VS-26-031 | 0.1003 | 9.975 | 100 | 100.05 | 100.049 | -0.0007 |   |
| 2902 | 2026-10-09 | BULK | 6K003 | AC-3025 | 1 | VS-26-031 | 0.1003 | 9.784 | 101.471 | 99.58 | 99.5774 | -0.0026 | 98.386 |
| 2903 | 2026-10-09 | BULK | 6K003 | AC-3025 | 2 | VS-26-031 | 0.1003 | 9.791 | 101.471 | 99.65 | 99.6486 | -0.0014 | 98.4564 |
| 2904 | 2026-10-12 | BLANK | BLK | DI water | 1 | VS-26-031 | 0.1003 |   |   |   |   |   |   |
| 2905 | 2026-10-12 | CHECK | CS-NACL-0.1N | NaCl 0.1000 N | 1 | VS-26-031 | 0.1003 | 9.966 | 100 | 99.96 | 99.959 | -0.001 |   |
| 2906 | 2026-10-12 | FP | 6K003 | AC-3025 | 1 | VS-26-031 | 0.1003 | 9.765 | 101.471 | 99.38 | 99.384 | 0.004 | 98.195 |
| 2907 | 2026-10-12 | FP | 6K003 | AC-3025 | 2 | VS-26-031 | 0.1003 | 9.764 | 101.471 | 99.37 | 99.3738 | 0.0038 | 98.1849 |
| 2908 | 2026-10-13 | BLANK | BLK | DI water | 1 | VS-26-031 | 0.1003 |   |   |   |   |   |   |
| 2909 | 2026-10-13 | CHECK | CS-NACL-0.1N | NaCl 0.1000 N | 1 | VS-26-031 | 0.1003 | 9.97 | 100 | 100 | 99.9991 | -0.0009 |   |
| 2910 | 2026-10-13 | BULK | 6K004 | AC-2025 | 1 | VS-26-031 | 0.1003 | 9.753 | 102.407 | 100.18 | 100.177 | -0.0033 | 98.9782 |
| 2911 | 2026-10-13 | BULK | 6K004 | AC-2025 | 2 | VS-26-031 | 0.1003 | 9.749 | 102.407 | 100.14 | 100.136 | -0.0043 | 98.9376 |
| 2912 | 2026-10-14 | BLANK | BLK | DI water | 1 | VS-26-031 | 0.1003 |   |   |   |   |   |   |
| 2913 | 2026-10-14 | CHECK | CS-NACL-0.1N | NaCl 0.1000 N | 1 | VS-26-031 | 0.1003 | 9.966 | 100 | 99.96 | 99.959 | -0.001 |   |
| 2914 | 2026-10-14 | FP | 6K004 | AC-2025 | 1 | VS-26-031 | 0.1003 | 9.749 | 102.407 | 100.14 | 100.136 | -0.0043 | 98.9376 |
| 2915 | 2026-10-14 | FP | 6K004 | AC-2025 | 2 | VS-26-031 | 0.1003 |   |   |   |   |   |   |
| 2916 | 2026-10-14 | FP | 6K004 | AC-2025 | 2 | VS-26-031 | 0.1003 | 9.747 | 102.407 | 100.12 | 100.115 | -0.0049 | 98.9173 |
| 2917 | 2026-10-14 | STAB | STB-24-02 | AC-2025 | 1 | VS-26-031 | 0.1003 | 9.683 | 102.407 | 99.46 | 99.4577 | -0.0023 | 98.2678 |
| 2918 | 2026-10-14 | STAB | STB-24-02 | AC-2025 | 2 | VS-26-031 | 0.1003 | 9.686 | 102.407 | 99.49 | 99.4886 | -0.0014 | 98.2983 |
| 2919 | 2026-10-16 | BLANK | BLK | DI water | 1 | VS-26-031 | 0.1003 |   |   |   |   |   |   |
| 2920 | 2026-10-16 | CHECK | CS-NACL-0.1N | NaCl 0.1000 N | 1 | VS-26-031 | 0.1003 | 9.973 | 100 | 100.03 | 100.029 | -0.0008 |   |
| 2921 | 2026-10-16 | BULK | 6K005 | AC-2225 | 1 | VS-26-031 | 0.1003 | 9.863 | 102.642 | 101.54 | 101.54 | -0.0005 | 100.325 |
| 2922 | 2026-10-16 | BULK | 6K005 | AC-2225 | 2 | VS-26-031 | 0.1003 | 9.866 | 102.642 | 101.57 | 101.57 | 0.0004 | 100.355 |
| 2923 | 2026-10-19 | BLANK | BLK | DI water | 1 | VS-26-031 | 0.1003 |   |   |   |   |   |   |
| 2924 | 2026-10-19 | CHECK | CS-NACL-0.1N | NaCl 0.1000 N | 1 | VS-26-031 | 0.1003 | 9.974 | 100 | 100.04 | 100.039 | -0.0008 |   |
| 2925 | 2026-10-19 | FP | 6K005 | AC-2225 | 1 | VS-26-031 | 0.1003 | 9.849 | 102.642 | 101.4 | 101.395 | -0.0046 | 100.182 |
| 2926 | 2026-10-19 | FP | 6K005 | AC-2225 | 2 | VS-26-031 | 0.1003 | 9.857 | 102.642 | 101.48 | 101.478 | -0.0023 | 100.264 |
| 2927 | 2026-10-21 | BLANK | BLK | DI water | 1 | VS-26-031 | 0.1003 |   |   |   |   |   |   |
| 2928 | 2026-10-21 | CHECK | CS-NACL-0.1N | NaCl 0.1000 N | 1 | VS-26-031 | 0.1003 | 9.978 | 100 | 100.08 | 100.079 | -0.0007 |   |

… (96 more rows in the original file)

**Sheet: Standardization**

| Silver nitrate standardizations |   |   |   |   |   |
|---|---|---|---|---|---|
| Weights, volumes and blanks from the tracker sheets. N = (mg NaCl x purity) / (58.44 x (V - B)), SOP-QC-021 section 6.2. |   |   |   |   |   |
| VS-26-031 initial, 2026-09-29 |   |   |   |   |   |
| Rep | NaCl, mg | Purity | Volume, mL | Blank, mL | N found |
| 1 | 58.61 | 0.9998 | 10.014 | 0.021 | 0.1003 |
| 2 | 57.94 | 0.9998 | 9.911 | 0.021 | 0.1002 |
| 3 | 59.12 | 0.9998 | 10.103 | 0.021 | 0.1003 |
| Mean |   |   |   |   | 0.1003 |
| Assigned normality (4 decimals) |   |   |   |   | 0.1003 |
| RSD, % (limit 0.20) |   |   |   |   | 0.0606 |
| VS-26-031 as found, 2026-11-13 |   |   |   |   |   |
| Rep | NaCl, mg | Purity | Volume, mL | Blank, mL | N found |
| 1 | 58.27 | 0.9998 | 10.088 | 0.024 | 0.0991 |
| 2 | 59.4 | 0.9998 | 10.269 | 0.024 | 0.0992 |
| 3 | 58.83 | 0.9998 | 10.18 | 0.024 | 0.0991 |
| Mean |   |   |   |   | 0.0991 |
| Assigned normality (4 decimals) |   |   |   |   | 0.0991 |
| RSD, % (limit 0.20) |   |   |   |   | 0.0703 |
| VS-26-038 (replacement), 2026-11-13 |   |   |   |   |   |
| Rep | NaCl, mg | Purity | Volume, mL | Blank, mL | N found |
| 1 | 59.05 | 0.9998 | 10.109 | 0.02 | 0.1001 |
| 2 | 58.36 | 0.9998 | 9.995 | 0.02 | 0.1001 |
| 3 | 58.79 | 0.9998 | 10.077 | 0.02 | 0.1 |
| Mean |   |   |   |   | 0.1001 |
| Assigned normality (4 decimals) |   |   |   |   | 0.1001 |
| RSD, % (limit 0.20) |   |   |   |   | 0.0632 |
| Change, as found against assigned, % |   |   |   |   | -1.1964 |
| Look-back trigger, % (SOP-QC-021, 8.2) |   |   |   |   | 0.5 |
| Look-back to last standardization required? |   |   |   |   | Yes |

**Sheet: Limits**

| Limits and factors |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From QA Registers, Chloride limits sheet (as of 2026-11-18). |   |   |   |   |   |   |   |   |   |
| Material in export | Name | Label chloride, mEq/L | FP / stability low | FP / stability high | Bulk low | Bulk high | RM low | RM high | MW |
| AC-1025 | AC-1025 | 4837.5 | 95 | 105 | 98 | 102 |   |   |   |
| AC-2025 | AC-2025 | 4882.5 | 95 | 105 | 98 | 102 |   |   |   |
| AC-2225 | AC-2225 | 4871.3 | 95 | 105 | 98 | 102 |   |   |   |
| AC-3025 | AC-3025 | 4927.5 | 95 | 105 | 98 | 102 |   |   |   |
| NaCl | Sodium chloride USP |   |   |   |   |   | 99 | 100.5 | 58.44 |
| KCl | Potassium chloride USP |   |   |   |   |   | 99 | 100.5 | 74.55 |
| Concentrates: mEq/L = (V - B) x N x 5000; % of label = mEq/L / label x 100 |   |   |   |   |   |   |   |   |   |
| Raw materials: % w/w = (V - B) x N x MW / sample mg x 100 |   |   |   |   |   |   |   |   |   |
| Check standard: % recovery = (V - B) x N / (10.00 x 0.1000) x 100; limits 98.0 to 102.0 % |   |   |   |   |   |   |   |   |   |
| Reported result = mean of two determinations, rounded to 0.1. Limits are applied to the reported result. |   |   |   |   |   |   |   |   |   |

**Sheet: Export**

| run\_no | date | time | method | sample\_type | sample\_id | material | stage | rep | aliquot | aliquot\_unit | titrant\_id | titrant\_N | titrant\_valid\_until | vol\_mL | blank\_mL |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2872 | 2026-09-30 | 08:31 | CL-AG | BLANK | BLK | DI water |   | 1 | 50 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 0.024 |   |
| 2873 | 2026-09-30 | 08:40 | CL-AG | CHECK | CS-NACL-0.1N | NaCl 0.1000 N |   | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.998 | 0.024 |
| 2874 | 2026-09-30 | 08:49 | CL-AG | BULK | 6J021 | AC-2025 | Tank T-1 | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.809 | 0.024 |
| 2875 | 2026-09-30 | 08:57 | CL-AG | BULK | 6J021 | AC-2025 | Tank T-1 | 2 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.796 | 0.024 |
| 2876 | 2026-10-01 | 08:48 | CL-AG | BLANK | BLK | DI water |   | 1 | 50 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 0.025 |   |
| 2877 | 2026-10-01 | 08:59 | CL-AG | CHECK | CS-NACL-0.1N | NaCl 0.1000 N |   | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.994 | 0.025 |
| 2878 | 2026-10-01 | 09:06 | CL-AG | FP | 6J021 | AC-2025 | Drum | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.811 | 0.025 |
| 2879 | 2026-10-01 | 09:17 | CL-AG | FP | 6J021 | AC-2025 | Drum | 2 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.82 | 0.025 |
| 2880 | 2026-10-02 | 08:15 | CL-AG | BLANK | BLK | DI water |   | 1 | 50 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 0.021 |   |
| 2881 | 2026-10-02 | 08:25 | CL-AG | CHECK | CS-NACL-0.1N | NaCl 0.1000 N |   | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.996 | 0.021 |
| 2882 | 2026-10-02 | 08:33 | CL-AG | BULK | 6K001 | AC-1025 | Tank T-2 | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.641 | 0.021 |
| 2883 | 2026-10-02 | 08:43 | CL-AG | BULK | 6K001 | AC-1025 | Tank T-2 | 2 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.64 | 0.021 |
| 2884 | 2026-10-05 | 08:18 | CL-AG | BLANK | BLK | DI water |   | 1 | 50 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 0.016 |   |
| 2885 | 2026-10-05 | 08:29 | CL-AG | CHECK | CS-NACL-0.1N | NaCl 0.1000 N |   | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.98 | 0.016 |
| 2886 | 2026-10-05 | 08:37 | CL-AG | FP | 6K001 | AC-1025 | 1-gal | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.644 | 0.016 |
| 2887 | 2026-10-05 | 08:47 | CL-AG | FP | 6K001 | AC-1025 | 1-gal | 2 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.644 | 0.016 |
| 2888 | 2026-10-06 | 08:17 | CL-AG | BLANK | BLK | DI water |   | 1 | 50 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 0.021 |   |
| 2889 | 2026-10-06 | 08:27 | CL-AG | CHECK | CS-NACL-0.1N | NaCl 0.1000 N |   | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.995 | 0.021 |
| 2890 | 2026-10-06 | 08:37 | CL-AG | BULK | 6K002 | AC-2025 | Tank T-1 | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.869 | 0.021 |
| 2891 | 2026-10-06 | 08:46 | CL-AG | BULK | 6K002 | AC-2025 | Tank T-1 | 2 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.854 | 0.021 |
| 2892 | 2026-10-07 | 08:38 | CL-AG | BLANK | BLK | DI water |   | 1 | 50 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 0.02 |   |
| 2893 | 2026-10-07 | 08:47 | CL-AG | CHECK | CS-NACL-0.1N | NaCl 0.1000 N |   | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.996 | 0.02 |
| 2894 | 2026-10-07 | 08:54 | CL-AG | FP | 6K002 | AC-2025 | Drum | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.831 | 0.02 |
| 2895 | 2026-10-07 | 09:01 | CL-AG | FP | 6K002 | AC-2025 | Drum | 2 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.847 | 0.02 |
| 2896 | 2026-10-08 | 08:41 | CL-AG | BLANK | BLK | DI water |   | 1 | 50 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 0.026 |   |
| 2897 | 2026-10-08 | 08:51 | CL-AG | CHECK | CS-NACL-0.1N | NaCl 0.1000 N |   | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.999 | 0.026 |
| 2898 | 2026-10-08 | 09:02 | CL-AG | RM | RM-26-118 | KCl | Incoming | 1 | 77.19 | mg | VS-26-031 | 0.1003 | 2027-03-28 | 10.329 | 0.026 |
| 2899 | 2026-10-08 | 09:12 | CL-AG | RM | RM-26-118 | KCl | Incoming | 2 | 79.57 | mg | VS-26-031 | 0.1003 | 2027-03-28 | 10.647 | 0.026 |
| 2900 | 2026-10-09 | 08:24 | CL-AG | BLANK | BLK | DI water |   | 1 | 50 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 0.024 |   |
| 2901 | 2026-10-09 | 08:34 | CL-AG | CHECK | CS-NACL-0.1N | NaCl 0.1000 N |   | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.999 | 0.024 |
| 2902 | 2026-10-09 | 08:45 | CL-AG | BULK | 6K003 | AC-3025 | Tank T-2 | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.808 | 0.024 |
| 2903 | 2026-10-09 | 08:55 | CL-AG | BULK | 6K003 | AC-3025 | Tank T-2 | 2 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.815 | 0.024 |
| 2904 | 2026-10-12 | 08:15 | CL-AG | BLANK | BLK | DI water |   | 1 | 50 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 0.017 |   |
| 2905 | 2026-10-12 | 08:25 | CL-AG | CHECK | CS-NACL-0.1N | NaCl 0.1000 N |   | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.983 | 0.017 |
| 2906 | 2026-10-12 | 08:36 | CL-AG | FP | 6K003 | AC-3025 | 1-gal | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.782 | 0.017 |
| 2907 | 2026-10-12 | 08:46 | CL-AG | FP | 6K003 | AC-3025 | 1-gal | 2 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.781 | 0.017 |
| 2908 | 2026-10-13 | 08:14 | CL-AG | BLANK | BLK | DI water |   | 1 | 50 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 0.019 |   |
| 2909 | 2026-10-13 | 08:25 | CL-AG | CHECK | CS-NACL-0.1N | NaCl 0.1000 N |   | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.989 | 0.019 |
| 2910 | 2026-10-13 | 08:35 | CL-AG | BULK | 6K004 | AC-2025 | Tank T-1 | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.772 | 0.019 |
| 2911 | 2026-10-13 | 08:46 | CL-AG | BULK | 6K004 | AC-2025 | Tank T-1 | 2 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.768 | 0.019 |
| 2912 | 2026-10-14 | 08:16 | CL-AG | BLANK | BLK | DI water |   | 1 | 50 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 0.022 |   |
| 2913 | 2026-10-14 | 08:23 | CL-AG | CHECK | CS-NACL-0.1N | NaCl 0.1000 N |   | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.988 | 0.022 |
| 2914 | 2026-10-14 | 08:30 | CL-AG | FP | 6K004 | AC-2025 | Drum | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.771 | 0.022 |
| 2915 | 2026-10-14 | 08:40 | CL-AG | FP | 6K004 | AC-2025 | Drum | 2 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 3.114 | 0.022 |
| 2916 | 2026-10-14 | 08:48 | CL-AG | FP | 6K004 | AC-2025 | Drum | 2 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.769 | 0.022 |
| 2917 | 2026-10-14 | 08:59 | CL-AG | STAB | STB-24-02 | AC-2025 | 24M 25C/60RH | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.705 | 0.022 |
| 2918 | 2026-10-14 | 09:10 | CL-AG | STAB | STB-24-02 | AC-2025 | 24M 25C/60RH | 2 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.708 | 0.022 |
| 2919 | 2026-10-16 | 08:23 | CL-AG | BLANK | BLK | DI water |   | 1 | 50 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 0.026 |   |
| 2920 | 2026-10-16 | 08:31 | CL-AG | CHECK | CS-NACL-0.1N | NaCl 0.1000 N |   | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.999 | 0.026 |
| 2921 | 2026-10-16 | 08:38 | CL-AG | BULK | 6K005 | AC-2225 | Tank T-2 | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.889 | 0.026 |
| 2922 | 2026-10-16 | 08:47 | CL-AG | BULK | 6K005 | AC-2225 | Tank T-2 | 2 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.892 | 0.026 |
| 2923 | 2026-10-19 | 08:20 | CL-AG | BLANK | BLK | DI water |   | 1 | 50 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 0.018 |   |
| 2924 | 2026-10-19 | 08:31 | CL-AG | CHECK | CS-NACL-0.1N | NaCl 0.1000 N |   | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.992 | 0.018 |
| 2925 | 2026-10-19 | 08:39 | CL-AG | FP | 6K005 | AC-2225 | Drum | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.867 | 0.018 |
| 2926 | 2026-10-19 | 08:46 | CL-AG | FP | 6K005 | AC-2225 | Drum | 2 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.875 | 0.018 |
| 2927 | 2026-10-21 | 08:11 | CL-AG | BLANK | BLK | DI water |   | 1 | 50 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 0.025 |   |
| 2928 | 2026-10-21 | 08:22 | CL-AG | CHECK | CS-NACL-0.1N | NaCl 0.1000 N |   | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 10.003 | 0.025 |
| 2929 | 2026-10-21 | 08:29 | CL-AG | BULK | 6K006 | AC-2025 | Tank T-1 | 1 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.74 | 0.025 |
| 2930 | 2026-10-21 | 08:40 | CL-AG | BULK | 6K006 | AC-2025 | Tank T-1 | 2 | 10 | mL | VS-26-031 | 0.1003 | 2027-03-28 | 9.752 | 0.025 |

… (94 more rows and more columns in the original file)

**Sheet: Checks**

| Checks on this workbook |   |   |   |
|---|---|---|---|
| All should read OK. |   |   |   |
| Check | Found | Expected | Result |
| Rows in export | 153 | 153 | OK |
| Run numbers continuous, first to last (last - first + 1) | 153 | 153 | OK |
| Runs on VS-26-031 (2872 to 3002) | 131 | 131 | OK |
| Aborted runs left out (run 2915) | 1 | 1 | OK |
| Largest difference, recomputed against export, % (rounding only) | 0.005 | 0.0051 | OK |
| Titrant concentration in export equals the initial standardization | 0 | 0 | OK |
| Reported results on VS-26-031 | 35 | 35 | OK |
| Days where the logbook check standard agrees with the export | 32 | 32 | OK |
| Titrant strength implied by the last check standard (2026-11-12) minus as-found N | 0 | 0.0001 | OK |
| Results where the reported value does not stand | 18 | 18 | OK |
| Results outside limit as reported (RM-26-144) | 1 | 1 | OK |
| Results outside limit when recalculated with as-found N (RM-26-118, 6L002 bulk) | 2 | 2 | OK |
| Results outside limit after check standard correction (6L002 bulk) | 1 | 1 | OK |
| Retests outside limit | 0 | 0 | OK |
| Largest difference, retest against check standard correction, % | 0.0615 | 0.1 | OK |

## DEV-26-019\_Deviation\_Report.docx

[Open the file](output/DEV-26-019_Deviation_Report.docx) · Word document, 136 KB

#### 1. Identification

| **Deviation No.**           | DEV-26-019                                                                                                                                           | **Date opened**     | 2026-11-13                                                                     |
|-----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|--------------------------------------------------------------------------------|
| **Title**                   | 0.1 N silver nitrate VS-26-031 used up to 14 days past its restandardize-by date and kept in a clear bottle. Chloride results read up to 1.2 % high. | **Department**      | QC Laboratory                                                                  |
| **Date(s) of occurrence**   | Late use: 2026-10-30 to 2026-11-12. Clear bottle and incomplete label: 2026-10-19 to 2026-11-13.                                                     | **Date discovered** | 2026-11-12                                                                     |
| **Discovered by**           | Josiah Reyes, QC Analyst, during the lab review for OOS-26-006                                                                                       | **Investigator**    | Christopher White                                                              |
| **Document departed from**  | SOP-QC-021 Rev 03, sections 3, 5.3, 6.3 and 7.2                                                                                                      | **Related records** | OOS-26-006, DEV-26-006, HD-26-031, WO-26-412, STR-26-04, LB-QC-014 pp. 41-44   |
| **Classification proposed** | Major                                                                                                                                                | **Report due**      | 2026-11-23, noon (Quality Manager). SOP-QA-012 section 5.10 limit: 2026-11-26. |

#### 2. Description of the deviation

*What happened, what was required (document and section), where, when, how found.*

**In brief.** The lab measures chloride by titrating each sample with silver nitrate solution, the titrant. The result is only as good as the strength assigned to the titrant, so the strength is measured again (restandardized) every 30 days. VS-26-031 was due on October 29, 2026. That was missed, and it stayed in use until November 12. On October 19 it had also been moved from a cracked amber bottle to a clear one, where light most probably weakened it. By November 13 it was 1.2 % weaker than its assigned value.

A weak titrant makes chloride read high. Results were 0.3 % high on October 23 and 1.2 % high by November 12. **Every shipped lot still meets its release limits.** One lot, 6L002, should have been held at the bulk tank check and was filled and shipped instead. Its finished product chloride is 97.7 % of label, against a release limit of 95.0 to 105.0 %.

**Where.** QC laboratory, autotitrator TIT-02, method CL-AG (chloride, TM-QC-007).

| **SOP-QC-021 section** | **Required**                                                                                       | **What happened**                                                                                                                      |
|------------------------|----------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| 6.3 Validity           | Use through the restandardize-by date and not after it.                                            | Due 2026-10-29. Used on 10 working days after that, October 30 to November 12 (runs 2957 to 3002), for 13 reported results.            |
| 3 and 5.3 Storage      | Silver nitrate in amber glass, protected from light. The same protection after a transfer.         | On October 19 about 1.3 L was moved to clear bottle DB-05, on a bench under the east window. It was used from there until November 12. |
| 5.3 Label              | A new container carries the full label listed in section 5.2, including the restandardize-by date. | The handwritten label had name, number, 0.1003 N and expiry (2027-03-28). It had no restandardize-by date.                             |
| 7.2 Inspection         | Discard the solution if cloudiness, deposit or color is seen.                                      | A gray film was seen inside DB-05 on November 10. Use continued that day and on November 11 and 12.                                    |

**How it was found.** On November 12 potassium chloride RM-26-144 gave 100.8 %, over its 100.5 % limit. OOS-26-006 was opened. Josiah Reyes checked the titrant tracker for that review at 11:50 and saw that the date had passed.

#### 3. Containment and immediate correction

| **Action**                                                                                                                                        | **By**                                    | **Date**                  |
|---------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------|---------------------------|
| Chloride titrations on TIT-02 stopped after the RM-26-144 result.                                                                                 | Melissa Hamilton                          | 2026-11-12                |
| VS-26-031 tagged DO NOT USE. Quality Manager told.                                                                                                | Josiah Reyes                              | 2026-11-12                |
| VS-26-031 restandardized as found: 0.0991 N against 0.1003 N assigned. Bottle DB-05 removed and quarantined, cabinet Q2.                          | Josiah Reyes, checked by Melissa Hamilton | 2026-11-13                |
| All other titrants on the tracker checked. None past its date.                                                                                    | Josiah Reyes, Melissa Hamilton            | 2026-11-13                |
| 6L003 (hold HD-26-031) and RM-26-136 put on hold. 6L004, 6L005 and RM-26-144 were already in quarantine.                                          | Gabriel Simpson                           | 2026-11-13                |
| New titrant VS-26-038 (0.1001 N) fitted in amber bottle DB-06 with a full label. Titrator lock date set to the restandardize-by date, 2026-12-13. | Josiah Reyes, checked by Melissa Hamilton | 2026-11-13                |
| Retained samples retested with VS-26-038: lots 6K009, 6L001, 6L002, 6L003 and 6L004, stability sample STB-25-03, RM-26-136 and RM-26-144.         | Josiah Reyes                              | 2026-11-16 and 2026-11-17 |

#### 4. Timeline

| **Date**             | **Event**                                                                                                                                                     | **Source**               |
|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| 2026-09-29           | VS-26-031 standardized at 0.1003 N and fitted in amber bottle DB-02. Titrator "Valid Until" field set to the expiry date, 2027-03-28, and checked.            | Tracker; logbook         |
| 2026-10-19           | DB-02 found cracked after the day's runs. Titrant moved to clear bottle DB-05 with a temporary label. No amber 2 L bottle in stock; one ordered (PO 26-1187). | Logbook; S. Vasquez      |
| 2026-10-21 and 10-22 | First two days of use from the clear bottle. Check standard 100.1 % and 100.0 %.                                                                              | Logbook; export          |
| 2026-10-23           | Check standard 100.3 %, the first reading above its normal range. The titrant owner sends his leave handover. It does not mention the silver nitrate.         | Export; J. Reyes         |
| 2026-10-26 to 11-06  | Titrant owner on leave. No backup named on the tracker.                                                                                                       | J. Reyes                 |
| 2026-10-29           | Restandardize-by date, and the last day VS-26-031 could be used.                                                                                              | Tracker                  |
| 2026-10-30           | First use past the date (6K009 finished product). The titrator does not lock.                                                                                 | Logbook; export          |
| 2026-11-04           | 6L002 bulk reported at 98.4 % (limit 98.0 to 102.0 %). Tank filled that afternoon.                                                                            | Export; S. Kelley        |
| 2026-11-05           | Tracker opened to enter EDTA, filtered by analyst name. The overdue silver nitrate line is not seen.                                                          | M. Hamilton              |
| 2026-11-09           | Titrant owner back, working on RO water samples. New amber bottle arrives and is left on the bench for the next titrant change.                               | J. Reyes; logbook        |
| 2026-11-10           | 6L002 shipped. Gray film seen in DB-05, taken for residue.                                                                                                    | Lot status; logbook      |
| 2026-11-12           | RM-26-144 at 100.8 %. OOS-26-006 opened, chloride testing stopped, overdue date found.                                                                        | Logbook                  |
| 2026-11-13           | VS-26-031 found at 0.0991 N. Holds placed, titrant replaced, DEV-26-019 opened.                                                                               | Logbook; tracker; QA log |
| 2026-11-16 and 11-17 | Retests and interviews.                                                                                                                                       | Export; interview notes  |

#### 5. Scope

*Period affected and how it was set. Lots, samples, records and reports. Other solutions or equipment checked.*

**Period reviewed: September 30 to November 12** (runs 2872 to 3002, 30 days of use, 35 reported results). The start is the first use after the last acceptable standardization on September 29. The titrant was 1.2 % from its assigned value. Above 0.5 %, SOP-QC-021 section 8.2 requires every result since that standardization to be evaluated, not only those after October 29. The end is the day use stopped.

**Period affected: October 23 to November 12** (18 results). A check standard of known strength is run every day. With the titrant in the amber bottle it averaged 100.01 % (13 days, standard deviation 0.04). It left that range, set at three standard deviations, on October 23 and kept rising.

| **Period**                                         | **Days of use** | **Results** | **Finding**                                    |
|----------------------------------------------------|-----------------|-------------|------------------------------------------------|
| September 30 to October 19, amber bottle           | 13              | 14          | Full strength. Reported values stand.          |
| October 21 and 22, clear bottle                    | 2               | 3           | No measurable loss yet. Reported values stand. |
| October 23 to 29, clear bottle, still in date      | 5               | 5           | 0.3 to 0.4 % high.                             |
| October 30 to November 12, clear bottle, past date | 10              | 13          | 0.5 to 1.2 % high.                             |

**Lots and samples.** 15 product lots (6J021 to 6L005), four raw material receipts and two stability samples. Attachment A lists every result.

**Records.** Certificates for the 13 released lots, the batch records, stability report STR-26-04 and the STB-25-03 data. 6L005 finished product was tested on November 16 with the new titrant and is not affected.

**Other solutions and equipment.** The tracker shows every other titrant restandardized on or before its date, from July 30 to November 17. That covers sodium hydroxide, EDTA, hydrochloric acid and the previous silver nitrate, VS-26-022. Two points are open:

- The other titrants run on TIT-01. The records supplied do not show what date is in its "Valid Until" fields. Action A covers this.

- Sodium hydroxide VS-26-034 fell due on November 20, after the tracker copy of November 18. QC should confirm to the Board that it was done.

#### 6. Impact assessment

*Summary here. List every affected result in Attachment A.*

Of 35 reported results, 17 stand and 18 read high. After correction or retest, every finished product, raw material and stability result is inside its limit. One bulk result, 6L002, is not. Certificates for six released lots need a corrected value.

##### 6.1 Size and direction of the error

VS-26-031 was assigned 0.1003 N on September 29 and measured 0.0991 N on November 13, a loss of 1.2 %. It takes more of a weak titrant to reach the end point, and the calculation still used the old strength. Every error is therefore in the same direction: the reported value is too high.

(picture: Line chart of daily check standard recovery, September 30 to November 17, 2026. Flat near 100.0 % until October 22, then rising to 101.2 % on November 12. Back to 100.0 % with the new titrant.)

Figure 1. Daily check standard recovery on TIT-02. It passed every day, so nothing stopped the work.

Each result was looked at in up to three ways:

- **Worst case.** Recalculated with 0.0991 N as if the titrant had been that weak all along (SOP-QC-021, 8.3). This is the "Recalculated" column in Attachment A. It overstates the error for earlier results.

- **Corrected.** The reported value divided by that day's check standard recovery. This is the best estimate where there is no retest.

- **Retest.** The retained sample tested again with VS-26-038.

The methods support each other. The November 12 check standard implies a titrant strength of 0.0991 N, the same as measured on November 13. For all eight retested samples, the retest and the corrected value agree within 0.1 %. Josiah Reyes, who owns the titrant, ran the retests. The corrected values come from runs by other analysts, so they are an independent check on his.

Two of the 35 results fall outside a limit in the worst case: RM-26-118 and the 6L002 bulk. RM-26-118 is cleared by its check standard (6.4). The 6L002 bulk is not (6.3).

##### 6.2 Finished product

All 14 finished product results obtained with VS-26-031 are within 95.0 to 105.0 % of label as reported, in the worst case and on retest where done. The lowest is 6L002: 97.4 % worst case, 97.7 % on retest. **No lot outside its release specification was shipped.**

Reported values for 6J021 and 6K001 to 6K006 stand. The values below do not. They are listed for the Quality Manager's decision on certificates (SOP-QA-012, 4.3). The certificates themselves were not in the file, so the certificate value is taken to be the reported result.

| **Lot** | **Status**                                              | **Reported, %** | **Replace with, %** | **Basis**                    |
|---------|---------------------------------------------------------|-----------------|---------------------|------------------------------|
| 6K007   | Shipped 10-29: Guadalupe Valley (18 drums)              | 100.7           | **100.3**           | Check standard. Retest first |
| 6K008   | Shipped 11-03: South Flores (18 drums)                  | 100.1           | **99.7**            | Check standard. Retest first |
| 6K009   | Shipped 11-05: Kerr County (238 cases)                  | 101.2           | **100.7**           | Retest                       |
| 6L001   | Shipped 11-06: South Flores (12 drums), Medina Lake (6) | 100.1           | **99.4**            | Retest                       |
| 6L002   | Shipped 11-10: Rio Frio (10 drums), Medina Lake (8)     | 98.5            | **97.7**            | Retest                       |
| 6L003   | Released, on hold. None shipped                         | 101.4           | **100.3**           | Retest                       |
| 6L004   | Quarantine. No certificate yet                          | 100.2           | **99.0**            | Retest                       |

##### 6.3 In-process bulk

The bulk tank limit is 98.0 to 102.0 %. Fourteen of the 15 bulk results stay inside it in the worst case. Lot 6L002 does not.

**6L002.** Reported 98.4 % on November 4. Worst case 97.2 %, corrected 97.6 %. The finished product retest of 97.7 % supports this. MBR-AC-01 step 8.4 says a tank outside the limit is not filled: hold, adjust, remix and retest. The tank was filled because the result in hand was a pass. The bulk limit is a process control and not a release limit, so the lot still meets its release specification.

The 6L002 batch record shows RO water at the high side of its range. The T-2 load cell check is under WO-26-412. No batch in the period was adjusted on a chloride result, so the error did not cause a wrong addition of salt or water.

##### 6.4 Raw materials

Limits are 99.0 to 100.5 %.

- **RM-26-118, potassium chloride, in use.** Reported 99.8 %. The worst case is 98.6 %, below the limit, but does not apply. It was tested on October 8 from the amber bottle, with the check standard at 100.03 %. The corrected value is also 99.8 %. The result stands.

- **RM-26-127, sodium chloride, in use.** Reported 100.3 %, worst case 99.1 %, check standard 100.04 %. The result stands.

- **RM-26-136, sodium chloride, on hold.** Reported 100.3 %, worst case 99.1 %, retest 99.5 %. Within limits. 99.5 % replaces 100.3 %. None has been charged to a batch.

- **RM-26-144, potassium chloride, in quarantine.** Reported 100.8 %, recalculated 99.6 %, retest 99.7 %. The titrant error is large enough to explain the high result. The conclusion and closure belong to OOS-26-006.

##### 6.5 Stability

Limits are 95.0 to 105.0 % of label.

- **STB-24-02, 24 months (final).** 99.5 % on October 14 from the amber bottle. Check standard 99.96 %, worst case 98.3 %. The result stands and report STR-26-04 does not change.

- **STB-25-03, 12 months.** 100.2 % on November 9. Corrected 99.2 %, retest 99.2 %. The entry should be 99.2 %. The data had not been reviewed, so no report is affected. Left as it was, the point would hide about 1 % of any change over the study.

##### 6.6 Patient and regulatory considerations

- No credible risk of patient harm was found. All shipped lots are within release limits for chloride and passed every other release test. No complaints or returns were logged through November 17.

- 6L002 is 2.3 % below label chloride, inside the 5 % allowed.

- Five shipped lots (6K007, 6K008, 6K009, 6L001 and 6L002) went to customers with a chloride value that is 0.4 to 0.8 % too high. Corrected certificates are recommended. No recall or return is recommended.

- The Regulatory Specialist should record the reportability decision (21 CFR Parts 803 and 806) for the file.

#### 7. Investigation and root cause

*Method used, evidence, root cause, contributing causes.*

**Method.** 5 Whys, then a check of each factor named in SOP-QA-012 section 5.6. Evidence: titrator export, logbook, tracker and standardization sheets, SOPs and interviews.

**There were two failures, and the late date was not the one that made the results wrong.** Results were already 0.3 to 0.4 % high from October 23 to 29, while the titrant was in date. Restandardizing on October 29 would have reset the value, but the titrant would have gone on weakening in the clear bottle. A fix for only one failure would leave the other open.

| **Why?** | **1. The date was missed**                                                                                                                                           | **2. The titrant lost strength**                                                                                                                                         |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1        | Used after October 29 because nothing at the bench stopped it. The titrator did not lock, the label had no restandardize-by date and the tracker gives no warning.   | Results read high because the titrant fell from 0.1003 N to 0.0991 N.                                                                                                    |
| 2        | The titrator did not lock because its one date field, "Valid Until", held the expiry date, 2027-03-28.                                                               | It weakened because it stood in clear glass under a window from October 19.                                                                                              |
| 3        | The expiry was entered because SOP-QC-021 section 6.4 and OP-QC-030 say only "validity date". The lab has always used the expiry, and the second check confirmed it. | Clear glass was used because the amber bottle cracked and there was no spare.                                                                                            |
| 4        | That left the owner's memory. He was on leave, no backup was named and the handover left it out.                                                                     | No one questioned it because a bottle change needs no form, second check or notice to the other analysts. The analyst did not know silver nitrate is sensitive to light. |
| 5        | It stayed this way because the fix after the March sodium hydroxide event covered one analyst and one solution (DEV-26-006).                                         | It ran for three weeks because the check standard is judged only as pass or fail, with limits of 98.0 to 102.0 %. No one plots it.                                       |

**Root cause 1.** The restandardize-by date is not built into any control that works without the owner. The one automatic stop was set to the wrong date because the procedures do not define "validity date".

**Root cause 2.** A titrant can be moved to another bottle with no check of the bottle or label, and the lab kept no spare amber bottle.

**Why light is the most probable cause of the loss.**

- Strength was steady for 13 days of use in amber glass and began to fall within four days of the move to clear glass.

- The gray film on DB-05 fits silver deposited by light. It has not been analyzed.

- Evaporation would make the titrant stronger, not weaker. Water or residue in the bottle would show as one step, not a steady drift.

- The titrator and check standard are ruled out. Recovery returned to 100.0 % with the new titrant, and the loss was confirmed against separate primary standard.

**Factors examined (SOP-QA-012, 5.6)**

| **Factor**         | **What was found**                                                                                                                                     | **Role**           |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| Procedure          | "Validity date" not defined in SOP-QC-021 or OP-QC-030. No step for a bottle change. No trend check on the check standard.                             | Root cause 1 and 2 |
| Equipment          | TIT-02 can lock on a date but held the wrong one. No spare amber bottle. The new one arrived November 9 and was not fitted.                            | Root cause 1 and 2 |
| Labeling           | Temporary label written from memory, without the restandardize-by date.                                                                                | Contributing       |
| Training           | SOP-QC-021 Rev 03 was read and signed in June 2025, with no practical part. Light sensitivity was not known. The film was not recognized as a deposit. | Contributing       |
| Workload and cover | One owner per solution and no backup. The owner was away for two weeks. One analyst ran 8 of the 10 chloride days in his absence.                      | Contributing       |
| Tracker            | Passive spreadsheet. Opened on November 5 without the overdue line being seen.                                                                         | Contributing       |

Individuals did miss things: the handover, the label and the film. These are not given as the root cause, because in each case no control was in place to catch the miss.

#### 8. Previous occurrences (24 months)

| **Deviation No.**       | **What happened**                                                                                                  | **Action taken**                                                 | **Effective? / relevance**                                                                                                                   |
|-------------------------|--------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| DEV-26-006 (2026-03-24) | Sodium hydroxide VS-26-009 used 4 days past its restandardize-by date. Minor. Cause recorded as analyst oversight. | Analyst retrained. Reminder for that solution on the whiteboard. | **Not effective.** Same failure less than 8 months later, with another solution and owner. The whiteboard still lists only sodium hydroxide. |
| DEV-25-011 (2025-08-12) | pH 4 buffer in a squeeze bottle used 6 days past expiry. The bottle had no expiry date.                            | Analysts reminded to label secondary containers.                 | **Not effective.** The DB-05 label had the same kind of gap.                                                                                 |
| DEV-25-009 (2025-07-08) | Production scale used past its calibration date. Sticker not checked.                                              | Sticker check added to the batch record.                         | Similar. **No repeat in the log.** The check was built into the work.                                                                        |
| DEV-25-006 (2025-04-09) | Stability pull 4 days late. One person held the calendar.                                                          | Calendar shared, backup named.                                   | Similar. **No repeat in the log.** Action B copies this fix.                                                                                 |

The log was reviewed for the 24 months to November 13, 2026 (34 earlier entries). The pattern is clear: reminders and retraining did not hold, and checks built into the work did.

#### 9. Classification and reason

*Minor / Major / Critical, per SOP-QA-012 section 5.8.*

**Major.** Either reason is enough:

- It affected the validity of results used for release, in-process control and stability.

- It repeats the failure in DEV-26-006 (March 24, 2026) within 12 months.

**Not Critical.** No product outside its release specification was distributed, and no credible risk of patient harm was found. The limit that 6L002 missed is the bulk fill limit. Major requires a CAPA and Board review.

#### 10. Recommended disposition

*For decision by the Quality Manager.*

| **Lot / sample / record**    | **Current status**                         | **Recommendation**                                                                                  | **Basis**                                                                                                                |
|------------------------------|--------------------------------------------|-----------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| **6L003**                    | Released, on hold HD-26-031. None shipped. | **Lift the hold** once the certificate is replaced with chloride 100.3 %.                           | Retest 100.3 %. Bulk corrected 100.2 %. All other tests passed.                                                          |
| **6L004**                    | Quarantine                                 | **Release** with chloride 99.0 % on the certificate.                                                | Retest 99.0 %. Bulk corrected 98.7 %, worst case 98.6 %, inside 98.0 to 102.0 %. All other tests passed.                 |
| **6L005**                    | Quarantine                                 | **Release** with chloride 100.3 %.                                                                  | Finished product tested with the new titrant: 100.3 %. Bulk corrected 100.2 %. All other tests passed.                   |
| **RM-26-136**                | Released, on hold                          | **Lift the hold.** Record 99.5 % as the result.                                                     | Retest 99.5 %, worst case 99.1 %. Not yet charged to a batch.                                                            |
| **RM-26-144**                | Quarantine                                 | **Keep in quarantine** until OOS-26-006 is closed.                                                  | Retest 99.7 %, for use in OOS-26-006.                                                                                    |
| **6L002**                    | Shipped 2026-11-10, 18 drums               | **No return.** Replace the certificate with 97.7 %. Note the missed bulk limit in the batch record. | Within release limits on retest and in the worst case. Bulk corrected 97.6 %, below 98.0 %.                              |
| 6K009 and 6L001              | Shipped                                    | Replace the certificates with 100.7 % and 99.4 %.                                                   | Retests.                                                                                                                 |
| 6K007 and 6K008              | Shipped                                    | Retest the retains by 2026-11-30, then replace the certificates with the measured values.           | Corrected values 100.3 % and 99.7 %. Worst case 99.5 % and 98.9 %. Tested in date but after the titrant began to weaken. |
| 6J021, 6K001 to 6K006        | Shipped                                    | No action.                                                                                          | Check standard at its normal level on each test day.                                                                     |
| RM-26-118 and RM-26-127      | Released, in use                           | No action.                                                                                          | As above. See 6.4.                                                                                                       |
| STB-25-03, 12 months         | Entered, not reviewed                      | Enter 99.2 %. Keep 100.2 % in the record, marked with this deviation number.                        | Retest 99.2 %, corrected 99.2 %.                                                                                         |
| STB-24-02 and STR-26-04      | Closed, report issued                      | No change.                                                                                          | Tested at full titrant strength.                                                                                         |
| Bulk results, 6K007 to 6L005 | In the batch records                       | Add the corrected value from Attachment A and this deviation number.                                | Reported values are 0.3 to 1.2 % high.                                                                                   |
| VS-26-031                    | Quarantine, cabinet Q2                     | Discard after this deviation is closed.                                                             | SOP-QC-021 section 8.4.                                                                                                  |

#### 11. Corrective and preventive action

| **No.** | **Action**                                                                                                                                                                                                                                                                                                                                                                                                        | **Cause addressed**                                         | **Owner**         | **Due**    |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|-------------------|------------|
|         | **A. Set the titrator lock to the right date.** In every titrant method on TIT-02 and TIT-01, set "Valid Until" to the restandardize-by date or the expiry, whichever is first. A second analyst checks it against the standardization sheet. Prove it once on each titrator: enter a past date and confirm the method locks. If TIT-01 cannot lock, tell the Quality Manager the same day.                       | Root cause 1                                                | Josiah Reyes      | 2026-12-04 |
|         | **B. Fix the tracker and name backups.** Show days left, sorted by due date, yellow at 7 days and red when due. Calendar reminders go to owner and backup at 7 and 2 days. Proposed backups: Melissa for silver nitrate and hydrochloric acid, Josiah for EDTA and sodium hydroxide. First analyst in on Monday initials the list. A leave handover must list every solution due. Remove the whiteboard reminder. | Root cause 1; no backup; passive tracker; DEV-26-006 action | Melissa Hamilton  | 2026-12-04 |
|         | **C. Control bottle changes.** Keep two spare amber 2 L bottles and take clear bottles out of the titrant cabinet. Use a preprinted label with every section 5.2 field. Record each change in the logbook, with a second analyst signing for bottle type and label, and tell the owner.                                                                                                                           | Root cause 2; labeling                                      | Samir Vasquez     | 2026-12-11 |
|         | **D. Add an alert limit to the check standard.** Plot it daily. Outside 99.7 to 100.3 %, repeat it. If it is confirmed, restandardize before testing samples. Here it would have alerted on October 26, nine days before the 6L002 bulk, with no false alarms on the other days. Review the limit after three months.                                                                                             | Drift not noticed                                           | Josiah Reyes      | 2026-12-18 |
|         | **E. Put A to D in the procedures.** Revise SOP-QC-021 and OP-QC-030: define "validity date", add the bottle change step and the alert limit, and say that a film on the glass counts as a deposit.                                                                                                                                                                                                               | Root cause 1 and 2                                          | Christopher White | 2027-01-08 |
|         | **F. Practical training, in support of A to E.** Each analyst does one supervised bottle change, label and date entry. Cover light sensitivity and deposits.                                                                                                                                                                                                                                                      | Training                                                    | Christopher White | 2027-01-15 |

The letters are for reference in this report. QA assigns CAPA numbers at approval. All dates are inside the 60 days allowed if the report is approved on November 24 (limit January 23, 2027). The only purchase is the two bottles; no software or equipment is needed. Owners and dates are proposals and have not yet been agreed with the people named.

**Until A and B are in place,** the Board should confirm the backups on Tuesday. The next due dates are EDTA on December 5 (a Saturday), silver nitrate on December 13 (a Sunday) and hydrochloric acid on December 17. Sodium hydroxide is due December 4 if it was done on November 20. Weekend dates should be done by the Friday before.

##### Effectiveness check

**Owner:** Sanjay Gibson. **Period:** January 1 to June 30, 2027, about 30 restandardizations. First check March 31, 2027. Final report July 15, 2027.

**Method:** once a month, compare the run dates in the TIT-01 and TIT-02 exports with the tracker, and read the logbook. **Pass requires all of these:**

- No sample titrated with a solution past its restandardize-by date.

- Every titrant restandardized on or before its date.

- Every bottle change has the right bottle, a full label and a second signature.

- Every check standard outside the alert limit has an action recorded the same day.

One failure reopens the CAPA.

#### 12. Conclusion

VS-26-031 was used for 10 working days past its restandardize-by date, and it lost 1.2 % of its strength in a clear bottle. Of 35 chloride results reviewed, 17 stand and 18 read 0.3 to 1.2 % high. No shipped lot is outside its release specification. Lot 6L002 was filled on a bulk result that should have failed.

6L003, 6L004, 6L005 and RM-26-136 can be released as set out in section 10. RM-26-144 waits for OOS-26-006. Certificates for six released lots need a corrected chloride value. The March fix did not work because it relied on people remembering. The proposed actions make the titrator, the tracker and the bottle change do the checking.

#### 13. Attachments

- Attachment A. Affected results (follows the signature page).

- Attachment B. DEV-26-019_Chloride_Recalculation.xlsx, with live formulas.

Records reviewed: TIT-02 export 2026-09-30 to 2026-11-17; logbook LB-QC-014 pp. 41-44; Volumetric Solutions Tracker and standardization sheets, copy of 2026-11-18; QA registers of 2026-11-18; interview notes of 2026-11-16 and 11-17; SOP-QA-012 Rev 07; SOP-QC-021 Rev 03.

#### 14. Signatures

| **Role**              | **Name**        | **Signature** | **Date** |
|-----------------------|-----------------|---------------|----------|
| Investigator          |                 |               |          |
| Quality Manager       | Joan Washington |               |          |

… (the rest is in the original file)
