# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BridgeBP\_design\_power\_v3.xlsx

[Open the file](inputs/BridgeBP_design_power_v3.xlsx) · Excel workbook, 11 KB

**Sheet: README**

- BridgeBP resubmission: power for mean SBP at 6 weeks
- James Hicks, Biostatistics Core. v3, 11 May 2026.
- What this is. Power at two-sided 5% for a difference in mean systolic pressure 6 weeks after birth. I ran hospital counts of 10, 11, 12 and 14. Fourteen is the count in the original application. I have not tried to settle which count or which design we use.
- Method. Generalized least squares on hospital-period means, fresh patients in each period, t reference with K - 2 degrees of freedom, K = number of randomized units, split as evenly as possible. Each further fixed effect for a randomization stratum takes one more degree of freedom; at K = 10 that costs about 2 points. Simulating the mixed model in six cells gave answers within 3 points.
- m is completed 6-week assessments per unit per period. Total is K x the sum over periods. It assumes the assessments are spread equally over units.
- Inputs. SD 12.9 mmHg. ICC 0.021 (95% CI 0.008 to 0.052) and cluster autocorrelation 0.80, both from routine 6-week visits at the 12 hospitals without BridgeBP, 2024 and 2025. The original application used an ICC of 0.01 and I cannot find where it came from.
- Effect sizes. 4.0 mmHg is the smallest difference the clinical group would change practice for (see outcome memo). 6.5 mmHg is the before/after difference in the pilot workbook.
- Designs. PAR: parallel, one measurement period. PAR+B: parallel with a baseline period before anyone starts, first m is baseline and second is follow-up. SW: stepped wedge, two hospitals cross over per step.
- SW models. IT: the effect is the same from the first day after crossover onward, as in the original application. ETI: a separate effect for each period since crossover, power is for their average. I assumed 5-month periods because enrollment in the pilot took about a quarter to settle. K = 11 does not divide into pairs, so no SW rows.
- Other sheets. Other outcomes has rough power for the non-SBP candidates with every eligible patient counted. Subgroups has the smallest difference in effect between two patient groups that each design could pick up.

**Sheet: Power SBP**

| Design | K units | m per unit per period | Total assessments | 4.0 mmHg, ICC 0.008 | 4.0 mmHg, ICC 0.021 | 4.0 mmHg, ICC 0.052 | 6.5 mmHg, ICC 0.008 | 6.5 mmHg, ICC 0.021 | 6.5 mmHg, ICC 0.052 |
|---|---|---|---|---|---|---|---|---|---|
| PAR | 10 | 100 | 1000 | 0.892 | 0.688 | 0.413 | 0.999 | 0.977 | 0.803 |
| PAR | 10 | 180 | 1800 | 0.957 | 0.752 | 0.438 | 1 | 0.989 | 0.829 |
| PAR+B | 10 | 40 then 40 | 800 | 0.678 | 0.584 | 0.467 | 0.974 | 0.939 | 0.858 |
| PAR+B | 10 | 40 then 80 | 1200 | 0.872 | 0.743 | 0.566 | 0.999 | 0.988 | 0.93 |
| PAR+B | 10 | 60 then 60 | 1200 | 0.81 | 0.703 | 0.554 | 0.995 | 0.98 | 0.922 |
| PAR+B | 10 | 60 then 120 | 1800 | 0.943 | 0.831 | 0.641 | 1 | 0.997 | 0.963 |
| PAR+B | 10 | 80 then 80 | 1600 | 0.885 | 0.779 | 0.612 | 0.999 | 0.993 | 0.952 |
| PAR+B | 10 | 80 then 160 | 2400 | 0.972 | 0.881 | 0.688 | 1 | 0.999 | 0.977 |
| SW IT | 10 | 20 x 6 periods | 1200 | 0.867 | 0.81 | 0.739 | 0.999 | 0.995 | 0.987 |
| SW ETI | 10 | 20 x 6 periods | 1200 | 0.684 | 0.56 | 0.44 | 0.976 | 0.926 | 0.832 |
| SW IT | 10 | 30 x 6 periods | 1800 | 0.952 | 0.914 | 0.851 | 1 | 1 | 0.998 |
| SW ETI | 10 | 30 x 6 periods | 1800 | 0.803 | 0.671 | 0.533 | 0.995 | 0.972 | 0.909 |
| SW IT | 10 | 40 x 6 periods | 2400 | 0.983 | 0.96 | 0.91 | 1 | 1 | 1 |
| SW ETI | 10 | 40 x 6 periods | 2400 | 0.872 | 0.747 | 0.601 | 0.999 | 0.988 | 0.947 |
| PAR | 11 | 100 | 1100 | 0.926 | 0.742 | 0.457 | 1 | 0.988 | 0.85 |
| PAR | 11 | 180 | 1980 | 0.975 | 0.803 | 0.484 | 1 | 0.995 | 0.873 |
| PAR+B | 11 | 40 then 40 | 880 | 0.728 | 0.634 | 0.511 | 0.986 | 0.961 | 0.895 |
| PAR+B | 11 | 40 then 80 | 1320 | 0.907 | 0.791 | 0.616 | 1 | 0.994 | 0.954 |
| PAR+B | 11 | 60 then 60 | 1320 | 0.853 | 0.753 | 0.603 | 0.998 | 0.989 | 0.948 |
| PAR+B | 11 | 60 then 120 | 1980 | 0.964 | 0.872 | 0.692 | 1 | 0.999 | 0.978 |
| PAR+B | 11 | 80 then 80 | 1760 | 0.918 | 0.825 | 0.663 | 1 | 0.997 | 0.97 |
| PAR+B | 11 | 80 then 160 | 2640 | 0.984 | 0.915 | 0.738 | 1 | 1 | 0.987 |
| PAR | 12 | 100 | 1200 | 0.95 | 0.787 | 0.499 | 1 | 0.994 | 0.886 |
| PAR | 12 | 180 | 2160 | 0.985 | 0.845 | 0.527 | 1 | 0.998 | 0.907 |
| PAR+B | 12 | 40 then 40 | 960 | 0.778 | 0.686 | 0.56 | 0.993 | 0.977 | 0.927 |
| PAR+B | 12 | 40 then 80 | 1440 | 0.937 | 0.837 | 0.668 | 1 | 0.997 | 0.972 |
| PAR+B | 12 | 60 then 60 | 1440 | 0.892 | 0.801 | 0.654 | 0.999 | 0.995 | 0.968 |
| PAR+B | 12 | 60 then 120 | 2160 | 0.979 | 0.908 | 0.743 | 1 | 1 | 0.988 |
| PAR+B | 12 | 80 then 80 | 1920 | 0.945 | 0.867 | 0.714 | 1 | 0.999 | 0.983 |
| PAR+B | 12 | 80 then 160 | 2880 | 0.992 | 0.942 | 0.787 | 1 | 1 | 0.994 |
| SW IT | 12 | 20 x 7 periods | 1680 | 0.964 | 0.934 | 0.888 | 1 | 1 | 0.999 |
| SW ETI | 12 | 20 x 7 periods | 1680 | 0.834 | 0.713 | 0.581 | 0.997 | 0.983 | 0.938 |
| SW IT | 12 | 30 x 7 periods | 2520 | 0.993 | 0.982 | 0.956 | 1 | 1 | 1 |
| SW ETI | 12 | 30 x 7 periods | 2520 | 0.921 | 0.819 | 0.687 | 1 | 0.996 | 0.977 |
| SW IT | 12 | 40 x 7 periods | 3360 | 0.999 | 0.995 | 0.981 |   | 1 | 1 |
| SW ETI | 12 | 40 x 7 periods | 3360 | 0.96 | 0.882 | 0.758 | 1 | 0.999 | 0.99 |
| PAR | 14 | 100 | 1400 | 0.978 | 0.858 | 0.576 | 1 | 0.998 | 0.936 |
| PAR | 14 | 180 | 2520 | 0.995 | 0.905 | 0.606 | 1 | 1 | 0.95 |
| PAR+B | 14 | 40 then 40 | 1120 | 0.85 | 0.767 | 0.64 | 0.998 | 0.992 | 0.964 |
| PAR+B | 14 | 40 then 80 | 1680 | 0.97 | 0.899 | 0.749 | 1 | 0.999 | 0.989 |
| PAR+B | 14 | 60 then 60 | 1680 | 0.94 | 0.87 | 0.736 | 1 | 0.999 | 0.987 |
| PAR+B | 14 | 60 then 120 | 2520 | 0.992 | 0.951 | 0.819 | 1 | 1 | 0.996 |
| PAR+B | 14 | 80 then 80 | 2240 | 0.975 | 0.922 | 0.793 | 1 | 1 | 0.994 |
| PAR+B | 14 | 80 then 160 | 3360 | 0.998 | 0.973 | 0.858 | 1 | 1 | 0.998 |
| SW IT | 14 | 20 x 8 periods | 2240 | 0.993 | 0.983 | 0.963 | 1 | 1 | 1 |
| SW ETI | 14 | 20 x 8 periods | 2240 | 0.925 | 0.83 | 0.708 | 1 | 0.997 | 0.982 |
| SW IT | 14 | 30 x 8 periods | 3360 | 0.999 | 0.998 | 0.991 | 1 | 1 | 1 |
| SW ETI | 14 | 30 x 8 periods | 3360 | 0.974 | 0.913 | 0.811 | 1 | 1 | 0.996 |
| SW IT | 14 | 40 x 8 periods | 4480 | 1 | 1 | 0.997 | 1 |   | 1 |
| SW ETI | 14 | 40 x 8 periods | 4480 | 0.99 | 0.953 | 0.871 | 1 | 1 | 0.999 |

**Sheet: Other outcomes**

| Outcome | Usual care | Target | ICC | Power, K = 10 | Power, K = 14 |
|---|---|---|---|---|---|
| Hypertension readmission within 42 days | 0.029 | 0.02 | 0.003 | 0.18 | 0.24 |
| Severe maternal morbidity or death within 42 days | 0.008 | 0.0055 | 0.001 | 0.1 | 0.13 |
| Any BP recorded within 10 days | 0.51 | 0.8 | 0.03 | 1 | 1 |
| Severe-range BP recorded within 10 days | 0.062 | 0.041 | 0.004 | 0.34 | 0.48 |
| Parallel, 12 months of follow-up, about 297 eligible patients per unit. The target for 10-day severe-range BP is the one-third reduction assumed in the original application. |   |   |   |   |   |

**Sheet: Subgroups**

| Comparison | Share in first group | K units | Follow-up m per unit | Smallest difference in effect detectable at 80% power, mmHg |
|---|---|---|---|---|
| Black vs all other patients | 0.44 | 10 | 120 | 4.2 |
| Black vs all other patients | 0.44 | 12 | 120 | 3.8 |
| Black vs all other patients | 0.44 | 14 | 120 | 3.5 |
| Interpreter needed vs not | 0.13 | 10 | 120 | 6.1 |
| Interpreter needed vs not | 0.13 | 12 | 120 | 5.6 |
| Interpreter needed vs not | 0.13 | 14 | 120 | 5.2 |
| Within-hospital comparison of the treatment effect between groups, follow-up period only. Assumes the gap between groups does not itself vary by hospital. |   |   |   |   |

## BridgeBP\_nursing\_notes\_for\_resubmission\_14May.eml

[Open the file](inputs/BridgeBP_nursing_notes_for_resubmission_14May.eml) · email, 2 KB

```
From: Luz Harvey <lharvey@patapscounionhealth.org>
To: Nicole Marshall <nmarshall@patapscounionhealth.org>
Cc: Opal Guerrero <oguerrero@patapscounionhealth.org>
Date: Thu, 14 May 2026 12:07:33 -0400
Subject: BridgeBP nursing side: things for the resubmission

Hi Nicole,

You asked for what the reviewers couldn't see about how this runs. Notes from me and the two unit leads.

Starting a hospital. It takes my team a full quarter per hospital: order set, training every postpartum nurse on every shift, then sitting with them for the first weeks. At H03 and H07 we were at about 40% of patients enrolled in month one and over 80% by month four, and it has stayed there. With the people in the budget I can bring up three hospitals in a quarter. Four would mean doing it badly. I have said this to Gary.

What has gone well. Nurses like it. Patients like it more. The discharging doctors and midwives have really come round to it. Before, a lot of borderline pressures never made it onto the problem list. Now they put the diagnosis in at discharge so the patient can go home with a cuff. One of the residents calls it the cuff code.

What a nurse does. It isn't just handing over a cuff. The whole unit changes how it does discharge teaching, the pressure parameters go on the board, and the team gets a report every Monday. You can't have half the patients on a hallway doing it. We tried that for two weeks at Severn Bend in December 2024 and everyone got the teaching.

When a reading is high. 150/100 gets a call the same day and usually a medicine change. 160/110 that stays up gets sent in. We send people in who in the old days would have been home and not known. I think that is the program doing its job.

Phones and languages. About one in five patients gets turned away now because of the phone or because the texts are only in English. We have been trying 40 of the cellular cuffs since February. They plug into nothing, they need no phone, and the readings come through just the same. We call those patients instead of texting. The interpreter line works fine for the calls.

After 10 days the cuff is theirs to keep. I get asked about that a lot.

Parking at Severn Bend is still terrible if you are planning a site visit.

Luz

Luz Harvey, RN, MSN
Director, BridgeBP Nursing
```

## BridgeBP\_pilot\_monthly\_2024-2025.xlsx

[Open the file](inputs/BridgeBP_pilot_monthly_2024-2025.xlsx) · Excel workbook, 9 KB

**Sheet: Monthly**

| hospital | month | births | bp\_qualified | hdp\_dx\_discharge | enrolled\_bridgebp | any\_bp\_10d | severe\_bp\_10d | htn\_ed\_visit\_42d | htn\_readmit\_42d | attended\_6wk | sbp\_6wk\_mean | sbp\_discharge\_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H03 | 2024-01 | 249 | 38 | 28 | 0 | 13 | 2 | 1 | 0 | 16 | 131.6 | 139.5 |
| H03 | 2024-02 | 256 | 39 | 32 | 0 | 14 | 2 | 2 | 0 | 18 | 131.9 | 139 |
| H03 | 2024-03 | 254 | 39 | 31 | 0 | 13 | 2 | 2 | 3 | 18 | 131.6 | 139.2 |
| H03 | 2024-04 | 266 | 43 | 32 | 0 | 15 | 2 | 3 | 2 | 18 | 131 | 140 |
| H03 | 2024-05 | 268 | 43 | 32 | 0 | 15 | 2 | 2 | 1 | 18 | 132.2 | 139.7 |
| H03 | 2024-06 | 261 | 39 | 31 | 0 | 15 | 2 | 3 | 0 | 18 | 133.3 | 138.9 |
| H03 | 2024-07 | 289 | 49 | 38 | 0 | 18 | 2 | 3 | 0 | 22 | 131.5 | 139.3 |
| H03 | 2024-08 | 255 | 39 | 33 | 0 | 15 | 2 | 1 | 2 | 18 | 131.1 | 138.6 |
| H03 | 2024-09 | 248 | 40 | 30 | 0 | 14 | 2 | 1 | 0 | 17 | 130.6 | 139 |
| H03 | 2024-10 | 285 | 42 | 36 | 0 | 17 | 2 | 4 | 0 | 20 | 132.7 | 139.2 |
| H03 | 2024-11 | 276 | 41 | 34 | 0 | 16 | 2 | 3 | 1 | 19 | 131.3 | 139.2 |
| H03 | 2024-12 | 249 | 39 | 31 | 0 | 13 | 1 | 2 | 2 | 17 | 131.9 | 140.3 |
| H03 | 2025-01 | 254 | 39 | 34 | 13 | 21 | 3 | 1 | 1 | 21 | 128.8 | 138.9 |
| H03 | 2025-02 | 261 | 40 | 41 | 23 | 32 | 4 | 5 | 2 | 25 | 127.2 | 136.7 |
| H03 | 2025-03 | 258 | 42 | 43 | 30 | 36 | 5 | 4 | 4 | 31 | 124.9 | 135.6 |
| H03 | 2025-04 | 271 | 42 | 48 | 39 | 42 | 6 | 7 | 0 | 33 | 123.8 | 135.3 |
| H03 | 2025-05 | 268 | 38 | 45 | 39 | 40 | 7 | 3 | 0 | 31 | 123.5 | 136.7 |
| H03 | 2025-06 | 242 | 37 | 42 | 34 | 37 | 6 | 2 | 2 | 30 | 125.2 | 136 |
| H03 | 2025-07 | 246 | 37 | 42 | 35 | 37 | 4 | 1 | 1 | 29 | 123.6 | 136.1 |
| H03 | 2025-08 | 267 | 42 | 50 | 41 | 43 | 8 | 4 | 0 | 34 | 125.8 | 136.3 |
| H03 | 2025-09 | 248 | 40 | 43 | 37 | 38 | 6 | 4 | 4 | 29 | 124 | 136.6 |
| H03 | 2025-10 | 254 | 39 | 46 | 39 | 41 | 7 | 0 | 2 | 32 | 125.7 | 136.5 |
| H03 | 2025-11 | 267 | 40 | 41 | 35 | 36 | 5 | 5 | 0 | 29 | 125.4 | 136 |
| H03 | 2025-12 | 241 | 35 | 42 | 35 | 37 | 5 | 5 | 2 | 30 | 125.2 | 136 |
| H07 | 2024-01 | 188 | 29 | 23 | 0 | 10 | 1 | 1 | 0 | 13 | 131.5 | 139.5 |
| H07 | 2024-02 | 193 | 28 | 24 | 0 | 11 | 1 | 1 | 1 | 13 | 130.7 | 138.7 |
| H07 | 2024-03 | 173 | 25 | 21 | 0 | 9 | 1 | 1 | 0 | 12 | 131.3 | 138.9 |
| H07 | 2024-04 | 177 | 26 | 22 | 0 | 11 | 2 | 0 | 1 | 13 | 133.3 | 138.7 |
| H07 | 2024-05 | 192 | 30 | 25 | 0 | 12 | 2 | 5 | 0 | 15 | 132.3 | 138.7 |
| H07 | 2024-06 | 177 | 27 | 22 | 0 | 9 | 1 | 0 | 1 | 13 | 132.5 | 139.2 |
| H07 | 2024-07 | 184 | 28 | 23 | 0 | 10 | 1 | 2 | 1 | 14 | 132.4 | 138.6 |
| H07 | 2024-08 | 187 | 26 | 22 | 0 | 10 | 1 | 3 | 1 | 12 | 130.3 | 138.7 |
| H07 | 2024-09 | 188 | 28 | 24 | 0 | 12 | 2 | 0 | 0 | 14 | 131.7 | 139.1 |
| H07 | 2024-10 | 184 | 29 | 22 | 0 | 11 | 2 | 2 | 1 | 13 | 132 | 138.6 |
| H07 | 2024-11 | 206 | 32 | 26 | 0 | 12 | 2 | 2 | 1 | 14 | 132 | 138.8 |
| H07 | 2024-12 | 190 | 28 | 25 | 0 | 11 | 2 | 3 | 0 | 16 | 132.4 | 139.4 |
| H07 | 2025-01 | 187 | 27 | 27 | 12 | 19 | 3 | 1 | 1 | 16 | 127.8 | 137.8 |
| H07 | 2025-02 | 177 | 26 | 28 | 15 | 21 | 3 | 0 | 1 | 18 | 126.5 | 137.1 |
| H07 | 2025-03 | 193 | 28 | 31 | 21 | 25 | 3 | 2 | 2 | 21 | 125 | 135.4 |
| H07 | 2025-04 | 185 | 27 | 32 | 25 | 28 | 4 | 2 | 2 | 22 | 124.3 | 135.7 |
| H07 | 2025-05 | 192 | 28 | 31 | 24 | 26 | 4 | 1 | 1 | 22 | 125.5 | 135.7 |
| H07 | 2025-06 | 184 | 29 | 30 | 23 | 26 | 3 | 3 | 0 | 22 | 126.4 | 136.3 |
| H07 | 2025-07 | 194 | 31 | 31 | 26 | 27 | 3 | 5 | 0 | 23 | 124.8 | 135.5 |
| H07 | 2025-08 | 188 | 29 | 31 | 25 | 27 | 3 | 2 | 0 | 21 | 124.6 | 135.7 |
| H07 | 2025-09 | 185 | 30 | 32 | 27 | 28 | 4 | 3 | 2 | 23 | 125.8 | 136.6 |
| H07 | 2025-10 | 178 | 24 | 30 | 25 | 26 | 3 | 7 | 0 | 21 | 125.6 | 136.2 |
| H07 | 2025-11 | 197 | 27 | 31 | 27 | 28 | 4 | 2 | 0 | 22 | 124.9 | 136 |
| H07 | 2025-12 | 178 | 25 | 29 | 24 | 26 | 4 | 0 | 3 | 21 | 125.5 | 136.7 |

**Sheet: Field notes**

| Field | Meaning |
|---|---|
| births | Live-birth admissions discharged in the month |
| bp\_qualified | Two or more readings of 140/90 or higher at least 4 h apart, 20 weeks to discharge. Query on charted vital signs |
| hdp\_dx\_discharge | HDP diagnosis entered by the discharging clinician (O11, O13-O16). All later columns are counts among these patients |
| enrolled\_bridgebp | Left hospital with a BridgeBP cuff and first text confirmed |
| any\_bp\_10d | Any reading in the record within 10 days after discharge: clinic, ED, outside record or BridgeBP device feed |
| severe\_bp\_10d | Any reading in the record within 10 days of 160 systolic or 110 diastolic or higher |
| htn\_ed\_visit\_42d | ED or OB triage visit for hypertension within 42 days, any Maryland hospital (state HIE) |
| htn\_readmit\_42d | Inpatient readmission for hypertension within 42 days, any Maryland hospital (state HIE) |
| attended\_6wk | Attended the routine 6-week clinic visit |
| sbp\_6wk\_mean | Mean SBP, first reading, among patients who attended |
| sbp\_discharge\_mean | Mean of the last SBP before discharge, all patients in hdp\_dx\_discharge |
|   | BridgeBP went live at both hospitals on 6 January 2025. The application submitted in September 2025 used data through June 2025. |

## BridgeBP\_planning\_costs\_13May2026.xlsx

[Open the file](inputs/BridgeBP_planning_costs_13May2026.xlsx) · Excel workbook, 7 KB

**Sheet: Costs**

| BridgeBP resubmission: costs to plan against |   |   |   |   |
|---|---|---|---|---|
| Frank Johnston, Sponsored Projects. 13 May 2026. Direct costs, full 48 months, inflation already in. |   |   |   |   |
| Line | Item | Cost, \$ | Unit | Note |
| F1 | Personnel, all investigators and staff | 1138000 | 48 months | Includes biostatistics at 0.6 FTE |
| F2 | Data coordinating center and state HIE feed | 164000 | 48 months |   |
| F3 | Home examiner contract, set-up and management | 112000 | 48 months | Fixed part only. Visits are V1 |
| F4 | Patient and community advisory board | 58000 | 48 months |   |
| F5 | Safety monitoring board and medical monitor | 46000 | 48 months |   |
| F6 | Community partner organizations | 40000 | 48 months |   |
| F7 | Translated texts and interpreter line | 22000 | 48 months | Spanish, Haitian Creole, Amharic, French, Nepali |
| F8 | IRB and regulatory | 21000 | 48 months |   |
| F9 | Travel | 18000 | 48 months |   |
| F10 | Publication | 8000 | 48 months |   |
| V1 | Home BP examiner visit | 196 | per completed visit | Contract price. Already carries the cost of no-shows and refusals |
| V2 | BridgeBP onboarding | 38500 | per hospital | Training, order set build, go-live support |
| V3 | BridgeBP kit, Bluetooth cuff | 58 | per patient | Needs the patient's own smartphone and data plan |
| V4 | BridgeBP kit, cellular cuff | 94 | per patient | No phone needed. Same readings feed |
| V5 | BridgeBP nurse monitoring and texts | 92 | per patient | 10 days |
| O1 | Aim 3 of the September application (risk model) | 268400 | 48 months | Data scientist, cloud computing, prospective validation |
| Award ceiling is \$2,900,000 including the Foundation's 12% indirect on all direct costs. That is \$2,589,285 direct. |   |   |   |   |
| The award pays for BridgeBP patients from onboarding until the last follow-up patient at that hospital is enrolled. For planning, take half of the BP-qualified patients at the randomized hospitals as the BridgeBP group, pro-rated for months running. |   |   |   |   |
| Hospitals that start BridgeBP after their part of the trial is over pay for their own onboarding, kits and nurse time. Agreed with Gary Fontenot 8 May. |   |   |   |   |
| No cost extensions and no supplements. If it does not fit it does not go in. |   |   |   |   |

## BridgeBP\_references.bib

[Open the file](inputs/BridgeBP_references.bib) · BIB file, 6 KB

```
% BridgeBP reference library, exported 15 May 2026
% Biostatistics Core shared library. Entries checked against the journals at export.

@article{ford2022,
  author  = {Ford ND and Cox S and Ko JY and others},
  title   = {Hypertensive disorders in pregnancy and mortality at delivery hospitalization --- United States, 2017--2019},
  journal = {MMWR Morb Mortal Wkly Rep},
  year    = {2022},
  volume  = {71},
  number  = {17},
  pages   = {585--591}
}

@article{petersen2019,
  author  = {Petersen EE and Davis NL and Goodman D and others},
  title   = {Vital signs: pregnancy-related deaths, United States, 2011--2015, and strategies for prevention, 13 states, 2013--2017},
  journal = {MMWR Morb Mortal Wkly Rep},
  year    = {2019},
  volume  = {68},
  number  = {18},
  pages   = {423--429}
}

@article{acog736,
  author  = {{American College of Obstetricians and Gynecologists}},
  title   = {ACOG Committee Opinion No. 736: Optimizing postpartum care},
  journal = {Obstet Gynecol},
  year    = {2018},
  volume  = {131},
  number  = {5},
  pages   = {e140--e150}
}

@article{acog222,
  author  = {{American College of Obstetricians and Gynecologists}},
  title   = {Gestational hypertension and preeclampsia: ACOG Practice Bulletin, Number 222},
  journal = {Obstet Gynecol},
  year    = {2020},
  volume  = {135},
  number  = {6},
  pages   = {e237--e260}
}

@article{hirshberg2018,
  author  = {Hirshberg A and Downes K and Srinivas S},
  title   = {Comparing standard office-based follow-up with text-based remote monitoring in the management of postpartum hypertension: a randomised clinical trial},
  journal = {BMJ Qual Saf},
  year    = {2018},
  volume  = {27},
  number  = {11},
  pages   = {871--877}
}

@article{hoppe2020,
  author  = {Hoppe KK and Thomas N and Zernick M and others},
  title   = {Telehealth with remote blood pressure monitoring compared with standard care for postpartum hypertension},
  journal = {Am J Obstet Gynecol},
  year    = {2020},
  volume  = {223},
  number  = {4},
  pages   = {585--588}
}

@article{hussey2007,
  author  = {Hussey MA and Hughes JP},
  title   = {Design and analysis of stepped wedge cluster randomized trials},
  journal = {Contemp Clin Trials},
  year    = {2007},
  volume  = {28},
  number  = {2},
  pages   = {182--191}
}

@article{hemming2015,
  author  = {Hemming K and Haines TP and Chilton PJ and Girling AJ and Lilford RJ},
  title   = {The stepped wedge cluster randomised trial: rationale, design, analysis, and reporting},
  journal = {BMJ},
  year    = {2015},
  volume  = {350},
  pages   = {h391}
}

@article{hemming2018,
  author  = {Hemming K and Taljaard M and McKenzie JE and others},
  title   = {Reporting of stepped wedge cluster randomised trials: extension of the CONSORT 2010 statement with explanation and elaboration},
  journal = {BMJ},
  year    = {2018},
  volume  = {363},
  pages   = {k1614}
}

@article{campbell2012,
  author  = {Campbell MK and Piaggio G and Elbourne DR and Altman DG},
  title   = {Consort 2010 statement: extension to cluster randomised trials},
  journal = {BMJ},
  year    = {2012},
  volume  = {345},
  pages   = {e5661}
}

@article{hooper2015,
  author  = {Hooper R and Bourke L},
  title   = {Cluster randomised trials with repeated cross sections: alternatives to parallel group designs},
  journal = {BMJ},
  year    = {2015},
  volume  = {350},
  pages   = {h2925}
}

@article{kenny2022,
  author  = {Kenny A and Voldal EC and Xia F and Heagerty PJ and Hughes JP},
  title   = {Analysis of stepped wedge cluster randomized trials in the presence of a time-varying treatment effect},
  journal = {Stat Med},
  year    = {2022},
  volume  = {41},
  number  = {22},
  pages   = {4311--4339}
}

@article{kasza2019,
  author  = {Kasza J and Hemming K and Hooper R and Matthews JNS and Forbes AB},
  title   = {Impact of non-uniform correlation structure on sample size and power in multiple-period cluster randomised trials},
  journal = {Stat Methods Med Res},
  year    = {2019},
  volume  = {28},
  number  = {3},
  pages   = {703--716}
}

@article{li2021,
  author  = {Li F and Hughes JP and Hemming K and Taljaard M and Melnick ER and Heagerty PJ},
  title   = {Mixed-effects models for the design and analysis of stepped wedge cluster randomized trials: an overview},
  journal = {Stat Methods Med Res},
  year    = {2021},
  volume  = {30},
  number  = {2},
  pages   = {612--639}
}

@article{li2016,
  author  = {Li F and Lokhnygina Y and Murray DM and Heagerty PJ and DeLong ER},
  title   = {An evaluation of constrained randomization for the design and analysis of group-randomized trials},
  journal = {Stat Med},
  year    = {2016},
  volume  = {35},
  number  = {10},
  pages   = {1565--1579}
}

@article{kenward1997,
  author  = {Kenward MG and Roger JH},
  title   = {Small sample inference for fixed effects from restricted maximum likelihood},
  journal = {Biometrics},
  year    = {1997},
  volume  = {53},
  number  = {3},
  pages   = {983--997}
}

@article{yang2020,
  author  = {Yang S and Li F and Starks MA and Hernandez AF and Mentz RJ and Choudhury KR},
  title   = {Sample size requirements for detecting treatment effect heterogeneity in cluster randomized trials},
  journal = {Stat Med},
  year    = {2020},
  volume  = {39},
  number  = {28},
  pages   = {4218--4237}
}

@article{kahan2023,
  author  = {Kahan BC and Li F and Copas AJ and Harhay MO},
  title   = {Estimands in cluster-randomized trials: choosing analyses that answer the right question},
  journal = {Int J Epidemiol},
  year    = {2023},
  volume  = {52},
  number  = {1},
  pages   = {107--118}
}

@article{loudon2015,
  author  = {Loudon K and Treweek S and Sullivan F and Donnan P and Thorpe KE and Zwarenstein M},
  title   = {The PRECIS-2 tool: designing trials that are fit for purpose},
  journal = {BMJ},
  year    = {2015},
  volume  = {350},
  pages   = {h2147}
}

@techreport{iche9r1,
  author      = {{International Council for Harmonisation}},
  title       = {ICH E9(R1): Addendum on estimands and sensitivity analysis in clinical trials to the guideline on statistical principles for clinical trials},
  institution = {ICH},
  year        = {2019}
}

@article{weijer2012,
  author  = {Weijer C and Grimshaw JM and Eccles MP and others},
  title   = {The Ottawa Statement on the ethical design and conduct of cluster randomized trials},
  journal = {PLoS Med},
  year    = {2012},
  volume  = {9},
  number  = {11},
  pages   = {e1001346}
}
```

## CDO-2026-118\_candidate\_outcomes.docx

[Open the file](inputs/CDO-2026-118_candidate_outcomes.docx) · Word document, 38 KB

#### Candidate outcomes for the BridgeBP resubmission: where each number comes from

From: Opal Guerrero, Clinical Data Operations  
To: Nicole Marshall. Copy: Biostatistics Core  
Date: 11 May 2026  
Ref: CDO-2026-118

Nicole asked what we could actually deliver for each outcome people have suggested since the reviews came back. This covers source, completeness and cost. I have not ranked them. "Usual care" is the 12 hospitals without BridgeBP, calendar 2025, among patients with an HDP diagnosis at discharge.

|     | **Outcome**                                                              | **Source**                                                                                                            | **Usual care 2025** | **Who has a value**                                                 | **Cost**                            |
|-----|--------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------|---------------------|---------------------------------------------------------------------|-------------------------------------|
| A   | Any BP 160/110 or higher within 10 days of discharge (September primary) | Any reading in the record: clinic, ED, outside record, BridgeBP feed                                                  | 6.2%                | Everyone is scored. No reading counts as no. 51% had a reading      | None                                |
| B   | Any BP recorded within 10 days                                           | Same as A                                                                                                             | 51%                 | Everyone                                                            | None                                |
| C   | Readmission for hypertension within 42 days (Reviewer 1)                 | State HIE admission feed, all Maryland hospitals                                                                      | 2.9%                | Everyone except the 1% to 2% who deliver here and live out of state | In the HIE feed fee                 |
| D   | Severe maternal morbidity or death within 42 days                        | State HIE plus birth admission codes plus vital records                                                               | 0.8%                | As C. Vital records run 5 months behind                             | In the HIE feed fee                 |
| E   | Mean SBP 42 days after birth (window 39 to 49), home examiner            | Contract examiners at the patient's home. Three seated readings on their own calibrated monitor, mean of the last two | Not collected now   | 81% of patients sent to the contractor                              | Priced per visit, see Frank's sheet |
| F   | Mean SBP at the routine 6-week clinic visit                              | First reading at the visit, in the record                                                                             | 129.8 mmHg          | 61% of patients attend. Black patients 52%, others 69%              | None                                |
| G   | Worry about blood pressure, 6 weeks, phone survey                        | Call center, five questions                                                                                           | Not collected now   | About 55% answer                                                    | \$31 per completed call             |

##### Notes

- E. This is the contractor we used for the LIPID-Home study in 2023 and 2024. Completion was 79% in one arm and 83% in the other. The examiners work from a list of names, addresses and visit windows. The list does not show the hospital or study group. They take the monitor away with them. They can do up to 120 completed visits a month across the state. Consent is taken by our central call team when they book the visit.

- E and C need a list of who is in the study. We can build that from discharge diagnosis or from charted vital signs, nightly, for any hospital. The charted version uses the BP-qualified definition in the roster.

- A and B. After a hospital moves to the new record, device readings and outpatient readings land in one flowsheet. Before that they sit in separate systems and we merge them by hand. Expect the series to jump at go-live.

- C. The feed gives the admission and the primary diagnosis. It does not say who sent the patient in.

- F. The visit type is booked by the clinic. We cannot make people come.

- What difference matters. The group that met on 12 March (Marshall, two cardiologists, three OB leads, two patient advisors) agreed that 4 mmHg in mean systolic pressure at 6 weeks is the smallest difference that would change what they do. Minutes are filed under the same reference.

## OC-074r5\_OneChart\_birth\_hospital\_schedule.pdf

[Open the file](inputs/OC-074r5_OneChart_birth_hospital_schedule.pdf) · PDF, 43 KB

```
--- page 1 of 2 ---
OneChart Program   OC-074 rev 5   Internal
Page 1
OneChart: birth hospital go-live schedule
Program notice OC-074, revision 5. Issued 22 April 2026 by Tariq Richards, OneChart Program Director.
Replaces revision 4 (January 2026).
All PUHS birth hospitals move to OneChart in two waves. The dates below were approved by the
Executive Steering Group on 20 April 2026. Wave B moved from October 2027 to February 2028 to
give the Howard and Prince George's teams a full training cycle.
ID
Hospital
Wave
Go-live
Change freeze
H01
Canton Basin Hospital
A
Sat 6 March 2027
6 December 2026 to 4 June
2027
H02
Loch Haven Medical Center
A
Sat 6 March 2027
6 December 2026 to 4 June
2027
H03
Patapsco Union Medical Center
A
Sat 6 March 2027
6 December 2026 to 4 June
2027
H04
Carroll Manor Hospital
A
Sat 6 March 2027
6 December 2026 to 4 June
2027
H05
Middle Branch Community Hospital
A
Sat 6 March 2027
6 December 2026 to 4 June
2027
H06
Gwynn Oak Hospital
A
Sat 6 March 2027
6 December 2026 to 4 June
2027
H07
Severn Bend Medical Center
B
Sat 5 February 2028
7 November 2027 to 5 May
2028
H08
Elk Neck Regional Hospital
A
Sat 6 March 2027
6 December 2026 to 4 June
2027
H09
Choptank Shore Hospital
B
Sat 5 February 2028
7 November 2027 to 5 May
2028
H10
Tred Avon Memorial Hospital
B
Sat 5 February 2028
7 November 2027 to 5 May
2028
H11
Frederick Road Medical Center
B
Sat 5 February 2028
7 November 2027 to 5 May
2028
H12
South Mountain Hospital
B
Sat 5 February 2028
7 November 2027 to 5 May
2028
H13
Piscataway Creek Hospital
B
Sat 5 February 2028
7 November 2027 to 5 May
2028
H14
Linthicum Women's Pavilion
A
Sat 6 March 2027
6 December 2026 to 4 June
2027
Change freeze
The freeze runs from 90 days before go-live to 90 days after. During the freeze a site may not add or
change order sets, nursing workflows, device integrations or flowsheets, and may not start a new
clinical program that needs any of these. The Steering Group has refused every exception request
so far.

--- page 2 of 2 ---
OneChart Program   OC-074 rev 5   Internal
Page 2
Data across go-live
1.   Readings and diagnoses charted in the old systems stay viewable but are not loaded as discrete
data. Treat go-live as a break in any time series built from charted data.
2.   OneChart prompts nurses for a repeat reading 15 minutes after any pressure of 140/90 or
higher. The old systems do not. Expect more readings per patient after go-live.
3.   The state HIE admission feed is not affected.
4.   Nightly lists from the old systems stop at go-live. New list requests are taken once the freeze at
the site has ended, with about two weeks to build.
Training
Super-users are released for 24 hours in the six weeks before go-live. Managers should not plan
other training for postpartum staff in that time. Questions on staffing go to site readiness leads.
Questions on reports go to Clinical Data Operations (Opal Guerrero).
Open items, not yet decided
Ambulatory clinics in Cecil County may go live four weeks after Elk Neck. Remote access tokens will
be replaced in summer 2027. The help desk number for Wave B is not assigned.
```

## PTMH-25-0138\_BridgeBP\_application\_Sept2025.docx

[Open the file](inputs/PTMH-25-0138_BridgeBP_application_Sept2025.docx) · Word document, 41 KB

#### BridgeBP: Remote Blood Pressure Follow-up After Hypertensive Pregnancy. A Stepped-Wedge Trial in 14 Maryland Hospitals

Submitted to the Thornbury Hale Foundation, Pragmatic Trials in Maternal Health, 10 September 2025. Requested: \$2,874,000 over 48 months.

##### Specific Aims

More than half of pregnancy-related deaths in the United States happen after delivery, and hypertensive disorders of pregnancy (HDP) are among the leading causes \[1,2\]. Blood pressure usually peaks three to six days after birth, when most patients are already home. The American College of Obstetricians and Gynecologists advises a blood pressure check within 72 hours for severe hypertension and within 7 to 10 days for all other HDP \[3,4\]. At Patapsco Union Health System (PUHS) fewer than half of patients with HDP have any reading in that window.

BridgeBP sends patients home with a Bluetooth cuff and a text-message program. Patients send two readings a day for 10 days. A nurse reviews every reading and acts on those that are high. We have run BridgeBP at two PUHS hospitals since January 2025. We now propose to test it across all 14 PUHS birth hospitals.

Aim 1. Determine whether BridgeBP reduces severe postpartum hypertension. In a stepped-wedge cluster randomized trial, 14 hospitals will cross over from usual care to BridgeBP in random order. The primary outcome is any blood pressure of 160/110 mmHg or higher recorded within 10 days after discharge. We hypothesize a one-third reduction.

Aim 2. Determine whether the effect of BridgeBP differs between Black patients and all other patients. We hypothesize that the reduction will be larger in Black patients, narrowing the present gap.

Aim 3. Develop and validate a machine-learning model that predicts severe postpartum hypertension at discharge. The model will use 140 variables from the electronic record and will be deployed prospectively in the last two periods of the trial to triage monitoring intensity.

BridgeBP addresses a lethal and preventable gap in care. A positive trial will give health systems a ready-made program and a tool to target it.

##### 1. Significance

HDP complicated about one in seven delivery hospitalizations in the United States by 2019, and the proportion has been rising \[1\]. Stroke, eclampsia, heart failure and renal injury cluster in the first days after birth. Most of these events are preceded by severe-range blood pressure, and most severe-range blood pressure can be treated with oral medication if someone sees it.

The usual answer is an office visit in the first 10 days. It fails for ordinary reasons. Patients have a newborn, no transport, no paid leave and no child care. In a randomized trial of 206 patients at one Philadelphia hospital, text-based monitoring raised the share with a blood pressure recorded in the first 10 days from 44% to 92% \[5\]. Observational programs have reported similar gains \[6\]. No trial has shown whether remote monitoring improves blood pressure or health across hospitals of different size and staffing.

Maryland is the right place to ask. PUHS delivers about 25,000 babies a year in 14 hospitals, from a level III center in Baltimore City to level I units on the Eastern Shore. Black patients make up 45% of births and carry a higher burden of HDP. They are also less likely to return for a postpartum visit.

##### 2. Preliminary work

BridgeBP went live at Patapsco Union Medical Center (H03) and Severn Bend Medical Center (H07) on 6 January 2025 and continues at both. We compared January to June 2025 with calendar year 2024. The denominator is patients with an HDP diagnosis at discharge.

| **Measure**                                  | **2024, before** | **Jan-Jun 2025, after** |
|----------------------------------------------|------------------|-------------------------|
| Patients with HDP diagnosis                  | 667              | 432                     |
| Any BP recorded within 10 days               | 45.9%            | 81.7%                   |
| BP 160/110 or higher recorded within 10 days | 6.1%             | 11.8%                   |
| ED or triage visit for hypertension, 42 days | 7.0%             | 7.2%                    |
| Readmission for hypertension, 42 days        | 2.7%             | 3.7%                    |
| Mean systolic BP at the 6-week visit         | 131.8 mmHg       | 125.5 mmHg              |

The program nearly doubled blood pressure ascertainment, and mean systolic pressure at the 6-week visit fell by 6.3 mmHg. These results demonstrate that BridgeBP lowers postpartum blood pressure. The higher rate of severe hypertension shows how much disease goes unseen in usual care and confirms the unmet need.

Staff acceptance has been excellent. Enrollment rose through the first quarter at both hospitals and then held above 80% of patients with an HDP diagnosis.

##### 3. Design and methods

###### 3.1 Design

We will use a cross-sectional stepped-wedge cluster randomized design \[7,8\]. All 14 hospitals start in usual care. Two hospitals cross over to BridgeBP at the start of each quarter, in an order set by a computer-generated random sequence, until all have crossed. The design has eight quarterly periods over 24 months. It was chosen because hospital leaders want every hospital to receive BridgeBP and because it lets each hospital act as its own control.

| **Sequence** | **Hospitals** | **Q1** | **Q2**   | **Q3**   | **Q4**   | **Q5**   | **Q6**   | **Q7**   | **Q8**   |
|--------------|---------------|--------|----------|----------|----------|----------|----------|----------|----------|
| 1            | 2             | Usual  | BridgeBP | BridgeBP | BridgeBP | BridgeBP | BridgeBP | BridgeBP | BridgeBP |
| 2            | 2             | Usual  | Usual    | BridgeBP | BridgeBP | BridgeBP | BridgeBP | BridgeBP | BridgeBP |
| 3            | 2             | Usual  | Usual    | Usual    | BridgeBP | BridgeBP | BridgeBP | BridgeBP | BridgeBP |
| 4            | 2             | Usual  | Usual    | Usual    | Usual    | BridgeBP | BridgeBP | BridgeBP | BridgeBP |
| 5            | 2             | Usual  | Usual    | Usual    | Usual    | Usual    | BridgeBP | BridgeBP | BridgeBP |
| 6            | 2             | Usual  | Usual    | Usual    | Usual    | Usual    | Usual    | BridgeBP | BridgeBP |
| 7            | 2             | Usual  | Usual    | Usual    | Usual    | Usual    | Usual    | Usual    | BridgeBP |

###### 3.2 Participants

Patients are eligible if they deliver at a PUHS hospital, have an HDP diagnosis (ICD-10-CM O11, O13, O14, O15 or O16) entered by the discharging clinician, are 18 or older, speak English, and own a smartphone that can pair with a Bluetooth cuff. Nurses will identify eligible patients at discharge. We estimate 2,600 eligible patients a year.

###### 3.3 Intervention and usual care

Before discharge the postpartum nurse adds the patient to the BridgeBP list, fits the cuff and watches the patient take and send one reading. The patient receives two text prompts a day for 10 days. Readings flow into the record. A BridgeBP nurse calls the patient the same day for any reading of 150/100 or higher and starts or adjusts medication under protocol. A reading of 160/110 or higher that persists after 15 minutes triggers same-day evaluation in the emergency department or OB triage, with admission for intravenous treatment when needed. The program includes an order set, discharge teaching for the whole postpartum team and weekly feedback to the unit.

Usual care is discharge teaching and an appointment for a blood pressure check within 10 days.

###### 3.4 Outcomes

The primary outcome is any systolic pressure of 160 mmHg or higher or diastolic pressure of 110 mmHg or higher recorded within 10 days after discharge. It will be taken from the electronic record, which includes device readings from the BridgeBP feed. Secondary outcomes are any blood pressure recorded within 10 days, ED visits and readmissions for hypertension within 42 days from the state health information exchange, severe maternal morbidity, and attendance and blood pressure at the 6-week visit.

###### 3.5 Statistical methods

The primary analysis is a generalized linear mixed model with a logit link, a fixed effect for each quarter, a fixed effect for BridgeBP, and a random intercept for hospital \[7\]. The effect of BridgeBP will be reported as an odds ratio with a 95% Wald confidence interval. Aim 2 adds an interaction between BridgeBP and race. Patients without a recorded blood pressure in the window will be counted as not having severe hypertension.

With 14 hospitals, 45 patients per hospital per quarter, an intracluster correlation coefficient of 0.01 and a usual-care rate of 15%, the trial has 91% power to detect a reduction to 10%. Because the Aim 2 analysis uses the same patients, it is also well powered.

###### 3.6 Aim 3: risk model

We will train gradient-boosted tree, random forest and penalized regression models on 48,000 PUHS deliveries from 2019 to 2026. The outcome is severe-range blood pressure recorded within 10 days. The best model by area under the curve will be built into the record and used to set monitoring intensity at hospitals that have crossed over by quarter 7. We will measure calibration and net benefit.

##### 4. Equity

Equity runs through this application. Aim 2 tests whether BridgeBP closes the gap in severe hypertension between Black patients and others. Our advisory board includes eight patients, five of whom are Black. Texts are written at a sixth-grade reading level. Translation into other languages will follow if the trial is successful.

##### 5. Human participants

The PUHS Institutional Review Board will oversee the trial. We will request a waiver of individual consent because the program is a low-risk extension of recommended care, randomization is by hospital and outcomes come from the record. A three-member safety monitoring board will meet twice a year.

##### 6. Timeline and setting

Months 1 to 6: set-up and baseline. Months 7 to 30: stepped-wedge rollout. Months 31 to 48: follow-up, Aim 3 validation, analysis and dissemination. All 14 hospitals are part of one system with common nursing policy. PUHS will complete its move to a single electronic record during the award period.

Dr. Nicole Marshall (Contact PI) is a maternal-fetal medicine specialist and led the pilot. Luz Harvey, RN, directs the BridgeBP nursing team. Dr. Deepa Estrada directs the Biostatistics Core, which will oversee randomization, data management and analysis.

##### 7. Dissemination

We will publish the trial under the stepped-wedge CONSORT extension \[9\], release the BridgeBP order set and training materials at no cost, and present to the Maryland perinatal community.

##### References

1\. Ford ND, et al. MMWR 2022;71:585-591.

2\. Petersen EE, et al. MMWR 2019;68:423-429.

3\. ACOG Committee Opinion 736. Obstet Gynecol 2018;131:e140-e150.

4\. ACOG Practice Bulletin 222. Obstet Gynecol 2020;135:e237-e260.

5\. Hirshberg A, et al. BMJ Qual Saf 2018;27:871-877.

6\. Hoppe KK, et al. Am J Obstet Gynecol 2020;223:585-588.

7\. Hussey MA, Hughes JP. Contemp Clin Trials 2007;28:182-191.

8\. Hemming K, et al. BMJ 2015;350:h391.

9\. Hemming K, et al. BMJ 2018;363:k1614.

## PTMH-25-0138\_Summary\_of\_Review.pdf

[Open the file](inputs/PTMH-25-0138_Summary_of_Review.pdf) · PDF, 106 KB

```
--- page 1 of 2 ---
PTMH-25-0138   Summary of Review   Confidential to applicants
Page 1
Summary of Review
Thornbury Hale Foundation, Pragmatic Trials in Maternal Health
Application PTMH-25-0138. BridgeBP: Remote Blood Pressure Follow-up After Hypertensive Pregnancy.
Contact PI: Nicole Marshall, MD, MPH, Patapsco Union Health System, Baltimore
Panel of 4 and 5 February 2026. Released 20 February 2026 by Jeanette Kaplan, Senior Program Officer
Criterion
Reviewer 1
Reviewer 2
Reviewer 3
Panel
Importance (1 best, 9 worst)
1
2
2
2
Rigor of design
4
7
6
6
Feasibility
3
5
5
5
Inequities
4
5
6
5
Team and partners
2
3
3
3
Decision: not funded. Resubmission invited.
Panel discussion
The panel agreed that the problem matters and that the team is able to deliver BridgeBP. A system with this
many birth hospitals under one roof is rare. Enthusiasm fell during discussion of the statistical approach and of
the pilot results, which several members found hard to square with the hypothesis. Members also thought the
application was trying to do too much. The panel would like to see this trial done and hopes the applicants will
return with a tighter application.
Principal Concerns
PC1. Statistical approach. The analysis assumes that BridgeBP has its full effect from the first day and that
any two patients in a hospital are equally alike however far apart in time they give birth. Neither is likely. The
intracluster correlation of 0.01 is given without a source. Fourteen hospitals is a small number and the
large-sample methods proposed are not reliable here. The resubmission should use inference that is valid with
few hospitals, and the panel prefers a randomization (permutation) test. It should also protect against chance
imbalance between hospitals. Pair-matching hospitals on volume and patient mix, as Reviewer 3 suggests,
would be a welcome way to do that.
PC2. The pilot. Severe hypertension and readmissions went up after BridgeBP started, while the applicants
conclude that the program works. The applicants must explain what the pilot shows.
PC3. Aim 3. The risk model is a separate project. It distracts from the trial, and changing monitoring intensity
in the last two periods would alter the intervention under test.
PC4. Inequities. Aim 2 is described as well powered with no calculation. Patients who do not speak English
or do not have a suitable smartphone are excluded, and these may be the patients with most to gain.
PC5. Feasibility. The timeline is one paragraph. The panel could not tell whether the BridgeBP nursing team
can start hospitals at the pace proposed, or how the move to a single electronic record fits with the trial.
Reviewer 1
Maternal-fetal medicine. This is the most important question in postpartum care and I want to see it answered.
I have seen two patients die of stroke in the second week after birth.

--- page 2 of 2 ---
PTMH-25-0138   Summary of Review   Confidential to applicants
Page 2
1. I worry about the pilot. Readmissions went from 2.7% to 3.7% and severe hypertension almost doubled.
Could the program be making patients anxious and driving up pressure, or drawing people into hospital who
do not need to be there? This needs a serious answer.
2. The primary outcome should be readmission for hypertension within 42 days. It is hard, objective, matters
to patients and payers, and the state exchange captures it at every hospital. A trial that lowers readmissions will
change practice overnight.
3. BridgeBP lasts 10 days. Please say something about blood pressure after that. These patients have a lifetime
risk of cardiovascular disease.
4. Usual care is improving everywhere in the state. I would not assume that the comparison group will stand
still.
Reviewer 2
Biostatistics. I have few concerns about the clinical case. The statistical section reads as though it was lifted
from a textbook of 2007.
1. The model has one random intercept and one treatment effect. Recent work shows that when the effect of an
intervention grows with time since it started, this model can give the wrong answer in a stepped-wedge trial
and can even reverse its sign. The applicants describe enrollment rising through the first quarter in the pilot, so
this is not hypothetical. If they keep a stepped wedge they should estimate effects by time since crossover and
show power under that model. If they move to another design I would be open to it.
2. Correlation should be allowed to decay between periods. Show power across a plausible range for the
intracluster correlation, not one value.
3. Wald intervals from a logistic mixed model with 14 clusters are too narrow. Use a small-sample correction
or, better, a permutation test.
4. The usual-care rate of severe hypertension is taken as 15%. In the pilot it was 6%.
5. Patients with no reading are counted as not having severe hypertension. I do not see how this can be right,
but I expect it makes little difference once coverage is high.
Reviewer 3
Health services research. A strong system and a practical program. I have several suggestions.
1. Why randomize hospitals at all? Telephone-based programs have been tested by randomizing patients.
About 400 patients at two or three hospitals would answer the question at a fraction of the cost.
2. If hospitals must be randomized, match them in pairs on birth volume and on the share of patients who are
Black, and randomize within pairs. With so few hospitals a bad draw could sink the trial.
3. Aim 2 should be powered or removed. An underpowered comparison by race does more harm than good.
4. The equity section is thin. Who will not be reached by this program? The applicants have the data to say.
5. I did not find the machine-learning aim convincing. The area under the curve is not a health outcome.
Next steps
Resubmissions follow the 2026 guidelines (PTMH-26-R), which differ from the 2025 guidelines in several
places. Please submit through the portal by 5:00 pm Eastern on 9 June 2026. Program staff cannot comment on
drafts.
```

## PTMH-26-R\_Application\_Guidelines.pdf

[Open the file](inputs/PTMH-26-R_Application_Guidelines.pdf) · PDF, 86 KB

```
--- page 1 of 3 ---
Thornbury Hale Foundation   PTMH-26-R   v1.2
Page 1
Pragmatic Trials in Maternal Health
Application Guidelines, 2026 cycle, including resubmissions (PTMH-26-R)
Thornbury Hale Foundation. Issued 12 January 2026. Version 1.2, 2 March 2026.
1. Purpose
The Foundation funds randomized trials that tell health systems whether a way of caring for patients during
pregnancy or after birth improves their health. We fund trials run in ordinary practice, at a size and for a length
of time that settle the question. We expect to make four awards in this cycle, of which no more than two will
be resubmissions.
2. Award terms
Term
Rule
Ceiling
$2,900,000 total for the whole award, including indirect costs. Indirect is 12% of all direct costs.
No exceptions.
Length
Up to 48 months.
Start
1 January 2027. All applications are written to this date.
Extensions
None, with or without cost. The final report is due on the last day of the award, with the primary
result.
Payment
Annual, against recruitment and data milestones set at award.
3. Dates
Step
Date
Resubmission portal opens
4 May 2026
Resubmissions due
9 June 2026, 5:00 pm Eastern
Panel meets
17 and 18 September 2026
Decisions
30 October 2026
4. What an application must do
4.1 Design. The trial must be randomized. Individual and cluster designs are both welcome. The application
must say why the unit of randomization is right for the intervention and must show that every unit counted can
be randomized.
4.2 Primary outcome. Name one. It must be a health outcome: a clinical event, a clinical measurement taken
from the patient, or an outcome the patient reports. Measures of whether care was delivered can be secondary
outcomes only.
4.3 Power. The application must show at least 80% power for the primary outcome at a two-sided 5% level,
under the analysis proposed and with the number of units that will be randomized. It must say why the
difference it is powered for is the right one, and what happens to power if the planning assumptions are off.
4.4 Inequities. Every application must include one aim on inequities in maternal outcomes. The aim must state
a question that the trial can answer and say how precisely it will be answered.
4.5 Exclusions. Any exclusion based on language, technology, insurance or place of residence must be
justified. Convenience and cost are not enough on their own.

--- page 2 of 3 ---
Thornbury Hale Foundation   PTMH-26-R   v1.2
Page 2
4.6 Access after the trial. Every participating hospital must be offered the intervention by the end of the
award, unless the safety board advises against it.
4.7 Preliminary work. Give the source, dates and denominator of every figure. The panel reads preliminary
data closely and expects applicants to say what it cannot show.
4.8 Human participants. Describe consent or the case for a waiver, risks, safety monitoring and what staff
will do if the trial itself uncovers a dangerous finding.
5. What we do not fund
Laboratory studies. Trials whose only outcomes are measures of care delivered. Building or renovation. Costs
that a hospital would meet anyway after the trial has ended.
6. Parts of the narrative and page limits
Part
Limit
Contents
A. Response to Review
(resubmissions only)
1 page
Answer each Principal Concern by number. Where you decline advice
from the panel or a reviewer, say so and say why. Describe any other
important change.
B. Specific Aims
1 page
The problem, the aims, and what will be known at the end.
C. Research Plan
10 pages
Significance. Preliminary work. Design and methods, including
outcomes and statistical approach. Inequities. Human participants.
Timeline and feasibility, with a schedule by quarter or half-year.
Dissemination.
D. References
No limit
Any standard style.
Tables and figures count toward the limits. Budget forms, biosketches and letters are uploaded separately and
are not part of the narrative. Appendices are not accepted.
7. Format
US Letter, 1-inch margins on all sides, single spaced, 11-point Arial or a similar sans serif font. Text inside
tables and figures may be 9 point. One Word document with each part starting on a new page. No web links
except in the references.
8. How applications are scored
Criterion
Weight
The panel asks
Importance
20%
If the trial succeeds, will care change?
Rigor of design
35%
Will the answer be right? Could a difference, or the lack of one, come from
something other than the intervention?
Feasibility
20%
Can these hospitals do this, in this time, for this money?
Inequities
15%
Will we learn something true and useful about who benefits?
Team and partners
10%
Are the right people involved, patients included?
Resubmissions go back to the same panel where possible. Panel members see the first application, the review
and the resubmission together. Each section is also read by at least one member who is not a statistician and
one who is not a clinician.

--- page 3 of 3 ---
Thornbury Hale Foundation   PTMH-26-R   v1.2
Page 3
9. Returned without review
Applications are returned without review if any part is over its page limit, if the format rules in section 7 are
not met, if the total is above the ceiling, or if a resubmission leaves a Principal Concern unanswered. One
resubmission is allowed. A second is treated as a new application.
```

## PUHS\_birth\_hospital\_roster\_May2026.xlsx

[Open the file](inputs/PUHS_birth_hospital_roster_May2026.xlsx) · Excel workbook, 8 KB

**Sheet: Birth hospitals**

| PUHS birth hospitals: volumes and postpartum blood pressure follow-up |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Women's Service Line Analytics. Run 4 May 2026. HDP = hypertensive disorder of pregnancy. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hospital ID | Hospital | County / city | Births CY2025 | BP-qualified CY2025 (n) | HDP diagnosis at discharge CY2025 (n) | Black, % of births | Interpreter needed, % of births | No smartphone or data plan, % of births | BP recorded within 10 days, % of HDP, CY2024 | BP recorded within 10 days, % of HDP, CY2025 | Attended routine 6-week visit, % of HDP, CY2025 | Mean SBP at routine 6-week visit CY2024 | Mean SBP at routine 6-week visit CY2025 | Notes |
| H01 | Canton Basin Hospital | Baltimore City | 2640 | 425 | 343 | 58 | 17 | 14 | 37 | 49 | 56 | 132 | 130.4 | Level III. OB emergency dept on site. |
| H02 | Loch Haven Medical Center | Baltimore City | 2310 | 365 | 298 | 64 | 9 | 15 | 35 | 47 | 54 | 132.4 | 130.9 | Level III. |
| H03 | Patapsco Union Medical Center | Baltimore City | 3077 | see pilot file | see pilot file | 55 | 14 | 13 | see pilot file | see pilot file | see pilot file | see pilot file | see pilot file | BridgeBP live since Jan 2025. See pilot workbook. |
| H04 | Carroll Manor Hospital | Carroll | 1180 | 179 | 149 | 9 | 4 | 7 | 44 | 55 | 70 | 130.1 | 128.6 | Level II. |
| H05 | Middle Branch Community Hospital | Baltimore City | 870 | 143 | 111 | 71 | 11 | 18 | 33 | 43 | 49 | 132.9 | 131.2 | Level I. No OB overnight cover on site since 2024. |
| H06 | Gwynn Oak Hospital | Baltimore County | 1940 | 310 | 254 | 67 | 8 | 13 | 38 | 50 | 57 | 131.9 | 130.2 | Level II. |
| H07 | Severn Bend Medical Center | Anne Arundel | 2238 | see pilot file | see pilot file | 31 | 12 | 8 | see pilot file | see pilot file | see pilot file | see pilot file | see pilot file | BridgeBP live since Jan 2025. See pilot workbook. |
| H08 | Elk Neck Regional Hospital | Cecil | 1070 | 163 | 131 | 12 | 4 | 11 | 40 | 53 | 63 | 130.6 | 129 | Level I. Nearest other L&amp;D 31 miles. |
| H09 | Choptank Shore Hospital | Talbot | 690 | 106 | 85 | 24 | 13 | 12 | 41 | 52 | 61 | 130.9 | 129.3 | Level I. Postpartum and discharge teaching staffed as one unit with H10 since Jan 2025: one nurse manager, one schedule, nurses work both sites in the same week. |
| H10 | Tred Avon Memorial Hospital | Dorchester | 610 | 96 | 76 | 33 | 9 | 16 | 39 | 50 | 58 | 131.2 | 129.7 | Level I. See H09. |
| H11 | Frederick Road Medical Center | Howard | 2050 | 308 | 258 | 28 | 15 | 6 | 46 | 58 | 71 | 129.8 | 128.4 | Level III. |
| H12 | South Mountain Hospital | Washington | 1260 | 197 | 156 | 11 | 5 | 10 | 42 | 54 | 66 | 130.4 | 128.8 | Level II. |
| H13 | Piscataway Creek Hospital | Prince George's | 2480 | 402 | 327 | 69 | 24 | 12 | 36 | 48 | 55 | 132.1 | 130.5 | Level III. Highest interpreter use in the system. |
| H14 | Linthicum Women's Pavilion | Anne Arundel | 2720 | 416 | 345 | 35 | 13 | 8 | 43 | 56 | 67 | 130.7 | 129.2 | Level III. Free-standing women's hospital. |

**Sheet: Definitions**

- Definitions
- BP-qualified: two or more charted readings of 140 systolic or 90 diastolic or higher, at least 4 hours apart, between 20 weeks and discharge from the birth admission. Counted by query from vital signs. Routine vital signs schedules on L&amp;D and postpartum are the same at all hospitals.
- HDP diagnosis at discharge: any of ICD-10-CM O11, O13, O14, O15 or O16 on the birth admission, entered by the discharging clinician.
- BP recorded within 10 days: any blood pressure in the record within 10 days after discharge, from any source. Denominator is HDP diagnosis at discharge.
- Routine 6-week visit: clinic visit between 28 and 60 days after birth. SBP is the first reading at that visit. Patients who do not attend have no value.
- Attendance by race, 12 hospitals without BridgeBP, CY2025: Black patients 52%, all others 69%.
- Interpreter needed and no smartphone overlap for about 2% of births system-wide.
- Births at H09 and H10 are reported separately for licensing.

## RE\_BridgeBP\_hospitals\_and\_presidents\_12May.eml

[Open the file](inputs/RE_BridgeBP_hospitals_and_presidents_12May.eml) · email, 2 KB

```
From: Gary Fontenot <gfontenot@patapscounionhealth.org>
To: Nicole Marshall <nmarshall@patapscounionhealth.org>
Cc: Frank Johnston <fjohnston@patapscounionhealth.org>, Luz Harvey <lharvey@patapscounionhealth.org>
Date: Tue, 12 May 2026 18:42:10 -0400
Subject: RE: BridgeBP - where the hospitals stand

Nicole,

Went round the presidents at Monday's operating meeting. Short version: everybody is still in.

- All of them will sign a letter that says they accept whatever the randomization gives them and whenever it says they start. Their one condition is the same as last year. Nobody wants to be told at the end that they don't get it. Every hospital gets BridgeBP before the grant closes or they don't sign. The ones that wait pay for their own once their part of the study is done, Frank has that.

- Middle Branch. You'll see this in the paper on Thursday so I can tell you now. The board voted on 28 April to close labor and delivery there. Last births 30 June 2027. Most of the families will go to Canton Basin, some will go to Loch Haven. The rest of Middle Branch stays open. Their president says they'd still love to be part of the study if there's a way, but there won't be any births.

- Patapsco Union and Severn Bend keep BridgeBP running. I was asked whether the study would need them to switch it off for a while. I said no. It's standard there now and the nurses would have my head.

- Someone asked about adding the two hospitals we are in talks with in Delaware. Don't write that down anywhere. Nothing is signed.

I can have the letters back by 2 June if I get the final wording by the 27th.

Gary

Gary Fontenot
VP Operations, Women's Service Line
Patapsco Union Health System

> On Fri, 8 May 2026 at 07:55, Nicole Marshall wrote:
>
> Gary, for the resubmission I need to know the hospitals are still with us and
> whether anything has changed since September. Can you ask at Monday's meeting?
> Also confirm what they will pay for after the trial.
>
> Thanks, N
```
