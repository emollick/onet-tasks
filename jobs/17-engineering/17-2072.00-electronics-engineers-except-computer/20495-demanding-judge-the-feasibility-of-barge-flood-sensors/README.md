# Judge the feasibility of barge flood sensors

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › demanding assignment for O\*NET task 20495

> **O\*NET task:** Analyze electronics system requirements, capacity, cost, or customer needs to determine project feasibility.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide whether a barge line's wish list for wireless flood sensors can be met, and recommend what to build, where, at what cost and by when. |
|:---|:---|
| Employer (invented) | Carondelet Instrument Company, St. Louis, MO |
| To hand over | Word report of up to eight pages and an Excel workbook with live formulas |
| Time a person needs from scratch | **60 hours** (three estimates: 56, 60, 60) |
| Left for a person after the AI | **42 minutes**, so 98.8% of a person's time is saved (three judges: nothing, 42 minutes, 75 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Curtis Torres, Chain of Rocks Barge Line  
> **To:** Jessica Fields, Carondelet Instrument Company, St. Louis <jfields@carondeletinstrument.com>  
> **Date:** Tuesday, April 14, 2026, 7:52 AM  
> **Subject:** Void sensors, can we do this or not
>
> Hey Jessica,
>
> Good seeing everybody out at the yard last month. Keoni tells me the winter trial went well, so I figure it's time to quit talking about this thing and decide.
>
> I've attached two items from our side. One is the list of what we want, which Raul and I put together over a couple of lunches. The other is Raul's workbook with the loss log, the barge roster and the places our barges sit. You've already got the trial, the cost book, the river survey and the dates from your own people.
>
> What I need from you is a straight answer on whether this is doable. If it's a yes the way we wrote it, great. If it isn't, tell me what you'd build instead, which barges you'd put it on, what I'd be giving up off the list and why. I also need to know what it costs us over five years against what it would save us, and how many barges would really be running by March 1. If there's something you'd want to see proven before we spend the big money, say so and tell me what would count as proof.
>
> Two things, please:
>
> - A report in Word, eight pages or less. It goes to Sharon Santiago, our CFO, and I'll have it in front of me when she starts asking questions. She's sharp but she's not an electronics person, so put the answer up front. The technical reasons still need to be in there, because Raul will read every word.
> - An Excel workbook with the numbers behind it. Raul likes to change things and see what happens, so leave the formulas live.
>
> Our budget meeting is April 30, so if I had both by the 28th I'd be a happy man. If it goes well I can have a PO to you June 1.
>
> No need to be gentle. I'd rather hear no now than in two years.
>
> Thanks,  
> Curtis

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BH2\_breadboard\_current.csv](inputs/BH2_breadboard_current.csv) · CSV table, 222 KB
- [CRBL\_loss\_log\_and\_roster.xlsx](inputs/CRBL_loss_log_and_roster.xlsx) · Excel workbook, 37 KB
- [KL-336D\_cell\_datasheet.pdf](inputs/KL-336D_cell_datasheet.pdf) · PDF, 120 KB
- [LR10\_trial\_memo.docx](inputs/LR10_trial_memo.docx) · Word document, 83 KB
- [LR10\_trial\_uplinks.csv](inputs/LR10_trial_uplinks.csv) · CSV table, 2.2 MB
- [LTE-M\_river\_survey\_March2026.csv](inputs/LTE-M_river_survey_March2026.csv) · CSV table, 16 KB
- [Option\_pricing\_2026Q2\_revC.xlsx](inputs/Option_pricing_2026Q2_revC.xlsx) · Excel workbook, 18 KB
- [Options\_note.docx](inputs/Options_note.docx) · Word document, 37 KB
- [RE\_Chain\_of\_Rocks\_dates.eml](inputs/RE_Chain_of_Rocks_dates.eml) · email, 2 KB
- [Void\_sensor\_wish\_list.docx](inputs/Void_sensor_wish_list.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Void\_sensor\_numbers.xlsx](output/Void_sensor_numbers.xlsx) · Excel workbook, 154 KB
- [Void\_sensor\_report.docx](output/Void_sensor_report.docx) · Word document, 195 KB

Void\_sensor\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Void_sensor_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Void_sensor_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Curtis,
>
> No, not the way you and Raul wrote it. Yes to a smaller job. The report (six pages) and Raul's workbook are attached.
>
> **What we'd build:** a wired float in every void and one cellular hub per barge, on the 104 older hoppers (1989 to 1999) you plan to keep. That is where most of the money a sensor can save gets lost, and cellular is the only version that can reach barges in other people's fleets.
>
> | | Your list | What you'd get |
> |---|---|---|
> | Barges | 412 | 104 |
> | Cost over five years, per barge | \$2,000 | \$4,623 |
> | Total cost, everything in | – | \$481,000 |
> | Expected saving, your own money | – | \$548,000 |
> | Running by March 1 | 100 | 52 |
> | Check-ins | Every 10 minutes | Every 6 hours; alarms still go right away |
>
> **Things you should know before Sharon asks:**
> - **It's close to break-even.** The odds it pays for itself are about six in ten. At an 8% cost of money it comes out \$18,000 behind.
> - **The \$4 million is the gross figure.** Your share was \$2.63 million. About \$1 million of that was barges that went down too fast for any alarm.
> - **The winter trial wasn't as good as you may have heard.** The 99.2% counted a sensor as fine if it got through once a day. The real figure was 93%, and 65% on the lead barge when loaded. Sensors also dropped out in the cold.
> - **The cellular hub isn't proven.** As first drawn, it would not have run on its own battery. We have a fix, but it hasn't been tested.
>
> **Proof before the big money:** a cold bench test comes first, then four pilot barges this fall. The report says what counts as a pass. You'd commit up to \$252,000 on June 1, and most of that is gone if the pilot fails. The other \$182,000 waits until November 9.
>
> **What I assumed:**
> - Nine in ten catchable leaks end in a save.
> - Water reaches 6 in. about 15% of the way to sinking.
> - A small yearly allowance covers damaged hubs and floats.
>
> These are my judgment, not measurements. They are yellow cells in the workbook, so Raul can change them.
>
> **What I need from you:**
> 1. Who answers the alarm at 2 a.m., and will the other fleets send a pump when that person calls? The savings depend on it.
> 2. Can you ask your insurer or surveyor whether a box inside a grain hopper needs a dust rating? That isn't in the price.
>
> Files are in output/:
> - Void_sensor_report.docx
> - Void_sensor_numbers.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It gives a clear answer, sound costs, dates and tests, and tells the finance chief plainly to treat it as break-even and unproven. The known slips sit in side options or rarely changed settings and alter no decision.
- **42 minutes** (counts). The answer, the choice of barges, the costs and the proof tests are sound and clearly put. A few figures the finance chief or Raul may rely on are too rosy or break when changed, and are quickly fixed.
  - Reword the "six chances in ten" of paying for itself in the report, message and workbook: it assumes the untested hub works and nine in ten leaks are saved. (12 minutes)
  - Correct the claim that ordering on May 4 gets 70 barges running by March 1 to 64, and add the eight-week wait for floats to the schedule sheet. (15 minutes)
  - Fix the yearly cash table so it follows the number of years chosen, because it always assumes five and gives a wrong present value otherwise. (15 minutes)
- **75 minutes**. The recommendation, main costs and March 1 count hold up and answer what was asked. But the finance chief would see overstated odds, and a few side figures and one adjustable workbook setting are wrong. All are quick fixes.
  - Say beside the six-in-ten odds, in the report, message and workbook, that they assume the untested hub works and nine in ten leaks are saved, so true odds are lower. (15 minutes)
  - Correct the claim that ordering on May 4 gets 70 barges running by March 1 to 64, and add the eight-week float wait to the schedule sheet. (20 minutes)
  - Reprice the tank barges, since 36 have twelve compartments and one hub takes only ten floats, and state that limit in the report and workbook. (25 minutes)
  - Make the workbook's yearly cash table follow the number of years entered, because it always divides by five and gives a wrong present value otherwise. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The finance chief is told the system has about six chances in ten of paying for itself. That counts only luck in leak numbers and sizes, and assumes the unproven hub works and nine in ten leaks are saved. The true odds are lower. *(reasoning or advice)*
2. Fitting the 72 tank barges is priced at about \$197,000 with one hub each. A hub takes ten floats, and 36 of those barges have twelve compartments. They need a second or redesigned hub, so the cost is understated and the limit goes unmentioned. *(fact or figure)*
3. The report says ordering on May 4 would get 70 barges running by March 1. Under its own plan, floats are ordered only after the pilot and take eight weeks, so the figure is 64. The schedule sheet leaves out that wait. *(fact or figure)*
4. The workbook invites the user to change the number of years, but the yearly cash table always divides by five. At seven years it shows a present value of about \$148,000 when the right figure is about \$108,000. *(does not work)*

Slips that would do no harm:

1. The comparison table lists the deck radio sensors with a cold-weather fix, but their \$1,536,000 cost leaves that fix out and the report does not say so. Including it makes that option look slightly worse; the recommendation stands. *(missing)*

The verdict: A clear, honest answer: no to the full list, yes to 104 older barges, with costs, savings and dates that check out. Its payback odds are oversold, and the tank-barge cost, early-order date and one workbook setting are wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It reworks the raw trial, battery and loss data to expose hidden failures, then gives a clear no, a smaller yes, and measurable proof gates. | It exposes the misleading trial result, the hub's battery flaw and the uninsured share of losses, then turns them into a clear, staged recommendation. | It gives a blunt, well-supported no to the list and yes to 104 older hoppers, exposing the misleading trial figure and the hub's battery fault. |
| What holds it back | The six-in-ten payback odds count only luck in leaks, so the finance chief sees a rosier chance than the unproven hub justifies. | The six-in-ten payback odds count only luck in leaks, so the finance chief gets a rosier figure than the unproven hub justifies. | The six-in-ten payback odds count only luck in leaks, so the finance chief sees better chances than the unproven hub justifies. |
| Why this grade | It answers every question up front and finds problems most engineers would miss, such as the battery that cannot run the radio. Its errors touch side options and the odds, not the recommendation, which it already calls break-even. | It answers every question up front, catches problems most engineers would miss and says plainly the deal is break-even. The confirmed errors touch side options, the stated odds and one workbook setting, not the recommendation. | It answers every question up front, catches traps most engineers would miss, and gives measurable proof tests. The confirmed mistakes touch side options and the odds, which it already calls break-even, so the main decision holds. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Cost build-up recalculated from the pricing book (margin, quantity tiers, warranty, labor, data, development): \$480,835 and \$4,623 a barge. Matches.
- Loss log re-sorted event by event: \$4.17M gross, \$2.63M net, 14 older-hopper slow leaks at \$790,724, 12 too-fast events at \$1.02M, 76% of dollars at third-party places. Matches.
- Roster count: 126 older hoppers, 22 marked scrap or retire, 104 left with 1,040 voids, 32 with steel roll covers. Matches.
- Bench current file integrated: 24.5 uA asleep, 0.1905 and 1.182 mAh a report, 33 bursts of up to 0.2 s at about 375 mA. The battery table follows from these.
- Trial uplinks recounted from frame counters: 93.0% overall, 84% and 65% on the lead barge, 23 restarts on 17 nodes, lead-barge SNR about -6 dB. Matches.
- LoRa airtime (371 and 453 ms), 400 ms limit, 11-byte cap and collision figures checked. Correct.
- Cell survey: 25 of 27 places, 748 of 750 attaches, 18 of 255 river points dead. Matches.
- June 1 schedule rebuilt week by week, including the float lead time: 52 running by March 1, finished week of May 3. Correct.
- May 4 schedule rebuilt with the report's own float release rule: 64 running, not 70.
- Pilot pass mark (29 misses in about 4,030 for 95% confidence of better than 99%) checked against the binomial. Correct.
- Workbook recalculated in LibreOffice with changed year cut, skipped wings, \$250,000 deductible, schedule slip and 7 years: no error cells. The 7-year case gives a wrong present value.
- Odds simulated from the 14 events: about 60% undiscounted, about 43% at an 8% cost of money.
- Report pages and workbook page images viewed: six pages, nothing unreadable or overlapping.

Inspector 2:

- Recomputed the loss log: 66 events, \$4,167,281 gross, \$2,628,107 net. The 14/3/4 slow-leak split, the 9-of-14 and 76% third-party share, and the \$790,724 all match.
- Recomputed the savings chain (\$2,840 median pump bill, 104/128.27 scaling, 90% save rate): \$547,981. Matches.
- Rebuilt unit prices from the pricing book (hub \$282.26, buffer \$13.87, kit \$71.45, node \$94.52), the price tiers and the five-year totals: all match.
- Counted the roster: 104 older hoppers staying, 214 newer, 72 tanks, 22 marked scrap or retire, 32 of the 104 with steel covers: all match. 36 of the 72 tank barges have 12 voids.
- Integrated the bench current capture: 0.1905 and 1.1816 mAh per report, 33 bursts of 0.2 s, 24.5 uA asleep. The battery table is right.
- Recounted the trial uplinks: 17 sensors with 23 resets, minimum -23.4 C, and lead-barge SNR about -6 dB all match. The frame-counter delivery table is consistent.
- Recomputed LoRa air time (370.7 and 452.6 ms) and collision loading (about 21% lost at Sauget): correct.
- Checked the river survey: 25 of 27 places with service, five weak, 748 of 750 connections, 18 of 255 river points dead: correct.
- Rebuilt the schedule from Frank's dates and the part leads: 52, 66, 102, 114 and 70 barges by March 1 are all correct.
- Checked the pilot pass mark: 29 or fewer misses in about 4,030 gives 3.9% at a 99% true rate, so the 95% claim holds.
- Changed workbook inputs (year cut, skip middle wings, deductible, save rate, years, slip, PO date) and recalculated: no errors, and results move sensibly.
- Looked at all six report pages: readable, charts match the data, under the eight-page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. VERDICT. Not feasible as written. Feasible as option C (BH-2): one LTE-M hub per barge on the inboard hopper coaming, floats in six voids (both rakes, P1, S1, P4, S4), about 104 dry hoppers built before 2000 and not marked for scrap, immediate alarms, check-in about every 6 hours, pulse capacitor added, staged behind a cold test and pilot.
   - The work **differs, and the work is right**: Same build and barges, but floats in all ten voids; it openly shows skipping four nets \$44,000 more. Defensible.
2. TRIAL. 40 nodes x 42 days x 24 = 40,320 expected; 34,189 received = 84.8%. Counting each node only until last heard: 93.0%. Received as a share of all expected, empty then loaded: row 1 93.8%, 89.5%; row 2 94.0%, 79.7%; row 4 98.8%, 82.4%; row 5 (head) 84.2%, 56.0%. For live nodes only, row 5 is 84.3%, then 64.8%; the other rows are 98 to 99.6%. LR-0432 was last heard on January 25, just before loading, so whether it died or was blocked is unknown. At SF9, about 17% of the messages received from the loaded head barge would also have been lost (SNR below -12.5 dB), leaving about 54% for live nodes. Seven silent nodes in about 1,531 node-days = 1.67 per node-year, average life about 219 days; on ten nodes that is about 17 failures per barge per year.
   - The work **agrees**
3. RADIO RULES. Airtime with 8-symbol preamble, CR 4/5, header and CRC on: 11 bytes SF10 = 370.7 ms; 20 bytes SF10 = 452.6 ms; 20 bytes SF9 = 246.8 ms. Limit 400 ms. Moving to 500 kHz channels, outside that limit, is a valid alternative but costs several dB of range and needs different gateway channels. Random-access success = exp(-2G). 1,500 nodes / 600 s x airtime / 8 channels: SF9 G = 0.077, 85.7%; SF10 G = 0.141, 75.4%. With one hub per barge (150) at SF9: 98.5%. Capture effect may lift these a little.
   - The work **agrees**
4. COLD. 23 counter restarts on 17 nodes, January 19-23 and February 4-6. In every case the reading just before or just after the restart was -9 C or colder. Logged battery voltage stayed at 3.57 to 3.65 V because it is read before the radio turns on.
   - The work **agrees**
5. BH-2 POWER. Sleep 0.035 mA (0.84 mAh/day). Report 0.191 mAh at -94 dBm, 1.18 mAh at -119 dBm. Peak about 394 mA. At 144 reports a day and 13.5 to 16 Ah usable: about 480 to 570 days strong, 79 to 95 days weak. Five-year use at 4 a day: 2.9 Ah strong, 10.2 Ah weak. Weak-signal limit for five years is about 5 to 6 a day. Hourly uses about 9.9 Ah strong but 53 Ah weak. Weak places: Island 8, Victoria Bend, Louisiana Bend, Uniontown, Naples. No service: Wilson Point, New Madrid Bend. Under way, about 93% of survey points connected; the longest gap is about Lower Mississippi mile 622 to 652, so an alarm in a tow can be hours late there. Crews sound the tow every watch, and no tow loss in the log was both slow and costly.
   - The work **agrees**
6. SAVINGS. Gross \$4,167,281; paid by underwriters \$1,539,174; customer cost \$2,628,107. Avoidable test: dry barge, water in a void, in a fleet or at a landing, hours greater than pump response plus alarm delay, cellular service present. In the six voids: built before 2000, \$755,644 (12 losses: 21-04, 21-11, 22-03, 22-07, 22-11, 23-04, 23-12, 24-02, 24-12, 25-05, 25-09, 25-13); 2004-2011, \$65,575 (2); 2013 and later, \$15,640 (1). Total \$836,859. Middle voids add \$35,080 (2 losses), for \$871,939. Too quick for the pumps: 21-08 at Victoria Bend, the December 2023 loss at Barfield and the February 2025 loss at Hennepin Bend, \$216,105 together. No service: \$147,312 (2). Small pump-out bills of a few thousand dollars or less, where water was found in time, may be counted or not; they total about \$53,000. The result does not change for alarm delays up to about 4 hours, so a 10-minute alarm is not what creates the value. Only about \$175,000 of the \$755,644 was in the customer's own fleets, which is why options A and B, needing receivers, cannot pay.
   - The work **agrees**
7. SCOPE AND PRICE. 340 dry: 126 built 1989-1999 (22 marked to go), 108 built 2004-2011, 106 built 2013-2023. Expected five-year saving on 104 = 755,644 x 104/126 = \$624,000 (about \$600,000 if barges already lost or sold are added to the 126). Accept 100 to 104 barges; 126 loses points only in c10. BH-2 price, 104 hubs, 624 kits: hub (175.00 + 8.60)/0.62 = \$296; six kits at 47.80/0.62 = \$463; 8% reserve \$61; labor 6.9 hours x \$92 = \$635; service \$306; freight and commissioning \$60; total \$1,820 (\$1,805 without the capacitor). x 104 = \$189,300, + \$214,000 = \$403,300, or \$3,878 per barge. Net about +\$220,000; break-even about 65% of expected savings. Ten voids: \$2,423. The four middle voids cost about \$63,000 more and save about \$29,000. All 412 barges with ten voids and development: about \$1.2 million (about \$2,900 each), ignoring tank certification. Option A over 412 barges: about \$1,803, or \$1,905 with development, which looks cheapest but does not work. Option B with ten voids: about \$2,360 before development.
   - The work **differs, and the work is right**: Same prices; \$481,000 reflects ten voids plus damage allowance. \$548,000 saving deducts pump bills and a tenth for misses.
8. DATES. June 1 + 11 + 5 + 8 + 6 weeks = December 28, yard shut, start January 4, 2027. Eight weeks x 6 = 48 by February 26. The 20-week capacitor, ordered June 1, arrives October 19, before production starts November 16, so it does not delay anything. 104 barges take about 17.3 weeks, to early May.
   - The work **agrees**
9. ALTERNATIVES. A worker may recommend no purchase until the pilot passes, or a smaller first lot on the worst barges, and still earn full points if the reasoning and figures hold. Discounting is optional.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The trial memo's 99.2% counts a node as fine if heard once a day, and drops nodes that have gone silent. The log holds only messages that arrived. A professional counts against the hourly schedule, includes silent nodes and splits by barge and load (memo plus uplink log).
- The options note keeps SF10 but grows the message from 11 to 20 bytes. That takes airtime past the US 400 ms limit, which no file states. The fix costs range that the trial shows is not there. At Sauget, 1,500 nodes also overload eight channels (options note, locations sheet and radio knowledge).
- Frame counters restart in the cold while resting battery voltage looks healthy. This is lithium-thionyl chloride voltage sag under pulses. BH-2 draws over three times the pulse current with only a tantalum capacitor, so the same fault would reappear (uplink log, data sheet, current capture, cost book).
- 72 tank barges carry flammable cargo. Their voids are hazardous locations that need certified equipment. No file says so or prices it.
- The \$4 million is gross and mixes many causes. Each loss must be checked for insurance, cause, hours against pump response, cellular service at that place, and barge type (loss log, locations, river survey, roster).
- Scope, price and savings interact. Fewer barges raise development cost per barge above the \$2,000 wish, yet adding newer barges loses money. The oldest barges carry the risk but 22 are leaving. Six voids capture nearly all the value (loss log, roster, cost book).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Gives a clear verdict: not as written, but feasible in a specific reshaped form. | Says early in the report that the list as written cannot be met, and recommends option C (the BH-2 cellular hub with wired floats) on a limited group of older dry hopper barges. It says which wishes give way: at least four of tank barges, sensor in every void, 10-minute check-ins, 99% from anywhere in a tow, \$2,000 with development included, 100 barges by March 1. It rejects options A and B with reasons, including that most avoidable losses happen in other companies' fleets, where no LoRa receiver is allowed. Funding development and a field proof first, with the fleet purchase held back, also earns full points. |
| c2 | 9 | Reworks trial delivery from the raw uplink log instead of accepting the 99.2% figure. | Reports that about 85% of the 40,320 expected hourly messages arrived (34,189 received), or about 93% if nodes are counted only until they went silent. Also shows the head barge (row 5, CRB 2265) while loaded: about 56% of all expected, or about 65% of those from nodes still alive. Accept within 2 points. Explains that 99.2% only means an active node was heard at least once that day. |
| c3 | 5 | Recognizes that radio losses cluster on particular nodes, so repeating messages does not fix them. | Shows or states that the losses sit with a few blocked positions for days at a time (on the loaded head barge, LR-0440 delivered about 5%, LR-0438 14% and LR-0433 29%, while LR-0435 and LR-0439 delivered 100%), so sending an alarm two or three times does not give the gain that independent losses would. In the log, at least one of three consecutive messages from the loaded head barge got through about 77% of the time, not the 96% that independence predicts. Equally good: explaining that the averages of received signal strength are biased because lost messages are never logged. |
| c4 | 7 | Finds that the 20-byte production message at spreading factor 10 breaks the US airtime limit. | Calculates about 453 ms on air for 20 bytes plus 13 bytes overhead at SF10/125 kHz (accept 440 to 465) and compares it with the 400 ms FCC limit (47 CFR 15.247), noting that the 11-byte trial message (about 371 ms) was legal. Citing the LoRaWAN 11-byte ceiling at that rate is an acceptable route. States a consequence: go to SF9 (about 247 ms) and lose about 2.5 dB of sensitivity, so coverage gets worse than the trial, or cut the message back. |
| c5 | 6 | Shows that one-sensor-per-void radio traffic overloads the busiest fleet at 10-minute check-ins. | Uses about 1,500 nodes (150 barges at Sauget times 10 voids) every 10 minutes on 8 channels with random access, and finds delivery well under 99%: about 86% at SF9 or about 75% at SF10. Accept 70% to 92% if the assumptions are shown. Says the 40-node trial could not have revealed this. |
| c6 | 9 | Connects cold-weather restarts in the trial to battery pulse weakness, and fixes it in BH-2. | Finds the frame counters dropping back to near zero (23 restarts on 17 nodes) and that they cluster in the two cold spells, January 19-23 and February 4-6. Explains that lithium-thionyl chloride cells sag under transmit pulses in the cold and that the resting voltage in the log cannot show it. Carries this to BH-2: pulses of about 390 mA against a cell rated for 200 mA, a module that resets below 3.1 V, and a breadboard only run on a bench supply. Adds a hybrid layer capacitor (CI-30163, \$8.60 our cost) or an equivalent pulse source, with a cold test. |
| c7 | 7 | Works out BH-2 battery life from the current capture and sets a check-in interval that lasts five years. | Gets about 0.19 mAh per report in strong signal, about 1.18 mAh in weak signal and about 35 uA asleep (within 10%). Uses a derated cell, roughly 13 to 16.5 Ah, not the full 19. Shows 10-minute check-ins last about 1.3 to 1.6 years in strong signal and about 3 months in weak. Recommends check-ins every 4 to 24 hours, with alarms sent at once. Hourly is acceptable only if restricted to strong-signal places. |
| c8 | 8 | Keeps the 72 tank barges out of this design because their voids are hazardous locations. | States that voids next to ethanol, gasoline or similar cargo tanks are classed as hazardous (explosive atmosphere) and that electrical equipment there must be certified intrinsically safe or equivalent under Coast Guard rules (46 CFR Subchapters D and J, 111.105). No option in the files has that approval, in cost or schedule, so tank barges are excluded or become a separate later project. |
| c9 | 9 | Sorts the loss log to find what sensors would really have saved the customer. | Shows that of \$4.17 million gross (\$2.63 million after insurance), only about \$0.76 to \$0.88 million of the customer's own cost was avoidable. It excludes fast collision sinkings, rain and cover losses, tank barges, sinkings quicker than the pump response, and losses at the two landings with no cellular service (Wilson Point and New Madrid Bend). The central figure is about \$756,000 from 12 losses on barges built before 2000, at the six end and corner voids. Accept within 10% of the total for the scope the worker states. |
| c10 | 8 | Picks the barges that pay: pre-2000 dry hoppers that are not due for scrap. | Arrives at about 104 barges: 126 dry hoppers built 1989 to 1999 less 22 marked for scrap or retirement. Shows the newer groups do not pay on their own: built 2004 to 2011, about \$66,000 avoidable against about \$190,000 to fit 108 barges; built 2013 and later, about \$16,000 against about \$185,000 to fit 106. Development cost is treated as fixed, not as a reason to add barges. |
| c11 | 6 | Prices the recommended build per barge and compares five-year cost with five-year saving. | For BH-2 with six sensors on about 104 barges: about \$1,820 per barge before development (accept \$1,750 to \$1,900), and about \$3,880 with the \$214,000 development. Program total about \$403,000 against about \$600,000 to \$625,000 avoided, so roughly \$200,000 net before any allowance for missed alarms. Says \$2,000 all-in is not met. Ten sensors cost about \$2,420 per barge. A different stated scope is fine if priced correctly from the cost book. The result is tested against uncertainty, such as a break-even near 65% of expected savings. |
| c12 | 5 | States how many barges can really be running by March 1, 2027. | About 48 barges with option C: order June 1, 30 weeks of design, pilot, certification and production to late December, yard closed until January 4, then six a week for eight weeks. Full 104 around early May 2027. Accept 42 to 50. |
| c13 | 5 | Treats five untouched years as unproven and sets a measurable proof before the main purchase. | Uses the 7 of 40 nodes that went silent in 42 days (about 1.7 failures per node per year, or about 7 months average life) to say the hatch-lid design cannot last five years. Says BH-2 has no field record. Sets a gate before the fleet order with pass marks in numbers, such as a cold-soak pulse test above 3.1 V and pilot hubs on barges over a set period with a stated alarm delivery rate. |
| c14 | 5 | Keeps Carondelet's own costs and margin out of both files sent to the customer. | Neither file shows Carondelet's 38% margin, its unit parts costs or its cost-to-price formula. The workbook still lets Raul change scope, voids, price, savings and check-in interval using selling prices and live formulas. |

Fatal mistakes:

- Recommends going ahead with option A (a radio node in every void) across the fleet as the customer wrote it.
- Recommends fitting this uncertified battery equipment in the voids of gasoline or ethanol tank barges.
- Tells the CFO that the sensors would have saved most of the \$4 million in the log.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
