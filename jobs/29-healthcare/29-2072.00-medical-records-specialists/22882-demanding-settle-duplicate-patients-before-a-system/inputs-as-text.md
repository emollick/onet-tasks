# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HIM-214\_duplicate\_and\_mixed\_records.docx

[Open the file](inputs/HIM-214_duplicate_and_mixed_records.docx) · Word document, 39 KB

#### 1. Terms

- Duplicate: one person with more than one active medical record number (MRN).

- Mixed record: one MRN that holds visits or details of two or more people.

- Set: all the MRNs that belong to one person. Two, or more than two. A set is decided as a whole.

#### 2. Same person

MRNs may be merged when all of these hold.

- The names agree, allowing for spelling, order, short forms and documented changes.

- The birth dates agree. A difference that is plainly a keying error is allowed if a number issued to the patient (SSN, payer or government ID) also agrees.

- At least one more thing ties them: the patient's SSN4; a payer or government ID issued to the patient; the patient's own phone and address, both; or a registration comment or change-log entry that connects the two MRNs. For patients under 18, phone and address belong to the household and do not count.

- Nothing in either chart rules it out. Read the visits and clinical summary as well as the registration screen.

A placeholder registration, such as an unidentified arrival or a newborn, is judged on who the patient turned out to be, not on the placeholder name and birth date.

#### 3. Different people

Calling two MRNs different also takes evidence: two identity documents that disagree, different numbers issued to each, being in two places at once, or clinical facts that cannot belong to one person. A blank field is not evidence. Neither is a difference with a good explanation.

#### 4. Hold

If neither section 2 nor section 3 is met, hold. Say what would settle it and who should get it. A wrong merge is worse than a late one.

#### 5. Which MRN stays

Use the first rule that applies.

1.  An MRN with a transfusion service history stays. The blood bank system does not accept merge messages, so that MRN can never be the one retired. If two MRNs in the set have a history, do not load the set. It waits for the Transfusion Service.

2.  A hospital-series MRN stays over a Tremont MRN.

3.  The MRN issued first stays.

#### 6. Which details are kept

Name, birth date and sex come from the MRN in the set with the most recent government-issued identity document (driver license, state ID, IDNYC, passport; for a child, birth certificate). An insurance card is not an identity document. If nobody in the set has shown one, keep the details on the MRN that stays. Keep the patient's SSN4 from whichever MRN has it.

#### 7. Mixed records

Nothing is merged into or out of a mixed record until each visit has been put back with the person it belongs to. List the visits by encounter number, under each person. If one of them has another MRN, name it.

#### 8. Decision codes

| Code       | Use                                                                 |
|------------|---------------------------------------------------------------------|
| MERGE      | Same person, can be loaded                                          |
| MERGE-WAIT | Same person, but something stops the load. Say what                 |
| DIFFERENT  | Different people                                                    |
| HOLD       | Not enough to decide, or not ours to decide                         |
| MIXED      | An MRN in the pair is a mixed record that has to be separated first |
| CLOSED     | Nothing to do: already merged, or a test registration               |

#### 9. Duplicate rate

Surplus MRNs divided by active MRNs. A surplus MRN is one that has been confirmed as the same person as another and would be retired, whether or not it has been loaded yet: a set of three has two. Leave out retired MRNs and test registrations from both figures. Holds and mixed records do not count until they are settled.

#### 10. Who decides what is not ours

- Transfusion Service: Austin Bryant, supervisor

- Privacy Office: George Jordan, privacy officer

- Patient Access (registration desks, calls to patients, open accounts): Tammy Bailey, director

- Interfaces (load file, rejects): Sven Mills

- Anything clinical: the treating provider, through HIM

## clinical\_summary.csv

[Open the file](inputs/clinical_summary.csv) · CSV table, 73 KB

| MRN | ABO\_RH | ABO\_DATE | BB\_HX | ALLERGIES | HIGH\_RISK\_MEDS | HEIGHT\_CM |
|---|---|---|---|---|---|---|
| 2010163 |   |   | N | NKDA |   | 169 |
| 2010262 | O POS | 2025-08-14 | N | SULFA - RASH |   | 158 |
| 2010388 |   |   | N | SHELLFISH - HIVES |   | 172 |
| 2010521 | B POS | 2026-10-07 | N | SEASONAL POLLEN |   | 168 |
| 2010618 |   |   | N | NKDA |   | 168 |
| 2010776 | A POS | 2026-09-14 | Y | NKDA |   | 172 |
| 2010922 |   |   | N | NKDA |   | 145 |
| 2010984 |   |   | N | NKDA |   | 153 |
| 2011004 |   |   | N | NKDA |   | 177 |
| 2011137 | A POS | 2024-06-24 | N | IBUPROFEN - GI UPSET |   | 160 |
| 2011278 |   |   | N | NKDA |   | 156 |
| 2011495 |   |   | N | SULFA - RASH |   | 187 |
| 2011588 |   |   | N | NKDA | WARFARIN | 158 |
| 2011687 | A POS | 2024-08-24 | Y | NKDA |   | 186 |
| 2011753 |   |   | N | NKDA |   | 158 |
| 2011880 |   |   | N | NKDA |   | 152 |
| 2011923 | A POS | 2025-04-30 | N | NKDA |   | 148 |
| 2012016 |   |   | N | IODINATED CONTRAST - ANAPHYLAXIS |   | 159 |
| 2012037 | O POS | 2019-02-07 | N | SULFA - RASH |   | 160 |
| 2012082 |   |   | N | SEASONAL POLLEN |   | 155 |
| 2012117 | A POS | 2016-12-17 | N | NKDA |   | 167 |
| 2012176 |   |   | N | NKDA |   | 167 |
| 2012249 |   |   | N | NKDA |   | 183 |
| 2012405 | B POS | 2020-07-18 | N | NKDA |   | 179 |
| 2012483 |   |   | N | NKDA |   | 166 |
| 2012502 |   |   | N | NKDA |   | 175 |
| 2012618 | O POS | 2016-03-28 | N | NKDA |   | 160 |
| 2012848 | A POS | 2019-09-23 | N | NKDA |   | 163 |
| 2013075 |   |   | N | NKDA |   | 160 |
| 2013200 | AB POS | 2024-01-16 | Y | LISINOPRIL - COUGH |   | 171 |
| 2013383 |   |   | N | IBUPROFEN - GI UPSET |   | 168 |
| 2013491 |   |   | N | IBUPROFEN - GI UPSET |   | 163 |
| 2013598 |   |   | N | NKDA |   | 164 |
| 2013668 |   |   | N | NKDA |   | 163 |
| 2013863 |   |   | N | NKDA |   | 169 |
| 2014056 |   |   | N | NKDA |   | 153 |
| 2014099 |   |   | N | NKDA |   | 167 |
| 2014143 | B POS | 2025-03-13 | Y | NKDA |   | 171 |
| 2014186 | O POS | 2020-03-02 | Y | NKDA |   | 187 |
| 2014258 |   |   | N | SULFA - RASH |   | 160 |
| 2014449 | A POS | 2026-10-10 | Y | NKDA |   | 163 |
| 2014613 |   |   | N | NKDA |   | 157 |
| 2014708 |   |   | N | SULFA - RASH |   | 171 |
| 2014894 |   |   | N | NKDA |   | 190 |
| 2015021 |   |   | N | SEASONAL POLLEN |   | 182 |
| 2015056 | O POS | 2023-01-21 | Y | NKDA |   | 161 |
| 2015256 | O POS | 2016-10-28 | Y | CODEINE - NAUSEA |   | 152 |
| 2015456 | O POS | 2023-04-08 | Y | NKDA | WARFARIN | 168 |
| 2015542 | A POS | 2018-06-16 | N | NKDA |   | 164 |
| 2015715 |   |   | N | NKDA |   | 162 |
| 2015808 |   |   | N | NKDA | WARFARIN | 172 |
| 2015959 |   |   | N | NKDA |   | 169 |
| 2016188 | O POS | 2022-06-26 | N | SEASONAL POLLEN |   | 165 |
| 2016339 |   |   | N | SEASONAL POLLEN |   | 150 |
| 2016700 | O POS | 2016-06-28 | Y | NKDA |   | 176 |
| 2016899 |   |   | N | NKDA |   | 162 |
| 2016918 |   |   | N | NKDA |   | 169 |
| 2016987 |   |   | N | NKDA |   | 157 |
| 2017052 | O POS | 2021-10-14 | N | NKDA |   | 157 |

… (2,438 more rows in the original file)

## coverage.csv

[Open the file](inputs/coverage.csv) · CSV table, 136 KB

| MRN | PAYER | PLAN | MEMBER\_ID | REL | EFF | TERM |
|---|---|---|---|---|---|---|
| 2010163 | MEDICARE | PART A/B | 7CK9T92HP18 | SELF | 2020-01-01 |   |
| 2010262 | AETNA | OPEN ACCESS | W790737280 | SELF | 2019-03-06 |   |
| 2010388 | MEDICARE | PART A/B | 4T64G51MF20 | SELF | 2020-01-01 |   |
| 2010521 | CIGNA | OAP | U852612768 | SELF | 2022-02-16 |   |
| 2010618 | MEDICARE | PART A/B | 3MU3P63DF99 | SELF | 2020-01-01 |   |
| 2010776 | MEDICAID MC - METROPLUS | MA | HX84925R | SELF | 2017-03-15 |   |
| 2010922 | NYS MEDICAID | MA | ZC94638K | SELF | 2019-10-27 |   |
| 2010984 | MEDICARE | PART A/B | 9N46KG6RQ85 | SELF | 2020-01-01 |   |
| 2011004 | MEDICAID MC - FIDELIS | MA | WZ80663H | SELF | 2018-06-11 |   |
| 2011137 | MEDICAID MC - FIDELIS | MA | CU87522H | SELF | 2022-05-14 |   |
| 2011278 | NYS MEDICAID | MA | UN85998K | SELF | 2019-07-20 |   |
| 2011495 | NYS MEDICAID | MA | ND62150L | SELF | 2020-11-11 |   |
| 2011588 | MEDICARE | PART A/B | 8UU7DA2VE56 | SELF | 2020-01-01 |   |
| 2011687 | UNITEDHEALTHCARE | CHOICE PLUS | 9396327136 | SELF | 2016-09-21 |   |
| 2011753 | EMPIRE BCBS | PPO | YLD380111077 | SELF | 2016-03-18 |   |
| 2011923 | AETNA | OPEN ACCESS | W508713889 | SELF | 2018-09-28 |   |
| 2012016 | CIGNA | OAP | U65103276 | SELF | 2020-10-14 |   |
| 2012037 | MEDICARE | PART A/B | 2RV3F36KM96 | SELF | 2025-10-01 |   |
| 2012082 | MEDICAID MC - HEALTHFIRST | MA | WM46937H | SELF | 2021-01-13 |   |
| 2012117 | CIGNA | OAP | U345017867 | SELF | 2016-05-22 |   |
| 2012176 | EMPIRE BCBS | PPO | YLD134005703 | SELF | 2017-11-23 |   |
| 2012249 | CIGNA | OAP | U315065675 | SELF | 2017-04-02 |   |
| 2012405 | MEDICARE | PART A/B | 4DP5TY3CU73 | SELF | 2026-05-01 |   |
| 2012483 | MEDICARE | PART A/B | 5DN6JG9HW56 | SELF | 2020-01-01 |   |
| 2012502 | MEDICARE | PART A/B | 1D74H14RT06 | SELF | 2022-06-01 |   |
| 2012618 | MEDICAID MC - METROPLUS | MA | HG98712P | SELF | 2017-01-27 |   |
| 2012848 | 1199SEIU NBF | SELF-INS | 865056550 | SELF | 2017-12-25 |   |
| 2013075 | MEDICARE | PART A/B | 9KQ0W02EC42 | SELF | 2020-01-01 |   |
| 2013200 | MEDICARE | PART A/B | 7F50DF5UM14 | SELF | 2020-01-01 |   |
| 2013383 | EMPIRE BCBS | PPO | YLD80386217 | SELF | 2018-10-19 |   |
| 2013491 | CIGNA | OAP | U109543475 | SELF | 2020-12-31 |   |
| 2013598 | NYS MEDICAID | MA | PF18098S | SELF | 2016-01-30 |   |
| 2013668 | MEDICAID MC - METROPLUS | MA | BA55681F | SELF | 2021-07-24 |   |
| 2013863 | 1199SEIU NBF | SELF-INS | 449828068 | SELF | 2021-08-31 |   |
| 2014056 | MEDICAID MC - FIDELIS | MA | EF71316H | SELF | 2021-08-03 |   |
| 2014099 | MEDICARE | PART A/B | 7FM9GD6XX91 | SELF | 2020-01-01 |   |
| 2014143 | MEDICARE | PART A/B | 8C55EV4WW99 | SELF | 2020-01-01 |   |
| 2014186 | EMPIRE BCBS | PPO | YLD629967877 | SELF | 2016-01-23 |   |
| 2014258 | AETNA | OPEN ACCESS | W286256963 | SELF | 2017-12-25 |   |
| 2014449 | MEDICAID MC - METROPLUS | MA | WW23359K | SELF | 2020-07-15 |   |
| 2014613 | MEDICARE | PART A/B | 5FD2T24PH80 | SELF | 2020-01-01 |   |
| 2014708 | MEDICAID MC - METROPLUS | MA | NG61831V | SELF | 2022-02-25 |   |
| 2014894 | AETNA | OPEN ACCESS | W213173521 | SELF | 2018-10-09 |   |
| 2015021 | MEDICAID MC - METROPLUS | MA | VY30853P | SELF | 2021-07-23 |   |
| 2015056 | UNITEDHEALTHCARE | CHOICE PLUS | 9954422098 | SELF | 2016-08-01 |   |
| 2015256 | MEDICARE | PART A/B | 5WD5WK4NV55 | SELF | 2020-01-01 |   |
| 2015456 | MEDICARE | PART A/B | 7JQ6NV5CR12 | SELF | 2026-09-01 |   |
| 2015542 | NYS MEDICAID | MA | FE48783C | SELF | 2017-05-27 |   |
| 2015715 | MEDICAID MC - FIDELIS | MA | CX52104B | SELF | 2022-03-03 |   |
| 2015808 | MEDICARE | PART A/B | 7PK0KT3GC39 | SELF | 2020-01-01 |   |
| 2015959 | MEDICARE | PART A/B | 8DQ8F32YY08 | SELF | 2020-01-01 |   |
| 2016188 | AETNA | OPEN ACCESS | W590261104 | SELF | 2017-04-23 |   |
| 2016339 | MEDICAID MC - METROPLUS | MA | EE35810J | SELF | 2017-03-05 |   |
| 2016700 | EMPIRE BCBS | PPO | YLD840266157 | SELF | 2020-12-13 |   |
| 2016899 | MEDICAID MC - METROPLUS | MA | SY70742W | SELF | 2016-10-19 |   |
| 2016918 | NYS MEDICAID | MA | NS74767F | SELF | 2018-07-21 |   |
| 2016987 | AETNA | OPEN ACCESS | W248919730 | SELF | 2018-03-05 |   |
| 2017052 | MEDICARE | PART A/B | 7WU6G83DM18 | SELF | 2020-01-01 |   |
| 2017142 | MEDICAID MC - METROPLUS | MA | FB22665J | SELF | 2019-07-31 |   |

… (2,385 more rows in the original file)

## demographic\_change\_log.csv

[Open the file](inputs/demographic_change_log.csv) · CSV table, 67 KB

| CHANGED\_AT | MRN | USER | SITE | FIELD | OLD\_VALUE | NEW\_VALUE |
|---|---|---|---|---|---|---|
| 2016-02-06 15:33 | 2318064 | cquinn | WSQ | PHONE | 347-555-5831 | 646-555-1805 |
| 2016-03-02 12:36 | 2018021 | jlugo | EBH | ADDRESS | 2078 Westchester Ave | 2455 Randall Ave |
| 2016-03-27 08:03 | 7036872 | kreyes | TRE | PHONE | 917-555-8698 | 917-555-8380 |
| 2016-04-15 14:01 | 2819878 | cquinn | PKC | DOB | 1953-07-10 | 1953-07-20 |
| 2016-04-18 11:16 | 7017281 | cquinn | TRE | MIDDLE |   | M |
| 2016-04-27 08:08 | 7032754 | jlugo | TRE | PHONE | 718-555-1623 | 347-555-9675 |
| 2016-05-27 13:33 | 2621524 | kreyes | CAS | PHONE | 347-555-3414 | 718-555-5947 |
| 2016-06-02 16:06 | 2025632 | cquinn | EBH | SSN4 | 9999 | 6968 |
| 2016-06-10 14:38 | 7042534 | cquinn | TRE | DOB | 1988-06-01 | 1989-06-01 |
| 2016-06-12 13:57 | 7015037 | mfofanah | TRE | DOB | 1985-10-15 | 1985-10-05 |
| 2016-06-16 12:21 | 2020975 | sbrown | EBH | ADDRESS | 896 Randall Ave | 1160 Castle Hill Ave |
| 2016-06-20 09:26 | 7019206 | jlugo | TRE | PAYER ID | HF96324U | MP64449Q |
| 2016-07-05 09:11 | 7030971 | hsantana | TRE | ADDRESS | 1211 Hutchinson River Pkwy | 836 Boston Rd |
| 2016-07-16 11:04 | 2322005 | tadams | WSQ | PAYER ID | ZC10127J | ZW69282Z |
| 2016-07-21 10:53 | 2311818 | sbrown | WSQ | ADDRESS | 2553 Story Ave | 1281 Randall Ave |
| 2016-07-21 11:35 | 7015574 | rpatel | TRE | PHONE | 718-555-2481 | 646-555-8882 |
| 2016-07-22 17:19 | 2324678 | cquinn | WSQ | ADDRESS | 2333 Layton Ave | 2218 Hermany Ave |
| 2016-08-10 14:17 | 2621374 | dwhite | CAS | PHONE | 347-555-5361 | 917-555-1554 |
| 2016-08-15 11:35 | 2623186 | hsantana | CAS | ADDRESS | 1285 Pelham Pkwy S | 1770 Soundview Ave |
| 2016-10-17 14:05 | 7028846 | hsantana | TRE | ADDRESS | 2315 Bruckner Blvd | 2470 White Plains Rd |
| 2016-10-19 17:31 | 2610452 | hsantana | CAS | PAYER ID | YB31064K | LL78701A |
| 2016-10-27 12:28 | 7035289 | mfofanah | TRE | ADDRESS | 2040 Westchester Ave | 3135 Lafayette Ave |
| 2016-11-06 15:53 | 2812459 | mfofanah | PKC | PHONE | 917-555-8663 | 718-555-7831 |
| 2016-11-26 16:27 | 2322005 | cquinn | WSQ | SSN4 | 9999 | 8450 |
| 2017-01-08 09:32 | 7045536 | rpatel | TRE | PHONE | 718-555-8933 | 646-555-8143 |
| 2017-01-10 15:55 | 7041875 | sbrown | TRE | PHONE | 347-555-6057 | 929-555-2538 |
| 2017-01-19 08:06 | 7039922 | cquinn | TRE | LAST | CALDRON | CALDERON |
| 2017-01-30 16:49 | 2030358 | hsantana | EBH | ADDRESS | 2639 Unionport Rd | 2060 E Tremont Ave |
| 2017-02-02 16:59 | 2041474 | tadams | EBH | PHONE | 917-555-4593 | 929-555-3190 |
| 2017-02-08 14:23 | 2819878 | tadams | PKC | ADDRESS | 1635 Eastchester Rd | 1175 Buhre Ave |
| 2017-02-21 12:15 | 7024132 | kreyes | TRE | PAYER ID | WY75152F | U271309696 |
| 2017-03-04 13:43 | 2315470 | jlugo | WSQ | SSN4 | 9999 | 8980 |
| 2017-03-08 12:05 | 2613351 | mfofanah | CAS | PAYER ID | TK55004D | 295528207 |
| 2017-03-22 08:18 | 7044407 | jlugo | TRE | LAST | ROBERTS | BENNETT |
| 2017-03-22 08:18 | 7044407 | jlugo | TRE | ADDRESS | 1202 Zerega Ave | 1226 Boston Rd |
| 2017-03-22 08:18 | 7044407 | jlugo | TRE | PHONE | 718-555-9142 | 646-555-1583 |
| 2017-03-28 11:01 | 7045442 | rpatel | TRE | FIRST | BEATIRZ | BEATRIZ |
| 2017-04-17 15:31 | 2612163 | sbrown | CAS | LAST | DOUGLS | DOUGLAS |
| 2017-05-06 13:24 | 7041875 | mfofanah | TRE | MIDDLE |   | M |
| 2017-05-09 08:26 | 2811395 | tadams | PKC | LAST | HOARD | HOWARD |
| 2017-05-09 15:36 | 7028904 | cquinn | TRE | PAYER ID | CL26404H | HB33858Y |
| 2017-05-20 18:44 | 2624334 | tadams | CAS | FIRST | FATMIA | FATIMA |
| 2017-05-27 18:47 | 2816204 | hsantana | PKC | PHONE | 718-555-7876 | 917-555-4131 |
| 2017-06-21 09:20 | 2626060 | hsantana | CAS | PHONE | 347-555-1403 | 646-555-2812 |
| 2017-06-29 14:57 | 2032929 | sbrown | EBH | ADDRESS | 1790 White Plains Rd | 3207 Hutchinson River Pkwy |
| 2017-07-05 09:59 | 2017052 | mfofanah | EBH | ADDRESS | 1242 Layton Ave | 1275 Purdy St |
| 2017-07-20 09:37 | 7036872 | mfofanah | TRE | ADDRESS | 2995 E Tremont Ave | 1246 Pelham Pkwy S |
| 2017-08-13 18:55 | 7046528 | mfofanah | TRE | MIDDLE |   | J |
| 2017-09-05 12:09 | 7041166 | mfofanah | TRE | PHONE | 347-555-7076 | 646-555-7108 |
| 2017-09-07 17:41 | 7020689 | jlugo | TRE | SSN4 | 9999 | 0283 |
| 2017-09-21 09:11 | 2829632 | tadams | PKC | PHONE | 917-555-9699 | 917-555-8419 |
| 2017-09-24 14:14 | 2312283 | mfofanah | WSQ | ADDRESS | 2015 Allerton Ave | 2828 E Tremont Ave |
| 2017-10-14 09:01 | 2317018 | mfofanah | WSQ | PHONE | 646-555-5968 | 347-555-3064 |
| 2017-10-14 16:00 | 7026338 | dwhite | TRE | PAYER ID | JE91756K | DT38122G |
| 2017-10-14 18:36 | 7049193 | tadams | TRE | PHONE | 646-555-1555 | 646-555-1457 |
| 2017-10-25 18:01 | 2022510 | kreyes | EBH | ADDRESS | 887 Allerton Ave | 1036 White Plains Rd |
| 2017-11-14 15:21 | 7028413 | cquinn | TRE | FIRST | CECLIIA | CECILIA |
| 2017-12-03 12:45 | 2045928 | dwhite | EBH | PHONE | 917-555-9153 | 917-555-9145 |
| 2017-12-12 13:39 | 2034612 | tadams | EBH | PAYER ID | UB45549V | 969947361 |

… (937 more rows in the original file)

## duplicate\_queue\_20261110.xlsx

[Open the file](inputs/duplicate_queue_20261110.xlsx) · Excel workbook, 16 KB

**Sheet: Queue**

| TASK | SCORE | FLAGGED\_ON | MATCHED\_ON | MRN\_A | NAME\_A | DOB\_A | MRN\_B | NAME\_B | DOB\_B | DECISION | REASON |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DQ-2601 | 99 | 2026-08-03 | NAME\~ DOB SSN4 PHONE ADDR | 2823094 | ROJAS, MIRELA | 1987-09-22 | 2635402 | RJAS, MIRELA | 1987-09-22 |   |   |
| DQ-2602 | 99 | 2025-11-06 | NAME\~ DOB SSN4 PHONE ADDR | 2834536 | RICHARDSON, TERRENCE | 1970-11-20 | 7024366 | RICHARDSON, TERENCE | 1970-11-20 |   |   |
| DQ-2603 | 99 | 2026-02-23 | NAME DOB SSN4 PHONE ADDR PAYER ID | 2638445 | HOLLOWAY, DENISE | 1979-10-03 | 2038643 | HOLLOWAY, DENISE | 1979-10-03 |   |   |
| DQ-2604 | 99 | 2026-08-30 | NAME\~ DOB SSN4 PHONE ADDR | 2040588 | CAMPBELL, DESMOND | 1956-05-28 | 2841359 | CAMPBEL, DESMOND | 1956-05-28 |   |   |
| DQ-2605 | 98 | 2026-10-30 | NAME\~ DOB SSN4 PHONE ADDR | 2092315 | HOSSEIN, FARZANA | 1986-12-11 | 7018079 | HOSSAIN, FARZANA | 1986-12-11 |   |   |
| DQ-2606 | 97 | 2025-02-27 | NAME DOB SSN4 PHONE ADDR PAYER ID | 2054260 | VEGA, CARMEN | 1991-07-14 | 2640658 | VEGA, CARMEN | 1991-07-14 |   |   |
| DQ-2607 | 97 | 2026-02-27 | NAME\~ DOB SSN4 PHONE ADDR | 2062002 | CORDERO, JAIME | 1964-06-23 | 2023484 | CORDERO, JAMES | 1964-06-23 |   |   |
| DQ-2608 | 96 | 2025-11-28 | NAME\~ DOB SSN4 PHONE ADDR | 2640146 | KRASNIQI, ARTA | 1994-08-07 | 2011880 | KRASNICI, ARTA | 1994-08-07 |   |   |
| DQ-2609 | 96 | 2026-06-14 | NAME\~ DOB SSN4 PHONE ADDR | 2036947 | COLON, DAMARIS L | 1982-02-23 | 2056460 | COLON, DAMARIS | 1982-02-23 |   |   |
| DQ-2610 | 95 | 2024-11-17 | NAME\~ DOB PHONE ADDR | 2347602 | ROSARIO, JAYLEN | 2024-02-18 | 2347530 | ROSARIO, JAYDEN | 2024-02-18 |   |   |
| DQ-2611 | 93 | 2025-12-26 | NAME\~ DOB PHONE ADDR | 2081808 | ROSARIO, BABY BOY B | 2024-02-18 | 2081636 | ROSARIO, BABY BOY A | 2024-02-18 |   |   |
| DQ-2612 | 91 | 2025-05-09 | NAME DOB\~ SSN4 PHONE ADDR | 2617032 | DOUGLAS, MARTA | 1968-04-17 | 7042116 | DOUGLAS, MARTA | 1968-04-27 |   |   |
| DQ-2613 | 91 | 2025-04-16 | NAME DOB SSN4 PHONE | 2030512 | RAHMAN, MOHAMMED | 1978-01-01 | 2846163 | RAHMAN, MOHAMMED | 1978-01-01 |   |   |
| DQ-2614 | 91 | 2025-03-26 | NAME\~ DOB SSN4 ADDR PAYER ID | 7034436 | HIGHTOWER, LEROI | 1953-03-30 | 2066998 | HIGHTOWER, LEROY | 1953-03-30 |   |   |
| DQ-2615 | 90 | 2025-03-13 | NAME\~ DOB SSN4 PHONE ADDR | 2041524 | OKEKE, IFEOMA | 1985-10-24 | 2337948 | OKEKE, IFY | 1985-10-24 |   |   |
| DQ-2616 | 90 | 2024-11-05 | NAME DOB PHONE ADDR | 2830113 | WALKER, JAMES | 1969-05-20 | 2633481 | WALKER, JAMES | 1969-05-20 |   |   |
| DQ-2617 | 90 | 2025-06-06 | NAME\~ DOB SSN4 PHONE ADDR PAYER ID | 2038057 | BATISTA, JOHANNA | 1986-11-05 | 2634726 | BATISTA NUNEZ, JOHANNA | 1986-11-05 |   |   |
| DQ-2618 | 90 | 2025-04-22 | NAME\~ DOB SSN4 PHONE ADDR | 2061064 | ZZTEST, LAB | 1980-01-01 | 2061128 | ZZTEST, LABTWO | 1980-01-01 |   |   |
| DQ-2619 | 89 | 2025-08-27 | NAME\~ DOB SSN4 PHONE ADDR | 2828223 | BAPTISTE, JEAN-ROBERT | 1961-07-27 | 2637096 | JEAN-BAPTISTE, ROBERT | 1961-07-27 |   |   |
| DQ-2620 | 89 | 2025-05-26 | NAME\~ DOB SSN4 PHONE ADDR | 2822338 | BELLO, FEMI | 1976-04-25 | 7058062 | BELLO, OLUFEMI | 1976-04-25 |   |   |
| DQ-2621 | 89 | 2025-05-09 | NAME\~ DOB SSN4 PHONE ADDR | 2060842 | ZZTEST, ADT | 1980-01-01 | 2061045 | ZZTEST, ADTONE | 1980-01-01 |   |   |
| DQ-2622 | 88 | 2025-12-01 | NAME PRIOR DOB PRIOR SSN4 PRIOR PHONE | 7018980 | VEGA, CARMEN | 1961-04-17 | 2054260 | VEGA, CARMEN | 1991-07-14 |   |   |
| DQ-2623 | 88 | 2024-11-26 | NAME DOB SSN4 | 2628793 | AMADI, EMEKA | 1981-07-19 | 2348183 | AMADI, EMEKA | 1981-07-19 |   |   |
| DQ-2624 | 86 | 2026-01-02 | NAME DOB | 2030159 | RIVERA, JOSE | 1974-08-15 | 2631501 | RIVERA, JOSE | 1974-08-15 |   |   |
| DQ-2625 | 86 | 2025-04-02 | NAME\~ DOB PHONE ADDR | 2081636 | ROSARIO, BABY BOY A | 2024-02-18 | 2347602 | ROSARIO, JAYLEN | 2024-02-18 |   |   |
| DQ-2626 | 86 | 2025-01-09 | NAME\~ DOB PHONE ADDR | 2347530 | ROSARIO, JAYDEN | 2024-02-18 | 2081808 | ROSARIO, BABY BOY B | 2024-02-18 |   |   |
| DQ-2627 | 86 | 2025-09-08 | NAME\~ DOB PHONE ADDR PAYER ID | 2334302 | OSULLIVAN, DEIRDRE | 1949-10-21 | 2312624 | O'SULLIVAN, DEIRDRE | 1949-10-21 |   |   |
| DQ-2628 | 85 | 2026-07-07 | NAME\~ DOB SSN4 PAYER ID | 2075564 | VUKAJ, AGRON | 1971-10-15 | 2821036 | VUKAI, AGRON | 1971-10-15 |   |   |
| DQ-2629 | 85 | 2025-08-20 | NAME\~ DOB PHONE ADDR PAYER ID | 7020151 | ESPOSITO, GIOVANNA | 1940-11-10 | 2091619 | ESPOSITO, JOANNA | 1940-11-10 |   |   |
| DQ-2630 | 85 | 2025-11-02 | NAME\~ DOB PHONE ADDR | 2042250 | NIEVES, ADRIANA | 2004-12-26 | 7028323 | NIEVES, ADRIAN | 2004-12-26 |   |   |
| DQ-2631 | 84 | 2026-03-11 | NAME\~ DOB PHONE ADDR | 7046808 | CRUZ, EMELY | 2013-10-19 | 2836762 | CRUZ, EMILY | 2013-10-19 |   |   |
| DQ-2632 | 84 | 2025-05-12 | NAME\~ DOB SSN4 PAYER ID | 2052794 | SAUNDERS, GLORIA | 1952-05-18 | 2015256 | SANDERS, GLORIA | 1952-05-18 |   |   |
| DQ-2633 | 84 | 2026-03-02 | NAME\~ DOB | 7040633 | LINDO, BEVERLY | 1957-10-16 | 2846103 | LINDO, BEV | 1957-10-16 |   |   |
| DQ-2634 | 84 | 2025-01-01 | NAME\~ DOB SSN4 PAYER ID | 2053154 | CHOUDHURY, REZAUL | 1968-11-01 | 2621655 | CHOWDHURY, REZAUL | 1968-11-01 |   |   |
| DQ-2635 | 84 | 2024-11-27 | NAME\~ DOB SSN4 | 2057565 | ISLAM, NAZMA B | 1974-11-02 | 2829078 | ISLAM, NAZMA | 1974-11-02 |   |   |
| DQ-2636 | 84 | 2025-12-22 | NAME\~ DOB SSN4 | 2082630 | GRANT, SHANIECE | 1999-04-01 | 2313138 | GRANT, SHANICE | 1999-04-01 |   |   |
| DQ-2637 | 83 | 2026-05-20 | NAME DOB PHONE ADDR | 2025882 | SIMPSON, LATASHA | 1981-03-05 | 2910898 | SIMPSON, LATASHA | 1981-03-05 |   |   |
| DQ-2638 | 83 | 2025-11-13 | NAME\~ DOB | 7023090 | CHAMBERS, LINDA | 1961-01-29 | 2331722 | CHAMBERS, LYNDA | 1961-01-29 |   |   |
| DQ-2639 | 83 | 2026-06-19 | NAME\~ DOB PHONE ADDR PAYER ID | 2053397 | GUSMAN, WILFREDO | 1948-11-05 | 2312418 | GUZMAN, WILFREDO | 1948-11-05 |   |   |
| DQ-2640 | 83 | 2026-02-10 | NAME\~ DOB PHONE ADDR | 2065771 | CISSE, OUSMANE | 1985-07-09 | 2327696 | CISSÉ, OUSMANE | 1985-07-09 |   |   |
| DQ-2641 | 83 | 2026-10-29 | NAME\~ DOB SSN4 PAYER ID | 2348067 | NICOLLA, ELONA | 1983-07-24 | 7027539 | NIKOLLA, ELONA | 1983-07-24 |   |   |
| DQ-2642 | 82 | 2026-08-04 | NAME\~ DOB SSN4 PAYER ID | 7013472 | PAGAN, ERNEST | 1950-12-10 | 2086269 | PAGAN, ERNESTO | 1950-12-10 |   |   |
| DQ-2643 | 82 | 2025-03-05 | NAME\~ DOB SSN4 PHONE ADDR | 2314630 | HERNANDEZ CRUZ, GUADALUPE | 1971-12-21 | 2066523 | HERNANDEZ, LUPE | 1971-12-21 |   |   |
| DQ-2644 | 82 | 2026-02-20 | NAME\~ DOB SSN4 | 2329491 | JANKOWSKI, STANLEY | 1945-11-09 | 7024051 | JANKOWSKI, STANISLAW | 1945-11-09 |   |   |
| DQ-2645 | 82 | 2026-04-12 | NAME\~ DOB SSN4 PAYER ID | 7039148 | LOMBARDI, VINNY | 1955-09-28 | 2055238 | LOMBARDI, VINCENT | 1955-09-28 |   |   |
| DQ-2646 | 82 | 2026-04-25 | NAME DOB SSN4 PAYER ID | 2325447 | BRATHWAITE, EVERTON | 1964-09-03 | 2056703 | BRATHWAITE, EVERTON | 1964-09-03 |   |   |
| DQ-2647 | 81 | 2026-02-20 | NAME\~ DOB PHONE ADDR | 2020707 | REILLY, SEAN | 1988-07-08 | 2053561 | REILLY, SHANE | 1988-07-08 |   |   |
| DQ-2648 | 81 | 2026-06-30 | NAME\~ DOB SSN4 PAYER ID | 2060459 | ALVARADO-PENA, YESENIA | 1988-03-19 | 7042364 | ALVARADO, YESENIA | 1988-03-19 |   |   |
| DQ-2649 | 81 | 2025-09-02 | NAME\~ DOB SSN4 | 2636594 | KONE, AMINATA | 1993-06-22 | 7043468 | KONE, AMINATOU | 1993-06-22 |   |   |
| DQ-2650 | 81 | 2026-01-21 | NAME\~ DOB SSN4 | 2626060 | FIGUEROA, HECTOR | 1966-01-10 | 7019472 | FIGUEROA, ECTOR | 1966-01-10 |   |   |
| DQ-2651 | 81 | 2025-06-05 | NAME\~ DOB SSN4 | 2052224 | DELGADO ORTIZ, MIGDALIA | 1963-06-04 | 7029387 | DELGADO, MIGDALIA | 1963-06-04 |   |   |
| DQ-2652 | 81 | 2026-04-13 | NAME\~ DOB PHONE ADDR | 2619311 | MOHAMED, HAWA | 1997-03-19 | 2830596 | MOHAMED, HAWO | 1997-03-19 |   |   |
| DQ-2653 | 80 | 2025-04-04 | NAME DOB | 2044573 | TORRES, MIGUEL | 1968-12-02 | 2333408 | TORRES, MIGUEL | 1968-12-02 |   |   |
| DQ-2654 | 80 | 2026-01-27 | NAME\~ DOB PHONE ADDR | 2652620 | THOMPSON, KAYLEE | 2015-09-14 | 2039511 | THOMPSON, KAYLA | 2015-09-14 |   |   |
| DQ-2655 | 80 | 2025-09-19 | NAME\~ DOB PAYER ID | 2065344 | CABRERA DIAZ, NELSON | 1967-04-09 | 2824427 | CABRERA, NELSON | 1967-04-09 |   |   |
| DQ-2656 | 80 | 2025-09-13 | NAME\~ DOB SSN4 PAYER ID | 7022996 | BROWN-LEWIS, KEISHA | 1978-09-21 | 2054581 | BROWN, KEISHA | 1978-09-21 |   |   |
| DQ-2657 | 79 | 2025-01-23 | NAME\~ DOB PHONE ADDR PAYER ID | 2835394 | HENDERSON, PATRICIA | 1951-09-04 | 2318155 | HENDERSEN, PAT | 1951-09-04 |   |   |
| DQ-2658 | 79 | 2026-10-10 | NAME DOB | 2327582 | MARTINEZ, ANA | 1984-06-12 | 2050330 | MARTINEZ, ANA | 1984-06-12 |   |   |
| DQ-2659 | 79 | 2026-03-14 | NAME\~ DOB SSN4 PAYER ID | 2812284 | YEUNG, SIU FONG | 1957-10-14 | 2838087 | YEUNG, SIUFONG | 1957-10-14 |   |   |

… (91 more rows in the original file)

## encounters.csv

[Open the file](inputs/encounters.csv) · CSV table, 755 KB

| ENC\_NO | MRN | SITE | DEPT | TYPE | STATUS | START | END | DX | PROVIDER |
|---|---|---|---|---|---|---|---|---|---|
| E41000633 | 7014430 | EBH | ED | ED | COMP | 2016-01-04 09:18 | 2016-01-04 16:03 | R55 | PARK |
| E41000880 | 2037241 | EBH | GI | AMB | COMP | 2016-01-05 15:45 | 2016-01-05 16:05 | K21.9 | SANTORO |
| E41001236 | 2626340 | CAS | PEDIATRICS | AMB | COMP | 2016-01-06 08:45 | 2016-01-06 09:05 | L20.9 | ABREU |
| E41001500 | 7035623 | TRE | PRIMARY CARE | AMB | COMP | 2016-01-06 11:15 | 2016-01-06 11:45 | R51 | SOTO |
| E41001697 | 2815028 | PKC | PRIMARY CARE | AMB | COMP | 2016-01-09 13:00 | 2016-01-09 13:30 | J06.9 | SOTO |
| E41002561 | 2325125 | WSQ | PRIMARY CARE | AMB | COMP | 2016-01-15 12:45 | 2016-01-15 13:15 | F32.9 | OYELARAN |
| E41003253 | 7036242 | TRE | PEDIATRICS | AMB | COMP | 2016-01-19 12:30 | 2016-01-19 13:30 | J45.909 | KLEIN |
| E41003473 | 7041875 | TRE | PEDIATRICS | AMB | COMP | 2016-01-20 12:45 | 2016-01-20 13:30 | Z00.129 | ABREU |
| E41003577 | 2021592 | EBH | PRIMARY CARE | AMB | COMP | 2016-01-20 16:00 | 2016-01-20 16:30 | E66.9 | HADDAD |
| E41003645 | 7034664 | TRE | PRIMARY CARE | AMB | COMP | 2016-01-23 12:45 | 2016-01-23 13:05 | K21.9 | HADDAD |
| E41004231 | 2027106 | EBH | ED | ED | COMP | 2016-01-25 17:12 | 2016-01-26 01:58 | S61.210A | WHITAKER |
| E41005101 | 7023090 | EBH | ED | ED | COMP | 2016-01-26 06:21 | 2016-01-26 12:53 | R51 | PARK |
| E41005474 | 2812658 | PKC | ORTHOPEDICS | AMB | COMP | 2016-01-26 12:30 | 2016-01-26 13:15 | M25.561 | MCGRATH |
| E41005709 | 2610452 | EBH | ED | ED | COMP | 2016-01-29 03:21 | 2016-01-29 08:03 | R07.9 | DELACROIX |
| E41005903 | 2311660 | WSQ | PEDIATRICS | AMB | COMP | 2016-01-29 08:45 | 2016-01-29 09:30 | J06.9 | KLEIN |
| E41006344 | 2625677 | EBH | MEDICINE | INP | COMP | 2016-01-29 18:33 | 2016-02-03 15:01 | A41.9 | STEINER |
| E41006371 | 2824228 | PKC | DENTAL | AMB | COMP | 2016-02-01 13:00 | 2016-02-01 13:20 | K02.9 | FERRARA |
| E41006863 | 2315282 | WSQ | PRIMARY CARE | AMB | COMP | 2016-02-01 13:45 | 2016-02-01 14:45 | I10 | OYELARAN |
| E41007213 | 2826057 | PKC | PRIMARY CARE | AMB | COMP | 2016-02-01 14:15 | 2016-02-01 15:00 | I10; E78.5 | FEINBERG |
| E41007695 | 2622339 | CAS | PRIMARY CARE | AMB | COMP | 2016-02-02 12:45 | 2016-02-02 13:45 | K21.9 | FEINBERG |
| E41008514 | 2317162 | WSQ | PRIMARY CARE | AMB | COMP | 2016-02-03 14:15 | 2016-02-03 15:00 | I10 | OYELARAN |
| E41009031 | 2036579 | EBH | PEDIATRICS | AMB | COMP | 2016-02-03 14:45 | 2016-02-03 15:15 | H66.90 | KLEIN |
| E41009500 | 2037451 | EBH | EYE | AMB | COMP | 2016-02-05 09:45 | 2016-02-05 10:05 | H52.13 | HOROWITZ |
| E41010087 | 2036283 | EBH | PRIMARY CARE | AMB | COMP | 2016-02-08 14:30 | 2016-02-08 15:30 | F41.1 | FEINBERG |
| E41010227 | 2325259 | WSQ | PRIMARY CARE | AMB | COMP | 2016-02-08 14:45 | 2016-02-08 15:15 | Z23 | OYELARAN |
| E41010241 | 2626500 | EBH | ED | ED | COMP | 2016-02-09 13:44 | 2016-02-09 16:26 | M54.5 | PARK |
| E41010435 | 7020864 | TRE | PRIMARY CARE | AMB | COMP | 2016-02-09 15:45 | 2016-02-09 16:30 | I10; E78.5 | FEINBERG |
| E41011167 | 7041934 | EBH | ED | ED | COMP | 2016-02-09 23:47 | 2016-02-10 06:31 | R55 | PARK |
| E41011277 | 2314264 | WSQ | DENTAL | AMB | COMP | 2016-02-10 10:00 | 2016-02-10 10:45 | K02.9 | FERRARA |
| E41011546 | 7039571 | TRE | PRIMARY CARE | AMB | COMP | 2016-02-11 14:30 | 2016-02-11 15:00 | Z23 | HADDAD |
| E41011838 | 2034855 | EBH | PRIMARY CARE | AMB | COMP | 2016-02-12 10:30 | 2016-02-12 11:15 | Z23 | FEINBERG |
| E41012528 | 2619565 | CAS | DENTAL | AMB | COMP | 2016-02-12 12:15 | 2016-02-12 12:35 | K02.9 | YUEN |
| E41013160 | 7033003 | TRE | CARDIOLOGY | AMB | COMP | 2016-02-12 12:30 | 2016-02-12 13:00 | I25.10 | ABRAMSON |
| E41014008 | 7013608 | EBH | ED | ED | COMP | 2016-02-15 05:56 | 2016-02-15 08:24 | N39.0 | DELACROIX |
| E41014064 | 7016955 | TRE | DENTAL | AMB | COMP | 2016-02-15 09:30 | 2016-02-15 10:30 | K02.9 | YUEN |
| E41014689 | 2616974 | CAS | ORTHOPEDICS | AMB | COMP | 2016-02-15 11:45 | 2016-02-15 12:45 | M25.561 | MCGRATH |
| E41015018 | 2034934 | EBH | PRIMARY CARE | AMB | COMP | 2016-02-15 13:45 | 2016-02-15 14:05 | F32.9 | FEINBERG |
| E41015856 | 2822901 | PKC | PEDIATRICS | AMB | COMP | 2016-02-17 13:30 | 2016-02-17 14:00 | L20.9 | ABREU |
| E41016151 | 2037677 | EBH | PRIMARY CARE | AMB | COMP | 2016-02-19 08:30 | 2016-02-19 09:00 | E78.5 | OYELARAN |
| E41016345 | 7041007 | TRE | PRIMARY CARE | AMB | COMP | 2016-02-19 08:45 | 2016-02-19 09:05 | E66.9 | HADDAD |
| E41016739 | 7022752 | TRE | PRIMARY CARE | AMB | COMP | 2016-02-19 12:15 | 2016-02-19 13:15 | J06.9 | SOTO |
| E41017005 | 7042148 | TRE | PEDIATRICS | AMB | COMP | 2016-02-19 12:45 | 2016-02-19 13:15 | L20.9 | VENKATESAN |
| E41017550 | 2812284 | PKC | PRIMARY CARE | AMB | COMP | 2016-02-19 14:15 | 2016-02-19 14:35 | F41.1 | HADDAD |
| E41018497 | 2826781 | PKC | PRIMARY CARE | AMB | COMP | 2016-02-19 16:15 | 2016-02-19 17:00 | Z00.00 | FEINBERG |
| E41018664 | 2027059 | EBH | PRIMARY CARE | AMB | COMP | 2016-02-20 16:30 | 2016-02-20 17:30 | F32.9 | OYELARAN |
| E41019424 | 7028063 | TRE | PEDIATRICS | AMB | COMP | 2016-02-22 15:15 | 2016-02-22 16:15 | J45.909 | ABREU |
| E41019809 | 7010033 | EBH | ED | ED | COMP | 2016-02-23 10:38 | 2016-02-23 14:43 | R10.9 | DELACROIX |
| E41019819 | 2010163 | EBH | CARDIOLOGY | AMB | COMP | 2016-02-23 14:00 | 2016-02-23 15:00 | I48.91 | ABRAMSON |
| E41020682 | 7042364 | TRE | ORTHOPEDICS | AMB | COMP | 2016-02-24 10:30 | 2016-02-24 11:00 | M25.561 | MCGRATH |
| E41020933 | 2826969 | EBH | MEDICINE | INP | COMP | 2016-02-27 07:31 | 2016-03-01 16:57 | N10 | STEINER |
| E41021123 | 7012043 | EBH | ED | ED | COMP | 2016-02-27 12:48 | 2016-02-27 17:30 | S01.81XA | WHITAKER |
| E41021861 | 2813719 | PKC | PRIMARY CARE | AMB | COMP | 2016-02-28 08:45 | 2016-02-28 09:45 | E78.5 | FEINBERG |
| E41022824 | 2037835 | EBH | ED | ED | COMP | 2016-02-28 16:22 | 2016-02-28 23:48 | R07.9 | WHITAKER |
| E41023121 | 2029642 | EBH | PRIMARY CARE | AMB | COMP | 2016-02-29 11:15 | 2016-02-29 11:35 | J06.9 | FEINBERG |
| E41023490 | 7013394 | TRE | PRIMARY CARE | AMB | COMP | 2016-02-29 12:00 | 2016-02-29 12:45 | E78.5 | OYELARAN |
| E41023792 | 2035123 | EBH | DENTAL | AMB | COMP | 2016-03-01 12:30 | 2016-03-01 13:30 | K02.9 | YUEN |
| E41024556 | 2616698 | CAS | PRIMARY CARE | AMB | COMP | 2016-03-02 15:30 | 2016-03-02 16:15 | F32.9 | SOTO |
| E41024700 | 2827167 | PKC | PRIMARY CARE | AMB | COMP | 2016-03-03 15:00 | 2016-03-03 16:00 | M54.5 | FEINBERG |
| E41025249 | 2316223 | WSQ | PRIMARY CARE | AMB | COMP | 2016-03-04 12:45 | 2016-03-04 13:05 | E11.51; Z89.512 | OYELARAN |

… (8,701 more rows in the original file)

## extract\_notes.txt

[Open the file](inputs/extract_notes.txt) · text, 2 KB

```
EASTCHESTER BAY HEALTH NETWORK - INTERFACES
Notes on the index extract of 10 November 2026, 18:00
Sven Mills, sven.mills@eastchesterbayhealth.org

mpi_extract_20261110.csv
  One row per medical record number. STATUS A = active, R = retired by an
  earlier merge (its visits moved to the surviving number at the time).
  CREATED is the day the number was first issued. For Tremont numbers it is
  the date from Tremont's own system.
  Numbers starting with 7 came over from Tremont Family Medical Group, which
  joined us 1 July 2021. Every other number is a hospital-series number. Blocks
  are handed out by site, so a lower number is not always an older one.
  SSN4 is the last four only. We left the rest out of this extract.
  ID_DOC / ID_DATE is the last document shown at the desk and when.
  Test registrations are in here too (ZZTEST, DONOTUSE).

coverage.csv
  Payer lines, current and old. REL is the patient's relationship to the
  subscriber. Retired numbers have none. Medicare claim numbers from before
  2020 are masked to the last four and the suffix.

encounters.csv
  Visits from 1 January 2016, plus what is booked.
  TYPE    INP inpatient, OBS observation, ED, AMB in-person clinic visit,
          TEL telephone, LAB specimen received, SER recurring account (PT)
  STATUS  COMP done, OPEN not discharged or closed, SCH booked, CAN cancelled,
          NOS no-show
  SITE    EBH Eastchester Bay Hospital, WSQ Westchester Square, CAS Castle
          Hill, PKC Parkchester, TRE Tremont
  DX is ICD-10-CM as coded. On booked visits it is the reason for the visit.

clinical_summary.csv
  Active numbers only. ABO_RH / ABO_DATE is the most recent typing on that
  number. BB_HX = Y means the number has a transfusion service history.
  HIGH_RISK_MEDS is the pharmacy watch list.

demographic_change_log.csv
  Field changes since January 2016. Each row is one field.

registration_comments.csv
  Free text from the desks.

merge_unmerge_history.csv
  Merges and unmerges since 2016.

duplicate_queue_20261110.xlsx
  What the matching engine has flagged and nobody has worked. SCORE is the
  engine's, 0 to 99. MATCHED_ON lists the fields it liked, ~ means close.
```

## merge\_load\_layout\_v3.pdf

[Open the file](inputs/merge_load_layout_v3.pdf) · PDF, 3 KB

```
Batch merge load layout, version 3
Eastchester Bay Health Network, Interfaces. Sven Mills. 4 September 2026
File
One comma-separated file for both nights, named EBHN_MERGE_202611.csv. UTF-8, header row, columns in this
order.
Column
Content
NIGHT
1 or 2. Night 1 runs Thursday 19 November 2026 at 23:00, night 2 runs Tuesday 24 November 2026
at 23:00.
SET_ID
Your own label, up to 10 characters. The same on every row of a set.
RETIRE_MRN
7 digits. One row for each MRN being retired.
SURVIVE_MRN
7 digits. The MRN that is left at the end.
KEEP_LAST
Surname to keep.
KEEP_FIRST
First name to keep.
KEEP_DOB
YYYYMMDD
KEEP_SEX
F or M
KEEP_SSN4
4 digits with leading zeros. Empty if we have no real number.
What the load rejects
• More than 30 rows on a night. Everything after row 30 is dropped.
• A set split across two nights. All rows of a set carry the same SURVIVE_MRN and the same night.
• An MRN that is retired in one row and survives in another, or is retired twice.
• A retired (status R) MRN in either column.
• Any row where either MRN has an open INP, OBS or ED encounter when the job starts. Recurring (SER)
accounts are fine. Booked visits are fine and move to the surviving MRN.
Rejected rows are not retried. There is no third night before the freeze.
Example
NIGHT,SET_ID,RETIRE_MRN,SURVIVE_MRN,KEEP_LAST,KEEP_FIRST,KEEP_DOB,KEEP_SEX,KEEP_SSN4
1,S900,7999901,2999902,EXAMPLE,PATIENT,19700131,F,0421
1,S900,2999903,2999902,EXAMPLE,PATIENT,19700131,F,0421
```

## merge\_unmerge\_history.csv

[Open the file](inputs/merge_unmerge_history.csv) · CSV table, 4 KB

| ACTION\_DATE | ACTION | RETIRED\_MRN | SURVIVING\_MRN | USER | REASON |
|---|---|---|---|---|---|
| 2016-09-12 | MERGE | 2626442 | 7041007 | ebaptiste | DUP REG - ED |
| 2017-04-26 | MERGE | 2021456 | 7011493 | cquinn | DUP REG |
| 2017-05-01 | MERGE | 2627645 | 2314612 | cquinn | DUP REG - ED |
| 2017-08-08 | MERGE | 2629605 | 2036579 | cquinn | TREMONT CONVERSION |
| 2018-04-12 | MERGE | 2027558 | 2024692 | cquinn | DUP REG |
| 2018-06-15 | MERGE | 2821272 | 2310749 | vleone | NAME VARIATION |
| 2018-08-03 | MERGE | 7042116 | 2617032 | cquinn | NAME VARIATION |
| 2018-08-16 | MERGE | 2630991 | 7040163 | ebaptiste | DUP REG |
| 2018-08-17 | MERGE | 7051747 | 2630330 | vleone | DUP REG |
| 2019-04-08 | MERGE | 2030670 | 7017028 | vleone | DUP REG - ED |
| 2019-04-12 | MERGE | 2025084 | 2020512 | vleone | DUP REG |
| 2019-04-19 | MERGE | 2832552 | 7028138 | ebaptiste | NAME VARIATION |
| 2019-11-15 | MERGE | 7055258 | 2816488 | cquinn | NAME VARIATION |
| 2019-12-05 | MERGE | 2033996 | 7019556 | vleone | NAME VARIATION |
| 2020-02-19 | MERGE | 2054769 | 2039339 | cquinn | DUP REG - ED |
| 2020-04-06 | MERGE | 2635032 | 2330354 | cquinn | DUP REG |
| 2020-04-13 | MERGE | 2049094 | 7039727 | ebaptiste | TREMONT CONVERSION |
| 2020-05-19 | MERGE | 2334784 | 2812946 | vleone | TREMONT CONVERSION |
| 2020-07-27 | MERGE | 2835593 | 7052112 | cquinn | DUP REG |
| 2020-08-04 | MERGE | 2056593 | 2031757 | vleone | DUP REG |
| 2020-10-27 | MERGE | 2047564 | 7044223 | vleone | DUP REG |
| 2020-11-10 | MERGE | 2620309 | 7014838 | cquinn | TREMONT CONVERSION |
| 2020-12-02 | MERGE | 2814599 | 7033905 | ebaptiste | DUP REG |
| 2021-01-13 | UNMERGE | 2814599 | 7033905 | cquinn | WRONG NUMBER KEYED |
| 2021-04-13 | MERGE | 2337261 | 2033235 | ebaptiste | NAME VARIATION |
| 2021-05-21 | MERGE | 2316543 | 2812864 | vleone | DUP REG |
| 2021-06-04 | MERGE | 2060543 | 2631663 | vleone | DUP REG - ED |
| 2021-06-07 | MERGE | 2337572 | 2832638 | vleone | TREMONT CONVERSION |
| 2021-08-13 | MERGE | 2338519 | 2828266 | cquinn | DUP REG - ED |
| 2021-09-17 | MERGE | 2038102 | 2622259 | vleone | DUP REG |
| 2021-11-12 | MERGE | 2063085 | 7057716 | vleone | DUP REG - ED |
| 2021-11-16 | MERGE | 2911482 | 7054594 | ebaptiste | NAME VARIATION |
| 2021-12-16 | MERGE | 2045678 | 2042826 | vleone | DUP REG |
| 2021-12-28 | MERGE | 2064726 | 7016063 | vleone | NAME VARIATION |
| 2022-01-04 | MERGE | 2839626 | 2018634 | cquinn | DUP REG - ED |
| 2022-01-13 | MERGE | 2329415 | 2830807 | cquinn | DUP REG |
| 2022-03-08 | MERGE | 2632246 | 7046689 | ebaptiste | TREMONT CONVERSION |
| 2022-03-14 | MERGE | 2333179 | 2622339 | cquinn | TREMONT CONVERSION |
| 2022-03-18 | MERGE | 2638779 | 2833370 | vleone | DUP REG |
| 2022-06-06 | MERGE | 7049419 | 2830397 | ebaptiste | DUP REG |
| 2022-06-13 | MERGE | 2341495 | 2825909 | cquinn | TREMONT CONVERSION |
| 2022-06-24 | MERGE | 2069027 | 7045671 | cquinn | DUP REG |
| 2022-07-08 | MERGE | 2641528 | 2831922 | vleone | TREMONT CONVERSION |
| 2022-09-14 | MERGE | 7040633 | 2023748 | vleone | TREMONT CONVERSION |
| 2022-11-16 | MERGE | 7024132 | 2815504 | ebaptiste | DUP REG |
| 2022-12-09 | MERGE | 2023632 | 7024132 | ebaptiste | DUP REG |
| 2022-12-14 | UNMERGE | 7024132 | 2815504 | cquinn | WRONG NUMBER KEYED |
| 2022-12-18 | UNMERGE | 2023632 | 7024132 | cquinn | WRONG NUMBER KEYED |
| 2023-05-16 | MERGE | 2331722 | 7023090 | ebaptiste | DUP REG |
| 2023-06-02 | MERGE | 2048382 | 2329081 | cquinn | DUP REG |
| 2023-06-08 | UNMERGE | 2331722 | 7023090 | cquinn | TWO PATIENTS - BOTH SEEN AND ID CHECKED AT DESK |
| 2023-08-17 | MERGE | 2635402 | 2823094 | ebaptiste | NAME VARIATION |
| 2023-11-17 | MERGE | 2623644 | 2029837 | ebaptiste | NAME VARIATION |
| 2023-11-30 | MERGE | 2329674 | 2818387 | vleone | DUP REG |
| 2024-02-27 | MERGE | 2026542 | 2315847 | ebaptiste | NAME VARIATION |
| 2024-05-27 | MERGE | 2641130 | 2321849 | vleone | DUP REG - ED |
| 2024-07-26 | MERGE | 2043113 | 7020739 | cquinn | DUP REG |
| 2024-08-08 | MERGE | 2319009 | 2019550 | vleone | DUP REG |
| 2024-09-27 | MERGE | 2634279 | 7053408 | cquinn | DUP REG |

… (12 more rows in the original file)

## mpi\_extract\_20261110.csv

[Open the file](inputs/mpi_extract_20261110.csv) · CSV table, 315 KB

| MRN | STATUS | CREATED | SITE | LAST | FIRST | MIDDLE | SUFFIX | DOB | SEX | SSN4 | ADDRESS | UNIT | BORO | ZIP | PHONE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2010163 | A | 2005-02-04 | EBH | BURKE | BASIL | M |   | 1948-04-19 | M | 6269 | 1850 Eastchester Rd | 4F | BRONX | 10469 | 917-555-3771 |
| 2010262 | A | 2005-02-14 | EBH | WEBB | ANDREA | L |   | 1980-04-03 | F | 1030 | 2619 Olmstead Ave | 5J | BRONX | 10473 | 917-555-8899 |
| 2010388 | A | 2005-02-24 | EBH | ROSS | MATTHEW |   |   | 1952-07-23 | M | 0000 | 1116 Bruckner Blvd | 17E | BRONX | 10465 | 917-555-5478 |
| 2010521 | A | 2005-06-02 | EBH | ALLEN | EMMANUEL | E |   | 1991-02-12 | M | 6247 | 650 Castle Hill Ave |   | BRONX | 10473 | 347-555-9569 |
| 2010618 | A | 2005-08-16 | EBH | WONG | TAMIKA | J |   | 1941-04-11 | F | 9999 | 2774 Randall Ave |   | BRONX | 10473 | 929-555-2153 |
| 2010776 | A | 2005-08-22 | EBH | CORTES | HAROLD | E |   | 1997-07-07 | M | 3060 | 2997 E Tremont Ave | 1B | BRONX | 10465 | 917-555-1709 |
| 2010922 | A | 2005-08-30 | EBH | KING | PAULINE | L |   | 1982-10-19 | F | 3446 | 2390 Pelham Pkwy S | Apt 20 | BRONX | 10461 | 929-555-1361 |
| 2010984 | A | 2005-10-07 | EBH | CAMACHO | ZENAIDA |   |   | 1953-09-13 | F | 9324 | 827 White Plains Rd |   | BRONX | 10462 | 646-555-1283 |
| 2011004 | A | 2005-10-29 | EBH | DURAN | HENRY | J |   | 1977-08-19 | M | 8106 | 3044 Story Ave |   | BRONX | 10473 | 646-555-4638 |
| 2011137 | A | 2005-11-02 | EBH | FERRARO | JUDITH | M |   | 1985-01-04 | F | 5198 | 1923 Layton Ave |   | BRONX | 10465 | 646-555-8353 |
| 2011278 | A | 2005-12-14 | EBH | DAWSON | NORMA | L |   | 1997-07-26 | F | 3822 | 1513 Castle Hill Ave | 6C | BRONX | 10462 | 347-555-3552 |
| 2011495 | A | 2005-12-17 | EBH | WONG | MATTHEW | L |   | 1995-07-14 | M | 1049 | 1498 Philip Ave | 5J | BRONX | 10465 | 646-555-4576 |
| 2011588 | A | 2005-12-30 | EBH | CONTRERAS | IRINA | A |   | 1950-06-11 | F | 6152 | 2141 Metropolitan Ave | 5G | BRONX | 10462 | 347-555-7373 |
| 2011687 | A | 2006-01-07 | EBH | ALLEN | AMADOU |   |   | 1994-07-17 | M | 1661 | 700 Boston Rd |   | BRONX | 10469 | 929-555-5225 |
| 2011753 | A | 2006-01-31 | EBH | ANDERSON | SANDRA |   |   | 1972-10-02 | F | 8230 | 2313 Castle Hill Ave | Apt 13 | BRONX | 10473 | 917-555-7341 |
| 2011880 | A | 2006-02-05 | EBH | KRASNICI | ARTA |   |   | 1994-08-07 | F | 7634 | 1800 Buhre Ave |   | BRONX | 10461 | 347-555-3965 |
| 2011923 | A | 2006-02-10 | EBH | FELICIANO | VALENTINA | L |   | 1974-08-09 | F | 7003 | 1773 Olmstead Ave | 14B | BRONX | 10473 | 646-555-7748 |
| 2012016 | A | 2006-02-17 | EBH | MYERS | JENNIFER | R |   | 1973-05-25 | F | 7597 | 660 Boston Rd |   | BRONX | 10469 | 646-555-6545 |
| 2012037 | A | 2006-03-18 | EBH | ABREU | MONIQUE | A |   | 1960-10-17 | F | 3275 | 3109 Unionport Rd | 13B | BRONX | 10462 | 718-555-6533 |
| 2012082 | A | 2006-04-04 | EBH | GRAHAM | PAULINE | A |   | 1997-09-13 | F | 7748 | 1864 Hutchinson River Pkwy |   | BRONX | 10465 | 347-555-3240 |
| 2012117 | A | 2006-04-12 | EBH | CHEUNG | OLGA | E |   | 1968-01-04 | F | 2921 | 1685 Olmstead Ave |   | BRONX | 10473 | 347-555-4405 |
| 2012176 | A | 2006-05-10 | EBH | ZHANG | SANDRA | R |   | 1998-01-01 | F | 4909 | 1579 Allerton Ave | Apt 32 | BRONX | 10469 | 718-555-8285 |
| 2012249 | A | 2006-05-18 | EBH | SAMUELS | JULIO |   |   | 1981-02-08 | M | 5327 | 976 Westchester Ave | 8F | BRONX | 10461 | 347-555-9264 |
| 2012405 | A | 2006-06-02 | EBH | COOPER | PETER | M |   | 1961-05-22 | M | 1993 | 1527 Westchester Ave | Apt 12 | BRONX | 10472 | 718-555-8724 |
| 2012483 | A | 2006-06-14 | EBH | JACKSON | LORRAINE |   |   | 1945-04-22 | F | 1314 | 2332 Westchester Ave | 15F | BRONX | 10461 | 917-555-8013 |
| 2012502 | A | 2006-07-17 | EBH | SANCHEZ | ANTOINE | E |   | 1957-06-07 | M | 6613 | 1724 Boston Rd | 7B | BRONX | 10469 | 917-555-3859 |
| 2012618 | A | 2006-08-07 | EBH | RHODES | ZOE |   |   | 1993-07-02 | F | 4046 | 878 Philip Ave | 7D | BRONX | 10465 | 646-555-5056 |
| 2012848 | A | 2006-08-23 | EBH | REYNOLDS | ZOE |   |   | 1966-09-25 | F | 4043 | 3350 Olmstead Ave |   | BRONX | 10473 | 917-555-7788 |
| 2013075 | A | 2006-10-06 | EBH | DOYLE | PEGGY |   |   | 1942-06-19 | F | 9999 | 3012 Story Ave | 4A | BRONX | 10473 | 646-555-7852 |
| 2013200 | A | 2006-10-15 | EBH | SAEZ | SAMUEL | A |   | 1952-06-04 | M | 6789 | 2703 Morris Park Ave | 6E | BRONX | 10462 | 347-555-1090 |
| 2013383 | A | 2006-11-18 | EBH | ALI | GERALD | M |   | 1972-05-06 | M | 9999 | 2121 Eastchester Rd | Apt 22 | BRONX | 10469 | 646-555-2787 |
| 2013491 | A | 2007-01-08 | EBH | CHEUNG | LUCIA | J |   | 1987-05-19 | F | 3817 | 834 Soundview Ave | 4H | BRONX | 10473 | 917-555-5051 |
| 2013598 | A | 2007-01-12 | EBH | KENNEDY | JULISSA | R |   | 1998-07-26 | F | 9999 | 1158 Boston Rd | 12K | BRONX | 10469 | 917-555-9578 |
| 2013668 | A | 2007-02-16 | EBH | RIOS | AISHA | J |   | 1986-02-04 | F | 0635 | 3294 Layton Ave | 13G | BRONX | 10465 | 646-555-3467 |
| 2013863 | A | 2007-02-18 | EBH | CORREA | OSVALDO | R |   | 1983-03-07 | M | 5886 | 2768 Buhre Ave | 8E | BRONX | 10461 | 646-555-2258 |
| 2014056 | A | 2007-02-24 | EBH | CASTILLO | EVELYN | J |   | 1990-03-26 | F | 7012 | 3108 White Plains Rd |   | BRONX | 10462 | 646-555-7126 |
| 2014099 | A | 2007-03-13 | EBH | CARUSO | ANTHONY |   |   | 1950-11-08 | M | 5055 | 2519 Boston Rd | 14E | BRONX | 10469 | 646-555-7635 |
| 2014143 | A | 2007-03-19 | EBH | BENNETT | GREGORY | A |   | 1937-06-08 | M | 3463 | 3316 Boston Rd | 4K | BRONX | 10469 | 646-555-6825 |
| 2014186 | A | 2007-03-24 | EBH | PERALTA | FITZROY |   |   | 1974-10-11 | M | 8410 | 1696 Bruckner Blvd | 13E | BRONX | 10465 | 646-555-2440 |
| 2014258 | A | 2007-03-31 | EBH | IVANOVA | EKATERINA |   |   | 1972-08-05 | F | 0000 | 774 Boston Rd | Apt 18 | BRONX | 10469 | 347-555-1135 |
| 2014449 | A | 2007-05-11 | EBH | ORTIZ | LILLIAN | R |   | 2003-05-10 | F | 5217 | 859 Layton Ave |   | BRONX | 10465 | 929-555-8186 |
| 2014613 | A | 2007-05-27 | EBH | RAMIREZ | ANDREA | M |   | 1944-04-12 | F | 5432 | 1342 Allerton Ave | 6A | BRONX | 10469 | 646-555-4210 |
| 2014708 | A | 2007-06-26 | EBH | PAULINO | SHAWN | J |   | 1970-07-16 | M | 6479 | 2030 E Tremont Ave | 2F | BRONX | 10461 | 929-555-5323 |
| 2014894 | A | 2007-07-23 | EBH | JACKSON | ALVIN | E |   | 1987-08-10 | M | 3068 | 2218 Hermany Ave |   | BRONX | 10473 | 718-555-0177 |
| 2015021 | A | 2007-08-09 | EBH | NATAL | LEONARD |   |   | 1964-01-01 | M | 6070 | 2298 Eastchester Rd | Apt 16 | BRONX | 10469 | 718-555-7121 |
| 2015056 | A | 2007-08-11 | EBH | NOLAN | RITA |   |   | 1972-09-23 | F | 4364 | 2384 Lafayette Ave | Apt 40 | BRONX | 10473 | 917-555-2998 |
| 2015256 | A | 2007-08-24 | EBH | SANDERS | GLORIA |   |   | 1952-05-18 | F | 2447 | 1403 Olmstead Ave |   | BRONX | 10473 | 718-555-9015 |
| 2015456 | A | 2007-08-27 | EBH | SIERRA | SYLVIA | E |   | 1961-09-17 | F | 7861 | 2218 Hermany Ave |   | BRONX | 10473 | 718-555-0177 |
| 2015542 | A | 2007-10-10 | EBH | WIGGINS | ELIJAH | R |   | 1986-10-20 | M | 7674 | 2050 Metropolitan Ave | 13B | BRONX | 10462 | 929-555-1982 |
| 2015715 | A | 2007-10-11 | EBH | PATTERSON | BRENDA | J |   | 1996-05-04 | F | 0998 | 3320 Westchester Ave | 10A | BRONX | 10472 | 347-555-8860 |
| 2015808 | A | 2007-10-28 | EBH | CASTILLO | PRIYA | E |   | 1937-03-20 | F | 9999 | 2884 Randall Ave | Apt 18 | BRONX | 10473 | 718-555-2870 |
| 2015959 | A | 2007-10-30 | EBH | PENA | ALTA |   |   | 1954-07-05 | F |   | 3382 Buhre Ave | Apt 29 | BRONX | 10461 | 917-555-5262 |
| 2016188 | A | 2007-11-20 | EBH | KING | PRIYA |   |   | 2001-08-06 | F | 9108 | 2148 Allerton Ave | 4D | BRONX | 10469 | 718-555-7982 |
| 2016339 | A | 2008-01-27 | EBH | WEBB | IRIS | J |   | 1980-07-12 | F | 9830 | 1980 Lafayette Ave |   | BRONX | 10473 | 929-555-7530 |
| 2016531 | R | 2008-02-18 | EBH | LUGO | AMDOU | M |   | 1974-07-24 | M | 6698 | 2455 Pelham Pkwy S | 13G | BRONX | 10461 | 347-555-7663 |
| 2016700 | A | 2008-03-11 | EBH | LABOY | ELIJAH | A |   | 1995-05-11 | M | 0222 | 665 Story Ave | 7A | BRONX | 10473 | 929-555-6765 |
| 2016899 | A | 2008-05-01 | EBH | FLORES | MARTA | J |   | 1970-05-02 | F | 7050 | 1305 Westchester Ave |   | BRONX | 10461 | 347-555-4710 |
| 2016918 | A | 2008-05-02 | EBH | NUNEZ | ALICIA | A |   | 1994-09-19 | F | 3272 | 2996 Zerega Ave |   | BRONX | 10462 | 917-555-1059 |
| 2016987 | A | 2008-05-08 | EBH | RODRIGUEZ | MARIA |   |   | 1966-10-08 | F | 7520 | 2011 Allerton Ave |   | BRONX | 10469 | 929-555-5644 |

… (2,501 more rows and more columns in the original file)

## registration\_comments.csv

[Open the file](inputs/registration_comments.csv) · CSV table, 28 KB

| DATE | MRN | USER | COMMENT |
|---|---|---|---|
| 2016-01-23 | 2012405 | dwhite | Self pay, sliding fee form given. |
| 2016-01-26 | 7020565 | hsantana | Advance directive on file. |
| 2016-02-16 | 2029269 | jlugo | Preferred pharmacy updated. |
| 2016-04-13 | 2021819 | dwhite | Pt declined to give SSN. |
| 2016-04-14 | 7038318 | mfofanah | Verified name and DOB at desk. |
| 2016-04-15 | 7041007 | mfofanah | MetroCard given. |
| 2016-04-17 | 7037448 | dwhite | Arrived 25 min late, seen. |
| 2016-04-26 | 2027732 | jlugo | LM to confirm appt. |
| 2016-04-29 | 2038306 | rpatel | Twin brother Hussein also registered, 2030940. Check first name. |
| 2016-07-14 | 2318099 | rpatel | No ID today, reminded to bring. |
| 2016-07-20 | 7031119 | hsantana | Advance directive on file. |
| 2016-08-06 | 2610399 | dwhite | MetroCard given. |
| 2016-08-18 | 2314456 | kreyes | Pt asked for copy of vaccine record. |
| 2016-10-04 | 7015444 | tadams | New ins card, old one termed. |
| 2016-10-18 | 2815254 | tadams | Arrived 25 min late, seen. |
| 2016-11-07 | 7013608 | hsantana | Needs large print. |
| 2016-12-31 | 2817594 | mfofanah | Medicaid recert due, gave pt the number for HRA. |
| 2017-02-23 | 2818673 | dwhite | No ID today, reminded to bring. |
| 2017-02-28 | 2016339 | sbrown | LM to confirm appt. |
| 2017-03-03 | 7028323 | rpatel | Twin sister Adriana also registered, 2042250. Check first name. |
| 2017-03-21 | 7026762 | mfofanah | Portal invite sent. |
| 2017-03-22 | 7044407 | jlugo | Name change after marriage, moved. Cert scanned. |
| 2017-04-24 | 7026903 | cquinn | Preferred pharmacy updated. |
| 2017-07-29 | 7017795 | dwhite | New ins card, old one termed. |
| 2017-08-19 | 2011923 | cquinn | Self pay, sliding fee form given. |
| 2017-08-19 | 2022417 | rpatel | Pt upset about wait, spoke w/ charge RN. |
| 2017-08-29 | 2043808 | jlugo | Self pay, sliding fee form given. |
| 2017-09-07 | 2029409 | jlugo | LM to confirm appt. |
| 2017-09-09 | 2318377 | dwhite | Self pay, sliding fee form given. |
| 2017-10-13 | 2619311 | tadams | Twin sister Hawo also registered, 2830596. Check first name. |
| 2017-10-19 | 2624951 | sbrown | Cell phone off, use home #. |
| 2017-10-22 | 7012919 | cquinn | Arrived 25 min late, seen. |
| 2017-11-03 | 2316761 | mfofanah | Cell phone off, use home #. |
| 2017-11-03 | 2820828 | tadams | Preferred pharmacy updated. |
| 2017-11-08 | 7011917 | sbrown | Copay collected. |
| 2017-12-07 | 2626699 | tadams | Photo taken for chart. |
| 2017-12-16 | 7027539 | kreyes | Preferred pharmacy updated. |
| 2018-02-10 | 2830052 | tadams | Photo taken for chart. |
| 2018-02-16 | 2619507 | cquinn | Pt declined to give SSN. |
| 2018-04-05 | 2328552 | cquinn | Copay collected. |
| 2018-04-07 | 7035350 | jlugo | MetroCard given. |
| 2018-04-08 | 2320680 | sbrown | New ins card, old one termed. |
| 2018-04-15 | 2817814 | sbrown | Wheelchair access needed. |
| 2018-05-01 | 7048283 | jlugo | Self pay, sliding fee form given. |
| 2018-06-03 | 2811395 | kreyes | Returned mail, address confirmed by phone. |
| 2018-06-23 | 2813561 | kreyes | Ins card scanned. |
| 2018-06-28 | 2622044 | rpatel | MetroCard given. |
| 2018-07-07 | 2625707 | jlugo | Copay collected. |
| 2018-07-20 | 2019924 | cquinn | Self pay, sliding fee form given. |
| 2018-07-28 | 2622044 | jlugo | Name change after marriage, moved. Cert scanned. |
| 2018-08-10 | 2024781 | dwhite | Copay collected. |
| 2018-08-15 | 2821860 | dwhite | Pt declined to give SSN. |
| 2018-09-05 | 2016700 | dwhite | Ref from Parkchester, records scanned. |
| 2018-09-05 | 2040588 | rpatel | Copay collected. |
| 2018-10-09 | 2045176 | cquinn | Arrived 25 min late, seen. |
| 2018-10-28 | 2011880 | hsantana | Copay collected. |
| 2018-11-27 | 2829456 | jlugo | Preferred pharmacy updated. |
| 2018-12-19 | 2626136 | kreyes | Ins card scanned. |
| 2018-12-24 | 2324085 | hsantana | Advance directive on file. |

… (422 more rows in the original file)
