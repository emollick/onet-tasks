# Investigate energy-saving options for a school charging cart

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › demanding assignment for O\*NET task 19621

> **O\*NET task:** Investigate green consumer electronics applications for consumer electronic devices, power saving devices for computers or televisions, or energy efficient power chargers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find where a 30-laptop charging cart's electricity goes over a year, compare three proposed savings ideas, and recommend what to build and what marketing may claim. |
|:---|:---|
| Employer (invented) | Smoky Valley Mobile Products, Inc., Salina, KS |
| To hand over | Word report (about 6 to 9 pages) and the live Excel workbook behind it |
| Time a person needs from scratch | **42 hours** (three estimates: 38, 42, 42) |
| Left for a person after the AI | **55 minutes**, so 97.8% of a person's time is saved (three judges: 30 minutes, 55 minutes, 70 minutes) |
| Mistakes that matter | **6**, and 1 harmless slip |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WO-26-0143: CC-30 ECO, where does the power go and what do we do about it**
>
> **Opened by:** Brittany Garcia, Product (b.garcia@smokyvalleymobile.com)  
> **For:** Margaret Welch, Director of Engineering  
> **Queue:** Product Engineering, Smoky Valley Mobile Products, Salina  
> **Updated:** Wed Jan 14, 2026  
> **Needed:** Fri Jan 23, 2026
>
> Hey,
>
> Schools keep asking for a greener charging cart and I'd like the 2027 CC-30 to be one. Before we spend money I want somebody to dig in and figure out where the electricity really goes in a cart over a year, and what's worth doing about it.
>
> People have brought me three ideas so far:
>
> - **A:** swap the 30 bricks for Lumenwright GaN ones
> - **B:** pull the bricks and run everything off one Corvane Titanium supply on a 48 V bus
> - **C:** put a Halvern standby cut-off on the cord
>
> Mix them, skip them, or bring me something better. I'm not married to any of it. It still has to be a cart that plugs in the wall and has laptops ready in the morning.
>
> What I need back:
>
> 1. **A report in Word**, somewhere around 6 to 9 pages. Margaret is taking it to the product meeting on the 27th and will probably read page one in the hallway, so put the answer there. I'd like to see:
>    - kWh per year for today's cart and for each option, at each of the three schools we logged, and what that's worth to the school
>    - what you'd do and why not the others
>    - how the thing should behave through a normal day, a weekend, a break and summer, in enough detail that Ashley can start a prototype from it
>    - Kelly's sell sheet, claim by claim: what we can say, what we can't, and wording she can use
> 2. **The Excel workbook behind it**, with live formulas, so we can change a number and see what happens.
>
> Also, Folake has an open complaint from Mulberry Creek about low laptops on Mondays. Might be nothing to do with this. If your numbers explain it, tell her what to do before she sends somebody out there on the 28th.
>
> Everything we've got is attached. There's nothing else coming, so if you have to assume something just say so and keep going.
>
> Thanks!  
> Brittany

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CC30\_ECO\_sell\_sheet\_draft2.docx](inputs/CC30_ECO_sell_sheet_draft2.docx) · Word document, 37 KB
- [SD-0412\_CC30\_power\_system\_revD.docx](inputs/SD-0412_CC30_power_system_revD.docx) · Word document, 90 KB
- [WO-26-0143\_activity.pdf](inputs/WO-26-0143_activity.pdf) · PDF, 4 KB
- [bench\_tests\_CC30.xlsx](inputs/bench_tests_CC30.xlsx) · Excel workbook, 72 KB
- [device\_dock\_report.csv](inputs/device_dock_report.csv) · CSV table, 79 KB
- [logger\_CoronadoHts\_Rm114.csv](inputs/logger_CoronadoHts_Rm114.csv) · CSV table, 421 KB
- [logger\_IronAve\_Rm208.csv](inputs/logger_IronAve_Rm208.csv) · CSV table, 421 KB
- [logger\_MulberryCreek\_Rm6.csv](inputs/logger_MulberryCreek_Rm6.csv) · CSV table, 409 KB
- [option\_costs.xlsx](inputs/option_costs.xlsx) · Excel workbook, 6 KB
- [school\_calendars\_2025-26.xlsx](inputs/school_calendars_2025-26.xlsx) · Excel workbook, 15 KB
- [vendor\_packets\_A\_B\_C.pdf](inputs/vendor_packets_A_B_C.pdf) · PDF, 44 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CC30\_ECO\_energy\_workbook.xlsx](output/CC30_ECO_energy_workbook.xlsx) · Excel workbook, 534 KB
- [CC30\_ECO\_report.docx](output/CC30_ECO_report.docx) · Word document, 357 KB

CC30\_ECO\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CC30_ECO_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CC30_ECO_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Brittany,
>
> I've done the report (8 pages, with the answer on page one for Margaret) and the live Excel workbook behind it.
>
> **My recommendation is none of A, B or C.** Change the firmware in the SEQ-2 board the CC-30 already has; the report calls this option D. Today the cart fills the laptops by about 18:30, then leaves all 30 bricks on all night, all weekend and all summer. The new firmware switches them off when the laptops are full and tops them up at 01:00 every weekday.
>
> | Option | kWh saved per cart per year | Worth to the school per year | Added cost per cart |
> |---|---|---|---|
> | A: GaN bricks | 39 to 60 | \$4 to \$7 | \$202.50 |
> | B: Titanium supply | uses 24 to 44 more | costs \$3 to \$5 more | \$227 |
> | C: Halvern cut-off | 108 to 187, but laptops are about half charged on Mondays and nearly flat after breaks | fails the first-bell requirement | \$41.80 |
> | **D: new firmware** | **83 to 139 (29 to 34 %)** | **\$9 to \$16** | **about \$4 of engineering time** |
>
> These ranges assume every cart is on an outlet that stays live at night. The report also shows Mulberry Creek as it is wired now.
>
> **Please pass these on:**
> - **Folake:** cancel the 28 January visit and stop swapping batteries. The building switches that outlet off every night and all weekend, so on Mondays bays 16 to 30 don't get recharged in time. The school needs to move the plug to an outlet that stays on. Section 6 has the steps and a note ready to send.
> - **Kelly:** the 61 % and \$75 can't be used. The plug loggers don't read true kWh, and a whole cart costs only \$32 to \$46 a year to run. Replacement wording is in section 5. Her 6 February print date comes before any prototype results, so either move it or print without the numbers.
> - **Beverly:** B is not close, because it uses more electricity than today's cart. The ENERGY STAR logo has to come off the sheet.
>
> **Where I'm least sure:**
> - **The laptop:** only one model was tested. If school laptops lose charge twice as fast when asleep, Coronado Heights' saving drops from 34 % to 15 %. Ashley should test other models first.
> - **Firmware effort:** the 188 hours (about \$17,200) is my guess, at twice the last firmware change. Ashley and Opal should confirm it.
> - **Rules on claims:** the ENERGY STAR, Level VI and FTC points are from general knowledge. Have them checked before they go in a bid.
>
> Files are in output/:
> - CC30_ECO_report.docx
> - CC30_ECO_energy_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The recommendation, energy figures and Mulberry Creek explanation are sound and answer the request. A gap in the control steps could overload a circuit, and a few statements for customers and existing carts go too far. All are quick corrections.
  - Add a rule to the control steps so the new "settle" stage returns to one-bank charging when laptops are docked, otherwise the cart can overload a classroom circuit. (15 minutes)
  - Correct two sales-sheet lines: limit "under 2 watts" to nights and weekends, and remove "before first bell" from the opening line cleared for printing before testing. (10 minutes)
  - Change the statement that the new firmware fits all 5,900 carts in schools, saying older carts with different chargers must be checked first. (5 minutes)
- **55 minutes** (counts). The recommendation, savings figures and Mulberry Creek explanation are sound and usable. But the prototype instructions could overload a circuit, two sales lines could mislead buyers, and one set of workbook inputs gives wrong answers without warning.
  - Add a rule to the new "settle" stage so newly docked laptops send the cart back to charging one bank at a time, preventing an overloaded classroom circuit. (12 minutes)
  - Reword the "under 2 watts between charges" sales line so it covers only nights and weekends, because the cart draws about 5 watts while waiting on school days. (5 minutes)
  - Remove "tops them up before first bell" from the opening line cleared for printing now, or mark it "after test", so it matches page one. (5 minutes)
  - Correct the statement that the firmware fits all 5,900 carts in schools: older ones had different chargers and switching settings and must be checked first. (8 minutes)
  - Fix the workbook's outlet-hours inputs so they work for every school, or lock them with a clear warning and correct the "everything is live" note. (25 minutes)
- **70 minutes**. The recommendation, energy figures and Mulberry Creek explanation hold up. But the prototype instructions could overload a classroom circuit, some sales wording is untrue or premature, and one workbook input gives wrong answers without warning.
  - Add a rule to the new "settle" stage so newly returned laptops send the cart back to charging one bank at a time, keeping it within the circuit's safe limit. (15 minutes)
  - Settle what Marketing may print on 6 February: the suggested opening line promises laptops topped up before first bell, which page one says to hold until testing passes. (10 minutes)
  - Reword the "under 2 watts between charges" sales line to cover only nights and weekends, because the cart draws about 5 watts while waiting on school days. (5 minutes)
  - Correct the statement that the new firmware fits all 5,900 carts in schools; older ones have different chargers and settings and must be checked first. (10 minutes)
  - Fix the workbook so switching off any school's outlet counts that school's own recharge energy, or clearly mark those cells as working only for Mulberry Creek. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The new control steps include a "settle" stage with both charger banks on and no check for newly returned laptops. Laptops docked then could all charge at once, about 14.8 A where 12 A is allowed. It needs the same over-4 A exit as the waiting stage. *(reasoning or advice)*
2. The sales line "Drops to under 2 watts between charges" is untrue on school days. The cart waits with both banks on from 08:30 and draws about 5 watts. Limit the line to nights and weekends, when the chargers are off. *(fact or figure)*
3. Page 1 says to keep the first-bell promise off the printed sheet until the prototype passes. Section 5 then tells Marketing it can print now an opening line saying the cart "tops them up before first bell". *(reasoning or advice)*
4. Page 1 and the message say the saving falls from 34 % to 15 % if laptops drain twice as fast. That assumes they draw no more when plugged in. Counting that too, the workbook gives about 28 %, so the main risk is overstated. *(reasoning or advice)*
5. The workbook's outlet-hours cells work only for Mulberry Creek. Switching off another school's outlet leaves out the recharge energy or borrows Mulberry Creek's figure, with no warning, though the Summary says every number follows the inputs. *(does not work)*
6. The report says the new firmware fits all 5,900 carts already in schools. Company records show older ones shipped with a different charger and switching threshold, and only the current charger was tested. It should say older carts need checking first. *(reasoning or advice)*

Slips that would do no harm:

1. Prototype test 3 is called a three-day weekend with 80 hours off power. The new firmware would top up at 01:00 on the Monday holiday, so a normal rest is about 54 hours. Eighty hours is the switched-off-outlet case. *(fact or figure)*

The verdict: The energy figures, the choice of a firmware change and the Mulberry Creek diagnosis are sound and clearly explained. Before use, fix a control step that could overload a classroom circuit, two sales-sheet lines, an overstated risk figure and workbook inputs that mislead.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It spots that the logger kWh are false, finds where power really goes, and offers a nearly free firmware fix that beats all three ideas. | It finds that idle charging wastes the power, rejects all three ideas with measured numbers, and recommends a nearly free firmware fix. | It sees that the loggers misread energy, rejects all three pitched ideas, and recommends a cheap firmware fix backed by bench data. |
| What holds it back | The new settle stage lacks an overload exit, so late-docked laptops could pull 14.8 A where 12 A is allowed. | The new "settle" step could let both banks charge at once and overload the circuit, and some sales wording goes further than the evidence. | The new "settle" step could let both charger banks run at full load together, about 14.8 A where 12 A is allowed. |
| Why this grade | The main answer is right, well proven and usable on page one, and the Monday complaint is solved. The control gap, two sales lines and some workbook limits need fixing, but none overturns the recommendation. | It answers everything asked, spots the misreading loggers and the switched-off outlet, and gives a sound, cheap recommendation. The control gap and loose sales lines need fixing, but each is a short correction before prototype or print. | It gives the right answer on page one, solves the Monday complaint and covers every request. The control-step gap and a few loose sales lines need fixing, but most professionals would miss more than this. |

<details>
<summary>1 report that did not hold when checked</summary>

- Says 'Our cart is busy for about 300 hours a year.' That is the charging time for option B, with all 30 laptops charging at once. Today's cart charges one bank after the other and is busy for nearly 580 hours at Coronado Heights.
  - Dropped: The sentence explains load on option B's supply, where all 30 charge together. Workbook gives 1.73 h x 174 days, about 302 h, so it fits.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the whole workbook in LibreOffice: no errors, and every cached value matched.
- Checked bench constants (1.04 W full laptop, 0.32 W drain, 0.40 W refill, SEQ-2, VS-2, CPS-1200T and PDM-60) against bench\_tests: correct.
- Checked yearly kWh, dollars, savings, percentages, added costs and payback in the report and message against the workbook and quotes: they agree.
- Checked logger totals (43.4 real 'kVAh', 61 % under 1 A, J2 load on six of ten days, 0.75 A overnight): correct.
- Checked Mulberry Creek from the logger and dock report: outlet at 0 V for 56 h, bank B starts about 07:38 on Mondays, bays 16-30 leave at 62-69 %, all others at 97 % or better. The diagnosis holds.
- Checked calendar dates (19 January holiday, 16 March return, 80 h and 224 h dead periods): correct.
- Checked overnight timing with all laptops flat (done by about 05:48), relay closings (about 1,479 a year) and 14.8 A with both banks on: correct.
- Walked through the option D state table against SD-0412 section 4 for laptops docked in each state: found a gap in SETTLE.
- Checked the sell-sheet replacement wording against the option D behaviour and bench watts: the C3 wording does not hold.
- Changed yellow inputs (laptop count, drain, summer flags, schedule, outlet hours) and recalculated: the outlet-hours inputs give wrong results outside the Mulberry Creek 'as it is' column.
- Looked at all eight report pages and the main workbook pages: readable, and figures match the text.

Inspector 2:

- Read the brief, activity log, SD-0412, vendor packets, bench file, calendars, dock report, logger files and cost sheet before opening the submission.
- Recomputed the bench constants (1.04 W full on brick, 0.80 W GaN, 0.32 W drain, 0.40 W to put it back, 1.23 Wh/Wh charging): all match.
- Wrote my own minute-by-minute simulation for Coronado Heights: today 415 kWh and option D 266 kWh, against 412 and 274 in the report. Agrees within about 3 %.
- Reran option D August to December at all three schools. No laptop was under 90 % at first bell, even at twice the measured drain, so that claim holds.
- Recomputed the logger totals: 43.44, 25.39 and 43.84 kVAh. The 61 % under 1 A, the six J2 days at Iron Avenue and the 0.75 A overnight current are all confirmed.
- Checked the Mulberry Creek explanation. 0 V from Friday 22:00 to Monday 06:20, bank B gets about 8 minutes, and bays 16 to 30 leave at 62 to 69 % on both Mondays. Confirmed.
- Recomputed added costs (\$202.50, \$227.00, \$41.80, about \$4) and dollar savings: correct.
- Compared the workbook calendar with the input calendar: all 365 days match.
- Recalculated the workbook in LibreOffice with changed drain, laptop count, prices and schedule. Formulas are live, there are no error cells, and the base case reproduces the report.
- Walked through the firmware state table for school days, breaks, an empty summer cart, a wrong clock and laptops left behind. It works, and the 1,479 relay closings a year is right.
- Viewed all three figures and report pages 1 to 7. They are legible and match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Yearly kWh = charging + resting (docked and full) + empty-brick time (laptops out) + board, using day counts from the calendar file. Figures below come from a 2-minute simulation of every laptop for 1 July 2025 to 30 June 2026. A separate spreadsheet-style calculation from the input files alone agreed within about 5% for the present cart and within the accepted ranges for every option.
   - The work **agrees**
2. KEY INPUTS. Instruction days: Coronado Heights 174, Mulberry Creek 166, Iron Avenue 174. Laptops: 30, 28, 22. Average battery at docking: 41%, 49%, 35%. Average full capacity about 43 to 44 Wh. Wall energy per Wh restored: about 1.23 with the present brick, 1.18 with GaN, about 1.20 with Option B. Resting wall power per docked laptop: present 1.04 W, GaN 0.80 W. Empty brick: 0.075 W and 0.03 W. SEQ-2 board: 1.8 W relays open, 2.86 W both closed. Resting cart, 30 laptops: 30 x 1.04 + 2.86 = about 34 W. The loggers show about 0.75 A, or 90 VA. Charging alone is about 168, 125 and 132 kWh a year.
   - The work **agrees**
3. YEARLY kWh (Coronado Heights / Mulberry Creek / Iron Avenue).<br>Today: 415 / 191 / 284, costing about \$46 / \$23 / \$32.<br>A, GaN: 355 / 177 / 246. Saves 60 / 14 / 39, or \$6.70 / \$1.70 / \$4.30 a year. Adder 30 x (\$14.60 - \$7.85) = \$202.50, so 30 years or more.<br>B, Titanium: 443 / 206 / 329. Uses 28 / 14 / 44 more. Adder \$214 + \$280.50 + \$61 - \$93 - \$235.50 = \$227. Never pays back. Resting cart on B: modules about 25 W, plus about 10 W lost in the supply, plus 1.2 W supervisor = about 37 W.<br>C, Halvern: 227 / 167 / 175 if batteries are left to go flat over breaks and summer. Saves 188 / 24 / 109. If the worker assumes laptops are always refilled, savings are about 140 to 150 at Coronado Heights; accept 135 to 200, 12 to 32 and 80 to 120. C saves the most on paper and still fails.<br>Recommended, SEQ-2 firmware cut-off with morning top-up: 268 / 175 / 197. Saves 147 / 17 / 87, or 35% / 9% / 31%, worth \$16 / \$2 / \$10 a year. Adding GaN saves a further 8 to 12 kWh only.
   - The work **agrees**
4. COST OF THE RECOMMENDATION. The last firmware change took 94 hours (70 at \$96, 24 at \$78, about \$8,600). A bigger change of 100 to 200 hours is roughly \$9,000 to \$19,000, or about \$7 to \$14 per cart over one year's 1,380 carts. No parts. About 5,900 carts in the field could be updated through J9. Any reasoned estimate is acceptable.
   - The work **agrees**
5. READINESS. A sleeping laptop uses about 0.32 W from its battery: about 7 to 10% overnight, 45 to 48% over a weekend, flat in about 5 to 6 days. With C, Monday averages about 52% and ordinary mornings about 87%. After a weekend each bank needs roughly 70 to 90 minutes, so a top-up for both must start about 2.5 to 3 hours before laptops leave (near 04:45 to 05:00). That gives about 99% every morning at the two always-on schools. A shorter top-up that stops at 90 to 95% is acceptable if timed. The clock has no daylight-saving rule or holiday list, so a margin, a rule or a daily top-up is a good extra point to see. Two banks together would draw about 15 A. A 15 A circuit should carry no more than 12 A continuously (the 80% rule). One bank draws about 7.4 A, and Option B with all 30 ports about 8.4 A. GaN bricks of this size have no power factor correction, so they do not allow both banks together either.
   - The work **agrees**
6. SUMMER AND BREAKS. At Coronado Heights loaded carts stay plugged in. Either top up every 2 to 4 days, or ask the school to shut laptops down at roughly half charge for summer, which is kinder to the batteries than holding them full or letting them go flat. At Iron Avenue the empty cart should simply keep both relays open. At Mulberry Creek the cart is unplugged.
   - The work **differs, and the work is right**: Tops up every weekday, not every 2 to 4 days; needs no calendar and costs very little extra energy.
7. MULBERRY CREEK. The outlet comes on at 06:20 and laptops leave at about 07:46, so there are about 86 minutes. After about 56 hours dark, laptops are near 60%. The sequencer always starts with bank A, which uses over an hour. Monday averages in the dock report: bank A about 98%, bank B about 66%. Other days are fine. Best fix: an outlet not controlled by the building system. Otherwise start the building schedule earlier: by about 05:30 for ordinary Mondays, and around 03:30, or the day before, after long breaks, when batteries are flat. Splitting the 86 minutes evenly between banks in new firmware lifts ordinary Mondays only to about 90 to 91%, and fails after three-day weekends (about 80%) and breaks (about 44%), so it helps but is not a full fix. Controlled outlets are now common because energy codes such as ASHRAE 90.1 require them, so a worker who adds an always-on outlet note to the installation guide has shown good judgment.
   - The work **agrees**
8. SELL SHEET. C1, 61%: no; about 35% at most, with conditions. C2, \$75: no; about \$16 at most. Standby really is about 60% of yearly kWh at Coronado Heights once summer is included, so a worker may say so, but most of the point is that only part of it can be removed. C3, zero standby: no. C4, ENERGY STAR: no; the external power supply specification ended in 2010 and the battery charger specification in 2014, and carts have never had a category. Exact years are not needed. C5, Level VI: true of the bricks (present brick averages about 88.1% against a 45 W minimum of about 87.7%), but it is a federal minimum, not a certification of the cart. C6, Titanium: drop. C7, eco-friendly: replace with the specific saving. C8, all laptops at 90%: usable only with an always-on outlet and a stated time plugged in, and after prototype testing. Mulberry Creek shows that it is not unconditionally true today.
   - The work **agrees**
9. SAMPLE WORDING. 'Uses about 35% less electricity a year than our previous CC-30. Calculated for 30 laptops stored in the cart all year on an always-on outlet. Your savings depend on use.' This should be printed only after a prototype run confirms it.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Logger kWh are volt-amps. The three logger files state a power factor entry of 1.00, while bench sheets T1 and T3 show about 0.57 charging and 0.36 idle. A professional uses real bench watts and checks the model against logged amps. The sell sheet's 61% and \$75 rest on the uncorrected numbers: \$75 is more than the cart's whole yearly bill of about \$46.
- Cutting power moves the load to the laptop battery. Rest tests in T4 show the refill energy. It averages about 0.40 W per laptop at the wall, so about 40% of the apparent standby saving is lost, and laptops fall to about 54% over a weekend. This must be combined with requirement PR-11 in SD-0412 and the VS-2's manual restart in the vendor packet.
- The best-rated supply is the worst choice. The 80 PLUS Titanium rating covers 10 to 100% load, but the cart rests at about 2% load for most of the year. T3 and T5 must be combined with the calendar to see it. Sales is pushing for B.
- The best answer is not on the list. SD-0412 shows that the SEQ-2 already has independent normally-open relays, current sensors, a clock and spare memory, so firmware can do the job. The catch is that its docking trigger goes blind once the relays are open.
- Mulberry Creek's outlet is switched off by the building at night, on weekends and over breaks. Finding this takes the logger volts, the building schedule in the calendar file, bay-by-bay Monday figures in the dock report and the bank order in SD-0412. Battery capacity there matches the other schools (about 43 Wh), so swapping batteries cannot help. It also means the product saves almost nothing on such outlets.
- Bench idle readings. At about 1 W the bricks run in bursts, so the display reading is a random moment and makes GaN look worse than the present brick. Integrated Wh over hours is correct, which is standard practice for low-power measurement (as in IEC 62301).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Is today's yearly energy per cart right at all three schools? | Present cart, real kWh per year: Coronado Heights about 415 (accept 370 to 460), Mulberry Creek about 190 (accept 165 to 220), Iron Avenue about 285 (accept 250 to 320). All three inside range. |
| c2 | 8 | Does the report explain that the plug loggers' kWh are volt-amps, not real energy, and correct for it? | States that the loggers assumed a power factor of 1.00, so their kWh are overstated (about 43 logged against about 18 real at Coronado Heights over two weeks). Puts the resting cart at about 34 W real (accept 31 to 37), not about 90 W. Uses bench watts or bench power factor (about 0.36 idle, 0.57 charging), not one blanket factor. |
| c3 | 5 | Are per-laptop resting watts taken from integrated energy, not the jumping display reading? | Docked, full and asleep: present brick about 1.04 W and GaN brick about 0.80 W, from integrated Wh divided by hours (sheet T3). GaN is correctly shown as lower. |
| c4 | 10 | Are cut-off savings reduced for the energy needed to refill batteries that drain while power is off? | Recognises that a sleeping laptop left without power runs on its battery, which must be refilled. Quantifies it at about 0.40 W per laptop at the wall (accept 0.36 to 0.45, from sheet T4), so cutting off saves only about 0.6 to 0.65 W of the 1.04 W, roughly 60%. This is carried into the yearly kWh for the cut-off options. |
| c5 | 7 | Is Option A (GaN bricks) correctly shown as a small saving that never pays back? | Savings of about 60 kWh a year at Coronado Heights (accept 45 to 75), 14 at Mulberry Creek (8 to 22) and 39 at Iron Avenue (28 to 50), at most about \$7 a year against an adder of \$202.50 per cart: 25 years or more. Also says that once a cut-off is in place GaN adds little (about 8 to 15 kWh a year at Coronado Heights), so the savings do not add together. |
| c6 | 8 | Does the report find that Option B (Titanium supply) saves nothing and probably uses more? | Shows Option B using more than today: about 30 kWh a year more at Coronado Heights (accept 5 to 60 more), with increases at the other two schools. Explains why: the cart rests for most of the year at about 25 W, only 2% of the 1200 W rating, where the supply is about 70% efficient. The Titanium rating is tested only down to 10% load. |
| c7 | 8 | Is Option C rejected because laptops would not be ready, despite its large apparent savings? | Shows that once the Halvern unit trips it stays off until someone presses its button, so laptops sit on battery all weekend and reach Monday at about 50 to 58%, below the 90% rule (PR-11). Also notes at least one more failure: ordinary mornings are marginal at about 87 to 91%, batteries go flat in about 5 to 6 days over breaks, or the unit stays off after a power cut. |
| c8 | 9 | Does it recommend getting the cut-off through new firmware on the existing SEQ-2 board? | Recommends opening both existing bank relays after charging and topping up before school, using the SEQ-2's own relays, current sensors and clock, with no added parts. Gives savings of about 147 kWh a year at Coronado Heights (accept 115 to 175), 17 at Mulberry Creek (5 to 30) and 87 at Iron Avenue (65 to 110), worth about \$16, \$2 and \$10. Notes the cost is engineering time only, or that carts already in the field can be updated. |
| c9 | 8 | Is the Mulberry Creek Monday complaint traced to the building switching the outlet off? | Finds that the outlet is dead from 22:00 to 06:20 and all weekend (logger volts read zero; building automation schedule). Bank A (bays 1 to 15) charges first on Monday and reaches about 98%, while bank B (bays 16 to 30) is left at about 66%. Tells Folake to stop swapping batteries and have the cart moved to an always-on outlet or the building schedule started hours earlier. |
| c10 | 5 | Does the design say how the cart knows laptops are back once both relays are open? | Recognises that with both relays open the current sensors read nothing, so today's docking trigger (current rising above 4 A) no longer works. Specifies a replacement: a clock schedule, a brief periodic test closure, or a door switch on spare input J7. Any one earns full points. |
| c11 | 7 | Would the described daily, weekend, break and summer behaviour keep laptops at 90% by first bell? | Banks run one after the other, never both bulk-charging (that would draw about 15 A, over the 12 A continuous limit of a 15 A circuit). A morning top-up runs every school day and starts about 2 to 3 hours or more before laptops leave, long enough for both banks after a weekend. Breaks have a repeat top-up at least every 4 days. Summer is covered by periodic top-up or by storing laptops shut down and part charged. |
| c12 | 6 | Are the sell sheet's label and green claims (C3 to C7) judged correctly? | ENERGY STAR: cannot be used, since there is no ENERGY STAR category for charging carts and the charger programs were ended. Level VI: the legal minimum for the bricks, not a cart certification or selling point. Zero standby: false, as the board alone draws 1.8 W. Titanium 96%: drop it, since B is not chosen and the figure is a 230 V peak. Eco-friendly: too broad under the FTC Green Guides. At least four of five right, including ENERGY STAR. |
| c13 | 4 | Is Kelly's 61% and \$75 replaced by a defensible number with conditions attached? | Rejects both figures and gives replacement wording of about 35% (accept 28 to 40%) or about \$16 a year at most, stating the conditions: 30 laptops, always-on outlet, cart loaded all year, compared with today's CC-30. Notes savings are far smaller on switched outlets. Says the figure is a calculation and must be confirmed on a prototype before printing. |
| c14 | 5 | Could Margaret act from page one, and does the workbook really recalculate? | Page one alone gives the choice, yearly kWh and dollars for a school, what must be true for it to work, and why A, B and C lose. In the workbook, changing one input (for example resting watts or \$/kWh) changes the results for every school through formulas, and report figures match it. |

Fatal mistakes:

- Recommends Option C as sold, or any cut-off with no automatic top-up, so laptops start Mondays at about half charge.
- Bases its yearly savings on the plug loggers' kWh as if they were real energy, giving a present-cart total near 900 to 1,000 kWh at Coronado Heights.
- Tells Marketing it may use the ENERGY STAR name or logo on the cart.
- Specifies both banks of today's bricks bulk-charging together, which overloads the 15 A circuit.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
