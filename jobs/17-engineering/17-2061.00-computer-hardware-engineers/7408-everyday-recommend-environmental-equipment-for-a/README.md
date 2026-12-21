# Recommend environmental equipment for a server room

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Computer Hardware Engineers](../README.md) › everyday assignment for O\*NET task 7408

> **O\*NET task:** Recommend purchase of equipment to control dust, temperature, and humidity in area of system installation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Size and recommend the cooling, humidity, filtration and monitoring equipment to buy for a computer room beside a book plant's press hall. |
|:---|:---|
| Employer (invented) | Whetstone Book Company, Columbus, OH |
| To hand over | Word purchase recommendation with order list, and Excel sizing workbook |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 21) |
| Left for a person after the AI | **47 minutes**, so 96.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 47 minutes, 47 minutes, 50 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Line 7 DFE room (Rm 118): fit-out meeting**  
> Tuesday 14 April 2026, Plant 2. Notes: Carmen Austin, Director, Systems Engineering  
> Present: C. Austin, A. Cook, R. Ortega, G. Reid, S. Stone, T. Matthews
>
> **Agreed**
> - Racks land Monday 10 August. Ann will not move that date.
> - Equipment line is \$110,000. It covers equipment, options, freight, vendor start-up and the first year's filters and canisters. Facilities pays for installation separately.
> - Purchase orders go out Friday 1 May, after capital review on Thursday 30 April.
> - Phase 2 nodes count. We are not buying cooling twice.
> - Glenda's three quotes are the field. No new vendors.
>
> **Action 1: Ravi Ortega, due Thursday 23 April, noon**  
> Recommend what we buy to control dust, temperature and humidity in Rm 118. Send me two files:
>
> 1. **Recommendation, Word, three pages at most.** Addressed to Shirley Watkins, VP Operations, who signs it. She needs to see what we are buying, why it is enough, what it costs against the line, and that it arrives in time. Include the purchase list, complete enough for Glenda to order from without calling you: quote and line number, model, options and configuration, quantity, price, freight, start-up, lead time.
> 2. **Sizing workbook, Excel.** The calculations behind the recommendation, with live formulas and the source of every input. Samuel will check it line by line.
>
> Say what you turned down and why. Tyrone asked why we can't hang a few mini-splits for a fraction of the money. Shirley will ask the same, so answer it with numbers.
>
> Corvane's site guide is the requirement. If we miss any of it, say which item and why. Do not round a shortfall into a pass.
>
> Attached: Corvane guide section 3, room plan, room data sheet, load schedule Rev C, particle survey, logger export, priced options.
>
> C.A.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BWIH\_26-117\_Rm118\_particle\_survey.pdf](inputs/BWIH_26-117_Rm118_particle_survey.pdf) · PDF, 6 KB
- [Corvane\_SPG-4417\_RevF\_Sec3\_Room\_environment.pdf](inputs/Corvane_SPG-4417_RevF_Sec3_Room_environment.pdf) · PDF, 6 KB
- [F-P2-118\_Rm118\_plan\_RevB.pdf](inputs/F-P2-118_Rm118_plan_RevB.pdf) · PDF, 5 KB
- [FE-118-03\_Rm118\_data\_sheet.docx](inputs/FE-118-03_Rm118_data_sheet.docx) · Word document, 39 KB
- [RFQ\_26-0312\_priced\_options.xlsx](inputs/RFQ_26-0312_priced_options.xlsx) · Excel workbook, 14 KB
- [Rm118\_PressHall\_temp\_RH\_Apr2025-Mar2026.csv](inputs/Rm118_PressHall_temp_RH_Apr2025-Mar2026.csv) · CSV table, 316 KB
- [SE-L7-014\_RevC\_DFE\_load\_schedule.xlsx](inputs/SE-L7-014_RevC_DFE_load_schedule.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Rm118\_Recommendation.docx](output/Rm118_Recommendation.docx) · Word document, 43 KB
- [Rm118\_Sizing\_Workbook.xlsx](output/Rm118_Sizing_Workbook.xlsx) · Excel workbook, 974 KB

Rm118\_Recommendation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Rm118_Recommendation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Rm118_Recommendation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carmen, here are the recommendation for Shirley (Word, three pages) and the sizing workbook for Samuel.
>
> **Recommendation:** buy two Ardent RC-40 cooling units, one PV-300 make-up air unit with a preheat coil, and the monitoring and first-year supplies. The total is **\$98,582**, which leaves \$11,418 of the \$110,000 line.
> - **Capacity:** one RC-40 gives 40.2 kW against a 37.4 kW load. That load includes every Phase 2 node and Corvane's 10% margin.
> - **Dates:** with orders out 1 May, the last piece lands 10 July and the room is commissioned 24 July. There is one spare week, so orders after Friday 8 May miss the racks.
>
> **Tyrone's mini-splits:** three cost \$22,830 but hold only 26.4 kW with one out. A five-unit version with the added humidity and filter units still saves about \$30,000. It stops cooling below 14 °F outside, and our design winter day is 5 °F.
>
> **Four Corvane items are open, and I have not counted them as passes:**
> 1. **Temperature swing (3.1):** nothing shows the room stays within 9 °F in an hour while the standby unit takes over. Dublin Road needs to state the changeover time.
> 2. **Drying the empty room (3.3a):** this depends on the RC-40's reheat, and its size isn't quoted. If it is too small, the fix adds \$8,360, for a total of \$106,942.
> 3. **12-month log (3.5):** the monitor quote says only "trend log". Kessler needs to confirm.
> 4. **Turnover particle count (3.5):** it is in none of the quotes, and the line doesn't cover it.
>
> Class 8 dust and room pressure pass on calculation only; both need a test on site.
>
> **My assumptions:**
> - I set room pressure at 0.04 in. w.c., because 0.03 is Corvane's minimum.
> - I ordered five steam canisters where Corvane's minimum is three, based on a year of logger data.
> - Filter efficiencies are the standard published minimums, not vendor figures.
> - I charged the mats, vacuum and monitoring to the equipment line.
>
> **Questions for you:**
> - Who pays for the turnover particle count? It should be booked for the week of 27 July.
> - Can someone get the reheat size, changeover time and condenser footprint from Dublin Road before the 30 April review? I have not contacted any vendor.
> - Can Samuel confirm the generator can carry one RC-40, and whether the PV-300's panel is on it?
>
> Files are in output/:
> - Rm118_Recommendation.docx
> - Rm118_Sizing_Workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 47 minutes | 2 | 0 |
| Without it | 45 minutes | 2 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The right equipment is chosen, priced and ready to order in time. The main doubt, drying the air, is already flagged with a question to the supplier and a costed fallback. The remaining slips would not change the decision.
- **Nothing** (the middle answer). The right equipment is chosen, priced and orderable, within budget and on time. The main doubt, drying the room, is already flagged with a question to the supplier and a costed fallback. The remaining slips change no decision.
- **30 minutes**. The equipment choice, costs, dates and order list hold up. But two requirements are shown as met when they depend on a heater size nobody has quoted, and the request forbade presenting shortfalls as passes.
  - Say in the memo and workbook that drying with the computers running also depends on the unit's unquoted reheat heater, and ask the supplier about that case too. (20 minutes)
  - Change the required seven-day trial before delivery from met to open in the workbook, its counts and the memo, because drying the empty room is unproven. (10 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**
  - Work out reheat at normal load, mark drying with racks running as open in memo and workbook, and ask the supplier for a reheat size covering both cases. (25 minutes)
  - Change the 7-day hold to "Open" in the workbook, add it to the memo's open items with what closes it, and correct the item count and room-ready wording. (10 minutes)
- **45 minutes** (counts)
  - Mark drying with racks running as dependent on unconfirmed reheat in memo and workbook, add the day-one and normal-load figures, and widen the supplier question to cover them. (35 minutes)
  - Change the 7-day hold from "Meets" to "Open" in the workbook, explain why, update the summary, and add it to the memo's open list and count. (10 minutes)
- **47 minutes**
  - Mark drying with racks running as conditional on reheat in memo and workbook, add the normal-load figure, and ask the vendor to confirm reheat size for both cases. (35 minutes)
  - Change the 7-day hold from "Meets" to "Open" in the workbook, explain why, add it to the memo's open list, and correct the open-item counts and summary note. (12 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo shows drying with racks running as fully covered and limits the reheat question to the empty room. Its own workbook shows about 2.9 kW of reheat is also needed on day one, more at normal load, and the quote gives no reheat size. *(reasoning or advice)*
2. The workbook marks the required 7-day hold before delivery as "Meets" on dates alone. The same sheet says drying the empty room that week is unproven, so this item should be open and the memo should list it. *(reasoning or advice)*

Slips that would do no harm:

1. The memo counts a one-year warranty against the mini-splits without saying that the recommended RC-40 units are also quoted with only one year of parts cover. *(wording)*
2. Three quoted units, the DH-95 and DH-185 dehumidifiers and the AC-1000 air cleaner, are never mentioned, although the request asked what was turned down and why. *(missing)*
3. The memo says the room could take in about 450 CFM of dusty press hall air and still pass. The formula leaves that air out of the outflow; the right figure is about 650 CFM, so the error is on the safe side. *(fact or figure)*

The verdict: The equipment choice, costs, delivery dates and order list are sound, and the mini-split question is answered with numbers. However, it understates one humidity risk: drying is shown as covered once racks run, and the 7-day hold as met, when neither is proven.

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
| What it does best | It picks equipment that meets load, budget and date, gives a purchase list ready to order from, and openly lists requirements not yet shown met. | Picks the right equipment within budget, proves it with traceable live calculations, and openly lists the site requirements not yet shown as met. | It picks the right equipment, backs it with traceable live calculations, and gives an order-ready purchase list within budget and on schedule. |
| What holds it back | It understates the drying risk: reheat is also needed once racks run, and the 7-day hold is marked as met when it is unproven. | It understates the drying risk: reheat is also needed once racks run, and the seven-day hold is marked as met on dates alone. | It understates the drying risk: reheat is also needed with racks running, and the seven-day hold is marked as met when unproven. |
| Why this grade | The right equipment, correct costs, live calculations and a numbers-based answer on mini-splits, all within three pages. The drying gap is understated, but the memo already flags the missing reheat figure and prices a fallback within budget. | The equipment choice, cost, schedule and order list are sound and ready to use. The drying gap is understated, but the memo already asks the vendor the right question and prices a fallback within budget. | The purchase is right, affordable, on time and ready to order, and the mini-split question is answered with numbers. Two drying claims are too confident, but the memo already asks the vendor for the missing reheat figure. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The equipment, prices, dates and order details hold up. The unknown reheater size is already flagged, with a question for the vendor and an affordable fallback. The two labelling faults would not change what is bought or asked.
- **Nothing** (the middle answer). The equipment, costs, dates and order list hold up. The two faults concern drying the air, which is already flagged as unproven, with a question for the supplier and a priced backup. Correcting them would not change the purchase.
- **Nothing**. The equipment, prices and dates hold up, and Glenda can order from the list. Both known faults concern drying, which is already flagged as open, with the supplier question and a costed fallback that cover them.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **47 minutes**
  - Work out the reheat needed with day-one racks at full and normal load, then state it in the document, workbook checks, supplier question and cover message, beside the empty-room case. (35 minutes)
  - Change the 7-day hold to "Open" pending proof of drying, correct the counts to 18 met and five open, and add it to the open items in document and message. (12 minutes)
- **47 minutes** (counts)
  - Work out reheat needed at full and normal day-one load, then correct the drying claim, open item, vendor question, workbook notes and cover message to include running racks. (35 minutes)
  - Change the 7-day hold to open in the compliance check, explain it depends on unproven drying, and update the open-item lists and counts in document, workbook summary and message. (12 minutes)
- **50 minutes**
  - Work out the reheat needed at normal load, then state in the document, workbook and message that drying with racks running also depends on the supplier confirming heater size. (35 minutes)
  - Change the 7-day hold to open in the compliance sheet, explain it depends on proven drying, and update the counts and open-item lists in the workbook, document and message. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The document says drying is covered once racks are running and limits the unknown reheat size to the empty room. Its own workbook shows reheat is also needed with day-one racks: 2.9 kW at full load, more at normal load. Nobody is told. *(reasoning or advice)*
2. The compliance check marks Corvane's 7-day hold before delivery as "Meets" on dates alone. The room must also stay within humidity limits that week, which the same sheet says is unproven. It should be open, making 18 items met, not 19. *(reasoning or advice)*

The verdict: The equipment choice, sizing, costs, dates and order list are sound, and the mini-split question is answered with numbers. But it understates one humidity risk: drying is unproven with the first racks running too, and the 7-day pre-delivery hold is wrongly marked as met.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It picks equipment that fits load, space, power, budget and dates, with an order-ready purchase list and shortfalls openly listed as open. | Picks equipment that truly fits load, space, power, winter and dates, with an orderable purchase list and traceable live calculations. | Picks the right equipment with checkable sizing, an order-ready purchase list, and a numbers-based answer to the mini-split question. |
| What holds it back | It says drying is covered once racks run, though its own workbook shows unquoted reheat is still needed on day one. | It says drying is covered once racks run, though its own workbook shows unquoted reheat is needed then too. | It tells the signer drying is only uncertain in the empty room, though its own workbook shows reheat is needed with day-one racks too. |
| Why this grade | The purchase is right, under budget and on time, mini-splits are answered with numbers, and the calculations are traceable. The understated reheat gap matters, but the same vendor question, already asked before ordering, would settle it. | The purchase is right, under budget and on time, and the mini-split question is answered with numbers. Most open items are admitted. The understated drying gap needs correcting, but the same vendor question and priced fallback largely cover it. | The purchase is right, in budget and on time, and open requirements are mostly admitted. The drying risk is understated and one compliance item is passed too early, but the vendor question already asked would settle both. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the cooling load from Rev C and the data sheet: 30.46 kW IT, 37.39 kW with margin. It matches, and one RC-40 at 40.2 kW holds it.
- Server airflow of 3,880 CFM, 1,440 CFM recirculation, 219 CFM make-up air and 3.12 kW preheat all match.
- Winter steam need of 6.6 lb/h and summer moisture of 9.0 lb/h against 11.4 lb/h latent capacity both reproduce.
- Reheat with racks running: needed at day-one load, so the document's 'racks running' pass does not hold as stated.
- Logger CSV re-run: 8,733 hours, 30% inside limits, 52% below 35% RH, 99th percentile 87.5 °F, 19,005 lb of steam. All match.
- Every purchase line checked against RFQ 26-0312 for line number, price, freight, start-up and lead time. All correct; total is \$98,582.
- First-year filter and canister quantities checked against Corvane 3.7. They are sufficient.
- Schedule: 10 July dock, 24 July commissioned, hold 3 to 9 August, latest order 8 May. All correct.
- Mini-split and other rejected-option prices, capacities, widths, breakers and dates checked. They match the quotes.
- All 25 rows of the Corvane check compared with the guide. The 3.6 status conflicts with the open 3.3a row.
- Word file is three pages and legible. No error values in the workbook.

Inspector 2:

- Rebuilt the load from the schedule: 30.46 kW IT, 33.99 kW subtotal, 37.39 kW with 10% margin. One RC-40 at 40.2 kW holds it. Matches.
- Server airflow 3,880 CFM, recirculation need 1,440 CFM, preheat 3.12 kW, steam 6.6 lb/h, dehumidification 9.0 lb/h against 11.4 lb/h: all match.
- Checked quoted prices, freight, start-up, lead times and line numbers against the RFQ. PO totals \$84,620, \$7,520 and \$6,442, total \$98,582: correct.
- Worked the schedule: 1 May + 10 weeks = 10 July, commissioned 24 July, hold 3 to 9 August, latest order 8 May: correct.
- Recalculated the whole workbook in LibreOffice: no cell changed and there were no error values.
- Compared all 8,760 logger rows with the CSV: no mismatches. 52% of hours below 35% RH and 30% inside limits: confirmed.
- Checked mini-split, RC-30, RC-55, IR-20 and make-up unit rejections for capacity, cost, breakers, fit and lead time: figures hold.
- Scaled the plan: overhead zone Z3 is about 65 in. long and the equipment zones are 96 in., as stated.
- Looked at all three Word pages and the first nine workbook page images: within the three-page limit, nothing cut off or overlapping.
- Traced the low-heat drying check (Humidity rows 31-40) to the recommendation and the Corvane check: two status problems found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Equipment load: 26,260 W day one + 4,200 W Phase 2 = 30,460 W configured maximum (not PSU rating, not FAT average). UPS loss at 96% is about 1,270 W. Server airflow totals 3,880 CFM.
   - The work **agrees**
2. Make-up air: 186 CFM holds +0.03 in. w.c. per the leakage test (about 200-250 CFM with allowance). PV-300 with the 4.5 kW preheat coil fits (line 2 + 2A, \$7,520 with freight). Preheat needed at 5 F to 50 F is about 2.7 kW at 186 CFM and 4.3 kW at 300 CFM. PV-150 is too small, PV-600 cannot turn down below 300 CFM, PV-300DX at 13 weeks misses the date, HEPA is not needed for Class 8.
   - The work **agrees**
3. Design sensible load: about 33.8 kW (IT 30.46, UPS 1.27, walls 0.57, lights 0.23, two staff 0.15, make-up air 1.1-1.2 at 91 F outside and 72 F room), x 1.10 = about 37.2 kW. Range 37.2-37.9 kW for 186-300 CFM.
   - The work **agrees**
4. Cooling selection: two Ardent RC-40, N+1. One unit gives 40.2 kW net sensible at 80 F return against 37.2 kW, and 7,400 CFM against 3,880 CFM and against 1,440 CFM for 20 room volumes per hour (4,320 cu ft). Order upflow with discharge plenum, MERV 11 (2A), steam humidifier (2B), control card (2C). RC-30 at 31.8 kW fails. RC-55 fails on 80 A MOCP, 99 in. width and 16 weeks.
   - The work **agrees**
5. Humidity: summer moisture from make-up air at 73 F dew point is about 7.4 lb/h at 186 CFM to a room at 80 F/40% (about 11.9 lb/h at 300 CFM). One RC-40 removes about 11.6 lb/h (3.6 kW latent). Winter humidification at 5 F/80% RH to 72 F/35% is about 4.2 lb/h at 186 CFM (about 5.6 lb/h to 45%), within the 10 lb/h steam canister. The ultrasonic unit is barred by guide 3.3b.
   - The work **agrees**
6. Mini-splits (CS-60): 13.2 kW each, so 3 needed for 37.2 kW plus 1 for N+1 = 4 units, \$30,440 with freight and start-up. They cool only down to 14 F outside against a 5 F winter design, have no MERV-rated filter and no humidifier, and would need two 208 V circuits at 50 A MOCP or more where only 2P-30 A spares exist, so they do not meet the guide.
   - The work **differs, and the work is right**: Four hold 39.6 kW alone, but fall short once heat from the added dehumidifier and air cleaner is counted; five is defensible.
7. Monitoring: 4 rack-inlet T/RH + 1 return T/RH + 1 room pressure + 2 leak ropes = 8 ports, one EM-8, \$2,895. Evidence of need: Rm 118 is over Class 8 at 5 um at 7 of 10 locations (mean 41,560 against 29,300), and logged RH is below 35% for about 4,540 of 8,733 hours and dew point above 59 F for about 1,530 hours.
   - The work **agrees**
8. Cost and dates: about \$98,000 against \$110,000 (cooling \$84,620 with both humidifiers, freight and start-up; make-up air \$7,520; monitoring \$2,895; first-year filters and canisters about \$1,950; mats and HEPA vacuum \$1,038). One humidifier instead of two saves \$2,950. RC-40 at 10 weeks from 1 May is on the dock 10 July, commissioned by 24 July, against the 7-day hold that must start by 3 August, so about one week of float. Latest dock date is 17 July.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
