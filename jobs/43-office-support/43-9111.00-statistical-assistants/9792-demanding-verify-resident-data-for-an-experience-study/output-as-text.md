# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHV-25-01\_data\_memo.docx

[Open the file](output/CHV-25-01_data_memo.docx) · Word document, 39 KB

**North Elm Actuarial Services, LLC**

**Memorandum**

**To:** Wanda Morales, Carrow Hill Village; Ama Kowalski

**From:** Liam Ellis

**Copy:** Tariq Jensen

**Date:** February 20, 2026

**Subject:** Resident data for the 2021-2025 experience study (CHV-25-01)

##### Can the study run on this data?

**Yes, on the corrected person file in the attached workbook, and Tariq can load it Monday. Not on the resident master and move log as exported.** On their own those two would have given the study 68 deaths; there were 139, which is also the census total.

The corrected file has 473 residency records. Against the census report, new residents and move-outs agree in all 60 months, and deaths in 58. One result is soft: permanent transfers to the Health Center in 2025. The file has 8; the answer to question 1 could make it 12 or more.

|                                                  | **2021** | **2022** | **2023** | **2024** | **2025** | **Total** |
|--------------------------------------------------|----------|----------|----------|----------|----------|-----------|
| Deaths: master as exported                       | 0        | 0        | 23       | 25       | 20       | 68        |
| Deaths: corrected file                           | 27       | 29       | 31       | 26       | 26       | **139**   |
| Permanent to Health Center: move log as exported | 6        | 17       | 9        | 10       | 8        | 50        |
| Permanent to Health Center: corrected file       | 13       | 22       | 9        | 13       | 8        | **65**    |

##### What I found and what I did

- **72 residents are missing from the master.** The May 2023 conversion brought over only residents still here, so everyone who died or left before then is absent. I added 63 from the last study's file, 8 more who left between January and April 2023, and 972-1, who came and died in early 2023 and appears only in the ledger and the unit register.

- **Deaths posted wrongly on the master.** Three residents who died in 2025 still show as active (552-1, 930-1, 894-1). Three deaths were posted to the surviving spouse (contracts 613, 749 and 948). Four residents shown as withdrawn had died in the hospital. All are corrected, though the date for 894-1 is an estimate.

- **Permanent transfers.** One conversion batch (CV-03) has day and month reversed on 39 moves, 10 of them permanent transfers. Six residents gave up their unit while in the Health Center with no permanent transfer logged; I added those. Three logged as permanent went home within weeks with the unit kept; I removed those.

- **Four residents who changed contracts** look like four move-outs and four new residents. Each is now one record.

- **Dates of birth.** Three on the master were wrong by 9 to 18 years and are fixed. **Ama:** two others are right on the master but wrong in our 2018-2022 file (891-2 by 10 years, 918-2 by 18).

##### Where the census report is not right

Wanda, you suggested assuming the report is right. It nearly always is, and it is how I found several of the errors above. I did not follow it in two places the board has seen:

- **December 2024.** Two residents died on December 31. The report counted one of them in January. Year-end 2024 residents should be 315, not 316; deaths were 26 in 2024 and 26 in 2025, not 25 and 27.

- **February 2024 resident days** leave out February 29. Assisted Living should be 706, not 681, and the Health Center 1,333, not 1,284.

A third difference is open. From May 2025 the report has one more permanent Health Center resident than I can support, and from August two more (25 against 23 at year end). Total residents agree.

##### Questions, most important first

|     | **Question**                                                                                                                                                                                                                                                             | **Who**     | **Until then**                                         |
|-----|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|--------------------------------------------------------|
| 1   | Has the Transfer Committee made any of these permanent, and on what date: **995-1, 585-2, 1015-2, 1008-2**? All have been in the Health Center since January to March 2025 with a spouse still in the unit. Also, do **943-1** and **921-1** still hold C-302 and A-202? | Wanda, Emma | Carried as temporary                                   |
| 2   | What are the sex and date of birth of **972-1** (Cot 37, January 17 to April 8, 2023, age 84)?                                                                                                                                                                           | Wanda       | Blank; counted, but not usable in rates by age and sex |
| 3   | On what date did **894-1** die? He went to the hospital August 9, 2025 and did not return. The report has one August death I can match to no one else.                                                                                                                   | Wanda       | Died August 15, 2025                                   |
| 4   | On what dates did **637-1** and **824-1** die? One was in January 2023 and one in April 2023. Both left a spouse, so the date second-person billing stopped should show it.                                                                                              | Wanda       | January 15 and April 15; which is which is a guess     |
| 5   | What are the correct birth dates for **989-2** and **1021-1**? The ledger makes one 10 years older and the other 4 years younger than the master.                                                                                                                        | Wanda, Emma | Master dates used                                      |

None of these needs Bobby. If your office cannot settle question 3, that is the one to spend his email on.

##### Ama, two calls of mine to confirm

861-1 was logged as a permanent transfer in January 2024, with a spouse in the unit, but went home after 36 days. I treated it as temporary, as the census does. 827-2 moved from a type C to a type A contract in March 2025; the file shows A for the whole residency.

None of the open items holds up Monday's load. Each affected record is shaded and noted in the file, so answers can be dropped in before the March 10 results.

## CHV-25-01\_person\_file\_and\_tie-out.xlsx

[Open the file](output/CHV-25-01_person_file_and_tie-out.xlsx) · Excel workbook, 80 KB

**Sheet: Read me**

| Carrow Hill Village, resident data for the 2021-2025 experience study (CHV-25-01) |   |
|---|---|
| Tabs |   |
| Person file | One record per continuous period of residency, in the layout of the January 12 data request. Headers in row 1. Shaded rows are provisional or open; the NOTE says why. |
| Control counts | Ama's table by calendar year, against the census and against the master and move log as exported. |
| Change log | 161 entries: what it was, what it is now, the evidence, and whether it is firm, a judgment, provisional or open. |
| Move date fixes | The 39 move log dates with day and month reversed. |
| Tie-out summary | What ties, what does not, and which source is right. |
| Census tie-out | All 60 months, 12 measures, including resident days. |
| Before loading |   |
| 972-1 | SEX and DOB are blank. The record belongs in the counts but cannot be used in rates by age and sex until Carrow Hill supplies them. |
| 637-1, 824-1, 894-1 | END\_DT is provisional. All three are counted as deaths; the day, and for the first two which died in January and which in April 2023, is a placeholder. |
| 989-2, 1021-1 | DOB disagrees with the ledger age and could not be settled. The master date is used. |
| 995-1, 585-2, 1015-2, 1008-2, 943-1, 921-1 | Long Health Center stays carried as temporary. Any of them could become a 2025 permanent transfer. |
| Rules used |   |
| Permanent transfer | The day the unit was released, from the register. Where a spouse stayed on in the unit, the date on the move log, taken as the Transfer Committee date. For someone already in AL, the date on the move log. |
| Who is in | Everyone with a residency agreement resident at any time from 1/1/2021 to 12/31/2025. Community admissions (D- numbers) are out. |
| Death on 12/31 | Counted in that year; not a resident at that day's close, as in the census. |
| Contract type | The type on the contract shown in PERSON\_ID. It matters for one record, 827-2, which was type C until 3/6/2025. |
| Sources |   |
| Resident master | Export of 1/30/2026. Has no one who left before the 5/1/2023 system cutover. |
| Move log | Through January 2026. Moves before cutover were loaded only for residents still open at cutover. |
| Health Center stays | Admissions and discharges, nursing software, 1/29/2026. HC resident days tie to the census in every month except February 2024. |
| Contract ledger, unit register | Through 1/30/2026. |
| Monthly census report | Calendar 2021 to 2025. |
| CHV-22-03 person file | 2018-2022 study, final, closed 12/31/2022. |

**Sheet: Person file**

| PERSON\_ID | SEX | DOB | CONTR\_TYPE | ENTRY\_DT | PERM\_AL\_DT | PERM\_HC\_DT | PERM\_RET\_DT | END\_DT | END\_RSN | LVL\_2025 | NOTE |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 423-2 | F | 1944-05-30 | A | 2006-01-05 |   |   |   |   |   | IL |   |
| 430-1 | M | 1927-05-20 | A | 2006-01-20 |   |   |   | 2025-10-16 | D |   |   |
| 436-1 | M | 1922-12-08 | A | 2006-01-30 |   | 2020-06-03 |   | 2022-07-05 | D |   | Not on resident master; record from CHV-22-03 file. |
| 444-1 | F | 1934-04-29 | A | 2006-02-24 |   | 2019-07-26 |   | 2021-05-12 | D |   | Not on resident master; record from CHV-22-03 file. |
| 449-1 | F | 1933-02-21 | B | 2006-03-06 |   |   |   |   |   | IL |   |
| 452-1 | F | 1920-12-26 | C | 2006-03-10 | 2017-04-27 | 2020-02-22 |   | 2022-08-26 | D |   | Not on resident master; record from CHV-22-03 file. |
| 457-2 | F | 1942-02-13 | A | 2006-03-14 |   |   |   |   |   | IL |   |
| 463-1 | M | 1924-03-03 | C | 2006-03-27 |   |   |   |   |   | IL |   |
| 464-2 | F | 1926-04-25 | B | 2006-03-31 |   |   |   | 2025-09-17 | D |   |   |
| 468-2 | F | 1930-04-03 | A | 2006-04-06 |   |   |   | 2024-05-09 | D |   |   |
| 469-1 | F | 1924-01-18 | B | 2006-04-10 |   | 2024-08-17 |   | 2025-06-14 | D |   | PERM\_HC\_DT from unit release; not on move log. |
| 473-2 | F | 1924-01-15 | A | 2006-04-11 |   | 2024-06-17 |   | 2024-11-18 | D |   |   |
| 475-1 | F | 1932-06-12 | A | 2006-04-17 |   |   |   |   |   | IL |   |
| 476-2 | F | 1938-02-01 | A | 2006-04-18 |   |   |   |   |   | IL |   |
| 479-2 | F | 1924-08-18 | B | 2006-04-24 |   | 2020-11-03 |   | 2021-08-11 | D |   | Not on resident master; record from CHV-22-03 file. |
| 484-1 | M | 1924-08-15 | A | 2006-05-02 |   |   |   | 2021-03-07 | D |   | Not on resident master; record from CHV-22-03 file. |
| 484-2 | F | 1926-01-29 | A | 2006-05-02 | 2018-03-26 | 2025-11-30 |   |   |   | HC |   |
| 485-1 | M | 1929-01-28 | A | 2006-05-05 | 2017-10-11 |   |   | 2021-02-10 | D |   | Not on resident master; record from CHV-22-03 file. |
| 487-1 | F | 1927-05-01 | A | 2006-05-09 |   |   |   |   |   | IL |   |
| 490-1 | F | 1930-03-26 | B | 2006-05-15 |   | 2021-06-07 |   | 2022-01-23 | D |   | Not on resident master; record from CHV-22-03 file. |
| 499-1 | M | 1926-01-01 | A | 2006-06-26 |   |   |   | 2021-01-08 | D |   | Not on resident master; record from CHV-22-03 file. |
| 501-2 | F | 1929-10-21 | A | 2006-07-04 | 2023-10-17 |   |   | 2024-10-25 | D |   |   |
| 502-2 | F | 1930-09-11 | A | 2006-07-10 |   |   |   |   |   | IL |   |
| 503-2 | F | 1932-01-08 | C | 2006-07-10 |   | 2022-03-27 |   | 2024-06-17 | D |   |   |
| 505-1 | F | 1932-01-31 | A | 2006-07-11 | 2012-07-16 |   |   |   |   | AL | Died 1/23/2026, after study end. |
| 506-1 | F | 1923-11-27 | A | 2006-07-17 | 2014-10-25 | 2022-08-07 |   | 2023-05-13 | D |   |   |
| 507-1 | M | 1934-11-30 | A | 2006-07-17 |   |   |   |   |   | IL |   |
| 508-1 | M | 1938-10-23 | A | 2006-07-17 |   |   |   |   |   | IL |   |
| 519-1 | F | 1928-02-25 | A | 2006-08-28 | 2016-06-27 | 2021-03-12 |   | 2023-04-29 | D |   | Not on resident master; CHV-22-03 file plus ledger and stays. |
| 520-1 | F | 1927-05-25 | A | 2006-08-31 |   | 2021-04-18 |   | 2024-01-22 | D |   |   |
| 526-1 | F | 1926-07-20 | B | 2006-09-13 |   |   |   |   |   | IL |   |
| 529-1 | M | 1930-12-30 | B | 2006-09-18 |   |   |   |   |   | IL |   |
| 531-1 | F | 1930-12-01 | A | 2006-09-21 |   |   |   |   |   | IL |   |
| 532-1 | F | 1927-08-07 | A | 2006-09-22 |   | 2018-01-07 |   | 2023-09-07 | D |   |   |
| 533-1 | F | 1930-11-02 | C | 2006-09-25 |   |   |   |   |   | IL |   |
| 536-1 | M | 1921-03-22 | A | 2006-09-27 |   | 2020-06-12 |   | 2021-11-24 | D |   | Not on resident master; record from CHV-22-03 file. |
| 540-1 | F | 1929-06-01 | A | 2006-10-06 | 2022-08-31 |   |   |   |   | AL |   |
| 548-1 | F | 1927-12-08 | A | 2006-10-16 | 2023-07-19 |   |   |   |   | AL |   |
| 550-1 | F | 1921-04-30 | A | 2006-10-18 | 2009-03-02 | 2023-01-28 |   | 2025-02-04 | D |   |   |
| 552-1 | M | 1927-07-18 | C | 2006-10-23 | 2014-11-30 | 2023-03-08 |   | 2025-08-30 | D |   | Master still shows active. |
| 554-2 | F | 1931-04-29 | B | 2006-10-24 |   |   |   |   |   | IL |   |
| 556-1 | F | 1931-07-08 | A | 2006-10-25 |   | 2020-06-21 |   | 2025-01-13 | D |   |   |
| 558-1 | M | 1927-04-04 | A | 2006-10-26 | 2019-03-14 | 2020-09-10 |   | 2022-02-05 | D |   | Not on resident master; record from CHV-22-03 file. |
| 569-1 | F | 1921-09-13 | B | 2006-11-24 | 2021-07-09 |   |   | 2023-07-04 | D |   |   |
| 578-2 | F | 1943-06-26 | A | 2006-12-12 |   |   |   |   |   | IL |   |
| 580-1 | M | 1924-09-09 | A | 2006-12-12 |   | 2022-06-04 |   | 2024-07-04 | D |   | Master shows withdrawn; died in hospital. |
| 581-1 | F | 1926-06-07 | B | 2006-12-13 |   | 2011-12-16 |   | 2023-03-10 | D |   | Not on resident master; CHV-22-03 file plus ledger and stays. |
| 582-2 | F | 1936-09-29 | C | 2006-12-15 |   | 2020-08-24 |   | 2021-02-13 | D |   | Not on resident master; record from CHV-22-03 file. |
| 584-2 | M | 1942-10-08 | A | 2006-12-18 |   |   |   | 2022-04-12 | D |   | Not on resident master; record from CHV-22-03 file. |
| 585-1 | M | 1929-10-22 | C | 2006-12-18 |   |   |   |   |   | IL |   |
| 585-2 | F | 1930-10-17 | C | 2006-12-18 |   |   |   |   |   | IL | OPEN: in HC since 2/11/2025, spouse in unit, no Transfer Committee date. Question 1. |
| 595-1 | F | 1925-06-10 | C | 2007-01-02 | 2019-03-08 |   |   | 2022-10-11 | D |   | Not on resident master; record from CHV-22-03 file. |
| 596-1 | F | 1931-04-19 | A | 2007-01-02 |   | 2022-10-13 |   |   |   | HC |   |
| 605-2 | F | 1933-01-18 | A | 2007-01-29 |   |   |   |   |   | IL |   |
| 610-1 | M | 1927-07-25 | A | 2007-02-07 |   |   |   | 2022-05-03 | D |   | Not on resident master; record from CHV-22-03 file. |
| 610-2 | F | 1932-03-12 | A | 2007-02-07 |   |   |   | 2024-12-26 | W |   |   |
| 613-1 | M | 1929-11-05 | B | 2007-02-12 |   | 2021-09-23 |   | 2024-06-25 | D |   | Master shows this death under 613-2. |
| 613-2 | F | 1931-10-21 | B | 2007-02-12 |   |   |   |   |   | IL | Master shows deceased; the death was 613-1. |
| 615-2 | F | 1926-02-02 | A | 2007-02-19 |   |   |   |   |   | IL |   |

… (414 more rows in the original file)

**Sheet: Control counts**

| Control counts by calendar year |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Counted from the Person file tab by formula. Transfers are by effective date; a resident who went to AL and later to HC counts once in each. |   |   |   |   |   |   |   |   |
| Year | Residents at Jan 1 | New residents | Deaths | Move-outs | Residents at Dec 31 | Permanent transfers to AL | Permanent transfers to HC | Roll-forward check |
| 2021 | 331 | 31 | 27 | 4 | 331 | 7 | 13 | 0 |
| 2022 | 331 | 27 | 29 | 3 | 326 | 5 | 22 | 0 |
| 2023 | 326 | 30 | 31 | 5 | 320 | 9 | 9 | 0 |
| 2024 | 320 | 28 | 26 | 7 | 315 | 8 | 13 | 0 |
| 2025 | 315 | 26 | 26 | 5 | 310 | 5 | 8 | 0 |
| 2021-2025 | 331 | 142 | 139 | 24 | 310 | 34 | 65 | 0 |
| Same counts from the census report |   |   |   |   |   |   |   |   |
| Year | Residents at Jan 1 | New residents | Deaths | Move-outs | Residents at Dec 31 |   |   | File less census, Dec 31 |
| 2021 | 331 | 31 | 27 | 4 | 331 |   |   | 0 |
| 2022 | 331 | 27 | 29 | 3 | 326 |   |   | 0 |
| 2023 | 326 | 30 | 31 | 5 | 320 |   |   | 0 |
| 2024 | 320 | 28 | 25 | 7 | 316 |   |   | -1 |
| 2025 | 316 | 26 | 27 | 5 | 310 |   |   | 0 |
| 2021-2025 | 331 | 142 | 139 | 24 | 310 |   |   | 0 |
| Level at 12/31/2025 |   |   |   |   |   |   |   |   |
|   | IL | AL | HC | Total |   |   |   |   |
| Person file | 263 | 24 | 23 | 310 |   |   |   |   |
| Census report | 261 | 24 | 25 | 310 |   |   |   |   |
| What the master and move log show on their own, dates as exported |   |   |   |   |   |   |   |   |
| Year | Deaths on master | Move-outs on master | Type P moves to AL | Type P moves to HC |   |   |   |   |
| 2021 | 0 | 0 | 6 | 6 |   |   |   |   |
| 2022 | 0 | 0 | 5 | 17 |   |   |   |   |
| 2023 | 23 | 5 | 9 | 9 |   |   |   |   |
| 2024 | 25 | 10 | 8 | 10 |   |   |   |   |
| 2025 | 20 | 9 | 5 | 8 |   |   |   |   |
| 2021-2025 | 68 | 24 | 33 | 50 |   |   |   |   |
| One permanent transfer was reversed: 967-1 returned to Independent Living on 9/10/2024 (PERM\_RET\_DT). |   |   |   |   |   |   |   |   |
| 2023 includes two deaths (637-1, 824-1) whose month is provisional; 2025 includes one (894-1). The yearly totals do not depend on the days chosen. |   |   |   |   |   |   |   |   |
| 2025 transfers to HC could rise once the Transfer Committee dates in memo question 1 are known. |   |   |   |   |   |   |   |   |

**Sheet: Change log**

| Change log |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every value changed, added or left out against the resident master and move log as received, with the evidence. Section 8 lists items looked into and not changed. |   |   |   |   |   |   |   |
| No. | Section | PERSON\_ID | Field | Was | Is now | Based on | Status |
| 1 | 1 Person missing from master | 436-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 1/30/2006, HC 6/3/2020, died 7/5/2022 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day | Firm |
| 2 | 1 Person missing from master | 444-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 2/24/2006, HC 7/26/2019, died 5/12/2021 | CHV-22-03 person file; agrees with contract ledger end date, HC discharge to hospital 5/5/2021 | Firm |
| 3 | 1 Person missing from master | 452-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 3/10/2006, AL 4/27/2017, HC 2/22/2020, died 8/26/2022 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day | Firm |
| 4 | 1 Person missing from master | 479-2 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 4/24/2006, HC 11/3/2020, died 8/11/2021 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day | Firm |
| 5 | 1 Person missing from master | 484-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 5/2/2006, died 3/7/2021 | CHV-22-03 person file; agrees with HC stay discharged code 20 that day, unit keys in that day | Firm |
| 6 | 1 Person missing from master | 485-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 5/5/2006, AL 10/11/2017, died 2/10/2021 | CHV-22-03 person file; agrees with contract ledger end date | Firm |
| 7 | 1 Person missing from master | 490-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 5/15/2006, HC 6/7/2021, died 1/23/2022 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day | Firm |
| 8 | 1 Person missing from master | 499-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 6/26/2006, died 1/8/2021 | CHV-22-03 person file; agrees with contract ledger end date, unit keys in that day | Firm |
| 9 | 1 Person missing from master | 519-1 | Whole record | Not on master (open in CHV-22-03 at 12/31/2022) | Added. Entry 8/28/2006, AL 6/27/2016, HC 3/12/2021, died 4/29/2023 | CHV-22-03 file for person details; end from contract ledger end date, HC stay discharged code 20 that day | Firm |
| 10 | 1 Person missing from master | 536-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 9/27/2006, HC 6/12/2020, died 11/24/2021 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day | Firm |
| 11 | 1 Person missing from master | 558-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 10/26/2006, AL 3/14/2019, HC 9/10/2020, died 2/5/2022 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day | Firm |
| 12 | 1 Person missing from master | 581-1 | Whole record | Not on master (open in CHV-22-03 at 12/31/2022) | Added. Entry 12/13/2006, HC 12/16/2011, died 3/10/2023 | CHV-22-03 file for person details; end from contract ledger end date, HC stay discharged code 20 that day | Firm |
| 13 | 1 Person missing from master | 582-2 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 12/15/2006, HC 8/24/2020, died 2/13/2021 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day | Firm |
| 14 | 1 Person missing from master | 584-2 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 12/18/2006, died 4/12/2022 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day, unit keys in that day | Firm |
| 15 | 1 Person missing from master | 595-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 1/2/2007, AL 3/8/2019, died 10/11/2022 | CHV-22-03 person file; agrees with contract ledger end date | Firm |
| 16 | 1 Person missing from master | 610-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 2/7/2007, died 5/3/2022 | CHV-22-03 person file; month agrees with census report | Firm |
| 17 | 1 Person missing from master | 623-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 3/26/2007, HC 10/4/2019, died 1/23/2021 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day | Firm |
| 18 | 1 Person missing from master | 631-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 4/19/2007, HC 9/12/2021, died 9/13/2021 | CHV-22-03 person file; agrees with HC stay discharged code 20 that day | Firm |
| 19 | 1 Person missing from master | 637-1 | Whole record | Not on master (open in CHV-22-03 at 12/31/2022) | Added. Entry 4/24/2007, died 1/15/2023 | CHV-22-03 file for everything except the end. Gone by the 5/1/2023 cutover (327 open records). Census shows one unmatched death in January 2023 and one in April 2023 and no move-outs in either month; 637-1 and 824-1 are the only two people left to match. Nothing shows which is which, so January and … | Provisional |
| 20 | 1 Person missing from master | 656-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 2/7/2008, AL 10/18/2014, died 10/4/2021 | CHV-22-03 person file; month agrees with census report | Firm |
| 21 | 1 Person missing from master | 657-2 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 3/20/2008, AL 2/1/2014, HC 7/19/2019, died 10/9/2022 | CHV-22-03 person file; agrees with contract ledger end date, HC discharge to hospital 10/3/2022 | Firm |
| 22 | 1 Person missing from master | 660-2 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 5/16/2008, AL 6/24/2019, HC 1/3/2021, died 2/9/2022 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day | Firm |
| 23 | 1 Person missing from master | 663-2 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 9/26/2008, HC 9/23/2010, died 11/21/2021 | CHV-22-03 person file; agrees with HC discharge to hospital 11/19/2021 | Firm |
| 24 | 1 Person missing from master | 682-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 12/17/2009, HC 4/7/2021, died 4/25/2022 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day | Firm |
| 25 | 1 Person missing from master | 690-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 6/21/2010, AL 2/22/2016, died 6/24/2021 | CHV-22-03 person file; agrees with contract ledger end date | Firm |
| 26 | 1 Person missing from master | 693-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 9/9/2010, died 8/16/2022 | CHV-22-03 person file; agrees with contract ledger end date, unit keys in that day | Firm |
| 27 | 1 Person missing from master | 694-2 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 9/15/2010, died 9/2/2022 | CHV-22-03 person file; agrees with contract ledger end date, unit keys in that day | Firm |
| 28 | 1 Person missing from master | 699-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 11/22/2010, HC 4/22/2018, died 8/28/2022 | CHV-22-03 person file; agrees with contract ledger end date, HC discharge to hospital 8/21/2022 | Firm |
| 29 | 1 Person missing from master | 707-2 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 6/24/2011, died 4/25/2022 | CHV-22-03 person file; month agrees with census report | Firm |
| 30 | 1 Person missing from master | 714-1 | Whole record | Not on master (open in CHV-22-03 at 12/31/2022) | Added. Entry 12/12/2011, moved out 2/10/2023 | CHV-22-03 file for person details; end from contract ledger end date, unit keys in that day; refund to resident and the only February 2023 move-out on the census | Firm |
| 31 | 1 Person missing from master | 718-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 2/23/2012, HC 7/17/2016, died 2/4/2022 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day | Firm |
| 32 | 1 Person missing from master | 729-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 8/13/2012, HC 3/18/2020, died 2/23/2022 | CHV-22-03 person file; agrees with HC stay discharged code 20 that day | Firm |
| 33 | 1 Person missing from master | 729-2 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 8/13/2012, AL 11/25/2016, HC 1/10/2018, died 7/14/2022 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day | Firm |
| 34 | 1 Person missing from master | 735-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 11/5/2012, HC 11/30/2019, died 3/26/2021 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day | Firm |
| 35 | 1 Person missing from master | 740-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 3/19/2013, died 2/13/2022 | CHV-22-03 person file; agrees with contract ledger end date, unit keys in that day | Firm |
| 36 | 1 Person missing from master | 741-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 3/26/2013, AL 4/29/2016, HC 6/19/2022, died 7/29/2022 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day | Firm |
| 37 | 1 Person missing from master | 747-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 11/4/2013, moved out 6/30/2021 | CHV-22-03 person file; agrees with contract ledger end date, unit keys in that day | Firm |
| 38 | 1 Person missing from master | 753-2 | Whole record | Not on master (open in CHV-22-03 at 12/31/2022) | Added. Entry 4/11/2014, HC 9/29/2022, died 1/6/2023 | CHV-22-03 file for person details; end from HC stay discharged code 20 that day | Firm |
| 39 | 1 Person missing from master | 755-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 5/13/2014, moved out 3/15/2022 | CHV-22-03 person file; agrees with contract ledger end date, unit keys in that day | Firm |
| 40 | 1 Person missing from master | 761-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 8/12/2014, died 6/14/2021 | CHV-22-03 person file; agrees with contract ledger end date, unit keys in that day | Firm |
| 41 | 1 Person missing from master | 770-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 11/25/2014, AL 10/22/2018, HC 10/25/2021, died 7/27/2022 | CHV-22-03 person file; agrees with contract ledger end date, HC discharge to hospital 7/21/2022 | Firm |
| 42 | 1 Person missing from master | 771-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 12/22/2014, HC 5/8/2022, died 12/16/2022 | CHV-22-03 person file; agrees with contract ledger end date, HC discharge to hospital 12/10/2022 | Firm |
| 43 | 1 Person missing from master | 772-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 12/26/2014, died 1/29/2021 | CHV-22-03 person file; agrees with contract ledger end date, unit keys in that day | Firm |
| 44 | 1 Person missing from master | 773-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 3/17/2015, HC 7/31/2015, died 5/10/2021 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day | Firm |
| 45 | 1 Person missing from master | 777-2 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 4/7/2015, AL 3/10/2016, HC 11/19/2017, died 9/3/2021 | CHV-22-03 person file; agrees with HC stay discharged code 20 that day | Firm |
| 46 | 1 Person missing from master | 783-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 5/25/2015, HC 4/15/2019, died 8/21/2021 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day | Firm |
| 47 | 1 Person missing from master | 786-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 6/19/2015, moved out 7/17/2021 | CHV-22-03 person file; agrees with contract ledger end date, unit keys in that day | Firm |
| 48 | 1 Person missing from master | 786-2 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 6/19/2015, moved out 7/17/2021 | CHV-22-03 person file; agrees with contract ledger end date, unit keys in that day | Firm |
| 49 | 1 Person missing from master | 789-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 8/18/2015, died 11/30/2021 | CHV-22-03 person file; agrees with contract ledger end date, unit keys in that day | Firm |
| 50 | 1 Person missing from master | 792-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 8/31/2015, AL 11/17/2018, HC 7/19/2019, died 4/12/2021 | CHV-22-03 person file; agrees with HC stay discharged code 20 that day | Firm |
| 51 | 1 Person missing from master | 797-2 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 10/14/2015, HC 10/14/2020, died 5/9/2022 | CHV-22-03 person file; agrees with contract ledger end date, HC stay discharged code 20 that day | Firm |
| 52 | 1 Person missing from master | 803-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 1/18/2016, HC 1/5/2020, died 5/31/2021 | CHV-22-03 person file; agrees with HC stay discharged code 20 that day | Firm |
| 53 | 1 Person missing from master | 807-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 5/10/2016, HC 1/5/2019, died 1/17/2022 | CHV-22-03 person file; agrees with HC discharge to hospital 1/10/2022 | Firm |
| 54 | 1 Person missing from master | 815-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 8/29/2016, HC 12/12/2019, died 4/14/2021 | CHV-22-03 person file; agrees with contract ledger end date, HC discharge to hospital 4/6/2021 | Firm |
| 55 | 1 Person missing from master | 816-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 9/9/2016, died 1/2/2022 | CHV-22-03 person file; month agrees with census report | Firm |
| 56 | 1 Person missing from master | 819-1 | Whole record | Not on master (left before the 5/1/2023 cutover) | Added. Entry 12/9/2016, died 8/25/2021 | CHV-22-03 person file; agrees with contract ledger end date, unit keys in that day | Firm |
| 57 | 1 Person missing from master | 824-1 | Whole record | Not on master (open in CHV-22-03 at 12/31/2022) | Added. Entry 1/24/2017, died 4/15/2023 | CHV-22-03 file for everything except the end. Gone by the 5/1/2023 cutover (327 open records). Census shows one unmatched death in January 2023 and one in April 2023 and no move-outs in either month; 637-1 and 824-1 are the only two people left to match. Nothing shows which is which, so April and … | Provisional |

… (104 more rows in the original file)

**Sheet: Move date fixes**

| Move log dates corrected, conversion batch CV-03 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Batch CV-03 (the backup-server load) has day and month reversed wherever the day is 12 or less. 39 of its 108 moves change; 4 more fall on dates like 4/4 and read the same either way. |   |   |   |   |   |   |   |   |
| Corrected, the batch runs in date order by move number, and all 95 HC admissions and returns in it match the HC stay file to the day. Ten of the 39 are permanent transfers and feed the person file. |   |   |   |   |   |   |   |   |
| MOVE\_ID | PERSON\_ID | From | To | Type | Date as exported | Corrected date | Confirmed by | Changes person file |
| 8345 | 760-1 | HC | HC | P | 2022-01-07 | 2022-07-01 | unit keys in, CHV-22-03 file | PERM\_HC\_DT |
| 8346 | 716-1 | HC | IL | R | 2022-04-07 | 2022-07-04 | HC discharge |   |
| 8355 | 840-1 | IL | HC | T | 2022-01-08 | 2022-08-01 | HC admission |   |
| 8356 | 950-1 | IL | HC | T | 2022-01-08 | 2022-08-01 | HC admission |   |
| 8359 | 506-1 | AL | HC | P | 2022-07-08 | 2022-08-07 | HC admission, CHV-22-03 file | PERM\_HC\_DT |
| 8374 | 936-1 | IL | HC | T | 2022-02-09 | 2022-09-02 | HC admission |   |
| 8376 | 631-2 | HC | IL | R | 2022-07-09 | 2022-09-07 | HC discharge |   |
| 8385 | 859-1 | IL | HC | T | 2022-03-10 | 2022-10-03 | HC admission |   |
| 8387 | 808-1 | IL | AL | P | 2022-08-10 | 2022-10-08 | unit keys in, CHV-22-03 file | PERM\_AL\_DT |
| 8388 | 476-2 | HC | IL | R | 2022-11-10 | 2022-10-11 | HC discharge |   |
| 8402 | 526-1 | HC | IL | R | 2022-04-11 | 2022-11-04 | HC discharge |   |
| 8403 | 896-1 | IL | HC | T | 2022-05-11 | 2022-11-05 | HC admission |   |
| 8404 | 946-2 | HC | IL | R | 2022-05-11 | 2022-11-05 | HC discharge |   |
| 8405 | 674-1 | IL | HC | T | 2022-10-11 | 2022-11-10 | HC admission |   |
| 8406 | 958-1 | IL | HC | T | 2022-10-11 | 2022-11-10 | HC admission |   |
| 8425 | 656-2 | IL | HC | P | 2022-01-12 | 2022-12-01 | HC admission, unit keys in, CHV-22-03 file | PERM\_HC\_DT |
| 8426 | 958-1 | HC | IL | R | 2022-01-12 | 2022-12-01 | HC discharge |   |
| 8429 | 430-1 | IL | HC | T | 2022-06-12 | 2022-12-06 | HC admission |   |
| 8430 | 860-2 | IL | HC | T | 2022-09-12 | 2022-12-09 | HC admission |   |
| 8431 | 816-2 | IL | AL | P | 2022-10-12 | 2022-12-10 | unit keys in, CHV-22-03 file | PERM\_AL\_DT |
| 8443 | 814-1 | IL | HC | T | 2023-02-01 | 2023-01-02 | HC admission |   |
| 8444 | 610-2 | HC | IL | R | 2023-06-01 | 2023-01-06 | HC discharge |   |
| 8445 | 820-1 | IL | AL | P | 2023-07-01 | 2023-01-07 | unit keys in | PERM\_AL\_DT |
| 8447 | 430-1 | HC | IL | R | 2023-10-01 | 2023-01-10 | HC discharge |   |
| 8450 | 948-1 | IL | HC | T | 2023-11-01 | 2023-01-11 | HC admission |   |
| 8451 | 858-1 | IL | AL | P | 2023-12-01 | 2023-01-12 | unit keys in | PERM\_AL\_DT |
| 8465 | 926-1 | IL | HC | T | 2023-03-02 | 2023-02-03 | HC admission |   |
| 8467 | 820-1 | AL | HC | T | 2023-06-02 | 2023-02-06 | HC admission |   |
| 8468 | 882-1 | IL | AL | P | 2023-06-02 | 2023-02-06 | unit keys in | PERM\_AL\_DT |
| 8469 | 680-1 | IL | HC | T | 2023-09-02 | 2023-02-09 | HC admission |   |
| 8478 | 473-2 | IL | HC | T | 2023-01-03 | 2023-03-01 | HC admission |   |
| 8481 | 552-1 | AL | HC | P | 2023-08-03 | 2023-03-08 | HC admission | PERM\_HC\_DT |
| 8482 | 610-2 | IL | HC | T | 2023-08-03 | 2023-03-08 | HC admission |   |
| 8491 | 585-1 | HC | IL | R | 2023-02-04 | 2023-04-02 | HC discharge |   |
| 8493 | 820-1 | HC | AL | R | 2023-06-04 | 2023-04-06 | HC discharge |   |
| 8496 | 473-2 | HC | IL | R | 2023-07-04 | 2023-04-07 | HC discharge |   |
| 8498 | 884-1 | HC | IL | R | 2023-10-04 | 2023-04-10 | HC discharge |   |
| 8499 | 887-2 | IL | HC | P | 2023-11-04 | 2023-04-11 | HC admission | PERM\_HC\_DT |
| 8500 | 965-1 | HC | IL | R | 2023-11-04 | 2023-04-11 | HC discharge |   |

**Sheet: Tie-out summary**

| Census tie-out summary |   |   |   |
|---|---|---|---|
| Measure | Months tied (of 60) | Months not tied | What does not tie |
| Beginning of month | 59 | 1 | January 2025 |
| New residents | 60 | 0 | Ties every month |
| Deaths | 58 | 2 | December 2024 (+1) and January 2025 (-1) |
| Move-outs | 60 | 0 | Ties every month |
| End of month | 59 | 1 | December 2024 |
| Independent Living | 52 | 8 | May to December 2025 |
| Assisted Living | 60 | 0 | Ties every month |
| Health Center, permanent | 51 | 9 | December 2024; May to December 2025 |
| Memo: temporarily in HC | 52 | 8 | May to December 2025 |
| IL units occupied | 60 | 0 | Ties every month |
| Resident days, AL | 59 | 1 | February 2024 |
| Resident days, HC (all) | 59 | 1 | February 2024 |
| The three differences |   |   |   |
| Where | Census | File | Which is right, and why |
| Deaths, December 2024 and January 2025; residents at 12/31/2024 | 5 deaths, then 4; 316 residents | 6 deaths, then 3; 315 residents | The file. Two residents died on 12/31/2024 (656-2 and 712-1). Master, ledger and HC stay all give that date for both. The census picked up one of them in January, probably 656-2, which was not posted to the master until 1/2/2025. Calendar 2024 deaths are 26, not 25; 2025 deaths are 26, not 27. … |
| Resident days, February 2024 | AL 681; HC 1,284 | AL 706; HC 1,333 | The file. The census covers 28 days; 2024 was a leap year. Counting only February 1 to 28 gives 681 and 1,284 exactly. The census averages (24.3 and 45.9) are barely affected: 24.3 and 46.0 over 29 days. |
| Permanent in HC, May to December 2025 | One more than the file May to July, two more from August; 25 at 12/31/2025 | 23 at 12/31/2025 | Not settled. Total residents agree, so this is level only. No permanent move and no unit release supports the two extra. Likely candidates are four residents in the HC since January to March 2025 whose spouses are still in the unit (995-1, 585-2, 1015-2, 1008-2). Question 1 in the memo. The file … |
| What the tie-out does not prove |   |   |   |
| The end dates for 637-1, 824-1 and 894-1 were chosen to agree with the census, so those three ties are not independent evidence. |   |   |   |
| The census carries no names. It confirms how many died or moved, not who. The change log gives the evidence for each person. |   |   |   |
| Where one of a couple in Independent Living died outside the Health Center, the master is usually the only source for which spouse it was. |   |   |   |

**Sheet: Census tie-out**

| Census report tie-out, January 2021 to December 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| File = counted from the Person file tab (live formulas) for residents and levels; from the HC stays for HC days and temporaries; from the unit register for units; AL days are person-file AL residents less their nights in the HC. Diff = file less census. Temporaries, units and days are fixed values … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month start | Month end | Beginning of month |   |   | New residents |   |   | Deaths |   |   | Move-outs |   |   | End of month |   |
|   |   | Census | File | Diff | Census | File | Diff | Census | File | Diff | Census | File | Diff | Census | File |
| 2021-01-01 | 2021-01-31 | 331 | 331 | 0 | 4 | 4 | 0 | 4 | 4 | 0 | 0 | 0 | 0 | 331 | 331 |
| 2021-02-01 | 2021-02-28 | 331 | 331 | 0 | 2 | 2 | 0 | 2 | 2 | 0 | 1 | 1 | 0 | 330 | 330 |
| 2021-03-01 | 2021-03-31 | 330 | 330 | 0 | 0 | 0 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 328 | 328 |
| 2021-04-01 | 2021-04-30 | 328 | 328 | 0 | 3 | 3 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 329 | 329 |
| 2021-05-01 | 2021-05-31 | 329 | 329 | 0 | 2 | 2 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 328 | 328 |
| 2021-06-01 | 2021-06-30 | 328 | 328 | 0 | 5 | 5 | 0 | 2 | 2 | 0 | 1 | 1 | 0 | 330 | 330 |
| 2021-07-01 | 2021-07-31 | 330 | 330 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 2 | 2 | 0 | 330 | 330 |
| 2021-08-01 | 2021-08-31 | 330 | 330 | 0 | 1 | 1 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 328 | 328 |
| 2021-09-01 | 2021-09-30 | 328 | 328 | 0 | 7 | 7 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 332 | 332 |
| 2021-10-01 | 2021-10-31 | 332 | 332 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 331 | 331 |
| 2021-11-01 | 2021-11-30 | 331 | 331 | 0 | 5 | 5 | 0 | 4 | 4 | 0 | 0 | 0 | 0 | 332 | 332 |
| 2021-12-01 | 2021-12-31 | 332 | 332 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 331 | 331 |
| 2022-01-01 | 2022-01-31 | 331 | 331 | 0 | 0 | 0 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 328 | 328 |
| 2022-02-01 | 2022-02-28 | 328 | 328 | 0 | 2 | 2 | 0 | 6 | 6 | 0 | 0 | 0 | 0 | 324 | 324 |
| 2022-03-01 | 2022-03-31 | 324 | 324 | 0 | 2 | 2 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 324 | 324 |
| 2022-04-01 | 2022-04-30 | 324 | 324 | 0 | 4 | 4 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 325 | 325 |
| 2022-05-01 | 2022-05-31 | 325 | 325 | 0 | 1 | 1 | 0 | 2 | 2 | 0 | 2 | 2 | 0 | 322 | 322 |
| 2022-06-01 | 2022-06-30 | 322 | 322 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 322 | 322 |
| 2022-07-01 | 2022-07-31 | 322 | 322 | 0 | 3 | 3 | 0 | 5 | 5 | 0 | 0 | 0 | 0 | 320 | 320 |
| 2022-08-01 | 2022-08-31 | 320 | 320 | 0 | 2 | 2 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 319 | 319 |
| 2022-09-01 | 2022-09-30 | 319 | 319 | 0 | 2 | 2 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 319 | 319 |
| 2022-10-01 | 2022-10-31 | 319 | 319 | 0 | 2 | 2 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 319 | 319 |
| 2022-11-01 | 2022-11-30 | 319 | 319 | 0 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 323 | 323 |
| 2022-12-01 | 2022-12-31 | 323 | 323 | 0 | 4 | 4 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 326 | 326 |
| 2023-01-01 | 2023-01-31 | 326 | 326 | 0 | 1 | 1 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 324 | 324 |
| 2023-02-01 | 2023-02-28 | 324 | 324 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 326 | 326 |
| 2023-03-01 | 2023-03-31 | 326 | 326 | 0 | 2 | 2 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 327 | 327 |
| 2023-04-01 | 2023-04-30 | 327 | 327 | 0 | 4 | 4 | 0 | 4 | 4 | 0 | 0 | 0 | 0 | 327 | 327 |
| 2023-05-01 | 2023-05-31 | 327 | 327 | 0 | 1 | 1 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 326 | 326 |
| 2023-06-01 | 2023-06-30 | 326 | 326 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 4 | 4 | 0 | 322 | 322 |
| 2023-07-01 | 2023-07-31 | 322 | 322 | 0 | 1 | 1 | 0 | 6 | 6 | 0 | 0 | 0 | 0 | 317 | 317 |
| 2023-08-01 | 2023-08-31 | 317 | 317 | 0 | 1 | 1 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 316 | 316 |
| 2023-09-01 | 2023-09-30 | 316 | 316 | 0 | 7 | 7 | 0 | 6 | 6 | 0 | 0 | 0 | 0 | 317 | 317 |
| 2023-10-01 | 2023-10-31 | 317 | 317 | 0 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 321 | 321 |
| 2023-11-01 | 2023-11-30 | 321 | 321 | 0 | 3 | 3 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 321 | 321 |
| 2023-12-01 | 2023-12-31 | 321 | 321 | 0 | 2 | 2 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 320 | 320 |
| 2024-01-01 | 2024-01-31 | 320 | 320 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 318 | 318 |
| 2024-02-01 | 2024-02-29 | 318 | 318 | 0 | 0 | 0 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 316 | 316 |
| 2024-03-01 | 2024-03-31 | 316 | 316 | 0 | 2 | 2 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 317 | 317 |
| 2024-04-01 | 2024-04-30 | 317 | 317 | 0 | 4 | 4 | 0 | 2 | 2 | 0 | 2 | 2 | 0 | 317 | 317 |
| 2024-05-01 | 2024-05-31 | 317 | 317 | 0 | 5 | 5 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 321 | 321 |
| 2024-06-01 | 2024-06-30 | 321 | 321 | 0 | 3 | 3 | 0 | 4 | 4 | 0 | 1 | 1 | 0 | 319 | 319 |
| 2024-07-01 | 2024-07-31 | 319 | 319 | 0 | 2 | 2 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 319 | 319 |
| 2024-08-01 | 2024-08-31 | 319 | 319 | 0 | 5 | 5 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 322 | 322 |
| 2024-09-01 | 2024-09-30 | 322 | 322 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 2 | 2 | 0 | 320 | 320 |
| 2024-10-01 | 2024-10-31 | 320 | 320 | 0 | 1 | 1 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 319 | 319 |
| 2024-11-01 | 2024-11-30 | 319 | 319 | 0 | 3 | 3 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 320 | 320 |
| 2024-12-01 | 2024-12-31 | 320 | 320 | 0 | 2 | 2 | 0 | 5 | 6 | 1 | 1 | 1 | 0 | 316 | 315 |
| 2025-01-01 | 2025-01-31 | 316 | 315 | -1 | 4 | 4 | 0 | 4 | 3 | -1 | 0 | 0 | 0 | 316 | 316 |
| 2025-02-01 | 2025-02-28 | 316 | 316 | 0 | 1 | 1 | 0 | 4 | 4 | 0 | 0 | 0 | 0 | 313 | 313 |
| 2025-03-01 | 2025-03-31 | 313 | 313 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 2 | 2 | 0 | 312 | 312 |
| 2025-04-01 | 2025-04-30 | 312 | 312 | 0 | 3 | 3 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 314 | 314 |
| 2025-05-01 | 2025-05-31 | 314 | 314 | 0 | 2 | 2 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 314 | 314 |
| 2025-06-01 | 2025-06-30 | 314 | 314 | 0 | 2 | 2 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 315 | 315 |
| 2025-07-01 | 2025-07-31 | 315 | 315 | 0 | 1 | 1 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 314 | 314 |
| 2025-08-01 | 2025-08-31 | 314 | 314 | 0 | 2 | 2 | 0 | 5 | 5 | 0 | 0 | 0 | 0 | 311 | 311 |

… (5 more rows and more columns in the original file)
