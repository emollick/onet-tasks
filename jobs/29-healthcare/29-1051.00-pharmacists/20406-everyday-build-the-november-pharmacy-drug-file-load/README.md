# Build the November pharmacy drug file load

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Pharmacists](../README.md) › everyday assignment for O\*NET task 20406

> **O\*NET task:** Update or troubleshoot pharmacy information databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn P&T decisions, new product codes and open help-desk tickets into a finished load workbook that updates a psychiatric hospital's drug database. |
|:---|:---|
| Employer (invented) | Neponset Hill Hospital (freestanding psychiatric hospital), Boston, MA |
| To hand over | Excel workbook on the hospital's load template (five load tabs and a tickets tab) |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ingrid Watson <iwatson@neponsethillhospital.org>  
> **To:** Nathan Hanson <nhanson@neponsethillhospital.org>  
> **Date:** Thursday, November 19, 2026, 9:12 AM  
> **Subject:** November drug file load
>
> Hi Nathan,
>
> P&T went well yesterday, everything passed! So it's drug file time again. Could you build the November load file? Karen Turner in IT is putting it in first thing Tuesday, the 24th, so she needs it from you by noon Monday.
>
> It's the usual three things in one load:
>
> - everything P&T approved yesterday (Rebecca's write-up is attached)
> - the new NDCs from Reggie's buy list. The new drugs are on there too, with their NDCs and charge numbers. Oh, and five of our regulars are changing makers
> - the open drug file tickets. There are eight. Carl has been very patient about the scanning ones, so let's get those closed if we can. If one turns out not to be a drug file problem, just say who needs to pick it up. Cabinet pockets and packaging go to Patrick Park.
>
> Please fill in Karen's blank template and send it back as one Excel file, DrugFile_Load_2026-11-24.xlsx, with the tickets tab filled in too. She loads exactly what is in it, so it has to be the finished file, all rows, not a draft for her to complete. Her export from this morning is attached, and the build standard, since I know none of us has the codes memorized.
>
> You word the restriction text, nurse notes and order sentences. I trust you on those, and P&T doesn't need to see them again. Just remember the prescribers only see what fits on the line.
>
> I'm at the Joint Commission prep thing most of today and then off until Monday. Thank you! I owe you a coffee.
>
> Ingrid
>
> Attached:
> - PT_Actions_2026-11-18.docx
> - Reggie_buy_list_Nov.xlsx
> - Open_DrugFile_Tickets.xlsx
> - DrugFile_Export_2026-11-19.xlsx
> - DrugFile_Load_Template.xlsx
> - DrugFile_Build_Standard_v4.2.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DrugFile\_Build\_Standard\_v4.2.pdf](inputs/DrugFile_Build_Standard_v4.2.pdf) · PDF, 11 KB
- [DrugFile\_Export\_2026-11-19.xlsx](inputs/DrugFile_Export_2026-11-19.xlsx) · Excel workbook, 79 KB
- [DrugFile\_Load\_Template.xlsx](inputs/DrugFile_Load_Template.xlsx) · Excel workbook, 13 KB
- [Open\_DrugFile\_Tickets.xlsx](inputs/Open_DrugFile_Tickets.xlsx) · Excel workbook, 7 KB
- [PT\_Actions\_2026-11-18.docx](inputs/PT_Actions_2026-11-18.docx) · Word document, 38 KB
- [Reggie\_buy\_list\_Nov.xlsx](inputs/Reggie_buy_list_Nov.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DrugFile\_Load\_2026-11-24.xlsx](output/DrugFile_Load_2026-11-24.xlsx) · Excel workbook, 21 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Ingrid,
>
> The November load file is finished, with all 127 load rows and the tickets tab filled in. It can go to Karen as is. I ran the rows against this morning's export, and nothing active points to a retired item.
>
> **Tickets:** seven of the eight close with the load, including three of Carl's four scanning and cabinet tickets. The other is DF-1190, the buPROPion XL that scanned as the wrong drug. The scanner was right: the bar code is buPROPion **SR** 150, so SR packets were in the 2E XL pocket. That goes to Patrick Park, and he should check the pocket today, not after the load.
>
> **Choices I made**
> - **Cobenfy** is timed at 0630 and 1630. Those are the only twice-daily times that keep it away from meals.
> - **Lofexidine** is every 6 hours, because our QID times are only 4 hours apart. The default is 7 days, then 2 days at each step down, 11 days in all. The hard limits are the label maximums, 0.72 mg a dose and 2.88 mg a day.
> - **Clonidine** is still prechecked in the opioid withdrawal set. A prescriber who picks lofexidine has to uncheck it, and the order line says "No clonidine."
> - **Sublocade 300 mg** stops after two doses by default. Continuing 300 mg is a separate order choice.
> - **Zolpidem 5 mg** also had a "2 x 5 mg" order choice. I turned it off, since 5 mg is now the most we give.
> - **Bowel set:** the docusate liquid line is dropped so PEG isn't listed twice.
> - **Divalproex:** the two 250 mg tablets had the same naming problem as the 500s, so I fixed all four.
> - **Ziprasidone capsules:** I added "Give with a full meal (500 kcal or more)" along with the new times.
>
> **Before or after Tuesday**
> - **Reggie and Patrick:** please keep the new sertraline, gabapentin, quetiapine and metformin out of the cabinets until the load is in. They won't scan before then.
> - **Rebecca:** her November 16 check covered only the removed products. Someone should look for active orders for zolpidem 10 mg as two 5s, IV haloperidol, and ziprasidone at 0900 and 2100.
> - **Reggie:** which maker of trazodone 50 mg are we buying now? I kept Ostrander as primary and moved Penhallow over as secondary. Both will scan either way.
> - **Next load:** the four old makers stay active while their stock lasts, about 4 to 6 weeks, then need to be turned off.
>
> The file is `output/DrugFile_Load_2026-11-24.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I applied every row to the current drug file. All committee decisions, new package codes and eight tickets are handled correctly, nothing is left pointing to a removed drug, and all wording fits the limits. IT can load it.
- **Nothing** (counts). I ran the file against the current drug list. Every approval, maker change and ticket is handled, codes and limits match the rules, and no order points to a removed drug. IT can load it as it stands.
- **Nothing**. Every committee decision, new product code, maker change and ticket is in the file. Applied to the current drug list, the rows leave no broken links, duplicates or overlong text, so IT can load it as it stands.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The load file is complete and ready to use: every committee decision, new package number and ticket is built correctly and follows the hospital's build rules. The one ticket that is not a drug file problem goes to the right person. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every approved action, maker change and ticket is built correctly, including easily missed follow-ons such as the 10 mg sentence on the zolpidem 5 mg tablet. | Every approval, maker change and ticket becomes correct, loadable rows, with all linked order sets, sentences, limits and bar codes left consistent. | Every row loads cleanly against the export, catching hidden items such as the 10 mg order sentence sitting on the 5 mg zolpidem tablet. |
| What holds it back | It gives no short note of judgment calls, such as the 40 mg citalopram default now alerting for patients over 60. | Small judgment calls, such as the two-dose Sublocade duration and the lofexidine six-hour timing, are not explained anywhere to Ingrid. | It does not flag that lofexidine now sits beside prechecked clonidine in the withdrawal set, though the two must not be given together. |
| Why this grade | I applied the file to the current export: no broken links, duplicate primaries, orphaned rows or overlong text. It can be loaded as is. Most experienced pharmacists would miss at least one linked row in a job this intricate. | I applied the file to the current export and nothing broke: no orphaned orders, duplicate primaries or overlong text. It catches traps many would miss, such as the second zolpidem 10 mg sentence, and is ready to load. | I applied the load to the current drug file and found no broken links, missing limits or overlong text. All committee actions, maker changes and eight tickets are handled correctly; most professionals would miss at least one. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every committee decision, new drug, maker change and ticket is in the file. Applied to the current drug file, the rows leave no broken links, missing orders or wrong limits. The one non-file ticket goes to Patrick Park.
- **Nothing** (counts). Every committee decision, new product, maker change and ticket is in the file correctly. Checked against the current drug file, nothing active points to a retired item, and the hospital's build rules are followed. Karen can load it.
- **Nothing**. I applied every row to the current drug file. All approved changes, new package codes and tickets are covered, nothing active points to a retired item, and text fits the limits. It can be loaded as it stands.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The load file is complete and ready to use: every committee decision, new product code and ticket is handled correctly, and nothing active points to a retired drug. The covering message clearly flags what staff must do around the load. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 127 rows load cleanly against the export, including hidden follow-ons such as the zolpidem "2 x 5 mg" order and the haloperidol IV sentence. | All 127 rows apply cleanly to the export, with no broken links, and it catches traps such as the leftover zolpidem 10 mg order choice. | All 127 rows apply cleanly to the current drug file, catching hidden traps such as the two-tablet zolpidem order and the duplicate trazodone item. |
| What holds it back | The cover message is dense, and a few matters, such as the trazodone maker and active-order checks, are left for others to settle. | The covering message is dense, and a few safety follow-ups, such as checking active orders, are left without a firm owner. | The cover message is dense, and the choice to leave clonidine prechecked beside lofexidine relies on prescribers remembering to uncheck it. |
| Why this grade | I applied the file to the current drug list and found no broken links, duplicate defaults or overlong text. It catches traps most busy pharmacists would miss and correctly sends the one non-file ticket to Patrick. | I applied the file to the hospital's current drug list and everything fitted: committee decisions, bar codes, dose limits and ticket fixes. It also spots hidden problems and warns staff about them. Most pharmacists would miss at least one. | I applied the file to the current export and found no broken links, missing defaults or wrong limits. It covers every committee action, maker change and ticket, and warns about active orders and stock timing. Most pharmacists would miss something. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Applied all 127 load rows (27 ITEM, 30 NDC\_LINK, 29 ORDER\_SENT, 9 ORDER\_SET, 32 DOSE\_LIMIT) to the 11/19 export with code: every CHG and INA key exists and was active, and no ADD key collides. Row count matches the message.
- Checked the file as it would stand after the load: no active sentence, limit, NDC or order set line points to an inactive item, and every set sentence belongs to its item.
- Every active item has exactly one default sentence and one primary NDC. Age bands have no gaps or overlaps.
- New IDs run in order from the export maximums (103366 on, S2522 on, L5311 on).
- Converted every printed NDC to 5-4-2: all match NDC11. NDCs, makers, CDM numbers, unit-dose source and cabinet flags agree with Reggie's list.
- Checked P&T additions: strengths, classes, schedules, REMS, high-alert flags, restrictions, titration and taper steps, and limits (Cobenfy zero limit at 65 and over, Sublocade HARD 300 mg, lofexidine HARD 0.72/2.88 mg). All agree with the minutes and labels.
- Checked removals: docusate, all four thioridazine strengths and zolpidem 10 mg are off with all their sentences, limits and NDC links, and the order sets are swapped correctly. The second PEG line in BOWEL is dropped.
- Checked changes: clozapine REMS off on all four items, citalopram split at 60/61 on three strengths, buprenorphine limits at 32 mg on six items, haloperidol lactate IM only with the DELIR IV line off. All correct.
- Checked the five maker changes: olanzapine ODT old NDC turned off, the other four kept active as non-primary, and package descriptions match the buy list.
- Traced all eight tickets to the export, including both scanned bar codes. Causes, fixes and cited load row numbers are correct, and DF-1190 rightly goes to Patrick Park.
- Measured text lengths: display names 64 or under, restriction text and nurse notes 80 or under, instructions 60 or under. Tab and column names match the template, and NDC and CDM values are text.
- Checked the message's claims and follow-up items against the files: all hold.

Inspector 2:

- Applied all 127 load rows to the Nov 19 export in code (27 ITEM, 30 NDC\_LINK, 29 ORDER\_SENT, 9 ORDER\_SET, 32 DOSE\_LIMIT): every ADD key was new, every CHG and INA key existed, and there were no duplicate keys. The count matches the message.
- Checked the file after the load: each active item has one default sentence and one primary NDC, and the age bands run 18 to 120 with no gaps or overlaps. Nothing active points to an inactive item or sentence, and every order set sentence belongs to its item.
- Checked new ID numbering: items start at 103366, sentences at S2522 and limits at L5311, each one above the export's highest number.
- Converted every new package NDC to 11 digits by hand and checked NDC, maker, pack, CDM number, cabinet flag and unit-dose source against Reggie's buy list: all match.
- Checked field rules: restriction and nurse text is at most 80 characters, instructions at most 60, display names at most 64. Class, schedule, REMS, high-alert, hazard and storage codes are right. NDC and CDM numbers are stored as text, and the headers match the template.
- Compared all 11 P&T actions with the rows: Cobenfy titration and 65+ alert, Caplyta, Sublocade HARD 300 mg, and lofexidine 0.72/2.88 mg HARD with its taper and set line 25. PEG swaps, removals, clozapine REMS, citalopram 60/61 split, buprenorphine 32 mg and haloperidol IM only are also correct.
- Checked frequencies against unit meal times: BIDAC fits Cobenfy, BIDWM fits ziprasidone and Q6H fits lofexidine's 5 to 6 hour gap.
- Checked the five maker changes: the Brightwell olanzapine ODT link is turned off because stock is gone, and the other four old makers are set to N but stay active.
- Traced all eight tickets to their causes in the export and decoded the three bar codes. The causes, fixes and cited load row numbers are right, and DF-1190 goes to Patrick Park and stays open.
- Checked the message's claims on ticket counts, the 11-day lofexidine course, the zolpidem 2 x 5 mg order and the trazodone makers: all agree with the file.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. All P&T actions, buy-list changes and all eight tickets are carried in with correct keys, IDs, limits and set lines. The file is complete, internally consistent and ready for IT to load as it stands.
- **Muse Ember (Meta): nothing**. The 127 load rows and tickets tab match the P&T actions, buy list, export and build standard, and the message correctly flags the non-file follow-ups. It can go to Karen as it stands.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. New items: nine, ITEM\_ID 103366 to 103374 (highest existing is 103365): Cobenfy x3, Caplyta x2, Sublocade x2, lofexidine, PEG 3350. Cobenfy, Caplyta and Sublocade are FR. Sublocade is Schedule 3, REMS Y, HIGH\_ALERT Y, RF, ADC N, SC only. Lofexidine, Cobenfy and Caplyta are CS 6; PEG is 0. Only Caplyta 42 mg, lofexidine and PEG are ADC Y. UD\_SOURCE is R for Cobenfy and lofexidine, M for the rest.
   - The work **agrees**
2. NDC11 conversions: Cobenfy 00003505060, 00003510060, 00003512560; Caplyta 72060014230 (42 mg), 72060012130 (21 mg); Sublocade 12496010001, 12496030001; lofexidine 70618073396; PEG 71904021714; new makers: olanzapine ODT 10 mg 71904066430, sertraline 50 mg 00627411801, gabapentin 300 mg 63817300705, quetiapine 100 mg 00489770261, metformin 500 mg 68133115001. For the four items still being used up, the old primary NDC becomes PRIMARY N and stays active; the old Brightwell olanzapine NDC 68133441005 is inactivated because its stock is gone.
   - The work **agrees**
3. Dose limits: Cobenfy 1 cap single and 2 caps daily, with 125/30 split at 18-64 and 65-120 (0/0); Caplyta 42/42 mg; Sublocade 300 mg HARD; lofexidine 0.72 mg single and 2.88 mg daily HARD (label maximum); PEG 17 g and 34 g; citalopram x3 existing band cut to age 60 and a new 61-120 band at 20 mg; all six SL buprenorphine items 32/32 mg; zolpidem 5 mg tablet 5/5 mg; lamotrigine 100 mg corrected from 20/40 to 200/400 mg to match the 25 mg and 200 mg tablets.
   - The work **agrees**
4. Order sentence timing: Cobenfy BIDAC (0630/1630 is at least 1 h before meals; BID at 0900/2100 is only 1 h after breakfast); lofexidine 0.54 mg Q6H (QID leaves only 4 h between doses) with 0.36 mg and 0.18 mg step-down sentences; Sublocade Q28D; Caplyta DAILY; PEG DAILY, DAILY PRN and BID. Ziprasidone capsule sentences S2013, S2032, S2052 and S2504 change from BID to BIDWM.
   - The work **agrees**
5. Items turned off: eight: docusate 101196 and 101016, thioridazine 101353, 102141, 102511 and 103131, zolpidem 10 mg 101840, duplicate trazodone 103365, each with its sentences and limits. Their NDC links are inactivated too, except the duplicate trazodone NDC 63817552101, which moves to 101658. Sentence S2064 (10 mg as 2 x 5 mg on the zolpidem 5 mg item) and haloperidol IV sentence S2221 are also turned off.
   - The work **agrees**
6. Order sets, nine rows: ADMPRN 50 to trazodone 101658/S2276, ADMPRN 70 and OPIWD 80 to zolpidem 5 mg 100446/S2061, ADMPRN 80 to PEG PRN, CLOZ 20 and BOWEL 10 to PEG daily, BOWEL 20 off (second PEG), DELIR 20 off (haloperidol IV), and a new lofexidine line between OPIWD 20 and 30, not prechecked.
   - The work **agrees**
7. Item changes: clozapine x4 (100771, 100926, 102479, 103218) REMS to N with a nurse note that keeps the ANC check and drops enrollment; haloperidol lactate injection 101326 ROUTES to IM with the IV telemetry note removed; lorazepam injection 100693 CS\_SCHED from 6 to 4; divalproex 101071 and 102339 named ER, 101107 and 102884 named DR.
   - The work **agrees**
8. Tickets: seven of eight close with the load. DF-1188: NDC 70618041210 (benztropine 1 mg) moves from the 2 mg item 102616 to the 1 mg item 100734. DF-1190 is not a drug file error: barcode 00371904385617 decodes to NDC 71904-385-61, correctly linked to buPROPion SR 150 mg, so SR packets were in the XL pocket; it goes to Patrick Park to check the pocket and stays CLOSE N.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
