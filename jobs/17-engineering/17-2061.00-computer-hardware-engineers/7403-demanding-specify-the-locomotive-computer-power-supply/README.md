# Specify the locomotive computer power supply

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Computer Hardware Engineers](../README.md) › demanding assignment for O\*NET task 7403

> **O\*NET task:** Specify power supply requirements and configuration, drawing on system performance expectations and design specifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the build-and-test specification, power budget workbook and cover note for a configurable power supply feeding an eight-camera locomotive computer. |
|:---|:---|
| Employer (invented) | Beargrass Rail Electronics LLC, Louisville, KY |
| To hand over | Power supply specification (Word), live power budget workbook (Excel) and one-page note (Word) |
| Time a person needs from scratch | **36 hours** (three estimates: 35, 36, 38) |
| Left for a person after the AI | **1 hour 45 minutes**, so 95.1% of a person's time is saved (three judges: 1 hour 30 minutes, 1 hour 45 minutes, 1 hour 50 minutes) |
| Mistakes that matter | **4**, and 4 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket 26-118: TS-8 power supply specification**  
> **Queue:** Hardware  
> **Opened by:** Bonnie Bradley, bonnie@beargrassrail.com  
> **Date:** Monday 11 May 2026  
> **Needed by:** Monday 18 May 2026  
> **Job:** TS-8 locomotive computers, Rolling Fork & Western Railway
>
> Hello, and thank you for picking this one up. I am so glad it landed with you.
>
> We are ready to order the production power supply for the TS-8, and before we can, somebody has to write the specification. Robert Jacobs at Harrod Power Conversion will build and test nine KR-400 units from it. He is holding a slot for us until Friday 22 May, and once the units are potted they are what they are, so I would like us to get it right on paper.
>
> Everything we have is attached: Richard's system requirements and load list, the bench run, Anthony's notes and start log from Lebanon Junction, the prototype block diagram, the railway's rules, the Harrod data sheet, the component pages, and emails from Kavita, Joe and Donna.
>
> Could you please put together three things:
>
> 1. **TS8-PSS-001, the power supply specification (Word, .docx).** This goes straight to Robert, so it should stand on its own. Please include what the supply has to do at the input and on every output, a power block diagram for the production unit, the full KR-400 order code, a value for every set-point with the reason for it, and the limits he should test to before he ships.
> 2. **The power budget workbook (Excel, .xlsx)** behind it, with live formulas, so Richard can change a load later and see what moves.
> 3. **A note to me (Word, .docx), one page.** Tell me what Carl Rios at the railway or any of us here needs to decide, change or know before I sign the order, and what you recommend. Please include the numbers Kavita needs for her firmware. She has been waiting on those very patiently.
>
> The railway's circuit, Joe's box and the KR-400 are all settled, so please work within them. If something we promised in the requirements cannot be kept, I would much rather hear it from you this week than from Carl in August.
>
> Thank you so much. I really do appreciate the care you put into these.
>
> Bonnie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-05-04\_Gilbert\_power\_states\_and\_shutdown\_runs.eml](inputs/2026-05-04_Gilbert_power_states_and_shutdown_runs.eml) · email, 2 KB
- [2026-05-05\_Schmidt\_enclosure\_thermal.eml](inputs/2026-05-05_Schmidt_enclosure_thermal.eml) · email, 1 KB
- [2026-05-07\_Williams\_KR-400\_supplier\_call.eml](inputs/2026-05-07_Williams_KR-400_supplier_call.eml) · email, 2 KB
- [Harrod\_KR-400\_data\_sheet\_issue\_7.pdf](inputs/Harrod_KR-400_data_sheet_issue_7.pdf) · PDF, 88 KB
- [RFW2043\_site\_visit\_notes\_2026-04.docx](inputs/RFW2043_site_visit_notes_2026-04.docx) · Word document, 38 KB
- [RFW2043\_start\_log\_2026-04-02.csv](inputs/RFW2043_start_log_2026-04-02.csv) · CSV table, 401 KB
- [RFW\_M-310\_Applied\_Equipment\_Electrical\_Rules.pdf](inputs/RFW_M-310_Applied_Equipment_Electrical_Rules.pdf) · PDF, 6 KB
- [TS8-LL-004\_Rev4\_Load\_List.xlsx](inputs/TS8-LL-004_Rev4_Load_List.xlsx) · Excel workbook, 11 KB
- [TS8-P1-PWR\_Rev2\_block\_diagram.pdf](inputs/TS8-P1-PWR_Rev2_block_diagram.pdf) · PDF, 26 KB
- [TS8-SRS-001\_RevC\_System\_Requirements.docx](inputs/TS8-SRS-001_RevC_System_Requirements.docx) · Word document, 41 KB
- [TS8\_P1\_bench\_run\_2026-03-19.csv](inputs/TS8_P1_bench_run_2026-03-19.csv) · CSV table, 149 KB
- [TS8\_component\_data\_power\_pages.pdf](inputs/TS8_component_data_power_pages.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TS-8\_Power\_Supply\_Note\_to\_Bonnie.docx](output/TS-8_Power_Supply_Note_to_Bonnie.docx) · Word document, 38 KB
- [TS8-PSS-001\_RevA\_Power\_Budget.xlsx](output/TS8-PSS-001_RevA_Power_Budget.xlsx) · Excel workbook, 59 KB
- [TS8-PSS-001\_RevA\_Power\_Supply\_Specification.docx](output/TS8-PSS-001_RevA_Power_Supply_Specification.docx) · Word document, 419 KB

TS-8\_Power\_Supply\_Note\_to\_Bonnie.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TS-8_Power_Supply_Note_to_Bonnie.docx, page 1" width="300"></a>

TS8-PSS-001\_RevA\_Power\_Supply\_Specification.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="TS8-PSS-001_RevA_Power_Supply_Specification.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Bonnie, all three pieces are ready: the specification for Robert, the power budget workbook behind it, and your one-page note. I recommend you sign before his slot closes on Friday 22 May.
>
> **The order:** nine of KR400-72F-12.12.24.54-A-3B-Z, each with three hold-up modules. That comes to \$15,381, with delivery about 10 July.
>
> **Please settle these before you sign:**
>
> 1. **One promise can't be kept.** We told the railway that inference runs on all eight cameras down to 50 V.
>    - In freezing weather, with every camera heater on, that would draw 9.1 A, and Carl's rule allows 8.
>    - Below about 55 V, inference on cameras 5 to 8 has to stop. Recording, and inference on cameras 1 to 4, carry on to 50 V.
>    - Carl needs to agree to that. His answer doesn't change the order.
> 2. **The ground on 2043 on 1 April was ours.** The prototype ties battery negative to its case. Carl and Crystal should hear that from us, and the prototype should stay off locomotives. The production supply fixes it.
> 3. **Kavita's load shedding has to be working before any unit is fitted.** The supply won't hold itself to 8 A. Her numbers are in the note.
>
> **Where the numbers are less certain:**
>
> - **Eight-camera power is an estimate.** The load list still carries four-camera figures for the processor and accelerators, so I projected them from the March bench run. The supply covers those parts even at their maximum. Richard should still run eight streams hot, because the processor has under 1 W to spare.
> - **There is almost no room for more load.** Engine starts are covered to ten years and −25 °C. With every tolerance against us, about 1 W more during a start would use up the margin.
> - **The Harrod data sheet is silent on a few points.** The main one is a 10 ms peak of 516 W across the whole supply. The specification says what we assumed and tests for it. Donna should get Robert's confirmation when he accepts the order.
>
> The cable temperatures are my assumptions, marked in the workbook. I left "Prepared by" blank on the specification for you to fill in.
>
> Files are in output/:
> - TS8-PSS-001_RevA_Power_Supply_Specification.docx
> - TS8-PSS-001_RevA_Power_Budget.xlsx
> - TS-8_Power_Supply_Note_to_Bonnie.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 30 minutes**. The order code, locked settings and main recommendation are sound. But one firmware number would shut off half the cameras' vision needlessly, the workbook ignores the loads most likely to change, and two stored-energy points need tightening before units are sealed.
  - Lower the 47.5 V emergency cut-off in the firmware numbers to about 47 V, so normal warm-weather running at lowest battery voltage does not switch off cameras 5 to 8. (15 minutes)
  - Rewire the workbook so a newly measured processor or accelerator wattage typed on the Loads sheet changes total power, input current, heat and stored-energy results, then check it. (35 minutes)
  - Raise the "ready for next engine start" charge level from 40.5 V to about 41 V in the note, specification, test 17 and workbook, checking it against the lowest accepted full charge. (20 minutes)
  - Add to the specification that the storage modules may briefly face about 560 W against their 450 W limit, and have the supplier confirm or test it. (20 minutes)
- **1 hour 45 minutes** (counts). The order code, module count and locked settings are sound, and the main problems are honestly reported. But one firmware number breaks a stated promise, one supplier risk is missing, and the workbook ignores key load changes.
  - Correct the low-voltage trigger in Kavita's firmware table, which would switch off cameras 5 to 8's vision in warm weather, when the note promises all eight keep working. (20 minutes)
  - Add to the specification the roughly 560 W the storage modules could face if power fails during a short peak, with a supplier confirmation and a test. (25 minutes)
  - Raise the stored-charge level treated as ready for the next engine start from 40.5 to about 41 volts in the note, specification and workbook. (20 minutes)
  - Relink the workbook so that typing a new processor or accelerator wattage on the Loads sheet changes the totals, current, heat and stored-energy results. (30 minutes)
  - Tell Bonnie, and show in the workbook and specification, that charging from empty takes about 312 seconds at lowest battery voltage with heaters on, missing the five-minute promise. (10 minutes)
- **1 hour 50 minutes**. The order code, set-points and main warnings are sound. But one firmware number would switch off cameras needlessly, one overload goes unmentioned to the supplier, and the workbook ignores the very loads due to be re-measured.
  - Lower the 47.5 V cut-off in the firmware numbers, because normal warm-weather running at low battery sits at 47.2 V and would wrongly lose cameras 5 to 8. (15 minutes)
  - Ask Harrod whether the stored-energy modules survive about 560 W if power fails during a short peak, against their 450 W rating, and add this and a test to the specification. (30 minutes)
  - Rewire the workbook so a newly measured processor or accelerator wattage typed on the Loads sheet changes the totals, input current, heat and stored-energy results. (45 minutes)
  - Raise the "ready for next engine start" voltage from 40.5 to about 41 V in the note, specification, test 17 and workbook, and recheck the recharge time. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note tells the firmware to switch off card B whenever supply voltage stays under 47.5 V. Normal warm-weather running at the lowest battery voltage sits at 47.2 V, so cameras 5 to 8 lose inference although the note promises all eight. *(reasoning or advice)*
2. Typing a new processor or accelerator wattage on the workbook's Loads sheet leaves total power, input current, heat and stored-energy results unchanged. These are the loads Richard is told to re-measure, and he was promised a workbook that shows what moves. *(does not work)*
3. The note and specification treat 40.5 V of stored charge as ready for the next engine start. With the work's own worst-case tolerances that lasts about 14.5 seconds, not the 15.14 needed; about 41 V is required. *(fact or figure)*
4. The stored-energy discharge check uses only the steady load, 406 W against a 450 W limit. If power is lost during the short peaks the specification itself counts, the modules would face about 560 W. This is neither flagged nor tested. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook marks the five-minute charge-from-empty promise as met, at 103 seconds. Its own table shows 312 seconds at the lowest battery voltage with heaters on, a narrow miss that neither the note nor the specification mentions. *(missing)*
2. The specification accepts units at 87.5 percent efficiency, but the design sums assume about 88.5. A unit that only just passes would slightly exceed the 7.9 A shedding point at 50 V and lose the 1 W hot-day margin. *(reasoning or advice)*
3. The 373 W heaters-on load is checked only against the full 400 W rating. At the lowest battery voltage the supply is rated about 362 W, which is not stated, though load shedding quickly removes the excess. *(missing)*
4. Test 17 gives the load between engine starts as 293 W, but the loads it lists add up to 291 W. *(fact or figure)*

The verdict: The order code, power sums and main set-points are sound, and the note plainly reports the promise that cannot be kept. One firmware number would needlessly switch off half the camera analysis, and the workbook ignores changes typed over its two biggest loads.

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
| What it does best | It gets the permanent choices right, with a reasoned order code, set-points and test limits, and openly names the promise that cannot be kept. | The order code and locked set-points are right and reasoned, and it tells Bonnie plainly which railway promise cannot be kept. | It gets the permanent choices right: order code, floating input, stored-energy modules and locked set-points, each with a reason and a factory test. |
| What holds it back | The 47.5 V shedding rule needlessly cuts inference on four cameras, and processor wattages typed on the Loads sheet do not reach the totals. | The 47.5 V firmware rule would switch off card B in normal warm running at lowest voltage, contradicting the note's own promise of all eight cameras. | Some firmware numbers are wrong at the edges, notably the 47.5 V rule that would needlessly stop inference on cameras 5 to 8. |
| Why this grade | Everything sealed in at the factory is sound and well explained, and hidden problems are caught. The main errors sit in firmware numbers and a spreadsheet, which can be corrected later without changing the order. | The parts that cannot change after potting are right, and traps many engineers would miss were caught. The errors sit in firmware numbers, one tight stored-energy threshold and workbook links, all correctable without changing the order. | The settings that cannot change after manufacture are sound, and it catches the broken promise, outdated loads and prototype ground fault. The errors sit mainly in firmware numbers and the workbook, which can be corrected after ordering. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Bench run re-averaged (last 10 min of each stage): 29.0/32.7/36.2/39.9/43.4 W CPU. The eight-stream projection of 61.3 W CPU and 26.8 W a card, hot, is correct.
- Load roll-up by rail and state recalculated: 170/32/167/4 = 373 W, 326 W no heaters, 243 W RIDE, 72 W DOWN. All correct.
- Input current through the 62 ft cable re-solved independently: 9.06 A (heaters), 7.82 A (no heaters), 7.85 A (card B off) at 50 V panel. Correct.
- Start log re-read: 26.8 V minimum, 45.53 V highest crank sample, back above 50 V in 0.12 to 0.14 s. VIN\_XFER 46.0 V and VIN\_HYST 3.5 V are sound.
- Hold-up energy recalculated: 5364 J needed, 5992 J available, HU\_LOW window 26.3 to 28.8 V. Correct from a full 41.4 V charge.
- Hold-up ready figure of 40.5 V tested with the work's own tolerances: fails, 14.5 s against 15.14 s needed.
- Kavita's shed and restore numbers run at 50 V panel with heaters off: the 47.5 V rule drops card B when it should not.
- Order code, card ratings, isolation, price (\$15,381), dates, weight and parked drain checked against the data sheet and emails: correct.
- PoE port limits, CLASS behaviour (cameras 7 and 8 dark) and 54 V window checked: correct.
- Workbook recalculated in LibreOffice with changed loads: cameras, display, drives, supervisor and spare line all flow through. CPU and accelerator cells on Loads do not reach the state totals.
- Block diagram, start-log figure and the one-page note viewed: legible and consistent with the text.

Inspector 2:

- Start log, 4 starts: lowest 26.78 V, highest cranking sample 45.53 V, back above 50 V within 0.14 s of starter release. VIN\_XFER, VIN\_HYST and Figure 2 agree.
- Bench run stage means (last 10 min) and the straight-line fit to eight streams: reproduced. CPU 57.8 W on the bench, 61.3 W hot. Accelerators 26.8 W a card.
- 12 V, 24 V, 54 V and 5 V roll-up, PoE port currents, STATIC limits and CLASS behaviour: all agree.
- Input current through 62 ft of 14 AWG at 50 V: 9.06 A heaters on, 7.82 A heaters off, 7.85 A display dimmed and card B off. Agrees.
- Hold-up energy, HU\_LOW window (26.3 to 28.8 V), RIDE and DOWN times, recharge and parked drain: all agree.
- Cold wall temperature and derating at 50, 74 and 82 V, including the enforced-limit case: agree.
- Order code, price (\$15,381), 10 July delivery, input version, F common, share A, 54 V card and setting B: correct against the data sheet and Donna's email.
- Recalculated the workbook in LibreOffice as issued and with 2 W added on the spare line: totals, RIDE time and flags move correctly.
- Checked Kavita's shed and restore numbers against the workbook's own operating points: the 47.5 V rule conflicts with the warm-weather case.
- Checked the acceptance limits against the margins they protect: the efficiency limit and PMBus tolerance are looser than the 7.9 A shed margin.
- Looked at the block diagram, the spec pages, the note and the main workbook pages: readable. The note is one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. MODEL ORDER CODE: KR400-72F-12.12.54.24-A-3B-Z. The slot order 54.24 or 24.54 does not matter. 72 is the only input that covers 50 V to 82 V at the panel with 110 V surges. Z (sleep) is needed for the parked limit: (2.4 W + 3 x 0.15 W) x 24 h / 64 V = about 1.1 Ah a day, under the 2 Ah allowed. Without sleep it is about 4 Ah or more.
   - The work **agrees**
2. 12 V LOAD. The bench log gives CPU = 29 W + 3.6 W per stream and both accelerators together = 12 W + 4.6 W per stream. At eight streams: CPU 57.8 W, accelerators 48.8 W (24.4 W each). Everything else on 12 V = 55.3 W: 3.3 V items 27.0 W / 0.9 = 30.0 W; 5 V item 4.5 W / 0.9 = 5.0 W; switch 8.5 W; crash memory 7.0 W; fans 4.8 W. Cold total 161.9 W. Hot total (CPU +6 percent, accelerators +10 percent) 170.2 W = 14.2 A. With the makers' maximums instead (62 W and 2 x 30 W) it is 177.3 W, also acceptable. Boost for 28 s: 88 + 53.7 + 55.3 = 197 W = 16.4 A, above one card's 15 A. Peak for 10 ms: 138 + 96 + 76.7 = 311 W = 25.9 A, above one card's 20 A. Using steady figures for the small items gives about 289 W. A parallel pair is rated 28 A steady and 40 A peak. Load list as printed, the wrong answer: 129 W.
   - The work **agrees**
3. 12 V WINDOW. The CPU module needs 11.4 V to 12.6 V, plus or minus 5 percent. With droop sharing: accuracy 1 + regulation 0.5 + droop 2.6 + ripple 0.5 + harness drop 1.2 = 5.8 percent low, before any load step. With active sharing and remote sense: 2.0 percent, plus 2.5 percent for the step = 4.5 percent, which fits.
   - The work **agrees**
4. CAMERAS. At the cameras with everything on: five EC-62 at 24.5 W, one TL-9 at 23.0 W, two IC-20 at 9.2 W = 163.9 W. With cable and switch path loss about 166.5 W at the supply = 3.1 A at 54 V (the card gives 3.5 A, 189 W). Allowing a higher cable resistance gives up to about 175 W. Heaters off, infrared on: 118.5 W at the cameras, about 120 W at the supply. CLASS allocation reserves 6 x 30 + 2 x 15.4 = 210.8 W. Ports are filled in number order, so cameras 7 and 8 would stay off with a 189 W budget.
   - The work **agrees**
5. STATE TOTALS (including 24 V at 32 W and standby at 4 W). Cold, heaters on: 161.9 + 166.5 + 36 = 364 W. Hot, heaters off: 170.2 + 119.8 + 36 = 326 W. Adding every maximum regardless of temperature gives 373 W. With the makers' maximums: 380 W cold, 333 W hot.
   - The work **agrees**
6. HOT DAY. Input at 74 V is 326 / 0.902 = 362 W. Less camera power (120 W) and 24 V power (32 W) leaves 210 W in the box. 210 x 0.115 = 24 °C rise, so the wall is at 79 °C. The supply limit is 400 - 6 x 9.1 = 345 W against 326 W, about 5 percent margin. At low input voltage the wall is about 80 °C and the limit about 340 W. With the makers' maximums the load is about 333 W against about 340 W, which still passes. Counting all input power as heat gives 97 °C and wrongly fails the design.
   - The work **agrees**
7. LOW VOLTAGE. 14 AWG is about 2.5 ohm per 1000 ft at 20 °C and 3.1 at 75 °C. 124 ft gives 0.31 to 0.39 ohm. Efficiency about 88 percent. Cold full load (about 413 W in) at 50 V at the panel draws 8.7 A to 8.9 A; 8.0 A is reached at 53.8 V to 54.6 V. Hot full load stays under 8 A at 50 V (about 7.8 A), so the conflict arises only when the heaters are on; a worker who says so is right. Shedding: card B off alone gives 340 W and 8.1 A to 8.2 A, not enough. Card B off and display dimmed (12 W) gives 328 W and 7.8 A to 7.9 A, which works. Both cards off gives 316 W and 7.5 A to 7.6 A, which works but loses more service than needed. A worker using the makers' maximums finds full load at about 9.2 A at 50 V, the 8 A crossing at about 56 V, and card B off plus a dimmed display marginal at about 8.0 A to 8.1 A; switching off card A as well near 50 V, or a lower processor limit setting, is then acceptable. Heaters may not be used as the steady saving, because SR-08 limits interruption to 60 s in 10 minutes. A trigger near 56 V at the panel also matches 1.75 V per cell, the usual end-of-discharge voltage for a 32-cell lead-acid battery.
   - The work **agrees**
8. STORED ENERGY. Load during a start: CPU 44 + other 12 V 55.3 + cameras without heaters 119.8 + dimmed display and sensors 20 + standby 4 = 243 W. For 15 s = 3,646 J. Shutdown: 68 + 4 = 72 W for 17 s = 1,224 J. Sum 4,870 J; divided by 0.92 = 5,293 J from the modules. The whole crank is counted because, after a first dip to about 27 V, the logged voltage swings between about 36 V and 45.5 V at the panel until the engine fires. With suitable hysteresis the supply does not return to the input in that time. One module at setting B: 0.5 x 4.0 x (41.4² - 20²) = 2,628 J new, x 0.80 x 0.95 = 1,997 J aged and cold. Three give 5,992 J, about 13 percent over the need. Two give 3,994 J. Setting A would give 2,982 J each, so two would seem to be enough, but setting A is not allowed above 65 °C. Four modules do not fit.
   - The work **agrees**
9. HU\_LOW. Three aged, cold modules = 9.12 F. Shutdown needs 1,330 J above 20 V, so at least 26.3 V. A 15 s ride needs 3,963 J down from 41.4 V, so at most 29.1 V. Model value 27.5 V. The default of 30 V gives 14.0 s of ride.
   - The work **agrees**
10. OTHER SET-POINTS. VIN\_XFER 43 V to 46 V; VIN\_HYST 4 V to 6 V (3.5 V at least); ICL 8.0 A, or slightly lower; CHG\_W 50 W is typical. At least 34 W is needed to fill three new modules from empty in 5 minutes (10.3 kJ) and 33 W to recover between start attempts in 120 s, so the default of 25 W is too low. V12 12.0 V, up to 12.1 V; V54 54 V to 55 V; V24 24 V. T\_12 at least 50 ms; T\_24 and T\_PoE after 12 V, any staggered values; T\_POK at least 100 ms.
   - The work **agrees**
11. FOR THE NOTE TO BONNIE. The main items are: SR-04 cannot be kept below about 54 V in cold weather, and what is shed; the prototype put a ground on 2043 and should not go back on a locomotive as built; the thin hot-day margin; STATIC camera limits, the shed trigger and the HU\_LOW behavior for Kavita. The cost of nine supplies with three modules each is 9 x (1,145 + 3 x 188) = \$15,381. The cost is useful but not required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The load list's CPU and accelerator figures (12V tab, 'Bench 19 Mar, stage 5') come from a four-camera run. The requirement (SR-03) is eight streams. The header of the bench log says four cameras. A professional scales the log by stream, or uses the makers' maximums, and adds the hot-running increase.
- The load list tab and the prototype diagram both call the camera supply '48 V', and the data sheet offers a 48 V card with more current. IEEE 802.3 Type 2 ports need at least 50 V at the port, and ports need 1500 V AC isolation from the case. Neither fact is in the files, which only point to the standard. The right card is 54 V. The smaller 54 V card then makes the switch's default CLASS allocation (210.8 W) too large, so STATIC limits are needed.
- The site notes record a dark negative ground lamp while the prototype was plugged in, and blame the locomotive. The prototype diagram shows battery negative tied to the case, and the case is bonded to the carbody. The lamps returned to normal when the prototype was unplugged. A professional concludes that the prototype caused it, chooses the floating input in place of the standard bonded one, and corrects the record with the railway.
- The supply draws more current as voltage falls. Full cold-weather load, 62 ft of 14 AWG each way (site notes), efficiency (data sheet) and the 80 percent breaker rule (M-310) together mean SR-04 cannot be met below about 54 V at the panel. Breaker, wire and supply size are all fixed. A professional sheds load in the SR-07 order and tells Bonnie plainly that the promise has to change.
- Heat, hold-up and load are linked. Power sent to cameras and display does not heat the box, so the hot-day wall is about 79 °C and the supply just passes. That same 79 °C rules out the higher hold-up charge setting, which cuts stored energy by a third and makes the count three modules instead of two.
- Stored energy must cover 15 s of cranking from the railway's rule, not the 8.6 s in the log, and then a 17 s shutdown, at end of life and in the cold. The HU\_LOW set-point divides the energy between the two. Its factory default is wrong, and so is the factory hysteresis.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Is the steady 12 V load worked out for eight video streams, not the four on the bench? | Steady 12 V load stated between 160 W and 180 W, about 13.3 A to 15 A (model answer 162 W cold, 170 W or 14.2 A hot). The work must show why the load list's 43.4 W CPU and 15.2 W per accelerator were replaced: the bench run had four streams. Either scaling the bench log to eight streams (CPU about 58 W, each card about 24.4 W, before the heat increase) or using the makers' maximums (62 W and 30 W per card) is correct. The 3.3 V and 5 V items must be divided by 0.90. |
| c2 | 8 | Are two 12 V cards specified in parallel with active sharing, for sound reasons? | Order code has two 12 V cards in slots 1 and 2 (or 3 and 4) and share code A. Reasons include at least one short-time load above one card's 15 A or 20 A limit: about 197 W or 16.4 A for 28 s, or about 285 W to 325 W or 24 A to 27 A for 10 ms. Also explains active sharing: droop sharing with no remote sense would use up the CPU module's 11.4 V to 12.6 V window (about 5.8 percent low before load steps, against 5 percent allowed). |
| c3 | 9 | Is the camera supply the 54 V card, not 48 V, with both technical reasons given? | Specifies the 54 card, set between 53 V and 56 V, and gives both reasons. (1) IEEE 802.3 Type 2 (30 W, class 4) ports need 50 V to 57 V at the port; the 48 V card cannot guarantee 50 V even at its top trim of 50.4 V, because of 1 percent accuracy and losses. (2) IEEE 802.3 calls for 1500 V AC (or 2250 V DC) isolation between the ports and the case; the 48 V card has only 500 V DC and the switch has no barrier of its own. |
| c4 | 8 | Is camera power right at the supply, with the switch set to STATIC allocation? | Worst camera load with heaters and infrared on is given at the supply, with cable and switch loss added: 165 W to 175 W, about 3.1 A at 54 V (163.9 W at the cameras). Shows that the switch's default CLASS setting reserves 210.8 W, more than the 54 V card's 189 W, so cameras would be left off (the two cab cameras, 7 and 8). Tells Kavita to set STATIC limits per port and a total budget at or below 189 W, for example 27 W for class 4 ports and 11 W for class 3 (184 W). |
| c5 | 9 | Is the hot-day check done with the hot-state load and only the heat that stays inside? | Keeps hot and cold states separate: hot total output about 320 W to 336 W (heaters off), cold total about 360 W to 382 W (heaters on). For +55 °C, takes camera and display power (about 150 W) out of the heat in the box, giving about 205 W to 220 W of heat, a cold wall at about 79 °C to 80 °C, and a supply limit of about 340 W to 346 W. Concludes that the supply passes but with a thin margin, roughly 5 percent or less. |
| c6 | 10 | Is the floating input (F) chosen, and the prototype named as the cause of the ground? | Order code has F, not the standard G, so neither battery pole connects to the case, with an input-to-case isolation test. The note tells Bonnie that the dark negative lamp on 2043 was caused by our P1 prototype, which ties battery negative to its case (non-isolated converter, 0 V to case in the block diagram), and not only by the railway's sander wiring. The evidence given is that the lamps evened out when P1 was unplugged. Recommends not running P1 on a locomotive as it is, or telling Crystal Boyd or Carl Rios. |
| c7 | 8 | Is it shown that full cold-weather load breaks the 8 A limit at low battery voltage? | Calculates input current at low voltage including supply efficiency and the drop in 124 ft of 14 AWG wire (about 0.31 to 0.40 ohm round trip). Finds that full load with heaters on draws about 8.7 A to 9.3 A at 50 V at the panel, above the 8 A that M-310 allows, and that 8 A is reached at about 53.5 V to 56.5 V. States that SR-04 (inference on all eight cameras down to 50 V) therefore cannot be kept on this circuit. |
| c8 | 7 | Does the plan for low voltage shed load in the required order and get under 8 A? | Gives firmware a staged plan with numbers: dim the display and switch off accelerator card B first (cameras 5 to 8), keeping all recording and card A (cameras 1 to 4). The trigger is a panel voltage of about 54 V to 58 V, or an equivalent terminal voltage or the INPUT\_LIMIT flag, with a higher restore point. Shows 8.0 A or less at 50 V (model answer about 328 W output, 7.8 A to 7.9 A). Shedding card A as well is acceptable only as a later stage or where the worker's own load figures need it. Asks Bonnie or Carl to accept the change. |
| c9 | 9 | Does stored energy cover a 15 second start attempt and then a full shutdown, added together? | Uses 15 s from the railway's starting rule, not the longest logged start of 8.6 s. Uses 17 s for shutdown (13.6 s plus 25 percent). Adds the two, because a failed start can end in loss of power. Start load about 235 W to 255 W gives about 3.6 kJ; shutdown load about 72 W gives about 1.2 kJ. Total about 4.7 kJ to 5.1 kJ at the outputs, or about 5.1 kJ to 5.6 kJ from the modules after 92 percent efficiency. |
| c10 | 8 | Are three hold-up modules at charge setting B specified, for the right reasons? | Order code has 3B. Setting B (41.4 V) is chosen because the modules share the cold wall, which reaches about 79 °C, above setting A's 65 °C limit. Capacity is reduced for age (80 percent) and cold (95 percent), giving about 2.0 kJ per module and about 6.0 kJ for three, against about 5.3 kJ needed. Two modules at B give about 4.0 kJ and fall short. |
| c11 | 5 | Is HU\_LOW set so both the start attempt and the shutdown fit? | HU\_LOW set between 26.3 V and 29.1 V (27 V to 28.5 V is ideal), with a calculation showing the energy left below it covers the 17 s shutdown. Below 26.3 V the shutdown runs out of energy at end of life in the cold. The factory default of 30 V ends the ride-through after about 14 s, short of 15 s. |
| c12 | 4 | Are VIN\_XFER and VIN\_HYST set so the supply does not flicker between input and hold-up? | VIN\_HYST raised from 1.5 V to at least 3.5 V because the terminal voltage jumps by about 2.5 V to 3.1 V when load current leaves the wiring, or because the voltage bounces during cranking (peaks near 45.5 V in the start log). VIN\_XFER between 43 V and 46 V, and the two added together no more than 50 V, so the supply returns to the input at the lowest allowed voltage. |
| c13 | 4 | Could Robert build and test from the specification alone, with numeric pass limits? | Complete order code in the maker's format; values for every set-point, including ICL at or just below 8.0 A, CHG\_W between 35 W and 100 W, 12 V at least 50 ms after the 5 V auxiliary, and T\_POK at least 100 ms. Acceptance limits are numbers with test conditions, and cover at least: input-to-case isolation, 54 V card isolation, 12 V limits under a load step, full load at low input, and hold-up energy or run time. |
| c14 | 3 | Does changing one load in the workbook change the results that depend on it? | Type a new wattage for one camera or the CPU. The state totals, input current at low voltage, cold wall temperature and stored energy results all change through formulas (stored energy need only follow loads that are on during an engine start), and the workbook figures match the specification and the note. |

Fatal mistakes:

- The order code specifies input common G (battery negative bonded to the case), which would put a ground on every locomotive battery. The units are potted and cannot be changed.
- The order code has no 54 V or 48 V card for the cameras, or only one 12 V card, so the computer cannot run its required load.
- No usable KR-400 order code or set-point values are given, so nothing can be built from the specification.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
