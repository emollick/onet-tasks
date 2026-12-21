# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cover\_note\_Morales.docx

[Open the file](output/Cover_note_Morales.docx) · Word document, 37 KB

**To:** Marcus Morales, Patient Accounting

**From:** Theresa Simmons, Pharmacy Revenue Integrity

**Date:** May 7, 2026

**Subject:** Infusion Center drug charges, 4/27 to 5/2

Marcus, the batch is ready to load this afternoon. Please keep six accounts on bill hold past Friday at 5:00 PM. The other 77 can go out.

##### What is loading

RXINF_20260505_01.csv: 182 rows, net **\$886,589.73**. That is 169 debits (\$1,082,026.63) and 13 credits (\$195,436.90). The credits reverse 13 of the 26 charges Donald keyed. The other 13 are right and are not in the file. Two accounts, 70426264 and 70426403, correctly have no drug charges.

##### What is not loading

Five charges, **\$47,091.84**, are on hold:

| **Account** | **Drug**    | **Amount**  | **What it is waiting for**                         |
|-------------|-------------|-------------|----------------------------------------------------|
| 70426721    | Zirabev     | \$12,823.20 | No charge code yet. I am requesting one.           |
| 70426754    | Zirabev     | \$19,234.80 | Same                                               |
| 70426887    | Zirabev     | \$11,220.30 | Same                                               |
| 70426743    | Injectafer  | \$3,802.50  | No record it was given. M. Patel, RN, to complete. |
| 70426919    | ondansetron | \$11.04     | No record it was given. M. Patel, RN, to complete. |

I can’t load these at the dispensed amount and credit them later. Policy requires a documented dose before we charge, and we can’t post a drug under another drug’s code. I will send each one in a new batch as it clears.

##### What I need from you

1.  **Load the file once.** The import will not catch a duplicate. Check the trailer: 182 rows, \$886,589.73.

2.  **Extend the bill hold** on the five accounts above.

3.  **Hold and review 70426254** (Medicare, 4/28). The charges load, but the patient was admitted 4/30 with neutropenic fever (70426709, still in house when the list was run). The visit falls in the Medicare 3-day payment window, so it may belong on the inpatient claim.

4.  **No more hand-keyed charges for that week.** If the interface releases last week’s charges when it comes back, stop them. They would post twice.

Let me know by Friday noon if you can’t extend any of these holds.

Theresa

## Infusion\_drug\_charges\_0427-0502.xlsx

[Open the file](output/Infusion_drug_charges_0427-0502.xlsx) · Excel workbook, 112 KB

**Sheet: Summary**

| Infusion Center drug charges, 4/27 to 5/2/2026 |   |   |
|---|---|---|
| Batch RXINF\_20260505\_01.csv |   |   |
| Dollars |   |   |
| Posted now (26 lines) | 349745 |   |
| Credits in the batch | -195437 | 13 C lines |
| Debits in the batch | 1,082,026.63 | 169 D lines |
| Net of the batch (trailer amount) | 886590 | 182 rows in the trailer count |
| On the accounts after the load | 1,236,335.17 |   |
| Correct charges, from Order calc | 1,236,335.17 |   |
| Difference | 0 | Should be zero |
| On hold, not in the batch | 47091.8 | 5 charges, 5 accounts |
| Cost of hospital drug used and not charged | 44435 | At package cost |
| Orders |   |   |
| Charged | 166 |   |
| On hold | 5 |   |
| No charge | 4 |   |
| Total | 175 |   |
| Needs your decision or follow-up |   |   |
| Item | What | Who |
| 1. Abraxane discard, 70426614 | I charged 15 mg JW, not the 25 mg thrown away. Policy 3.4 limits the discard to what two new vials would have left. The extra 10 mg came from sharing vials, so you may read 3.4 differently. Charging it would add 10 units, \$388.00. | T. Simmons |
| 2. Missing Injectafer vial | One 750 mg vial pulled 4/28 has no preparation, dose, return or waste record. Cost \$1,148.90. | D. Padilla |
| 3. Zirabev charge code | Send the request on the Holds tab. Also correct the crosswalk, or the interface will charge Zirabev as Mvasi when it is back. | T. Simmons |
| 4. eMAR corrections from the downtime | 70426483: eMAR shows the full Kadcyla bag; the NU-41 shows 105 of 261.5 mL. 70426469: Keytruda was never entered. 70426456: one Injectafer dose is entered twice. All three are charged from the NU-41. | M. Patel |
| 5. Fulphila pulled under the wrong patient | Pulled on override under 70426668, given to 70426631. ADC record needs correcting. Charge is on the right account. | D. Padilla, M. Patel |
| 6. Medicare 3-day window | 70426254 (4/28) was admitted 4/30 with neutropenic fever. The charges load, but the account may have to be combined with inpatient account 70426709. | M. Morales |
| 7. Outside vials still due or on the shelf | 70426406: the white-bag Prolia syringe is unused in refrigerator 2. 70426651: a fourth white-bag Enhertu vial is on back order. If either is used to replace hospital stock, the matching charge has to come off. | D. Padilla |
| How I handled points the policy does not spell out |   |   |
| Units: the amount given is rounded up to a whole unit. Discard takes the whole units left in the vials opened, so given + JW never exceeds the vials. |   |   |
| Stopped infusions: amount given = dose x volume infused / bag volume. |   |   |
| A vial shared by two or more patients: the discard goes on the last dose drawn from it. Earlier doses show no discard. |   |   |
| Multi-dose vials (Kanjinti 420 mg, carboplatin, paclitaxel, docetaxel): amount given only, no JW or JZ. |   |   |
| Vial residuals weighed in the prep log include overfill. Discard is worked from the labeled content. |   |   |
| NDC on credit lines: the posted file has no NDC, so I used the NDC of the product the posted code stands for (Herceptin 150 mg, Mvasi 400 mg where the wrong drug was posted). |   |   |

**Sheet: Order calc**

| Charge calculation, one row per order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| White columns come from the records. Shaded columns are calculated. "One line" = given + discarded on one line (commercial, self-pay). "JW/JZ" = Medicare, Medicare Advantage, Healthy Louisiana. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order and payer |   |   |   |   | What was used |   |   |   |   |   |   |   |   |   | Dose (in dose unit) |
| Account | Order | Date of service | Primary payer | Discard reporting | Drug given (recorded at preparation) | Charge code | HCPCS | OPPS SI | NDC on charge | Prep record | Admin record | Container | Vials or packages used (amount drawn of label) | Dose unit | Drawn |
| 70426115 | RX5518203 | 2026-04-27 | Medicare Part B (traditional) | JW/JZ | bevacizumab-awwb (Mvasi) inj | 63605107 | Q5107 | K | 55513020701 | IV prep log | eMAR | Single-dose | V2604101 400 of 400; V2604102 400 of 400; V2604103 100 of 400 | mg | 900 |
| 70426127 | RX5518210 | 2026-04-27 | Pelican Senior Advantage (Medicare Advantage) | JW/JZ | bevacizumab-awwb (Mvasi) inj | 63605107 | Q5107 | K | 55513020701 | IV prep log | eMAR | Single-dose | V2604103 250 of 400; V2604104 400 of 400; V2604105 400 of 400 | mg | 1050 |
| 70426141 | RX5518217 | 2026-04-27 | Medicare Part B (traditional) | JW/JZ | pembrolizumab (Keytruda) inj | 63609271 | J9271 | K | 00006302602 | IV prep log | eMAR | Single-dose | V2604106 100 of 100; V2604107 100 of 100 | mg | 200 |
| 70426147 | RX5518224 | 2026-04-27 | Gulf South PPO (commercial) | One line | palonosetron inj | 63602469 | J2469 | N | 55150018705 | ADC | eMAR | Single-dose | 1 x 0.25 mg/5 mL | mg | 0.25 |
| 70426147 | RX5518231 | 2026-04-27 | Gulf South PPO (commercial) | One line | dexamethasone sodium phosphate inj | 63601100 | J1100 | N | 63323050601 | ADC | eMAR | Single-dose | 1 x 10 mg/mL | mg | 10 |
| 70426147 | RX5518238 | 2026-04-27 | Gulf South PPO (commercial) | One line | fosaprepitant inj | 63601453 | J1453 | N | 00781349795 | IV prep log | eMAR | Single-dose | V2604108 150 of 150 | mg | 150 |
| 70426147 | RX5518245 | 2026-04-27 | Gulf South PPO (commercial) | One line | pertuzumab (Perjeta) inj | 63609306 | J9306 | K | 50242014501 | IV prep log | eMAR | Single-dose | V2604109 420 of 420; V2604110 420 of 420 | mg | 840 |
| 70426147 | RX5518252 | 2026-04-27 | Gulf South PPO (commercial) | One line | trastuzumab-anns (Kanjinti) inj | 63605117 | Q5117 | K | 55513013201 | IV prep log | eMAR | Multi-dose | V2604111 420 of 420; V2604112 100 of 420 | mg | 520 |
| 70426147 | RX5518259 | 2026-04-27 | Gulf South PPO (commercial) | One line | docetaxel inj | 63609171 | J9171 | N | 00409020120 | IV prep log | eMAR | Multi-dose | V2604113 135 of 160 | mg | 135 |
| 70426147 | RX5518266 | 2026-04-27 | Gulf South PPO (commercial) | One line | carboplatin inj | 63609045 | J9045 | N | 61703033950 | IV prep log | eMAR | Multi-dose | V2604114 450 of 450; V2604115 170 of 450 | mg | 620 |
| 70426147 | RX5518273 | 2026-04-27 | Gulf South PPO (commercial) | One line | pegfilgrastim (Neulasta Onpro) on-body kit | 63602506 | J2506 | K | 55513019201 | ADC | eMAR | Single-dose | 1 x 6 mg/0.6 mL kit | mg | 6 |
| 70426159 | RX5518280 | 2026-04-27 | Medicare Part B (traditional) | JW/JZ | palonosetron inj | 63602469 | J2469 | N | 55150018705 | ADC | eMAR | Single-dose | 1 x 0.25 mg/5 mL | mg | 0.25 |
| 70426159 | RX5518287 | 2026-04-27 | Medicare Part B (traditional) | JW/JZ | dexamethasone sodium phosphate inj | 63601100 | J1100 | N | 63323050601 | ADC | eMAR | Single-dose | 2 x 10 mg/mL | mg | 20 |
| 70426159 | RX5518294 | 2026-04-27 | Medicare Part B (traditional) | JW/JZ | diphenhydramine inj | 63601200 | J1200 | N | 00641037625 | ADC | eMAR | Single-dose | 1 x 50 mg/mL | mg | 50 |
| 70426159 | RX5518301 | 2026-04-27 | Medicare Part B (traditional) | JW/JZ | fosaprepitant inj | 63601453 | J1453 | N | 00781349795 | IV prep log | eMAR | Single-dose | V2604116 150 of 150 | mg | 150 |
| 70426159 | RX5518308 | 2026-04-27 | Medicare Part B (traditional) | JW/JZ | paclitaxel inj | 63609267 | J9267 | N | 00703476801 | IV prep log | eMAR | Multi-dose | V2604117 300 of 300; V2604118 15 of 300 | mg | 315 |
| 70426159 | RX5518315 | 2026-04-27 | Medicare Part B (traditional) | JW/JZ | carboplatin inj | 63609045 | J9045 | N | 61703033950 | IV prep log | eMAR | Multi-dose | V2604115 280 of 450; V2604119 200 of 450 | mg | 480 |
| 70426162 | RX5518322 | 2026-04-27 | Healthy Louisiana - Bayou Community Health Plan | JW/JZ | lactated Ringers 1,000 mL | 25807120 | J7120 | N | 00338011704 | ADC | eMAR | Unit dose | 1 x 1,000 mL bag | bag | 1 |
| 70426162 | RX5518329 | 2026-04-27 | Healthy Louisiana - Bayou Community Health Plan | JW/JZ | lactated Ringers 1,000 mL | 25807120 | J7120 | N | 00338011704 | ADC | eMAR | Unit dose | 1 x 1,000 mL bag | bag | 1 |
| 70426162 | RX5518336 | 2026-04-27 | Healthy Louisiana - Bayou Community Health Plan | JW/JZ | ondansetron inj | 63602405 | J2405 | N | 00409475503 | ADC | eMAR | Single-dose | 2 x 4 mg/2 mL | mg | 8 |
| 70426179 | RX5518343 | 2026-04-27 | Healthy Louisiana - Bayou Community Health Plan | JW/JZ | ferric carboxymaltose (Injectafer) inj | 63601439 | J1439 | K | 00517065001 | IV prep log | eMAR | Single-dose | V2604120 750 of 750 | mg | 750 |
| 70426182 | RX5518350 | 2026-04-27 | Medicare Part B (traditional) | JW/JZ | denosumab (Prolia) syringe | 63600897 | J0897 | K | 55513071001 | ADC | eMAR | Single-dose | 1 x 60 mg/mL | mg | 60 |
| 70426185 | RX5518357 | 2026-04-27 | Magnolia Mutual HMO (commercial) | One line | palonosetron inj | 63602469 | J2469 | N | 55150018705 | ADC | eMAR | Single-dose | 1 x 0.25 mg/5 mL | mg | 0.25 |
| 70426185 | RX5518364 | 2026-04-27 | Magnolia Mutual HMO (commercial) | One line | dexamethasone sodium phosphate inj | 63601100 | J1100 | N | 63323050601 | ADC | eMAR | Single-dose | 1 x 10 mg/mL | mg | 10 |
| 70426185 | RX5518371 | 2026-04-27 | Magnolia Mutual HMO (commercial) | One line | fam-trastuzumab deruxtecan-nxki (Enhertu) inj | 63609358 | J9358 | K | 65597040601 | IV prep log | eMAR | Single-dose | V2604121 100 of 100; V2604122 100 of 100; V2604123 100 of 100; V2604124 40 of 100 | mg | 340 |
| 70426191 | RX5518378 | 2026-04-27 | Medicare Part B (traditional) | JW/JZ | zoledronic acid inj | 63603489 | J3489 | N | 25021080166 | IV prep log | eMAR | Single-dose | V2604125 4 of 4 | mg | 4 |
| 70426195 | RX5518385 | 2026-04-27 | Healthy Louisiana - Bayou Community Health Plan | JW/JZ | Rho(D) immune globulin (RhoGAM) syringe | 63602790 | J2790 | N | 00562780501 | ADC | eMAR | Single-dose | 1 x 300 mcg syringe | mcg | 300 |
| 70426201 | RX5518392 | 2026-04-27 | Gulf South PPO (commercial) | One line | acetaminophen 325 mg tablet | 63700325 |   | E1 | 00904677361 | ADC | eMAR | Unit dose | 2 x 325 mg UD tablet | tablet | 2 |
| 70426201 | RX5518399 | 2026-04-27 | Gulf South PPO (commercial) | One line | pertuzumab (Perjeta) inj | 63609306 | J9306 | K | 50242014501 | IV prep log | eMAR | Single-dose | V2604126 420 of 420 | mg | 420 |
| 70426201 | RX5518406 | 2026-04-27 | Gulf South PPO (commercial) | One line | trastuzumab-anns (Kanjinti) inj | 63605117 | Q5117 | K | 55513014101 | IV prep log | eMAR | Single-dose | V2604127 150 of 150; V2604128 150 of 150; V2604129 90 of 150 | mg | 390 |
| 70426213 | RX5518413 | 2026-04-27 | Medicare Part B (traditional) | JW/JZ | alteplase (Cathflo Activase) inj | 63602997 | J2997 | K | 50242004164 | ADC | eMAR | Single-dose | 1 x 2 mg powder vial | mg | 2 |
| 70426226 | RX5518420 | 2026-04-27 | Pelican Senior Advantage (Medicare Advantage) | JW/JZ | ado-trastuzumab emtansine (Kadcyla) inj | 63609354 | J9354 | K | 50242008701 | IV prep log | eMAR | Single-dose | V2604130 160 of 160; V2604131 85 of 100 | mg | 245 |
| 70426233 | RX5518427 | 2026-04-27 | Medicare Part B (traditional) | JW/JZ | iron sucrose (Venofer) inj | 63601756 | J1756 | N | 00517234010 | IV prep log | eMAR | Single-dose | V2604132 100 of 100; V2604133 100 of 100 | mg | 200 |
| 70426238 | RX5518434 | 2026-04-27 | Magnolia Mutual HMO (commercial) | One line | palonosetron inj | 63602469 | J2469 | N | 55150018705 | ADC | eMAR | Single-dose | 1 x 0.25 mg/5 mL | mg | 0.25 |
| 70426238 | RX5518441 | 2026-04-27 | Magnolia Mutual HMO (commercial) | One line | dexamethasone sodium phosphate inj | 63601100 | J1100 | N | 63323050601 | ADC | eMAR | Single-dose | 2 x 10 mg/mL | mg | 20 |
| 70426238 | RX5518448 | 2026-04-27 | Magnolia Mutual HMO (commercial) | One line | diphenhydramine inj | 63601200 | J1200 | N | 00641037625 | ADC | eMAR | Single-dose | 1 x 50 mg/mL | mg | 50 |
| 70426238 | RX5518455 | 2026-04-27 | Magnolia Mutual HMO (commercial) | One line | fosaprepitant inj | 63601453 | J1453 | N | 00781349795 | IV prep log | eMAR | Single-dose | V2604134 150 of 150 | mg | 150 |
| 70426238 | RX5518462 | 2026-04-27 | Magnolia Mutual HMO (commercial) | One line | paclitaxel inj | 63609267 | J9267 | N | 00703476801 | IV prep log | eMAR | Multi-dose | V2604118 285 of 300; V2604135 5 of 300 | mg | 290 |
| 70426238 | RX5518469 | 2026-04-27 | Magnolia Mutual HMO (commercial) | One line | carboplatin inj | 63609045 | J9045 | N | 61703033950 | IV prep log | eMAR | Multi-dose | V2604119 250 of 450; V2604136 280 of 450 | mg | 530 |
| 70426254 | RX5518476 | 2026-04-28 | Medicare Part B (traditional) | JW/JZ | palonosetron inj | 63602469 | J2469 | N | 55150018705 | ADC | eMAR | Single-dose | 1 x 0.25 mg/5 mL | mg | 0.25 |
| 70426254 | RX5518483 | 2026-04-28 | Medicare Part B (traditional) | JW/JZ | dexamethasone sodium phosphate inj | 63601100 | J1100 | N | 63323050601 | ADC | eMAR | Single-dose | 2 x 10 mg/mL | mg | 20 |
| 70426254 | RX5518490 | 2026-04-28 | Medicare Part B (traditional) | JW/JZ | diphenhydramine inj | 63601200 | J1200 | N | 00641037625 | ADC | eMAR | Single-dose | 1 x 50 mg/mL | mg | 50 |
| 70426254 | RX5518497 | 2026-04-28 | Medicare Part B (traditional) | JW/JZ | fosaprepitant inj | 63601453 | J1453 | N | 00781349795 | IV prep log | eMAR | Single-dose | V2604137 150 of 150 | mg | 150 |
| 70426254 | RX5518504 | 2026-04-28 | Medicare Part B (traditional) | JW/JZ | pembrolizumab (Keytruda) inj | 63609271 | J9271 | K | 00006302602 | IV prep log | eMAR | Single-dose | V2604138 100 of 100; V2604139 100 of 100 | mg | 200 |
| 70426254 | RX5518511 | 2026-04-28 | Medicare Part B (traditional) | JW/JZ | paclitaxel inj | 63609267 | J9267 | N | 00703476801 | IV prep log | eMAR | Multi-dose | V2604135 290 of 300 | mg | 290 |
| 70426254 | RX5518518 | 2026-04-28 | Medicare Part B (traditional) | JW/JZ | carboplatin inj | 63609045 | J9045 | N | 61703033950 | IV prep log | eMAR | Multi-dose | V2604136 170 of 450; V2604142 340 of 450 | mg | 510 |
| 70426264 | RX5518525 | 2026-04-28 | Medicare Part B (traditional) | JW/JZ | pembrolizumab (Keytruda) inj | 63609271 | J9271 | K | 00006302602 | IV prep log | eMAR | Single-dose | V2604140 100 of 100; V2604141 100 of 100 | mg | 200 |
| 70426280 | RX5518532 | 2026-04-28 | Medicare Part B (traditional) | JW/JZ | bevacizumab-awwb (Mvasi) inj | 63605107 | Q5107 | K | 55513020701 | IV prep log | eMAR | Single-dose | V2604143 400 of 400; V2604144 80 of 400 | mg | 480 |
| 70426290 | RX5518539 | 2026-04-28 | Medicare Part B (traditional) | JW/JZ | palonosetron inj | 63602469 | J2469 | N | 55150018705 | ADC | eMAR | Single-dose | 1 x 0.25 mg/5 mL | mg | 0.25 |
| 70426290 | RX5518546 | 2026-04-28 | Medicare Part B (traditional) | JW/JZ | dexamethasone sodium phosphate inj | 63601100 | J1100 | N | 63323050601 | ADC | eMAR | Single-dose | 1 x 10 mg/mL | mg | 10 |
| 70426290 | RX5518553 | 2026-04-28 | Medicare Part B (traditional) | JW/JZ | fosaprepitant inj | 63601453 | J1453 | N | 00781349795 | IV prep log | eMAR | Single-dose | V2604145 150 of 150 | mg | 150 |
| 70426290 | RX5518560 | 2026-04-28 | Medicare Part B (traditional) | JW/JZ | pertuzumab (Perjeta) inj | 63609306 | J9306 | K | 50242014501 | IV prep log | eMAR | Single-dose | V2604148 420 of 420 | mg | 420 |
| 70426290 | RX5518567 | 2026-04-28 | Medicare Part B (traditional) | JW/JZ | trastuzumab-anns (Kanjinti) inj | 63605117 | Q5117 | K | 55513013201 | IV prep log | eMAR | Multi-dose | V2604112 320 of 420; V2604149 10 of 420 | mg | 330 |
| 70426290 | RX5518574 | 2026-04-28 | Medicare Part B (traditional) | JW/JZ | docetaxel inj | 63609171 | J9171 | N | 00409020120 | IV prep log | eMAR | Multi-dose | V2604113 25 of 160; V2604150 100 of 160 | mg | 125 |
| 70426290 | RX5518581 | 2026-04-28 | Medicare Part B (traditional) | JW/JZ | carboplatin inj | 63609045 | J9045 | N | 61703033950 | IV prep log | eMAR | Multi-dose | V2604142 110 of 450; V2604151 435 of 450 | mg | 545 |
| 70426290 | RX5518588 | 2026-04-28 | Medicare Part B (traditional) | JW/JZ | pegfilgrastim (Neulasta Onpro) on-body kit | 63602506 | J2506 | K | 55513019201 | ADC | eMAR | Single-dose | 1 x 6 mg/0.6 mL kit | mg | 6 |

… (120 more rows and more columns in the original file)

**Sheet: Holds**

| Charges on hold |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Not in the batch. When one is released, send it in a new batch file. |   |   |   |   |   |   |   |   |   |
| Account | Order | Date of service | Primary payer | Drug | Lines if released | Amount | Why it is held | What releases it | Who supplies it |
| 70426721 | RX5519162 | 2026-04-30 | Medicare Part B (traditional) | bevacizumab-bvzr (Zirabev) inj | Q5118: 80 units JZ | 12823.2 | Zirabev has no charge code. It was posted as Mvasi (30077484, 14,832.00); the batch reverses that. | A charge code for Zirabev, Q5118, at 160.29 per 10 mg | T. Simmons sends the charge master request (details below) |
| 70426754 | RX5519211 | 2026-05-01 | Gulf South PPO (commercial) | bevacizumab-bvzr (Zirabev) inj | Q5118: 120 units | 19234.8 | Zirabev has no charge code. | Same charge code | T. Simmons, same request |
| 70426887 | RX5519358 | 2026-05-02 | Medicare Part B (traditional) | bevacizumab-bvzr (Zirabev) inj | Q5118: 65 units + 5 units JW | 11220.3 | Zirabev has no charge code. | Same charge code | T. Simmons, same request |
| 70426743 | RX5519204 | 2026-05-01 | Healthy Louisiana - Bayou Community Health Plan | ferric carboxymaltose (Injectafer) inj | J1439: 750 units JZ | 3802.5 | Bag prepared 5/1 08:38 (P88486), vial V2604253. Nothing in the eMAR to show it was given. | Nursing completes the administration record. If given in full, release as shown. If partly given, recalculate. If not given, no charge. | M. Patel, RN, Infusion Center charge nurse |
| 70426919 | RX5519400 | 2026-05-02 | Healthy Louisiana - Bayou Community Health Plan | ondansetron inj | J2405: 8 units | 11.04 | Two 4 mg vials pulled 5/2 11:45 (ADC 4471194). Nothing in the eMAR to show it was given. | Nursing completes the administration record. If not given, no charge. | M. Patel, RN, Infusion Center charge nurse |
| Total on hold |   |   |   |   |   | 47091.8 |   |   |   |
| Charge master request: Zirabev |   |   |   |   |   |   |   |   |   |
| Item |   | bevacizumab-bvzr (Zirabev) inj |   |   |   |   |   |   |   |
| HCPCS |   | Q5118, Injection, bevacizumab-bvzr, biosimilar, (Zirabev), 10 mg |   |   |   |   |   |   |   |
| Billing unit |   | 10 mg |   |   |   |   |   |   |   |
| NDCs |   | 0069-0315-01, 100 mg/4 mL, 10 units; 0069-0342-01, 400 mg/16 mL, 40 units |   |   |   |   |   |   |   |
| Price |   | 356.20 (100 mg vial) / 10 units x 4.5 = 160.29 per unit, both price dates |   |   |   |   |   |   |   |
| Revenue code, SI |   | 0636, K, as for the other bevacizumab biosimilar. Charge master to confirm |   |   |   |   |   |   |   |
| Needed from |   | 04/30/26, first dose |   |   |   |   |   |   |   |
| Also fix |   | The NDC crosswalk points both Zirabev NDCs to 63605107 (Mvasi). Until it is changed the interface will charge Zirabev as Mvasi. |   |   |   |   |   |   |   |

**Sheet: Not charged**

| Drug dispensed or used and not charged |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cost is package cost from the NDC crosswalk. Units are billing units of hospital-owned SI K drug, and feed the unit check on the Vial count tab. Held charges are on the Holds tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | Date | Account | Order | Drug | NDC | Amount | Units (SI K, hospital stock) | Packages | Cost per package | Cost to the hospital | Reason | Policy | Source |
| Not given | 2026-04-30 | 70426548 | RX5518882 | fam-trastuzumab deruxtecan-nxki (Enhertu) inj | 65597-406-01 | 4 vials (370 mg bag + 30 mg left) | 400 | 4 | 2702.9 | 10811.6 | Prepared but not given (new cough, SpO2 91%). No other patient on the drug that day. Bag wasted. | 1.1 | eMAR, return log |
| Pharmacy loss | 2026-04-29 | 70426451 | RX5518742 | pembrolizumab (Keytruda) inj | 0006-3026-02 | 4 vials (400 mg bag) | 400 | 4 | 5912.4 | 23649.6 | Rejected at final check, mixed in the wrong bag. Remade; the remade bag is charged. | 1.1 | P88454, return log |
| Failed product | 2026-04-28 | 70426290 | RX5518588 | pegfilgrastim (Neulasta Onpro) on-body kit | 55513-192-01 | 1 kit | 12 | 1 | 6231 | 6231 | On-body injector failed, dose not delivered. Replacement kit requested from the manufacturer (RMA 88-20417). | 1.1, 2.2 | eMAR, NC-26-0409 |
| Pharmacy loss | 2026-04-30 |   |   | paclitaxel protein-bound (Abraxane) inj | 68817-134-50 | 1 vial | 100 | 1 | 1212.6 | 1212.6 | Dropped at the carousel, broken. | 1.1 | Return log |
| No record found | 2026-04-28 |   |   | ferric carboxymaltose (Injectafer) inj | 0517-0650-01 | 1 vial (750 mg) | 750 | 1 | 1148.9 | 1148.9 | Vial usage report shows 2 pulled on 4/28. One is traced (V2604164, 70426377). No preparation, dose, return or waste is recorded for the other. | 1.1 | Vial usage report |
| Discard over the limit | 2026-04-30 | 70426586 | RX5518903 | bevacizumab-awwb (Mvasi) inj | 55513-207-01 | 200 mg | 20 | 0.5 | 1648 | 824 | 290 mg left from 2 x 400 mg. 400 + 100 + 100 was on the shelf and would have left 90 mg. Only 90 mg is charged. | 3.4 | P88462, vial usage report |
| Discard over the limit | 2026-04-30 | 70426614 | RX5518924 | paclitaxel protein-bound (Abraxane) inj | 68817-134-50 | 10 mg | 10 | 0.1 | 1212.6 | 121.26 | 25 mg left after vials were shared. Two new vials would have left 15 mg. Only 15 mg is charged. | 3.4 | P88464 |
| Pharmacy loss | 2026-05-02 | 70426909 | RX5519372 | trastuzumab-anns (Kanjinti) inj | 55513-132-01 | 100 mg | 10 | 0.2381 | 1512.84 | 360.2 | Left in multi-dose vial V2604284. Refrigerator 5 over temperature, wasted. | 3.1 (multi-dose vial) | Return log |
| SI N discard | 2026-05-01 | 70426856 | RX5519330 | gemcitabine inj | 0409-0182-01 | 400 mg |   | 0.4 | 14.2 | 5.68 | SI N drug is charged for the amount given only. | 3.2 | P88495 |
| Overfill | 2026-04-30 | 70426598 | RX5518917 | mirvetuximab soravtansine-gynx (Elahere) inj | 72903-853-01 | 3 mg |   | 0 | 0 | 0 | Drawn from overfill in four vials. Not part of the labeled content, so not billable. | CMS overfill rule | P88463 |
| No-cost drug | 2026-04-28 | 70426403 | RX5518700 | pembrolizumab (Keytruda) inj | 0006-3026-02 | 2 vials (200 mg) |   | 2 | 0 | 0 | Manufacturer patient assistance, lot PA31077. | 2.2 | NC-26-0401 |
| No-cost drug | 2026-04-30 | 70426635 | RX5518966 | pembrolizumab (Keytruda) inj | 0006-3026-02 | 2 vials (200 mg) |   | 2 | 0 | 0 | Study supply, lot MK-7S2291. | 2.2 | NC-26-0405 |
| No-cost drug | 2026-04-30 | 70426651 | RX5519001 | fam-trastuzumab deruxtecan-nxki (Enhertu) inj | 65597-406-01 | 3 vials (300 mg) |   | 3 | 0 | 0 | White bag, lot EN40817. The fourth vial was hospital stock and is charged. | 2.2 | NC-26-0398 |
| Reissued | 2026-04-28 | 70426264 | RX5518525 | pembrolizumab (Keytruda) inj | 0006-3026-02 | 2 vials (200 mg bag) |   | 0 | 5912.4 | 0 | Dose held for high liver enzymes. Bag came back intact and was given to 70426364, where it is charged. | 1.1 | Return log |
| Stock loss, never dispensed | 2026-04-27 |   |   | palonosetron inj | 55150-0187-5 | 3 vials |   | 3 | 12.9 | 38.7 | Expired 04/26. Reverse distributor bin. | 1.1 | Return log |
| Stock loss, never dispensed | 2026-05-01 |   |   | carboplatin inj | 61703-339-50 | 1 vial (450 mg) |   | 1 | 31.5 | 31.5 | Cracked stopper, wasted. | 1.1 | Return log |
| Not chargeable | 04/27-05/02 |   | PROTOCOL | sodium chloride 0.9% flush |   | 148 syringes |   |   |   |   | Sodium chloride 0.9% flush, 10 mL. | 2.1 | ADC |
| Not chargeable | 04/27-05/02 |   | PROTOCOL | heparin lock flush |   | 22 syringes |   |   |   |   | Heparin lock flush 100 units/mL, 5 mL. | 2.1 | ADC |
| Not chargeable | 04/27-05/02 |   |   | diluent bags |   | 90 bags |   |   |   |   | Diluent bags used for preparations, including the rejected and wasted bags. | 2.1 | Prep log, PH-22 |
| Total |   |   |   |   |   |   |   |   |   | 44435 |   |   |   |

**Sheet: Vial count**

| Vial count, SI K drugs, hospital stock |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pulled = vial usage report. Each vial is counted once, by where it went. The Vial list tab has every vial. Pulled and traced also match day by day, except the Injectafer vial on 4/28. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| NDC | Item | Package | Opening 4/27 | Received | Pulled | Closing 5/2 | Given, charge on account or in batch | Given, charge held (no Zirabev code) | No administration record, charge held | Prepared, not given, wasted | Rejected at final check | Failed on patient | Broken | No record found | Total accounted for |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 26 | 19 | 30 | 15 | 26 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 30 |
| 55513-206-01 | bevacizumab-awwb (Mvasi) inj | 100 mg/4 mL | 0 | 24 | 3 | 21 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| 55513-207-01 | bevacizumab-awwb (Mvasi) inj | 400 mg/16 mL | 10 | 10 | 10 | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| 0069-0315-01 | bevacizumab-bvzr (Zirabev) inj | 100 mg/4 mL | 0 | 20 | 3 | 17 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| 0069-0342-01 | bevacizumab-bvzr (Zirabev) inj | 400 mg/16 mL | 0 | 16 | 6 | 10 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| 55513-141-01 | trastuzumab-anns (Kanjinti) inj | 150 mg powder vial | 16 | 9 | 12 | 13 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 |
| 55513-132-01 | trastuzumab-anns (Kanjinti) inj | 420 mg powder vial w/ BWFI | 7 | 4 | 5 | 6 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| 50242-145-01 | pertuzumab (Perjeta) inj | 420 mg/14 mL | 13 | 9 | 9 | 13 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 |
| 50242-088-01 | ado-trastuzumab emtansine (Kadcyla) inj | 100 mg powder vial | 8 | 7 | 7 | 8 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 |
| 50242-087-01 | ado-trastuzumab emtansine (Kadcyla) inj | 160 mg powder vial | 5 | 6 | 2 | 9 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| 65597-406-01 | fam-trastuzumab deruxtecan-nxki (Enhertu) inj | 100 mg powder vial | 16 | 8 | 13 | 11 | 9 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 13 |
| 72903-853-01 | mirvetuximab soravtansine-gynx (Elahere) inj | 100 mg/20 mL | 18 | 12 | 12 | 18 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 |
| 47335-049-40 | doxorubicin HCl liposome inj | 20 mg/10 mL | 8 | 5 | 6 | 7 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| 47335-050-40 | doxorubicin HCl liposome inj | 50 mg/25 mL | 10 | 6 | 2 | 14 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| 68817-134-50 | paclitaxel protein-bound (Abraxane) inj | 100 mg powder vial | 12 | 12 | 12 | 12 | 11 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 12 |
| 0517-0650-01 | ferric carboxymaltose (Injectafer) inj | 750 mg/15 mL | 13 | 9 | 8 | 14 | 6 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 8 |
| 73594-9310-1 | ferric derisomaltose (Monoferric) inj | 1,000 mg/10 mL | 4 | 3 | 1 | 6 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 55513-710-01 | denosumab (Prolia) syringe | 60 mg/mL | 6 | 6 | 3 | 9 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| 55513-730-01 | denosumab (Xgeva) inj | 120 mg/1.7 mL | 10 | 3 | 1 | 12 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 55513-192-01 | pegfilgrastim (Neulasta Onpro) on-body kit | 6 mg/0.6 mL kit | 8 | 7 | 4 | 11 | 3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 4 |
| 67457-833-06 | pegfilgrastim-jmdb (Fulphila) syringe | 6 mg/0.6 mL | 6 | 6 | 2 | 10 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| 50242-041-64 | alteplase (Cathflo Activase) inj | 2 mg powder vial | 6 | 6 | 3 | 9 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| Total |   |   | 202 | 207 | 154 | 255 | 133 | 9 | 1 | 4 | 4 | 1 | 1 | 1 | 154 |
| Unit check: billing units in the vials pulled against units charged |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HCPCS | Drug |   |   |   | Units pulled |   | Charged (posted + batch) | On hold | Not charged | Difference |   |   |   |   |   |
| J9271 | pembrolizumab (Keytruda) inj |   |   |   | 3000 |   | 2600 | 0 | 400 | 0 |   |   |   |   |   |
| Q5107 | bevacizumab-awwb (Mvasi) inj |   |   |   | 430 |   | 410 | 0 | 20 | 0 |   |   |   |   |   |
| Q5118 | bevacizumab-bvzr (Zirabev) inj |   |   |   | 270 |   | 0 | 270 | 0 | 0 |   |   |   |   |   |
| Q5117 | trastuzumab-anns (Kanjinti) inj |   |   |   | 390 |   | 380 | 0 | 10 | 0 |   |   |   |   |   |
| J9306 | pertuzumab (Perjeta) inj |   |   |   | 3780 |   | 3780 | 0 | 0 | 0 |   |   |   |   |   |
| J9354 | ado-trastuzumab emtansine (Kadcyla) inj |   |   |   | 1020 |   | 1020 | 0 | 0 | 0 |   |   |   |   |   |
| J9358 | fam-trastuzumab deruxtecan-nxki (Enhertu) inj |   |   |   | 1300 |   | 900 | 0 | 400 | 0 |   |   |   |   |   |
| J9063 | mirvetuximab soravtansine-gynx (Elahere) inj |   |   |   | 1200 |   | 1200 | 0 | 0 | 0 |   |   |   |   |   |
| Q2050 | doxorubicin HCl liposome inj |   |   |   | 22 |   | 22 | 0 | 0 | 0 |   |   |   |   |   |
| J9264 | paclitaxel protein-bound (Abraxane) inj |   |   |   | 1200 |   | 1090 | 0 | 110 | 0 |   |   |   |   |   |
| J1439 | ferric carboxymaltose (Injectafer) inj |   |   |   | 6000 |   | 4500 | 750 | 750 | 0 |   |   |   |   |   |
| J1437 | ferric derisomaltose (Monoferric) inj |   |   |   | 100 |   | 100 | 0 | 0 | 0 |   |   |   |   |   |
| J0897 | denosumab (Prolia) syringe |   |   |   | 180 |   | 180 | 0 | 0 | 0 |   |   |   |   |   |
| J0897 | denosumab (Xgeva) inj |   |   |   | 120 |   | 120 | 0 | 0 | 0 |   |   |   |   |   |
| J2506 | pegfilgrastim (Neulasta Onpro) on-body kit |   |   |   | 48 |   | 36 | 0 | 12 | 0 |   |   |   |   |   |
| Q5108 | pegfilgrastim-jmdb (Fulphila) syringe |   |   |   | 24 |   | 24 | 0 | 0 | 0 |   |   |   |   |   |
| J2997 | alteplase (Cathflo Activase) inj |   |   |   | 6 |   | 6 | 0 | 0 | 0 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Vial list**

| Every hospital-owned SI K vial, syringe and kit pulled 4/27 to 5/2 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Infusion vials carry the vial ID from the prep log or PH-22. Items dispensed from the cabinet carry the ADC transaction number. |   |   |   |   |   |   |   |   |   |
| NDC | Item | Package | Pulled | Vial ID or ADC no. | Lot | Used for (amount, order, account) | Left over | Destination | Note |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-27 | V2604106 | NH48467 | 100 mg RX5518217 70426141 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-27 | V2604107 | NH48467 | 100 mg RX5518217 70426141 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-28 | V2604138 | NH48467 | 100 mg RX5518504 70426254 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-28 | V2604139 | XH59228 | 100 mg RX5518504 70426254 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-28 | V2604140 | NH48467 | 100 mg RX5518644 70426364 |   | Given, charge on account or in batch | Prepared for 70426264 (RX5518525), returned intact, reissued |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-28 | V2604141 | NH48467 | 100 mg RX5518644 70426364 |   | Given, charge on account or in batch | Prepared for 70426264 (RX5518525), returned intact, reissued |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-28 | V2604158 | XH59228 | 100 mg RX5518623 70426337 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-28 | V2604159 | NH48467 | 100 mg RX5518623 70426337 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-28 | V2604160 | NH48467 | 100 mg RX5518623 70426337 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-28 | V2604161 | NH48467 | 100 mg RX5518623 70426337 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-29 | V2604172 | NH48467 | 100 mg RX5518721 70426421 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-29 | V2604173 | NH48467 | 100 mg RX5518721 70426421 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-29 | V2604175 | NH48467 | 100 mg RX5518742 70426451 |   | Rejected at final check |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-29 | V2604176 | XH59228 | 100 mg RX5518742 70426451 |   | Rejected at final check |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-29 | V2604177 | XH59228 | 100 mg RX5518742 70426451 |   | Rejected at final check |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-29 | V2604178 | NH48467 | 100 mg RX5518742 70426451 |   | Rejected at final check |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-29 | V2604179 | NH48467 | 100 mg RX5518742 70426451 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-29 | V2604180 | XH59228 | 100 mg RX5518742 70426451 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-29 | V2604181 | XH59228 | 100 mg RX5518742 70426451 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-29 | V2604182 | NH48467 | 100 mg RX5518742 70426451 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-29 | V2604184 | NH48467 | 100 mg RX5518756 70426469 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-29 | V2604185 | NH48467 | 100 mg RX5518756 70426469 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-30 | V2604243 | NH48467 | 100 mg RX5519155 70426707 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-04-30 | V2604244 | NH48467 | 100 mg RX5519155 70426707 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-05-01 | V2604257 | NH48467 | 100 mg RX5519218 70426767 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-05-01 | V2604258 | NH48467 | 100 mg RX5519218 70426767 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-05-01 | V2604259 | NH48467 | 100 mg RX5519218 70426767 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-05-01 | V2604260 | XH59228 | 100 mg RX5519218 70426767 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-05-02 | V2604282 | NH48467 | 100 mg RX5519365 70426898 |   | Given, charge on account or in batch |   |
| 0006-3026-02 | pembrolizumab (Keytruda) inj | 100 mg/4 mL | 2026-05-02 | V2604283 | XH59228 | 100 mg RX5519365 70426898 |   | Given, charge on account or in batch |   |
| 55513-206-01 | bevacizumab-awwb (Mvasi) inj | 100 mg/4 mL | 2026-04-29 | V2604195 | LK45188 | 100 mg RX5518819 70426514 |   | Given, charge on account or in batch |   |
| 55513-206-01 | bevacizumab-awwb (Mvasi) inj | 100 mg/4 mL | 2026-04-29 | V2604196 | EM77120 | 100 mg RX5518819 70426514 |   | Given, charge on account or in batch |   |
| 55513-206-01 | bevacizumab-awwb (Mvasi) inj | 100 mg/4 mL | 2026-04-29 | V2604197 | EM77120 | 75 mg RX5518819 70426514 | 25 mg discarded | Given, charge on account or in batch |   |
| 55513-207-01 | bevacizumab-awwb (Mvasi) inj | 400 mg/16 mL | 2026-04-27 | V2604101 | RL82094 | 400 mg RX5518203 70426115 |   | Given, charge on account or in batch |   |
| 55513-207-01 | bevacizumab-awwb (Mvasi) inj | 400 mg/16 mL | 2026-04-27 | V2604102 | RL82094 | 400 mg RX5518203 70426115 |   | Given, charge on account or in batch |   |
| 55513-207-01 | bevacizumab-awwb (Mvasi) inj | 400 mg/16 mL | 2026-04-27 | V2604103 | FK24112 | 100 mg RX5518203 70426115; 250 mg RX5518210 70426127 | 50 mg discarded | Given, charge on account or in batch |   |
| 55513-207-01 | bevacizumab-awwb (Mvasi) inj | 400 mg/16 mL | 2026-04-27 | V2604104 | FK24112 | 400 mg RX5518210 70426127 |   | Given, charge on account or in batch |   |
| 55513-207-01 | bevacizumab-awwb (Mvasi) inj | 400 mg/16 mL | 2026-04-27 | V2604105 | RL82094 | 400 mg RX5518210 70426127 |   | Given, charge on account or in batch |   |
| 55513-207-01 | bevacizumab-awwb (Mvasi) inj | 400 mg/16 mL | 2026-04-28 | V2604143 | RL82094 | 400 mg RX5518532 70426280 |   | Given, charge on account or in batch |   |
| 55513-207-01 | bevacizumab-awwb (Mvasi) inj | 400 mg/16 mL | 2026-04-28 | V2604144 | FK24112 | 80 mg RX5518532 70426280 | 320 mg discarded | Given, charge on account or in batch |   |
| 55513-207-01 | bevacizumab-awwb (Mvasi) inj | 400 mg/16 mL | 2026-04-29 | V2604194 | RL82094 | 400 mg RX5518819 70426514 |   | Given, charge on account or in batch |   |
| 55513-207-01 | bevacizumab-awwb (Mvasi) inj | 400 mg/16 mL | 2026-04-30 | V2604213 | RL82094 | 400 mg RX5518903 70426586 |   | Given, charge on account or in batch |   |
| 55513-207-01 | bevacizumab-awwb (Mvasi) inj | 400 mg/16 mL | 2026-04-30 | V2604214 | FK24112 | 110 mg RX5518903 70426586 | 290 mg discarded | Given, charge on account or in batch | 200 mg of the leftover is over the 3.4 limit |
| 0069-0315-01 | bevacizumab-bvzr (Zirabev) inj | 100 mg/4 mL | 2026-05-02 | V2604279 | PM71701 | 100 mg RX5519358 70426887 |   | Given, charge held (no Zirabev code) |   |
| 0069-0315-01 | bevacizumab-bvzr (Zirabev) inj | 100 mg/4 mL | 2026-05-02 | V2604280 | XE33935 | 100 mg RX5519358 70426887 |   | Given, charge held (no Zirabev code) |   |
| 0069-0315-01 | bevacizumab-bvzr (Zirabev) inj | 100 mg/4 mL | 2026-05-02 | V2604281 | PM71701 | 45 mg RX5519358 70426887 | 55 mg discarded | Given, charge held (no Zirabev code) |   |
| 0069-0342-01 | bevacizumab-bvzr (Zirabev) inj | 400 mg/16 mL | 2026-04-30 | V2604245 | CW86315 | 400 mg RX5519162 70426721 |   | Given, charge held (no Zirabev code) |   |
| 0069-0342-01 | bevacizumab-bvzr (Zirabev) inj | 400 mg/16 mL | 2026-04-30 | V2604246 | DM68995 | 400 mg RX5519162 70426721 |   | Given, charge held (no Zirabev code) |   |
| 0069-0342-01 | bevacizumab-bvzr (Zirabev) inj | 400 mg/16 mL | 2026-05-01 | V2604254 | DM68995 | 400 mg RX5519211 70426754 |   | Given, charge held (no Zirabev code) |   |
| 0069-0342-01 | bevacizumab-bvzr (Zirabev) inj | 400 mg/16 mL | 2026-05-01 | V2604255 | DM68995 | 400 mg RX5519211 70426754 |   | Given, charge held (no Zirabev code) |   |
| 0069-0342-01 | bevacizumab-bvzr (Zirabev) inj | 400 mg/16 mL | 2026-05-01 | V2604256 | CW86315 | 330 mg RX5519211 70426754 | 70 mg discarded | Given, charge held (no Zirabev code) |   |
| 0069-0342-01 | bevacizumab-bvzr (Zirabev) inj | 400 mg/16 mL | 2026-05-02 | V2604278 | DM68995 | 400 mg RX5519358 70426887 |   | Given, charge held (no Zirabev code) |   |
| 55513-141-01 | trastuzumab-anns (Kanjinti) inj | 150 mg powder vial | 2026-04-27 | V2604127 | RG23450 | 150 mg RX5518406 70426201 |   | Given, charge on account or in batch |   |
| 55513-141-01 | trastuzumab-anns (Kanjinti) inj | 150 mg powder vial | 2026-04-27 | V2604128 | RG23450 | 150 mg RX5518406 70426201 |   | Given, charge on account or in batch |   |
| 55513-141-01 | trastuzumab-anns (Kanjinti) inj | 150 mg powder vial | 2026-04-27 | V2604129 | RG23450 | 90 mg RX5518406 70426201 | 60 mg discarded | Given, charge on account or in batch |   |
| 55513-141-01 | trastuzumab-anns (Kanjinti) inj | 150 mg powder vial | 2026-04-28 | V2604166 | PP99352 | 150 mg RX5518693 70426388 |   | Given, charge on account or in batch |   |
| 55513-141-01 | trastuzumab-anns (Kanjinti) inj | 150 mg powder vial | 2026-04-28 | V2604167 | RG23450 | 150 mg RX5518693 70426388 |   | Given, charge on account or in batch |   |

… (97 more rows in the original file)

**Sheet: Posted check**

| Donald's 26 posted lines |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A reversed line gets a C row in the batch that matches it on code, modifier, quantity and price. Posted lines that are right stay as they are. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Transaction | Account | Date of service | Charge code | Description | HCPCS | Mod | Qty | Unit price | Amount posted | Keep or reverse | Order | Reversed amount | What was wrong |
| 30077412 | 70426115 | 2026-04-27 | 63605107 | bevacizumab-awwb (Mvasi) inj | Q5107 |   | 90 | 185.4 | 16686 | Reverse | RX5518203 | -16686 | Leftover was used for the next patient, so nothing was discarded. Needs JZ. |
| 30077415 | 70426115 | 2026-04-27 | 63605107 | bevacizumab-awwb (Mvasi) inj | Q5107 | JW | 30 | 185.4 | 5562 | Reverse | RX5518203 | -5562 | No discard on this dose. Drug went to RX5518210. |
| 30077418 | 70426141 | 2026-04-27 | 63609271 | pembrolizumab (Keytruda) inj | J9271 |   | 200 | 153.72 | 30744 | Reverse | RX5518217 | -30744 | JZ missing. |
| 30077421 | 70426179 | 2026-04-27 | 63601439 | ferric carboxymaltose (Injectafer) inj | J1439 | JZ | 750 | 4.9 | 3675 | Keep | RX5518343 | 0 |   |
| 30077424 | 70426182 | 2026-04-27 | 63600897 | denosumab (Prolia) syringe | J0897 | JZ | 60 | 89.81 | 5388.6 | Keep | RX5518350 | 0 |   |
| 30077427 | 70426185 | 2026-04-27 | 63609358 | fam-trastuzumab deruxtecan-nxki (Enhertu) inj | J9358 |   | 400 | 86.49 | 34596 | Keep | RX5518371 | 0 |   |
| 30077430 | 70426191 | 2026-04-27 | 63603489 | zoledronic acid inj | J3489 |   | 1 | 42.9 | 42.9 | Reverse | RX5518378 | -42.9 | 1 unit posted, 4 mg given. |
| 30077433 | 70426201 | 2026-04-27 | 63609306 | pertuzumab (Perjeta) inj | J9306 |   | 420 | 39.11 | 16426.2 | Keep | RX5518399 | 0 |   |
| 30077436 | 70426201 | 2026-04-27 | 63605117 | trastuzumab-anns (Kanjinti) inj | Q5117 |   | 45 | 115.26 | 5186.7 | Keep | RX5518406 | 0 |   |
| 30077439 | 70426213 | 2026-04-27 | 63602997 | alteplase (Cathflo Activase) inj | J2997 | JZ | 2 | 441.9 | 883.8 | Keep | RX5518413 | 0 |   |
| 30077442 | 70426226 | 2026-04-27 | 63609354 | ado-trastuzumab emtansine (Kadcyla) inj | J9354 | JZ | 260 | 96.26 | 25027.6 | Reverse | RX5518420 | -25027.6 | 15 mg discarded. Needs 245 + 15 JW, not 260 JZ. |
| 30077445 | 70426179 | 2026-04-27 | 63601439 | ferric carboxymaltose (Injectafer) inj | J1439 | JZ | 750 | 4.9 | 3675 | Reverse | RX5518343 | -3675 | Second posting of 30077421. |
| 30077448 | 70426280 | 2026-04-28 | 63605107 | bevacizumab-awwb (Mvasi) inj | Q5107 |   | 48 | 185.4 | 8899.2 | Keep | RX5518532 | 0 |   |
| 30077451 | 70426280 | 2026-04-28 | 63605107 | bevacizumab-awwb (Mvasi) inj | Q5107 | JW | 32 | 185.4 | 5932.8 | Keep | RX5518532 | 0 |   |
| 30077454 | 70426290 | 2026-04-28 | 63602506 | pegfilgrastim (Neulasta Onpro) on-body kit | J2506 | JZ | 24 | 1350.05 | 32401.2 | Reverse | RX5518588 | -32401.2 | Second kit posted; the first failed and delivered no dose. |
| 30077457 | 70426388 | 2026-04-28 | 63609355 | trastuzumab (Herceptin) inj | J9355 |   | 39 | 343.2 | 13384.8 | Reverse | RX5518693 | -13384.8 | Kanjinti was given, not Herceptin. |
| 30077460 | 70426388 | 2026-04-28 | 63609355 | trastuzumab (Herceptin) inj | J9355 | JW | 6 | 343.2 | 2059.2 | Reverse | RX5518693 | -2059.2 | Kanjinti was given, not Herceptin. |
| 30077463 | 70426406 | 2026-04-29 | 63600897 | denosumab (Prolia) syringe | J0897 |   | 60 | 89.81 | 5388.6 | Keep | RX5518707 | 0 |   |
| 30077466 | 70426421 | 2026-04-29 | 63609271 | pembrolizumab (Keytruda) inj | J9271 | JZ | 200 | 153.72 | 30744 | Keep | RX5518721 | 0 |   |
| 30077469 | 70426428 | 2026-04-29 | 63603489 | zoledronic acid inj | J3489 |   | 4 | 42.9 | 171.6 | Keep | RX5518728 | 0 |   |
| 30077472 | 70426526 | 2026-04-29 | 63605108 | pegfilgrastim-jmdb (Fulphila) syringe | Q5108 | JZ | 12 | 522.67 | 6272.04 | Keep | RX5518840 | 0 |   |
| 30077475 | 70426548 | 2026-04-30 | 63609358 | fam-trastuzumab deruxtecan-nxki (Enhertu) inj | J9358 |   | 370 | 86.49 | 32001.3 | Reverse | RX5518882 | -32001.3 | Dose not given. |
| 30077478 | 70426548 | 2026-04-30 | 63609358 | fam-trastuzumab deruxtecan-nxki (Enhertu) inj | J9358 | JW | 30 | 86.49 | 2594.7 | Reverse | RX5518882 | -2594.7 | Dose not given. |
| 30077481 | 70426707 | 2026-04-30 | 63609271 | pembrolizumab (Keytruda) inj | J9271 | JZ | 200 | 153.72 | 30744 | Keep | RX5519155 | 0 |   |
| 30077484 | 70426721 | 2026-04-30 | 63605107 | bevacizumab-awwb (Mvasi) inj | Q5107 | JZ | 80 | 185.4 | 14832 | Reverse | RX5519162 | -14832 | Zirabev was given, not Mvasi. Correct charge is on hold. |
| 30077487 | 70426725 | 2026-05-01 | 63609306 | pertuzumab (Perjeta) inj | J9306 | JZ | 420 | 39.11 | 16426.2 | Reverse | RX5519176 | -16426.2 | Old price. Given 5/1 at 40.29. |
| Total |   |   |   |   |   |   |   |   | 349745 |   |   | -195437 |   |

**Sheet: Account totals**

| All 83 Infusion Center accounts |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Drug charges only. |   |   |   |   |   |   |   |   |   |
| Account | Date of service | Primary payer | Posted now | Batch credits (C) | Batch debits (D) | On account after load | Still on hold | Bill hold | Why |
| 70426115 | 2026-04-27 | Medicare Part B (traditional) | 22248 | -22248 | 16686 | 16686 | 0 | OK to release |   |
| 70426127 | 2026-04-27 | Pelican Senior Advantage (Medicare Advantage) | 0 | 0 | 20394 | 20394 | 0 | OK to release |   |
| 70426141 | 2026-04-27 | Medicare Part B (traditional) | 30744 | -30744 | 30744 | 30744 | 0 | OK to release |   |
| 70426147 | 2026-04-27 | Gulf South PPO (commercial) | 0 | 0 | 55782.1 | 55782.1 | 0 | OK to release |   |
| 70426159 | 2026-04-27 | Medicare Part B (traditional) | 0 | 0 | 736.95 | 736.95 | 0 | OK to release | Admitted 5/2 (70426910), but this visit (4/27) is outside the 3-day window |
| 70426162 | 2026-04-27 | Healthy Louisiana - Bayou Community Health Plan | 0 | 0 | 57.84 | 57.84 | 0 | OK to release |   |
| 70426179 | 2026-04-27 | Healthy Louisiana - Bayou Community Health Plan | 7350 | -3675 | 0 | 3675 | 0 | OK to release |   |
| 70426182 | 2026-04-27 | Medicare Part B (traditional) | 5388.6 | 0 | 0 | 5388.6 | 0 | OK to release |   |
| 70426185 | 2026-04-27 | Magnolia Mutual HMO (commercial) | 34596 | 0 | 90 | 34686 | 0 | OK to release |   |
| 70426191 | 2026-04-27 | Medicare Part B (traditional) | 42.9 | -42.9 | 171.6 | 171.6 | 0 | OK to release |   |
| 70426195 | 2026-04-27 | Healthy Louisiana - Bayou Community Health Plan | 0 | 0 | 486.9 | 486.9 | 0 | OK to release |   |
| 70426201 | 2026-04-27 | Gulf South PPO (commercial) | 21612.9 | 0 | 3 | 21615.9 | 0 | OK to release |   |
| 70426213 | 2026-04-27 | Medicare Part B (traditional) | 883.8 | 0 | 0 | 883.8 | 0 | OK to release |   |
| 70426226 | 2026-04-27 | Pelican Senior Advantage (Medicare Advantage) | 25027.6 | -25027.6 | 25027.6 | 25027.6 | 0 | OK to release |   |
| 70426233 | 2026-04-27 | Medicare Part B (traditional) | 0 | 0 | 436 | 436 | 0 | OK to release |   |
| 70426238 | 2026-04-27 | Magnolia Mutual HMO (commercial) | 0 | 0 | 736.7 | 736.7 | 0 | OK to release |   |
| 70426254 | 2026-04-28 | Medicare Part B (traditional) | 0 | 0 | 31480.7 | 31480.7 | 0 | Keep on hold | Admitted 4/30 (account 70426709). Review under the Medicare 3-day payment window |
| 70426264 | 2026-04-28 | Medicare Part B (traditional) | 0 | 0 | 0 | 0 | 0 | OK to release | No drug charges: dose held |
| 70426280 | 2026-04-28 | Medicare Part B (traditional) | 14832 | 0 | 0 | 14832 | 0 | OK to release |   |
| 70426290 | 2026-04-28 | Medicare Part B (traditional) | 32401.2 | -32401.2 | 37107.4 | 37107.4 | 0 | OK to release |   |
| 70426296 | 2026-04-28 | Healthy Louisiana - Bayou Community Health Plan | 0 | 0 | 7760 | 7760 | 0 | OK to release |   |
| 70426308 | 2026-04-28 | Gulf South PPO (commercial) | 0 | 0 | 69816 | 69816 | 0 | OK to release |   |
| 70426322 | 2026-04-28 | Medicare Part B (traditional) | 0 | 0 | 7831.2 | 7831.2 | 0 | OK to release |   |
| 70426326 | 2026-04-28 | Healthy Louisiana - Bayou Community Health Plan | 0 | 0 | 436 | 436 | 0 | OK to release |   |
| 70426337 | 2026-04-28 | Pelican Senior Advantage (Medicare Advantage) | 0 | 0 | 61488 | 61488 | 0 | OK to release |   |
| 70426353 | 2026-04-28 | Medicare Part B (traditional) | 0 | 0 | 2822.4 | 2822.4 | 0 | OK to release |   |
| 70426364 | 2026-04-28 | Magnolia Mutual HMO (commercial) | 0 | 0 | 30744 | 30744 | 0 | OK to release |   |
| 70426371 | 2026-04-28 | Healthy Louisiana - Bayou Community Health Plan | 0 | 0 | 57.84 | 57.84 | 0 | OK to release |   |
| 70426377 | 2026-04-28 | Magnolia Mutual HMO (commercial) | 0 | 0 | 3675 | 3675 | 0 | OK to release |   |
| 70426388 | 2026-04-28 | Medicare Part B (traditional) | 15444 | -15444 | 21615.9 | 21615.9 | 0 | OK to release |   |
| 70426403 | 2026-04-28 | Self-pay | 0 | 0 | 0 | 0 | 0 | OK to release | No drug charges: patient-assistance drug |
| 70426406 | 2026-04-29 | Gulf South PPO (commercial) | 5388.6 | 0 | 0 | 5388.6 | 0 | OK to release |   |
| 70426417 | 2026-04-29 | Healthy Louisiana - Bayou Community Health Plan | 0 | 0 | 3675 | 3675 | 0 | OK to release |   |
| 70426421 | 2026-04-29 | Pelican Senior Advantage (Medicare Advantage) | 30744 | 0 | 0 | 30744 | 0 | OK to release |   |
| 70426428 | 2026-04-29 | Medicare Part B (traditional) | 171.6 | 0 | 0 | 171.6 | 0 | OK to release |   |
| 70426443 | 2026-04-29 | Healthy Louisiana - Bayou Community Health Plan | 0 | 0 | 486.9 | 486.9 | 0 | OK to release |   |
| 70426451 | 2026-04-29 | Medicare Part B (traditional) | 0 | 0 | 61488 | 61488 | 0 | OK to release |   |
| 70426456 | 2026-04-29 | Medicare Part B (traditional) | 0 | 0 | 3675 | 3675 | 0 | OK to release |   |
| 70426469 | 2026-04-29 | Pelican Senior Advantage (Medicare Advantage) | 0 | 0 | 30744 | 30744 | 0 | OK to release |   |
| 70426483 | 2026-04-29 | Medicare Part B (traditional) | 0 | 0 | 25027.6 | 25027.6 | 0 | OK to release |   |
| 70426488 | 2026-04-29 | Healthy Louisiana - Bayou Community Health Plan | 0 | 0 | 436 | 436 | 0 | OK to release |   |
| 70426505 | 2026-04-29 | Magnolia Mutual HMO (commercial) | 0 | 0 | 770.45 | 770.45 | 0 | OK to release |   |
| 70426514 | 2026-04-29 | Medicare Part B (traditional) | 0 | 0 | 12978 | 12978 | 0 | OK to release |   |
| 70426518 | 2026-04-29 | Gulf South PPO (commercial) | 0 | 0 | 20921.3 | 20921.3 | 0 | OK to release |   |
| 70426526 | 2026-04-29 | Medicare Part B (traditional) | 6272.04 | 0 | 0 | 6272.04 | 0 | OK to release |   |
| 70426535 | 2026-04-29 | Medicare Part B (traditional) | 0 | 0 | 19252 | 19252 | 0 | OK to release |   |
| 70426542 | 2026-04-29 | Gulf South PPO (commercial) | 0 | 0 | 3223.8 | 3223.8 | 0 | OK to release |   |
| 70426548 | 2026-04-30 | Medicare Part B (traditional) | 34596 | -34596 | 90 | 90 | 0 | OK to release | Enhertu not given. Premeds only |
| 70426559 | 2026-04-30 | Gulf South PPO (commercial) | 0 | 0 | 8342 | 8342 | 0 | OK to release |   |
| 70426571 | 2026-04-30 | Medicare Part B (traditional) | 0 | 0 | 6790 | 6790 | 0 | OK to release |   |
| 70426586 | 2026-04-30 | Medicare Part B (traditional) | 0 | 0 | 11124 | 11124 | 0 | OK to release |   |
| 70426598 | 2026-04-30 | Medicare Part B (traditional) | 0 | 0 | 69828.6 | 69828.6 | 0 | OK to release |   |
| 70426614 | 2026-04-30 | Healthy Louisiana - Bayou Community Health Plan | 0 | 0 | 7760 | 7760 | 0 | OK to release |   |
| 70426631 | 2026-04-30 | Medicare Part B (traditional) | 0 | 0 | 6272.04 | 6272.04 | 0 | OK to release |   |
| 70426635 | 2026-04-30 | Magnolia Mutual HMO (commercial) | 0 | 0 | 724.2 | 724.2 | 0 | OK to release |   |
| 70426651 | 2026-04-30 | Gulf South PPO (commercial) | 0 | 0 | 8739 | 8739 | 0 | OK to release |   |
| 70426668 | 2026-04-30 | Healthy Louisiana - Bayou Community Health Plan | 0 | 0 | 3675 | 3675 | 0 | OK to release |   |

… (27 more rows in the original file)

## RXINF\_20260505\_01.csv

[Open the file](output/RXINF_20260505_01.csv) · CSV table, 14 KB

| SEQ | TXN\_TYPE | ACCT\_NO | SVC\_DATE | CHG\_CODE | HCPCS | MOD1 | QTY | UNIT\_PRICE | EXT\_AMT | NDC11 | ORDER\_REF | ORIG\_TXN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | C | 70426115 | 20260427 | 63605107 | Q5107 |   | 90 | 185.40 | -16686.00 | 55513020701 | RX5518203 | 30077412 |
| 2 | C | 70426115 | 20260427 | 63605107 | Q5107 | JW | 30 | 185.40 | -5562.00 | 55513020701 | RX5518203 | 30077415 |
| 3 | D | 70426115 | 20260427 | 63605107 | Q5107 | JZ | 90 | 185.40 | 16686.00 | 55513020701 | RX5518203 |   |
| 4 | D | 70426127 | 20260427 | 63605107 | Q5107 |   | 105 | 185.40 | 19467.00 | 55513020701 | RX5518210 |   |
| 5 | D | 70426127 | 20260427 | 63605107 | Q5107 | JW | 5 | 185.40 | 927.00 | 55513020701 | RX5518210 |   |
| 6 | C | 70426141 | 20260427 | 63609271 | J9271 |   | 200 | 153.72 | -30744.00 | 00006302602 | RX5518217 | 30077418 |
| 7 | D | 70426141 | 20260427 | 63609271 | J9271 | JZ | 200 | 153.72 | 30744.00 | 00006302602 | RX5518217 |   |
| 8 | D | 70426147 | 20260427 | 63602469 | J2469 |   | 10 | 7.74 | 77.40 | 55150018705 | RX5518224 |   |
| 9 | D | 70426147 | 20260427 | 63601100 | J1100 |   | 10 | 1.26 | 12.60 | 63323050601 | RX5518231 |   |
| 10 | D | 70426147 | 20260427 | 63601453 | J1453 |   | 150 | 0.99 | 148.50 | 00781349795 | RX5518238 |   |
| 11 | D | 70426147 | 20260427 | 63609306 | J9306 |   | 840 | 39.11 | 32852.40 | 50242014501 | RX5518245 |   |
| 12 | D | 70426147 | 20260427 | 63605117 | Q5117 |   | 52 | 115.26 | 5993.52 | 55513013201 | RX5518252 |   |
| 13 | D | 70426147 | 20260427 | 63609171 | J9171 |   | 135 | 1.66 | 224.10 | 00409020120 | RX5518259 |   |
| 14 | D | 70426147 | 20260427 | 63609045 | J9045 |   | 13 | 21.00 | 273.00 | 61703033950 | RX5518266 |   |
| 15 | D | 70426147 | 20260427 | 63602506 | J2506 |   | 12 | 1350.05 | 16200.60 | 55513019201 | RX5518273 |   |
| 16 | D | 70426159 | 20260427 | 63602469 | J2469 |   | 10 | 7.74 | 77.40 | 55150018705 | RX5518280 |   |
| 17 | D | 70426159 | 20260427 | 63601100 | J1100 |   | 20 | 1.26 | 25.20 | 63323050601 | RX5518287 |   |
| 18 | D | 70426159 | 20260427 | 63601200 | J1200 |   | 1 | 8.10 | 8.10 | 00641037625 | RX5518294 |   |
| 19 | D | 70426159 | 20260427 | 63601453 | J1453 |   | 150 | 0.99 | 148.50 | 00781349795 | RX5518301 |   |
| 20 | D | 70426159 | 20260427 | 63609267 | J9267 |   | 315 | 0.85 | 267.75 | 00703476801 | RX5518308 |   |
| 21 | D | 70426159 | 20260427 | 63609045 | J9045 |   | 10 | 21.00 | 210.00 | 61703033950 | RX5518315 |   |
| 22 | D | 70426162 | 20260427 | 25807120 | J7120 |   | 1 | 23.40 | 23.40 | 00338011704 | RX5518322 |   |
| 23 | D | 70426162 | 20260427 | 25807120 | J7120 |   | 1 | 23.40 | 23.40 | 00338011704 | RX5518329 |   |
| 24 | D | 70426162 | 20260427 | 63602405 | J2405 |   | 8 | 1.38 | 11.04 | 00409475503 | RX5518336 |   |
| 25 | C | 70426179 | 20260427 | 63601439 | J1439 | JZ | 750 | 4.90 | -3675.00 | 00517065001 | RX5518343 | 30077445 |
| 26 | D | 70426185 | 20260427 | 63602469 | J2469 |   | 10 | 7.74 | 77.40 | 55150018705 | RX5518357 |   |
| 27 | D | 70426185 | 20260427 | 63601100 | J1100 |   | 10 | 1.26 | 12.60 | 63323050601 | RX5518364 |   |
| 28 | C | 70426191 | 20260427 | 63603489 | J3489 |   | 1 | 42.90 | -42.90 | 25021080166 | RX5518378 | 30077430 |
| 29 | D | 70426191 | 20260427 | 63603489 | J3489 |   | 4 | 42.90 | 171.60 | 25021080166 | RX5518378 |   |
| 30 | D | 70426195 | 20260427 | 63602790 | J2790 |   | 1 | 486.90 | 486.90 | 00562780501 | RX5518385 |   |
| 31 | D | 70426201 | 20260427 | 63700325 |   |   | 2 | 1.50 | 3.00 | 00904677361 | RX5518392 |   |
| 32 | C | 70426226 | 20260427 | 63609354 | J9354 | JZ | 260 | 96.26 | -25027.60 | 50242008701 | RX5518420 | 30077442 |
| 33 | D | 70426226 | 20260427 | 63609354 | J9354 |   | 245 | 96.26 | 23583.70 | 50242008701 | RX5518420 |   |
| 34 | D | 70426226 | 20260427 | 63609354 | J9354 | JW | 15 | 96.26 | 1443.90 | 50242008701 | RX5518420 |   |
| 35 | D | 70426233 | 20260427 | 63601756 | J1756 |   | 200 | 2.18 | 436.00 | 00517234010 | RX5518427 |   |
| 36 | D | 70426238 | 20260427 | 63602469 | J2469 |   | 10 | 7.74 | 77.40 | 55150018705 | RX5518434 |   |
| 37 | D | 70426238 | 20260427 | 63601100 | J1100 |   | 20 | 1.26 | 25.20 | 63323050601 | RX5518441 |   |
| 38 | D | 70426238 | 20260427 | 63601200 | J1200 |   | 1 | 8.10 | 8.10 | 00641037625 | RX5518448 |   |
| 39 | D | 70426238 | 20260427 | 63601453 | J1453 |   | 150 | 0.99 | 148.50 | 00781349795 | RX5518455 |   |
| 40 | D | 70426238 | 20260427 | 63609267 | J9267 |   | 290 | 0.85 | 246.50 | 00703476801 | RX5518462 |   |
| 41 | D | 70426238 | 20260427 | 63609045 | J9045 |   | 11 | 21.00 | 231.00 | 61703033950 | RX5518469 |   |
| 42 | D | 70426254 | 20260428 | 63602469 | J2469 |   | 10 | 7.74 | 77.40 | 55150018705 | RX5518476 |   |
| 43 | D | 70426254 | 20260428 | 63601100 | J1100 |   | 20 | 1.26 | 25.20 | 63323050601 | RX5518483 |   |
| 44 | D | 70426254 | 20260428 | 63601200 | J1200 |   | 1 | 8.10 | 8.10 | 00641037625 | RX5518490 |   |
| 45 | D | 70426254 | 20260428 | 63601453 | J1453 |   | 150 | 0.99 | 148.50 | 00781349795 | RX5518497 |   |
| 46 | D | 70426254 | 20260428 | 63609271 | J9271 | JZ | 200 | 153.72 | 30744.00 | 00006302602 | RX5518504 |   |
| 47 | D | 70426254 | 20260428 | 63609267 | J9267 |   | 290 | 0.85 | 246.50 | 00703476801 | RX5518511 |   |
| 48 | D | 70426254 | 20260428 | 63609045 | J9045 |   | 11 | 21.00 | 231.00 | 61703033950 | RX5518518 |   |
| 49 | C | 70426290 | 20260428 | 63602506 | J2506 | JZ | 24 | 1350.05 | -32401.20 | 55513019201 | RX5518588 | 30077454 |
| 50 | D | 70426290 | 20260428 | 63602469 | J2469 |   | 10 | 7.74 | 77.40 | 55150018705 | RX5518539 |   |
| 51 | D | 70426290 | 20260428 | 63601100 | J1100 |   | 10 | 1.26 | 12.60 | 63323050601 | RX5518546 |   |
| 52 | D | 70426290 | 20260428 | 63601453 | J1453 |   | 150 | 0.99 | 148.50 | 00781349795 | RX5518553 |   |
| 53 | D | 70426290 | 20260428 | 63609306 | J9306 | JZ | 420 | 39.11 | 16426.20 | 50242014501 | RX5518560 |   |
| 54 | D | 70426290 | 20260428 | 63605117 | Q5117 |   | 33 | 115.26 | 3803.58 | 55513013201 | RX5518567 |   |
| 55 | D | 70426290 | 20260428 | 63609171 | J9171 |   | 125 | 1.66 | 207.50 | 00409020120 | RX5518574 |   |
| 56 | D | 70426290 | 20260428 | 63609045 | J9045 |   | 11 | 21.00 | 231.00 | 61703033950 | RX5518581 |   |
| 57 | D | 70426290 | 20260428 | 63602506 | J2506 | JZ | 12 | 1350.05 | 16200.60 | 55513019201 | RX5518588 |   |
| 58 | D | 70426296 | 20260428 | 63609264 | J9264 |   | 180 | 38.80 | 6984.00 | 68817013450 | RX5518595 |   |
| 59 | D | 70426296 | 20260428 | 63609264 | J9264 | JW | 20 | 38.80 | 776.00 | 68817013450 | RX5518595 |   |

… (124 more rows in the original file)
