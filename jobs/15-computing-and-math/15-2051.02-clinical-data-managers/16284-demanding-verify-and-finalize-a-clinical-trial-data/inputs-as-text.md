# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AVR-207\_B11\_env1\_site03\_scan.pdf

[Open the file](inputs/AVR-207_B11_env1_site03_scan.pdf) · PDF, 465 KB

26 drawn or scanned pages (465 KB).

## AVR-207\_B11\_env2\_site05\_scan.pdf

[Open the file](inputs/AVR-207_B11_env2_site05_scan.pdf) · PDF, 392 KB

23 drawn or scanned pages (392 KB).

## AVR-207\_B11\_env3\_site07\_scan.pdf

[Open the file](inputs/AVR-207_B11_env3_site07_scan.pdf) · PDF, 378 KB

22 drawn or scanned pages (378 KB).

## AVR-207\_data\_handling\_conventions\_v3.docx

[Open the file](inputs/AVR-207_data_handling_conventions_v3.docx) · Word document, 39 KB

#### AVR-207 Data Handling Conventions

Version 3.0, 12 JAN 2026. Replaces version 2.0. Owner: Keisha Whitfield, Data Management, Monongahela Wound Sciences, Inc.

##### 1. The page is the record

The final value of every field is what the investigator’s page says. The two entries are a way of getting there. Comments boxes are not keyed and have no field in the database.

##### 2. Receipt

Every sheet that arrives is stamped with the date and a document control number (DCN). Every stamped sheet gets a line in the receipt and filing index, whether or not it is a CRF page. The index also lists any page on a transmittal sheet that did not arrive. Folders are in the study file index.

##### 3. Numbers, codes and blanks

- Key numbers as written, with the decimals written. Do not round.

- Use the codes in the field dictionary. If the site has written the meaning in words, key the code.

- A field that should have been filled and was left blank is NR. Zero is an answer and blank is not.

- When Ongoing is ticked, Ongoing is Y and the stop date is left empty. When a stop date is given and Ongoing is not ticked, Ongoing is N.

##### 4. Dates

- Final dates are YYYY-MM-DD. The CRF asks for DD MMM YYYY.

- If part of a date is missing, keep the part that is there: YYYY-MM or YYYY. Do not fill in a day or month.

- If a date is written all in figures, the order of day and month must be proved by that page. Other pages from the same site do not prove it, because more than one person fills them in. If the page does not prove it, the date is on HOLD.

##### 5. Changes made by the site

- A change counts when the old value is struck through and still readable and the change is initialed and dated. The new value is then the value.

- If a change is not initialed and dated, the original value stands and the site is told.

- If the original has been scribbled out, written over or covered so that it cannot be read, the field is on HOLD.

- A log line struck out whole, initialed and dated, is not entered.

- If the same page has come in more than once, now or in an earlier batch, all copies count as one page. Each field takes its latest initialed and dated change, whichever copy it is on. The final file carries the page once, under its lowest DCN in the batch.

##### 6. What we may settle in-house

Only these, and each is recorded in the verification log:

- the year of a visit date, when the visit and the baseline date leave only one possible year;

- a visit box not ticked, when the visit date falls within 3 days of one scheduled visit;

- a unit box not ticked, when the figure is possible in a patient in only one of the units;

- spelling of a drug or event;

- a drug name that is hard to read, when the rest of the line fits only one drug. If it fits more than one, the whole line is on HOLD.

Anything else goes in as the page says, even if it looks wrong or another paper disagrees with it, and goes on the open items list.

##### 7. Subject number

We never change a subject number, however plain the mistake. A page that cannot belong to the number written on it has every field on HOLD until the site reissues it.

##### 8. Log pages

- Adverse event and medication logs are sent again at each visit with the earlier lines on them. Sites often restart the numbering.

- A line keeps its database sequence number (SEQ) for good. Match a line on the page to the database by the event or drug, the dose and the start date, not by the line number.

- If the site has used another name for the same drug, it is the same line and the name in the database stays.

- A new line takes the next SEQ for that subject. Lines on HOLD have no SEQ until they are released.

##### 9. Derived values

Three fields on form SC2 are derived in-house from the final values and are not keyed: ABICALC, CREATMG and GLUCMG. Use the standard clinical method and conversion factors. Formats are in the field dictionary.

##### 10. Final batch file

One row for each field on each CRF page, derived fields included. Columns, in this order: DCN, SUBJID, FORM, SEQ, FIELD, VALUE, ACTION. SEQ is filled only for log lines. ACTION is set field by field:

| ACTION | When                                                                                                                          |
|--------|-------------------------------------------------------------------------------------------------------------------------------|
| INSERT | The visit or log line is not in the database yet. LOGDAT is always INSERT.                                                    |
| UPDATE | The visit or log line is in the database and this field has changed. A stop date given for a line that had none is an UPDATE. |
| NONE   | The database already has the value. VALUE shows the database value.                                                           |
| HOLD   | Not to be loaded. VALUE shows what is written if it can be read, otherwise it is empty.                                       |

HOLD is used only where sections 4 to 7 call for it. One field on HOLD does not hold the rest of the page.

##### 11. Who does what

| Tammy Crabtree, Site Management | All contact with the sites, including queries       |
|---------------------------------|-----------------------------------------------------|
| Helen Mills, Clinical Affairs   | Medical questions, eligibility and safety reporting |
| Michelle Lawson, Statistics     | Interim snapshots and analysis                      |
| Product Supply desk             | Kits and kit contents                               |
| Jonathan Hunter, Dana Harper    | First and second entry                              |

## AVR-207\_db\_extract\_2026-03-06.xlsx

[Open the file](inputs/AVR-207_db_extract_2026-03-06.xlsx) · Excel workbook, 23 KB

**Sheet: SUBJECTS**

| SUBJID | SITE | STATUS | BIRTHYR | SEX | INDEXFT | ULCLOC | BASELINE\_DATE | KITNO\_ASSIGNED |
|---|---|---|---|---|---|---|---|---|
| 03-002 | 03 | Completed | 1950 | F | R | TOE | 2025-11-10 | 4305 |
| 03-004 | 03 | On study | 1961 | M | L | PLFORE | 2025-12-01 | 4312 |
| 03-006 | 03 | On study | 1964 | M | L | PLMID | 2025-12-15 | 4327 |
| 03-009 | 03 | On study | 1955 | M | R | HEEL | 2026-01-05 | 4340 |
| 03-011 | 03 | On study | 1968 | F | R | PLFORE | 2026-01-20 | 4359 |
| 03-014 | 03 | On study | 1949 | M | L | TOE | 2026-02-03 | 4368 |
| 03-016 | 03 | In screening |   |   |   |   |   |   |
| 05-002 | 05 | On study | 1957 | F | R | PLMID | 2025-12-09 | 5104 |
| 05-004 | 05 | On study | 1970 | M | R | PLFORE | 2025-12-16 | 5115 |
| 05-007 | 05 | On study | 1963 | M | L | PLFORE | 2026-01-06 | 5127 |
| 05-012 | 05 | On study | 1952 | M | L | PLFORE | 2026-01-20 | 5108 |
| 05-015 | 05 | Discontinued 2026-02-24 | 1947 | F | L | HEEL | 2026-01-13 | 5119 |
| 05-021 | 05 | On study | 1966 | F | R | HEEL | 2026-01-22 | 5133 |
| 05-023 | 05 | In screening |   |   |   |   |   |   |
| 07-001 | 07 | On study | 1959 | M | R | PLFORE | 2025-12-10 | 7203 |
| 07-002 | 07 | On study | 1956 | M | L | TOE | 2025-12-17 | 7209 |
| 07-003 | 07 | On study | 1960 | F | L | HEEL | 2026-01-07 | 7218 |
| 07-006 | 07 | On study | 1971 | M | R | PLMID | 2026-02-04 | 7231 |
| 07-008 | 07 | In screening |   |   |   |   |   |   |
| 07-009 | 07 | In screening |   |   |   |   |   |   |

**Sheet: SC1**

| SUBJID | VISDAT | BIRTHYR | SEX | HEIGHT | WEIGHT | DMTYPE | DMYEAR | SMOKE | INDEXFT | ULCLOC | ULCSTDAT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 03-002 | 2025-10-29 | 1950 | F | 158 | 69.5 | 2 | 2014 | CURRENT | R | TOE | 2025-06 |
| 03-004 | 2025-11-18 | 1961 | M | 175 | 100.8 | 2 | 2005 | CURRENT | L | PLFORE | 2025-09 |
| 03-006 | 2025-12-02 | 1964 | M | 169 | 98.9 | 2 | 2000 | FORMER | L | PLMID | 2025-09 |
| 03-009 | 2025-12-24 | 1955 | M | 188 | 92.3 | 2 | 2015 | FORMER | R | HEEL | 2025-09 |
| 03-011 | 2026-01-10 | 1968 | F | 181 | 94.9 | 2 | 2001 | FORMER | R | PLFORE | 2025-11 |
| 03-014 | 2026-01-21 | 1949 | M | 169 | 80.1 | 2 | 1999 | NEVER | L | TOE | 2025-12 |
| 05-002 | 2025-11-29 | 1957 | F | 178 | 84 | 2 | 1999 | FORMER | R | PLMID | 2025-09 |
| 05-004 | 2025-12-04 | 1970 | M | 172 | 118.2 | 2 | 2014 | NEVER | R | PLFORE | 2025-09 |
| 05-007 | 2025-12-24 | 1963 | M | 168 | 110.4 | 2 | 2007 | CURRENT | L | PLFORE | 2025-10 |
| 05-012 | 2026-01-06 | 1952 | M | 187 | 88.1 | 2 | 2015 | FORMER | L | PLFORE | 2025-11 |
| 05-015 | 2026-01-06 | 1947 | F | 163 | 64.9 | 2 | 2010 | NEVER | L | HEEL | 2025-09 |
| 05-021 | 2026-01-09 | 1966 | F | 186 | 70.9 | 1 | 1998 | FORMER | R | HEEL | 2025-11 |
| 07-001 | 2025-12-03 | 1959 | M | 178 | 96.9 | 2 | 2010 | NEVER | R | PLFORE | 2025-10 |
| 07-002 | 2025-12-03 | 1956 | M | 186 | 89.9 | 2 | 2005 | FORMER | L | TOE | 2025-09 |
| 07-003 | 2025-12-31 | 1960 | F | 188 | 76.6 | 2 | 2008 | NEVER | L | HEEL | 2025-08 |
| 07-006 | 2026-01-22 | 1971 | M | 156 | 104.8 | 2 | 2006 | FORMER | R | PLMID | 2025-12 |

**Sheet: SC2**

| SUBJID | VISDAT | BRACHR | BRACHL | DPR | PTR | DPL | PTL | ABISITE | LBDAT | HBA1C | CREAT | CREATU | GLUC | GLUCU | ABICALC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 03-002 | 2025-10-29 | 121 | 122 | 105 | 132 | 101 | 102 | 1.08 | 2025-10-29 | 9.7 | 1.0 | MGDL | 150 | MGDL | 1.08 |
| 03-004 | 2025-11-18 | 129 | 132 | 127 | 118 | 129 | 132 | 1.00 | 2025-11-18 | 8.7 | 0.9 | MGDL | 148 | MGDL | 1.00 |
| 03-006 | 2025-12-02 | 135 | 124 | 142 | 120 | 136 | 124 | 1.01 | 2025-12-02 | 7.0 | 1.5 | MGDL | 211 | MGDL | 1.01 |
| 03-009 | 2025-12-24 | 118 | 129 | 116 | 140 | 105 | 137 | 1.09 | 2025-12-24 | 8.9 | 1.6 | MGDL | 120 | MGDL | 1.09 |
| 03-011 | 2026-01-10 | 121 | 143 | 124 | 139 | 123 | 126 | 0.97 | 2026-01-10 | 8.9 | 1.1 | MGDL | 132 | MGDL | 0.97 |
| 03-014 | 2026-01-21 | 123 | 132 | 115 | 113 | 138 | 130 | 1.05 | 2026-01-21 | 9.2 | 1.0 | MGDL | 218 | MGDL | 1.05 |
| 05-002 | 2025-11-29 | 141 | 123 | 139 | 128 | 154 | 139 | 0.99 | 2025-11-29 | 9.2 | 0.9 | MGDL | 144 | MGDL | 0.99 |
| 05-004 | 2025-12-04 | 121 | 125 | 112 | 127 | 139 | 125 | 1.02 | 2025-12-04 | 7.3 | 0.9 | MGDL | 134 | MGDL | 1.02 |
| 05-007 | 2025-12-24 | 148 | 134 | 145 | 141 | 125 | 126 | 0.85 | 2025-12-24 | 8.4 | 1.6 | MGDL | 205 | MGDL | 0.85 |
| 05-012 | 2026-01-06 | 132 | 147 | 163 | 133 | 141 | 129 | 0.96 | 2026-01-06 | 9.2 | 1.2 | MGDL | 203 | MGDL | 0.96 |
| 05-015 | 2026-01-06 | 148 | 123 | 164 | 156 | 124 | 159 | 1.07 | 2026-01-06 | 9.6 | 0.8 | MGDL | 221 | MGDL | 1.07 |
| 05-021 | 2026-01-09 | 123 | 131 | 110 | 130 | 140 | 127 | 0.99 | 2026-01-09 | 8.8 | 1.2 | MGDL | 182 | MGDL | 0.99 |
| 07-001 | 2025-12-03 | 135 | 143 | 137 | 141 | 121 | 133 | 0.99 | 2025-12-03 | 7.0 | 110 | UMOL | 12.6 | MMOL | 0.99 |
| 07-002 | 2025-12-03 | 139 | 141 | 135 | 132 | 147 | 141 | 1.04 | 2025-12-03 | 7.9 | 97 | UMOL | 6.6 | MMOL | 1.04 |
| 07-003 | 2025-12-31 | 120 | 127 | 136 | 130 | 125 | 127 | 1.00 | 2025-12-31 | 9.7 | 80 | UMOL | 6.6 | MMOL | 1.00 |
| 07-006 | 2026-01-22 | 146 | 121 | 158 | 142 | 143 | 132 | 1.08 | 2026-01-22 | 9.2 | 135 | UMOL | 10.3 | MMOL | 1.08 |

… (more columns in the original file)

**Sheet: UL**

| SUBJID | VISIT | VISDAT | INDEXFT | ULCLOC | LENGTH | WIDTH | DEPTH | AREA | EXUDATE | INFSIGN | DEBRIDE | DRESSREQ | CLOSED | WEIGHT | ASSESSR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 03-002 | BL | 2025-11-10 | R | TOE | 1.6 | 1.2 | 0.2 | 1.4 | MOD | N | Y | Y | N | 69.0 | KT |
| 03-002 | W2 | 2025-11-24 | R | TOE | 1.1 | 0.8 | 0.1 | 0.7 | SCANT | N | Y | Y | N | 69.5 | KT |
| 03-002 | W4 | 2025-12-08 | R | TOE | 0.8 | 0.6 | 0.1 | 0.4 | SCANT | N | Y | Y | N | 68.4 | KT |
| 03-002 | W6 | 2025-12-22 | R | TOE | 0.5 | 0.4 | 0.1 | 0.1 | SCANT | N | N | Y | N | 68.8 | KT |
| 03-002 | W8 | 2026-01-05 | R | TOE | 0.0 | 0.0 | 0.0 | 0.0 | NONE | N | N | N | Y | 68.6 | LM |
| 03-002 | W10 | 2026-01-19 | R | TOE | 0.0 | 0.0 | 0.0 | 0.0 | NONE | N | N | N | Y | 68.4 | LM |
| 03-002 | W12 | 2026-02-02 | R | TOE | 0.0 | 0.0 | 0.0 | 0.0 | NONE | N | N | N | Y | 69.1 | KT |
| 03-004 | BL | 2025-12-01 | L | PLFORE | 2.6 | 1.9 | 0.3 | 3.7 | MOD | N | Y | Y | N | 100.8 | LM |
| 03-004 | W2 | 2025-12-15 | L | PLFORE | 1.8 | 1.3 | 0.2 | 1.8 | SCANT | N | Y | Y | N | 100.5 | KT |
| 03-004 | W4 | 2025-12-29 | L | PLFORE | 1.2 | 0.9 | 0.1 | 0.8 | SCANT | N | Y | Y | N | 101.0 | LM |
| 03-004 | W6 | 2026-01-12 | L | PLFORE | 0.8 | 0.6 | 0.1 | 0.4 | SCANT | Y | Y | Y | N | 102.0 | LM |
| 03-004 | W8 | 2026-01-26 | L | PLFORE | 0.5 | 0.4 | 0.1 | 0.2 | SCANT | N | Y | Y | N | 102.1 | LM |
| 03-004 | W10 | 2026-02-09 | L | PLFORE | 0.0 | 0.0 | 0.0 | 0.0 | NONE | N | N | N | Y | 102.0 | LM |
| 03-006 | BL | 2025-12-15 | L | PLMID | 3.0 | 2.5 | 0.4 | 5.5 | MOD | N | Y | Y | N | 99.7 | KT |
| 03-006 | W2 | 2025-12-29 | L | PLMID | 2.6 | 2.2 | 0.4 | 4.3 | MOD | N | Y | Y | N | 98.2 | LM |
| 03-006 | W4 | 2026-01-12 | L | PLMID | 2.3 | 2.0 | 0.3 | 3.6 | MOD | N | Y | Y | N | 100.0 | KT |
| 03-006 | W6 | 2026-01-26 | L | PLMID | 2.1 | 1.7 | 0.3 | 2.8 | SCANT | N | N | Y | N | 99.4 | KT |
| 03-006 | W8 | 2026-02-09 | L | PLMID | 1.8 | 1.5 | 0.2 | 2.0 | SCANT | N | Y | Y | N | 99.7 | KT |
| 03-006 | W10 | 2026-02-23 | L | PLMID | 1.6 | 1.3 | 0.2 | 1.6 | SCANT | N | N | Y | N | 98.4 | LM |
| 03-009 | BL | 2026-01-05 | R | HEEL | 3.8 | 2.1 | 0.4 | 6.2 | HEAVY | N | Y | Y | N | 92.9 | LM |
| 03-009 | W2 | 2026-01-19 | R | HEEL | 3.6 | 1.9 | 0.4 | 5.1 | MOD | N | Y | Y | N | 91.7 | KT |
| 03-009 | W4 | 2026-02-02 | R | HEEL | 3.4 | 1.8 | 0.3 | 4.6 | MOD | N | Y | Y | N | 93.0 | LM |
| 03-009 | W6 | 2026-02-16 | R | HEEL | 2.4 | 1.6 | 0.3 | 3.8 | MOD | N | N | Y | N | 92.1 | KT |
| 03-011 | BL | 2026-01-20 | R | PLFORE | 2.8 | 2.0 | 0.3 | 4.1 | MOD | N | Y | Y | N | 95.4 | LM |
| 03-011 | W2 | 2026-02-03 | R | PLFORE | 2.4 | 1.7 | 0.3 | 3.0 | MOD | N | Y | Y | N | 95.5 | KT |
| 03-014 | BL | 2026-02-03 | L | TOE | 1.8 | 1.5 | 0.3 | 2.0 | MOD | N | Y | Y | N | 79.2 | KT |
| 05-002 | BL | 2025-12-09 | R | PLMID | 3.2 | 2.3 | 0.5 | 5.6 | HEAVY | N | Y | Y | N | 82.4 | PB |
| 05-002 | W2 | 2025-12-23 | R | PLMID | 2.7 | 1.9 | 0.4 | 3.9 | MOD | N | Y | Y | N | 82.4 | PB |
| 05-002 | W4 | 2026-01-06 | R | PLMID | 2.2 | 1.6 | 0.4 | 2.7 | SCANT | N | Y | Y | N | 82.6 | PB |
| 05-002 | W6 | 2026-01-20 | R | PLMID | 1.9 | 1.4 | 0.3 | 2.1 | SCANT | N | N | Y | N | 82.4 | PB |
| 05-002 | W8 | 2026-02-03 | R | PLMID | 1.6 | 1.1 | 0.2 | 1.3 | SCANT | N | Y | Y | N | 84.0 | PB |
| 05-002 | W10 | 2026-02-17 | R | PLMID | 1.3 | 1.0 | 0.2 | 1.0 | SCANT | N | N | Y | N | 83.5 | PB |
| 05-004 | BL | 2025-12-16 | R | PLFORE | 2.4 | 2.1 | 0.3 | 3.8 | MOD | N | Y | Y | N | 118.5 | PB |
| 05-004 | W2 | 2025-12-30 | R | PLFORE | 2.0 | 1.7 | 0.2 | 2.6 | MOD | N | Y | Y | N | 118.0 | PB |
| 05-004 | W4 | 2026-01-13 | R | PLFORE | 1.7 | 1.4 | 0.2 | 1.8 | SCANT | N | Y | Y | N | 119.5 | PB |
| 05-004 | W6 | 2026-01-27 | R | PLFORE | 1.4 | 1.2 | 0.2 | 1.3 | SCANT | N | N | Y | N | 117.9 | PB |
| 05-004 | W8 | 2026-02-10 | R | PLFORE | 1.1 | 1.0 | 0.1 | 0.8 | SCANT | N | Y | Y | N | 118.3 | PB |
| 05-004 | W10 | 2026-02-24 | R | PLFORE | 0.9 | 0.8 | 0.1 | 0.6 | SCANT | N | N | Y | N | 119.3 | PB |
| 05-007 | BL | 2026-01-06 | L | PLFORE | 3.0 | 2.4 | 0.4 | 5.7 | MOD | N | Y | Y | N | 109.8 | PB |
| 05-007 | W2 | 2026-01-20 | L | PLFORE | 2.6 | 2.2 | 0.4 | 4.3 | MOD | N | Y | Y | N | 110.2 | PB |
| 05-007 | W4 | 2026-02-03 | L | PLFORE | 2.4 | 2.0 | 0.3 | 3.6 | MOD | N | Y | Y | N | 110.6 | PB |
| 05-012 | BL | 2026-01-20 | L | PLFORE | 3.1 | 2.2 | 0.3 | 5.2 | HEAVY | N | Y | Y | N | 88.2 | PB |
| 05-012 | W2 | 2026-02-03 | L | PLFORE | 2.8 | 2.0 | 0.3 | 4.4 | MOD | N | Y | Y | N | 88.6 | PB |
| 05-015 | BL | 2026-01-13 | L | HEEL | 2.7 | 2.0 | 0.4 | 4.2 | MOD | N | Y | Y | N | 64.3 | PB |
| 05-015 | W2 | 2026-01-27 | L | HEEL | 2.5 | 1.9 | 0.4 | 3.5 | MOD | N | Y | Y | N | 63.8 | PB |
| 05-015 | W4 | 2026-02-10 | L | HEEL | 2.3 | 1.8 | 0.4 | 3.1 | MOD | N | Y | Y | N | 63.7 | PB |
| 05-015 | W6 | 2026-02-24 | L | HEEL | 2.3 | 1.6 | 0.3 | 2.9 | MOD | N | N | Y | N | 63.1 | PB |
| 05-021 | BL | 2026-01-22 | R | HEEL | 2.2 | 1.9 | 0.4 | 3.1 | MOD | N | Y | Y | N | 70.6 | PB |
| 05-021 | W2 | 2026-02-05 | R | HEEL | 2.1 | 1.8 | 0.4 | 2.8 | MOD | N | Y | Y | N | 72.3 | PB |
| 07-001 | BL | 2025-12-10 | R | PLFORE | 2.7 | 2.2 | 0.3 | 4.6 | MOD | N | Y | Y | N | 96.7 | SG |
| 07-001 | W2 | 2025-12-24 | R | PLFORE | 2.4 | 2.0 | 0.3 | 3.6 | MOD | N | Y | Y | N | 97.1 | AN |
| 07-001 | W4 | 2026-01-07 | R | PLFORE | 2.1 | 1.7 | 0.2 | 2.8 | MOD | N | Y | Y | N | 97.9 | AN |
| 07-001 | W6 | 2026-01-21 | R | PLFORE | 1.9 | 1.6 | 0.2 | 2.2 | SCANT | N | N | Y | N | 98.0 | AN |
| 07-001 | W8 | 2026-02-04 | R | PLFORE | 1.7 | 1.4 | 0.2 | 1.8 | SCANT | N | Y | Y | N | 97.2 | SG |
| 07-002 | BL | 2025-12-17 | L | TOE | 1.9 | 1.4 | 0.2 | 2.1 | MOD | N | Y | Y | N | 90.8 | AN |
| 07-002 | W2 | 2025-12-31 | L | TOE | 1.5 | 1.1 | 0.2 | 1.3 | MOD | N | Y | Y | N | 91.2 | AN |
| 07-002 | W4 | 2026-01-14 | L | TOE | 1.2 | 0.8 | 0.1 | 0.8 | SCANT | N | Y | Y | N | 91.1 | SG |
| 07-002 | W6 | 2026-01-28 | L | TOE | 0.9 | 0.7 | 0.1 | 0.5 | SCANT | N | N | Y | N | 91.3 | SG |
| 07-002 | W8 | 2026-02-11 | L | TOE | 0.7 | 0.5 | 0.1 | 0.3 | SCANT | N | Y | Y | N | 90.8 | AN |

… (5 more rows in the original file)

**Sheet: PD**

| SUBJID | VISIT | VISDAT | KITNO | TUBEDISP | TUBERET | DOSEMISS |
|---|---|---|---|---|---|---|
| 03-002 | BL | 2025-11-10 | 4305 | 2 | 0 | 0 |
| 03-002 | W2 | 2025-11-24 | 4305 | 2 | 1 | 0 |
| 03-002 | W4 | 2025-12-08 | 4305 | 2 | 2 | 3 |
| 03-002 | W6 | 2025-12-22 | 4305 | 2 | 1 | 2 |
| 03-002 | W8 | 2026-01-05 | 4305 | 2 | 2 | 0 |
| 03-002 | W10 | 2026-01-19 | 4305 | 2 | 1 | 0 |
| 03-002 | W12 | 2026-02-02 | 4305 | 0 | 2 | 2 |
| 03-004 | BL | 2025-12-01 | 4312 | 2 | 0 | 0 |
| 03-004 | W2 | 2025-12-15 | 4312 | 2 | 1 | 0 |
| 03-004 | W4 | 2025-12-29 | 4312 | 2 | 1 | 0 |
| 03-004 | W6 | 2026-01-12 | 4312 | 2 | 2 | 2 |
| 03-004 | W8 | 2026-01-26 | 4312 | 2 | 2 | 1 |
| 03-004 | W10 | 2026-02-09 | 4312 | 2 | 1 | 2 |
| 03-006 | BL | 2025-12-15 | 4327 | 2 | 0 | 0 |
| 03-006 | W2 | 2025-12-29 | 4327 | 2 | 1 | 2 |
| 03-006 | W4 | 2026-01-12 | 4327 | 2 | 2 | 0 |
| 03-006 | W6 | 2026-01-26 | 4327 | 2 | 2 | 3 |
| 03-006 | W8 | 2026-02-09 | 4327 | 2 | 2 | 3 |
| 03-006 | W10 | 2026-02-23 | 4327 | 2 | 2 | 0 |
| 03-009 | BL | 2026-01-05 | 4340 | 2 | 0 | 0 |
| 03-009 | W2 | 2026-01-19 | 4340 | 2 | 2 | 0 |
| 03-009 | W4 | 2026-02-02 | 4340 | 2 | 2 | 0 |
| 03-009 | W6 | 2026-02-16 | 4340 | 2 | 2 | 3 |
| 03-011 | BL | 2026-01-20 | 4359 | 2 | 0 | 0 |
| 03-011 | W2 | 2026-02-03 | 4359 | 2 | 2 | 3 |
| 03-014 | BL | 2026-02-03 | 4368 | 2 | 0 | 0 |
| 05-002 | BL | 2025-12-09 | 5104 | 2 | 0 | 0 |
| 05-002 | W2 | 2025-12-23 | 5104 | 2 | 2 | 1 |
| 05-002 | W4 | 2026-01-06 | 5104 | 2 | 2 | 3 |
| 05-002 | W6 | 2026-01-20 | 5104 | 2 | 2 | 3 |
| 05-002 | W8 | 2026-02-03 | 5104 | 2 | 1 | 0 |
| 05-002 | W10 | 2026-02-17 | 5104 | 2 | 2 | 0 |
| 05-004 | BL | 2025-12-16 | 5115 | 2 | 0 | 0 |
| 05-004 | W2 | 2025-12-30 | 5115 | 2 | 2 | 3 |
| 05-004 | W4 | 2026-01-13 | 5115 | 2 | 2 | 1 |
| 05-004 | W6 | 2026-01-27 | 5115 | 2 | 2 | 2 |
| 05-004 | W8 | 2026-02-10 | 5115 | 2 | 1 | 1 |
| 05-004 | W10 | 2026-02-24 | 5115 | 2 | 2 | 0 |
| 05-007 | BL | 2026-01-06 | 5127 | 2 | 0 | 0 |
| 05-007 | W2 | 2026-01-20 | 5127 | 2 | 1 | 0 |
| 05-007 | W4 | 2026-02-03 | 5127 | 2 | 2 | 0 |
| 05-012 | BL | 2026-01-20 | 5108 | 2 | 0 | 0 |
| 05-012 | W2 | 2026-02-03 | 5108 | 2 | 2 | 3 |
| 05-015 | BL | 2026-01-13 | 5119 | 2 | 0 | 0 |
| 05-015 | W2 | 2026-01-27 | 5119 | 2 | 1 | 3 |
| 05-015 | W4 | 2026-02-10 | 5119 | 2 | 1 | 3 |
| 05-015 | W6 | 2026-02-24 | 5119 | 2 | 2 | 0 |
| 05-021 | BL | 2026-01-22 | 5133 | 2 | 0 | 0 |
| 05-021 | W2 | 2026-02-05 | 5133 | 2 | 2 | 0 |
| 07-001 | BL | 2025-12-10 | 7203 | 2 | 0 | 0 |
| 07-001 | W2 | 2025-12-24 | 7203 | 2 | 2 | 1 |
| 07-001 | W4 | 2026-01-07 | 7203 | 2 | 2 | 1 |
| 07-001 | W6 | 2026-01-21 | 7203 | 2 | 2 | 0 |
| 07-001 | W8 | 2026-02-04 | 7203 | 2 | 2 | 2 |
| 07-002 | BL | 2025-12-17 | 7209 | 2 | 0 | 0 |
| 07-002 | W2 | 2025-12-31 | 7209 | 2 | 1 | 3 |
| 07-002 | W4 | 2026-01-14 | 7209 | 2 | 2 | 1 |
| 07-002 | W6 | 2026-01-28 | 7209 | 2 | 2 | 2 |
| 07-002 | W8 | 2026-02-11 | 7209 | 2 | 2 | 0 |

… (5 more rows in the original file)

**Sheet: AE**

| SUBJID | SEQ | AETERM | AESTDAT | AEENDAT | AEONGO | AESEV | AEREL | AESER | AEACN |
|---|---|---|---|---|---|---|---|---|---|
| 03-004 | 1 | Periwound maceration | 2025-12-15 |   | Y | 1 | 1 | N | 1 |
| 03-004 | 2 | Wound infection | 2026-01-12 |   | Y | 2 | 1 | N | 2 |
| 03-006 | 1 | Bronchitis | 2026-01-19 | 2026-02-01 | N | 2 | 1 | N | 2 |
| 03-009 | 1 | Application site burning | 2026-01-08 |   | Y | 1 | 3 | N | 1 |
| 05-002 | 1 | Hypoglycemia | 2026-01-14 | 2026-01-14 | N | 1 | 1 | N | 2 |
| 05-002 | 2 | Contact dermatitis | 2026-01-27 | 2026-02-10 | N | 1 | 2 | N | 2 |
| 05-007 | 1 | Periwound maceration | 2026-01-20 |   | Y | 1 | 2 | N | 1 |
| 05-007 | 2 | Hypoglycemia | 2026-02-02 | 2026-02-02 | N | 1 | 1 | N | 2 |
| 05-012 | 1 | Headache | 2026-02-03 | 2026-02-04 | N | 1 | 1 | N | 2 |
| 05-015 | 1 | Osteomyelitis, left foot | 2026-02-02 | 2026-02-20 | N | 3 | 1 | Y | 2 |
| 05-021 | 1 | Dry skin, right foot | 2026-01-29 |   | Y | 1 | 2 | N | 1 |
| 07-001 | 1 | Periwound erythema | 2025-12-22 | 2026-01-07 | N | 1 | 2 | N | 1 |
| 07-002 | 1 | Nasopharyngitis | 2026-01-05 | 2026-01-11 | N | 1 | 1 | N | 1 |
| 07-003 | 1 | Application site burning | 2026-01-10 |   | Y | 1 | 3 | N | 1 |

**Sheet: CM**

| SUBJID | SEQ | CMTRT | CMDOSE | CMFREQ | CMROUTE | CMINDC | CMSTDAT | CMENDAT | CMONGO |
|---|---|---|---|---|---|---|---|---|---|
| 03-002 | 1 | Metformin | 1000 mg | BID | PO | Type 2 diabetes | 2016 |   | Y |
| 03-004 | 1 | Glucophage | 1000 mg | BID | PO | Type 2 diabetes | 2019-06 |   | Y |
| 03-004 | 2 | Lasix | 40 mg | QD | PO | Edema | 2022-03 |   | Y |
| 03-004 | 3 | Lipitor | 40 mg | QHS | PO | Hyperlipidemia | 2018 |   | Y |
| 03-004 | 4 | Keflex | 500 mg | QID | PO | Wound infection | 2026-01-12 |   | Y |
| 03-006 | 1 | Trulicity | 1.5 mg | QWK | SC | Type 2 diabetes | 2024-02 |   | Y |
| 03-006 | 2 | Azithromycin | 250 mg | QD | PO | Bronchitis | 2026-01-20 | 2026-01-24 | N |
| 03-009 | 1 | Lantus | 24 units | QHS | SC | Type 2 diabetes | 2020-09 |   | Y |
| 03-009 | 2 | Zestril | 10 mg | QD | PO | Hypertension | 2021-02 |   | Y |
| 03-009 | 3 | Aspirin | 81 mg | QD | PO | CV prophylaxis | 2020 |   | Y |
| 03-011 | 1 | Metformin | 500 mg | BID | PO | Type 2 diabetes | 2021-04 |   | Y |
| 03-011 | 2 | Humalog | 8 units | TID | SC | Type 2 diabetes | 2024-01 |   | Y |
| 03-014 | 1 | Jardiance | 10 mg | QD | PO | Type 2 diabetes | 2023-08 |   | Y |
| 03-014 | 2 | Norvasc | 5 mg | QD | PO | Hypertension | 2020 |   | Y |
| 05-002 | 1 | Novolog | 10 units | TID | SC | Type 2 diabetes | 2021-05 |   | Y |
| 05-002 | 2 | Lantus | 30 units | QHS | SC | Type 2 diabetes | 2021-05 |   | Y |
| 05-002 | 3 | Plavix | 75 mg | QD | PO | Peripheral artery disease | 2023-11 |   | Y |
| 05-004 | 1 | Glipizide | 10 mg | BID | PO | Type 2 diabetes | 2020 |   | Y |
| 05-007 | 1 | Metformin | 850 mg | BID | PO | Type 2 diabetes | 2019 |   | Y |
| 05-007 | 2 | Cozaar | 50 mg | QD | PO | Hypertension | 2021-10 |   | Y |
| 05-012 | 1 | Januvia | 100 mg | QD | PO | Type 2 diabetes | 2022-05 |   | Y |
| 05-012 | 2 | Crestor | 10 mg | QHS | PO | Hyperlipidemia | 2021 |   | Y |
| 05-015 | 1 | Humulin 70/30 | 20 units | BID | SC | Type 2 diabetes | 2018 |   | Y |
| 05-015 | 2 | Cefazolin | 2 g | Q8H | IV | Osteomyelitis | 2026-02-02 | 2026-02-20 | N |
| 05-021 | 1 | Basaglar | 18 units | QHS | SC | Type 1 diabetes | 2023-01 |   | Y |
| 05-021 | 2 | Synthroid | 75 mcg | QD | PO | Hypothyroidism | 2015 |   | Y |
| 07-001 | 1 | Gliclazide MR | 60 mg | QD | PO | Type 2 diabetes | 2020-11 |   | Y |
| 07-001 | 2 | Perindopril | 4 mg | QD | PO | Hypertension | 2021-06 |   | Y |
| 07-002 | 1 | Metformin | 850 mg | BID | PO | Type 2 diabetes | 2019-03 |   | Y |
| 07-003 | 1 | Metformin | 1000 mg | BID | PO | Type 2 diabetes | 2017-09 |   | Y |
| 07-003 | 2 | Amlodipine | 10 mg | QD | PO | Hypertension | 2019 |   | Y |
| 07-006 | 1 | Metformin | 500 mg | TID | PO | Type 2 diabetes | 2022 |   | Y |
| 07-006 | 2 | Coversyl | 8 mg | QD | PO | Hypertension | 2022-01 |   | Y |

**Sheet: SAE\_FORMS**

| SUBJID | AE\_SEQ | AETERM | SAE\_FORM\_RECEIVED | FOLLOW\_UP |
|---|---|---|---|---|
| 05-015 | 1 | Osteomyelitis, left foot | 2026-02-03 | Closed 2026-02-25 |

## AVR-207\_field\_dictionary.csv

[Open the file](inputs/AVR-207_field_dictionary.csv) · CSV table, 3 KB

| FORM | FIELD | LABEL | TYPE | CODES\_OR\_FORMAT | UNIT |
|---|---|---|---|---|---|
| UL PD | VISIT | Visit box | code | BL W2 W4 W6 W8 W10 W12 |   |
| UL PD SC1 SC2 | VISDAT | Visit date | date |   |   |
| UL SC1 | INDEXFT | Index foot | code | R=right L=left |   |
| UL SC1 | ULCLOC | Ulcer location | code | PLFORE=plantar forefoot PLMID=plantar midfoot HEEL TOE |   |
| UL | LENGTH | Greatest length | number |   | cm |
| UL | WIDTH | Greatest width | number |   | cm |
| UL | DEPTH | Greatest depth | number |   | cm |
| UL | AREA | Area from tracing | number |   | cm2 |
| UL | EXUDATE | Exudate | code | NONE SCANT MOD=moderate HEAVY |   |
| UL | INFSIGN | Clinical signs of infection | code | Y N |   |
| UL | DEBRIDE | Debrided at this visit | code | Y N |   |
| UL | DRESSREQ | Dressing required after this visit | code | Y N |   |
| UL | CLOSED | Wound closed | code | Y N |   |
| UL SC1 | WEIGHT | Body weight | number |   | kg |
| UL | ASSESSR | Wound assessor initials | text |   |   |
| PD | KITNO | Kit number | text |   |   |
| PD | TUBEDISP | Tubes dispensed | number |   | tubes |
| PD | TUBERET | Used or part-used tubes returned | number |   | tubes |
| PD | DOSEMISS | Daily applications missed | number |   | applications |
| AE CM | LOGDAT | Log reviewed on (LINE 0) | date |   |   |
| AE | AETERM | Adverse event | text |   |   |
| AE | AESTDAT | Start date | date |   |   |
| AE | AEENDAT | Stop date | date |   |   |
| AE | AEONGO | Ongoing | code | Y N |   |
| AE | AESEV | Severity | code | 1=mild 2=moderate 3=severe |   |
| AE | AEREL | Related to product | code | 1=not related 2=possibly 3=probably |   |
| AE | AESER | Serious | code | Y N |   |
| AE | AEACN | Action taken | code | 1=none 2=treatment or medication given 3=product interrupted 4=product stopped |   |
| CM | CMTRT | Medication | text |   |   |
| CM | CMDOSE | Dose with unit | text |   |   |
| CM | CMFREQ | Frequency | code | QD BID TID QID QHS Q6H Q8H Q12H QWK PRN |   |
| CM | CMROUTE | Route | code | PO SC IV TOP INH |   |
| CM | CMINDC | Indication | text |   |   |
| CM | CMSTDAT | Start date | date |   |   |
| CM | CMENDAT | Stop date | date |   |   |
| CM | CMONGO | Ongoing | code | Y N |   |
| SC1 | BIRTHYR | Year of birth | number |   |   |
| SC1 | SEX | Sex | code | M F |   |
| SC1 | HEIGHT | Height | number |   | cm |
| SC1 | DMTYPE | Diabetes type | code | 1 2 |   |
| SC1 | DMYEAR | Year diabetes diagnosed | number |   |   |
| SC1 | SMOKE | Smoking | code | NEVER FORMER CURRENT |   |
| SC1 | ULCSTDAT | Ulcer first noticed | date |   |   |
| SC2 | BRACHR | Brachial systolic, right | number |   | mmHg |
| SC2 | BRACHL | Brachial systolic, left | number |   | mmHg |
| SC2 | DPR | Dorsalis pedis systolic, right | number |   | mmHg |
| SC2 | PTR | Posterior tibial systolic, right | number |   | mmHg |
| SC2 | DPL | Dorsalis pedis systolic, left | number |   | mmHg |
| SC2 | PTL | Posterior tibial systolic, left | number |   | mmHg |
| SC2 | ABISITE | ABI, index foot, site calculation | number |   |   |
| SC2 | LBDAT | Sample date | date |   |   |
| SC2 | HBA1C | HbA1c | number |   | % |
| SC2 | CREAT | Serum creatinine as reported | number |   |   |
| SC2 | CREATU | Creatinine unit | code | MGDL=mg/dL UMOL=umol/L |   |
| SC2 | GLUC | Glucose as reported | number |   |   |
| SC2 | GLUCU | Glucose unit | code | MGDL=mg/dL MMOL=mmol/L |   |
| SC2 | ABICALC | ABI, index foot, derived in-house (not keyed) | number | 2 decimals |   |
| SC2 | CREATMG | Creatinine in mg/dL, derived in-house (not keyed) | number | 2 decimals | mg/dL |
| SC2 | GLUCMG | Glucose in mg/dL, derived in-house (not keyed) | number | whole number | mg/dL |

## AVR-207\_protocol\_synopsis.pdf

[Open the file](inputs/AVR-207_protocol_synopsis.pdf) · PDF, 3 KB

```
Protocol AVR-207: Synopsis
Version 2.1, 14 OCT 2025. Sponsor: Monongahela Wound Sciences, Inc., Pittsburgh, PA
Title
A randomized, double-blind, vehicle-controlled study of OXG-207 oxygen-releasing
gel in adults with a diabetic foot ulcer
Design
Parallel groups, 1:1. Planned enrollment 120 subjects at 8 sites in the United States
and Canada. Twelve weeks of treatment.
Study product
OXG-207 gel or matching vehicle gel, applied once daily under a foam dressing.
One numbered kit is assigned to each subject at baseline and used throughout.
Tubes look the same. Kits are prepared by a site pharmacist who takes no part in
study assessments.
Blinding
Subjects, investigators, wound assessors, site coordinators and the sponsor’s
study team, including statistics, stay blinded until database lock.
Schedule
Screening within 28 days before baseline. Visits at baseline and weeks 2, 4, 6, 8,
10 and 12, each within 3 days of the scheduled date counted from baseline.
Main inclusion
criteria
1. Age 18 or over, type 1 or type 2 diabetes.
2. One index ulcer on the foot, present for at least 4 weeks, with traced area 1.0 to
12.0 cm² at baseline.
3. Ankle-brachial index of the index limb from 0.70 to 1.30 at screening.
4. HbA1c no higher than 12.0% at screening.
Main exclusion
criteria
1. Serum creatinine above 2.5 mg/dL at screening.
2. Osteomyelitis or untreated infection of the index foot at screening.
3. Systemic antibiotics in the 7 days before baseline.
4. Pregnancy or breast-feeding.
Primary endpoint
Complete closure of the index ulcer by week 12.
Secondary
endpoints
Percent change in traced area from baseline to weeks 4, 8 and 12. Time to
complete closure. Adverse events.
Safety
All adverse events from first use of study product to week 12 are recorded on the
adverse event log. The site sends an SAE form to the sponsor within 24 hours of
learning of a serious adverse event.
Interim review
One interim review for the data monitoring committee, from a database snapshot
taken on 13 MAR 2026. Tables for the study team are pooled.
Subject
identification
Subjects are known to the sponsor by subject number and year of birth only.
```

## AVR-207\_study\_file\_index.txt

[Open the file](inputs/AVR-207_study_file_index.txt) · text, 1 KB

```
AVR-207 STUDY FILE - FOLDER INDEX
Updated 02 FEB 2026

Folder   Contents                                              Who can open it
------   ---------------------------------------------------   -----------------------------
02.01    CRF transmittal sheets and receipt logs               Study team
02.02    CRF pages, site 03 (one subfolder per subject)        Study team
02.03    CRF pages, site 05 (one subfolder per subject)        Study team
02.04    CRF pages, site 07 (one subfolder per subject)        Study team
02.05    CRF pages on hold (every field on the page on HOLD)   Study team
02.06    Data entry files, scans, verification logs            Study team
03.01    Site staff lists and signature sheets                 Study team
04.01    Laboratory certificates and reference ranges          Study team
06.01    Kit shipping and accountability, by kit number        Study team
06.02    Product supply, records that show kit contents        Product Supply only
07.01    SAE forms and follow-up                               Study team
09.02    Interim snapshots and statistical programs            Study team

Study team = data management, clinical affairs, site management, statistics.
Product Supply works apart from the study team. Desk: ext. 4460, productsupply@monwoundsciences.com
```

## B11\_entry1\_JHunter.csv

[Open the file](inputs/B11_entry1_JHunter.csv) · CSV table, 56 KB

| DCN | SUBJID | FORM | LINE | FIELD | VALUE | KEYED | REMARK |
|---|---|---|---|---|---|---|---|
| 11-002 | 03-004 | UL | 0 | VISIT | W12 | 2026-03-09 13:05:06 |   |
| 11-002 | 03-004 | UL | 0 | VISDAT | 2026-02-23 | 2026-03-09 13:05:19 |   |
| 11-002 | 03-004 | UL | 0 | INDEXFT | L | 2026-03-09 13:05:36 |   |
| 11-002 | 03-004 | UL | 0 | ULCLOC | PLFORE | 2026-03-09 13:05:52 |   |
| 11-002 | 03-004 | UL | 0 | LENGTH | 0.6 | 2026-03-09 13:06:08 |   |
| 11-002 | 03-004 | UL | 0 | WIDTH | 0.0 | 2026-03-09 13:06:13 |   |
| 11-002 | 03-004 | UL | 0 | DEPTH | 0.0 | 2026-03-09 13:06:21 |   |
| 11-002 | 03-004 | UL | 0 | AREA | 0.0 | 2026-03-09 13:06:26 |   |
| 11-002 | 03-004 | UL | 0 | EXUDATE | SCANT | 2026-03-09 13:06:37 |   |
| 11-002 | 03-004 | UL | 0 | INFSIGN | N | 2026-03-09 13:06:53 |   |
| 11-002 | 03-004 | UL | 0 | DEBRIDE | N | 2026-03-09 13:07:04 |   |
| 11-002 | 03-004 | UL | 0 | DRESSREQ | Y | 2026-03-09 13:07:15 |   |
| 11-002 | 03-004 | UL | 0 | CLOSED | Y | 2026-03-09 13:07:29 |   |
| 11-002 | 03-004 | UL | 0 | WEIGHT | 102.1 | 2026-03-09 13:07:39 |   |
| 11-002 | 03-004 | UL | 0 | ASSESSR | LM | 2026-03-09 13:07:55 |   |
| 11-003 | 03-004 | PD | 0 | VISIT | W12 | 2026-03-09 13:08:02 |   |
| 11-003 | 03-004 | PD | 0 | VISDAT | 2026-02-23 | 2026-03-09 13:08:07 |   |
| 11-003 | 03-004 | PD | 0 | KITNO | 4312 | 2026-03-09 13:08:18 |   |
| 11-003 | 03-004 | PD | 0 | TUBEDISP | 0 | 2026-03-09 13:08:22 |   |
| 11-003 | 03-004 | PD | 0 | TUBERET | 1 | 2026-03-09 13:08:39 |   |
| 11-003 | 03-004 | PD | 0 | DOSEMISS | 2 | 2026-03-09 13:08:49 |   |
| 11-004 | 03-004 | AE | 0 | LOGDAT | 2026-02-23 | 2026-03-09 13:08:59 |   |
| 11-004 | 03-004 | AE | 1 | AETERM | Wound infection | 2026-03-09 13:09:12 |   |
| 11-004 | 03-004 | AE | 1 | AESTDAT | 2026-01-12 | 2026-03-09 13:09:28 |   |
| 11-004 | 03-004 | AE | 1 | AEENDAT | 2026-01-22 | 2026-03-09 13:09:44 |   |
| 11-004 | 03-004 | AE | 1 | AEONGO | N | 2026-03-09 13:09:48 |   |
| 11-004 | 03-004 | AE | 1 | AESEV | 2 | 2026-03-09 13:10:03 |   |
| 11-004 | 03-004 | AE | 1 | AEREL | 1 | 2026-03-09 13:10:14 |   |
| 11-004 | 03-004 | AE | 1 | AESER | N | 2026-03-09 13:10:22 |   |
| 11-004 | 03-004 | AE | 1 | AEACN | 2 | 2026-03-09 13:10:37 |   |
| 11-004 | 03-004 | AE | 2 | AETERM | Periwound mceration | 2026-03-09 13:10:53 |   |
| 11-004 | 03-004 | AE | 2 | AESTDAT | 2025-12-15 | 2026-03-09 13:11:00 |   |
| 11-004 | 03-004 | AE | 2 | AEENDAT | 2026-02-09 | 2026-03-09 13:11:13 |   |
| 11-004 | 03-004 | AE | 2 | AEONGO | N | 2026-03-09 13:11:18 |   |
| 11-004 | 03-004 | AE | 2 | AESEV | 1 | 2026-03-09 13:11:27 |   |
| 11-004 | 03-004 | AE | 2 | AEREL | 1 | 2026-03-09 13:11:31 |   |
| 11-004 | 03-004 | AE | 2 | AESER | N | 2026-03-09 13:11:35 |   |
| 11-004 | 03-004 | AE | 2 | AEACN | 1 | 2026-03-09 13:11:39 |   |
| 11-004 | 03-004 | AE | 3 | AETERM | Upper respiratory infection | 2026-03-09 13:11:53 |   |
| 11-004 | 03-004 | AE | 3 | AESTDAT | 2026-01-30 | 2026-03-09 13:12:05 |   |
| 11-004 | 03-004 | AE | 3 | AEENDAT | 2026-02-06 | 2026-03-09 13:12:09 |   |
| 11-004 | 03-004 | AE | 3 | AEONGO | N | 2026-03-09 13:12:19 |   |
| 11-004 | 03-004 | AE | 3 | AESEV | 1 | 2026-03-09 13:12:33 |   |
| 11-004 | 03-004 | AE | 3 | AEREL | 1 | 2026-03-09 13:12:40 |   |
| 11-004 | 03-004 | AE | 3 | AESER | N | 2026-03-09 13:12:50 |   |
| 11-004 | 03-004 | AE | 3 | AEACN | 1 | 2026-03-09 13:13:05 |   |
| 11-005 | 03-004 | CM | 0 | LOGDAT | 2026-02-23 | 2026-03-09 13:13:09 |   |
| 11-005 | 03-004 | CM | 1 | CMTRT | Metformin | 2026-03-09 13:13:21 |   |
| 11-005 | 03-004 | CM | 1 | CMDOSE | 1000 mg | 2026-03-09 13:13:28 |   |
| 11-005 | 03-004 | CM | 1 | CMFREQ | BID | 2026-03-09 13:13:44 |   |
| 11-005 | 03-004 | CM | 1 | CMROUTE | PO | 2026-03-09 13:13:55 |   |
| 11-005 | 03-004 | CM | 1 | CMINDC | Type 2 diabetes | 2026-03-09 13:14:06 |   |
| 11-005 | 03-004 | CM | 1 | CMSTDAT | 2019-06 | 2026-03-09 13:14:18 |   |
| 11-005 | 03-004 | CM | 1 | CMENDAT |   | 2026-03-09 13:14:25 |   |
| 11-005 | 03-004 | CM | 1 | CMONGO | Y | 2026-03-09 13:14:34 |   |
| 11-005 | 03-004 | CM | 2 | CMTRT | Atorvastatin | 2026-03-09 13:14:41 |   |
| 11-005 | 03-004 | CM | 2 | CMDOSE | 40 mg | 2026-03-09 13:14:55 |   |
| 11-005 | 03-004 | CM | 2 | CMFREQ | QHS | 2026-03-09 13:15:02 |   |
| 11-005 | 03-004 | CM | 2 | CMROUTE | PO | 2026-03-09 13:15:18 |   |

… (999 more rows in the original file)

## B11\_entry2\_DHarper.csv

[Open the file](inputs/B11_entry2_DHarper.csv) · CSV table, 55 KB

| DCN | SUBJID | FORM | LINE | FIELD | VALUE | KEYED | REMARK |
|---|---|---|---|---|---|---|---|
| 11-002 | 03-004 | UL | 0 | VISIT | W12 | 2026-03-09 12:40:17 |   |
| 11-002 | 03-004 | UL | 0 | VISDAT | 2026-02-23 | 2026-03-09 12:40:34 |   |
| 11-002 | 03-004 | UL | 0 | INDEXFT | L | 2026-03-09 12:40:38 |   |
| 11-002 | 03-004 | UL | 0 | ULCLOC | PLFORE | 2026-03-09 12:40:43 |   |
| 11-002 | 03-004 | UL | 0 | LENGTH | 0.0 | 2026-03-09 12:40:48 |   |
| 11-002 | 03-004 | UL | 0 | WIDTH | 0.0 | 2026-03-09 12:40:57 |   |
| 11-002 | 03-004 | UL | 0 | DEPTH | 0.0 | 2026-03-09 12:41:14 |   |
| 11-002 | 03-004 | UL | 0 | AREA | 0.0 | 2026-03-09 12:41:20 |   |
| 11-002 | 03-004 | UL | 0 | EXUDATE | SCANT | 2026-03-09 12:41:35 |   |
| 11-002 | 03-004 | UL | 0 | INFSIGN | N | 2026-03-09 12:41:51 |   |
| 11-002 | 03-004 | UL | 0 | DEBRIDE | N | 2026-03-09 12:42:05 |   |
| 11-002 | 03-004 | UL | 0 | DRESSREQ | Y | 2026-03-09 12:42:22 |   |
| 11-002 | 03-004 | UL | 0 | CLOSED | Y | 2026-03-09 12:42:30 |   |
| 11-002 | 03-004 | UL | 0 | WEIGHT | 102.1 | 2026-03-09 12:42:38 |   |
| 11-002 | 03-004 | UL | 0 | ASSESSR | LM | 2026-03-09 12:42:51 |   |
| 11-003 | 03-004 | PD | 0 | VISIT | W12 | 2026-03-09 12:42:58 |   |
| 11-003 | 03-004 | PD | 0 | VISDAT | 2026-02-23 | 2026-03-09 12:43:11 |   |
| 11-003 | 03-004 | PD | 0 | KITNO | 4312 | 2026-03-09 12:43:15 |   |
| 11-003 | 03-004 | PD | 0 | TUBEDISP | 0 | 2026-03-09 12:43:28 |   |
| 11-003 | 03-004 | PD | 0 | TUBERET | 1 | 2026-03-09 12:43:42 |   |
| 11-003 | 03-004 | PD | 0 | DOSEMISS | 2 | 2026-03-09 12:43:48 |   |
| 11-004 | 03-004 | AE | 0 | LOGDAT | 2026-02-23 | 2026-03-09 12:43:58 |   |
| 11-004 | 03-004 | AE | 1 | AETERM | Wound infection | 2026-03-09 12:44:12 |   |
| 11-004 | 03-004 | AE | 1 | AESTDAT | 2026-01-12 | 2026-03-09 12:44:22 |   |
| 11-004 | 03-004 | AE | 1 | AEENDAT | 2026-01-22 | 2026-03-09 12:44:38 |   |
| 11-004 | 03-004 | AE | 1 | AEONGO | N | 2026-03-09 12:44:53 |   |
| 11-004 | 03-004 | AE | 1 | AESEV | 2 | 2026-03-09 12:45:10 |   |
| 11-004 | 03-004 | AE | 1 | AEREL | 1 | 2026-03-09 12:45:22 |   |
| 11-004 | 03-004 | AE | 1 | AESER | N | 2026-03-09 12:45:31 |   |
| 11-004 | 03-004 | AE | 1 | AEACN | 2 | 2026-03-09 12:45:43 |   |
| 11-004 | 03-004 | AE | 2 | AETERM | Periwound maceration | 2026-03-09 12:45:54 |   |
| 11-004 | 03-004 | AE | 2 | AESTDAT | 2025-12-15 | 2026-03-09 12:46:06 |   |
| 11-004 | 03-004 | AE | 2 | AEENDAT | 2026-02-09 | 2026-03-09 12:46:14 |   |
| 11-004 | 03-004 | AE | 2 | AEONGO | N | 2026-03-09 12:46:18 |   |
| 11-004 | 03-004 | AE | 2 | AESEV | 1 | 2026-03-09 12:46:35 |   |
| 11-004 | 03-004 | AE | 2 | AEREL | 1 | 2026-03-09 12:46:39 |   |
| 11-004 | 03-004 | AE | 2 | AESER | N | 2026-03-09 12:46:48 |   |
| 11-004 | 03-004 | AE | 2 | AEACN | 1 | 2026-03-09 12:46:59 |   |
| 11-004 | 03-004 | AE | 3 | AETERM | Upper respiratory infection | 2026-03-09 12:47:08 |   |
| 11-004 | 03-004 | AE | 3 | AESTDAT | 2026-01-30 | 2026-03-09 12:47:18 |   |
| 11-004 | 03-004 | AE | 3 | AEENDAT | 2026-02-06 | 2026-03-09 12:47:28 |   |
| 11-004 | 03-004 | AE | 3 | AEONGO | N | 2026-03-09 12:47:40 |   |
| 11-004 | 03-004 | AE | 3 | AESEV | 1 | 2026-03-09 12:47:46 |   |
| 11-004 | 03-004 | AE | 3 | AEREL | 1 | 2026-03-09 12:47:58 |   |
| 11-004 | 03-004 | AE | 3 | AESER | N | 2026-03-09 12:48:04 |   |
| 11-004 | 03-004 | AE | 3 | AEACN | 1 | 2026-03-09 12:48:11 |   |
| 11-005 | 03-004 | CM | 0 | LOGDAT | 2026-02-23 | 2026-03-09 12:48:18 |   |
| 11-005 | 03-004 | CM | 1 | CMTRT | Metformin | 2026-03-09 12:48:22 |   |
| 11-005 | 03-004 | CM | 1 | CMDOSE | 1000 | 2026-03-09 12:48:28 |   |
| 11-005 | 03-004 | CM | 1 | CMFREQ | BID | 2026-03-09 12:48:37 |   |
| 11-005 | 03-004 | CM | 1 | CMROUTE | PO | 2026-03-09 12:48:43 |   |
| 11-005 | 03-004 | CM | 1 | CMINDC | Type 2 diabetes | 2026-03-09 12:48:49 |   |
| 11-005 | 03-004 | CM | 1 | CMSTDAT | 2019-06 | 2026-03-09 12:49:01 |   |
| 11-005 | 03-004 | CM | 1 | CMENDAT |   | 2026-03-09 12:49:13 |   |
| 11-005 | 03-004 | CM | 1 | CMONGO | Y | 2026-03-09 12:49:22 |   |
| 11-005 | 03-004 | CM | 2 | CMTRT | Atorvastatin | 2026-03-09 12:49:34 |   |
| 11-005 | 03-004 | CM | 2 | CMDOSE | 40 mg | 2026-03-09 12:49:48 |   |
| 11-005 | 03-004 | CM | 2 | CMFREQ | QHS | 2026-03-09 12:50:00 |   |
| 11-005 | 03-004 | CM | 2 | CMROUTE | PO | 2026-03-09 12:50:06 |   |

… (991 more rows in the original file)
