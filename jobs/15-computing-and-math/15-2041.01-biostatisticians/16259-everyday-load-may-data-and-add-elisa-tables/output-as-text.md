# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PMG\_data\_dictionary\_v1.4.xlsx

[Open the file](output/PMG_data_dictionary_v1.4.xlsx) · Excel workbook, 20 KB

**Sheet: Tables**

| Table | Contents | Primary key | References |
|---|---|---|---|
| site | Clinics that enrol participants | site\_code |   |
| codelist | Permitted codes and their REDCap and lab equivalents | codelist, code |   |
| participant | One row per enrolled mother-infant pair | participant\_id | site\_code -&gt; site.site\_code |
| visit | One row per completed study visit | visit\_id | participant\_id -&gt; participant.participant\_id |
| specimen | One row per milk specimen received | specimen\_id | visit\_id -&gt; visit.visit\_id |
| aliquot | One row per aliquot, with its freezer position | aliquot\_id | specimen\_id -&gt; specimen.specimen\_id |
| hma\_result | One row per milk analyzer run | aliquot\_id, run\_datetime | aliquot\_id -&gt; aliquot.aliquot\_id |
| analyte | One row per substance measured in aliquots, with its units. A new analyte is a new row | analyte\_code |   |
| assay\_run | One row per ELISA plate or LC-MS run | run\_id |   |
| assay\_run\_analyte | One row per analyte measured in a run, with its curve range | run\_id, analyte\_code | run\_id -&gt; assay\_run.run\_id; analyte\_code -&gt; analyte.analyte\_code |
| assay\_result | One row per aliquot, run and analyte. All runs are kept. At most one row per aliquot and analyte has is\_reported = 1 (unique index ux\_assay\_reported) | aliquot\_id, run\_id, analyte\_code | aliquot\_id -&gt; aliquot.aliquot\_id; run\_id, analyte\_code -&gt; assay\_run\_analyte |
| assay\_replicate | One row per replicate reading behind a result. No rows for methods without replicates | aliquot\_id, run\_id, analyte\_code, replicate\_no | aliquot\_id, run\_id, analyte\_code -&gt; assay\_result |
| load\_log | One row per source and target table in each load | load\_id, source, target\_table |   |
| query\_log | Every data query and its outcome | query\_id |   |
| held\_record | Source rows waiting on a query | held\_id | query\_id -&gt; query\_log.query\_id |
| audit\_log | Field-level changes to loaded records | audit\_id |   |
| schema\_version | History of table changes | version |   |

**Sheet: Variables**

| Table | Column | Type | Key | Required | Units | Codelist | Hard min | Hard max | Soft min | Soft max | Source | Description |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| site | site\_code | TEXT | PK | Y |   |   |   |   |   |   |   | Two-letter site code |
| site | site\_name | TEXT |   | Y |   |   |   |   |   |   |   | Clinic name |
| site | coordinator | TEXT |   | N |   |   |   |   |   |   |   | Site coordinator, receives site queries |
| codelist | codelist | TEXT | PK | Y |   |   |   |   |   |   |   | Name of the code list |
| codelist | code | TEXT | PK | Y |   |   |   |   |   |   |   | Code stored in the database |
| codelist | label | TEXT |   | Y |   |   |   |   |   |   |   | Meaning |
| codelist | redcap\_code | TEXT |   | N |   |   |   |   |   |   |   | Equivalent in the REDCap export |
| codelist | lab\_code | TEXT |   | N |   |   |   |   |   |   |   | Equivalent in the lab files |
| participant | participant\_id | TEXT | PK | Y |   |   |   |   |   |   | REDCap record\_id | Mother-infant pair |
| participant | site\_code | TEXT | FK | Y |   |   |   |   |   |   | REDCap record\_id, first two characters | Enrolling site |
| participant | enrol\_date | TEXT |   | Y | date |   |   |   |   |   | REDCap enrol\_date | Date of consent |
| participant | maternal\_age\_yr | INTEGER |   | N | years |   | 14 | 55 | 18 | 46 | REDCap mat\_age | Mother's age at enrolment |
| participant | parity | INTEGER |   | N | count |   | 0 | 15 | 0 | 6 | REDCap parity | Previous births |
| participant | infant\_dob | TEXT |   | Y | date |   |   |   |   |   | REDCap infant\_dob | Infant date of birth |
| participant | infant\_sex | TEXT |   | N |   | infant\_sex |   |   |   |   | REDCap infant\_sex | Infant sex |
| participant | gest\_age\_days | INTEGER |   | N | days |   | 259 | 301 |   |   | REDCap ga\_weeks x 7 + ga\_days | Gestational age at birth. Term infants only (37w0d or later) |
| participant | delivery\_mode | TEXT |   | N |   | delivery\_mode |   |   |   |   | REDCap delivery | Mode of delivery |
| participant | study\_status | TEXT |   | Y |   | study\_status |   |   |   |   | REDCap study\_status | Current status |
| participant | status\_date | TEXT |   | N | date |   |   |   |   |   | REDCap status\_date | Date of completion, withdrawal or loss. NULL while active |
| participant | load\_id | TEXT |   | Y |   |   |   |   |   |   | Load | Load that inserted the row |
| visit | visit\_id | TEXT | PK | Y |   |   |   |   |   |   | Derived | participant\_id, hyphen, visit\_code |
| visit | participant\_id | TEXT | FK | Y |   |   |   |   |   |   | REDCap record\_id | Participant |
| visit | visit\_code | TEXT |   | Y |   | visit\_code |   |   |   |   | REDCap redcap\_event\_name | Scheduled visit |
| visit | visit\_date | TEXT |   | Y | date |   |   |   |   |   | REDCap visit\_date | Date of visit |
| visit | infant\_age\_days | INTEGER |   | Y | days |   |   |   |   |   | Derived | visit\_date minus infant\_dob |
| visit | window\_flag | TEXT |   | Y |   |   |   |   |   |   | Derived | IN or OUT of the visit window, DM-04 section 2 |
| visit | infant\_weight\_g | INTEGER |   | N | g |   | 1500 | 15000 | 2500 | 11000 | REDCap inf\_wt\_kg x 1000 | Infant weight, unclothed |
| visit | infant\_length\_cm | REAL |   | N | cm |   | 40 | 80 | 45 | 76 | REDCap inf\_len\_cm | Infant recumbent length |
| visit | infant\_hc\_cm | REAL |   | N | cm |   | 28 | 52 | 31 | 48 | REDCap inf\_hc\_cm | Infant head circumference |
| visit | feeding\_status | TEXT |   | N |   | feeding\_status |   |   |   |   | REDCap feeding | Infant feeding in the past 7 days |
| visit | milk\_collected | INTEGER |   | N | 0/1 |   |   |   |   |   | REDCap milk\_collected | Milk specimen collected at this visit |
| visit | load\_id | TEXT |   | Y |   |   |   |   |   |   | Load | Load that inserted the row |
| specimen | specimen\_id | TEXT | PK | Y |   |   |   |   |   |   | Receipt: Barcode | Specimen barcode |
| specimen | visit\_id | TEXT | FK | Y |   |   |   |   |   |   | Receipt: Participant, Visit | Visit at which the milk was collected |
| specimen | collect\_date | TEXT |   | Y | date |   |   |   |   |   | Receipt: Collected | Collection date |
| specimen | collect\_time | TEXT |   | N | time |   |   |   |   |   | Receipt: Time | Collection time |
| specimen | expression\_method | TEXT |   | N |   | expression\_method |   |   |   |   | Receipt: Method | How the milk was expressed |
| specimen | volume\_ml | REAL |   | N | mL |   | 1 | 300 | 3 | 180 | Receipt: Vol (mL) | Volume received |
| specimen | received\_date | TEXT |   | Y | date |   |   |   |   |   | Receipt: Rec'd | Date received at the lab |
| specimen | receipt\_temp\_c | REAL |   | N | deg C |   | -90 | 30 |   |   | Receipt: Temp (C) | Temperature inside the shipper on receipt |
| specimen | condition\_code | TEXT |   | N |   | condition\_code |   |   |   |   | Receipt: Cond | Condition on receipt |
| specimen | load\_id | TEXT |   | Y |   |   |   |   |   |   | Load | Load that inserted the row |
| aliquot | aliquot\_id | TEXT | PK | Y |   |   |   |   |   |   | Storage: Aliquot | Aliquot label |
| aliquot | specimen\_id | TEXT | FK | Y |   |   |   |   |   |   | Storage: Aliquot, before the hyphen | Parent specimen |
| aliquot | volume\_ml | REAL |   | N | mL |   | 0.1 | 5 | 0.5 | 2.5 | Storage: Vol (mL) | Volume at aliquoting |
| aliquot | aliquot\_status | TEXT |   | Y |   | aliquot\_status |   |   |   |   | Derived | IN when stored, USED after first assay |
| aliquot | freezer | TEXT |   | N |   |   |   |   |   |   | Storage: Freezer | Freezer |
| aliquot | rack | TEXT |   | N |   |   |   |   |   |   | Storage: Rack | Rack |
| aliquot | box | TEXT |   | N |   |   |   |   |   |   | Storage: Box | Box, 81 positions |
| aliquot | position | TEXT |   | N |   |   |   |   |   |   | Storage: Pos | Position in box, A1 to I9 |
| aliquot | load\_id | TEXT |   | Y |   |   |   |   |   |   | Load | Load that inserted the row |
| hma\_result | aliquot\_id | TEXT | PK | Y |   |   |   |   |   |   | HMA: Sample ID | Aliquot analyzed (A1) |
| hma\_result | run\_datetime | TEXT | PK | Y | date and time |   |   |   |   |   | HMA: Run time | Time of the run |
| hma\_result | fat\_g\_dl | REAL |   | N | g/dL |   | 0 | 20 | 0.4 | 9 | HMA: Fat | Fat |
| hma\_result | crude\_protein\_g\_dl | REAL |   | N | g/dL |   | 0 | 8 | 0.4 | 3.5 | HMA: Crude protein | Crude protein (nitrogen x 6.38) |
| hma\_result | true\_protein\_g\_dl | REAL |   | N | g/dL |   | 0 | 7 | 0.3 | 3 | HMA: True protein | True protein |
| hma\_result | carbohydrate\_g\_dl | REAL |   | N | g/dL |   | 0 | 15 | 5.5 | 9.5 | HMA: Carbohydrate | Total carbohydrate, oligosaccharides included |
| hma\_result | total\_solids\_g\_dl | REAL |   | N | g/dL |   | 0 | 35 | 7 | 22 | HMA: Total solids | Total solids |
| hma\_result | energy\_kcal\_dl | INTEGER |   | N | kcal/dL |   | 10 | 220 | 35 | 140 | HMA: Energy | Energy |

… (85 more rows in the original file)

**Sheet: Codelists**

| Codelist | Code | Label | REDCap code | Lab code |
|---|---|---|---|---|
| visit\_code | V01 | Week 2 | week\_2\_arm\_1 | Wk 2 |
| visit\_code | V02 | Week 6 | week\_6\_arm\_1 | Wk 6 |
| visit\_code | V03 | Week 12 | week\_12\_arm\_1 | Wk 12 |
| visit\_code | V04 | Week 24 | week\_24\_arm\_1 | Wk 24 |
| study\_status | A | Active | 1 |   |
| study\_status | C | Completed week 24 | 2 |   |
| study\_status | W | Withdrawn | 3 |   |
| study\_status | L | Lost to follow-up | 4 |   |
| infant\_sex | M | Male | 1 |   |
| infant\_sex | F | Female | 2 |   |
| delivery\_mode | VAG | Vaginal | 1 |   |
| delivery\_mode | CSP | Cesarean, planned | 2 |   |
| delivery\_mode | CSE | Cesarean, unplanned | 3 |   |
| feeding\_status | EBF | Exclusive human milk | 1 |   |
| feeding\_status | MIX | Human milk and formula | 2 |   |
| feeding\_status | WEAN | No human milk | 3 |   |
| expression\_method | EP | Electric pump |   | E |
| expression\_method | MP | Manual pump |   | M |
| expression\_method | HE | Hand expression |   | H |
| condition\_code | FS | Frozen solid |   | 1 |
| condition\_code | PT | Partly thawed |   | 2 |
| condition\_code | TH | Thawed |   | 3 |
| condition\_code | LK | Leaked or cracked |   | 4 |
| aliquot\_status | IN | In freezer |   |   |
| aliquot\_status | USED | Thawed for assay |   |   |
| aliquot\_status | SHIP | Shipped to collaborator |   |   |
| aliquot\_status | LOST | Lost or broken |   |   |
| assay\_method | ELISA | Immunoassay on a plate, read from a standard curve |   |   |
| assay\_method | LCMS | Liquid chromatography-mass spectrometry |   | LC-MS |
| qc\_outcome | PASS | Run controls in range |   | Pass |
| qc\_outcome | FAIL | Run controls out of range |   | Fail |
| qualifier | &lt; | Below the measuring range |   | &lt; |
| qualifier | &gt; | Above the measuring range |   | &gt; |

**Sheet: Analytes**

| Analyte code | Name | Reading unit | Result unit | Hard min | Hard max | Soft min | Soft max | Method and calculation |
|---|---|---|---|---|---|---|---|---|
| LTF | Lactoferrin | ng/mL | mg/mL | 0 |   |   |   | ELISA in duplicate wells. Result = mean reading x dilution / 1,000,000. Ranges apply to assay\_result.result\_value; maximum and soft range not yet set. |
| IGA | Secretory IgA | ng/mL | mg/mL | 0 |   |   |   | ELISA in duplicate wells. Result = mean reading x dilution / 1,000,000. Ranges apply to assay\_result.result\_value; maximum and soft range not yet set. |

**Sheet: Change log**

| Version | Date | By | Change |
|---|---|---|---|
| 1.0 | 2025-03-28 | D. Schmidt | First release. |
| 1.1 | 2025-06-04 | D. Schmidt | Added hma\_result. |
| 1.2 | 2025-09-04 | D. Schmidt | Added audit\_log and held\_record. |
| 1.3 | 2025-11-04 | T. Novak | Added site.coordinator and visit.window\_flag. Freezer position made unique in aliquot. |
| 1.4 | 2026-06-04 | T. Novak | Added analyte, assay\_run, assay\_run\_analyte, assay\_result and assay\_replicate for the ELISA results and later assays (DM-04 section 6). Added codelists assay\_method, qc\_outcome and qualifier, and the Analytes sheet. Reworded load\_log.rows\_in and codelist.lab\_code to cover the new data. No existing … |

## PMG\_queries\_2026-05.xlsx

[Open the file](output/PMG_queries_2026-05.xlsx) · Excel workbook, 10 KB

**Sheet: Delia Hansen**

| PMG data queries, May 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| To: Delia Hansen, Salmon Bay Midwifery Center |   |   |   |   |   |   |   |   |
| Please fill in the Response and Date answered columns and return this sheet to Willie Gilbert, Study Manager. Please also make any correction in REDCap, because the study database is updated only from there. |   |   |   |   |   |   |   |   |
| Query ID | Date opened | Source | Record | Field | Value received | Issue | Response | Date answered |
| Q-202605-03 | 2026-06-04 | REDCap export of 2026-06-01 | SB-0066-V03 | Infant weight (inf\_wt\_kg) | 4.150 kg | Infant weight at the week 12 visit (2026-05-19) is 4.150 kg, lower than at the week 6 visit (4.610 kg on 2026-04-09). Please check the week 12 weight against the source form. If it is wrong, correct it in REDCap. If it is right, please confirm. |   |   |
| Q-202605-08 | 2026-06-04 | REDCap export of 2026-06-01 | SB-0078-V01 | Milk collected (milk\_collected) | 1 (yes) | Milk is recorded as collected at the week 2 visit (2026-05-11), but the lab had logged no specimen for it by 2026-05-31. Please tell us whether the specimen was sent, and on what date, or what happened to it. If no milk was collected, please correct REDCap. |   |   |

**Sheet: Kevin Duncan**

| PMG data queries, May 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| To: Kevin Duncan, Cedar River Women's Clinic |   |   |   |   |   |   |   |   |
| Please fill in the Response and Date answered columns and return this sheet to Willie Gilbert, Study Manager. Please also make any correction in REDCap, because the study database is updated only from there. |   |   |   |   |   |   |   |   |
| Query ID | Date opened | Source | Record | Field | Value received | Issue | Response | Date answered |
| Q-202605-01 | 2026-06-04 | REDCap export of 2026-06-01 | CR-0047-V02 | Visit date (visit\_date) | 2025-05-05 | The week 6 visit is dated 2025-05-05, which is before the infant was born (2026-03-21). The lab received milk labelled CR-0047, week 6, collected on 2026-05-05, so the year may have been mistyped. Please check the visit date against the source form and, if it is wrong, correct it in REDCap. The … |   |   |

**Sheet: Michelle Henderson**

| PMG data queries, May 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| To: Michelle Henderson, Port Gardner Mother and Infant Clinic |   |   |   |   |   |   |   |   |
| Please fill in the Response and Date answered columns and return this sheet to Willie Gilbert, Study Manager. Please also make any correction in REDCap, because the study database is updated only from there. |   |   |   |   |   |   |   |   |
| Query ID | Date opened | Source | Record | Field | Value received | Issue | Response | Date answered |
| Q-202604-07 | 2026-05-04 | REDCap export of 2026-05-01 | PG-0056-V01 | Milk collected (milk\_collected) | 1 (yes) | Milk recorded as collected but no specimen received at the lab. This is the week 2 visit on 2026-04-02. The query was first sent in May and is still open: nothing had arrived by 2026-05-31. Please tell us whether the specimen was sent, and on what date, or what happened to it. If no milk was … |   |   |
| Q-202605-02 | 2026-06-04 | REDCap export of 2026-06-01 | PG-0055-V02 | Infant length (inf\_len\_cm) | 22.5 cm | Infant length at the week 6 visit (2026-05-06) is entered as 22.5 cm, below the lowest value we can accept (40 cm). Length at week 2 was 52.7 cm. The value may have been entered in inches: 22.5 in is about 57.2 cm. Please check the value and unit against the source form and correct it in REDCap. … |   |   |

**Sheet: Bradley Meyer**

| PMG data queries, May 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| To: Bradley Meyer, Laboratory Manager |   |   |   |   |   |   |   |   |
| Please fill in the Response and Date answered columns and return this sheet to Willie Gilbert, Study Manager. |   |   |   |   |   |   |   |   |
| Query ID | Date opened | Source | Record | Field | Value received | Issue | Response | Date answered |
| Q-202605-04 | 2026-06-04 | Receipt\_log\_2026-05.xlsx | M001556 | Participant | SB-0008 | M001556 is logged as SB-0008, Wk 2, collected 2026-05-06. SB-0008 had the week 2 visit on 2025-04-29 and already has a specimen for it (M001026). SB-0080 had a week 2 visit on 2026-05-06 with milk collected, and no specimen is logged for it, so SB-0080 is the likely match. Please check the tube … |   |   |
| Q-202605-05 | 2026-06-04 | Receipt\_log\_2026-05.xlsx | M001562-A3 | Freezer position | F3 / R01 / B032 / F7 | The storage log puts M001562-A3 in F3 / R01 / B032 / F7, but that position already holds M001513-A5. The other M001562 aliquots were logged in box B035 (F5, F6, F8 and F9), and nothing is logged at F7 in that box, so B035 / F7 is the likely position. Please check the freezer and give the correct … |   |   |
| Q-202605-06 | 2026-06-04 | HMA\_export\_2026-05.csv | M001549-A1 | Fat | 9.8 g/dL | Fat on the 2026-05-20 09:32 run is 9.8 g/dL, above the 9.0 g/dL at which we ask for a check. Please confirm the result, or tell us if it should be repeated. It is recorded as received for now. |   |   |
| Q-202605-07 | 2026-06-04 | HMA\_export\_2026-05.csv | M001655-A1 | Sample ID | M001655-A1 | The HMA export has a result for M001655-A1 (2026-05-27 09:59), but no specimen M001655 has been logged. M001565-A1 has no HMA result, and this run falls between M001564-A1 (09:55) and M001566-A1 (10:03), so M001565-A1 is the likely match. Please check the tube or run sheet and tell us the correct … |   |   |

## pmg\_study.db

[Open the file](output/pmg_study.db) · SQLite database, 800 KB

**Table: site** (3 rows)

| site\_code | site\_name | coordinator |
|---|---|---|
| SB | Salmon Bay Midwifery Center | Delia Hansen |
| CR | Cedar River Women's Clinic | Kevin Duncan |
| PG | Port Gardner Mother and Infant Clinic | Michelle Henderson |

**Table: codelist** (33 rows)

| codelist | code | label | redcap\_code | lab\_code |
|---|---|---|---|---|
| visit\_code | V01 | Week 2 | week\_2\_arm\_1 | Wk 2 |
| visit\_code | V02 | Week 6 | week\_6\_arm\_1 | Wk 6 |
| visit\_code | V03 | Week 12 | week\_12\_arm\_1 | Wk 12 |
| visit\_code | V04 | Week 24 | week\_24\_arm\_1 | Wk 24 |
| study\_status | A | Active | 1 |   |
| study\_status | C | Completed week 24 | 2 |   |
| study\_status | W | Withdrawn | 3 |   |
| study\_status | L | Lost to follow-up | 4 |   |
| infant\_sex | M | Male | 1 |   |
| infant\_sex | F | Female | 2 |   |
| delivery\_mode | VAG | Vaginal | 1 |   |
| delivery\_mode | CSP | Cesarean, planned | 2 |   |
| delivery\_mode | CSE | Cesarean, unplanned | 3 |   |
| feeding\_status | EBF | Exclusive human milk | 1 |   |
| feeding\_status | MIX | Human milk and formula | 2 |   |

… (18 more rows in the original file)

**Table: participant** (206 rows)

| participant\_id | site\_code | enrol\_date | maternal\_age\_yr | parity | infant\_dob | infant\_sex | gest\_age\_days | delivery\_mode | study\_status | status\_date | load\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PG-0001 | PG | 2025-03-11 | 33 | 0 | 2025-03-03 | F | 281 | VAG | C | 2025-08-14 | L2025-03 |
| SB-0001 | SB | 2025-03-11 | 31 | 1 | 2025-03-06 | F | 269 | VAG | W | 2025-05-09 | L2025-03 |
| SB-0002 | SB | 2025-03-12 | 31 | 1 | 2025-03-09 | F | 269 | CSP | C | 2025-08-18 | L2025-03 |
| CR-0001 | CR | 2025-03-18 | 38 | 0 | 2025-03-14 | F | 272 | CSE | C | 2025-08-29 | L2025-03 |
| PG-0002 | PG | 2025-03-18 | 27 | 0 | 2025-03-17 | M | 277 | VAG | C | 2025-09-10 | L2025-03 |
| SB-0003 | SB | 2025-03-19 | 33 | 0 | 2025-03-13 | F | 273 | VAG | C | 2025-08-26 | L2025-03 |
| CR-0002 | CR | 2025-03-21 | 35 | 0 | 2025-03-13 | M | 270 | VAG | C | 2025-09-23 | L2025-03 |
| PG-0003 | PG | 2025-03-21 | 26 | 2 | 2025-03-15 | M | 265 | VAG | W | 2025-06-20 | L2025-03 |
| CR-0003 | CR | 2025-03-21 | 33 | 0 | 2025-03-18 | M | 278 | VAG | C | 2025-08-29 | L2025-03 |
| SB-0004 | SB | 2025-03-26 | 32 | 0 | 2025-03-19 | M | 271 | VAG | C | 2025-09-08 | L2025-03 |
| CR-0004 | CR | 2025-03-26 | 36 | 0 | 2025-03-25 | F | 282 | VAG | C | 2025-09-17 | L2025-03 |
| SB-0005 | SB | 2025-03-27 | 27 | 1 | 2025-03-25 | F | 266 | CSP | C | 2025-09-08 | L2025-03 |
| PG-0004 | PG | 2025-03-27 | 32 | 0 | 2025-03-19 | M | 281 | VAG | C | 2025-09-05 | L2025-03 |
| CR-0005 | CR | 2025-03-28 | 34 | 1 | 2025-03-26 | M | 273 | CSE | C | 2025-09-12 | L2025-03 |
| CR-0006 | CR | 2025-03-31 | 23 | 1 | 2025-03-27 | F | 279 | VAG | C | 2025-09-18 | L2025-03 |

… (191 more rows in the original file)

**Table: visit** (638 rows)

| visit\_id | participant\_id | visit\_code | visit\_date | infant\_age\_days | window\_flag | infant\_weight\_g | infant\_length\_cm | infant\_hc\_cm | feeding\_status | milk\_collected | load\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PG-0001-V01 | PG-0001 | V01 | 2025-03-20 | 17 | IN | 3430 | 51.9 | 35.7 | EBF | 1 | L2025-03 |
| PG-0001-V02 | PG-0001 | V02 | 2025-04-17 | 45 | IN | 4430 | 55.4 | 36.4 | EBF | 1 | L2025-04 |
| PG-0001-V03 | PG-0001 | V03 | 2025-05-27 | 85 | IN | 5320 | 59.7 | 38.8 | MIX | 1 | L2025-05 |
| PG-0001-V04 | PG-0001 | V04 | 2025-08-14 | 164 | IN | 6490 | 65.1 | 41.7 | EBF | 1 | L2025-08 |
| SB-0001-V01 | SB-0001 | V01 | 2025-04-01 | 26 | OUT | 4410 | 54.2 | 36.7 | EBF | 1 | L2025-04 |
| SB-0001-V02 | SB-0001 | V02 | 2025-04-22 | 47 | IN | 5350 | 56.7 | 37.6 | EBF | 1 | L2025-04 |
| SB-0002-V01 | SB-0002 | V01 | 2025-03-24 | 15 | IN | 3700 | 53.9 | 34.9 | EBF | 1 | L2025-03 |
| SB-0002-V02 | SB-0002 | V02 | 2025-04-22 | 44 | IN | 4790 | 57.5 | 37.1 | EBF | 1 | L2025-04 |
| SB-0002-V03 | SB-0002 | V03 | 2025-06-20 | 103 | OUT | 6400 | 62.9 | 39.9 | EBF | 0 | L2025-06 |
| SB-0002-V04 | SB-0002 | V04 | 2025-08-18 | 162 | IN | 7150 | 67.4 | 41.6 | MIX | 1 | L2025-08 |
| CR-0001-V01 | CR-0001 | V01 | 2025-03-31 | 17 | IN | 3840 | 50.4 | 36 | MIX | 1 | L2025-03 |
| CR-0001-V02 | CR-0001 | V02 | 2025-04-28 | 45 | IN | 4950 | 54.6 | 37.7 | MIX | 0 | L2025-04 |
| CR-0001-V03 | CR-0001 | V03 | 2025-06-05 | 83 | IN | 6010 | 58 | 40.3 | MIX | 1 | L2025-06 |
| CR-0001-V04 | CR-0001 | V04 | 2025-08-29 | 168 | IN | 7200 | 63.7 | 42.6 | WEAN | 0 | L2025-08 |
| PG-0002-V01 | PG-0002 | V01 | 2025-04-01 | 15 | IN | 3890 | 50.6 | 35.4 | EBF | 1 | L2025-04 |

… (623 more rows in the original file)

**Table: specimen** (580 rows)

| specimen\_id | visit\_id | collect\_date | collect\_time | expression\_method | volume\_ml | received\_date | receipt\_temp\_c | condition\_code | load\_id |
|---|---|---|---|---|---|---|---|---|---|
| M001001 | PG-0001-V01 | 2025-03-20 | 08:40 | HE | 39 | 2025-03-24 | -74 | FS | L2025-03 |
| M001002 | CR-0002-V01 | 2025-03-27 | 08:15 | EP | 59 | 2025-03-31 | -73 | FS | L2025-03 |
| M001003 | SB-0002-V01 | 2025-03-24 | 08:25 | EP | 12 | 2025-03-31 | -70 | FS | L2025-03 |
| M001004 | SB-0003-V01 | 2025-03-28 | 10:30 | EP | 45 | 2025-03-31 | -69 | FS | L2025-03 |
| M001005 | CR-0001-V01 | 2025-03-31 | 09:25 | EP | 75 | 2025-04-07 | -12 | PT | L2025-04 |
| M001006 | CR-0003-V01 | 2025-04-01 | 13:30 | EP | 61 | 2025-04-07 | -70 | FS | L2025-04 |
| M001007 | PG-0003-V01 | 2025-03-31 | 08:25 | EP | 37 | 2025-04-07 | -69 | FS | L2025-04 |
| M001008 | PG-0002-V01 | 2025-04-01 | 14:10 | MP | 8 | 2025-04-07 | -79 | FS | L2025-04 |
| M001009 | PG-0004-V01 | 2025-04-02 | 11:05 | EP | 10 | 2025-04-07 | -77 | FS | L2025-04 |
| M001010 | SB-0001-V01 | 2025-04-01 | 13:10 | EP | 49 | 2025-04-07 | -67 | FS | L2025-04 |
| M001011 | SB-0004-V01 | 2025-04-01 | 09:00 | HE | 59 | 2025-04-07 | -71 | FS | L2025-04 |
| M001012 | CR-0005-V01 | 2025-04-09 | 15:10 | EP | 83 | 2025-04-14 | -74 | FS | L2025-04 |
| M001013 | CR-0004-V01 | 2025-04-09 | 10:55 | EP | 38 | 2025-04-14 | -68 | FS | L2025-04 |
| M001014 | CR-0006-V01 | 2025-04-11 | 09:00 | EP | 15 | 2025-04-14 | -71 | FS | L2025-04 |
| M001015 | SB-0005-V01 | 2025-04-08 | 09:55 | MP | 127 | 2025-04-14 | -76 | FS | L2025-04 |

… (565 more rows in the original file)

**Table: aliquot** (2,898 rows)

| aliquot\_id | specimen\_id | volume\_ml | aliquot\_status | freezer | rack | box | position | load\_id |
|---|---|---|---|---|---|---|---|---|
| M001001-A1 | M001001 | 2 | USED |   |   |   |   | L2025-03 |
| M001001-A2 | M001001 | 2 | IN | F2 | R01 | B001 | A2 | L2025-03 |
| M001001-A3 | M001001 | 2 | IN | F2 | R01 | B001 | A3 | L2025-03 |
| M001001-A4 | M001001 | 2 | IN | F2 | R01 | B001 | A4 | L2025-03 |
| M001001-A5 | M001001 | 2 | IN | F2 | R01 | B001 | A5 | L2025-03 |
| M001002-A1 | M001002 | 2 | USED |   |   |   |   | L2025-03 |
| M001002-A2 | M001002 | 2 | IN | F2 | R01 | B001 | A7 | L2025-03 |
| M001002-A3 | M001002 | 2 | IN | F2 | R01 | B001 | A8 | L2025-03 |
| M001002-A4 | M001002 | 2 | IN | F2 | R01 | B001 | A9 | L2025-03 |
| M001002-A5 | M001002 | 2 | IN | F2 | R01 | B001 | B1 | L2025-03 |
| M001003-A1 | M001003 | 2 | USED |   |   |   |   | L2025-03 |
| M001003-A2 | M001003 | 2 | IN | F2 | R01 | B001 | B3 | L2025-03 |
| M001003-A3 | M001003 | 2 | IN | F2 | R01 | B001 | B4 | L2025-03 |
| M001003-A4 | M001003 | 2 | IN | F2 | R01 | B001 | B5 | L2025-03 |
| M001003-A5 | M001003 | 2 | IN | F2 | R01 | B001 | B6 | L2025-03 |

… (2,883 more rows in the original file)

**Table: hma\_result** (593 rows)

| aliquot\_id | run\_datetime | fat\_g\_dl | crude\_protein\_g\_dl | true\_protein\_g\_dl | carbohydrate\_g\_dl | total\_solids\_g\_dl | energy\_kcal\_dl | remark | is\_reported | load\_id |
|---|---|---|---|---|---|---|---|---|---|---|
| M001001-A1 | 2025-04-02 09:32 | 4.2 | 1.2 | 1 | 7.8 | 13.4 | 75 |   | 1 | L2025-04 |
| M001002-A1 | 2025-04-09 09:32 | 4.5 | 1.4 | 1.1 | 7.5 | 13.6 | 77 |   | 1 | L2025-04 |
| M001003-A1 | 2025-04-09 09:36 | 3 | 1.8 | 1.5 | 7.8 | 12.8 | 66 |   | 1 | L2025-04 |
| M001004-A1 | 2025-04-09 09:41 | 6.8 | 1.3 | 1.1 | 8.2 | 16.5 | 101 |   | 1 | L2025-04 |
| M001005-A1 | 2025-04-16 09:32 | 4.2 | 1.5 | 1.3 | 7.4 | 13.3 | 75 |   | 1 | L2025-04 |
| M001006-A1 | 2025-04-16 09:36 | 3.1 | 1.6 | 1.3 | 8 | 12.9 | 67 |   | 1 | L2025-04 |
| M001007-A1 | 2025-04-16 09:42 | 3.3 | 1.7 | 1.4 | 8 | 13.2 | 70 |   | 1 | L2025-04 |
| M001008-A1 | 2025-04-16 09:47 | 4.4 | 1.6 | 1.3 | 7.7 | 13.9 | 78 |   | 1 | L2025-04 |
| M001009-A1 | 2025-04-16 09:51 | 4.3 | 1.6 | 1.3 | 8 | 14.1 | 78 |   | 1 | L2025-04 |
| M001010-A1 | 2025-04-16 09:56 | 4.5 | 1.4 | 1.2 | 7.3 | 13.4 | 77 |   | 1 | L2025-04 |
| M001011-A1 | 2025-04-16 10:00 | 2.4 | 1.4 | 1.1 | 8 | 12 | 60 |   | 1 | L2025-04 |
| M001012-A1 | 2025-04-23 09:32 | 3.7 | 1.5 | 1.2 | 8 | 13.4 | 72 |   | 1 | L2025-04 |
| M001013-A1 | 2025-04-23 09:38 | 4.8 | 1.8 | 1.5 | 7.8 | 14.6 | 83 |   | 1 | L2025-04 |
| M001014-A1 | 2025-04-23 09:44 | 3.9 | 1.7 | 1.4 | 7.8 | 13.6 | 74 |   | 1 | L2025-04 |
| M001015-A1 | 2025-04-23 09:50 | 5 | 1.6 | 1.3 | 7.9 | 14.7 | 84 |   | 1 | L2025-04 |

… (578 more rows in the original file)

**Table: load\_log** (93 rows)

| load\_id | source | target\_table | load\_date | loaded\_by | rows\_in | rows\_inserted | rows\_updated | rows\_unchanged | rows\_duplicate | rows\_excluded | rows\_held | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L2025-03 | PMG\_redcap\_2025-04-01.csv \[enrolment\] | participant | 2025-04-04 | D. Schmidt | 16 | 15 | 0 | 1 | 0 | 0 | 0 |   |
| L2025-03 | PMG\_redcap\_2025-04-01.csv \[visits\] | visit | 2025-04-04 | D. Schmidt | 10 | 6 | 0 | 4 | 0 | 0 | 0 |   |
| L2025-03 | Receipt\_log\_2025-03.xlsx \[Receipt\] | specimen | 2025-04-04 | D. Schmidt | 4 | 4 | 0 | 0 | 0 | 0 | 0 |   |
| L2025-03 | Receipt\_log\_2025-03.xlsx \[Storage\] | aliquot | 2025-04-04 | D. Schmidt | 20 | 20 | 0 | 0 | 0 | 0 | 0 |   |
| L2025-04 | PMG\_redcap\_2025-05-01.csv \[enrolment\] | participant | 2025-05-05 | D. Schmidt | 17 | 13 | 0 | 4 | 0 | 0 | 0 |   |
| L2025-04 | PMG\_redcap\_2025-05-01.csv \[visits\] | visit | 2025-05-05 | D. Schmidt | 22 | 22 | 0 | 0 | 0 | 0 | 0 |   |
| L2025-04 | Receipt\_log\_2025-04.xlsx \[Receipt\] | specimen | 2025-05-05 | D. Schmidt | 18 | 18 | 0 | 0 | 0 | 0 | 0 |   |
| L2025-04 | Receipt\_log\_2025-04.xlsx \[Storage\] | aliquot | 2025-05-05 | D. Schmidt | 90 | 90 | 0 | 0 | 0 | 0 | 0 |   |
| L2025-04 | HMA\_export\_2025-04.csv | hma\_result | 2025-05-05 | D. Schmidt | 34 | 17 | 0 | 0 | 2 | 15 | 0 | excluded = instrument check and control rows |
| L2025-05 | PMG\_redcap\_2025-06-01.csv \[enrolment\] | participant | 2025-06-04 | D. Schmidt | 15 | 13 | 0 | 2 | 0 | 0 | 0 |   |
| L2025-05 | PMG\_redcap\_2025-06-01.csv \[visits\] | visit | 2025-06-04 | D. Schmidt | 32 | 30 | 0 | 2 | 0 | 0 | 0 |   |
| L2025-05 | Receipt\_log\_2025-05.xlsx \[Receipt\] | specimen | 2025-06-04 | D. Schmidt | 26 | 26 | 0 | 0 | 0 | 0 | 0 |   |
| L2025-05 | Receipt\_log\_2025-05.xlsx \[Storage\] | aliquot | 2025-06-04 | D. Schmidt | 130 | 130 | 0 | 0 | 0 | 0 | 0 |   |
| L2025-05 | HMA\_export\_2025-05.csv | hma\_result | 2025-06-04 | D. Schmidt | 44 | 29 | 0 | 0 | 3 | 12 | 0 | excluded = instrument check and control rows |
| L2025-06 | Query\_responses\_2025-06.xlsx | query\_log | 2025-07-07 | D. Schmidt | 1 | 0 | 1 | 0 | 0 | 0 | 0 | updated = queries closed |

… (78 more rows in the original file)

**Table: query\_log** (31 rows)

| query\_id | load\_id | opened\_date | sent\_to | source | record\_key | field | value\_received | issue | status | response | closed\_date | closed\_load\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q-202505-01 | L2025-05 | 2025-06-04 | Michelle Henderson | PMG\_redcap\_2025-06-01.csv | PG-0004-V02 | infant\_weight\_g | 3440 | Infant weight is lower than at V01 (3860 g). Please check against the source form. | CLOSED | Entry error. Corrected in REDCap. | 2025-07-07 | L2025-06 |
| Q-202506-01 | L2025-06 | 2025-07-07 | Michelle Henderson | PMG\_redcap\_2025-07-01.csv | PG-0007-V02 | infant\_length\_cm | 22.4 | Infant length is below the hard minimum of 40 cm. Set to NULL. Please check the value and unit. | CLOSED | Entered in inches. Corrected in REDCap. | 2025-08-04 | L2025-07 |
| Q-202506-02 | L2025-06 | 2025-07-07 | Delia Hansen | PMG\_redcap\_2025-07-01.csv | SB-0011-V02 | milk\_collected | 1 | Milk recorded as collected but no specimen received at the lab. | CLOSED | Sample not kept, volume too low. | 2025-08-04 | L2025-07 |
| Q-202507-01 | L2025-07 | 2025-08-04 | Bradley Meyer | HMA\_export\_2025-07.csv | M001109-A1 | fat\_g\_dl | 9.9 | Fat is above the soft maximum of 9.0 g/dL. Please confirm the result. | CLOSED | Confirmed. Hind milk sample. Leave as reported. | 2025-09-04 | L2025-08 |
| Q-202508-01 | L2025-08 | 2025-09-04 | Delia Hansen | PMG\_redcap\_2025-09-01.csv | SB-0024-V02 | infant\_weight\_g | 3230 | Infant weight is lower than at V01 (3540 g). Please check against the source form. | CLOSED | Entry error. Corrected in REDCap. | 2025-10-06 | L2025-09 |
| Q-202509-01 | L2025-09 | 2025-10-06 | Kevin Duncan | PMG\_redcap\_2025-10-01.csv | CR-0012-V03 | infant\_length\_cm | 24.8 | Infant length is below the hard minimum of 40 cm. Set to NULL. Please check the value and unit. | CLOSED | Entered in inches. Corrected in REDCap. | 2025-11-04 | L2025-10 |
| Q-202510-01 | L2025-10 | 2025-11-04 | Delia Hansen | PMG\_redcap\_2025-11-01.csv | SB-0031-V02 | milk\_collected | 1 | Milk recorded as collected but no specimen received at the lab. | CLOSED | Container broke in transit, not logged by lab. | 2025-12-04 | L2025-11 |
| Q-202511-01 | L2025-11 | 2025-12-04 | Michelle Henderson | PMG\_redcap\_2025-12-01.csv | PG-0015-V04 | infant\_weight\_g | 5410 | Infant weight is lower than at V03 (5830 g). Please check against the source form. | CLOSED | Entry error. Corrected in REDCap. | 2026-01-05 | L2025-12 |
| Q-202511-02 | L2025-11 | 2025-12-04 | Bradley Meyer | HMA\_export\_2025-11.csv | M001291-A1 | fat\_g\_dl | 9.8 | Fat is above the soft maximum of 9.0 g/dL. Please confirm the result. | CLOSED | Confirmed. Hind milk sample. Leave as reported. | 2026-01-05 | L2025-12 |
| Q-202512-01 | L2025-12 | 2026-01-05 | Kevin Duncan | PMG\_redcap\_2026-01-01.csv | CR-0027-V02 | infant\_weight\_g | 3470 | Infant weight is lower than at V01 (3780 g). Please check against the source form. | CLOSED | Entry error. Corrected in REDCap. | 2026-02-04 | L2026-01 |
| Q-202601-01 | L2026-01 | 2026-02-04 | Michelle Henderson | PMG\_redcap\_2026-02-01.csv | PG-0025-V04 | infant\_weight\_g | 6180 | Infant weight is lower than at V03 (6490 g). Please check against the source form. | CLOSED | Entry error. Corrected in REDCap. | 2026-03-04 | L2026-02 |
| Q-202601-02 | L2026-01 | 2026-02-04 | Delia Hansen | PMG\_redcap\_2026-02-01.csv | SB-0027-V04 | milk\_collected | 1 | Milk recorded as collected but no specimen received at the lab. | CLOSED | Mother declined to leave the sample. None to send. | 2026-03-04 | L2026-02 |
| Q-202602-01 | L2026-02 | 2026-03-04 | Kevin Duncan | PMG\_redcap\_2026-03-01.csv | CR-0030-V03 | infant\_weight\_g | 4140 | Infant weight is lower than at V02 (4450 g). Please check against the source form. | CLOSED | Entry error. Corrected in REDCap. | 2026-04-06 | L2026-03 |
| Q-202602-02 | L2026-02 | 2026-03-04 | Bradley Meyer | HMA\_export\_2026-02.csv | M001430-A1 | fat\_g\_dl | 10.4 | Fat is above the soft maximum of 9.0 g/dL. Please confirm the result. | CLOSED | Confirmed. Hind milk sample. Leave as reported. | 2026-04-06 | L2026-03 |
| Q-202603-01 | L2026-03 | 2026-04-06 | Michelle Henderson | PMG\_redcap\_2026-04-01.csv | PG-0032-V04 | infant\_weight\_g | 5410 | Infant weight is lower than at V03 (5940 g). Please check against the source form. | CLOSED | Entry error. Corrected in REDCap. | 2026-05-04 | L2026-04 |

… (16 more rows in the original file)

**Table: held\_record** (24 rows)

| held\_id | load\_id | source | target\_table | record\_json | query\_id | status | released\_load\_id |
|---|---|---|---|---|---|---|---|
| 1 | L2026-04 | Receipt\_log\_2026-04.xlsx \[Receipt\] | specimen | {"Barcode": "M001511", "Participant": "PG-0035", "Visit": "Wk 6", "Collected": "2026-04-09", "Time": "10:00", "Method": "E", "Vol (mL)": 43, "Rec'd": "2026-04-13", "Temp (C)": -75, "Cond": 1, "# Aliq": 5} | Q-202604-03 | RELEASED | L2026-05 |
| 2 | L2026-04 | Receipt\_log\_2026-04.xlsx \[Storage\] | aliquot | {"Aliquot": "M001511-A1", "Vol (mL)": 2.0, "Freezer": "F3", "Rack": "R01", "Box": "B032", "Pos": "E2"} | Q-202604-03 | RELEASED | L2026-05 |
| 3 | L2026-04 | Receipt\_log\_2026-04.xlsx \[Storage\] | aliquot | {"Aliquot": "M001511-A2", "Vol (mL)": 2.0, "Freezer": "F3", "Rack": "R01", "Box": "B032", "Pos": "E3"} | Q-202604-03 | RELEASED | L2026-05 |
| 4 | L2026-04 | Receipt\_log\_2026-04.xlsx \[Storage\] | aliquot | {"Aliquot": "M001511-A3", "Vol (mL)": 2.0, "Freezer": "F3", "Rack": "R01", "Box": "B032", "Pos": "E4"} | Q-202604-03 | RELEASED | L2026-05 |
| 5 | L2026-04 | Receipt\_log\_2026-04.xlsx \[Storage\] | aliquot | {"Aliquot": "M001511-A4", "Vol (mL)": 2.0, "Freezer": "F3", "Rack": "R01", "Box": "B032", "Pos": "E5"} | Q-202604-03 | RELEASED | L2026-05 |
| 6 | L2026-04 | Receipt\_log\_2026-04.xlsx \[Storage\] | aliquot | {"Aliquot": "M001511-A5", "Vol (mL)": 2.0, "Freezer": "F3", "Rack": "R01", "Box": "B032", "Pos": "E6"} | Q-202604-03 | RELEASED | L2026-05 |
| 7 | L2026-04 | HMA\_export\_2026-04.csv | hma\_result | {"Sample ID": "M001511-A1", "Run time": "22-Apr-2026 10:01", "Fat": 2.8, "Crude protein": 1.4, "True protein": 1.1, "Carbohydrate": 7.9, "Total solids": 12.3, "Energy": 63, "Remark": ""} | Q-202604-03 | RELEASED | L2026-05 |
| 8 | L2026-05 | PMG\_redcap\_2026-06-01.csv \[visits\] | visit | {"record\_id": "CR-0047", "redcap\_event\_name": "week\_6\_arm\_1", "enrol\_date": "", "mat\_age": "", "parity": "", "infant\_dob": "", "infant\_sex": "", "ga\_weeks": "", "ga\_days": "", "delivery": "", "study\_status": "", "status\_date": "", "enrolment\_complete": "", "visit\_date": "2025-05-05", "inf\_wt\_kg": … | Q-202605-01 | HELD |   |
| 9 | L2026-05 | Receipt\_log\_2026-05.xlsx \[Receipt\] | specimen | {"Barcode": "M001550", "Participant": "CR-0047", "Visit": "Wk 6", "Collected": "2026-05-05", "Time": "15:05", "Method": "E", "Vol (mL)": 28, "Rec'd": "2026-05-11", "Temp (C)": -67, "Cond": 1, "# Aliq": 5, "Init": "MP", "Comment": null} | Q-202605-01 | HELD |   |
| 10 | L2026-05 | Receipt\_log\_2026-05.xlsx \[Receipt\] | specimen | {"Barcode": "M001556", "Participant": "SB-0008", "Visit": "Wk 2", "Collected": "2026-05-06", "Time": "09:30", "Method": "E", "Vol (mL)": 38, "Rec'd": "2026-05-11", "Temp (C)": -71, "Cond": 1, "# Aliq": 5, "Init": "BM", "Comment": null} | Q-202605-04 | HELD |   |
| 11 | L2026-05 | Receipt\_log\_2026-05.xlsx \[Storage\] | aliquot | {"Aliquot": "M001550-A1", "Vol (mL)": 2, "Freezer": "F3", "Rack": "R01", "Box": "B034", "Pos": "H8"} | Q-202605-01 | HELD |   |
| 12 | L2026-05 | Receipt\_log\_2026-05.xlsx \[Storage\] | aliquot | {"Aliquot": "M001550-A2", "Vol (mL)": 2, "Freezer": "F3", "Rack": "R01", "Box": "B034", "Pos": "H9"} | Q-202605-01 | HELD |   |
| 13 | L2026-05 | Receipt\_log\_2026-05.xlsx \[Storage\] | aliquot | {"Aliquot": "M001550-A3", "Vol (mL)": 2, "Freezer": "F3", "Rack": "R01", "Box": "B034", "Pos": "I1"} | Q-202605-01 | HELD |   |
| 14 | L2026-05 | Receipt\_log\_2026-05.xlsx \[Storage\] | aliquot | {"Aliquot": "M001550-A4", "Vol (mL)": 2, "Freezer": "F3", "Rack": "R01", "Box": "B034", "Pos": "I2"} | Q-202605-01 | HELD |   |
| 15 | L2026-05 | Receipt\_log\_2026-05.xlsx \[Storage\] | aliquot | {"Aliquot": "M001550-A5", "Vol (mL)": 2, "Freezer": "F3", "Rack": "R01", "Box": "B034", "Pos": "I3"} | Q-202605-01 | HELD |   |

… (9 more rows in the original file)

**Table: audit\_log** (264 rows)

| audit\_id | table\_name | record\_key | column\_name | old\_value | new\_value | reason | load\_id |
|---|---|---|---|---|---|---|---|
| 1 | participant | CR-0002 | study\_status | A | C | Status change in REDCap | L2025-09 |
| 2 | participant | CR-0002 | status\_date |   | 2025-09-23 | Status change in REDCap | L2025-09 |
| 3 | participant | CR-0004 | study\_status | A | C | Status change in REDCap | L2025-09 |
| 4 | participant | CR-0004 | status\_date |   | 2025-09-17 | Status change in REDCap | L2025-09 |
| 5 | participant | CR-0005 | study\_status | A | C | Status change in REDCap | L2025-09 |
| 6 | participant | CR-0005 | status\_date |   | 2025-09-12 | Status change in REDCap | L2025-09 |
| 7 | participant | CR-0006 | study\_status | A | C | Status change in REDCap | L2025-09 |
| 8 | participant | CR-0006 | status\_date |   | 2025-09-18 | Status change in REDCap | L2025-09 |
| 9 | participant | CR-0007 | study\_status | A | C | Status change in REDCap | L2025-09 |
| 10 | participant | CR-0007 | status\_date |   | 2025-09-24 | Status change in REDCap | L2025-09 |
| 11 | participant | CR-0013 | study\_status | A | W | Status change in REDCap | L2025-09 |
| 12 | participant | CR-0013 | status\_date |   | 2025-09-09 | Status change in REDCap | L2025-09 |
| 13 | participant | PG-0002 | study\_status | A | C | Status change in REDCap | L2025-09 |
| 14 | participant | PG-0002 | status\_date |   | 2025-09-10 | Status change in REDCap | L2025-09 |
| 15 | participant | PG-0004 | study\_status | A | C | Status change in REDCap | L2025-09 |

… (249 more rows in the original file)

**Table: schema\_version** (5 rows)

| version | applied\_date | description |
|---|---|---|
| 1.0 | 2025-03-28 | First release: participant, visit, specimen, aliquot |
| 1.1 | 2025-06-04 | Added hma\_result |
| 1.2 | 2025-09-04 | Added audit\_log and held\_record |
| 1.3 | 2025-11-04 | Added site coordinator, window\_flag; freezer position made unique |
| 1.4 | 2026-06-04 | Added analyte, assay\_run, assay\_run\_analyte, assay\_result and assay\_replicate; codelists assay\_method, qc\_outcome and qualifier |

**Table: analyte** (2 rows)

| analyte\_code | analyte\_name | reading\_unit | result\_unit |
|---|---|---|---|
| LTF | Lactoferrin | ng/mL | mg/mL |
| IGA | Secretory IgA | ng/mL | mg/mL |

**Table: assay\_run** (6 rows)

| run\_id | method | run\_date | kit\_lot | analyst | qc\_outcome | load\_id |
|---|---|---|---|---|---|---|
| LTF-01 | ELISA | 2026-05-12 | LF-2603B | M. Patterson | PASS | L2026-05 |
| LTF-02 | ELISA | 2026-05-14 | LF-2603B | M. Patterson | PASS | L2026-05 |
| LTF-03 | ELISA | 2026-05-28 | LF-2603B | M. Patterson | PASS | L2026-05 |
| IGA-01 | ELISA | 2026-05-13 | SA-2511A | B. Meyer | PASS | L2026-05 |
| IGA-02 | ELISA | 2026-05-15 | SA-2511A | B. Meyer | PASS | L2026-05 |
| IGA-03 | ELISA | 2026-05-29 | SA-2511A | B. Meyer | PASS | L2026-05 |

**Table: assay\_run\_analyte** (6 rows)

| run\_id | analyte\_code | curve\_low | curve\_high | load\_id |
|---|---|---|---|---|
| LTF-01 | LTF | 3.12 | 100 | L2026-05 |
| LTF-02 | LTF | 3.12 | 100 | L2026-05 |
| LTF-03 | LTF | 3.12 | 100 | L2026-05 |
| IGA-01 | IGA | 15.6 | 1000 | L2026-05 |
| IGA-02 | IGA | 15.6 | 1000 | L2026-05 |
| IGA-03 | IGA | 15.6 | 1000 | L2026-05 |

**Table: assay\_result** (163 rows)

| aliquot\_id | run\_id | analyte\_code | wells | dilution | mean\_reading | cv\_pct | result\_value | qualifier | limit\_value | is\_reported | comment | load\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M001075-A2 | LTF-01 | LTF | E03-F03 | 50000 | 60.77 | 0.7 | 3.038 |   |   | 1 |   | L2026-05 |
| M001168-A2 | LTF-01 | LTF | G03-H03 | 50000 | 38.405 | 1 | 1.92 |   |   | 1 |   | L2026-05 |
| M001086-A2 | LTF-01 | LTF | A04-B04 | 50000 | 90.385 | 1.1 | 4.519 |   |   | 1 |   | L2026-05 |
| M001167-A2 | LTF-01 | LTF | C04-D04 | 50000 | 34.685 | 1.2 | 1.734 |   |   | 1 |   | L2026-05 |
| M001131-A2 | LTF-01 | LTF | E04-F04 | 50000 | 95.975 | 0.4 | 4.799 |   |   | 1 |   | L2026-05 |
| M001243-A2 | LTF-01 | LTF | G04-H04 | 50000 | 29.825 | 4.4 | 1.491 |   |   | 1 |   | L2026-05 |
| M001150-A2 | LTF-01 | LTF | A05-B05 | 50000 | 82.355 | 2.8 | 4.118 |   |   | 1 |   | L2026-05 |
| M001244-A2 | LTF-01 | LTF | C05-D05 | 50000 | 29.875 | 29 | 1.494 |   |   | 0 | CV over 20%, repeat | L2026-05 |
| M001160-A2 | LTF-01 | LTF | E05-F05 | 50000 | 90.045 | 2.5 | 4.502 |   |   | 1 |   | L2026-05 |
| M001272-A2 | LTF-01 | LTF | G05-H05 | 50000 | 33.64 | 0.1 | 1.682 |   |   | 1 |   | L2026-05 |
| M001181-A2 | LTF-01 | LTF | A06-B06 | 50000 | 80.81 | 3 | 4.04 |   |   | 1 |   | L2026-05 |
| M001282-A2 | LTF-01 | LTF | C06-D06 | 50000 | 25.94 | 4.2 | 1.297 |   |   | 1 |   | L2026-05 |
| M001216-A2 | LTF-01 | LTF | E06-F06 | 50000 | 91.55 | 6.9 | 4.578 |   |   | 1 |   | L2026-05 |
| M001335-A2 | LTF-01 | LTF | G06-H06 | 50000 | 30.255 | 3.9 | 1.513 |   |   | 1 |   | L2026-05 |
| M001231-A2 | LTF-01 | LTF | A07-B07 | 50000 |   |   |   | &gt; | 5 | 0 | Over range, repeat at 1:200,000 | L2026-05 |

… (148 more rows in the original file)

**Table: assay\_replicate** (326 rows)

| aliquot\_id | run\_id | analyte\_code | replicate\_no | reading\_value | qualifier | limit\_value | load\_id |
|---|---|---|---|---|---|---|---|
| M001075-A2 | LTF-01 | LTF | 1 | 61.09 |   |   | L2026-05 |
| M001075-A2 | LTF-01 | LTF | 2 | 60.45 |   |   | L2026-05 |
| M001168-A2 | LTF-01 | LTF | 1 | 38.13 |   |   | L2026-05 |
| M001168-A2 | LTF-01 | LTF | 2 | 38.68 |   |   | L2026-05 |
| M001086-A2 | LTF-01 | LTF | 1 | 91.07 |   |   | L2026-05 |
| M001086-A2 | LTF-01 | LTF | 2 | 89.7 |   |   | L2026-05 |
| M001167-A2 | LTF-01 | LTF | 1 | 34.38 |   |   | L2026-05 |
| M001167-A2 | LTF-01 | LTF | 2 | 34.99 |   |   | L2026-05 |
| M001131-A2 | LTF-01 | LTF | 1 | 95.68 |   |   | L2026-05 |
| M001131-A2 | LTF-01 | LTF | 2 | 96.27 |   |   | L2026-05 |
| M001243-A2 | LTF-01 | LTF | 1 | 28.9 |   |   | L2026-05 |
| M001243-A2 | LTF-01 | LTF | 2 | 30.75 |   |   | L2026-05 |
| M001150-A2 | LTF-01 | LTF | 1 | 83.97 |   |   | L2026-05 |
| M001150-A2 | LTF-01 | LTF | 2 | 80.74 |   |   | L2026-05 |
| M001244-A2 | LTF-01 | LTF | 1 | 36.01 |   |   | L2026-05 |

… (311 more rows in the original file)
