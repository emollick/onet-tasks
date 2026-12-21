# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-DS-04\_Counterparty\_Static\_Data\_Standard.docx

[Open the file](inputs/CR-DS-04_Counterparty_Static_Data_Standard.docx) · Word document, 41 KB

**Counterparty Static Data Standard**

CR-DS-04, Revision 6. Effective January 1, 2026. Owner: Nicholas George, Chief Credit Officer. Applies to the wholesale power and gas counterparties held in the Credit Risk Management System (CRMS).

#### 1. Scope

Each month-end the CRMS static and collateral extracts are reconciled to the sources below, and corrections are loaded before the final exposure run. The reconciliation covers every counterparty with STATUS = ACTIVE in the extract, and every collateral record held against one. Suspended and inactive records are not reconciled. Collateral posted by the company goes to CRMS through a separate Treasury interface and is not part of this work.

#### 2. Source of record

| **CRMS field**                                               | **Source of record**                     | **Rule**                                                                                                                                                                                            |
|--------------------------------------------------------------|------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| LEGAL_NAME                                                   | Agreement register                       | CRMS stores upper case, cut at 40 characters. Case, punctuation and the cut are not breaks.                                                                                                         |
| LEI                                                          | Agreement register                       | 20 characters, ISO 17442 check digits must pass.                                                                                                                                                    |
| AGMT_NO, AGMT_TYPE, NETTING                                  | Agreement register                       | The Active agreement. NETTING follows the close-out netting column.                                                                                                                                 |
| STATUS                                                       | Agreement register                       | If the only agreement is Terminated, load STATUS = SUSPENDED and limit 0.                                                                                                                           |
| CSA_THRESH_USD                                               | Agreement register and CSA rating tables | Fixed amount, or the table amount at the current rating. Blank means no collateral annex. Zero means an annex with full margining.                                                                  |
| CR_SUPP_TYPE, CR_ENTITY_LEI                                  | Treasury register                        | GTY and the guarantor's LEI while a guaranty is in force. Otherwise NONE and the counterparty's own LEI.                                                                                            |
| SP_RATING, MDY_RATING                                        | Ratings feed, matched on CR_ENTITY_LEI   | S&P long-term issuer credit rating and Moody's long-term rating, each in its own notation. Blank, NR and WR in the feed are all NR in CRMS, as is an entity with no feed record. Fitch is not used. |
| CR_GRADE, UNSEC_LIMIT_USD, OVR_FLAG, OVR_EXPIRY              | Derived                                  | Section 3.                                                                                                                                                                                          |
| Collateral records                                           | Treasury register                        | Section 4.                                                                                                                                                                                          |
| PARENT_GRP, SECTOR, CTRY, INT_SCORE, TNW_USD_MM, LAST_REVIEW | Annual credit review                     | Not part of the monthly reconciliation. Use as they stand.                                                                                                                                          |
| NET_EXP_USD                                                  | Preliminary exposure run                 | For information. Net of close-out netting where NETTING = Y, before collateral.                                                                                                                     |

#### 3. Derived fields

##### 3.1 Credit grade

CR_GRADE is taken from the S&P and Moody's ratings of the credit entity. If the two fall in different grades, the weaker grade applies. If only one agency rates the entity, use that one. If neither does, CR_GRADE is the internal score (INT_SCORE) already in CRMS. If there is no rating and no internal score, CR_GRADE is U.

| **Grade** | **S&P**     | **Moody's**  | **Cap, rated (USD)** | **Cap, internal score (USD)** | **Max % of TNW** |
|-----------|-------------|--------------|----------------------|-------------------------------|------------------|
| 1         | AAA to AA-  | Aaa to Aa3   | 75,000,000           | 40,000,000                    | 5%               |
| 2         | A+ to A-    | A1 to A3     | 50,000,000           | 25,000,000                    | 5%               |
| 3         | BBB+        | Baa1         | 30,000,000           | 15,000,000                    | 4%               |
| 4         | BBB         | Baa2         | 20,000,000           | 10,000,000                    | 4%               |
| 5         | BBB-        | Baa3         | 12,000,000           | 6,000,000                     | 3%               |
| 6         | BB+, BB     | Ba1, Ba2     | 5,000,000            | 2,500,000                     | 2%               |
| 7         | BB-, B+     | Ba3, B1      | 2,000,000            | 1,000,000                     | 1%               |
| 8         | B and below | B2 and below | 0                    | 0                             | 0%               |
| U         | Ungraded    | Ungraded     | 0                    | 0                             | 0%               |

##### 3.2 Unsecured limit

The policy cap is the lowest of the cap in the table, the stated percentage of the credit entity's tangible net worth (TNW_USD_MM), and, where a guaranty is in force, the guaranty amount. Round the cap down to the nearest \$100,000.

- If UNSEC_LIMIT_USD is above the cap, load the cap.

- If it is at or below the cap, leave it. The monthly load never raises a limit. Where the grade has improved, or a larger guaranty has been received, put the name on the open items list for the Chief Credit Officer.

- A limit override (OVR_FLAG = Y) stands until its expiry date. After that date load OVR_FLAG = N, clear OVR_EXPIRY, and apply the cap.

- When a guaranty lapses without replacement the counterparty stands on its own credit. If it has no rating and no internal score the limit is 0 until a credit review is done. TNW_USD_MM is left for that review.

#### 4. Collateral

- CRMS should hold one record for each Active instrument on the Treasury register. Match on reference number. Delete records for instruments that are returned, expired, superseded or entered twice.

- AMT_USD is the current amount. Use Treasury's USD equivalent for other currencies.

- EFF_DATE is the original issue, effective or first-received date. EXP_DATE is the current expiry. Continuing guaranties and cash carry 20991231.

- ELIG for a letter of credit is Y if the issuing bank is rated A-/A3 or better by each agency that rates it. If not, N. Cash and guaranties in force are Y.

- For cash, ISSUER_NAME is CASH and ISSUER_LEI is blank. ISSUER_NAME follows the same conventions as LEGAL_NAME.

Available credit = UNSEC_LIMIT_USD + counted letters of credit and cash - NET_EXP_USD. An instrument is counted if ELIG = Y and EXP_DATE is on or after the as-of date. Guaranties are not counted here because they already support the limit. Where there is a collateral annex, margin callable = net exposure - threshold - counted letters of credit and cash, if positive.

#### 5. Load file

CRMS_STATIC_LOAD_yyyymmdd.csv, dated the as-of date. Comma-delimited, UTF-8, header row, one row per field changed.

| **Column** | **Content**                                                                                                                                          |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| REC_TYPE   | CPTY or COLL                                                                                                                                         |
| KEY_ID     | CPTY_ID for a counterparty. COLL_ID for an existing collateral record. The Treasury reference number for a new one; CRMS assigns the COLL_ID.        |
| ACTION     | U update, A add, D delete                                                                                                                            |
| FIELD      | CRMS field name as in the extract                                                                                                                    |
| OLD_VALUE  | Exactly as in the extract. A row that does not match is rejected.                                                                                    |
| NEW_VALUE  | Value to load. Amounts as whole numbers without commas. Dates as yyyymmdd.                                                                           |
| EFF_DATE   | As-of date, yyyymmdd                                                                                                                                 |
| REASON     | RTG rating, GRD grade, LIM limit or override, LEI, NAM name, AGR agreement or netting, THR threshold, SUP credit support, STS status, COL collateral |
| SOURCE_REF | Agreement number, instrument reference, rating action (e.g. SPD 2026-03-12) or policy basis                                                          |

- A blank, old or new, is written NULL.

- An add has one row for each field from CPTY_ID to ELIG. A delete is a single row with FIELD = REF_NO, the reference number as OLD_VALUE and NULL as NEW_VALUE.

- Order: CPTY before COLL; within each, updates, adds, deletes; then KEY_ID.

#### 6. What is held, not loaded

These go on the open items list with an owner and the action needed:

- One legal entity (same LEI) set up under two CPTY_IDs. Merging moves trades, so Contract Administration and the Chief Credit Officer have to approve it. Load nothing for the second ID. Report the combined limit and exposure.

- An active agreement with no CRMS record. Set-up is through onboarding.

- Any field where the source of record is blank or is itself invalid.

Also list, whether or not anything was loaded: limit reviews under 3.2, guaranties that have lapsed, counterparties left with negative available credit, and instruments that expire within 30 days after the as-of date with no extension on the register.

Items stay on the list month to month until closed. Show how each prior item was resolved.

#### 7. Sign-off

The analyst prepares the reconciliation workbook and the load file. The Manager, Credit Risk reviews both before the file goes to CRMS Support. The workbook has four tabs: Summary, Exceptions, Credit Effect and Open Items.

## CRMS\_COLLATERAL\_20260430.csv

[Open the file](inputs/CRMS_COLLATERAL_20260430.csv) · CSV table, 6 KB

| COLL\_ID | CPTY\_ID | COLL\_TYPE | ISSUER\_NAME | ISSUER\_LEI | REF\_NO | CCY | AMT\_USD | EFF\_DATE | EXP\_DATE | ELIG | LAST\_UPD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L20388 | C10567 | GTY | ROCKHAVEN ENERGY CORP. | 5493W32LL1FTLMZRB771 | GTY-0174 | USD | 8000000 | 20230425 | 20260424 | Y | 20250106 |
| L20397 | C10633 | LC | SECOND MERCHANTS BANK, N.A. | 254900Q2FRN9DW3CE826 | SMB-S-116902 | USD | 4000000 | 20250108 | 20270107 | Y | 20260112 |
| L20402 | C10374 | GTY | MARLIN BAY HOLDINGS, INC. | 254900HBPF0RMWCZU923 | GTY-0219 | USD | 10000000 | 20220301 | 20991231 | Y | 20250106 |
| L20414 | C10012 | LC | BANQUE DU LITTORAL S.A., NEW YORK BRANCH | 549300RFW06GEJZ6FR04 | BDL-NY-54471 | USD | 2000000 | 20250530 | 20260529 | Y | 20250602 |
| L20417 | C10063 | LC | FIRST SCHUYLKILL SAVINGS BANK | 9845W3B41GNCMA3JH781 | FSS-L-2291 | USD | 750000 | 20250804 | 20260803 | N | 20250807 |
| L20421 | C10087 | LC | KITANO TRUST BANK, LTD., NEW YORK BRANCH | 5493W34TT6YZ8YCK8865 | KTB-771149 | USD | 500000 | 20250723 | 20260722 | Y | 20250726 |
| L20426 | C10113 | GTY | COBALT RANGE ENERGY CORPORATION | 984500B04D7PY5C5YF70 | GTY-0151 | USD | 15000000 | 20240912 | 20271231 | Y | 20250106 |
| L20429 | C10124 | LC | ROYAL CHARTERED BANK OF CANADA EAST | 254900NP2VKP3VQM2877 | RCE-SBLC-76689 | USD | 4000000 | 20250727 | 20260726 | Y | 20250730 |
| L20431 | C10131 | CASH | CASH |   | CD-0015 | USD | 250000 | 20240911 | 20991231 | Y | 20250106 |
| L20433 | C10148 | CASH | CASH |   | CD-0011 | USD | 250000 | 20240511 | 20991231 | Y | 20250106 |
| L20436 | C10172 | CASH | CASH |   | CD-0031 | USD | 3000000 | 20241105 | 20991231 | Y | 20260408 |
| L20438 | C10181 | CASH | CASH |   | CD-0044 | USD | 1500000 | 20250617 | 20991231 | Y | 20250620 |
| L20441 | C10184 | LC | LENOX &amp; BRISTOL BANK, N.A. | 9845W38BUCBZSDBVVN39 | LBB-25-01189 | USD | 4000000 | 20251225 | 20261224 | Y | 20251228 |
| L20443 | C10191 | GTY | EASTHAM POWER GROUP, INC. | 2549000V1B3P3E9GQ132 | GTY-0231 | USD | 10000000 | 20240810 | 20991231 | Y | 20250106 |
| L20446 | C10230 | GTY | NORTHFORK RESOURCES CORP. | 549300BD7T2GT827FR71 | GTY-0187 | USD | 15000000 | 20170819 | 20991231 | Y | 20250106 |
| L20449 | C10259 | LC | SECOND MERCHANTS BANK, N.A. | 254900Q2FRN9DW3CE826 | SMB-S-118840 | USD | 5000000 | 20250314 | 20270313 | Y | 20250317 |
| L20451 | C10263 | LC | ROYAL CHARTERED BANK OF CANADA EAST | 254900NP2VKP3VQM2877 | RCE-SBLC-76406 | USD | 1000000 | 20250901 | 20260831 | Y | 20250904 |
| L20452 | C10305 | CASH | CASH |   | CD-0052 | USD | 750000 | 20251209 | 20991231 | Y | 20260408 |
| L20456 | C10321 | GTY | SANDFELL RESOURCES LTD. | 2549W3D3BJWUKD8NN771 | GTY-0215 | USD | 10000000 | 20201014 | 20991231 | Y | 20250106 |
| L20459 | C10333 | GTY | WEXCOMBE PLC | 9845W3EG2BZ865Z1VV28 | GTY-0160 | USD | 25000000 | 20220222 | 20991231 | Y | 20250106 |
| L20463 | C10352 | GTY | GRAND PRAIRIE UTILITIES, INC. | 9845W3ZNWCTMYEM6LX55 | GTY-0196 | USD | 25000000 | 20230813 | 20281231 | Y | 20250106 |
| L20466 | C10366 | GTY | AURELIO COMMODITIES HOLDING S.A. | 98450038KWUXC2CUZG09 | GTY-0192 | USD | 5000000 | 20240720 | 20271231 | Y | 20250106 |
| L20467 | C10372 | GTY | VAN KESSEL TRADING N.V. | 2549W3FTPA6094CALW49 | GTY-0199 | USD | 15000000 | 20200817 | 20271231 | Y | 20250106 |
| L20473 | C10397 | LC | CONTINENTAL FIDELITY BANK, N.A. | 5493009FSH0016E9H695 | CFB-0095518 | USD | 2000000 | 20250227 | 20270226 | Y | 20260408 |
| L20474 | C10400 | LC | SECOND MERCHANTS BANK, N.A. | 254900Q2FRN9DW3CE826 | SMB-S-117744 | USD | 2500000 | 20251207 | 20261206 | Y | 20251210 |
| L20477 | C10401 | CASH | CASH |   | CD-0023 | USD | 600000 | 20241011 | 20991231 | Y | 20250106 |
| L20479 | C10416 | GTY | NORDSTRAND ENERGI ASA | 984500V480H8X7ENWG72 | GTY-0176 | USD | 10000000 | 20210304 | 20991231 | Y | 20250106 |
| L20482 | C10478 | LC | ROYAL CHARTERED BANK OF CANADA EAST | 254900NP2VKP3VQM2877 | RCE-SBLC-76357 | USD | 2000000 | 20250712 | 20260711 | Y | 20250715 |
| L20486 | C10544 | LC | CONTINENTAL FIDELITY BANK, N.A. | 5493009FSH0016E9H695 | CFB-0093352 | USD | 3000000 | 20240416 | 20260415 | Y | 20250106 |
| L20488 | C10601 | GTY | TALLGATE ENERGY PARTNERS, L.P. | 2549W3Z4WFFBZXGK5736 | GTY-0171 | USD | 5000000 | 20200612 | 20281231 | Y | 20250106 |
| L20490 | C10602 | LC | SECOND MERCHANTS BANK, N.A. | 254900Q2FRN9DW3CE826 | SMB-S-117206 | USD | 1500000 | 20250516 | 20260515 | Y | 20250519 |
| L20493 | C10621 | LC | KITANO TRUST BANK, LTD., NEW YORK BRANCH | 5493W34TT6YZ8YCK8865 | SBY-771204 | USD | 3500000 | 20251001 | 20260930 | Y | 20251004 |
| L20497 | C10624 | LC | HARCOURT NATIONAL BANK | 984500AGM48DNBJWBU92 | HNB-SB-40117 | USD | 6000000 | 20250912 | 20260911 | Y | 20250915 |
| L20501 | C10644 | GTY | NORTHFORK RESOURCES CORP. | 549300BD7T2GT827FR71 | GTY-0188 | USD | 10000000 | 20160819 | 20991231 | Y | 20250106 |
| L20502 | C10702 | GTY | COBALT RANGE ENERGY CORPORATION | 984500B04D7PY5C5YF70 | GTY-0155 | USD | 15000000 | 20190424 | 20991231 | Y | 20250106 |
| L20506 | C10749 | LC | HARCOURT NATIONAL BANK | 984500AGM48DNBJWBU92 | HNB-SB-40362 | USD | 2500000 | 20260108 | 20270107 | Y | 20260111 |
| L20507 | C10756 | GTY | DUNMORE INDUSTRIES, INC. | 9845002B3JBNZTC8JE64 | GTY-0210 | USD | 25000000 | 20171014 | 20271231 | Y | 20250106 |
| L20508 | C10767 | LC | ROYAL CHARTERED BANK OF CANADA EAST | 254900NP2VKP3VQM2877 | RCE-SBLC-76460 | USD | 750000 | 20251225 | 20261224 | Y | 20251228 |
| L20512 | C10794 | GTY | TALLGATE ENERGY PARTNERS, L.P. | 2549W3Z4WFFBZXGK5736 | GTY-0163 | USD | 25000000 | 20230809 | 20991231 | Y | 20250106 |
| L20514 | C10761 | LC | BANQUE DU LITTORAL S.A., NEW YORK BRANCH | 549300RFW06GEJZ6FR04 | BDL-NY-55209 | USD | 3000000 | 20260120 | 20270119 | Y | 20260416 |
| L20517 | C10803 | LC | KITANO TRUST BANK, LTD., NEW YORK BRANCH | 5493W34TT6YZ8YCK8865 | KTB-770060 | USD | 500000 | 20250719 | 20260718 | Y | 20250722 |
| L20519 | C10866 | GTY | HALVORSEN INFRASTRUCTURE INC. | 9845W3KQKKBETS39NS87 | GTY-0204 | USD | 15000000 | 20240419 | 20271231 | Y | 20250106 |
| L20522 | C10870 | GTY | EASTHAM POWER GROUP, INC. | 2549000V1B3P3E9GQ132 | GTY-0222 | USD | 10000000 | 20180926 | 20991231 | Y | 20250106 |
| L20525 | C10926 | LC | SECOND MERCHANTS BANK, N.A. | 254900Q2FRN9DW3CE826 | SMB-S-116460 | USD | 750000 | 20250928 | 20260927 | Y | 20251001 |
| L20526 | C10932 | LC | ROYAL CHARTERED BANK OF CANADA EAST | 254900NP2VKP3VQM2877 | RCE-SBLC-76395 | USD | 2500000 | 20250911 | 20260910 | Y | 20250914 |
| L20529 | C10462 | LC | GREAT WESTERN PLAINS BANK, N.A. | 254900KRWWL5UVYC8P14 | GWP-260318-02 | USD | 1250000 | 20260318 | 20270317 | Y | 20260408 |
| L20531 | C10095 | LC | ROYAL CHARTERED BANK OF CANADA EAST | 254900NP2VKP3VQM2877 | RCE-SBLC-77031 | CAD | 4000000 | 20260402 | 20270401 | Y | 20260407 |
| L20533 | C10621 | LC | KITANO TRUST BANK, LTD., NEW YORK BRANCH | 5493W34TT6YZ8YCK8865 | SBY771204 | USD | 3500000 | 20251001 | 20260930 | Y | 20260414 |

## CRMS\_CPTY\_STATIC\_20260430.csv

[Open the file](inputs/CRMS_CPTY_STATIC_20260430.csv) · CSV table, 29 KB

| CPTY\_ID | LEGAL\_NAME | LEI | PARENT\_GRP | SECTOR | CTRY | STATUS | AGMT\_NO | AGMT\_TYPE | NETTING | CSA\_THRESH\_USD | CR\_SUPP\_TYPE | CR\_ENTITY\_LEI | SP\_RATING | MDY\_RATING | INT\_SCORE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C10012 | COLD SPRING COMMODITY PARTNERS, LLC | 549300MKDLZU0YERMR20 |   | MARKETER | US | ACTIVE | NAE-1103 | NAESB | Y |   | NONE | 549300MKDLZU0YERMR20 | NR | NR | 6 |
| C10013 | BOROUGH OF STONEBRIDGE, PENNSYLVANIA |   |   | MUNICIPAL | US | ACTIVE | EEI-0513 | EEI | Y |   | NONE |   | NR | NR | 4 |
| C10018 | ENDLESS MOUNTAIN RESOURCES, L.P. | 254900VYVT0Q823YMW84 |   | PRODUCER | US | ACTIVE | NAE-1104 | NAESB | Y |   | NONE | 254900VYVT0Q823YMW84 | BBB- | Baa3 |   |
| C10019 | DELMAR REACH REFINING COMPANY, LLC | 549300YRW88D8KEG5E11 |   | INDUSTRIAL | US | ACTIVE | NAE-1106 | NAESB | Y |   | NONE | 549300YRW88D8KEG5E11 | BB+ | Ba2 |   |
| C10021 | BLUESTEM ETHANOL, LLC | 984500HJG5KJVYK74D52 |   | INDUSTRIAL | US | ACTIVE | ISD-0303 | ISDA | Y | 1500000 | NONE | 984500HJG5KJVYK74D52 | NR | NR | 5 |
| C10030 | MARCUS POINT INDUSTRIAL GASES, LLC | 254900JD510VJUS6T328 |   | INDUSTRIAL | US | ACTIVE | ISD-0304 | ISDA | Y |   | NONE | 254900JD510VJUS6T328 | NR | NR | 5 |
| C10031 | NORTHEAST CORRIDOR ENERGY, LLC | 984500FDV41DY14KV403 |   | MARKETER | US | INACTIVE | ISD-0306 | ISDA | Y |   | NONE | 984500FDV41DY14KV403 | NR | NR | 8 |
| C10034 | OHIO &amp; ERIE POWER BROKERS, LLC | 984500V398N7CDHSYT35 |   | MARKETER | US | INACTIVE | ISD-0308 | ISDA | Y |   | NONE | 984500V398N7CDHSYT35 | NR | NR | 6 |
| C10043 | HARROW CHEMICAL CORPORATION | 549300VJWKVPB9ARWG04 |   | INDUSTRIAL | US | ACTIVE | NAE-1107 | NAESB | Y |   | NONE | 549300VJWKVPB9ARWG04 | BBB | Baa3 |   |
| C10053 | GRAY FERRY RETAIL ELECTRIC, LLC |   |   | MARKETER | US | SUSPENDED | EEI-0514 | EEI | Y |   | NONE | 984500CVTNBYA9N0WM51 | NR | NR | 6 |
| C10060 | THREE BRIDGES POWER, LLC | 984500BXWTS5S2CZ5G71 |   | GENERATOR | US | ACTIVE | ISD-0310 | ISDA | Y | 500000 | NONE | 984500BXWTS5S2CZ5G71 | NR | NR | 7 |
| C10063 | WHARTON FURNACE GAS MARKETING, LLC | 254900S4N7FUYZQK7733 |   | MARKETER | US | ACTIVE | NAE-1109 | NAESB | Y |   | NONE | 254900S4N7FUYZQK7733 | NR | NR | 6 |
| C10064 | HOOSIER PRAIRIE POWER COOPERATIVE, INC. | 2549005FVQWJUCJYSA20 |   | COOP | US | ACTIVE | EEI-0515 | EEI | Y |   | NONE | 2549005FVQWJUCJYSA20 | NR | NR | 4 |
| C10073 | LAKOTA PLAINS ELECTRIC COOPERATIVE, INC. | 549300HN747MHDAMK595 |   | COOP | US | ACTIVE | EEI-0517 | EEI | Y |   | NONE | 549300HN747MHDAMK595 | A- | A1 |   |
| C10076 | SALEM NECK FOODS CORPORATION | 549300GHPTPY9EDX3122 |   | INDUSTRIAL | US | ACTIVE | ISD-0311 | ISDA | Y |   | NONE | 549300GHPTPY9EDX3122 | BBB- | Ba1 |   |
| C10087 | LOYALSOCK ENERGY CENTER, LLC | 2549W3L31ZHPMCGPTC79 |   | GENERATOR | US | ACTIVE | ISD-0312 | ISDA | Y | 500000 | NONE | 2549W3L31ZHPMCGPTC79 | NR | NR | 5 |
| C10088 | GLEN MILLS PAPERBOARD, INC. | 984500S3A7TAQNYBTM83 |   | INDUSTRIAL | US | ACTIVE | ISD-0313 | ISDA | Y |   | NONE | 984500S3A7TAQNYBTM83 | BBB- | Ba1 |   |
| C10091 | MERIDIAN NITROGEN COMPANY | 254900VWYB4J8T82TB96 |   | INDUSTRIAL | US | ACTIVE | NAE-1110 | NAESB | Y |   | NONE | 254900VWYB4J8T82TB96 | BBB+ | Baa2 |   |
| C10095 | GEORGIAN SHIELD ENERGY ULC | 2549008PLCPJE9TVXG03 |   | MARKETER | CA | ACTIVE | ISD-0314 | ISDA | Y |   | NONE | 2549008PLCPJE9TVXG03 | NR | NR | 6 |
| C10100 | SOUTHWARK GAS TRADING COMPANY | 2549W338YN84P0FVC196 |   | MARKETER | US | INACTIVE | ISD-0316 | ISDA | Y |   | NONE | 2549W338YN84P0FVC196 | NR | NR | 8 |
| C10109 | MORAINE POWER HOLDINGS, LLC | 254900XVR9EURYSK4Y86 |   | GENERATOR | US | ACTIVE | ISD-0318 | ISDA | Y | 5000000 | NONE | 254900XVR9EURYSK4Y86 | BBB- | Baa3 |   |
| C10113 | COBALT RANGE ENERGY MARKETING, LLC | 2549006YHATPCG12M414 | COBALT RANGE | MARKETER | US | ACTIVE | ISD-0319 | ISDA | Y |   | GTY | 984500B04D7PY5C5YF70 | BBB+ | Baa1 |   |
| C10124 | EASTERN SEABOARD POWER TRADING, LLC | 5493W3B5XBNYGCLJS782 |   | MARKETER | US | ACTIVE | ISD-0321 | ISDA | Y |   | NONE | 5493W3B5XBNYGCLJS782 | NR | NR | 7 |
| C10125 | HARTWELL SACHSE COMMODITIES LLC | 984500ZEBJJLDJ8N5B80 |   | FINANCIAL | US | ACTIVE | ISD-0322 | ISDA | Y | 32000000 | NONE | 984500ZEBJJLDJ8N5B80 | A+ | A1 |   |
| C10126 | RIDGELINE RENEWABLES OPERATING, LLC | 254900KGH7MVXTEAQ261 |   | GENERATOR | US | ACTIVE | EEI-0518 | EEI | Y |   | NONE | 254900KGH7MVXTEAQ261 | NR | NR | 5 |
| C10129 | ALLEGHENY FRONT POWER, LLC | 254900223QPMC5SH3J07 |   | GENERATOR | US | ACTIVE | EEI-0520 | EEI | Y |   | NONE | 25490022Q3PMC5SH3J07 | NR | NR | 5 |
| C10131 | FRACKVILLE PEAKING POWER, LLC | 254900EWPD5VH3BA7C18 |   | GENERATOR | US | ACTIVE | ISD-0323 | ISDA | Y | 1000000 | NONE | 254900EWPD5VH3BA7C18 | NR | NR | 5 |
| C10134 | TRI-RIVERS ELECTRIC COMPANY | 5493W3Y24PSP61K55W83 |   | UTILITY | US | ACTIVE | EEI-0522 | EEI | Y |   | NONE | 5493W3Y24PSP61K55W83 | BBB+ | Baa1 |   |
| C10140 | HAMPSHIRE FORGE UTILITIES, INC. | 549300K8EW6TSGZTZ296 |   | UTILITY | US | ACTIVE | EEI-0524 | EEI | Y |   | NONE | 549300K8EW6TSGZTZ296 | BBB- | Baa3 |   |
| C10141 | TOWN OF PORT SEVERN, MARYLAND | 5493W3UWTUDNP66FGD93 |   | MUNICIPAL | US | ACTIVE | NAE-1112 | NAESB | Y |   | NONE | 5493W3UWTUDNP66FGD93 | NR | NR | 4 |
| C10144 | LOWER CHESAPEAKE GAS COMPANY | 984500EQ3FGRY8U80N41 |   | UTILITY | US | ACTIVE | ISD-0325 | ISDA | Y | 18000000 | NONE | 984500EQ3FGRY8U80N41 | A- | Baa1 |   |
| C10148 | CITY OF AMBERLY, DELAWARE | 984500RM1SKS3P7PFM83 |   | MUNICIPAL | US | ACTIVE | EEI-0526 | EEI | Y |   | NONE | 984500RM1SKS3P7PFM83 | NR | NR | 4 |
| C10160 | BRADFORD SANDS OPERATING COMPANY, LLC | 5493W38M346V04241C84 |   | PRODUCER | US | ACTIVE | NAE-1113 | NAESB | Y |   | NONE | 5493W38M346V04241C84 | NR | NR | 5 |
| C10172 | PENROSE COMMODITIES, INC. | 549300C3WH7584WAS612 |   | MARKETER | US | ACTIVE | ISD-0326 | ISDA | Y | 1000000 | NONE | 549300C3WH7584WAS612 | NR | NR | 6 |
| C10178 | GREAT CYPRESS PAPER COMPANY | 2549003X9Z777ZE5RD13 |   | INDUSTRIAL | US | ACTIVE | NAE-1114 | NAESB | Y |   | NONE | 2549003X9Z777ZE5RD13 | BBB- | Baa3 |   |
| C10181 | QUARRY STREET ENERGY TRADING, LLC | 5493W3JGB5F7RNVPYM32 |   | MARKETER | US | ACTIVE | ISD-0327 | ISDA | Y |   | NONE | 5493W3JGB5F7RNVPYM32 | NR | NR | 7 |
| C10184 | BROAD &amp; VINE ENERGY ADVISORS, LLC | 254900W0LQLT6LXKQL15 |   | MARKETER | US | ACTIVE | NAE-1116 | NAESB | Y |   | NONE | 254900W0LQLT6LXKQL15 | NR | NR | 7 |
| C10188 | FULTON MERIWETHER BANK, N.A. | 549300B9FSG3D3NHFC05 |   | FINANCIAL | US | ACTIVE | ISD-0329 | ISDA | Y |   | NONE | 549300B9FSG3D3NHFC05 | A+ | Aa3 |   |
| C10191 | EASTHAM ENERGY SOLUTIONS, LLC | 549300NHD8U0XQUAT109 | EASTHAM | MARKETER | US | ACTIVE | NAE-1118 | NAESB | Y |   | GTY | 2549000V1B3P3E9GQ132 | BBB- | Baa3 |   |
| C10201 | JUNIATA GENERATION, LLC | 984500VDZU5MRQ8BPU38 |   | GENERATOR | US | ACTIVE | ISD-0331 | ISDA | Y | 8000000 | NONE | 984500VDZU5MRQ8BPU38 | BBB | Baa2 |   |
| C10202 | BANCO CANTABRICO DEL NORTE, S.A. | 984500W3RFRS0R693K34 |   | FINANCIAL | ES | ACTIVE | ISD-0332 | ISDA | Y |   | NONE | 984500W3RFRS0R693K34 | A+ | A1 |   |
| C10204 | POCONO RIDGE ENERGY PARTNERS, LLC | 5493W3K75DQGH4GHLT89 |   | GENERATOR | US | ACTIVE | EEI-0528 | EEI | Y |   | NONE | 5493W3K75DQGH4GHLT89 | BBB | BBB |   |
| C10209 | KEYSTONE BOROUGHS JOINT POWER ASSOCIATIO | 984500GNEZ3LY3D1VH15 |   | MUNICIPAL | US | ACTIVE | NAE-1119 | NAESB | Y |   | NONE | 984500GNEZ3LY3D1VH15 | NR | A1 |   |
| C10212 | BIG SAVAGE WIND POWER, LLC | 5493W325RM8NWGVG2J03 |   | GENERATOR | US | ACTIVE | EEI-0530 | EEI | Y |   | NONE | 5493W325RM8NWGVG2J03 | NR | NR | 6 |
| C10224 | LACKAWAXEN HYDRO, LLC |   |   | GENERATOR | US | INACTIVE | ISD-0334 | ISDA | Y |   | NONE | 549300VX0Y8XZ7EPLX75 | NR | NR | 7 |
| C10230 | NORTHFORK ENERGY MARKETING, LLC | 984500F6GVFX09WEYC08 | NORTHFORK | MARKETER | US | ACTIVE | ISD-0335 | ISDA | Y | 10000000 | GTY | 549300BD7T2GT827FR71 | BBB | Baa2 |   |
| C10232 | ANTIETAM WIND FARM, LLC | 2549W3LZ1GF57QSYX893 |   | GENERATOR | US | ACTIVE | EEI-0532 | EEI | Y | 8000000 | NONE | 2549W3LZ1GF57QSYX893 | BBB- | Baa3 |   |
| C10248 | TRANSMONTANE GAS PIPELINE CORPORATION | 254900UD8AZB18SECJ58 |   | MIDSTREAM | US | ACTIVE | NAE-1121 | NAESB | Y |   | NONE | 254900UD8AZB18SECJ58 | BBB+ | Baa1 |   |
| C10249 | PATAPSCO PUBLIC SERVICE COMPANY | 5493W301HSNLJQRR9520 |   | UTILITY | US | ACTIVE | ISD-0336 | ISDA | Y |   | NONE | 5493W301HSNLJQRR9520 | BBB+ | Baa1 |   |
| C10259 | COPPERHEAD GAS PARTNERS, L.P. | 5493W34S2YGJYF33TS54 |   | PRODUCER | US | ACTIVE | NAE-1122 | NAESB | Y |   | NONE | 5493W34S2YGJYF33TS54 | NR | NR | 6 |
| C10263 | ANTHRACITE TRAIL PIPELINE COMPANY, LLC | 984500ZBMSKSR1S1TK40 |   | MIDSTREAM | US | ACTIVE | NAE-1124 | NAESB | Y |   | NONE | 984500ZBMSKSR1S1TK40 | NR | NR | 6 |
| C10276 | PYMATUNING PRODUCERS GROUP, LLC | 5493003J5S6L9TN4D283 |   | PRODUCER | US | INACTIVE | ISD-0338 | ISDA | Y |   | NONE | 5493003J5S6L9TN4D283 | NR | NR | 6 |
| C10286 | LEHIGH PORTLAND AGGREGATES, INC. | 254900CP4V0BLP9C2318 |   | INDUSTRIAL | US | ACTIVE | NAE-1125 | NAESB | Y |   | NONE | 254900CP4V0BLP9C2318 | NR | NR | 5 |
| C10305 | IRONWOOD RETAIL GAS, LLC | 984500Q4K0R3YR9P4C83 |   | MARKETER | US | ACTIVE | NAE-1126 | NAESB | Y |   | NONE | 984500Q4K0R3YR9P4C83 | NR | NR | 7 |
| C10318 | POTOMAC UPLANDS ELECTRIC COOPERATIVE, IN | 5493W35CV9PNVPAVT550 |   | COOP | US | ACTIVE | EEI-0534 | EEI | Y |   | NONE | 5493W35CV9PNVPAVT550 | BBB+ | Baa1 |   |
| C10321 | SANDFELL MARKETING U.S., INC. | 254900XYW456CRW8M066 | SANDFELL | MARKETER | US | ACTIVE | EEI-0535 | EEI | Y | 4000000 | GTY | 2549W3D3BJWUKD8NN771 | BBB | Baa3 |   |
| C10333 | WEXCOMBE NORTH AMERICA GAS &amp; POWER, LLC | 254900N9LAAMPJ3DVF65 | WEXCOMBE | MARKETER | US | ACTIVE | ISD-0340 | ISDA | Y | 20000000 | GTY | 9845W3EG2BZ865Z1VV28 | A | A2 |   |
| C10336 | CHALK RIDGE ENERGY CENTER, LLC | 5493W32649ZDCT0Z8L55 |   | GENERATOR | US | ACTIVE | EEI-0537 | EEI | Y |   | NONE | 5493W32649ZDCT0Z8L55 | BB+ | Ba1 |   |
| C10340 | SHENANGO ELECTRIC COMPANY | 549300D1BWJZ3ZL2ZR28 |   | UTILITY | US | ACTIVE | ISD-0342 | ISDA | Y | 18000000 | NONE | 549300D1BWJZ3ZL2ZR28 | BBB+ | A3 |   |

… (102 more rows and more columns in the original file)

## CRMS\_STATIC\_LOAD\_20260331.csv

[Open the file](inputs/CRMS_STATIC_LOAD_20260331.csv) · CSV table, 2 KB

| REC\_TYPE | KEY\_ID | ACTION | FIELD | OLD\_VALUE | NEW\_VALUE | EFF\_DATE | REASON | SOURCE\_REF |
|---|---|---|---|---|---|---|---|---|
| CPTY | C10021 | U | CSA\_THRESH\_USD | 1000000 | 1500000 | 20260331 | THR | ISD-0303 |
| CPTY | C10073 | U | MDY\_RATING | A2 | A3 | 20260331 | RTG | MDY 2026-03-24 |
| CPTY | C10476 | U | SP\_RATING | BBB- | BBB | 20260331 | RTG | SPD 2026-03-12 |
| CPTY | C10476 | U | MDY\_RATING | Baa3 | Baa2 | 20260331 | RTG | MDY 2026-03-05 |
| CPTY | C10476 | U | CR\_GRADE | 5 | 4 | 20260331 | GRD | BBB/Baa2 |
| CPTY | C10536 | U | LEGAL\_NAME | WAPWALLOPEN GAS COMPANY | NESCOPECK NATURAL GAS COMPANY | 20260331 | NAM | NAE-1141 |
| CPTY | C10564 | U | MDY\_RATING | Ba2 | Ba1 | 20260331 | RTG | MDY 2026-03-19 |
| CPTY | C10667 | U | SP\_RATING | A- | BBB+ | 20260331 | RTG | SPD 2026-03-11 |
| CPTY | C10667 | U | CR\_GRADE | 2 | 3 | 20260331 | GRD | BBB+/A3 |
| CPTY | C10667 | U | UNSEC\_LIMIT\_USD | 35000000 | 30000000 | 20260331 | LIM | Grade 3 cap |
| CPTY | C10733 | U | LEI | 984500EXH0MRS8P20P17 | 984500EXH0MRSZP20P17 | 20260331 | LEI | EEI-0576 |
| CPTY | C10733 | U | CR\_ENTITY\_LEI | 984500EXH0MRS8P20P17 | 984500EXH0MRSZP20P17 | 20260331 | LEI | EEI-0576 |
| COLL | L20436 | U | AMT\_USD | 2600000 | 3000000 | 20260331 | COL | CD-0031 |
| COLL | L20452 | U | AMT\_USD | 500000 | 750000 | 20260331 | COL | CD-0052 |
| COLL | L20473 | U | AMT\_USD | 1500000 | 2000000 | 20260331 | COL | CFB-0095518 |
| COLL | GWP-260318-02 | A | CPTY\_ID | NULL | C10462 | 20260331 | COL | GWP-260318-02 |
| COLL | GWP-260318-02 | A | COLL\_TYPE | NULL | LC | 20260331 | COL | GWP-260318-02 |
| COLL | GWP-260318-02 | A | ISSUER\_NAME | NULL | GREAT WESTERN PLAINS BANK, N.A. | 20260331 | COL | GWP-260318-02 |
| COLL | GWP-260318-02 | A | ISSUER\_LEI | NULL | 254900KRWWL5UVYC8P14 | 20260331 | COL | GWP-260318-02 |
| COLL | GWP-260318-02 | A | REF\_NO | NULL | GWP-260318-02 | 20260331 | COL | GWP-260318-02 |
| COLL | GWP-260318-02 | A | CCY | NULL | USD | 20260331 | COL | GWP-260318-02 |
| COLL | GWP-260318-02 | A | AMT\_USD | NULL | 1250000 | 20260331 | COL | GWP-260318-02 |
| COLL | GWP-260318-02 | A | EFF\_DATE | NULL | 20260318 | 20260331 | COL | GWP-260318-02 |
| COLL | GWP-260318-02 | A | EXP\_DATE | NULL | 20270317 | 20260331 | COL | GWP-260318-02 |
| COLL | GWP-260318-02 | A | ELIG | NULL | Y | 20260331 | COL | GWP-260318-02 |

## CRMS\_Static\_Recon\_202603.xlsx

[Open the file](inputs/CRMS_Static_Recon_202603.xlsx) · Excel workbook, 19 KB

**Sheet: Summary**

| CRMS static data reconciliation - March 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| As of 3/31/2026. Prepared B. Guzman 4/7/2026. Reviewed H. Wells 4/8/2026. Load file: CRMS\_STATIC\_LOAD\_20260331.csv, 25 rows. |   |   |   |   |   |   |   |   |
| Record | Field / check | Source | Compared | Matched | Breaks | Loaded | Held | Match % |
| Counterparty | LEGAL\_NAME | Agreement register | 140 | 139 | 1 | 1 | 0 | 0.9929 |
| Counterparty | LEI | Agreement register | 140 | 138 | 2 | 1 | 1 | 0.9857 |
| Counterparty | STATUS | Agreement register | 140 | 140 | 0 | 0 | 0 | 1 |
| Counterparty | AGMT\_NO | Agreement register | 140 | 140 | 0 | 0 | 0 | 1 |
| Counterparty | AGMT\_TYPE | Agreement register | 140 | 140 | 0 | 0 | 0 | 1 |
| Counterparty | NETTING | Agreement register | 140 | 140 | 0 | 0 | 0 | 1 |
| Counterparty | CSA\_THRESH\_USD | Agreement register / CSA tables | 140 | 139 | 1 | 1 | 0 | 0.9929 |
| Counterparty | CR\_SUPP\_TYPE | Treasury register | 140 | 140 | 0 | 0 | 0 | 1 |
| Counterparty | CR\_ENTITY\_LEI | Treasury register / agreement register | 140 | 139 | 1 | 1 | 0 | 0.9929 |
| Counterparty | SP\_RATING | Ratings feed | 140 | 138 | 2 | 2 | 0 | 0.9857 |
| Counterparty | MDY\_RATING | Ratings feed | 140 | 137 | 3 | 3 | 0 | 0.9786 |
| Counterparty | CR\_GRADE | Derived | 140 | 138 | 2 | 2 | 0 | 0.9857 |
| Counterparty | UNSEC\_LIMIT\_USD | Derived | 140 | 139 | 1 | 1 | 0 | 0.9929 |
| Counterparty | OVR\_FLAG / OVR\_EXPIRY | Derived | 140 | 140 | 0 | 0 | 0 | 1 |
| Collateral | CPTY\_ID | Treasury register | 45 | 45 | 0 | 0 | 0 | 1 |
| Collateral | CCY | Treasury register | 45 | 45 | 0 | 0 | 0 | 1 |
| Collateral | AMT\_USD | Treasury register | 45 | 42 | 3 | 3 | 0 | 0.9333 |
| Collateral | EFF\_DATE | Treasury register | 45 | 45 | 0 | 0 | 0 | 1 |
| Collateral | EXP\_DATE | Treasury register | 45 | 45 | 0 | 0 | 0 | 1 |
| Collateral | ELIG | Derived | 45 | 45 | 0 | 0 | 0 | 1 |
| Collateral | On register, not in CRMS | Treasury register | 46 | 45 | 1 | 1 | 0 | 0.9783 |
| Collateral | In CRMS, not on register | Treasury register | 45 | 45 | 0 | 0 | 0 | 1 |
| Counterparty | On register, not in CRMS | Agreement register | 141 | 140 | 1 | 0 | 1 | 0.9929 |
| Counterparty | Duplicate set-up | LEI check | 140 | 140 | 0 | 0 | 0 | 1 |
| Total breaks |   |   |   |   | 18 | 16 | 2 |   |
| A new instrument counts as one break here and loads as one row per field. |   |   |   |   |   |   |   |   |

**Sheet: Exceptions**

| Exceptions - March 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per break. Load row = data row number in the load file, or open item number if held. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | CPTY\_ID | Counterparty | Record | Key | Field | CRMS value | Source value | Source | Source ref | Cause | Reason | Disposition | Load row / open item |
| 2603-001 | C10021 | Bluestem Ethanol, LLC | CPTY | C10021 | CSA\_THRESH\_USD | 1000000 | 1500000 | Agreement register | ISD-0303 | Amendment No. 2 not keyed | THR | Loaded | 1 |
| 2603-002 | C10073 | Lakota Plains Electric Cooperative, Inc. | CPTY | C10073 | MDY\_RATING | A2 | A3 | Ratings feed | MDY 2026-03-24 | Downgrade not keyed | RTG | Loaded | 2 |
| 2603-003 | C10476 | Orchard Hill Energy, LLC | CPTY | C10476 | SP\_RATING | BBB- | BBB | Ratings feed | SPD 2026-03-12 | Upgrade not keyed | RTG | Loaded | 3 |
| 2603-004 | C10476 | Orchard Hill Energy, LLC | CPTY | C10476 | MDY\_RATING | Baa3 | Baa2 | Ratings feed | MDY 2026-03-05 | Upgrade not keyed | RTG | Loaded | 4 |
| 2603-005 | C10476 | Orchard Hill Energy, LLC | CPTY | C10476 | CR\_GRADE | 5 | 4 | Derived, CR-DS-04 3.1 | BBB/Baa2 | Follows rating change | GRD | Loaded | 5 |
| 2603-006 | C10536 | Nescopeck Natural Gas Company | CPTY | C10536 | LEGAL\_NAME | WAPWALLOPEN GAS COMPANY | NESCOPECK NATURAL GAS COMPANY | Agreement register | NAE-1141 | Name change eff. 3/2/2026 | NAM | Loaded | 6 |
| 2603-007 | C10564 | Saltgrass Exploration, Inc. | CPTY | C10564 | MDY\_RATING | Ba2 | Ba1 | Ratings feed | MDY 2026-03-19 | Upgrade not keyed; grade unchanged | RTG | Loaded | 7 |
| 2603-008 | C10667 | Chesterbrook Power &amp; Light Company | CPTY | C10667 | SP\_RATING | A- | BBB+ | Ratings feed | SPD 2026-03-11 | Downgrade not keyed | RTG | Loaded | 8 |
| 2603-009 | C10667 | Chesterbrook Power &amp; Light Company | CPTY | C10667 | CR\_GRADE | 2 | 3 | Derived, CR-DS-04 3.1 | BBB+/A3 | Follows rating change | GRD | Loaded | 9 |
| 2603-010 | C10667 | Chesterbrook Power &amp; Light Company | CPTY | C10667 | UNSEC\_LIMIT\_USD | 35000000 | 30000000 | Derived, CR-DS-04 3.2 | Grade 3 cap | Limit above cap after downgrade | LIM | Loaded | 10 |
| 2603-011 | C10733 | Heron Lake Municipal Utilities | CPTY | C10733 | LEI | 984500EXH0MRS8P20P17 | 984500EXH0MRSZP20P17 | Agreement register | EEI-0576 | Keying error; check digits fail | LEI | Loaded | 11 |
| 2603-012 | C10733 | Heron Lake Municipal Utilities | CPTY | C10733 | CR\_ENTITY\_LEI | 984500EXH0MRS8P20P17 | 984500EXH0MRSZP20P17 | Agreement register | EEI-0576 | Follows LEI | LEI | Loaded | 12 |
| 2603-013 | C10172 | Penrose Commodities, Inc. | COLL | L20436 | AMT\_USD | 2600000 | 3000000 | Treasury register | CD-0031 | March deposit not keyed | COL | Loaded | 13 |
| 2603-014 | C10305 | Ironwood Retail Gas, LLC | COLL | L20452 | AMT\_USD | 500000 | 750000 | Treasury register | CD-0052 | March deposit not keyed | COL | Loaded | 14 |
| 2603-015 | C10397 | Cobbs Run Retail Energy, LLC | COLL | L20473 | AMT\_USD | 1500000 | 2000000 | Treasury register | CFB-0095518 | Amendment 1 not keyed | COL | Loaded | 15 |
| 2603-016 | C10462 | Tamarack Energy Trading, LLC | COLL | GWP-260318-02 | (new instrument) | not in CRMS | LC \$1,250,000, Great Western Plains Bank, N.A., exp. 3/17/2027 | Treasury register | GWP-260318-02 | New LC received 3/18, not in CRMS | COL | Loaded | 16-25 |
| 2603-017 | C10013 | Borough of Stonebridge, Pennsylvania | CPTY | C10013 | LEI | blank | blank on register | Agreement register | EEI-0513 | LEI not yet obtained by Contract Administration | LEI | Held | OI-2603-01 |
| 2603-018 | none | Windgap Solar Holdings, LLC | CPTY | none | (new counterparty) | not in CRMS | Active agreement | Agreement register | EEI-0594 | Onboarding in progress | AGR | Held | OI-2603-04 |

**Sheet: Credit Effect**

| Credit effect of corrections - March 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Every counterparty whose limit, threshold or counted LC/cash changes. Net exposure from preliminary 3/31 run. USD. |   |   |   |   |   |   |   |   |   |   |   |
| CPTY\_ID | Counterparty | Net exposure | Limit before | Limit after | LC/cash before | LC/cash after | Available before | Available after | CSA threshold after | Margin callable after | Comment |
| C10021 | Bluestem Ethanol, LLC | 1012300 | 3000000 | 3000000 | 0 | 0 | 1987700 | 1987700 | 1500000 | 0 | Threshold only. |
| C10172 | Penrose Commodities, Inc. | 3480115 | 2000000 | 2000000 | 2600000 | 3000000 | 1119885 | 1519885 | 1000000 | 0 |   |
| C10305 | Ironwood Retail Gas, LLC | 1066800 | 400000 | 400000 | 500000 | 750000 | -166800 | 83200 | n/a | n/a | Was over by \$166,800 on stale cash balance; clears. |
| C10397 | Cobbs Run Retail Energy, LLC | 1755090 | 1000000 | 1000000 | 1500000 | 2000000 | 744910 | 1244910 | n/a | n/a |   |
| C10462 | Tamarack Energy Trading, LLC | 1198240 | 900000 | 900000 | 0 | 1250000 | -298240 | 951760 | 500000 | 0 | Was over by \$298,240 until LC booked; clears. |
| C10667 | Chesterbrook Power &amp; Light Company | 16884210 | 35000000 | 30000000 | 0 | 0 | 18115790 | 13115790 | n/a | n/a | Within limit. |

**Sheet: Open Items**

| Open items - March 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Items not loaded or needing someone else's action. Carried to the next month until closed. |   |   |   |   |   |   |   |   |
| Item | CPTY\_ID | Counterparty | Issue | Owner | Raised | Action needed | Status | Note |
| OI-2603-01 | C10013 | Borough of Stonebridge, Pennsylvania | LEI blank in CRMS and on the agreement register. | A. Knight | 2026-04-07 | Contract Administration to obtain LEI from the Borough. | Open |   |
| OI-2603-02 | C10476 | Orchard Hill Energy, LLC | Grade improved 5 to 4 on upgrade. Limit \$12,000,000; cap now \$20,000,000. | N. George | 2026-04-07 | Decide whether to raise limit. | Open |   |
| OI-2603-03 | C10567 | Stonecat Energy Trading, LLC | Guaranty GTY-0174, \$8,000,000, expires 4/24/2026. No renewal on register. | A. Allen | 2026-04-07 | Treasury to chase renewal from Rockhaven. | Open |   |
| OI-2603-04 | none | Windgap Solar Holdings, LLC | Active agreement EEI-0594, no CRMS record. | A. Knight | 2026-04-07 | Complete onboarding form; CRMS set-up follows. | Open |   |
| OI-2603-05 | C10544 | Falls Run Energy, LLC | LC CFB-0093352, \$3,000,000, expires 4/15/2026. Extension not yet on register. | A. Allen | 2026-04-07 | Confirm auto-extension. | Open |   |
| OI-2603-06 | C10073 | Lakota Plains Electric Cooperative, Inc. | Load row 2 rejected 4/8: OLD\_VALUE sent as A2, CRMS holds A1. | B. Guzman | 2026-04-08 | Resend with April load. | Open | Added after load. |

## Master\_Agreement\_Register\_20260430.xlsx

[Open the file](inputs/Master_Agreement_Register_20260430.xlsx) · Excel workbook, 23 KB

**Sheet: Master Agreements**

| Perkiomen Energy Corporation - Contract Administration |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wholesale master agreement register as of April 30, 2026 (A. Knight) |   |   |   |   |   |   |   |   |   |   |   |
| Agreement No. | CRMS ID | Counterparty legal name | LEI | Type | Agreement date | Close-out netting | Collateral annex | Threshold basis | Fixed threshold (USD) | Status | Remarks |
| EEI-0467 | C10340 | Shenango Electric Company | 549300D1BWJZ3ZL2ZR28 | EEI | 2005-05-02 | Y | N | None |   | Superseded | Replaced by ISD-0342. |
| EEI-0498 | C10201 | Juniata Generation, LLC | 984500VDZU5MRQ8BPU38 | EEI | 2006-03-16 | Y | N | None |   | Superseded | Replaced by ISD-0331. |
| EEI-0513 | C10013 | Borough of Stonebridge, Pennsylvania | 549300U0ZRH1JVDQC185 | EEI | 2012-04-12 | Y | N | None |   | Active |   |
| EEI-0514 | C10053 | Gray Ferry Retail Electric, LLC | 984500CVTNBYA9N0WM51 | EEI | 2021-03-23 | Y | N | None |   | Active | Trading suspended by Credit. |
| EEI-0515 | C10064 | Hoosier Prairie Power Cooperative, Inc. | 2549005FVQWJUCJYSA20 | EEI | 2011-04-02 | Y | N | None |   | Active |   |
| EEI-0517 | C10073 | Lakota Plains Electric Cooperative, Inc. | 549300HN747MHDAMK595 | EEI | 2019-03-06 | Y | N | None |   | Active |   |
| EEI-0518 | C10126 | Ridgeline Renewables Operating, LLC | 254900KGH7MVXTEAQ261 | EEI | 2014-11-11 | Y | N | None |   | Active |   |
| EEI-0520 | C10129 | Allegheny Front Power, LLC | 25490022Q3PMC5SH3J07 | EEI | 2010-02-20 | Y | N | None |   | Active |   |
| EEI-0522 | C10134 | Tri-Rivers Electric Company | 5493W3Y24PSP61K55W83 | EEI | 2015-02-09 | Y | N | None |   | Active |   |
| EEI-0524 | C10140 | Hampshire Forge Utilities, Inc. | 549300K8EW6TSGZTZ296 | EEI | 2024-02-07 | Y | N | None |   | Active |   |
| EEI-0526 | C10148 | City of Amberly, Delaware | 984500RM1SKS3P7PFM83 | EEI | 2024-05-06 | Y | N | None |   | Active |   |
| EEI-0528 | C10204 | Pocono Ridge Energy Partners, LLC | 5493W3K75DQGH4GHLT89 | EEI | 2018-02-20 | Y | N | None |   | Active |   |
| EEI-0530 | C10212 | Big Savage Wind Power, LLC | 5493W325RM8NWGVG2J03 | EEI | 2024-04-11 | Y | N | None |   | Active |   |
| EEI-0532 | C10232 | Antietam Wind Farm, LLC | 2549W3LZ1GF57QSYX893 | EEI | 2009-08-14 | Y | Y | Rating table |   | Active |   |
| EEI-0534 | C10318 | Potomac Uplands Electric Cooperative, Inc. | 5493W35CV9PNVPAVT550 | EEI | 2016-12-25 | Y | N | None |   | Active |   |
| EEI-0535 | C10321 | Sandfell Marketing U.S., Inc. | 254900XYW456CRW8M066 | EEI | 2015-06-03 | Y | Y | Rating table |   | Active |   |
| EEI-0537 | C10336 | Chalk Ridge Energy Center, LLC | 5493W32649ZDCT0Z8L55 | EEI | 2017-02-20 | Y | N | None |   | Active |   |
| EEI-0538 | C10342 | Adams Furnace Rural Electric Cooperative, Inc. | 5493W3VMHKJ0LN0RUT65 | EEI | 2022-07-02 | Y | Y | Rating table |   | Active |   |
| EEI-0540 | C10352 | Grand Prairie Energy Services, Inc. | 254900WBZJQN5WG6VB62 | EEI | 2019-03-13 | Y | N | None |   | Active |   |
| EEI-0541 | C10372 | Van Kessel Energy US, Inc. | 254900ELV7ZY44CDDP09 | EEI | 2011-04-15 | Y | N | None |   | Active |   |
| EEI-0543 | C10397 | Cobbs Run Retail Energy, LLC | 254900FGTKCZ6YHV5842 | EEI | 2020-10-10 | Y | N | None |   | Active |   |
| EEI-0545 | C10400 | Crestline Retail Electric, LLC | 984500H20G2XAJWDKZ80 | EEI | 2019-11-22 | Y | N | None |   | Active |   |
| EEI-0547 | C10401 | Old Commonwealth Generation Cooperative | 254900ZX3XE036TP3412 | EEI | 2020-09-13 | Y | N | None |   | Active |   |
| EEI-0548 | C10443 | Brunner Run Generating Company, LLC | 5493W38WSPNKWZALQF76 | EEI | 2015-05-28 | Y | Y | Rating table |   | Active |   |
| EEI-0550 | C10460 | Oneida Central Electric &amp; Gas Corporation | 984500ASVC2CQ4N88A05 | EEI | 2012-06-11 | Y | N | None |   | Active |   |
| EEI-0552 | C10476 | Orchard Hill Energy, LLC | 549300HD8B6R69QH2K14 | EEI | 2019-08-26 | Y | N | None |   | Active |   |
| EEI-0554 | C10478 | Amity Gardens Energy, LLC | 5493W380S7XS6KXQLP12 | EEI | 2023-08-11 | Y | N | None |   | Active |   |
| EEI-0556 | C10486 | Delmarva Crossroads Electric Cooperative, Inc. | 5493W32NKCYMJW8E0192 | EEI | 2018-09-03 | Y | N | None |   | Active |   |
| EEI-0557 | C10494 | Cape Henlopen Fuels, Inc. | 254900WU4G878THMLG53 | EEI | 2014-07-11 | Y | N | None |   | Terminated |   |
| EEI-0559 | C10544 | Falls Run Energy, LLC | 9845W3TFR1H06MH0XH74 | EEI | 2011-05-09 | Y | N | None |   | Active |   |
| EEI-0560 | C10552 | Great Bend Gas &amp; Electric Company | 254900WMCDKYJK4HSQ47 | EEI | 2024-05-27 | Y | N | None |   | Active |   |
| EEI-0562 | C10561 | Buckeye Lakes Joint Municipal Power Agency | 984500SS7UTH5CNJC506 | EEI | 2020-10-11 | N | Y | Rating table |   | Active |   |
| EEI-0564 | C10584 | Elk Narrows Power, LLC | 549300WB4CXETAD98421 | EEI | 2011-01-10 | Y | N | None |   | Active | Formerly Tidewater Merchant Generation, LLC. Name change eff. 4/1/2026; certificate of amendment on file 4/9/2026. |
| EEI-0565 | C10602 | Nittany Retail Power, LLC | 9845005Q5YNW9V4FE090 | EEI | 2013-08-12 | Y | N | None |   | Active |   |
| EEI-0567 | C10615 | City of Dunham Falls, Ohio | 549300YTXZJXLYE3EY60 | EEI | 2011-11-05 | Y | N | None |   | Active |   |
| EEI-0569 | C10624 | Kestrel Retail Energy, LLC | 2549006GZ80C78RZFC49 | EEI | 2018-08-11 | Y | N | None |   | Active |   |
| EEI-0571 | C10633 | Silver Thread Power Marketing, LLC | 254900AMS57N05JPC535 | EEI | 2016-09-16 | Y | N | None |   | Active |   |
| EEI-0572 | C10637 | Central Wabash Public Service Company | 549300ZQ793L7PGN8R76 | EEI | 2021-11-17 | Y | N | None |   | Active |   |
| EEI-0573 | C10667 | Chesterbrook Power &amp; Light Company | 98450061VL42K97GYZ91 | EEI | 2013-08-23 | Y | N | None |   | Active |   |
| EEI-0574 | C10676 | Ashlar Valley Electric Company | 2549006Z7CWWGUS8AP42 | EEI | 2012-12-17 | Y | Y | Rating table |   | Active |   |
| EEI-0575 | C10701 | Kanawha Southern Electric Company | 5493W3A6SU0N1U4RJR75 | EEI | 2017-09-19 | Y | Y | Rating table |   | Active |   |
| EEI-0576 | C10733 | Heron Lake Municipal Utilities | 984500EXH0MRSZP20P17 | EEI | 2023-09-22 | Y | N | None |   | Active |   |
| EEI-0578 | C10736 | Blue Knob Electric Cooperative, Inc. | 2549000CK3DJ4WLBV457 | EEI | 2021-06-07 | Y | N | None |   | Active |   |
| EEI-0580 | C10746 | Saxon Hill Gas Marketing, Inc. | 2549W3QV110EC9PSTW27 | EEI | 2014-04-27 | Y | N | None |   | Terminated |   |
| EEI-0581 | C10758 | New Castle Coastal Gas Company | 2549W3GXMNX2J9QBEQ38 | EEI | 2014-03-17 | Y | N | None |   | Active |   |
| EEI-0583 | C10761 | Osprey Point Generation, LLC | 549300UVMLXK548EZK28 | EEI | 2024-07-06 | Y | N | None |   | Active |   |
| EEI-0584 | C10766 | Dominy Gas Light Company | 254900TM69ZK053JZT56 | EEI | 2012-03-10 | Y | Y | Rating table |   | Active |   |
| EEI-0585 | C10791 | Mill Hollow Retail Power, LLC | 254900NL207P6T9J3V06 | EEI | 2014-12-23 | Y | N | None |   | Active |   |
| EEI-0587 | C10796 | Osprey Point Energy Services, LLC | 5493004KPYX5CK0CF529 | EEI | 2011-12-06 | Y | N | None |   | Active |   |
| EEI-0589 | C10803 | Liberty Row Energy, LLC | 984500QZ41WTAAVRV168 | EEI | 2021-08-14 | Y | N | None |   | Active |   |
| EEI-0591 | C10805 | Raritan Northern Gas Company | 549300WX84S48TUU9U21 | EEI | 2020-11-07 | Y | Y | Rating table |   | Active |   |
| EEI-0594 | C11021 | Windgap Solar Holdings, LLC | 2549004276QZ3N5CYL15 | EEI | 2026-03-24 | Y | N | None |   | Active |   |
| ISD-0288 | C10738 | Belmont Hudson Capital Markets, Inc. | 2549005WUTUUWK7LMZ02 | ISDA | 2008-05-18 | Y | N | None |   | Superseded | Replaced by ISD-0379. |
| ISD-0303 | C10021 | Bluestem Ethanol, LLC | 984500HJG5KJVYK74D52 | ISDA | 2015-10-27 | Y | Y | Fixed | 1500000 | Active | Amendment No. 2 dated 3/12/2026: threshold raised from \$1,000,000 to \$1,500,000. |
| ISD-0304 | C10030 | Marcus Point Industrial Gases, LLC | 254900JD510VJUS6T328 | ISDA | 2024-05-26 | Y | N | None |   | Active |   |
| ISD-0306 | C10031 | Northeast Corridor Energy, LLC | 984500FDV41DY14KV403 | ISDA | 2019-05-20 | Y | N | None |   | Terminated |   |
| ISD-0308 | C10034 | Ohio &amp; Erie Power Brokers, LLC | 984500V398N7CDHSYT35 | ISDA | 2011-09-18 | Y | N | None |   | Terminated |   |

… (108 more rows in the original file)

**Sheet: CSA Rating Tables**

| Perkiomen Energy Corporation - Contract Administration |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Collateral thresholds that move with ratings, USD. Where S&amp;P and Moody's differ the lower rating applies. |   |   |   |   |   |   |   |   |
| Agreement No. | CRMS ID | Counterparty legal name | Rated party | A-/A3 or higher | BBB+/Baa1 | BBB/Baa2 | BBB-/Baa3 | Below BBB-/Baa3 or not rated |
| EEI-0532 | C10232 | Antietam Wind Farm, LLC | Counterparty | 32000000 | 24000000 | 16000000 | 8000000 | 0 |
| EEI-0535 | C10321 | Sandfell Marketing U.S., Inc. | Guarantor | 16000000 | 12000000 | 8000000 | 4000000 | 0 |
| EEI-0538 | C10342 | Adams Furnace Rural Electric Cooperative, Inc. | Counterparty | 32000000 | 24000000 | 16000000 | 8000000 | 0 |
| EEI-0548 | C10443 | Brunner Run Generating Company, LLC | Counterparty | 32000000 | 24000000 | 16000000 | 8000000 | 0 |
| EEI-0562 | C10561 | Buckeye Lakes Joint Municipal Power Agency | Counterparty | 8000000 | 6000000 | 4000000 | 2000000 | 0 |
| EEI-0574 | C10676 | Ashlar Valley Electric Company | Counterparty | 24000000 | 18000000 | 12000000 | 6000000 | 0 |
| EEI-0575 | C10701 | Kanawha Southern Electric Company | Counterparty | 32000000 | 24000000 | 16000000 | 8000000 | 0 |
| EEI-0584 | C10766 | Dominy Gas Light Company | Counterparty | 20000000 | 15000000 | 10000000 | 5000000 | 0 |
| EEI-0591 | C10805 | Raritan Northern Gas Company | Counterparty | 32000000 | 24000000 | 16000000 | 8000000 | 0 |
| ISD-0318 | C10109 | Moraine Power Holdings, LLC | Counterparty | 20000000 | 15000000 | 10000000 | 5000000 | 0 |
| ISD-0322 | C10125 | Hartwell Sachse Commodities LLC | Counterparty | 32000000 | 24000000 | 16000000 | 8000000 | 0 |
| ISD-0325 | C10144 | Lower Chesapeake Gas Company | Counterparty | 24000000 | 18000000 | 12000000 | 6000000 | 0 |
| ISD-0331 | C10201 | Juniata Generation, LLC | Counterparty | 16000000 | 12000000 | 8000000 | 4000000 | 0 |
| ISD-0335 | C10230 | Northfork Energy Marketing, LLC | Guarantor | 20000000 | 15000000 | 10000000 | 5000000 | 0 |
| ISD-0340 | C10333 | Wexcombe North America Gas &amp; Power, LLC | Guarantor | 20000000 | 15000000 | 10000000 | 5000000 | 0 |
| ISD-0342 | C10340 | Shenango Electric Company | Counterparty | 24000000 | 18000000 | 12000000 | 6000000 | 0 |
| ISD-0345 | C10379 | Fenwick Sound Energy Company | Counterparty | 32000000 | 24000000 | 16000000 | 8000000 | 0 |
| ISD-0347 | C10408 | Mahoning &amp; Western Power Company | Counterparty | 24000000 | 18000000 | 12000000 | 6000000 | 0 |
| ISD-0351 | C10437 | East Monocacy Electric Company | Counterparty | 20000000 | 15000000 | 10000000 | 5000000 | 0 |
| ISD-0356 | C10448 | Stuyvesant Morgan Trading Company | Counterparty | 32000000 | 24000000 | 16000000 | 8000000 | 0 |
| ISD-0360 | C10465 | Caldera Midstream Partners, L.P. | Counterparty | 32000000 | 24000000 | 16000000 | 8000000 | 0 |
| ISD-0362 | C10469 | Camden Glass Manufacturing Company | Counterparty | 32000000 | 24000000 | 16000000 | 8000000 | 0 |
| ISD-0364 | C10475 | Maplewood Dominion Bank | Counterparty | 40000000 | 30000000 | 20000000 | 10000000 | 0 |
| ISD-0365 | C10489 | Grayling Edison Company | Counterparty | 20000000 | 15000000 | 10000000 | 5000000 | 0 |
| ISD-0367 | C10523 | Caisse Rhenane de Credit S.A. | Counterparty | 32000000 | 24000000 | 16000000 | 8000000 | 0 |
| ISD-0368 | C10529 | Pacific Harbor Bank, N.A. | Counterparty | 40000000 | 30000000 | 20000000 | 10000000 | 0 |
| ISD-0377 | C10702 | Cobalt Range Appalachia, LLC | Guarantor | 8000000 | 6000000 | 4000000 | 2000000 | 0 |
| ISD-0379 | C10738 | Belmont Hudson Capital Markets, Inc. | Counterparty | 24000000 | 18000000 | 12000000 | 6000000 | 0 |
| ISD-0382 | C10794 | Tallgate Power Marketing, LLC | Guarantor | 24000000 | 18000000 | 12000000 | 6000000 | 0 |
| ISD-0387 | C10870 | Eastham Generation Company, LLC | Guarantor | 32000000 | 24000000 | 16000000 | 8000000 | 0 |

## Ratings\_Feed\_20260430.csv

[Open the file](inputs/Ratings_Feed_20260430.csv) · CSV table, 12 KB

| AS\_OF | ENTITY\_NAME | LEI | CTRY | SP\_LT\_ICR | SP\_OUTLOOK | SP\_ACTION | SP\_ACTION\_DATE | MDY\_LT\_RATING | MDY\_OUTLOOK | MDY\_ACTION | MDY\_ACTION\_DATE | FITCH\_LT\_IDR | FITCH\_ACTION\_DATE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-04-30 | Adams Furnace Rural Electric Cooperative, Inc. | 5493W3VMHKJ0LN0RUT65 | US | A | STABLE | DNG | 2025-06-08 |   |   |   |   |   |   |
| 2026-04-30 | Aldgate &amp; Pryce Bank plc | 2549007XMBC01LEJRU29 | GB | A | STABLE | AFF | 2025-10-26 | A1 | STABLE | AFF | 2025-11-15 |   |   |
| 2026-04-30 | Altamaha River Power Company | 5493001G7YWBXCWC4M78 | US | A- | STABLE | AFF | 2024-06-01 | A3 | STABLE | AFF | 2025-01-22 |   |   |
| 2026-04-30 | Antietam Wind Farm, LLC | 2549W3LZ1GF57QSYX893 | US | BBB- | STABLE | DNG | 2025-07-13 | Baa3 | NEG | AFF | 2025-12-01 |   |   |
| 2026-04-30 | Ashlar Valley Electric Company | 2549006Z7CWWGUS8AP42 | US | BBB+ | STABLE | AFF | 2024-01-01 | A3 | STABLE | DNG | 2024-07-17 |   |   |
| 2026-04-30 | Aurelio Commodities Holding S.A. | 98450038KWUXC2CUZG09 | CH | BBB | STABLE | UPG | 2025-05-13 | WR |   |   |   | BBB | 2024-06-10 |
| 2026-04-30 | Banco Cantabrico del Norte, S.A. | 984500W3RFRS0R693K34 | ES | A+ | STABLE | AFF | 2025-09-24 | A1 | STABLE | AFF | 2025-09-12 | A | 2024-07-26 |
| 2026-04-30 | Banque du Littoral S.A., New York Branch | 549300RFW06GEJZ6FR04 | US | A+ | NEG | AFF | 2024-02-07 | A1 | STABLE | AFF | 2024-10-05 |   |   |
| 2026-04-30 | Beacon Shoals Power Company | 254900HY9QNM24K2DV06 | US | A- | STABLE | UPG | 2025-08-22 | A3 | POS | DNG | 2025-12-13 |   |   |
| 2026-04-30 | Belmont Hudson Capital Markets, Inc. | 2549005WUTUUWK7LMZ02 | US | A+ | NEG | AFF | 2024-09-14 | A1 | STABLE | AFF | 2024-03-02 |   |   |
| 2026-04-30 | Berks Iron &amp; Alloy, Inc. | 984500LYATYM9BC4E194 | US | BBB | STABLE | AFF | 2024-08-17 | Baa2 | STABLE | AFF | 2024-04-16 | BBB+ | 2025-07-15 |
| 2026-04-30 | Bitterroot Gas Transmission LP | 254900E3UJTXP37K2038 | US | BBB | STABLE | AFF | 2025-05-14 | Baa2 | STABLE | UPG | 2024-11-07 | BBB | 2025-05-07 |
| 2026-04-30 | Blackwater Basin Producers, L.L.C. | 984500YQR4NDRUT6WR21 | US | BB+ | STABLE | AFF | 2024-10-07 | Ba1 | STABLE | UPG | 2025-02-04 | BB+ | 2025-08-23 |
| 2026-04-30 | Borough of Wickford, New Jersey | 254900TXDE9E6EL4R808 | US | A | STABLE | UPG | 2024-11-02 | A2 | NEG | UPG | 2025-09-24 |   |   |
| 2026-04-30 | Brunner Run Generating Company, LLC | 5493W38WSPNKWZALQF76 | US | BBB- | STABLE | AFF | 2024-10-07 | Baa3 | STABLE | UPG | 2025-06-20 | BBB | 2025-06-14 |
| 2026-04-30 | Buckeye Lakes Joint Municipal Power Agency | 984500SS7UTH5CNJC506 | US | A+ | STABLE | AFF | 2025-03-16 |   |   |   |   | A+ | 2025-07-16 |
| 2026-04-30 | Cabin Creek Natural Gas, LLC | 984500Q87ER66MKYAT66 | US | BB- | STABLE | DNG | 2025-12-05 | B1 | STABLE | DNG | 2025-10-11 | BB- | 2024-01-06 |
| 2026-04-30 | Caisse Rhenane de Credit S.A. | 984500KWH00ED20BRL89 | FR | A | STABLE | AFF | 2025-09-03 | A1 | STABLE | UPG | 2024-03-22 |   |   |
| 2026-04-30 | Caldera Midstream Partners, L.P. | 549300DCPG7KSG6KL758 | US | BB+ | NEG | DNG | 2026-04-17 | Baa3 | STABLE | AFF | 2025-06-08 |   |   |
| 2026-04-30 | Camden Glass Manufacturing Company | 984500SFVZRABXZBQS39 | US | BBB | STABLE | UPG | 2024-02-03 | Baa2 | STABLE | DNG | 2024-02-11 |   |   |
| 2026-04-30 | Cedar Fork Municipal Gas Authority | 254900KA9EHS7QTJGA37 | US | A+ | POS | DNG | 2024-08-26 | A1 | POS | AFF | 2025-10-24 | A | 2025-01-07 |
| 2026-04-30 | Central Wabash Public Service Company | 549300ZQ793L7PGN8R76 | US | BBB+ | STABLE | DNG | 2025-07-07 | Baa1 | STABLE | AFF | 2024-02-03 |   |   |
| 2026-04-30 | Chalk Ridge Energy Center, LLC | 5493W32649ZDCT0Z8L55 | US | BB+ | STABLE | AFF | 2025-10-04 | Ba1 | STABLE | AFF | 2024-08-20 |   |   |
| 2026-04-30 | Chesterbrook Power &amp; Light Company | 98450061VL42K97GYZ91 | US | BBB+ | NEG | DNG | 2026-03-11 | A3 | NEG | AFF | 2024-09-08 |   |   |
| 2026-04-30 | Cobalt Range Energy Corporation | 984500B04D7PY5C5YF70 | US | BBB+ | NEG | AFF | 2024-08-22 | Baa1 | NEG | AFF | 2024-02-20 | BBB+ | 2024-09-18 |
| 2026-04-30 | Continental Fidelity Bank, N.A. | 5493009FSH0016E9H695 | US | A+ | STABLE | AFF | 2024-07-06 | Aa3 | STABLE | AFF | 2025-05-08 | A | 2024-11-15 |
| 2026-04-30 | Cumberland Plateau Energy Corp. | 984500NW0NTXT84GUT67 | US | BBB- | STABLE | AFF | 2025-05-19 | Baa3 | NEG | AFF | 2024-06-22 | BBB | 2025-05-23 |
| 2026-04-30 | Delmar Reach Refining Company, LLC | 549300YRW88D8KEG5E11 | US | BB+ | STABLE | AFF | 2025-09-16 | Ba2 | POS | AFF | 2025-07-25 |   |   |
| 2026-04-30 | Delmarva Crossroads Electric Cooperative, Inc. | 5493W32NKCYMJW8E0192 | US | A- | POS | UPG | 2025-10-24 |   |   |   |   | A- | 2024-10-08 |
| 2026-04-30 | Desert Basin Electric Company | 549300VVN3HB9HACKP76 | US | BBB+ | STABLE | UPG | 2025-02-03 | Baa1 | POS | AFF | 2024-09-03 | BBB+ | 2025-01-10 |
| 2026-04-30 | Dominy Gas Light Company | 254900TM69ZK053JZT56 | US | A- | STABLE | AFF | 2025-05-08 | Baa1 | STABLE | UPG | 2024-06-05 |   |   |
| 2026-04-30 | Dunmore Industries, Inc. | 9845002B3JBNZTC8JE64 | US | BB+ | POS | AFF | 2024-07-22 | Ba1 | POS | AFF | 2024-09-09 | BB+ | 2024-10-26 |
| 2026-04-30 | East Monocacy Electric Company | 549300PCC1QNG5CPXC25 | US | BBB+ | STABLE | DNG | 2024-03-14 | Baa2 | POS | AFF | 2025-07-26 | A- | 2024-12-07 |
| 2026-04-30 | Eastham Power Group, Inc. | 2549000V1B3P3E9GQ132 | US | BBB- | STABLE | AFF | 2024-12-08 | Baa3 | STABLE | UPG | 2025-06-06 |   |   |
| 2026-04-30 | Endless Mountain Resources, L.P. | 254900VYVT0Q823YMW84 | US | BBB- | STABLE | DNG | 2025-04-08 | Baa3 | STABLE | AFF | 2024-12-06 |   |   |
| 2026-04-30 | Fenwick Sound Energy Company | 984500HG1ZJDMTJSWN91 | US | A- | STABLE | DNG | 2024-03-13 | A3 | STABLE | AFF | 2024-09-01 |   |   |
| 2026-04-30 | First Schuylkill Savings Bank | 9845W3B41GNCMA3JH781 | US | BBB+ | STABLE | AFF | 2025-10-04 | Baa1 | STABLE | UPG | 2024-02-13 |   |   |
| 2026-04-30 | Fulton Meriwether Bank, N.A. | 549300B9FSG3D3NHFC05 | US | A+ | STABLE | AFF | 2025-06-27 | Aa3 | STABLE | UPG | 2024-10-11 |   |   |
| 2026-04-30 | Glen Mills Paperboard, Inc. | 984500S3A7TAQNYBTM83 | US | BBB- | STABLE | DNG | 2024-02-07 | Ba1 | NEG | AFF | 2024-08-17 |   |   |
| 2026-04-30 | Grand Prairie Utilities, Inc. | 9845W3ZNWCTMYEM6LX55 | US | A- | STABLE | AFF | 2025-03-01 | A3 | STABLE | AFF | 2024-03-11 | A- | 2025-03-13 |
| 2026-04-30 | Grayling Edison Company | 254900SQH5UJG0R3LG40 | US | BBB | NEG | UPG | 2024-11-02 | Baa1 | STABLE | DNG | 2025-08-17 |   |   |
| 2026-04-30 | Great Bend Gas &amp; Electric Company | 254900WMCDKYJK4HSQ47 | US | A | NEG | UPG | 2026-04-14 | A3 | STABLE | AFF | 2024-01-06 | A | 2025-09-03 |
| 2026-04-30 | Great Cypress Paper Company | 2549003X9Z777ZE5RD13 | US | BBB- | STABLE | AFF | 2024-09-03 | Baa3 | POS | AFF | 2024-07-25 |   |   |
| 2026-04-30 | Great Western Plains Bank, N.A. | 254900KRWWL5UVYC8P14 | US | A- | STABLE | AFF | 2024-03-23 | A2 | STABLE | AFF | 2024-07-19 | A | 2025-03-22 |
| 2026-04-30 | Gulf Horizon LNG, LLC | 25490050YLBHM4UA1X68 | US | BB+ | NEG | AFF | 2024-10-02 | Ba1 | NEG | AFF | 2024-07-03 | BB | 2024-04-02 |
| 2026-04-30 | Halvorsen Infrastructure Inc. | 9845W3KQKKBETS39NS87 | US | A- | STABLE | AFF | 2025-05-05 | Baa1 | STABLE | UPG | 2024-03-23 |   |   |
| 2026-04-30 | Hampshire Forge Utilities, Inc. | 549300K8EW6TSGZTZ296 | US | BBB- | STABLE | AFF | 2024-11-21 | Baa3 | POS | DNG | 2024-10-08 | BB+ | 2025-06-20 |
| 2026-04-30 | Harcourt National Bank | 984500AGM48DNBJWBU92 | US | BBB+ | NEG | DNG | 2026-04-20 | A3 | STABLE | AFF | 2024-05-12 | BBB | 2024-12-17 |
| 2026-04-30 | Harrow Chemical Corporation | 549300VJWKVPB9ARWG04 | US | NR |   | WDN | 2026-04-02 | Baa3 | STABLE | AFF | 2025-02-23 | BBB- | 2024-05-09 |
| 2026-04-30 | Hartwell Sachse Commodities LLC | 984500ZEBJJLDJ8N5B80 | US | A+ | STABLE | UPG | 2025-02-09 | A1 | STABLE | UPG | 2024-12-26 |   |   |
| 2026-04-30 | Hawk Run Energy Corporation | 549300ANQB9AT0NVLU79 | US | BBB- | POS | AFF | 2025-06-09 | Baa3 | STABLE | AFF | 2024-03-08 |   |   |
| 2026-04-30 | Hay Creek Solar, LLC | 54930047V6M2EB63ST82 | US | BB+ | STABLE | UPG | 2025-01-02 | Ba1 | STABLE | DNG | 2025-07-26 | BB+ | 2025-06-25 |
| 2026-04-30 | Heron Lake Municipal Utilities | 984500EXH0MRSZP20P17 | US | AA- | STABLE | UPG | 2024-07-11 |   |   |   |   |   |   |
| 2026-04-30 | Hocking Hills Power Company | 5493W30JA8TKQ8HN0V04 | US | A | STABLE | AFF | 2025-03-16 | A3 | NEG | AFF | 2024-01-04 |   |   |
| 2026-04-30 | Iron Range Utilities Holding Corp. | 254900V0YWWUWB6E5B49 | US | A | STABLE | AFF | 2024-11-21 | A2 | STABLE | AFF | 2025-06-15 |   |   |
| 2026-04-30 | Juniata Generation, LLC | 984500VDZU5MRQ8BPU38 | US | BBB+ | NEG | UPG | 2026-04-07 | Baa1 | STABLE | UPG | 2026-04-15 | BBB+ | 2024-03-18 |
| 2026-04-30 | Kanawha Southern Electric Company | 5493W3A6SU0N1U4RJR75 | US | A- | STABLE | AFF | 2025-05-03 | Baa1 | NEG | UPG | 2024-09-20 | A | 2025-10-04 |
| 2026-04-30 | Keystone Boroughs Joint Power Association | 984500GNEZ3LY3D1VH15 | US | NR |   |   |   | A1 | STABLE | DNG | 2025-11-22 |   |   |
| 2026-04-30 | Kitano Trust Bank, Ltd., New York Branch | 5493W34TT6YZ8YCK8865 | US | A | STABLE | AFF | 2025-05-17 | A1 | STABLE | UPG | 2025-02-12 | A+ | 2024-01-12 |

… (40 more rows in the original file)

## Treasury\_Collateral\_Register\_20260430.xlsx

[Open the file](inputs/Treasury_Collateral_Register_20260430.xlsx) · Excel workbook, 14 KB

**Sheet: LCs Held**

| Perkiomen Energy Corporation - Treasury Operations |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Collateral register: standby letters of credit held as of April 30, 2026 (A. Allen) |   |   |   |   |   |   |   |   |   |   |   |   |
| LC No. | CRMS ID | Applicant / counterparty | Issuing bank | Bank LEI | Ccy | Face amount | USD equivalent | Issue date | Current expiry | Auto-extend | Status | Remarks |
| BDL-NY-48820 | C10746 | Saxon Hill Gas Marketing, Inc. | Banque du Littoral S.A., New York Branch | 549300RFW06GEJZ6FR04 | USD | 500000 | 500000 | 2022-09-15 | 2025-09-14 | N | Expired |   |
| BDL-NY-54471 | C10012 | Cold Spring Commodity Partners, LLC | Banque du Littoral S.A., New York Branch | 549300RFW06GEJZ6FR04 | USD | 2000000 | 2000000 | 2025-05-30 | 2026-05-29 | N | Active |   |
| BDL-NY-55209 | C10796 | Osprey Point Energy Services, LLC | Banque du Littoral S.A., New York Branch | 549300RFW06GEJZ6FR04 | USD | 3000000 | 3000000 | 2026-01-20 | 2027-01-19 | Y | Active |   |
| CFB-0071840 | C10517 | Hunting Park Energy Trading, L.P. | Continental Fidelity Bank, N.A. | 5493009FSH0016E9H695 | USD | 2500000 | 2500000 | 2021-05-10 | 2025-05-09 | N | Returned | Returned 3/3/2025. |
| CFB-0093352 | C10544 | Falls Run Energy, LLC | Continental Fidelity Bank, N.A. | 5493009FSH0016E9H695 | USD | 3000000 | 3000000 | 2024-04-16 | 2027-04-15 | Y | Active | Auto-extended 4/15/2026; no non-extension notice received. |
| CFB-0095518 | C10397 | Cobbs Run Retail Energy, LLC | Continental Fidelity Bank, N.A. | 5493009FSH0016E9H695 | USD | 2000000 | 2000000 | 2025-02-27 | 2027-02-26 | Y | Active | Amendment 1 dated 3/10/2026 increased amount from \$1,500,000. |
| FSS-L-2291 | C10063 | Wharton Furnace Gas Marketing, LLC | First Schuylkill Savings Bank | 9845W3B41GNCMA3JH781 | USD | 750000 | 750000 | 2025-08-04 | 2026-08-03 | Y | Active |   |
| GWP-260318-02 | C10462 | Tamarack Energy Trading, LLC | Great Western Plains Bank, N.A. | 254900KRWWL5UVYC8P14 | USD | 1250000 | 1250000 | 2026-03-18 | 2027-03-17 | Y | Active |   |
| HNB-SB-40117 | C10624 | Kestrel Retail Energy, LLC | Harcourt National Bank | 984500AGM48DNBJWBU92 | USD | 6000000 | 6000000 | 2025-09-12 | 2026-09-11 | Y | Active |   |
| HNB-SB-40362 | C10749 | Blue Marsh Energy Services, LLC | Harcourt National Bank | 984500AGM48DNBJWBU92 | USD | 2500000 | 2500000 | 2026-01-08 | 2027-01-07 | Y | Active |   |
| KTB-770060 | C10803 | Liberty Row Energy, LLC | Kitano Trust Bank, Ltd., New York Branch | 5493W34TT6YZ8YCK8865 | USD | 500000 | 500000 | 2025-07-19 | 2026-07-18 | Y | Active |   |
| KTB-771149 | C10087 | Loyalsock Energy Center, LLC | Kitano Trust Bank, Ltd., New York Branch | 5493W34TT6YZ8YCK8865 | USD | 500000 | 500000 | 2025-07-23 | 2026-07-22 | Y | Active |   |
| SBY-771204 | C10621 | Slate Belt Energy Supply, LLC | Kitano Trust Bank, Ltd., New York Branch | 5493W34TT6YZ8YCK8865 | USD | 3500000 | 3500000 | 2025-10-01 | 2026-09-30 | Y | Active |   |
| LBB-25-01189 | C10184 | Broad &amp; Vine Energy Advisors, LLC | Lenox &amp; Bristol Bank, N.A. | 9845W38BUCBZSDBVVN39 | USD | 4000000 | 4000000 | 2025-12-25 | 2026-12-24 | Y | Active |   |
| LBB-26-00718 | C10791 | Mill Hollow Retail Power, LLC | Lenox &amp; Bristol Bank, N.A. | 9845W38BUCBZSDBVVN39 | USD | 2000000 | 2000000 | 2026-04-22 | 2027-04-21 | Y | Active |   |
| RCE-SBLC-76357 | C10478 | Amity Gardens Energy, LLC | Royal Chartered Bank of Canada East | 254900NP2VKP3VQM2877 | USD | 2000000 | 2000000 | 2025-07-12 | 2026-07-11 | Y | Active |   |
| RCE-SBLC-76395 | C10932 | Tuscarawas Municipal Light Department | Royal Chartered Bank of Canada East | 254900NP2VKP3VQM2877 | USD | 2500000 | 2500000 | 2025-09-11 | 2026-09-10 | Y | Active |   |
| RCE-SBLC-76406 | C10263 | Anthracite Trail Pipeline Company, LLC | Royal Chartered Bank of Canada East | 254900NP2VKP3VQM2877 | USD | 1000000 | 1000000 | 2025-09-01 | 2026-08-31 | Y | Active |   |
| RCE-SBLC-76460 | C10767 | Patriot Trace Natural Gas, LLC | Royal Chartered Bank of Canada East | 254900NP2VKP3VQM2877 | USD | 750000 | 750000 | 2025-12-25 | 2026-12-24 | Y | Active |   |
| RCE-SBLC-76689 | C10124 | Eastern Seaboard Power Trading, LLC | Royal Chartered Bank of Canada East | 254900NP2VKP3VQM2877 | USD | 4000000 | 4000000 | 2025-07-27 | 2026-07-26 | Y | Active |   |
| RCE-SBLC-77031 | C10095 | Georgian Shield Energy ULC | Royal Chartered Bank of Canada East | 254900NP2VKP3VQM2877 | CAD | 4000000 | 2900000 | 2026-04-02 | 2027-04-01 | Y | Active |   |
| SMB-S-109233 | C10716 | Old Dominion Trail Energy, LLC | Second Merchants Bank, N.A. | 254900Q2FRN9DW3CE826 | USD | 1000000 | 1000000 | 2022-02-01 | 2025-01-31 | N | Expired | Not renewed; trading ceased. |
| SMB-S-116460 | C10926 | Greenleaf Community Energy, LLC | Second Merchants Bank, N.A. | 254900Q2FRN9DW3CE826 | USD | 750000 | 750000 | 2025-09-28 | 2026-09-27 | Y | Active |   |
| SMB-S-116902 | C10633 | Silver Thread Power Marketing, LLC | Second Merchants Bank, N.A. | 254900Q2FRN9DW3CE826 | USD | 4000000 | 4000000 | 2025-01-08 | 2027-01-07 | Y | Returned | Original returned to bank for cancellation 4/10/2026 at applicant's request; release approved N. George. |
| SMB-S-117206 | C10602 | Nittany Retail Power, LLC | Second Merchants Bank, N.A. | 254900Q2FRN9DW3CE826 | USD | 1500000 | 1500000 | 2025-05-16 | 2026-05-15 | N | Active |   |
| SMB-S-117744 | C10400 | Crestline Retail Electric, LLC | Second Merchants Bank, N.A. | 254900Q2FRN9DW3CE826 | USD | 2500000 | 2500000 | 2025-12-07 | 2026-12-06 | Y | Active |   |
| SMB-S-118840 | C10259 | Copperhead Gas Partners, L.P. | Second Merchants Bank, N.A. | 254900Q2FRN9DW3CE826 | USD | 3500000 | 3500000 | 2025-03-14 | 2027-03-13 | Y | Active | Amendment 2 dated 4/13/2026 reduced amount from \$5,000,000. |
| Canadian dollar instruments converted at Treasury month-end rate of 0.7250 USD per CAD. |   |   |   |   |   |   |   |   |   |   |   |   |
| Auto-extend Y: one-year evergreen. Current expiry is moved forward when the non-extension notice date passes without notice. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Guaranties Held**

| Perkiomen Energy Corporation - Treasury Operations |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Collateral register: parent guaranties held as of April 30, 2026 (A. Allen) |   |   |   |   |   |   |   |   |   |
| Guaranty No. | CRMS ID | Counterparty | Guarantor | Guarantor LEI | Amount (USD) | Effective | Expiry | Status | Remarks |
| GTY-0151 | C10113 | Cobalt Range Energy Marketing, LLC | Cobalt Range Energy Corporation | 984500B04D7PY5C5YF70 | 15000000 | 2024-09-12 | 2027-12-31 | Active |   |
| GTY-0155 | C10702 | Cobalt Range Appalachia, LLC | Cobalt Range Energy Corporation | 984500B04D7PY5C5YF70 | 15000000 | 2019-04-24 | Continuing | Active |   |
| GTY-0160 | C10333 | Wexcombe North America Gas &amp; Power, LLC | Wexcombe plc | 9845W3EG2BZ865Z1VV28 | 25000000 | 2022-02-22 | Continuing | Active |   |
| GTY-0163 | C10794 | Tallgate Power Marketing, LLC | Tallgate Energy Partners, L.P. | 2549W3Z4WFFBZXGK5736 | 25000000 | 2023-08-09 | Continuing | Active |   |
| GTY-0171 | C10601 | Tallgate Ohio Gathering, LLC | Tallgate Energy Partners, L.P. | 2549W3Z4WFFBZXGK5736 | 5000000 | 2020-06-12 | 2028-12-31 | Active |   |
| GTY-0174 | C10567 | Stonecat Energy Trading, LLC | Rockhaven Energy Corp. | 5493W32LL1FTLMZRB771 | 8000000 | 2023-04-25 | 2026-04-24 | Expired | Renewal requested 3/16 and 4/10. Guarantor's counsel reviewing; no renewal or replacement received as of 4/30/2026. |
| GTY-0176 | C10416 | Nordstrand Natural Gas (US) LLC | Nordstrand Energi ASA | 984500V480H8X7ENWG72 | 10000000 | 2021-03-04 | Continuing | Active |   |
| GTY-0187 | C10230 | Northfork Energy Marketing, LLC | Northfork Resources Corp. | 549300BD7T2GT827FR71 | 15000000 | 2017-08-19 | Continuing | Active |   |
| GTY-0188 | C10644 | Northfork Gas Supply, L.P. | Northfork Resources Corp. | 549300BD7T2GT827FR71 | 10000000 | 2016-08-19 | Continuing | Active |   |
| GTY-0192 | C10366 | Aurelio Energy Americas, LLC | Aurelio Commodities Holding S.A. | 98450038KWUXC2CUZG09 | 5000000 | 2024-07-20 | 2027-12-31 | Active |   |
| GTY-0196 | C10352 | Grand Prairie Energy Services, Inc. | Grand Prairie Utilities, Inc. | 9845W3ZNWCTMYEM6LX55 | 25000000 | 2023-08-13 | 2028-12-31 | Active |   |
| GTY-0199 | C10372 | Van Kessel Energy US, Inc. | Van Kessel Trading N.V. | 2549W3FTPA6094CALW49 | 15000000 | 2020-08-17 | 2027-12-31 | Active |   |
| GTY-0204 | C10866 | Buttermilk Creek Gas Storage, LLC | Halvorsen Infrastructure Inc. | 9845W3KQKKBETS39NS87 | 10000000 | 2024-04-19 | 2027-12-31 | Active | Amendment 1 dated 4/1/2026 reduced cap from \$15,000,000. |
| GTY-0210 | C10756 | Dunmore Specialty Resins, LLC | Dunmore Industries, Inc. | 9845002B3JBNZTC8JE64 | 25000000 | 2017-10-14 | 2027-12-31 | Active |   |
| GTY-0215 | C10321 | Sandfell Marketing U.S., Inc. | Sandfell Resources Ltd. | 2549W3D3BJWUKD8NN771 | 10000000 | 2020-10-14 | Continuing | Active |   |
| GTY-0219 | C10374 | Marlin Bay LNG Services, LLC | Marlin Bay Holdings, Inc. | 254900HBPF0RMWCZU923 | 10000000 | 2022-03-01 | Continuing | Superseded | Replaced by GTY-0263 eff. 4/15/2026. Original returned 4/17/2026. |
| GTY-0222 | C10870 | Eastham Generation Company, LLC | Eastham Power Group, Inc. | 2549000V1B3P3E9GQ132 | 10000000 | 2018-09-26 | Continuing | Active |   |
| GTY-0231 | C10191 | Eastham Energy Solutions, LLC | Eastham Power Group, Inc. | 2549000V1B3P3E9GQ132 | 10000000 | 2024-08-10 | Continuing | Active |   |
| GTY-0263 | C10374 | Marlin Bay LNG Services, LLC | Marlin Bay Holdings, Inc. | 254900HBPF0RMWCZU923 | 20000000 | 2026-04-15 | Continuing | Active | Replaces GTY-0219. |

**Sheet: Cash Held**

| Perkiomen Energy Corporation - Treasury Operations |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Collateral register: cash margin and deposits held as of April 30, 2026 (A. Allen) |   |   |   |   |   |   |
| Deposit No. | CRMS ID | Counterparty | First received | Last movement | Balance (USD) | Status |
| CD-0011 | C10148 | City of Amberly, Delaware | 2024-05-11 | 2026-02-09 | 250000 | Active |
| CD-0015 | C10131 | Frackville Peaking Power, LLC | 2024-09-11 | 2026-01-12 | 250000 | Active |
| CD-0023 | C10401 | Old Commonwealth Generation Cooperative | 2024-10-11 | 2026-02-18 | 600000 | Active |
| CD-0031 | C10172 | Penrose Commodities, Inc. | 2024-11-05 | 2026-04-17 | 1800000 | Active |
| CD-0044 | C10181 | Quarry Street Energy Trading, LLC | 2025-06-17 | 2026-04-24 | 2250000 | Active |
| CD-0052 | C10305 | Ironwood Retail Gas, LLC | 2025-12-09 | 2026-04-09 | 1100000 | Active |

**Sheet: Posted by PEC**

| Perkiomen Energy Corporation - Treasury Operations |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Collateral posted by PEC as of April 30, 2026 (A. Allen) |   |   |   |   |   |   |
| Type | Our ref | Beneficiary / holder | CRMS ID | Amount (USD) | Issued / moved | Expiry |
| LC | PEC-OUT-031 | Transmontane Gas Pipeline Corporation | C10248 | 1800000 | 2025-11-01 | 2026-10-31 |
| LC | PEC-OUT-034 | Regional transmission organization, market credit support | n/a | 22000000 | 2025-06-01 | 2026-05-31 |
| Cash | PEC-OUT-036 | Belmont Hudson Capital Markets, Inc. (clearing margin) | C10738 | 6412500 | 2026-04-30 |   |
| LC | PEC-OUT-037 | Anthracite Trail Pipeline Company, LLC | C10263 | 950000 | 2026-02-15 | 2027-02-14 |
