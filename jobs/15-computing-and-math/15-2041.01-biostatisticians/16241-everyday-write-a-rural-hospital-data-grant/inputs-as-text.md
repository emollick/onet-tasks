# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HFR\_feasibility\_tables\_2019-2025.xlsx

[Open the file](inputs/HFR_feasibility_tables_2019-2025.xlsx) · Excel workbook, 35 KB

**Sheet: Notes**

- Hip Fracture Registry (HFR) - feasibility tables, discharges 2019-2025
- Prepared by J. Flores, Registry Data Management. Extract locked 31 Aug 2026. For Biostatistics (M. Morales).
- INTERNAL. Site codes and any result for a single hospital, coded or not, stay inside NCRN under the Participant Agreement. Anything that goes outside is by hospital type or network-wide.
- Cases: patients 50 and over, first operative repair of a low-energy hip fracture, counted at the hospital that did the operation.
- Patients transferred out before surgery are counted at the receiving hospital. Pre-transfer hospital is recorded (xfer\_from), 2019 onward.
- Type: CAH = critical access hospital; Community = other general hospital; Referral = regional referral / teaching.
- Died 30d: death from any cause within 30 days of surgery. Linked to state death records, then chart and phone follow-up. Denominator is cases with vital status known.
- Surgery &lt;=48h: from first ED arrival (at either hospital if transferred) to incision. Denominator is cases with both times recorded.
- Readmit 30d: unplanned readmission to any hospital within 30 days of discharge. Denominator is patients discharged alive with follow-up complete.
- Expected deaths: from the current network risk model (age, sex, ASA class, fracture type, residence before fracture, dementia, 6 comorbidities), no hospital term.
- Annual report rule now in force: hospital-years with fewer than 30 cases are not reported (NR). Otherwise High / Low if the exact Poisson 95% interval for O/E lies wholly above / below 1.00, else As expected.
- No hospital saw a 2025 site-level mortality result if its 2025 status is NR; it got the network summary only.

**Sheet: Sites and volume**

| Site | Type | State | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | All years | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S102 | Referral | NH | 179 | 172 | 176 | 171 | 193 | 197 | 189 | 1277 |   |
| S105 | Community | NH | 123 | 107 | 114 | 135 | 106 | 119 | 127 | 831 |   |
| S108 | CAH | ME | 24 | 18 | 22 | 19 | 11 | 26 | 20 | 140 |   |
| S111 | CAH | VT | 41 | 44 | 26 | 33 | 42 | 29 | 33 | 248 |   |
| S113 | Community | VT | 69 | 63 | 70 | 61 | 60 | 68 | 58 | 449 |   |
| S117 | Community | ME | 106 | 110 | 92 | 114 | 99 | 121 | 112 | 754 |   |
| S118 | Community | VT | 53 | 38 | 44 | 43 | 53 | 51 | 43 | 325 |   |
| S122 | Referral | NY | 250 | 243 | 232 | 264 | 229 | 283 | 300 | 1801 |   |
| S124 | Community | NY | 59 | 58 | 53 | 56 | 57 | 70 | 68 | 421 |   |
| S128 | Referral | NH | 321 | 306 | 301 | 342 | 335 | 333 | 356 | 2294 |   |
| S131 | CAH | NH | 28 | 24 | 30 | 39 | 33 | 20 | 36 | 210 |   |
| S134 | Community | ME | 55 | 51 | 51 | 63 | 51 | 51 | 63 | 385 |   |
| S138 | CAH | ME | 13 | 17 | 18 | 24 | 20 | 21 | 18 | 131 |   |
| S140 | CAH | NH | 15 | 25 | 9 | 7 | 18 | 15 | 5 | 94 |   |
| S144 | CAH | NY | 25 | 22 | 31 | 29 | 31 | 19 | 34 | 191 |   |
| S145 | Community | NH | 92 | 82 | 82 | 104 | 110 | 114 | 109 | 693 |   |
| S150 | Community | NY | 80 | 62 | 79 | 85 | 70 | 68 | 85 | 529 |   |
| S152 | CAH | ME | 30 | 28 | 40 | 42 | 24 | 39 | 47 | 250 |   |
| S156 | CAH | ME | 13 | 16 | 16 | 18 | 5 |   |   | 68 | Inpatient surgery closed June 2023; no cases after. Keep in pooled file. |
| S158 | Community | ME | 111 | 82 | 88 | 98 | 92 | 104 | 85 | 660 |   |
| S160 | CAH | VT | 9 | 13 | 11 | 16 | 15 | 21 | 19 | 104 |   |
| S165 | CAH | VT | 10 | 13 | 8 | 12 | 12 | 10 | 12 | 77 |   |
| S168 | Referral | VT | 150 | 139 | 155 | 140 | 146 | 171 | 197 | 1098 |   |
| S170 | Community | VT | 91 | 95 | 88 | 89 | 95 | 108 | 110 | 676 | Merged system Oct 2022; old site code S9xx retired, all years re-coded to this one. |
| S174 | Community | NH | 66 | 61 | 52 | 58 | 62 | 49 | 56 | 404 |   |
| S175 | CAH | NY | 21 | 19 | 19 | 9 | 17 | 17 | 19 | 121 |   |
| S179 | Referral | ME | 206 | 187 | 175 | 204 | 191 | 204 | 197 | 1364 |   |
| S183 | Community | ME |   |   | 79 | 86 | 75 | 68 | 80 | 388 | Joined Jan 2021. |
| S184 | CAH | VT | 24 | 19 | 31 | 22 | 20 | 19 | 18 | 153 |   |
| S189 | CAH | VT | 14 | 14 | 17 | 18 | 23 | 17 | 17 | 120 |   |
| S190 | CAH | VT | 21 | 30 | 30 | 25 | 28 | 30 | 32 | 196 |   |
| S194 | Referral | ME | 236 | 203 | 219 | 225 | 204 | 254 | 261 | 1602 |   |
| S198 | Community | NH | 67 | 68 | 63 | 81 | 62 | 72 | 84 | 497 |   |
| S200 | Community | NH | 54 | 57 | 57 | 61 | 58 | 75 | 78 | 440 |   |
| S203 | CAH | NH |   | 18 | 14 | 23 | 16 | 24 | 20 | 115 | Joined Jan 2020. |
| S207 | CAH | ME | 11 | 10 | 15 | 19 | 18 | 11 | 21 | 105 |   |
| S208 | CAH | NH | 22 | 21 | 24 | 30 | 28 | 21 | 25 | 171 |   |
| S212 | CAH | ME | 17 | 24 | 17 | 27 | 18 | 22 | 28 | 153 |   |
| Network |   |   | 2706 | 2559 | 2648 | 2892 | 2727 | 2941 | 3062 | 19535 |   |

**Sheet: Outcomes by site-year**

| Site | Type | Year | Cases | Vital status known | Died 30d | Expected deaths | O/E | O/E 95% low | O/E 95% high | Annual report status | 48h: times recorded | 48h: met | Readmit: denominator | Readmit: n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S102 | Referral | 2019 | 179 | 178 | 8 | 12.21 | 0.66 | 0.28 | 1.29 | As expected | 176 | 114 | 175 | 25 |
| S102 | Referral | 2020 | 172 | 169 | 3 | 10.21 | 0.29 | 0.06 | 0.86 | Low | 169 | 111 | 172 | 22 |
| S102 | Referral | 2021 | 176 | 175 | 4 | 10.36 | 0.39 | 0.11 | 0.99 | Low | 176 | 127 | 174 | 25 |
| S102 | Referral | 2022 | 171 | 169 | 9 | 10.51 | 0.86 | 0.39 | 1.63 | As expected | 164 | 116 | 167 | 28 |
| S102 | Referral | 2023 | 193 | 192 | 10 | 12.53 | 0.8 | 0.38 | 1.47 | As expected | 192 | 125 | 189 | 20 |
| S102 | Referral | 2024 | 197 | 195 | 11 | 11.9 | 0.92 | 0.46 | 1.65 | As expected | 194 | 139 | 192 | 30 |
| S102 | Referral | 2025 | 189 | 189 | 10 | 12.38 | 0.81 | 0.39 | 1.49 | As expected | 187 | 130 | 183 | 32 |
| S105 | Community | 2019 | 123 | 119 | 6 | 7.3 | 0.82 | 0.3 | 1.79 | As expected | 119 | 89 | 120 | 9 |
| S105 | Community | 2020 | 107 | 105 | 7 | 5.92 | 1.18 | 0.48 | 2.44 | As expected | 106 | 87 | 104 | 14 |
| S105 | Community | 2021 | 114 | 112 | 4 | 7.58 | 0.53 | 0.14 | 1.35 | As expected | 114 | 91 | 112 | 9 |
| S105 | Community | 2022 | 135 | 134 | 7 | 8.55 | 0.82 | 0.33 | 1.69 | As expected | 131 | 104 | 133 | 10 |
| S105 | Community | 2023 | 106 | 105 | 7 | 7.39 | 0.95 | 0.38 | 1.95 | As expected | 103 | 79 | 103 | 11 |
| S105 | Community | 2024 | 119 | 117 | 3 | 8.34 | 0.36 | 0.07 | 1.05 | As expected | 117 | 89 | 118 | 18 |
| S105 | Community | 2025 | 127 | 125 | 7 | 8.55 | 0.82 | 0.33 | 1.69 | As expected | 125 | 103 | 124 | 14 |
| S108 | CAH | 2019 | 24 | 24 | 3 | 1.06 | 2.83 | 0.58 | 8.27 | NR | 23 | 18 | 23 | 4 |
| S108 | CAH | 2020 | 18 | 18 | 1 | 1.23 | 0.81 | 0.02 | 4.53 | NR | 17 | 8 | 18 | 2 |
| S108 | CAH | 2021 | 22 | 22 | 1 | 1.08 | 0.93 | 0.02 | 5.16 | NR | 22 | 18 | 21 | 1 |
| S108 | CAH | 2022 | 19 | 19 | 0 | 1.39 | 0 | 0 | 2.65 | NR | 18 | 11 | 19 | 2 |
| S108 | CAH | 2023 | 11 | 11 | 2 | 0.62 | 3.23 | 0.39 | 11.65 | NR | 11 | 9 | 11 | 0 |
| S108 | CAH | 2024 | 26 | 25 | 2 | 1.95 | 1.03 | 0.12 | 3.7 | NR | 25 | 14 | 25 | 2 |
| S108 | CAH | 2025 | 20 | 20 | 2 | 0.7 | 2.86 | 0.35 | 10.32 | NR | 18 | 13 | 19 | 3 |
| S111 | CAH | 2019 | 41 | 39 | 2 | 1.77 | 1.13 | 0.14 | 4.08 | As expected | 38 | 17 | 40 | 6 |
| S111 | CAH | 2020 | 44 | 44 | 5 | 2.93 | 1.71 | 0.55 | 3.98 | As expected | 43 | 18 | 41 | 3 |
| S111 | CAH | 2021 | 26 | 26 | 3 | 1.85 | 1.62 | 0.33 | 4.74 | NR | 26 | 11 | 26 | 3 |
| S111 | CAH | 2022 | 33 | 32 | 3 | 1.99 | 1.51 | 0.31 | 4.41 | As expected | 30 | 18 | 31 | 4 |
| S111 | CAH | 2023 | 42 | 42 | 2 | 2.7 | 0.74 | 0.09 | 2.68 | As expected | 39 | 22 | 41 | 6 |
| S111 | CAH | 2024 | 29 | 29 | 4 | 1.68 | 2.38 | 0.65 | 6.1 | NR | 27 | 19 | 26 | 2 |
| S111 | CAH | 2025 | 33 | 32 | 7 | 2.68 | 2.61 | 1.05 | 5.38 | High | 31 | 16 | 31 | 3 |
| S113 | Community | 2019 | 69 | 69 | 10 | 3.71 | 2.7 | 1.29 | 4.96 | High | 66 | 33 | 64 | 13 |
| S113 | Community | 2020 | 63 | 62 | 5 | 3.82 | 1.31 | 0.42 | 3.05 | As expected | 63 | 36 | 62 | 9 |
| S113 | Community | 2021 | 70 | 70 | 12 | 4.71 | 2.55 | 1.32 | 4.45 | High | 69 | 38 | 65 | 9 |
| S113 | Community | 2022 | 61 | 59 | 5 | 3.69 | 1.36 | 0.44 | 3.16 | As expected | 61 | 35 | 58 | 12 |
| S113 | Community | 2023 | 60 | 60 | 8 | 3.46 | 2.31 | 1 | 4.56 | As expected | 60 | 38 | 58 | 12 |
| S113 | Community | 2024 | 68 | 68 | 12 | 3.94 | 3.05 | 1.57 | 5.32 | High | 66 | 33 | 63 | 10 |
| S113 | Community | 2025 | 58 | 56 | 5 | 3.64 | 1.37 | 0.45 | 3.21 | As expected | 57 | 31 | 55 | 8 |
| S117 | Community | 2019 | 106 | 103 | 6 | 6.62 | 0.91 | 0.33 | 1.97 | As expected | 100 | 55 | 102 | 7 |
| S117 | Community | 2020 | 110 | 107 | 5 | 5.67 | 0.88 | 0.29 | 2.06 | As expected | 107 | 66 | 109 | 12 |
| S117 | Community | 2021 | 92 | 92 | 4 | 5.43 | 0.74 | 0.2 | 1.89 | As expected | 92 | 60 | 88 | 6 |
| S117 | Community | 2022 | 114 | 114 | 7 | 6.71 | 1.04 | 0.42 | 2.15 | As expected | 112 | 81 | 110 | 10 |
| S117 | Community | 2023 | 99 | 99 | 3 | 5.8 | 0.52 | 0.11 | 1.51 | As expected | 99 | 69 | 97 | 8 |
| S117 | Community | 2024 | 121 | 120 | 8 | 8.07 | 0.99 | 0.43 | 1.95 | As expected | 116 | 73 | 118 | 9 |
| S117 | Community | 2025 | 112 | 112 | 4 | 6.9 | 0.58 | 0.16 | 1.48 | As expected | 110 | 70 | 111 | 10 |
| S118 | Community | 2019 | 53 | 53 | 0 | 3.56 | 0 | 0 | 1.04 | As expected | 53 | 45 | 53 | 5 |
| S118 | Community | 2020 | 38 | 38 | 1 | 2.31 | 0.43 | 0.01 | 2.41 | As expected | 37 | 34 | 38 | 6 |
| S118 | Community | 2021 | 44 | 44 | 2 | 2.65 | 0.75 | 0.09 | 2.73 | As expected | 41 | 34 | 43 | 7 |
| S118 | Community | 2022 | 43 | 43 | 3 | 2.83 | 1.06 | 0.22 | 3.1 | As expected | 39 | 33 | 41 | 3 |
| S118 | Community | 2023 | 53 | 53 | 4 | 3.62 | 1.1 | 0.3 | 2.83 | As expected | 51 | 43 | 50 | 6 |
| S118 | Community | 2024 | 51 | 50 | 3 | 2.92 | 1.03 | 0.21 | 3 | As expected | 51 | 49 | 48 | 1 |
| S118 | Community | 2025 | 43 | 42 | 3 | 2.98 | 1.01 | 0.21 | 2.94 | As expected | 43 | 37 | 42 | 8 |
| S122 | Referral | 2019 | 250 | 249 | 10 | 14.18 | 0.71 | 0.34 | 1.3 | As expected | 245 | 188 | 244 | 23 |
| S122 | Referral | 2020 | 243 | 240 | 8 | 15.01 | 0.53 | 0.23 | 1.05 | As expected | 241 | 179 | 237 | 37 |
| S122 | Referral | 2021 | 232 | 231 | 12 | 12.84 | 0.93 | 0.48 | 1.63 | As expected | 227 | 158 | 224 | 26 |
| S122 | Referral | 2022 | 264 | 262 | 12 | 16.23 | 0.74 | 0.38 | 1.29 | As expected | 258 | 198 | 258 | 31 |
| S122 | Referral | 2023 | 229 | 229 | 10 | 14.65 | 0.68 | 0.33 | 1.26 | As expected | 225 | 174 | 225 | 22 |
| S122 | Referral | 2024 | 283 | 279 | 15 | 17.79 | 0.84 | 0.47 | 1.39 | As expected | 277 | 206 | 278 | 39 |
| S122 | Referral | 2025 | 300 | 297 | 10 | 19.29 | 0.52 | 0.25 | 0.95 | Low | 296 | 240 | 297 | 36 |
| S124 | Community | 2019 | 59 | 58 | 4 | 3.72 | 1.08 | 0.29 | 2.75 | As expected | 58 | 40 | 57 | 8 |
| S124 | Community | 2020 | 58 | 58 | 3 | 3.34 | 0.9 | 0.19 | 2.62 | As expected | 58 | 31 | 56 | 7 |
| S124 | Community | 2021 | 53 | 53 | 3 | 3.28 | 0.91 | 0.19 | 2.67 | As expected | 51 | 29 | 51 | 2 |

… (202 more rows in the original file)

**Sheet: Missing data**

| Percent of cases with the field missing, 2019-2025 pooled |   |   |   |   |
|---|---|---|---|---|
| Field | CAH | Community | Referral | All |
| Age | 0 | 0 | 0 | 0 |
| Sex | 0 | 0 | 0 | 0 |
| ASA class | 0.0178 | 0.0113 | 0.007 | 0.0101 |
| Fracture type | 0.0113 | 0.0103 | 0.0077 | 0.0092 |
| Residence before fracture | 0.04 | 0.0314 | 0.02 | 0.0271 |
| Walking ability before fracture | 0.1919 | 0.115 | 0.0674 | 0.1024 |
| Dementia / cognitive impairment | 0.0858 | 0.0684 | 0.0377 | 0.056 |
| Serum albumin on admission | 0.4167 | 0.2964 | 0.1702 | 0.2518 |
| Comorbidity list (any item) | 0.0155 | 0.013 | 0.0102 | 0.012 |
| Time to surgery (either time) | 0.037 | 0.0199 | 0.0194 | 0.022 |
| 30-day vital status | 0.0117 | 0.0091 | 0.0106 | 0.0102 |
| Walking ability and albumin are collected but are not in the current risk model because of the gaps. |   |   |   |   |

**Sheet: Pilot models**

| Pilot fits, A. Hernandez, 22 Sept 2026. One model per outcome, all years pooled. |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Logistic regression with a normal random intercept for hospital; fixed effect is the current network risk score (standardised). Maximum likelihood, 15-point adaptive quadrature; intervals by profile likelihood. |   |   |   |   |   |   |   |   |   |   |
| Outcome | Hospitals | Patients | Events | Observed rate | Intercept | Risk score log-odds (per SD) | Between-hospital SD, tau (log-odds) | tau 95% low | tau 95% high | C-statistic, risk score alone |
| Died within 30 days | 38 | 19336 | 1223 | 0.0632 | -2.993 | 0.908 | 0.292 | 0.206 | 0.41 | 0.732 |
| Surgery within 48 h | 38 | 19106 | 14194 | 0.7429 | 1.045 | -0.162 | 0.582 | 0.461 | 0.754 | 0.543 |
| Unplanned readmission within 30 days | 38 | 18960 | 2254 | 0.1189 | -2.093 | 0.325 | 0.192 | 0.126 | 0.282 | 0.587 |
| Surgery within 48 h is a process measure; the risk score is kept in only so the three fits match. |   |   |   |   |   |   |   |   |   |   |
| No year term and no hospital-type term in any of these. Outcomes fitted separately, so no correlation between them is estimated. |   |   |   |   |   |   |   |   |   |   |
| Convergence clean for all three. |   |   |   |   |   |   |   |   |   |   |

## LOI\_invitation\_2026-10-05.eml

[Open the file](inputs/LOI_invitation_2026-10-05.eml) · email, 2 KB

```
From: Amber Gutierrez <agutierrez@merrowtilden.org>
To: Malia Morales <mmorales@northlakeregistry.org>
Cc: Duane Marshall <dmarshall@northlakeregistry.org>
Date: Mon, 05 Oct 2026 10:42:17 -0400
Subject: LOI 27-R-041: invitation to submit a full application

Dear Dr. Morales,

Thank you for your letter of inquiry, "Fair Measures for Small Hospitals"
(LOI 27-R-041). The review panel invites Northlake Clinical Registry Network
to submit a full application under program MTF-27-R. Eleven of 46 letters
were invited. We expect to make four or five awards.

The panel liked the problem and the access to data. Members asked that the
full application deal with these points:

1. If estimates for small hospitals are pulled toward the average, could a
   small hospital with a real problem be hidden? Please answer this directly.
   Two of our panel members run small hospitals.

2. The letter says information on some patient risk factors is incomplete,
   more so at the smallest hospitals. How will you keep that from biasing
   the results against them, or in their favor?

3. What will a hospital do differently once it has the new report?

4. Members already pay dues for an annual report. What would the grant pay
   for that dues do not?

You need not label your answers, but the reviewers will look for them.

The Guidelines and Form B are on the program page. The deadline is Friday,
November 6, 2026, at 5:00 p.m. Eastern. Your program reference for the full
application is the LOI number above.

Sincerely,

Amber Gutierrez
Senior Program Officer
Merrow-Tilden Fund for Rural Health
18 Depot Street, Concord, NH 03301
```

## MTF-27-R\_Guidelines.pdf

[Open the file](inputs/MTF-27-R_Guidelines.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Merrow-Tilden Fund for Rural Health   MTF-27-R Guidelines
Page 1
Merrow-Tilden Fund for Rural Health
Registry and Secondary Data Grants
Guidelines for full applications, program MTF-27-R
By invitation, following a letter of inquiry. Issued July 2026.
1. What we fund
The Fund supports projects that use health data already collected to improve care in the rural communities of
Vermont, New Hampshire, Maine and northern New York. We look for work that a rural hospital, clinic or
agency will use within a year of the grant ending. Better methods are welcome when they serve that end. We
do not fund new data collection from patients.
2. Award terms
Term
Detail
Amount
Up to $150,000 in total, indirect costs included
Length
12 to 18 months
Start date
Between April 1 and July 1, 2027
Awards announced
Late February 2027
Reports
Six-month progress letters; final report within 60 days of the end date
Grantee meeting
One project member attends a one-day meeting in Concord, NH, in fall 2028
Public products
Program code, and a de-identified or synthetic data set where the data agreement allows,
placed in a public repository by the end date
3. Who may apply
Nonprofit organizations and public agencies based in the four-state region. The principal investigator must
be employed by the applicant. Only invited applicants may submit.
4. What to submit
Submit one application document (parts A to F, in this order) and one completed Form B. The portal also
collects a cover page, biographical sketches and letters of commitment as separate uploads.
Part
Content
Limit
A. Summary
The need, what you will do, and what rural hospitals or clinics will have
at the end. Written for a board member with no training in statistics or
medicine.
250 words
B. Project narrative
Use the headings in the next table, in order. Tables, figures and timeline
count toward the limit.
5 pages
C. References
Works cited in the narrative, any standard style.
No limit
D. Data management and
sharing
Source and protection of the data, permission to use them, human
subjects status, what will be shared, where and when.
1 page

--- page 2 of 3 ---
Merrow-Tilden Fund for Rural Health   MTF-27-R Guidelines
Page 2
Part
Content
Limit
E. Budget justification
Explain each line of Form B: what each person does, how each figure
was reached.
2 pages
F. Applicant capability
Organization, facilities and relevant record.
1 page
Narrative heading
What reviewers look for
1. Need
The problem, who has it, and evidence from your own data. Why current practice
does not solve it.
2. Aims
Two to four aims, each with a product.
3. Data and early results
What the data contain, how complete they are, what you have found so far.
4. Approach
Methods for each aim, how you will know whether each has succeeded, the main
risks, and what you will do about them.
5. Partners
Who the rural partners are, what they have agreed to do, and which decisions are
theirs.
6. Team and timeline
Who does what, and when. A table or chart is expected.
7. Use and continuation
How results will be used, how they will be shared, and who pays after the grant.
Format. Letter size, one-inch margins, 11-point type or larger (9-point in tables and figures), single spacing,
numbered pages. Put the LOI number and the name of the principal investigator in the header of each page.
Start each part on a new page. Pages over a limit are removed before review.
5. Budget rules
Use Form B and whole dollars. Indirect costs may not exceed 12% of total direct costs. The Fund does not
ask for matching money.
•
At least 5% of total direct costs must go to partner organizations for their time. Show this on the partner
line.
•
Consultants: up to $150 an hour.
•
Salary at the actual rate for the share of time worked, with the applicant’s usual raises and fringe rate.
•
Not allowed: equipment over $1,500, tuition, routine operating costs of a registry, journal subscriptions,
lobbying.
6. How applications are scored
Criterion
Points
Need: matters to rural patients and to those who care for them
25
Approach: sound, suited to the data, honest about limits
35
Partners: rural organizations shape the work
15
Team, timeline and budget: able to do it, at a fair cost
15
Use: results will be used within a year and will last
10

--- page 3 of 3 ---
Merrow-Tilden Fund for Rural Health   MTF-27-R Guidelines
Page 3
The panel has eight members: two hospital administrators, two rural clinicians, two health services
researchers, a statistician and a community board member. All eight read every application. Write the
narrative so that all of them can follow the argument; the statistician should still find the detail needed to
judge the methods.
7. Deadline and contact
Full applications are due through the portal by 5:00 p.m. Eastern, Friday, November 6, 2026. Application
document as PDF, Form B as .xlsx. Late applications are not read.
Amber Gutierrez, Senior Program Officer, agutierrez@merrowtilden.org
```

## MTF\_Form\_B\_budget.xlsx

[Open the file](inputs/MTF_Form_B_budget.xlsx) · Excel workbook, 8 KB

**Sheet: Form B**

| MERROW-TILDEN FUND FOR RURAL HEALTH |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Form B - Project Budget     Program MTF-27-R, Registry and Secondary Data Grants |   |   |   |   |   |   |
| Applicant organization |   |   |   |   |   |   |
| Project title |   |   |   |   |   |   |
| Principal investigator |   |   |   |   |   |   |
| Project start / end |   |   |   |   |   |   |
| 1. Personnel (name) | Role on project | Effort % Period 1 | Effort % Period 2 | Period 1 (\$) | Period 2 (\$) | Total (\$) |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
| Salaries subtotal |   |   |   | 0 | 0 | 0 |
| Fringe benefits (state rate) |   |   |   |   |   | 0 |
| A. Total personnel |   |   |   | 0 | 0 | 0 |
| 2. Other direct costs | Basis of estimate |   |   | Period 1 (\$) | Period 2 (\$) | Total (\$) |
| Consultants |   |   |   |   |   | 0 |
| Payments to partner organizations |   |   |   |   |   | 0 |
| Travel and meetings |   |   |   |   |   | 0 |
| Data and computing |   |   |   |   |   | 0 |
| Supplies |   |   |   |   |   | 0 |
| Other (specify) |   |   |   |   |   | 0 |
| B. Total other direct costs |   |   |   | 0 | 0 | 0 |
| C. Total direct costs (A + B) |   |   |   | 0 | 0 | 0 |
| D. Indirect costs (max 12% of C) |   |   |   |   |   | 0 |
| E. TOTAL REQUEST (C + D) |   |   |   | 0 | 0 | 0 |
| Whole dollars. Complete shaded cells only. Total request may not exceed \$150,000. |   |   |   |   |   |   |
| List partner payments on their own line; see Guidelines section 5. |   |   |   |   |   |   |
| Submit as .xlsx. The budget justification goes in the application document, not here. |   |   |   |   |   |   |

## NCRN\_standard\_text\_2026-07.docx

[Open the file](inputs/NCRN_standard_text_2026-07.docx) · Word document, 38 KB

#### NCRN standard text for applications

Sponsored Programs. Reviewed July 2026. Reuse and edit freely.

##### Organization

Northlake Clinical Registry Network (NCRN) is an independent 501(c)(3) organization in Burlington, Vermont. Founded in 1998 by eleven hospitals, it now runs clinical registries in hip fracture, joint replacement, colorectal surgery and stroke for hospitals in Vermont, New Hampshire, Maine and northern New York. NCRN has 128 employees, including nurse abstractors, data managers, a six-person biostatistics group and a hospital liaison team. It is funded mainly by member dues, with grants and contracts making up about a fifth of revenue.

##### Hip Fracture Registry

The Hip Fracture Registry (HFR) has collected every operative hip fracture in patients aged 50 and over at its member hospitals since January 2019. Trained abstractors enter about 140 items per case from the chart. Each hospital has a yearly audit in which 5% of its cases are re-abstracted by NCRN; agreement on key items was 96.4% in the 2025 audit. Deaths are found by linkage to state death records, followed by chart and telephone follow-up. NCRN issues a confidential report to each hospital every spring and a public network summary with no hospital named.

##### Data governance and security

Hospitals contribute data under a Participant Agreement. Under that agreement NCRN may not release results for a single hospital outside NCRN and that hospital, whether or not the hospital is named or coded. Results grouped by hospital type or for the whole network may be published. Patient counts of 1 to 10 are suppressed in any publication. Patient-level data may not be posted or passed on, even with identifiers removed; synthetic data and program code may be.

Registry data are held on an encrypted server in NCRN’s Burlington data center. Access is by named user with two-factor sign-in, logged and reviewed each quarter. Analysts work with a limited data set in which names, addresses and record numbers have been replaced by a study number. The key is held by the Registry Data Manager.

##### Human subjects

The HFR operates under protocol 2018-041, approved by NCRN’s contracted review board, with a waiver of individual consent and a waiver of HIPAA authorization. Secondary analyses are added by amendment, normally decided within 30 days. Interviews with hospital staff about report design have in the past been determined exempt; a determination is requested before the first interview.

##### Computing

The biostatistics group uses R, Stan and SAS on a dedicated 64-core analysis server inside the secure environment. Code is kept under version control, and every reported analysis is re-run by a second analyst before release. Public code goes to the NCRN page of an open repository with a DOI for each release.

##### Staff

**Malia Morales, PhD, Director of Biostatistics.** Fourteen years in provider profiling and registry methods, nine at NCRN. Led the redesign of the joint replacement risk model (2021) and a state-funded study of stroke transfer (2022–2024), completed on time and on budget.

**Amy Hernandez, MS, Biostatistician II.** Six years at NCRN. Maintains the HFR risk model and the annual report program. Experienced in mixed models and Stan.

**Joe Flores, Registry Data Manager.** Has managed HFR data since the registry opened. Runs the annual lock, the audit sample and the death-record linkage.

**Olivia Mills, MPH, Hospital Liaison.** Works with the quality staff of all member critical access hospitals. Ran the 2023 stroke report redesign with nine hospitals.

**Clyde Smith, MD.** Orthopaedic surgeon at a member hospital and chair of the HFR clinical committee since 2020. Takes part in NCRN projects as a consultant.

## budget\_inputs\_RSP-2026-0318.xlsx

[Open the file](inputs/budget_inputs_RSP-2026-0318.xlsx) · Excel workbook, 9 KB

**Sheet: Personnel**

| RSP-2026-0318  Budget inputs, Merrow-Tilden application. D. Marshall, Sponsored Programs, 9 Oct 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Name | Title | Role on project | Base salary, FY27 (12 mo, 1.0 FTE) | Effort, Period 1 | Effort, Period 2 |
| Malia Morales, PhD | Director of Biostatistics | Principal investigator | 148000 | 0.1 | 0.1 |
| Amy Hernandez, MS | Biostatistician II | Project biostatistician | 96500 | 0.25 | 0.25 |
| Joe Flores | Registry Data Manager | Data manager | 82000 | 0.1 | 0.05 |
| Olivia Mills, MPH | Hospital Liaison | Partner coordinator | 64000 | 0.15 | 0.2 |
| FY27 runs 1 July 2026 - 30 June 2027. Budget a 3.0% raise on 1 July each year, compounding. |   |   |   |   |   |
| Period 1 = 1 July 2027 - 30 June 2028 (12 months). Period 2 = 1 July - 31 December 2028 (6 months). |   |   |   |   |   |
| Fringe: 32.0% of salary, all staff, both periods. |   |   |   |   |   |
| Effort is percent of full time during the period. |   |   |   |   |   |
| NCRN's federal indirect rate does not apply here. The sponsor's cap governs; charge the cap. |   |   |   |   |   |
| Effort levels cleared with each person's supervisor 8 Oct. |   |   |   |   |   |

**Sheet: Other costs**

| Item | Basis | Unit cost | Units, Period 1 | Units, Period 2 | Note |
|---|---|---|---|---|---|
| Clinical consultant, Clyde Smith, MD | hour | 150 | 24 | 12 | Orthopaedic surgeon at a member hospital, not an NCRN employee. Letter on file. |
| Advisory panel payment to hospitals | hospital-meeting | 200 | 24 | 16 | 8 hospitals; 3 meetings in Period 1, 2 in Period 2. Paid to the hospital, not the person. |
| Report-testing interviews, thank-you payment | interview | 50 | 10 | 10 | Two rounds of 10. Paid to the hospital. |
| In-person panel meeting, September 2028 | meeting | 1150 | 0 | 1 | O. Mills's estimate: mileage for 8 at \$0.70, room and lunch at White River Junction. |
| Sponsor grantee meeting, Concord NH | trip | 350 | 0 | 1 | One person, one night. |
| Secure computing for model fitting | month | 60 | 12 | 6 | Added capacity on the NCRN analysis server, vendor quote Q-20817. |

## concept\_notes\_Morales\_2026-10-08.docx

[Open the file](inputs/concept_notes_Morales_2026-10-08.docx) · Word document, 39 KB

#### Concept notes: Merrow-Tilden full application

M. Morales, 8 October 2026. For whoever drafts. These are my decisions and the reasons I have; the argument still needs writing.

Title (same as the LOI): Fair Measures for Small Hospitals: Reliable Hip Fracture Feedback for Critical Access Hospitals

##### The problem

- Annual report suppresses any hospital-year under 30 cases. Most CAHs have never had a usable mortality result from us. Joe’s tables have the status by year, so count them for 2025.

- When a small hospital does clear 30, O/E from one year is mostly noise. Lowering the cutoff would only hand out more noise.

- These hospitals pay dues, abstract charts and get back a network average. Some are deciding whether to keep hip fracture surgery at all, and they are deciding it without data.

##### Aims

1.  Build. One Bayesian hierarchical model for the three outcomes together (30-day death, surgery within 48 h, 30-day unplanned readmission), using all seven years, that gives each hospital an estimate with honest uncertainty. State how reliable each measure is at CAH volumes.

2.  Test. Show whether it beats what we do now. Fit on 2019–2023, predict 2024–2025, compare with the current O/E method. Add a simulation where we know the truth, to see how often each method flags the wrong hospital and misses the right one.

3.  Use. Work with a panel of eight CAHs to design a two-page report, test it with readers, and put it into the annual reporting cycle.

##### Design decisions

- Hospital effects correlated across outcomes, and allowed to drift from year to year. Not a fixed 7-year average.

- Hospital type goes in as a hospital-level predictor in one version and is left out in the other; we report both. There is a real argument here (Silber; George; the COPSS report). Without it, small hospitals shrink to a mean set by big ones. With it, we are judging a CAH against other CAHs. Panel should hear the tradeoff.

- Reliability on the log-odds scale, same as the appendix to our annual report: tau² / (tau² + 1/\[n·p·(1−p)\]), with p the network rate. Put a small table in the narrative from Amy’s pilot tau: each outcome, at the median CAH’s 2025 volume and at the median CAH’s all-years volume (use the 17 CAHs still operating). The annual figures for the other two types would be a helpful contrast.

- Proposed display rule, panel may change it: 0.70 or higher, show the hospital’s estimate; 0.40 to 0.69, show it with a caution; below 0.40, no single-hospital estimate, show the network figure and the hospital’s own counts.

- Be straight about mortality. One year at a CAH will not support it under any method. The pooled figure is an upper-end guess as well, since the formula assumes no drift. The 48-hour measure is where CAHs gain most and soonest.

- Report a probability (“chance that this hospital’s rate is above the network’s”) in place of High / Low flags. Threshold to be set with the panel.

- Operating hospital owns the case, as now. Sensitivity run: give transferred patients to the first hospital.

- Walking ability and albumin are worth having in the risk model but have gaps, worst at CAHs. Multiple imputation, with a run that drops them.

- R and Stan. 2019–2025 only. The 2026 file locks in June 2027 and I don’t want the project to depend on it.

- The number of hospitals and patients is fixed, so no power calculation. Precision and reliability are what matter.

##### Timetable I have in mind (1 July 2027 – 31 December 2028)

| When              | What                                                                                                    |
|-------------------|---------------------------------------------------------------------------------------------------------|
| Jul–Sep 2027      | Analysis file, imputation set up; panel meeting 1 (September)                                           |
| Sep 2027–Feb 2028 | Aim 1 model built and checked; panel meeting 2 (January)                                                |
| Jan–Jun 2028      | Aim 2 prediction test and simulation                                                                    |
| Apr–Jun 2028      | First draft report; interviews round 1 (10, May); panel meeting 3 (June)                                |
| Jul–Sep 2028      | Revision; interviews round 2 (10, August); panel meeting 4, in person (September)                       |
| Oct–Dec 2028      | Report template final, code and synthetic data posted; panel meeting 5 (November); manuscript submitted |

After the grant: the new report replaces the NR page in the annual report issued spring 2029, run by the registry team out of member dues. Dues pay for abstraction, audits and the annual report as it stands. They do not pay for methods work.

##### Call with CAH quality leads, 17 September 2026 (notes by O. Mills)

Six hospitals on the line. Michael Turner, RN, quality director at a Vermont CAH, has agreed to co-chair the panel with me.

- Turner: “Our board asks me every spring how we did on hips and I hold up a page that says NR.”

- Two leads said they keep their own spreadsheet of deaths and have no idea if two in a year is bad.

- One worried that a number with a wide range will be read as a grade by the local paper. Reports go to the hospital only. She wants wording the CEO can use.

- General view: time to surgery is what they can change. Weekend OR cover and anticoagulant holds came up most.

- Asked for two pages at most, no jargon, and one thing to do next.

- Meetings by video, not on Mondays, under 90 minutes. One in person is fine.

- Since the call eight CAHs have said yes in writing: three in Vermont, two in New Hampshire, two in Maine, one in New York. Duane has the letters.

## fair\_measures\_library.bib

[Open the file](inputs/fair_measures_library.bib) · BIB file, 8 KB

```
% Fair Measures - working library, A. Hernandez / M. Morales, Oct 2026
% Cite what is useful; no need to use all.

@article{normand1997,
  author  = {Normand, Sharon-Lise T. and Glickman, Mark E. and Gatsonis, Constantine A.},
  title   = {Statistical methods for profiling providers of medical care: issues and applications},
  journal = {Journal of the American Statistical Association},
  year    = {1997},
  volume  = {92},
  number  = {439},
  pages   = {803--814},
  annote  = {Classic case for hierarchical models in profiling.}
}

@article{goldstein1996,
  author  = {Goldstein, Harvey and Spiegelhalter, David J.},
  title   = {League tables and their limitations: statistical issues in comparisons of institutional performance},
  journal = {Journal of the Royal Statistical Society: Series A},
  year    = {1996},
  volume  = {159},
  number  = {3},
  pages   = {385--443},
  annote  = {Uncertainty in ranks.}
}

@article{dimick2004,
  author  = {Dimick, Justin B. and Welch, H. Gilbert and Birkmeyer, John D.},
  title   = {Surgical mortality as an indicator of hospital quality: the problem with small sample size},
  journal = {JAMA},
  year    = {2004},
  volume  = {292},
  number  = {7},
  pages   = {847--851},
  annote  = {Most hospitals do too few of most operations for mortality to detect a problem.}
}

@article{dimick2010,
  author  = {Dimick, Justin B. and Staiger, Douglas O. and Birkmeyer, John D.},
  title   = {Ranking hospitals on surgical mortality: the importance of reliability adjustment},
  journal = {Health Services Research},
  year    = {2010},
  volume  = {45},
  number  = {6 Pt 1},
  pages   = {1614--1629},
  annote  = {Reliability-adjusted rates predict later mortality better than unadjusted.}
}

@article{krell2014,
  author  = {Krell, Robert W. and Hozain, Ahmed and Kao, Lillian S. and Dimick, Justin B.},
  title   = {Reliability of risk-adjusted outcomes for profiling hospital surgical quality},
  journal = {JAMA Surgery},
  year    = {2014},
  volume  = {149},
  number  = {5},
  pages   = {467--474},
  annote  = {Most surgical outcome measures fall short on reliability at usual caseloads.}
}

@article{adams2010,
  author  = {Adams, John L. and Mehrotra, Ateev and Thomas, J. William and McGlynn, Elizabeth A.},
  title   = {Physician cost profiling: reliability and risk of misclassification},
  journal = {New England Journal of Medicine},
  year    = {2010},
  volume  = {362},
  number  = {11},
  pages   = {1014--1021},
  annote  = {Links reliability to misclassification. Cost, not outcomes, but the logic carries over. 0.70 convention.}
}

@article{spiegelhalter2005,
  author  = {Spiegelhalter, David J.},
  title   = {Funnel plots for comparing institutional performance},
  journal = {Statistics in Medicine},
  year    = {2005},
  volume  = {24},
  number  = {8},
  pages   = {1185--1202}
}

@article{shahian2008,
  author  = {Shahian, David M. and Normand, Sharon-Lise T.},
  title   = {Comparison of ``risk-adjusted'' hospital outcomes},
  journal = {Circulation},
  year    = {2008},
  volume  = {117},
  number  = {15},
  pages   = {1955--1963},
  annote  = {Indirect standardization: each O/E is against its own case mix, so do not compare two hospitals directly.}
}

@article{silber2010,
  author  = {Silber, Jeffrey H. and Rosenbaum, Paul R. and Brachet, Tanguy J. and others},
  title   = {The Hospital Compare mortality model and the volume-outcome relationship},
  journal = {Health Services Research},
  year    = {2010},
  volume  = {45},
  number  = {5 Pt 1},
  pages   = {1148--1167},
  annote  = {Shrinking small hospitals to the overall mean can hide poor results at low volume.}
}

@article{george2017,
  author  = {George, Edward I. and Rockova, Veronika and Rosenbaum, Paul R. and Satopaa, Ville A. and Silber, Jeffrey H.},
  title   = {Mortality rate estimation and standardization for public reporting: Medicare's Hospital Compare},
  journal = {Journal of the American Statistical Association},
  year    = {2017},
  volume  = {112},
  number  = {519},
  pages   = {933--947},
  annote  = {Let hospital attributes set the shrinkage target.}
}

@article{normand2016,
  author  = {Normand, Sharon-Lise T. and Ash, Arlene S. and Fienberg, Stephen E. and Stukel, Therese A. and Utts, Jessica and Louis, Thomas A.},
  title   = {League tables for hospital comparisons},
  journal = {Annual Review of Statistics and Its Application},
  year    = {2016},
  volume  = {3},
  pages   = {21--50},
  annote  = {Journal version of the COPSS-CMS white paper (Ash et al. 2012). Both sides of the hospital-covariate argument.}
}

@article{jones2011,
  author  = {Jones, Hayley E. and Spiegelhalter, David J.},
  title   = {The identification of ``unusual'' health-care providers from a hierarchical model},
  journal = {The American Statistician},
  year    = {2011},
  volume  = {65},
  number  = {3},
  pages   = {154--163}
}

@article{lin2006,
  author  = {Lin, Rongheng and Louis, Thomas A. and Paddock, Susan M. and Ridgeway, Greg},
  title   = {Loss function based ranking in two-stage, hierarchical models},
  journal = {Bayesian Analysis},
  year    = {2006},
  volume  = {1},
  number  = {4},
  pages   = {915--946},
  annote  = {Exceedance probabilities.}
}

@article{gneiting2007,
  author  = {Gneiting, Tilmann and Raftery, Adrian E.},
  title   = {Strictly proper scoring rules, prediction, and estimation},
  journal = {Journal of the American Statistical Association},
  year    = {2007},
  volume  = {102},
  number  = {477},
  pages   = {359--378}
}

@article{morris2019,
  author  = {Morris, Tim P. and White, Ian R. and Crowther, Michael J.},
  title   = {Using simulation studies to evaluate statistical methods},
  journal = {Statistics in Medicine},
  year    = {2019},
  volume  = {38},
  number  = {11},
  pages   = {2074--2102},
  annote  = {ADEMP layout for Aim 2.}
}

@article{white2011,
  author  = {White, Ian R. and Royston, Patrick and Wood, Angela M.},
  title   = {Multiple imputation using chained equations: issues and guidance for practice},
  journal = {Statistics in Medicine},
  year    = {2011},
  volume  = {30},
  number  = {4},
  pages   = {377--399}
}

@article{carpenter2017,
  author  = {Carpenter, Bob and Gelman, Andrew and Hoffman, Matthew D. and others},
  title   = {Stan: a probabilistic programming language},
  journal = {Journal of Statistical Software},
  year    = {2017},
  volume  = {76},
  number  = {1},
  pages   = {1--32}
}

@article{brauer2009,
  author  = {Brauer, Carmen A. and Coca-Perraillon, Marcelo and Cutler, David M. and Rosen, Allison B.},
  title   = {Incidence and mortality of hip fractures in the United States},
  journal = {JAMA},
  year    = {2009},
  volume  = {302},
  number  = {14},
  pages   = {1573--1579},
  annote  = {Medicare, 1985-2005. Incidence falling since mid-1990s, deaths after fracture still high.}
}

@article{pincus2017,
  author  = {Pincus, Daniel and Ravi, Bheeshma and Wasserstein, David and others},
  title   = {Association between wait time and 30-day mortality in adults undergoing hip fracture surgery},
  journal = {JAMA},
  year    = {2017},
  volume  = {318},
  number  = {20},
  pages   = {1994--2003},
  annote  = {42,230 patients, Ontario. Waits over 24 h went with higher 30-day mortality. Observational.}
}

@article{hipattack2020,
  author  = {{HIP ATTACK Investigators}},
  title   = {Accelerated surgery versus standard care in hip fracture ({HIP ATTACK}): an international, randomised, controlled trial},
  journal = {The Lancet},
  year    = {2020},
  volume  = {395},
  number  = {10225},
  pages   = {698--708},
  annote  = {Surgery at a median of about 6 h vs 24 h: no difference in death. Do not claim 48 h saves lives as settled; it is a care standard.}
}

@article{neuburger2015,
  author  = {Neuburger, Jenny and Currie, Colin and Wakeman, Robert and others},
  title   = {The impact of a national clinician-led audit initiative on care and mortality after hip fracture in England: an external evaluation using time trends in non-audit data},
  journal = {Medical Care},
  year    = {2015},
  volume  = {53},
  number  = {8},
  pages   = {686--691},
  annote  = {Audit and feedback at national scale went with earlier surgery and lower mortality.}
}
```
