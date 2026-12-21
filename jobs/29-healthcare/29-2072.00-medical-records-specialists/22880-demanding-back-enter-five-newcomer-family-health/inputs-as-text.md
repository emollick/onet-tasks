# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HI-22\_back\_entry\_standards.docx

[Open the file](inputs/HI-22_back_entry_standards.docx) · Word document, 37 KB

#### Back-entry standards: newcomer family packets

Southern Parkway Community Health Center, Health Information. HI-22, revision 4, effective March 2, 2026. Owner: Latoya Jenkins. Clinical reviewer: Sharon Chapman, RN.

##### 1. Finding the person

- One person, one chart. Match on A-number first, then on name, date of birth, guardian and address together. A name and birth date alone are not a match.

- If there is a chart, update it. If there is none, open one.

##### 2. Demographics

- Legal name and date of birth are entered exactly as on the I-94. The school, the insurer and the state registry all match to those. Names used at home go in Preferred name.

- If another record shows a different birth date, put it in Other DOB on records. Do not replace the I-94 date.

- Country of birth is where the person was born. Country of citizenship is separate.

- The newest intake sheet outranks the chart for address and phone.

##### 3. Immunizations

- One dose given is one row, however many records mention it. A combination vaccine is one row.

- Do not send a dose that is already correct in the chart. It will post twice.

- Enter only doses that were given. Enter them whether or not they would count under the US schedule. Sharon and the forecaster decide what counts.

- If two records disagree about the same dose, use the one made when the dose was given over one copied from it. Note the other date in Comment.

- Choose the most specific picklist line the record supports. If the record names only a vaccine family, use the line marked unspecified where there is one. Never guess a brand. Put the card wording in the As written columns.

- The forecaster takes the picklist line and the date at face value. It does not know what country the dose was given in and it does not question the entry.

- Vitamin A and deworming medicine on a vaccination card are not entered.

- Never estimate a date and never change a date to get a row through. A dose without a full date, or one the load job will reject, is entered as HOLD with the reason. Leave Date given blank only if the full date is not known.

##### 4. Results, treatments, history

- Enter every TB test, chest x-ray, RPR, HBsAg, hemoglobin and lead result in the packet. Tests marked not done are not entered.

- Enter every medicine or course shown as given or being taken outside the vaccination cards.

- History is for conditions stated by a clinician or reported by the person or parent.

##### 5. Fixing what is already in the chart

- If a row in the chart is wrong, send a U row with its EHR row ID and the right values. If a row should not exist at all, send a D row. Do not add a correct row beside a wrong one.

- KYIR is the state's record, not ours. Take doses from it that we do not have. Report its mistakes to Sharon on the Exceptions tab. They do not hold up our load.

##### 6. Clean and not clean

- A child is clean for a load when every dose in the packet and in KYIR that belongs to that child is either already correct in the chart or on an A row marked LOAD, and the child has no HOLD row and no U or D row on the Immunizations tab.

- The school certificate prints from the chart. We do not print one for a child who is not clean.

- Clean says the record is complete. It does not say the child is up to date.

## ehr\_charts\_extract\_2026-09-11.csv

[Open the file](inputs/ehr_charts_extract_2026-09-11.csv) · CSV table, 3 KB

| mrn | last | first | middle | dob | sex | a\_number | birth\_country | language | address | zip | phone | guardian | last\_visit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 101455 | STANEKZAI | MIRWAIS |   | 01/01/1990 | M | A219-388-204 | Afghanistan | Pashto | 3512 Georgetown Pl | 40215 | 502-555-0166 |   | 08/19/2025 |
| 101902 | STANEKZAI | HAMIDULLAH |   | 01/01/1988 | M | A219-402-771 | Afghanistan | Pashto | 620 W Kenwood Dr | 40214 | 502-555-0112 |   | 11/09/2021 |
| 101903 | STANEKZAI | ZARMINA |   | 01/01/1994 | F | A219-402-772 | Afghanistan | Pashto | 620 W Kenwood Dr | 40214 | 502-555-0112 |   | 04/12/2022 |
| 101904 | STANEKZAI | IDRIS |   | 06/10/2017 | M | A219-402-773 | Afghanistan | Pashto | 620 W Kenwood Dr | 40214 | 502-555-0112 | STANEKZAI, HAMIDULLAH | 05/17/2022 |
| 101905 | STANEKZAI | HOSNA |   | 05/14/2019 | F | A219-402-774 | Afghanistan | Pashto | 620 W Kenwood Dr | 40214 | 502-555-0112 | STANEKZAI, HAMIDULLAH | 05/17/2022 |
| 102260 | WARSAME | HASSAN |   | 01/01/1979 | M | A209-318-446 | Somalia | Somali | 3112 Taylor Blvd | 40215 | 502-555-0135 |   | 11/02/2025 |
| 103974 | BAHATI | GRACE |   | 07/21/1983 | F | A220-701-158 | DR Congo | Swahili | 4401 Hazelwood Ave | 40215 | 502-555-0151 |   | 04/22/2026 |
| 104417 | BAHATI | MUGISHA |   | 01/01/1986 | M | A221-884-310 | DR Congo | Swahili | 1127 Larchmont Ave Apt 3 | 40215 | 502-555-0143 |   | 10/17/2023 |
| 104418 | MAPENDO | FURAHA |   | 06/12/1990 | F | A221-884-311 | DR Congo | Swahili | 1127 Larchmont Ave Apt 3 | 40215 | 502-555-0143 |   | 10/17/2023 |
| 104419 | BAHATI | GRACE | NEEMA | 03/09/2015 | F | A221-884-312 | DR Congo | Swahili | 1127 Larchmont Ave Apt 3 | 40215 | 502-555-0143 | MAPENDO, FURAHA | 05/14/2024 |
| 104420 | BAHATI | ESPOIR |   | 02/05/2016 | M | A221-884-313 | DR Congo | Swahili | 1127 Larchmont Ave Apt 3 | 40215 | 502-555-0143 | MAPENDO, FURAHA | 05/14/2024 |
| 104421 | BAHATI | ESPERANCE |   | 11/03/2018 | F | A221-884-314 | DR Congo | Swahili | 1127 Larchmont Ave Apt 3 | 40215 | 502-555-0143 | MAPENDO, FURAHA | 05/14/2024 |
| 104902 | MAPENDO | FRANCINE |   | 10/30/1994 | F | A222-190-663 | DR Congo | Swahili | 4806 Southern Pkwy Apt 7 | 40214 | 502-555-0157 |   | 07/15/2026 |
| 105388 | WARSAME | FADUMO | ABDI | 01/01/2015 | F | A231-440-907 | Kenya | Somali | 920 Iowa Ave | 40215 | 502-555-0174 | WARSAME, AMINA | 03/05/2024 |
| 106230 | GEBREMEDHIN | TESFAY |   | 09/22/1984 | M | A240-117-652 | Eritrea | Tigrinya | 5219 S 3rd St | 40214 | 502-555-0167 |   | 08/06/2024 |
| 106231 | HAGOS | LETEBRHAN |   | 02/03/1989 | F | A240-117-653 | Eritrea | Tigrinya | 5219 S 3rd St | 40214 | 502-555-0167 |   | 08/06/2024 |
| 106232 | TESFAY | NATNAEL |   | 10/09/2015 | M | A240-117-654 | Eritrea | Tigrinya | 5219 S 3rd St | 40214 | 502-555-0167 | HAGOS, LETEBRHAN | 03/11/2025 |
| 106233 | TESFAY | RAHWA |   | 12/17/2018 | F | A240-117-655 | Eritrea | Tigrinya | 5219 S 3rd St | 40214 | 502-555-0167 | HAGOS, LETEBRHAN | 03/11/2025 |
| 106540 | TESFAY | NATAN |   | 11/19/2016 | M | A240-902-318 | Ethiopia | Amharic | 207 E Esplanade Ave | 40214 | 502-555-0125 | TESFAY, MERON | 03/24/2026 |
| 106871 | HAGOS | SELAM |   | 02/03/1998 | F | A241-556-020 | Eritrea | Tigrinya | 118 W Ashland Ave | 40214 | 502-555-0108 |   | 06/30/2026 |
| 107205 | RODRIGUEZ PEREZ | DANIEL |   | 05/12/2012 | M | A244-019-735 | Cuba | Spanish | 6709 Norlynn Dr | 40228 | 502-555-0119 | PEREZ ROJAS, MAITE | 01/14/2026 |
| 107811 | WARSAMA | FADUMO | A | 01/01/2015 | F | A218-655-094 | Somalia | Somali | 1502 Arcade Ave Apt 4 | 40215 | 502-555-0188 | ABDI, HALIMA YUSUF | 09/10/2024 |
| 107933 | ABDI | HALIMO | ALI | 01/01/1992 | F | A233-870-512 | Somalia | Somali | 1622 Beech St | 40211 | 502-555-0181 |   | 05/06/2026 |
| 108822 | LOPEZ MARTIN | ISABEL |   | 08/09/2024 | F |   | USA | Spanish | 5806 Strawberry Ln | 40214 | 502-555-0190 | LOPEZ MARTIN, ANA | 02/18/2025 |

## ehr\_shots\_extract\_2026-09-11.csv

[Open the file](inputs/ehr_shots_extract_2026-09-11.csv) · CSV table, 6 KB

| row\_id | mrn | patient\_name | admin\_date | cvx | vaccine | lot | source | entered\_by | entered\_on | comment |
|---|---|---|---|---|---|---|---|---|---|---|
| 880169 | 101902 | STANEKZAI, HAMIDULLAH | 11/09/2021 | 03 | MMR | KS3167A | GIVEN HERE | SCHAPMAN | 11/09/2021 |   |
| 880191 | 101904 | STANEKZAI, IDRIS | 11/09/2021 | 03 | MMR | LX2923B | GIVEN HERE | SCHAPMAN | 11/09/2021 |   |
| 880225 | 101904 | STANEKZAI, IDRIS | 11/09/2021 | 83 | Hep A, ped/adol, 2 dose | DN3037B | GIVEN HERE | SCHAPMAN | 11/09/2021 |   |
| 880246 | 101904 | STANEKZAI, IDRIS | 11/09/2021 | 20 | DTaP | XN9232B | GIVEN HERE | SCHAPMAN | 11/09/2021 |   |
| 880249 | 101905 | STANEKZAI, HOSNA | 11/09/2021 | 03 | MMR | YR2641A | GIVEN HERE | SCHAPMAN | 11/09/2021 |   |
| 880265 | 101905 | STANEKZAI, HOSNA | 11/09/2021 | 83 | Hep A, ped/adol, 2 dose | RW3896B | GIVEN HERE | SCHAPMAN | 11/09/2021 |   |
| 880287 | 101905 | STANEKZAI, HOSNA | 11/09/2021 | 20 | DTaP | EJ9675B | GIVEN HERE | SCHAPMAN | 11/09/2021 |   |
| 880293 | 101904 | STANEKZAI, IDRIS | 01/11/2022 | 21 | Varicella | DM6365 | GIVEN HERE | SCHAPMAN | 01/11/2022 |   |
| 880309 | 101905 | STANEKZAI, HOSNA | 01/11/2022 | 21 | Varicella | PA9735A | GIVEN HERE | SCHAPMAN | 01/11/2022 |   |
| 880335 | 101903 | STANEKZAI, ZARMINA | 04/12/2022 | 03 | MMR | ED9181 | GIVEN HERE | SCHAPMAN | 04/12/2022 |   |
| 880338 | 101903 | STANEKZAI, ZARMINA | 04/12/2022 | 21 | Varicella | PS4581 | GIVEN HERE | SCHAPMAN | 04/12/2022 |   |
| 880355 | 101904 | STANEKZAI, IDRIS | 05/17/2022 | 83 | Hep A, ped/adol, 2 dose | DM6242 | GIVEN HERE | SCHAPMAN | 05/17/2022 |   |
| 880392 | 101905 | STANEKZAI, HOSNA | 05/17/2022 | 83 | Hep A, ped/adol, 2 dose | AD3868 | GIVEN HERE | SCHAPMAN | 05/17/2022 |   |
| 880403 | 104417 | BAHATI, MUGISHA | 10/17/2023 | 43 | Hep B, adult | MP1660A | GIVEN HERE | SCHAPMAN | 10/17/2023 |   |
| 880408 | 104419 | BAHATI, GRACE NEEMA | 10/17/2023 | 21 | Varicella | KD8282 | GIVEN HERE | SCHAPMAN | 10/17/2023 |   |
| 880436 | 104419 | BAHATI, GRACE NEEMA | 10/17/2023 | 83 | Hep A, ped/adol, 2 dose | LH3830 | GIVEN HERE | SCHAPMAN | 10/17/2023 |   |
| 880462 | 104419 | BAHATI, GRACE NEEMA | 10/17/2023 | 10 | IPV | FY1443B | GIVEN HERE | SCHAPMAN | 10/17/2023 |   |
| 880484 | 104420 | BAHATI, ESPOIR | 10/17/2023 | 21 | Varicella | LS3121 | GIVEN HERE | SCHAPMAN | 10/17/2023 |   |
| 880510 | 104420 | BAHATI, ESPOIR | 10/17/2023 | 83 | Hep A, ped/adol, 2 dose | JH3257A | GIVEN HERE | SCHAPMAN | 10/17/2023 |   |
| 880546 | 104420 | BAHATI, ESPOIR | 10/17/2023 | 10 | IPV | PR1996 | GIVEN HERE | SCHAPMAN | 10/17/2023 |   |
| 880580 | 104421 | BAHATI, ESPERANCE | 10/17/2023 | 21 | Varicella | EL8719B | GIVEN HERE | SCHAPMAN | 10/17/2023 |   |
| 880615 | 104421 | BAHATI, ESPERANCE | 10/17/2023 | 83 | Hep A, ped/adol, 2 dose | CN5687 | GIVEN HERE | SCHAPMAN | 10/17/2023 |   |
| 880644 | 104421 | BAHATI, ESPERANCE | 10/17/2023 | 130 | DTaP-IPV | BS1024B | GIVEN HERE | SCHAPMAN | 10/17/2023 |   |
| 880677 | 105388 | WARSAME, FADUMO ABDI | 03/05/2024 | 21 | Varicella | JY2547 | GIVEN HERE | SCHAPMAN | 03/05/2024 |   |
| 880697 | 105388 | WARSAME, FADUMO ABDI | 03/05/2024 | 83 | Hep A, ped/adol, 2 dose | VE8933 | GIVEN HERE | SCHAPMAN | 03/05/2024 |   |
| 880707 | 104419 | BAHATI, GRACE NEEMA | 05/14/2024 | 21 | Varicella | KM7959 | GIVEN HERE | SCHAPMAN | 05/14/2024 |   |
| 880740 | 104419 | BAHATI, GRACE NEEMA | 05/14/2024 | 83 | Hep A, ped/adol, 2 dose | RJ7875 | GIVEN HERE | SCHAPMAN | 05/14/2024 |   |
| 880762 | 104420 | BAHATI, ESPOIR | 05/14/2024 | 21 | Varicella | AW9242 | GIVEN HERE | SCHAPMAN | 05/14/2024 |   |
| 880772 | 104420 | BAHATI, ESPOIR | 05/14/2024 | 83 | Hep A, ped/adol, 2 dose | FF4799A | GIVEN HERE | SCHAPMAN | 05/14/2024 |   |
| 880793 | 104421 | BAHATI, ESPERANCE | 05/14/2024 | 21 | Varicella | CX9855 | GIVEN HERE | SCHAPMAN | 05/14/2024 |   |
| 880821 | 104421 | BAHATI, ESPERANCE | 05/14/2024 | 83 | Hep A, ped/adol, 2 dose | UV1627B | GIVEN HERE | SCHAPMAN | 05/14/2024 |   |
| 880830 | 106230 | GEBREMEDHIN, TESFAY | 08/06/2024 | 43 | Hep B, adult | XJ9635A | GIVEN HERE | SCHAPMAN | 08/06/2024 |   |
| 880868 | 106231 | HAGOS, LETEBRHAN | 08/06/2024 | 43 | Hep B, adult | UL1139A | GIVEN HERE | SCHAPMAN | 08/06/2024 |   |
| 880880 | 106232 | TESFAY, NATNAEL | 08/06/2024 | 21 | Varicella | UR3075 | GIVEN HERE | SCHAPMAN | 08/06/2024 |   |
| 880885 | 106232 | TESFAY, NATNAEL | 08/06/2024 | 83 | Hep A, ped/adol, 2 dose | RT7199 | GIVEN HERE | SCHAPMAN | 08/06/2024 |   |
| 880892 | 106233 | TESFAY, RAHWA | 08/06/2024 | 21 | Varicella | VU4863 | GIVEN HERE | SCHAPMAN | 08/06/2024 |   |
| 880919 | 106233 | TESFAY, RAHWA | 08/06/2024 | 83 | Hep A, ped/adol, 2 dose | FA1214 | GIVEN HERE | SCHAPMAN | 08/06/2024 |   |
| 880931 | 106233 | TESFAY, RAHWA | 08/06/2024 | 130 | DTaP-IPV | HC2616B | GIVEN HERE | SCHAPMAN | 08/06/2024 |   |
| 880969 | 107811 | WARSAMA, FADUMO A | 09/10/2024 | 21 | Varicella | JT4025 | GIVEN HERE | SCHAPMAN | 09/10/2024 |   |
| 881002 | 107811 | WARSAMA, FADUMO A | 09/10/2024 | 83 | Hep A, ped/adol, 2 dose | UE5666A | GIVEN HERE | SCHAPMAN | 09/10/2024 |   |
| 881034 | 108822 | LOPEZ MARTIN, ISABEL | 02/18/2025 | 08 | Hep B, adolescent or pediatric | CU8845B | GIVEN HERE | SCHAPMAN | 02/18/2025 |   |
| 881047 | 108822 | LOPEZ MARTIN, ISABEL | 02/18/2025 | 110 | DTaP-Hep B-IPV | WX2131A | GIVEN HERE | SCHAPMAN | 02/18/2025 |   |
| 881061 | 106232 | TESFAY, NATNAEL | 03/11/2025 | 21 | Varicella | UE4178A | GIVEN HERE | SCHAPMAN | 03/11/2025 |   |
| 881068 | 106232 | TESFAY, NATNAEL | 03/11/2025 | 83 | Hep A, ped/adol, 2 dose | KN2634B | GIVEN HERE | SCHAPMAN | 03/11/2025 |   |
| 881081 | 106233 | TESFAY, RAHWA | 03/11/2025 | 21 | Varicella | KA1864B | GIVEN HERE | SCHAPMAN | 03/11/2025 |   |
| 881115 | 106233 | TESFAY, RAHWA | 03/11/2025 | 83 | Hep A, ped/adol, 2 dose | HU3051 | GIVEN HERE | SCHAPMAN | 03/11/2025 |   |
| 903337 | 104419 | BAHATI, GRACE NEEMA | 12/11/2015 | 21 | Varicella |   | HISTORICAL | JCHOI | 06/11/2026 | home card, VAR 1 |
| 903349 | 104419 | BAHATI, GRACE NEEMA | 09/21/2016 | 21 | Varicella |   | HISTORICAL | JCHOI | 06/11/2026 | home card, VAR 2 |
| 903381 | 106232 | TESFAY, NATNAEL | 03/13/2016 | 198 | DTP-hepB-Hib pentavalent, non-US |   | HISTORICAL | JCHOI | 06/12/2026 | DS-3025 |
| 903394 | 106232 | TESFAY, NATNAEL | 03/13/2016 | 02 | OPV, trivalent |   | HISTORICAL | JCHOI | 06/12/2026 | DS-3025 |
| 903410 | 106232 | TESFAY, NATNAEL | 04/15/2016 | 198 | DTP-hepB-Hib pentavalent, non-US |   | HISTORICAL | JCHOI | 06/12/2026 | DS-3025 |
| 903414 | 106232 | TESFAY, NATNAEL | 04/15/2016 | 178 | OPV, bivalent |   | HISTORICAL | JCHOI | 06/12/2026 | DS-3025 |
| 903452 | 106232 | TESFAY, NATNAEL | 05/20/2016 | 198 | DTP-hepB-Hib pentavalent, non-US |   | HISTORICAL | JCHOI | 06/12/2026 | DS-3025 |
| 903458 | 106232 | TESFAY, NATNAEL | 05/20/2016 | 178 | OPV, bivalent |   | HISTORICAL | JCHOI | 06/12/2026 | DS-3025 |

## email\_drummond\_load\_job.eml

[Open the file](inputs/email_drummond_load_job.eml) · email, 2 KB

```
From: Christopher Drummond <cdrummond@southernparkwaychc.org>
To: Madison King <mking@southernparkwaychc.org>
Cc: Latoya Jenkins <ljenkins@southernparkwaychc.org>
Date: Fri, 11 Sep 2026 16:42:07 -0400
Subject: Load job Thursday 9/17, and your extracts

Madison,

Extracts are in the folder: charts, shots, and what KYIR returned when I queried the names and birth dates on the five intake sheets. Charts and shots are the south clinic newcomer list, so you will see other families in there. KYIR matches loosely, so check what it sent back.

How the job behaves on Thursday (starts 6:00 pm):

- It runs the Patients tab first, A and U rows both, then the A rows marked LOAD on Immunizations, then Results, Treatments and History.
- HOLD rows are skipped and stay in the workbook for follow-up.
- U and D rows on Immunizations do not run in the job. I key those by hand and I am about a week behind, so figure the 24th.
- It drops any immunization dated before the DOB on the Patients tab, or dated in the future, or with a CVX that is not on the picklist. It drops them without telling anybody, so please catch those before I run it.
- Accented letters break it.

The nothing-found list from KYIR: Hussein Warsame, Halima Abdi, and all four Rodriguez. For the B, T and Z families it found at least something on everyone except Furaha Mapendo.

I need the workbook by noon Thursday.

Chris

Christopher Drummond
EHR Systems Analyst, Southern Parkway Community Health Center
```

## kyir\_query\_results\_2026-09-11.csv

[Open the file](inputs/kyir_query_results_2026-09-11.csv) · CSV table, 8 KB

| kyir\_client\_id | last | first | mi | dob | sex | guardian | address | vaccination\_date | cvx | vaccine | lot | provider | record\_type |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7113797 | BAHATI | ESPERANCE |   | 11/03/2018 | F | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 10/17/2023 | 130 | DTaP-IPV | BS1024B | Southern Parkway CHC | Administered |
| 7113797 | BAHATI | ESPERANCE |   | 11/03/2018 | F | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 10/17/2023 | 21 | Varicella | EL8719B | Southern Parkway CHC | Administered |
| 7113797 | BAHATI | ESPERANCE |   | 11/03/2018 | F | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 10/17/2023 | 83 | Hep A, ped/adol, 2 dose | CN5687 | Southern Parkway CHC | Administered |
| 7113797 | BAHATI | ESPERANCE |   | 11/03/2018 | F | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 05/14/2024 | 21 | Varicella | CX9855 | Southern Parkway CHC | Administered |
| 7113797 | BAHATI | ESPERANCE |   | 11/03/2018 | F | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 05/14/2024 | 83 | Hep A, ped/adol, 2 dose | UV1627B | Southern Parkway CHC | Administered |
| 7148181 | BAHATI | ESPOIR |   | 02/05/2016 | M | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 10/17/2023 | 10 | IPV | PR1996 | Southern Parkway CHC | Administered |
| 7148181 | BAHATI | ESPOIR |   | 02/05/2016 | M | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 10/17/2023 | 21 | Varicella | LS3121 | Southern Parkway CHC | Administered |
| 7148181 | BAHATI | ESPOIR |   | 02/05/2016 | M | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 10/17/2023 | 83 | Hep A, ped/adol, 2 dose | JH3257A | Southern Parkway CHC | Administered |
| 7148181 | BAHATI | ESPOIR |   | 02/05/2016 | M | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 05/15/2024 | 21 | Varicella | AW9242 | Southern Parkway CHC | Administered |
| 7148181 | BAHATI | ESPOIR |   | 02/05/2016 | M | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 05/15/2024 | 83 | Hep A, ped/adol, 2 dose | FF4799A | Southern Parkway CHC | Administered |
| 7594594 | BAHATI | GRACE | N | 03/09/2015 | F | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 10/17/2023 | 10 | IPV | FY1443B | Southern Parkway CHC | Administered |
| 7594594 | BAHATI | GRACE | N | 03/09/2015 | F | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 10/17/2023 | 21 | Varicella | KD8282 | Southern Parkway CHC | Administered |
| 7594594 | BAHATI | GRACE | N | 03/09/2015 | F | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 10/17/2023 | 83 | Hep A, ped/adol, 2 dose | LH3830 | Southern Parkway CHC | Administered |
| 7594594 | BAHATI | GRACE | N | 03/09/2015 | F | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 05/14/2024 | 21 | Varicella | KM7959 | Southern Parkway CHC | Administered |
| 7594594 | BAHATI | GRACE | N | 03/09/2015 | F | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 05/14/2024 | 83 | Hep A, ped/adol, 2 dose | RJ7875 | Southern Parkway CHC | Administered |
| 7594594 | BAHATI | GRACE | N | 03/09/2015 | F | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 04/14/2026 | 115 | Tdap | NA5096 | Dixie Manor Pharmacy #2 | Administered |
| 7594594 | BAHATI | GRACE | N | 03/09/2015 | F | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 04/14/2026 | 136 | Meningococcal MCV4O | FP6555 | Dixie Manor Pharmacy #2 | Administered |
| 7594594 | BAHATI | GRACE | N | 03/09/2015 | F | MAPENDO, FURAHA | 1127 Larchmont Ave Apt 3 | 04/14/2026 | 165 | HPV9 | EH7275A | Dixie Manor Pharmacy #2 | Administered |
| 7944687 | BAHATI | MUGISHA |   | 01/01/1986 | M |   | 1127 Larchmont Ave Apt 3 | 10/17/2023 | 43 | Hep B, adult | MP1660A | Southern Parkway CHC | Administered |
| 7277835 | GEBREMEDHIN | TESFAY |   | 09/22/1984 | M |   | 5219 S 3rd St | 08/06/2024 | 43 | Hep B, adult | XJ9635A | Southern Parkway CHC | Administered |
| 7490759 | HAGOS | LETEBRHAN |   | 02/03/1989 | F |   | 5219 S 3rd St | 08/07/2024 | 43 | Hep B, adult | UL1139A | Southern Parkway CHC | Administered |
| 7870656 | STANEKZAI | HAMIDULLAH |   | 01/01/1988 | M |   | 620 W Kenwood Dr | 11/09/2021 | 03 | MMR | KS3167A | Southern Parkway CHC | Administered |
| 7756130 | STANEKZAI | HOSNA |   | 05/14/2019 | F | STANEKZAI, HAMIDULLAH | 620 W Kenwood Dr | 11/09/2021 | 03 | MMR | YR2641A | Southern Parkway CHC | Administered |
| 7756130 | STANEKZAI | HOSNA |   | 05/14/2019 | F | STANEKZAI, HAMIDULLAH | 620 W Kenwood Dr | 11/09/2021 | 20 | DTaP | EJ9675B | Southern Parkway CHC | Administered |
| 7756130 | STANEKZAI | HOSNA |   | 05/14/2019 | F | STANEKZAI, HAMIDULLAH | 620 W Kenwood Dr | 11/09/2021 | 83 | Hep A, ped/adol, 2 dose | RW3896B | Southern Parkway CHC | Administered |
| 7756130 | STANEKZAI | HOSNA |   | 05/14/2019 | F | STANEKZAI, HAMIDULLAH | 620 W Kenwood Dr | 01/11/2022 | 21 | Varicella | PA9735A | Southern Parkway CHC | Administered |
| 7756130 | STANEKZAI | HOSNA |   | 05/14/2019 | F | STANEKZAI, HAMIDULLAH | 620 W Kenwood Dr | 05/17/2022 | 83 | Hep A, ped/adol, 2 dose | AD3868 | Southern Parkway CHC | Administered |
| 7756130 | STANEKZAI | HOSNA |   | 05/14/2019 | F | STANEKZAI, HAMIDULLAH | 620 W Kenwood Dr | 10/11/2025 | 140 | Influenza, trivalent, inactivated, PF | ME5238B | Dixie Manor Pharmacy #2 | Administered |
| 7901056 | STANEKZAI | IDRIS |   | 06/10/2017 | M | STANEKZAI, HAMIDULLAH | 620 W Kenwood Dr | 11/09/2021 | 03 | MMR | LX2923B | Southern Parkway CHC | Administered |
| 7901056 | STANEKZAI | IDRIS |   | 06/10/2017 | M | STANEKZAI, HAMIDULLAH | 620 W Kenwood Dr | 11/09/2021 | 20 | DTaP | XN9232B | Southern Parkway CHC | Administered |
| 7901056 | STANEKZAI | IDRIS |   | 06/10/2017 | M | STANEKZAI, HAMIDULLAH | 620 W Kenwood Dr | 11/09/2021 | 83 | Hep A, ped/adol, 2 dose | DN3037B | Southern Parkway CHC | Administered |
| 7901056 | STANEKZAI | IDRIS |   | 06/10/2017 | M | STANEKZAI, HAMIDULLAH | 620 W Kenwood Dr | 01/12/2022 | 21 | Varicella | DM6365 | Southern Parkway CHC | Administered |
| 7901056 | STANEKZAI | IDRIS |   | 06/10/2017 | M | STANEKZAI, HAMIDULLAH | 620 W Kenwood Dr | 05/17/2022 | 83 | Hep A, ped/adol, 2 dose | DM6242 | Southern Parkway CHC | Administered |
| 7901056 | STANEKZAI | IDRIS |   | 06/10/2017 | M | STANEKZAI, HAMIDULLAH | 620 W Kenwood Dr | 10/11/2025 | 140 | Influenza, trivalent, inactivated, PF | CC7962 | Dixie Manor Pharmacy #2 | Administered |
| 7625242 | STANEKZAI | ZARMINA |   | 01/01/1994 | F |   | 620 W Kenwood Dr | 04/12/2022 | 03 | MMR | ED9181 | Southern Parkway CHC | Administered |
| 7625242 | STANEKZAI | ZARMINA |   | 01/01/1994 | F |   | 620 W Kenwood Dr | 04/12/2022 | 21 | Varicella | PS4581 | Southern Parkway CHC | Administered |
| 7860637 | TESFAY | NATNAEL |   | 10/09/2015 | M | HAGOS, LETEBRHAN | 5219 S 3rd St | 08/06/2024 | 21 | Varicella | UR3075 | Southern Parkway CHC | Administered |
| 7860637 | TESFAY | NATNAEL |   | 10/09/2015 | M | HAGOS, LETEBRHAN | 5219 S 3rd St | 08/06/2024 | 83 | Hep A, ped/adol, 2 dose | RT7199 | Southern Parkway CHC | Administered |
| 7860637 | TESFAY | NATNAEL |   | 10/09/2015 | M | HAGOS, LETEBRHAN | 5219 S 3rd St | 03/11/2025 | 21 | Varicella | UE4178A | Southern Parkway CHC | Administered |
| 7860637 | TESFAY | NATNAEL |   | 10/09/2015 | M | HAGOS, LETEBRHAN | 5219 S 3rd St | 03/11/2025 | 83 | Hep A, ped/adol, 2 dose | KN2634B | Southern Parkway CHC | Administered |
| 7950527 | TESFAY | RAHWA |   | 12/17/2018 | F | HAGOS, LETEBRHAN | 5219 S 3rd St | 08/06/2024 | 130 | DTaP-IPV | HC2616B | Southern Parkway CHC | Administered |
| 7950527 | TESFAY | RAHWA |   | 12/17/2018 | F | HAGOS, LETEBRHAN | 5219 S 3rd St | 08/06/2024 | 21 | Varicella | VU4863 | Southern Parkway CHC | Administered |
| 7950527 | TESFAY | RAHWA |   | 12/17/2018 | F | HAGOS, LETEBRHAN | 5219 S 3rd St | 08/06/2024 | 83 | Hep A, ped/adol, 2 dose | FA1214 | Southern Parkway CHC | Administered |
| 7950527 | TESFAY | RAHWA |   | 12/17/2018 | F | HAGOS, LETEBRHAN | 5219 S 3rd St | 03/12/2025 | 21 | Varicella | KA1864B | Southern Parkway CHC | Administered |
| 7950527 | TESFAY | RAHWA |   | 12/17/2018 | F | HAGOS, LETEBRHAN | 5219 S 3rd St | 03/12/2025 | 83 | Hep A, ped/adol, 2 dose | HU3051 | Southern Parkway CHC | Administered |
| 7677069 | WARSAMA | FADUMO | A | 01/01/2015 | F | ABDI, HALIMA | 1502 Arcade Ave Apt 4 | 09/10/2024 | 21 | Varicella | JT4025 | Southern Parkway CHC | Administered |
| 7677069 | WARSAMA | FADUMO | A | 01/01/2015 | F | ABDI, HALIMA | 1502 Arcade Ave Apt 4 | 09/10/2024 | 83 | Hep A, ped/adol, 2 dose | UE5666A | Southern Parkway CHC | Administered |
| 7433018 | WARSAME | FADUMO | A | 01/01/2015 | F | WARSAME, AMINA | 920 Iowa Ave | 03/05/2024 | 21 | Varicella | JY2547 | Southern Parkway CHC | Administered |
| 7433018 | WARSAME | FADUMO | A | 01/01/2015 | F | WARSAME, AMINA | 920 Iowa Ave | 03/05/2024 | 83 | Hep A, ped/adol, 2 dose | VE8933 | Southern Parkway CHC | Administered |
| 7433018 | WARSAME | FADUMO | A | 01/01/2015 | F | WARSAME, AMINA | 920 Iowa Ave | 03/10/2026 | 115 | Tdap | SV3113A | Dixie Manor Pharmacy #2 | Administered |
| 7433018 | WARSAME | FADUMO | A | 01/01/2015 | F | WARSAME, AMINA | 920 Iowa Ave | 03/10/2026 | 136 | Meningococcal MCV4O | NH2022B | Dixie Manor Pharmacy #2 | Administered |
| 7433018 | WARSAME | FADUMO | A | 01/01/2015 | F | WARSAME, AMINA | 920 Iowa Ave | 03/10/2026 | 165 | HPV9 | RC6963A | Dixie Manor Pharmacy #2 | Administered |
| 7551432 | WARSAME | HASSAN | A | 01/01/2018 | M | ABDI, HALIMA | 1502 Arcade Ave Apt 4 | 08/09/2023 | 130 | DTaP-IPV | DR1536 | Metro Back-to-School Shot Clinic | Administered |
| 7551432 | WARSAME | HASSAN | A | 01/01/2018 | M | ABDI, HALIMA | 1502 Arcade Ave Apt 4 | 08/09/2023 | 130 | DTaP-IPV | LE7747A | Metro Back-to-School Shot Clinic | Administered |
| 7551432 | WARSAME | HASSAN | A | 01/01/2018 | M | ABDI, HALIMA | 1502 Arcade Ave Apt 4 | 08/09/2023 | 21 | Varicella | YV1423A | Metro Back-to-School Shot Clinic | Administered |
| 7551432 | WARSAME | HASSAN | A | 01/01/2018 | M | ABDI, HALIMA | 1502 Arcade Ave Apt 4 | 08/09/2023 | 21 | Varicella | SY5988A | Metro Back-to-School Shot Clinic | Administered |
| 7551432 | WARSAME | HASSAN | A | 01/01/2018 | M | ABDI, HALIMA | 1502 Arcade Ave Apt 4 | 08/09/2023 | 83 | Hep A, ped/adol, 2 dose | FR6372 | Metro Back-to-School Shot Clinic | Administered |
| 7551432 | WARSAME | HASSAN | A | 01/01/2018 | M | ABDI, HALIMA | 1502 Arcade Ave Apt 4 | 08/09/2023 | 83 | Hep A, ped/adol, 2 dose | RX6781A | Metro Back-to-School Shot Clinic | Administered |

## load\_workbook\_v6.xlsx

[Open the file](inputs/load_workbook_v6.xlsx) · Excel workbook, 18 KB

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

… (more columns in the original file)

**Sheet: Immunizations**

| Action | EHR row ID | A-number | Last name | First name | Date given | CVX | Vaccine | Lot | Source type | Vaccine as written | Date as written | Source page | Row status | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (321 more rows in the original file)

**Sheet: Results**

| A-number | Last name | First name | Test | Date collected or placed | Date read | Result | Value | Unit | Interpretation | Source page | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Treatments**

| A-number | Last name | First name | Medicine or course | Start date | End date | Dose and status | Source page | Comment |
|---|---|---|---|---|---|---|---|---|

**Sheet: History**

| A-number | Last name | First name | Condition | Year | Status | Reported or diagnosed by | Source page | Comment |
|---|---|---|---|---|---|---|---|---|

**Sheet: Exceptions**

| No. | A-number | Last name | First name | What is open or was found | What was done in this load | Who needs to act | Holds up Thursday (Y/N) |
|---|---|---|---|---|---|---|---|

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

## packet\_B\_BAHATI.pdf

[Open the file](inputs/packet_B_BAHATI.pdf) · PDF, 707 KB

```
--- page 1 of 11 ---
Southern Parkway Community Health Center
Family intake and chart update sheet
Family
BAHATI
Packet
B
Address
4806 Southern Pkwy Apt 12, Louisville KY 40214
Phone
502-555-0143
Language
Swahili Interpreter needed: YES
Entry to US
09/12/2023 Refugee
Race / ethnicity
(self-reported, whole
family)
Black or African American / Not Hispanic or Latino
Parent / guardian for
minors
MAPENDO, FURAHA (mother)
Household members. Names, DOB and A-number copied from the I-94.
I-94 surname
I-94 given name(s)
Called
DOB (I-94)
Sex
A-number
Born in
Citizen of
BAHATI
MUGISHA
Mugisha
01/01/1986
M
A221-884-310
DR Congo
DR Congo
MAPENDO
FURAHA
Furaha
06/12/1990
F
A221-884-311
DR Congo
DR Congo
BAHATI
GRACE NEEMA
Neema
03/09/2015
F
A221-884-312
Burundi
DR Congo
BAHATI
ESPOIR
Espoir
02/05/2016
M
A221-884-313
Burundi
DR Congo
BAHATI
ESPERANCE
Espe
11/03/2018
F
A221-884-314
Burundi
DR Congo
Conditions and medicines the family told us about
Who
Condition
Medicines
Mugisha
none reported
none
Furaha
none reported
none
Neema
none reported
none
Espoir
none reported
none
Espe
none reported
none
Papers the family brought (copied, originals returned)
-  Vaccination cards x 3 (children), Burundi
-  Vaccination card, mother
-  DS-3025 worksheets x 5
-  Overseas medical summary
Taken by: B. Pena, registration      Date: 08/18/2026
SPCHC scan  Packet B  p. 1 of 11

--- page 2 of 11 ---
SPCHC scan  Packet B  p. 2 of 11

--- page 3 of 11 ---
SPCHC scan  Packet B  p. 3 of 11

--- page 4 of 11 ---
SPCHC scan  Packet B  p. 4 of 11

--- page 5 of 11 ---
SPCHC scan  Packet B  p. 5 of 11

--- page 6 of 11 ---
U.S. Department of State
VACCINATION DOCUMENTATION WORKSHEET
For use with DS-2054     Form DS-3025
Name (Last, First, MI)
BAHATI, MUGISHA
Exam date (mm-dd-yyyy)
03-15-2023
Birth date (mm-dd-yyyy)
01-01-1986
Alien (case) number
A221-884-310
Birthplace
DR Congo
Panel site
IOM Migration Health Clinic,
Bujumbura
1. Immunization record
Vaccine
Vaccine history transferred from a written record
(mm/dd/yyyy)
Vaccine given by panel
physician (mm/dd/yyyy)
Waiver / remarks
1
2
3
4
1
2
DTP / DTaP / DT
Td / Tdap
03/15/2023
04/19/2023
Polio, oral (OPV)
Polio, inactivated
(IPV)
MMR
03/15/2023
04/19/2023
Measles
Measles-rubella
Mumps
Rubella
Rotavirus
Hib
Hepatitis A
Not routinely available
Hepatitis B
03/15/2023
04/19/2023
Meningococcal
Not age appropriate
Varicella
Not routinely available
Pneumococcal
Influenza
Not routinely available
BCG
2. Results
[X] Vaccine history incomplete; applicant may be eligible for blanket waiver(s) as indicated above
No vaccination card presented at the exam.
Panel physician signature: (signed)        Date: 03-15-2023
SPCHC scan  Packet B  p. 6 of 11

--- page 7 of 11 ---
U.S. Department of State
VACCINATION DOCUMENTATION WORKSHEET
For use with DS-2054     Form DS-3025
Name (Last, First, MI)
MAPENDO, FURAHA
Exam date (mm-dd-yyyy)
03-15-2023
Birth date (mm-dd-yyyy)
06-12-1990
Alien (case) number
A221-884-311
Birthplace
DR Congo
Panel site
IOM Migration Health Clinic,
Bujumbura
1. Immunization record
Vaccine
Vaccine history transferred from a written record
(mm/dd/yyyy)
Vaccine given by panel
physician (mm/dd/yyyy)
Waiver / remarks
1
2
3
4
1
2
DTP / DTaP / DT
Td / Tdap
03/15/2023
04/19/2023
Polio, oral (OPV)
Polio, inactivated
(IPV)
MMR
03/15/2023
04/19/2023
Measles
Measles-rubella
Mumps
Rubella
Rotavirus
Hib
Hepatitis A
Not routinely available
Hepatitis B
03/15/2023
04/19/2023
Meningococcal
Not age appropriate
Varicella
VH (had chickenpox as a
child, per patient)
Pneumococcal
Influenza
Not routinely available
BCG
2. Results
[X] Vaccine history incomplete; applicant may be eligible for blanket waiver(s) as indicated above
No vaccination card presented at the exam.
Panel physician signature: (signed)        Date: 03-15-2023
SPCHC scan  Packet B  p. 7 of 11

--- page 8 of 11 ---
U.S. Department of State
VACCINATION DOCUMENTATION WORKSHEET
For use with DS-2054     Form DS-3025
Name (Last, First, MI)
BAHATI, GRACE NEEMA
Exam date (mm-dd-yyyy)
03-15-2023
Birth date (mm-dd-yyyy)
03-09-2015
Alien (case) number
A221-884-312
Birthplace
Burundi
Panel site
IOM Migration Health Clinic,
Bujumbura
1. Immunization record
Vaccine
Vaccine history transferred from a written record
(mm/dd/yyyy)
Vaccine given by panel
physician (mm/dd/yyyy)
Waiver / remarks
1
2
3
4
1
2
DTP / DTaP / DT
04/22/2015
03/06/2015
08/07/2015
Td / Tdap
03/15/2023
Polio, oral (OPV)
11/03/2015
04/22/2015
03/06/2015
08/07/2015
Polio, inactivated
(IPV)
03/15/2023
MMR
03/15/2023
04/19/2023
Measles
11/12/2015
09/21/2016
Measles-rubella
Mumps
Rubella
Rotavirus
04/22/2015
03/06/2015
Hib
04/22/2015
03/06/2015
08/07/2015
Hepatitis A
Not routinely available
Hepatitis B
04/22/2015
03/06/2015
08/07/2015
Meningococcal
Not age appropriate
Varicella
Not routinely available
Pneumococcal
04/22/2015
03/06/2015
08/07/2015
Influenza
Not routinely available
BCG
11/03/2015
2. Results
[X] Vaccine history incomplete; applicant may be eligible for blanket waiver(s) as indicated above
Section 1 history columns transferred by clinic clerk from the card presented at the exam.
Panel physician signature: (signed)        Date: 03-15-2023
SPCHC scan  Packet B  p. 8 of 11

--- page 9 of 11 ---
U.S. Department of State
VACCINATION DOCUMENTATION WORKSHEET
For use with DS-2054     Form DS-3025
Name (Last, First, MI)
BAHATI, ESPOIR
Exam date (mm-dd-yyyy)
03-15-2023
Birth date (mm-dd-yyyy)
02-05-2016
Alien (case) number
A221-884-313
Birthplace
Burundi
Panel site
IOM Migration Health Clinic,
Bujumbura
1. Immunization record
Vaccine
Vaccine history transferred from a written record
(mm/dd/yyyy)
Vaccine given by panel
physician (mm/dd/yyyy)
Waiver / remarks
1
2
3
4
1
2
DTP / DTaP / DT
03/23/2016
04/05/2016
06/15/2016
Td / Tdap
03/15/2023
Polio, oral (OPV)
08/02/2016
03/23/2016
04/05/2016
06/15/2016
Polio, inactivated
(IPV)
03/15/2023
MMR
03/15/2023
04/19/2023
Measles
11/16/2016
09/08/2017
Measles-rubella
Mumps
Rubella
Rotavirus
03/23/2016
04/05/2016
Hib
03/23/2016
04/05/2016
06/15/2016
Hepatitis A
Not routinely available
Hepatitis B
03/23/2016
04/05/2016
06/15/2016
Meningococcal
Not age appropriate
Varicella
Not routinely available
Pneumococcal
03/23/2016
04/05/2016
06/15/2016
Influenza
Not routinely available
BCG
08/02/2016
2. Results
[X] Vaccine history incomplete; applicant may be eligible for blanket waiver(s) as indicated above
Section 1 history columns transferred by clinic clerk from the card presented at the exam.
Panel physician signature: (signed)        Date: 03-15-2023
SPCHC scan  Packet B  p. 9 of 11

--- page 10 of 11 ---
U.S. Department of State
VACCINATION DOCUMENTATION WORKSHEET
For use with DS-2054     Form DS-3025
Name (Last, First, MI)
BAHATI, ESPERANCE
Exam date (mm-dd-yyyy)
03-15-2023
Birth date (mm-dd-yyyy)
11-03-2018
Alien (case) number
A221-884-314
Birthplace
Burundi
Panel site
IOM Migration Health Clinic,
Bujumbura
1. Immunization record
Vaccine
Vaccine history transferred from a written record
(mm/dd/yyyy)
Vaccine given by panel
physician (mm/dd/yyyy)
Waiver / remarks
1
2
3
4
1
2
DTP / DTaP / DT
12/19/2018
01/23/2019
02/27/2019
Td / Tdap
Polio, oral (OPV)
05/11/2018
12/19/2018
01/23/2019
02/27/2019
Polio, inactivated
(IPV)
02/27/2019
03/15/2023
MMR
03/15/2023
04/19/2023
Measles
Measles-rubella
07/08/2019
05/13/2020
Mumps
Rubella
Rotavirus
12/19/2018
01/23/2019
Hib
12/19/2018
01/23/2019
02/27/2019
Hepatitis A
Not routinely available
Hepatitis B
12/19/2018
01/23/2019
02/27/2019
Meningococcal
Not age appropriate
Varicella
Not routinely available
Pneumococcal
12/19/2018
01/23/2019
02/27/2019
Influenza
Not routinely available
BCG
05/11/2018
2. Results
[X] Vaccine history incomplete; applicant may be eligible for blanket waiver(s) as indicated above
Section 1 history columns transferred by clinic clerk from the card presented at the exam.
Panel physician signature: (signed)        Date: 03-15-2023
SPCHC scan  Packet B  p. 10 of 11

--- page 11 of 11 ---
Overseas medical examination: family summary
IOM Migration Health Clinic, Bujumbura     Examination 15-MAR-2023     Pre-departure 08-SEP-2023
Name
IGRA (QFT-Plus)
15-MAR-2023
Chest x-ray
16-MAR-2023
RPR
15-MAR-2023
HBsAg
15-MAR-2023
Hb (g/L)
15-MAR-2023
BAHATI, MUGISHA
Positive
Normal
Non-reactive
Negative
not done
MAPENDO, FURAHA
Negative
Normal
Non-reactive
POSITIVE
not done
BAHATI, GRACE
Negative
not done
not done
Negative
121
BAHATI, ESPOIR
Negative
not done
not done
Negative
118
BAHATI, ESPERANCE
Negative
not done
not done
Negative
104
Pre-departure presumptive treatment, directly observed, 08-SEP-2023
Name
Albendazole 400 mg x1
Ivermectin, by weight x1
Praziquantel, by weight x1
BAHATI, MUGISHA
given
given
given
MAPENDO, FURAHA
given
given
given
BAHATI, GRACE
given
given
given
BAHATI, ESPOIR
given
given
given
BAHATI, ESPERANCE
given
given
given
Remarks
BAHATI, MUGISHA: Class B2 TB, latent TB infection. Isoniazid + rifapentine (3HP) weekly, directly observed, 12 of 12 doses,
05-APR-2023 to 21-JUN-2023. Treatment completed.
MAPENDO, FURAHA: HBsAg positive. Counselled. Follow up after arrival.
SPCHC scan  Packet B  p. 11 of 11
```

## packet\_R\_RODRIGUEZ.pdf

[Open the file](inputs/packet_R_RODRIGUEZ.pdf) · PDF, 338 KB

```
--- page 1 of 6 ---
Southern Parkway Community Health Center
Family intake and chart update sheet
Family
RODRIGUEZ
Packet
R
Address
7411 Yorktown Rd, Louisville KY 40214
Phone
502-555-0129
Language
Spanish Interpreter needed: YES
Entry to US
09/20/2022 Parolee
Race / ethnicity
(self-reported, whole
family)
White / Hispanic or Latino
Parent / guardian for
minors
PEREZ LEYVA, YANISLEIDYS (mother)
Household members. Names, DOB and A-number copied from the I-94.
I-94 surname
I-94 given name(s)
Called
DOB (I-94)
Sex
A-number
Born in
Citizen of
RODRIGUEZ
FONSECA
YOEL
Yoel
08/04/1987
M
A246-930-118
Cuba
Cuba
PEREZ LEYVA
YANISLEIDYS
Yani
11/30/1989
F
A246-930-119
Cuba
Cuba
RODRIGUEZ
PEREZ
DANIELA
Dani
05/17/2012
F
A246-930-120
Cuba
Cuba
RODRIGUEZ
PEREZ
LEO MARCEL
Leo
02/11/2019
M
A246-930-121
Cuba
Cuba
Conditions and medicines the family told us about
Who
Condition
Medicines
Yoel
none reported
none
Yani
none reported
none
Dani
none reported
none
Leo
Asthma, since 2021 (diagnosed in Cuba, per mother)
Albuterol inhaler as needed, since 2021
Papers the family brought (copied, originals returned)
-  Carné de salud x 2 (children), Cuba
-  Florida registry printout
-  Screening results, Miami clinic
Taken by: B. Pena, registration      Date: 08/27/2026
SPCHC scan  Packet R  p. 1 of 6

--- page 2 of 6 ---
SPCHC scan  Packet R  p. 2 of 6

--- page 3 of 6 ---
SPCHC scan  Packet R  p. 3 of 6

--- page 4 of 6 ---
Florida State Immunization Registry: Patient Record
Printed 06/02/2025 by Flagami Family Clinic, Miami FL     (dates mm/dd/yyyy)
RODRIGUEZ PEREZ, DANIELA     DOB 05/17/2012    Sex F
Historical (entered from foreign record)
Dates
BCG
05/17/2012
Hep B
05/18/2012, 07/19/2012, 09/20/2012, 11/22/2012
DTP
07/19/2012, 09/20/2012, 11/22/2012, 11/19/2013
Hib
07/19/2012, 09/20/2012, 11/22/2012, 11/19/2013
Polio, oral
07/03/2013, 09/05/2013, 06/03/2014, 08/05/2014, 05/03/2015, 07/05/2015, 06/05/2021
MMR
05/21/2013, 06/14/2018
DT
06/14/2018
Administered in Florida
Date
Lot
Provider
Varicella
11/15/2022
LB5448A
Flagami Family Clinic
Hep A, ped/adol
11/15/2022
TA4748
Flagami Family Clinic
Varicella
02/21/2023
YY1336B
Flagami Family Clinic
Hep A, ped/adol
05/23/2023
RV9650
Flagami Family Clinic
Tdap
05/23/2023
WT8958
Flagami Family Clinic
MenACWY (Menveo)
05/23/2023
BC9484B
Flagami Family Clinic
HPV9
05/23/2023
KM6989B
Flagami Family Clinic
HPV9
11/28/2023
HS5385B
Flagami Family Clinic
SPCHC scan  Packet R  p. 4 of 6

--- page 5 of 6 ---
Florida State Immunization Registry: Patient Record
Printed 06/02/2025 by Flagami Family Clinic, Miami FL     (dates mm/dd/yyyy)
RODRIGUEZ PEREZ, LEO MARCEL    DOB 02/11/2019    Sex M
Historical (entered from foreign record)
Dates
BCG
11/02/2019
Hep B
12/02/2019, 11/04/2019, 06/13/2019, 08/15/2019
DTP
11/04/2019, 06/13/2019, 08/15/2019, 08/13/2020
Hib
11/04/2019, 06/13/2019, 08/15/2019, 08/13/2020
IPV
06/13/2019, 10/10/2019
MMR
02/13/2020
Polio, oral
04/03/2021, 06/05/2021
Administered in Florida
Date
Lot
Provider
Varicella
11/15/2022
LK6288
Flagami Family Clinic
Hep A, ped/adol
11/15/2022
AC6840B
Flagami Family Clinic
Varicella
02/21/2023
SL1984
Flagami Family Clinic
Hep A, ped/adol
05/23/2023
DA5451B
Flagami Family Clinic
DTaP-IPV (Kinrix)
05/23/2023
XH7978B
Flagami Family Clinic
MMR
05/23/2023
EL2324
Flagami Family Clinic
RODRIGUEZ FONSECA, YOEL     DOB 08/04/1987    Sex M
Administered in Florida
Date
Lot
Provider
Tdap
11/15/2022
JE8487A
Flagami Family Clinic
MMR
11/15/2022
FF2280
Flagami Family Clinic
PEREZ LEYVA, YANISLEIDYS     DOB 11/30/1989    Sex F
Administered in Florida
Date
Lot
Provider
Tdap
11/15/2022
BS9429B
Flagami Family Clinic
MMR
11/15/2022
CD5516
Flagami Family Clinic
SPCHC scan  Packet R  p. 5 of 6

--- page 6 of 6 ---
Flagami Family Clinic, Miami FL: new arrival screening results
Dates mm/dd/yyyy
Name
Test
Collected / placed
Read
Result
RODRIGUEZ FONSECA, YOEL
TST (Tubersol 5 TU)
11/15/2022 10:10
11/19/2022 11:30
0 mm,
negative
PEREZ LEYVA, YANISLEIDYS
TST (Tubersol 5 TU)
11/15/2022 10:15
11/17/2022 14:40
0 mm,
negative
RODRIGUEZ PEREZ, DANIELA
QuantiFERON-TB Gold Plus
11/15/2022
Negative
RODRIGUEZ PEREZ, LEO
QuantiFERON-TB Gold Plus
11/15/2022
Negative
RODRIGUEZ FONSECA, YOEL
Hepatitis B surface antigen
11/15/2022
Negative
PEREZ LEYVA, YANISLEIDYS
Hepatitis B surface antigen
11/15/2022
Negative
RODRIGUEZ PEREZ, DANIELA
Hepatitis B surface antigen
11/15/2022
Negative
RODRIGUEZ PEREZ, LEO
Hepatitis B surface antigen
11/15/2022
Negative
RODRIGUEZ PEREZ, LEO
Lead, blood, venous
11/15/2022
2.8 mcg/dL
SPCHC scan  Packet R  p. 6 of 6
```

## packet\_T\_TESFAY.pdf

[Open the file](inputs/packet_T_TESFAY.pdf) · PDF, 349 KB

```
--- page 1 of 8 ---
Southern Parkway Community Health Center
Family intake and chart update sheet
Family
TESFAY
Packet
T
Address
5219 S 3rd St, Louisville KY 40214
Phone
502-555-0167
Language
Tigrinya Interpreter needed: YES
Entry to US
06/18/2024 Refugee
Race / ethnicity
(self-reported, whole
family)
Black or African American / Not Hispanic or Latino
Parent / guardian for
minors
HAGOS, LETEBRHAN (mother)
Household members. Names, DOB and A-number copied from the I-94.
I-94 surname
I-94 given name(s)
Called
DOB (I-94)
Sex
A-number
Born in
Citizen of
GEBREMEDHIN
TESFAY
Tesfay
09/22/1984
M
A240-117-652
Eritrea
Eritrea
HAGOS
LETEBRHAN
Letish
02/03/1989
F
A240-117-653
Eritrea
Eritrea
TESFAY
NATNAEL
Nati
10/09/2015
M
A240-117-654
Ethiopia
Eritrea
TESFAY
RAHWA
Rahwa
12/17/2018
F
A240-117-655
Ethiopia
Eritrea
Conditions and medicines the family told us about
Who
Condition
Medicines
Tesfay
High blood pressure, since 2019 (told by camp clinic)
Amlodipine 5 mg once daily, since 2019
Letish
none reported
none
Nati
none reported
none
Rahwa
none reported
none
Papers the family brought (copied, originals returned)
-  Immunization cards x 2 (children), Ethiopia
-  DS-3025 worksheets x 4
-  Overseas medical summary
Taken by: B. Pena, registration      Date: 08/18/2026
SPCHC scan  Packet T  p. 1 of 8

--- page 2 of 8 ---
SPCHC scan  Packet T  p. 2 of 8

--- page 3 of 8 ---
SPCHC scan  Packet T  p. 3 of 8

--- page 4 of 8 ---
U.S. Department of State
VACCINATION DOCUMENTATION WORKSHEET
For use with DS-2054     Form DS-3025
Name (Last, First, MI)
GEBREMEDHIN, TESFAY
Exam date (mm-dd-yyyy)
02-14-2024
Birth date (mm-dd-yyyy)
09-22-1984
Alien (case) number
A240-117-652
Birthplace
Eritrea
Panel site
IOM Migration Health Clinic, Addis
Ababa
1. Immunization record
Vaccine
Vaccine history transferred from a written record
(mm/dd/yyyy)
Vaccine given by panel
physician (mm/dd/yyyy)
Waiver / remarks
1
2
3
4
1
2
DTP / DTaP / DT
Td / Tdap
02/14/2024
03/13/2024
Polio, oral (OPV)
Polio, inactivated
(IPV)
MMR
02/14/2024
03/13/2024
Measles
Measles-rubella
Mumps
Rubella
Rotavirus
Hib
Hepatitis A
Not routinely available
Hepatitis B
02/14/2024
03/13/2024
Meningococcal
Not age appropriate
Varicella
Not routinely available
Pneumococcal
Influenza
Not routinely available
BCG
2. Results
[X] Vaccine history incomplete; applicant may be eligible for blanket waiver(s) as indicated above
No vaccination card presented at the exam.
Panel physician signature: (signed)        Date: 02-14-2024
SPCHC scan  Packet T  p. 4 of 8

--- page 5 of 8 ---
U.S. Department of State
VACCINATION DOCUMENTATION WORKSHEET
For use with DS-2054     Form DS-3025
Name (Last, First, MI)
HAGOS, LETEBRHAN
Exam date (mm-dd-yyyy)
02-14-2024
Birth date (mm-dd-yyyy)
02-03-1989
Alien (case) number
A240-117-653
Birthplace
Eritrea
Panel site
IOM Migration Health Clinic, Addis
Ababa
1. Immunization record
Vaccine
Vaccine history transferred from a written record
(mm/dd/yyyy)
Vaccine given by panel
physician (mm/dd/yyyy)
Waiver / remarks
1
2
3
4
1
2
DTP / DTaP / DT
Td / Tdap
02/14/2024
03/13/2024
Polio, oral (OPV)
Polio, inactivated
(IPV)
MMR
02/14/2024
03/13/2024
Measles
Measles-rubella
Mumps
Rubella
Rotavirus
Hib
Hepatitis A
Not routinely available
Hepatitis B
02/14/2024
03/13/2024
Meningococcal
Not age appropriate
Varicella
Not routinely available
Pneumococcal
Influenza
Not routinely available
BCG
2. Results
[X] Vaccine history incomplete; applicant may be eligible for blanket waiver(s) as indicated above
No vaccination card presented at the exam.
Panel physician signature: (signed)        Date: 02-14-2024
SPCHC scan  Packet T  p. 5 of 8

--- page 6 of 8 ---
U.S. Department of State
VACCINATION DOCUMENTATION WORKSHEET
For use with DS-2054     Form DS-3025
Name (Last, First, MI)
TESFAY, NATNAEL
Exam date (mm-dd-yyyy)
02-14-2024
Birth date (mm-dd-yyyy)
10-09-2015
Alien (case) number
A240-117-654
Birthplace
Ethiopia
Panel site
IOM Migration Health Clinic, Addis
Ababa
1. Immunization record
Vaccine
Vaccine history transferred from a written record
(mm/dd/yyyy)
Vaccine given by panel
physician (mm/dd/yyyy)
Waiver / remarks
1
2
3
4
1
2
DTP / DTaP / DT
03/13/2016
04/15/2016
05/20/2016
Td / Tdap
02/14/2024
Polio, oral (OPV)
01/29/2016
03/13/2016
04/15/2016
05/20/2016
Polio, inactivated
(IPV)
05/20/2016
02/14/2024
MMR
02/14/2024
03/13/2024
Measles
date unclear
Measles-rubella
Mumps
Rubella
Rotavirus
03/13/2016
04/15/2016
Hib
03/13/2016
04/15/2016
05/20/2016
Hepatitis A
Not routinely available
Hepatitis B
03/13/2016
04/15/2016
05/20/2016
Meningococcal
Not age appropriate
Varicella
Not routinely available
Pneumococcal
03/13/2016
04/15/2016
05/20/2016
Influenza
Not routinely available
BCG
01/29/2016
2. Results
[X] Vaccine history incomplete; applicant may be eligible for blanket waiver(s) as indicated above
Section 1 history columns transferred by clinic clerk from the card presented at the exam.
Panel physician signature: (signed)        Date: 02-14-2024
SPCHC scan  Packet T  p. 6 of 8

--- page 7 of 8 ---
U.S. Department of State
VACCINATION DOCUMENTATION WORKSHEET
For use with DS-2054     Form DS-3025
Name (Last, First, MI)
TESFAY, RAHWA
Exam date (mm-dd-yyyy)
02-14-2024
Birth date (mm-dd-yyyy)
12-17-2018
Alien (case) number
A240-117-655
Birthplace
Ethiopia
Panel site
IOM Migration Health Clinic, Addis
Ababa
1. Immunization record
Vaccine
Vaccine history transferred from a written record
(mm/dd/yyyy)
Vaccine given by panel
physician (mm/dd/yyyy)
Waiver / remarks
1
2
3
4
1
2
DTP / DTaP / DT
05/22/2019
06/27/2019
08/02/2019
Td / Tdap
Polio, oral (OPV)
04/09/2019
05/22/2019
06/27/2019
08/02/2019
Polio, inactivated
(IPV)
08/02/2019
02/14/2024
MMR
02/14/2024
03/13/2024
Measles
01/07/2020
07/16/2020
Measles-rubella
Mumps
Rubella
Rotavirus
05/22/2019
06/27/2019
Hib
05/22/2019
06/27/2019
08/02/2019
Hepatitis A
Not routinely available
Hepatitis B
05/22/2019
06/27/2019
08/02/2019
Meningococcal
Not age appropriate
Varicella
Not routinely available
Pneumococcal
05/22/2019
06/27/2019
08/02/2019
Influenza
Not routinely available
BCG
04/09/2019
2. Results
[X] Vaccine history incomplete; applicant may be eligible for blanket waiver(s) as indicated above
Section 1 history columns transferred by clinic clerk from the card presented at the exam.
Panel physician signature: (signed)        Date: 02-14-2024
SPCHC scan  Packet T  p. 7 of 8

--- page 8 of 8 ---
Overseas medical examination: family summary
IOM Migration Health Clinic, Addis Ababa     Examination 14-FEB-2024     Pre-departure 14-JUN-2024
Name
IGRA (QFT-Plus)
14-FEB-2024
Chest x-ray
15-FEB-2024
RPR
14-FEB-2024
HBsAg
14-FEB-2024
Hb (g/L)
14-FEB-2024
GEBREMEDHIN, TESFAY
Negative
Normal
Non-reactive
Negative
not done
HAGOS, LETEBRHAN
Negative
Normal
Non-reactive
Negative
not done
TESFAY, NATNAEL
Negative
not done
not done
Negative
126
TESFAY, RAHWA
Indeterminate (low
mitogen control)
not done
not done
Negative
109
Pre-departure presumptive treatment, directly observed, 14-JUN-2024
Name
Albendazole 400 mg x1
Ivermectin, by weight x1
Praziquantel, by weight x1
GEBREMEDHIN, TESFAY
given
given
given
HAGOS, LETEBRHAN
given
given
not given, unwell
TESFAY, NATNAEL
given
given
given
TESFAY, RAHWA
given
given
given
Remarks
No TB classification for any member.
SPCHC scan  Packet T  p. 8 of 8
```

## packet\_W\_WARSAME.pdf

[Open the file](inputs/packet_W_WARSAME.pdf) · PDF, 515 KB

```
--- page 1 of 10 ---
Southern Parkway Community Health Center
Family intake and chart update sheet
Family
WARSAME
Packet
W
Address
1502 Arcade Ave Apt 4, Louisville KY 40215
Phone
502-555-0188
Language
Somali Interpreter needed: YES
Entry to US
10/25/2022 Refugee
Race / ethnicity
(self-reported, whole
family)
Black or African American / Not Hispanic or Latino
Parent / guardian for
minors
ABDI, HALIMA YUSUF (mother)
Household members. Names, DOB and A-number copied from the I-94.
I-94 surname
I-94 given name(s)
Called
DOB (I-94)
Sex
A-number
Born in
Citizen of
ABDI
HALIMA YUSUF
Halima
01/01/1992
F
A218-655-093
Somalia
Somalia
WARSAME
FADUMO ABDI
Fadumo
01/01/2015
F
A218-655-094
Kenya
Somalia
WARSAME
HASSAN ABDI
Hassan
01/01/2018
M
A218-655-095
Kenya
Somalia
WARSAME
HUSSEIN ABDI
Hussein
01/01/2018
M
A218-655-096
Kenya
Somalia
Conditions and medicines the family told us about
Who
Condition
Medicines
Halima
none reported
none
Fadumo
none reported
none
Hassan
none reported
none
Hussein
none reported
none
Papers the family brought (copied, originals returned)
-  Mother & Child booklets x 3 (immunization page only), Kenya
-  DS-3025 worksheets x 4
-  Overseas medical summary
-  Shot clinic slips x 2, August 2023
Taken by: B. Pena, registration      Date: 08/25/2026
SPCHC scan  Packet W  p. 1 of 10

--- page 2 of 10 ---
SPCHC scan  Packet W  p. 2 of 10

--- page 3 of 10 ---
SPCHC scan  Packet W  p. 3 of 10

--- page 4 of 10 ---
SPCHC scan  Packet W  p. 4 of 10

--- page 5 of 10 ---
U.S. Department of State
VACCINATION DOCUMENTATION WORKSHEET
For use with DS-2054     Form DS-3025
Name (Last, First, MI)
ABDI, HALIMA YUSUF
Exam date (mm-dd-yyyy)
06-15-2022
Birth date (mm-dd-yyyy)
01-01-1992
Alien (case) number
A218-655-093
Birthplace
Somalia
Panel site
IOM Migration Health Clinic, Nairobi
1. Immunization record
Vaccine
Vaccine history transferred from a written record
(mm/dd/yyyy)
Vaccine given by panel
physician (mm/dd/yyyy)
Waiver / remarks
1
2
3
4
1
2
DTP / DTaP / DT
Td / Tdap
06/15/2022
07/20/2022
Polio, oral (OPV)
Polio, inactivated
(IPV)
MMR
06/15/2022
07/20/2022
Measles
Measles-rubella
Mumps
Rubella
Rotavirus
Hib
Hepatitis A
Not routinely available
Hepatitis B
06/15/2022
07/20/2022
Meningococcal
Not age appropriate
Varicella
VH (had chickenpox as a
child, per patient)
Pneumococcal
Influenza
Not routinely available
BCG
2. Results
[X] Vaccine history incomplete; applicant may be eligible for blanket waiver(s) as indicated above
No vaccination card presented at the exam.
Panel physician signature: (signed)        Date: 06-15-2022
SPCHC scan  Packet W  p. 5 of 10

--- page 6 of 10 ---
U.S. Department of State
VACCINATION DOCUMENTATION WORKSHEET
For use with DS-2054     Form DS-3025
Name (Last, First, MI)
WARSAME, FADUMO ABDI
Exam date (mm-dd-yyyy)
06-15-2022
Birth date (mm-dd-yyyy)
01-01-2015
Alien (case) number
A218-655-094
Birthplace
Kenya
Panel site
IOM Migration Health Clinic, Nairobi
1. Immunization record
Vaccine
Vaccine history transferred from a written record
(mm/dd/yyyy)
Vaccine given by panel
physician (mm/dd/yyyy)
Waiver / remarks
1
2
3
4
1
2
DTP / DTaP / DT
12/02/2014
01/06/2015
02/10/2015
Td / Tdap
06/15/2022
Polio, oral (OPV)
10/20/2014
12/02/2014
01/06/2015
02/10/2015
Polio, inactivated
(IPV)
06/15/2022
MMR
06/15/2022
07/20/2022
Measles
07/22/2015
04/20/2016
Measles-rubella
05/18/2016
Mumps
Rubella
Rotavirus
12/02/2014
01/06/2015
Hib
12/02/2014
01/06/2015
02/10/2015
Hepatitis A
Not routinely available
Hepatitis B
12/02/2014
01/06/2015
02/10/2015
Meningococcal
Not age appropriate
Varicella
Not routinely available
Pneumococcal
12/02/2014
01/06/2015
02/10/2015
Influenza
Not routinely available
BCG
10/20/2014
2. Results
[X] Vaccine history incomplete; applicant may be eligible for blanket waiver(s) as indicated above
Section 1 history columns transferred by clinic clerk from the card presented at the exam.
Panel physician signature: (signed)        Date: 06-15-2022
SPCHC scan  Packet W  p. 6 of 10

--- page 7 of 10 ---
U.S. Department of State
VACCINATION DOCUMENTATION WORKSHEET
For use with DS-2054     Form DS-3025
Name (Last, First, MI)
WARSAME, HASSAN ABDI
Exam date (mm-dd-yyyy)
06-15-2022
Birth date (mm-dd-yyyy)
01-01-2018
Alien (case) number
A218-655-095
Birthplace
Kenya
Panel site
IOM Migration Health Clinic, Nairobi
1. Immunization record
Vaccine
Vaccine history transferred from a written record
(mm/dd/yyyy)
Vaccine given by panel
physician (mm/dd/yyyy)
Waiver / remarks
1
2
3
4
1
2
DTP / DTaP / DT
04/24/2018
05/29/2018
07/03/2018
Td / Tdap
Polio, oral (OPV)
03/10/2018
04/24/2018
05/29/2018
07/03/2018
Polio, inactivated
(IPV)
07/03/2018
06/15/2022
MMR
06/15/2022
07/20/2022
Measles
Measles-rubella
12/11/2018
09/17/2019
Mumps
Rubella
Rotavirus
04/24/2018
05/29/2018
Hib
04/24/2018
05/29/2018
07/03/2018
Hepatitis A
Not routinely available
Hepatitis B
04/24/2018
05/29/2018
07/03/2018
Meningococcal
Not age appropriate
Varicella
Not routinely available
Pneumococcal
04/24/2018
05/29/2018
07/03/2018
Influenza
Not routinely available
BCG
03/10/2018
2. Results
[X] Vaccine history incomplete; applicant may be eligible for blanket waiver(s) as indicated above
Section 1 history columns transferred by clinic clerk from the card presented at the exam.
Panel physician signature: (signed)        Date: 06-15-2022
SPCHC scan  Packet W  p. 7 of 10

--- page 8 of 10 ---
U.S. Department of State
VACCINATION DOCUMENTATION WORKSHEET
For use with DS-2054     Form DS-3025
Name (Last, First, MI)
WARSAME, HUSSEIN ABDI
Exam date (mm-dd-yyyy)
06-15-2022
Birth date (mm-dd-yyyy)
01-01-2018
Alien (case) number
A218-655-096
Birthplace
Kenya
Panel site
IOM Migration Health Clinic, Nairobi
1. Immunization record
Vaccine
Vaccine history transferred from a written record
(mm/dd/yyyy)
Vaccine given by panel
physician (mm/dd/yyyy)
Waiver / remarks
1
2
3
4
1
2
DTP / DTaP / DT
05/08/2018
06/12/2018
07/17/2018
Td / Tdap
Polio, oral (OPV)
03/22/2018
05/08/2018
06/12/2018
07/17/2018
Polio, inactivated
(IPV)
07/17/2018
06/15/2022
MMR
06/15/2022
07/20/2022
Measles
Measles-rubella
01/08/2019
Mumps
Rubella
Rotavirus
05/08/2018
06/12/2018
Hib
05/08/2018
06/12/2018
07/17/2018
Hepatitis A
Not routinely available
Hepatitis B
05/08/2018
06/12/2018
07/17/2018
Meningococcal
Not age appropriate
Varicella
Not routinely available
Pneumococcal
05/08/2018
06/12/2018
07/17/2018
Influenza
Not routinely available
BCG
03/22/2018
2. Results
[X] Vaccine history incomplete; applicant may be eligible for blanket waiver(s) as indicated above
Section 1 history columns transferred by clinic clerk from the card presented at the exam.
Panel physician signature: (signed)        Date: 06-15-2022
SPCHC scan  Packet W  p. 8 of 10

--- page 9 of 10 ---
Overseas medical examination: family summary
IOM Migration Health Clinic, Nairobi     Examination 15-JUN-2022     Pre-departure 21-OCT-2022
Name
IGRA (QFT-Plus)
15-JUN-2022
Chest x-ray
16-JUN-2022
RPR
15-JUN-2022
HBsAg
15-JUN-2022
Hb (g/L)
15-JUN-2022
ABDI, HALIMA
Negative
Normal
Non-reactive
Negative
not done
WARSAME, FADUMO
Negative
not done
not done
Negative
117
WARSAME, HASSAN
Negative
not done
not done
Negative
102
WARSAME, HUSSEIN
Negative
not done
not done
Negative
98
Pre-departure presumptive treatment, directly observed, 21-OCT-2022
Name
Albendazole 400 mg x1
Ivermectin, by weight x1
Praziquantel, by weight x1
ABDI, HALIMA
given
not given
given
WARSAME, FADUMO
given
given
given
WARSAME, HASSAN
given
given
given
WARSAME, HUSSEIN
given
given
given
Remarks
No TB classification for any member.
SPCHC scan  Packet W  p. 9 of 10

--- page 10 of 10 ---
Metro Back-to-School Shot Clinic     Southwest site, Louisville KY
Patient copy     Date of service 08/09/2023
Patient
WARSAME, HASSAN ABDI
DOB
01/01/2018
Guardian
ABDI, HALIMA
Grade
K
Vaccine
Route / site
Lot
VIS given
Varicella (Varivax)
SC, R arm
YV1423A
Yes
DTaP-IPV (Kinrix)
IM, L deltoid
DR1536
Yes
Hep A, pediatric (Havrix)
IM, R deltoid
FR6372
Yes
Doses reported to KYIR by this clinic.
Metro Back-to-School Shot Clinic     Southwest site, Louisville KY
Patient copy     Date of service 08/09/2023
Patient
WARSAME, HUSSEIN ABDI
DOB
01/01/2018
Guardian
ABDI, HALIMA
Grade
K
Vaccine
Route / site
Lot
VIS given
Varicella (Varivax)
SC, R arm
SY5988A
Yes
DTaP-IPV (Kinrix)
IM, L deltoid
LE7747A
Yes
Hep A, pediatric (Havrix)
IM, R deltoid
RX6781A
Yes
Doses reported to KYIR by this clinic.
SPCHC scan  Packet W  p. 10 of 10
```

## packet\_Z\_STANEKZAI.pdf

[Open the file](inputs/packet_Z_STANEKZAI.pdf) · PDF, 332 KB

```
--- page 1 of 4 ---
Southern Parkway Community Health Center
Family intake and chart update sheet
Family
STANEKZAI
Packet
Z
Address
3340 Rodeo Dr, Louisville KY 40219
Phone
502-555-0112
Language
Pashto Interpreter needed: YES
Entry to US
09/05/2021 Parolee (OAW), since
adjusted
Race / ethnicity
(self-reported, whole
family)
White / Not Hispanic or Latino
Parent / guardian for
minors
STANEKZAI, HAMIDULLAH (father)
Household members. Names, DOB and A-number copied from the I-94.
I-94 surname
I-94 given name(s)
Called
DOB (I-94)
Sex
A-number
Born in
Citizen of
STANEKZAI
HAMIDULLAH
Hamid
01/01/1988
M
A219-402-771
Afghanistan
Afghanistan
ZARMINA
FNU
Zarmina
01/01/1994
F
A219-402-772
Afghanistan
Afghanistan
STANEKZAI
IDRIS
Idris
06/10/2017
M
A219-402-773
Afghanistan
Afghanistan
STANEKZAI
HOSNA
Hosna
05/14/2019
F
A219-402-774
Afghanistan
Afghanistan
Conditions and medicines the family told us about
Who
Condition
Medicines
Hamid
none reported
none
Zarmina
none reported
none
Idris
none reported
none
Hosna
none reported
none
Papers the family brought (copied, originals returned)
-  Vaccination cards x 2 (children), Afghanistan
-  Safe Haven medical record
Taken by: B. Pena, registration      Date: 08/20/2026
SPCHC scan  Packet Z  p. 1 of 4

--- page 2 of 4 ---
SPCHC scan  Packet Z  p. 2 of 4

--- page 3 of 4 ---
SPCHC scan  Packet Z  p. 3 of 4

--- page 4 of 4 ---
Operation Allies Welcome: Safe Haven Medical Record
Camp Atterbury, Indiana     Family screening and vaccination visit 09/28/2021     (dates mm/dd/yyyy)
Name
DOB
Vaccine
Date
Mfr lot
Remarks
STANEKZAI, HAMIDULLAH
01/01/1988
MMR
09/28/2021
AT9260
STANEKZAI, HAMIDULLAH
01/01/1988
VAR
09/28/2021
JR1018
STANEKZAI, HAMIDULLAH
01/01/1988
Tdap
09/28/2021
JM4895B
ZARMINA, FNU
01/01/1994
Tdap
09/28/2021
HL4891B
ZARMINA, FNU
01/01/1994
MMR
09/28/2021
Deferred, pregnant
ZARMINA, FNU
01/01/1994
VAR
09/28/2021
Deferred, pregnant
STANEKZAI, IDRIS
06/10/2017
MMR
09/28/2021
NX8868A
STANEKZAI, IDRIS
06/10/2017
VAR
09/28/2021
PK6827
STANEKZAI, IDRIS
06/10/2017
IPV
09/28/2021
FX7985A
STANEKZAI, HOSNA
05/14/2019
MMR
09/28/2021
NY9788A
STANEKZAI, HOSNA
05/14/2019
VAR
09/28/2021
XD6264
STANEKZAI, HOSNA
05/14/2019
IPV
09/28/2021
CB9519
TB screening: QuantiFERON-TB Gold Plus, collected 09/28/2021
Name
Result
STANEKZAI, HAMIDULLAH
Negative
ZARMINA, FNU
Negative
STANEKZAI, IDRIS
Negative
STANEKZAI, HOSNA
Negative
Vaccination card held by the family was not reviewed at this site.
SPCHC scan  Packet Z  p. 4 of 4
```
