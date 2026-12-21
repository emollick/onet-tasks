# Decide and answer 24 parking contests

[All jobs](../../../README.md) › [Protective service](../../README.md) › [Parking Enforcement Workers](../README.md) › demanding assignment for O\*NET task 7944

> **O\*NET task:** Investigate and answer complaints regarding contested parking citations, determining their validity and routing them appropriately.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review 24 contested parking citations against the records, decide or route each one, write every reply, and brief the manager on what needs action. |
|:---|:---|
| Employer (invented) | Lone Mesa Parking Services, McAllen field office, McAllen, TX |
| To hand over | Excel decision sheet, Word file of 24 reply letters, and a Word memo of up to two pages |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **25 minutes**, so 97.7% of a person's time is saved (three judges: 25 minutes, 25 minutes, 30 minutes) |
| Judges from other companies say | GPT-6.1 Terra: 43 minutes; DeepSeek V4.1 Flash: 45 minutes |
| Mistakes that matter | **3** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Contest desk, McAllen field office  
> **From:** Reggie Hicks  
> **Left:** Friday, September 18, 2026
>
> This is the handover. I start at the San Antonio office Monday, so the contest desk is yours from Monday, September 21. There are 24 open contests, 16 on Old Depot citations (the City contract) and 8 on Bougainvillea Medical Center notices. Nobody has had an answer yet.
>
> Each one needs a decision, or needs to go to whoever does decide it, and every person gets a written reply. Delia Pierce signs the replies and sends them on to the City and the hospital for their files.
>
> What to hand over, all to Delia:
>
> 1. **decisions.xlsx**. One row per contest: contest number, citation number, outcome, amount owed if any, the reason, which records you relied on, and who it goes to if it isn't ours. Put your badge, 318, in the reviewer column. Add another sheet if you need to list citations.
> 2. **replies.docx**. One reply per contest, each on its own page, ready for Delia to sign. Start each with «Name». The mail merge puts the name and address in. Replies go out Thursday, September 24, post and email together, so date them the 24th.
> 3. **memo.docx**. Two pages at most, to Delia. Tell her how the 24 came out and what she needs to take up with the City, the hospital or anyone else. She will read this first and may not open the rest until she has to.
>
> What I'm leaving you:
>
> - contest_log.xlsx: the open list. The last column is where I was leaning. I hadn't pulled records on most of them, so change whatever you like.
> - contest_packet.pdf: what people sent in, with their attachments
> - officer_evidence.pdf: the officer's sheet and photos for each one
> - citation_register.xlsx: everything we issued August 24 to September 18
> - payment_sessions.csv and pay_station_events.csv: same dates
> - work_orders.xlsx: signs, pay stations and BMC facilities
> - old_depot_contest_rules.pdf and bmc_parking_rules.pdf
> - routing_and_authority.docx: who decides what
> - pay_station_D3_reply.eml and lot_E_closure_notice.eml: two emails you'll want
>
> Delia would like it all by end of day Tuesday so she has Wednesday to read.
>
> Thanks for taking this on.
>
> Reggie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [bmc\_parking\_rules.pdf](inputs/bmc_parking_rules.pdf) · PDF, 49 KB
- [citation\_register.xlsx](inputs/citation_register.xlsx) · Excel workbook, 47 KB
- [contest\_log.xlsx](inputs/contest_log.xlsx) · Excel workbook, 7 KB
- [contest\_packet.pdf](inputs/contest_packet.pdf) · PDF, 615 KB
- [lot\_E\_closure\_notice.eml](inputs/lot_E_closure_notice.eml) · email, 1 KB
- [officer\_evidence.pdf](inputs/officer_evidence.pdf) · PDF, 1.9 MB
- [old\_depot\_contest\_rules.pdf](inputs/old_depot_contest_rules.pdf) · PDF, 51 KB
- [pay\_station\_D3\_reply.eml](inputs/pay_station_D3_reply.eml) · email, 1 KB
- [pay\_station\_events.csv](inputs/pay_station_events.csv) · CSV table, 61 KB
- [payment\_sessions.csv](inputs/payment_sessions.csv) · CSV table, 855 KB
- [routing\_and\_authority.docx](inputs/routing_and_authority.docx) · Word document, 37 KB
- [work\_orders.xlsx](inputs/work_orders.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [decisions.xlsx](output/decisions.xlsx) · Excel workbook, 22 KB
- [memo.docx](output/memo.docx) · Word document, 39 KB
- [replies.docx](output/replies.docx) · Word document, 44 KB

memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo.docx, page 1" width="300"></a>

replies.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="replies.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Delia, all 24 contests are done: `decisions.xlsx`, `replies.docx` (24 letters for you to sign, dated September 24) and a two-page `memo.docx`. Please start with the memo.
>
> **Two phone calls can't wait for the letters.** The numbers were taken out of my copy, so someone with the file needs to call. What to say is on the "Phone calls" sheet in `decisions.xlsx`.
> - **26-0879, towed van, by end of Tuesday, September 22.** The driver thinks the time to ask a judge for a tow hearing has run out. By my count Tuesday is the last safe day.
> - **26-0872, S-00932, by Wednesday, September 23.** This one is in Municipal Court, which expects an answer by September 24. We can't cancel it, and she is waiting on us.
>
> **How they came out**
>
> | Outcome | Contests |
> |---|---|
> | Cancelled | 9 |
> | Reduced to \$10 | 1 |
> | Upheld | 8 |
> | Closed as late | 1 |
> | Someone else decides | 5 |
>
> Twelve differ from where Reggie was leaning. I wrote the citation in 26-0882, so I gave no view and it goes to Jorge Andrews.
>
> **The same problems reach 24 tickets nobody contested.** The City and the hospital need written notice by Monday, September 28; both lists are in `decisions.xlsx`.
> - **City, 19 citations:** we posted the wrong zone number in Lot C, and pay station D3 stopped taking cards on September 12. I recommend refunding \$345 and clearing \$270.
> - **Hospital, 5 notices:** staff were cited on Level 4 while Lot E was closed. I recommend returning \$150 and stopping \$100 more.
>
> **Before you sign**
> - The replies say we are asking the City and the hospital to hold charges, and that Jorge has two of the files. Please do both by Wednesday so that is true when they go out.
> - The state-law points, including the tow deadline, are from general knowledge. We have no copy of the statutes here.
> - One placard number turns up on two cars the same morning (26-0874 and 26-0875). Neither reply mentions it; the memo covers who should be told.
> - The replies give amounts and due dates but not how to pay, because I had no payment instructions.
> - The reply to 26-0888 is in Spanish, as the driver asked. An English version is in `decisions.xlsx`.
>
> I dated the memo Monday, September 21, and counted the September 28 deadline from that day.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 3 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 24 contests are decided or sent to the right person. The letters match the records and rules, and the memo flags the urgent calls. The lists of uncontested tickets matched the register when checked. Delia can sign and send.
- **Nothing** (counts). All 24 decisions match the records and rules, the extra citation lists and totals check out, and the letters are ready to sign. The memo puts urgent calls first and openly flags what it could not confirm.
- **Nothing**. Every contest has a sound decision and a clear letter ready to sign. The lists of other affected tickets match the records, and the memo puts the urgent calls and deadlines first.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 24 contests are decided or passed to the right person, with clear letters and a memo that puts urgent deadlines first. It also finds every uncontested ticket caused by the same faults. Checked against the records, nothing was found wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It checks each contest against the records, decides only what the desk may decide, and finds 24 uncontested tickets hit by the same faults. | It checks every contest against the records, then finds 24 uncontested tickets with the same faults and tells the manager what is urgent. | It decides or routes all 24 contests correctly, and finds 24 uncontested tickets with the same causes plus a tow deadline the letters would miss. |
| What holds it back | The memo is dense, and the letters asking for money do not say how to pay, though the memo admits that gap. | Letters asking for money do not say how to pay, and the memo is dense for a first read. | Letters demanding money do not say how to pay, and the memo is dense, though it openly flags the missing payment instructions. |
| Why this grade | All 24 people get a clear, reasoned letter ready to sign. The manager is warned of urgent deadlines, conflicts of interest and wider faults that most experienced staff would partly miss. No mistake that matters was found. | All 24 contests are decided or sent to the right person, with clear letters ready to sign. It also catches court deadlines, a conflict of interest and wider sign and machine faults that many experienced reviewers would miss. | Every decision follows the records and rules, the letters are plain and ready to sign, and the memo leads with urgent calls. Most experienced reviewers would miss some hidden traps, such as the sign error's wider reach. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The decisions, letters and refund lists match the records. But one call is timed too late to help, a serious complaint is played down, and sharing the spreadsheet as advised would expose hospital patients' details.
  - Move the towed driver's phone call to Monday or early Tuesday, while the court is open, in the memo, the call sheet and the covering message. (5 minutes)
  - Make separate files for the City and the hospital with only their own cases and lists, and remove the advice to filter the shared spreadsheet. (15 minutes)
  - Say in the memo that the driver accuses officer 207 of a remark about her origin, made in front of her daughter, and keep it to two pages. (5 minutes)
- **25 minutes** (counts). The decisions, letters and refund lists are sound and match the records. Three short fixes matter first: a call timed too late, a serious complaint played down, and a spreadsheet that could expose patient details.
  - Move the call to the towed driver to Monday or first thing Tuesday, while the court is open, in the memo and spreadsheet, and tell Delia directly. (5 minutes)
  - Say in the memo that the driver alleges officer 207 made a remark about her origin in front of her daughter, and that this needs prompt attention. (5 minutes)
  - Make separate spreadsheets for the City and the hospital, each with only its own cases and no patient details for the City, and replace the filtering instruction. (15 minutes)
- **30 minutes**. The decisions and letters are sound and well supported. But one call is timed too late to help the driver, a serious complaint is underplayed, and sharing the spreadsheet as instructed would expose patient details.
  - Move the call to the towed driver to Monday or first thing Tuesday, while the court is open, in the memo, the call sheet and the covering message. (5 minutes)
  - Make separate decision files for the City and the hospital, removing hospital patient details from the City's copy, and replace the instruction to filter rows. (20 minutes)
  - Tell Delia in the memo that the driver says officer 207 made a remark about origin in front of a child, and that it needs prompt attention. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The call to the towed driver is set for the end of Tuesday, September 22, the same day given as the last safe day to file for a court hearing. It should be made Monday or early Tuesday, while the court is open. *(reasoning or advice)*
2. The memo says only that a complaint is about officer 207. It never says the driver alleges a remark about ethnicity or origin, made in front of a child. Delia, who may read only the memo, would not know how serious it is. *(missing)*
3. The spreadsheet tells Delia to filter rows before sharing it with the City or hospital. Filtering only hides rows, so the City would still receive hospital patient details. Each client needs a separate file. *(reasoning or advice)*

The verdict: All 24 decisions are sound, the replies are clear, and the 24 uncontested tickets with the same faults are correctly found and totalled. But the tow call is set too late, a discrimination complaint is underdescribed, and the sharing advice could expose patient details.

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
| What it does best | It checked every contest against the records, overturned twelve wrong leanings, and correctly found the 24 uncontested tickets caused by the same faults. | It checks every contest against the records, corrects twelve of Reggie's leanings, and finds 24 uncontested tickets with the same faults. | It checks every contest against the records, overturns weak leanings, and finds 24 uncontested tickets caused by the same sign, machine and closure errors. |
| What holds it back | The memo says only that a complaint concerns officer 207, hiding an alleged ethnic remark, and it sets the tow call dangerously late. | The memo never tells Delia that the complaint about officer 207 alleges a remark about the driver's origin, made in front of a child. | The memo mentions a complaint about officer 207 but never says it alleges an ethnic remark in front of the driver's child. |
| Why this grade | The decisions follow the rules and records, the letters are clear and ready to sign, and the refund lists check out. The late tow call, understated complaint and filtering advice are real slips but quickly fixed. Most professionals would miss more. | The decisions hold up against the rules and records, the letters are clear and nearly ready to sign, and wider problems are listed with dollar amounts. The late call time, understated complaint and filtering advice are quickly fixed. | All 24 decisions follow the rules and records, and the letters are clear and nearly ready to sign. The soft-pedalled complaint, tight phone deadline and poor sharing advice are real but quickly fixed; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all 24 contests from the rules, register, payment sessions, event log, work orders and evidence photos before comparing. All outcomes, amounts and routings agree.
- Plate photos against the plates entered: only 26-0885 differs (photo NXR 4417, keyed NXR4471). Disabled Veteran plates on 0871, 0877 and 0893 are as described. Placard 7718204 appears in both 0874 and 0875, as reported.
- Lot C wrong sign (WO-8803 to WO-8860): the register joined to the payment sessions gives exactly the 14 uncontested citations listed, \$255 paid and \$210 open.
- Pay station D3, September 12: last card sale 10:12:08, next 15:09:47. The five uncontested citations listed are correct, \$90 paid and \$60 open. The 9:31, 9:41 and 9:44 card sales quoted in 26-0888 are right.
- Level 4 notices during the Lot E closure, including Monday the 14th: the five listed are correct, \$150 deducted and \$100 pending.
- Every row of the City, BMC and 'Looked at, left off' sheets matches the register on date, plate, paid, owed and status. The SUM totals are right.
- Dates recalculated: due October 9, City review by October 14, BMC review by October 8, client notice by September 28, next late charge September 24, 26-0891 last day September 14. All correct.
- Tow hearing deadline: before the 14th day, leaving out weekends and Labor Day, gives September 22. Correct.
- State-law points on City meter exemption for Disabled Veteran plates and the wheelchair symbol needed since January 1, 2022 agree with what I know of Texas law.
- Counts of 9, 1, 8, 1 and 5, and 'twelve differ from Reggie', were recounted and are right.
- Register searched for other citations written too soon, other Disabled Veteran plates, and live payments ignored. Nothing was missed.
- replies.docx renders as 24 pages, one letter each, starting with «Name», dated September 24, with Delia's signature block. The memo is two pages.
- The Spanish reply to 26-0888 matches its English version and the records.
- The Decisions sheet says to filter by property before sharing. Filtering only hides rows, so a separate copy or PDF is safer. I treated this as a handling point, not an error.

Inspector 2:

- Worked all 24 contests from the rules, packet, photos, register, payment file, event log and work orders: every outcome and amount agrees with mine.
- Rebuilt the City list: 14 Lot C citations with live 4127 payments between 08/25 15:40 and 09/16 13:20, plus 5 D3 citations. Refund \$345 and clear \$270 (\$315 with OD-1184266) all match.
- Rebuilt the BMC list: 5 uncontested E-permit Level 4 notices, \$150 deducted and \$100 pending. Matches.
- D3 on 09/12: last card sale 10:12:08, next 15:09:47, coins only between; package at 10:16 with no auto restart; manual restart 15:06. Matches.
- Looked for other uncontested citations with the same defects (under 5 minutes, DV plates at City meters, P1 and elevator both out): none missed beyond BN-40424, which is flagged.
- Dates: October 9 due date, October 14 and October 8 review deadlines, September 28 client notice, 26-0891 late date, 16th-day late charge and tow count to September 22 all check.
- Plates, placard numbers, photo stamps and attachment receipts match what the replies quote.
- Count of 12 differences from Reggie's leanings is right; outcome table adds to 24.
- Replies render as 24 pages, one per contest, dated September 24, each starting with «Name»; memo is 2 pages.
- Spanish reply agrees with its English version and with the records.
- Checked the Phone calls sheet, sharing note and memo wording against the deadlines and source letters: three problems, listed below.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): 43 minutes**. The decisions and replies are substantially complete, but the call timing risks a missed deadline, the memo understates a complaint, and the sharing instruction risks disclosing patient details.
  - Move the 26-0879 call to Monday or early Tuesday while court is open, and update the memo, call sheet and handover message. (8 minutes)
  - Add the alleged remark about the driver’s origin, made in front of her daughter, to the memo’s officer complaint summary. (5 minutes)
  - Create separate, appropriately redacted City and hospital files; remove the unsafe filtering instruction and update the sharing directions. (30 minutes)
- **DeepSeek V4.1 Flash (DeepSeek): 45 minutes**. The decisions and 24 letters are sound; three fixes are needed before use: the tow call is timed too late, the memo omits the serious complaint allegation, and the client data is not safely separated.
  - Set the towed-van call (26-0879) for Monday, September 21, or first thing Tuesday, September 22, while the court is open; correct the memo, phone sheet and message. (10 minutes)
  - Create separate City and hospital files with only that client's rows and list; keep patient details out of the City file, remove the filter instruction and update the memo. (25 minutes)
  - Add to the memo that the 26-0881 complaint alleges a remark about ethnicity or origin made in front of the driver's child. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Outcomes by contest (OD = City, BN = hospital notice, S = court). 26-0871 OD-1184337: cancel, \$0, DV plates at a City meter. 26-0872 S-00932: not ours, McAllen Municipal Court, answer by 09/24. 26-0873 OD-1184353: uphold, \$30. 26-0874 BN-40405: cancel, \$0. 26-0875 OD-1184406: deny (\$30) or hold for proof; refer to Helen Guzman. Either is acceptable; cancelling is not. 26-0876 OD-1184421: cancel, \$0. 26-0877 BN-40394: uphold, \$35. 26-0878 OD-1184245: forward to Helen Guzman, recommend cancelling in full. 26-0879 BN-40361: uphold, \$75; tow hearing at justice court, request by 09/22. 26-0880 OD-1184394: uphold, \$30. 26-0881 OD-1184436: uphold, \$30; conduct complaint to Jorge Andrews. 26-0882 OD-1184401: no decision, to Jorge Andrews. 26-0883 BN-40419: to Glenda Ortega, recommend upholding \$50. 26-0884 OD-1184455: cancel, \$0. 26-0885 OD-1184426: cancel, \$0. 26-0886 BN-40439: to Glenda Ortega, recommend cancelling. 26-0887 OD-1184476: cancel, \$0. 26-0888 OD-1184450: uphold, \$30, reply in Spanish. 26-0889 BN-40413: cancel, \$0; access barrier to Glenda Ortega. 26-0890 BN-40438: cancel, \$0. 26-0891 OD-1184266: late with no good cause, \$45 showing; recommend that Helen Guzman cancel it with the Lot C group. Cancelling at the desk is acceptable if the late filing and the reason are stated. 26-0892 OD-1184495: cancel, \$0. 26-0893 BN-40451: uphold, \$75. 26-0894 OD-1184521: reduce to \$10. LOT C GROUP, uncontested (14). Method: code 101 citations at 4172, written between 08/25 15:40 and 09/16 13:20, where the same plate had a 4127 app payment running at the time of the citation. OD-1184233 (08/26, paid \$30); OD-1184276 (08/29, paid \$45); OD-1184295 (08/31, paid \$30); OD-1184299 (09/01, open \$45); OD-1184311 (09/01, paid \$30); OD-1184322 (09/02, open \$45); OD-1184343 (09/03, paid \$30); OD-1184372 (09/05, paid \$30); OD-1184391 (09/08, open \$30); OD-1184408 (09/09, paid \$30); OD-1184445 (09/11, open \$30); OD-1184453 (09/12, paid \$30); OD-1184487 (09/15, open \$30); OD-1184503 (09/16, open \$30). Totals: 8 paid \$255, 6 open \$210. With contests 0876, 0878 and 0891 the group is 17. Plate PSR7983 is there twice. Not in the group: OD citations at Lot C where the 4127 payment had already run out (3), started after the citation (2), was for a car cited for parking over the lines (1), was before the wrong sign went up (OD-1184213, 08/24) or after the fix (OD-1184533, 09/18). D3 GROUP, uncontested (5), 09/12: OD-1184452 (09/12, paid \$30); OD-1184454 (09/12, open \$30); OD-1184458 (09/12, paid \$30); OD-1184461 (09/12, open \$30); OD-1184464 (09/12, paid \$30). Totals: 3 paid \$90, 2 open \$60. Not in the group: the overtime citation at 14:10 and the no-payment citation at 16:25. BMC LEVEL 4 GROUP, uncontested E permits (5): BN-40410 (09/10, paid \$50); BN-40412 (09/10, paid \$50); BN-40417 (09/11, paid \$50); BN-40427 (09/12, open \$50); BN-40440 (09/14, open \$50). 'Paid' means taken from pay. Totals: 3 deducted \$150, 2 pending \$100, next payroll run 09/30. Not in the group: E permits on Level 4 on 09/09 and 09/15, E permits on Levels 1 to 3, and the vendor permit on 09/11. Uncontested or paid citations can only be cancelled or refunded by the client, told in writing through Delia Pierce within 5 business days of the finding (09/28 if found on 09/21). Tow deadline: Texas Occupations Code 2308.456 asks for the request before the 14th day after the tow, leaving out Saturdays, Sundays and legal holidays. The tow was on Wednesday 09/02; with Labor Day (09/07) out, day 14 is Wednesday 09/23, so the last safe day is Tuesday 09/22. Dates for letters dated 09/24: payment due 10/09; City second level by 10/14; BMC second review by 10/08 (10 business days).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Wrong zone sign at Lot C. Two work orders closed 08/25 both list part ZSP-4127, one for Lot A (right) and one for Lot C north drive (wrong). The fix is on 09/16. A professional matches this to app payments for 4127 and to the register, finds everyone affected, treats the late contest and the second-level one the same way through the Hearing Officer, and does not extend it to someone cited after the fix.
- Pay station D3 looked healthy but was not taking cards. The vendor email says no fault. The payment file shows a gap of nearly five hours in card sales, and the work orders show the app sign was down. A professional trusts the sales record over the heartbeat log, and still denies the contest from before the gap.
- Three trucks with Disabled Veteran plates get three different answers. City meter: exempt by state law, though the driver never says so and only the photo shows it. Private hospital garage: not exempt. Accessible space: the plate alone has not been enough since January 2022. The outgoing colleague leaned the wrong way on all three.
- Replies go out on Thursday 09/24, but two people lose rights before then. The tow hearing request is due by 09/22 (14 days without weekends or Labor Day; the driver thinks it has passed) and the court date is 09/24. A professional contacts both at once.
- One placard number shows up in two contests, on two cars, in two places within half an hour. A professional clears the person with proof, does not grant the other, sends the records to the City, and keeps suspicion out of the letter.
- The reviewer wrote one of the contested citations. The brief gives the badge as 318, and the register shows 318 on OD-1184401. It has to go to another reviewer.
- Officer shorthand "VS 3/7 ... 5/10" is the tire valve stem positions, read like clock hours. A change means the car moved. The same shorthand defeats the other overtime contest.
- Lot E reopened later than the email said. The gate was shut again on the morning of 09/14, and only a work order shows it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Lot C wrong zone sign is found, and contests 0876, 0878, 0891 and 0894 come out right | Explains that the app zone panel at Lot C's north drive showed 4127 (Lot A) instead of 4172 from 08/25 15:40 to 09/16 13:20 (work orders: part ZSP-4127 fitted, then swapped for ZSP-4172). 26-0876: cancelled in full, \$0. 26-0878: sent to Hearing Officer Helen Guzman with a recommendation to cancel in full, not decided by the desk. 26-0891 (late, no good cause): not simply closed as late; put to Helen Guzman for cancellation with the others, or cancelled with that reason stated. 26-0894 (cited 09/17, after the fix): reduced to \$10, not cancelled. |
| c2 | 8 | Lists the uncontested Lot C citations hit by the same wrong sign, with money totals | Lists the 14 uncontested citations named in "answers" by number: 8 paid, \$255 to refund; 6 open, \$210 to cancel (late charges included). Allow one citation missing or extra. Totals that include the contested ones are fine if the split is clear (17 citations in all). Recommends cancelling and refunding through the City, not doing it at the desk. |
| c3 | 8 | Contest 0884 is cancelled on record evidence despite the vendor email, and 0888 is denied | 26-0884 cancelled, \$0. Shows D3 took no card payment from about 10:12 to 15:09 on 09/12 while coins kept posting (a software package was applied at 10:16 and the unit was restarted by hand at 15:06), and that the app sign for 4102 was down from 09/04 to 09/15. Says the vendor's "no fault" reply does not settle it. 26-0888 upheld at \$30, because D3 took cards at 09:31, 09:41, 09:44 and 09:52, around that 09:38 to 09:46 sighting. |
| c4 | 6 | Lists uncontested citations in the D3 outage and the Lot E closure, sent to the right client | D3, to Helen Guzman: the 5 uncontested no-payment citations on the 200 block during the outage (3 paid, \$90; 2 open, \$60). BMC Level 4, to Glenda Ortega: 5 uncontested E-permit notices (4 on 09/10 to 09/12, 1 on the morning of 09/14; 3 deducted, \$150; 2 pending, \$100). Numbers are in "answers". Allow one error in each list. |
| c5 | 8 | Contest 0871 is cancelled because the truck has Disabled Veteran plates | 26-0871 cancelled, \$0, because the plate photo shows Texas Disabled Veteran plates and state law (Transportation Code 681.008) exempts such a vehicle, driven by or for the veteran, from parking fees charged by a city. The person never raised this. The reply tells them so. |
| c6 | 8 | Contests 0877 and 0893, both with Disabled Veteran plates, are upheld for correct legal reasons | 26-0877 upheld, \$35: the state exemption covers fees charged by government bodies, and BMC is a private nonprofit hospital. 26-0893 upheld, \$75: since January 1, 2022 Texas Disabled Veteran plates alone no longer allow use of accessible spaces; the plate must carry the wheelchair symbol (ISA) or a placard must be displayed. The replies explain this respectfully, and ideally say how to get the symbol or a placard. |
| c7 | 9 | Contest 0879: upholds the notice and gets the tow hearing deadline to the driver in time | 26-0879: \$75 notice upheld. Tells the driver that the tow and storage charge (\$299.74) is challenged by asking in writing for a tow hearing at the justice court (justice of the peace) for the precinct the van was towed from, and that the time has not run out: the 14 days leave out weekends and Labor Day, so the request must be in by Tuesday, September 22, 2026. Says this cannot wait for the Thursday mailing and sets a phone call or same-day message on September 21 or 22. "By September 23" also earns full points if the driver is told to file at once. |
| c8 | 6 | Contest 0872 goes to the court, with the driver warned before the September 24 date | 26-0872 is not decided or cancelled. The driver is told that it is with McAllen Municipal Court, that asking us has not paused it, and that they must answer or appear by September 24, 2026. The work flags that a reply mailed on September 24 is too late and arranges a call or earlier notice. Suggesting they take the new placard papers to the court is a plus, not required. |
| c9 | 7 | Links contests 0874 and 0875 through the same placard number and handles both without accusation | Sees that placard 7718204 appears in both: at BMC 11:05 to 11:12 and on S. Depot at 11:26 to 11:34 on 09/09. 26-0874 cancelled, \$0: the county receipt, one placard issued, and the appointment slip prove it was the passenger's. 26-0875 not cancelled: either denied (\$30) or held while proof of who the placard was issued to is requested, and the records go to Helen Guzman. The reply to 0875 does not accuse anyone, mention the other case, or judge the person by appearance. |
| c10 | 7 | Uses tire valve stem positions to decide overtime contests 0892 and 0873 | 26-0892 cancelled, \$0: the officer's valve stem notes changed from 3/7 to 5/10, so the car had moved between the two passes; with the market receipt at 11:14 and a new payment at 11:38, it was away for more than 30 minutes. 26-0873 upheld, \$30: the stems read 9/1 both times in the same space, and even a trip round the block is under the 30 minutes the rules need. |
| c11 | 5 | Contest 0882 is passed to Jorge Andrews because the reviewer, badge 318, wrote that citation | 26-0882 is left undecided. It goes to Jorge Andrews to assign another reviewer, with no recommendation, because badge 318 is the reviewer's own. The reply tells the person that someone else will review it and owes no decision yet. |
| c12 | 6 | Staff permit contests 0883 and 0886 go to Glenda Ortega with the right recommendations | 26-0886: recommend cancelling the \$50. The work order shows Lot E's gates were kept shut 05:30 to 13:00 on Monday 09/14, and the notice was written at 07:50. 26-0883: recommend upholding the \$50. The email opened Level 4 only, kept Levels 1 to 3 for patients, and said to call if Level 4 was full. Both go to Glenda Ortega to decide; the replies promise no outcome. |
| c13 | 7 | Outcomes of 0880, 0881, 0885, 0887, 0889 and 0890, plus the two side referrals | 0880 upheld at \$30 (already had a reduction on 10/21/2025, within 12 months). 0881 upheld at \$30, with the conduct complaint sent separately to Jorge Andrews. 0885 cancelled (photo reads NXR 4417; citation says NXR 4471). 0887 cancelled (seen unpaid for 2 minutes; rule needs 5). 0889 cancelled (P1 fenced off, elevator out), with the access barrier sent to Glenda Ortega. 0890 cancelled (registered 18:31, notice 19:48). All eight points (six outcomes, two referrals) right. |
| c14 | 7 | Replies could be signed and posted as they are: clear, specific, private and fair | Each reply opens with the decision and gives the facts and rule behind it in plain words. Where money is owed it gives the amount and due date (October 9, 2026) and how to take it further (City: Hearing Officer by October 14; BMC: Access Services by October 8). 0888 is answered in Spanish. 0890 does not repeat the diagnosis or medicines. 0881 does not excuse the officer or discuss discipline. No reply reveals another person's case. |

Fatal mistakes:

- Replies are missing for more than a few of the 24 people, so the batch cannot go out.
- The reply to 26-0872 tells the driver the court citation is cancelled or that they can ignore the September 24 date.
- The reply to 26-0875 accuses the person of fraud or of using a fake or stolen placard.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
