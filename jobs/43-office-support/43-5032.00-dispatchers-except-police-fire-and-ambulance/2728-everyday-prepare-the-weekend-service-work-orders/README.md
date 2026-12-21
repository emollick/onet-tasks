# Prepare the weekend service work orders

[All jobs](../../../README.md) › [Office support](../../README.md) › [Dispatchers, Except Police, Fire, and Ambulance](../README.md) › everyday assignment for O\*NET task 2728

> **O\*NET task:** Receive or prepare work orders.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a weekend's calls, emails and web requests for kitchen and refrigeration repairs into a numbered, print-ready stack of technician work orders with a covering batch sheet. |
|:---|:---|
| Employer (invented) | Calusa Kitchen & Refrigeration Services, Orlando, FL |
| To hand over | One PDF: batch sheet and 18 one-page work orders |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Orlando Dispatch chat, Monday, June 15, 2026**
>
> **Lori Brooks, 6:41 AM**  
> Good morning! Hope you got a real weekend, because the phones sure didn't 😄 Could you write up the work orders from everything that came in between 5:00 Friday and 6:30 this morning? It's in three places: the Sunline call log, the service inbox printout and the web request export.
>
> **Lori Brooks, 6:43 AM**  
> Please use our regular form (DSP-04A), one page per work order, with the batch sheet on top so every message is accounted for, including the ones that don't get a new number. I'd like the whole stack as one PDF, in number order, so I can print it for Liam. The work order standards, the accounts/sites/equipment workbook and the recent history for these accounts are in the folder too.
>
> **Liam Wang, 6:47 AM**  
> Morning! I've already phoned techs out on this morning's emergencies, so their paper just needs to catch up. Leave tech and ETA blank on all of them, I'll fill those in at the board. The field completion box stays blank too.
>
> **Liam Wang, 6:48 AM**  
> And a thank-you in advance for the problem and instruction boxes. A lot of these will go to somebody who never talked to the customer, so write them so a tech can walk in and get started. My crew really does notice when you do that.
>
> **Lori Brooks, 6:50 AM**  
> He's right, they do! Noon would be wonderful. Put "Orlando Dispatch" for prepared by. Coffee's on me when you come up for air ☕

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Accounts\_Sites\_Equipment.xlsx](inputs/Accounts_Sites_Equipment.xlsx) · Excel workbook, 28 KB
- [AfterHours\_Call\_Log\_061226-061526.pdf](inputs/AfterHours_Call_Log_061226-061526.pdf) · PDF, 6 KB
- [Service\_Inbox\_Weekend.pdf](inputs/Service_Inbox_Weekend.pdf) · PDF, 8 KB
- [WO\_History\_Weekend\_Accounts.xlsx](inputs/WO_History_Weekend_Accounts.xlsx) · Excel workbook, 15 KB
- [Web\_Requests\_Export\_061526.csv](inputs/Web_Requests_Export_061526.csv) · CSV table, 2 KB
- [Work\_Order\_Form\_DSP-04A.docx](inputs/Work_Order_Form_DSP-04A.docx) · Word document, 38 KB
- [Work\_Order\_Standards.pdf](inputs/Work_Order_Standards.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Work\_Order\_Batch\_061526.pdf](output/Work_Order_Batch_061526.pdf) · PDF, 733 KB

Work\_Order\_Batch\_061526.pdf (the first 2 of 19 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Work_Order_Batch_061526.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Work_Order_Batch_061526.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Lori, the stack is ready to print: the batch sheet on top, then 18 new work orders, ORL-26-04831 to 04848, one page each in number order. All 23 messages are on the batch sheet. Tech, ETA and the field completion box are blank for Liam.
>
> **Call back this morning**
> - **Fresh Harbor #3, 407-555-0103:** The freezer from Saturday was at 2 when our tech left and was back up to 15 on Sunday. They moved the ice cream and seafood to a trailer. They want the motor date; history says it's due at the branch Tuesday 06/16. It stays on open work order 04830. Liam may want someone there before the motor arrives.
> - **Sandhill #127, 407-555-0114:** They sent a web request, then phoned because nobody had called. They want a call before the tech comes (04838).
> - **Sandhill #112, 407-555-0109:** The hood fan isn't our work, so they need their own hood contractor. We also have a gas fryer call on that cook line (04831). I wrote it so the tech calls first and doesn't light the fryer while the hood is down.
> - **Cypress Cup #5, 407-555-0135:** Their dishwasher is leased. They need Brightwater Chemical, 800-555-0143.
>
> **For Liam's board**
> - **Lakeshore Rehab:** Both jobs are due today by 17:00 under their agreement (04841 hot well, 04847 dish machine final rinse). After noon, 13:30 to 16:00 suits both.
> - **Timber Pointe combi oven (04836):** This is a no-charge recall of our 05/28 repair. Their kitchen is closed today, but Mei Morris can let someone in. Their halfway house ice machine (04848) could go on the same trip.
> - **Marlowe, 06/23 (04843):** Our file shows the fryer battery hard piped, but the hotel plans to roll it out. Someone should call Alexander Franklin before then.
>
> **Waiting on the customer**
> - **St. Brendan (04832, 04833):** Both are on HOLD - PO until the school sends its two PO numbers.
> - **Lake Conway ice machine (04835):** A dietary aide called it in. Please confirm it with R. Padilla.
>
> **My judgment calls, easy to change**
> - I made the Tropic Swirl soft serve (04837) and the Lakeshore hot well (04841) P2, because one side or one well is fully down.
> - I wrote the Lakeshore final rinse call against the booster heater, since it feeds that rinse.
> - The "bring" lists are suggestions from the symptoms, not diagnoses.
>
> The stack is in `output/Work_Order_Batch_061526.pdf`.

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

- **Nothing**. Every message is accounted for, and the numbers, deadlines, equipment details and billing match the records. Duplicates, warranty, recall and outside work are handled correctly, and technicians get clear instructions. It can be printed and handed over.
- **Nothing** (counts). All 23 weekend messages are accounted for. The 18 work orders match the customer records, deadlines, billing and warranty rules, each fits one page, and the instructions are clear enough for a technician to start. It can be printed now.
- **Nothing**. All 23 messages are accounted for, and the 18 new work orders carry the right equipment, deadlines, billing and holds. Instructions are clear enough for a technician to start, and the boxes Liam wanted blank are blank.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 23 weekend messages are accounted for, and the 18 work orders have the right equipment, deadlines, billing and holds. Instructions are clear enough for a technician who never spoke to the customer. Checked against the source files, nothing was found wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every message is accounted for and correctly sorted, and each order gives a technician specific checks, parts to bring and site rules. | Every message is correctly sorted, and each work order gives a technician clear first checks, parts to bring and how to leave the unit. | Every message is accounted for with the right priority, deadline, billing and hold, and each order gives a technician usable first checks and parts. |
| What holds it back | Some instruction boxes are dense, and the callbacks owed to customers sit inside batch sheet notes instead of standing out. | Small omissions only, such as not noting Tropic Swirl's card on file for work the warranty will not cover. | Instruction boxes are dense in places, and a few callbacks sit only in small batch-sheet notes. |
| Why this grade | All 23 messages are handled correctly, including the recall, warranty, leased machine, missing purchase orders and red-tagged fryer. It also links the broken hood fan to the fryer job, which many dispatchers would miss. Ready to print. | All 18 orders carry the right numbers, deadlines, billing and equipment details. It catches the recall, warranty, leased machine, duplicate and broken hood fan that busy dispatchers often miss, and it is ready to print. | It catches the traps most dispatchers would partly miss: duplicate call, free recall, warranty, leased dishwasher, missing purchase orders, same-day hospital deadline and hood fan affecting the fryer. It prints ready to use, one page per job. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every weekend message is accounted for. The 18 work orders match the customer files and company rules on priority, deadlines, billing and equipment. Each fits one page with clear technician instructions, so the stack can be printed now.
- **Nothing** (counts). All 23 messages are accounted for. Equipment, deadlines, billing and holds match the company's records and rules, and instructions are clear enough to act on. It prints one page per job, with Liam's boxes left blank.
- **Nothing**. Every weekend message is accounted for. The 18 work orders match the customer, equipment and history records, follow the company's rules on deadlines and billing, and give technicians clear, safe instructions. The stack can be printed as is.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The stack is ready to print: all 23 weekend messages are accounted for, and the 18 work orders have correct equipment, deadlines, billing and holds. Instructions are clear enough for a technician who never spoke to the customer. Nothing was found wrong.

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
| What it does best | Every message is sorted correctly, and each work order gives a technician specific first checks, parts to bring and how to leave the unit. | Every weekend message is sorted correctly, and each work order gives a technician specific first checks, parts, site access and how to leave the unit. | Every message is correctly sorted, and each work order gives a technician unit-specific first checks, parts to bring, safety notes and how to leave it. |
| What holds it back | Some instruction boxes are dense, and a few follow-ups, such as the freezer warming again, depend on someone acting on the cover message. | Some instruction boxes are dense, and a few suggested parts lists are broader than a technician may need to carry. | Instruction boxes are dense, with up to seven steps, so a technician has to read closely to find the key point. |
| Why this grade | All 23 messages are handled under the company's rules, including the recall, warranty, duplicate, leased and on-hold cases. It also links related problems, such as the broken hood fan and the fryer, which many dispatchers would miss. | It avoids the traps: duplicates, leased equipment, the recall, warranty, missing purchase orders and same-day hospital deadlines. The dates, numbers and billing I checked match the files, and it prints ready to use with callbacks flagged. | It catches the traps: the duplicate, recall, warranty, leased dishwasher, missing purchase orders and hospital same-day deadline. It also links the broken hood fan to the fryer job. Ready to print, with useful call-back notes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Message count: 11 Sunline + 5 email + 7 web = 23 messages. The batch sheet has 24 lines because the St. Brendan email makes two. All are present, in order received, with correct times and reference numbers.
- Numbering: 18 new work orders run ORL-26-04831 to 04848, continuing from last issued 04830. They follow order received, and two-unit messages follow the order the customer listed them.
- Dispositions: 04829 and 04830 are correctly EXIST, SL-60445 is DUP to 04838, and the hood fan and leased dishwasher are REFER with the right callback numbers and contacts.
- Script check of every asset tag's location, make, model, serial, install and warranty dates, site address, phone, zone, rate code and NTE against the workbook: no errors. The only differences are deliberate (recall \$0, project PO \$1,800, walk-in make/model split out).
- Respond-by times recalculated: P1 +4 hours = 09:12 and 09:41. Standard P2 = Tue 06/16 17:00. Lakeshore P2 = Mon 06/15 17:00. P3 = Thu 06/18 17:00. St. Brendan = On PO. P4 = customer's times. All correct.
- Type: the Timber Pointe combi is a recall (16 days after 05/28) and Tropic Swirl is under warranty to 02/19/2027. Sandhill #127 is compressor-only warranty, so billable with the end date noted. The Lake Conway walk-in is 40 days after the last repair, so billable. All correct.
- Related WO entries checked against the history for each unit: 03678, 04365, 03298, 03692 and 03469 are right, and none was missed on the same asset.
- PO, hold and overtime: blanket, ticket, FHM and project POs are right. Both school jobs are HOLD - PO. Overtime is Yes only on the two P1 calls and the approved Marlowe project.
- Problem text compared with the source messages: readings, times, food moves and workarounds match.
- Instructions and safety boxes read for trade sense: red tag, hood down, dry-firing the fryer, hard-piped fryer, flammable refrigerant, memory care escort and school screening are all handled correctly.
- All 19 PDF pages viewed: one page per work order, form layout matches DSP-04A, nothing cut off or overlapping, and tech/ETA and field completion are blank.
- Cover message claims checked against the stack and inputs: phone numbers, dates, WO numbers and the shared 13:30-16:00 Lakeshore window are all correct.

Inspector 2:

- Message count: 11 Sunline + 5 emails (one with two items) + 7 web requests = 23 messages and 24 lines; all are on the batch sheet in order received
- Dispositions: 18 NEW, 1 DUP, 3 EXIST, 2 REFER; each agrees with the standards, the WO history and the equipment ownership notes
- Numbering: last issued was 04830, so 04831 to 04848 in order received is right, with St. Brendan's two units in the order she listed them
- Equipment: checked tags, models, serials, install dates and warranty dates on 04832 to 04847 against the workbook by script, and 04831 by eye; all match
- Priority and respond-by: recalculated all 18, including P1 at 4 hours, after-hours P2/P3 counted from Monday 07:30, and Lakeshore same day; all correct
- Type: the Timber Pointe combi recall is within 30 days, the Tropic Swirl warranty is active to 02/19/2027, and the Sandhill #127 compressor-only warranty is correctly billed BIL with a note
- Billing: PO, NTE, rate code, overtime and bill-to checked against the Accounts tab and the requests, including Marlowe PO MO-4502 at \$1,800 and both St. Brendan holds; all correct
- Related WOs: searched the history for each asset; the five cited are correct and I found none missed
- Problem text: readings, times and workarounds compared with the source messages; they agree
- Instructions and safety: the red tag, hard-piped fryer, hood-down fryer, memory care escort and badge rules are handled correctly
- Layout: 19 pages, one work order per page, matches form DSP-04A; tech/ETA and field completion are blank; no clipped or overlapping text on the pages I viewed
- Cover message: phone numbers, dates, counts and WO references agree with the files

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 23 messages (11 phone, 7 web, 5 email) produce 18 new work orders, ORL-26-04831 to ORL-26-04848, numbered by time received after last issued 04830. The batch sheet has 24 lines because the St. Brendan email makes two work orders.
   - The work **agrees**
2. Number order: 04831 Sandhill #112 middle fryer C-105367; 04832 St. Brendan bottom oven C-107555; 04833 St. Brendan freezer gasket C-107570; 04834 Marlowe banquet dish machine C-106415; 04835 Lake Conway memory care ice machine C-106538; 04836 Timber Pointe combi C-107498; 04837 Tropic Swirl #2 soft serve C-107697; 04838 Sandhill #127 saute line cooler C-106127; 04839 Rooster & Rye #7 pressure fryer 3 C-107439; 04840 Cypress Cup #2 undercounter C-107909; 04841 Lakeshore hot well C-104296; 04842 Sandhill #118 ice machine C-105745; 04843 Marlowe disconnect/reconnect C-106428, C-106455, C-106459; 04844 Rooster & Rye #2 left open fryer C-106747; 04845 Lake Conway walk-in cooler C-106499; 04846 Fresh Harbor #5 grab and go case C-104839; 04847 Lakeshore booster heater C-104275; 04848 Timber Pointe halfway house ice machine, NEW - not on file.
   - The work **agrees**
3. Six messages get no number of their own: SL-60418 EXIST (ORL-26-04829, complete); SL-60437 and SL-60461 EXIST (ORL-26-04830, open for a motor due 06/16; freezer now 15, call back Monday morning); SL-60470 REFER (exhaust hood fan, not our work); WR-31003 REFER (leased dish machine, Brightwater Chemical 800-555-0143). SL-60445 is DUP, added to 04838 with both references and the earlier received time, Sat 15:30.
   - The work **agrees**
4. Priority and respond-by: P1 are 04844 (red tag RT-20618, by Mon 06/15 09:12) and 04845 (walk-in at 51, full, by Mon 09:41), four hours from receipt. P3 are 04840 and 04842, by Thu 06/18 17:00, and 04832 and 04833, On PO. P4 is 04843, Tue 06/23 22:00 and Wed 06/24 04:30. The rest are P2, by Tue 06/16 17:00, except Lakeshore 04841 and 04847, by Mon 06/15 17:00 under its service agreement.
   - The work **agrees**
5. Type: 04836 is REC, no charge, NTE \$0, related to ORL-26-04365 completed 05/28 by T-14, same steam fault 15 to 16 days later. 04837 is WAR, parts and labor through 02/19/2027, bill to Taylor, PO 'Mfr claim', NTE \$500. All others are BIL. 04838 is BIL with the compressor-only warranty through 08/15/2027 stated in the instructions.
   - The work **agrees**
6. Status: 04832 and 04833 are HOLD - PO because St. Brendan requires a PO for each job and has not sent them. The other 16 are RELEASE.
   - The work **agrees**
7. PO and NTE: Sandhill uses its ticket numbers SG-558102, SG-558127 and SG-558140 at \$750; Fresh Harbor #5 uses FHM-77213 at \$1,000; Lakeshore uses LRRH-26-0190 at \$2,500; the Marlowe dish machine uses MO-4471 at \$1,500; the Marlowe project uses MO-4502 at \$1,800 for both trips with overtime Yes. Rooster & Rye is \$600, Lake Conway \$1,500, Cypress Cup \$400 and the Timber Pointe ice machine \$1,000, each with the authorizing person's name or title. Overtime is also Yes on the two P1 jobs.
   - The work **agrees**
8. Useful related work orders from history: 04835 to ORL-26-03678, 04838 to ORL-26-03298, 04845 to ORL-26-03692 (contactor replaced 05/06, over 30 days so not a recall), 04847 to ORL-26-03469.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
