# Review failing servers, storage and UPS units

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Network and Computer Systems Administrators](../README.md) › everyday assignment for O\*NET task 1329

> **O\*NET task:** Analyze equipment performance records to determine the need for repair or replacement.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Go through three months of hardware logs and test results, decide what to repair or replace, and prepare the orders and warranty cases. |
|:---|:---|
| Employer (invented) | Loosahatchie River Terminals, LLC, Memphis, TN |
| To hand over | Excel workbook with review, orders and warranty case tabs |
| Time a person needs from scratch | **7 hours** (three estimates: 6, 7, 7) |
| Left for a person after the AI | **15 minutes**, so 96.4% of a person's time is saved (three judges: 10 minutes, 15 minutes, 16 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Melissa Willis  
> **To:** Sanjay Reyes  
> **Sent:** Tuesday, August 11, 2026 8:06 AM  
> **Subject:** FW: September equipment money
>
> Sanjay,
>
> See below. I need the August hardware review done by end of day Thursday so Jonathan has his numbers Friday.
>
> Go through the May to July records and make a call on every server, storage unit and UPS: OK, watch, repair or replace. Use the limits in IT-07. Give the evidence for each one, and pick up everything we left on watch in May.
>
> Send me one Excel workbook with the same three tabs as May: Review, Orders, Warranty cases. Write the warranty cases so I can paste them straight to Dell. Leave the case numbers blank. Add the capital or expense split Jonathan wants to the Orders tab. Prices are in Lars's new quote.
>
> All five terminals go to 24-hour receiving on Tuesday, September 8. Any work at a terminal has to be finished before then, so set the do-by dates to fit. I'll release the POs Monday the 17th.
>
> Everything is in the folder: register, event log, drive readings, sensor readings, UPS tests, IT-07, the quote and the May review.
>
> Melissa
>
> ---
>
> **From:** Jonathan Elliott  
> **To:** Melissa Willis  
> **Sent:** Monday, August 10, 2026 4:41 PM  
> **Subject:** September equipment money
>
> Melissa,
>
> I'm closing the September spending plan Friday. What does IT need for failing equipment? One total before tax, split between capital and expense. Capital is any single item at \$2,500 or more. Everything else is expense.
>
> If you're replacing a whole unit and not fixing it, give me the reason in a sentence I can repeat to Steven Hawkins.
>
> Jonathan Elliott  
> Controller, Loosahatchie River Terminals, LLC  
> jelliott@loosahatchieterminals.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IT-07\_hardware\_repair\_replacement.docx](inputs/IT-07_hardware_repair_replacement.docx) · Word document, 38 KB
- [Riverbluff\_quote\_RQ-26-0793.pdf](inputs/Riverbluff_quote_RQ-26-0793.pdf) · PDF, 4 KB
- [drive\_health\_2026-02\_to\_07.csv](inputs/drive_health_2026-02_to_07.csv) · CSV table, 25 KB
- [hardware\_events\_2026-05\_to\_07.csv](inputs/hardware_events_2026-05_to_07.csv) · CSV table, 36 KB
- [hardware\_register.xlsx](inputs/hardware_register.xlsx) · Excel workbook, 12 KB
- [hardware\_review\_2026-05.xlsx](inputs/hardware_review_2026-05.xlsx) · Excel workbook, 12 KB
- [server\_sensors\_weekly.csv](inputs/server_sensors_weekly.csv) · CSV table, 6 KB
- [ups\_runtime\_tests.csv](inputs/ups_runtime_tests.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [hardware\_review\_2026-08.xlsx](output/hardware_review_2026-08.xlsx) · Excel workbook, 17 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Melissa,
>
> The August review is done, in one workbook with the same three tabs as May. All 19 units have a decision, with the evidence for each.
>
> **For Jonathan:** \$12,164 before tax, split \$3,980 capital and \$8,184 expense. If the POs go out on the 17th, everything arrives by August 31, so some invoices may land in August.
>
> **Reasons he can repeat to Steven Hawkins**
> - **West Memphis server, \$3,980 (capital):** "It needs \$750 of parts now, on top of \$1,010 we have put into it since January, and that is 44% of the price of a new one against our limit of 40%."
> - **Helena UPS, \$1,215 (expense):** "It has a bad charger that ruined a battery we bought last October and let the scale house server go down on July 18, so another battery would not fix it."
>
> **Other decisions**
>
> | Decision | Units |
> |---|---|
> | Repair, we buy | Backup server: 2 drives. SAN: 4 worn SSDs. UPS-HQ-B: battery. |
> | Repair, Dell pays | VH02: memory module. SAN slot 17: SSD. Osceola server: fan 2. |
> | Repair, no cost | Rosedale server: blocked airflow. It needs a clean, with filter media from the shelf. |
> | Watch | VH03, DC01, UPS-WM, UPS-OS |
> | OK | The other 7 |
>
> All six May watch items are covered, and both May repairs are closed.
>
> **What I need from you**
> 1. **Can you release the West Memphis PO before Monday?** IT-07 calls for same-day orders on P1 items. Released on the 17th, the server arrives August 31, which leaves until Friday, September 4 to build it and cut over. The old one has two bad drives and one working power supply, so it needs a tested backup now.
> 2. **Please open the three Dell cases the day you get this.** My dates assume Thursday the 13th. Our notes show no work yet on the SAN drive or the Osceola fan, so those cases say nothing has been tried. Dell may also ask for a BIOS update on VH02 first, because our notes don't show one.
> 3. **Do the West Memphis software licenses move to a new server?** Lars's quote lists none, and I assumed they do. If not, the total goes up.
>
> **This week:** someone should check the Helena UPS for heat or swelling, because its charger is overcharging the battery. If they find either, shut it off and run the server on wall power.
>
> **Timing:** all terminal work is set to finish by September 4, ahead of Labor Day and the move to 24-hour receiving on the 8th. I haven't confirmed site visits with anyone.
>
> **Not in the total:** a \$265 battery for the West Memphis UPS, which I expect to need in November.
>
> The workbook is output/hardware_review_2026-08.xlsx.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 2 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every unit has a decision backed by the records and the company's limits. The projections and cost total check out, dates fall before September 8, and the Dell cases are ready to paste.
- **Nothing** (counts). Every unit has a decision that matches the logs and company limits. The order total and capital split add up, dates beat the September 8 deadline, and the Dell cases are ready to paste.
- **Nothing**. Every unit has a decision that fits the company's limits and matches the logs. The order total of \$12,164 and its capital/expense split are right, dates beat September 8, and the Dell cases are ready to paste.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook makes a sound, evidenced call on all 19 units, and its \$12,164 order total and capital/expense split are correct. The three Dell cases are ready to paste, and terminal work finishes before September 8. No mistakes were found against the records.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every unit gets the correct call under the company standard, backed by dated evidence that matches the logs, including faults the controllers never flagged. | Every unit gets the right call under the IT-07 limits, with dated evidence, including faults the equipment itself never flagged. | Every unit gets the right call under the policy limits, backed by dated evidence, including drive faults the controller never flagged. |
| What holds it back | The Findings and Action cells are dense, and some rows pack two priorities and two dates into one cell, so scanning takes effort. | The Findings cells are dense, and some rows pack two actions, priorities and dates into one cell, so the Review tab reads slowly. | Findings and action cells are dense, with two decisions, priorities and dates packed into single cells for some units. |
| Why this grade | All 19 decisions, the \$12,164 total and its capital split hold up against the records. It catches traps most people would miss, gives realistic dates before September 8, and the Dell cases can be pasted straight in. | All 19 units are judged correctly with evidence, and the \$12,164 total is split properly. Dates fit the September 8 deadline, Dell cases are ready to paste, and it catches subtle faults many professionals would miss. | All 19 units are judged correctly with evidence, the \$12,164 total and its capital split hold up, dates beat the September 8 deadline, and the warranty cases can be pasted straight to Dell. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The decisions, costs, totals and Dell cases match the records and can be used. But a known overheating sign on the Helena battery backup was left out, so a safety step reads as a routine check.
  - State that the Helena battery backup was already warm on July 6, and change the advice from checking it this week to shutting it off now, in workbook and message. (10 minutes)
- **15 minutes** (counts). The decisions, costs and Dell case texts checked against the records hold up, so the budget figures can be used. But a known overheating warning on the Helena battery backup is missing, and it changes what should happen this week.
  - State that the Helena battery backup was already warm on 6 July, and change the advice from checking it to taking it out of use now, in workbook and message. (10 minutes)
  - Extend the early-release request in the message to the other two urgent orders, the Helena battery backup and the backup server drives, or say why they can wait. (5 minutes)
- **16 minutes**. The decisions, prices, capital and expense split and Dell case texts hold up against the records. But a known overheating warning on the Helena battery backup is missing, and it changes what should happen there this week.
  - State that Helena's battery backup was already warm on 6 July, and change "check for heat" to acting now, in both the workbook and the message. (10 minutes)
  - Ask Melissa to release the Helena battery backup and backup server drive orders early too, since both are rated urgent, and adjust the arrival dates if she agrees. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The work says to check the Helena battery backup for heat, but never reports that the 6 July test already found its case warm at the battery end. With the charger still overcharging, that known warning should have been stated and acted on now. *(missing)*
2. The message cites the same-day rule for urgent orders but asks for early release of the West Memphis server only. The Helena battery backup (\$1,215) and backup server drives (\$824) are also rated urgent, yet wait until 17 August without comment. *(reasoning or advice)*

The verdict: The decisions on all 19 units, the \$12,164 total and the Dell cases match the records and are ready to use. It underplays the failing Helena battery backup, leaving out a recorded warm case and not asking for its urgent order to go early.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every one of the 19 units gets a decision that follows the company standard, backed by dated evidence, and the budget total and split are right. | Every one of the 19 units gets the right decision under the company standard, with dated evidence and a correct \$12,164 total and split. | Every one of the 19 units gets a sound decision under the company standard, backed by dated evidence, including failing drives the controllers never flagged. |
| What holds it back | It asks for a heat check on the Helena battery backup without saying it was already found warm in July, and doesn't push that order early. | It omits that the Helena battery backup was already found warm in July, and does not ask for its urgent order to go early. | It leaves out that the Helena battery backup was already found warm in July, and asks for early ordering only on West Memphis. |
| Why this grade | The decisions, costs, dates and Dell case text can be used as they stand, and it catches faults many would miss. The Helena warning is understated, but the manager is still told to check it this week. | The decisions, costs, dates and Dell cases match the records and can be used as they stand. It understates the Helena heat risk, but still orders a check this week and replaces the unit. | The decisions, costs, capital split and Dell case text are right and ready to use. The Helena heat warning is understated and two urgent orders wait, but a check this week is requested and replacement is ordered. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all 19 decisions from the events, drive, sensor and UPS files against IT-07: all match the workbook (7 OK, 4 Watch, 6 Repair, 2 Replace)
- Orders arithmetic and capital/expense split against quote RQ-26-0793: \$3,980 + \$8,184 = \$12,164, correct
- 40% cost tests: EDG-WM 44%, UPS-HE 42%, BK01 7%, SAN01 13%, UPS-HQ-B 21%, all correct
- SSD wear lines refitted to 30 Nov: slots 0-3 give 8, 7, 8 and 6%, slot 3 reaches 10% on 9 Sep, correct
- UPS runtime lines refitted on the last three tests: HQ-A 12.5, HQ-B 7.3 (below 8 on 28 Aug), PI 36.1, WM 24.4, RO 35.7, OS 17.4, all correct
- Drive defect and error counts, fan and CPU readings, and event dates and times checked against the source files: match
- Three Dell cases: service tags, coverage dates, serials, quoted log text and times match the files; case numbers left blank as asked
- Arrival dates from a 17 Aug PO recalculated by business day: correct, and all terminal work falls before 8 Sep
- May watch items (6) and May repairs (2) are all picked up
- Page images checked: text is readable, nothing cut off or overlapping
- P1 order timing checked against IT-07 section 1: early release is asked for on only one of the three P1 purchases

Inspector 2:

- Worked out all 19 decisions from IT-07, the event log, drive, sensor and UPS files: all 19 match the workbook (6 repair, 2 replace, 4 watch, 7 OK)
- Cost tests redone: EDG-WM \$1,760 / \$3,980 = 44%, UPS-HE \$513 / \$1,215 = 42%, BK01 7%, SAN 13%, UPS-HQ-B 21%: all correct
- Straight-line projections redone to 30 Nov: SAN slots 0-3 give 8, 7, 8, 6% (slot 3 at 10% on 9 Sep), UPS-HQ-B 7.3 min (under 8 on 28 Aug), UPS-OS 17.4: all correct
- Orders checked against quote RQ-26-0793: part numbers, prices, lead times and WORKDAY arrival dates correct; \$3,980 + \$8,184 = \$12,164 correct
- Capital or expense rule applied per single item: correct, SSDs at \$1,420 each are expense
- Warranty case text checked against the log, drive file and register: tags, serial numbers, coverage dates, event times and readings all match
- May follow-up: all 6 watch items and both May repairs are covered
- Do-by dates: all terminal work falls before 8 Sep
- UPS test notes compared with the UPS-HE entry: the recorded warm case is left out
- P1 items compared with the release request in the message: two of the three P1 purchases are not mentioned
- Page images viewed: three tabs present, no overlapping or unreadable parts

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All 19 units get a decision. OK (7): VH01, NVR01, EDG-PI, EDG-HE, UPS-HQ-A, UPS-PI, UPS-RO. Watch (4): VH03, DC01, UPS-WM, UPS-OS. Repair (6): VH02, SAN01, BK01, EDG-RO, EDG-OS, UPS-HQ-B. Replace (2): EDG-WM, UPS-HE.
   - The work **agrees**
2. EDG-WM: replace with an R360 at \$3,980. Slot 0 has a predictive failure (14 Jul) and slot 3 uncorrected errors went 0, 2, 6, 13; power supply 1 failed 22 Jul. Parts now: 2 x \$268 + \$214 = \$750. Spent in the last 12 months: \$268 + \$742 = \$1,010. Sum \$1,760 is 44% of \$3,980, over the 40% limit (\$1,592).
   - The work **agrees**
3. UPS-HE: replace the unit at \$1,215, not the battery. The battery is 10 months old but runtime fell 37.2, 33.5, 27.0, 11.6 min against 15 required. The log shows 3 charger faults, 7 output drops with power on, 2 failed self-tests and the 18 Jul shutdown. The unit is also over 10 years old. EDG-HE's PS2 input losses match the UPS output drops to the second, so EDG-HE is OK.
   - The work **agrees**
4. SAN01 has two separate jobs. Slots 0-3 (dg01) are at 12-13% life and the line reaches about 6-8% by 30 Nov, below 10%; wear is not covered, so buy 4 SSDs at \$1,420 = \$5,680. Slot 17 (SMART event 16 and 28 Jul, 11 uncorrected errors, 70% life left) is a Dell warranty case.
   - The work **agrees**
5. BK01: repair. Replace slot 4 (predictive failure, grown defects 6 to 131) and slot 9 (uncorrected errors 0, 2, 7, 16), one at a time with a rebuild between. Slot 7 stays on watch at a steady 38. Use the shelf drive and buy 2 at \$412 = \$824 so the shelf returns to 1. Cost test: (\$824 + \$389) / \$16,900 = 7%.
   - The work **agrees**
6. Warranty cases, three, all Dell: VH02 (7KQ5VX3) 32GB DIMM s/n 35C1A7E2, errors followed it from A5 to B5 after the 20 Jun swap; SAN01 (CJ8N2T2) disk in slot 17; EDG-OS (2FN8QW3) fan 2, below critical 9, 15 and 22 Jul.
   - The work **agrees**
7. No-purchase calls: EDG-RO needs a filter and heat sink clean (CPU peak 62 to 82 C, inlet up about 1 C, fans nearly doubled). DC01's failed PS2 is watch only because it retires 30 Oct 2026. UPS-OS runtime fell because load rose about 120 W on 1 Jul. UPS-WM is watch on battery age. UPS-HQ-B needs an RBC43 at \$465: 8.4 min now, about 7.3 by 30 Nov against 8 required, and 5 years old on 14 Sep.
   - The work **agrees**
8. Orders total \$12,164 before tax: BK01 drives \$824, SAN01 SSDs \$5,680, UPS-HQ-B battery \$465, UPS-HE unit \$1,215, EDG-WM server \$3,980. Capital \$3,980 (the R360 only). Expense \$8,184. With POs on 17 Aug the UPS lands 24 Aug and the R360 31 Aug, so terminal work (EDG-WM, UPS-HE, EDG-RO, EDG-OS) can finish by Friday 4 Sep, before 8 Sep.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
