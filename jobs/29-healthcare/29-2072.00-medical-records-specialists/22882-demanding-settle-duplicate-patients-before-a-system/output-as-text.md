# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EBHN\_index\_cleanup\_memo.docx

[Open the file](output/EBHN_index_cleanup_memo.docx) · Word document, 39 KB

**Memo**

**To:** Ngozi Carlson, Director, Health Information Management (HIM)

**From:** Omar Li, Corliss

**Date:** November 12, 2026. Index as of November 10, 6:00 PM

**Subject:** Duplicate patients before the conversion

In your index, 89 patients have more than one medical record number, for 94 extra numbers in all. A merge retires the extra number and moves its visits to the one that stays. The two merge nights will retire 60 of them, the most the nights allow. That takes the duplicate rate from **3.8% to 1.4%**. The other 34 are confirmed but must wait until the freeze ends on January 11.

Two things need you:

1.  **Have a care team told today.** The patient admitted on November 6 under number 2086269 is listed with no known allergies. His other number, 7013472, records anaphylaxis to penicillin. We cannot merge the two while he is in the hospital.

2.  **Book two more merge nights for the week of January 11.** The 34 remaining numbers are more than one night holds. If they are not merged before the conversion, they go into the new system.

#### What we found

We decided all 150 tasks in the queue, then checked the whole index for what the matching engine missed.

| **Queue tasks**  | **Count** | **What happens**                                                                  |
|------------------|-----------|-----------------------------------------------------------------------------------|
| Same person      | 79        | 72 can be merged. 7 are blocked by an open visit or by two transfusion histories. |
| Different people | 52        | Both numbers stay. Most are twins, relatives, or people who share a name.         |
| Not settled      | 10        | The records do not decide it. Left alone.                                         |
| Mixed record     | 4         | One number holds two people's visits. Separate first.                             |
| Already closed   | 5         | Merged earlier, or test registrations.                                            |

**The engine missed 15 extra numbers.** They include name changes, first and last names entered in reverse, and newborns registered before they were named.

**Five numbers hold two people's visits**, two of which the engine did not flag. One combines a dialysis patient with a pregnant patient of the same name. 13 visits have to move to the right person, and a provider has to tell us whose one more is. We merged nothing on these numbers.

**One identity may have been used by two people.** Two numbers share a name, birth date, SSN and insurance number, but the blood types differ, and one patient's appendix was already out when the other was admitted with appendicitis. We kept them apart. The privacy officer needs to look into it.

#### Duplicate rate

|                                            | **Before** | **After both nights** |
|--------------------------------------------|------------|-----------------------|
| Active numbers, without test registrations | 2,489      | 2,429                 |
| Confirmed extra numbers                    | 94         | 34                    |
| **Duplicate rate**                         | **3.8%**   | **1.4%**              |

"After" assumes every row loads. As your policy requires, unsettled pairs and mixed records are not counted.

#### How we chose what goes first

87 extra numbers were ready for 60 places. We filled the places in this order:

| **Order**                                 | **Why**                                                                                | **Numbers** |
|-------------------------------------------|----------------------------------------------------------------------------------------|-------------|
| 1\. Visit booked November 20 to 24        | Only the first night comes before these visits.                                        | 8           |
| 2\. Safety information on one number only | A serious allergy, warfarin or a transfusion history is missing from the other number. | 16          |
| 3\. Visit booked by January 11            | No merge can run again before the patient is seen.                                     | 30          |
| 4\. Both numbers used in the past year    | The chart is being split now.                                                          | 4           |
| 5\. Most recently seen                    | Filled the last two places.                                                            | 2           |

No patient left for January has a visit booked before January 11. Across the index, 13 patients have a serious allergy or warfarin recorded on only one of their numbers. Twelve are merged on the first night; the other is the inpatient above. **A merge puts both lists on one chart but does not decide which is right, so a provider must confirm each one.**

#### What your people have to do

| **Who**                          | **What**                                                                                                                                                                                                                | **By**                               |
|----------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| HIM, with the treating providers | Warn four departments of an allergy recorded on the patient's other number: surgery on November 20 (latex), surgery on November 23 (penicillin), GI on November 24 (penicillin), imaging on November 24 (contrast dye). | Nov 19                               |
| Sven Mills, Interfaces           | Run the file as sent, at 11 PM on November 19 and 24. Send HIM any rejected rows the next morning.                                                                                                                      | Nov 20, Nov 25                       |
| Tammy Bailey, Patient Access     | Each merge night, tell HIM if a patient in the file is in the ED or admitted. That row will be rejected and must wait for January.                                                                                      | 9 PM, Nov 19 and 24                  |
| George Jordan, Privacy           | Look into the possible identity misuse.                                                                                                                                                                                 | Nov 20                               |
| HIM                              | Separate the five mixed records. Patient Access issues one new number.                                                                                                                                                  | Nov 24, or first task after Jan 11   |
| Tammy Bailey, Patient Access     | Get ID from nine pairs of patients we could not settle. Close an ED visit left open since March. Tell HIM when three patients now in the hospital go home.                                                              | Dec 18                               |
| George Jordan, Privacy           | Decide on one confidential registration. HIM leaves it as it is.                                                                                                                                                        | Dec 18                               |
| Austin Bryant, Transfusion       | Settle three patients who have a transfusion history on both numbers.                                                                                                                                                   | Dec 18                               |
| HIM, with the treating providers | Confirm the allergy or drug list for the 12 patients merged on the first night.                                                                                                                                         | Each patient's next visit, or Dec 18 |

The workbook gives names, reasons and encounter numbers for everything above.

## EBHN\_MERGE\_202611.csv

[Open the file](output/EBHN_MERGE_202611.csv) · CSV table, 3 KB

| NIGHT | SET\_ID | RETIRE\_MRN | SURVIVE\_MRN | KEEP\_LAST | KEEP\_FIRST | KEEP\_DOB | KEEP\_SEX | KEEP\_SSN4 |
|---|---|---|---|---|---|---|---|---|
| 1 | S01 | 7048510 | 2054042 | MANCUSO | THERESA | 19701008 | F | 1322 |
| 1 | S02 | 7015309 | 2087209 | WASHINGTON | KATHERINE | 19620919 | F | 5805 |
| 1 | S03 | 7031864 | 2077493 | RIVERA | WILLIAM | 19580521 | M | 2953 |
| 1 | S04 | 2055609 | 2036603 | FERRER | JOSE | 19590614 | M | 7030 |
| 1 | S05 | 2052224 | 2628041 | DELGADO ORTIZ | MIGDALIA | 19630604 | F | 3146 |
| 1 | S05 | 7029387 | 2628041 | DELGADO ORTIZ | MIGDALIA | 19630604 | F | 3146 |
| 1 | S06 | 2335676 | 2015959 | PENA | ALTAGRACIA | 19540705 | F | 1043 |
| 1 | S07 | 7031586 | 2081444 | RUIZ | FRANCISCO | 19531120 | M | 2523 |
| 1 | S08 | 7042364 | 2060459 | ALVARADO-PENA | YESENIA | 19880319 | F | 3135 |
| 1 | S09 | 2066523 | 2314630 | HERNANDEZ CRUZ | GUADALUPE | 19711221 | F | 3840 |
| 1 | S10 | 2091619 | 7020151 | ESPOSITO | GIOVANNA | 19401110 | F | 4397 |
| 1 | S11 | 2329170 | 2100841 | PETTIFORD | DWAYNE | 19860309 | M | 7851 |
| 1 | S12 | 2329491 | 2076531 | JANKOWSKI | STANISLAW | 19451109 | M | 7428 |
| 1 | S12 | 7024051 | 2076531 | JANKOWSKI | STANISLAW | 19451109 | M | 7428 |
| 1 | S13 | 7039148 | 2055238 | LOMBARDI | VINCENT | 19550928 | M | 8049 |
| 1 | S14 | 2833819 | 2619163 | FOFANA | MARIAMA | 19870917 | F | 0785 |
| 1 | S15 | 7050005 | 2635981 | UDDIN | MOHAMMED | 19751024 | M | 3450 |
| 1 | S16 | 7040804 | 2653419 | GOLDBERG | MOISHE | 19440213 | M | 9881 |
| 1 | S17 | 2318155 | 2835394 | HENDERSON | PATRICIA | 19510904 | F | 2665 |
| 1 | S18 | 2073666 | 2318664 | ROBINSON | ELIZABETH | 19381028 | F | 4864 |
| 1 | S19 | 2040588 | 2841359 | CAMPBELL | DESMOND | 19560528 | M | 6331 |
| 1 | S20 | 2325447 | 2056703 | BRATHWAITE | EVERTON | 19640903 | M | 7061 |
| 1 | S21 | 7035680 | 2330503 | MCALLISTER | ROBERT | 19471207 | M | 4384 |
| 1 | S22 | 2053397 | 2312418 | GUZMAN | WILFREDO | 19481105 | M | 1327 |
| 1 | S23 | 2838235 | 2033436 | ADDO | ADWOA | 19920822 | F | 5876 |
| 1 | S24 | 2932007 | 2029269 | ZHENG | MEILING | 19840414 | F | 3327 |
| 1 | S25 | 7046329 | 2642636 | TRAN | NGOC LAN | 19680128 | F | 6164 |
| 1 | S26 | 2064547 | 2831725 | TRAORE | KADIATOU | 19960410 | F | 0577 |
| 1 | S26 | 2345832 | 2831725 | TRAORE | KADIATOU | 19960410 | F | 0577 |
| 1 | S27 | 7022996 | 2054581 | BROWN | KEISHA | 19780921 | F | 8344 |
| 2 | S28 | 2639462 | 2322099 | ACEVEDO | CHRISTOPHER | 20090805 | M | 3013 |
| 2 | S29 | 2348183 | 2628793 | AMADI | EMEKA | 19810719 | M | 6717 |
| 2 | S30 | 2347530 | 2081636 | ROSARIO | JAYDEN | 20240218 | M |   |
| 2 | S31 | 2065344 | 2824427 | CABRERA DIAZ | NELSON | 19670409 | M | 8178 |
| 2 | S32 | 2910898 | 2025882 | SIMPSON | LATASHA | 19810305 | F | 2452 |
| 2 | S33 | 2831617 | 2617939 | CHEN | GUIYING | 19550311 | F | 8973 |
| 2 | S34 | 2049946 | 2815028 | GJONAJ | BESNIK | 19800802 | M | 9636 |
| 2 | S35 | 2065771 | 2327696 | CISSE | OUSMANE | 19850709 | M | 5149 |
| 2 | S36 | 7030267 | 2348527 | SHEVCHENKO | ALEKSANDR | 19510927 | M | 6413 |
| 2 | S37 | 7058062 | 2822338 | BELLO | OLUFEMI | 19760425 | M | 1550 |
| 2 | S38 | 7036031 | 2088802 | PETROSYAN | ANAHIT | 19670708 | F | 5999 |
| 2 | S39 | 7047894 | 2840942 | SANTIAGO | MARIA | 19500422 | F | 1107 |
| 2 | S40 | 7034436 | 2066998 | HIGHTOWER | LEROY | 19530330 | M | 2958 |
| 2 | S41 | 2062002 | 2023484 | CORDERO | JAIME | 19640623 | M | 3717 |
| 2 | S42 | 7038935 | 2330807 | ORTEGA-RUIZ | IVELISSE | 19841112 | F | 2192 |
| 2 | S43 | 7022569 | 2631256 | WALSH | EILEEN | 19460826 | F | 3348 |
| 2 | S44 | 2347602 | 2081808 | ROSARIO | JAYLEN | 20240218 | M |   |
| 2 | S45 | 7037778 | 2090330 | RODRIGUEZ SANTOS | MILAGROS | 19730412 | F | 1388 |
| 2 | S46 | 7040393 | 2834888 | MERCADO | XIOMARA | 19910302 | F | 8289 |
| 2 | S47 | 7051307 | 2070202 | RAHIMI | FNU | 19911208 | M | 9144 |
| 2 | S48 | 7027539 | 2348067 | NIKOLLA | ELONA | 19830724 | F | 9806 |
| 2 | S49 | 2639683 | 2014258 | IVANOVA | YEKATERINA | 19720508 | F | 2038 |
| 2 | S50 | 2643833 | 2076075 | OKONJO | AMARA | 20230511 | F |   |
| 2 | S51 | 2082630 | 2313138 | GRANT | SHANICE | 19990401 | F | 3250 |
| 2 | S52 | 2839322 | 2830258 | KOWALCZYK | NATALIE | 19871101 | F | 1937 |
| 2 | S53 | 7052542 | 2616005 | SINGH | HARPREET | 19791024 | F | 9139 |
| 2 | S54 | 7025307 | 2340431 | KHATUN | NASIMA | 19800225 | F | 1709 |
| 2 | S55 | 2929251 | 2817382 | ADEYEMI-BAKARE | OLUWASEUN | 19900424 | M | 1753 |
| 2 | S56 | 7053205 | 2013075 | FEENEY | MARGARET | 19420619 | F | 5803 |

… (1 more rows in the original file)

## EBHN\_patient\_index\_decisions.xlsx

[Open the file](output/EBHN_patient_index_decisions.xlsx) · Excel workbook, 63 KB

**Sheet: Summary**

| Patient index cleanup before conversion |   |   |
|---|---|---|
| Eastchester Bay Health Network. Index as of November 10, 2026, 6:00 PM. Policy HIM-214, revision 6. |   |   |
| Queue decisions | Tasks | Meaning |
| MERGE | 72 | Same person, clear to load |
| MERGE-WAIT | 7 | Same person, something stops the load |
| DIFFERENT | 52 | Different people, leave both numbers |
| HOLD | 10 | Not enough to decide, or not ours to decide |
| MIXED | 4 | One number holds two people, separate first |
| CLOSED | 5 | Already merged, or test registrations |
| All tasks | 150 |   |
| Duplicate rate (HIM-214, section 9) |   | How it is counted |
| Active numbers, without test registrations | 2489 | 2,497 active numbers less 8 test registrations. 63 retired numbers are left out. |
| Surplus numbers before | 94 | Numbers confirmed as a second or third number for the same person. Holds and mixed records are not counted. |
| Rate before | 0.0378 |   |
| Retired on night 1 | 30 | Thursday, November 19, 11:00 PM. Limit 30. |
| Retired on night 2 | 30 | Tuesday, November 24, 11:00 PM. Limit 30. |
| Surplus numbers after | 34 | 27 with no slot before the freeze, 7 that cannot load yet. |
| Active numbers after | 2429 |   |
| Rate after | 0.014 | If every row loads. |
| Order of loading | Numbers | Rule |
| 1. Booked Nov 20-24 | 8 | Night 1 is the last chance before these visits. 7 people. |
| 2. Safety information on one number only | 16 | A life-threatening allergy, HIT, warfarin or a transfusion history is recorded on one number and missing on the other. 15 people. |
| 3. Booked by Jan 11 | 30 | Next visit falls before any merge can run again, taken in date order. Includes one visit on the morning of January 11. |
| 4. Both numbers used in past 12 months | 4 | The chart is being split now. No visit booked by January 11. |
| 5. Most recently seen | 2 | The last slots, by latest visit. |
| Judgment calls |   |   |
| Filler values |   | SSNs 9999, 0000, 1234 and 6789 are stand-ins and were never used as a match. Nor were phone 718-555-0140 (49 numbers) and 2218 Hermany Ave with 718-555-0177 (28 numbers), which are shared. |
| Birth dates that differ |   | Accepted only when one digit is off or day and month are swapped, and a patient-issued number agrees. In DQ-2679, 2690, 2699, 2705 and 2728 the SSN is both that number and the only tie. Only DQ-2699 of these is in the load. |
| Surnames Khatun and Begum (ADD-07) |   | Treated as one name, though no name change is on file. Everything else agrees. If you want the desk to confirm first, tell Sven before November 24 to leave out set S54. |
| First name FNU (DQ-2688) |   | Kept because HIM-214 section 6 takes the name from the passport, the only ID shown. |
| Open visits |   | A set with an open ED, inpatient or observation visit on November 10 was left out of the file, even if the visit may close in time. A rejected row would waste a slot. |
| Moving visits during the freeze |   | We assumed the freeze also stops visit moves and corrections, so those are due by November 24 or wait for January 11. |
| DQ-2717 |   | Names and numbers are withheld on every sheet because the Privacy Office asked for no link. The queue itself still shows them. |
| Sheets |   |   |
| Queue decisions |   | Decision, reason, number that stays and what it waits on, for all 150 tasks |
| Added to queue |   | The same for 15 duplicates and 2 mixed records the engine missed |
| Merge sets |   | Each person once, with details kept and loading order. Matches the load file |
| Mixed records |   | Every visit on the five mixed numbers, by person |
| Waiting |   | What is open, who settles it, by when |
| Clinical alerts |   | Allergy, drug and blood type conflicts for providers |

**Sheet: Queue decisions**

| Every task in the duplicate queue |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 150 tasks in queue order. Set numbers lead to the Merge sets sheet. For a set of three, both tasks name the same number that stays. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Task | Score | MRN A | Name A | Birth date A | MRN B | Name B | Birth date B | Decision | Reason | MRN that stays | MRN to retire | Set | Load | Waiting on |
| DQ-2601 | 99 | 2823094 | ROJAS, MIRELA | 1987-09-22 | 2635402 | RJAS, MIRELA | 1987-09-22 | CLOSED | Already merged 8/17/2023: 2635402 was retired into 2823094. | 2823094 |   |   |   |   |
| DQ-2602 | 99 | 2834536 | RICHARDSON, TERRENCE | 1970-11-20 | 7024366 | RICHARDSON, TERENCE | 1970-11-20 | MERGE | Terrence/Terence, one letter. Birth dates match. Same SSN last four; same phone and address. | 2834536 | 7024366 | S65 | After Jan 11 | A merge slot after Jan 11 |
| DQ-2603 | 99 | 2638445 | HOLLOWAY, DENISE | 1979-10-03 | 2038643 | HOLLOWAY, DENISE | 1979-10-03 | DIFFERENT | Two people under one identity. The appendix was already out on 2038643 in 2/2017, yet 2638445 was admitted with acute appendicitis in 7/2024. Blood types O NEG and B POS; heights 162 and 176 cm. Someone may have used her insurance card on 2638445. Do not merge. The Privacy Office needs to look into … |   |   |   |   | George Jordan, Privacy Office: possible use of her identity |
| DQ-2604 | 99 | 2040588 | CAMPBELL, DESMOND | 1956-05-28 | 2841359 | CAMPBEL, DESMOND | 1956-05-28 | MERGE | Campbell/Campbel, one letter. Birth dates match. Same SSN last four; same phone and address. | 2841359 | 2040588 | S19 | Night 1, Nov 19 |   |
| DQ-2605 | 98 | 2092315 | HOSSEIN, FARZANA | 1986-12-11 | 7018079 | HOSSAIN, FARZANA | 1986-12-11 | MERGE | Hossain/Hossein, spelling. Birth dates match. Same SSN last four; same phone and address. | 2092315 | 7018079 | S72 | After Jan 11 | A merge slot after Jan 11 |
| DQ-2606 | 97 | 2054260 | VEGA, CARMEN | 1991-07-14 | 2640658 | VEGA, CARMEN | 1991-07-14 | MIXED | 2054260 holds two people: a dialysis patient born 4/17/1961 and an obstetric patient born 7/14/1991, whose details replaced hers at the desk on 3/11/2024. The 1991 patient is the one on 2640658. Separate first (see Mixed records). |   |   |   |   | HIM, to separate the visits |
| DQ-2607 | 97 | 2062002 | CORDERO, JAIME | 1964-06-23 | 2023484 | CORDERO, JAMES | 1964-06-23 | MERGE | Jaime/James, the English form of the same name. Birth dates match. Same SSN last four; same phone and address. | 2023484 | 2062002 | S41 | Night 2, Nov 24 |   |
| DQ-2608 | 96 | 2640146 | KRASNIQI, ARTA | 1994-08-07 | 2011880 | KRASNICI, ARTA | 1994-08-07 | MERGE | Krasniqi/Krasnici, one letter. Birth dates match. Same SSN last four; same phone and address. | 2011880 | 2640146 | S63 | After Jan 11 | A merge slot after Jan 11 |
| DQ-2609 | 96 | 2036947 | COLON, DAMARIS L | 1982-02-23 | 2056460 | COLON, DAMARIS | 1982-02-23 | MERGE-WAIT | Same name; the "L" is a middle initial typed in the first-name field. Birth dates match. Same SSN last four; same phone and address. Cannot load: ED visit E44326697 of 3/21/2026 was never closed on 2036947. | 2036947 | 2056460 | S87 | Waiting | Tammy Bailey, Patient Access: Close ED visit E44326697 (opened 3/21/2026, never closed). |
| DQ-2610 | 95 | 2347602 | ROSARIO, JAYLEN | 2024-02-18 | 2347530 | ROSARIO, JAYDEN | 2024-02-18 | DIFFERENT | Twins. Different Medicaid numbers, each has his own birth certificate, and they were seen at overlapping times on 3/5/2024. Jaylen is Baby Boy B (ADD-06); Jayden is Baby Boy A (ADD-05). |   |   |   |   |   |
| DQ-2611 | 93 | 2081808 | ROSARIO, BABY BOY B | 2024-02-18 | 2081636 | ROSARIO, BABY BOY A | 2024-02-18 | DIFFERENT | Twins A and B. Separate nursery stays and different Medicaid numbers. |   |   |   |   |   |
| DQ-2612 | 91 | 2617032 | DOUGLAS, MARTA | 1968-04-17 | 7042116 | DOUGLAS, MARTA | 1968-04-27 | CLOSED | Already merged 8/3/2018: 7042116 was retired into 2617032. | 2617032 |   |   |   |   |
| DQ-2613 | 91 | 2030512 | RAHMAN, MOHAMMED | 1978-01-01 | 2846163 | RAHMAN, MOHAMMED | 1978-01-01 | HOLD | Same name and 1/1/1978 birth date, but nothing else ties them: no real SSN on either (9999), different addresses, and the shared phone 718-555-0140 is on 49 numbers, so it is not his own. |   |   |   |   | Tammy Bailey, Patient Access: Photo ID or full SSN from each patient. 2030512 has a visit on 11/16/2026 at 8:15 AM: ask then. |
| DQ-2614 | 91 | 7034436 | HIGHTOWER, LEROI | 1953-03-30 | 2066998 | HIGHTOWER, LEROY | 1953-03-30 | MERGE | Leroy/Leroi, spelling. Birth dates match. Same SSN last four and Medicare number. Clinical check: the right leg was amputated below the knee (coded 2017, 2019); the 2022 ulcer is on the left foot, so the charts agree. | 2066998 | 7034436 | S40 | Night 2, Nov 24 |   |
| DQ-2615 | 90 | 2041524 | OKEKE, IFEOMA | 1985-10-24 | 2337948 | OKEKE, IFY | 1985-10-24 | MERGE-WAIT | Ify is short for Ifeoma. Birth dates match. Same SSN last four; same phone and address. Cannot load: both numbers have a transfusion history. | Undecided | Undecided | S88 | Waiting | Austin Bryant, Transfusion Service: Both numbers have a transfusion history. Decide which history the blood bank keeps and combine it. |
| DQ-2616 | 90 | 2830113 | WALKER, JAMES | 1969-05-20 | 2633481 | WALKER, JAMES | 1969-05-20 | HOLD | Same name and birth date, but the shared address and phone (2218 Hermany Ave, 718-555-0177) are on 28 numbers, so they are not his own. One has no SSN and neither has shown ID. |   |   |   |   | Tammy Bailey, Patient Access: Photo ID, and the missing SSN or insurance number. |
| DQ-2617 | 90 | 2038057 | BATISTA, JOHANNA | 1986-11-05 | 2634726 | BATISTA NUNEZ, JOHANNA | 1986-11-05 | MERGE | Batista/Batista Nunez, second surname added. Birth dates match. Same SSN last four and Empire BCBS member number; same phone and address. Clinical check: tubal sterilization 2016, ectopic pregnancy 2020 coded with the sterilization, so the charts agree. | 2038057 | 2634726 | S74 | After Jan 11 | A merge slot after Jan 11 |
| DQ-2618 | 90 | 2061064 | ZZTEST, LAB | 1980-01-01 | 2061128 | ZZTEST, LABTWO | 1980-01-01 | CLOSED | Both are test registrations. |   |   |   |   |   |
| DQ-2619 | 89 | 2828223 | BAPTISTE, JEAN-ROBERT | 1961-07-27 | 2637096 | JEAN-BAPTISTE, ROBERT | 1961-07-27 | MERGE | Jean-Robert Baptiste/Robert Jean-Baptiste, the same names in a different order. Birth dates match. Same SSN last four; same phone and address. | 2828223 | 2637096 | S77 | After Jan 11 | A merge slot after Jan 11 |
| DQ-2620 | 89 | 2822338 | BELLO, FEMI | 1976-04-25 | 7058062 | BELLO, OLUFEMI | 1976-04-25 | MERGE | Femi is short for Olufemi. Birth dates match. Same SSN last four; same phone and address. | 2822338 | 7058062 | S37 | Night 2, Nov 24 |   |
| DQ-2621 | 89 | 2060842 | ZZTEST, ADT | 1980-01-01 | 2061045 | ZZTEST, ADTONE | 1980-01-01 | CLOSED | Both are test registrations. |   |   |   |   |   |
| DQ-2622 | 88 | 7018980 | VEGA, CARMEN | 1961-04-17 | 2054260 | VEGA, CARMEN | 1991-07-14 | MIXED | The same mixed number. The patient born 4/17/1961 is the one on 7018980. Once 2054260 is separated, 7018980 and 2054260 become a duplicate to merge; 2054260 would stay. |   |   |   |   | HIM, to separate the visits |
| DQ-2623 | 88 | 2628793 | AMADI, EMEKA | 1981-07-19 | 2348183 | AMADI, EMEKA | 1981-07-19 | MERGE | Same name. Birth dates match. Same SSN last four. Different Medicaid numbers are explained by the desk note of 5/7/2024: the old number closed 3/31/2024 when the case moved. | 2628793 | 2348183 | S29 | Night 2, Nov 24 |   |
| DQ-2624 | 86 | 2030159 | RIVERA, JOSE | 1974-08-15 | 2631501 | RIVERA, JOSE | 1974-08-15 | MIXED | Two people: different SSNs, insurance numbers and IDs. But 2030159 holds one visit of the other man: E43705679, a finger cut sutured at Castle Hill on 4/4/2025 while the patient of 2030159 was an inpatient. Separate first. |   |   |   |   | HIM, to separate the visits |
| DQ-2625 | 86 | 2081636 | ROSARIO, BABY BOY A | 2024-02-18 | 2347602 | ROSARIO, JAYLEN | 2024-02-18 | DIFFERENT | Different twins. Baby Boy A has Jayden's Medicaid number, not Jaylen's. Correct match: ADD-05. |   |   |   |   |   |
| DQ-2626 | 86 | 2347530 | ROSARIO, JAYDEN | 2024-02-18 | 2081808 | ROSARIO, BABY BOY B | 2024-02-18 | DIFFERENT | Different twins. Baby Boy B has Jaylen's Medicaid number, not Jayden's. Correct match: ADD-06. |   |   |   |   |   |
| DQ-2627 | 86 | 2334302 | OSULLIVAN, DEIRDRE | 1949-10-21 | 2312624 | O'SULLIVAN, DEIRDRE | 1949-10-21 | MERGE | O'Sullivan with and without the apostrophe. Birth dates match. Same Medicare number; same phone and address. | 2312624 | 2334302 | S57 | Night 2, Nov 24 |   |
| DQ-2628 | 85 | 2075564 | VUKAJ, AGRON | 1971-10-15 | 2821036 | VUKAI, AGRON | 1971-10-15 | MERGE-WAIT | Vukaj/Vukai, one letter. Birth dates match. Same SSN last four and Medicaid number. Cannot load: in observation since 11/9/2026 (E44943665, on 2075564). | 2821036 | 2075564 | S83 | Waiting | Tammy Bailey, Patient Access: Tell HIM when observation stay E44943665 is closed. |
| DQ-2629 | 85 | 7020151 | ESPOSITO, GIOVANNA | 1940-11-10 | 2091619 | ESPOSITO, JOANNA | 1940-11-10 | MERGE | Giovanna/Joanna, the English form of the same name. Birth dates match. Same Medicare number; same phone and address. | 7020151 | 2091619 | S10 | Night 1, Nov 19 |   |
| DQ-2630 | 85 | 2042250 | NIEVES, ADRIANA | 2004-12-26 | 7028323 | NIEVES, ADRIAN | 2004-12-26 | DIFFERENT | Twins, a girl and a boy; desk note confirms. Different SSNs and insurance numbers issued to each; each has shown their own government ID. |   |   |   |   |   |
| DQ-2631 | 84 | 7046808 | CRUZ, EMELY | 2013-10-19 | 2836762 | CRUZ, EMILY | 2013-10-19 | DIFFERENT | Twins; desk note confirms. Different SSNs and Medicaid numbers issued to each; each has shown their own birth certificate. |   |   |   |   |   |
| DQ-2632 | 84 | 2052794 | SAUNDERS, GLORIA | 1952-05-18 | 2015256 | SANDERS, GLORIA | 1952-05-18 | MERGE-WAIT | Saunders/Sanders, one letter. Birth dates match. Same SSN last four and Medicare number. Cannot load: both numbers have a transfusion history. | Undecided | Undecided | S89 | Waiting | Austin Bryant, Transfusion Service: Both numbers have a transfusion history. Decide which history the blood bank keeps and combine it. |
| DQ-2633 | 84 | 7040633 | LINDO, BEVERLY | 1957-10-16 | 2846103 | LINDO, BEV | 1957-10-16 | CLOSED | 7040633 was retired into 2023748 on 9/14/2022. The live question is 2023748 and 2846103, the same person: see ADD-04. | 2023748 |   |   |   |   |
| DQ-2634 | 84 | 2053154 | CHOUDHURY, REZAUL | 1968-11-01 | 2621655 | CHOWDHURY, REZAUL | 1968-11-01 | MERGE | Chowdhury/Choudhury, spelling. Birth dates match. Same SSN last four and 1199SEIU member number. | 2621655 | 2053154 | S82 | After Jan 11 | A merge slot after Jan 11 |
| DQ-2635 | 84 | 2057565 | ISLAM, NAZMA B | 1974-11-02 | 2829078 | ISLAM, NAZMA | 1974-11-02 | MERGE | Same name; the "B" is a middle initial. Birth dates match. Same SSN last four. Part of a set of three with 7035623. | 2829078 | 2057565 | S80 | After Jan 11 | A merge slot after Jan 11 |
| DQ-2636 | 84 | 2082630 | GRANT, SHANIECE | 1999-04-01 | 2313138 | GRANT, SHANICE | 1999-04-01 | MERGE | Shanice/Shaniece, spelling. Birth dates match. Same SSN last four. | 2313138 | 2082630 | S51 | Night 2, Nov 24 |   |
| DQ-2637 | 83 | 2025882 | SIMPSON, LATASHA | 1981-03-05 | 2910898 | SIMPSON, LATASHA | 1981-03-05 | MERGE | Same name. Birth dates match. Same phone and address. | 2025882 | 2910898 | S32 | Night 2, Nov 24 |   |
| DQ-2638 | 83 | 7023090 | CHAMBERS, LINDA | 1961-01-29 | 2331722 | CHAMBERS, LYNDA | 1961-01-29 | DIFFERENT | Merged 5/2023 and unmerged 6/8/2023: both seen and ID checked at the desk. Different Medicare numbers. |   |   |   |   |   |
| DQ-2639 | 83 | 2053397 | GUSMAN, WILFREDO | 1948-11-05 | 2312418 | GUZMAN, WILFREDO | 1948-11-05 | MERGE | Guzman/Gusman, one letter. Birth dates match. Same Medicare number; same phone and address. | 2312418 | 2053397 | S22 | Night 1, Nov 19 |   |
| DQ-2640 | 83 | 2065771 | CISSE, OUSMANE | 1985-07-09 | 2327696 | CISSÉ, OUSMANE | 1985-07-09 | MERGE | Cisse with and without the accent. Birth dates match. Same phone and address. | 2327696 | 2065771 | S35 | Night 2, Nov 24 |   |
| DQ-2641 | 83 | 2348067 | NICOLLA, ELONA | 1983-07-24 | 7027539 | NIKOLLA, ELONA | 1983-07-24 | MERGE | Nikolla/Nicolla, spelling. Birth dates match. Same SSN last four and Medicaid number. | 2348067 | 7027539 | S48 | Night 2, Nov 24 |   |
| DQ-2642 | 82 | 7013472 | PAGAN, ERNEST | 1950-12-10 | 2086269 | PAGAN, ERNESTO | 1950-12-10 | MERGE-WAIT | Ernesto/Ernest, the English form of the same name. Birth dates match. Same SSN last four and Medicare number. Cannot load: inpatient since 11/6/2026 (E44940520, on 2086269). The penicillin anaphylaxis is only on 7013472. | 2086269 | 7013472 | S84 | Waiting | Tammy Bailey, Patient Access: Tell HIM when inpatient stay E44940520 is closed. |
| DQ-2643 | 82 | 2314630 | HERNANDEZ CRUZ, GUADALUPE | 1971-12-21 | 2066523 | HERNANDEZ, LUPE | 1971-12-21 | MERGE | Lupe is short for Guadalupe; second surname dropped. Birth dates match. Same SSN last four; same phone and address. | 2314630 | 2066523 | S09 | Night 1, Nov 19 |   |
| DQ-2644 | 82 | 2329491 | JANKOWSKI, STANLEY | 1945-11-09 | 7024051 | JANKOWSKI, STANISLAW | 1945-11-09 | MERGE | Stanley is the English form of Stanislaw. Birth dates match. Same SSN last four. Part of a set of three with 2076531. | 2076531 | 2329491, 7024051 | S12 | Night 1, Nov 19 |   |
| DQ-2645 | 82 | 7039148 | LOMBARDI, VINNY | 1955-09-28 | 2055238 | LOMBARDI, VINCENT | 1955-09-28 | MERGE | Vinny is short for Vincent. Birth dates match. Same SSN last four and Medicare number. | 2055238 | 7039148 | S13 | Night 1, Nov 19 |   |
| DQ-2646 | 82 | 2325447 | BRATHWAITE, EVERTON | 1964-09-03 | 2056703 | BRATHWAITE, EVERTON | 1964-09-03 | MERGE | Same name. Birth dates match. Same SSN last four and Empire BCBS member number. Blood type O POS (2016) and A POS (2022) is explained by the stem cell transplant coded from 2020 (Z94.84). | 2056703 | 2325447 | S20 | Night 1, Nov 19 |   |
| DQ-2647 | 81 | 2020707 | REILLY, SEAN | 1988-07-08 | 2053561 | REILLY, SHANE | 1988-07-08 | DIFFERENT | Same birth date and household, possibly twins. Different SSNs and insurance numbers issued to each; each has shown their own government ID. |   |   |   |   |   |
| DQ-2648 | 81 | 2060459 | ALVARADO-PENA, YESENIA | 1988-03-19 | 7042364 | ALVARADO, YESENIA | 1988-03-19 | MERGE | Alvarado-Pena/Alvarado, second surname dropped. Birth dates match. Same SSN last four and Medicaid number. | 2060459 | 7042364 | S08 | Night 1, Nov 19 |   |
| DQ-2649 | 81 | 2636594 | KONE, AMINATA | 1993-06-22 | 7043468 | KONE, AMINATOU | 1993-06-22 | MERGE | Aminata/Aminatou, forms of one name. Birth dates match. Same SSN last four. | 2636594 | 7043468 | S60 | After Jan 11 | A merge slot after Jan 11 |
| DQ-2650 | 81 | 2626060 | FIGUEROA, HECTOR | 1966-01-10 | 7019472 | FIGUEROA, ECTOR | 1966-01-10 | MERGE | Hector/Ector, first letter dropped. Birth dates match. Same SSN last four. Part of a set of three with 2067963. | 2626060 | 7019472 | S70 | After Jan 11 | A merge slot after Jan 11 |
| DQ-2651 | 81 | 2052224 | DELGADO ORTIZ, MIGDALIA | 1963-06-04 | 7029387 | DELGADO, MIGDALIA | 1963-06-04 | MERGE | Delgado Ortiz/Delgado, second surname dropped. Birth dates match. Same SSN last four. Part of a set of three with 2628041 (ADD-02). | 2628041 | 2052224, 7029387 | S05 | Night 1, Nov 19 |   |
| DQ-2652 | 81 | 2619311 | MOHAMED, HAWA | 1997-03-19 | 2830596 | MOHAMED, HAWO | 1997-03-19 | DIFFERENT | Twins; desk note confirms. Different SSNs and Medicaid numbers issued to each; each has shown their own government ID. |   |   |   |   |   |
| DQ-2653 | 80 | 2044573 | TORRES, MIGUEL | 1968-12-02 | 2333408 | TORRES, MIGUEL | 1968-12-02 | DIFFERENT | In two places at once: 2044573 was an inpatient at EBH 3/3-3/9/2023 while 2333408 was seen at Westchester Square dental on 3/6/2023. |   |   |   |   |   |
| DQ-2654 | 80 | 2652620 | THOMPSON, KAYLEE | 2015-09-14 | 2039511 | THOMPSON, KAYLA | 2015-09-14 | HOLD | Same birth date and household, but under 18 the household does not count. Kayla and Kaylee could be twins. Neither has a birth certificate, SSN or shared insurance number. |   |   |   |   | Tammy Bailey, Patient Access: Birth certificate for each name, from the parent. |
| DQ-2655 | 80 | 2065344 | CABRERA DIAZ, NELSON | 1967-04-09 | 2824427 | CABRERA, NELSON | 1967-04-09 | MERGE | Cabrera Diaz/Cabrera, second surname dropped. Birth dates match. Same Medicaid number. The nurse-line call (9/11/2024) and lab specimen (9/12/2024) during the 9/9-9/15/2024 admission did not need the patient present, so they do not rule it out. | 2824427 | 2065344 | S31 | Night 2, Nov 24 |   |
| DQ-2656 | 80 | 7022996 | BROWN-LEWIS, KEISHA | 1978-09-21 | 2054581 | BROWN, KEISHA | 1978-09-21 | MERGE | Brown-Lewis/Brown, second surname dropped. Birth dates match. Same SSN last four and Medicaid number. | 2054581 | 7022996 | S27 | Night 1, Nov 19 |   |
| DQ-2657 | 79 | 2835394 | HENDERSON, PATRICIA | 1951-09-04 | 2318155 | HENDERSEN, PAT | 1951-09-04 | MERGE | Pat is short for Patricia; Henderson/Hendersen. Birth dates match. Same Medicare number; same phone and address. | 2835394 | 2318155 | S17 | Night 1, Nov 19 |   |

… (93 more rows in the original file)

**Sheet: Added to queue**

| Duplicates and mixed records the engine did not flag |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 15 duplicate numbers and 2 mixed records, found by checking the whole index against insurance numbers, SSNs, desk comments, the change log and the visits. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Our no. | MRN A | Name A | Birth date A | MRN B | Name B | Birth date B | Decision | Reason | MRN that stays | MRN to retire | Set | Load | Waiting on |
| ADD-01 | 2013075 | DOYLE, PEGGY | 1942-06-19 | 7053205 | FEENEY, MARGARET | 1942-06-19 | MERGE | Margaret Feeney was Peggy Doyle: desk note of 3/6/2019 says she remarried, was Doyle and goes by Peggy. Birth dates match. Same Medicare number; same phone and address. | 2013075 | 7053205 | S56 | Night 2, Nov 24 |   |
| ADD-02 | 2628041 | ORTIZ, MIGDALIA | 1963-06-04 | 2052224 | DELGADO ORTIZ, MIGDALIA | 1963-06-04 | MERGE | Third number for Migdalia Delgado Ortiz (with DQ-2651), registered as Ortiz. Birth dates match. Same Medicaid number. | 2628041 | 2052224 | S05 | Night 1, Nov 19 |   |
| ADD-03 | 2345832 | TOURE, KADIATOU | 1996-04-10 | 2064547 | TRAORE, KADIATOU | 1996-04-10 | MERGE | Third number for Kadiatou Traore (with DQ-2676). Desk note of 9/7/2023: last name is Traore, "Toure" came over on the referral. Birth dates match. Same Aetna member number. | 2831725 | 2345832, 2064547 | S26 | Night 1, Nov 19 |   |
| ADD-04 | 2023748 | LINDO, BEVERLEY | 1957-10-16 | 2846103 | LINDO, BEV | 1957-10-16 | MERGE | Bev is short for Beverley. The engine matched 2846103 only to the number retired in 2022 (DQ-2633). Birth dates match. Same Medicare number. | 2023748 | 2846103 | S58 | After Jan 11 | A merge slot after Jan 11 |
| ADD-05 | 2081636 | ROSARIO, BABY BOY A | 2024-02-18 | 2347530 | ROSARIO, JAYDEN | 2024-02-18 | MERGE | Baby Boy A is Jayden: the nursery number carries his own Medicaid number. Birth dates match. Same Medicaid number. | 2081636 | 2347530 | S30 | Night 2, Nov 24 |   |
| ADD-06 | 2081808 | ROSARIO, BABY BOY B | 2024-02-18 | 2347602 | ROSARIO, JAYLEN | 2024-02-18 | MERGE | Baby Boy B is Jaylen: the nursery number carries his own Medicaid number. Birth dates match. Same Medicaid number. | 2081808 | 2347602 | S44 | Night 2, Nov 24 |   |
| ADD-07 | 2340431 | KHATUN, NASIMA | 1980-02-25 | 7025307 | BEGUM, NASIMA | 1980-02-25 | MERGE | Nasima Khatun and Nasima Begum. Khatun and Begum are titles that Bengali women use as surnames, often one for the other. Same first name, birth date, Cigna member number and ibuprofen reaction. | 2340431 | 7025307 | S54 | Night 2, Nov 24 |   |
| ADD-08 | 2348527 | SHEVCHENKO, ALEKSANDR | 1951-09-27 | 7030267 | CHEVCHENKO, SASHA | 1952-09-27 | MERGE | Sasha is short for Aleksandr; Shevchenko/Chevchenko. Birth dates 9/27/1951 and 9/27/1952 differ by one digit, a keying error. Same Medicare number. | 2348527 | 7030267 | S36 | Night 2, Nov 24 |   |
| ADD-09 | 2642636 | TRAN, NGOC LAN | 1968-01-28 | 7046329 | LAN, TRAN | 1968-01-28 | MERGE | Tran Ngoc Lan with first and last names reversed. Birth dates match. Same Medicaid number. | 2642636 | 7046329 | S25 | Night 1, Nov 19 |   |
| ADD-10 | 2817382 | BAKARE, SEUN | 1990-04-24 | 2929251 | ADEYEMI-BAKARE, OLUWASEUN | 1990-04-24 | MERGE | Seun is short for Oluwaseun; Adeyemi-Bakare/Bakare. Birth dates match. Same Medicaid number. | 2817382 | 2929251 | S55 | Night 2, Nov 24 |   |
| ADD-11 | 2054042 | MANCUSO, THERESA | 1970-10-08 | 7048510 | HALE, TERRY | 1970-10-08 | MERGE | Theresa Mancuso was Terry Hale: desk note of 9/19/2019 gives Hale as her earlier married name. Birth dates match. Same SSN last four. | 2054042 | 7048510 | S01 | Night 1, Nov 19 |   |
| ADD-12 | 2090330 | RODRIGUEZ SANTOS, MILAGROS | 1973-04-12 | 7037778 | SANTOS, MILAGROS | 1973-04-12 | MERGE | Rodriguez Santos/Santos, first surname dropped. Birth dates match. Same SSN last four; same phone and address. | 2090330 | 7037778 | S45 | Night 2, Nov 24 |   |
| ADD-13 | 2617939 | GUIYING, CHEN | 1955-11-03 | 2831617 | CHEN, GUIYING | 1955-03-11 | MERGE | Chen Guiying with first and last names reversed. Birth dates 11/3/1955 and 3/11/1955 are day and month swapped. Same SSN last four; same phone and address. | 2617939 | 2831617 | S33 | Night 2, Nov 24 |   |
| ADD-14 | 2830258 | BRENNAN, NATALIE | 1987-11-01 | 2839322 | KOWALCZYK, NATALIE | 1987-11-01 | MERGE | Natalie Kowalczyk was Natalie Brennan: desk note of 10/14/2021 on the new number. Birth dates match. Same SSN last four. | 2830258 | 2839322 | S52 | Night 2, Nov 24 |   |
| ADD-15 | 2330807 | ORTEGA-RUIZ, IVELISSE | 1984-11-12 | 7038935 | CINTRON, IVELISSE | 1984-11-12 | MERGE | Ivelisse Ortega-Ruiz was Ivelisse Cintron: on 11/10/2019 her name was changed by court order on 2330807, whose old surname, phone and address are the ones on 7038935. Birth dates match. | 2330807 | 7038935 | S42 | Night 2, Nov 24 |   |
| ADD-16 | 2639422 | CAMARA, FATOUMATA | 1995-03-16 | 2091483 | CAMARA, AISSATA | 2025-06-10 | MIXED | Not a duplicate: mother and daughter. Four of the baby's pediatric visits are on the mother's number. See Mixed records. |   |   |   |   | HIM, to separate the visits |
| ADD-17 | 2830561 | DIALLO, ABDOULAYE | 1996-10-19 | None |   |   | MIXED | Two men of the same name, born 5/2/1970 and 10/19/1996. The second man's details replaced the first man's at the desk on 1/22/2025. See Mixed records. |   |   |   |   | HIM, to separate the visits; Patient Access, for a new number |

**Sheet: Merge sets**

| The 89 people with more than one number, in the order chosen |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per person. Nights 1 and 2 match the load file. "After Jan 11" rows are in the order to load them next. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set | Load | Why this place | MRN that stays | MRN to retire | Numbers retired | Rule for which stays | Name kept | Birth date kept | Sex | SSN last four | Name, birth date and sex taken from | Priority facts | Tasks |
| S01 | Night 1, Nov 19 | 1. Booked Nov 20-24 | 2054042 | 7048510 | 1 | 5.2 Hospital over Tremont | MANCUSO, THERESA | 1970-10-08 | F | 1322 | US Passport 5/9/2022, on 2054042 | Surgery booked 11/20/2026 on 2054042; latex anaphylaxis recorded only on 7048510 | ADD-11 |
| S02 | Night 1, Nov 19 | 1. Booked Nov 20-24 | 2087209 | 7015309 | 1 | 5.2 Hospital over Tremont | WASHINGTON, KATHERINE | 1962-09-19 | F | 5805 | IDNYC 2/6/2025, on 7015309 | Cardiology booked 11/20/2026 on 2087209 | DQ-2673 |
| S03 | Night 1, Nov 19 | 1. Booked Nov 20-24 | 2077493 | 7031864 | 1 | 5.2 Hospital over Tremont | RIVERA, WILLIAM | 1958-05-21 | M | 2953 | NYS ID 9/26/2025, on 7031864 | Surgery booked 11/23/2026 on 2077493; penicillin anaphylaxis recorded only on 7031864 | DQ-2684 |
| S04 | Night 1, Nov 19 | 1. Booked Nov 20-24 | 2036603 | 2055609 | 1 | 5.3 Issued first | FERRER, JOSE | 1959-06-14 | M | 7030 | US Passport 1/27/2022, on 2055609 | Infusion booked 11/23/2026 on 2055609 | DQ-2693 |
| S05 | Night 1, Nov 19 | 1. Booked Nov 20-24 | 2628041 | 2052224, 7029387 | 2 | 5.3 Issued first | DELGADO ORTIZ, MIGDALIA | 1963-06-04 | F | 3146 | NYS DL 10/10/2025, on 2052224 | GI booked 11/24/2026 on 2628041; penicillin anaphylaxis recorded only on 2052224 | DQ-2651, ADD-02 |
| S06 | Night 1, Nov 19 | 1. Booked Nov 20-24 | 2015959 | 2335676 | 1 | 5.3 Issued first | PENA, ALTAGRACIA | 1954-07-05 | F | 1043 | NYS DL 8/24/2021, on 2335676 | Surgery booked 11/24/2026 on 2335676 | DQ-2678 |
| S07 | Night 1, Nov 19 | 1. Booked Nov 20-24 | 2081444 | 7031586 | 1 | 5.2 Hospital over Tremont | RUIZ, FRANCISCO | 1953-11-20 | M | 2523 | NYS DL 2/19/2025, on 7031586 | Imaging booked 11/24/2026 on 2081444; contrast dye anaphylaxis recorded only on 7031586 | DQ-2680 |
| S08 | Night 1, Nov 19 | 2. Safety information on one number only | 2060459 | 7042364 | 1 | 5.2 Hospital over Tremont | ALVARADO-PENA, YESENIA | 1988-03-19 | F | 3135 | NYS ID 12/30/2022, on 2060459 | L&amp;D booked 12/2/2026 on 2060459; penicillin anaphylaxis recorded only on 7042364 | DQ-2648 |
| S09 | Night 1, Nov 19 | 2. Safety information on one number only | 2314630 | 2066523 | 1 | 5.3 Issued first | HERNANDEZ CRUZ, GUADALUPE | 1971-12-21 | F | 3840 | NYS ID 7/19/2022, on 2314630 | OB/GYN booked 12/9/2026 on 2066523; latex anaphylaxis recorded only on 2314630 | DQ-2643 |
| S10 | Night 1, Nov 19 | 2. Safety information on one number only | 7020151 | 2091619 | 1 | 5.1 Has the transfusion history | ESPOSITO, GIOVANNA | 1940-11-10 | F | 4397 | NYS DL 8/26/2025, on 7020151 | Primary Care booked 12/15/2026 on 2091619; sulfa, Stevens-Johnson syndrome recorded only on 7020151; transfusion history only on 7020151 | DQ-2629 |
| S11 | Night 1, Nov 19 | 2. Safety information on one number only | 2100841 | 2329170 | 1 | 5.1 Has the transfusion history | PETTIFORD, DWAYNE | 1986-03-09 | M | 7851 | NYS DL 3/12/2024, on 2329170 | GI booked 12/17/2026 on 2100841; transfusion history only on 2100841 | DQ-2750 |
| S12 | Night 1, Nov 19 | 2. Safety information on one number only | 2076531 | 2329491, 7024051 | 2 | 5.1 Has the transfusion history | JANKOWSKI, STANISLAW | 1945-11-09 | M | 7428 | NYS ID 10/9/2025, on 7024051 | Primary Care booked 12/17/2026 on 2076531; transfusion history only on 2076531 | DQ-2644, DQ-2719 |
| S13 | Night 1, Nov 19 | 2. Safety information on one number only | 2055238 | 7039148 | 1 | 5.2 Hospital over Tremont | LOMBARDI, VINCENT | 1955-09-28 | M | 8049 | NYS DL 2/21/2025, on 2055238 | Dental booked 12/29/2026 on 2055238; penicillin anaphylaxis recorded only on 7039148 | DQ-2645 |
| S14 | Night 1, Nov 19 | 2. Safety information on one number only | 2619163 | 2833819 | 1 | 5.3 Issued first | FOFANA, MARIAMA | 1987-09-17 | F | 0785 | NYS ID 1/13/2026, on 2619163 | Cardiology booked 1/6/2027 on 2833819; aspirin anaphylaxis recorded only on 2619163 | DQ-2689 |
| S15 | Night 1, Nov 19 | 2. Safety information on one number only | 2635981 | 7050005 | 1 | 5.1 Has the transfusion history | UDDIN, MOHAMMED | 1975-10-24 | M | 3450 | NYS ID 3/23/2023, on 2635981 | Transfusion history only on 2635981 | DQ-2743 |
| S16 | Night 1, Nov 19 | 2. Safety information on one number only | 2653419 | 7040804 | 1 | 5.2 Hospital over Tremont | GOLDBERG, MOISHE | 1944-02-13 | M | 9881 | NYS DL 11/7/2025, on 2653419 | Warfarin recorded only on 7040804 | DQ-2708 |
| S17 | Night 1, Nov 19 | 2. Safety information on one number only | 2835394 | 2318155 | 1 | 5.1 Has the transfusion history | HENDERSON, PATRICIA | 1951-09-04 | F | 2665 | NYS DL 5/26/2022, on 2835394 | Transfusion history only on 2835394 | DQ-2657 |
| S18 | Night 1, Nov 19 | 2. Safety information on one number only | 2318664 | 2073666 | 1 | 5.3 Issued first | ROBINSON, ELIZABETH | 1938-10-28 | F | 4864 | NYS ID 5/27/2025, on 2318664 | Heparin reaction (HIT) recorded only on 2318664 | DQ-2697 |
| S19 | Night 1, Nov 19 | 2. Safety information on one number only | 2841359 | 2040588 | 1 | 5.1 Has the transfusion history | CAMPBELL, DESMOND | 1956-05-28 | M | 6331 | NYS DL 11/29/2024, on 2040588 | Transfusion history only on 2841359 | DQ-2604 |
| S20 | Night 1, Nov 19 | 2. Safety information on one number only | 2056703 | 2325447 | 1 | 5.1 Has the transfusion history | BRATHWAITE, EVERTON | 1964-09-03 | M | 7061 | NYS DL 8/6/2024, on 2056703 | Transfusion history only on 2056703 | DQ-2646 |
| S21 | Night 1, Nov 19 | 2. Safety information on one number only | 2330503 | 7035680 | 1 | 5.2 Hospital over Tremont | MCALLISTER, ROBERT | 1947-12-07 | M | 4384 | NYS ID 8/12/2022, on 7035680 | Penicillin anaphylaxis recorded only on 7035680 | DQ-2670 |
| S22 | Night 1, Nov 19 | 2. Safety information on one number only | 2312418 | 2053397 | 1 | 5.1 Has the transfusion history | GUZMAN, WILFREDO | 1948-11-05 | M | 1327 | NYS ID 3/23/2026, on 2312418 | Transfusion history only on 2312418 | DQ-2639 |
| S23 | Night 1, Nov 19 | 3. Booked by Jan 11 | 2033436 | 2838235 | 1 | 5.3 Issued first | ADDO, ADWOA | 1992-08-22 | F | 5876 | IDNYC 8/19/2022, on 2838235 | Primary Care booked 12/1/2026 on 2838235 | DQ-2749 |
| S24 | Night 1, Nov 19 | 3. Booked by Jan 11 | 2029269 | 2932007 | 1 | 5.3 Issued first | ZHENG, MEILING | 1984-04-14 | F | 3327 | NYS ID 1/21/2026, on 2029269 | Primary Care booked 12/1/2026 on 2932007 | DQ-2744 |
| S25 | Night 1, Nov 19 | 3. Booked by Jan 11 | 2642636 | 7046329 | 1 | 5.2 Hospital over Tremont | TRAN, NGOC LAN | 1968-01-28 | F | 6164 | NYS DL 3/13/2026, on 2642636 | Primary Care booked 12/2/2026 on 7046329 | ADD-09 |
| S26 | Night 1, Nov 19 | 3. Booked by Jan 11 | 2831725 | 2064547, 2345832 | 2 | 5.3 Issued first | TRAORE, KADIATOU | 1996-04-10 | F | 0577 | US Passport 5/20/2025, on 2064547 | Primary Care booked 12/4/2026 on 2064547 | DQ-2676, ADD-03 |
| S27 | Night 1, Nov 19 | 3. Booked by Jan 11 | 2054581 | 7022996 | 1 | 5.2 Hospital over Tremont | BROWN, KEISHA | 1978-09-21 | F | 8344 | IDNYC 12/20/2023, on 2054581 | Primary Care booked 12/4/2026 on 2054581 | DQ-2656 |
| S28 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2322099 | 2639462 | 1 | 5.3 Issued first | ACEVEDO, CHRISTOPHER | 2009-08-05 | M | 3013 | Birth Cert 1/1/2024, on 2322099 | Pediatrics booked 12/8/2026 on 2639462 | DQ-2701 |
| S29 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2628793 | 2348183 | 1 | 5.3 Issued first | AMADI, EMEKA | 1981-07-19 | M | 6717 | IDNYC 5/7/2024, on 2348183 | Primary Care booked 12/9/2026 on 2348183 | DQ-2623 |
| S30 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2081636 | 2347530 | 1 | 5.3 Issued first | ROSARIO, JAYDEN | 2024-02-18 | M |   | Birth Cert 4/16/2024, on 2347530 | Pediatrics booked 12/11/2026 on 2081636 | ADD-05 |
| S31 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2824427 | 2065344 | 1 | 5.3 Issued first | CABRERA DIAZ, NELSON | 1967-04-09 | M | 8178 | NYS DL 12/3/2024, on 2065344 | Primary Care booked 12/15/2026 on 2824427 | DQ-2655 |
| S32 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2025882 | 2910898 | 1 | 5.3 Issued first | SIMPSON, LATASHA | 1981-03-05 | F | 2452 | US Passport 11/18/2022, on 2025882 | Primary Care booked 12/16/2026 on 2910898 | DQ-2637 |
| S33 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2617939 | 2831617 | 1 | 5.3 Issued first | CHEN, GUIYING | 1955-03-11 | F | 8973 | US Passport 11/26/2025, on 2831617 | Primary Care booked 12/16/2026 on 2831617 | ADD-13 |
| S34 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2815028 | 2049946 | 1 | 5.3 Issued first | GJONAJ, BESNIK | 1980-08-02 | M | 9636 | IDNYC 3/15/2022, on 2815028 | Primary Care booked 12/16/2026 on 2049946 | DQ-2699 |
| S35 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2327696 | 2065771 | 1 | 5.3 Issued first | CISSE, OUSMANE | 1985-07-09 | M | 5149 | NYS DL 7/2/2025, on 2065771 | Primary Care booked 12/16/2026 on 2327696 | DQ-2640 |
| S36 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2348527 | 7030267 | 1 | 5.2 Hospital over Tremont | SHEVCHENKO, ALEKSANDR | 1951-09-27 | M | 6413 | NYS DL 3/3/2026, on 2348527 | Primary Care booked 12/16/2026 on 2348527 | ADD-08 |
| S37 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2822338 | 7058062 | 1 | 5.2 Hospital over Tremont | BELLO, OLUFEMI | 1976-04-25 | M | 1550 | NYS ID 12/30/2022, on 7058062 | Primary Care booked 12/17/2026 on 7058062 | DQ-2620 |
| S38 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2088802 | 7036031 | 1 | 5.2 Hospital over Tremont | PETROSYAN, ANAHIT | 1967-07-08 | F | 5999 | US Passport 12/5/2025, on 2088802 | GI booked 12/22/2026 on 2088802 | DQ-2694 |
| S39 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2840942 | 7047894 | 1 | 5.2 Hospital over Tremont | SANTIAGO, MARIA | 1950-04-22 | F | 1107 | IDNYC 12/19/2025, on 7047894 | Primary Care booked 12/23/2026 on 7047894 | DQ-2696 |
| S40 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2066998 | 7034436 | 1 | 5.2 Hospital over Tremont | HIGHTOWER, LEROY | 1953-03-30 | M | 2958 | NYS ID 2/20/2024, on 2066998 | Primary Care booked 12/24/2026 on 7034436 | DQ-2614 |
| S41 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2023484 | 2062002 | 1 | 5.3 Issued first | CORDERO, JAIME | 1964-06-23 | M | 3717 | IDNYC 8/10/2023, on 2062002 | Primary Care booked 12/24/2026 on 2023484 | DQ-2607 |
| S42 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2330807 | 7038935 | 1 | 5.2 Hospital over Tremont | ORTEGA-RUIZ, IVELISSE | 1984-11-12 | F | 2192 | IDNYC 9/23/2025, on 2330807 | Primary Care booked 12/28/2026 on 2330807 | ADD-15 |
| S43 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2631256 | 7022569 | 1 | 5.2 Hospital over Tremont | WALSH, EILEEN | 1946-08-26 | F | 3348 | NYS ID 11/17/2025, on 2631256 | Primary Care booked 12/29/2026 on 7022569 | DQ-2704 |
| S44 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2081808 | 2347602 | 1 | 5.3 Issued first | ROSARIO, JAYLEN | 2024-02-18 | M |   | Birth Cert 4/16/2024, on 2347602 | Pediatrics booked 12/29/2026 on 2347602 | ADD-06 |
| S45 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2090330 | 7037778 | 1 | 5.2 Hospital over Tremont | RODRIGUEZ SANTOS, MILAGROS | 1973-04-12 | F | 1388 | US Passport 5/1/2026, on 2090330 | Orthopedics booked 1/4/2027 on 7037778 | ADD-12 |
| S46 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2834888 | 7040393 | 1 | 5.2 Hospital over Tremont | MERCADO, XIOMARA | 1991-03-02 | F | 8289 | NYS ID 8/25/2023, on 2834888 | Eye booked 1/4/2027 on 7040393 | DQ-2698 |
| S47 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2070202 | 7051307 | 1 | 5.2 Hospital over Tremont | RAHIMI, FNU | 1991-12-08 | M | 9144 | Foreign Passport 8/30/2022, on 2070202 | Primary Care booked 1/6/2027 on 2070202 | DQ-2688 |
| S48 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2348067 | 7027539 | 1 | 5.2 Hospital over Tremont | NIKOLLA, ELONA | 1983-07-24 | F | 9806 | IDNYC 8/28/2024, on 7027539 | Primary Care booked 1/8/2027 on 7027539 | DQ-2641 |
| S49 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2014258 | 2639683 | 1 | 5.3 Issued first | IVANOVA, YEKATERINA | 1972-05-08 | F | 2038 | NYS ID 9/24/2025, on 2639683 | Primary Care booked 1/8/2027 on 2014258 | DQ-2741 |
| S50 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2076075 | 2643833 | 1 | 5.3 Issued first | OKONJO, AMARA | 2023-05-11 | F |   | Birth Cert 7/20/2023, on 2643833 | Dental booked 1/8/2027 on 2076075 | DQ-2703 |
| S51 | Night 2, Nov 24 | 3. Booked by Jan 11 | 2313138 | 2082630 | 1 | 5.3 Issued first | GRANT, SHANICE | 1999-04-01 | F | 3250 | US Passport 10/18/2024, on 2313138 | Primary Care booked 1/11/2027 on 2313138 | DQ-2636 |
| S52 | Night 2, Nov 24 | 4. Both numbers used in past 12 months | 2830258 | 2839322 | 1 | 5.3 Issued first | KOWALCZYK, NATALIE | 1987-11-01 | F | 1937 | US Passport 9/30/2024, on 2839322 | Last seen 11/4/2026; both numbers used since 11/10/2025 | ADD-14 |
| S53 | Night 2, Nov 24 | 4. Both numbers used in past 12 months | 2616005 | 7052542 | 1 | 5.2 Hospital over Tremont | SINGH, HARPREET | 1979-10-24 | F | 9139 | US Passport 12/27/2024, on 7052542 | Last seen 9/28/2026; both numbers used since 11/10/2025 | DQ-2661 |
| S54 | Night 2, Nov 24 | 4. Both numbers used in past 12 months | 2340431 | 7025307 | 1 | 5.2 Hospital over Tremont | KHATUN, NASIMA | 1980-02-25 | F | 1709 | NYS ID 10/6/2023, on 2340431 | Last seen 8/13/2026; both numbers used since 11/10/2025 | ADD-07 |
| S55 | Night 2, Nov 24 | 4. Both numbers used in past 12 months | 2817382 | 2929251 | 1 | 5.3 Issued first | ADEYEMI-BAKARE, OLUWASEUN | 1990-04-24 | M | 1753 | US Passport 3/13/2025, on 2929251 | Last seen 3/4/2026; both numbers used since 11/10/2025 | ADD-10 |
| S56 | Night 2, Nov 24 | 5. Most recently seen | 2013075 | 7053205 | 1 | 5.2 Hospital over Tremont | FEENEY, MARGARET | 1942-06-19 | F | 5803 | US Passport 11/30/2023, on 7053205 | Last seen 11/5/2026 | ADD-01 |
| S57 | Night 2, Nov 24 | 5. Most recently seen | 2312624 | 2334302 | 1 | 5.3 Issued first | O'SULLIVAN, DEIRDRE | 1949-10-21 | F | 3057 | NYS DL 10/18/2023, on 2312624 | Last seen 10/27/2026 | DQ-2627 |

… (32 more rows in the original file)

**Sheet: Mixed records**

| Numbers that hold two people: every visit, under the person it belongs to |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Five numbers. 13 visits to move, 1 to confirm, the rest stay. Nothing on these numbers is in the load file. |   |   |   |   |   |   |   |   |   |   |   |   |
| Mixed MRN | Visit belongs to | MRN it should be on | Encounter no. | Date | Site | Department | Type | Status | Diagnosis | Action | Basis | Task |
| 2054260 | Carmen Vega, born 4/17/1961 | 2054260 (her number; also has 7018980) | E41732024 | 2019-10-08 | EBH | Dialysis | AMB | Done | I12.0; N18.6; Z99.2 | Stays | Dialysis patient. Kidney disease stage 4 on 7018980 in 2016-2018, kidney failure here from 2019. Two visits came after the details were overwritten. | DQ-2606, DQ-2622 |
| 2054260 | Carmen Vega, born 4/17/1961 | 2054260 (her number; also has 7018980) | E42070955 | 2021-02-09 | EBH | Medicine | INP | Done | I12.0; N18.6; Z99.2; E87.5 | Stays | Dialysis patient. Kidney disease stage 4 on 7018980 in 2016-2018, kidney failure here from 2019. Two visits came after the details were overwritten. | DQ-2606, DQ-2622 |
| 2054260 | Carmen Vega, born 4/17/1961 | 2054260 (her number; also has 7018980) | E42879733 | 2023-06-20 | EBH | Dialysis | AMB | Done | I12.0; N18.6; Z99.2 | Stays | Dialysis patient. Kidney disease stage 4 on 7018980 in 2016-2018, kidney failure here from 2019. Two visits came after the details were overwritten. | DQ-2606, DQ-2622 |
| 2054260 | Carmen Vega, born 4/17/1961 | 2054260 (her number; also has 7018980) | E43267662 | 2024-06-04 | EBH | Dialysis | AMB | Done | I12.0; N18.6; Z99.2 | Stays | Dialysis patient. Kidney disease stage 4 on 7018980 in 2016-2018, kidney failure here from 2019. Two visits came after the details were overwritten. | DQ-2606, DQ-2622 |
| 2054260 | Carmen Vega, born 4/17/1961 | 2054260 (her number; also has 7018980) | E43585570 | 2025-01-21 | EBH | Dialysis | AMB | Done | I12.0; N18.6; Z99.2; D63.1 | Stays | Dialysis patient. Kidney disease stage 4 on 7018980 in 2016-2018, kidney failure here from 2019. Two visits came after the details were overwritten. | DQ-2606, DQ-2622 |
| 2054260 | Carmen Vega, born 7/14/1991 | 2640658 | E43168222 | 2024-03-11 | EBH | OB/GYN | AMB | Done | Z34.91 | Move | Pregnancy, delivery and postpartum visits, starting the day her details were entered (3/11/2024). No kidney disease on 2640658. | DQ-2606, DQ-2622 |
| 2054260 | Carmen Vega, born 7/14/1991 | 2640658 | E43244682 | 2024-05-14 | EBH | OB/GYN | AMB | Done | Z34.92 | Move | Pregnancy, delivery and postpartum visits, starting the day her details were entered (3/11/2024). No kidney disease on 2640658. | DQ-2606, DQ-2622 |
| 2054260 | Carmen Vega, born 7/14/1991 | 2640658 | E43425392 | 2024-09-27 | EBH | Labor &amp; delivery | INP | Done | O80; Z37.0; Z3A.39 | Move | Pregnancy, delivery and postpartum visits, starting the day her details were entered (3/11/2024). No kidney disease on 2640658. | DQ-2606, DQ-2622 |
| 2054260 | Carmen Vega, born 7/14/1991 | 2640658 | E43487935 | 2024-11-12 | EBH | OB/GYN | AMB | Done | Z39.2 | Move | Pregnancy, delivery and postpartum visits, starting the day her details were entered (3/11/2024). No kidney disease on 2640658. | DQ-2606, DQ-2622 |
| 2030159 | Jose Rivera, SSN ending 7976 | 2030159 (his number) | E41243591 | 2017-05-09 | EBH | Primary Care | AMB | Done | I10 | Stays | Heart patient. Nothing in these visits points to the other man. | DQ-2624 |
| 2030159 | Jose Rivera, SSN ending 7976 | 2030159 (his number) | E43099657 | 2024-01-09 | EBH | Cardiology | AMB | Done | I10; I25.10 | Stays | Heart patient. Nothing in these visits points to the other man. | DQ-2624 |
| 2030159 | Jose Rivera, SSN ending 7976 | 2030159 (his number) | E43699272 | 2025-04-02 | EBH | Medicine | INP | Done | I50.9; I25.10 | Stays | Heart patient. Nothing in these visits points to the other man. | DQ-2624 |
| 2030159 | Jose Rivera, SSN ending 7976 | 2030159 (his number) | E43738221 | 2025-04-22 | EBH | Cardiology | AMB | Done | I50.9; I25.10 | Stays | Heart patient. Nothing in these visits points to the other man. | DQ-2624 |
| 2030159 | Jose Rivera, SSN ending 7976 | 2030159 (his number) | E45087598 | 2027-01-07 | EBH | Dental | AMB | Booked | K02.9 | Stays | Heart patient. Nothing in these visits points to the other man. | DQ-2624 |
| 2030159 | Jose Rivera, SSN ending 6036 | 2631501 | E43705679 | 2025-04-04 | CAS | Primary Care | AMB | Done | S61.210A | Move | Finger cut at Castle Hill, 4/4/2025 11:00, while the other man was an inpatient at EBH (4/2-4/9/2025). On 4/14/2025 the patient of 2631501 came for suture removal and said he was stitched on 4/4. | DQ-2624 |
| 2014099 | Anthony Caruso, born 11/8/1950 | 2014099 (his number) | E41431342 | 2018-04-10 | EBH | Cardiology | AMB | Done | I25.10 | Stays | Adult cardiology and primary care. | DQ-2710 |
| 2014099 | Anthony Caruso, born 11/8/1950 | 2014099 (his number) | E42254166 | 2021-10-05 | EBH | Primary Care | AMB | Done | I10; E78.5 | Stays | Adult cardiology and primary care. | DQ-2710 |
| 2014099 | Anthony Caruso, born 11/8/1950 | 2014099 (his number) | E42988406 | 2023-10-03 | EBH | Primary Care | AMB | Done | I10; I25.10 | Stays | Adult cardiology and primary care. | DQ-2710 |
| 2014099 | Anthony Caruso, born 11/8/1950 | 2014099 (his number) | E44314870 | 2026-03-17 | EBH | Cardiology | AMB | Done | I25.10; I48.91 | Stays | Adult cardiology and primary care. | DQ-2710 |
| 2014099 | Anthony Caruso, born 4/26/2012 | 2332713 | E43920415 | 2025-08-19 | WSQ | Pediatrics | AMB | Done | Z02.5 | Move | Pediatrics, Westchester Square: a sports physical and an ear infection. | DQ-2710 |
| 2014099 | Anthony Caruso, born 4/26/2012 | 2332713 | E44241542 | 2026-02-09 | WSQ | Pediatrics | AMB | Done | H66.91 | Move | Pediatrics, Westchester Square: a sports physical and an ear infection. | DQ-2710 |
| 2639422 | Fatoumata Camara, born 3/16/1995 (mother) | 2639422 (her number) | E42202726 | 2021-08-17 | CAS | Primary Care | AMB | Done | Z00.00 | Stays | Primary care, prenatal, delivery 6/10/2025 and postpartum. | ADD-16 |
| 2639422 | Fatoumata Camara, born 3/16/1995 (mother) | 2639422 (her number) | E43521796 | 2024-12-10 | CAS | OB/GYN | AMB | Done | Z34.91 | Stays | Primary care, prenatal, delivery 6/10/2025 and postpartum. | ADD-16 |
| 2639422 | Fatoumata Camara, born 3/16/1995 (mother) | 2639422 (her number) | E43670453 | 2025-03-18 | CAS | OB/GYN | AMB | Done | Z34.92 | Stays | Primary care, prenatal, delivery 6/10/2025 and postpartum. | ADD-16 |
| 2639422 | Fatoumata Camara, born 3/16/1995 (mother) | 2639422 (her number) | E43815552 | 2025-06-10 | EBH | Labor &amp; delivery | INP | Done | O80; Z37.0; Z3A.39 | Stays | Primary care, prenatal, delivery 6/10/2025 and postpartum. | ADD-16 |
| 2639422 | Fatoumata Camara, born 3/16/1995 (mother) | 2639422 (her number) | E43880180 | 2025-07-22 | CAS | OB/GYN | AMB | Done | Z39.2 | Stays | Primary care, prenatal, delivery 6/10/2025 and postpartum. | ADD-16 |
| 2639422 | Aissata Camara, born 6/10/2025 (daughter) | 2091483 | E43825196 | 2025-06-14 | CAS | Pediatrics | AMB | Done | Z00.110 | Move | Newborn and well-baby visits in pediatrics, booked on the mother. Her own number holds only the nursery stay. | ADD-16 |
| 2639422 | Aissata Camara, born 6/10/2025 (daughter) | 2091483 | E43841170 | 2025-06-30 | CAS | Pediatrics | AMB | Done | Z00.111 | Move | Newborn and well-baby visits in pediatrics, booked on the mother. Her own number holds only the nursery stay. | ADD-16 |
| 2639422 | Aissata Camara, born 6/10/2025 (daughter) | 2091483 | E43909307 | 2025-08-12 | CAS | Pediatrics | AMB | Done | Z00.129; Z23 | Move | Newborn and well-baby visits in pediatrics, booked on the mother. Her own number holds only the nursery stay. | ADD-16 |
| 2639422 | Aissata Camara, born 6/10/2025 (daughter) | 2091483 | E44017025 | 2025-10-14 | CAS | Pediatrics | AMB | Done | Z00.129; Z23 | Move | Newborn and well-baby visits in pediatrics, booked on the mother. Her own number holds only the nursery stay. | ADD-16 |
| 2830561 | Abdoulaye Diallo, born 5/2/1970 | 2830561 (his number) | E41310068 | 2017-09-12 | PKC | Primary Care | AMB | Done | E11.9; Z89.511 | Stays | Diabetic with the right leg amputated below the knee. The 7/15/2025 visit came after his details were overwritten. | ADD-17 |
| 2830561 | Abdoulaye Diallo, born 5/2/1970 | 2830561 (his number) | E41660596 | 2019-06-11 | PKC | Primary Care | AMB | Done | E11.9; I10; Z89.511 | Stays | Diabetic with the right leg amputated below the knee. The 7/15/2025 visit came after his details were overwritten. | ADD-17 |
| 2830561 | Abdoulaye Diallo, born 5/2/1970 | 2830561 (his number) | E42599483 | 2022-10-04 | PKC | Primary Care | AMB | Done | E11.22; N18.30; Z89.511 | Stays | Diabetic with the right leg amputated below the knee. The 7/15/2025 visit came after his details were overwritten. | ADD-17 |
| 2830561 | Abdoulaye Diallo, born 5/2/1970 | 2830561 (his number) | E43869006 | 2025-07-15 | PKC | Primary Care | AMB | Done | E11.22; N18.30; Z89.511 | Stays | Diabetic with the right leg amputated below the knee. The 7/15/2025 visit came after his details were overwritten. | ADD-17 |
| 2830561 | Abdoulaye Diallo, born 10/19/1996 | None: needs a new number | E43587158 | 2025-01-22 | PKC | Primary Care | AMB | Done | Z02.1 | Move | Pre-employment physical on the day his details were entered (1/22/2025), and a sprained right ankle (4/13/2025), which the other man cannot have. | ADD-17 |
| 2830561 | Abdoulaye Diallo, born 10/19/1996 | None: needs a new number | E43718762 | 2025-04-13 | EBH | ED | ED | Done | S93.401A | Move | Pre-employment physical on the day his details were entered (1/22/2025), and a sprained right ankle (4/13/2025), which the other man cannot have. | ADD-17 |
| 2830561 | NOT SETTLED | Treating provider to say | E44419014 | 2026-05-05 | PKC | Primary Care | AMB | Done | J45.909 | Confirm first | Asthma visit, 5/5/2026. Probably the patient born 1996, whose details were on the number, but the code does not prove it. Dr. Feinberg to confirm from the note. | ADD-17 |
| After the visits are moved |   |   |   |   |   |   |   |   |   |   |   |   |
| 2054260 | The number was issued in 2019 to the patient born 1961. Put her details back (birth date, SSN, address, phone and Medicaid number, from the change log of 3/11/2024). Then 7018980 can be merged into it. |   |   |   |   |   |   |   |   |   |   |   |
| 2030159 | After the move the two numbers are two different people. No merge. |   |   |   |   |   |   |   |   |   |   |   |
| 2014099 | After the move the two numbers are two different people. No merge. |   |   |   |   |   |   |   |   |   |   |   |
| 2639422 | Not a duplicate. Mother and baby each keep their own number. |   |   |   |   |   |   |   |   |   |   |   |
| 2830561 | The number was issued in 2017 to the patient born 1970. Put his details back (birth date, SSN, address, phone, insurance, from the change log of 1/22/2025) and give the patient born 1996 a new number. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Waiting**

| What is waiting, and on whom |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Dates are our proposals. The freeze ends Monday, January 11, 2027. |   |   |   |   |   |   |   |
| Kind | Task | Set | MRNs | Name | What settles it | Who | By |
| Same person, load blocked | DQ-2628 | S83 | 2075564, 2821036 | VUKAJ, AGRON | Tell HIM when observation stay E44943665 is closed. | Tammy Bailey, Patient Access | On discharge |
| Same person, load blocked | DQ-2642 | S84 | 2086269, 7013472 | PAGAN, ERNESTO | Tell HIM when inpatient stay E44940520 is closed. | Tammy Bailey, Patient Access | On discharge |
| Same person, load blocked | DQ-2662 | S85 | 2345099, 2625174 | SCOTT-REID, MARLENE | Tell HIM when inpatient stay E44902984 is closed. | Tammy Bailey, Patient Access | On discharge |
| Same person, load blocked | DQ-2706 | S86 | 2068893, 7017665 | MARTE, RAMON | Both numbers have a transfusion history. Decide which history the blood bank keeps and combine it. | Austin Bryant, Transfusion Service | 12/18/2026 |
| Same person, load blocked | DQ-2609 | S87 | 2036947, 2056460 | COLON, DAMARIS | Close ED visit E44326697 (opened 3/21/2026, never closed). | Tammy Bailey, Patient Access | 12/18/2026 |
| Same person, load blocked | DQ-2615 | S88 | 2041524, 2337948 | OKEKE, IFEOMA | Both numbers have a transfusion history. Decide which history the blood bank keeps and combine it. | Austin Bryant, Transfusion Service | 12/18/2026 |
| Same person, load blocked | DQ-2632 | S89 | 2015256, 2052794 | SANDERS, GLORIA | Both numbers have a transfusion history. Decide which history the blood bank keeps and combine it. | Austin Bryant, Transfusion Service | 12/18/2026 |
| Not settled | DQ-2613 |   | 2030512, 2846163 | RAHMAN, MOHAMMED | Photo ID or full SSN from each patient. 2030512 has a visit on 11/16/2026 at 8:15 AM: ask then. | Tammy Bailey, Patient Access | 11/16/2026, else 12/18/2026 |
| Not settled | DQ-2616 |   | 2830113, 2633481 | WALKER, JAMES | Photo ID, and the missing SSN or insurance number. | Tammy Bailey, Patient Access | 12/18/2026 |
| Not settled | DQ-2654 |   | 2652620, 2039511 | THOMPSON, KAYLEE / THOMPSON, KAYLA | Birth certificate for each name, from the parent. | Tammy Bailey, Patient Access | 12/18/2026 |
| Not settled | DQ-2663 |   | 2057766, 2824294 | GARCIA, LUIS | Photo ID from each, plus the missing SSN or insurance number. | Tammy Bailey, Patient Access | 12/18/2026 |
| Not settled | DQ-2671 |   | 2053064, 2826781 | WANG, LI | Photo ID from each, plus the missing SSN or insurance number. | Tammy Bailey, Patient Access | 12/18/2026 |
| Not settled | DQ-2672 |   | 2059390, 2034111 | BARRY, MAMADOU | Photo ID and SSN or insurance number from each. 2034111 is next booked 2/22/2027, so a call is needed. | Tammy Bailey, Patient Access | 12/18/2026 |
| Not settled | DQ-2691 |   | 2827729, 2080247 | LOPEZ, CARMEN | Photo ID, and SSN or Medicare number for 2827729. | Tammy Bailey, Patient Access | 12/18/2026 |
| Not settled | DQ-2707 |   | 2324829, 2055358 | SMITH, DEBORAH / SMITH, DEBRA | Photo ID from each, plus the missing SSN or insurance number. | Tammy Bailey, Patient Access | 12/18/2026 |
| Not settled | DQ-2727 |   | 2045176, 2351684 | DAVIS, MICHAEL / DAVIS, MIKE | Photo ID from each, plus the missing SSN or insurance number. | Tammy Bailey, Patient Access | 12/18/2026 |
| Not settled | DQ-2717 |   | Withheld | Withheld | Whether anything is to be done with this registration. HIM should leave it exactly as it is. | George Jordan, Privacy Office | 12/18/2026 |
| Possible identity misuse | DQ-2603 |   | 2638445, 2038643 | HOLLOWAY, DENISE | Who the patient on 2638445 is, and whose the 6/8/2021 visit there (E42147206) is. Until then, put an alert on both charts: the blood types differ. | George Jordan, Privacy Office, with Patient Access | 11/20/2026 |
| Mixed record | DQ-2606, DQ-2622 |   | 2054260 | VEGA, CARMEN | Move 4 visits to 2640658 and put the first patient's details back. | HIM | 11/24/2026, or first task after 1/11/2027 |
| Mixed record | DQ-2624 |   | 2030159 | RIVERA, JOSE | Move 1 visit to 2631501. | HIM | 11/24/2026, or first task after 1/11/2027 |
| Mixed record | DQ-2710 |   | 2014099 | CARUSO, ANTHONY | Move 2 visits to 2332713. | HIM | 11/24/2026, or first task after 1/11/2027 |
| Mixed record | ADD-16 |   | 2639422 | CAMARA, FATOUMATA | Move 4 visits to 2091483. | HIM | 11/24/2026, or first task after 1/11/2027 |
| Mixed record | ADD-17 |   | 2830561 | DIALLO, ABDOULAYE | Issue a new number for the patient born 1996 (Patient Access), move 2 visits to it and put the first patient's details back. | HIM and Tammy Bailey, Patient Access | 11/24/2026, or first task after 1/11/2027 |
| Mixed record | ADD-17 |   | 2830561 | DIALLO, ABDOULAYE | Whose the 5/5/2026 asthma visit is (E44419014). | Dr. Feinberg, through HIM | 11/24/2026 |
| Same person, no slot before the freeze | ADD-04 | S58 | 2023748, 2846103 | LINDO, BEVERLEY | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2659 | S59 | 2812284, 2838087 | YEUNG, SIU FONG | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2649 | S60 | 2636594, 7043468 | KONE, AMINATA | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2679 | S61 | 2827167, 2833787 | QUILES, RAFAEL | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2702 | S62 | 2078451, 7040462 | VASQUEZ, YSABEL | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2608 | S63 | 2011880, 2640146 | KRASNIQI, ARTA | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2709 | S64 | 2032839, 2080443 | CASTELLANO, DANIELLE | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2602 | S65 | 2834536, 7024366 | RICHARDSON, TERRENCE | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2705 | S66 | 2637485, 7045950 | NWACHUKWU, CHIDINMA | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2690 | S67 | 2337132, 2621842 | THOMPSON, ANDRE | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2726 | S68 | 2649759, 2821990 | NGUYEN, THI KIM ANH | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2682 | S69 | 2089306, 2652201 | PICHARDO, LIAM | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2650, DQ-2729 | S70 | 2067963, 2626060, 7019472 | FIGUEROA, HECTOR | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2728 | S71 | 2090198, 7013339 | MORALES, ALEJANDRO | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2605 | S72 | 2092315, 7018079 | HOSSAIN, FARZANA | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2692 | S73 | 2917155, 7043905 | DE LA ROSA, JUAN | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2617 | S74 | 2038057, 2634726 | BATISTA NUNEZ, JOHANNA | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2712 | S75 | 2040726, 2843353 | VANDERMEER, ELENA | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2683 | S76 | 2041678, 2082166 | OWUSU, KWABENA | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2619 | S77 | 2637096, 2828223 | BAPTISTE, JEAN-ROBERT | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2724 | S78 | 2332365, 7036448 | AKTER, SHARMIN | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2700 | S79 | 2636482, 7021016 | DELGADO, ROSA | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2635, DQ-2718 | S80 | 2057565, 2829078, 7035623 | ISLAM, NAZMA | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2748 | S81 | 2051547, 2324750 | BIANCHI, SALVATORE | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |
| Same person, no slot before the freeze | DQ-2634 | S82 | 2053154, 2621655 | CHOUDHURY, REZAUL | A merge night after the freeze. Nothing else is missing. | Ngozi Carlson (dates), Sven Mills (load) | Week of 1/11/2027 |

**Sheet: Clinical alerts**

| Safety information a provider should confirm |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| A merge puts both lists on one chart. It does not decide which is right. |   |   |   |   |   |   |   |
| Set | Patient | What | Recorded on | The other number shows | Next visit | Load | Action |
| S84 | PAGAN, ERNESTO | Penicillin anaphylaxis | 7013472 | 2086269: no known allergies | INPATIENT NOW on 2086269 | Waiting | Tell the care team now. The merge cannot run while he is in the hospital. |
| S01 | MANCUSO, THERESA | Latex anaphylaxis | 7048510 | 2054042: no known allergies | 11/20/2026 Surgery on 2054042 | Night 1, Nov 19 | Tell the department before the visit. Treating provider to confirm the allergy on the merged chart. |
| S03 | RIVERA, WILLIAM | Penicillin anaphylaxis | 7031864 | 2077493: no known allergies | 11/23/2026 Surgery on 2077493 | Night 1, Nov 19 | Tell the department before the visit. Treating provider to confirm the allergy on the merged chart. |
| S05 | DELGADO ORTIZ, MIGDALIA | Penicillin anaphylaxis | 2052224 | 2628041, 7029387: no known allergies | 11/24/2026 GI on 2628041 | Night 1, Nov 19 | Tell the department before the visit. Treating provider to confirm the allergy on the merged chart. |
| S07 | RUIZ, FRANCISCO | Contrast dye anaphylaxis | 7031586 | 2081444: no known allergies | 11/24/2026 Imaging on 2081444 | Night 1, Nov 19 | Tell the department before the visit. Treating provider to confirm the allergy on the merged chart. |
| S08 | ALVARADO-PENA, YESENIA | Penicillin anaphylaxis | 7042364 | 2060459: no known allergies | 12/2/2026 Labor &amp; delivery on 2060459 | Night 1, Nov 19 | Treating provider to confirm the allergy on the merged chart. |
| S09 | HERNANDEZ CRUZ, GUADALUPE | Latex anaphylaxis | 2314630 | 2066523: no known allergies | 12/9/2026 OB/GYN on 2066523 | Night 1, Nov 19 | Treating provider to confirm the allergy on the merged chart. |
| S10 | ESPOSITO, GIOVANNA | Sulfa, Stevens-Johnson syndrome | 7020151 | 2091619: no known allergies | 12/15/2026 for urinary infection, Primary Care on 2091619 | Night 1, Nov 19 | Treating provider to confirm the allergy on the merged chart. |
| S13 | LOMBARDI, VINCENT | Penicillin anaphylaxis | 7039148 | 2055238: no known allergies | 12/29/2026 Dental on 2055238 | Night 1, Nov 19 | Treating provider to confirm the allergy on the merged chart. |
| S14 | FOFANA, MARIAMA | Aspirin anaphylaxis | 2619163 | 2833819: no known allergies | 1/6/2027 Cardiology on 2833819 | Night 1, Nov 19 | Treating provider to confirm the allergy on the merged chart. |
| S16 | GOLDBERG, MOISHE | Warfarin on the pharmacy watch list | 7040804 | 2653419: no high-risk drug | None booked | Night 1, Nov 19 | Treating provider to confirm the drug list on the merged chart. |
| S18 | ROBINSON, ELIZABETH | Heparin reaction (HIT) | 2318664 | 2073666: no known allergies | None booked | Night 1, Nov 19 | Treating provider to confirm the allergy on the merged chart. |
| S21 | MCALLISTER, ROBERT | Penicillin anaphylaxis | 7035680 | 2330503: no known allergies | None booked | Night 1, Nov 19 | Treating provider to confirm the allergy on the merged chart. |
| S20 | BRATHWAITE, EVERTON | Blood type changed after stem cell transplant: O POS 2016, A POS 2022 | 2056703 | 2325447: O POS | None booked | Night 1, Nov 19 | Tell the Transfusion Service before the merge. |
| S11 | PETTIFORD, DWAYNE | Allergies "unable to obtain" at the 8/14/2026 trauma arrival; spleen injury and shock; transfusion history | 2100841 | 2329170: no known allergies, no transfusion history | 12/17/2026 GI on 2100841 | Night 1, Nov 19 | Treating provider to confirm allergies on the merged chart. |
| S31 | CABRERA DIAZ, NELSON | Diabetes coded type 1 (E10.10, 9/2024 admission) and type 2 (E11.-, all other visits) | 2065344 | 2824427: type 2 | 12/15/2026 Primary Care on 2824427 | Night 2, Nov 24 | Treating provider to confirm the type; coding to correct. |
|   | HOLLOWAY, DENISE | Two blood types under one identity: O NEG and B POS | 2038643 (O NEG) | 2638445: B POS | None booked | Not merged | Alert on both charts until the Privacy Office finishes. |
|   | VEGA, CARMEN | Dialysis and pregnancy on one number | 2054260 | Two patients, see Mixed records | None booked | Not merged | Alert on the chart until it is separated. |
|   | DIALLO, ABDOULAYE | Right-leg amputee with diabetes, and a second man, on one number | 2830561 | Two patients, see Mixed records | None booked | Not merged | Alert on the chart until it is separated. |
