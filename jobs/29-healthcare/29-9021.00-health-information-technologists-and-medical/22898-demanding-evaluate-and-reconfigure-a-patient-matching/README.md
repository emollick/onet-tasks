# Evaluate and reconfigure a patient-matching system upgrade

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Health Information Technologists and Medical Registrars](../README.md) › demanding assignment for O\*NET task 22898

> **O\*NET task:** Evaluate and recommend upgrades or improvements to existing computerized healthcare systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a vendor's patient-index upgrade for a Tampa clinic network and recommend what to buy, how to set it, and what duplicate rate to expect. |
|:---|:---|
| Employer (invented) | Alafia Community Health Centers, Inc., Tampa, FL |
| To hand over | Word memo of up to four pages and an Excel workbook (settings sheet, analysis, dated work plan) |
| Time a person needs from scratch | **42 hours** (three estimates: 42, 42, 42) |
| Left for a person after the AI | **55 minutes**, so 97.8% of a person's time is saved (three judges: 40 minutes, 55 minutes, 70 minutes) |
| Mistakes that matter | **5**, and 4 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janice McCoy, Director, Health Information Management <jmccoy@alafiachc.org>  
> **To:** Yuki Nakamura, Health Information Systems Analyst <ynakamura@alafiachc.org>  
> **Date:** Tuesday, March 10, 2026, 11:52 AM  
> **Subject:** Corvane 8.1 - need our recommendation for the 19th
>
> Yuki,
>
> Between meetings, so this is quick. Steering wants HIM's recommendation on the patient index on the 19th and I need it from you by end of day Monday the 16th so I can read it first.
>
> Joe Nichols has sent a proposal to move us from 7.4 to 8.1, switch on automatic merging and add RefMatch. Robert is inclined to sign. Before he does I want us to have looked properly at how matching works on our patients, and to say what we should buy, how it should be set up, what has to happen before anything merges on its own, and what our duplicate rate will really be when the Brightwater extract is taken on October 2. The committee's limits are in Robert's write-up from February. They also have a pile of other requests in there (dental, online booking, Ethan's retraining) and one pot of money, so tell them which of those to pay for and which not.
>
> Two things back from you, please:
>
> 1. A memo to Robert and the committee, Word, four pages at most. Dr. Martinez will read it and so will Jamal and Ethan, and none of them know matching software. One recommendation, with the reasons and the numbers that matter.
> 2. An Excel workbook to go with it: a settings sheet Joe's people can load as it stands, the analysis behind your numbers so Duane can follow it, and a dated work plan to October 2 with hours and dollars.
>
> Everything I have is in the folder: the proposal and configuration guide, the February test run, the 2,400 pairs Duane's team read, last year's clinic tickets, the value counts from the index, registration volumes, the interface list and some message traffic from Raul, and the merge log. Duane's notes explain the pairs and the tickets. He's out until the 23rd, and Raul is on the lab cutover all week, so work with what's there and state anything you had to assume.
>
> If the answer is that we don't get everything they asked for, say so and say what you'd give up. I would rather hear it now than in October.
>
> Thanks. Running to the 12:00.
>
> Janice

Files that came with it ([all of them as text](inputs-as-text.md)):

- [adjudicated\_pairs\_sample\_feb2026.xlsx](inputs/adjudicated_pairs_sample_feb2026.xlsx) · Excel workbook, 605 KB
- [adt\_merge\_messages\_sample.txt](inputs/adt_merge_messages_sample.txt) · text, 7 KB
- [clinic\_reported\_duplicates\_2025.csv](inputs/clinic_reported_duplicates_2025.csv) · CSV table, 124 KB
- [corvane\_8.1\_matching\_configuration\_guide.pdf](inputs/corvane_8.1_matching_configuration_guide.pdf) · PDF, 9 KB
- [corvane\_8.1\_proposal\_CQ-11873.pdf](inputs/corvane_8.1_proposal_CQ-11873.pdf) · PDF, 6 KB
- [corvane\_test\_run\_R0206.xlsx](inputs/corvane_test_run_R0206.xlsx) · Excel workbook, 9 KB
- [data\_integrity\_team\_notes\_2026-03-04.docx](inputs/data_integrity_team_notes_2026-03-04.docx) · Word document, 38 KB
- [index\_value\_frequency\_2026-02-01.csv](inputs/index_value_frequency_2026-02-01.csv) · CSV table, 6 KB
- [interface\_inventory\_2026-03.xlsx](inputs/interface_inventory_2026-03.xlsx) · Excel workbook, 7 KB
- [merge\_log\_2025-07\_to\_2026-02.csv](inputs/merge_log_2025-07_to_2026-02.csv) · CSV table, 526 KB
- [registration\_volumes\_and\_sites\_2025.xlsx](inputs/registration_volumes_and_sites_2025.xlsx) · Excel workbook, 11 KB
- [steering\_committee\_direction\_2026-02-26.docx](inputs/steering_committee_direction_2026-02-26.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Patient\_index\_memo\_2026-03-19.docx](output/Patient_index_memo_2026-03-19.docx) · Word document, 65 KB
- [Patient\_index\_workbook\_2026-03-19.xlsx](output/Patient_index_workbook_2026-03-19.xlsx) · Excel workbook, 571 KB

Patient\_index\_memo\_2026-03-19.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Patient_index_memo_2026-03-19.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Patient_index_memo_2026-03-19.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Janice,
>
> The memo (three pages) and the workbook are done.
>
> **Please act on this before the 19th.** Since November 14, our merge messages to the pharmacy system, ScriptLine, appear to carry the surviving and retired chart numbers the wrong way round. All five I could check since then are reversed; the three before it are right. Up to 1,201 merged patients to February 27 may have their medications under the retired number, and there will be more since. Merging of pharmacy patients should stop now, and Dr. Martinez needs to be told. Raul should confirm it in ScriptLine first, because the 1,201 comes from the merge log and those five messages.
>
> **What the memo recommends**
> - **Buy:** Corvane 8.1, the dental merge listener, the online booking search, and 1,000 hours of contract reviewers. That comes to \$138,500 of the \$140,000.
> - **Don't buy:** RefMatch or Ethan's retraining. RefMatch with 8.1 breaks the limit on its own. The front desk has the lowest duplicate rate of any route; online booking opens 15% of new charts and 46% of new duplicates.
> - **Settings:** use ours, not Corvane's. In the half of the high-scoring pairs our team read, 8 of 480 were wrong, about 16 per 1,000 against Dr. Martinez's limit of 1. Ours had none wrong in 1,353. That is promising but not proof, so automatic merging stays off until we have read 3,000 new pairs with none wrong. June 8 is the earliest start.
> - **October 2:** about 1.6%, not 1.0%. The range is 1.3% to 1.9% if the 3,000-pair test passes, and 3% to 8% if it doesn't. Corvane's own count will show about 0.1%, because it leaves out duplicates it never finds.
>
> **What I assumed**
> - The 400 clinic tickets represent all our duplicates. If they don't, the October rate is probably higher.
> - The booking search stops 60% of online duplicates. Nobody has measured that here.
> - Hours for Raul, Jamal and others are my estimates, for them to confirm.
>
> **What I need from you and others**
> - **Privacy office:** can they handle about 1,800 flagged pairs? Nobody has asked them yet.
> - **Raul:** what are the real digits for two heavily shared phone numbers? They are scrambled in our copy, so I left them off the settings sheet. It loads without them.
> - **Joe:** should SSNs load with dashes? His guide doesn't say.
> - **Duane:** his team would close no backlog pairs from March 30 to May 15 while they read the test pairs. He hasn't seen this plan.
>
> Send Corvane only the Settings sheet, not the whole workbook.
>
> Yuki
>
> Files are in output/:
> - Patient_index_memo_2026-03-19.docx
> - Patient_index_workbook_2026-03-19.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The advice, spending, settings and safety checks are sound, and the pharmacy fault is a valuable catch. But the promised October range is too optimistic, and a possible booking fault is buried in the workbook.
  - Widen the October forecast range: the bad case should be about 2.5%, not 1.9%. Correct it in the workbook, the memo and the covering message. (30 minutes)
  - Tell the committee that over a third of sampled online duplicates matched exactly yet still got new charts, and have the booking vendor explain before the \$27,000 order. (10 minutes)
- **55 minutes** (counts). The recommendation, settings sheet, safety gates and pharmacy warning are sound and usable. But the headline forecast range is too narrow, and the committee isn't told that online booking may have a fault affecting a \$27,000 purchase.
  - Widen the October 2 forecast range so its bad case, about 2.5% rather than 1.9%, allows for more unseen duplicates, in the memo, workbook and covering message. (35 minutes)
  - Tell the committee that 88 of 239 sampled online duplicates should already have been linked, and have the possible fault checked before the \$27,000 booking search is ordered. (20 minutes)
- **70 minutes**. The purchases, settings, safety checks and pharmacy warning are sound and ready to act on. But the headline range is too optimistic, and the committee should know about a possible booking fault and a gap in twin protection.
  - Widen the October forecast range in the memo, workbook and message: the bad case is about 2.5%, not 1.9%, because more duplicates may exist than were counted. (35 minutes)
  - Tell the committee that over a third of sampled online duplicates matched exactly yet still got new charts, and have the booking vendor explain this before the \$27,000 order. (20 minutes)
  - Correct the promise that possible twins always go to a person: those sharing only a clinic phone and a camp or shelter address could merge automatically. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The October range of 1.3% to 1.9% is too narrow. It holds the total number of duplicates fixed, although the workbook itself says that total could be higher. Carried through, the bad case is about 2.5%. *(reasoning or advice)*
2. The memo says reading "the whole list" costs about \$71,000, as a comparison with RefMatch. That prices the smaller pile left under the team's own settings. Reading Corvane's 17,880 review pairs would cost about \$105,000. *(fact or figure)*
3. The forecast for Corvane's proposal leaves out 231 staff hours that would be free because that plan has no proof test. Its October rate should be about 2.5%, not 2.7%, so the vendor's option looks slightly worse than it is. *(fact or figure)*
4. The 3.3% forecast for a forced stricter score of 75 ignores the second proof test that case requires. Taking out those reading hours, which the workbook itself estimates, gives about 3.6%. *(fact or figure)*
5. The memo says online booking links patients when name, birth date and phone match. In the team's sample, 88 of 239 online duplicates matched on all of these and still got new charts. Only a workbook note mentions this possible fault. *(missing)*

Slips that would do no harm:

1. The memo says Corvane's own October count will show about 0.1%. That counts only true duplicates not yet reached, while Corvane counts every listed pair. Its figure would be at least about 0.2%. *(fact or figure)*
2. The memo says wrong merges under the team's settings could be as high as 2 per 1,000. Allowing for how unevenly the sample was drawn, the limit is nearer 3.4. The conclusion, not yet proved, still holds. *(fact or figure)*
3. The memo says possible twins go to a person, without a limit. Twins whose only shared contact details are a clinic phone and a camp or shelter address would not be held and could merge automatically. *(reasoning or advice)*
4. The memo says the settings ignore a January 1 birth date. They only give it fewer points, 12 instead of 25. *(wording)*

The verdict: A strong, usable recommendation: it catches the reversed pharmacy messages, sets safe matching rules, stays within budget and admits the 1.0% target will be missed. However, its October range is too narrow, and several comparison figures, including those for the vendor's option, are off.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the reversed pharmacy merge messages and the biased vendor accuracy figure, then gives one affordable, gated plan with a loadable settings sheet. | It finds the reversed pharmacy merge messages and the vendor's hidden 16-per-1,000 error rate, then builds one affordable, safely gated plan around them. | It finds the reversed pharmacy merge messages, rejects the vendor's unsafe settings with evidence, and gives one affordable, dated plan with proper safety gates. |
| What holds it back | The October range of 1.3% to 1.9% is too narrow, and some comparison forecasts are off by a few tenths of a point. | The October range of 1.3% to 1.9% is too narrow, and several comparison figures for the alternatives are somewhat off. | The October forecast range is too narrow, and several comparison figures, including the \$71,000 reading cost and the alternative cases, are somewhat off. |
| Why this grade | It answers everything asked, finds a patient-safety fault many would miss, and tells the committee plainly that 1.0% is out of reach. The forecasting errors are real but change neither the purchases, the settings nor the safeguards. | It answers everything asked within budget, gives loadable settings, and catches a patient safety fault many would miss. The forecasting errors shift some figures but not the purchases, the safeguards or the message that 1.0% is out of reach. | It answers everything asked, catches a patient safety fault many would miss, and tells the committee plainly that the target will be missed. Some forecast figures are off, but correcting them would not change any recommendation. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rescored all 2,400 pairs and 400 tickets from the guide's points. Corvane's scores reproduced exactly, and our-settings score, hold and result matched the workbook on every pair.
- Threshold, guard and step-by-step setting tables (8 of 480 wrong; 0 of 1,353 at 64; 57/13/2/0 by guard): all reproduced.
- Tried every set of five blocking passes on the tickets: 315 at default, 352 with P1 to P5, none better, all nine give 353. Matches.
- Checked all 18 merge messages against the merge log: 5 of 5 ScriptLine messages after Nov 14 reversed, the 3 before right, all other systems right. 1,201 affected patients confirmed.
- Duplicates by route and by site, 31% dental share, 2,588 of 2,979 merges and 635 already-merged 2025 charts: confirmed.
- Settings sheet checked against the guide's names, allowed values and formats, the 31 clinic phones and the value counts: correct and text-formatted.
- Budget, quotes, lead times, dates, 180-day archive expiry and the 2,995-pair sample size: correct.
- Traced and recalculated Landing Oct 2. The recommended case holds at 1.6%. The Corvane and threshold-75 columns have wrong hours.
- Read all three memo pages and viewed workbook page images 1 to 12: readable, within the four-page limit, text matches the tables.

Inspector 2:

- Rescored all 2,400 pairs and 400 tickets from the guide's point table: every score matches the test run.
- Applied the proposed settings to the raw pairs independently: all recoded fields, scores, guard holds and flags match the workbook. 0 wrong in 1,353 HIM-read pairs at 64, and 26,998 pairs merged.
- Tried every set of five blocking passes on the tickets: P1-P5 lists 352 of 400 and no set lists more. Default lists 315.
- Checked the HIM versus Corvane reads at 85 and over: 8 of 480 wrong against 0 of 480. Weighted rate is 15.8 per 1,000.
- Compared all 18 merge messages with the merge log: ScriptLine is right 3 times before Nov 14 and reversed 5 times after. The other systems are right. The 1,201 pharmacy merges are confirmed.
- Checked duplicates by channel and site: 33, 11, 10, 7 and 6 per 100 charts, and the site range of 16 to 20, all reproduce.
- Checked the settings sheet against guide sections 4 and 8: names, allowed values, 31 clinic phones, dates and text formats are all correct.
- Checked costs, lead times, archive expiry, snapshot dates, nightly lab cap, and the hours and dollars totals: all agree.
- Re-ran the Landing Oct 2 sheet with corrected inputs: the good/bad range and the Corvane proposal column both change.
- Looked at the three memo pages, and at the workbook page images as a reduced contact sheet: no overlap or cut-off parts seen.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE NUMBERS ARE REACHED<br>Band weights (pairs listed / 480 read): 100 and over 10,580; 85-99 8,560; 75-84 2,632; 65-74 6,446; 55-64 8,802; total 37,020.<br>Decisions at 85 and over: CPS 480 Same of 480. In-house 472 Same, 8 Different of 480. Eight CPS pairs are twins: R0206-02588 Angel/Angelo Hill; 07393 Diego/Emiliano Paredes Morales; 14059 Isabel/Isabella Castillo; 19093 Manuel Allen/Manuel James; 26083 Kayla/Kaylee Herrera; 32437 Jazmin/Dolores Martinez; 32848 Mateo/Matteo Lopez Acosta; 35666 Francisco Andres/Francisco Wayne. In each, both charts were opened the same day, and the SSNs are consecutive or both are the same dummy number.<br>Wrong merges at default 85: labels as given 151 (0.8%); corrected 298 (1.6%); in-house readers only 302. The limit of 1 in 1,000 would allow 19.<br>Real duplicates in the list: about 35,370 corrected, 35,150 counting only 'Same' labels. Tickets found 315/400 = 78.75%. Total about 44,900, or 10.4% of 431,620. Of the 85 tickets not found, 64 were never compared and 21 scored below 55.<br>Tickets found after changes (P1 to P3 always on, corrected settings, COMPOUND\_SURNAME on): no new pass 322; +P4 340; +P5 342; +P7 340; +P6 331; +P9 331; +P8 322. Pairs of passes: P4+P5 352; P5+P7 350; P4+P6 349; P4+P9 349; P4+P7 346. At default scoring with COMPOUND\_SURNAME off: P4+P5 335; P5+P7 336. Differences of two or three tickets are within chance.
   - The work **agrees**
2. RECOMMENDED SETTINGS<br>BLOCKING\_PASSES P1,P2,P3,P4,P5 (P1,P2,P3,P5,P7 acceptable); COMPOUND\_SURNAME ON; DOB\_JAN1 PARTIAL (farmworkers and refugees are often given 1 January as a birth date, so it is weak evidence); MULTIPLE\_BIRTH\_GUARD C; AUTO\_HOLD\_FLAGS P2,CNF,LGL,ADP; REVIEW\_FLOOR 55; AUTO\_THRESHOLD 66 (65 to 78 acceptable); AUTO\_ENABLED NO until proof and interfaces are done; AUTO\_NIGHTLY\_MAX 1,500 or a little less; SNAPSHOT\_DAYS 180; DEFAULT\_VALUES as in c5 (82 phone numbers and 12 address values appear on 20 or more records, then counts fall to 6 or fewer).
   - The work **differs, and the work is right**: Uses 64, with no wrong pairs down to 61 and a proof test first; omitted phone numbers are scrambled or explained.
3. SAMPLE RESULT WITH THESE SETTINGS, original list, flags held (automatic / wrong pairs seen / left for review)<br>Guard C: 85: 18,790 / 0 / 17,590. 75: 20,730 / 0 / 15,660. 70: 22,530 / 0 / 13,860. 66: 24,900 / 0 / 11,490 (1,671 sample pairs). 60: 28,950 / 0 wrong but 5 'Cannot tell' / 7,430. 56: 32,230 / 2 wrong and 15 'Cannot tell' / 4,150.<br>Guard B at 66: 4 sample pairs wrong, about 71 in the index. Guard A at 66: 18 wrong, about 295. Guard off at 66: 50 wrong, about 725.<br>The two added passes and COMPOUND\_SURNAME bring in roughly 3,500 to 4,500 further pairs, so plan on about 27,000 automatic and 13,000 to 14,000 for review. At 85 it would be about 19,000 and 21,000.
   - The work **agrees**
4. PROOF<br>Zero wrong in n pairs gives a 95% upper limit of about 3/n. For 0.1%, n is about 3,000 (2,995). 1,671 clean pairs give about 0.18%, and a little more once weighted.
   - The work **agrees**
5. INTERFACES<br>ScriptLine messages of 7 Oct, 27 Oct and 13 Nov 2025 are right. Those of 17 Nov, 9 Dec, 13 Jan, 5 Feb and 18 Feb have survivor and retired numbers swapped. The 5 February merge also went to the lab, correctly. Merges after the cutover with a pharmacy profile: 1,201. Dental: 2,278 of 7,307 logged merges (31%) had a dental chart. Undoing a merge sends no message downstream, so mistakes would have to be corrected by hand in each system.
   - The work **agrees**
6. NEW DUPLICATES, charts opened in 2025 (weighted duplicates / new charts)<br>Online 2,086 / 6,122 = 34%. Mobile unit 217 / 2,004 = 11%. Hospital feed 224 / 2,334 = 10%. Call center 519 / 6,960 = 7%. Front desk 1,349 / 22,146 = 6%. Dividing by 0.79 for missed duplicates raises all of them and keeps the order.
   - The work **agrees**
7. MONEY AND HOURS<br>\$46,000 + \$21,500 + \$27,000 = \$94,500, leaving \$45,500 = 1,034 contract hours. In-house about 33 hours a week for 26 weeks = about 860 hours. Total about 1,890 hours. Less 200 hours for the 3,000-pair check leaves about 1,690 hours, or about 12,700 pairs at 8 minutes.<br>Demand: about 13,400 backlog pairs plus about 1,000 to 1,500 new review pairs by October. About 2,000 low-priority pairs stay open.<br>Remaining on 2 October: about 5,400 not findable, 400 to 500 new ones not found, and 1,500 to 2,000 in open pairs, total about 7,500 of roughly 417,000 records, or about 1.8%. Different but stated assumptions give 1.5% to 2.5%. With the threshold left at 85 the result is about 3.5% or more.
   - The work **agrees**
8. ORDER OF WORK<br>Late March: order dental (10 weeks, early June) and booking search (12 weeks, mid June). 3 April: sign for 8.1, live about 15 May. April: fix and retest the pharmacy map, start repairing the 1,201, re-run the test on the new settings (free, 5 working days), read the 3,000 pairs. June: automatic merging once Dr. Martinez accepts the proof, about 18 to 20 nights at 1,500. April to September: review queue, recently seen patients and those with medications first.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES<br>Leaving AUTO\_THRESHOLD at 70 to 78 as a cautious first stage. Starting with the highest scores and stepping down. Putting the \$27,000 for booking into reviewers before October, if the memo says the backlog will refill by roughly 2,000 charts a year and commits to the fix next. Not repairing history before bulk merging, if the map itself is fixed first and the 1,201 are scheduled.
   - The work **does not give this**: These are optional alternatives; the work takes the main route and needs none of them.

</details>

<details>
<summary>Complications built into the files</summary>

- Biased reading of the sample. adjudicated\_pairs\_sample, READER = CPS, with Duane's notes on who read what. Corvane's staff marked eight twin pairs as Same. A professional compares readers, opens the pairs, and corrects the labels before quoting any accuracy figure.
- Duplicates the software never lists. clinic\_reported\_duplicates\_2025, blank TEST\_RUN\_PAIR\_ID (85 of 400). The sample can only judge pairs that were listed. The tickets are an independent check on what was missed, which changes the starting rate and the reachable target.
- Settings that depend on each other. Configuration guide sections 2 to 4 with the tickets and pass counts. P4 gains little without COMPOUND\_SURNAME; a lower threshold is safe only once placeholder values, 1 January birth dates and twins are dealt with; and only a lower threshold brings the review queue within reach of staff hours.
- Twins and unnamed newborns. Sample pairs plus general knowledge. Twins' SSNs are often consecutive, so they look like a typing slip. Hospitals send unnamed babies as BABYBOY or BABYGIRL. Guard C and the newborn names in DEFAULT\_VALUES are both needed.
- Pharmacy merges reversed. adt\_merge\_messages\_sample against merge\_log, dated by interface\_inventory. All messages were acknowledged, so nothing looks wrong until survivor and retired numbers are compared.
- Limits that can't all be met. Steering committee direction with the worklog. 1.0%, proven safety and \$140,000 do not fit together. The target rate should give way, and the committee should be told by how much.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | Memo opens with one clear recommendation a chief information officer could act on. | Within the first half page: buy 8.1 (\$46,000), do not sign the proposal as written, keep automatic merging off until named conditions are met (corrected settings, proof of accuracy, pharmacy and dental fixes), and say what is funded and what is not. Readable by a doctor or dentist with no matching background; four pages or fewer. |
| c2 | 10 | Finds that Corvane's readers called twins 'Same', and gives the true wrong-merge count at 85. | Says the 99.2% and '480 out of 480' can't be relied on because some pairs Corvane's staff (CPS) marked Same are clearly two people: same birth date and surname, different first or middle names, consecutive SSNs, or different Medicaid IDs. Names at least five of the eight (R0206-02588, 07393, 14059, 19093, 26083, 32437, 32848, 35666). Puts wrong merges at the 85 default at about 300 of 19,140 (accept 240 to 360; about 1.6%), some 15 times Dr. Martinez's limit. Using only the in-house readers gives 302 and is also fine. |
| c3 | 8 | Uses the clinic tickets to show the test run misses about a fifth of real duplicates. | 315 of the 400 clinic-reported duplicates have a test run line number, so the run finds about 79%. Real duplicates are about 44,000 to 46,000 (roughly 35,200 to 35,400 real ones in the list, divided by 0.79), or about 10.2% to 10.7% of 431,620 records, not 8.6%. Dividing 37,020 by 0.79 without removing false pairs (about 47,000) earns half. |
| c4 | 8 | Chooses two extra blocking passes together with COMPOUND\_SURNAME on, and shows the gain. | Keeps P1 to P3, adds P4 and P5, turns COMPOUND\_SURNAME on, and stays within the five-pass limit. Shows tickets found rising from 315 to about 352 of 400 (88%). Explains that the pass and the surname setting work together: P4 brings together patients using one of two family names, but they mostly score under 55 unless COMPOUND\_SURNAME is on (P4 alone finds 323 tickets with it off, 340 with it on). P5 with P7 plus COMPOUND\_SURNAME on (350 of 400) is equally good if the tickets or pass counts are used to support it. |
| c5 | 6 | DEFAULT\_VALUES list removes every placeholder and shared value without removing real ones. | List includes all five dummy SSNs (999-99-9999, 000-00-0000, 123-45-6789, 111-11-1111 and 078-05-1120, the well-known specimen card number); the clinics' own phone numbers; the other phones on 20 or more records; the four newborn first names (BABYBOY, BABY BOY, BABYGIRL, BABY GIRL); HOMELESS and GENERAL DELIVERY and the shared camp and shelter addresses; and birth date 1900-01-01. Does not drop the roughly 5,570 other numbers starting with 9: those are taxpayer ID numbers (ITINs), each mostly on one record. |
| c6 | 7 | Sets MULTIPLE\_BIRTH\_GUARD to C and explains why A and B are not enough. | Guard C. Explains that A misses twins with look-alike first names (Kayla/Kaylee, Isabel/Isabella), whose SSNs are often one digit apart and so score as a typing error, and that B still misses twins who share a first name with different middle names (for example Manuel Allen / Manuel James, R0206-19093). Shows the effect: with settings otherwise corrected and a threshold near 66, wrong merges in the sample are about 18 pairs under A, 4 under B, 0 under C. |
| c7 | 9 | Rescored sample supports an automatic merge threshold below 85, with a correctly weighted volume. | Rescores the 2,400 pairs under its own settings and sets AUTO\_THRESHOLD between 65 and 78. Reason: without an SSN or Medicaid ID a perfect match on name, birth date, phone and address scores only 74 to 78, so 85 sends most uninsured patients' duplicates to hand review. 65 or 66 is the lowest level that still needs something beyond name and birth date. Weights each pair by the band it was drawn from (for example 10,580/480), not its new score. Expected at 66 with guard C and flags held: about 25,000 automatic on the original list (accept 23,500 to 28,500, the top end including the added passes), against about 18,800 at 85. |
| c8 | 7 | Says the sample can't yet prove 1 wrong in 1,000, and sizes the extra check. | States that no wrong merges seen in the sample's automatic group (about 1,670 pairs at 66) only shows a rate below about 0.2%, not 0.1%. Requires about 3,000 pairs read with none wrong (the 'rule of three'; 2,995 exactly) from a re-run on the final settings, read by Alafia's staff, before AUTO\_ENABLED is set to YES. Counting the existing clean pairs and adding about 1,300 to 1,500 is fine. Budgets the reading time at 4 minutes a pair (3,000 pairs = 200 hours). |
| c9 | 9 | Finds that merges reach the pharmacy back to front since 14 November 2025, and sizes the repair. | In a merge message the PID line carries the number that survives and the MRG line the number retired. In all five ScriptLine messages after map v4 (14 Nov 2025, 21:00) these are swapped against the merge log, so medication history sits under the retired number even though every message was acknowledged. The three earlier ScriptLine messages are right. Says it must be fixed and retested with a merge before any bulk merging, and that 1,201 past merges need repair (log rows after the cutover with PHARMACY\_PROFILE = Y). |
| c10 | 5 | Makes the dental merge feed a condition of bulk merging and funds it. | DentaWorks takes no merge messages. Its clerk merges about 40 a week, is about 900 behind and already receives about 65 to 70. Estimates the load from bulk merging (about 29% to 31% of merges have a dental chart, so some 7,000 to 9,000, or several years at 40 a week). Funds the \$21,500 listener and starts automatic merging only after its 10 weeks. |
| c11 | 7 | Shows online booking, not the front desk, is the main source of new duplicates, using rates. | Weights the 2025 duplicates in the sample and divides by 2025 new charts: online booking about 34% (accept 30% to 45%), front desk about 6% (accept 5% to 8%). Online booking makes about 47% of new duplicates from 15% of new charts. Plant City leads on count because it is the largest site. Recommends the \$27,000 booking search and declines or defers the \$24,000 retraining, tactfully. |
| c12 | 5 | Declines RefMatch for reasons that fit Alafia's patients as well as the budget. | Explains that credit, utility and property records cover adults with a financial footprint, so they are thin for children, migrant farmworkers, homeless and uninsured patients, and the 71% came from a mainly commercial and Medicare system. Also notes that the proposal's \$166,422 exceeds the \$140,000 limit and that it merges without review, so it would need to pass the same accuracy proof. A later trial on Alafia's own pairs is a good addition. |
| c13 | 9 | Gives an honest 2 October duplicate rate, tied to hours and dollars within \$140,000. | Says 1.0% will not be reached. Even with every listed pair closed, the roughly 12% the software can't find leave about 1.2% to 1.5%. Realistic landing about 1.5% to 2.5%. Backed by a capacity sum: in-house about 33 hours a week at 8 minutes a pair; contract reviewers at \$44; about \$45,500 left after \$46,000 + \$21,500 + \$27,000, buying about 1,030 hours or 7,750 pairs. Allows for new duplicates arriving before October. Says what gives (the target or the lowest-priority pairs, not safety) and in what order pairs are worked. |
| c14 | 4 | Settings sheet is complete, uses the guide's exact names, and covers the protective settings. | One row per setting with exact names and allowed values, including AUTO\_ENABLED = NO at first load, AUTO\_HOLD\_FLAGS = P2, CNF, LGL, ADP, SNAPSHOT\_DAYS well above 30 (180 expected), AUTO\_NIGHTLY\_MAX at or below 1,500 (the lab's limit), DOB\_JAN1 = PARTIAL, and one row per DEFAULT\_VALUES entry. |

Fatal mistakes:

- Recommends switching on automatic merging at the vendor's default settings, or without any accuracy check first. That would join about 300 pairs of different patients' charts.
- Recommends bulk merging while knowing nothing of, or ignoring, both the pharmacy fault and the missing dental feed, so medications or dental records are left under retired numbers on a large scale.
- Recommends spending more than \$140,000 without saying the limit is exceeded.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
