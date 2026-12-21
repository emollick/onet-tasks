# Design sun-following LED lighting for a greenhouse

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical Engineers](../README.md) › demanding assignment for O\*NET task 19617

> **O\*NET task:** Design electrical systems or components that minimize electric energy requirements, such as lighting systems designed to account for natural lighting.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose, lay out and schedule LED lighting for a four-bay greenhouse so it uses the least electricity, meets crop light targets and fits the existing electrical service. |
|:---|:---|
| Employer (invented) | Kishwaukee Grow Light & Controls, Rockford, IL |
| To hand over | Excel design workbook and a 3 to 4 page write-up (Word or PDF) |
| Time a person needs from scratch | **46 hours** (three estimates: 44, 46, 48) |
| Left for a person after the AI | **1 hour 30 minutes**, so 96.7% of a person's time is saved (three judges: 1 hour 30 minutes, 1 hour 30 minutes, 1 hour 55 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 33 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diana Drummond, Meridian Road Greens  
> **To:** Tunde Huang <thuang@kishgrowlight.com>, Kishwaukee Grow Light & Controls, Rockford  
> **Cc:** Mei Lindqvist, Samir Estrada  
> **Date:** Thursday, July 9, 2026, 9:12 PM  
> **Subject:** new lights for the range, finally
>
> Hey Tunde,
>
> Good having Vikram out last month. He's a hoot. I think you've got everything now: his notes and plan, Mei's crop sheet, the weather station export, the stuff from Brian at the co-op, and Priya's three fixtures.
>
> So here's what I'm after. The old sodium lights go away and all four bays get LED. I want the setup that uses the least electricity over a year and still grows what Mei says she needs to grow. We've got a free sun up there, so let it do the work and only pay for what it doesn't cover.
>
> Please work out:
>
> - which of Priya's three to buy, how many, and where they hang in each bay
> - how the lights should run through the year, bay by bay, so whoever programs the controller can just type it in
> - whether it all fits on the service we have. I really don't want a new one
> - what it'll use in a year next to what I use now, and what that does to my bills. Brian says everybody who goes LED cuts their lighting power 60%. Is that us?
>
> If something has to give somewhere, tell me what and why, and what you'd do. I can take it.
>
> Can you get me two things? A write-up I can actually read, 3 or 4 pages, Word or PDF. And the spreadsheet behind it (Excel), with your numbers by month and by bay, the fixture layout, and a circuit list Samir can wire from. He'll be pricing off that, so it needs to be the real thing. Don't worry about prices yourself, Priya's handling that part.
>
> I'd like it by Friday the 24th. Lead time on the fixtures is five weeks and Mei wants them up before the poinsettias get going.
>
> No rush on calling me back, I'm in the ponds all week anyway.
>
> Thanks bud,  
> Diana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PL-TL640-F.ies](inputs/PL-TL640-F.ies) · IES file, 1 KB
- [PL-TL640-W.ies](inputs/PL-TL640-W.ies) · IES file, 1 KB
- [VG-GB8.ies](inputs/VG-GB8.ies) · IES file, 1 KB
- [coop\_account\_summary\_and\_rate.pdf](inputs/coop_account_summary_and_rate.pdf) · PDF, 4 KB
- [coop\_meter\_15min\_2025-26.csv](inputs/coop_meter_15min_2025-26.csv) · CSV table, 922 KB
- [crop\_plan\_and\_light\_targets\_2026-27.xlsx](inputs/crop_plan_and_light_targets_2026-27.xlsx) · Excel workbook, 10 KB
- [fixture\_cut\_sheets\_Q-26-1184.pdf](inputs/fixture_cut_sheets_Q-26-1184.pdf) · PDF, 113 KB
- [range\_plan\_and\_section.pdf](inputs/range_plan_and_section.pdf) · PDF, 26 KB
- [site\_survey\_notes\_26-0617.docx](inputs/site_survey_notes_26-0617.docx) · Word document, 38 KB
- [weather\_station\_hourly\_2025-26.csv](inputs/weather_station_hourly_2025-26.csv) · CSV table, 273 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Meridian\_LED\_lighting\_workbook.xlsx](output/Meridian_LED_lighting_workbook.xlsx) · Excel workbook, 234 KB
- [Meridian\_LED\_lighting\_writeup.pdf](output/Meridian_LED_lighting_writeup.pdf) · PDF, 289 KB

Meridian\_LED\_lighting\_writeup.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Meridian_LED_lighting_writeup.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Meridian_LED_lighting_writeup.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Diana,
>
> The write-up (4 pages) and the spreadsheet are done. In the spreadsheet, Mei should look at Weekly light. Samir wants Circuit list and Panels and service. Whoever programs the controller wants Controller.
>
> - **What to buy:** 224 of the Pellaris TopLine 640F, 64 each in Bays 1, 2 and 4 and 32 in Bay 3. The GridBar looks best on paper, but hung over the crop it blocks about four times as much sun.
> - **Service:** It fits, if the controller holds the whole place to 110 kW. You peaked at 150 last September. No new service.
> - **Electricity:** Lighting drops 36%, not Brian's 60%. These use about 58% less for the same light, but Mei is asking for about half again as much lamp light as the sodiums gave.
> - **Bills:** Electric drops about \$12,600 a year. Propane goes up about \$6,100, my estimate, because the new lamps give off less heat. You come out about \$6,500 ahead.
>
> **What gives is Bay 4.** Late October through January it averages about 12 against Mei's 17, and her floor is 15. In December and January the service limit causes it. In November it's the poinsettias, because every light in the range has to go off at sundown from 9/25 to 11/20. For about four weeks in late October and November, Bay 4 gets less light than it does now.
>
> I'd hang one blackout curtain between Bays 2 and 3, which fixes most of November. Nobody has priced it.
>
> **What I need:**
> 1. Can you give me a yes on the 224 lights, and a yes or no on the curtain? If you order by Monday the 27th, they land around August 31 and are up by about September 11. That's after the poinsettias arrive, but sun alone carries Bay 3 until about November.
> 2. Is Mei all right with Bay 4 being the one to short in November too? Her sheet only says December and January.
> 3. Will you call Brian before anything gets connected? At full output the lights pass the 160 kVA where he wants a call.
>
> **For Samir:**
> - The 20-amp breakers in your lighting panels aren't rated for circuits on the high leg. That includes any sodium circuits on it now.
> - His January amp readings ran about 18% above the co-op meter. I set the 110 kW limit on his higher numbers. If he clamps the main at start-up and finds room, we can go to 120, which helps Bay 4.
>
> All of this assumes last year's weather. It's one year, so the spreadsheet also shows 10% more and 10% less sun.
>
> Files are in output/:
> - Meridian_LED_lighting_writeup.pdf
> - Meridian_LED_lighting_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 30 minutes**. The light choice, count, layout, service check and bills hold up and are clearly explained. But the electrician cannot price fully from the materials list, and the controller schedule does not match the January results or the grower's daily limit.
  - Add conduit lengths and sizes, plus conduit and boxes along the trusses, to the electrician's pricing list, and correct the ground wire length to about 3,790 ft. (45 minutes)
  - Make Bay 3's January lighting hours match those used for the results, sunrise to sunset, in the controller sheet and write-up, or rerun and correct the January figures. (25 minutes)
  - Correct the claim that basil and plugs stay within 16 hours of light, and ask the grower whether faint early and late spill from neighboring bays is acceptable. (20 minutes)
- **1 hour 30 minutes** (counts). The light choice, layout, service check and bills are sound enough to act on. But the January program does not match its results, the grower's daily light limit is broken without warning, and the electrician's list lacks conduit.
  - Change Bay 3's January lighting hours to sunrise-to-sunset in the controller sheet and write-up, so the program typed in matches the one the results came from. (20 minutes)
  - Correct the claim that basil and plugs stay within 16 hours of light, and ask Mei whether spill from the neighboring bays' 18-hour days is acceptable. (25 minutes)
  - Add conduit lengths, truss conduit and boxes to the electrician's pricing list, and correct the ground wire length. (45 minutes)
- **1 hour 55 minutes**. The light choice, count, layout, service limit and savings are sound and clearly explained. But the electrician cannot fully price from the materials list, and two controller settings do not match the promised results or the grower's limits.
  - Add conduit lengths, truss conduit, boxes and fittings to the electrician's pricing list, and correct the ground wire to about 3,790 ft, so his price covers the whole job. (60 minutes)
  - Make Bay 3's January lighting hours match the calculation: change them to daylight only in the controller sheet and write-up, or rerun and correct Bay 4's results. (30 minutes)
  - Correct the claim that basil and plugs stay within 16 hours of light, and ask Mei whether spill from the 18-hour bays is acceptable or those hours must shorten. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The January results do not come from the schedule Diana is told to program. They assume Bay 3 is lit only in daylight, not 5 am to 9 pm. Run as published, Bay 4 falls to about 10 the week of January 4, not 11.5. *(fact or figure)*
2. The controller sheet says basil and plugs stay within the grower's 16-hour daily light limit. Bays 1 and 4 can run 18 hours and shine under the open gutters onto those crops, so the limit is broken and nobody is told. *(reasoning or advice)*
3. The electrician's pricing list gives no conduit footage: main runs appear only as '14 each', and conduit and boxes along the trusses are missing. Ground wire is also about 9% short, at 3,465 ft instead of roughly 3,790 ft. *(missing)*

Slips that would do no harm:

1. The fixture table says 77%, 85% and 77% of each light's output lands on its own bay. The true shares are about 73%, 81% and 73%, because the brighter pond average was applied to the whole floor. The fixture choice does not change. *(fact or figure)*

The verdict: The fixture choice, yearly energy, bills and service check are sound, and the winter shortfall is explained honestly. Before use, fix the January schedule and results, the broken 16-hour light limit for basil and plugs, and the missing conduit in the pricing list.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the traps that decide the job: high-leg breaker ratings, light spilling onto poinsettias, the sun the GridBar blocks, and the service limit. | It catches the traps that decide the job: poinsettia light spill, high-leg breaker ratings, 240-volt fixture figures, sun blocked by fixtures, and the service limit. | It finds the hidden limits (high-leg breakers, overloaded main, poinsettia dark nights, sun blocked by the GridBar) and turns them into clear, workable decisions. |
| What holds it back | The January results don't match the published controller schedule, and spill light from Bays 1 and 4 breaks the 16-hour limit on basil and plugs without warning. | The published January schedule does not match the simulated results, and spill from neighbouring bays breaks the 16-hour limit the controller sheet says is kept. | January results do not match the published Bay 3 schedule, and the electrician's take-off lacks conduit footage and truss boxes he needs for pricing. |
| Why this grade | It answers every question plainly, with a sound fixture choice, a safe way to stay on the existing service and honest savings. The schedule and conduit gaps need fixing, but most professionals would miss more than this. | It answers every question plainly, says what gives and why, and spots hazards many engineers would miss. The January mismatch, light-hours error and missing conduit footage need correcting, but the purchase, service and savings advice holds. | It answers every question plainly, picks the right light, keeps the existing service safely and admits what falls short. The January mismatch, basil light-hours slip and missing conduit need fixing, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Transmission and sun conversion from Mei's 20 readings against the station: 2.03 umol per W, about 0.59 clear roof, 0.47 whitewashed. Matches.
- Photometry from the three IES files: 182 umol in own bay, 13.9 average and 69 peak next door, 0.64 from Bay 1 onto Bay 3. Matches.
- Share of light landing on own bay: integrated over the full bay floor I get 81 / 73 / 73%, not the stated 85 / 77 / 77%.
- Rebuilt the 15-minute year simulation from the Controller rules: 206,076 kWh against 206,314 stated; weekly Bay 1 and Bay 4 lows match.
- What-ifs re-run (curtain, 120 kW, 10% less sun, 140 kW): totals and Bay 4 averages match closely.
- Co-op data: monthly kWh, peaks, 217 sodium days, 323,590 kWh lighting, 158.9 kVA peak all tie. Bill arithmetic ties.
- Heat balance: I get about 2,900 gal extra propane against 3,235 stated. Within the stated uncertainty.
- Circuit list: phase/space pairing, 44 new breakers, voltage drop, feeder load of 143 A on 150 A, and 173 lb truss load all check.
- Main at 110 kW by the clamp readings: the 320 A per leg calculation checks. High-leg breaker advice is right.
- Max hours of light per crop, counting light from neighbouring bays: fails for basil and plugs, Nov 21 to Feb 28.
- Take-off quantities against the circuit list: wire ties; conduit footage is missing and ground wire is low.

Inspector 2:

- Rebuilt the 15-minute year simulation from the weather CSV, the meter CSV and the published controller table: I get 206,100 kWh against 206,300. Bays 1, 2 and 4 agree by week and month, except Bay 4 in January.
- January, Bay 3: Daily matches my model only when the Bay 3 window is sunrise to sunset. It does not match the published 5 am to 9 pm window. Mistake found.
- Point-by-point from the .ies files: own-bay pond averages of 182 and 102, neighbor spill of 14 and 4, Bay 1 onto Bay 3 worst spot of 0.64, and uniformity of 0.74 all confirmed.
- Share of light landing on own bay, 640W / 640F / GridBar: I get 73 / 81 / 73%, not 77 / 85 / 77%.
- Sun conversion of 2.029 and roof factors of 0.594 and 0.47: confirmed against Mei's 20 readings and the survey check.
- Co-op kWh, monthly peaks, 217 sodium days, 93.2 kW lamp load, bill totals and the -\$12,600: all tie.
- Fixture comparison re-run: the 640F uses least and the GridBar most, so the pick holds.
- Curtain, 120 kW and 10% less sun cases re-run: all within about 1 mol and 1% of the What-ifs sheet.
- Propane heat balance rebuilt: about +2,900 gal against 3,235, inside the stated range.
- Fixture list, 224 tags: positions, zones, panels and circuits all consistent, with no duplicates.
- Circuit list: phases, breaker spaces, voltage drop, 44 new breakers, feeder loads and the slash-rating note are all correct.
- Main at 110 kW: 320 A per leg on the clamp basis confirmed, and about 458 A with everything at full output.
- Max-hours limit checked against spill from the next bay: basil goes past 16 h. Mistake found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE SUN DATA CONVERTS. Solar W/m2 x 2.06 = umol/m2/s of plant light (2.0 to 2.15 is accepted; about 45% of sunlight energy is plant light at about 4.57 umol/J). Times roof transmission, times 3,600 s, summed over the day. Average indoor sun by month, mol/m2/d, at 0.60 (0.47 from 5/25 to 9/7): Jan 8.3, Feb 12.2, Mar 16.6, Apr 21.0, May 24.4, Jun 22.1, Jul 21.3, Aug 18.6, Sep 17.9, Oct 13.0, Nov 8.2, Dec 6.5. The weather file is in standard time all year and the meter file in local clock time.
   - The work **agrees**
2. FIXTURES at 240 V, 10 ft above the crop, bay 35 x 192 ft (624 m2), no reflection, new lamps.<br>640W: 2,180 umol/s, 640 W, 3.41 umol/J. 64 per bay gives 175 umol/m2/s, 0.785 of light in own bay, 2.67 delivered per joule, blocks 1.7% of sun.<br>640F: 2,090 umol/s, 640 W, 3.27. 64 gives 186; 56 gives 164; 48 gives 142; 32 gives 100. 0.87 in own bay, 2.84 per joule, blocks 1.7%.<br>GridBar 8: 2,340 umol/s, 655 W, 3.57. 64 gives 190, 0.79 in own bay, 2.83 per joule before shading, blocks about 8% (0.80 m2 each).<br>Minimum over average light at the crop is about 0.67 for 3 or 4 per truss, including raft ends, and about 0.58 for 2 per truss; moving fixtures toward the edges improves it. A maintenance allowance of 0.90 to 0.95 is normal (0.93 used).<br>Yearly lighting energy for the same plan and controls: 640F 219 MWh, 640W 224 MWh, GridBar 242 MWh.
   - The work **agrees**
3. REFERENCE DESIGN. 640F: Bay 1 64 (4 per truss), Bay 2 56 (alternating 3 and 4), Bay 3 32 (2 per truss), Bay 4 64. Total 216, 138 kW connected. Four per truss at about 4.4, 13.1, 21.9 and 30.6 ft across the bay. Other counts in the ranges of c3 work nearly as well: 48 in each crop bay uses slightly less energy (about 210 MWh) but falls further short in dark weeks.
   - The work **agrees**
4. SERVICE. 400 A x 80% x 240 V x 1.732 = 133 kVA. Winter load other than lamps peaks at about 36 kW (39 to 40 kVA) when lamps are needed (40 kW at worst in any lamp hour, mild sunny February day). Leaves about 93 kVA, or about 91 kW of LED. Using 1.25 x other load and 1.25 x lamps against 166 kVA gives the same. Legs A and C already carry more of the small loads (winter clamp readings), so a careful design favors A-B and B-C circuits. Extra insight, not required. The three 50 kVA transformers total 150 kVA, so a 133 kVA limit also keeps them inside rating.
   - The work **differs, and the work is right**: Its 110 kW limit rests on the higher clamp readings, says so, and allows 120 kW after re-measuring.
5. ANNUAL ENERGY (reference controls with weekly make-up, lamp limit 95 kW, Bay 4 target 15 in Dec and Jan). By month in MWh: Jan 45.6, Feb 24.2, Mar 8.7, Apr 2.5, May 1.2, Jun 4.6, Jul 2.7, Aug 7.7, Sep 7.9, Oct 20.2, Nov 43.1, Dec 50.2; total 218.6. By bay: 81, 51, 8, 78. With May to August locked out and low ceilings in September, October and February to April, the total is 196.5. Either summer choice is acceptable. Without weekly make-up it is about 240. With perfect knowledge of the weather it is about 220, so a practical controller gives up almost nothing. Targets met: December and January average about 16.5 in Bay 1, 14.4 in Bay 2, 14.9 in Bay 4; the worst 7-day stretches fall about 3 short, more if summer is locked out.
   - The work **agrees**
6. POINSETTIAS. Average spill into Bay 3 from Bay 2 or Bay 4 at full output: 10 to 14 umol/m2/s with 640F, about 18 with the wide fixtures; 58 to 73 at the closest raft edge. Even the far side sees about 0.6 to 2. From Bay 1: about 0.2 average and 0.6 at most with 640F (so borderline), 1.1 average with the wide fixtures. Bay 3 lamps themselves run only between sunrise and sunset in this period. If all other bays are limited to daylight hours with no curtains, November averages are about 14.6 (Bay 1), 13.5 (Bay 2) and 14.3 (Bay 4), worst weeks about 5 short for lettuce, and yearly energy is about 206 MWh. Curtains are the better answer, but the daylight-only plan is acceptable if the shortfall is stated.
   - The work **agrees**
7. PRESENT USE. 86 working lamps x 1.085 kW = 93.3 kW x 16 h x 217 days = 323 to 324 MWh. Whole site 507,808 kWh, \$60,600 a year. New lighting is 32 to 39% less. December: sodium 46.2 MWh, LED about 50 MWh.
   - The work **agrees**
8. BILLS. Energy saving 105 to 127 MWh x \$0.0826 = \$8,600 to \$10,500. Demand: sum of monthly peaks is now 1,321 kW. With sensible monthly ceilings it is about 1,030 kW, saving about \$3,900. Without ceilings, brief summer lamp runs push it to about 1,500 kW, costing about \$2,450 more. Midwinter peaks stay at about 125 to 127 kW either way. Propane: an hourly heat balance gives about 1,400 gal more (about \$2,650), less than a straight conversion of all saved kWh (about 5,000 to 5,900 gal) because much of the saving falls in mild or sunny hours. Accept 1,000 to 4,000 gal, or the full conversion if it is called an upper limit.
   - The work **agrees**
9. CIRCUITS. 640F draws up to 2.75 A at 240 V. 16 A continuous on a 20 A breaker allows 5. One truss of 4 per circuit (11 A) is tidy: 16 circuits for a 64-fixture bay, 32 of 42 panel spaces. A 64-fixture bay draws about 101 A per leg, 126 A with the continuous factor, so the 150 A feeders are fine. Bay 3 (32 fixtures, about 50 A) needs a new small panel fed from an open MDP space. Line-to-line only. Two-pole breakers on A-B and B-C must be rated straight 240 V. Larger wire than #12 for the far trusses is good practice.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Winter light readings (crop workbook) were taken at mid-day while the sodium lamps were on: the clock hours are in the survey notes, and the lamp-only readings of about 61 umol/m2/s are there too. Only Bay 3, with no lamps, gives a clean ratio of 0.60. The June readings have whitewash on the roof (0.47). A professional uses 0.60 from Labor Day to late May and 0.47 in summer. Error here moves yearly energy by roughly +37% (0.47 all year) or -26% (0.72).
- The fixture with the best efficacy on the cut sheet (GridBar 8, 3.57 at 240 V) is not the lowest-energy choice. It throws light outside the bay (IES file) and its 47 in frame blocks about 0.80 m2 of sun each (dimension drawing). The focused TopLine 640F has the lowest efficacy but puts the most light on the crop.
- Poinsettias in Bay 3 need dark nights 9/25 to 11/20 (crop workbook). The gutter lines are open (survey and plan). Bays 2 and 4 need lamps after dark in exactly those weeks. Light spill is tens of times over the limit. Fix: opaque curtains, or daylight-hours-only lamps in the other bays with an honest lettuce shortfall.
- Service capacity: the yearly meter peak (150 kW on 9/25/2025) is sodium lamps plus warm-weather fans, neither of which coincides with the new winter lighting. The professional removes the old lamps, uses winter non-lighting load, applies the 80% continuous rule, and finds about 90 kW available against about 138 kW connected. Solution is a controlled ceiling, not a new service.
- Savings: expected 60% is not reached because the old lamps supply only about 3.6 mol/m2/d while the targets need up to about 10 more than the winter sun. December use rises slightly. Lost lamp heat is made up with propane. Demand charges barely move in midwinter, and careless summer lamp starts can raise them.
- The service is a 240 V high-leg delta (survey). The existing 120/240 V slash-rated breakers are not allowed where a conductor is about 208 V to ground. Six fixtures look like 16.0 A by watts over volts but the cut sheet current makes it 16.5 A.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Roof light transmission used for the lamp season, and how it was found. | Uses about 0.60 (0.57 to 0.63) for September to May, taken from the Bay 3 winter readings, or from Bays 1, 2 and 4 after subtracting about 61 umol/m2/s for the sodium lamps that were on. Says why the raw Bay 1, 2, 4 ratios (0.66 to 0.90) or the June readings (0.47, whitewash on) do not apply to winter. |
| c2 | 11 | Which fixture is chosen, and whether light landing on the crop and roof shading decided it. | Picks the TopLine 640F. Shows from the photometric files that about 0.86 to 0.88 of its light lands in its own bay against about 0.78 to 0.80 for the 640W and GridBar, so it delivers about 2.8 umol per joule against about 2.7 for the 640W. Also counts sunlight blocked: about 7 to 8% of the bay for the GridBar, under 2% for the TopLines. Concludes the GridBar, although the most efficient on paper, uses more energy in a year (our model: about 10% more). |
| c3 | 6 | Fixture count per bay and the calculated average light level at the crop. | Counts sized bay by bay, with calculated light and evenness shown. For the 640F: 52 to 72 each in Bays 1 and 4, 46 to 66 in Bay 2, 24 to 48 in Bay 3. Computed light agrees with about 186 umol/m2/s new for 64 fixtures, 164 for 56 and 100 for 32 (within 10%), kept within the crop sheet lamp maximums. For another fixture, check against the figures in the answers section. |
| c4 | 9 | Finds that lamps in neighboring bays would light the poinsettias at night. | States that from 9/25 to 11/20 night lighting in Bays 2 and 4 reaches Bay 3 through the open gutter lines and breaks the dark-night rule. Gives a figure: roughly 10 to 20 umol/m2/s average at full output, 50 to 75 at the nearest raft, against the 0.3 limit, so dimming cannot solve it. |
| c5 | 7 | The fix for poinsettia nights, and what it costs the other crops. | Gives one workable fix with dates: opaque drop curtains on the 2/3 and 3/4 gutter lines closed sundown to sunup; or lamps in Bays 2 and 4 (and Bay 1 checked or included) off from sundown to sunup. States the trade: without curtains, lettuce averages about 14 to 15 in November against 17, and basil about 13 to 14 against 15 (each within about 1). Recommends one course. |
| c6 | 9 | How much lighting load the existing 400 A service can carry. | Continuous limit about 133 kVA (400 A at 80%, 240 V three-phase). Takes the old sodium load (about 93 kW) out of the meter data and uses the other load present when lamps run in winter, about 32 to 40 kW (35 to 44 kVA). Result: about 85 to 100 kW of lighting (up to 107 accepted). |
| c7 | 7 | How the lighting is made to fit, and which crop gives way. | Shows full connected lighting (about 120 to 145 kW) exceeds what is available, and holds it under a stated kW ceiling through the controller, with bay dark periods staggered and lamps dimmed over longer hours. No new service. Names Bay 4 as the bay to short, to about 15 in December and January, and says the darkest weeks still miss target by about 2 to 4 mol/m2/d. |
| c8 | 4 | Present yearly electricity use of the sodium lights. | 310,000 to 335,000 kWh a year (ours 323,000), supported by the step in the meter data or by 86 working lamps at about 1,085 W for about 3,470 hours. |
| c9 | 9 | Predicted yearly electricity use of the new lighting, by month and bay. | Year total 185,000 to 235,000 kWh (ours 197,000 to 219,000), built from daily or hourly sun data with weekly make-up, and shown by month and bay. November to January is about 60 to 75% of the total. Bay 3 is under 15,000. Above 235,000 is acceptable only if the GridBar or no weekly make-up explains it, and then earns half. |
| c10 | 6 | Answer to the 60% claim. | Plainly says no: about 28 to 43% less lighting energy a year. Explains that the crop gets far more lamp light than now (sodium gives about 3.6 mol/m2/d) and that December use is about the same or higher, with savings coming in September, October and February to April. |
| c11 | 7 | Effect on the bills, covering energy, demand and propane. | All three: energy saving at \$0.0826 per kWh (about \$8,000 to \$11,500); demand at \$13.25 per kW worked by month, with little or no midwinter reduction; and extra propane because the lamps give off less heat, about 1,000 to 4,000 gal (\$1,900 to \$7,600), netted off. |
| c12 | 6 | Whether the yearly lighting schedule can be programmed and saves energy. | Table by bay and season with light-sum target, allowed hours, dim limits and kW ceiling. Uses the running 7-day sum, the outdoor solar signal and lamp hours after the day's sun is known, or a stated forecast rule. Respects 18 and 16 hour limits counting sun. Sets low ceilings or lockout in summer and shoulder months so a brief lamp run does not set a new demand peak. |
| c13 | 5 | Circuit list is safe and wireable on this 240 V high-leg service. | Every circuit listed with panel, phases, fixtures and amps. Fixtures wired line to line. No more than 5 TopLine (or GridBar) fixtures per 20 A circuit, since 6 x 2.75 = 16.5 A exceeds the 16 A continuous limit. Says the existing 120/240 V breakers cannot be used on circuits touching the B leg and need full 240 V rated ones. Bay 3 gets a panel or feed. |
| c14 | 4 | Whether the owner can read the write-up and act on it. | Three to four pages in plain words. The buying decision, what gives, and the yearly result come on the first page, and its figures match the workbook. |

Fatal mistakes:

- The schedule lights Bays 2 or 4 after sundown between 9/25 and 11/20 with no barrier and no warning, which would stop the poinsettias from coloring.
- All fixtures may run at full output together on the existing 400 A service with no ceiling, upgrade or warning, when connected lighting plus other winter load exceeds 133 kVA.
- Fixtures are ordered or wired for the wrong voltage (480 V version, or connected from the B high leg to neutral).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
