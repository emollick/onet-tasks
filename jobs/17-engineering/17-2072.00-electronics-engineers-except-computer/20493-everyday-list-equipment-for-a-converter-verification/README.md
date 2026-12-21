# List equipment for a converter verification test

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › everyday assignment for O\*NET task 20493

> **O\*NET task:** Determine project material or equipment needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the test equipment and hook-up materials a power converter test program needs, matching them to lab stock, calibration, rentals and purchases. |
|:---|:---|
| Employer (invented) | Kaibab Power Conversion, Inc., Flagstaff, AZ |
| To hand over | Excel workbook with equipment by test, calibration, rental and materials lists |
| Time a person needs from scratch | **12 hours** (three estimates: 10, 12, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Albert Rahman, Engineering Manager  
> **To:** Daniel Scott  
> **Cc:** Rosemary Vega, Earl Banks  
> **Date:** Friday, December 11, 2026  
> **Subject:** Equipment list for the WDC-4812 DVT, need it Monday
>
> Daniel,
>
> I need the equipment and materials list for the WDC-4812-40 design verification. Testing starts January 11. The plan (DVT-1187 Rev B) is released and the dates are fixed, so work to it as written.
>
> Go through tests 6.1 to 6.10 and work out what each one needs, then what we already have that will do the job and what we don't. Use our own gear wherever it's good enough. Rent the rest from Copper State, lowest cost that does the job. Cables, thermocouple wire and other chamber hook-up come from the stockroom first, then we buy the shortfall.
>
> Send me one Excel workbook, DVT-1187-EQ.xlsx, with:
>
> 1. Equipment by test: the rating or accuracy needed, the asset number or rental item that covers it, and the dates it's tied up. Show the numbers behind anything you had to size.
> 2. What goes out for calibration, and on which pickup.
> 3. What we rent: item, quantity, delivery and return dates, weeks, cost.
> 4. Chamber hook-up materials: quantity needed, what's in stock, what to buy, cost.
>
> Rosemary will place the orders straight from 3 and 4, and Earl will pull and ship from 1 and 2, so make each one usable on its own. If something you picked needs a reason, put it on the line.
>
> I need it by noon Monday. Earl has to give Saguaro the calibration list that afternoon.
>
> Attached:
> - DVT-1187_RevB_Test_Plan.docx
> - Lab_Asset_Register_2026-12-10.xlsx (bookings are on the second tab)
> - Banks_Lab_Notes_2026-12-10.eml
> - Copper_State_Rental_Rates_Q1-2027.pdf
> - Stockroom_Extract_2026-12-10.csv
>
> Albert

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Banks\_Lab\_Notes\_2026-12-10.eml](inputs/Banks_Lab_Notes_2026-12-10.eml) · email, 1 KB
- [Copper\_State\_Rental\_Rates\_Q1-2027.pdf](inputs/Copper_State_Rental_Rates_Q1-2027.pdf) · PDF, 5 KB
- [DVT-1187\_RevB\_Test\_Plan.docx](inputs/DVT-1187_RevB_Test_Plan.docx) · Word document, 42 KB
- [Lab\_Asset\_Register\_2026-12-10.xlsx](inputs/Lab_Asset_Register_2026-12-10.xlsx) · Excel workbook, 11 KB
- [Stockroom\_Extract\_2026-12-10.csv](inputs/Stockroom_Extract_2026-12-10.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DVT-1187-EQ.xlsx](output/DVT-1187-EQ.xlsx) · Excel workbook, 40 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Albert,
>
> The equipment list is done: DVT-1187-EQ.xlsx, with your four lists on tabs 1 to 4 and the sizing on tab 5. Rentals come to \$2,615.00 and hook-up materials to \$718.25. Both are before freight and tax, and calibration charges are extra.
>
> **Dates to hold**
> - **Monday 14 December:** Earl gives Saguaro six asset numbers: KPC-0214, -0301, -0330, -0331, -0332 and -0351. All go on the 15 December pickup and are back 7 January. The scope (KPC-0301) can't go later, because the next pickup gets back after 6.3 starts.
> - **Monday 14 December:** Rosemary orders the materials.
> - **Friday 18 December:** This is the last day to order the rentals with stock guaranteed.
>
> **For you to decide**
> 1. **When do EV-01 to EV-04 get test 6.7?** The plan wants all eight units on 28 and 29 January, but those four are in the chamber until 5 February. The 6.7 equipment is free again 8 to 12 February, so they could run then at no extra cost.
> 2. **Is \$375 off the rentals worth a tighter schedule?** Using our two bench supplies at the chamber would save that, less one extra return shipment. But 6.8 could not start until 6.2 was finished and both supplies had moved. I kept them on the benches.
>
> **For Earl to confirm**
> - **Does Bench 1 have 208 V?** Test 6.6 needs 20.0 A, and the supply there now (KPC-0102) stops at 19 A. I swapped it with KPC-0104 from Bench 2, which needs 208 V. If there is none, add one PS-118 rental at \$160. Rosemary needs his answer before she orders.
> - **Which PC will log test 6.8?** The logger can't hold a full run in its own memory, and there is no PC on the register.
> - **Do we have a thermocouple welder?** The plan calls for welded beads, and there is no welder on the register.
> - **What do the contactor coils on TF-2291 and TF-2230 draw?** The register doesn't give the current for either, or the voltage for TF-2291. I assigned bench supplies that should cover them.
>
> **Choices you might question**
> - **20 A shunt (KPC-0231):** It is past due, but I left it off the calibration list. The 50 A shunt keeps 6.2 at ±0.42 % against the ±0.5 % limit.
> - **Thermocouple wire:** We are buying type T even though there is 800 ft of type K in stock. Type K gives ±2.4 °C, and the limit is ±2.0 °C.
>
> Daniel

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Equipment, calibration dates, rentals and wire purchases check out against the plan and stock. The slightly cheaper power-supply mix is disclosed in the workings, and open questions for the lab manager are clearly flagged where needed.
- **Nothing** (counts). Equipment, calibration dates, rentals and materials agree with the plan and source files, and can be acted on directly. The loosely worded "lowest cost" reason changes no order; the cheaper option and its drawbacks appear on the sizing sheet.
- **Nothing**. Equipment, calibration, rental and materials lists match the plan and stock, and the orders can be placed from them. The slightly cheaper supply mix is shown in the workings, and passing it over is sensible. Open site checks are clearly flagged.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The rental sheet calls the two rented chamber power supplies the lowest-cost choice that fits the outlets. The sizing sheet shows a mix of owned and rented supplies \$375 cheaper before extra freight. The choice is defensible, but the saving should be stated on the rental line. *(wording)*

The verdict: The workbook is accurate and ready to order and ship from: equipment choices, calibration pickup, rental dates and costs, and chamber materials all check out. Its only blemish is a \"lowest cost\" remark that its own back-up sheet qualifies.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | better | better |
| What it does best | It catches nearly every trap across ratings, calibration dates, outlets and bookings, and puts the reason and arithmetic on each line. | It gets every sizing, booking, calibration and outlet conflict right, and shows the working and reason beside each choice. | It matches every test to suitable, in-calibration equipment, avoids the booking, power and accuracy traps, and shows live calculations for each sizing choice. |
| What holds it back | The rental sheet calls the chamber supplies lowest cost, while a \$375 cheaper owned-and-rented mix appears only on the sizing sheet. | The rental tab calls the two chamber supplies lowest cost, while a \$375 cheaper mixed option appears only on the sizing tab. | The rental line calls the chamber supplies lowest cost, while a \$375 cheaper mixed option appears only on the sizing tab. |
| Why this grade | Rosemary and Earl could act on it directly. Equipment, calibration, rentals and materials are right, with workings shown and open questions flagged. Most engineers would miss at least one conflict; the only slip is an unstated \$375 alternative. | Purchasing and the lab can act on it straight away. It avoids the undersized supplies, probes, wire and expiring calibrations that commonly catch people out, and flags open questions. The one unstated saving does no harm. | The calibration list, rental order and materials order can all be used as they stand, with dates, quantities and costs that hold up. It catches conflicts many engineers would miss. The one slip concerns disclosure, not a wrong choice. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Equipment choices, calibration pickups, rental dates and material quantities all agree with the test plan, asset register and price lists. Rosemary and Earl can act from their own tabs, and the open questions are clearly flagged.
- **Nothing** (counts). The equipment choices, calibration dates, rental costs and material quantities agree with the plan and source files. The few facts missing from the records are clearly flagged for the right person, with a priced fallback for the power outlet.
- **Nothing**. Equipment picks, calibration dates, rental costs and material quantities agree with the plan, register, rate sheet and stock list. Orders and the calibration list can go out as written. Open questions are clearly flagged, with a fallback where it affects an order.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook picks suitable equipment for all ten tests, and its calibration dates, \$2,615 of rentals and \$718.25 of materials all check out. It also flags real gaps, such as four units being in the chamber during test 6.7. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | It catches nearly every hidden conflict in ratings, calibration dates, outlets and bookings, and shows live calculations behind each choice. | Every item is matched to a checked rating, calibration date, booking and outlet, so the rental and calibration lists can be acted on immediately. | Every equipment choice is traced to a live calculation, and it catches the hidden traps in calibration timing, power outlets, current ratings and wire accuracy. |
| What holds it back | It rents both chamber supplies although its own figures show a workable option using owned supplies that costs \$375 less. | The equipment tab is dense at 73 lines, and a few items, such as Bench 1 power and the logging PC, still need Earl's answer. | It is dense, and a few points, such as 208 V at Bench 1 and a cheaper rental mix, are left for others to settle. |
| Why this grade | The equipment choices, calibration pickups, rental weeks and wire purchases I checked agree with the source files. Each person can act from their own tab, and open questions are stated plainly. Most professionals would miss at least one trap. | It avoids the traps in the files: undersized supplies, wrong thermocouple wire, calibration lapsing mid-test and three-phase rentals that cannot be plugged in. Costs and dates check out, and it flags a real schedule clash most would miss. | The rental, calibration and purchase lists can be acted on as they stand, with correct dates, quantities and costs. It also spots a scheduling clash in the test plan that many engineers would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Source sizing reworked: 14.8 A (6.1-6.3, 6.5), 20.0 A (6.6), 29.6 A per pair and 59.3 A total (6.8), 11.1 A (6.10), 85 V for 6.7. All match, and the assigned supplies cover them.
- Loads, current probes and LISN checked against register and rate-sheet ratings: the selections and the reasons for rejecting others hold.
- 6.2 efficiency uncertainty recalculated at all 12 points: worst is 0.42 % at 75 V / 10 A with the 50 A and 100 A shunts, inside the 0.5 % limit.
- Calibration due dates compared with use dates for every recording instrument: the same six assets need to go out. Serials and due dates match the register.
- Saguaro turnaround counted with the 24 Dec to 1 Jan closure: 15 Dec returns 7 Jan, 22 Dec returns 14 Jan. Both match.
- Bookings and double use checked by script: no clash. The only overlap is the four-probe set, with one probe used at each bench.
- Rental dates, days, weeks and rates recomputed from the rate sheet: total \$2,615.00 confirmed.
- Cheaper rental option (\$375 less) checked: it is worked out on tab 5 and put to Albert in the message with the schedule trade-off, so it is a disclosed choice.
- Chamber wire gauge recomputed: 10 AWG input and 6 AWG output pass 0.5 V; 12 AWG and 8 AWG fail.
- Hook-up quantities, 10 % allowance, free stock, shortfalls, packs and prices recomputed: \$718.25 confirmed. The stock and pack lengths cut into enough 12 ft leads.
- Logger channels (58 of 60), type T and type K accuracy, chamber fit and 213 W heat load recomputed: all match.
- All ratings, fetch locations, stock rows and bins on the tabs compared with the source files by script: no mismatch.
- Message claims (dates, 6.7 unit conflict, missing PC and welder, coil data, 208 V fallback) traced to the inputs: all supported.
- Page images viewed for tab 1 (first and last pages), tabs 2, 3 and 4, and the end of tab 5: readable, no loss of content that matters.

Inspector 2:

- Source sizing at 90 % efficiency and lowest Vin: 14.8 A (6.1, 6.2, 6.3, 6.5), 20.0 A (6.6), 1.7 A at up to 85 V (6.7), 59.3 A in all (6.8), 11.1 A (6.10). All match, and each chosen supply covers its duty.
- Loads: 480 W, 648 W and the 2.5 A/µs step checked against the 8514, the Chroma pair, EL-212 and TF-2204. All adequate.
- Efficiency uncertainty for 6.2 recalculated with the 50 A and 100 A shunts: worst point ±0.42 % against ±0.5 %. Leaving the 20 A shunt uncalibrated is justified.
- Probes and LISN: 60 A inrush rules out the TCP0030A (50 A peak) and the A622 (100 kHz), so PR-402 is right. 11.1 A rules out the 10 A LISN, so EM-610 is right.
- Calibration: ten-working-day returns recounted with the Saguaro closure give 7, 14 and 19 January. The six assets listed are the right set, and every other recording instrument stays in date.
- Asset numbers, serials, ratings, cal dates and bookings compared with the register by script. No mismatches and no double-booked assets.
- Rentals: item rates, delivery and return dates, day counts and weeks recalculated. The total is \$2,615.00.
- Chamber power and fit: two PS-131 on two 208 V outlets and loads on 120 V work. Four units fit on two shelves with 4 in. clearance, and 213 W is under the 500 W limit.
- Logger: 58 channels on 60. Type T gives ±1.1 °C and type K ±2.4 °C against a ±2.0 °C limit. Type T is correctly chosen.
- Hook-up: wire gauge drops, 10 % allowance, allocated stock, shortfalls and pack rounding recalculated. The total is \$718.25, and stockroom prices, bins and lead times match.
- Rental alternatives on tab 5 rechecked. The cheaper arrangements are correctly priced and the trade-off on the supplies is disclosed to the manager.
- Message claims compared with the workbook and inputs, including the 6.7 unit conflict, order deadlines and open questions. All are supported.
- Looked at six of the nine page images (1 to 6) and page 9. All were readable, with no lost content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Source and load sizing: one unit draws 480 W / 0.90 / 36 V = 14.8 A; four units in test 6.8 draw 59.3 A (2.13 kW), two units 29.6 A. Test 6.6 needs 54 A x 12 V = 648 W of load and 20.0 A of source at 36 V. So KPC-0104 (37 A) must be on Bench 1 for 6.6 because KPC-0102 (19 A) is too small, and KPC-0102 serves Bench 2 for 6.5. Load KPC-0121 (1200 W) covers 6.6 because the paralleled Chroma pair is only 600 W. The Chroma pair covers the 2.5 A/us transient in 6.4. Test 6.7 needs more than 82 V at 4 A load, which the 80 V supplies cannot give: use KPC-0107 (HP 6035A).
   - The work **agrees**
2. Calibration, all on the 15 December pickup, back 7 January 2027 (ten working days, 24 Dec to 1 Jan excluded): KPC-0301 MDO3024 (due 8 Jan, used on Bench 2 in January), KPC-0214 DMM (due 15 Jan, needed as the fourth trigger-capable DMM 19 to 22 Jan), KPC-0330 logger with modules KPC-0331 and -0332 (due 29 Jan, used to 5 Feb), KPC-0351 hipot (due 18 Dec, used 8 to 9 Feb). KPC-0231 20 A shunt (past due 30 Nov) also goes if used for 6.2; using the 50 A and 100 A shunts in 6.2 instead is also valid. The hipot could go on a later pickup. No DMM rental is needed.
   - The work **agrees**
3. Chamber rentals for 6.8, delivered Fri 22 Jan, returned Fri 5 Feb, 2 weeks: 2 x GEN80-42 (PS-131), each feeding two units at 29.6 A, \$1,140; 1 x Chroma 6314A mainframe (EL-210) \$280 with 4 x 63106A (EL-212) \$760, 600 W per unit; 1 x 34901A (DL-525) \$80. The single SGA80/63 looks cheaper but needs three-phase power, which the chamber area does not have. The lab's own sources and loads are tied up on Benches 1 and 2 in the first week.
   - The work **agrees**
4. Other rentals: 1 x TCP0150 current probe (PR-402), delivered 20 Jan, returned 27 Jan, 1 week, \$190, because 60 A inrush exceeds the TCP0030A 50 A peak and the A622 has only 100 kHz bandwidth against 1 MHz needed; it fits the TekVPI input of the MDO3024. 1 x 3816/2 LISN, 16 A (EM-610), delivered 5 Feb, returned 12 Feb, 1 week, \$165, because 480 W / 0.90 / 48 V = 11.1 A exceeds the owned 10 A LISN. Rental total \$2,615 before freight.
   - The work **agrees**
5. Logger channels for 6.8: 12 thermocouples x 4 units + 2 chamber air = 50, plus Vin and Vout on 4 units = 8, total 58. Two owned 34901A modules give 40, so a third is needed for 60. The second 34970A is in production and not available.
   - The work **agrees**
6. Thermocouple wire: standard type K gives sqrt(1.0^2 + 2.2^2) = 2.4 C, outside the 2.0 C limit; special-limits type T gives 1.1 C. Need 50 x 12 ft = 600 ft + 10 % = 660 ft; 140 ft in stock, short 520 ft; buy one 500 ft and one 100 ft spool, \$583 (cheaper than the 1000 ft spool at \$840).
   - The work **agrees**
7. Lead gauges at 24 ft round trip and 0.5 V limit: output 6 AWG (about 0.38 V at 40 A; 8 AWG gives 0.60 V), input 10 AWG (about 0.36 V at 14.8 A; 12 AWG gives 0.56 V). Each colour needs 48 ft + 10 % = 53 ft. Buy 1 x 25 ft of 6 AWG red (\$61.25), 2 x 25 ft of 10 AWG black (\$59.50, only 18 ft unallocated) and one pack of 10 AWG 1/4 in. lugs (\$14.50, need 9, have 6). Materials total with thermocouple wire \$718.25.
   - The work **agrees**
8. From stock with no purchase: 6 AWG black, 10 AWG red, 18 lugs for 6 AWG 1/4 in., 9 lugs 10 AWG #10, about 106 ft of 22 AWG twisted pair, thermal epoxy, 4 in-line midget holders, and 8 KLKD 20 A fuses (4 fitted, 4 spare). The ATO blade fuses are rated only 32 V DC and cannot be used on a 75 V input.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
