# Design the Bridge 14.62 scour repair

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Water/Wastewater Engineers](../README.md) › demanding assignment for O\*NET task 16341

> **O\*NET task:** Analyze storm water or floodplain drainage systems to control erosion, stabilize river banks, repair channel streams, or design bridges.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before these are put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - The train rule requires a reading before each train only once the creek is at the Watch mark, but nobody is assigned to find out when that happens. On a creek that floods within a day, a train could cross above the Stop level. *What could happen:* A train crew could be killed if the creek rises fast between checks, nobody is assigned to notice, and a train crosses a pier whose piles have been washed bare.
> - The drawings tell the contractor to cut the east bank beside Pier 2 at a 45-degree slope, about 9.6 ft high, in wet caving soil. Safety rules need a flatter slope or shoring, so the digging limit and quantity are also too small. *What could happen:* Workers laying cloth and rock at the foot of the cut could be buried when the too-steep, wet, sandy bank, dug as the drawings say, caves in.

| What was asked | Work out why a creek is undermining a railroad bridge pier, then choose, design and price the repair within a fixed budget. |
|:---|:---|
| Employer (invented) | Solomon & Smoky Hill Railroad, Salina, KS |
| To hand over | Word memo (four pages at most), Excel calculation and cost workbook, and 11x17 PDF drawing set |
| Time a person needs from scratch | **74 hours** (three estimates: 72, 74, 90) |
| Left for a person after the AI | **5 hours 10 minutes**, so 93% of a person's time is saved (three judges: 3 hours 50 minutes, 5 hours 10 minutes, 5 hours 27 minutes) |
| Mistakes that matter | **7**, and 4 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Friday, December 11
>
> Bridge 14.62 is yours as of today. I've been pulled onto the Kanopolis siding job through spring, and I'm writing this between two meetings, so sorry for the state of it.
>
> Swenson Creek has been digging at Pier 2 and the bend upstream is caving. The board approved \$480,000 for 2027 to deal with it, all in. They meet Thursday, January 14, and Julie Weber has to tell them what we're building and why. After that there's no money until 2029.
>
> Luis Cox wants to rock Pier 2 and the bend. His takeoff is in the price file and it comes in under the number. I never got as far as checking whether it's the right job. I ran the hydraulics and stopped there. No scour numbers yet except the 2022 memo.
>
> What I need from you by Monday, December 21:
>
> 1. A memo to Julie, Word, four pages at most. What we build in 2027, what we don't, what it costs, what we do about trains until it's built, and anything she or Rosa has to act on before the board meets. Julie ran the grain elevator before she came here. She is sharp, but she isn't an engineer.
>
> 2. A workbook, Excel, with the scour numbers, the rock sizing, quantities and the estimate. Live formulas. Nathan Thomas will check it line by line the week of the 21st.
>
> 3. Drawings, PDF, 11x17, for whatever you recommend. Plan, sections, elevations, rock limits, notes, quantities. Evelyn Delgado has to get a firm price from the contractor off them, and an outside firm will finish and seal them, so get them as far along as you can. Elevations in NAVD88.
>
> Everything I have is in the folder: the 1929 plans, my HEC-RAS output, Omar's survey and CAD base, his float tracks from the June flood, creek profiles, borings, this year's inspection, Nathan's limits for the pier, the 2022 memo, Rosa's email on access, and Evelyn's prices.
>
> I won't have signal most days, so don't wait on me. If you have to assume something, write it down and keep going.
>
> Chidi
>
> Chidi Diaz  
> Track and Structures  
> Solomon & Smoky Hill Railroad, Salina

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BR14-62\_inspection\_2026.pdf](inputs/BR14-62_inspection_2026.pdf) · PDF, 66 KB
- [BR14-62\_prices\_and\_rock.xlsx](inputs/BR14-62_prices_and_rock.xlsx) · Excel workbook, 12 KB
- [BR1462\_base.dxf](inputs/BR1462_base.dxf) · CAD drawing (DXF), 107 KB
- [BR\_14-62\_1929\_plans\_scan.pdf](inputs/BR_14-62_1929_plans_scan.pdf) · PDF, 1,024 KB
- [Geotech\_borings\_BR14-62\_Oct2026.pdf](inputs/Geotech_borings_BR14-62_Oct2026.pdf) · PDF, 60 KB
- [NThomas\_Pier2\_limits\_2026-11-24.pdf](inputs/NThomas_Pier2_limits_2026-11-24.pdf) · PDF, 3 KB
- [RE\_access\_BR14-62\_and\_Lockard\_Rd.eml](inputs/RE_access_BR14-62_and_Lockard_Rd.eml) · email, 2 KB
- [Scour\_memo\_BR14-62\_2022.docx](inputs/Scour_memo_BR14-62_2022.docx) · Word document, 37 KB
- [SwensonCk\_HECRAS\_output.xlsx](inputs/SwensonCk_HECRAS_output.xlsx) · Excel workbook, 46 KB
- [float\_tracks\_14Jun2026.csv](inputs/float_tracks_14Jun2026.csv) · CSV table, 2 KB
- [survey\_points\_Sept2026.csv](inputs/survey_points_Sept2026.csv) · CSV table, 8 KB
- [thalweg\_profiles\_2008-2026.csv](inputs/thalweg_profiles_2008-2026.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BR14-62\_drawings\_11x17.pdf](output/BR14-62_drawings_11x17.pdf) · PDF, 266 KB
- [BR14-62\_memo\_to\_J\_Weber.docx](output/BR14-62_memo_to_J_Weber.docx) · Word document, 160 KB
- [BR14-62\_proposed\_linework.dxf](output/BR14-62_proposed_linework.dxf) · CAD drawing (DXF), 116 KB
- [BR14-62\_scour\_rock\_estimate.xlsx](output/BR14-62_scour_rock_estimate.xlsx) · Excel workbook, 107 KB

BR14-62\_proposed\_linework.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BR14-62_proposed_linework.dxf, page 1" width="300"></a>

BR14-62\_drawings\_11x17.pdf (the first 1 of 8 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="BR14-62_drawings_11x17.pdf, page 1" width="420"></a>

BR14-62\_memo\_to\_J\_Weber.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="BR14-62_memo_to_J_Weber.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Chidi, the memo (three pages), workbook and eight drawing sheets are done. I also made a CAD file of the new linework for the outside firm.
>
> **Call the county now; this can't wait for the board.** The old Lockard Road concrete is holding the creek bed up at our bridge. Below it the bed is about 4.5 ft lower, and that drop was moving upstream until it hit the slab. Emily Rojas's crew plans to break the slab out the week of January 18. Rosa needs to say no to the free concrete by January 8 and also get the county to leave the slab in place. Saying no only sends it to the landfill.
>
> **Build in 2027: \$473,400 with 15% contingency, which leaves \$6,600**
> - **Pier 2:** 540 tons of durable 18 in. rock, set level with the creek bed. It needs no digging below the top of the footing, so no sheeting.
> - **Crossing:** a 1,820-ton rock ramp that replaces the slab at the same height.
> - **Not the bend:** it is about 90 ft from our embankment and moving 4.6 ft a year, so it can wait for 2029.
>
> **Luis's plan is the wrong job.** It comes to \$441,400, but nothing in it holds the creek bed, and the Hedberg rock won't last.
>
> **Scour at Pier 2**
>
> | 100-year flood, nothing built | Below Nathan's limit |
> |---|---|
> | Slab still in place | 4.9 ft |
> | Slab gone and the drop at the bridge | 9.6 ft |
>
> The 2022 memo is wrong on elevations, pile length, flow angle and which flood governs.
>
> **Trains:** stop at El 1274.5, which is 12 ft 2 in. below the bridge seat, until the pier rock is in. Julie can order that now, but Nathan has to agree the level.
>
> **Still open**
> - **Pier 1:** Nathan said to leave it out. The same math shows about 10 ft of bare pile there in a 100-year flood, and he allows 8 ft at Pier 2. If he wants work there, it isn't in this budget.
> - **Land and permits:** we need permanent easements from both owners at the crossing, and no permit has been started. Sanders's prices run out May 14.
> - **My assumptions:** 12 flagman days, \$2,000 for road repair, the rock quality limits, and the creek bed shape under the ramp, which rests on only a few survey shots. The full list is in the workbook.
> - **Flood rise from the ramp:** I only hand-checked it, at under 0.1 ft. The outside firm needs to run it in HEC-RAS.
>
> **Before you send:** add the sender's name to the memo. One note on the workbook's Scour tab says the 2022 footing was 1.25 ft too high; the calculated figure is 1.24. I couldn't rerun the workbook to fix that note or tidy its print layout. No results are affected.
>
> Files are in output/:
> - BR14-62_memo_to_J_Weber.docx
> - BR14-62_scour_rock_estimate.xlsx
> - BR14-62_drawings_11x17.pdf
> - BR14-62_proposed_linework.dxf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 50 minutes**. The recommendation is sound and the package is nearly complete. But the train rule has a safety gap, one bank cut is unsafe, the flood risk is understated, and missing pumping costs could break a very tight budget.
  - Price pumping to keep the deep ramp toe dry in wet sand, add it to the estimate and bid list, and update the memo's total and thin \$6,600 margin. (60 minutes)
  - Redraw the east bank cut beside Pier 2 at a safe flatter slope or with shoring, then correct the digging limit, quantity and cost. (75 minutes)
  - Name who checks the creek level and when, so someone knows it has reached the Watch mark before a train crosses; update the memo and workbook rule. (20 minutes)
  - Tell Julie in the memo that the pier's limit could be reached in a much commoner flood, between the 2-year and 5-year, as the workbook's worst case shows. (20 minutes)
  - Replace the dug sand specified for sealing the ramp rock with a graded gravel that will not wash out, and add its quantity and price. (30 minutes)
  - Settle the Pier 2 pumping depth: drawings ask for 5.5 feet below the bed, but the quoted method is good to about 5. Correct the workbook check too. (15 minutes)
  - Choose one way of measuring rock for payment, surveyed sections or truck tickets, and make both drawing notes agree before the contractor prices it. (10 minutes)
- **5 hours 10 minutes** (counts). The plan is sound, and it catches that the old concrete must stay. But the train rule has a safety gap, and the drawings leave out or misstate work that could use up the \$6,600 margin.
  - Name who watches the creek and how they learn it has reached the Watch mark, so no train crosses above the Stop level; correct memo and workbook. (30 minutes)
  - Get the contractor's price for pumping the deep toe trench at the crossing and the extra lowering at Pier 2, then update drawings, estimate, memo and budget margin. (1 hour 30 minutes)
  - Redraw the 45-degree cut in the caving bank beside Pier 2 with a flatter slope or shoring, and correct the digging limits, quantity and cost. (1 hour 30 minutes)
  - Replace the dug sand specified for sealing the ramp rock with graded gravel, and add its quantity, bid item and cost. (45 minutes)
  - Tell Julie in the memo that, once the wider footing is exposed, the pier's limit could be reached in a flood between the 2-year and 5-year size. (25 minutes)
  - Choose one way of measuring and paying for rock, and delete the conflicting note on the drawings before the contractor prices them. (15 minutes)
  - Loosen the one-inch height tolerance on the rock crest to something large stones can meet, on both sheets where it appears. (15 minutes)
- **5 hours 27 minutes**. The recommendation, scour numbers and layout are sound and well explained. But the train rule has a safety gap, one dig slope is unsafe, and missing pumping and gravel mean the contractor's price and tight budget cannot yet be trusted.
  - Add to the train rule who watches the creek and weather, and what triggers a check, so trains stop before fast-rising water passes the limit. (30 minutes)
  - Redraw the east bank dig at Pier 2 with a safe flatter slope or shoring, then correct the digging limit, quantities and cost. (1 hour 50 minutes)
  - Add pumping for the deep trench at the ramp's foot to the drawings, bid list and estimate, then recheck the \$480,000 budget and memo figures. (75 minutes)
  - Settle the Pier 2 water-lowering depth with the contractor, since the drawings ask for more than the quoted method covers, and correct the workbook check. (25 minutes)
  - Replace the dug sand specified to seal the ramp rock with a suitable graded gravel, and add its quantity and price. (40 minutes)
  - Correct the memo's odds of reaching the pier's limit, saying it could happen in a flood between the 2-year and 5-year size. (20 minutes)
  - Choose one way of measuring and paying for rock, and make the two conflicting drawing notes agree. (15 minutes)
  - Loosen the one-inch height tolerance on the rock crest to something large stones can meet, in each place it appears on the drawings. (10 minutes)
  - Put the sender's name on the memo where the placeholder stands. (2 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the pier's limit is reached in a flood with a 4% to 10% yearly chance. That ignores the wider footing once exposed. The workbook's own worst case puts it between the 2-year and 5-year floods, and the memo never says so. *(reasoning or advice)*
2. The train rule requires a reading before each train only once the creek is at the Watch mark, but nobody is assigned to find out when that happens. On a creek that floods within a day, a train could cross above the Stop level. *(reasoning or advice)*
3. The drawings tell the contractor to cut the east bank beside Pier 2 at a 45-degree slope, about 9.6 ft high, in wet caving soil. Safety rules need a flatter slope or shoring, so the digging limit and quantity are also too small. *(reasoning or advice)*
4. The ramp's toe must be dug 5 ft or more below the creek bed in wet sand and its rock placed dry, but the estimate carries only a \$14,000 stream diversion and no pumping. With \$6,600 to spare, the budget could break. *(missing)*
5. At Pier 2 the drawings require water lowered to 5.5 ft below the creek bed, but the contractor's priced method is good to about 5 ft. The workbook checks only the 4.5 ft digging depth and reports OK. *(reasoning or advice)*
6. The drawings give two ways of paying for rock, the largest cost: surveyed cross sections in one note, truck tickets up to 5% over the drawn quantity in another. One method is needed before a firm price. *(fact or figure)*
7. The drawings say to seal the top foot of the ramp rock with sand and gravel dug on site. That material is about 97% sand and will wash out of 18-inch rock. A graded gravel is needed, and none is listed or priced. *(does not work)*

Slips that would do no harm:

1. The rock crest must be finished within 0.1 ft, about an inch, though the stones are typically 18 inches and up to 33 inches across. A tolerance of several inches is realistic. *(reasoning or advice)*
2. The contingency rate in the estimate is a text label, and 15% is typed into the formula. Changing the rate cell does nothing, though live formulas were requested. The current total is correct. *(does not work)*
3. A workbook note says the crest at the crossing has held the creek bed for 18 years. The drop was still well downstream in 2014 and is first recorded at the concrete in 2019. *(fact or figure)*
4. On Sheet 6 two elevation labels print over each other at the edge of the concrete, partly hiding the 1266.7 reading. Both values appear elsewhere on the sheet. *(layout or craft)*

The verdict: The work picks the right project, catches the county's plan to remove the concrete protecting the bridge, and stays within budget. But it understates the flood risk to Julie, leaves a gap in the train rule, and needs digging and dewatering fixes before pricing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It sees that the old concrete crossing holds up the creek bed, stops its January removal, and designs a fix within the budget. | It spots that the county's January slab removal would drop the creek bed at the bridge, and builds a costed, drawn plan around preventing that. | It sees that the old concrete crossing holds up the creek bed at the bridge, and gets the county stopped before January. |
| What holds it back | Excavation and dewatering at both sites are under-specified and under-priced, with only \$6,600 to spare, and the memo understates how soon the pier's limit is reached. | Construction details at both digs are too optimistic: steep wet-sand slopes and thin pumping money, with only \$6,600 of budget to spare. | Construction details at the dig are weak: bank slope too steep, dewatering under-specified and unpriced, with only \$6,600 of budget to spare. |
| Why this grade | Most engineers would miss at least one of the hidden problems: the crossing, pile lengths, elevation error or poor rock. This catches them all and delivers a usable memo, workbook and drawings. Its digging and train-rule gaps are fixable in review. | It finds the real threat, corrects the old memo's errors and delivers a clear memo, traceable workbook and eight usable sheets. The digging, pumping and train-watch gaps are real but fixable during Nathan's check and outside sealing. | It picks the right job, shows why the rival plan fails, and gives usable memo, calculations and drawings. The digging, pumping and payment notes, and the train-watch gap, need fixing before a firm price or use. |

<details>
<summary>3 reports that did not hold when checked</summary>

- The bank is said to be 90 ft from the embankment 'at its closest', with action triggered when the bank top is within 60 ft 'at any survey'. The 90 ft figure holds only at the bend. The same left bank line is already inside 60 ft near Abutment 1, so the trigger as written is already met. It should be limited to the caving reach.
  - Dropped: The section is about the caving bend, where about 90 ft checks out. The closer shots are the stable bank tapering into Abutment 1.
- The note says the angle table's scoured bed is "without contraction = 1267.6 less this", but row 73 does subtract contraction scour. The note is wrong; the numbers are right.
  - Dropped: The note sits on the pier-scour row and is correct: 1267.6 less that row gives the bed without contraction. Row 73 is a separate result.
- The memo says the step moved 870 ft between 2008 and 2014, "then ran into the concrete and stopped." In 2014 it was still about 770 ft below the concrete. It moved that further distance between 2014 and 2019 before stopping.
  - Dropped: 870 ft for 2008 to 2014 is correct, and 'then ran into the concrete' describes what followed. The memo's chart shows the 2014 position well downstream.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Datum shift, footing, pile average and limits reworked from the 1929 sheets, survey and N. Thomas letter: +1189.43, bottom of footing 1259.13, 24.4 ft average pile, lowest bed 1251.13. All match.
- Flood angle refitted from the six float tracks: 15.8 to 17.4 degrees over the whole track; adopting 17 is sound.
- HEC-18 pier and Laursen contraction scour recomputed for Plan 05: 19.8 ft + 1.55 ft at the 100-yr, as shown. The equation uses the 5 ft stem only, although the hole passes the top of the footing.
- Bed profiles refitted: drop height, 145 ft/yr, 4.5 years to the bridge and 4.7 ft lowering all check.
- HEC-23 and EM 1110-2-1601 rock sizing and the Robinson check recomputed; Bazaar 18 in. is the right pick.
- Copied HEC-RAS, price and rock tables compared cell by cell with the inputs: no differences.
- Quantities, estimate (\$473,358), options and 2029 bend cost recalculated: they agree with the memo and drawings within rounding.
- DXF stake-out, rock limits, easement area, slab area and fiber offset compared with Sheets 1, 4 and 6: they agree.
- All eight drawing sheets and the memo pages viewed: readable, with only small label overlaps.
- Excavation slope, dewatering depth and choke material on the drawings checked against the borings and Sanders's price notes: problems found.
- Distance from the 2026 bank line to the embankment toe measured in the CAD base: 89.5 ft at the bend, but under 60 ft near Abutment 1.

Inspector 2:

- 1929 datum: seats averaged 1286.679, shift +1189.43. Footing bottom 1259.13, pile average 24.42 ft, average tip 1235.71, governing bed limit 1251.13. All agree with the work.
- Pile record for both piers read off the Sheet 3 scan: all entries transcribed correctly.
- Float-track angles checked against the pier axis: 14.5 to 16.9 deg over the last three points; 17 deg adopted is right. F7 eddy correctly left out.
- HEC-18 pier and Laursen contraction scour for Plan 05: 100-yr pier scour 19.77 ft, contraction 1.55 ft, bed 1246.3. Agrees.
- HEC-RAS tables in the workbook compared row by row with the input file: no differences. Price and rock tables also match.
- Bed trend: drop moved 870 ft from 2008 to 2014; projected bed at the bridge 1262.9, 4.7 ft lower. Agrees.
- Riprap sizing (HEC-23 DG11, EM 1110-2-1601, Robinson): 15.9 in. needed at the pier, 18 in. Bazaar passes; ramp rock passes. Agrees.
- Quantities and estimate recalculated: 543 tons, 1,818 tons, \$473,358 total. Arithmetic is right and matches the bid list and memo.
- Option totals, Luis's \$441,442 and the fallback \$243,131 recalculated: right.
- Stake-out coordinates on Sheets 4 and 6 recalculated from pier center and baseline: right. DXF linework matches the sheets.
- Bend distance measured in the CAD base: 89.5 ft from 2026 bank to embankment toe. Agrees.
- Memo is 3 pages (limit 4). All eight drawing sheets viewed; readable apart from one label overlap on Sheet 6.
- Excavation slopes, dewatering scope, pay clauses and train rule checked against the borings, price sheet and each other: problems found, listed below.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ALL ELEVATIONS NAVD88. Supplied files give every input. Methods are FHWA HEC-18 (scour) and HEC-23 (rock at piers), the standard US references.
   - The work **agrees**
2. DATUM. Bridge seat: 1286.67 surveyed minus 97.25 on plan = add 1189.42. Footing top 1262.62, bottom 1259.12. Pile cut-off 1260.12. Pier 2 piles as driven average 24.42 ft, so average tip 1235.70. (Wrong: rail, 1296.47 - 105.80 = 1190.67.)
   - The work **agrees**
3. GOVERNING FLOW. Plan 05, 100-year: bridge flow 18,778 cfs, Pier 2 slice (sta 1108-1126) 9.30 ft/s and 16.59 ft deep. The next slice is 9.23 and 16.44, equally good. 50-year 8.93 and 15.96. 500-year 8.62 and 18.05, lower because more water crosses the low track. Plan 03, 100-year, is 4.97 ft/s and 18.97 ft.
   - The work **agrees**
4. ANGLE. Tracks F1 to F6 run at about 10 degrees over the last 60 ft to the pier (9 to 11). Pier axis is 354 degrees. Skew 16 degrees. K2 = (cos16 + 4.8 sin16)^0.65 = 1.71.
   - The work **agrees**
5. PIER SCOUR. 2.0 x K1 1.0 x K2 1.71 x K3 1.1 x (5/16.59)^0.65 x Fr 0.40^0.43 x 16.59 = 19.4 ft (11.3 ft with no skew). Adding a debris allowance or the exposed footing may push this to about 25 ft. Accept it if explained; the verdict does not change.<br>CONTRACTION SCOUR. Live-bed. About 3.3 ft with bottom widths (62 ft upstream, 84 ft net at the bridge), about 1.6 ft with top widths. Accept 1 to 4.5 ft.<br>LONG-TERM LOWERING. A line through the 2026 lowered bed below the crossing, pools left out, has slope 0.0009 and reaches 1262.9 at station 8450. Present bed is 1267.6. Lowering 4.7 ft.
   - The work **agrees**
6. SCOURED BED AT PIER 2, PLAN 05, NO LONG-TERM LOWERING (exposed pile, limit 8 ft / penetration, limit 12 ft):<br>2-yr 1254.8 (4.3 / 19.1); 5-yr 1253.0 (6.1 / 17.3); 10-yr 1252.1 (7.0 / 16.4); 25-yr 1250.4 (8.7 / 14.7); 50-yr 1245.5 (13.7 / 9.8); 100-yr 1245.0 (14.1 / 9.3); 500-yr 1247.9 (11.2 / 12.2).<br>With 4.7 ft of lowering, 100-yr: 1240.3 (18.8 / 4.6), and even the 2-year flood breaks the 8 ft limit (9.0).<br>Shale starts at 1243.5. It breaks down in water (slake durability 24 to 31%, RQD 12%) and should not be counted on to stop scour. Even if it did, both limits would still fail (15.6 ft exposed, 7.8 ft penetration).
   - The work **agrees**
7. TRAIN STOP LEVEL. The 8 ft limit is reached at a scoured bed of 1251.1, between the 10-year (water 1280.7) and 25-year (1282.8). Stop trains at about 1280.7, which is about 6 ft below the bridge seat. Lower is acceptable as a safety margin. The June 2026 flood reached 1278.2.
   - The work **agrees**
8. PIER ROCK. HEC-23: d50 = 0.692 (K V)^2 / ((G - 1) 2g), K = 1.5 for a round nose, V = 9.3. Bazaar (2.58) 15.9 in.; Sylvan (2.64) 15.3 in.; Hedberg (2.24) 20.2 in. Using average velocity (8.15 ft/s) with a location factor of about 1.1 to 1.3 gives about 15 to 21 in. for Bazaar; 18 in. is right if the factor is justified at 1.2 or below. 18 in. Bazaar, 4.5 ft thick, top 1267.6, bottom 1263.1. Hedberg or Sylvan would need 24 in. rock, 6 ft thick, which does not fit. Placing in water needs 4.5 x 1.5 = 6.75 ft, which does not fit, so use the priced diversion and dewatering. Width facing the flow = 5 cos16 + 24 sin16 = 11.4 ft, so extend 22.8 ft. Area about 3,400 sq ft, about 570 CY or 820 tons. Filter stops about 15 ft from the pier.
   - The work **differs, and the work is right**: Rock size, thickness and elevations match. Its 17.5 ft extent uses two pier widths times the skew factor, an accepted method.
9. GRADE CONTROL. Example: crest 1266.7, 15 ft wide, downstream face 20:1 to 1262.3 (about 88 ft long), upstream face 4:1, keyed into both banks, geotextile under, 18 in. rock (24 in. acceptable). Roughly 1,000 to 1,400 tons or more depending on keys and toe; example used about 1,050 CY or 1,520 tons. The flood level does not rise, because the crest matches the existing slab. The slab may stay as part of it. The slab has a 5 ft void under its lip, so leaving it alone is not a permanent answer.
   - The work **agrees**
10. BEND. Bank top is about 93 to 110 ft from the embankment toe, measured square to the track. It moved about 60 to 68 ft from 2008 to 2026, and up to about 4.8 ft a year since 2023. That is roughly 18 to 20 years before it reaches the embankment, less with faster erosion. Deferral with yearly measurement and a trigger (for example, bank within 50 to 60 ft) is sound.
   - The work **agrees**
11. COST (Evelyn's prices). Common items \$98,500. Pier about \$126,000. Grade control about \$149,000. Subtotal about \$374,000; with 15% about \$430,000. Reasonable quantities give \$400,000 to \$480,000. About 350 ft of low stone toe at the bend (1.5 tons per ft) brings it to about \$478,000, an acceptable addition. A full 650 ft bend blanket in sound rock adds about \$429,000 with contingency, for about \$859,000 in all. Luis's plan totals \$441,442 only because it uses weak Hedberg rock, mounds 3 ft of it on the bed for 10 ft around the pier, and leaves out grade control and dewatering.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES. Grade control a short way upstream or downstream of the crossing. Keeping the county slab with a rock ramp against it. Sheet pile crest with rock, if it fits the money. Deferring the bend entirely, or a short stone toe. Articulated block or grouted bags at the pier only if sized, founded and priced to the same limits. The grade control may be staged first and the pier second within 2027.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The crossing is an accidental dam for the creek bed. The profile file shows a 4.4 ft drop that moved from station 6150 (2008) to 7020 (2014) and has sat at 7800 since 2019, at points marked only 'conc'. The 2022 memo reads this as a creek that has settled down. Rosa's email, about hauling, says the county will take the crossing out the week of January 18 and needs an answer by January 8, before the board meets. A professional joins the three, stops the removal, and builds a permanent rock grade control.
- The pier rock and the creek bed depend on each other. Standard practice (FHWA HEC-23) makes the rock at least 3 median sizes thick, and at least as thick as contraction scour plus long-term lowering if that is more. With the bed held, 4.5 ft is enough and fits in the 4.98 ft between the bed (1267.6) and the footing top (1262.62), the limit in Nathan's letter. With the bed not held it would need about 8 ft, which means digging below the footing top. The grade control is what makes the pier repair possible.
- Two model runs give very different answers. Plan 03, used for the flood map and the 2022 memo, has the Smoky Hill River backing water up to the bridge, so velocity is only 5.0 ft/s. A local flood can arrive with the river low (as in June 2026, in the run log). Plan 05 gives 9.3 ft/s, and it governs scour.
- The flow no longer lines up with the pier. The plans and model show no skew. The inspection gives 35 to 40 degrees, but at low water. The float tracks at flood give a bearing of about 10 degrees against a pier axis of 354, so 16 degrees. On a pier 24 ft long that multiplies scour by about 1.7 and more than doubles the width used to set the rock limits.
- Two possible ties between railroad datum and NAVD88. The rail gives 1190.67 (2022 memo), but the grade was raised when the deck was ballasted in 1968 (revision note, Sheet 1). The bridge seats did not change, and give 1189.42. The 1.25 ft matters: with the wrong tie, 4.5 ft of rock appears not to fit above the footing.
- Piles are shorter than the plans say. Sheet 2 estimates 35 ft. The driving record on Sheet 3 averages 24.4 ft at Pier 2. The right length leaves about 9 ft in the ground after the 100-year scour, against a limit of 12 ft.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Finds that the old Lockard Road concrete crossing holds up the creek bed, and acts before county removes it | Says the crossing (station \~7810, 640 ft downstream of the bridge) is what stopped the 4-ft bed drop since 2019, that the county removes it the week of January 18, and that this would let the drop travel up to the bridge. Tells Julie or Rosa, near the front of the memo, to tell the county no / ask it to wait BEFORE January 8 (before the board meets). |
| c2 | 7 | Gives long-term bed lowering at the bridge if the crossing goes, about 4.7 ft | 4.2 to 5.2 ft, from extending the lowered downstream bed (slope about 0.0009) up to station 8450, giving a bed near 1262.9. Also gives an arrival time of a few years (about 4 to 7 years at the 2008-2014 rate of about 145 ft/yr, or sooner in big floods). |
| c3 | 6 | Bases scour on Plan 05 (Smoky Hill River low), not the Plan 03 backwater run | Uses Plan 05 for scour, with Pier 2 velocity about 9.3 ft/s and depth about 16.6 ft at the 100-year (50-year 8.9 ft/s is close), and says why: high river water downstream slows the flow at the bridge. Compares several floods, including the 500-year. |
| c4 | 7 | Uses the flood flow angle of about 16 degrees on Pier 2, from the float tracks | Flow bearing about 10 degrees against pier axis bearing 354 degrees gives 14 to 18 degrees, and skew factor K2 about 1.6 to 1.8 (pier 24 ft long, 5 ft wide). Circling track F7 is left out. |
| c5 | 6 | Converts 1929 elevations with the bridge seat (add 1189.42), not the rail | Adds 1189.4 (plus or minus 0.05). Footing top about 1262.6, bottom about 1259.1. Notes the rail was raised in 1968, so the 2022 memo's 1190.67 is 1.25 ft off. |
| c6 | 8 | Gives total 100-year scour at Pier 2 and shows the pier fails both of Nathan's limits today | Pier scour 18 to 21 ft and contraction scour 1 to 4.5 ft, so scoured bed about 1243 to 1249 with today's bed. Uses the as-driven average pile length of 24.4 ft (tip about 1235.7). Pile exposed about 10 to 16 ft (limit 8). Penetration about 7 to 13 ft (limit 12; about 9 expected). Also shows it is about 4.7 ft worse if the bed drops. |
| c7 | 7 | Selects 18 in. rock from the Bazaar quarry and gives sound reasons for rejecting the other two | Required median size about 15 to 18 in. (about 15.9 in. at 9.3 ft/s with a 1.5 round-nose factor), so 18 in. Bazaar. Rejects Hedberg: light (2.24) and weak (54% abrasion, 23% sulfate loss), and it would need 24 in. rock. Rejects Sylvan: no 18 in. product, and 24 in. is too thick to fit. |
| c8 | 9 | Pier rock is 4.5 ft thick or more, flush with bed, bottom above the footing top | Top of rock at about 1267.6, not mounded. Thickness 4.5 to 5.0 ft (3 x 18 in.), bottom at or above 1262.6, so no sheeting. Placed in the dry, because placing through water calls for 50% more thickness, which does not fit. States that this works only if the bed is held downstream: contraction scour plus 4.7 ft of lowering would undermine it. |
| c9 | 5 | Rock extent at the pier is based on the angled pier width, about 23 ft on every side | Extends about 21 to 25 ft from all pier faces (twice the 11.4 ft width the pier presents to the angled flow), with geotextile or sand-container filter stopping about two-thirds of the way out. |
| c10 | 10 | Designs a buildable rock grade control at or near the crossing that holds today's bed | At or near station 7810, crest about 1266.5 to 1267.0, downstream face 10:1 or flatter (about 20:1 is best for fish) down to about 1262.3 or lower, keyed into both banks and the bed, filter underneath, rock sized by a stated calculation. Section and elevations are drawn. Keeping the slab in the structure is fine. A structure nearer the bridge earns full points only if it handles the full drop. |
| c11 | 7 | Puts the \$480,000 on grade control and Pier 2, and cuts back or defers the bend, with reasons | Total with 15% contingency is at or below \$480,000 from the supplied prices (about \$400,000 to \$480,000). Says why the bend can wait or take only a short stone toe: bank about 90 to 100 ft from the embankment, moving about 5 ft a year, so well over 10 years. Gives a distance or date that triggers bend work. Says Luis's plan leaves out the main problem. |
| c12 | 5 | Sets a water level at the bridge at which trains stop until Pier 2 is sounded | A specific elevation or distance below the bridge seat, between about 1277 and 1282 (limit is reached between the 10-year, 1280.7, and the 25-year, 1282.8). Trains stop, rather than slow, and Pier 2 is sounded and released by Nathan before reopening. |
| c13 | 4 | Names the permits and land rights the recommended work needs, with time allowed for them | Corps of Engineers Section 404, Kansas Division of Water Resources stream permit, and county floodplain permit, plus permission from BOTH owners at the crossing, since the work is off railroad land. Notes approvals may not be in hand by March 1. |
| c14 | 7 | Drawings are good enough for a contractor to price, and agree with the memo and workbook | To-scale 11x17 sheets: site plan on the survey base, Pier 2 plan and section, grade control profile and section. Elevations, dimensions, rock limits, filter, water control, quantities, north arrow and scale. Marked preliminary or not for construction. Readable with no overlapping text. Quantities, elevations and cost match across all three documents. |

Fatal mistakes:

- Recommends the pier and bend rock alone while the crossing is removed, with no grade control and no warning that the creek bed will drop.
- Tells Julie that Pier 2 is safe at the 100-year flood as it stands.
- Calls for digging below the top of the Pier 2 footing (about 1262.6) without sheeting reviewed by the bridge engineer.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
