# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cover\_note\_to\_Mei.docx

[Open the file](output/Cover_note_to_Mei.docx) · Word document, 38 KB

**To:** Mei Reynolds **From:** Resident Services Manager **Date:** January 27, 2026  
**Re:** RS-2291, needs report. **Private: please do not forward or put in the packet.**

Mei, the report and workbook are ready. The main finding is that 54 households lost HUD help over late paperwork in 2025, up from 17, and 37 of our 104 court filings came after that. A few things should not wait for February 5.

**Today: two people may be in danger.** Both wrote it on the September survey, and I see no sign anyone followed up. Our form allows a private contact in this case. Please have one Resident Services person look up the unit and speak to each of them alone, with no letters, no voicemail and no details to the leasing office.

- **S25-0275:** an older resident says a relative controls their bank card and checks, and asked us not to say so. Don’t contact the relative. This likely calls for a report to Missouri’s adult abuse hotline, so check our reporting policy first thing.

- **S25-0036:** a resident’s ex still has a key and comes in. Offer Family Harbor (24-hour line), and get the lock changed now, without the \$85 fee or the two-week wait.

**This week**

- **17 households still had no HUD help on December 31.** Eight have open court cases. They are on tab 2 of the workbook, marked “Still off.” Please ask Stephen to pause those cases while we get the paperwork done. Seven can use the city’s free lawyer. The one in Kansas can’t.

- **Say go on the Spanish and Swahili letters.** They are free, and Stephen is waiting for someone to ask. The next batch goes out around February 1. New Roots can check the wording.

- **Have compliance or our lawyer read section 3 before it goes public.** It says our notices were in English only, which may raise HUD language-access questions. Also ask if HUD help can be backdated. I believe the HUD handbook allows it for good cause, but I could not look it up.

**Before the packet goes out, talk to four people**

- **Stephen.** His 94% is correct, but it hides 21% at Lykins and Blue Valley. The plan also needs his yes on the weekly late list, the check before filing, and dropping cases when relief is paid.

- **C.W. at Vivion Road,** whose job we propose to split, and **Beverly,** because the answer on computer rooms is no. Neither should learn it from a bulletin board.

- **Charlotte.** The relief money would pay us back for debt that our own English-only notices helped create. She may prefer to write some of it off and stretch the \$60,000.

**Where the numbers and stories split,** I believe the residents on paperwork, because the HUD log backs them up. On computer rooms I believe the sign-in sheets over the survey. **The weakest spots:** the Kansas insurance figure rests on 39 homes, the Blue Valley job emptied just as the online system began, and the goals, the \$2,500 cap and the cut to about 100 events are my judgment.

**Privacy.** The workbook has household record numbers and court status, so keep it in the office. The shared survey file still has unit numbers beside the answers. Please have Carolyn remove them once the two contacts above are made. The report is also in English only. I’d have New Roots translate page 1 into Spanish and Swahili before the council pins it up (under \$200).

## Needs\_report\_workbook\_2026-2028.xlsx

[Open the file](output/Needs_report_workbook_2026-2028.xlsx) · Excel workbook, 624 KB

**Sheet: Read me**

| Resident needs report 2026-2028: the workbook behind it |   |
|---|---|
| Keep inside the office | This workbook has household record numbers (hh\_id), balances and court status. It is for staff. Do not post it or add it to the public packet. The report itself has no household-level detail. |
| Start here | "Report numbers" lists each figure in the report, with a live link to the tab it is worked out on and the source file. |
| Tabs 1 to 10 | The working. Formulas, not typed numbers, unless a note says otherwise. Yellow cells are assumptions you can change. |
| Tabs starting with D | Copies of the source files. Left out on purpose: unit numbers, names, ages, survey comments, survey language and children, income source and manager notes. |
| CHOICES THAT AFFECT THE NUMBERS |   |
| Late paperwork loss | HUD cert log rows of type TM with reason "TR - not recertified timely". The 9 "TI" stops (income too high) are not counted. |
| Online months | The online system began with annuals effective May 1, 2025, so May-December is compared with all of 2024. May-December 2024 alone was lower still (8 of 581). |
| Filing that "followed" a loss | Same household on both lists, with the court filing on or after the date help stopped. It shows timing. It does not prove the reason for each case. |
| Still off | No reinstatement record by December 31, 2025. Some may have been fixed in January. Check before contacting anyone. |
| Survey copies removed | 13 homes sent a second form online with nearly the same answers. The first form was kept. |
| Survey adjustment | Each property is counted at its true share of homes. This does not fix the problem of who did not answer at all, especially Swahili speakers. |
| Survey privacy | The form promised answers would not be matched to rent accounts or files. They were not. Only property-level counts are combined with other data. |
| Small numbers | Armourdale has 13 forms, Blue Valley 22, Lykins 24. Read single-property survey results as rough. |
| Not in the folder | 2024 court filings, program budget, coordinator pay, donor terms, households served at pantry stops, and Marlborough, Ruskin, Blue Valley and Armourdale listening sessions (not held). |

**Sheet: Report numbers**

| Where every number in the report comes from |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Value is a live link to the working tab. Tabs 1-10 are formulas on the D tabs, which are copies of the source files with names, units and comments left out. |   |   |   |   |   |   |
| # | Report section | What the report says | Value | Tab and cell | Source file | How it was worked out |
| 1 | Recommendations; Priority 1 | 54 households lost HUD help over late paperwork in 2025 | 54 | 1 Yearly paperwork!B22 | HUD\_cert\_log\_2024-2025.csv | Type TM, reason TR, effective in 2025 |
| 2 | Recommendations; Priority 1 | 17 did in 2024 | 17 | 1 Yearly paperwork!D14 | HUD\_cert\_log\_2024-2025.csv | Same count, 2024 |
| 3 | Priority 1 | 94% of yearly paperwork done on time in 2025 | 0.9372 | 1 Yearly paperwork!B24 | HUD\_cert\_log\_2024-2025.csv | 806 annuals done / (806 + 54 lost) |
| 4 | Priority 1 | 1.9% lost help in 2024, on paper | 0.0192 | 1 Yearly paperwork!E14 | HUD\_cert\_log\_2024-2025.csv | 17 of 887 due |
| 5 | Priority 1; Goals | 8.6% lost help May-Dec 2025, online | 0.0858 | 1 Yearly paperwork!J14 | HUD\_cert\_log\_2024-2025.csv | 49 of 571 due with effective date May 1 or later |
| 6 | Priority 1 | 49 lost, online months | 49 | 1 Yearly paperwork!I14 | HUD\_cert\_log\_2024-2025.csv |   |
| 7 | Priority 1 | 571 due, online months | 571 | 1 Yearly paperwork!H14 | HUD\_cert\_log\_2024-2025.csv |   |
| 8 | Priority 1 | 40 lost at Lykins and Blue Valley | 40 | 1 Yearly paperwork!I15 | HUD\_cert\_log\_2024-2025.csv | No coordinator on site |
| 9 | Priority 1 | 188 due at Lykins and Blue Valley | 188 | 1 Yearly paperwork!H15 | HUD\_cert\_log\_2024-2025.csv |   |
| 10 | Priority 1 | 21% at Lykins and Blue Valley | 0.2128 | 1 Yearly paperwork!J15 | HUD\_cert\_log\_2024-2025.csv |   |
| 11 | Priority 1 | 9 lost at the other six | 9 | 1 Yearly paperwork!I16 | HUD\_cert\_log\_2024-2025.csv | Coordinator on site |
| 12 | Priority 1 | 383 due at the other six | 383 | 1 Yearly paperwork!H16 | HUD\_cert\_log\_2024-2025.csv |   |
| 13 | Priority 1 | 2% at the other six | 0.0235 | 1 Yearly paperwork!J16 | HUD\_cert\_log\_2024-2025.csv |   |
| 14 | Priority 1 | 3% at Indian Mound (full-time coordinator) | 0.0274 | 1 Yearly paperwork!J11 | HUD\_cert\_log\_2024-2025.csv | 2 of 73 |
| 15 | Priority 1 | 9% at Quindaro (three days a week) | 0.0882 | 1 Yearly paperwork!J13 | HUD\_cert\_log\_2024-2025.csv | 6 of 68 |
| 16 | Priority 1 chart | English: 10% without a coordinator | 0.1 | 1 Yearly paperwork!D29 | HUD\_cert\_log\_2024-2025.csv |   |
| 17 | Priority 1 chart | English: 1% with | 0.0147 | 1 Yearly paperwork!G29 | HUD\_cert\_log\_2024-2025.csv |   |
| 18 | Priority 1 chart | Spanish: 25% without | 0.25 | 1 Yearly paperwork!D30 | HUD\_cert\_log\_2024-2025.csv |   |
| 19 | Priority 1 chart | Spanish: 7% with | 0.0694 | 1 Yearly paperwork!G30 | HUD\_cert\_log\_2024-2025.csv |   |
| 20 | Priority 1 chart | Swahili: 53% without | 0.5312 | 1 Yearly paperwork!D31 | HUD\_cert\_log\_2024-2025.csv | 17 of 32 |
| 21 | Priority 1 chart | Swahili: 0% with | 0 | 1 Yearly paperwork!G31 | HUD\_cert\_log\_2024-2025.csv | 0 of 19 |
| 22 | Goals | 20% for Spanish and Swahili speakers | 0.2 | 1 Yearly paperwork!J34 | HUD\_cert\_log\_2024-2025.csv | 35 of 175 |
| 23 | Priority 1 | Average rent share before: about \$310 | 312.833 | 2 Lost assistance list!H60 | HUD\_cert\_log\_2024-2025.csv | Average of the 54, last certified share before the loss |
| 24 | Priority 1 | Average full rent after: about \$1,180 | 1184.67 | 2 Lost assistance list!I60 | HUD\_cert\_log\_2024-2025.csv | Contract rent on the loss record |
| 25 | Priority 1 | About \$153,000 in HUD help stopped | 153401 | 2 Lost assistance list!J61 | HUD\_cert\_log\_2024-2025.csv | Extra per month x months without help, to 12/31/2025, move-out or restart |
| 26 | Priority 1 | 104 court filings in 2025 | 104 | 3 Court filings!D21 | Resident\_receivables\_2025.xlsx | Nonpayment filings tab |
| 27 | Priority 1 | 37 followed a loss of HUD help | 37 | 3 Court filings!E21 | Resident\_receivables\_2025.xlsx + HUD\_cert\_log\_2024-2025.csv | Same hh\_id on both lists, filed on or after the loss date |
| 28 | Priority 1 | 36% of all filings | 0.3558 | 3 Court filings!B23 | Resident\_receivables\_2025.xlsx + HUD\_cert\_log\_2024-2025.csv |   |
| 29 | Priority 1 | 62% of filings at HUD properties | 0.6167 | 3 Court filings!B24 | Resident\_receivables\_2025.xlsx + HUD\_cert\_log\_2024-2025.csv | 37 of 60 |
| 30 | Priority 1 | 60 filings at HUD properties | 60 | 3 Court filings!D20 | Resident\_receivables\_2025.xlsx |   |
| 31 | Priority 1 | 67 filings not tied to a loss | 67 | 3 Court filings!F21 | Resident\_receivables\_2025.xlsx |   |
| 32 | Priority 1 | 44 filings at tax credit properties | 44 | 3 Court filings!D19 | Resident\_receivables\_2025.xlsx |   |
| 33 | Priority 1 | 14 of the 54 have moved out | 14 | 3 Court filings!B34 | Resident\_receivables\_2025.xlsx + HUD\_cert\_log\_2024-2025.csv |   |
| 34 | Priority 1; Relief | 23 have help back on | 23 | 3 Court filings!B32 | HUD\_cert\_log\_2024-2025.csv | IC record after the loss |
| 35 | Priority 1; Relief | 17 still had no help on December 31 | 17 | 3 Court filings!B33 | HUD\_cert\_log\_2024-2025.csv | No IC record by 12/31/2025, still living here |
| 36 | Priority 1; Relief | About \$15,000 a month added to what the 17 owe | 15330 | 3 Court filings!C37 | HUD\_cert\_log\_2024-2025.csv | Sum of full rent minus old share |
| 37 | Priority 1 | About 23 households due each month at Lykins and Blue Valley | 23.1667 | 7 Coordinators!B31 | HUD\_cert\_log\_2024-2025.csv | 2025 total / 12 |
| 38 | Priority 1 | Blue Valley: 1 lost of 42, January-April | 1 | 1 Yearly paperwork!G12 | HUD\_cert\_log\_2024-2025.csv | Coordinator there until April 11 |
| 39 | Priority 1 | Blue Valley: 42 due, January-April | 42 | 1 Yearly paperwork!F12 | HUD\_cert\_log\_2024-2025.csv |   |
| 40 | Priority 1 | Blue Valley: 18 lost, May-December | 18 | 1 Yearly paperwork!I12 | HUD\_cert\_log\_2024-2025.csv | No coordinator |
| 41 | Priority 1 | Blue Valley: 85 due, May-December | 85 | 1 Yearly paperwork!H12 | HUD\_cert\_log\_2024-2025.csv |   |
| 42 | Relief | About \$900 a month each | 901.765 | 3 Court filings!C40 | HUD\_cert\_log\_2024-2025.csv | For the 17 |
| 43 | Priority 2 | 48% of all homes short of food | 0.4757 | 5 Survey!E55 | Resident\_Survey\_2025\_responses.xlsx | Often or sometimes to 6a or 6b, adjusted |
| 44 | Priority 2 | About 640 homes | 640.774 | 5 Survey!F55 | Resident\_Survey\_2025\_responses.xlsx | Adjusted share x 1,347 homes |
| 45 | Priority 2; Goals | 54% of family homes | 0.5403 | 5 Survey!E56 | Resident\_Survey\_2025\_responses.xlsx |   |
| 46 | Priority 2 | 30% in the 62+ buildings | 0.3044 | 5 Survey!E57 | Resident\_Survey\_2025\_responses.xlsx |   |
| 47 | Priority 2 | 215 food-short forms | 215 | 5 Survey!B55 | Resident\_Survey\_2025\_responses.xlsx |   |
| 48 | Priority 2 | 105 of them do not get SNAP | 105 | 5 Survey!B61 | Resident\_Survey\_2025\_responses.xlsx | Q7 = No |
| 49 | Priority 2 chart | Food: 47% of family homes had trouble | 0.4682 | 5 Survey!E24 | Resident\_Survey\_2025\_responses.xlsx | Q4, adjusted |
| 50 | Priority 2 chart | Food: 17% of 62+ | 0.1682 | 5 Survey!F24 | Resident\_Survey\_2025\_responses.xlsx |   |
| 51 | Chart | Utility bills: family | 0.4142 | 5 Survey!E26 | Resident\_Survey\_2025\_responses.xlsx |   |
| 52 | Chart | Utility bills: 62+ | 0.0574 | 5 Survey!F26 | Resident\_Survey\_2025\_responses.xlsx |   |
| 53 | Chart | Job or income: family | 0.2908 | 5 Survey!E30 | Resident\_Survey\_2025\_responses.xlsx |   |
| 54 | Chart | Job or income: 62+ | 0.0443 | 5 Survey!F30 | Resident\_Survey\_2025\_responses.xlsx |   |
| 55 | Chart | Health cost: family | 0.2754 | 5 Survey!E28 | Resident\_Survey\_2025\_responses.xlsx |   |
| 56 | Chart | Health cost: 62+ | 0.2377 | 5 Survey!F28 | Resident\_Survey\_2025\_responses.xlsx |   |
| 57 | Chart | Getting around: family | 0.2418 | 5 Survey!E27 | Resident\_Survey\_2025\_responses.xlsx |   |

… (88 more rows in the original file)

**Sheet: 1 Yearly paperwork**

| Yearly HUD paperwork: how many households lost assistance because it was not finished on time |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Due = annuals completed (type AR) + assistance stopped for late paperwork (type TM, reason TR). The 9 stops because income was too high (TI) are not counted. Source: HUD\_cert\_log\_2024-2025.csv |   |   |   |   |   |   |   |   |   |
| A. By property |   |   |   |   |   |   |   |   |   |
| Property | Code | 2024 due | 2024 lost | 2024 rate | 2025 paper (Jan-Apr) due | 2025 paper lost | 2025 online (May-Dec) due | 2025 online lost | 2025 online rate |
| Holmes Park Tower | 101 | 142 | 0 | 0 | 50 | 0 | 93 | 1 | 0.0108 |
| Santa Fe Senior Residences | 102 | 94 | 1 | 0.0106 | 30 | 0 | 62 | 0 | 0 |
| Gracemor Manor | 103 | 70 | 0 | 0 | 23 | 0 | 48 | 0 | 0 |
| Strawberry Hill Commons | 104 | 63 | 0 | 0 | 23 | 0 | 39 | 0 | 0 |
| Lykins Square | 201 | 162 | 5 | 0.0309 | 48 | 2 | 103 | 22 | 0.2136 |
| Indian Mound Townhomes | 202 | 117 | 3 | 0.0256 | 35 | 1 | 73 | 2 | 0.0274 |
| Blue Valley Court | 203 | 131 | 4 | 0.0305 | 42 | 1 | 85 | 18 | 0.2118 |
| Quindaro Gardens | 204 | 108 | 4 | 0.037 | 38 | 1 | 68 | 6 | 0.0882 |
| All HUD properties |   | 887 | 17 | 0.0192 | 289 | 5 | 571 | 49 | 0.0858 |
| No coordinator on site (Lykins, Blue Valley) |   | 293 | 9 | 0.0307 | 90 | 3 | 188 | 40 | 0.2128 |
| Coordinator on site (other six) |   | 594 | 8 | 0.0135 | 199 | 2 | 383 | 9 | 0.0235 |
| 62+ buildings (101-104) |   | 369 | 1 | 0.0027 | 126 | 0 | 242 | 1 | 0.0041 |
| Blue Valley had a coordinator until April 11, 2025, so its 2024 and Jan-Apr 2025 figures are "with a coordinator". |   |   |   |   |   |   |   |   |   |
| B. Calendar 2025, the way property management counted it |   |   |   |   |   |   |   |   |   |
| Annuals finished on time, 2025 | 806 |   |   |   |   |   |   |   |   |
| Lost to late paperwork, 2025 | 54 |   |   |   |   |   |   |   |   |
| Total due, 2025 | 860 |   |   |   |   |   |   |   |   |
| Share on time | 0.9372 | Matches the 806 of 860 (94%) in the January 9 email. The arithmetic is right; it blends 62+ buildings and the last paper months in with everyone else. |   |   |   |   |   |   |   |
| Share lost | 0.0628 |   |   |   |   |   |   |   |   |
| C. By home language and whether a coordinator is on site (online annuals only, May-Dec 2025) |   |   |   |   |   |   |   |   |   |
| Home language | No coord: due | No coord: lost | No coord: rate | Coord on site: due | Coord on site: lost | Coord on site: rate | All: due | All: lost | All: rate |
| English | 100 | 10 | 0.1 | 273 | 4 | 0.0147 | 373 | 14 | 0.0375 |
| Spanish | 52 | 13 | 0.25 | 72 | 5 | 0.0694 | 124 | 18 | 0.1452 |
| Swahili | 32 | 17 | 0.5312 | 19 | 0 | 0 | 51 | 17 | 0.3333 |
| Other languages | 4 | 0 | 0 | 19 | 0 | 0 | 23 | 0 | 0 |
| All | 188 | 40 | 0.2128 | 383 | 9 | 0.0235 | 571 | 49 | 0.0858 |
| Spanish + Swahili together |   |   |   |   |   |   | 175 | 35 | 0.2 |
| D. How fast assistance came back on |   |   |   |   |   |   |   |   |   |
| 2024: late losses | 17 |   |   |   |   |   |   |   |   |
| 2024: of those, back on within 2 months (checked against first IC record after the loss) | 17 | Counted by matching hh\_id between the TM and IC rows in D Certs. |   |   |   |   |   |   |   |
| 2024: of those, back on within 1 month | 12 |   |   |   |   |   |   |   |   |
| E. Statistical check (logistic regression on the 571 online annuals; run outside Excel) |   |   |   |   |   |   |   |   |   |
| No coordinator on site raises the odds of losing assistance about 5 times (p &lt; 0.001) after allowing for home language and 62+ building. |   |   |   |   |   |   |   |   |   |
| Speaking Spanish or Swahili raises the odds about 4 times (p &lt; 0.001) after allowing for the same things. |   |   |   |   |   |   |   |   |   |
| This shows a strong pattern, not proof of cause: the online system and the Blue Valley vacancy began within weeks of each other. |   |   |   |   |   |   |   |   |   |

**Sheet: 2 Lost assistance list**

| The 54 households that lost HUD assistance over late paperwork in 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INTERNAL - household records. Do not post or put in the public packet. Unit numbers and names left out; look up hh\_id in the property system. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Assumption: "still off" means no reinstatement (IC) record in the log through 12/31/2025. Rows sorted by property, then date. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| hh\_id | prop | language | assistance lost | loss cert\_no | prior cert\_no | back-on cert\_no | rent share before | full rent charged | extra per month | back on | status 12/31 | moved out | court case filed | owed 12/31/25 | court status 12/31 |
| t0022522 | 101 | English | 2025-06-01 | 241473 | 240431 | 241664 | 322 | 812 | 490 | 2025-08-01 | Current |   |   | 730 |   |
| t0028186 | 201 | Spanish | 2025-03-01 | 241253 | 240218 | 241428 | 25 | 1340 | 1315 | 2025-05-01 | Current |   |   | 2230 |   |
| t0021294 | 201 | English | 2025-04-01 | 241337 | 240297 | 241607 | 351 | 1065 | 714 | 2025-07-01 | Current |   | 2025-06-02 | 1692 | Consent agreement |
| t0009830 | 201 | Swahili | 2025-05-01 | 241429 | 240385 |   | 379 | 1065 | 686 |   | Past | 2025-07-31 | 2025-06-20 | 0 | Moved out before hearing |
| t0017131 | 201 | Spanish | 2025-05-01 | 241416 | 240373 | 241696 | 427 | 1065 | 638 | 2025-08-01 | Current |   | 2025-06-30 | 1664 | Consent agreement |
| t0026929 | 201 | Swahili | 2025-05-01 | 241420 | 240377 | 241787 | 279 | 1065 | 786 | 2025-09-01 | Current |   | 2025-07-08 | 2904 | Consent agreement |
| t0011110 | 201 | Spanish | 2025-06-01 | 241509 | 240463 | 241697 | 598 | 1065 | 467 | 2025-08-01 | Current |   |   | 559 |   |
| t0025877 | 201 | English | 2025-06-01 | 241510 | 240464 |   | 189 | 895 | 706 |   | Past | 2025-10-31 | 2025-08-07 | 0 | Moved out before hearing |
| t0015569 | 201 | Spanish | 2025-07-01 | 241610 | 240563 |   | 111 | 1340 | 1229 |   | Past | 2025-10-31 | 2025-08-15 | 0 | Judgment - possession |
| t0020079 | 201 | English | 2025-07-01 | 241596 | 240548 |   | 299 | 1340 | 1041 |   | Past | 2025-09-30 | 2025-08-20 | 0 | Judgment - possession |
| t0021608 | 201 | Spanish | 2025-07-01 | 241611 | 240564 |   | 25 | 1520 | 1495 |   | Current |   | 2025-09-05 | 8970 | Consent agreement |
| t0026979 | 201 | English | 2025-07-01 | 241600 | 240552 | 241881 | 427 | 1065 | 638 | 2025-10-01 | Current |   | 2025-08-13 | 1764 | Consent agreement |
| t0030230 | 201 | Spanish | 2025-07-01 | 241604 | 240558 | 241886 | 636 | 1065 | 429 | 2025-10-01 | Current |   | 2025-09-02 | 1137 | Consent agreement |
| t0005990 | 201 | Spanish | 2025-08-01 | 241708 | 240649 |   | 328 | 1340 | 1012 |   | Past | 2025-11-30 | 2025-10-06 | 0 | Moved out before hearing |
| t0012465 | 201 | Swahili | 2025-08-01 | 241711 | 240652 |   | 470 | 1520 | 1050 |   | Past | 2025-11-30 | 2025-10-06 | 0 | Judgment - possession |
| t0024632 | 201 | Swahili | 2025-08-01 | 241698 | 240638 |   | 323 | 1340 | 1017 |   | Current |   | 2025-09-23 | 5065 | Continued |
| t0027538 | 201 | Swahili | 2025-08-01 | 241703 | 240644 |   | 493 | 1520 | 1027 |   | Past | 2025-11-30 | 2025-09-15 | 0 | Judgment - possession |
| t0028153 | 201 | Swahili | 2025-08-01 | 241702 | 240643 | 242067 | 469 | 1520 | 1051 | 2025-12-01 | Current |   | 2025-09-25 | 4144 | Dismissed |
| t0007208 | 201 | Swahili | 2025-09-01 | 241783 | 240729 |   | 334 | 1340 | 1006 |   | Current |   | 2025-10-29 | 4024 | Pending |
| t0018707 | 201 | Swahili | 2025-09-01 | 241795 | 240739 | 241892 | 320 | 1340 | 1020 | 2025-10-01 | Current |   |   | 870 |   |
| t0023709 | 201 | Swahili | 2025-09-01 | 241793 | 240736 |   | 178 | 1340 | 1162 |   | Current |   | 2025-10-27 | 4663 | Pending |
| t0014677 | 201 | Swahili | 2025-10-01 | 241889 | 240824 |   | 321 | 1340 | 1019 |   | Current |   |   | 3072 |   |
| t0021781 | 201 | Swahili | 2025-11-01 | 241984 | 240913 |   | 359 | 895 | 536 |   | Current |   |   | 1052 |   |
| t0028162 | 201 | English | 2025-11-01 | 241975 | 240901 |   | 183 | 1065 | 882 |   | Current |   |   | 1794 |   |
| t0006860 | 201 | Spanish | 2025-12-01 | 242069 | 240993 |   | 384 | 1065 | 681 |   | Current |   |   | 681 |   |
| t0007189 | 202 | Spanish | 2025-03-01 | 241256 | 240220 | 241522 | 339 | 1065 | 726 | 2025-06-01 | Current |   | 2025-04-24 | 1653 | Consent agreement |
| t0010231 | 202 | English | 2025-06-01 | 241531 | 240486 | 241720 | 509 | 1340 | 831 | 2025-08-01 | Current |   |   | 1362 |   |
| t0014913 | 202 | Spanish | 2025-09-01 | 241809 | 240753 | 242078 | 25 | 1065 | 1040 | 2025-12-01 | Current |   | 2025-10-17 | 3060 | Consent agreement |
| t0017266 | 203 | English | 2025-04-01 | 241355 | 240319 | 241538 | 453 | 895 | 442 | 2025-06-01 | Current |   |   | 534 |   |
| t0024066 | 203 | English | 2025-05-01 | 241451 | 240407 | 241542 | 212 | 1340 | 1128 | 2025-06-01 | Current |   |   | 778 |   |
| t0025008 | 203 | Spanish | 2025-05-01 | 241452 | 240408 |   | 540 | 1065 | 525 |   | Past | 2025-08-31 | 2025-06-27 | 0 | Judgment - possession |
| t0025233 | 203 | Swahili | 2025-05-01 | 241445 | 240400 | 241815 | 420 | 1065 | 645 | 2025-09-01 | Current |   | 2025-07-03 | 2280 | Dismissed |
| t0029804 | 203 | English | 2025-05-01 | 241454 | 240410 | 241543 | 356 | 1065 | 709 | 2025-06-01 | Current |   |   | 359 |   |
| t0016818 | 203 | Swahili | 2025-06-01 | 241541 | 240496 |   | 442 | 1065 | 623 |   | Past | 2025-09-30 | 2025-07-18 | 0 | Judgment - possession |
| t0028483 | 203 | English | 2025-06-01 | 241535 | 240491 |   | 316 | 1340 | 1024 |   | Past | 2025-10-31 | 2025-08-04 | 0 | Moved out before hearing |
| t0029360 | 203 | Swahili | 2025-06-01 | 241537 | 240493 |   | 189 | 1065 | 876 |   | Past | 2025-09-30 | 2025-07-31 | 0 | Judgment - possession |
| t0015625 | 203 | English | 2025-07-01 | 241632 | 240580 |   | 25 | 1340 | 1315 |   | Past | 2025-09-30 | 2025-08-22 | 0 | Moved out before hearing |
| t0028063 | 203 | Spanish | 2025-07-01 | 241635 | 240583 |   | 437 | 1065 | 628 |   | Past | 2025-10-31 | 2025-09-03 | 0 | Judgment - possession |
| t0009472 | 203 | Swahili | 2025-08-01 | 241728 | 240671 |   | 182 | 1065 | 883 |   | Current |   | 2025-09-29 | 4445 | Continued |
| t0014651 | 203 | Swahili | 2025-08-01 | 241726 | 240669 |   | 407 | 1065 | 658 |   | Current |   | 2025-10-02 | 3305 | Pending |
| t0015517 | 203 | English | 2025-08-01 | 241731 | 240674 | 242095 | 166 | 1340 | 1174 | 2025-12-01 | Current |   | 2025-09-29 | 4646 | Dismissed |
| t0026571 | 203 | Spanish | 2025-08-01 | 241729 | 240672 | 242006 | 212 | 1340 | 1128 | 2025-11-01 | Current |   | 2025-09-17 | 3264 | Consent agreement |
| t0012590 | 203 | Spanish | 2025-09-01 | 241817 | 240761 |   | 374 | 1065 | 691 |   | Current |   | 2025-11-03 | 2764 | Pending |
| t0013613 | 203 | Spanish | 2025-09-01 | 241822 | 240766 |   | 229 | 1065 | 836 |   | Current |   | 2025-10-31 | 3324 | Pending |
| t0026568 | 203 | English | 2025-10-01 | 241908 | 240846 |   | 313 | 1065 | 752 |   | Current |   |   | 2256 |   |
| t0018221 | 203 | Spanish | 2025-11-01 | 242005 | 240938 |   | 301 | 1065 | 764 |   | Current |   |   | 1558 |   |
| t0026183 | 203 | Swahili | 2025-11-01 | 241996 | 240930 |   | 317 | 1520 | 1203 |   | Current |   |   | 2406 |   |
| t0015698 | 204 | English | 2025-03-01 | 241281 | 240247 | 241546 | 25 | 1340 | 1315 | 2025-06-01 | Current |   | 2025-04-24 | 3525 | Dismissed |
| t0012339 | 204 | Spanish | 2025-05-01 | 241460 | 240417 | 241833 | 185 | 1065 | 880 | 2025-09-01 | Current |   | 2025-07-07 | 3220 | Dismissed |
| t0016956 | 204 | English | 2025-06-01 | 241545 | 240499 | 241824 | 340 | 1065 | 725 | 2025-09-01 | Current |   | 2025-08-07 | 1975 | Consent agreement |
| t0029125 | 204 | Spanish | 2025-08-01 | 241735 | 240678 |   | 387 | 1065 | 678 |   | Past | 2025-11-30 | 2025-10-08 | 0 | Judgment - possession |
| t0012944 | 204 | Spanish | 2025-09-01 | 241830 | 240773 | 241922 | 302 | 1340 | 1038 | 2025-10-01 | Current |   |   | 888 |   |
| t0026503 | 204 | Spanish | 2025-09-01 | 241828 | 240771 |   | 408 | 1340 | 932 |   | Current |   | 2025-11-03 | 3708 | Pending |
| t0021403 | 204 | English | 2025-12-01 | 242100 | 241024 |   | 252 | 1065 | 813 |   | Current |   |   | 793 |   |
| All 54 |   |   |   |   |   |   | 312.833 | 1184.67 | 871.833 |   |   |   | 37 | 99118 |   |
| HUD assistance that stopped, total (extra per month x months) |   |   |   |   |   |   |   |   | 153401 |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 3 Court filings**

| Nonpayment court filings in 2025, and how many followed a loss of HUD assistance |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: Resident\_receivables\_2025.xlsx, Nonpayment filings tab. "Followed" = filed on or after the date assistance stopped for late paperwork. |   |   |   |   |   |   |
| Property | Code | Occupied homes | Filings | Followed a loss | Other filings | Filings per 100 homes |
| Holmes Park Tower | 101 | 141 | 2 | 0 | 2 | 1.4184 |
| Santa Fe Senior Residences | 102 | 94 | 1 | 0 | 1 | 1.0638 |
| Gracemor Manor | 103 | 72 | 0 | 0 | 0 | 0 |
| Strawberry Hill Commons | 104 | 62 | 0 | 0 | 0 | 0 |
| Lykins Square | 201 | 159 | 24 | 17 | 7 | 15.0943 |
| Indian Mound Townhomes | 202 | 114 | 5 | 2 | 3 | 4.386 |
| Blue Valley Court | 203 | 126 | 19 | 13 | 6 | 15.0794 |
| Quindaro Gardens | 204 | 107 | 9 | 5 | 4 | 8.4112 |
| Marlborough Crossing | 301 | 146 | 14 | 0 | 14 | 9.589 |
| Ruskin Place | 302 | 133 | 17 | 0 | 17 | 12.782 |
| Armourdale Flats | 303 | 78 | 9 | 0 | 9 | 11.5385 |
| Vivion Road | 304 | 115 | 4 | 0 | 4 | 3.4783 |
| 62+ buildings |   | 369 | 3 | 0 | 3 | 0.813 |
| HUD family (201-204) |   | 506 | 57 | 37 | 20 | 11.2648 |
| Tax credit (301-304) |   | 472 | 44 | 0 | 44 | 9.322 |
| All HUD (101-204) |   | 875 | 60 | 37 | 23 | 6.8571 |
| All properties |   | 1347 | 104 | 37 | 67 | 7.7209 |
| Share of all filings that followed a loss | 0.3558 |   |   |   |   |   |
| Share of filings at HUD properties that followed a loss | 0.6167 |   |   |   |   |   |
| Share of filings NOT tied to a loss that are at tax credit properties | 0.6567 |   |   |   |   |   |
| No 2024 filings were in the folder, so we cannot say whether 104 is up or down, or by how much. |   |   |   |   |   |   |
| HUD residents pay about 30% of income, so a higher market rent does not raise their share. Losing assistance does. |   |   |   |   |   |   |
| Where the 54 stand at 12/31/25 |   |   |   |   |   |   |
| Group | Households | Owed 12/31/25 | Had a court filing |   |   |   |
| Back on | 23 | 45238 | 14 |   |   |   |
| Still off | 17 | 53880 | 9 |   |   |   |
| Moved out | 14 | 0 | 14 |   |   |   |
| Total | 54 | 99118 | 37 |   |   |   |
| Still living here (back on + still off) | 40 | 99118 |   |   |   |   |
| Still off, extra owed each month until fixed |   | 15330 |   |   |   |   |
| Still off, case pending or continued in court | 8 |   |   |   |   |   |
| Moved out, as a share of the 54 | 0.2593 |   |   |   |   |   |
| Still off, extra owed per household per month |   | 901.765 |   |   |   |   |

**Sheet: 4 Relief money**

| The \$60,000 relief money: two rules compared |   |   |   |   |   |
|---|---|---|---|---|---|
| Yellow cells can be changed. Balances are tenant share past due on 12/31/2025, current residents only. |   |   |   |   |   |
| Relief money available | 60000 |   |   |   |   |
| Most any one household can get (cap) | 2500 |   |   |   |   |
| A. Who is behind on 12/31/2025 |   |   |   |   |   |
| Group | Households | Owed | Average |   |   |
| Lost assistance over paperwork, now back on | 23 | 45238 | 1966.87 |   |   |
| Lost assistance over paperwork, still off | 17 | 53880 | 3169.41 |   |   |
| Everyone else who is behind | 99 | 137865 | 1392.58 |   |   |
| All current households behind | 139 | 236983 | 1704.91 |   |   |
| Paperwork group as a share of everything owed |   | 0.4182 |   |   |   |
| B. The recommended rule |   |   |   |   |   |
| Round 1: back on now, each balance up to the cap | 23 | 37975 |   |   |   |
| of those, cleared completely | 16 |   |   |   |   |
| left over the cap, to go on payment plans |   | 7263 |   |   |   |
| Left for Round 2 (the households still off, once help is back) |   | 22025 |   |   |   |
| households that covers at the full cap | 8 |   |   |   |   |
| Households reached for certain (Round 1 + Round 2) | 31 |   |   |   |   |
| Short if HUD backdates nothing and all still-off homes need the full cap |   | 20475 |   |   |   |
| C. The other idea: largest balances first |   |   |   |   |   |
| Household (hh\_id) | Property | Owed 12/31/25 | Running total | Fits in \$60,000? | Group |
| t0021608 | 201 | 8970 | 8970 | Yes | Still off |
| t0019281 | 302 | 8172 | 17142 | Yes | Not a paperwork loss |
| t0022369 | 301 | 6664 | 23806 | Yes | Not a paperwork loss |
| t0007634 | 303 | 6438 | 30244 | Yes | Not a paperwork loss |
| t0023988 | 302 | 5289 | 35533 | Yes | Not a paperwork loss |
| t0024632 | 201 | 5065 | 40598 | Yes | Still off |
| t0029838 | 203 | 4919 | 45517 | Yes | Not a paperwork loss |
| t0023709 | 201 | 4663 | 50180 | Yes | Still off |
| t0015340 | 303 | 4648 | 54828 | Yes | Not a paperwork loss |
| t0015517 | 203 | 4646 | 59474 | Yes | Back on |
| t0017173 | 301 | 4604 | 64078 | No | Not a paperwork loss |
| t0009186 | 302 | 4526 | 68604 | No | Not a paperwork loss |
| Households fully covered, largest first | 10 |   |   |   |   |
| of those, HUD help still off (balance keeps growing) | 3 |   |   |   |   |
| D. If money is left on September 30, 2026: Kansas households no more than two months behind (not a paperwork loss) |   |   |   |   |   |
| Households / owed on 12/31/25 | 10 | 4011 | Counted from D Balances and D Roster: props 104, 204, 303; owed &gt; 0 and no more than 2 x monthly rent share; not on the 54 list. |   |   |
| E. Local rent help already out there (Partner\_list.xlsx) |   |   |   |   |   |
| Jackson County, MO: Independence Ave Relief Network, up to \$900 once a year, often out of money by the 10th |   |   |   |   |   |
| Clay and Platte Counties, MO: Northland Family Assistance, up to \$750 once a year |   |   |   |   |   |
| Wyandotte County, KS: Wyandotte Neighbor Fund, out of money until July 2026 |   |   |   |   |   |
| Free lawyer in eviction cases: Kansas City, MO only. Not available in Kansas City, KS |   |   |   |   |   |

**Sheet: 5 Survey**

| 2025 resident survey, with each property counted at its true size |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 522 forms came in. 13 were second online copies from the same home and were set aside, leaving 509. Weight = occupied homes / forms counted at that property. |   |   |   |   |   |   |   |   |   |
| Survey answers were NOT matched to rent accounts or files, as the form promised. Unit number was used once, inside the survey file, to find second copies. Unit, age, language, children and comments are left out of D Survey. |   |   |   |   |   |   |   |   |   |
| Property | Code | Group | Occupied homes | Forms counted | Weight | Return rate | Forms received | Food-short | Share food-short |
| Holmes Park Tower | 101 | 62+ | 141 | 95 | 1.4842 | 0.6738 | 100 | 27 | 0.2842 |
| Santa Fe Senior Residences | 102 | 62+ | 94 | 58 | 1.6207 | 0.617 | 59 | 18 | 0.3103 |
| Gracemor Manor | 103 | 62+ | 72 | 43 | 1.6744 | 0.5972 | 43 | 13 | 0.3023 |
| Strawberry Hill Commons | 104 | 62+ | 62 | 32 | 1.9375 | 0.5161 | 32 | 11 | 0.3438 |
| Lykins Square | 201 | HUD family | 159 | 24 | 6.625 | 0.1509 | 24 | 13 | 0.5417 |
| Indian Mound Townhomes | 202 | HUD family | 114 | 51 | 2.2353 | 0.4474 | 51 | 26 | 0.5098 |
| Blue Valley Court | 203 | HUD family | 126 | 22 | 5.7273 | 0.1746 | 22 | 13 | 0.5909 |
| Quindaro Gardens | 204 | HUD family | 107 | 29 | 3.6897 | 0.271 | 29 | 16 | 0.5517 |
| Marlborough Crossing | 301 | Tax credit | 146 | 53 | 2.7547 | 0.363 | 55 | 29 | 0.5472 |
| Ruskin Place | 302 | Tax credit | 133 | 31 | 4.2903 | 0.2331 | 31 | 18 | 0.5806 |
| Armourdale Flats | 303 | Tax credit | 78 | 13 | 6 | 0.1667 | 13 | 8 | 0.6154 |
| Vivion Road | 304 | Tax credit | 115 | 58 | 1.9828 | 0.5043 | 63 | 23 | 0.3966 |
| All |   |   | 1347 | 509 |   | 0.3779 | 522 | 215 | 0.4224 |
| 62+ buildings |   |   | 369 | 228 |   | 0.6179 |   |   |   |
| 62+ buildings, share of all |   |   | 0.2739 | 0.4479 |   |   |   |   |   |
| A. Question 4: had trouble with this in the last 12 months |   |   |   |   |   |   |   |   |   |
| Need | Forms checked | Plain share of forms | Adjusted: all homes | Adjusted: family properties | Adjusted: 62+ buildings | Adjusted: Kansas family (2) | Lykins Square forms |   |   |
| Having enough food | 161 | 0.3163 | 0.386 | 0.4682 | 0.1682 | 0.5062 | 13 |   |   |
| Paying rent on time | 48 | 0.0943 | 0.1184 | 0.1481 | 0.0399 | 0.1571 | 3 |   |   |
| Gas, electric or water bills | 125 | 0.2456 | 0.3164 | 0.4142 | 0.0574 | 0.414 | 10 |   |   |
| Getting where you need to go | 171 | 0.336 | 0.3024 | 0.2418 | 0.4633 | 0.2568 | 6 |   |   |
| Health care or medicine cost | 128 | 0.2515 | 0.2651 | 0.2754 | 0.2377 | 0.3616 | 6 |   |   |
| Child care | 54 | 0.1061 | 0.1367 | 0.1882 | 0 | 0.1771 | 4 |   |   |
| Finding work or enough income | 88 | 0.1729 | 0.2232 | 0.2908 | 0.0443 | 0.2893 | 7 |   |   |
| Feeling safe at the property | 88 | 0.1729 | 0.2021 | 0.2246 | 0.1425 | 0.1845 | 9 |   |   |
| Loneliness | 114 | 0.224 | 0.1756 | 0.098 | 0.3812 | 0.0923 | 3 |   |   |
| Using a computer, phone or internet | 174 | 0.3418 | 0.268 | 0.1517 | 0.5764 | 0.1446 | 4 |   |   |
| Forms or paperwork | 46 | 0.0904 | 0.0919 | 0.0916 | 0.0928 | 0.0923 | 3 |   |   |
| B. Question 5: one thing to add at your property |   |   |   |   |   |   |   |   |   |
| Choice | Forms as received (522) | Forms counted (509) | Plain share | Adjusted: all homes | Adjusted: family properties | Forms from 62+ buildings | Forms from Lykins |   |   |
| Computer room / classes | 107 | 104 | 0.2043 | 0.1584 | 0.0848 | 81 | 2 |   |   |
| Fresh food on site | 97 | 95 | 0.1866 | 0.2072 | 0.2475 | 23 | 5 |   |   |
| Trips and social events | 63 | 63 | 0.1238 | 0.0766 | 0 | 63 | 0 |   |   |
| After-school program | 51 | 49 | 0.0963 | 0.1241 | 0.1709 | 0 | 4 |   |   |
| Rides to store or doctor | 44 | 42 | 0.0825 | 0.051 | 0 | 42 | 0 |   |   |
| Job help | 39 | 39 | 0.0766 | 0.1019 | 0.1404 | 0 | 6 |   |   |
| Help with bills | 39 | 36 | 0.0707 | 0.0895 | 0.1233 | 0 | 0 |   |   |
| Better lighting / cameras | 32 | 32 | 0.0629 | 0.0883 | 0.1216 | 0 | 3 |   |   |
| Other | 27 | 27 | 0.053 | 0.056 | 0.0642 | 8 | 1 |   |   |
| Help with forms | 23 | 22 | 0.0432 | 0.047 | 0.0472 | 11 | 3 |   |   |
| Computer room picks from the two buildings that already have one (101, 102) | 56 |   |   |   |   |   |   |   |   |
| Computer room picks: share from 62+ buildings | 0.7788 |   |   |   |   |   |   |   |   |
| C. Food-short: "often" or "sometimes" to either food question (6a or 6b) |   |   |   |   |   |   |   |   |   |
| Group | Forms food-short | Forms | Plain share | Adjusted share | Homes this stands for |   |   |   |   |
| All homes | 215 | 509 | 0.4224 | 0.4757 | 640.774 |   |   |   |   |
| Family properties (8) | 146 | 281 | 0.5196 | 0.5403 | 528.448 |   |   |   |   |
| 62+ buildings | 69 | 228 | 0.3026 | 0.3044 | 112.326 |   |   |   |   |
| HUD family | 68 | 126 | 0.5397 | 0.5489 | 277.732 |   |   |   |   |
| Tax credit | 78 | 155 | 0.5032 | 0.5312 | 250.716 |   |   |   |   |
| Food-short and NOT getting SNAP | 105 | 215 | 0.4884 |   |   |   |   |   |   |
| Food-short share at the four properties with a truck stop now (adjusted) |   |   |   | 0.3926 |   |   |   |   |   |
| D. Adults 19-64 without health insurance, family properties (homes with an adult that age) |   |   |   |   |   |   |   |   |   |
| Group | Yes | Answered yes or no | Plain share | Adjusted share |   |   |   |   |   |
| Missouri family properties | 34 | 231 | 0.1472 | 0.1586 |   |   |   |   |   |
| Kansas family properties (Quindaro, Armourdale) | 15 | 39 | 0.3846 | 0.3898 |   |   |   |   |   |
| All family properties | 49 | 270 | 0.1815 | 0.2012 |   |   |   |   |   |

… (11 more rows in the original file)

**Sheet: 6 Contact log**

| Coordinator contact log, 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every row in Coordinator\_contact\_log\_2025.csv. A contact is one logged conversation, not one person. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Category | 101 | 102 | 103 | 104 | 201 | 202 | 203 | 204 | 301 | 302 | 303 | 304 | All | Hours |
| Benefits (SNAP, Medicaid, etc.) | 89 | 96 | 29 | 38 | 2 | 114 | 23 | 44 | 84 | 24 | 1 | 131 | 675 | 170.583 |
| Food | 47 | 58 | 20 | 25 | 2 | 92 | 27 | 40 | 42 | 19 | 1 | 111 | 484 | 124.75 |
| Health / medical | 94 | 108 | 51 | 37 | 0 | 40 | 11 | 19 | 21 | 11 | 0 | 42 | 434 | 106.083 |
| Job / school | 0 | 0 | 0 | 0 | 0 | 24 | 5 | 15 | 32 | 11 | 0 | 44 | 131 | 30.5 |
| Kids / youth | 0 | 0 | 0 | 0 | 0 | 24 | 8 | 20 | 36 | 13 | 0 | 67 | 168 | 43.1667 |
| Office or repair issue | 60 | 51 | 26 | 24 | 4 | 43 | 7 | 27 | 61 | 32 | 1 | 155 | 491 | 124 |
| Other | 19 | 18 | 4 | 6 | 0 | 25 | 7 | 10 | 29 | 17 | 0 | 36 | 171 | 44.5 |
| Phone / computer help | 244 | 227 | 115 | 88 | 0 | 61 | 13 | 19 | 93 | 47 | 0 | 171 | 1078 | 272.917 |
| Recert / HUD paperwork | 84 | 96 | 35 | 38 | 2 | 207 | 66 | 107 | 9 | 4 | 0 | 25 | 673 | 445.25 |
| Rent / notice | 12 | 7 | 3 | 3 | 5 | 81 | 23 | 31 | 45 | 24 | 6 | 75 | 315 | 79.5 |
| Ride / transportation | 77 | 89 | 42 | 35 | 0 | 36 | 6 | 13 | 16 | 8 | 0 | 27 | 349 | 85.5833 |
| Social activity | 292 | 217 | 106 | 94 | 0 | 65 | 11 | 39 | 175 | 87 | 0 | 302 | 1388 | 348.417 |
| All contacts | 1018 | 967 | 431 | 388 | 15 | 812 | 207 | 384 | 643 | 297 | 9 | 1186 | 6357 | 1875.25 |
| Different households reached (counted from hh\_id) | 106 | 76 | 58 | 46 | 9 | 98 | 55 | 51 | 70 | 51 | 5 | 62 | 687 |   |
| Occupied homes | 141 | 94 | 72 | 62 | 159 | 114 | 126 | 107 | 146 | 133 | 78 | 115 | 1347 |   |
| Phone / computer help at the four 62+ buildings | 674 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cautions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One household logged 187 contacts at Vivion Road, 16% of that site's total. It has since moved out. Compare sites by households reached, not raw contacts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 9 rows are exact repeats (same day, household, category, minutes). They are left in; removing them changes no conclusion (phone help would be 1,074, not 1,078). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Blue Valley rows stop on April 11, 2025, when the coordinator left. Lykins and Armourdale have only calls to the main office. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Logging habits differ by coordinator. The log shows where help was given, not where it was needed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 7 Coordinators**

| Where coordinators should be based |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Locked = paid from a HUD grant (101, 102) or that building's own HUD budget (103, 104), so it stays. Pool = company money, can move. Half-time is the smallest job HR will post. Median income is worked out from D Roster column F and typed in. |   |   |   |   |   |   |   |   |   |   |
| Property | Now (filled) | Now (budgeted) | Recommended 2026 | Occupied homes | Lost assistance, online 2025 | Loss rate, online 2025 | Court filings 2025 | Households behind 12/31 | Median income | Reason |
| 101 Holmes Park Tower | 1 | 1 | 1 | 141 | 1 | 0.0108 | 2 | 3 | 15118 | Locked to building (HUD grant) |
| 102 Santa Fe Senior Residences | 1 | 1 | 1 | 94 | 0 | 0 | 1 | 5 | 14078 | Locked to building (HUD grant) |
| 103 Gracemor Manor | 0.5 | 0.5 | 0.5 | 72 | 0 | 0 | 0 | 1 | 14973 | Locked to building (HUD project budget) |
| 104 Strawberry Hill Commons | 0.5 | 0.5 | 0.5 | 62 | 0 | 0 | 0 | 1 | 14307.5 | Locked to building (HUD project budget) |
| 201 Lykins Square | 0 | 0 | 1 | 159 | 22 | 0.2136 | 24 | 26 | 16596 | Most losses, no coordinator position. Gets the vacant full-time job. |
| 202 Indian Mound Townhomes | 1 | 1 | 1 | 114 | 2 | 0.0274 | 5 | 9 | 14937.5 | Same languages as Lykins, few losses. Leave what works alone. |
| 203 Blue Valley Court | 0 | 1 | 0.5 | 126 | 18 | 0.2118 | 19 | 24 | 15980.5 | Second most losses since the job went empty. Gets half of the Vivion Road job. |
| 204 Quindaro Gardens | 0.5 | 0.5 | 0.5 | 107 | 6 | 0.0882 | 9 | 11 | 14894 | Stays. First in line if a job is added in 2028. |
| 301 Marlborough Crossing | 1 | 1 | 1 | 146 | n/a | n/a | 14 | 18 | 26782 | Stays. Tax site is here; many households behind. |
| 302 Ruskin Place | 0.5 | 0.5 | 0.5 | 133 | n/a | n/a | 17 | 24 | 25519 | Stays. |
| 303 Armourdale Flats | 0 | 0 | 0 | 78 | n/a | n/a | 9 | 12 | 26908.5 | No job to spare. Main office phone line and partner visits. Second in line in 2028. |
| 304 Vivion Road | 1 | 1 | 0.5 | 115 | n/a | n/a | 4 | 5 | 44957 | Highest incomes of the family sites, fewest behind. Full-time becomes half-time. |
| Total | 7 | 8 | 8 | 1347 | 49 |   | 104 | 139 |   |   |
| Options we looked at for the pool jobs |   |   |   |   |   |   |   |   |   |   |
| Option | Lykins | Indian Mound | Blue Valley | Quindaro | Marlborough | Ruskin | Armourdale | Vivion Road | Total | Verdict |
| A. Refill Blue Valley as it was | 0 | 1 | 1 | 0.5 | 1 | 0.5 | 0 | 1 | 5 | Leaves Lykins, the site with the most losses, with nobody. |
| B. Recommended | 1 | 1 | 0.5 | 0.5 | 1 | 0.5 | 0 | 0.5 | 5 | Puts a person at both sites with big losses. Vivion Road keeps half. |
| C. Split the vacancy, move nobody | 0.5 | 1 | 0.5 | 0.5 | 1 | 0.5 | 0 | 1 | 5 | Easier on staff, but half-time at Lykins is thin: 159 homes, at least four languages, no community room. |
| D. B, plus halve Marlborough | 1 | 1 | 1 | 0.5 | 0.5 | 0.5 | 0 | 0.5 | 5 | Fallback. Use it if Blue Valley is not under 8% lost by December 2026. |
| Is half-time enough at Blue Valley? |   |   |   |   |   |   |   |   |   |   |
| Hours logged on recert paperwork at Indian Mound (full year) | 136.083 |   |   |   |   |   |   |   |   |   |
| Hours per home, Indian Mound | 1.1937 |   |   |   |   |   |   |   |   |   |
| Same effort at Blue Valley, hours a year | 150.408 |   |   |   |   |   |   |   |   |   |
| Hours in a half-time year (20 x 52) | 1040 |   |   |   |   |   |   |   |   |   |
| Yearly paperwork due per month, Lykins + Blue Valley (2025 total / 12) | 23.1667 |   |   |   |   |   |   |   |   |   |
| Median rent share of income, tax credit properties |   |   |   |   |   |   |   |   |   |   |
| Marlborough Crossing | 0.4091 | Median of column I in D Roster, by property |   |   |   |   |   |   |   |   |
| Ruskin Place | 0.4425 |   |   |   |   |   |   |   |   |   |
| Armourdale Flats | 0.4428 |   |   |   |   |   |   |   |   |   |
| Vivion Road | 0.2832 |   |   |   |   |   |   |   |   |   |

**Sheet: 8 Computer rooms**

| Computer rooms: the proposal, the use, and what the same money could do |   |   |   |   |   |
|---|---|---|---|---|---|
| Sign-ins, Holmes Park and Santa Fe rooms together | 2023 | 2024 | 2025 (to Nov) | Change 2023-25 | Source |
| Sign-ins | 611 | 302 | 187 | -0.6939 | Needs\_Assessment\_2022\_summary.pdf, section 4 |
| Technology classes held | 8 | 2 | 0 |   | Same |
| Spent reopening the two rooms | 31400 |   |   |   | Same |
| Cost per sign-in so far (equipment only) | 28.5455 |   |   |   |   |
| The proposal |   |   |   |   |   |
| Cost per site | 38000 |   |   |   | December 11 minutes, item 3 |
| Sites (Gracemor, Vivion Road, Lykins, Holmes Park) | 4 |   |   |   |   |
| Total if Holmes Park costs the same | 152000 |   |   |   |   |
| What one site's \$38,000 could do instead: interpreters |   |   |   |   |   |
| Spanish-speaking households, Lykins + Blue Valley | 79 |   |   |   |   |
| Swahili-speaking households, Lykins + Blue Valley | 52 |   |   |   |   |
| Interpreter hours per household per year (our assumption) | 2 |   |   |   |   |
| Interpreter rate per hour, in person | 48 |   |   |   | Partner\_list.xlsx, New Roots Language Co-op |
| Cost per year | 12576 |   |   |   |   |
| Cost for three years | 37728 |   |   |   |   |
| Households served each year | 131 |   |   |   |   |
| Refurbished tablets or laptops, set up |   |   |   |   |   |
| Devices (our suggestion) | 200 |   |   |   |   |
| Price each, set up included | 45 |   |   |   | Partner\_list.xlsx, Second Act Devices (under 60% AMI) |
| Cost | 9000 |   |   |   |   |
| Interpreters + devices | 46728 |   |   |   |   |
| Checking the Spanish and Swahili notices and screens |   |   |   |   |   |
| Words to check (our guess) | 5000 |   |   |   |   |
| Languages | 2 |   |   |   |   |
| Rate per word | 0.19 |   |   |   | Partner\_list.xlsx, New Roots |
| Cost, if a paid reader checks every word | 1900 |   |   |   |   |

**Sheet: 9 Since 2022**

| What changed since 2022 |   |   |   |
|---|---|---|---|
| 2022 figures are from Needs\_Assessment\_2022\_summary.pdf |   |   |   |
| Item | 2022 plan / then | Now | Notes |
| Properties | 9 | 12 | Three Kansas properties joined in 2023 |
| Occupied homes | 1118 | 1347 |   |
| Occupied homes, the same nine Missouri properties | 1118 | 1100 |   |
| Survey return: 62+ buildings 101-103 | 0.8479 | 0.6384 | Same three buildings both years |
| Survey return: HUD family 201-203 | 0.2005 | 0.2431 | Same three |
| Survey return: tax credit 301, 302, 304 | 0.1852 | 0.3604 | Same three |
| Share of forms that came from 62+ buildings | 0.6268 | 0.4479 | 2022 was 28% of homes (309/1,118) but 63% of forms, and was not adjusted |
| One-on-one phone and computer help, per year | 850 | 1078 | 2022 summary says "about 850 a year and climbing" |
| Computer room sign-ins | 611 (2023) | 187 (2025 to Nov) |   |
| Community events | 120 a year target | 141 / 158 / 149 (2023 / 24 / 25 to date) | Goal met |
| Lost assistance to late paperwork | 17 in 2024 | 54 | No 2022 figure in the folder |
| Mobile pantry stops | 0 | 4 | 4 since June 2023 |
| Health screenings | 6 a year target | 6, 7, 5 |   |
| What residents named: not a fair year-to-year comparison |   |   |   |
| Need | 2022: "biggest needs, pick up to 3" (plain share) | 2025: "had trouble in last 12 months, check all" (plain share) | 2025 adjusted to all homes |
| Loneliness | 0.4402 | 0.224 | 0.1756 |
| Getting around | 0.4091 | 0.336 | 0.3024 |
| Computer or phone | 0.39 | 0.3418 | 0.268 |
| Health care or medicine | 0.2799 | 0.2515 | 0.2651 |
| Food | 0.2201 | 0.3163 | 0.386 |
| Gas, electric or water bills | 0.189 | 0.2456 | 0.3164 |
| Safety | 0.1507 | 0.1729 | 0.2021 |
| Work or income | 0.11 | 0.1729 | 0.2232 |
| Child care | 0.0694 | 0.1061 | 0.1367 |
| Rent | 0.0598 | 0.0943 | 0.1184 |
| The question changed, the return pattern changed, and three properties were added. Only the order is worth a glance, and even that with care. |   |   |   |

**Sheet: 10 Goals**

| Goals to check each December |   |   |   |   |   |
|---|---|---|---|---|---|
| Same table as the report. Starting points come from tab 1 (paperwork), tab 3 (filings) and tab 5 (food, insurance); targets are our judgment. |   |   |   |   |   |
| Goal | Starting point (2025) | December 2026 | December 2027 | December 2028 | Where the December number comes from |
| PRIORITY 1: Keep families from losing their housing help over paperwork |   |   |   |   |   |
| Households that lose HUD help over late yearly paperwork, out of all that come due | 8.6% (49 of 571, May to December 2025) | 4% or less | 2.5% or less | 2% or less | HUD cert log, same count as tab 1 |
| The same, for Spanish- and Swahili-speaking households | 20% (35 of 175) | 8% or less | 4% or less | 3% or less | HUD cert log by home language |
| Court filings against households whose HUD help had stopped over paperwork | 37 | 12 or fewer | 6 or fewer | 4 or fewer | Filings list matched to the cert log |
| Households helped by the relief money who still live here | New | 90% | 85% | - | Relief list matched to the roster |
| PRIORITY 2: Bring food to families where they live, at hours that work |   |   |   |   |   |
| Mobile pantry stops | 4, all on weekday mornings | 6, with 2 in the evening or on Saturday | 6, with 40 households at each new stop | 6, with 50 households at each new stop | Blue River Food Share stop counts |
| Households we help apply for SNAP (food stamps) | Not counted | 40 | 60 | 60 | New code in the contact log |
| Family homes that ran short of food or worried they would | 54% | Ask again, in three languages | 50% or less | 45% or less | Same two survey questions each fall |
| PRIORITY 3: Get people covered and to a doctor |   |   |   |   |   |
| Clinic visits and insurance sign-up days held on site | 5 health screenings, no sign-up days | 6 | 8 | 8 | Coordinator calendar |
| People who got insurance or a first clinic visit through those days | Not counted | 30 | 60 | 60 | Totals from Truman Road and Kaw Point, no names |
| Family homes with an adult 19 to 64 who has no insurance | 20% | Ask again, in three languages | 17% or less | 14% or less | Same survey question each fall |

… (6 more sheets in the original file: D Certs, D Filings, D Balances, D Survey, D Contacts, D Roster)

## Resident\_needs\_report\_2026-2028.docx

[Open the file](output/Resident_needs_report_2026-2028.docx) · Word document, 215 KB

Report to the Program Committee for its February 5, 2026 meeting. Covers 2026 through 2028. Kessler Bluff Homes Resident Services, January 27, 2026.

#### 1. What we recommend

In 2025, **54 households lost the HUD help that pays most of their rent because their yearly paperwork was not finished on time.** The year before, it was 17. Their own share of the rent went from about \$310 a month to about \$1,180. Of the 54, 37 were taken to court and 14 have moved out. It is the most serious need we found, and the one we can do the most about.

We ask the committee to adopt three priorities:

1.  **Keep families from losing their housing help over paperwork.** Put a person on site, send letters people can read, and reach out before the help stops.

2.  **Bring food to families where they live, at hours that work.** About half of family homes ran short of food last year or worried they would.

3.  **Get people covered and to a doctor.** Start in Kansas City, Kansas, where about 4 in 10 family homes that answered have an adult with no insurance.

And to agree on four decisions:

| **Question**                            | **Our answer**                                                                                                                                                     |
|-----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Where should coordinators be based?** | Fill the vacant full-time job at Lykins Square. Split the full-time Vivion Road job, half there and half at Blue Valley. Nobody is laid off and no jobs are added. |
| **Who is the \$60,000 for?**            | Households that fell behind because their HUD help stopped over paperwork, once that help is back on. Not the largest balances first.                              |
| **Should we open new computer rooms?**  | No. Residents want a person to help them with the phone they have. Ask the donor to pay for interpreters and tablets instead.                                      |
| **What would we do less of?**           | Fewer staff-run events at the family properties, no staff-run computer classes, and half the coordinator time at Vivion Road.                                      |

Rides, loneliness, utility bills, child care, jobs and safety are real needs too. They are **not** among the three. Section 7 says what will still happen on each.

#### 2. How we know

We used the fall 2025 resident survey, four listening sessions with 73 residents, the HUD paperwork log, rent records and court filings, the coordinators’ contact log, and our partner list.

The survey needs care. We counted 509 forms, from 38% of homes, after setting aside 13 second copies. The 62+ buildings sent back 62% of theirs and Lykins Square sent back 15%. So we adjusted the results to count each property at its true size. Percentages of homes in this report are adjusted unless we say otherwise.

Adjusting cannot fix who is missing. The form came in English and Spanish only, and just 5 of our 88 Swahili-speaking households sent one back. As we promised on the form, survey answers were not matched to anyone’s rent account or file.

#### 3. Priority 1: Keep families from losing their housing help over paperwork

At our eight HUD properties, most residents pay about 30% of their income toward rent and HUD pays the rest. To keep that help, each household redoes its paperwork once a year. Starting with paperwork due in May 2025, that moved online, with letters and screens in English only.

On paper, in 2024, 1.9% of households lost their help over late paperwork. Online, from May through December 2025, 8.6% did (49 of 571). It did not fall evenly:

- At Lykins Square and Blue Valley, where no coordinator works, **21% lost their help** (40 of 188).

- At the other six HUD properties, where one does, **2% did** (9 of 383).

**Share of households that lost HUD help over late paperwork, May to December 2025**

(picture: Bar chart. Share of households losing HUD help, without and with a coordinator on site. English 10 percent and 1 percent. Spanish 25 percent and 7 percent. Swahili 53 percent and 0 percent.)

By the language spoken at home. Source: HUD paperwork log.

##### A person on site seems to make the difference

Indian Mound has many of the same languages as Lykins Square. Its full-time coordinator does the paperwork with people, and 3% lost their help. Quindaro Gardens has someone three days a week, and 9% did. Blue Valley lost 1 household of 42 from January through April. Its coordinator left on April 11, and it lost 18 of 85 after that. This is a strong pattern, not proof, because the online system started at about the same time.

Residents told us the same thing. At Lykins Square people described letters they could not read and uploads that did not go through. Asked what would help, they said “a person.” At Holmes Park Tower the coordinator books everyone as soon as the first notice comes, and nobody complained.

##### Is it just the economy?

Partly. Of 104 nonpayment filings in 2025, 67 had nothing to do with lost HUD help. Most of those (44) were at the tax credit properties, where rent does not change with income and higher prices hit hard. But 37 filings came after a household’s HUD help stopped, which is more than half of the 60 filings at HUD properties. A HUD resident’s share follows income, so rising prices do not triple it. Losing the help does.

By December 31, 23 of the 54 households had their help back, 14 had moved out, and 17 were still without it. What those 17 owe grows by about \$15,000 a month. In all, about \$153,000 in HUD help stopped in 2025.

##### What we will do

- **A person.** A coordinator at Lykins Square and Blue Valley books every household when the first notice goes out. About 23 come due each month at the two sites.

- **Letters people can read.** The online system’s maker already has Spanish and Swahili versions at no charge. They need a go-ahead and someone to check the wording. Anyone can ask for paper.

- **A weekly list of who has not finished**, shared by property management. Anyone not done 60 days out gets a call or a knock, with an interpreter if needed.

- **A check before court.** Before filing for nonpayment, the office checks whether HUD help stopped. If it did, Resident Services gets the case first.

#### 4. Priority 2: Bring food to families where they live, at hours that work

Here the survey and the stories agree. **About half of our homes (48%, or about 640) ran short of food or worried they would.** It is 54% at the family properties and 30% in the 62+ buildings. Once each property is counted at its true size, fresh food is also what residents most want added.

**Homes that had trouble with each of these in the past 12 months**

(picture: Bar chart comparing family properties and 62+ buildings on nine needs. Food is highest for families at 47 percent. Computer or phone use is highest for 62+ buildings at 58 percent.)

Residents could check more than one. Source: 2025 resident survey, adjusted.

The pantry truck stops at four properties, always on a weekday between 10 and noon, when many parents are at work. It does not stop at Lykins Square, where most of the room said food was a problem, or at any of our three Kansas properties.

##### What we will do

- **Two new pantry stops in 2026, in the evening or on Saturday:** Lykins Square and Quindaro Gardens. Blue River Food Share has room for exactly two. Each needs four volunteers and a lot where the truck can turn around. If the Lykins lot does not work, Blue Valley is next.

- **Help applying for SNAP (food stamps).** Of the 215 homes short of food in our survey, 105 do not get SNAP. Some will not qualify. In Missouri our partner helps by phone or at the truck. In Kansas, where it does not, our coordinators will.

#### 5. Priority 3: Get people covered and to a doctor

About 27% of homes had trouble paying for care or medicine. The gap in insurance is sharpest in Kansas. At Quindaro Gardens and Armourdale Flats, 15 of 39 homes with an adult aged 19 to 64 have someone uninsured (38%). At our Missouri family properties it is 34 of 231 (15%). The Kansas number is small, so treat it as rough. It fits what we heard at Quindaro: four of the 11 people in the room had no coverage, and all four work.

The two states need different answers. Missouri’s Medicaid covers more low-income working adults, so there the job is **signing up**. In Kansas many working adults earn too much for KanCare and too little for help buying a plan, so there the job is **a clinic they can afford**.

##### What we will do

- **Missouri: insurance sign-up days.** Truman Road Health Center will set up a table at a property with two weeks’ notice, in English, Spanish, Swahili and Somali.

- **Kansas: clinic visits.** Kaw Point Community Clinic puts uninsured people first, charges \$20 to \$35, opens Tuesday evenings, and has a van for screenings. New patients wait two to three weeks.

#### 6. Goals to check each December

Resident Services will bring this table, filled in, to the committee every December. The targets are our judgment.

| **Goal**                                                                           | **Starting point (2025)**              | **Dec. 2026**                           | **Dec. 2027**                          | **Dec. 2028**                          |
|------------------------------------------------------------------------------------|----------------------------------------|-----------------------------------------|----------------------------------------|----------------------------------------|
| **PRIORITY 1: Keep families from losing their housing help over paperwork**        |                                        |                                         |                                        |                                        |
| Households that lose HUD help over late yearly paperwork, out of all that come due | 8.6% (49 of 571, May to December 2025) | 4% or less                              | 2.5% or less                           | 2% or less                             |
| The same, for Spanish- and Swahili-speaking households                             | 20% (35 of 175)                        | 8% or less                              | 4% or less                             | 3% or less                             |
| Court filings against households whose HUD help had stopped over paperwork         | 37                                     | 12 or fewer                             | 6 or fewer                             | 4 or fewer                             |
| Households helped by the relief money who still live here                          | New                                    | 90%                                     | 85%                                    | \-                                     |
| **PRIORITY 2: Bring food to families where they live, at hours that work**         |                                        |                                         |                                        |                                        |
| Mobile pantry stops                                                                | 4, all on weekday mornings             | 6, with 2 in the evening or on Saturday | 6, with 40 households at each new stop | 6, with 50 households at each new stop |
| Households we help apply for SNAP (food stamps)                                    | Not counted                            | 40                                      | 60                                     | 60                                     |
| Family homes that ran short of food or worried they would                          | 54%                                    | Ask again, in three languages           | 50% or less                            | 45% or less                            |
| **PRIORITY 3: Get people covered and to a doctor**                                 |                                        |                                         |                                        |                                        |
| Clinic visits and insurance sign-up days held on site                              | 5 health screenings, no sign-up days   | 6                                       | 8                                      | 8                                      |
| People who got insurance or a first clinic visit through those days                | Not counted                            | 30                                      | 60                                     | 60                                     |
| Family homes with an adult 19 to 64 who has no insurance                           | 20%                                    | Ask again, in three languages           | 17% or less                            | 14% or less                            |

#### 7. Where coordinators should be based, and what we would do less of

Three of our eight jobs are paid with HUD money tied to the four 62+ buildings, so they stay there. The other five are paid from company money and can move. We recommend moving one and a half of them.

| **Property**                       | **Now**                      | **From 2026**  | **Why**                                                                 |
|------------------------------------|------------------------------|----------------|-------------------------------------------------------------------------|
| **62+ buildings (four)**           | 3 jobs                       | 3 jobs         | HUD pays for these at these buildings.                                  |
| **Lykins Square**                  | None                         | **Full-time**  | Most losses of HUD help, and no coordinator. Gets the vacant job.       |
| **Blue Valley**                    | Full-time, empty since April | **Half-time**  | Second most losses. Gets half of the Vivion Road job.                   |
| **Vivion Road**                    | Full-time                    | **Half-time**  | Highest incomes of the family properties, and the fewest court filings. |
| **Indian Mound**                   | Full-time                    | Full-time      | It works. Leave it alone.                                               |
| **Marlborough Crossing**           | Full-time                    | Full-time      | Home of the tax site, and many households are behind.                   |
| **Ruskin Place, Quindaro Gardens** | Half-time each               | Half-time each | No change.                                                              |
| **Armourdale Flats**               | None                         | None           | No job to spare. Main office line and partner visits.                   |
| **Total**                          | 8 (7 filled)                 | 8              |                                                                         |

- **The Lykins job should require Spanish or Swahili**, with some evening hours. Property management says we can use the leasing office there on days it is closed. Interpreters cover the other languages.

- **Is half-time enough at Blue Valley?** We think so. Matching Indian Mound’s paperwork help would take about 150 hours a year, and a half-time job has about 1,040. If more than 8% still lose their help there by December 2026, we would move half of the Marlborough job too.

- **This costs Vivion Road something.** Residents there know and like their coordinator. If the 2028 budget allows new jobs, Quindaro comes first and Armourdale second.

##### What we would do less of

- **Events:** from about 150 a year to about 100. The cut comes at the family properties. Lunches and coffee hours in the 62+ buildings stay.

- **Computer classes and health screenings run by our own staff.** The library and the clinics do these better, and free or at low cost.

- **Computer equipment for shared rooms.** No new rooms and no replacement machines.

##### Real needs that are not one of the three

| **Need**                    | **How big**         | **What still happens**                                                                                      |
|-----------------------------|---------------------|-------------------------------------------------------------------------------------------------------------|
| **Rides**                   | 46% of 62+ homes    | Coordinators book Silver Ride and Wy-Ride. We will raise the late pickups with Silver Ride.                 |
| **Phone and computer help** | 58% of 62+ homes    | One-on-one help stays a daily part of the job. See section 9.                                               |
| **Loneliness**              | 38% of 62+ homes    | Weekday lunches and coffee hours continue.                                                                  |
| **Utility bills**           | 41% of family homes | Referrals. The Kansas fund is out of money until July 2026.                                                 |
| **Jobs and income**         | 29% of family homes | Referrals to Midtown Career Link and Wyandotte Works.                                                       |
| **Child care**              | 19% of family homes | We have no child care partner. Free after-school seats are open near Lykins (section 9).                    |
| **Safety**                  | 22% of family homes | Not a program. Lykins residents say the back lot lights are out, and property management needs to fix them. |

#### 8. Who the \$60,000 should be for

At the end of December 139 households were behind, owing about \$237,000. The \$60,000 cannot cover that, so it should go where one payment solves the problem for good. A household whose HUD help is back on can afford its rent again. What it still owes is from the months the help was off.

**The rule: the money is for households still living here whose HUD help stopped in 2025 over late paperwork, once that help is back on.**

1.  **Get the help back on first.** Until then each household’s balance grows by about \$900 a month, and a payment is soon swallowed up.

2.  **Ask HUD’s rules to pay before we do.** In some cases help can be backdated. Whatever that covers does not come out of the \$60,000.

3.  **Pay up to \$2,500 per household,** straight to the rent account. Open court cases first, then whoever lost help earliest.

4.  **The office drops the court case,** and anything left goes on a payment plan the household can afford.

|                              | **Our rule**                                                            | **Largest balances first**                                                                |
|------------------------------|-------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| **Households helped**        | At least 31: 23 now, then 8 or more of the 17 whose help is still off   | 10                                                                                        |
| **Does it fix the problem?** | Yes. Rent is affordable again, and 16 of the first 23 are fully cleared | Often not. 3 of the 10 still have no HUD help, so they would be behind again within weeks |
| **Cost**                     | \$37,975 for the first 23, leaving \$22,025 for the rest                | \$60,000                                                                                  |

**What this leaves out.** Another 99 households owe about \$138,000 for other reasons. We would send them to local rent funds, which give up to \$900 in Jackson County and \$750 in Clay County. If HUD backdates nothing, the \$60,000 could fall about \$20,500 short of helping all 40 paperwork households. If money is left on September 30, it should go to Kansas households one or two months behind. They have no local rent fund until July and no free eviction lawyer. At the end of December there were 10 of them, owing \$4,011.

#### 9. Computer rooms: a straight answer

**We recommend against new computer rooms at Gracemor, Vivion Road and Lykins Square, and against new machines at Holmes Park Tower.** The need behind the idea is real. A room is not the fix.

- **The request came mostly from buildings that already have a room.** On the survey, 107 of 522 forms chose “computer room / classes,” more than anything else. After removing second copies, 81 of 104 came from 62+ buildings, and 56 of those from the two that have rooms. At Lykins it was 2 of 24.

- **The rooms we have are used less each year.** We spent \$31,400 reopening two in 2023. Sign-ins fell from 611 to 302 to 187 (2025, through November). The volunteer teacher left in 2023.

- **What people use is a person.** Coordinators helped with phones and computers 1,078 times in 2025. At Holmes Park residents talked about video visits, passwords and scams, not a lack of machines.

What we would do instead at each place:

| **Property**          | **Instead of a room**                                                                                                                                     |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Holmes Park Tower** | Keep the room open for the few who use it. Ask the library for a spring morning class. It brings its own laptops, stays for one-on-one help, and is free. |
| **Gracemor Manor**    | The same library class, plus one-on-one help from the coordinator.                                                                                        |
| **Lykins Square**     | For homework: Scarritt Youth Alliance, two blocks away, has 22 open after-school seats (K-8), free to families. For paperwork: the new coordinator.       |
| **Vivion Road**       | Nothing new. Residents there told us they have internet. One asked for a printer.                                                                         |

**What to ask the donor, by March.** Four sites at \$38,000 is about \$152,000. For about the price of one, \$37,700, the donor could pay for an interpreter to sit with all 131 Spanish- and Swahili-speaking households at Lykins and Blue Valley for about two hours at paperwork time, every year for three years. Another \$9,000 buys 200 refurbished tablets or laptops, set up and ready to use. We do not know yet whether the donor would agree. If not, the interpreters (about \$12,600 a year) need a place in our own budget.

#### 10. What has changed since 2022

|                                                 | **Then**                                           | **Now**                                                         |
|-------------------------------------------------|----------------------------------------------------|-----------------------------------------------------------------|
| **Our homes**                                   | 9 properties, none in Kansas, 1,118 homes lived in | 12 properties, 3 in Kansas, 1,347 homes lived in                |
| **Yearly HUD paperwork**                        | On paper, with a manager                           | Online since 2025. Late losses went from 17 (2024) to 54 (2025) |
| **Blue Valley coordinator**                     | Full-time                                          | Empty since April 2025                                          |
| **Computer rooms**                              | Goal met: two reopened in 2023                     | Sign-ins down from 611 to 187                                   |
| **One-on-one phone help**                       | About 850 a year                                   | 1,078 in 2025                                                   |
| **Community events**                            | Goal of 120 a year                                 | Goal met: 141, 158 and 149 so far in the last count             |
| **Pantry stops**                                | None                                               | Goal met: 4 since June 2023                                     |
| **Survey forms returned, same nine properties** | 62+ 85%; HUD family 20%; tax credit 19%            | 62+ 64%; HUD family 24%; tax credit 36%                         |

**The 2022 plan did most of what it promised, but it was built on a lopsided survey.** The 62+ buildings were 28% of homes and 63% of the forms, and nobody adjusted for it. Loneliness, rides and computers came out on top, and families’ needs were easy to miss. The two surveys asked different questions, so we cannot say any one need rose or fell by a given amount.

#### 11. Where the numbers and the stories disagree

| **Question**                             | **One side says**                                          | **The other side says**                                                             | **What we believe**                                                                                                                             |
|------------------------------------------|------------------------------------------------------------|-------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| **Did online paperwork go well?**        | 94% was done on time in 2025, property management reports. | Lykins residents described letters in English, failed uploads and sudden full rent. | **The residents.** 94% is correct, but it blends in the 62+ buildings and four months of paper. At Lykins and Blue Valley, 21% lost their help. |
| **Is paperwork a problem?**              | Only 9% checked it on the survey.                          | Hand after hand went up at Lykins.                                                  | **The stories.** The survey missed the people it hurt, and the HUD log backs them up.                                                           |
| **Do people want computer rooms?**       | It was the top pick on survey forms.                       | Few at the sessions used one.                                                       | **The stories,** and the sign-in sheets. People want help with devices.                                                                         |
| **Are court filings about the economy?** | Yes, says property management.                             | Lykins residents say it was the paperwork.                                          | **Both.** About two-thirds of filings are other money trouble. About one-third followed lost HUD help.                                          |

##### What we still do not know

- Exactly why each household missed its deadline, or how many of the 17 have been fixed since December 31.

- Whether filings are up. We have no count for 2024.

- What residents at Marlborough, Ruskin, Blue Valley and Armourdale would have told us. No listening sessions were completed there.

- How many households use each pantry stop now.

#### 12. First steps

| **When**          | **What**                                                                                                                | **Who**                                 |
|-------------------|-------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| **Right away**    | Turn on the Spanish and Swahili letters and screens once checked. Contact the 17 households still without help.         | Property management, Resident Services  |
| **February**      | Committee votes. Post the Lykins job. Talk with Vivion Road staff and residents. Ask for library class spots.           | Committee, Resident Services            |
| **March**         | Donor gets an answer. First relief payments. Walk the Lykins and Quindaro lots with Blue River Food Share.              | VP Resident Services, Resident Services |
| **April to June** | Half-time coordinator starts at Blue Valley. First evening or Saturday pantry stop. First sign-up day and clinic visit. | Resident Services, partners             |
| **December 2026** | First yearly check of the goals in section 6.                                                                           | Resident Services, Committee            |

Questions about this report: Resident Services, (816) 555-0148.
