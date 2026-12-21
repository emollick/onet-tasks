# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## load\_workbook\_v6\_newcomers\_2026-09-17.xlsx

[Open the file](output/load_workbook_v6_newcomers_2026-09-17.xlsx) · Excel workbook, 54 KB

**Sheet: Read me**

- SPCHC chart load workbook, version 6
- One tab per kind of data. Do not rename tabs or move columns. Dates are real Excel dates shown mm/dd/yyyy. Letters A-Z, digits, spaces, hyphens and apostrophes only (no accents).
- The key on every tab is the A-number from the I-94, typed as A###-###-###.
- Patients: one row per person. Action A = new chart, U = chart exists (give the MRN). Other DOB = a different birth date shown on another record, converted to mm/dd/yyyy.
- Immunizations: Action A = add, U = fix a row already in the chart, D = remove a row already in the chart. U and D need the EHR row ID. Row status is LOAD or HOLD.
- Immunizations: "As written" columns hold the vaccine name and the date exactly as they appear on the source page.
- Results: one row per test per person. Units are fixed on the Picklists tab.
- Treatments: medicines and courses the person has taken or is taking. A year alone is fine for start dates.
- History: conditions, with year if known.
- Exceptions: anything open, anything fixed that someone should know about, and who has to act.
- Source page: packet letter and page, for example B-3. For registry rows write KYIR.

**Sheet: Patients**

| Action | MRN | A-number | Legal last name | Legal first name | Legal middle name | Preferred name | DOB | Other DOB on records | Sex | Country of birth | Country of citizenship | US entry date | Language | Interpreter (Y/N) | Race |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| U | 104417 | A221-884-310 | BAHATI | MUGISHA |   | Mugisha | 1986-01-01 |   | M | DR Congo | DR Congo | 2023-09-12 | Swahili | Y | Black or African American |
| U | 104418 | A221-884-311 | MAPENDO | FURAHA |   | Furaha | 1990-06-12 |   | F | DR Congo | DR Congo | 2023-09-12 | Swahili | Y | Black or African American |
| U | 104419 | A221-884-312 | BAHATI | GRACE | NEEMA | Neema | 2015-03-09 |   | F | Burundi | DR Congo | 2023-09-12 | Swahili | Y | Black or African American |
| U | 104420 | A221-884-313 | BAHATI | ESPOIR |   | Espoir | 2016-02-05 |   | M | Burundi | DR Congo | 2023-09-12 | Swahili | Y | Black or African American |
| U | 104421 | A221-884-314 | BAHATI | ESPERANCE |   | Espe | 2018-11-03 |   | F | Burundi | DR Congo | 2023-09-12 | Swahili | Y | Black or African American |
| U | 106230 | A240-117-652 | GEBREMEDHIN | TESFAY |   | Tesfay | 1984-09-22 |   | M | Eritrea | Eritrea | 2024-06-18 | Tigrinya | Y | Black or African American |
| U | 106231 | A240-117-653 | HAGOS | LETEBRHAN |   | Letish | 1989-02-03 |   | F | Eritrea | Eritrea | 2024-06-18 | Tigrinya | Y | Black or African American |
| U | 106232 | A240-117-654 | TESFAY | NATNAEL |   | Nati | 2015-10-09 |   | M | Ethiopia | Eritrea | 2024-06-18 | Tigrinya | Y | Black or African American |
| U | 106233 | A240-117-655 | TESFAY | RAHWA |   | Rahwa | 2018-12-17 |   | F | Ethiopia | Eritrea | 2024-06-18 | Tigrinya | Y | Black or African American |
| U | 101902 | A219-402-771 | STANEKZAI | HAMIDULLAH |   | Hamid | 1988-01-01 |   | M | Afghanistan | Afghanistan | 2021-09-05 | Pashto | Y | White |
| U | 101903 | A219-402-772 | ZARMINA | FNU |   | Zarmina | 1994-01-01 |   | F | Afghanistan | Afghanistan | 2021-09-05 | Pashto | Y | White |
| U | 101904 | A219-402-773 | STANEKZAI | IDRIS |   | Idris | 2017-06-10 |   | M | Afghanistan | Afghanistan | 2021-09-05 | Pashto | Y | White |
| U | 101905 | A219-402-774 | STANEKZAI | HOSNA |   | Hosna | 2019-05-14 |   | F | Afghanistan | Afghanistan | 2021-09-05 | Pashto | Y | White |
| A |   | A218-655-093 | ABDI | HALIMA | YUSUF | Halima | 1992-01-01 |   | F | Somalia | Somalia | 2022-10-25 | Somali | Y | Black or African American |
| U | 107811 | A218-655-094 | WARSAME | FADUMO | ABDI | Fadumo | 2015-01-01 | 2014-10-18 | F | Kenya | Somalia | 2022-10-25 | Somali | Y | Black or African American |
| A |   | A218-655-095 | WARSAME | HASSAN | ABDI | Hassan | 2018-01-01 | 2018-03-09 | M | Kenya | Somalia | 2022-10-25 | Somali | Y | Black or African American |
| A |   | A218-655-096 | WARSAME | HUSSEIN | ABDI | Hussein | 2018-01-01 | 2018-03-09 | M | Kenya | Somalia | 2022-10-25 | Somali | Y | Black or African American |
| A |   | A246-930-118 | RODRIGUEZ FONSECA | YOEL |   | Yoel | 1987-08-04 |   | M | Cuba | Cuba | 2022-09-20 | Spanish | Y | White |
| A |   | A246-930-119 | PEREZ LEYVA | YANISLEIDYS |   | Yani | 1989-11-30 |   | F | Cuba | Cuba | 2022-09-20 | Spanish | Y | White |
| A |   | A246-930-120 | RODRIGUEZ PEREZ | DANIELA |   | Dani | 2012-05-17 |   | F | Cuba | Cuba | 2022-09-20 | Spanish | Y | White |
| A |   | A246-930-121 | RODRIGUEZ PEREZ | LEO | MARCEL | Leo | 2019-02-11 |   | M | Cuba | Cuba | 2022-09-20 | Spanish | Y | White |

… (more columns in the original file)

**Sheet: Immunizations**

| Action | EHR row ID | A-number | Last name | First name | Date given | CVX | Vaccine | Lot | Source type | Vaccine as written | Date as written | Source page | Row status | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A |   | A221-884-310 | BAHATI | MUGISHA | 2023-03-15 | 139 | Td (adult), unspecified formulation |   | DS-3025 | Td / Tdap | 03/15/2023 | B-6 | LOAD | Form has one line for Td and Tdap and does not say which was given. Unspecified line used. |
| A |   | A221-884-310 | BAHATI | MUGISHA | 2023-03-15 | 3 | MMR |   | DS-3025 | MMR | 03/15/2023 | B-6 | LOAD |   |
| A |   | A221-884-310 | BAHATI | MUGISHA | 2023-03-15 | 45 | Hep B, unspecified formulation |   | DS-3025 | Hepatitis B | 03/15/2023 | B-6 | LOAD |   |
| A |   | A221-884-310 | BAHATI | MUGISHA | 2023-04-19 | 139 | Td (adult), unspecified formulation |   | DS-3025 | Td / Tdap | 04/19/2023 | B-6 | LOAD | Form has one line for Td and Tdap and does not say which was given. Unspecified line used. |
| A |   | A221-884-310 | BAHATI | MUGISHA | 2023-04-19 | 3 | MMR |   | DS-3025 | MMR | 04/19/2023 | B-6 | LOAD |   |
| A |   | A221-884-310 | BAHATI | MUGISHA | 2023-04-19 | 45 | Hep B, unspecified formulation |   | DS-3025 | Hepatitis B | 04/19/2023 | B-6 | LOAD |   |
| A |   | A221-884-311 | MAPENDO | FURAHA | 2014-10-08 | 112 | Tetanus toxoid, unspecified formulation | YP7628A | Home card | VAT 1 | 08/10/2014 | B-5 | LOAD | VAT is tetanus toxoid. |
| A |   | A221-884-311 | MAPENDO | FURAHA | 2014-11-12 | 112 | Tetanus toxoid, unspecified formulation | WA1496 | Home card | VAT 2 | 12/11/2014 | B-5 | LOAD | VAT is tetanus toxoid. |
| A |   | A221-884-311 | MAPENDO | FURAHA | 2015-10-14 | 112 | Tetanus toxoid, unspecified formulation | HJ4302 | Home card | VAT 3 | 14/10/2015 | B-5 | LOAD | VAT is tetanus toxoid. |
| A |   | A221-884-311 | MAPENDO | FURAHA | 2018-07-11 | 112 | Tetanus toxoid, unspecified formulation | FW8354B | Home card | VAT 4 | 11/07/2018 | B-5 | LOAD | VAT is tetanus toxoid. |
| A |   | A221-884-311 | MAPENDO | FURAHA | 2023-03-15 | 139 | Td (adult), unspecified formulation |   | DS-3025 | Td / Tdap | 03/15/2023 | B-7 | LOAD | Form has one line for Td and Tdap and does not say which was given. Unspecified line used. |
| A |   | A221-884-311 | MAPENDO | FURAHA | 2023-03-15 | 3 | MMR |   | DS-3025 | MMR | 03/15/2023 | B-7 | LOAD |   |
| A |   | A221-884-311 | MAPENDO | FURAHA | 2023-03-15 | 45 | Hep B, unspecified formulation |   | DS-3025 | Hepatitis B | 03/15/2023 | B-7 | LOAD |   |
| A |   | A221-884-311 | MAPENDO | FURAHA | 2023-04-19 | 139 | Td (adult), unspecified formulation |   | DS-3025 | Td / Tdap | 04/19/2023 | B-7 | LOAD | Form has one line for Td and Tdap and does not say which was given. Unspecified line used. |
| A |   | A221-884-311 | MAPENDO | FURAHA | 2023-04-19 | 3 | MMR |   | DS-3025 | MMR | 04/19/2023 | B-7 | LOAD |   |
| A |   | A221-884-311 | MAPENDO | FURAHA | 2023-04-19 | 45 | Hep B, unspecified formulation |   | DS-3025 | Hepatitis B | 04/19/2023 | B-7 | LOAD |   |
| A |   | A221-884-312 | BAHATI | GRACE | 2015-03-11 | 19 | BCG | MY5258 | Home card | BCG | 11/03/2015 | B-2 | LOAD | DS-3025 B-8 shows 11/03/2015, copied from the card with day and month switched. |
| A |   | A221-884-312 | BAHATI | GRACE | 2015-03-11 | 2 | OPV, trivalent | PA4537 | Home card | VPO 0 | 11/03/2015 | B-2 | LOAD | Oral polio type not on card. Trivalent by date, before the April 2016 switch. DS-3025 B-8 shows 11/03/2015, copied from the card with day and month switched. |
| A |   | A221-884-312 | BAHATI | GRACE | 2015-04-22 | 198 | DTP-hepB-Hib pentavalent, non-US | EY8971B | Home card | DTC-HepB-Hib 1 | 22/04/2015 | B-2 | LOAD |   |
| A |   | A221-884-312 | BAHATI | GRACE | 2015-04-22 | 2 | OPV, trivalent | PR2554A | Home card | VPO 1 | 22/04/2015 | B-2 | LOAD | Oral polio type not on card. Trivalent by date, before the April 2016 switch. |
| A |   | A221-884-312 | BAHATI | GRACE | 2015-04-22 | 133 | Pneumococcal conjugate PCV 13 | CS7867B | Home card | Pneumo 13 - 1 | 22/04/2015 | B-2 | LOAD |   |
| A |   | A221-884-312 | BAHATI | GRACE | 2015-04-22 | 122 | Rotavirus, unspecified formulation | TB9947A | Home card | Rota 1 | 22/04/2015 | B-2 | LOAD |   |
| A |   | A221-884-312 | BAHATI | GRACE | 2015-06-03 | 198 | DTP-hepB-Hib pentavalent, non-US | SM8029B | Home card | DTC-HepB-Hib 2 | 03/06/2015 | B-2 | LOAD | DS-3025 B-8 shows 03/06/2015, copied from the card with day and month switched. |
| A |   | A221-884-312 | BAHATI | GRACE | 2015-06-03 | 2 | OPV, trivalent | AA8800A | Home card | VPO 2 | 03/06/2015 | B-2 | LOAD | Oral polio type not on card. Trivalent by date, before the April 2016 switch. DS-3025 B-8 shows 03/06/2015, copied from the card with day and month switched. |
| A |   | A221-884-312 | BAHATI | GRACE | 2015-06-03 | 133 | Pneumococcal conjugate PCV 13 | JR1858A | Home card | Pneumo 13 - 2 | 03/06/2015 | B-2 | LOAD | DS-3025 B-8 shows 03/06/2015, copied from the card with day and month switched. |
| A |   | A221-884-312 | BAHATI | GRACE | 2015-06-03 | 122 | Rotavirus, unspecified formulation | FS9954A | Home card | Rota 2 | 03/06/2015 | B-2 | LOAD | DS-3025 B-8 shows 03/06/2015, copied from the card with day and month switched. |
| A |   | A221-884-312 | BAHATI | GRACE | 2015-07-08 | 198 | DTP-hepB-Hib pentavalent, non-US | DV8176B | Home card | DTC-HepB-Hib 3 | 08/07/2015 | B-2 | LOAD | DS-3025 B-8 shows 08/07/2015, copied from the card with day and month switched. |
| A |   | A221-884-312 | BAHATI | GRACE | 2015-07-08 | 2 | OPV, trivalent | CM5767B | Home card | VPO 3 | 08/07/2015 | B-2 | LOAD | Oral polio type not on card. Trivalent by date, before the April 2016 switch. DS-3025 B-8 shows 08/07/2015, copied from the card with day and month switched. |
| A |   | A221-884-312 | BAHATI | GRACE | 2015-07-08 | 133 | Pneumococcal conjugate PCV 13 | YY5224A | Home card | Pneumo 13 - 3 | 08/07/2015 | B-2 | LOAD | DS-3025 B-8 shows 08/07/2015, copied from the card with day and month switched. |
| U | 903337 | A221-884-312 | BAHATI | GRACE | 2015-12-11 | 5 | Measles | KT5536 | Home card | VAR 1 | 11/12/2015 | B-2 | LOAD | Chart row says Varicella. Change to Measles and add the lot. Date stays the same. Chris keys by hand. DS-3025 B-8 shows 11/12/2015, copied from the card with day and month switched. VAR on this French card is vaccin anti-rougeoleux, measles, not varicella. |
| U | 903349 | A221-884-312 | BAHATI | GRACE | 2016-09-21 | 5 | Measles | TV9247 | Home card | VAR 2 | 21/09/2016 | B-2 | LOAD | Chart row says Varicella. Change to Measles and add the lot. Date stays the same. Chris keys by hand. VAR on this French card is vaccin anti-rougeoleux, measles, not varicella. |
| A |   | A221-884-312 | BAHATI | GRACE | 2023-03-15 | 139 | Td (adult), unspecified formulation |   | DS-3025 | Td / Tdap | 03/15/2023 | B-8 | LOAD | Form has one line for Td and Tdap and does not say which was given. Unspecified line used. |
| A |   | A221-884-312 | BAHATI | GRACE | 2023-03-15 | 10 | IPV |   | DS-3025 | Polio, inactivated (IPV) | 03/15/2023 | B-8 | LOAD |   |
| A |   | A221-884-312 | BAHATI | GRACE | 2023-03-15 | 3 | MMR |   | DS-3025 | MMR | 03/15/2023 | B-8 | LOAD |   |
| A |   | A221-884-312 | BAHATI | GRACE | 2023-04-19 | 3 | MMR |   | DS-3025 | MMR | 04/19/2023 | B-8 | LOAD |   |
| A |   | A221-884-312 | BAHATI | GRACE | 2026-04-14 | 115 | Tdap | NA5096 | KYIR | Tdap | 04/14/2026 | KYIR | LOAD | Given at Dixie Manor Pharmacy 2. |
| A |   | A221-884-312 | BAHATI | GRACE | 2026-04-14 | 136 | Meningococcal MCV4O | FP6555 | KYIR | Meningococcal MCV4O | 04/14/2026 | KYIR | LOAD | Given at Dixie Manor Pharmacy 2. |
| A |   | A221-884-312 | BAHATI | GRACE | 2026-04-14 | 165 | HPV9 | EH7275A | KYIR | HPV9 | 04/14/2026 | KYIR | LOAD | Given at Dixie Manor Pharmacy 2. |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2016-02-08 | 19 | BCG | DB4374A | Home card | BCG | 08/02/2016 | B-3 | LOAD | DS-3025 B-9 shows 08/02/2016, copied from the card with day and month switched. |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2016-02-08 | 2 | OPV, trivalent | AR5599 | Home card | VPO 0 | 08/02/2016 | B-3 | LOAD | Oral polio type not on card. Trivalent by date, before the April 2016 switch. DS-3025 B-9 shows 08/02/2016, copied from the card with day and month switched. |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2016-03-23 | 198 | DTP-hepB-Hib pentavalent, non-US | TF2671B | Home card | DTC-HepB-Hib 1 | 23/03/2016 | B-3 | LOAD |   |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2016-03-23 | 2 | OPV, trivalent | UL5077A | Home card | VPO 1 | 23/03/2016 | B-3 | LOAD | Oral polio type not on card. Trivalent by date, before the April 2016 switch. |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2016-03-23 | 133 | Pneumococcal conjugate PCV 13 | RH2358B | Home card | Pneumo 13 - 1 | 23/03/2016 | B-3 | LOAD |   |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2016-03-23 | 122 | Rotavirus, unspecified formulation | CN2478B | Home card | Rota 1 | 23/03/2016 | B-3 | LOAD |   |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2016-05-04 | 198 | DTP-hepB-Hib pentavalent, non-US | NW7068B | Home card | DTC-HepB-Hib 2 | 04/05/2016 | B-3 | LOAD | DS-3025 B-9 shows 04/05/2016, copied from the card with day and month switched. |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2016-05-04 | 178 | OPV, bivalent | BP3095 | Home card | VPO 2 | 04/05/2016 | B-3 | LOAD | Oral polio type not on card. Bivalent by date, after the April 2016 switch. DS-3025 B-9 shows 04/05/2016, copied from the card with day and month switched. |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2016-05-04 | 133 | Pneumococcal conjugate PCV 13 | RP1714 | Home card | Pneumo 13 - 2 | 04/05/2016 | B-3 | LOAD | DS-3025 B-9 shows 04/05/2016, copied from the card with day and month switched. |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2016-05-04 | 122 | Rotavirus, unspecified formulation | YY5281 | Home card | Rota 2 | 04/05/2016 | B-3 | LOAD | DS-3025 B-9 shows 04/05/2016, copied from the card with day and month switched. |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2016-06-15 | 198 | DTP-hepB-Hib pentavalent, non-US | FD4938 | Home card | DTC-HepB-Hib 3 | 15/06/2016 | B-3 | LOAD |   |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2016-06-15 | 178 | OPV, bivalent | CD5964 | Home card | VPO 3 | 15/06/2016 | B-3 | LOAD | Oral polio type not on card. Bivalent by date, after the April 2016 switch. |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2016-06-15 | 133 | Pneumococcal conjugate PCV 13 | XW2255A | Home card | Pneumo 13 - 3 | 15/06/2016 | B-3 | LOAD |   |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2016-11-16 | 5 | Measles | AN7221B | Home card | VAR 1 | 16/11/2016 | B-3 | LOAD | VAR on this French card is vaccin anti-rougeoleux, measles, not varicella. |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2017-08-09 | 5 | Measles | BR7279 | Home card | VAR 2 | 09/08/2017 | B-3 | LOAD | DS-3025 B-9 shows 09/08/2017, copied from the card with day and month switched. VAR on this French card is vaccin anti-rougeoleux, measles, not varicella. |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2023-03-15 | 139 | Td (adult), unspecified formulation |   | DS-3025 | Td / Tdap | 03/15/2023 | B-9 | LOAD | Form has one line for Td and Tdap and does not say which was given. Unspecified line used. |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2023-03-15 | 10 | IPV |   | DS-3025 | Polio, inactivated (IPV) | 03/15/2023 | B-9 | LOAD |   |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2023-03-15 | 3 | MMR |   | DS-3025 | MMR | 03/15/2023 | B-9 | LOAD |   |
| A |   | A221-884-313 | BAHATI | ESPOIR | 2023-04-19 | 3 | MMR |   | DS-3025 | MMR | 04/19/2023 | B-9 | LOAD |   |
| A |   | A221-884-314 | BAHATI | ESPERANCE | 2018-11-05 | 19 | BCG | FH1870 | Home card | BCG | 05/11/2018 | B-4 | LOAD | DS-3025 B-10 shows 05/11/2018, copied from the card with day and month switched. |
| A |   | A221-884-314 | BAHATI | ESPERANCE | 2018-11-05 | 178 | OPV, bivalent | VW1541A | Home card | VPO 0 | 05/11/2018 | B-4 | LOAD | Oral polio type not on card. Bivalent by date, after the April 2016 switch. DS-3025 B-10 shows 05/11/2018, copied from the card with day and month switched. |

… (440 more rows in the original file)

**Sheet: Results**

| A-number | Last name | First name | Test | Date collected or placed | Date read | Result | Value | Unit | Interpretation | Source page | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A221-884-310 | BAHATI | MUGISHA | TB blood test (IGRA) | 2023-03-15 |   | Positive |   |   | Positive | B-11 | QFT-Plus. |
| A221-884-310 | BAHATI | MUGISHA | Chest x-ray | 2023-03-16 |   | Normal |   |   | Normal | B-11 |   |
| A221-884-310 | BAHATI | MUGISHA | Syphilis (RPR) | 2023-03-15 |   | Non-reactive |   |   | Negative | B-11 |   |
| A221-884-310 | BAHATI | MUGISHA | Hepatitis B surface antigen (HBsAg) | 2023-03-15 |   | Negative |   |   | Negative | B-11 |   |
| A221-884-311 | MAPENDO | FURAHA | TB blood test (IGRA) | 2023-03-15 |   | Negative |   |   | Negative | B-11 | QFT-Plus. |
| A221-884-311 | MAPENDO | FURAHA | Chest x-ray | 2023-03-16 |   | Normal |   |   | Normal | B-11 |   |
| A221-884-311 | MAPENDO | FURAHA | Syphilis (RPR) | 2023-03-15 |   | Non-reactive |   |   | Negative | B-11 |   |
| A221-884-311 | MAPENDO | FURAHA | Hepatitis B surface antigen (HBsAg) | 2023-03-15 |   | Positive |   |   | Positive | B-11 |   |
| A221-884-312 | BAHATI | GRACE | TB blood test (IGRA) | 2023-03-15 |   | Negative |   |   | Negative | B-11 | QFT-Plus. |
| A221-884-312 | BAHATI | GRACE | Hepatitis B surface antigen (HBsAg) | 2023-03-15 |   | Negative |   |   | Negative | B-11 |   |
| A221-884-312 | BAHATI | GRACE | Hemoglobin | 2023-03-15 |   | 121 g/L | 12.1 | g/dL | None given | B-11 | Reported in g/L, converted to g/dL. The report gave no interpretation. |
| A221-884-313 | BAHATI | ESPOIR | TB blood test (IGRA) | 2023-03-15 |   | Negative |   |   | Negative | B-11 | QFT-Plus. |
| A221-884-313 | BAHATI | ESPOIR | Hepatitis B surface antigen (HBsAg) | 2023-03-15 |   | Negative |   |   | Negative | B-11 |   |
| A221-884-313 | BAHATI | ESPOIR | Hemoglobin | 2023-03-15 |   | 118 g/L | 11.8 | g/dL | None given | B-11 | Reported in g/L, converted to g/dL. The report gave no interpretation. |
| A221-884-314 | BAHATI | ESPERANCE | TB blood test (IGRA) | 2023-03-15 |   | Negative |   |   | Negative | B-11 | QFT-Plus. |
| A221-884-314 | BAHATI | ESPERANCE | Hepatitis B surface antigen (HBsAg) | 2023-03-15 |   | Negative |   |   | Negative | B-11 |   |
| A221-884-314 | BAHATI | ESPERANCE | Hemoglobin | 2023-03-15 |   | 104 g/L | 10.4 | g/dL | None given | B-11 | Reported in g/L, converted to g/dL. The report gave no interpretation. |
| A240-117-652 | GEBREMEDHIN | TESFAY | TB blood test (IGRA) | 2024-02-14 |   | Negative |   |   | Negative | T-8 | QFT-Plus. |
| A240-117-652 | GEBREMEDHIN | TESFAY | Chest x-ray | 2024-02-15 |   | Normal |   |   | Normal | T-8 |   |
| A240-117-652 | GEBREMEDHIN | TESFAY | Syphilis (RPR) | 2024-02-14 |   | Non-reactive |   |   | Negative | T-8 |   |
| A240-117-652 | GEBREMEDHIN | TESFAY | Hepatitis B surface antigen (HBsAg) | 2024-02-14 |   | Negative |   |   | Negative | T-8 |   |
| A240-117-653 | HAGOS | LETEBRHAN | TB blood test (IGRA) | 2024-02-14 |   | Negative |   |   | Negative | T-8 | QFT-Plus. |
| A240-117-653 | HAGOS | LETEBRHAN | Chest x-ray | 2024-02-15 |   | Normal |   |   | Normal | T-8 |   |
| A240-117-653 | HAGOS | LETEBRHAN | Syphilis (RPR) | 2024-02-14 |   | Non-reactive |   |   | Negative | T-8 |   |
| A240-117-653 | HAGOS | LETEBRHAN | Hepatitis B surface antigen (HBsAg) | 2024-02-14 |   | Negative |   |   | Negative | T-8 |   |
| A240-117-654 | TESFAY | NATNAEL | TB blood test (IGRA) | 2024-02-14 |   | Negative |   |   | Negative | T-8 | QFT-Plus. |
| A240-117-654 | TESFAY | NATNAEL | Hepatitis B surface antigen (HBsAg) | 2024-02-14 |   | Negative |   |   | Negative | T-8 |   |
| A240-117-654 | TESFAY | NATNAEL | Hemoglobin | 2024-02-14 |   | 126 g/L | 12.6 | g/dL | None given | T-8 | Reported in g/L, converted to g/dL. The report gave no interpretation. |
| A240-117-655 | TESFAY | RAHWA | TB blood test (IGRA) | 2024-02-14 |   | Indeterminate (low mitogen control) |   |   | Indeterminate | T-8 | QFT-Plus. |
| A240-117-655 | TESFAY | RAHWA | Hepatitis B surface antigen (HBsAg) | 2024-02-14 |   | Negative |   |   | Negative | T-8 |   |
| A240-117-655 | TESFAY | RAHWA | Hemoglobin | 2024-02-14 |   | 109 g/L | 10.9 | g/dL | None given | T-8 | Reported in g/L, converted to g/dL. The report gave no interpretation. |
| A219-402-771 | STANEKZAI | HAMIDULLAH | TB blood test (IGRA) | 2021-09-28 |   | Negative |   |   | Negative | Z-4 | QuantiFERON-TB Gold Plus. |
| A219-402-772 | ZARMINA | FNU | TB blood test (IGRA) | 2021-09-28 |   | Negative |   |   | Negative | Z-4 | QuantiFERON-TB Gold Plus. |
| A219-402-773 | STANEKZAI | IDRIS | TB blood test (IGRA) | 2021-09-28 |   | Negative |   |   | Negative | Z-4 | QuantiFERON-TB Gold Plus. |
| A219-402-774 | STANEKZAI | HOSNA | TB blood test (IGRA) | 2021-09-28 |   | Negative |   |   | Negative | Z-4 | QuantiFERON-TB Gold Plus. |
| A218-655-093 | ABDI | HALIMA | TB blood test (IGRA) | 2022-06-15 |   | Negative |   |   | Negative | W-9 | QFT-Plus. |
| A218-655-093 | ABDI | HALIMA | Chest x-ray | 2022-06-16 |   | Normal |   |   | Normal | W-9 |   |
| A218-655-093 | ABDI | HALIMA | Syphilis (RPR) | 2022-06-15 |   | Non-reactive |   |   | Negative | W-9 |   |
| A218-655-093 | ABDI | HALIMA | Hepatitis B surface antigen (HBsAg) | 2022-06-15 |   | Negative |   |   | Negative | W-9 |   |
| A218-655-094 | WARSAME | FADUMO | TB blood test (IGRA) | 2022-06-15 |   | Negative |   |   | Negative | W-9 | QFT-Plus. |
| A218-655-094 | WARSAME | FADUMO | Hepatitis B surface antigen (HBsAg) | 2022-06-15 |   | Negative |   |   | Negative | W-9 |   |
| A218-655-094 | WARSAME | FADUMO | Hemoglobin | 2022-06-15 |   | 117 g/L | 11.7 | g/dL | None given | W-9 | Reported in g/L, converted to g/dL. The report gave no interpretation. |
| A218-655-095 | WARSAME | HASSAN | TB blood test (IGRA) | 2022-06-15 |   | Negative |   |   | Negative | W-9 | QFT-Plus. |
| A218-655-095 | WARSAME | HASSAN | Hepatitis B surface antigen (HBsAg) | 2022-06-15 |   | Negative |   |   | Negative | W-9 |   |
| A218-655-095 | WARSAME | HASSAN | Hemoglobin | 2022-06-15 |   | 102 g/L | 10.2 | g/dL | None given | W-9 | Reported in g/L, converted to g/dL. The report gave no interpretation. |
| A218-655-096 | WARSAME | HUSSEIN | TB blood test (IGRA) | 2022-06-15 |   | Negative |   |   | Negative | W-9 | QFT-Plus. |
| A218-655-096 | WARSAME | HUSSEIN | Hepatitis B surface antigen (HBsAg) | 2022-06-15 |   | Negative |   |   | Negative | W-9 |   |
| A218-655-096 | WARSAME | HUSSEIN | Hemoglobin | 2022-06-15 |   | 98 g/L | 9.8 | g/dL | None given | W-9 | Reported in g/L, converted to g/dL. The report gave no interpretation. |
| A246-930-118 | RODRIGUEZ FONSECA | YOEL | TB skin test (TST) | 2022-11-15 | 2022-11-19 | 0 mm, reported as negative | 0 | mm | Not valid | R-6 | Placed 11/15/2022 10:10, read 11/19/2022 11:30, about 97 hours. Must be read at 48 to 72 hours, so the reading cannot be used. |
| A246-930-118 | RODRIGUEZ FONSECA | YOEL | Hepatitis B surface antigen (HBsAg) | 2022-11-15 |   | Negative |   |   | Negative | R-6 |   |
| A246-930-119 | PEREZ LEYVA | YANISLEIDYS | TB skin test (TST) | 2022-11-15 | 2022-11-17 | 0 mm, negative | 0 | mm | Negative | R-6 | Placed 10:15, read 14:40, about 52 hours. |
| A246-930-119 | PEREZ LEYVA | YANISLEIDYS | Hepatitis B surface antigen (HBsAg) | 2022-11-15 |   | Negative |   |   | Negative | R-6 |   |
| A246-930-120 | RODRIGUEZ PEREZ | DANIELA | TB blood test (IGRA) | 2022-11-15 |   | Negative |   |   | Negative | R-6 | QuantiFERON-TB Gold Plus. |
| A246-930-120 | RODRIGUEZ PEREZ | DANIELA | Hepatitis B surface antigen (HBsAg) | 2022-11-15 |   | Negative |   |   | Negative | R-6 |   |
| A246-930-121 | RODRIGUEZ PEREZ | LEO | TB blood test (IGRA) | 2022-11-15 |   | Negative |   |   | Negative | R-6 | QuantiFERON-TB Gold Plus. |
| A246-930-121 | RODRIGUEZ PEREZ | LEO | Hepatitis B surface antigen (HBsAg) | 2022-11-15 |   | Negative |   |   | Negative | R-6 |   |
| A246-930-121 | RODRIGUEZ PEREZ | LEO | Lead, blood | 2022-11-15 |   | 2.8 mcg/dL | 2.8 | mcg/dL | None given | R-6 | Venous. The report gave no interpretation. |

**Sheet: Treatments**

| A-number | Last name | First name | Medicine or course | Start date | End date | Dose and status | Source page | Comment |
|---|---|---|---|---|---|---|---|---|
| A221-884-310 | BAHATI | MUGISHA | Isoniazid and rifapentine (3HP) | 2023-04-05 | 2023-06-21 | Weekly, directly observed, 12 of 12 doses, completed | B-11 | For latent TB infection. IOM Bujumbura. |
| A221-884-310 | BAHATI | MUGISHA | Albendazole | 2023-09-08 | 2023-09-08 | 400 mg, 1 dose, given, directly observed | B-11 | Pre-departure presumptive treatment. |
| A221-884-310 | BAHATI | MUGISHA | Ivermectin | 2023-09-08 | 2023-09-08 | By weight, 1 dose, given, directly observed | B-11 | Pre-departure presumptive treatment. |
| A221-884-310 | BAHATI | MUGISHA | Praziquantel | 2023-09-08 | 2023-09-08 | By weight, 1 dose, given, directly observed | B-11 | Pre-departure presumptive treatment. |
| A221-884-311 | MAPENDO | FURAHA | Albendazole | 2023-09-08 | 2023-09-08 | 400 mg, 1 dose, given, directly observed | B-11 | Pre-departure presumptive treatment. |
| A221-884-311 | MAPENDO | FURAHA | Ivermectin | 2023-09-08 | 2023-09-08 | By weight, 1 dose, given, directly observed | B-11 | Pre-departure presumptive treatment. |
| A221-884-311 | MAPENDO | FURAHA | Praziquantel | 2023-09-08 | 2023-09-08 | By weight, 1 dose, given, directly observed | B-11 | Pre-departure presumptive treatment. |
| A221-884-312 | BAHATI | GRACE | Albendazole | 2023-09-08 | 2023-09-08 | 400 mg, 1 dose, given, directly observed | B-11 | Pre-departure presumptive treatment. |
| A221-884-312 | BAHATI | GRACE | Ivermectin | 2023-09-08 | 2023-09-08 | By weight, 1 dose, given, directly observed | B-11 | Pre-departure presumptive treatment. |
| A221-884-312 | BAHATI | GRACE | Praziquantel | 2023-09-08 | 2023-09-08 | By weight, 1 dose, given, directly observed | B-11 | Pre-departure presumptive treatment. |
| A221-884-313 | BAHATI | ESPOIR | Albendazole | 2023-09-08 | 2023-09-08 | 400 mg, 1 dose, given, directly observed | B-11 | Pre-departure presumptive treatment. |
| A221-884-313 | BAHATI | ESPOIR | Ivermectin | 2023-09-08 | 2023-09-08 | By weight, 1 dose, given, directly observed | B-11 | Pre-departure presumptive treatment. |
| A221-884-313 | BAHATI | ESPOIR | Praziquantel | 2023-09-08 | 2023-09-08 | By weight, 1 dose, given, directly observed | B-11 | Pre-departure presumptive treatment. |
| A221-884-314 | BAHATI | ESPERANCE | Albendazole | 2023-09-08 | 2023-09-08 | 400 mg, 1 dose, given, directly observed | B-11 | Pre-departure presumptive treatment. |
| A221-884-314 | BAHATI | ESPERANCE | Ivermectin | 2023-09-08 | 2023-09-08 | By weight, 1 dose, given, directly observed | B-11 | Pre-departure presumptive treatment. |
| A221-884-314 | BAHATI | ESPERANCE | Praziquantel | 2023-09-08 | 2023-09-08 | By weight, 1 dose, given, directly observed | B-11 | Pre-departure presumptive treatment. |
| A240-117-652 | GEBREMEDHIN | TESFAY | Amlodipine | 2019 |   | 5 mg once daily, taking now | T-1 | Family report. |
| A240-117-652 | GEBREMEDHIN | TESFAY | Albendazole | 2024-06-14 | 2024-06-14 | 400 mg, 1 dose, given, directly observed | T-8 | Pre-departure presumptive treatment. |
| A240-117-652 | GEBREMEDHIN | TESFAY | Ivermectin | 2024-06-14 | 2024-06-14 | By weight, 1 dose, given, directly observed | T-8 | Pre-departure presumptive treatment. |
| A240-117-652 | GEBREMEDHIN | TESFAY | Praziquantel | 2024-06-14 | 2024-06-14 | By weight, 1 dose, given, directly observed | T-8 | Pre-departure presumptive treatment. |
| A240-117-653 | HAGOS | LETEBRHAN | Albendazole | 2024-06-14 | 2024-06-14 | 400 mg, 1 dose, given, directly observed | T-8 | Pre-departure presumptive treatment. |
| A240-117-653 | HAGOS | LETEBRHAN | Ivermectin | 2024-06-14 | 2024-06-14 | By weight, 1 dose, given, directly observed | T-8 | Pre-departure presumptive treatment. |
| A240-117-654 | TESFAY | NATNAEL | Albendazole | 2024-06-14 | 2024-06-14 | 400 mg, 1 dose, given, directly observed | T-8 | Pre-departure presumptive treatment. |
| A240-117-654 | TESFAY | NATNAEL | Ivermectin | 2024-06-14 | 2024-06-14 | By weight, 1 dose, given, directly observed | T-8 | Pre-departure presumptive treatment. |
| A240-117-654 | TESFAY | NATNAEL | Praziquantel | 2024-06-14 | 2024-06-14 | By weight, 1 dose, given, directly observed | T-8 | Pre-departure presumptive treatment. |
| A240-117-655 | TESFAY | RAHWA | Albendazole | 2024-06-14 | 2024-06-14 | 400 mg, 1 dose, given, directly observed | T-8 | Pre-departure presumptive treatment. |
| A240-117-655 | TESFAY | RAHWA | Ivermectin | 2024-06-14 | 2024-06-14 | By weight, 1 dose, given, directly observed | T-8 | Pre-departure presumptive treatment. |
| A240-117-655 | TESFAY | RAHWA | Praziquantel | 2024-06-14 | 2024-06-14 | By weight, 1 dose, given, directly observed | T-8 | Pre-departure presumptive treatment. |
| A218-655-093 | ABDI | HALIMA | Albendazole | 2022-10-21 | 2022-10-21 | 400 mg, 1 dose, given, directly observed | W-9 | Pre-departure presumptive treatment. |
| A218-655-093 | ABDI | HALIMA | Praziquantel | 2022-10-21 | 2022-10-21 | By weight, 1 dose, given, directly observed | W-9 | Pre-departure presumptive treatment. |
| A218-655-094 | WARSAME | FADUMO | Albendazole | 2022-10-21 | 2022-10-21 | 400 mg, 1 dose, given, directly observed | W-9 | Pre-departure presumptive treatment. |
| A218-655-094 | WARSAME | FADUMO | Ivermectin | 2022-10-21 | 2022-10-21 | By weight, 1 dose, given, directly observed | W-9 | Pre-departure presumptive treatment. |
| A218-655-094 | WARSAME | FADUMO | Praziquantel | 2022-10-21 | 2022-10-21 | By weight, 1 dose, given, directly observed | W-9 | Pre-departure presumptive treatment. |
| A218-655-095 | WARSAME | HASSAN | Albendazole | 2022-10-21 | 2022-10-21 | 400 mg, 1 dose, given, directly observed | W-9 | Pre-departure presumptive treatment. |
| A218-655-095 | WARSAME | HASSAN | Ivermectin | 2022-10-21 | 2022-10-21 | By weight, 1 dose, given, directly observed | W-9 | Pre-departure presumptive treatment. |
| A218-655-095 | WARSAME | HASSAN | Praziquantel | 2022-10-21 | 2022-10-21 | By weight, 1 dose, given, directly observed | W-9 | Pre-departure presumptive treatment. |
| A218-655-096 | WARSAME | HUSSEIN | Albendazole | 2022-10-21 | 2022-10-21 | 400 mg, 1 dose, given, directly observed | W-9 | Pre-departure presumptive treatment. |
| A218-655-096 | WARSAME | HUSSEIN | Ivermectin | 2022-10-21 | 2022-10-21 | By weight, 1 dose, given, directly observed | W-9 | Pre-departure presumptive treatment. |
| A218-655-096 | WARSAME | HUSSEIN | Praziquantel | 2022-10-21 | 2022-10-21 | By weight, 1 dose, given, directly observed | W-9 | Pre-departure presumptive treatment. |
| A246-930-121 | RODRIGUEZ PEREZ | LEO | Albuterol inhaler | 2021 |   | As needed, taking now | R-1 | Mother report. |

**Sheet: History**

| A-number | Last name | First name | Condition | Year | Status | Reported or diagnosed by | Source page | Comment |
|---|---|---|---|---|---|---|---|---|
| A221-884-310 | BAHATI | MUGISHA | Latent TB infection | 2023 | Treated, complete | Panel physician, IOM Bujumbura | B-11 | Class B2 TB. Chest x-ray normal. 3HP finished 06/21/2023. |
| A221-884-311 | MAPENDO | FURAHA | Hepatitis B surface antigen positive | 2023 | Active | Panel physician, IOM Bujumbura | B-11 | Counselled overseas. Report says follow up after arrival. |
| A221-884-311 | MAPENDO | FURAHA | Chickenpox |   | Resolved | Patient, to panel physician | B-7 | As a child. Year not known. |
| A240-117-652 | GEBREMEDHIN | TESFAY | High blood pressure | 2019 | Active | Patient, told by camp clinic | T-1 | Takes amlodipine. |
| A218-655-093 | ABDI | HALIMA | Chickenpox |   | Resolved | Patient, to panel physician | W-5 | As a child. Year not known. |
| A246-930-121 | RODRIGUEZ PEREZ | LEO | Asthma | 2021 | Active | Mother, diagnosed in Cuba | R-1 | Uses albuterol as needed. |

**Sheet: Exceptions**

| No. | A-number | Last name | First name | What is open or was found | What was done in this load | Who needs to act | Holds up Thursday (Y/N) |
|---|---|---|---|---|---|---|---|
| 1 | A221-884-312 | BAHATI | GRACE | Neema (legal first name Grace). Two measles shots are in her chart as chickenpox shots (chart rows 903337, dated 12/11/2015, and 903349, dated 09/21/2016). Her Burundi card says "VAR", which in French means measles vaccine. The overseas form lists the same two doses under Measles. | Two correction (U) rows change them to Measles and add the lot numbers. The dates were right. Everything else on her card loads Thursday. | Chris Drummond: key both U rows, about 9/24. Then Madison King: check the chart so the certificate can print. Until then the chart shows four chickenpox shots. Only the two we gave (10/17/2023 and 05/14/2024) are real. | Y |
| 2 | A240-117-654 | TESFAY | NATNAEL | Six early shots are in his chart with wrong dates (rows 903381, 903394, 903410, 903414, 903452, 903458). They were copied from the overseas form, which carried over Ethiopian calendar dates without converting them. Two of the six also have the wrong oral polio type. | Six correction (U) rows. 03/13/2016 becomes 11/23/2015, 04/15/2016 becomes 12/25/2015, 05/20/2016 becomes 01/29/2016. All three oral polio doses become trivalent. His other shots load Thursday. | Chris Drummond: key the six U rows, about 9/24. Then Madison King: check the chart so the certificate can print. Sharon Chapman: do not rely on his forecast before then. | Y |
| 3 | A219-402-773 | STANEKZAI | IDRIS | The second measles shot on his Afghan card has no day, only a month (between 12/22/2018 and 01/20/2019). | Entered as HOLD with the date blank. All his other shots load, including the Safe Haven MMR of 09/28/2021. With our own MMR of 11/09/2021 he will have two dated MMR doses without this one. | Beatriz Pena, from 9/21: ask the family for the original card or any other record with the day. If there is none, Sharon Chapman and Latoya Jenkins: decide how an undated dose can be closed. He has no certificate until then. | Y |
| 4 | A218-655-094 | WARSAME | FADUMO | Her legal birth date (I-94) is 01/01/2015. Her Kenya card says 10/18/2014. Six shots were given before the legal date: BCG and oral polio on 10/20/2014, and the first pentavalent, oral polio, PCV10 and rotavirus on 12/02/2014. The load would drop all six without telling anyone. | The six are entered as HOLD with their true dates. Legal birth date left alone. Card date is in Other DOB. Her other shots load Thursday. | Latoya Jenkins: ask the family which birth date is right and whether they will correct the I-94. If it will not change, decide with Chris Drummond how to get the six doses into the chart. Sharon Chapman: until then the forecaster will not see these doses, so check the HOLD rows before giving any … | Y |
| 5 | See text | SEVERAL | Results, treatments, history | The extracts show only demographics and shots. For the 14 people who already have a chart, nobody could check whether these test results, treatments or conditions are there already. | All results, treatments and conditions in the packets are entered. | Chris Drummond: check these 14 charts for existing entries before the run, so nothing posts twice. | N |
| 6 | A221-884-311 | MAPENDO | FURAHA | Hepatitis B surface antigen was POSITIVE overseas on 03/15/2023. The report says to follow up after arrival. Nothing in the papers or extracts shows that this was done. She was also given two hepatitis B shots overseas (03/15 and 04/19/2023). Her husband and three children tested negative. | Result, history and both shots entered. | Dr. Kowalski: arrange hepatitis B follow-up for her and decide what the household needs. | N |
| 7 | A240-117-655 | TESFAY | RAHWA | Overseas TB blood test on 02/14/2024 was indeterminate (the control part of the test failed). She has no usable TB result in the papers. | Entered as Indeterminate. | Dr. Kowalski: decide on a repeat TB test. | N |
| 8 | A246-930-118 | RODRIGUEZ FONSECA | YOEL | TB skin test was placed 11/15/2022 and read 11/19/2022, about 97 hours later. It has to be read at 48 to 72 hours. Miami reported 0 mm, negative. | Entered as Not valid, with the reading kept in the result. | Dr. Kowalski: decide on a repeat TB test. | N |
| 9 | A218-655-096 | WARSAME | HUSSEIN | Low hemoglobin overseas on 06/15/2022: 9.8 g/dL at age 4. The usual low limit at that age is about 11. | Result entered. The report gave no interpretation, so none was added. | Dr. Kowalski: decide whether to recheck. | N |
| 10 | A218-655-095 | WARSAME | HASSAN | Low hemoglobin overseas on 06/15/2022: 10.2 g/dL at age 4. The usual low limit at that age is about 11. | Result entered. The report gave no interpretation, so none was added. | Dr. Kowalski: decide whether to recheck. | N |
| 11 | A221-884-314 | BAHATI | ESPERANCE | Low hemoglobin overseas on 03/15/2023: 10.4 g/dL at age 4. The usual low limit at that age is about 11. | Result entered. The report gave no interpretation, so none was added. | Dr. Kowalski: decide whether to recheck. | N |
| 12 | A240-117-655 | TESFAY | RAHWA | Low hemoglobin overseas on 02/14/2024: 10.9 g/dL at age 5. The usual low limit at that age is about 11.5. | Result entered. The report gave no interpretation, so none was added. | Dr. Kowalski: decide whether to recheck. | N |
| 13 | A240-117-653 | HAGOS | LETEBRHAN | She did not get praziquantel before departure on 06/14/2024 because she was unwell. The papers do not show it was given later. | Only albendazole and ivermectin entered. | Dr. Kowalski: decide whether she still needs it. | N |
| 14 | A218-655-093 | ABDI | HALIMA | She did not get ivermectin before departure on 10/21/2022. No reason is given. | Only albendazole and praziquantel entered. | Dr. Kowalski: decide whether she still needs it. | N |
| 15 | A221-884-310 | BAHATI | MUGISHA | Positive TB blood test, normal chest x-ray. Treated for latent TB overseas, 12 of 12 doses, finished 06/21/2023. | Result, x-ray, treatment and history entered as Treated, complete. | Dr. Kowalski: for information, so he is not tested or treated again by mistake. | N |
| 16 | A240-117-652 | GEBREMEDHIN | TESFAY | Reports high blood pressure since 2019 and takes amlodipine 5 mg daily. The extracts do not show conditions or medicines, so it may already be in his chart. | Entered in History and Treatments as reported. | Dr. Kowalski: review at next visit. | N |
| 17 | A246-930-121 | RODRIGUEZ PEREZ | LEO | Mother reports asthma since 2021 and an albuterol inhaler as needed. | Entered in History and Treatments as reported. New chart. | Dr. Kowalski: review at first visit. | N |
| 18 | A219-402-772 | ZARMINA | FNU | The Safe Haven record says MMR and chickenpox vaccine were put off on 09/28/2021 because she was pregnant. The intake sheet lists no child born after that, and the papers do not say how the pregnancy ended. | The two deferred shots were not entered. Pregnancy was not added to History. | Dr. Kowalski: ask at next visit if needed for her history. | N |
| 19 | A218-655-095 | WARSAME | HASSAN | KYIR has both twins' shots of 08/09/2023 in Hassan's record: two each of DTaP-IPV, chickenpox and hepatitis A. The clinic slips (W-10) show one of each per boy. Hassan's lots are DR1536, YV1423A and FR6372. | Only Hassan's three shots were entered for him. | Sharon Chapman: ask KYIR to move the other three out of his record. | N |
| 20 | A218-655-096 | WARSAME | HUSSEIN | KYIR has no record for Hussein. His three shots of 08/09/2023 are in his twin's record. His lots are LE7747A, SY5988A and RX6781A. | His three shots were entered for him from his own clinic slip. | Sharon Chapman: ask KYIR to open a record for him and move these three shots into it. | N |
| 21 | A218-655-094 | WARSAME | FADUMO | Two different girls have nearly the same name and the same birth date. KYIR also sent back the other girl (guardian Amina Warsame, 920 Iowa Ave, our MRN 105388). She had Tdap, MenACWY and HPV on 03/10/2026. Those shots are NOT our Fadumo's. | None of the other girl's shots were entered. Our Fadumo is MRN 107811, matched on A-number, mother and address. Her last name is corrected from WARSAMA to WARSAME. | Sharon Chapman: do not count the 03/10/2026 shots for her. Ask KYIR to correct the spelling of her last name. | N |
| 22 | A221-884-313 | BAHATI | ESPOIR | KYIR has the 05/14/2024 chickenpox and hepatitis A shots we gave as 05/15/2024. The lots match. | Chart left as is. Nothing sent. | Sharon Chapman: ask KYIR to correct. | N |
| 23 | A240-117-655 | TESFAY | RAHWA | KYIR has the 03/11/2025 chickenpox and hepatitis A shots we gave as 03/12/2025. The lots match. | Chart left as is. Nothing sent. | Sharon Chapman: ask KYIR to correct. | N |
| 24 | A219-402-773 | STANEKZAI | IDRIS | KYIR has the 01/11/2022 chickenpox shot we gave as 01/12/2022. The lot matches. | Chart left as is. Nothing sent. | Sharon Chapman: ask KYIR to correct. | N |
| 25 | A240-117-653 | HAGOS | LETEBRHAN | KYIR has the 08/06/2024 hepatitis B shot we gave as 08/07/2024. The lot matches. | Chart left as is. Nothing sent. | Sharon Chapman: ask KYIR to correct. | N |
| 26 | A246-930-120 | RODRIGUEZ PEREZ | DANIELA | The Cuban card has two meningococcal B-C shots (08/17/2012 and 10/18/2012). The picklist has no line for that vaccine. It does not protect against A, W or Y. | Entered on the line "Meningococcal, unspecified formulation". The Florida record left these two shots out. | Sharon Chapman: make sure the forecaster does not credit them as MenACWY. Her only MenACWY dose is 05/23/2023. | N |
| 27 | A246-930-121 | RODRIGUEZ PEREZ | LEO | The Cuban card has two meningococcal B-C shots (05/13/2019 and 07/11/2019). The picklist has no line for that vaccine. It does not protect against A, W or Y. | Entered on the line "Meningococcal, unspecified formulation". The Florida record left these two shots out. | Sharon Chapman: make sure the forecaster does not credit them as MenACWY. He has no MenACWY dose on record. | N |
| 28 | See text | SEVERAL | Td or Tdap | The overseas form has one line for "Td / Tdap" and does not say which was given. This affects 14 doses: one each for Neema Bahati, Espoir Bahati, Natnael Tesfay and Fadumo Warsame, and two each for Mugisha Bahati, Furaha Mapendo, Tesfay Gebremedhin, Letebrhan Hagos and Halima Abdi. | All entered as "Td (adult), unspecified formulation". | Sharon Chapman: do not count any of them as Tdap. Neema has a separate Tdap (04/14/2026). | N |
| 29 | See text | SEVERAL | Oral polio | None of the cards says which oral polio vaccine was used. | Entered by date. Trivalent before the April 2016 world switch, bivalent after it. No dose falls inside the switch period. Campaign and national immunization day drops are entered too. | Sharon Chapman: for information. The forecaster will treat the two types differently. | N |
| 30 | A221-884-312 | BAHATI | GRACE | Neema (legal first name Grace). KYIR has three pharmacy shots we did not have: Tdap, MenACWY and HPV on 04/14/2026. Name, birth date, mother and address all match. | All three load Thursday. | Sharon Chapman: for information. | N |
| 31 | See text | STANEKZAI | IDRIS and HOSNA | KYIR has a flu shot for each of them on 10/11/2025 that we did not have. | Both load Thursday. | Sharon Chapman: for information. | N |
| 32 | A240-117-653 | HAGOS | LETEBRHAN | The front of her son Natnael's card lists two tetanus shots given to her, the mother (Ethiopian dates, 05/19/2015 and 06/22/2015). | Entered in her chart, not his. | Sharon Chapman: for information. | N |
| 33 | A240-117-654 | TESFAY | NATNAEL | His measles date is written 04/13/2008 and the overseas form calls it unclear. The Ethiopian calendar has a 13th month, so this is day 4 of month 13, or 09/09/2016. The next-visit date on the card (one day earlier) agrees. | Entered as 09/09/2016. It loads Thursday. | Sharon Chapman: for information. | N |
| 34 | A221-884-313 | BAHATI | ESPOIR | The front desk labels on two cards are switched. Card B-3 is labelled ESPERANCE but is Espoir's (boy, born 02/05/2016). Both cards say only "Esp." | Card B-3 entered for Espoir. The overseas form and the birth date agree. | Beatriz Pena: fix the label on the scan. | N |
| 35 | A221-884-314 | BAHATI | ESPERANCE | Card B-4 is labelled ESPOIR but is Esperance's (girl, born 11/03/2018). | Card B-4 entered for Esperance. | Beatriz Pena: fix the label on the scan. | N |
| 36 | See text | SEVERAL | Dates on copies | Dates on the copied records do not match the original cards. Burundi overseas forms and the Florida printout (Daniela and Leo) switched day and month. Ethiopian overseas forms did not convert the calendar. | The original card date was used every time. The other date is in the Comment column. | All: for information. A family or school holding a copy of those forms will see different dates. | N |
| 37 | A219-402-772 | ZARMINA | FNU | Her I-94 has ZARMINA as the surname and FNU (first name unknown) as the given name. Our chart has STANEKZAI, ZARMINA. | Chart changed to match the I-94. Zarmina is in Preferred name. MRN 101903. | Latoya Jenkins: for information. KYIR still has her as STANEKZAI. | N |
| 38 | A218-655-095 | WARSAME | HASSAN | His I-94 birth date is 01/01/2018. His Kenya card says 03/09/2018. Hussein is his twin and has the same two dates. | I-94 date kept. Card date is in Other DOB. No shot is affected. | Latoya Jenkins: for information. | N |
| 39 | A218-655-096 | WARSAME | HUSSEIN | His I-94 birth date is 01/01/2018. His Kenya card says 03/09/2018. Hassan is his twin and has the same two dates. | I-94 date kept. Card date is in Other DOB. No shot is affected. | Latoya Jenkins: for information. | N |
| 40 | See text | SEVERAL | Address changes | The August intake sheets give new addresses for two families. Bahati (5 people) moved to 4806 Southern Pkwy Apt 12, 40214. Stanekzai (4 people) moved to 3340 Rodeo Dr, 40219. | Chart addresses updated. | Latoya Jenkins: for information. | N |
| 41 | See text | SEVERAL | Birth country | The chart had the parents' country as the birth country for six children. | Changed to match the intake sheet. Neema, Espoir and Esperance: Burundi. Natnael and Rahwa: Ethiopia. Fadumo: Kenya. Citizenship is in its own column. | Latoya Jenkins: for information. | N |
| 42 | See text | SEVERAL | Similar names | These charts look like our families but are other people: 103974 Grace Bahati, 105388 Fadumo Abdi Warsame, 102260 Hassan Warsame, 107933 Halimo Ali Abdi, 107205 Daniel Rodriguez Perez, 106540 Natan Tesfay. The A-numbers are different. | None of them were touched. Halima, Hassan, Hussein and all four Rodriguez have no chart, so new ones are opened. | Chris Drummond: do not merge these with the new charts. | N |

**Sheet: Picklists**

| CVX | Vaccine | Short name | Source type | Test | Test unit | Interpretation | Language | Country | Race | Ethnicity | History status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 19 | BCG | BCG | Home card | TB blood test (IGRA) |   | Negative | Amharic | Afghanistan | American Indian or Alaska Native | Hispanic or Latino | Active |
| 28 | DT (pediatric) | DT | DS-3025 | TB skin test (TST) | mm | Positive | Arabic | Burundi | Asian | Not Hispanic or Latino | Resolved |
| 20 | DTaP | DTaP | US record | Chest x-ray |   | Indeterminate | Dari | Cuba | Black or African American | Declined | Treated, complete |
| 110 | DTaP-Hep B-IPV | DTaP-HepB-IPV | KYIR | Syphilis (RPR) |   | Normal | French | DR Congo | Native Hawaiian or Pacific Islander |   |   |
| 130 | DTaP-IPV | DTaP-IPV |   | Hepatitis B surface antigen (HBsAg) |   | Abnormal | Kinyarwanda | Eritrea | White |   |   |
| 1 | DTP | DTP |   | Hemoglobin | g/dL | Not valid | Pashto | Ethiopia | Declined |   |   |
| 198 | DTP-hepB-Hib pentavalent, non-US | Penta |   | Lead, blood | mcg/dL | None given | Somali | Kenya |   |   |   |
| 52 | Hep A, adult | HepA adult |   |   |   |   | Spanish | Rwanda |   |   |   |
| 83 | Hep A, ped/adol, 2 dose | HepA ped |   |   |   |   | Swahili | Somalia |   |   |   |
| 85 | Hep A, unspecified formulation | HepA unsp |   |   |   |   | Tigrinya | Tanzania |   |   |   |
| 8 | Hep B, adolescent or pediatric | HepB ped |   |   |   |   |   | Uganda |   |   |   |
| 43 | Hep B, adult | HepB adult |   |   |   |   |   | USA |   |   |   |
| 45 | Hep B, unspecified formulation | HepB unsp |   |   |   |   |   |   |   |   |   |
| 48 | Hib (PRP-T) | Hib PRP-T |   |   |   |   |   |   |   |   |   |
| 17 | Hib, unspecified formulation | Hib |   |   |   |   |   |   |   |   |   |
| 62 | HPV, quadrivalent | 4vHPV |   |   |   |   |   |   |   |   |   |
| 165 | HPV9 | 9vHPV |   |   |   |   |   |   |   |   |   |
| 140 | Influenza, trivalent, inactivated, PF | IIV3 |   |   |   |   |   |   |   |   |   |
| 10 | IPV | IPV |   |   |   |   |   |   |   |   |   |
| 5 | Measles | Measles |   |   |   |   |   |   |   |   |   |
| 4 | Measles-rubella (M/R) | MR |   |   |   |   |   |   |   |   |   |
| 136 | Meningococcal MCV4O | MenACWY-CRM |   |   |   |   |   |   |   |   |   |
| 114 | Meningococcal MCV4P | MCV4 |   |   |   |   |   |   |   |   |   |
| 108 | Meningococcal, unspecified formulation | MEN unsp |   |   |   |   |   |   |   |   |   |
| 3 | MMR | MMR |   |   |   |   |   |   |   |   |   |
| 94 | MMRV | MMRV |   |   |   |   |   |   |   |   |   |
| 7 | Mumps | Mumps |   |   |   |   |   |   |   |   |   |
| 178 | OPV, bivalent | bOPV |   |   |   |   |   |   |   |   |   |
| 2 | OPV, trivalent | tOPV |   |   |   |   |   |   |   |   |   |
| 177 | PCV10 | PCV10 |   |   |   |   |   |   |   |   |   |
| 133 | Pneumococcal conjugate PCV 13 | PCV13 |   |   |   |   |   |   |   |   |   |
| 152 | Pneumococcal conjugate, unspecified formulation | PCV unsp |   |   |   |   |   |   |   |   |   |
| 109 | Pneumococcal, unspecified formulation | PNEUMO unsp |   |   |   |   |   |   |   |   |   |
| 119 | Rotavirus, monovalent | RV1 |   |   |   |   |   |   |   |   |   |
| 116 | Rotavirus, pentavalent | RV5 |   |   |   |   |   |   |   |   |   |
| 122 | Rotavirus, unspecified formulation | ROTA unsp |   |   |   |   |   |   |   |   |   |
| 6 | Rubella | Rubella |   |   |   |   |   |   |   |   |   |
| 113 | Td (adult), preservative free | Td PF |   |   |   |   |   |   |   |   |   |
| 139 | Td (adult), unspecified formulation | Td unsp |   |   |   |   |   |   |   |   |   |
| 115 | Tdap | Tdap |   |   |   |   |   |   |   |   |   |
| 112 | Tetanus toxoid, unspecified formulation | TT |   |   |   |   |   |   |   |   |   |
| 25 | Typhoid, oral | Ty21a |   |   |   |   |   |   |   |   |   |
| 101 | Typhoid, ViCPs | TyVi |   |   |   |   |   |   |   |   |   |
| 21 | Varicella | VAR |   |   |   |   |   |   |   |   |   |
| 37 | Yellow fever | YF |   |   |   |   |   |   |   |   |   |

## Note\_to\_Julia\_Wallace\_2026-09-17.docx

[Open the file](output/Note_to_Julia_Wallace_2026-09-17.docx) · Word document, 38 KB

**To:** Julia Wallace, enrollment records, school district  
**From:** Southern Parkway Community Health Center, Health Information  
**Date:** September 17, 2026

Eight of these 12 students are ready and four are not. We are adding their overseas and earlier U.S. vaccination records to our charts on the evening of Thursday, September 17. Once that has gone through, we can print school immunization certificates for the eight, starting Friday, September 18.

“Ready” means our record of the student’s shots is complete. It does not mean the student has had every shot the school requires. We do not print a certificate while a record is incomplete, because it could show a wrong or missing shot.

#### Ready (8)

| **Family**      | **Students**                                                                           |
|-----------------|----------------------------------------------------------------------------------------|
| Bahati          | **Espoir Bahati** and **Esperance Bahati** (goes by Espe)                              |
| Tesfay          | **Rahwa Tesfay**                                                                       |
| Stanekzai       | **Hosna Stanekzai**                                                                    |
| Warsame         | **Hassan Abdi Warsame** and **Hussein Abdi Warsame** (twins, each with his own record) |
| Rodriguez Perez | **Daniela Rodriguez Perez** (goes by Dani) and **Leo Marcel Rodriguez Perez**          |

#### Not ready (4)

| **Student**                            | **Why not**                                                                                                                                            | **What has to happen next**                                                                                                                                      |
|----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Grace Neema Bahati** (goes by Neema) | Two measles shots were typed into our chart as chickenpox shots.                                                                                       | We correct the two entries by hand, expected around September 24. Then we can print her certificate. The family does not need to do anything.                    |
| **Natnael Tesfay** (goes by Nati)      | Six early shots are in our chart with wrong dates. His card uses the Ethiopian calendar and the dates had not been converted.                          | We correct the six entries by hand, expected around September 24. Then we can print his certificate. The family does not need to do anything.                    |
| **Idris Stanekzai**                    | The card shows the month and year of his second measles shot but not the day. We do not guess dates.                                                   | We will ask the family for a record that shows the day. If there is none, our nurse and records manager decide how to close it. No date yet.                     |
| **Fadumo Abdi Warsame**                | Her vaccination card shows an earlier birth date than her legal papers. Six baby shots fall before the legal date, so our system will not accept them. | We will ask the family which date is right and whether the legal papers will be corrected. If not, we have to settle how to record those six shots. No date yet. |

#### When you use these records

If your file holds an overseas form or a Florida printout for any of these students, some dates on it may not match our certificate. We worked from the original cards, so please go by the certificate.

Please match each student on full name, birth date and parent, because other children have similar names. If you have a vaccination record for Idris or Fadumo that we may not have seen, please tell us.

Questions: Latoya Jenkins, Health Information Manager, ljenkins@southernparkwaychc.org
