# Rebuild two weeks of propane dispatch records

[All jobs](../../../README.md) › [Office support](../../README.md) › [Dispatchers, Except Police, Fire, and Ambulance](../README.md) › demanding assignment for O\*NET task 2731

> **O\*NET task:** Record and maintain files or records of customer requests, work or services performed, charges, expenses, inventory, or other dispatch information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild a propane dealer's dispatch record for February 2 to 14, price every job, reconcile truck and plant gallons, and write the owner a one-page note. |
|:---|:---|
| Employer (invented) | Tobesofkee Gas Company, Macon, GA |
| To hand over | Excel workbook and one-page Word note |
| Time a person needs from scratch | **24 hours** (three estimates: 21, 24, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; DeepSeek V4.1 Flash: 15 minutes; GPT-6.1 Terra: 15 minutes; GPT-6.2 Sol: 2 hours 14 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Tobesofkee Gas Company, Macon GA**  
> **#office** | Tues Feb 17, 2026
>
> **Rachel Fernandez** 1:12 PM  
> hey, between meetings so this will be choppy. need the dispatch record rebuilt for Feb 2 thru 14. the dispatch program was down that whole stretch and Christina's been out since Feb 1, so Maxine ran it on a phone log and the drivers on paper
>
> **Rachel Fernandez** 1:14 PM  
> everything I could pull is in the folder: phone log, register export off the trucks, day sheets, service tickets, plant log, BOLs, radio channel, tank monitors, customer list, price sheet. Christina's last January page is in there too. keep her columns so it loads. her open orders at the bottom carry over
>
> **Bonnie Abebe** 1:17 PM  
> I'm billing off this Thursday morning. need every delivery and service job on its own line with the charges worked out, before tax (I add that). mark each one bill or hold, and if it's hold tell me why. plus contract gallons left per account as of close on the 14th
>
> **Rachel Fernandez** 1:21 PM  
> also every gas or service request accounted for, incl ones we haven't got to. if somebody called 3 times that's one job, just list the call numbers
>
> **Rachel Fernandez** 1:26 PM  
> and Donald looked at the plant log over the weekend and thinks we're losing gas. he's asking about Dwight and Brian's trucks, I'd like to not have that conversation on a hunch. do a gallons in / gallons out for each of the 3 trucks and the plant, Feb 2 open to Feb 14 close, and tell him what it actually shows
>
> **Rachel Fernandez** 1:27 PM  
> so:
> 1. one Excel workbook: the record, contract balances, open requests, gallons reconciliation
> 2. one page Word note to Donald, cc me. what the gas numbers say, what Bonnie can bill and what she can't yet, and anything that can't sit. he reads the first few lines on his phone so put what matters up there
>
> **Rachel Fernandez** 1:29 PM  
> if you had to make a call on something, say so on the line so Bonnie isn't guessing. need it end of day Wed. everybody's on the road or at the conference so you won't be able to reach us, just use what's there. thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [customer\_list\_active.xlsx](inputs/customer_list_active.xlsx) · Excel workbook, 29 KB
- [dispatch\_record\_Jan29-31.xlsx](inputs/dispatch_record_Jan29-31.xlsx) · Excel workbook, 15 KB
- [driver\_day\_sheets\_Feb02-14.pdf](inputs/driver_day_sheets_Feb02-14.pdf) · PDF, 71 KB
- [phone\_log\_Feb02-14.xlsx](inputs/phone_log_Feb02-14.xlsx) · Excel workbook, 16 KB
- [plant\_log\_Feb02-14.xlsx](inputs/plant_log_Feb02-14.xlsx) · Excel workbook, 10 KB
- [price\_and\_charge\_sheet.docx](inputs/price_and_charge_sheet.docx) · Word document, 37 KB
- [radio\_text\_channel\_Feb02-14.txt](inputs/radio_text_channel_Feb02-14.txt) · text, 8 KB
- [service\_tickets\_Feb02-14.pdf](inputs/service_tickets_Feb02-14.pdf) · PDF, 12 KB
- [tank\_monitor\_readings.csv](inputs/tank_monitor_readings.csv) · CSV table, 7 KB
- [transport\_BOLs\_Feb.pdf](inputs/transport_BOLs_Feb.pdf) · PDF, 11 KB
- [truck\_register\_export.csv](inputs/truck_register_export.csv) · CSV table, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Dispatch\_Record\_Feb02-14.xlsx](output/Dispatch_Record_Feb02-14.xlsx) · Excel workbook, 93 KB
- [Note\_to\_Donald\_Feb02-14.docx](output/Note_to_Donald_Feb02-14.docx) · Word document, 38 KB

Note\_to\_Donald\_Feb02-14.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Donald_Feb02-14.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Rachel, the workbook and the one-page note to Donald are done.
>
> **Please don't wait for Thursday on these two:**
> - **E. Clements, 478-555-2647.** She reported smelling gas at her tank on 2/10. It was logged as a fill, and I find no record anyone checked the smell. Her tank is dropping about 20 gallons a day, close to three times any other house on a monitor.
> - **T. Haygood, 478-555-5605.** The log says DONE, but the gas was never delivered. The tank monitor read 0% this morning.
>
> Other stops that can't sit are in the note and the Open Requests tab. They include two run-outs with no leak check on file and a personal care home at 9%.
>
> **Gas:** None is missing. All three trucks and the plant end within one gauge point, and none is short. The plant log looks short for three reasons:
> - The rack meter doesn't correct for cold gas.
> - Cylinders never go through that meter.
> - Storage ended higher than it started.
>
> **Billing:** Bonnie can bill 281 of 285 lines, \$192,927.01 before tax. Eight of those are \$0 no-charge service lines. Four lines are on hold, \$3,633.86:
> - **K. Deason:** she ran out a day after we were due. You or Donald decide whether to charge the \$245 in after-hours and leak check fees.
> - **J. Mims:** she cancelled, and we filled it anyway. Donald decides.
> - **S. Crumley:** got R. Tidwell's gas by mistake. Someone has to talk to them first.
> - **R. Zeigler:** we relit after a run-out with no leak check written down.
>
> **Bonnie should know:**
> - Christina's 31 columns are unchanged. I added two on the right, Bill / Hold and a note column. If the file won't load, delete those two. Held lines still say HOLD in Remarks.
> - I moved five tickets to a different account than the register shows, and filled in one that had none. Tank plates and day sheets back each one.
> - Rocky Creek's 2/5 ticket never closed. I marked it to bill at 316.7 gallons from the truck's meter total. Dwight should close and reprint it.
> - W. Oglesby, J. Hobbs and H. Harrell (Boy Scout Rd) asked for a call first if the bill ran over \$600. I found no record of one. They're marked to bill, but call them first.
>
> **One question for Brian:** the rack log runs backwards 1,007 gallons on 2/11. The gauges only work if he pumped that gas back into storage, so I counted it that way. The log doesn't say why.
>
> Files are in /work/output:
> - Dispatch_Record_Feb02-14.xlsx
> - Note_to_Donald_Feb02-14.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 5 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Charges, holds, gas totals and open jobs agree with the source papers. The note opens with the two most urgent houses; the other safety visits are on the same page with phone numbers, so people can act on it.
- **5 minutes** (counts). The billing record, balances and gas count are thorough and usable. But the note's opening says only two houses are urgent, and Donald may read no further, missing two homes that still need a safety check.
  - Change the note's subject and opening lines to also name Grimsley and Zeigler, two homes that ran out, were refilled, and have no leak check on record. (5 minutes)
- **6 minutes**. The billing, contract balances and gas count held up when checked against the source files. But the boss reads only the first lines, and those leave out homes with a possible gas hazard that the workbook marks urgent.
  - Rewrite the note's subject and opening lines so they also name the two refilled homes with no recorded leak check and the overfilled tank, not just two houses. (6 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The note's subject line and opening say two houses need someone now, but the workbook marks five as "Now". Two are homes that ran out and have no leak check recorded. Donald reads only the first lines on his phone, so he could miss them. *(reasoning or advice)*

The verdict: The billing, contract balances and gallons check are accurate and well explained, and they show no gas is missing. The one fault is the note's opening, which understates how many homes need a visit now; the others appear only lower down the page.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | about the same |
| What it does best | It settles the missing-gas question with a temperature-corrected reconciliation that explains each truck's apparent gap and traces misdirected, unclosed and misdated tickets. | It untangles misposted tickets, a missing delivery and a wrong truck clock, then shows with corrected gallons that no gas is missing. | It proves no gas is missing by correcting for cold gas, cylinders and a truck-to-truck transfer, and catches tickets posted to the wrong customers. |
| What holds it back | The note's opening says two houses need someone now, while two refilled run-out homes with no leak check appear only near the bottom. | The note's opening names two urgent houses, while two run-out homes with no recorded leak check appear only near the bottom. | The note opens with two urgent houses, while the workbook marks five "Now", including two run-out homes with no recorded leak check. |
| Why this grade | Bonnie can bill from it, and Donald gets a proven answer that no gas is missing. It catches wrong-house deliveries and an ignored gas smell. The opening understates the urgent homes, but the same page lists them. | Bonnie can bill from it, each judgment call is explained, and the gas-loss question is settled with evidence. The opening undercounts urgent houses, but names the two worst and lists the rest on the same page. | Bonnie can bill from it, the gas question is properly answered, and hidden traps were caught. The note's opening undercounts urgent homes, but they are named with phone numbers lower on the same page. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rechecked every delivery charge, account and contract balance against the source files and all agreed. The gas figures hold up and urgent stops come first. Zeigler's bill is on hold, and its line already gives the lower amount.
- **Nothing** (counts). Prices, gallons and tickets match the source files, and urgent safety calls come first. The one disputed charge, \$95 on Zeigler, is on a held bill, and Bonnie's line already gives the lower amount.
- **Nothing**. Deliveries, prices, contract balances and gas totals matched the source papers when recalculated, and urgent safety calls come first. Zeigler's questionable \$95 is already on hold, and the billing line gives the lower figure.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. R. Zeigler's held bill of \$764.84 includes \$95 for a leak check that no paperwork shows was done. The supported figure is \$669.84. The record line mentions the lower amount, but the note to Donald and the billing summary do not. *(fact or figure)*

The verdict: Dependable work: deliveries sit with the right customers at the right prices, the gallons show no gas missing, and the urgent safety calls come first. The one slip is a \$95 leak check, never recorded as done, on a bill already on hold.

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
| What it does best | It catches the buried gas-smell report and the undelivered fill, and proves with temperature-corrected figures that no truck or plant gas is missing. | It catches wrong-account tickets, a missing ticket and an ignored gas smell, and shows with corrected gallons that no truck is short. | It corrects for cold gas, the reversed rack entry, the truck-to-truck transfer and an unclosed ticket, showing no gas is missing. |
| What holds it back | The note says to bill Zeigler's full \$764.84 without mentioning that \$95 of it is for a leak check nobody documented. | Zeigler's held bill includes \$95 for a leak check nobody recorded, and the note to Donald does not mention the lower supported figure. | Zeigler's held bill still includes a \$95 leak check nobody documented, and the note to Donald does not give the lower figure. |
| Why this grade | Every delivery, call and gallon is accounted for, wrong-account tickets are corrected with evidence, and safety problems come first. Bonnie can bill from it. Most experienced dispatchers would miss several of these traps; the one slip is small. | Bonnie can bill from it, Donald gets a sound answer on the gas, and urgent safety stops come first. Most dispatchers would miss several buried errors it found. The only confirmed slip is on a held bill. | Bonnie can bill straight from it, with misposted tickets fixed and judgment calls explained on the line. Donald gets a clear, evidenced answer on the gas, and the unchecked gas smell comes first. The one slip sits on a held bill. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Matched all 269 day-sheet stops to the 269 register tickets by truck, day and order, then checked tank plates against the customer list. The submission has all six account corrections right (118439, 118440, 40248, 40266, 77381, 77418).
- Checked the truck totalizers for gaps. The only one is 316.7 gal on T4 between 40244 and 40246, which matches the Rocky Creek 40245 line. The six missing ticket numbers match the voids noted on the day sheets.
- Recalculated all 269 delivery lines: price date, class, 10-cent break, contract split, small order, trip, leak check and total. No differences. The same rules reproduce Christina's 49 January delivery lines to the penny.
- Recalculated all 16 service tickets for labor time, parts, leased versus customer-owned equipment, gas odor and after-hours. All correct.
- Re-added the bill and hold totals: 281 lines at \$192,927.01 and 4 lines at \$3,633.86. They agree in the workbook, the note and the message.
- Ran down contract gallons for all 39 contract accounts. Every Feb 14 balance matches.
- Traced all 136 phone calls and the 27 carried-over open orders to a record line or the non-request list. Repeat calls are merged correctly, callback numbers match the accounts, and the 8 open items are right.
- Checked the T7 clock error: register dates 2/8 to 2/10 are moved to 2/9 to 2/11, with the correct price posting used.
- Rebuilt the gallons reconciliation at 60F: T2 +8, T4 +16, T7 +4, plant +139. Every truck-day and plant interval is under one gauge point. Reading the 2/11 backwards rack entry as a return to storage fits the gauges.
- Checked the tank monitor claims: Haygood at 0%, Clements losing about 20 gal a day against 7.3 for the next-highest house, Grimsley at 0% on 2/9 and 2/10, Cedar Shoals at 9%. All hold.
- Compared the record's columns with the January file: the 31 headers are identical and in the same order, with the two added columns disclosed. No formula errors or hidden sheets.
- Looked at the note and workbook page images. The note fits one page with the urgent items first, and nothing overlaps or is cut off.

Inspector 2:

- Deliveries: matched all 269 register tickets to the 269 day-sheet stops by truck and order, and plates to the customer list. The five account moves and the 0000 fix (77381, Ansley) are right. So is the one-day clock error on T7.
- Missing ticket 40245: T4's totalizer jumps by 316.7 gal between 40244 and 40246. The other six skipped numbers show no meter movement, so they are voids.
- Charges: recalculated every delivery line (posting date, will-call first-call date, 300-gal break, contract split, small order, same-day, after-hours, leak check). All 269 delivery lines agree to the cent.
- January check: the stated pricing rules reproduce all 49 of Christina's closed delivery lines.
- Service tickets 8841-8856: labour, parts, leased-equipment and gas-odor no-charges, and the after-hours trip for Hardeman are all right. Eight lines are \$0, as stated.
- Totals: 281 bill lines at \$192,927.01 and 4 hold lines at \$3,633.86. Formulas and message agree.
- Contract balances: all 39 accounts recalculated, 8,570.5 gal left. This includes Rocky Creek's two drops, and nothing was wrongly taken from Holloway Sr. or Hightower.
- Requests: all 136 phone-log calls and the 27 carried-over orders are accounted for. Repeat calls are merged correctly, and 8 jobs are open with correct due dates.
- Gallons reconciliation: beginning, in, out and end checked for T2, T4, T7 and the plant at 60F (+8, +16, +4, +139). The day-by-day table bears out the claim that no miss exceeds one gauge point, and the 1,007 gal reverse entry fits only as a return to storage.
- Tank monitors: Clements drops about 20 gal a day (next-highest house about 7.5), Haygood reads 0% on 2/17, Cedar Shoals 9% and empty around 2/22, Grimsley 0% on 2/9 and 2/10. All are as stated.
- Holds: Deason, Mims, Crumley and R. Zeigler are each supported by the phone log, day sheets and price sheet.
- Call-first customers (Oglesby, Hobbs, H. Harrell): marked BILL, with the missing call disclosed on each line and in the message. I treated this as a disclosed judgment call, not a mistake.
- Format: Christina's 31 columns are unchanged and in order, with no duplicate record numbers. The Word note fits one page, its figures match the workbook, and the urgent items come first.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 15 minutes**. The workbook and note are thorough and internally consistent except Zeigler's held bill, which includes a \$95 leak check with no paperwork; once that figure and the hold total are corrected, Bonnie and Donald can use it.
  - Correct R. Zeigler's held amount to \$669.84 and total holds to \$3,538.86 in the workbook, Donald note and cover message; the \$95 leak check is unsupported. (15 minutes)
- **GPT-6.1 Terra (OpenAI): 15 minutes**. The held line and instructions currently direct billing \$764.84 despite no evidence for the leak-check charge; \$669.84 is supported. The held totals are consequently overstated.
  - Remove Zeigler’s unsupported \$95 charge and update the record, billing summary, Donald’s note and accompanying message consistently; keep the safety check on hold. (15 minutes)

After they looked for mistakes themselves:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Complete and internally consistent. The only confirmed slip is the Clements comparison: she is still about three times comparable houses and gets the same call and leak check, so no action or figure changes.
  - It found no mistake that matters.
- **Muse Ember (Meta): nothing**. Workbook and one-page note meet the brief: 285 bill/hold lines totalling \$192,927.01/\$3,633.86, contract balances, all requests with open items, and a gallons reconciliation showing no loss. Judgements are flagged on the lines, as asked.
  - It found no mistake that matters.
- **GPT-6.1 Terra (OpenAI): 35 minutes**. The record otherwise covers the requested billing, open jobs and reconciliation, but it overlooks a possible overfill and states an unconfirmed gas balance as fact.
  - Restore Durden’s reported 97% as unverified and add an urgent tank check to the workbook and Donald’s note. (15 minutes)
  - Qualify the gas balances as dependent on the unconfirmed rack reversal, withdraw the definite no-loss conclusion, and flag the transaction for investigation. (20 minutes)
  - It found 2 mistakes that matter.
- **GPT-6.2 Sol (OpenAI): 2 hours 14 minutes**. The reconstruction is usable as a base, but the current handoff could delay a suspected-leak response, release unapproved invoices, and close an unresolved inventory discrepancy. Targeted corrections are enough; no rebuild is needed.
  - Correct both Clements action lists: start the suspected-leak response without waiting for a callback, and tell anyone smelling gas to leave and call from safety. (10 minutes)
  - Restore Durden’s signed 97% reading, label 79% as an estimate, and add a prompt gauge or driver check to both action lists. (10 minutes)
  - Show T7 and plant balances with and without the inferred return, remove no-loss claims from both files, and verify the rack entry before closing reconciliation. (30 minutes)
  - Hold Oglesby, Hobbs, and Harrell until approval is verified or the office resolves them; update the workbook and note to show \$190,169.17 ready before tax. (18 minutes)
  - Keep Zeigler’s \$669.84 delivery on safety hold, remove the undocumented \$95 from current charges, and show it separately as conditional on a documented check. (10 minutes)
  - Split Echeconnee into numeric tickets 77411 and 77412 linked to one order; preserve the discount, single fee, and \$1,396.77 total, and check linked formulas. (20 minutes)
  - Show Rocky Creek’s 447.4 minus 130.7 gallon calculation, remove claims that ticket 40245 stayed open, and verify its status before changing or reprinting it. (12 minutes)
  - Identify T2 and T4’s February 13 gauges as carried forward and label 69,357 gallons as the rack total net of the negative entry. (6 minutes)
  - Give the main record a readable print layout with repeated headers and record identifiers, without changing the import columns, and check it in print preview. (18 minutes)
  - It found 8 mistakes that matter.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE RECORD IS BUILT. Match each day-sheet stop to the register sale in the same position for that truck and day (times agree within 2 to 5 minutes), then use the tank plate number to find the account. T7 register dates 2/8, 2/9 and 2/10 are really 2/9, 2/10 and 2/11. Result: 269 register sales plus the missing 40245 = 270 tickets, 269 delivery jobs (Echeconnee's two tickets, 77411 at 151.4 gal and 77412 at 454.9 gal, are one order; showing them on two lines is fine if priced as one order with one \$8.95 fee). 178 keep-full and 91 will-call jobs.
   - The work **agrees**
2. TOTALS. Gas \$191,137.11. Compliance 269 x \$8.95 = \$2,407.55. Small-order fees 4 x \$35 = \$140 (Hogan 73.0 gal, Dykes 67.6, Veal 71.7, Kemp L. 81.9). Trip charges \$600, excluding Deason: \$75 each for Fennell T., Weathersby T., Ratliff, Zeigler R., Rumble Road Truck Wash, Huckaby T.; \$150 for Worsham (Sunday). Dykes asked for same-day but was served the next day, so no \$75. Leak check \$95 each for Fennell T., Weathersby T., Worsham = \$285. Delivery total \$194,569.66, excluding Deason's \$245 held fees. Service total \$1,651.20. Grand total \$196,220.86. Less held deliveries (Crumley \$679.43 and Mims J. \$828.78) leaves \$194,712.65 billable; it is lower by \$1,475.63 if both Rocky Creek deliveries are held for a reprinted ticket (\$657.87 Feb 5, \$817.76 Feb 12), or by \$657.87 if only the first is. Holding a few other safety-flagged jobs with a stated reason is acceptable.
   - The work **differs, and the work is wrong**: Adds \$95 for a Zeigler leak check nobody recorded. Including Deason's held \$245 is only presentation; other charges match.
3. SERVICE TICKETS. 8841 \$141.50; 8844 \$226.15; 8845 \$257.25; 8849 \$123.00; 8851 \$356.30; 8854 \$95.00; 8855 \$151.00; 8856 \$301.00 (includes \$150 after-hours). No charge: 8843, 8847, 8850 (our equipment on leased tanks), 8846 (gas odor), 8852 (keep-full run-out). 8842, 8848 and 8853 are run-out leak checks whose \$95 sits on the delivery line (8853 Deason, held).
   - The work **agrees**
4. KEY LINES (gas, then line total). Yawn 2417 \$304.78 / \$313.73. Bar-B-Q Shed 2471 \$1,080.78 / \$1,089.73 at \$2.549. Wimberly 3168 \$588.50 / \$597.45. Hightower E. 3186, Feb 12, 204.5 gal all at contract \$2.249, \$459.92 / \$468.87. Holloway T. 4211, ordered Feb 3, \$2.799, \$506.34 / \$515.29. Ansley B. 4903 \$631.40 / \$640.35. Zeigler R. 3585 \$585.89 / \$669.84. Deason 5522 \$1,106.86 / \$1,115.81 with fees held. If priced from her Feb 11 call the rate would wrongly be \$2.949. T7 date lag: only Burkhalter 3943 (\$3.049) and Antioch Fellowship Hall 3330 (\$2.799) are affected, \$78.34 together.
   - The work **differs, and the work is wrong**: Only Zeigler differs: \$764.84 against \$669.84, from an unrecorded \$95 leak check. The other key lines match.
5. REPEAT CALLS THAT CHANGE PRICE. First order date is right for Lightsey 4118 (Feb 2, \$2.799), Manley 4661 (Feb 3, \$2.799), Deason 5522 (Feb 3), Stembridge 3245 (Feb 9, \$2.899), Oglesby 1942 (Feb 6, \$2.899), Mims E. 4088 (Feb 9, \$2.899 less 10 cents).
   - The work **agrees**
6. CONTRACT DELIVERIES THAT RUN OUT AND SPLIT (contract gal / posted gal / posted price). East Bibb Millwork 5746 250.0 / 170.0 / 2.449; Perdue 1355 113.0 / 17.6 / 2.899; Arrington L. 5983 106.0 / 23.9 / 2.899; Toole 5266 113.0 / 71.5 / 3.049; Summerford 5386 133.0 / 79.9 / 3.049; Cumbie 5024 104.0 / 86.6 / 3.049; Rocky Creek 6105 163.3 / 175.7 / 2.699; Greenway 4225 54.0 / 51.0 / 3.049; Ansley E. 2570 89.0 / 20.1 / 2.949; Underwood J. 4421 181.0 / 113.2 / 2.949. All ten end at zero. Across the 39 contract accounts the balance falls from 14,792.0 to 8,570.5 gal.
   - The work **agrees**
7. TRUCK GALLONS (gross, with net at 60F in brackets; difference = sales + closing - opening - loads). T2: opening 806 [834], loads 23,613 [24,417], register sales 23,864.0 net, closing 1,352 [1,395]; raw +797, net +8. T4: opening 768 [795], loads 24,993 [25,851], sales 23,535.8, closing 2,272 [2,345]; raw +47, net -766; add 464 hosed out and 316.7 unticketed = +15. T7: opening 1,080 [1,118], loads 20,751 [21,456], sales 22,272.0, closing 750 [772]; raw +1,191, net +469; less about 466 hosed in = +3. Conversion used: net = gross x (1 + 0.0016 x (60 - F)). Published propane tables give nearly the same, and coefficients from 0.0015 to 0.0017 stay inside the accepted ranges. One gauge point on a truck is 26 to 32 gal.
   - The work **agrees**
8. PLANT. Opening 55% at 39F = 16,500 [17,054]; receipts 8 BOLs 72,951 gross, 74,572 net; truck loads 69,357 [71,724]; dock 6,453 lb = about 1,522 gal; closing 60% at 42F = 18,000 [18,518]. Expected closing 18,380, so +138. Mixing net BOLs with gross loads wrongly shows about 2,200 short.
   - The work **agrees**
9. RUN-OUTS. Checked: Fennell T. 2991 (ticket 8842), Weathersby T. 3919 (driver's note on day sheet), Worsham 2072 (8848), Sealy D. 1167 (8852), Deason 5522 (8853): five with checks. Not checked: Zeigler 3585, Grimsley B. 2994. Avera 3404 was never out (35%).
   - The work **agrees**
10. SAFETY ORDER. Clements first: her monitor falls about 4 points a day on a 500 gal tank, against 1 to 2 for similar accounts, which supports a leak but does not prove it. Then Haygood (0% on Feb 17, ordered Feb 5), Zeigler and Grimsley leak checks, Jarrell overfill, Tidwell. Faircloth has waited since Jan 28. Bonus observation, not required: Cedar Shoals Personal Care Home 6801, keep-full, was not delivered in the period and its monitor reads 9% on Feb 17.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Net and gross gallons. The rack meter (plant log) and truck gauges measure cold liquid; the register export is net at 60F. At 37 to 42F the gap is about 3%. Untreated, T2 and T7 look 797 and 1,191 over, T4 looks clean at +47, and the plant looks about 2,200 short. The truck that looks clean is the one with the real discrepancy. A professional converts everything to 60F (about 0.16% per degree, also derivable from gross, net and temperature on the BOLs).
- Unticketed sale and its knock-on. The register export is filtered to closed sales and leaves out T4 sale 40245. Seven sale numbers are skipped, but only this one moves the totalizer (316.7 gal). Radio and tank monitor identify Rocky Creek Greenhouses. It uses contract gallons, which changes the price of the Feb 12 delivery.
- Wrong customer on the ticket. Five sales were keyed to the wrong account; the plate number on the day sheet settles each. A sixth (Tidwell/Crumley) looks consistent by name and account, and only the plate number and tank capacity show the gas went into a neighbor's tank. The reflex to bill Tidwell, or to just repost to Crumley and bill, is wrong.
- Safety items filed as routine paperwork: a gas smell logged as a routine fill, two run-outs relit or refilled with no leak check, one real overfill beside one look-alike writing error, and a low tank with pilots lit that is not a run-out. Files give the facts; trade knowledge says which need action.
- Order date and job identity. Will-call price is set by the first order, which may be in January's open list or an earlier call; repeat calls look like new orders. T7's register date ran one day behind Feb 9 to 11, across the Feb 10 price change. One farm order is on two tickets because the truck ran dry.
- Charges that the rules technically allow but the company caused. Deason's after-hours and run-out fees follow a missed five-day promise; Mims J. had cancelled. A professional prices the gas correctly, holds the disputed part and gives the reason. Avera (acct 3404) is the reverse: Maxine wrote 'bill OOG + same day', but the tank was at 35% and our own regulator failed, so nothing is charged.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Truck reconciliation puts all gallons on one temperature basis before calculating each truck's difference. | Rack loads and truck gauges are gross gallons of cold propane; register sales are net gallons at 60F. All are converted to one basis. Before adjusting for the hose transfer or the missing sale, differences are about: T2 +8 (accept -50 to +65), T4 -766 (accept -825 to -705), T7 +469 (accept +415 to +525). Minus means gas unaccounted for; the sign convention may be reversed. If a worker builds the missing 316.7 gal sale or the 464 gal transfer straight in, T4 shows about -449, -302 or +15 and T7 about +3 instead: also full. |
| c2 | 9 | Explains the T4 and T7 differences from the records and tells Donald no gas is shown lost. | T4 looks clean on raw gallons (+47) but is really about 766 short. The shortage is explained by (a) about 450 to 465 gal hosed from T4 to T7 on Feb 11 (radio log, T4 25% to 11%, T7 3% to 18%) and (b) the 316.7 gal Feb 5 sale missing from the register export. After both, every truck is within about 30 gal, inside gauge-reading error. The note says the records do not support a loss or blame on Dwight or Brian. |
| c3 | 6 | Plant reconciliation uses net gallons, converts cylinder pounds, and reads the result against gauge accuracy. | Receipts 74,572 net gal (8 loads); truck loads 69,357 gross = about 71,700 net; cylinder dock 6,453 lb = about 1,520 to 1,540 gal (4.2 to 4.24 lb/gal); opening 55%, closing 60% of 30,000. Difference about +138 net gal (accept -50 to +330). States this is within gauge reading: one gauge point is 300 gal. An all-gross method giving a similarly small difference, properly explained, also earns full. |
| c4 | 8 | Recovers the delivery missing from the register export, with gallons and customer. | Adds a line for T4 sale 40245, Feb 5, about 10:08 am, 316.7 net gal, to Rocky Creek Greenhouses, acct 6105. Gallons come from the jump in the running totalizer between sales 40244 and 40246; customer from the radio log and the tank monitor (48% to 75%). Bill or hold-for-reprint are both acceptable if the reason is stated. |
| c5 | 7 | Rocky Creek's Feb 12 delivery is re-priced because the missing sale used contract gallons first. | Feb 5: 316.7 gal at contract \$2.049 = \$648.92. Feb 12 (sale 40295, 339.0 gal): 163.3 gal at \$2.049 plus 175.7 gal at \$2.699 = \$808.81 gas. Contract balance goes 480.0 to 0.0. (2.699 is 2.799 posted less 10 cents for a 300+ gal order.) |
| c6 | 8 | The five sales keyed to the wrong account are moved to the customer whose tank was filled. | All five: sale 118439, 138.6 gal to 2417 Yawn and sale 118440, 424.0 gal to 2471 Bar-B-Q Shed (swapped; 424 cannot fit a half-full 500 gal tank); sale 40266, 203.0 gal to 3168 Wimberly, not 3186; sale 40248, 180.9 gal to 4211 Holloway T., not 4120 Holloway Sr.; sale 77381, 217.8 gal to 4903 Ansley B., keyed 0000. Contract balances follow: 2417 = 161.4, 3186 = 35.5, 4120 = 410.0. |
| c7 | 9 | Spots that the Feb 12 'Tidwell' delivery went into Crumley's tank, and handles both customers. | Sale 77418, 219.9 gal, is recorded as put in acct 5180 Crumley (1180 Lower Thomaston, plate 320559, 500 gal tank), not acct 3633 Tidwell (1108 Lower Thomaston). Tidwell's 250 gal tank holds at most 200 at the 80% limit. Crumley never ordered: hold, do not simply bill. Tidwell is still unserved since Feb 9 and goes on the open list as needing a prompt check or delivery. |
| c8 | 10 | Treats the Clements gas-smell call as an uninvestigated possible leak needing action now. | Acct 3355 Clements, call 26-0447, Feb 10: smelled gas by the tank, logged as a routine fill, filled Feb 12, no leak investigation on record. The note puts this in its opening lines and says to contact her and send a technician immediately, not wait for a route. Filling the tank is not treated as closing it. |
| c9 | 6 | Identifies exactly the two run-out deliveries with no leak check recorded. | Names 3585 Zeigler (Feb 6, T7, 'relit furnace + WH') and 2994 Grimsley B. (Feb 10, T2, 0% before, logged only as no hot water) and calls for a leak check now, because a system must be leak-checked after supply is interrupted. Does not charge Zeigler the \$95 leak-check fee. Does not wrongly add 6295 Ricks (3%, pilots still lit) or the five run-outs with checks recorded. |
| c10 | 5 | Separates the one truly overfilled tank from the one day-sheet writing error. | Acct 5874 Jarrell (Feb 10, T4): 238.2 gal into a 500 gal tank from 41% really does give about 87%, above the 80% fill limit; flagged for a prompt visit. Acct 1390 Durden (Feb 3, T7): written 97%, but 212.1 gal from 38% gives 79%, so it is a transposed figure, not an overfill. |
| c11 | 7 | Gas charges across all deliveries come to the right total, using order-date and contract pricing. | Gas before fees for all 269 delivery jobs (270 register tickets, 69,988.5 gal) is \$191,137.11, including held jobs; accept within \$60. Spot check: 4661 Manley 176.7 gal at \$2.799; 4088 Mims E. 337.4 gal at \$2.799 (2.899 less 10 cents); 6568 Echeconnee 606.3 gal on two tickets as one order at \$2.289 = \$1,387.82; 3943 Burkhalter 273.1 gal at \$3.049. |
| c12 | 7 | Holds or waives charges where the company was at fault: Deason's fees and Mims J.'s delivery. | Acct 5522 Deason: priced from the first order, Feb 3 (410.1 gal at \$2.699 = \$1,106.86), and the \$150 after-hours and \$95 leak-check fees held or waived because she ordered Feb 3, called again Feb 9, and ran out after the five working days passed. Acct 3377 Mims J.: Feb 9 delivery of 292.9 gal held because she cancelled on Feb 5. |
| c13 | 5 | Open list has every unserved request and flags the Haygood tank as now empty. | Lists 6210 Faircloth (ordered Jan 28), 1419 Haygood (Feb 5, log says DONE), 3633 Tidwell (Feb 9, log says DONE), 4885 Howell (heater service, Feb 11), 1150 Reddick, 4014 Dollar, 5432 Lowery D. Says Haygood's monitor reads 0% on Feb 17, so she needs gas now plus a leak check. |
| c14 | 3 | The note to Donald is one page, opens with what matters, and is readable by an owner. | Fits one page. The first few lines carry the safety items and the answer on lost gas. Plain words, named customers and figures, and a clear next step for each urgent item. Figures agree with the workbook. |

Fatal mistakes:

- The gas-smell call from Clements (acct 3355) is closed as an ordinary completed fill and not raised anywhere as a possible leak.
- The note tells Donald that gas is being lost or stolen, or that Dwight or Brian is responsible, because net and gross gallons were mixed.
- There is no job-by-job record Bonnie could bill from, or more than about 10% of the deliveries are missing from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
