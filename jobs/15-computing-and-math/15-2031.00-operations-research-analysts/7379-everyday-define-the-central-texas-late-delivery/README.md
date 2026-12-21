# Define the Central Texas late-delivery problem

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Operations Research Analysts](../README.md) › everyday assignment for O\*NET task 7379

> **O\*NET task:** Analyze information obtained from management to conceptualize and define operational problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn manager interviews and two months of delivery records into an agreed written definition of why an equipment rental company's deliveries are running late. |
|:---|:---|
| Employer (invented) | Barton Ridge Equipment Rentals, Austin, TX |
| To hand over | Problem definition on the company form (Word) and supporting calculations workbook (Excel) |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 26) |
| Left for a person after the AI | **20 minutes**, so 98.5% of a person's time is saved (three judges: nothing, 20 minutes, 21 minutes) |
| Judges from other companies say | Muse Ember: nothing; GPT-6.1 Terra: 48 minutes |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket ORQ-2026-0183**  
> **Queue:** Operations Analytics  
> **Opened:** Mon 3 Aug 2026. **Assigned to you:** Wed 12 Aug 2026 by Dana Nelson  
> **Sponsor:** Pamela Zhou, VP Operations  
> **Due:** Wed 19 Aug 2026, end of day  
> **Subject:** Problem definition, Central Texas late deliveries
>
> Pamela has a request for six more trucks on her desk and four managers with four explanations for why on-time has dropped. She wants the problem written down and agreed before anyone works on an answer.
>
> Write the problem definition on our OR-02 form. It goes to Pamela, Roy, Jorge, Hannah, Zachary, Vikram and Oscar on Wednesday, and they review it in the meeting on Friday 21 August.
>
> Pedro and I did the interviews last week and this week. Notes are attached, along with the June and July move log, the scorecard, the service standard and the truck thread.
>
> What I need:
>
> - Put numbers on it from the move log. I want to see where the late deliveries come from, by yard and by step, and how that squares with what each manager told us.
> - Be specific about who decides what, what counts as better, and what can't move.
> - Say what we're taking on and what we're leaving out.
> - List what still needs an answer, with a name and a date.
>
> Stop at the definition. No model and no recommendation on the trucks. If the evidence says the truck question is framed wrong, say so plainly.
>
> Keep it to six pages or so. These are operations people, so write it for them.
>
> Hand over:
>
> 1. The completed OR-02 as a Word document (.docx)
> 2. An Excel workbook (.xlsx) with the calculations behind every figure you quote, so Vikram can trace them
>
> Put both on the ticket.
>
> Dana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CTX\_move\_log\_Jun-Jul2026.xlsx](inputs/CTX_move_log_Jun-Jul2026.xlsx) · Excel workbook, 410 KB
- [CTX\_scorecard\_and\_resources.xlsx](inputs/CTX_scorecard_and_resources.xlsx) · Excel workbook, 9 KB
- [Interview\_notes\_CTX\_delivery.docx](inputs/Interview_notes_CTX_delivery.docx) · Word document, 39 KB
- [OPS-114\_Delivery\_Service\_Standard.pdf](inputs/OPS-114_Delivery_Service_Standard.pdf) · PDF, 5 KB
- [OR-02\_Problem\_Definition\_template.docx](inputs/OR-02_Problem_Definition_template.docx) · Word document, 37 KB
- [RE\_Truck\_request\_Central\_Texas.eml](inputs/RE_Truck_request_Central_Texas.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ORQ-2026-0183\_OR-02\_Calculations.xlsx](output/ORQ-2026-0183_OR-02_Calculations.xlsx) · Excel workbook, 1.7 MB
- [ORQ-2026-0183\_OR-02\_Problem\_Definition.docx](output/ORQ-2026-0183_OR-02_Problem_Definition.docx) · Word document, 153 KB

ORQ-2026-0183\_OR-02\_Problem\_Definition.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ORQ-2026-0183_OR-02_Problem_Definition.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ORQ-2026-0183_OR-02_Problem_Definition.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dana, I've put the completed OR-02 and the calculations workbook on the ticket. The document is six pages plus a sign-off page. It stops at the definition: no model, and no view on whether to buy trucks.
>
> **What the move log shows, June and July**
> - 492 of 2,543 deliveries were late, so on-time was 80.7%. 2025 ran at 90.2%, and the goal is 92%.
> - The cause differs by yard:
>
> | Yards | Late | Waited for a machine | Waited for a truck |
> |---|---|---|---|
> | Austin South, Round Rock, Cedar Park | 348 | 321 | 25 |
> | Buda, Bastrop | 144 | 10 | 134 |
>
> (The other two were held up on the road.)
>
> - **The truck question is framed wrong, and section 4 says so.** Five of the six trucks are for Austin South and Round Rock, where 10 of 280 late deliveries waited for a truck. Bastrop has a truck problem and isn't in the request.
> - **No one owns the link between shop and dispatch.** Nobody matches the order the shop works in to the truck board. That is listed as a decision without an owner.
>
> **Before you send it**
> - **Prepared by** is blank for you to fill in.
> - **Owners and dates** on the 15 open questions are my proposals. Nobody has been asked yet. Pamela and Roy need to answer the first three on Friday.
> - **Roy, Jorge, Hannah and Zachary** will each see their explanation set against the records. You may want to speak to them first.
> - **National accounts** were at 76.3% by their own count, against the 90% floor. I can't split that by agreement, and I haven't seen the agreements.
> - **Buda pickups:** 118 of 231 missed the two-business-day standard. Nobody raised this in the interviews.
> - **Driver hours:** on 10 truck-days the last return was up to 10 minutes past 12 hours from scheduled start. It may only mean a late start, so it is a question for Oscar.
>
> **What the log can't settle**
> - For 230 of the late deliveries that waited for a machine, the truck also came after the planned time. We can't tell whether an earlier truck had been sent elsewhere.
> - The log skips 765 move numbers, and outside hauls explain 98 at most. That question is with Pedro.
>
> In the workbook, the "Figures" tab lists every calculated figure by document section, with a link to its calculation. Figures taken straight from interviews or emails are listed below those with their source.
>
> Files are in output/:
> - ORQ-2026-0183_OR-02_Problem_Definition.docx
> - ORQ-2026-0183_OR-02_Calculations.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 2 | 2 |
| Without it | 40 minutes | 2 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It shows where deliveries run late, tests each manager's explanation against the records, and says plainly why the truck question is framed wrong. The blank name box and loosely worded figures would not change what the meeting decides.
- **Nothing** (the middle answer). It shows where deliveries run late, tests each manager's explanation and reframes the truck question, with traceable figures. The known faults, such as the blank preparer box and loosely worded costs, would not change Friday's discussion.
- **17 minutes**. The analysis is sound, answers the request and traces to the records. But the managers must sign it, and two statements would mislead them: a cost shown without last year's level, and a truck count Jorge could dispute.
  - Correct the 7:00 am truck counts for Austin South and Buda, or say plainly that trucks being loaded were left out, in the document and the workbook label. (10 minutes)
  - In the opening statement, say the \$31,100 for outside hauls is the full bill, up about \$5,400 on last year, and mention that overtime also rose. (6 minutes)
  - Fill in the blank "Prepared by" box with the name of the person responsible. (1 minute)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **32 minutes**
  - Reword the opening to give outside hauls as up \$5,400 (from \$25,700 to \$31,100) and overtime as up 151 hours, adding the 2025 comparisons to the workbook. (12 minutes)
  - Say trucks being loaded were left out, give the counts including them (8.6 trucks; 1 day at Buda), adjust the comment beside them, and add that count to the workbook. (20 minutes)
- **40 minutes** (counts)
  - In the opening statement, give outside hauls as \$5,400 above last year's \$25,700, add overtime up 151 hours (676 against 525), and add both comparisons to the workbook. (15 minutes)
  - Recount the 7:00 am trucks with those being loaded included, correct the workbook and the report's table, say what is counted, and soften the verdict on Buda. (25 minutes)
- **40 minutes**
  - Reword the opening cost sentence to give the rise in outside hauls, about \$5,400 over June and July 2025, and the overtime rise, adding both comparisons to the workbook. (15 minutes)
  - Recount the 7:00 am trucks with those being loaded included, then correct the Austin South and Buda figures, the comment beside them and the workbook, stating what is counted. (25 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The opening statement lists \$31,100 of outside hauls as a cost of the late-delivery problem. That is the whole bill; the same months of 2025 cost \$25,700. The rise is about \$5,400. The rise in overtime is not mentioned there either. *(reasoning or advice)*
2. It says Austin South had 7 of 10 trucks in the yard at 7:00 am and Buda had none on 13 of 44 days. Trucks being loaded were left out, unsaid. Counting them gives 8.6 trucks, and 1 day at Buda. *(fact or figure)*

Slips that would do no harm:

1. The document's counting rule sorts late deliveries only into machine or truck waits, yet Table 1 has a road column. The rule behind it, loading started within 15 minutes of plan, appears only in the workbook. *(missing)*
2. The "Prepared by" box on the form is blank, with no note that it needs filling. The request was for a completed form, so it should name who prepared it. *(missing)*
3. The footer says every figure is traced on the workbook's Figures tab. Two are not listed there: the "two in three" late rate and the other yards' 100% pickup result. Both are calculated on other tabs. *(missing)*

The verdict: A sound, plainly written problem definition: its main counts match the delivery log, and it shows that machines, not trucks, hold up most late loads. Two passages mislead: the outside-haul cost has no baseline, and the 7:00 am truck counts leave out trucks being loaded.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It uses truck and machine times, not the late codes, to show which yards wait for machines and which wait for trucks. | It shows from the move log that three yards wait on machines and two on trucks, then tests each manager's explanation fairly against that. | It shows from the log that late loads wait for machines at three yards and trucks at two, and tests each manager's explanation against that. |
| What holds it back | The opening paragraph presents the whole outside-haul bill as a cost of lateness, and the 7:00 am truck counts leave out trucks being loaded. | The opening presents the whole outside-haul bill as a cost of lateness, and the 7:00 am truck counts leave out trucks being loaded. | The opening statement presents the whole outside-haul bill as a cost of lateness, and the 7:00 am truck counts omit trucks being loaded. |
| Why this grade | It tests every manager's claim against the records, plainly reframes the truck question without recommending an answer, and makes figures traceable. The overstated haulage cost and blank author box are quick fixes that leave the conclusions standing. | It answers everything asked, reframes the truck question with solid evidence, admits what the data cannot settle, and is traceable. The overstated haul cost and morning truck count need correcting but do not change the conclusions. | It settles where deliveries go late, says plainly the truck question is framed wrong, and gives managers clear decisions, limits and dated questions. The cost and truck-count errors need correcting but do not change the conclusions. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers the request: late deliveries traced by yard and step, managers' claims tested, limits and open questions named. The loose yard-count wording and the full outside-haul bill don't change any conclusion, and Dana adds her name when sending.
- **20 minutes** (counts). The analysis, framing and form are sound and answer the request. But two statements managers will be asked to sign are misleading: how many trucks were in the yard, and what lateness cost. Both are quick wording fixes.
  - Correct the 7:00 am truck counts for Austin South and Buda, or say they exclude trucks being loaded, and adjust the verdict on Jorge's claim and the workbook labels. (12 minutes)
  - Reword the opening paragraph so \$31,100 is the total outside-haul bill, about \$5,400 more than last year, not the cost of late deliveries. (8 minutes)
- **21 minutes**. The analysis is sound and answers the request. But two statements the managers will be asked to agree are misleading: how many trucks were in the yard, and what the lateness cost. Both are quick wording fixes.
  - Correct the 7:00 am truck counts for Austin South and Buda: either say they exclude trucks being loaded, or use the true in-yard figures, and match the workbook labels. (12 minutes)
  - In the opening statement, say the \$31,100 for outside hauls is the whole two-month bill, and give last year's \$25,700 beside it. (8 minutes)
  - Fill in the blank 'Prepared by' box on the form before it goes to the managers. (1 minute)

### Confirmed mistakes

Mistakes that matter:

1. It says that at 7:00 am Austin South had 7 of 10 trucks in the yard and Buda had none on 13 of 44 days. Those counts leave out trucks being loaded. Actually in the yard: 8.6 at Austin South, and none at Buda on 1 day. *(fact or figure)*
2. The opening statement gives \$31,100 of outside hauls as a cost of the late deliveries. That is the whole bill for June and July. The same months of 2025 cost \$25,700, when on-time was about 89%, so the increase is about \$5,400. *(reasoning or advice)*

Slips that would do no harm:

1. The footer and message say the workbook's Figures tab lists every calculated figure. A few are missing: \$480,000 covering two trucks, 'about two in three were late', and the other four yards' pickups. The calculations exist, but only in other tabs. *(missing)*
2. The 'Prepared by' box on the form is blank, although a completed form was requested. The message says so and leaves it for Dana to fill in. *(missing)*

The verdict: A sound, plainly written definition: its late-delivery counts match the records and it shows why the truck request is framed wrongly. Two statements need correcting before it goes out: the 7:00 am truck counts and the outside-haul cost blamed on lateness.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It shows by yard whether late loads waited for a machine or a truck, then tests each manager's explanation against that evidence. | It shows from the move log that three yards wait for machines and two wait for trucks, then plainly reframes the truck question. | It shows late loads waited for machines at three yards and for trucks at two, then tests every manager's explanation against that. |
| What holds it back | The 7:00 am truck counts are mislabelled, and the opening paragraph presents the whole outside-haul bill as a cost of lateness. | The 7:00 am truck counts leave out trucks being loaded, so the reply to Jorge's "out of trucks" claim is wrong and open to challenge. | The 7:00 am truck counts are wrong, notably Buda at 13 days with none instead of 1, and will be read by the manager concerned. |
| Why this grade | It completes every section asked for, says plainly that the truck question is framed wrong, and admits what the data cannot settle. Two misdescribed figures need correcting before the meeting, but neither changes the conclusions. | It completes nearly every part of the form, tests each manager's claim against records and stays within the brief. Two misleading figures need correcting before Friday, but neither changes the main finding. Most professionals would deliver less. | It answers everything asked, reframes the truck request with traceable evidence and stays short of recommending. Two supporting figures mislead and need correcting, but the main findings stand, and most professionals would deliver less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt deliveries, late counts, on-time and the machine/truck/road split by yard from the raw move log: all of Table 1 matches (492 late of 2,543; 331 / 159 / 2).
- Recomputed late codes (260 of 480 TRK, 137 of them machine waits), national accounts (76.3% / 81.1%), window, cutoff and machine readiness figures: all match.
- Recomputed truck hold time (523 times, 69 min, 13.6 h a day), shop hours (77 of 112), the 181/156 shop-order counts, Buda pickups (118 of 231), the 10 duty-limit truck-days and the 765 skipped move numbers: all match.
- Recomputed the what-if on-time figures (86.9%; 86% to 94%) and the gap to goal (203 allowed, 11.2 against 4.6 a day): all match.
- Checked trucks in the yard at 7:00 against depart and back-in-yard times: the document's wording does not match what was counted.
- Checked 2025 and January to July 2026 totals, truck cost, driver cost, lead-time dates and weekdays against the scorecard, emails and calendar: correct.
- Compared the workbook's log columns A to T with the input file: no differences. Full recalculation in LibreOffice changed no values and gave no errors.
- Checked names, roles, decision owners, constraints and quotes against the interview notes and OPS-114: consistent.
- Viewed all seven document pages: charts and tables are readable and match the text; the 'Prepared by' field is blank.
- Compared figures quoted in the document with the workbook's Figures tab: a few are not listed.

Inspector 2:

- Rebuilt Table 1 from the raw move log (late, on-time and step by yard): all figures match, 492 of 2,543 late, split 331 machine / 159 truck / 2 road
- Recomputed late codes by yard and step, on-time by window, month and account, the national account end-of-window count, and late orders: all match
- Recomputed machine readiness, the 523 truck holds (69 min average, 13.6 hours a day), shop standard hours (77 of 112), and the 181 and 156 work-order counts: all match
- Recomputed Buda pickups (118 of 231 over two business days, other yards none), the 10 truck-days past 12 hours, and the 765 skipped move numbers: all match
- Recomputed trucks in the yard at 7:00 am from gate times: the document's figures match only if trucks being loaded are counted as not in the yard
- Compared the workbook's log and monthly tabs with the inputs: identical, and no formula errors
- Checked scorecard comparisons, truck costs, lead-time dates and weekday dates: correct
- Checked decisions, constraints, names and roles against the interviews, emails and OPS-114: consistent
- Compared the Figures tab with the document: most figures are listed, a few are missing
- Looked at all seven document pages and the workbook page images: readable, and the charts match the data

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Muse Ember (Meta): nothing**. Work is clear, complete and traceable enough for Friday's agreement meeting; faults are small, local and do not change problem, scope or decisions, so it can be used as it stands.
- **GPT-6.1 Terra (OpenAI): 48 minutes**. The definition is largely usable, but the cost framing and truck counts could mislead the review. The classification rule and preparer also need clarification.
  - Correct the outside-haul cost comparison and include the overtime rise, with traceable calculations. (12 minutes)
  - Correct or clearly relabel the 7:00 am truck counts, including trucks being loaded, in the document and workbook. (25 minutes)
  - State the 15-minute road classification rule in the document and qualify the conclusions drawn from it. (8 minutes)
  - Identify the preparer in the form’s Prepared by box. (3 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Baseline, Jun-Jul 2026, 2,543 own-truck deliveries with an arrival time (11 blank arrivals excluded, 2,554 in all): 80.7% on time on the scorecard rule (492 late by more than 30 min; June 78.0%, July 83.5%, matching the scorecard) and 75.7% at end of window (619 late). Goal 92% by March 2027, so the gap is about 11 points. National accounts run 76.3% on their own rule against a 90% floor.
   - The work **agrees**
2. By step, using OPS-114 section 4 (load waits on the later of unit release and truck in yard, against planned load): of 492 scorecard-late deliveries, 332 (67%) waited on the machine, 158 (32%) on a truck, 2 (under 1%) were lost on the road. On the end-of-window rule 65% / 32% / 3%. I-35 traffic is not the cause.
   - The work **agrees**
3. By yard the problem splits in two. Machine not released: Austin South 167 of 174, Round Rock 102 of 106, Cedar Park 53 of 68. Truck not available: Buda 101 of 104, Bastrop 33 of 40. Buda has the worst late rate (21.6%), Austin South the most late deliveries (35% of the total, not 'most'). Five of the six requested trucks would go to yards where about 96% of late loads waited on a machine.
   - The work **agrees**
4. Late codes mislead: TRK is 53% of codes (260), but in 53% of those the load was waiting on the machine. Trucks stood waiting for unreleased machines about 624 hours over 44 days, about 14 truck-hours a day, average 68 minutes per affected load, against Jorge's 'half an hour here and there'.
   - The work **agrees**
5. Shop hours are adequate in total: standard work is about 77 hours a day against 112 available (16 techs x 7.0), 68%; highest is Cedar Park at 80%. 22% of machines were not released at planned load (Hannah's 80% ready is about right), yet 76% of those had been in the yard over 24 hours (median 68 hours). The issue is order and timing of work: the row is worked in return order and the delivery list is first seen at 5:00 am.
   - The work **agrees**
6. Promises drive the peak: 53% of deliveries are promised 7-9 am (about 38% through 2025, before First Thing) and they make up 413 of 492 late deliveries (84%). 7-9 promises exceed trucks on 102 of 220 yard-days (46%), and on 80% of days at Buda. Orders after the 3:00 pm cutoff are 26% of deliveries (22% excluding same-day), not one in ten; next-day orders after cutoff are late 30% of the time against 17% for others.
   - The work **agrees**
7. The definition should frame a coordination problem: which machines to ready in what order and by when, what windows to promise, and where to place trucks, with truck count as one option and not the problem. Decision owners: Zachary (windows, cutoff practice, First Thing), Hannah (ready-line order), Jorge (board, truck assignment, outside haul), Roy (shifts, truck basing), Pamela and the capital committee (trucks).
   - The work **agrees**
8. Firm limits: inspection before loading, 12-hour driver duty, gate hours, headcount freeze to 31 Dec 2026, \$480,000 left in 2026 capital against \$1,272,000 asked, 66% time utilization floor, First Thing unchanged to 31 Dec. Open items should include which on-time rule the 92% goal uses (Pamela), how many 7-9 customers would accept later (Zachary), the value of a point of on-time (Vikram), and order changes after 5:00 pm (unrecorded); committee papers close 30 Sep, meeting 14 Oct.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
