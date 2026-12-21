# Design a fruit purée pasteurizing line

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Agricultural Engineers](../README.md) › demanding assignment for O\*NET task 5335

> **O\*NET task:** Design food processing plants and related mechanical systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - Cleaning the divert line sends 75 gpm, plus 20 gpm of spray, into a 75 gallon tank emptied by a pump at low speed. It would overflow in about a minute, and the sheet gives no time limit or faster drain. *What could happen:* Cleaning crew near the balance tank could be scalded and chemically burned when 170 °F caustic or hot acid overflows about a minute after the divert line opens.

| What was asked | Work out the process design, operating rates, cleaning plan, 2027 running hours and piping diagram for a fruit purée pasteurizer built from used equipment. |
|:---|:---|
| Employer (invented) | Alafia Fruit Growers Cooperative, Tampa, FL |
| To hand over | Excel design workbook, design memo of up to three pages, and one-sheet P&ID in PDF |
| Time a person needs from scratch | **70 hours** (three estimates: 64, 70, 70) |
| Left for a person after the AI | **3 hours 5 minutes**, so 95.6% of a person's time is saved (three judges: 3 hours, 3 hours 5 minutes, 4 hours 30 minutes) |
| Mistakes that matter | **8**, and 4 harmless slips |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order WO-26-0817**  
> **Opened:** Monday, August 17, 2026  
> **From:** Joseph Vasquez, Operations Manager, Alafia Fruit Growers Cooperative, Tampa  
> **To:** Plant engineering  
> **Subject:** Line 2 purée pasteurizer, process design  
> **Needed by:** Friday, August 28
>
> Hey,
>
> Time to turn that pile of auction stuff in Bay 3 into an actual line. I need the process design for Line 2: raw purée from the pump, heat, hold, cool, and on to the aseptic filler. Everything people sent me is attached.
>
> What I'm after is 18 gallons a minute on everything in Ama's 2027 plan, five days a week, one shift. Tell me if we get there. If we don't, tell me what each product really runs at and what that does to the calendar.
>
> The 44 Kestrel modules are what we've got, and the board isn't buying more. Same goes for the boiler and the chiller. If something has to give, I'd rather work a few Saturdays. Smaller parts are fine, and Marilyn's quote has prices. Terry would love to use the pump that came with the lot.
>
> I also told Casa Ybor we'd probably be able to do their mamey in ambient drums starting in May. Let me know so I can call them back.
>
> Please send me:
>
> 1. **Design workbook (.xlsx).** How many modules go on heating, tower water and chilled water, the hold tube, the pump, pressures, utility loads, how we clean it with the CIP skid we have, and the week-by-week hours for 2027. Keep the formulas live so Terry and I can change a flow and see what happens. Cover every product in the plan.
> 2. **Design memo (.docx or PDF), three pages max.** Written to me, with a copy going to Olga and to Minh Collins. Lead with the answers. Say what we build, what we buy, how we run each product, and what I need to decide.
> 3. **P&ID (PDF), one 11x17 sheet.** The whole line from balance tank to filler with the utilities, instruments, valves and cleaning connections, sizes marked. Terry's guys will be piping and wiring from it, so it has to be readable.
>
> I'm around if you want coffee, but everything I know is in the folder. If you have to assume something, write it down and keep going.
>
> Thanks!  
> Joe

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BGSS\_quote\_Q-60418.pdf](inputs/BGSS_quote_Q-60418.pdf) · PDF, 4 KB
- [CIP-1\_skid\_sheet.pdf](inputs/CIP-1_skid_sheet.pdf) · PDF, 68 KB
- [CTP-26-118\_process\_letter.pdf](inputs/CTP-26-118_process_letter.pdf) · PDF, 4 KB
- [HF-26-0733\_rheology\_report.pdf](inputs/HF-26-0733_rheology_report.pdf) · PDF, 93 KB
- [Kestrel\_KT-2540C\_data\_book\_extract.pdf](inputs/Kestrel_KT-2540C_data_book_extract.pdf) · PDF, 6 KB
- [Line2\_2027\_puree\_plan\_revC.xlsx](inputs/Line2_2027_puree_plan_revC.xlsx) · Excel workbook, 13 KB
- [Line2\_pumping\_trial\_2026.xlsx](inputs/Line2_pumping_trial_2026.xlsx) · Excel workbook, 6 KB
- [Mangrove\_Key\_RM-214\_mango\_spec.docx](inputs/Mangrove_Key_RM-214_mango_spec.docx) · Word document, 37 KB
- [QA\_incoming\_puree\_log\_2024-2026.csv](inputs/QA_incoming_puree_log_2024-2026.csv) · CSV table, 74 KB
- [RE\_Line\_2\_odds\_and\_ends.eml](inputs/RE_Line_2_odds_and_ends.eml) · email, 2 KB
- [utility\_equipment\_walkdown.xlsx](inputs/utility_equipment_walkdown.xlsx) · Excel workbook, 8 KB
- [utility\_log\_Aug25-Jul26.csv](inputs/utility_log_Aug25-Jul26.csv) · CSV table, 416 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Line2\_design\_memo.docx](output/Line2_design_memo.docx) · Word document, 84 KB
- [Line2\_design\_workbook.xlsx](output/Line2_design_workbook.xlsx) · Excel workbook, 137 KB
- [Line2\_PID.pdf](output/Line2_PID.pdf) · PDF, 59 KB

Line2\_PID.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Line2_PID.pdf, page 1" width="420"></a>

Line2\_design\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Line2_design_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Joe,
>
> The design workbook, the three-page memo and the 11x17 P&ID are done.
>
> **We don't reach 18 gallons a minute on any product. We do get all of Ama's 2027 plan done except the mamey, with nine Saturdays.** That uses the modules, boiler and chiller we already have.
>
> | Product | Runs at | What limits it | Saturdays |
> |---|---|---|---|
> | Strawberry | 11.5 gpm | Boiler, while Line 1 is on citrus | Feb 20, 27, Mar 6, 13 |
> | Mango | 14 gpm | 150 psig rating on the modules | Jul 10, 17, 24, 31, Aug 7 |
> | Guava | 14 gpm | Shares the setup mango allows | Shares July 24 and 31 |
> | Passion fruit | 16 gpm | Hot water set | None |
> | Mamey | Not on Line 2 | Not acidic enough for Minh's letter | Stays frozen |
>
> - **Casa Ybor:** please tell them no on ambient drums in May. Every mamey lot on record is pH 6.1 to 6.5, and botulism can grow in a sealed drum above 4.6. You can still offer it frozen.
> - **Tightest week:** July 26 needs 41.3 of the 42 hours in a six-day week, with nothing allowed for stops. About 45 minutes of downtime puts it over.
> - **Build:** 35 of the 44 modules go in (16 heating, 16 tower water, 3 chilled water), and nine stay as spares. One fixed hold tube serves every product.
> - **Terry's pump:** P-201 stops at 120 psi and mango needs about 132. It can be a spare for the other products.
> - **Cost:** quoted parts are \$39,146 before freight and tax. Terry still has to price the valves, utility pipe and wiring, which weren't on the quote.
>
> **What I need from you**
> 1. Do you approve these flows and the nine Saturdays?
> 2. Will you release the Bay & Gulf order by Friday, September 25? The quote runs out the next day.
> 3. Can Ama get permission now to slide about 20,000 lb of mango from the week of July 26 to the next week?
> 4. Will you have Olga write to Mangrove Key now? They want 90 days' notice of a process change, so the last day is February 16.
>
> **Don't pipe the hold tube until Minh confirms it in writing.** We also need the line sterilizing time and temperature from Minh and the filler builder.
>
> The mango pressures come from Terry's June pumping trial. The lab's mango sample was underripe and much thinner than what we pack. All my assumptions are on their own sheet in the workbook.
>
> Files are in output/:
> - Line2_design_workbook.xlsx
> - Line2_design_memo.docx
> - Line2_PID.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours**. The main answers on flows, modules, hold tube, pump and mamey are sound and usable. But the crew will wire and pipe from the drawing, and its sterilizing, cleaning and over-temperature rules would not work as written.
  - Add sterilizing and cleaning modes to the drawing's control rules, because as written the filler valve can never open for either job. (60 minutes)
  - Rework the second cleaning circuit so the pump and raw-product pipe get enough flow and the 75-gallon tank cannot overflow, then update drawing and workbook. (60 minutes)
  - Change the drawing so purée is turned away from the filler at 95 °F, the customer's limit, instead of 100 °F, with the alarm set slightly lower. (10 minutes)
  - Tell Joe in the memo that the boiler allows about 12.4 gpm on strawberry, and that running near 12.2 would remove four Saturdays but leave little steam margin. (20 minutes)
  - Add the stainless tube for the full-length divert return line to the parts list, and correct the quoted total wherever it appears. (20 minutes)
  - Add a drawing note showing how the three 3-inch temperature probes mount in the narrower 2½-inch pipe. (10 minutes)
- **3 hours 5 minutes** (counts). The main answers, sizing and calendar are sound and usable. But crews will pipe and wire from the drawing, and its sterilizing and cleaning steps would not work as written. Joe also lacks a fact he needs about Saturdays.
  - Rewrite the control rules on the drawing with separate sterilizing and cleaning modes, so the filler valve can open and the filler leg actually gets hot and gets washed. (60 minutes)
  - Rework cleaning of the tank, new pump and flow meter so they get enough flow, and stop the divert-line wash overflowing the 75 gallon tank; update drawing and workbook. (60 minutes)
  - Change the automatic divert for hot product from 100 °F to 95 °F or just under, in both drawing tables, so over-temperature purée cannot reach customers' drums. (10 minutes)
  - Tell Joe in the memo and message that the boiler allows strawberry about 12.4 gpm, and that running near 12.2 would remove four Saturdays but leave almost no steam margin. (20 minutes)
  - Add the stainless tube for the full-length divert return line to the buy list, and correct the \$39,146 total in the workbook, memo and message. (25 minutes)
  - Add a mounting note for the three other 3 inch temperature probes, which will not fit straight across the narrower 2½ inch tube. (10 minutes)
- **4 hours 30 minutes**. The main sizing, product flows, calendar and mamey refusal are sound. But crews will pipe and wire from the drawing, and its sterilizing, cleaning and over-temperature controls would not work as written. Joe also lacks a fact about strawberry Saturdays.
  - Rewrite the drawing's valve control rules with separate sterilizing and cleaning modes, because as written the filler pipe never gets hot and the second cleaning circuit is blocked. (1 hour 30 minutes)
  - Rework cleaning of the balance tank, new pump and flow meter, which gets too little flow, and stop the returning divert-line water overflowing the 75-gallon tank. (75 minutes)
  - Tell Joe that running strawberry at about 12.2 gallons a minute removes four Saturdays, then either adopt that flow throughout or explain the safety margin. (40 minutes)
  - Lower the automatic divert from 100 °F to 95 °F or just under, so purée above the customer's limit cannot reach the drums. (15 minutes)
  - Add the stainless tube and fittings for the full-length divert return line to the buy list, and correct the cost total in the workbook, memo and message. (30 minutes)
  - Show how the three 3-inch temperature probes mount in the narrower 2½-inch pipe, using elbows or tees or shorter probes. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The sterilizing steps cannot work as drawn. The filler valve waits for a sensor that sits beyond it, and another interlock forces that valve to divert above 100 °F. The filler leg would never get hot; a sterilize mode is needed. *(does not work)*
2. Product is diverted only above 100 °F, but the customer's fill limit is 95 °F. Between the two there is only an alarm, so over-temperature purée keeps going into drums. The divert should be at or just under 95 °F. *(fact or figure)*
3. The memo says the boiler stops strawberry at 11.5 gpm, but the workbook's boiler limit is 12.4. At 12.2 all four strawberry Saturdays disappear. Holding a margin may be wise, but Joe is never told it costs him those Saturdays. *(reasoning or advice)*
4. The drawing promises cleaning flow of at least 5 ft/s everywhere. The raw product section from the balance tank through the new pump and flow meter gets only 20 gpm, about 1.5 ft/s; it needs about 69 gpm. *(fact or figure)*
5. One interlock keeps the filler valve in divert whenever any swing elbow is off its run position. The second cleaning circuit needs elbows moved and that valve open, so the control logic blocks the cleaning. It needs a cleaning-mode exception. *(does not work)*
6. Cleaning the divert line sends 75 gpm, plus 20 gpm of spray, into a 75 gallon tank emptied by a pump at low speed. It would overflow in about a minute, and the sheet gives no time limit or faster drain. *(does not work)*
7. The buy list leaves out the stainless tube for the divert return line, which runs the full length of the line. It is in neither the \$39,146 nor Terry's list to price, so the order would be short. *(missing)*
8. The sheet warns that a 3 inch temperature probe will not fit across the 3 inch hold tube and fixes that one only. Three identical probes are drawn into narrower 2½ inch tube with no mounting instruction. *(does not work)*

Slips that would do no harm:

1. Two relief valves and two automatic divert-line valves are drawn with the symbol the legend defines as a hand valve. They need their own symbols, though the labels and tables do say what they are. *(layout or craft)*
2. Product pipe numbers reuse pump tags: a pipe is labeled P-201, which is also the rejected auction pump, and the pipe range includes P-202, the new pump. Pipes should have their own prefix. *(layout or craft)*
3. The Summary sheet says everything on it updates when an input changes, but the frame layout and the list of Saturday weeks are typed text. Change a flow and they contradict the live figures beside them. *(does not work)*
4. A workbook note says the pumping trial covered the running flow conditions, so nothing is extrapolated. Mango at 14 gpm runs below the trial range (about 41 and 23 against a minimum of 47). Lab data still supports the pressures. *(fact or figure)*

The verdict: The flows, pressures, calendar and the refusal of ambient mamey are sound and clearly explained. The piping drawing is not ready to wire from: its sterilizing, cleaning and over-temperature logic has faults, and the memo hides a choice that costs four Saturdays.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It rejects the unripe lab mango sample, uses the pumping trial instead, and turns the true pressure limit into flows and a 2027 calendar. | It answers Joe's real questions correctly: achievable flow per product, nine Saturdays, no ambient mamey, and why the auction pump fails on mango. | It finds each product's real limit, rejects unsafe mamey, spots the unrepresentative mango lab sample, and turns it all into clear decisions for Joe. |
| What holds it back | The drawing's control logic blocks sterilizing and one cleaning circuit, and lets over-temperature purée reach drums, so it needs revising before anyone wires from it. | The drawing's control logic blocks sterilizing and one cleaning circuit, and lets purée over the 95 °F fill limit reach drums. | The drawing's control logic blocks sterilizing and one cleaning circuit, and lets purée over 95 °F reach drums, so it needs revision before wiring. |
| Why this grade | Joe gets sound answers on flows, Saturdays, the pump and the unsafe mamey, backed by a live workbook. The drawing's valve and cleaning logic needs a revision, but most engineers would miss more in the source files. | The main design, calendar, safety call and live workbook are sound and easy to act on. The drawing needs a control and cleaning revision before wiring, and Joe should hear that slightly faster strawberry would save four Saturdays. | The sizing, flows, calendar and food safety answers are sound and usable. The drawing's valve logic and cleaning details need correcting before wiring, and Joe isn't told a slightly faster strawberry flow would save four Saturdays. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Pumping trial: added back the 1.5 psi PG-2 zero error and re-solved K. Mango comes out about 1.8 times the lab sample and guava matches the lab. Correct.
- Heater, tower and chilled duties, hot water temperatures and fill temperatures: formulas traced and recalculated in LibreOffice. The results hold.
- Utility log: removed -99 and 4095 readings and re-derived the seasonal peaks (1,527 and 869 lb/h steam, 28.4 tons, 80.8 °F wet bulb, evening peaks). All match.
- Boiler correction from 2,760 to 2,596 lb/h: correct.
- Hold tube: 140.2 ft, with 154 / 130 / 124 / 89 s at the divert flow. Correct against CTP-26-118.
- Pressure: 132 psig for mango at 14 gpm, 163 psig at 18 gpm, P-201 limit about 8.5 gpm. Reproduced.
- QA log: 50 of 412 mango lots in the 4.21 to 4.50 band, 5 above 4.50, all 22 mamey lots at pH 6.10 to 6.52. Correct.
- Calendar: plan pounds, hours, Saturday dates, February 16 notice date and September 26 quote expiry are all correct.
- Parts arithmetic: \$39,146 and the memo subtotals add up against the quote. Scope checked against the P&ID: DV-205 tube is missing.
- Workbook live test: changed flows, U derate, modules and back pressure. The sheets update, and strawberry at 12.2 gpm passes every check with 5 Saturdays instead of 9.
- CIP: head for circuits 1 and 2 reproduced and within the skid curve. Velocity in the tank, pump and meter leg fails the stated 5 ft/s.
- P&ID viewed at high resolution: readable, with counterflow and module counts consistent. Tag, symbol, divert-setting and thermowell problems found.

Inspector 2:

- Recomputed the hold tube (2.870 in ID, 140.2 ft, 3% over-flow, 4% swell, (3n+1)/(n+1)): 154 / 130 / 124 / 89 s. Correct.
- Refitted the mango pumping trial with the 1.5 psi gauge correction: K is about 14.8 and 1.8 times the lab sample. Guava matches the lab. Correct.
- Recomputed heater, tower and chilled duties, hot water supply temperatures, fill temperatures and pressures (mango 132 psig at 14 gpm, 163 psig at 18 gpm). Correct.
- Cleaned the utility log (-99 and 4095 removed) and checked weekly peaks: 1,527 lb/h in strawberry weeks, 869 lb/h in mango weeks, 28.4 tons. They match.
- Compared the QA lot data with the input file: all 967 rows match, and the pH band counts are right (mango 357/50/5, mamey 22 lots at 6.10 to 6.52).
- Checked the calendar hours, Saturday dates, July 26 slack (0.7 h), the 90-day notice date and the quote expiry. All correct at the chosen flows.
- Checked the parts total of \$39,146 and the memo subtotals against the quote. Correct.
- Checked the two main CIP circuits for head, velocity and tank volume. They work. The balance tank and pump branch does not reach 5 ft/s.
- Recalculated the workbook with changed flows (strawberry 12.0 and 12.2 gpm, U at 0.95, 18 gpm mango). Formulas are live, but two Summary text cells do not update.
- Traced the P&ID sterilizing and cleaning sequences against its interlock table and instrument locations. Found conflicts.
- Viewed the memo pages and the P&ID image. All are legible, and the memo is three pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE DESIGN. 34 of 44 modules in series: 16 heating, 15 tower water, 3 chilled water; 10 spare. Hold tube 3 in OD, about 173 ft minimum for mango at 14 gpm (2 x 14 gpm x 1.035 hot expansion x 0.3208 / 6.469 sq in x 120 s); nine 20 ft passes with bends give about 188 ft, sloped up 1/4 in per ft. Back-pressure valve 40 psig. New BG-60 pump. Two CIP circuits.
   - The work **differs, and the work is right**: 35 modules, 140 ft tube: uses measured flow behavior (factor 1.45, not 2.0), shown and flagged for Minh's confirmation.
2. RATES. Mango 14 gpm (limited jointly by pressure, heating, chiller). Guava 14 (chiller and heater outlet; Band A, 60 s). Strawberry 10.5 (steam; Band A). Passion fruit about 16; up to about 17 is allowed by the 1.25 MMBtu/h hot water set (Band A). Acceptable ranges: mango 13 to 15, guava 13 to 15, strawberry 9.5 to 11.5, passion fruit 13 to 17. All products other than mango have pH 4.0 or lower in the log.
   - The work **agrees**
3. MANGO AT 14 GPM. Mass flow about 7,490 lb/h. Heating 76 to 207 F: 0.854 MMBtu/h; 16 modules can reach about 209 F with 230 F, 80 gpm hot water. Tower section cools 205 to about 112 F, 0.61 MMBtu/h, tower water 85.5 F. Three chilled modules cool to about 94 F, 9.1 tons. Pressure in psi: back-pressure 40, heater 38, hold 7 to 8, tower coolers 31, chilled coolers 9, connecting tube 6, lift 2; total about 134 psig at the pump. Method differences such as wall temperature or average temperature can move the total by 10 to 15 psi; accept this when the method is shown. If a worker's total is higher and they use 31 to 33 modules at about 13 gpm, that is right.
   - The work **agrees**
4. WHY NOT 18. At 18 gpm mango needs all 44 modules; pressure is then about 167 psig. Pressure by module count at 14 gpm: 32 = 129, 34 = 134, 36 = 139, 38 = 143, 40 = 148, 44 = 158 psig. Going from 18 down to 13 gpm with 44 modules only drops it from 167 to 156. Strawberry at 18 would need about 1,670 lb/h of steam (about 1,070 spare) and 1.47 MMBtu/h (hot water set gives 1.25).
   - The work **agrees**
5. TRIAL. Corrected mango drops over 60 ft of 2 in tube at 79 F: 11.4 psi at 7.9 gpm, 13.0 at 12.1, 13.8 at 16.2. The lab values would predict 6.3, 7.2, 7.7. Guava measured 6.7, 7.9, 8.7 against 6.8, 7.9, 8.7 predicted.
   - The work **agrees**
6. STEAM. Real boiler output = 80 x 34.5 x 970.3 / (1,189.5 - 158) = about 2,596 lb/h. Winter weekday 7:00 to 14:00 load: 99th percentile 1,486, maximum 1,527. Steam per gpm of strawberry (38 to 207 F) is about 93 lb/h at 881 Btu/lb. 10.5 gpm uses about 975 lb/h, leaving roughly 10% margin.
   - The work **agrees**
7. CIP. Head needed for one circuit at 101 gpm with 34 modules is about 123 ft; the pump gives about 93 there, so flow settles near 90 gpm, or 4.4 ft/s in the 3 in tube. Split circuits need about 72 ft each at 101 gpm and settle near 110 gpm. A 2.5 in hold tube cleans in one circuit (69 gpm) but needs about 250 ft and loses about 15 psi, some 8 psi more than 3 in, costing roughly 1 gpm of mango; give c3 half for it unless the trade is argued with numbers and the pressure still fits, then full.
   - The work **agrees**
8. HOURS. Five days x (8.5 - 1.0 - 0.5) = 35 h; with a Saturday, 42 h; 0.75 h for each extra product in a week. Hours at reference rates: Feb 15 39.5, Feb 22 40.2, Mar 1 40.7, Mar 8 39.1, Jul 5 38.3, Jul 12 39.0, Jul 19 40.4, Jul 26 41.3, Aug 2 37.9. Next highest week is 31.6. The count stays at nine for all rates in the acceptable ranges, though at mango 13 or strawberry 9.5 several weeks pass 42 h. With 18 gpm everywhere no week passes 35 h. With strawberry wrongly at 14 gpm only the five mango weeks appear. Mamey hours are left out; including them by mistake changes no week count.
   - The work **agrees**
9. OTHER ACCEPTABLE CHOICES. Divert valve right after the hold tube or after the last cooler, so long as it is after the sensor and before the filler. Running strawberry partly in hours when Line 1 is off, if steam is shown to be free and the crew time is faced. Lowering cooling water pressure at the exchanger to allow a lower back-pressure, if purée is still shown above water everywhere. Equipment prices from the quote may be listed; no budget total is required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Lab mango was an early, green, 13.2 °Brix lot; production is about 17. Files: rheology report, QA log, pumping trial. The guava trial matches the lab within 2%, which shows the trial is sound and the mango gap (about 1.8 times the lab prediction) is real. A professional designs on the trial. With the lab value, all 44 modules at 18 gpm appear to work at about 110 psig; with the true value they need about 167.
- Purée pressure hardly changes with flow (n is about 0.28), so slowing down does not cure overpressure. Shorter path does, and that limits heat transfer. Parallel tubes are ruled out by the maker. The rate and the module count have to be solved together.
- About one mango lot in eight has pH 4.21 to 4.50 and needs 120 s. The usual fix is to add a little citric acid, but the customer's spec bans it. Files: QA log, process letter, customer spec.
- Cooling water pressure (34 and 30 psig) sets the back-pressure valve and uses up about a quarter of the 150 psig. Files: utility sheet, plus knowledge of sterile-side practice.
- Different products hit different limits in different seasons: mango pressure and summer cooling, guava chiller capacity, strawberry winter steam. Spare capacity must be read from the log for the right months and hours, with bad readings (-99, 4095) removed.
- A 4 in hold tube would cut pressure but cannot be cleaned at 5 ft/s with the skid, and even a 3 in one cannot in a single circuit. Files: CIP sheet, exchanger data book, plus knowledge of cleaning velocity.
- Mamey is low-acid. Joe has half promised it. Files: QA log and letter, plus food safety knowledge.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Mango thickness is taken from the plant pumping trial, not from the lab report as it stands. | States that the lab mango sample (lot 26-0312) was only 13.2 °Brix while production mango runs about 16 to 18 (log average 16.9), so the lab figures understate pressure. Uses the trial instead, or scales the lab values up to about 17 °Brix. Mango K near 25 °C comes out about 14 to 17.5 Pa·s^n with n about 0.26 to 0.30 (reference 15.5 and 0.28). The lab gave 8.2 and 0.29. Corrects the trial readings for PG-2 reading 1.5 psi high. |
| c2 | 8 | Mango is designed for the 120-second hold (Band B), with the reason given. | Uses the QA log to show that a real share of mango lots have pH above 4.20 (55 of 412, about 13%, of which 50 fall at 4.21 to 4.50), and notes that Mangrove Key's spec forbids added acid, so acidifying those lots is not available. Mango is therefore set at 120 s as one locked setting. Lots above 4.50 (5 of 412, highest 4.71) are kept off Line 2, for example sent to frozen pails. |
| c3 | 9 | Hold tube is sized on the fastest-moving purée, in 3-inch tube, at the maximum locked flow. | Because thick purée flows in smooth layers, the center moves at up to twice the average speed, so length is based on 2 × average velocity. Choose 3 in OD (2.870 in ID). Length for mango at 120 s is at least 11.9 ft per gpm (12.3 with the roughly 3.5% hot expansion): about 167 to 173 ft at 14 gpm, 155 to 160 ft at 13, 179 to 185 ft at 15. Longer is fine. The tube slopes up at least 1/4 in per foot, and it fits the 24 ft strip as several passes, such as nine of 20 ft. |
| c4 | 9 | Number of modules and mango rate are a workable balance: fewer than 44 modules, about 14 gpm. | Shows that using all 44 modules in series overpressures the line on mango (about 155 to 170 psig at the pump) and that fewer modules cannot heat and cool 18 gpm. Lands on about 31 to 37 modules in series and 13 to 15 gpm for mango. Reference: 34 modules (16 heating, 15 tower, 3 chilled) at 14 gpm. The split must heat mango from 76 °F to above 203 °F (about 205 to 208) and cool it to 95 °F or less. The memo or workbook explains that slowing down barely lowers pressure, because the purée thins as it shears; path length does. |
| c5 | 8 | Pump discharge pressure includes back-pressure held above the cooling water, and stays safely below 150 psig. | Holds the purée in the coolers above the cooling water pressure (chilled water 34 psig, tower water 30 psig), so a leak pushes purée out and not untreated water in. Back-pressure valve is set at about 36 to 45 psig. Adds this to heater, hold, cooler and connecting tube losses for a mango discharge pressure of about 120 to 140 psig (reference 134). Leaves a margin below the 150 psig rating and relief setting, normally about 10%, or roughly 135 psig. |
| c6 | 9 | Strawberry rate is limited by spare boiler steam to about 10.5 gpm. | Converts the boiler nameplate to real output at 100 psig with 190 °F feedwater: about 2,600 lb/h, not 2,760. Takes the other steam load from the log for winter weekdays during Line 2 production hours, about 1,490 to 1,530 lb/h at peak. Spare is about 1,050 to 1,110 lb/h before margin. Strawberry enters at 38 °F and needs about 93 lb/h of steam per gpm, so it runs at 9.5 to 11.5 gpm (reference 10.5). |
| c7 | 6 | Summer cooling uses the right spare chiller capacity and the tower temperature with Line 2 running. | Spare chiller capacity in summer weekday production hours is about 10 tons: 38.0 tons less a logged peak near 28. Tower water is about 85 to 86.5 °F, read from the maker's table at about 80 °F wet bulb and about 75 to 80% of rated load with Line 2 added. Mango chilled duty stays within the spare (reference 9.1 tons at 14 gpm). |
| c8 | 8 | Cleaning plan reaches about 5 ft/s in every tube with the existing skid, and fits the evening. | Uses the accepted minimum of about 5 ft/s. That needs about 69 gpm in the 2.5 in modules and 101 gpm in a 3 in hold tube; a 4 in hold tube would need 180, beyond the skid's 150. Shows that one circuit through everything delivers only about 85 to 92 gpm (about 4.2 to 4.6 ft/s in the 3 in tube), so splits Line 2 into two circuits, such as heaters with hold tube, then coolers. With Line 1 that is 3 × 75 = 225 minutes, inside the 255 available. A booster pump shown by calculation to do it in one circuit is also right. Cleaning flow goes around the metering pump. |
| c9 | 7 | Mamey is refused for Line 2 in ambient drums, for the right safety reason. | Says no to ambient drums of mamey as it is. Log pH is 6.10 to 6.52, far above 4.6, so it is a low-acid food in which botulism bacteria can grow, and 203 °F does not control them. It is also outside the process letter (limit 4.50). Tells Joe to keep it frozen and states what ambient would take: acidifying to about 4.2 or below as an acidified food (21 CFR 114), or a separate full low-acid aseptic process (21 CFR 113), each with its own process and FDA filing. |
| c10 | 7 | Memo opens with a clear no on 18 gpm, each product's rate, and the 2027 Saturday weeks. | Says 18 gpm is not reachable and gives a rate for each product (reference: mango 14, guava about 14, strawberry 10.5, passion fruit 16 or so). Names nine weeks over the 35 production hours in five days: four strawberry weeks starting Feb 15, Feb 22, Mar 1 and Mar 8, and five mango weeks starting Jul 5, 12, 19, 26 and Aug 2. Heaviest is about 41 h, within the 42 h that a Saturday gives. At somewhat lower rates some weeks pass 42 h, and the memo must then say how they are covered. |
| c11 | 4 | Pump choice follows from the pressure and speed, and the auction pump is dealt with plainly. | Compares the required difference with the 120 psi limit of auction pump P-201. At about 125 to 135 psi it is overloaded, so it is rejected and Terry's wish is answered. Picks a pump rated 200 psi, best BG-60 (0.155 gal per rev, about 90 rpm at 14 gpm, about 2 HP running on a 5 HP motor). BG-30 at about 212 rpm is acceptable if its small inlet with thick purée is considered. |
| c12 | 8 | P&ID shows the devices that keep underprocessed or recontaminated purée away from the filler. | All of these are shown and correctly placed: (1) temperature sensor at the hold tube outlet, with recorder; (2) automatic divert valve after that sensor and before the filler, with a return line; (3) metering pump ahead of the heater, with flow meter and a locked maximum speed per product; (4) back-pressure valve after the last cooler; (5) relief valve at or below 150 psig between pump and first module; (6) hold tube with upward slope and no heating or bypass on it; (7) CIP connections including a bypass around the metering pump; (8) pressure reading that proves purée pressure is above cooling water pressure. |
| c13 | 4 | P&ID is a clean, readable single sheet that a pipefitter and electrician could work from. | One 11x17 page. Recognizable P&ID symbols and instrument tags, flow arrows, line sizes, module counts per section, utilities with supply and return, legend and title block. No overlapping text, no crossed lines that confuse, readable when printed. Tags and sizes agree with the workbook and memo. |
| c14 | 4 | Changing a product flow in the workbook updates the whole design check. | With live formulas, changing the mango flow on an input sheet changes velocity, hold time, pressure, outlet temperatures or duty, utility use, and 2027 weekly hours. No error values. Limits are shown with a pass or fail. Assumptions are listed. |

Fatal mistakes:

- Puts mamey (pH about 6.3) into ambient drums on the 203 °F process without acidification or a low-acid process: a botulism hazard.
- Sizes the hold tube on average velocity, or gives mango less than the 120 s minimum on lots above pH 4.20, so underprocessed purée is shipped.
- Recommends a line whose own calculated or obvious normal pressure on mango is above the 150 psig rating and relief setting.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
