# Plan and price a four-day coach tour

[All jobs](../../../README.md) › [Office support](../../README.md) › [Reservation and Transportation Ticket Agents and Travel Clerks](../README.md) › everyday assignment for O\*NET task 9749

> **O\*NET task:** Plan routes, itineraries, and accommodation details, and compute fares and fees, using schedules, rate books, and computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a historical society's trip request into a timed four-day coach tour proposal with per-person prices, plus the costing workbook behind those prices. |
|:---|:---|
| Employer (invented) | Fourmile Coach Lines (about 120 staff), Des Moines, IA |
| To hand over | Word tour proposal and Excel costing workbook |
| Time a person needs from scratch | **8.5 hours** (three estimates: 8, 8.5, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Gemini 4 Hydrogen: nothing; Muse Ember: nothing; DeepSeek V4.1 Flash: 15 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Teresa Webb, Group Tours Manager  
> **To:** Oscar Smith, Reservations  
> **Date:** Tuesday, June 9, 2026, 8:20 AM  
> **Subject:** North River Historical Society, October trip
>
> Good morning Oscar,
>
> I hope the weekend with your folks was a good one. I have a nice one for you. Cheryl George's group in Norwalk wants four days in October: Lincoln, the Arch and Mark Twain. Her email is in the folder and tells you just about everything. They came to us through a friend of a friend, so I'd love for this to look sharp.
>
> Could you put together:
>
> 1. **The proposal to Cheryl (Word, on our letterhead).** A day-by-day itinerary with times, the hotels and dinners, what's included and what isn't, the price per person in each room type for our usual bands, and our terms with the actual due dates worked out. She'll be handing copies to her board, so write it for them.
> 2. **The costing workbook (Excel), just for us.** Show how the prices are built, with live formulas so I can change a rate if I need to. Please add a short section showing what we'd take in and what we'd clear if today's sign-ups all travel.
>
> Use the Tariff, the Rate Book and the mileage chart as they stand. Ngozi has checked October 6 to 9, and every hotel and restaurant in the Rate Book for Springfield and St. Louis can take them on the days it accepts groups, so go with whichever ones fit. The lift coach is free that week too.
>
> I'd like to send it Thursday morning, so please date the proposal June 11. If I could have both files by the end of Wednesday, that would be wonderful.
>
> Thank you, as always. You make these look easy.
>
> Teresa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Charter\_and\_Tour\_Tariff\_26.pdf](inputs/Charter_and_Tour_Tariff_26.pdf) · PDF, 7 KB
- [Cheryl\_George\_trip\_request.eml](inputs/Cheryl_George_trip_request.eml) · email, 3 KB
- [Coach\_Mileage\_Chart\_2026.xlsx](inputs/Coach_Mileage_Chart_2026.xlsx) · Excel workbook, 9 KB
- [Group\_Tour\_Rate\_Book\_2026.xlsx](inputs/Group_Tour_Rate_Book_2026.xlsx) · Excel workbook, 14 KB
- [Letterhead\_Group\_Tours.docx](inputs/Letterhead_Group_Tours.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [North\_River\_Costing\_Workbook.xlsx](output/North_River_Costing_Workbook.xlsx) · Excel workbook, 37 KB
- [North\_River\_October\_Tour\_Proposal.docx](output/North_River_October_Tour_Proposal.docx) · Word document, 45 KB

North\_River\_October\_Tour\_Proposal.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="North_River_October_Tour_Proposal.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="North_River_October_Tour_Proposal.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Good morning Teresa,
>
> Cheryl's proposal and the costing workbook are ready. The proposal is on letterhead, dated June 11, with your name at the bottom for you to sign.
>
> **If today's sign-ups all travel,** the price is **\$782 each, two to a room**, against the \$850 Cheryl told her members. We'd take in **\$32,240** and clear **\$4,543** (14.1%), after charging the coach at full Tariff rate.
>
> | Paying | Single | Double | Triple |
> |---|---|---|---|
> | 30–34 | \$1,187 | \$875 | \$775 |
> | 35–39 | \$1,134 | \$821 | \$722 |
> | **40–44 (today)** | **\$1,094** | **\$782** | **\$682** |
> | 45–49 | \$1,063 | \$751 | \$651 |
>
> **Please look at these before you send it**
> - **The \$782 price has no cushion.** Cheryl travels free as leader, so her 41 names are 40 paying. If one person drops out, the price goes to \$821. At the low end of her guess, 35 travelers, only 34 are paying and it is \$875, which is over her \$850. The proposal says this plainly.
> - **The Arch ride isn't wheelchair accessible.** It has at least 96 steps. The proposal says so and lists what the member can do there instead.
> - **Tuesday is tight.** Supper has to be the 5:00 seating, because 5:30 would put the driver past our 14-hour limit. The group gets about 35 minutes at the hotel first.
> - **The proposal runs out July 2, but deposits aren't due until July 8.** I asked for their go-ahead by July 2. The final count and balance are due Friday, August 21, because the 45-day mark falls on a Saturday.
>
> **Hotels and dinners:** Crossroads Suites and Market Street Suites, with supper at Old Route and the farewell dinner at Favazzo's. Each is the lowest-cost choice that meets everything Cheryl asked for. The comparison is in the workbook.
>
> **My assumption:** the mileage chart doesn't cover short hops within Springfield and St. Louis, so I estimated those times where the Rate Book had none. They are marked on the Schedule tab.
>
> **Still to do once they say yes:** nothing is booked yet.
> - Reserve the lift coach, a roll-in shower room at each hotel, the Arch ride times and the Lincoln Home tours.
> - Call Hannibal at least two weeks ahead.
> - Ask Favazzo's about a gluten-free dessert, since the set one is cannoli.
>
> Files are in output/:
> - North_River_October_Tour_Proposal.docx
> - North_River_Costing_Workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Prices, dates, hotels, dinners and timings all agree with the company's rates and the customer's requests. The two fixed notes in the internal workbook are right for today's count, and the figures update correctly when it changes.
- **Nothing** (counts). Prices, dates, hotels, dinners and timings agree with the company's rate files and the customer's requests. The two fixed notes sit in the internal workbook, are true for today's count, and don't affect any figure.
- **Nothing**. Prices, hotels, dinners, times and due dates all match the company's rules and the customer's wishes. Two fixed notes in the internal workbook only go stale if someone tries other room counts; the figures stay right.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The workbook invites the user to try other room counts, but two notes saying the paying number is the lowest in its price band are fixed text. They are true for today's 40 and wrong for most other counts; the figures themselves update correctly. *(wording)*

The verdict: The proposal and costing are sound: suppliers, prices, due dates and daily timetable all follow the company's rules and meet the group's needs. The only flaw is two fixed notes in the internal workbook that go out of date when room counts are changed.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | All twelve prices, the hotel and dinner choices, and the due dates follow the company's own rules, and the itinerary works hour by hour. | Every price, date and stop follows the company's rules, and the board is warned that losing one person raises the price. | Prices, supplier choices, timed itinerary and due dates all follow the company's rules, and the board is warned that losing one person raises the price. |
| What holds it back | Two workbook notes about being the lowest number in the price band are fixed text and go wrong if the count changes. | Two workbook notes about the paying count are fixed text and turn wrong when other room counts are tried. | Two workbook notes about 40 being the lowest paying number are fixed text and would mislead if Teresa tries another count. |
| Why this grade | Teresa could send the proposal as it stands. Prices and dates are right, the board is warned that one dropout raises the price, and wheelchair limits are stated plainly. Most professionals would slip somewhere in these rules. | Prices, hotels, timings and due dates all check out against the source files. The proposal can go out as it stands, and the workbook recalculates and shows its reasoning. Most professionals would slip somewhere or explain less. | Teresa could send this Thursday unchanged. Prices and dates are right, the schedule suits wheelchair and walker users and the driver's limits, and the workbook recalculates. Most professionals would slip on at least one tariff rule. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Prices, dates, hotels, dinners and timings agree with the company's rates and rules and with what Cheryl asked for. Two fixed notes in the internal workbook go stale only if room counts change; the figures still update correctly.
- **Nothing** (counts). Prices, dates, hotels and daily times agree with the company's rate documents and Cheryl's requests. The only confirmed fault is two fixed notes in the internal workbook; the figures beside them still update correctly, so nothing sent changes.
- **Nothing**. Prices, dates, hotels, dinners and timings agree with the company's rate sheets and the customer's requests. The only fault is two fixed notes in the internal workbook, which are true for today's sign-ups and don't affect any figure.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook invites Teresa to try other room counts, but two notes beside the results are fixed text. At 44 paying, the summary still says one fewer person changes the price, which is untrue. The figures themselves update correctly. *(does not work)*

The verdict: The proposal and costing are ready to use: hotels, prices, dates and timetable all follow the company's rules and the customer's wishes. The only flaw is two fixed notes in the workbook that go stale if the room counts are changed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Prices, suppliers, timings and due dates all follow the company's rules, and the price risk if one person drops out is stated plainly. | Prices, hotel choices, timings and due dates all follow the company's rules, and the proposal plainly warns that one dropout raises the price. | Every price, date and itinerary time follows the company's rules, and it warns that losing one traveler raises everyone's price. |
| What holds it back | Two fixed notes in the workbook become untrue when Teresa tries a different room count, though the figures stay right. | Two fixed notes in the workbook become untrue when Teresa tries other room counts, and the proposal's look is plain with some half-empty pages. | Two notes in the workbook are fixed text, so they become wrong when Teresa tries a different number of travelers. |
| Why this grade | The proposal can go out as it stands, with correct prices, workable times and clear terms. The workbook recalculates and shows why each supplier was chosen. Most professionals would slip on at least one rule here. | Teresa could send this Thursday unchanged. The prices and dates are right, the schedule respects driver limits and wheelchair needs, and the risks are flagged. Most experienced agents would slip somewhere among this many rules. | Prices, hotel choices, driver hours and due dates all check out against the company's rate files. The proposal is ready to send and honest about price and access risks. Most agents would slip somewhere in this many rules. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Coach charge: rebuilt from the mileage chart on R-14, R-19, R-22 and R-11 reversed. Days of 389, 122, 25 and 387 miles give \$7,424.00, plus 6% fuel (week of June 8, \$3.88) = \$445.44. Matches.
- Group costs \$9,606.10 and per-person costs \$700.34 / \$431.54 / \$345.74: agree with the Rate Book and Tariff 6.
- All 12 selling prices: cost / 0.86, rounded up, at 30, 35, 40 and 45 paying. All match in the workbook, proposal and message.
- Today's sign-ups: 5 singles, 29 paying doubles and 6 triples take in \$32,240, cost \$27,697.01 and clear \$4,542.99 (14.1%). Matches.
- Hotel and restaurant choice: every Rate Book option checked for elevator, roll-in shower, hot breakfast, porters, room limit, downtown, table service, vegetarian and gluten-free meals, access and open days. SPI-4, STL-2, SPI-M1 and STL-M1 are the lowest-cost choices that qualify.
- Dates: July 2 (21 days), July 8 (90 days), and August 22, a Saturday, moved back to Friday August 21. The cancellation windows are also right.
- Schedule: drive times, opening hours, last entry, sailing, tram and film times, seatings, rest stops and the extra 10 minutes all hold. Driver's longest day is 13:35, and the 5:30 supper seating would make it 14:05 as stated.
- Cheryl's requests: leave at 7:30, home by 8:00 PM, 2.5 hours or more at the museum, all visits, baggage handling and driver's tip are all covered.
- Live formulas: changed the fuel price, hotel rate and room counts and recalculated. Prices, bands and checks followed with no errors, but some fixed notes did not update.
- Page images: all proposal and workbook pages are readable with no overlaps. The letterhead, phone and address match the inputs.

Inspector 2:

- Rebuilt all 12 prices in separate code from the Tariff, Rate Book and mileage chart: every one matches (double \$875 / \$821 / \$782 / \$751).
- Coach charge: 389, 122, 25 and 387 miles at peak rates with daily minimums gives \$7,424. The 6% fuel surcharge for the week of June 8 gives \$445.44. Both match.
- Today's sign-ups (5 single, 29 paying double, 6 triple): \$32,240 in, \$27,697 cost, \$4,543 cleared, 14.1%. All match.
- Hotel and restaurant choices tested against every stated need and the October rate lines: SPI-4, STL-2, SPI-M1 and STL-M1 are the lowest that qualify.
- Itinerary checked against chart times, opening hours, last entry, cruise, tram, film and dinner seatings, stop rules and the 7:30 AM / 8:00 PM limits: it works.
- Driver hours recalculated: longest duty day 13:35, most driving 6:55, shortest time off 11:20. All within Tariff 5.1. The claim that a 5:30 supper gives 14:05 is right.
- Due dates and cancellation windows recalculated (July 2, July 8, August 21 moved from Saturday August 22, September 21 and 22): all correct.
- Proposal checked against Tariff section 7 and Cheryl's email: all terms, inclusions, exclusions, access notes and diet needs are there and accurate.
- Recalculated the workbook's 408 formulas: no differences from the saved values and no errors.
- Changed the fuel price, mileage rate, margin and hotel rate: prices matched my own code each time. Changed room counts and report time: band, totals and warning checks responded correctly.
- Looked at all proposal pages and workbook page images: letterhead intact, nothing cut off or overlapping, shaded price row is the right one.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Gemini 4 Hydrogen (Google): nothing**. The customer proposal is accurate, complete, and ready to send. In the internal costing spreadsheet, every figure updates properly; two static notes only describe today's 40-person count and would not change how anyone uses it.

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. At the submitted 40 paying the notes are true and every figure is live and correct; the stale wording only appears in a what-if change and would not alter the proposal, price, or Teresa's decision to send it.
- **DeepSeek V4.1 Flash (DeepSeek): 15 minutes**. The proposal and cost figures are accurate and complete, but two fixed notes in the live workbook become untrue at other room counts, so they should be made dynamic before Teresa relies on the what-if view.
  - In the costing workbook, make the two explanatory notes beside the results (on the Summary and Today's sign-ups tabs) update with the room count instead of being fixed text. (15 minutes)

After they looked for mistakes themselves:

- **Muse Ember (Meta): nothing**. Both files meet the request: itinerary, suppliers, accessibility, prices, dates and terms all check against the tariff and rate books, and the workbook recalculates correctly with live formulas.
  - It found no mistake that matters.
- **DeepSeek V4.1 Flash (DeepSeek): 10 minutes**. Everything else is sound: itinerary times, driver hours, hotel and dinner choices, the four price bands and the take-in/clear figures all check against the tariff and rate book. Only the weekend-shift explanation the tariff requires is missing.
  - Add a sentence to the proposal's Terms and dates table stating the tariff rule that a due date falling on a weekend or holiday moves to the business day before, so the 45-day date (Saturday 22 August) is due Friday 21 August. (10 minutes)
  - It found no mistake that matters.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. A neutral judge from a third company, Kimi K3.1 Pro (Moonshot AI), did the same. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here | Kimi K3.1 Pro |
|---:|:---|:---|:---|:---|:---|
| 1 | DeepSeek V4.1 Flash | The step is 120 minutes, but its own basis note says '1.5 - 2 hr + 10', i.e. the 10-minute wheelchair/walker allowance of Tariff 5.5 was meant to be added, which would make 130 minutes. As written the visit is 10 minutes short of the basis the workbook gives for it. | no | **not confirmed**: The Rate Book allows 1.5 to 2 hours. Adding 10 minutes gives 100 to 130, so the 120 minutes scheduled fits. | **not confirmed**: A 120-minute slot can include 110 minutes visiting plus 10 extra minutes; 110 is within the Rate Book’s 90–120-minute allowance. |
| 2 | An inspector of this study | The notes "The lowest number in its band: one fewer moves the price" and "Forty paying is the lowest number in its band... the result is the 14% margin" are typed text, although the tab invites the user to change the room counts. They are right for today's 40 paying but wrong for most other counts. They should be driven by the count, or labelled as applying to today's sign-ups only. | no | **confirmed**: Summary C13 is typed text. The tab invites changing room counts, and the note does not follow the new count. | **confirmed**: Changing room counts updates the figures but not C13/A23, leaving false band-edge and margin statements. |
| 3 | An inspector of this study | The notes 'The lowest number in its band: one fewer moves the price' and 'Forty paying is the lowest number in its band...' are typed text. The workbook invites the user to change the room counts, and the notes then stay put and become untrue. They should follow the count or be labelled as applying to the June 5 sign-ups only. | no | **confirmed**: Same fault as report 2. With singles set to 4, paying became 39 and margin 17.4%, but the note still said lowest in band. | **confirmed**: This is the same static-note defect: at 39 paying, the notes still call it the band minimum and cite 14%. |
| 4 | DeepSeek V4.1 Flash | Tariff section 7 states the group tour terms are 'to appear in every proposal', and six of the seven appear; Tariff 7.4 (a due date falling on a weekend or holiday moves to the business day before) is not stated anywhere in the proposal, although it is applied to the 21 August date. | no | **not confirmed**: The request wanted actual due dates worked out. August 21 already applies the weekend rule, just as the 21-, 90- and 45-day terms appear only as dates. | **confirmed**: Tariff 7.4 must appear; no proposal text states the weekend/holiday prior-business-day rule, although August 21 applies it. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Suppliers: Crossroads Suites I-55 for 1 night in Springfield (\$124, 14% tax; \$141.36 per couple vs \$166.44 Sangamon House and \$172.52 Edwards Street with breakfast; Prairie Capital has no elevator, Lake Springfield Lodge takes only 15 rooms) and Market Street Suites for 2 nights in St. Louis (\$168, 17.93% tax; \$198.12 per couple vs \$225.61 Laclede with breakfast; Westport is not downtown, Carondelet has no elevator). Dinners: Old Route Supper Club Tuesday (\$29 + 30% = \$37.70) and Favazzo's on the Hill Thursday (\$34 + 31% = \$44.54).
   - The work **agrees**
2. Charged miles by day, garage to garage with 25 local miles daily: 389 (16+348+25), 122 (97+25), 25, 387 (117+229+16+25). At peak \$5.25/mile or \$1,675 minimum: \$2,042.25 + \$1,675 + \$1,675 + \$2,031.75 = \$7,424.00 charter; 6% fuel surcharge (posted \$3.88, week of June 8) = \$445.44.
   - The work **agrees**
3. Group costs total \$9,606.10: charter and fuel \$7,869.44; driver room \$198.12 (free in Springfield, 2 x \$84 plus tax in St. Louis); driver meals \$240; driver tip \$440; coach fees \$87 (St. Louis hotel parking 2 x \$30, Lincoln Home lot \$12, levee \$15); guide \$340; leader's half-double place \$431.54.
   - The work **agrees**
4. Per-person costs: single \$700.34, double \$431.54, triple \$345.74. That is room share \$537.60 / \$268.80 / \$183.00 plus dinners \$82.24, admissions \$64.50 (12 + 21 + 19.50 + 12) and baggage \$16.
   - The work **agrees**
5. Selling prices (group cost over lowest number in band, divided by 0.86, rounded up), single / double / triple: 30-34 paying \$1,187 / \$875 / \$775; 35-39 \$1,134 / \$821 / \$722; 40-44 \$1,094 / \$782 / \$682; 45-49 \$1,063 / \$751 / \$651. Double is under Cheryl's \$850 from 35 paying upward, but over it at 30-34.
   - The work **agrees**
6. Today's 41 sign-ups = 40 paying (29 in doubles, 6 in triples, 5 singles) plus Cheryl free: income \$32,240, cost \$27,697.01, clear \$4,542.99, about 14.1%.
   - The work **agrees**
7. Dates: proposal dated June 11 is good through July 2, 2026; agreement and \$150 deposit due Wednesday July 8; final count, rooming list and balance due Friday August 21 (45 days is Saturday August 22, moved back).
   - The work **agrees**
8. The timetable must work. Tuesday: leave Norwalk 7:30 or later, 5:45 running time plus stops, Tomb by 4:00 last entry, supper over in time for release within 14 hours of driver report (with a 7:30 departure, report 5:45 am, last drop by 7:15 pm). Wednesday: at least 2.5 hours in the Lincoln Museum, the Home, then 1:40 to St. Louis. Thursday: Arch, boat at 12:00, 1:30 or 3:00, guided ride starting by 2:30, dinner at a listed seating. Friday: 2:05 to Hannibal, then 4:05 plus a rest stop, home before 8:00 pm. Lift coach specified; Arch tram shown as not wheelchair accessible, with film and museum for those staying down.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
