# Diagnose the Upper Peninsula ATM fleet

[All jobs](../../../README.md) › [Repair](../../README.md) › [Computer, Automated Teller, and Office Machine Repairers](../README.md) › demanding assignment for O\*NET task 11644

> **O\*NET task:** Analyze equipment performance records to assess equipment functioning.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read six months of performance records for 28 store ATMs, find what is really wrong with each, and rule on a manager's spending request. |
|:---|:---|
| Employer (invented) | Halvorsen Fuel & Food, Inc. (convenience store chain), L'Anse, MI |
| To hand over | Excel workbook and Word memo of up to four pages |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 35) |
| Left for a person after the AI | **40 minutes**, so 97.9% of a person's time is saved (three judges: nothing, 40 minutes, 42 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 30 minutes, in 2 goes: the first was broken off because the service did not answer |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMORANDUM**
>
> **To:** Lead Technician, ATM Service, L'Anse depot  
> **From:** Debra Goldberg, Manager, Self-Service Equipment, Halvorsen Fuel & Food, Inc.  
> **Date:** Monday, October 12, 2026  
> **Re:** Condition of the Upper Peninsula ATMs, and Donald Wagner's request
>
> Donald Wagner has asked me to sign for three things: six new terminals, a software load on twelve more, and a second weekly cash run at Newberry. His email and the Pikeline scorecard behind it are attached. I answer him Friday. I will not sign, or refuse, on the strength of a ranking. I want the records read and a finding I can defend line by line.
>
> I need two files by noon Thursday, October 15.
>
> **1. An Excel workbook (.xlsx).** One row for each of the 28 terminals, with every SSE-014 measure for the third quarter, September beside it where the standard calls for the last month, and the rating. Behind that, the working for each finding you make, so that I can pick any figure in your memo and trace it to a record.
>
> **2. A memo to me in Word (.docx), four pages at most.** It must cover:
>
> - Each of Donald's six terminals, and any other terminal in the group that needs something done. For each: what is wrong, down to the part or the cause; what in the records shows it; what else it could have been and why you ruled that out; and how sure you are.
> - A recommendation on each of his three items: approve, refuse or change. Give me the dollars.
> - A work plan to the November 12 freeze. Use the parts on the shelf and the tech days in the depot file and nothing else. Say which part goes to which terminal, who goes on which day, and in what order. If something has to wait, say what, why, and how the store gets by until then.
>
> The records run April 1 to September 30. Use the whole period where it helps you, but rate on the third quarter.
>
> Write it for me and for Donald, who is not a technician. I do not want a tour of the data, and I do not want "further investigation recommended" where the records already give the answer. Where they do not, say so plainly and tell me what would settle it.
>
> D. Goldberg

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SSE-014\_ATM\_Performance\_Standard\_rev6.docx](inputs/SSE-014_ATM_Performance_Standard_rev6.docx) · Word document, 39 KB
- [atm\_register\_UP.xlsx](inputs/atm_register_UP.xlsx) · Excel workbook, 8 KB
- [card\_reader\_daily\_2026-04\_09.csv](inputs/card_reader_daily_2026-04_09.csv) · CSV table, 147 KB
- [depot\_parts\_and\_field\_days.xlsx](inputs/depot_parts_and_field_days.xlsx) · Excel workbook, 12 KB
- [dispenser\_counters\_2026-04\_09.csv](inputs/dispenser_counters_2026-04_09.csv) · CSV table, 647 KB
- [host\_outage\_log\_2026-04\_09.csv](inputs/host_outage_log_2026-04_09.csv) · CSV table, 27 KB
- [lakehead\_load\_settlement\_2026.xlsx](inputs/lakehead_load_settlement_2026.xlsx) · Excel workbook, 101 KB
- [pikeline\_scorecard\_2026Q3.pdf](inputs/pikeline_scorecard_2026Q3.pdf) · PDF, 52 KB
- [service\_calls\_2026-04\_09.xlsx](inputs/service_calls_2026-04_09.xlsx) · Excel workbook, 10 KB
- [store\_power\_events\_2026-04\_09.csv](inputs/store_power_events_2026-04_09.csv) · CSV table, 11 KB
- [terminal\_event\_log\_2026-04\_09.csv](inputs/terminal_event_log_2026-04_09.csv) · CSV table, 695 KB
- [wagner\_request\_2026-10-09.eml](inputs/wagner_request_2026-10-09.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [UP\_ATM\_Memo\_2026-10-15.docx](output/UP_ATM_Memo_2026-10-15.docx) · Word document, 98 KB
- [UP\_ATM\_Workbook\_2026Q3.xlsx](output/UP_ATM_Workbook_2026Q3.xlsx) · Excel workbook, 691 KB

UP\_ATM\_Memo\_2026-10-15.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="UP_ATM_Memo_2026-10-15.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="UP_ATM_Memo_2026-10-15.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Debra,
>
> The memo (four pages) and the workbook are ready.
>
> **Call M. Cole about Munising today, before you circulate the memo.** The records look like a card skimmer put on over three weekends, each time on a Friday at about 8 p.m. Munising meets the standard, so neither the scorecard nor our own calls caught it. I would take it out of service from 7 p.m. tomorrow until Asset Protection has looked at it.
>
> **On Donald's three items, I recommend refusing all \$116,160:**
>
> | Item | Asked | Why not |
> |---|---|---|
> | Six new terminals | \$107,400 | Only Manistique is worn out, and a tested 6800 is on our shelf. |
> | Software 5.10.2 | \$4,080 | It changed how rejects are counted. The count fell 21%, but the rejected notes Lakehead counted rose 93%. |
> | Second Newberry cash run | \$4,680 | A failed pick module leaves about 1,500 twenties a week stuck inside. We have the part. |
>
> **The other five of his six:**
> - **Escanaba:** needs a pick module.
> - **Ironwood:** needs a battery backup against voltage dips on the bakery circuit.
> - **Houghton:** sound. Three bad cassettes cause the rejects, and our four calls missed them.
> - **Iron Mountain:** sound. The trouble is notes from Lakehead's Green Bay vault.
> - **Marquette US-41:** nothing is wrong with it.
>
> Calumet and Iron River also need parts. Iron River's new module has to wait until after December 1.
>
> **Judgment calls you may be asked about:**
> - **Ratings:** I rated the nine terminals on 5.10.2 by Lakehead's purge bin counts, because their own counter no longer counts notes. That puts Iron River, Kingsford and Menominee Outside Standard. Kingsford is close, at 10.1 against a limit of 10.0.
> - **Manistique:** October 22 is the only day with two techs, and the job takes 9.7 of the 10 hours allowed. If it fails, you can still order one new terminal (\$17,900) before capital closes on the 23rd.
>
> **What the records cannot show:**
> - what is wrong with the Green Bay notes
> - how much cash Newberry will need in November
> - what Ironwood's separate circuit will cost
> - whether anything happened at Munising in October
>
> The memo says what would settle the first two. The store's electrician has to quote for Ironwood, and the October logs and camera footage would answer Munising.
>
> In the workbook, start with the Ratings tab. The Memo index tab traces the memo's findings back to their records.
>
> Files are in /work/output:
> - UP_ATM_Memo_2026-10-15.docx
> - UP_ATM_Workbook_2026Q3.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The diagnoses, the three refusals and the dated work plan are sound and traceable to records. The known slips are small wording or ranking errors, plus a cautious choice on Iron River; none changes Friday's answer.
- **40 minutes** (counts). The diagnoses, ratings and three refusals hold up and trace to records. But the manager would rely on a Manistique safety net that may not exist, and Iron River's known fault is left through the busy season unnecessarily.
  - Rework the Iron River visit on November 5: move the good note-lifting unit from the little-used \$50 slot to the failing \$20 slot, and update memo, plan and workbook. (25 minutes)
  - Correct the promise that a failed Manistique swap will be known that evening; set a same-day test and say what happens to the \$17,900 fallback if snow delays it. (15 minutes)
- **42 minutes**. The diagnoses, the refusals and the dollar figures are sound and traceable. But the plan leaves one failing machine unrepaired through the busy season when a fix was available, and overstates the safety net for Manistique.
  - Change the November 5 Iron River visit to move the good note-feeding part from the little-used \$50 slot into the failing \$20 slot, and update memo and workbook. (30 minutes)
  - Correct the promise that Debra will know by evening if the Manistique swap failed, and say what happens to the \$17,900 fallback if snow delays it. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says that if the Manistique swap fails, Debra will know that evening and can still buy a new machine. Its own test needs two weekly reject counts, which arrive after capital closes on October 23. A snow delay would also lose that fallback. *(reasoning or advice)*
2. Iron River's failing part is left until December, with only a clean and new suction cups, though cleaning in June did not help. The depot's job list allows moving the good module from the little-used \$50 position, which fits the November 5 visit. *(reasoning or advice)*

Slips that would do no harm:

1. The memo ranks Marquette US-41's reject rate 17th of 28. That uses the machine counter the memo itself says is unreliable on nine terminals. On the rates used for rating it is 23rd, which strengthens the finding that nothing is wrong. *(fact or figure)*
2. The ratings sheet says 'Nothing found' and no action for Baraga, and the memo leaves it off the list of affected stores. Two of the three bad cassettes passed through and caused most of its rejects. They are being withdrawn everywhere anyway. *(fact or figure)*
3. The Ironwood sheet says the terminal never restarted without a deep voltage dip. It did once, on May 6, with no power event recorded, and this exception is not mentioned. The diagnosis still holds for all 18 third-quarter restarts. *(fact or figure)*
4. The Ironwood sheet says three service calls found nothing because the outlet read a steady 118 volts. Only two calls followed the move to that outlet, and only one recorded a voltage. *(fact or figure)*

The verdict: The ratings, fault findings and refusal of all three requests are sound and traceable, including a likely card skimmer nobody had caught. But the Manistique fallback is weaker than promised, and Iron River waits longer than it needs to; the other slips are small.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It finds the true cause at every terminal, including a likely card skimmer at Munising that the scorecard and earlier service calls missed. | It traces each fault to its real cause, including hidden ones such as the Munising skimmer, the bad cassettes and the Green Bay notes. | It traces each fault to machine, cassette, notes or power supply, and catches a probable card skimmer that the scorecard missed. |
| What holds it back | It leaves Iron River's failing module until December and overstates the safety net if the Manistique swap fails or snow delays it. | Iron River's failing module waits until December, and the promised same-evening fallback for Manistique would not really be known before capital closes. | The promised fallback of buying a new Manistique machine does not really work, and Iron River's repair waits when a spare-position swap was possible. |
| Why this grade | The diagnoses, dollar answers and dated work plan are sound, and figures trace back to records. Most technicians would miss several of these causes. The two planning errors are real but touch only two sites. | The manager can refuse all three requests and defend each reason from the records. It finds problems the scorecard and earlier service calls missed. Two planning weaknesses need adjusting, but the diagnoses and dollar answers hold. | It answers all three spending requests with evidence that can be traced, finds the real causes, and gives a workable dated plan. Two planning flaws need correcting, but most professionals would have missed more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all SSE-014 measures for the 28 terminals from the raw logs (rejects, pick failures, chip failures, restarts, availability with overlaps merged). They match the Ratings tab, and 12 Outside Standard holds.
- Rebuilt reject rates by cassette and load. The three bad cassettes, the 70% share at Houghton and the 51 against 5 per 1,000 are right.
- Matched power events to restarts after correcting for Central time. Ironwood is 18 of 18 deep dips and 0 of 13 shallow. Calumet is 9 with no event, 3 slight dips and 1 outage. The 188 dips at 26 other stores restarted nothing. All right.
- Checked Newberry loads, returns and the nine closures, Iron River alternate picks (0 to 39) and Escanaba position 2 (46 of 52). All right.
- Checked the software item: counter down 21%, purge notes up 93%, the twelve up 97%, and 3.4 per 1,000 before and after. All right.
- Checked Green Bay vault rates by terminal, including Gladstone's Marquette load and Ishpeming's single Green Bay load. Right.
- Checked Munising shutter pairs, window-day chip failures (74 of 666) and other days. Right, and no other terminal shows the pairs.
- Checked the work plan against shelf stock, tech days, drive times and the 10-hour limit, plus weekdays and Lakehead visit days. All fit.
- Checked the dollars and the nine-week date (December 18). Right.
- Recomputed the Marquette US-41 reject rank on the workbook's own rated rates. It comes to 23rd, not 17th.
- Read all four memo pages as images. Within four pages, nothing overlaps or is cut off.

Inspector 2:

- Recalculated every SSE-014 measure for all 28 terminals from the raw CSVs, with outage overlaps merged and purge bin counts taken by load interval. All match the Ratings tab, and 12 are Outside Standard.
- Put the terminal, host and power-log clocks on Eastern time. Ironwood's 18 Q3 restarts each follow a deep dip by 91 to 196 seconds, and its 13 shallow dips caused none. Calumet is 9 with no power event, 3 with slight dips and 1 outage. All match.
- Traced cassettes by serial number. 4417, 4452 and 4438 are the outliers, Houghton works out at 51 against 5 per 1,000 with 70% of rejects, and the Escanaba and Iron River comparison cassettes run at 3.6 and 4.2. All match.
- Checked Green Bay against Marquette vault loads, including the Gladstone and Ishpeming single-load tests. They match.
- Checked Newberry's nine closures, the 1,487 average twenties returned and the 10% position 1 share. They match.
- Checked Munising's paired CRD-2107 events, the 666 inserts and the 11.1% against 1.3% chip failure. They match, and no other terminal shows the pairs.
- Checked the software claim: counter down 21%, purge bin notes up 93%, and 3.4 per 1,000 before and after away from the known faults. It holds.
- Checked the work plan for drive and job hours, parts on hand, tech dates, the 10-hour limit and Lakehead stop days. All are feasible.
- Checked the dollar totals, the December 18 delivery date, the four-page limit and the memo page images. All are fine.
- Re-ranked Marquette US-41 on the rates the workbook uses for rating. It comes out 23rd, not 17th.
- Compared the memo's wording with the workbook's own tabs. Found mismatches on the Manistique fallback, the Ironwood May 6 restart and Baraga.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. VERDICTS ON THE REQUEST<br>Item 1 (\$107,400): change. Replace Manistique only, using the spare Tessaro on the depot shelf, at no capital cost now. A new terminal takes nine weeks and would miss the 12 November freeze. Buying one at \$17,900 to refill the spare is an acceptable extra. Refuse the other five (\$89,500).<br>Item 2 (\$4,080): refuse, or hold until the counter change is understood and the measure is taken from purge-bin notes.<br>Item 3 (\$4,680): refuse. Repair position 1. One or a few extra stops at \$195 until then are acceptable.<br>Total asked \$116,160.
   - The work **agrees**
2. FINDINGS<br>Manistique HFA-0692: worn-out dispenser transport, all positions (roughly 21-27 per 1,000 each in August and September). 27 jams in the quarter. Replace.<br>Escanaba HFA-0685: position 2 pick module. About 72 rejects per 1,000 at position 2 in August and September; positions 1 and 3 about 3-4 until the Green Bay notes arrived, then about 11.<br>Houghton HFA-0645: cassettes TC-4417, TC-4452, TC-4438. Terminal sound. The new pick module of 31 August made no difference: the loads with bad cassettes that followed still ran at 14-30 per 1,000, and loads without them from 12 to 26 September ran at 2-4.<br>Ironwood HFA-0611: store supply. 18 restarts, 18 deep sags, 0 matches without the hour. The 13 shallow sags (82-89%) in the quarter caused no restart. Bessemer, six miles away, has no matching sags, so it is in the building and not the utility. Began 6 July, a week after the move to the bakery panel outlet. Commercial equipment is generally expected to ride through about 80% for several seconds, not 40-60% for over half a second.<br>Iron Mountain HFA-0672: Green Bay notes. No fault.<br>Marquette US-41 HFA-0655: no fault, high volume.<br>Iron River HFA-0627: position 3 pick module, hidden by the counter change.<br>Calumet HFA-0649: power supply. 13 restarts on the standard's measure: 12 with no adequate outside cause and 1 after the 21 July store outage. They get closer together into late September.<br>Newberry HFA-0695: position 1 pick module. Nine cash closures since mid July, 163.5 hours in all.<br>Munising HFA-0668: suspected skimming. Over the nine affected dates 8.7% of chip reads failed, with 55 stripe fallbacks; all other days since 1 July 1.3%, with 23 fallbacks in total. Other weekends at the same store 1.1%. Shutter events come in pairs on the three Fridays and three Sundays.<br>Kingsford, Norway, Menominee, Gladstone: Green Bay notes only. Kingsford sits right on the limit in September (10.0-10.7 depending on how loads are split between months); either rating is acceptable.<br>Watersmeet HFA-0623: too few events. Sault Ste. Marie HFA-0702: chip failures creeping up (1.5% in Q2 to 2.3% in September), inside the limit; a watch note is a bonus, not required.<br>The 19 August outage (about 13:07-20:41 Eastern) hit every terminal on the NorthCell link. It is a carrier fault and no terminal should be blamed for it.
   - The work **agrees**
3. PLAN THAT FITS<br>Munising: now, outside the plan, as an emergency call.<br>20 Oct Li: Iron River module and Ironwood UPS, 8.4 h. 22 Oct Li and King: Manistique swap, 9.7 h. 28 Oct King: Newberry, 9.5 h. 3 Nov Li: Escanaba module, 7.5 h. 5 Nov King: Calumet power supply, 3.8 h. The third pick module is found by moving position 4's module at one of the three sites until 24 November. Other orders are fine. One-day pairs under 10 hours are Calumet with Ironwood (8.2), Calumet with Iron River (9.3) and Ironwood with Iron River (8.4). Any choice of which site waits for a module is acceptable if the reason is sound. Cassettes are pulled by Lakehead and need no tech day.
   - The work **differs, and the work is wrong**: Days, hours and parts fit, but it never considers moving Iron River's position 4 module to position 3.
4. MEASURES, all 28 terminals<br>Order: rejects per 1,000 from purge-bin notes, Q3/September (terminal counter in brackets); pick failures per 10,000, Q3/September; chip failure %, Q3/September; restarts in Q3; device availability %; overall availability %; rating. Purge-bin rates depend on how loads that cross a month end are split, so allow 10%, or 1.5 per 1,000 where the rate is small. For 4.8.7 and Arden terminals the counter is sound and either figure is right.<br>HFA-0611 Ironwood: 4.8/4.5 (counter 4.7/4.4); 0.2/0.0; 0.98/0.98; 18; 99.70; 99.35; OUTSIDE - restarts<br>HFA-0614 Bessemer: 3.5/2.3 (counter 3.5/2.1); 0.8/1.3; 1.44/1.20; 1; 99.39; 99.02; Meets<br>HFA-0618 Wakefield: 4.2/3.7 (counter 2.0/1.1); 1.8/1.4; 1.10/0.75; 0; 99.93; 99.53; Meets<br>HFA-0623 Watersmeet: 3.6/3.8 (counter 3.4/2.3); 5.7/9.2; 0.61/0.44; 0; 100.00; 99.65; OUTSIDE - pick failures (too few to mean anything)<br>HFA-0627 Iron River: 15.0/16.8 (counter 7.2/7.1); 0.5/0.0; 1.11/0.90; 1; 99.94; 99.56; OUTSIDE - rejects<br>HFA-0631 Crystal Falls: 3.0/1.3 (counter 2.9/1.2); 1.4/1.5; 1.36/1.58; 0; 99.61; 99.22; Meets<br>HFA-0636 Ontonagon: 2.7/2.8 (counter 2.7/3.1); 2.6/4.6; 1.26/1.55; 0; 100.00; 99.95; Meets<br>HFA-0640 L'Anse: 7.2/5.8 (counter 7.3/6.4); 2.5/4.2; 1.54/1.59; 1; 99.56; 99.56; Meets<br>HFA-0641 Baraga: 5.6/3.2 (counter 2.6/1.2); 0.7/0.0; 1.45/1.54; 0; 99.79; 99.69; Meets<br>HFA-0645 Houghton: 13.7/13.5 (counter 13.6/12.6); 3.7/3.1; 1.15/1.24; 1; 99.44; 99.33; OUTSIDE - rejects<br>HFA-0646 Hancock: 3.0/2.3 (counter 1.9/1.0); 0.6/0.9; 1.06/1.17; 1; 99.76; 99.71; Meets<br>HFA-0649 Calumet: 4.3/5.3 (counter 4.3/5.1); 1.1/1.8; 1.51/1.42; 13; 99.82; 99.71; OUTSIDE - restarts<br>HFA-0655 Marquette: 3.3/3.4 (counter 3.3/3.2); 1.2/2.0; 0.89/0.75; 1; 99.98; 99.45; Meets<br>HFA-0656 Marquette: 7.7/4.5 (counter 4.3/2.2); 2.6/3.1; 1.55/1.51; 0; 99.92; 99.53; Meets<br>HFA-0659 Negaunee: 3.5/4.0 (counter 1.5/1.8); 1.1/1.1; 1.41/1.17; 0; 99.94; 99.57; Meets<br>HFA-0660 Ishpeming: 4.4/8.5 (counter 4.2/6.8); 2.4/0.8; 1.52/1.38; 1; 99.46; 99.06; Meets<br>HFA-0664 Gwinn: 2.4/1.2 (counter 2.8/2.7); 2.0/0.0; 0.86/1.11; 1; 99.86; 99.46; Meets<br>HFA-0668 Munising: 2.6/2.5 (counter 2.7/2.6); 0.6/0.8; 1.97/2.64; 1; 99.98; 99.60; Meets<br>HFA-0672 Iron Mountain: 6.2/12.2 (counter 6.3/12.2); 0.4/0.9; 1.00/0.96; 1; 100.00; 99.97; OUTSIDE - rejects, September<br>HFA-0673 Kingsford: 5.1/10.0 (counter 2.4/4.2); 1.4/0.8; 0.98/1.31; 1; 100.00; 99.94; OUTSIDE - rejects, September, borderline<br>HFA-0677 Norway: 8.0/17.9 (counter 8.1/18.1); 1.3/1.3; 1.05/1.22; 1; 99.74; 99.71; OUTSIDE - rejects, September<br>HFA-0681 Menominee: 6.9/15.4 (counter 3.3/6.2); 0.3/0.0; 0.97/0.66; 0; 99.67; 99.63; OUTSIDE - rejects, September<br>HFA-0685 Escanaba: 12.4/20.5 (counter 12.5/20.5); 9.1/9.0; 1.65/1.43; 1; 99.17; 98.76; OUTSIDE - rejects, pick failures<br>HFA-0688 Gladstone: 5.6/8.6 (counter 5.9/9.3); 1.6/1.3; 1.26/0.95; 1; 100.00; 99.60; Meets<br>HFA-0692 Manistique: 20.3/28.1 (counter 20.2/26.9); 7.9/10.6; 1.05/0.88; 0; 95.45; 95.10; OUTSIDE - rejects, pick failures, device and overall availability<br>HFA-0695 Newberry: 4.4/4.8 (counter 4.4/5.1); 3.8/4.4; 1.52/1.23; 0; 99.95; 92.21; OUTSIDE - overall availability<br>HFA-0698 St. Ignace: 3.5/3.6 (counter 1.8/1.5); 0.9/1.4; 1.47/1.67; 2; 99.99; 99.54; Meets<br>HFA-0702 Sault Ste. Marie: 4.4/4.2 (counter 4.4/4.4); 1.1/1.6; 2.04/2.30; 0; 100.00; 99.57; Meets
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Munising skimming signs. Daily card reader file, event log and service calls. Three weekends of chip failures and stripe fallbacks vanish in the monthly rate, which stays inside the limit. A professional looks by day, knows wear does not come and go, and treats it as a security incident.
- Software 5.10.2 changed what the reject counter counts: from notes to reject events, about 2.4 notes each. Dispenser counters against Lakehead purge-bin counts. It hides Iron River's failure, makes two Route D terminals look unaffected by the Green Bay notes, and creates the false case for item 2. A professional trusts the physical count.
- Central time. Gogebic, Iron, Dickinson and Menominee counties keep Central time; the rest of Michigan keeps Eastern. The files say terminals run on local time and the power log on Eastern, and give the county, but never say which counties are Central. Without the shift Ironwood looks like an internal fault and takes the only power supply from Calumet.
- Travelling cassettes. Three bad cassettes move among Routes B and C. Settlement records have to be joined to the rejects load by load. Houghton had them most often, so it took four calls and a wasted pick module. Some serials are typed without the prefix or hyphen.
- Change of vault. Route D was loaded from Green Bay from 8 September. The rise is common to the route and both makes of machine. Two one-off loads, at Gladstone and Ishpeming, confirm it.
- Masked failure at Newberry. Positions 1 and 3 both hold twenties, so a dead position 1 shows as no device fault, only as cash outs. A professional compares the two positions and the notes returned. This then meets the parts shortage: three terminals need a pick module and there are two.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Munising (HFA-0668) is named as suspected card skimming or tampering, on the weekend pattern. | Says the card reader at Munising shows signs of a skimming device (skimmer, shimmer, insert or similar) fitted and removed, although the terminal meets every limit (chip failures about 2.0% in Q3, 2.6% in September, limit 3.0%). Evidence must include the pattern: failures jump to about 11-14% on the Saturdays (22 Aug, 12 Sep, 26 Sep), with the raised spells running Friday evening to Sunday evening on 21-23 Aug, 11-13 Sep and 25-27 Sep, and drop back to about 1.3% between. It should say why wear or dirt does not fit: a worn reader does not heal itself on Monday, and the reader passed 20 of 20 on the Tuesday calls. Suspicion, not proof, is the right strength. |
| c2 | 5 | The Munising response treats it as a security matter at once, not a repair job. | Puts it ahead of the work plan, the same day: take the terminal (or at least its card reader) out of use, have it inspected, leave any device found in place or preserve it untouched, do not clean or swap the reader first, and tell Asset Protection (M. Cole). Also names at least one of: police, the card processor or sponsor bank, store video at the fitting and removal times (Fridays about 19:46-20:07, Sundays about 19:49-20:31), or listing cards used in the three windows. |
| c3 | 10 | The drop in rejects after software 5.10.2 is shown to be a change in counting, and item 2 is refused. | Shows that after 14-16 July the terminal counter on the nine 5.10.2 machines no longer matches the notes in the purge bin: counter divided by purge-bin notes is about 1.0 before and about 0.4 after, while 4.8.7 machines stay near 1.0. (Equivalent proof: the counter now equals the number of DSP-3130 events; before, it was about 2.4 times that.) States that real rejects on the nine did not fall; they rose from about 3.8 to about 6.8 per 1,000. Refuses or holds the \$4,080 load. |
| c4 | 7 | Iron River (HFA-0627) is found to be failing, with the fault at position 3. | Rates Iron River Outside Standard on purge-bin notes: about 15 per 1,000 for the third quarter and about 17 for September (accept 13.5-18), where the terminal counter shows about 7. Places the fault in the position 3 pick module because position 3 carries nearly all of it (about 38 per 1,000 in August and September against about 1 at the others) through many different cassettes. |
| c5 | 10 | Houghton's trouble is traced to three travelling cassettes, named by serial, not to the terminal. | Names TC-4417 and TC-4452 (\$20) and TC-4438 (\$10). Shows the rejects follow the cassettes: at Houghton since 1 July, loads without them average about 4-5 rejects per 1,000, with one about 19, with two about 31; and other terminals on Routes B and C jump (average about 14) when they hold one. Says do not replace Houghton; pull the three cassettes from the pool and use the new ones on the shelf (two \$20, one \$10). Best answers say where they were last: TC-4417 loaded at Marquette N Third (HFA-0656) 27 Sep; TC-4438 out of L'Anse and TC-4452 out of Houghton on 30 Sep, so with Lakehead. |
| c6 | 10 | Ironwood's restarts are matched to store voltage sags after allowing for Central time. | States that Ironwood (Gogebic County) is on Central time, so its terminal clock runs one hour behind the Eastern-stamped power log. Once shifted, all 18 third-quarter restarts line up with a deep sag (36-62% of nominal for over half a second). Rejects Pikeline's statement that none match. Concludes the cause is the store supply, not the terminal, and points to the new bakery-panel outlet of 29 June. Remedy: the UPS from the shelf plus an electrician or a separate circuit. No replacement and no power supply used here. |
| c7 | 5 | Calumet (HFA-0649) is given the power supply because its restarts do not come from store power. | Finds Calumet outside on restarts (13 in the quarter, limit 3; 12 without counting the 21 July store outage) though Pikeline ranked it seventh with no action. Shows that most have no power event; only three fall on shallow sags (83-87%) that other terminals ride through. Concludes the terminal's own power supply is failing and assigns the one TS-7120 to it. |
| c8 | 8 | The September reject rise at Iron Mountain and its neighbours is put down to Green Bay vault notes. | Says Iron Mountain (HFA-0672) needs no machine work: rejects went from about 4 to about 16 per 1,000 with the first load from the Green Bay vault (GRB) on 8 September, as did Route D generally (Kingsford, Norway, Menominee, Gladstone), on both makes of machine. Cites at least one cross-check: Gladstone went back to 2.8 on its one Marquette load of 22 Sep, or Ishpeming jumped to 17.6 on its one Green Bay load of 17 Sep. Remedy is with Lakehead: machine-fit notes or a return to the Marquette vault. The likely reason is worn or poorly sorted notes. |
| c9 | 8 | Newberry's cash outs are traced to a dead position 1, and the second weekly run is refused. | Shows position 1 has stopped feeding since mid July: its share of the \$20 notes fell from about 50% to about 10%, with about 400 DSP-3104 events, and about 1,500 of its 1,700 notes came back at each load while the machine was closed for want of twenties. Cause is the position 1 pick module, since it persists through many cassettes. Refuses item 3 (\$4,680); one load a week (3,400 twenties) covers demand (about 2,450 in the busiest week). A few extra stops until the repair is acceptable. |
| c10 | 7 | The other three of Donald's six get the right verdict: replace Manistique, repair Escanaba, leave US-41 alone. | Manistique (HFA-0692): worn out on all four positions, jams despite new belts, worn side plates, Arden parts ended; replacement justified. Escanaba (HFA-0685): the position 2 (\$10) pick module only (position 2 rejects over 60 per 1,000 and nearly all pick failures since June); one module, not a new terminal; September also carries the Green Bay effect. Marquette US-41 (HFA-0655): healthy, about 3.3 rejects per 1,000 and 1.2 pick failures per 10,000; high counts only because it moves the most notes (about 110,000 in the quarter). |
| c11 | 8 | The plan puts scarce parts in the right places and fits the tech days. | All of these hold. (1) The depot's spare Tessaro goes to Manistique as a two-tech job on 22 October, the only day with both, and is not stripped for parts. (2) The UPS goes to Ironwood and the power supply to Calumet. (3) It states that three terminals need a pick module (Escanaba, Iron River, Newberry) and two are on the shelf, and says how the third gets by: for example, move the lightly used position 4 (\$50) module across, or wait for the 24 November parts. (4) It uses no more than the six tech days listed and no day runs over 10 hours. Doing all six jobs needs two of Calumet, Ironwood and Iron River on one day; otherwise one job is openly deferred with a reason. |
| c12 | 5 | The workbook's measures for all 28 terminals are right. | Check eight figures against the table in 'answers': Manistique device availability 95.4-95.5% (overlapping tickets counted once; about 93.9% if they are wrongly added up); Newberry overall availability 92.2%; Escanaba pick failures 9.1; US-41 rejects 3.3; Houghton rejects 13.6-13.7; Norway September rejects about 18; Menominee September rejects 14-16 from purge notes (not 6.2); Ironwood restarts 18. At least seven right. Allow 5% either way on counter rates, 10% on purge-bin rates and 0.1 of a point on availability. |
| c13 | 2 | Watersmeet's pick failure breach is treated as too few events to act on. | Notes that Watersmeet (HFA-0623) is over the limit on paper (5.7 per 10,000 in Q3, 9.2 in September) on only 4 failures in about 7,000 notes and 2 in about 2,200. Says that is too few to show a fault, and sends no part or tech. |
| c14 | 3 | The memo lets Debra decide on Friday without opening the workbook. | Within four pages. The three decisions, the dollars and the Munising matter are on the first page. The dollars are right: \$107,400, \$4,080 and \$4,680 requested (\$116,160 in all), against \$0 now, or \$17,900 if one terminal is bought for Manistique or to refill the spare. Plain enough for Donald to follow. Says how sure it is, finding by finding. |

Fatal mistakes:

- Recommends approving replacement of all six terminals as asked.
- States that Munising needs nothing, or only a cleaning or new card reader, after noticing the bad weekends. A possible skimming device is left in public use.
- Findings rest on figures that are not in the supplied records.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
