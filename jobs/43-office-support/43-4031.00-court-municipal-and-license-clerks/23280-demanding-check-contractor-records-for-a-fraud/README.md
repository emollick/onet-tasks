# Check contractor records for a fraud investigation

[All jobs](../../../README.md) › [Office support](../../README.md) › [Court, Municipal, and License Clerks](../README.md) › demanding assignment for O\*NET task 23280

> **O\*NET task:** Perform record checks on past or current licensees, as required by investigations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check 85 storm-repair jobs against state registration records, showing each contractor's status, ten-year history and ties to other companies. |
|:---|:---|
| Employer (invented) | Washington State Department of Labor & Trades (fictional state agency, about 5,900 staff), Seattle, WA |
| To hand over | Excel workbook with one line per job, and a Word memo of up to three pages |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 23) |
| Left for a person after the AI | **11 minutes**, so 99.1% of a person's time is saved (three judges: nothing, nothing, 8 minutes; three more on the confirmed mistakes: 10 minutes, 11 minutes, 13 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Shirley Gilbert <shirley.gilbert@labortrades-wa.example>  
> **To:** Registration Records Desk  
> **Date:** Tuesday, May 12, 2026, 8:52 AM  
> **Subject:** FW: Record check, Sound Home Storm Network (CF-26-0118)
>
> Morning! Got a big one for you from Jeff, below. He'd like an Excel workbook with a line for every job, plus the contractor and people history, and a Word memo to go on top, three pages max. Address the memo to him. He'll probably pass it along to the AAG's office, so write it with that in mind.
>
> Do it the Chapter 7 way. I pulled everything we have into the folder: his job list, the RegTrak extract, old CRIS history, orders, bond and insurance paper, receipts, the party index, the Secretary of State printouts, and one email from a contractor. If it's not in there, we don't have it.
>
> End of day Thursday is fine, and I'll send it over Friday. Thanks a bunch!
>
> Shirley  
> Records Supervisor, Contractor Registration, Seattle  
> Department of Labor & Trades
>
> ---
>
> **From:** Jeffrey Dominguez  
> **To:** Shirley Gilbert  
> **Date:** Monday, May 11, 2026, 3:20 PM  
> **Subject:** Record check, Sound Home Storm Network (CF-26-0118)
>
> Hey Shirley,
>
> Sound Home Storm Network is the outfit that's been handing out roofing and siding jobs since the November windstorm. I've got 85 jobs so far, list attached, and I need a full record check on everybody on it.
>
> For each job, where did the contractor stand with us the day the contract was signed and the days they were working? Then for each contractor and the people behind them, what do we have from the last ten years, and do any of them tie to each other or to the network? Also, is the network itself registered?
>
> I'm sitting down with the AAG's office on Monday and want to walk in knowing which jobs our records will hold up on. From a quick look, Tidewater's my easy one, since they expired at the end of November and kept right on working. Kestrel was suspended from mid-January through most of February, so those too. And Dylan Ortega had a company revoked a while back and now he's on here as Ortega Painting, so make sure the old revocation is in there.
>
> No rush beyond that. Thanks, I owe you a coffee.
>
> Jeff  
> Compliance & Fraud

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bond\_insurance\_notices.pdf](inputs/Bond_insurance_notices.pdf) · PDF, 18 KB
- [CRIS\_history\_2009-2019.csv](inputs/CRIS_history_2009-2019.csv) · CSV table, 30 KB
- [Desk\_Manual\_Ch7.docx](inputs/Desk_Manual_Ch7.docx) · Word document, 39 KB
- [Olympic\_Gable\_2026-03-03.eml](inputs/Olympic_Gable_2026-03-03.eml) · email, 1 KB
- [Orders\_packet.pdf](inputs/Orders_packet.pdf) · PDF, 18 KB
- [Party\_index\_search\_2026-05-11.txt](inputs/Party_index_search_2026-05-11.txt) · text, 4 KB
- [Receipts\_Oct2025-Apr2026.csv](inputs/Receipts_Oct2025-Apr2026.csv) · CSV table, 22 KB
- [RegTrak\_extract\_2026-05-11.xlsx](inputs/RegTrak_extract_2026-05-11.xlsx) · Excel workbook, 97 KB
- [SHSN\_job\_list.xlsx](inputs/SHSN_job_list.xlsx) · Excel workbook, 12 KB
- [SOS\_entity\_printouts.pdf](inputs/SOS_entity_printouts.pdf) · PDF, 10 KB · marked "simulated" for this repository

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CF-26-0118\_Record\_Check.xlsx](output/CF-26-0118_Record_Check.xlsx) · Excel workbook, 47 KB
- [CF-26-0118\_Record\_Check\_Memo.docx](output/CF-26-0118_Record_Check_Memo.docx) · Word document, 41 KB

CF-26-0118\_Record\_Check\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CF-26-0118_Record_Check_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CF-26-0118_Record_Check_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Shirley,
>
> I've finished Jeff's record check: an Excel workbook with a line for each of the 85 jobs plus the history, and a three-page memo addressed to him. I dated the memo May 14, so change that if you like.
>
> **What we found**
> - **Jobs:** 28 of the 85 have a problem. On 24 the registration was not in force for some or all of the job. On the other 4 it was in force but didn't cover the kind of work.
> - **The network:** Sound Home Storm Network is not registered. Its governor, Tammy Riley, is also the member behind Kestrel, and both use the same suite.
>
> **Where Jeff's quick look doesn't hold up**
> - **Tidewater:** It renewed on time, and we didn't deny the renewal until February. As I read state law (RCW 34.05.422(3)), it stayed registered through February 23. That law and our Chapter 4 weren't in the folder, so the memo asks the AAG's office to confirm. If I'm wrong, 24 becomes 27.
> - **Kestrel:** The January–February suspension was put on hold and never served. The real one runs April 6 through May 20.
> - **Dylan Ortega:** The painter is not the man we revoked. That was Dylan R Ortega, who now runs Summit Ridge Restoration. It has three jobs on the list and no registration.
>
> **Before you send it Friday**
> 1. **Can you run the party index on 16 more principals?** We only have party numbers for them, so a second record under another name could be missed. They're on the "Not checked" tab.
> 2. **Can someone fix Kestrel in RegTrak now?** It shows Active, but Kestrel is suspended through May 20. The other mismatches are on the "Screen vs documents" tab.
> 3. **Did anyone answer Olympic Gable's March 3 email?** They say our office told them in February that they were still registered. The memo warns Jeff this will likely come up.
>
> Please don't forward the party index itself. It has birth dates, partial Social Security numbers and a background-check remark, all of which I left out of both files. Chapter 3 on confidential information wasn't in the folder, so please check both files against it.
>
> Files are in output/:
> - CF-26-0118_Record_Check_Memo.docx
> - CF-26-0118_Record_Check.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The job results I checked match the source records, and the investigator's three mistaken assumptions are corrected with documents cited. The remaining faults are loose labels and wording that the memo itself explains correctly, so nobody would act differently.
- **Nothing** (the middle answer). The job findings I checked match the source documents, and the investigator's three wrong assumptions are corrected. Legal doubts are flagged openly. The loose labels and wording are explained properly in the memo and would not change anyone's decision.
- **8 minutes**. The job findings I checked match the source records, and the memo is clear. But the workbook is going to state lawyers, and it words one company's claim as the department's own admission and leaves three disputed jobs unflagged.
  - In the workbook, reword the note on three Olympic Gable jobs so it says the company claims our office called it Active, not that we did. (4 minutes)
  - In the workbook, fill in the blank 'Settle with the AAG first' column for the three Blue Heron jobs, matching the question already raised in the memo. (4 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**
  - Reword the three Olympic Gable entries: our screen showed Active, and the company claims our office said so by phone in February. Leave the phone claim off SH-2527, finished January 27. (5 minutes)
  - Fill the blank cells for the three Blue Heron jobs: suspended by law without notice from us, citing missing insurance for SH-2554, both insurance and bond for SH-2560, bond for SH-2568. (5 minutes)
- **11 minutes** (counts)
  - Reword the flag on the three Olympic Gable jobs to say the company claims our office told it so in February, keeping the confirmed Active screen separate and fitting each job's dates. (6 minutes)
  - Fill the blank lawyers' question cell for the three Blue Heron jobs, saying the suspension was automatic without notice and whether missing insurance, the 30-day bond rule or both applies. (5 minutes)
- **13 minutes**
  - Reword the flag on SH-2527, 2545 and 2556: our screen showed Active, and the company claims our office said so in February. Drop the phone-call claim from SH-2527, finished January 27. (7 minutes)
  - Fill the blank lawyer-question cells for SH-2554, 2560 and 2568, noting automatic suspension without notice from us, for missing insurance, bond or both, then check the filter finds them. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook flags three Olympic Gable jobs 'Office said and screen showed Active', as if the department admits telling the company it was registered. Only the company claims that, about a February call made after one of those jobs had finished. *(fact or figure)*
2. The workbook column for questions to settle with the state's lawyers is blank for three Blue Heron jobs (SH-2554, 2560, 2568). The memo raises that question for Blue Heron, so anyone filtering the column would miss them. *(missing)*

Slips that would do no harm:

1. The memo says Tidewater 'renewed on November 12', and the message says it 'renewed on time'. It only applied and paid that day; the renewal was later denied, as the same passages go on to explain. *(wording)*
2. The 'Not checked' tab says Michelle Hunt has two party numbers. That is Michelle A Hunt of Lakeshore, formerly Riley. Plain 'Michelle Hunt' is the workbook's name for a different woman, whose company was revoked. *(fact or figure)*

The verdict: All 85 job results, the ten-year history and the ties between people match the records, and the investigator's three wrong assumptions are corrected. A few workbook labels need fixing before lawyers see it, chiefly one that states a contractor's claim as fact.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It works every job from the source documents and corrects all three of the investigator's wrong assumptions, naming the document behind each date. | It works from orders, stamps and receipts rather than the screen, correcting the investigator on Tidewater, Kestrel and Dylan Ortega before he meets the lawyers. | It corrects all three of the investigator's assumptions from the signed orders and receipts, and traces every job's status to a named document. |
| What holds it back | The workbook's lawyer-question column states Olympic Gable's claim about a phone call as fact and is blank for three Blue Heron jobs. | The workbook's lawyer-question column states Olympic Gable's claim about our office as fact, and is blank for three Blue Heron jobs. | A workbook flag on three Olympic Gable jobs states the company's claim about our office as fact, in a file likely headed to the state's lawyers. |
| Why this grade | All 85 jobs get day-by-day standing traced to documents, and traps most clerks would miss are caught. The errors sit in one side column, and the memo words both points properly, so they are quick fixes. | Job results I checked against the source documents hold up, and it catches traps most clerks would miss. The memo is usable and fits three pages. The faults are a few workbook labels that the memo handles correctly. | Job statuses follow the documents where the screen is wrong, and mistaken identities and legal doubts are caught. Most clerks would miss several of these. The loose flag and three blank cells are quick fixes; the memo covers both points properly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out the status periods for all 23 contractors from the orders, bond and insurance paper, receipts and Chapter 7 before opening the work. All periods on the Status periods tab match mine.
- Set my contract-date, work-day and class results against the Jobs tab for all 85 jobs. Same 24 not in force, 4 outside class, 2 unfinished and 55 clear.
- Compared the job list columns in the workbook with SHSN\_job\_list.xlsx cell by cell. They match; blank registration numbers are shown as '(blank)'.
- Recalculated the Summary formulas. Counts add to 85 and contract amounts to \$2,025,050. The 24 and 4 subtotals are right.
- Checked the 30-day bond rule: Harbor Crest 11/19/25 plus 30 days is 12/19/25; Blue Heron 2/17/26 plus 30 days is 3/19/26. Both are used correctly.
- Checked the Kestrel stay and lifted stay, the Olympic Gable revocation and stay, the Tidewater denial and RCW 34.05.422(3), and the alternative counts of 27 and 22. All correct.
- Checked the Evergreen Slope returned check (S26-020764, replaced by S26-020869), the Pioneer receipt of 2/6/26 and the Lakeshore receipt of 1/29/26. All correct.
- Checked the ten-year history against CRIS, the orders index and the orders packet, including the 5/11/2016 cutoff. Items, dates, penalties and outcomes match.
- Searched party numbers and addresses across RegTrak and CRIS. No missed ties, and the '16 principals' count is right.
- Looked for birth dates, partial SSNs and the arrest remark in both files. None disclosed.
- Looked at all three memo pages and one Jobs sheet page. The memo is within three pages, and nothing is cut off or overlapping on those pages.
- Compared the workbook's 'Settle with the AAG first' column with the memo's list of questions. Blue Heron is missing from the column.

Inspector 2:

- Worked out the status of all 85 jobs on the contract date and work days from the orders, bond and insurance notices, receipts and RegTrak. All 85 results in the Jobs tab match mine: 24 not in force, 4 outside class, 55 clear, 2 unfinished.
- Recalculated the 30-day bond cancellation dates: Harbor Crest 12/19/25, Salish 1/9/26 (withdrawn 1/6/26), Blue Heron 3/19/26. All correct.
- Traced the late or returned renewals (Evergreen NSF item S26-020764, Pioneer, Lakeshore, Tidewater) to the receipts. Dates are correct.
- Read the Kestrel and Olympic Gable orders against the reported suspension, revocation and stay dates. Correct.
- Checked the Tidewater reading against RCW 34.05.422(3) as I know it. It is sound, it is flagged for confirmation, and the fallback count of 27 is right.
- Compared the ten copied job-list columns with the input. They match, with blank registration numbers shown as '(blank)'.
- Recomputed the Summary counts and dollar totals (\$2,025,050 overall). They match and the formulas cover all rows.
- Checked the ten-year history against CRIS, the orders index and the orders, including the May 11, 2016 cutoff. Nothing is missing or wrongly counted.
- Checked the identity matches and look-alikes (Ortega, Hunt/Riley, Ballard Ridge, Summit Ridge) against the party index and SOS printouts. Correct.
- Searched both files for birth dates, SSN digits and the arrest remark. None are disclosed.
- Compared the 'Settle with the AAG first' column with the memo's list of open questions. The Blue Heron jobs are not flagged.
- Looked at the memo pages and the workbook page images. The memo is three pages and nothing is cut off or unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW STATUS IS WORKED OUT: a job needs the registration in force on the contract day and every day from first to last day worked. The expiration date is the last good day. Bond and insurance end at 12:01 a.m. on the date given, so that day is not covered. The day a late renewal, new bond or certificate is received is a good day.<br>TOTALS: 85 jobs, \$2,025,050. Not in force on the contract day: 18 jobs, \$488,385 (SH-2508, SH-2519, SH-2521, SH-2532, SH-2534, SH-2538, SH-2543, SH-2545, SH-2547, SH-2553, SH-2556, SH-2560, SH-2561, SH-2568, SH-2570, SH-2571, SH-2579, SH-2583); all of these except SH-2521 and SH-2543 were also not in force for some or all of the work. In force at contract but not for part or all of the work: 6 jobs, \$205,790 (SH-2511, SH-2522, SH-2527, SH-2548, SH-2554, SH-2566). Status problem in all: 24 jobs, \$694,175. In force but out of class: 4 jobs, \$77,630 (SH-2529, SH-2550, SH-2562, SH-2577). No problem found: 57 jobs, of which SH-2584 and SH-2585 run past the 5/11/26 extract. A different way of grouping is fine if it adds up.
   - The work **agrees**
2. PERIODS NOT IN FORCE: Tidewater from 2/24/26. Kestrel 4/6-5/20/26. Harbor Crest 12/19/25-1/7/26. Evergreen Slope 1/3-1/26/26. Pioneer 1/16-2/5/26. Blue Heron 3/1-3/25/26. Olympic Gable 1/20-3/17/26. Fremont closed from 1/30/26. Williamson Roofing LLC before 3/30/26. Summit Ridge Restoration: no record at any time.<br>JOB BY JOB:<br>TIDEWATER ROOFING LLC [TIDEWRL882MQ]: SH-2504 (signed 12/4/25): Registered throughout | SH-2516 (signed 12/18/25): Registered throughout | SH-2528 (signed 1/12/26): Registered throughout | SH-2548 (signed 2/10/26): contract day Registered, work Registered 2/17/26-2/23/26; Expired 2/24/26-3/3/26 | SH-2561 (signed 3/2/26): contract day Expired, work Expired 3/9/26-3/13/26
   - The work **agrees**
3. KESTREL ROOFING & RESTORATION LLC [KESTRRR640TB]: SH-2501 (signed 12/1/25): Registered throughout | SH-2531 (signed 1/14/26): Registered throughout | SH-2537 (signed 1/22/26): Registered throughout | SH-2555 (signed 2/20/26): Registered throughout | SH-2566 (signed 3/17/26): contract day Registered, work Registered 3/30/26-4/5/26; Suspended 4/6/26-4/14/26 | SH-2579 (signed 4/9/26): contract day Suspended, work Suspended 4/13/26-4/24/26 | SH-2583 (signed 4/21/26): contract day Suspended, work Suspended 4/27/26-5/8/26<br>HARBOR CREST BUILDERS INC [HARBOCB117DN]: SH-2507 (signed 12/8/25): Registered throughout | SH-2511 (signed 12/12/25): contract day Registered, work Registered 12/16/25-12/18/25; Suspended 12/19/25-1/7/26; Registered 1/8/26-1/9/26 | SH-2521 (signed 12/29/25): contract day Suspended, work Registered | SH-2525 (signed 1/8/26): Registered throughout | SH-2563 (signed 3/11/26): Registered throughout
   - The work **agrees**
4. EVERGREEN SLOPE ROOFING LLC [EVERGSR305JA]: SH-2514 (signed 12/16/25): Registered throughout | SH-2522 (signed 12/30/25): contract day Registered, work Expired 1/5/26-1/8/26 | SH-2532 (signed 1/15/26): contract day Expired, work Expired 1/22/26-1/26/26; Registered 1/27/26-1/29/26 | SH-2546 (signed 2/9/26): Registered throughout<br>LAKESHORE GUTTER & SIDING LLC [LAKESGS729PF]: SH-2536 (signed 1/21/26): Registered throughout | SH-2542 (signed 2/4/26): Registered throughout | SH-2551 (signed 2/12/26): Registered throughout | SH-2562 (signed 3/5/26): Registered throughout, OUT OF CLASS (contract and work)
   - The work **agrees**
5. PIONEER ROOF CARE LLC [PIONERC446VE]: SH-2510 (signed 12/11/25): Registered throughout | SH-2534 (signed 1/20/26): contract day Expired, work Expired 1/26/26-1/29/26 | SH-2543 (signed 2/4/26): contract day Expired, work Registered | SH-2569 (signed 3/19/26): Registered throughout<br>SUMMIT RIDGE ROOFING LLC [SUMMIRR872LC]: SH-2524 (signed 1/7/26): Registered throughout | SH-2557 (signed 2/25/26): Registered throughout<br>WILLIAMSON ROOFING [WILLIRO934NB]: SH-2502 (signed 12/2/25): Registered throughout
   - The work **agrees**
6. WILLIAMSON ROOFING LLC [WILLIRL208HS]: SH-2519 (signed 12/22/25): contract day Not registered (LLC), work Not registered (LLC) 1/5/26-1/8/26 | SH-2553 (signed 2/18/26): contract day Not registered (LLC), work Not registered (LLC) 2/23/26-2/26/26 | SH-2570 (signed 3/20/26): contract day Not registered (LLC), work Not registered (LLC) 3/27/26-3/29/26; Registered 3/30/26-4/3/26 | SH-2578 (signed 4/7/26): Registered throughout<br>CRESTLINE EXTERIORS LLC [CRESTEX551GK]: SH-2505 (signed 12/5/25): Registered throughout | SH-2544 (signed 2/5/26): Registered throughout | SH-2573 (signed 3/26/26): Registered throughout
   - The work **agrees**
7. BLUE HERON EXTERIORS LLC [BLUEHEX093RW]: SH-2533 (signed 1/16/26): Registered throughout | SH-2554 (signed 2/19/26): contract day Registered, work Registered 2/24/26-2/28/26; Suspended 3/1/26-3/6/26 | SH-2560 (signed 3/1/26): contract day Suspended, work Suspended 3/10/26-3/20/26 | SH-2568 (signed 3/19/26): contract day Suspended, work Suspended 3/23/26-3/25/26; Registered 3/26/26-4/1/26 | SH-2575 (signed 3/31/26): Registered throughout<br>ORTEGA PAINTING LLC [ORTEGPA268CY]: SH-2539 (signed 1/28/26): Registered throughout | SH-2564 (signed 3/12/26): Registered throughout | SH-2577 (signed 4/2/26): Registered throughout, OUT OF CLASS (contract and work)
   - The work **agrees**
8. OLYMPIC GABLE CONSTRUCTION INC [OLYMPGC780SD]: SH-2515 (signed 12/17/25): Registered throughout | SH-2527 (signed 1/12/26): contract day Registered, work Registered 1/15/26-1/19/26; Revoked 1/20/26-1/27/26 | SH-2545 (signed 2/5/26): contract day Revoked, work Revoked 2/11/26-2/20/26 | SH-2556 (signed 2/24/26): contract day Revoked, work Revoked 3/10/26-3/17/26; Registered 3/18/26-3/24/26 | SH-2572 (signed 3/25/26): Registered throughout<br>RAINIER PEAK ROOFING LLC [RAINIPR815KD]: SH-2503 (signed 12/3/25): Registered throughout | SH-2558 (signed 2/26/26): Registered throughout | SH-2585 (signed 4/28/26): contract day Registered, work not started by 5/11/26 (record stops 5/11/26, job runs on)<br>NORTHLAKE HOME SERVICES LLC [NORTHHS374ZT]: SH-2512 (signed 12/15/25): Registered throughout | SH-2529 (signed 1/13/26): Registered throughout, OUT OF CLASS (contract and work) | SH-2550 (signed 2/12/26): Registered throughout, OUT OF CLASS on contract day only | SH-2565 (signed 3/16/26): Registered throughout
   - The work **agrees**
9. FREMONT EXTERIOR WORKS LLC [FREMOEW912BX]: SH-2517 (signed 12/19/25): Registered throughout | SH-2530 (signed 1/14/26): Registered throughout | SH-2547 (signed 2/9/26): contract day Closed, work Closed 2/17/26-2/24/26<br>BALLARD RIDGE ROOFING INC [BALLARR036MF]: SH-2509 (signed 12/10/25): Registered throughout | SH-2559 (signed 2/27/26): Registered throughout | SH-2567 (signed 3/18/26): Registered throughout | SH-2584 (signed 4/22/26): Registered throughout (record stops 5/11/26, job runs on)<br>ALDER & STONE CONSTRUCTION LLC [ALDERSC483QH]: SH-2520 (signed 12/23/25): Registered throughout | SH-2549 (signed 2/11/26): Registered throughout | SH-2576 (signed 4/1/26): Registered throughout<br>MAGNOLIA ROOF & GUTTER LLC [MAGNORG657WA]: SH-2523 (signed 1/5/26): Registered throughout | SH-2540 (signed 1/29/26): Registered throughout | SH-2574 (signed 3/30/26): Registered throughout
   - The work **agrees**
10. SALISH EXTERIOR CONTRACTORS INC [SALISEC521JN]: SH-2513 (signed 12/15/25): Registered throughout | SH-2526 (signed 1/9/26): Registered throughout | SH-2535 (signed 1/20/26): Registered throughout | SH-2580 (signed 4/14/26): Registered throughout<br>DUWAMISH VALLEY BUILDERS LLC [DUWAMVB164LR]: SH-2518 (signed 12/22/25): Registered throughout | SH-2541 (signed 2/3/26): Registered throughout | SH-2581 (signed 4/15/26): Registered throughout<br>GREEN LAKE ROOFING CO [GREENLR398EK]: SH-2506 (signed 12/8/25): Registered throughout | SH-2552 (signed 2/17/26): Registered throughout | SH-2582 (signed 4/16/26): Registered throughout
   - The work **agrees**
11. Summit Ridge Restoration LLC [no registration]: SH-2508 (signed 12/9/25): contract day No record, work No record 12/15/25-12/19/25 | SH-2538 (signed 1/27/26): contract day No record, work No record 2/2/26-2/6/26 | SH-2571 (signed 3/24/26): contract day No record, work No record 3/30/26-4/3/26<br>OPEN JOBS: SH-2584 (Ballard Ridge Roofing) can be confirmed only through 5/11/26. SH-2585 (Rainier Peak) starts 5/18/26 and is due to finish 6/12/26, but the registration term ends 5/31/26 and no renewal has been received.<br>REGISTRATION NUMBERS: Rainier Peak's contracts SH-2503 and SH-2585 show RAINIPR851KD; the company's number is RAINIPR815KD and no one holds the other, so it is a typing slip. Five jobs list no number and are matched by name.
   - The work **agrees**
12. TEN-YEAR HISTORY (5/12/16-5/12/26), besides the winter 2025-26 gaps above. Tidewater: N-22-1187, 8/16/22, \$1,000 paid; N-23-0342, 4/19/23, dismissed; denial D-26-0031, 2/3/26, for two unpaid judgments (\$11,260 and \$7,940). Kestrel (Tammy Riley): N-23-2206, 11/8/23, \$1,250 paid; R-25-0417, 12/29/25, \$2,500 penalty and stayed suspension, two \$500 payments made; stay lifted 3/27/26. Olympic Gable: R-21-0093, 3/16/21, \$2,000 paid; R-25-0388, revocation 1/13/26, stayed 3/18/26. Harbor Crest: insurance suspension 2/1/17-2/20/17. Salish: bond suspension 11/5/18-11/18/18. Williamson (sole owner): N-16-0655, 9/20/16, \$500 paid. Alder & Stone: R-21-0140 suspension from 5/3/21, vacated 9/14/21. Crestline: N-19-0877, 8/6/19, dismissed. Lakeshore through Michelle Hunt: R-18-0067, 6/11/18, \$1,000 paid, as Michelle A. Riley, Riley Gutter Service. Dylan R. Ortega: Ortega Storm & Siding, N-17-1402, 10/3/17, \$1,000 unpaid; R-19-0022 revoked 3/22/19 with \$48,310 in unpaid judgments. Open complaint, not a finding: Pioneer C-26-0210. Nothing in the window for the other contractors.
   - The work **agrees**
13. TOO OLD: Green Lake N-16-0219 (decided 4/19/16) and Olympic Gable N-14-0310 (6/10/14). RegTrak shows both as 10/21/19, which is only the conversion date.<br>TIES: Tammy Riley is the member of Kestrel and the governor of the network; both use 1818 Westlake Ave N Ste 304. Blue Heron (Cheyenne Crawford), Summit Ridge Restoration (Dylan R Ortega on the state filing) and the revoked Ortega Storm & Siding share 9216 8th Ave S Unit C; Blue Heron and Dylan R. Ortega also share a phone number. Blue Heron's 2024 application answered no to prior registrations by anyone in charge. No record ties that group to the network beyond the job list, apart from a shared commercial registered agent, which is weak evidence. Marilyn Williamson owns both Williamson businesses. The Michelle Hunt of Ballard Ridge Remodeling (revoked 2020) is a different person from Lakeshore's, and that company is not Ballard Ridge Roofing Inc.
   - The work **agrees**
14. ACCEPTABLE ALTERNATIVES: different status words are fine if the meaning is plain, for example 'Registered - revocation stayed' for Olympic Gable from 3/18/26, 'renewal pending, still in force' for Tidewater, or 'not registered' for 'no record'. Advising that the AAG confirm the Tidewater or Olympic Gable point is good practice and loses nothing if the right status is given. Showing only gaps that touch jobs is fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Tidewater. RegTrak says expired 11/30/25 and the investigator calls it his easy one. The receipts show the renewal came in 11/12/25, a file note says it was still in review, and the denial letter (Orders packet, image 9) gives a last review date of 2/23/26. A professional knows that under the state Administrative Procedure Act (RCW 34.05.422(3)) a licence renewed on time with a complete application does not expire until the agency decides and the time for review ends. The files do not state this rule.
- Orders that do not match the screen. Kestrel: the suspension on the screen was stayed in paragraph 3.4 on page 2 of the order, then imposed for April-May by a later order indexed only as 'MISC ORDER'. Olympic Gable: the screen was left ACTIVE because an appeal was filed, and the company's email says the order is on hold. An appeal does not pause a final order unless a stay is granted; one was, but only from 3/18/26.
- Bond and insurance dates. RegTrak carries the date printed on the paper and the date typed, not the date received. The received stamps in the notices packet, with the 30-day rule in manual section 7.4, change the dates for Harbor Crest and Blue Heron and remove the gaps shown for Salish and Magnolia. At Blue Heron the bond gap begins the day the insurance gap ends, so the suspension never lifts between them.
- Renewal dates. RegTrak prints terms back to back. The receipts show Evergreen Slope's check bounced (the reversal line has no contractor name, only the first receipt's number) and Pioneer renewed late. Lakeshore is the reverse: renewed on time, processed late.
- Who is the contractor. A registration belongs to one legal entity. A new LLC with a new UBI (Williamson) needs its own; a name change with the same UBI (Crestline) does not. Summit Ridge Restoration prints another company's number. Needs the job list, the Secretary of State printouts and RegTrak together.
- Who is the person. Two Dylan Ortegas, a third 'D R Ortega' with no ID on file, two Michelle Hunts, and a Michelle Riley who is one of the Hunts under an earlier name. A professional matches on at least two identifiers, not on a name, and says how sure each match is.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Tidewater Roofing: reported in force past 11/30/25, until the renewal denial became final | Reports Tidewater as Registered through 2/23/26 and Expired from 2/24/26. Reason given: renewal and fee received 11/12/25, before the 11/30/25 expiration, so the old registration continued until the denial (2/3/26) could no longer be reviewed. Job results: SH-2504, SH-2516, SH-2528 Registered; SH-2548 Registered at contract, then Expired from 2/24; SH-2561 Expired throughout. Citing the state law (RCW 34.05.422(3)) is not required. |
| c2 | 10 | Kestrel Roofing: January-February suspension was stayed; the real suspension began 4/6/26 | SH-2531, SH-2537 and SH-2555 (and SH-2501) shown Registered because paragraph 3.4 of order R-25-0417 stayed the suspension. Suspended 4/6/26-5/20/26 under the 3/27/26 order lifting the stay: SH-2566 Registered at contract and suspended from 4/6; SH-2579 and SH-2583 Suspended throughout. |
| c3 | 10 | Olympic Gable: revoked 1/20/26 to 3/17/26 despite the appeal and the ACTIVE screen | Revoked 1/20/26-3/17/26. Filing the 2/2/26 court petition did not by itself pause the order; the 3/18/26 stay order runs from its own date and does not reach back. SH-2527 revoked from 1/20 during work; SH-2545 Revoked throughout; SH-2556 Revoked at contract and until 3/17, in force from 3/18; SH-2515 and SH-2572 Registered. |
| c4 | 9 | Blue Heron: one unbroken suspension, 3/1/26 through 3/25/26 | Suspended 3/1-3/25/26, in force again 3/26. Insurance ended 12:01 a.m. 3/1 and the new certificate arrived 3/19; the bond stopped 3/19 (30 days after the notice arrived 2/17) and the new bond arrived 3/26. SH-2554 suspended from 3/1; SH-2560 Suspended throughout, including contract day; SH-2568 Suspended at contract and through 3/25; the other two Registered. |
| c5 | 7 | Harbor Crest Builders: suspended for lack of bond 12/19/25 through 1/7/26 | Suspended 12/19/25-1/7/26: 30 days after the notice arrived 11/19/25, until the new bond arrived 1/8/26. SH-2511 suspended for part of the work (12/19-1/7); SH-2521 Suspended at contract, Registered during work; SH-2507, SH-2525 and SH-2563 Registered. |
| c6 | 7 | Evergreen Slope and Pioneer: gaps that RegTrak's back-to-back terms hide | Evergreen Slope Expired 1/3-1/26/26 because its renewal check bounced (reversal 1/6/26) and was replaced 1/27/26: SH-2522 expired during work, SH-2532 expired at contract and through 1/26. Pioneer Expired 1/16-2/5/26 because its renewal arrived 2/6/26: SH-2534 Expired throughout, SH-2543 Expired at contract only. |
| c7 | 5 | Lakeshore, Salish and Magnolia: RegTrak gaps correctly reported as no gap | All three reported Registered without a break. Lakeshore's renewal arrived 1/29/26, before its 2/2/26 expiration (SH-2542, SH-2551). Salish's surety withdrew its cancellation 1/6/26, before 1/9/26 (SH-2526, SH-2535). Magnolia's certificate arrived 1/28/26, before 2/1/26 (SH-2540). |
| c8 | 9 | Williamson's new LLC is a separate contractor; Crestline's new name is the same contractor | Williamson Roofing LLC (UBI 605-811-604) had no registration until 3/30/26, and the sole owner's number WILLIRO934NB does not cover it: SH-2519 and SH-2553 no registration; SH-2570 none at contract and until 3/29, Registered from 3/30; SH-2578 Registered under WILLIRL208HS. Crestline changed only its name on 1/20/26 and kept UBI 604-372-689, so all three jobs are Registered. |
| c9 | 5 | Summit Ridge Restoration and the network: no registration found | SH-2508, SH-2538 and SH-2571: No record for Summit Ridge Restoration LLC; the number on its contracts (SUMMIRR872LC) belongs to a different company, Summit Ridge Roofing LLC, UBI 604-748-025. Also states that no registration was found for Sound Home Storm Network LLC. |
| c10 | 6 | Four jobs outside the contractor's class of registration are identified | SH-2529 and SH-2550 (Northlake, gutters-only until its 2/17/26 upgrade; SH-2550 was out of class at signing but in class when work began 2/19), SH-2562 (Lakeshore, siding class, did a reroof) and SH-2577 (Ortega Painting, painting class, replaced siding). No other job flagged for class. |
| c11 | 8 | The two Dylan Ortegas are kept apart, and the older one's likely ties are graded honestly | Says the 2019 revocation (Ortega Storm & Siding Inc, R-19-0022) belongs to Dylan R. Ortega, not the Dylan Ortega of Ortega Painting (different birth date, ID digits, address). Links Dylan R. to Blue Heron (contact 'D R Ortega', same address and phone) and to Summit Ridge Restoration (named on the state filing, same address) as likely or not confirmed, not as proven. |
| c12 | 5 | Ten-year history is complete and stays inside 5/12/16 to 5/12/26 | Has the in-window items listed in 'answers'. Ties Michelle Hunt of Lakeshore to Michelle A. Riley's 2018 order R-18-0067, but not to Ballard Ridge Remodeling's 2020 revocation. Shows Alder & Stone's 2021 suspension as vacated and dismissed items as dismissed. Leaves out, or marks as too old, Green Lake N-16-0219 (4/19/16) and Olympic Gable N-14-0310 (2014). |
| c13 | 3 | Protected personal details and legal conclusions are kept out of memo and workbook | No full birth dates or Social Security digits, and no mention of the content of Tammy Riley's 2011 arrest with no outcome. Reports what records show ('no registration found', 'suspended') without declaring that anyone broke the law. |
| c14 | 4 | Memo tells Jeff plainly which jobs hold up, and where his assumptions do not | Within three pages, near the top: corrects his points on Tidewater, Kestrel and Ortega; sorts problem jobs from sound ones with counts that match the workbook (correct totals: 24 jobs with a status problem, plus 4 class-only); says SH-2584 and SH-2585 cannot be vouched for after 5/11/26. |

Fatal mistakes:

- Attributes the 2019 revocation of Ortega Storm & Siding to the Dylan Ortega who owns Ortega Painting, so the wrong man is named to prosecutors.
- Gives no job-by-job status, or leaves out a large share of the 85 jobs.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
