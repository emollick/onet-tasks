# Convert a breaker excavator to run a shear

[All jobs](../../../README.md) › [Repair](../../README.md) › [Mobile Heavy Equipment Mechanics, Except Engines](../README.md) › demanding assignment for O\*NET task 3008

> **O\*NET task:** Read and understand operating manuals, blueprints, and technical drawings.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out from drawings and manuals how to refit a slag-pit excavator for a hydraulic scrap shear, and write the packet the repair crew will follow. |
|:---|:---|
| Employer (invented) | Fall Creek Mill Services (steel mill services contractor), Indianapolis, IN |
| To hand over | Word work instruction, Excel workbook and one-page PDF plumbing drawing |
| Time a person needs from scratch | **21 hours** (three estimates: 18, 21, 22) |
| Left for a person after the AI | **15 minutes**, so 98.8% of a person's time is saved (three judges: 13 minutes, 15 minutes, 21 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER 26-00318**  
> **Unit:** E-417, Tamarack TX490LC-7, S/N T49-70318  
> **Location:** South Harding Shop, Indianapolis, Bay 6  
> **Opened:** Wed Jan 14, 2026, 08:12  
> **Opened by:** Josiah Jones, Fleet Maintenance Planning  
> **Approver:** Olivia Garrett, Shop Superintendent  
> **Priority:** 2  
> **Job:** Fit Corvane MS55R shear, S/N MS55R-0417
>
> E-417 came off the breaker at the slag pit and is going to Terry West's scrap prep yard with the shear on the stick. Shear lands here Tuesday. I need the fit-up packet so stores can order and the bay crew can do the job from paper.
>
> Work it up from the drawings and manuals attached. Jin has already measured the machine. Ethan pulled availability this morning.
>
> Hand over three files:
>
> 1. **Work instruction, Word (.docx), 4 pages max.** Front page is for Olivia: what we are doing to the machine, a straight answer on each of Terry's three asks (reach, speed, date), and anything she has to decide. The rest is for the crew: the work in order, with settings, torques and the checks to pass before it ships.
>
> 2. **Workbook, Excel (.xlsx).** One sheet listing every line from the control valve to the shear, with what stays, what comes off and what goes on. Give size, rating, length, ends and which port it lands on. One sheet for the parts order with part numbers and quantities. One sheet for machine settings, before and after. Show the math behind flows, cycle time, hose lengths, shims and reach.
>
> 3. **Plumbing drawing, one page, PDF.** The work tool circuits as they will be when we are done, control valve and tank to shear ports. Tag everything so a mechanic can check the machine against it.
>
> Due noon Friday January 16. Order goes in that day before the 14:00 cutoff. Olivia signs off the packet, then it goes straight to the bay. Nobody will be around to explain it to second shift, so make it stand on its own.
>
> Attachments:
> - TX490LC-7 hydraulic schematic 490-7H-2010
> - TX490LC-7 manual extract 490-OM-07
> - Corvane installation manual MS-IOM-55
> - Corvane drawing MS55R-GA-490
> - E-417 walk-around and stick end sketch (Jin Jensen)
> - E-417 monitor export
> - Stores availability
> - Terry West and Lisa Moreno emails
>
> J. Jones

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvane\_MS55R\_general\_arrangement\_MS55R-GA-490.pdf](inputs/Corvane_MS55R_general_arrangement_MS55R-GA-490.pdf) · PDF, 41 KB
- [Corvane\_MS55R\_installation\_manual\_MS-IOM-55.pdf](inputs/Corvane_MS55R_installation_manual_MS-IOM-55.pdf) · PDF, 47 KB
- [E-417\_monitor\_export\_2026-01-13.csv](inputs/E-417_monitor_export_2026-01-13.csv) · CSV table, 1 KB
- [E-417\_stick\_end\_sketch.png](inputs/E-417_stick_end_sketch.png) · picture, 82 KB
- [E-417\_walkaround\_JJensen.docx](inputs/E-417_walkaround_JJensen.docx) · Word document, 38 KB
- [Email\_LMoreno\_MS55R\_shipment\_2026-01-13.eml](inputs/Email_LMoreno_MS55R_shipment_2026-01-13.eml) · email, 1 KB
- [Email\_TWest\_shear\_needs\_2026-01-12.eml](inputs/Email_TWest_shear_needs_2026-01-12.eml) · email, 1 KB
- [Stores\_availability\_WO26-00318.xlsx](inputs/Stores_availability_WO26-00318.xlsx) · Excel workbook, 66 KB
- [TX490LC-7\_OMM\_extract\_490-OM-07.pdf](inputs/TX490LC-7_OMM_extract_490-OM-07.pdf) · PDF, 54 KB
- [TX490LC-7\_hydraulic\_schematic\_490-7H-2010.pdf](inputs/TX490LC-7_hydraulic_schematic_490-7H-2010.pdf) · PDF, 55 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WO26-00318\_E-417\_Plumbing\_Drawing.pdf](output/WO26-00318_E-417_Plumbing_Drawing.pdf) · PDF, 16 KB
- [WO26-00318\_E-417\_Work\_Instruction.docx](output/WO26-00318_E-417_Work_Instruction.docx) · Word document, 44 KB
- [WO26-00318\_E-417\_Workbook.xlsx](output/WO26-00318_E-417_Workbook.xlsx) · Excel workbook, 37 KB

WO26-00318\_E-417\_Plumbing\_Drawing.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WO26-00318_E-417_Plumbing_Drawing.pdf, page 1" width="420"></a>

WO26-00318\_E-417\_Work\_Instruction.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="WO26-00318_E-417_Work_Instruction.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Josiah,
>
> The E-417 packet is ready for Olivia: a 4-page work instruction, the workbook, and a one-page plumbing drawing (print it 11x17). The machine can carry and run the shear, but Terry does not get all three of his asks.
>
> - **Reach:** 25 ft works over the front, but not over the side. With the shear pointing straight out, the side is about 1,200 lb over the chart at ground level. I set the side limit at 22 ft 6 in to the stick pin.
> - **Speed:** 12 seconds, not 10. The control valve limits how fast the jaw can open, and no setting gets around that.
> - **Date:** The truck leaves Monday February 2, not January 26. The right side boom line, 490-7H-5120, takes 8 working days with no expedite, so ordered Friday it lands January 29. I allowed one day to fit it and one to test.
>
> **Order that line first.** If it goes in by 14:00 Thursday January 15, the truck moves up to Friday January 30. The full order is \$4,385.60. Nothing is expedited, because nothing else sets the date.
>
> **Two things the bay must get right**
> - The shear port letters do not match ours. Our A5 line goes to shear port B, and that keeps push forward to close.
> - The drain line as piped would put at least 65 psi on a shear port rated for 50. It moves to the drain manifold.
>
> **Please chase before Tuesday**
> - **SV-12 bolt pattern:** The hose on SV-12 now has the smaller flange pattern, and the new line is listed with the larger one. Have Ethan ask Tamarack when he orders. A mismatch could move the date.
> - **Test fittings:** The gauge fittings and a gauge that reads 1,950 psi clearly are not on the stores list. Check the bay test kit.
> - **Pins:** Pin diameters are good, but nobody has checked their length in the new bracket. Two spares are on hand.
>
> **My assumptions**
> - The drain hose under the deck plates runs as the schematic shows. Jin did not lift the plates, so the crew traces it first and stops if it differs.
> - The stopwatch limits, the main and rotation relief limits, and the 4 in of slack in the deck drain hose are my figures.
> - The oil gets cleaned and sampled, and changed only if the second sample fails.
>
> The "Prepared by" lines are blank for you to fill in.
>
> Files are in output/:
> - WO26-00318_E-417_Work_Instruction.docx
> - WO26-00318_E-417_Workbook.xlsx
> - WO26-00318_E-417_Plumbing_Drawing.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 2 | 3 |
| Without it | 1 hour 30 minutes | 3 | 5 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The parts, settings, hose sizes and reach limit are sound. But the approver is wrongly told the requested date is impossible for lack of hose, and the crew's test steps leave gaps in safety and oil cleanliness.
  - Work out the January 26 option using two bought-in 9 ft hoses, then offer it to Olivia with cost and risks, or rule it out with a true reason. (45 minutes)
  - Give the crew a safe way to read the pressure gauges at the shear and stick end from 75 ft away, and list the parts needed. (15 minutes)
  - Add a step to run the cleaned oil through the whole machine and filter it again before taking the sample that clears the shear to run. (10 minutes)
  - Add to the shipping list: remove the test fitting from both rotation lines, reconnect and tighten the hoses, and check for leaks. (5 minutes)
- **1 hour 30 minutes** (counts). The engineering, parts and settings are sound and usable. But the approver is told the wanted date is impossible without a workable option being considered, and a few crew steps leave gaps in safety and final checks.
  - Work out whether two ready-made hoses on two-day delivery could meet January 26, then offer that choice to the approver or rule it out with a reason. (50 minutes)
  - Give the crew a safe way to read the two pressure gauges near the running shear, such as a long gauge hose, and list the parts. (20 minutes)
  - Change the oil cleaning step so oil is circulated through the whole machine before the sample that decides whether it can ship. (15 minutes)
  - Add to the shipping list: remove the test fitting from both rotation lines, retighten those joints and check them for leaks. (5 minutes)
- **1 hour 35 minutes**. The plumbing, pressures, hose sizes and reach answer are sound. But the approver is told the requested date is impossible without a likely workaround being considered, and the crew's test steps leave safety and oil-cleanliness gaps.
  - Work out whether two ready-made 9 ft hoses on two-day expedite make January 26 possible, then offer it or rule it out on the front page, workbook and order. (60 minutes)
  - Give the crew a safe way to read the rotation and drain pressures from outside the 75 ft zone, and add any long gauge line needed to the parts list. (20 minutes)
  - Add a step to run cleaned oil through the whole machine and filter again before taking the second sample, since about half the oil sits outside the tank. (10 minutes)
  - Add to the shipping list: remove the test fitting from both rotation lines, reconnect and tighten the hoses to 89 lb-ft, and check for leaks. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The approver is told January 26 is impossible because there is too little high-pressure hose. Buying two ready-made 9 ft hoses on two-day expedite leaves about 36 ft needed against 40 ft in stock. That option should have been offered or ruled out with a reason. *(reasoning or advice)*
2. The oil is filtered in the tank only and sampled straight away, and that sample is the final ship check. About half the 188 gallons sits outside the tank. The oil should be circulated through the machine before sampling. *(reasoning or advice)*
3. The crew is told to stay 75 ft back when the shear runs, yet two checks need small gauges read at the shear and stick end while it is powered. No long gauge line or other safe way to read them is given. *(reasoning or advice)*

Slips that would do no harm:

1. The shipping list removes the test fitting from the drain port only. It never says to remove the one used on the rotation lines, L3 and L4, or to retighten those joints. *(missing)*
2. The front page says about \$3,800 of stock will be used. It leaves out \$564 of stock relief cartridge and flange kits, so the figure should be about \$4,360. *(fact or figure)*
3. The line list was meant to give every length. It omits the measured 37 ft run of the right side line and says only 'Factory length' for its new sections. *(missing)*
4. The settings sheet says its 'before' values were read from the machine. The 2,610 psi rotation relief figure is only the schematic's factory setting, so the real starting pressure is unknown. *(fact or figure)*
5. The plumbing drawing shows the rotation relief valve, RV-9, emptying into its own tank connection. On this machine it empties into the valve's return line, which joins the main return. *(fact or figure)*

The verdict: The hose routing, pressures, flows, hose lengths, shims and reach limits are correct and clearly laid out for the crew. But it wrongly rules out the January 26 date, its oil check does not prove the oil is clean, and two gauge checks conflict with its safety distance.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the dangerous hidden problems (under-rated hoses, drain into the return, side overload, swapped port letters) and turns them into clear settings and steps. | It catches the hidden plumbing hazards: the under-rated hose and return line, the crossed port letters and the over-pressured drain, with math that checks. | It catches the dangerous traps: under-rated lines, swapped port letters, drain back-pressure and over-the-side overload, with the math shown for each. |
| What holds it back | It rules out January 26 without considering expedited ready-made hoses, and its oil cleaning and powered gauge-reading steps have practical gaps. | It rules out January 26 without testing a bought-in hose option, and samples the oil before circulating it through the whole machine. | It tells the approver January 26 is impossible without testing a workable bought-hose option, and samples oil before circulating it through the machine. |
| Why this grade | The parts, pressures, hose lengths, shims and reach answer check out against the manuals, and a crew could work from it. The missed date option and oil-flushing gap are real, but most experienced people would miss more. | The parts, pressures, hose lengths, shims and reach limits are right, and a crew could work from the three matching files. The missed date option, oil sampling order and gauge-reading gap are real but fixable. | The plumbing, settings, parts and reach answers are right, and a second-shift crew could work from them. The missed faster-date option, weak oil-cleaning step and unsafe gauge reading need fixing, but most professionals would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **13 minutes**. The parts order, settings, hose lengths and answers to Terry hold up. But the first jaw test would show no movement on a correctly connected shear, confusing an unsupervised shift, and two stocked items are missing from the draw list.
  - Rewrite the first jaw test in step 21: pull the lever back to open the jaw first, then push forward to close, stopping if either goes the wrong way. (5 minutes)
  - Add the 10,000 psi test coupling (TP-10K) to the stores draw list, and correct the workbook and message notes saying no such fitting is in stores. (6 minutes)
  - Change the large-pattern blank flange quantity from one to two on the draw list, so both open ends can be sealed while waiting for the boom line. (2 minutes)
- **15 minutes** (counts). The parts order, hose connections, pressures, reach, speed and date answers are sound. One test step would confuse a crew working without help, and the draw list and stock cost need small corrections before sign-off.
  - Rewrite the first jaw test so the crew pulls the lever back to open the jaw first, then pushes forward to close it, because the jaw starts closed. (5 minutes)
  - Add the stocked pressure test coupling and a second large blank flange to the stores draw list, and correct the note saying the gauge fitting is not in stores. (7 minutes)
  - Correct the stock cost on the approval page from about \$3,800 to about \$4,360, so the approver signs for the right amount. (3 minutes)
- **21 minutes**. The main answers, part choices, settings and hose connections hold up against the manuals. A few quick corrections are needed first, because the crew works from paper alone and the first jaw test would confuse them.
  - Rewrite the first jaw test so the crew pulls the lever back to open the jaw first, then pushes forward to close it, because the jaw starts closed. (6 minutes)
  - Add the stocked test coupling TP-10K to the workbook's draw list, and correct the notes in the workbook and message saying no gauge fitting is in stores. (8 minutes)
  - Raise the large-pattern blank flange from one to two on the draw list, so both open pipe ends can be sealed until the boom line arrives. (3 minutes)
  - Correct the stock cost on the approver's front page from about \$3,800 to about \$4,360, so she signs for the right amount. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The first function test tells the crew to push the lever forward and see the jaw close. The jaw is already closed from step 1, so a correctly connected shear will not move. The test should open the jaw first, then close it. *(reasoning or advice)*
2. The workbook and message say the gauge fitting for the main pressure test port is not in stores and send people to search the bay test kit. Stores lists a 10,000 psi test coupling, TP-10K, with eight on hand. It should be on the draw list. *(fact or figure)*

Slips that would do no harm:

1. The front page tells the approver the job uses about \$3,800 of stock. That leaves out \$564 of stock parts listed in the order section: one relief cartridge and nine flange kits. The right figure is about \$4,360. *(fact or figure)*
2. The crew must blank the selector valve and also plug the open end of the new stick line until January 29. Only one large-pattern blank flange is listed, and two may be needed. Stores has three. *(missing)*
3. The plumbing drawing shows the rotation circuit's relief valve, RV-9, emptying straight to tank. On the machine it empties into that valve's return passage and then the main return line. *(fact or figure)*

The verdict: A strong, usable packet: the hookup, pressures, flows, hose lengths, lifting limits and dates are right, and the manager gets straight answers. Before it goes to the bay, fix the first jaw test, which starts with the jaw already closed, and some parts-list slips.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the dangerous items: low-pressure return line, crossed port letters, over-pressure drain and side overload, and gives Terry straight, calculated answers. | It catches the hidden traps: crossed port letters, under-rated lines, the drain over its pressure limit, side overload and the true delivery date. | It catches the traps that would hurt someone or burst a line: crossed port letters, weak hoses, drain back-pressure, and side reach over the lift chart. |
| What holds it back | The first jaw test starts by closing an already closed jaw, and the stocked gauge coupling is wrongly reported as not in stores. | The first jaw test says push forward and watch it close, but the jaw is already closed, so second shift could be puzzled. | The first jaw test starts by closing a jaw that is already closed, and the stocked test-port coupling is wrongly reported as missing. |
| Why this grade | The hose ratings, connections, settings, parts, load limits and delivery date are right, and the crew can work from it. The confused first jaw test and missed coupling cost minutes, where most professionals would miss something bigger. | The order, pressures, hose lengths and answers to Terry are sound and usable, and dangerous errors were avoided. The muddled first jaw test and missed test coupling are quickly fixed in the bay. Most experienced people would miss more. | All three files are usable, the hard calculations are right and shown, and Terry's requests get straight answers. The mistakes would cost the crew some minutes of confusion, not a failed job or an injury. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Flows and cycle time recalculated: close 6.26 s at 95 gpm, open 5.69 s at 50 gpm, 11.95 s total, 104.5 gpm back through V5. All match.
- Port crossing traced on both schematics: A5/L1 to shear B (big side, closes) and B5/L2 to shear A. Correct, and forward stays close.
- Whip hose lengths worked out from the sketch and GA: longest 79.8, 70.5 and 65.8 in. Cuts of 90, 80 and 75 in all fall within 10 to 20 percent over.
- Shims recalculated: 1.5 mm each side at the stick pin leaves 0.028 in, 1.0 mm each side at the link pin leaves 0.027 in. Both in range.
- Reach recalculated: 12,020 lb at 29.83 ft. Side is about 1,200 lb over at ground level and front is OK. The 22.5 ft side limit holds.
- Dates checked with January 19 closed: a Friday order lands January 29, a Thursday order lands January 28. Truck dates follow correctly.
- Pressure settings, cartridge range, ratings and torques checked against the Tamarack and Corvane manuals. All match.
- Drain reroute checked: L5 joins the return ahead of CV-3 (65 psi), and DM-1 port 5 is the spare to tank. Correct.
- Part numbers, quantities, stock, prices and totals checked against the stores file. Order of \$4,385.60 and stock of \$3,795.16 are correct.
- Claim that gauge fittings are not on the stores list checked: TP-10K test couplings are listed with 8 on hand, so the claim is wrong.
- Step sequence walked through for jaw position: the jaw is set down closed and never opened before step 21.
- Drawing and page images viewed: one page, readable, and tags agree with the workbook and instruction.

Inspector 2:

- Jaw flow and cycle time recalculated: ratio 2.09, close 95 gpm 6.26 s, open 50 gpm 5.69 s, total 11.95 s. Matches.
- Port mapping traced on both schematics: A5/L1 to shear B (cap end, closes), B5/L2 to shear A (opens), lever swap Off. Correct.
- Whip hose lengths recalculated with the peak at mid-curl: 79.8, 70.5 and 65.8 in longest distance. Cuts of 90, 80 and 75 in fall inside 10 to 20 percent.
- Shims recalculated from 17.02 and 15.20 in: 1.5 mm and 1.0 mm each side leave 0.028 and 0.027 in. Correct.
- Reach recalculated with 12,020 lb at 29.83 ft: front is OK, side is about 1,200 lb over at ground level. The 22 ft 6 in limit is supported.
- Dates recalculated with January 19 closed: 490-7H-5120 lands January 29 if ordered Friday, January 28 if ordered Thursday. Correct.
- Pressure ratings checked against the 5,370 psi relief: 4SH (4,714), R13 (5,000) and R2 are correctly rejected, and R15 is correctly used.
- Case drain traced: the existing L5 joins upstream of CV-3 (65 psi). The move to DM-1 port 5 is correct, and the fittings match.
- Stock-hose alternative for L2 checked: R15 footage is short as stated.
- Torques, relief cartridges, SV-12 position, monitor settings and RV-9 turns checked against the manuals. Correct.
- Parts quantities, on-hand figures, prices and bins checked against the stores file. Order total of \$4,385.60 is correct. Stock value and test fittings do not fully agree.
- Drawing compared with schematic 490-7H-2010 sheet 2: main routing is correct and legible, but the RV-9 discharge is drawn differently.
- Page count and page images checked: 4-page Word file and one-page 11x17 PDF, nothing overlapping or cut off in the pages viewed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CYLINDER. Bore 9.00, rod 6.50, stroke 36.00 in. Cap area 63.62 sq in. Rod-end area 30.43 sq in. Ratio 2.09. Cap volume 9.91 gal, rod-end volume 4.74 gal.
   - The work **agrees**
2. HOOKUP. Shear port B is the cap end and closes the jaw. Shear port A is the rod end and opens it. L1 (from A5) to B. L2 (from B5 through SV-12) to A. Lever swap Off keeps forward as close. L3 and L4 go to R1 and R2; either way round is fine. L5 to D.
   - The work **agrees**
3. FLOWS. Open: the return is 2.09 x pump flow. V5 limit is 110 gpm, so open is at most 52.6 gpm, which is 50 on the 5 gpm steps (return 104.5). 40 or 45 is fine if the worker wants margin or lower hose speed. Close: 95 gpm is the shear maximum and the fastest; the return is 45 gpm through L2 and SV-12. 90 is fine. If the worker put the cap end on L2, SV-12 limits close to 80 and open to 38 (35 set), about 15.6 s.
   - The work **agrees**
4. CYCLE. Seconds = gallons / gpm x 60. 95 close = 6.26 s. 50 open = 5.69 s. Total 11.95 s. 95/45 = 12.6 s. 90/50 = 12.3 s. 95/40 = 13.4 s. The wrong answer, 95/95, gives 9.3 s and seems to meet the 10 s request, but would return 199 gpm through a 110 gpm valve.
   - The work **agrees**
5. PRESSURES. Main relief 4,980 psi, unchanged. RV-A5 from 2,900 to 5,370 psi with a new cartridge 490-7V-1187 (the fitted 490-7V-1185 tops out at 3,200). RV-B5: plug out, 490-7V-1187 in, 5,370 psi. RV-9 from 2,610 to 2,000 psi. AUX-2 flow 10 to 14 gpm, 12 typical. SV-12 from B to S. Monitor: new slot, Two-way, A 90 to 95, B 40 to 50, swap Off. Every part of the main circuit must be rated 5,370 psi or more, so R13 hose (5,000 psi) is not acceptable either.
   - The work **agrees**
6. LINES. L1 stays except the boom-to-stick jumper (4SH, 325 bar = 4,714 psi), replaced by R15 x 108 in with Code 62 ends. L2: everything from SV-12 to the stick end comes off; 490-7H-5120 and 490-7H-5132 go on. The tube from B5 to SV-12 (item 12, 6,000 psi) stays. Filter F7 stays but is out of the circuit with SV-12 in S. L3 and L4 stay. L5 stays on boom and stick, but the deck end moves from the return tube to DM-1 port 5.
   - The work **agrees**
7. THREADS AND FLANGES. 2.62 x 1.25 bolt centers is 1-1/4 Code 62 (6,000 psi). 2.31 x 1.19 is 1-1/4 Code 61 (4,000 psi). 1-3/16-12 flat face is size 12 O-ring face seal. 3/4-16 with a 37 degree cone is size 8 flare. Shear R1, R2 are size 12 O-ring boss and D is size 8 O-ring boss.
   - The work **agrees**
8. WHIP HOSES. Longest distance is the two radii from the stick pin added together, because the fittings line up through the pin in mid-travel. Main: 52.8 + 27.0 = 79.8 in at 48.8 degrees of curl; finished length 87.8 to 95.7 in. Rotation: 47.5 + 23.0 = 70.5 in; 77.6 to 84.6 in. Drain: 44.4 + 21.4 = 65.8 in; 72.4 to 79.0 in. At the end positions the main distance is only 67.4 in (fully out) and 62.9 in (fully curled), and 73.4 in when straight.
   - The work **agrees**
9. LIFT. Hanging weight 10,640 + 1,210 + 170 = 12,020 lb. Balance point 58 in = 4.83 ft past the pin. Pin at 25 ft puts the load at 29.83 ft. Side, 30 ft column, ground to +10 ft: 10,700 to 11,100 lb, less than 12,020. Front, 30 ft column: 17,400 to 17,900 lb, enough. Side limit by the 25 ft column (14,200 lb): pin at 20.2 ft. By interpolation at ground level: load at 28.1 ft, pin at 23.3 ft. The 9 ft 6 in stick does not fix it (11,000 to 11,300 lb at 30 ft side). The coupler (1,050 lb) is off, so it is not added.
   - The work **agrees**
10. SHIMS. Stick: 432.3 - 428.6 = 3.7 mm gap. Two 1.5 mm shims leave 0.7 mm (0.028 in). Link: 386.1 - 383.4 = 2.7 mm gap. Two 1.0 mm shims leave 0.7 mm. The allowed range is 0.5 to 1.0 mm.
   - The work **agrees**
11. PARTS ORDER. 490-7H-5120 x1. 490-7H-5132 x1 (in stock). 490-7V-1187 x2 (one in stock). 490-7E-3340 x1. Hose HB-R15-20 about 24 to 25 ft for two whips and the L1 jumper (40 ft in stock). HE-62-20-R15 x6. FL-62-20 x4 to x6. HB-R17-12 about 13 to 15 ft, HE-FS-12 x4, AD-OB12-FS12 x2. HB-R17-08 about 13 to 15 ft, HE-37-08 x4, AD-OB08-3708 x2, and one PL-OB08 (or reuse the plug from DM-1). Shims SH-110-15 x2 and SH-110-10 x2. Return and pilot filters, oil and sleeves are sensible additions.
   - The work **agrees**
12. DATE. Ordered January 16, day 1 is January 20 and day 8 is January 29. Ordered January 14 before 14:00, day 8 is January 27. Either way January 26 fails. Other parts arrive earlier without expedite charges, so paying to expedite them gains nothing. Making L2 from stock R15 hose does not work: L2 is 37 ft and only about 15 ft is left after the other hoses.
   - The work **agrees**
13. PRESSURE TRAP IN THE CREW STEPS. With the jaw closing at 4,980 psi and the rod-end line blocked by a closed stop valve at the stick, rod-end pressure can reach 4,980 x 2.09 = 10,400 psi, and the port relief is on the wrong side of the valve to help.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Opening the jaw returns more oil than the pump sends. Facts needed: cylinder bore and rod (shear drawing sheet 1), V5 limit of 110 gpm (host schematic sheet 3), and trade knowledge of cylinder area ratio. No file mentions it. A professional sets open flow at about 50 gpm and tells the yard that 10 seconds is out of reach.
- Matching port letters is the wrong hookup. Shear schematic sheet 3 shows port A on the rod end and port B on the cap end. SV-12, rated 80 gpm, sits in L2 only. A professional puts the cap end on L1 so the large return avoids SV-12.
- The machine is built for one-way breaker flow. Schematic sheet 2 shows SV-12 sending L2 to a filter, the B5 relief hole plugged, and the second pilot station blanked. L2 is return-grade hose and Code 61, seen only from laylines and bolt spacing in the walk-around. The L1 jumper was also replaced in 2023 with lower-rated hose. A professional converts the whole circuit.
- The line tagged DRAIN is not a free drain. Following L5 from schematic sheet 2 to sheet 1 shows it joins the return ahead of the 65 psi check CV-3. The shear allows 50 psi. A professional moves it to the spare DM-1 port.
- The lift chart looks fine at 25 ft over the side if the shear weight is compared at the stick pin (12,020 against 14,200 lb). The shear balances 58 in beyond the pin, so the load is really at about 29.8 ft. A professional refuses the side reach and allows the front.
- The longest whip hose distance is in mid-travel, not at either end. It needs the stick sketch, the shear drawing and the travel angles together.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Sets jaw-open pump flow from the oil the cylinder pushes back, not from the shear flow range. | States that when the jaw opens, oil leaves the large end of the cylinder at about 2.09 times pump flow (63.6 sq in against 30.4 sq in). Checks that return flow against the 110 gpm limit of valve section V5 and sets the open flow at 40 to 50 gpm. At 50 gpm the return is about 105 gpm. Close flow is set separately at 90 or 95 gpm. |
| c2 | 8 | Connects line L1 (port A5) to shear port B, and L2 to shear port A, with the reason. | L1 goes to shear port B, the large (cap) end of the cylinder, so A5 closes the jaw. L2 goes to port A, the rod end. Gives the reason: opening sends about 105 gpm back and selector valve SV-12 in line L2 is rated only 80 gpm, so the big return must come back through L1. Lever swap stays Off so forward still closes. |
| c3 | 4 | Tells Terry plainly that a 10-second cycle cannot be met and gives the real figure. | Answer is no. Gives a full close and open of about 12 to 13.5 seconds (95 close and 50 open gives 6.3 + 5.7 = 12.0 s; 45 open gives 12.6 s). Says what limits it, the return flow through the valve. |
| c4 | 10 | Replaces the whole low-pressure L2 line, SV-12 to stick end, with the two correct line groups. | Removes the L2 boom foot hose, boom tube, jumper hose, stick tube and stop valve BV-2. Orders 490-7H-5120 (boom) and 490-7H-5132 (11 ft 2 in stick). Explains that L2 was a breaker return and now sees full pressure: R2 hose in 1-1/4 is about 1,600 to 1,800 psi and Code 61 flanges (2.31 x 1.19 bolt pattern) are 4,000 psi, against 5,370 psi relief. |
| c5 | 5 | Catches that the L1 boom-to-stick hose is also under-rated and replaces it. | Identifies the L1 jumper hose as 4SH at 325 bar, about 4,710 psi, below both 4,980 psi main relief and 5,370 psi port relief. Replaces it with a 108 in, 6,000 psi R15 hose with Code 62 ends, shop-made or 490-7H-5103. Keeps the rest of L1. |
| c6 | 7 | Fits the high-range relief cartridge at both A5 and B5 and sets both to 5,370 psi. | Orders two 490-7V-1187 cartridges (one is in stock). Removes the 490-7V-1185 at A5 because its range stops at 3,200 psi. Removes plug PL-B5 and fits the second. Both set to 5,370 psi. Main relief stays at 4,980 psi. |
| c7 | 7 | Makes valve section V5 work both ways: pilot kit fitted, SV-12 moved, monitor set to two-way. | All three present. (1) Blanking plate BP-52 comes off and pilot kit 490-7E-3340 goes on with its hose to pb5, otherwise the jaw closes but will not open. (2) SV-12 moves from B to S. (3) Tool type is set to Two-way with both direction flows entered. |
| c8 | 10 | Moves drain line L5 off the pressurised return tube to the spare port 5 on drain manifold DM-1. | Traces L5 to the return line ahead of back-pressure check CV-3, which holds at least 65 psi, above the 50 psi limit at shear port D. Moves L5 to spare port 5 on DM-1, which runs straight to tank. Plugs the old branch on the return tube. New 1/2 in hose from the boom foot bulkhead at least 84 in long. |
| c9 | 10 | Refuses 25 ft reach over the side, using the shear balance point and full hanging weight. | Uses 12,020 lb (10,640 + 1,210 + 170) and adds 58 in (4.8 ft) beyond the stick pin, so a 25 ft pin is a 29.8 ft load. Side capacity there is about 10,700 to 11,100 lb, so no. Front is about 17,400 lb or more, so yes. Gives a side limit for the pin of about 20 ft; up to 23.3 ft is acceptable if interpolation is shown. Warns against swinging from front to side at 25 ft. |
| c10 | 8 | Whip hose lengths use the longest distance in mid-travel, and the end fittings match the threads. | Main hoses 88 to 96 in finished length (longest distance 79.8 in, near 49 degrees of curl). Rotation hoses 77 to 85 in. Drain hose 72 to 79 in. Ends: 1-1/4 Code 62 flanges on the main lines; 3/4 face seal to O-ring boss adapters for rotation; 37 degree flare to O-ring boss adapter for the drain. |
| c11 | 4 | Shim thickness comes from the measured widths, and the quick coupler comes off. | Stick pin: 17.02 in is 432.3 mm, less 428.6 mm, leaves a 3.7 mm gap; fit 1.5 mm each side. Link pin: 386.1 less 383.4 leaves 2.7 mm; fit 1.0 mm each side. Each keeps about 0.7 mm. The coupler is removed and the bracket pinned straight to the stick. |
| c12 | 4 | Says January 26 cannot be met, names the part holding it, and gives a supported date. | Answer is no. The boom line group 490-7H-5120 takes 8 working days with no faster freight. Ordered Friday January 16 and with stores closed January 19, it lands Thursday January 29 (Tuesday January 27 if Olivia releases it on the 14th). Shipping follows fitting and test, about January 30 to February 3. |
| c13 | 5 | Crew instructions include the trade safeguards the manuals leave out. | At least three of: (1) both stop valves locked open before the jaw is worked, because a closed valve on the L2 side can multiply pressure to about 10,400 psi; (2) oil sampled, filters changed and lines flushed before the shear is connected, because of breaker service; (3) port D pressure read warm while the jaw is opening, the worst case; (4) jaw strokes timed against the calculated seconds to prove flow. |
| c14 | 7 | The one-page drawing lets a mechanic trace every changed line correctly and agrees with the other files. | One legible page. Shows V5, both port reliefs at 5,370 psi, SV-12 in S, L1 to port B, L2 to port A, L3 and L4 to rotation, L5 to DM-1 port 5 and tank, the plugged old branch and the pilot to pb5. Hydraulic symbols are recognisable, lines do not overlap text, and tags match the workbook. |

Fatal mistakes:

- The original breaker return line L2 (R2 hoses, Code 61 flanges, old tubes or stop valve BV-2) is left in service between SV-12 and the shear at main circuit pressure. It can burst next to the crew.
- One of the three files is missing or will not open, so stores or the bay crew cannot do their part.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
