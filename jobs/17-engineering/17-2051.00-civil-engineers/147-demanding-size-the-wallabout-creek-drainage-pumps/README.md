# Size the Wallabout Creek drainage pumps

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Civil Engineers](../README.md) › demanding assignment for O\*NET task 147

> **O\*NET task:** Compute load and grade requirements, water flow rates, or material stress factors to determine design specifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the pumps, levels and wet well needed to keep a flood-walled Brooklyn substation from filling with rain during a storm surge. |
|:---|:---|
| Employer (invented) | Knickerbocker Electric & Steam Company, New York, NY |
| To hand over | Excel calculation workbook and a Word design memo of up to six pages ending in a pump station data sheet |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 42) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Gemini 4 Hydrogen: nothing; Muse Ember: nothing; GPT-6.1 Terra: 55 minutes; DeepSeek V4.1 Flash: 2 hours 30 minutes |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ruth Guzman, Civil Engineering  
> **To:** Ethan Contreras  
> **Cc:** Zachary Dixon, Monique Rice  
> **Date:** Monday, July 13, 2026  
> **Subject:** Wallabout Creek, numbers for the drainage pumps
>
> Hey Ethan,
>
> Wallabout Creek is yours now that Melissa's out on the Bronx job. Once the flood wall closes in December, rain that lands in the yard has nowhere to go when the outfall gate is shut, so we need a pump station. I need you to work out what that station has to be.
>
> Here's what I'm after:
>
> 1. How high the water gets in the yard, for both load cases in ES-CE-417, and how high we can let it get.
> 2. Which pumps from the Torrance-Hale range, how many, and what flow and head they really run at from pump-off up to peak ponding.
> 3. Pump on and off levels, wet well floor elevation, and how big a base lip it needs so it doesn't float.
> 4. The motor info Monique asked for.
>
> Zachary is sitting on a Torrance-Hale quote and would love to just buy it. Give him a straight yes or no and the reason.
>
> The 12-inch header and the 10-foot wet well are already bought. Please work with those. If your answer needs something from somebody else, say what it is, who does it and by when.
>
> Two things to send back:
>
> - **An Excel workbook (.xlsx)** with the calcs, live formulas wherever you can, so Arjun can check it and change an input. If you run the routing or the pump curves in code, paste the results in and send the script along too.
> - **A design memo in Word (.docx)**, six pages tops. Put the answer on page one. I'm taking it to the project meeting and most of that room isn't hydraulics people. Make the last page a pump station data sheet Zachary can drop straight into the purchase spec.
>
> Everything I have is in the folder: the standard, Melissa's site data, the two storm files, Arjun's geotech memo, the piping sketch, the pump data and quote, the precast sheet, the city's letter, and emails from Monique and Chris. There isn't anything else coming, so if you have to assume something, just write it down.
>
> End of next week is fine. Thanks, I owe you a coffee.
>
> Ruth

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BCS-2026-1193\_MH\_14-207\_grade\_lines.pdf](inputs/BCS-2026-1193_MH_14-207_grade_lines.pdf) · PDF, 4 KB
- [Bergen\_Point\_120in\_wet\_well.pdf](inputs/Bergen_Point_120in_wet_well.pdf) · PDF, 3 KB
- [ES-CE-417\_Interior\_Drainage\_R4.pdf](inputs/ES-CE-417_Interior_Drainage_R4.pdf) · PDF, 6 KB
- [GTM-26-031\_Seepage\_and\_Excavation.pdf](inputs/GTM-26-031_Seepage_and_Excavation.pdf) · PDF, 5 KB
- [Peterson\_fall\_outages.eml](inputs/Peterson_fall_outages.eml) · email, 2 KB
- [Rice\_generator\_allowance.eml](inputs/Rice_generator_allowance.eml) · email, 1 KB
- [SK-WCS-C-301\_pump\_station\_sketch.pdf](inputs/SK-WCS-C-301_pump_station_sketch.pdf) · PDF, 39 KB
- [TH-Q-26-0718\_Torrance-Hale\_quote.pdf](inputs/TH-Q-26-0718_Torrance-Hale_quote.pdf) · PDF, 3 KB
- [Torrance-Hale\_pump\_data\_60Hz.xlsx](inputs/Torrance-Hale_pump_data_60Hz.xlsx) · Excel workbook, 12 KB
- [WCS\_LC1\_surge\_48h.csv](inputs/WCS_LC1_surge_48h.csv) · CSV table, 14 KB
- [WCS\_LC2\_cloudburst\_6h.csv](inputs/WCS_LC2_cloudburst_6h.csv) · CSV table, 2 KB
- [WCS\_site\_data\_rev3.xlsx](inputs/WCS_site_data_rev3.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WCS\_Pump\_Station\_Calcs.xlsx](output/WCS_Pump_Station_Calcs.xlsx) · Excel workbook, 277 KB
- [WCS\_pump\_station\_check.py](output/WCS_pump_station_check.py) · Python code, 10 KB
- [WCS\_Pump\_Station\_Design\_Memo.docx](output/WCS_Pump_Station_Design_Memo.docx) · Word document, 366 KB

WCS\_Pump\_Station\_Design\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WCS_Pump_Station_Design_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WCS_Pump_Station_Design_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ruth,
>
> I've put together the design memo (six pages, with the pump data sheet last), the calc workbook, and the script I used to check it. Arjun hasn't reviewed the calcs yet.
>
> **The station should have three Torrance-Hale TH 8S-15 pumps, two running and one on standby.** The surge (LC1) puts the yard at el 8.16 and the cloudburst (LC2) at el 8.00.
>
> **RJB-4 has to be raised first.** Its live parts hold the limit to el 7.80 today, and no pump can meet that through the 12-inch header. Raising it moves the limit to el 8.20, where the TB-3 moat curb takes over. Chris's only slot this year is October 17-18; the next is April.
>
> **Zachary: no on the quote.** The diesel can't start even one of those 25 hp motors. They also overload it running, push the header too fast, start too often, and need a deeper dig than Arjun allows. He should get a new quote for the TH 8S-15 and order by August 14. Delivery takes 12 weeks.
>
> | Item | Result |
> |---|---|
> | Each pump, two running | 1,175 gpm at 26.1 ft (pump-off) to 1,390 gpm at 17.8 ft (peak ponding) |
> | Pump levels | Off -2.50, lead on 1.50, second on 2.00 |
> | Wet well | Floor el -5.60, 18-inch base lip |
> | Motors | 15 hp, 116 locked rotor amps, two running at most, third locked out |
> | Diesel load | 24.9 kW running, 92.4 kVA to start one |
>
> **Before the meeting, please note:**
> - **The surge margin is only half an inch.** It depends on the moats being drained before a storm. In a cloudburst, the outfall gate also has to be open. Raising the TB-3 curb about 1¼ inches would be cheap insurance.
> - **I counted the control house roof, which Melissa's data sends to the city sewer.** The city's letter shows that sewer backing up above the roof drain boots in both storms, so the water spills into the yard.
> - **The 18-inch lip relies on Arjun's ground water pressure.** If he can't confirm it, order the 24-inch lip.
> - **The last closure gate should stay out** until RJB-4 is up and the pumps are tested.
>
> Monique asked for her numbers by Friday the 17th, a week before your date, so I dated the memo then. Page 5 is hers. The other dates in the action table are my proposals, apart from the outage and the December 4 gate.
>
> Ethan
>
> Files are in output/:
> - WCS_Pump_Station_Design_Memo.docx
> - WCS_Pump_Station_Calcs.xlsx
> - WCS_pump_station_check.py

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | nothing | 0 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The pumps, levels, well size and refusal of the quote all hold up when recalculated. The known slips are small wording or side figures that change no decision, and the memo already schedules the colleague's check.
- **Nothing** (counts). The pump choice, levels, floor, base lip, motor figures and the "no" on the quote hold up against the source papers. The known slips are small wording or side figures that change no decision or purchase.
- **Nothing**. Pump choice, water levels, wet well and motor figures hold up, and the script reproduces them. The known slips concern non-critical items, a side figure on an already rejected quote, and a label; none changes any decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The memo says that with only one pump running the water stays below every live part. Two non-critical items, a test box at el 8.05 and welding receptacle WR-2 at 8.12, would be under water. It should say every critical live part. *(fact or figure)*
2. The memo and workbook say the pipe needs about 37 ft of head at the quoted 4,500 gpm. At surge creek level the pipe beyond the wall governs, so it is about 39 ft. The quote is still rightly rejected. *(fact or figure)*
3. On the workbook's Summary sheet, the notes saying what sets each water limit are typed text. If the RJB-4 raise is set to zero, the limit correctly drops to 7.80 but the note still blames the TB-3 curb. *(does not work)*

The verdict: The pump choice, water levels, wet well design, diesel loads and rejection of the quote all hold up when recalculated, and the memo puts the answer and needed actions first. Only three small slips turned up, and none changes a decision.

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
| What it does best | It finds the hidden conditions that decide the design: the relay cabinet, roof runoff, oil moats and groundwater uplift. It then puts a clear answer on page one. | It finds the hidden conflicts in the files, such as the roof water, oil moats, relay cabinet and groundwater pressure, and reaches one workable design. | It finds the hidden conflicts in the files (roof runoff, oil moats, relay cabinet, pressure under the base) and turns them into one workable pump choice. |
| What holds it back | The half-inch margin leaves little room for error, and a few side statements, such as "below every live part", are slightly loose. | The half-inch margin is thin, and a few side statements, such as "below every live part" and the 37 ft head figure, are slightly loose. | A few small wording and labelling slips, such as "every live part" and typed notes in the workbook that do not update. |
| Why this grade | It answers every question correctly and rejects the quote with solid reasons. It names who must act and by when, and supplies a live, checkable workbook. Most engineers would miss at least one buried trap; the remaining slips are harmless. | Every question is answered correctly on page one, with named people and dates. The workbook recalculates live and a separate script confirms it. Most engineers would miss at least one trap in the files; the remaining slips change nothing. | Every question is answered on page one, backed by a working live spreadsheet and an independent check. It catches traps many engineers would miss and names who must act by when. The confirmed slips change no decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every question is answered, the pump choice, levels, base and motor figures hold up against the company standard, and the quote is rightly refused. The known slips change no decision, and the engineer's check is already planned.
- **Nothing** (counts). It picks a pump that meets the company standard, gives every level and motor figure asked for, and rejects the quote for sound reasons. The known slips change no purchase, level or decision.
- **Nothing**. Pump choice, levels, base size, motor figures and the refusal of the quote all hold up against the standard and source papers. The known slips change no decision, and the memo flags Arjun's outstanding check.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says a pump starts 8.6 times an hour "at worst". That covers one pump cycling. With one pump out and steady inflow near 1,600 gpm, both remaining pumps start about 11 times an hour, over the maker's limit of 10. *(fact or figure)*
2. The memo says the quoted flow of 4,500 gpm needs about 37 ft of head. With the creek at surge level it needs about 39 ft, because the pipe beyond the wall then controls. The quote is still rejected. *(fact or figure)*
3. The workbook says picking another pump on the Inputs sheet reproduces its row in the comparison table. Starts per hour, lowest flow and some motor loads come out different, because the pump-off level must be changed too. *(does not work)*

The verdict: A sound, clear design: the pump choice, water levels, wet well, motor figures and refusal of the quote all hold up when recalculated. Only small slips remain, chiefly a \"worst case\" pump-start figure that is not quite the worst; none changes a decision.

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
| What it does best | It finds the one pump that passes every limit and shows that a relay cabinet must be raised first, with names and dates. | It finds the conditions hidden across the files, such as the low relay cabinet and backed-up sewer, and turns them into one workable, dated plan. | It finds the hidden traps in the files, such as the roof runoff, oil moats, relay cabinet and ground water pressure, and turns them into dated actions. |
| What holds it back | It understates worst-case pump starts: with one pump out, both pumps can slightly exceed the maker's hourly limit. | The pump-start check covers only one pump cycling, so it misses a case where two pumps slightly exceed the maker's hourly limit. | The starts-per-hour claim covers only one pump cycling; with both running, starts can slightly exceed the maker's limit. |
| Why this grade | Every question is answered correctly on page one, and the calculations stay live. It catches hidden problems many engineers would miss, such as roof water spilling into the yard and groundwater uplift. The remaining slips change no decision. | It picks the right pump, catches traps many engineers would miss, rejects the quote with clear reasons, and gives a plain first page and a usable data sheet. The confirmed slips change no decision. | The pump choice, levels, floor and lip are right and backed by a live workbook. Page one gives clear answers, a firm no on the quote and who must act. The slips found change no decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran the supplied script on inputs/: it runs clean. LC1 peaks at 8.161 and LC2 at 7.993, matching the pasted Pump options and What-ifs sheets.
- Compared the workbook's storm series (577 and 73 rows) and all pump curves and summary data with inputs/: no differences.
- Recalculated the workbook in LibreOffice for 13 cases (all six pumps, 1 and 3 duty pumps, RJB-4 not raised, roof off, outfall gate shut, other floor and lip): no formula errors, and the routing peaks agree with the script.
- Yard limits checked against the equipment and moat tables: 7.80 today (RJB-4), 8.20 after the raise (TB-3 curb), next equipment limit 8.45. Correct.
- Control house roof counted and moat stone excluded from storage: both follow from the city letter, the site notes and ES-CE-417 5.2. Correct.
- TH 8S-15 operating points, header velocity, brake hp and allowable range recomputed: correct. The other five models are correctly rejected.
- Flotation recomputed independently: FS 1.084, 1.170 and 1.240 for 12, 18 and 24 in lips, with 0.289 ft of spare head. Matches the memo.
- Floor el -5.60, subgrade -8.10, pump-off limit -2.85 and 8.6 starts per hour: correct.
- Diesel load 24.9 kW and 92.4 kVA, and quoted pump 40.7 kW and 145 kVA: correct.
- Quote total of \$208,570, the 12-week lead time (August 14 to November 6), outage dates and gate date: correct.
- Head the quoted duty needs at 4,500 gpm: the script's method gives 38.9 ft at the surge peak, not the 37 ft stated.
- All six memo pages viewed: within the page limit, answer on page one, data sheet last, figures legible and consistent with the text.

Inspector 2:

- Ran the submitted script on inputs/: it runs clean and gives LC1 8.161, LC2 7.993, matching the memo and the workbook (8.161 / 7.997)
- Compared all 577 LC1 and 73 LC2 storm rows and all six pump curves in the workbook with inputs/: no differences
- Checked the permitted level: RJB-4 at 8.30 less 0.50 gives 7.80 today; the TB-3 curb at 8.20 governs after the raise; RJB-3 gives 8.45. Correct
- Checked the control house roof: the sewer grade line is above the 7.65 boot rims at both rain peaks, so counting the roof is right. Moat stone is correctly left out, and each moat holds its oil plus the storm rain
- Checked the TH 8S-15 operating points against static lift to el 17.40, Hazen-Williams C=120 and Table 2 K values: 1,176 gpm at 26.1 ft and 1,390 gpm at 17.8 ft. Correct
- Checked flotation by hand: 206,090 lb against 176,160 lb gives 1.17 with the 18-in lip; 12-in gives 1.08 and 24-in gives 1.24. Correct
- Checked the dig depth: a 13.5 ft height puts the floor at -5.60 and subgrade at -8.10; the next step reaches -8.60 and breaks the -8.5 limit. Correct
- Checked the diesel figures: 24.87 kW and 92.4 kVA for the TH 8S-15; 40.7 kW and 145 kVA for the quoted pump. Correct
- Checked the quote rejection: 11.8 ft/s, subgrade el -12.0, about 19 starts per hour, 37 ft of head needed, total \$208,570. All correct
- Recalculated the workbook in LibreOffice for 14 input cases (all six pumps, roof off, gate shut, lip, height, C=140, one and three pumps): checks respond correctly and there are no formula errors
- Simulated wet well cycling with one and two pumps at steady inflows: one-pump worst case is about 8.6 starts per hour as stated, but the two-pump case goes higher (see mistake)
- Checked dates: August 14 plus 12 weeks is November 6; the October 17-18 outage, December 4 gate and July 17 date for Monique all match the emails
- Viewed all six memo pages and the workbook page images: six pages, data sheet last, figures legible and consistent with the text

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. All three confirmed faults leave the pump choice, yard levels, wet-well design, diesel check and quote rejection unchanged; they are minor slips a competent checker would not act on differently.
- **DeepSeek V4.1 Flash (DeepSeek): 2 hours 30 minutes**. The design is broadly sound and the quote is rightly rejected, but two memo figures are wrong and the workbook's pump-switch claim is false; these localized corrections are needed before the meeting and purchase spec.
  - Recheck one-pump-out starts at 1,600 gpm; correct the 8.6/h claim and adjust pump-off or controls to stay within the maker's 10/h, updating memo, workbook and data sheet. (1 hour 30 minutes)
  - Tie the Inputs pump-off level to the selected pump's minimum submergence plus the chosen sensor allowance, and regenerate the comparison table and script so each row reproduces. (45 minutes)
  - Change the 4,500 gpm head from about 37 ft to about 39 ft, where the surge-level downstream pipe controls, in memo section 5 and the workbook Quote check. (15 minutes)

After they looked for mistakes themselves:

- **Gemini 4 Hydrogen (Google): nothing**. Every requirement in the brief and standard ES-CE-417 is met cleanly. The one minor slip (using the 12.64-ft surge stage in the cloudburst curve) only shifts two already-rejected oversized pumps by 0.02 ft and changes no design value or decision.
  - It found no mistake that matters.
- **Muse Ember (Meta): nothing**. Memo answers all four questions on page one, with the quote rejection, owners and dates. Routing, pump curves, flotation, diesel checks and quoted-pump failures all verify against the inputs; live workbook and script agree, and assumptions are stated.
  - It found no mistake that matters.
- **GPT-6.1 Terra (OpenAI): 55 minutes**. The procurement and base-release instructions need safeguards, and the capacity descriptions need correction for the meeting and the editable calculation check.
  - Specify the sketch’s 2-inch combination air-and-vacuum valve on the purchase data sheet so it admits air and prevents siphoning. (10 minutes)
  - Make release of either base lip conditional on verifying its groundwater pressure and flotation safety; do not automatically order the larger lip. (15 minutes)
  - Correct the memo to describe 2,540 gpm as the constant pumping capacity required using storm storage, not the instantaneous peak requirement. (10 minutes)
  - Correct the workbook’s station-flow label and check to distinguish pumped flow from the separate gravity outfall, including the explanatory note. (20 minutes)
  - It found 3 mistakes that matter.
- **DeepSeek V4.1 Flash (DeepSeek): 75 minutes**. The layout, routing, pipe, pump and diesel checks are sound and the memo answers all four questions, but its starting-rate figure is wrong (the real worst case exceeds the maker's limit) and the 15 cfs check uses the wrong flow. Both change what is specified, so they need putting right first.
  - Re-do the starts-per-hour check as a two-pump cycle (both off at el -2.50, lag on at 2.00): the worst inflow, about 1,500-1,700 gpm, gives 11-12 starts/h, not 8.6, and correct that figure in the memo (pages 1 and 4), the Summary and the wet-well sheet. (25 minutes)
  - Resolve the 10 starts/h limit this breaks: either get Torrance-Hale's written acceptance of about 12 starts/h, or lower the pump-off and re-check, then put the true figure in the data sheet's starting requirement. (35 minutes)
  - Take the LC2 outfall flow out of the 15 cfs check: correct the storm-sheet formulas, the Summary and Notes item 6 to the flow that actually reaches the wet well, about 6.2 cfs. (15 minutes)
  - It found 2 mistakes that matter.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All levels are ft NAVD88. These results were computed twice with separate code.
   - The work **agrees**
2. PERMITTED LEVEL. Today 8.30 - 0.50 = 7.80 (RJB-4). After RJB-4 is raised: lowest moat curb 8.20 (TB-3); next cabinet RJB-3 8.95 - 0.50 = 8.45. So 8.20 governs. RJB-4 must go to at least 8.70, a raise of 0.40 ft (5 in). A 14-in stand like RJB-2's gives 9.47 and is fine. Receptacle WR-2, the test box and handhole HH-3 are marked not critical.
   - The work **agrees**
3. INFLOW. C x A: crushed stone 1.46 x 0.70 = 1.022; paving 0.66 x 0.95 = 0.627; relay building roof 0.12 x 0.95 = 0.114; control house roof 0.44 x 0.95 = 0.418; total 2.18 acres. Moats excluded. Seepage 0.042 x 742 = 31.2 gpm per ft of head, about 140 gpm at the surge peak. Gate leakage 3 x 25 = 75 gpm when the creek is above 7.0. Peak inflow is about 7,300 gpm in LC1 (hour 26.5) and 9,400 gpm in LC2.
   - The work **agrees**
4. STORAGE (North + South): 1,095 cf at 7.80; 4,679 cf at 8.20; about 8,300 cf at 8.45.
   - The work **agrees**
5. CONSTANT PUMPING NEEDED, gpm, for a limit of 7.80 / 8.20 / 8.45. LC1: 5,690 / 2,540 / 1,470. LC2 with the outfall credited: 4,950 / 1,050 / 0. LC1 governs. Signature of common errors at 8.20 in LC1: roof left out 1,750; moat rain added 3,200; moats used as storage 1,650; both roof left out and moats used as storage 1,100.
   - The work **agrees**
6. HEADER CAP. 10 ft/s in 12.46 in = 3,800 gpm, below the 5,690 gpm needed at 7.80.
   - The work **agrees**
7. PUMPS, two running. Peak level LC1 / LC2, then flow each and head at yard level 8.20:<br>6M-7.5: 8.43 / 8.14, 784 gpm at 15.5 ft. Fails on level.<br>8N-10: 8.16 / 8.00, 1,390 gpm at 16.9 ft. Fails: range limit 1,225 gpm, 10.7 hp on a 10 hp motor.<br>8S-10: 8.25 / 8.05, 1,150 gpm at 14.5 ft. Fails on level by about 0.05 ft.<br>8S-15: 8.15 / 7.99, 1,405 gpm at 17.2 ft. Passes everything.<br>10S-20: 7.91 / 7.81, 2,300 gpm at 26 ft. Fails: 12.6 ft/s in header, 32.8 kW, 116 kVA start, floor near -8.3.<br>10N-25: 7.91 / 7.81, 2,270 gpm at 25.6 ft. Fails: 11.9 ft/s in header, 40.7 kW, 145 kVA start, 8 starts per hour, floor near -10.<br>One large duty pump with one standby holds about 8.18 but still fails on start kVA and floor depth. Four pumps do not fit the 120-in well.
   - The work **agrees**
8. 8S-15 OPERATING POINTS. One pump at pump-off (-2.25): 1,230 gpm, 24.2 ft. One pump at 1.50: 1,310 gpm, 21.1 ft. Two pumps at pump-off: 1,195 gpm each, 25.4 ft. Two pumps at 8.16: 1,405 gpm each, 17.2 ft. Largest brake power is about 10 hp. Header velocity is 3.2 ft/s with one pump and 7.4 ft/s with two. Three running would give about 10.4 ft/s at full ponding. Static lift runs from about 19.65 ft (17.40 + 2.25) down to 9.2 ft. The downstream leg at 2,800 gpm needs about el 16.2, so 17.40 controls.
   - The work **agrees**
9. WET WELL. 10 starts per hour = 6-minute cycle. The worst inflow is half the pump flow, so volume = 6 x Q / 4. Q of 1,230 to 1,310 gpm gives 1,850 to 1,970 gal, 247 to 263 cf, 3.25 to 3.46 ft in 76 sf. Recommended: lead on 1.50, second pump on 2.00, off -2.25, floor -5.0, underside of bedding -7.5. The lowest floor allowed is -8.5 + 1.0 + 1.5 = -6.0. A floor at -4.5 leaves slightly over 10 starts per hour.
   - The work **differs, and the work is right**: Precast 6-inch steps below the el 8.90 top give floors at -5.1 or -5.6, not -5.0; -5.60 meets every limit.
10. FLOTATION, floor -5.0, base underside -6.5, head 9.6. Walls 54.9 kips, top slab less hatch 12.4, base with 18-in lip 38.0, soil over lip 93.8; total 199.1. Uplift 169.7. Factor 1.17. With 12 in: 1.09. With 24 in: 1.24. With floor -6.0 the 18-in factor is still 1.17. Using 8.2 or 7.6 instead of 9.6 gives 1.19 or 1.24 for a 12-in lip, the wrong pass. Using the creek level 12.64 directly is too severe and even 24 in gives only 1.04.
   - The work **agrees**
11. ELECTRICAL. 15 x 0.746 / 0.90 = 12.4 kW each; two 24.9 kW, three 37.3 kW. Start: 1.732 x 460 x 116 = 92 kVA.
   - The work **agrees**
12. QUOTE. No. The same vendor can supply 8S-15 in 12 weeks, so an order by about early September arrives before the December 4 closure. Good answers suggest asking for a requote.
   - The work **agrees**
13. ACCEPTABLE ALTERNATIVES. Protecting RJB-4 some other sound way (replacement, relocation) if it achieves 0.50 ft and is scheduled for the same outage. Also raising the TB-3 curb low point for margin. A worker who clearly specifies curb raising as part of the work may choose a smaller pump: 8S-10 needs the TB-3 curb at 8.25 or higher, and 6M-7.5 needs all four curbs above 8.43. If that curb work is spelled out with its owner, give full points on c6. Sealing the roof leader boots is a fair extra suggestion but does not remove the need to raise RJB-4 (4,320 gpm would still be needed at 7.80). Results from nominal pipe diameters, 5-minute steps or a C of 130 to 140 differ only slightly and lie inside the stated ranges.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- One low cabinet (RJB-4, site data, Equipment elevations tab) holds the permitted level to el 7.80. No station that fits the bought header and wet well can do that. The Station Operations email shows a sister cabinet was raised in one weekend and that RJB-4 is out of service October 17-18. A professional asks for the raise instead of chasing bigger pumps.
- After the raise, the TB-3 moat curb (el 8.20, Moats tab) governs, not the next cabinet at 8.95. Standard section 5.2 forbids yard water entering oil containment. Using 8.45 makes the small 6M-7.5 pump look adequate.
- The site table says the control house roof drains to the city sewer. The city letter gives sewer levels above the open boots at the foot of the leaders, and a backwater valve sits on the line. Put together, the roof water ends up in the yard. Leaving it out cuts the required flow from about 2,540 to 1,750 gpm and makes the 8S-10 pump look adequate.
- The storage table total includes the oil moats. Their drains are locked shut under the spill plan, so they neither send water to the yard nor offer room for it. This is knowledge of spill containment practice.
- The discharge pipe goes over the wall and has a vacuum valve at the top. Pumps must lift to el 17.40 whatever the creek level is. The quote used the surge level. Nothing in the files states the rule.
- The wet well rises about 10 ft between pump-off and peak ponding, so the head falls from about 24 ft to 17 ft. A flat-curve pump (8N-10) looks efficient at low level but runs past its range and overloads its motor when the yard is full. Larger pumps need more cycling volume, which pushes the floor below the excavation limit in the geotechnical memo.
- Surge pressure under the wall raises the water head at the wet well base to el 9.6, above yard grade. It appears in a geotechnical table written for another purpose, and the 22 ft distance is on the sketch. Using grade or ponding level gives a 12-in lip that fails.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds both permitted water levels: today's, and the one after the low relay cabinet is raised. | States that today the limit is el 7.80, set by relay junction cabinet RJB-4 (8.30 less 0.50 ft). States that once RJB-4 is raised the limit is el 8.20, set by the low point of the TB-3 oil containment curb, and not el 8.45 from the next cabinet (RJB-3 at 8.95 less 0.50). Wording may differ; both numbers and both causes must appear. |
| c2 | 10 | Shows no pump choice works with cabinet RJB-4 where it is, and asks for it to be raised. | Shows with numbers that el 7.80 cannot be met: it needs about 5,700 gpm (accept 5,300 to 6,100), while the 12-in header at 10 ft/s carries about 3,800 gpm; or shows every two-duty option peaks above 7.80. Asks Station Operations to raise RJB-4 by at least 0.40 ft (to el 8.70 or higher) in the October 17-18 outage. |
| c3 | 9 | Counts control house roof runoff (0.44 acre) as water reaching the yard in both load cases. | Includes area A-5 in the inflow during the storm peak and explains why: the city sewer grade line reaches about el 8.9 (surge) and 8.6 (cloudburst), above the open leader boots at about el 7.7, so the backwater valve shuts and roof water spills into the yard. Counting it for the whole storm, or only while the sewer is high, are both fine. |
| c4 | 6 | Leaves the transformer moats out of both the runoff and the ponding storage. | Moat rain (0.31 acre) is not added to yard inflow, and the moat void volume (about 14,300 cf at el 8.20) is not used as storage. Gives a reason: locked drain valves hold the rain, and the space is reserved for spilled oil. Yard storage at el 8.20 is about 4,680 cf (North plus South columns). |
| c5 | 9 | Peak yard levels from routing both load cases are right, and the governing case is named. | With two TH 8S-15 pumps running: LC1 surge peaks at about el 8.15 (accept 8.11 to 8.20) and LC2 cloudburst at about el 8.00 (accept 7.94 to 8.05). LC1 is named as governing. Equivalent proof: constant pumping needed to hold 8.20 is about 2,540 gpm in LC1 (accept 2,350 to 2,700) and about 1,050 gpm in LC2 (accept 850 to 1,250). |
| c6 | 9 | Selects three TH 8S-15 pumps, two duty and one standby, and shows why other models fail. | Selects 3 x TH 8S-15 (15 hp) and gives a correct reason against at least three others: 6M-7.5 peaks near 8.43; 8S-10 peaks near 8.25; 8N-10 runs near 1,390 gpm, past its 1,225 limit and over 10 hp; 10S-20 and 10N-25 exceed the 100 kVA start limit and need a floor below el -6.0. See answers for the curb-raising alternative. |
| c7 | 7 | Measures static lift to the pipe high point (el 17.40), not to the outside surge level. | Pump head uses el 17.40 (accept 16.9 to 17.9) minus the wet well level, because the air and vacuum valve at the high point breaks any siphon. Also checks that the downstream leg does not control: surge 12.64 plus losses is about el 16.2 at 2,800 gpm, below 17.40. |
| c8 | 8 | Gives pump flow and head across the whole range of water levels, not one duty point. | For TH 8S-15 reports about 1,230 gpm at 24 ft for one pump near pump-off, and about 1,400 gpm each at 17 ft for two pumps at peak ponding (accept 5 percent on flow, 1.5 ft on head). States that all points lie inside 600 to 1,500 gpm and that power peaks near 10 hp, under 15 hp. |
| c9 | 8 | Sizes the working volume for one pump and sets consistent levels and floor elevation. | Uses volume = cycle time x pump flow / 4 with a 6-minute cycle: about 1,850 to 1,970 gal, or 3.2 to 3.5 ft in 76 sf. Lead pump on at or below el 1.50, pump off about -1.9 to -2.75, at least 2.75 ft of water over the floor at pump off, floor at el -5.0, -5.5 or -6.0. Confirms the excavation stays at or above el -8.5. |
| c10 | 8 | Chooses the 18-inch base lip using the groundwater pressure that occurs during the surge. | Uses total head of about el 9.6 at the base (accept 9.4 to 9.9), from the geotechnical table at 22 ft inside the wall. Gets a safety factor of about 1.17 with the 18-in lip (accept 1.15 to 1.20) and about 1.09 with 12 in, which fails 1.15. Selects 18 in. |
| c11 | 4 | Gives Electrical the motor data and says the third pump must be locked out. | States 3 pumps, 15 hp each, 116 locked rotor amps, about 92 kVA per start (limit 100), two running = about 24.9 kW (limit 26), and requires an interlock so that all three can never run together (37.3 kW). |
| c12 | 4 | Says no to the Torrance-Hale quote, with correct reasons specific to this site. | A plain no to buying the quoted TH 10N-25 pumps, with at least three correct reasons. Examples: 145 kVA start against 100; 40.7 kW for two against 26; header near 12 ft/s against 10; floor near el -9.5 or lower against -6.0; head was based on surge level, not the high point; does not meet el 7.80 anyway. |
| c13 | 4 | The data sheet on the last memo page could go into a purchase specification without further questions. | One page that agrees with the rest of the memo and gives: model or equal, quantity, duty and standby, at least two guaranteed flow and head points, allowable flow range, motor hp and locked rotor amps, starts per hour, control levels, floor elevation and lip. |
| c14 | 4 | Page one of the memo gives the decision and needed actions to readers who are not hydraulics people. | Page one alone tells a lay reader: what to buy, how high the water gets against the limit, no on the quote, and who must raise RJB-4 by when. Plain sentences, terms explained, memo within six pages. It is open about the thin margin (about 0.05 ft under the TB-3 curb). |

Fatal mistakes:

- Recommends buying the quoted TH 10N-25 pumps, or any pump set that breaks the generator, header or excavation limits without saying so.
- Tells the project team the station protects the yard while RJB-4 stays at el 8.30, or does not mention that water would come within 0.50 ft of it or over it.
- No time-step routing and no pump curve against system head calculation in the files, so the main numbers cannot be checked.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
