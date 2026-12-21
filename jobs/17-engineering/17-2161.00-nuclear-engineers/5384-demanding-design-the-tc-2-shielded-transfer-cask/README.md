# Design the TC-2 shielded transfer cask

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Nuclear Engineers](../README.md) › demanding assignment for O\*NET task 5384

> **O\*NET task:** Design or develop nuclear equipment, such as reactor cores, radiation shielding, or associated instrumentation or control mechanisms.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Size and draw a lead and tungsten cask for moving irradiated isotope targets, prove it meets dose and weight limits, and explain the choice to the customer. |
|:---|:---|
| Employer (invented) | Willbridge Shielded Systems, Inc., Portland, OR |
| To hand over | Calculation note, Excel workbook (with any script), general arrangement drawing in DXF and PDF, and a one-page customer letter |
| Time a person needs from scratch | **42 hours** (three estimates: 38, 42, 44) |
| Left for a person after the AI | **40 minutes**, so 98.4% of a person's time is saved (three judges: 30 minutes, 40 minutes, 55 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 39 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#job-26-0417-tc2** · Thu Oct 15, 2026
>
> **Ama Martinez** 8:52 AM  
> morning! the Horn Rapids cask is yours if you want it. TC-2, the bigger sibling of the TC-1 we built them in 2023. one six-capsule Lu-177 basket from their pool, down the hall, into the new hot cell
>
> **Ama Martinez** 8:53 AM  
> everything we've got is in the folder: their requirements, basket drawing, irradiation data, route sketch, area monitors, Julie's email, plus our TC-1 drawing, their TC-1 surveys, Jessica's tungsten quote, DP-07 and the data library
>
> **Joseph Munoz** 8:55 AM  
> Julie would like the concept nailed down so we can place orders. if we're buying anything long-lead I want the PO out Tuesday the 20th
>
> **Ama Martinez** 8:58 AM  
> so what I need from you is the shield design, start to finish:
>
> 1. the calc note (Word or PDF). source, dose rates, thicknesses, weight, what you looked at and what you picked. I'll be checking it, so write it so I can follow it
> 2. the spreadsheet behind it (.xlsx), live formulas where you can. if you script the heavy part, send the script too
> 3. the GA, WSS-1304-GA, one sheet, DXF plus a PDF plot. to scale please, Floyd is going to pull dims off it for the shell plate
> 4. one page to Julie (Word or PDF) that I can forward as is. what she's getting, what it costs her, how she has to use it
>
> **Ama Martinez** 8:59 AM  
> leave lugs, welds and stress alone, Sean picks that up once he has your weight and CG
>
> **Joseph Munoz** 9:03 AM  
> Julie's sharp but she's an ops person, not a shielding person. keep the mfp's out of her page 🙂
>
> **Ama Martinez** 9:04 AM  
> end of day Monday works. I'm at the foundry all day tomorrow with no signal, so if something isn't nailed down just make the call and write down why

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DP-07\_r9\_shielded\_container\_practice.pdf](inputs/DP-07_r9_shielded_container_practice.pdf) · PDF, 5 KB
- [HRI-DWG-2207\_RB-6\_basket.dxf](inputs/HRI-DWG-2207_RB-6_basket.dxf) · CAD drawing (DXF), 90 KB
- [HRI-DWG-2207\_RB-6\_basket.pdf](inputs/HRI-DWG-2207_RB-6_basket.pdf) · PDF, 7 KB
- [HRI-RS-26-031\_area\_monitors.pdf](inputs/HRI-RS-26-031_area_monitors.pdf) · PDF, 3 KB
- [HRI-SK-310\_route\_and\_times.pdf](inputs/HRI-SK-310_route_and_times.pdf) · PDF, 4 KB
- [HRI-URS-014\_RevB\_TC-2\_requirements.docx](inputs/HRI-URS-014_RevB_TC-2_requirements.docx) · Word document, 39 KB
- [HRI\_RB-6\_irradiation\_data\_pkg.xlsx](inputs/HRI_RB-6_irradiation_data_pkg.xlsx) · Excel workbook, 10 KB
- [Klickitat\_quote\_26-3391\_rings.pdf](inputs/Klickitat_quote_26-3391_rings.pdf) · PDF, 3 KB
- [RE\_TC-2\_what\_we\_are\_expecting.eml](inputs/RE_TC-2_what_we_are_expecting.eml) · email, 3 KB
- [TC-1\_move\_surveys\_2025-26.csv](inputs/TC-1_move_surveys_2025-26.csv) · CSV table, 3 KB
- [WSS-1187-GA\_TC-1\_as-built.pdf](inputs/WSS-1187-GA_TC-1_as-built.pdf) · PDF, 13 KB
- [WSS\_shielding\_data\_library\_r6.xlsx](inputs/WSS_shielding_data_library_r6.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TC-2\_one\_page\_for\_Julie.docx](output/TC-2_one_page_for_Julie.docx) · Word document, 38 KB
- [WSS-1304-GA\_TC-2\_general\_arrangement.dxf](output/WSS-1304-GA_TC-2_general_arrangement.dxf) · CAD drawing (DXF), 175 KB
- [WSS-1304-GA\_TC-2\_general\_arrangement.pdf](output/WSS-1304-GA_TC-2_general_arrangement.pdf) · PDF, 452 KB
- [WSS-1304\_TC-2\_shield\_calc.py](output/WSS-1304_TC-2_shield_calc.py) · Python code, 22 KB
- [WSS-1304\_TC-2\_shield\_calc.xlsx](output/WSS-1304_TC-2_shield_calc.xlsx) · Excel workbook, 1.7 MB
- [WSS-1304\_TC-2\_shield\_calc\_note.docx](output/WSS-1304_TC-2_shield_calc_note.docx) · Word document, 475 KB

WSS-1304-GA\_TC-2\_general\_arrangement.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WSS-1304-GA_TC-2_general_arrangement.dxf, page 1" width="420"></a>

WSS-1304-GA\_TC-2\_general\_arrangement.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="WSS-1304-GA_TC-2_general_arrangement.pdf, page 1" width="420"></a>

TC-2\_one\_page\_for\_Julie.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="TC-2_one_page_for_Julie.docx, page 1" width="300"></a>

WSS-1304\_TC-2\_shield\_calc\_note.docx:

<a href="preview/4.webp"><img src="preview/4.webp" alt="WSS-1304_TC-2_shield_calc_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ama, the TC-2 shield design is done. It works with the 1.5 in tungsten rings (Klickitat set B), 3-3/8 in of side lead, and a **17 h pool hold instead of 12**. Julie has to accept the 17 h before Joseph sends the ring PO on Tuesday, because the rings can't be returned once pressed.
>
> **Why not 12 h:** the dose comes from sodium-24 made in the aluminum basket and capsules, not from the Lu-177. Their own TC-1 surveys show it: a move with blank capsules read the same as a full one. At 12 h, none of the three ring sets gets a cask under the elevator limit.
>
> | | TC-2 | Limit |
> |---|---|---|
> | Elevator load | 2,979 lb | 3,000 lb |
> | Dispatcher, including 23 from the waste bay | 98 mrem/yr | 100 |
> | Technician | 473 mrem/yr | 500 (goal) |
> | Worst face at 30 cm (bottom) | 87 mrem/h | 100 |
> | Rings with lap joint | \$35,680 | \$40,000 |
> | On their dock, ordered 20 Oct | 2 Mar | 22 Mar |
>
> The dose figures are conservative; I expect readings about a quarter lower. The longer hold costs HRI no product, since the truck leaves at a fixed time. It does cut their slack to the truck from 8 h to 3 h.
>
> **Before you forward Julie's page**
> - **TC-1 drain:** their surveys show 303 to 398 mR/h at 30 cm from it at normal hold times, above the High Radiation Area level. I left this off her page. I think Walter should get a call now.
> - **Ring price:** \$35,680 is Klickitat's price with no markup or pickup. Joseph, only \$4,320 of her contingency is left. I assumed the lid, drain and lead are in our base price.
>
> **Questions for Julie (both are on her page)**
> - Does the used basket ride back to the pool in TC-2? Her requirements leave return trips out. Even rolled straight through, it takes the dispatcher to about 102 mrem/yr on design numbers.
> - Can they turn a basket around in the 5 h left after the hold and move? I inferred that from their 24 h out of the core each week.
>
> **For your check**
> - **Mn-56:** the model predicts some that the TC-1 surveys don't show. I kept it in, which is conservative.
> - **Lobby stop:** it can't run past 27 min on design numbers, and 27 is their dry-run average.
> - **Sean:** 2,251 lb empty, CG 13.45 in above the base. His parts have to stay within the 130 lb allowance.
>
> The "prepared" and "checked" blocks are blank on the note and the drawing. In the DXF, details C and D are drawn twice size; everything else is full size for Floyd.
>
> Files are in output/:
> - WSS-1304_TC-2_shield_calc_note.docx
> - WSS-1304_TC-2_shield_calc.xlsx
> - WSS-1304_TC-2_shield_calc.py
> - WSS-1304-GA_TC-2_general_arrangement.dxf
> - WSS-1304-GA_TC-2_general_arrangement.pdf
> - TC-2_one_page_for_Julie.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The design is sound, well checked and meets every limit. But the customer page leaves out two radiation limits that affect how she uses the cask, and the ring height is mislabelled just before a non-returnable order.
  - On Julie's page, say a delayed cask rolled back must not return to the lobby within the hour, and that repeat stops use up the dispatcher's small yearly margin. (10 minutes)
  - On Julie's page, say that carrying used baskets back in the cask, even without stopping, takes the dispatcher to about 102 mrem a year, over the legal 100. (5 minutes)
  - Correct the tungsten ring height on the drawing and its PDF, so the overlapping rings stack to 14 inches, and match the wording on the non-returnable order. (15 minutes)
- **40 minutes** (counts). The design, calculations and choice of tungsten are sound and well explained. But the customer page leaves out two safety limits, the ring height is wrong just before a non-returnable order, and one weight check misleads.
  - On Julie's page, say that rolling back and retrying within the hour breaks the hourly public dose limit, and that repeat stops use up the small yearly margin. (10 minutes)
  - On Julie's page, say that bringing used baskets back in this cask, even without stopping, takes the dispatcher to about 102 against the legal 100. (5 minutes)
  - Correct the tungsten ring height on both drawing files to 7.125 inches each, so the overlapped pair stacks to 14 inches, and match the order wording. (10 minutes)
  - Correct the note's claim that the old cask proves the 130 lb fittings allowance, and warn the structural engineer that those fittings probably weighed about 173 lb. (15 minutes)
- **55 minutes**. The design is sound and well supported, and it meets the limits. But the customer's page leaves out two dose warnings she needs before committing, and the ring height and fittings-weight evidence need correcting before anyone orders or builds.
  - Tell Julie on her page that if used baskets ride back in this cask, even without stopping, the dispatcher reaches about 102 mrem a year, over the legal 100. (10 minutes)
  - Rewrite Julie's lobby-stop instruction: after rolling back, wait before retrying so the hourly public limit holds, and log repeats because they use up the small yearly margin. (15 minutes)
  - Correct the ring height on the drawing to 7.125 inches each, 14.00 stacked with the overlap, and have the supplier confirm it before the non-returnable order goes out. (10 minutes)
  - Correct the note's claim that the old cask proves the 130 lb fittings allowance, and warn Sean that its real fittings probably weighed about 173 lb. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The customer's page says to roll the cask back if the 27-minute lobby stop runs long. It never says a retry within the hour breaks the 2 mrem hourly public limit, or that repeats use up the 2.4 mrem yearly margin. *(reasoning or advice)*
2. The customer's page says a used basket riding back in the cask must not stop in the lobby. It omits the author's own finding that even a straight run takes the dispatcher to 102 mrem a year, over the legal 100. *(missing)*
3. The note says the old cask's fittings weighed 129 lb, supporting the 130 lb allowance. That assumes drawing-thickness lead; with the thinner lead actually measured, fittings come to about 173 lb, more than the allowance plus the elevator's 21 lb spare. *(reasoning or advice)*

Slips that would do no harm:

1. The note says a 16-hour cask would fit if waste bay dose were counted only for desk hours. It would still put 2.06 mrem in an hour at the owner's wall, over the limit of 2. *(reasoning or advice)*
2. The drawing calls for two tungsten rings 7.00 in tall with a quarter-inch overlap, which would stack to 13.75 in. The rings as drawn are 7.125 in each, giving the 14.00 in the design needs. *(fact or figure)*
3. The options table's chosen case has a 5-1/8 in lead lid and 2,968 lb on the elevator. The final design has 5-1/4 in and 2,979 lb, and the note never explains the change. *(missing)*

The verdict: The shield design is sound: it finds the real radiation source, picks a workable cask and meets weight, cost and date limits. The customer's page leaves out two ways normal use could break public dose limits, and the fittings weight check is wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | It finds that sodium-24 from the aluminum basket drives the dose, proves it with the customer's own surveys, and sizes a workable cask around it. | It proves from the customer's own surveys that activated aluminum, not the lutetium, drives the dose, then finds a cask that meets every limit. | It finds that activated aluminum, not the lutetium product, drives the dose, proves it from the customer's own surveys, and designs a buildable cask around it. |
| What holds it back | Margins are very thin, and Julie's page leaves out the hourly limit on repeat lobby stops and the 102 mrem result for return trips. | The customer's page understates two operating risks: retrying the lobby stop within the hour, and used-basket return trips pushing the dispatcher over 100 mrem. | The customer page understates how little room there is on lobby stops and return trips, though the note and message give most of it. |
| Why this grade | It catches the hidden radiation source, checks the model against 26 real surveys, and delivers a buildable design with live calculations and a scaled drawing. The gaps are mostly warnings missing from the customer page, quickly added. | It corrects the customer's wrong assumption about the radiation source, checks the model against real surveys, and delivers a buildable design within weight, budget and date. The gaps are short fixes, and the cover message already flags the return-trip problem. | The design is sound, checked against real surveys, and meets the weight, dose, cost and date limits. All requested files are usable. The flaws are a few missing customer warnings and small drawing and note slips, fixable in review. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read the request and all inputs first. Worked out independently: usable 20 h latest lift, Na-24 source 7.07 Ci at shutdown, 31.6 min effective lobby time, 23.1 mrem/yr waste bay. All match the submission.
- Ran the script on the inputs (2.5 min). It reproduces the note's dose, weight, CG, options and best-estimate figures.
- Recalculated the workbook in LibreOffice at base and with four other ring, hold and lead cases. It follows the inputs with no errors and agrees with the script within about 1%.
- Redid the note's hand checks (Na-24 activity; 2.754 MeV at 1 m = 7.9 mrem/h). Both are correct.
- Checked weight roll-up, elevator, crane and lid loads, quote prices, lead times, calendar dates and quote expiry. All are correct.
- Checked TC-1 survey statements: blank-capsule move, 303 to 398 mR/h at the drain, 2.3 lid edge ratio, 7 long-hold moves. All are correct.
- Measured the hold-to-wall distance on HRI-SK-310: 5.8 ft, as used.
- Measured the DXF. Section A-A is full size and its dimensions match the geometry; details C and D are twice size, as stated. Each ring measures 7.125 in overall, but the callout says 7.00.
- Ran extra script cases at 16 h, with and without Mn-56, to test the 'why 17 h and not 16' paragraph. The Mn-56 half holds; the desk-hours half does not.
- Ran the TC-1 weight model at as-built and at drawing lead thickness: 1,319 lb and 1,363 lb.

Inspector 2:

- Na-24 source term worked by hand (Al-27(n,alpha) plus Mg-24(n,p), flux above 1 MeV divided by 0.699): 7.07 Ci at shutdown, 3.22 Ci at 17 h. Matches.
- Submitted script run on inputs/ (2.5 min, no errors): dose rates, options, weight, CG and best-estimate figures reproduce the note.
- Hand check of the 2.754 MeV line at side 1 m: about 7.9 mrem/h for a point source. Matches the note.
- Workbook recalculated in LibreOffice for the base case, 12 h hold, lead only, set A at 19 h, set C at 15 h and a 1 in bevel: live, no errors, and agrees with the script to about 1%.
- Dispatcher: 31.6 effective minutes x 96 moves gives 74.6, plus waste bay 23.1, total 97.6 mrem/yr. Correct.
- Technician minutes and the 96 x 2/3 sharing: 473 mrem/yr. Correct.
- Wall distance measured on the HRI-SK-310 vectors: 104.4 pt at 18 pt/ft is 5.8 ft. Correct.
- Elevator load 2,251 + 3 + 495 + 230 = 2,979 lb, and crane load 2,360 lb. Both correct.
- Ring price with lap \$35,680, dates (5 Jan, 23 Feb, 2 Mar), quote expiry 7 Nov and truck margin of 3 h. All correct.
- TC-1 survey claims (blank-capsule move, drain 303 to 398 mR/h, edge/center ratio 2.3) checked against the CSV. Correct.
- DXF dimensions and geometry read with ezdxf: full size in inches, details C and D at 2x, shell plate figures correct. The PDF plots at 1:2 on D size.
- 16 h case rerun with 3-3/8 in side lead, with and without Mn-56. The note's claim about desk hours fails (see mistakes).
- TC-1 weight rerun with drawing lead and with as-built gamma-scan lead: 1,363 lb and 1,319 lb.
- All page images of the note, Julie's page and the GA that I opened were legible, with no damaging overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE DESIGN (one of several that work). Cavity 5.00 in ID x 15.50 in. Inner shell 1/4 in steel. Tungsten set B: 1.5 in wall, 8.625 in OD, 14 in tall, centered on the basket. Side lead 3-3/8 in. Outer shell 3/8 in. Lid lead 5-1/4 in, bottom lead 4-3/4 in, 1/2 in end plates, 1/2 in plug base, 3/8 in cavity floor. 45 degree bevels of 2 in at both ends. OD 16.1 in, height 27.4 in, center of gravity about 13.7 in above the base. Lowest workable cool 15 h. Recommended minimum 16 h, leaving 4 h before the truck.
   - The work **differs, and the work is right**: Same cask, but 17 h hold; at 16 h the wall spot exceeds 2 mrem in an hour.
2. SOURCE, one RB-6 basket at shutdown. Aluminum 640 g basket + 6 x 88 g capsules = 1,168 g, or 2.5E25 atoms of Al-27. Equivalent fission flux 1.0E13 / 0.69 = 1.45E13. Cross section 0.706 millibarn. After 144 h the activity is saturated. Na-24 = 7.2 Ci (including about 2% from magnesium), 4.1 Ci at 12 h, 3.4 Ci at 16 h, 2.8 Ci at 20 h. Bare Na-24 gives about 1.9 rem/h at 1 m per Ci. Others at shutdown: Lu-177 130 Ci, Cu-64 about 100 Ci, Zn-65 about 2.3 Ci and Co-60 about 1.1 Ci after 5 years of reuse (with 0.15% cobalt assumed in the steel, since the cert does not report it). Outside the reference cask at 16 h Na-24 is about 96% of the dose, Co-60 about 3%, and Lu-177 effectively zero.
   - The work **agrees**
3. BENCHMARK. TC-1 with RB-3: 659 g aluminum, flux above 1 MeV 6.5E12, Na-24 2.6 Ci at shutdown. At 12 h the model gives about 79 mrem/h at 30 cm from the side, 14 at 1 m, 37 over the lid, 73 under the bottom. Surveys average 1.06 times this on all faces. If drawing thickness (4.25 in) is used in place of the scan value, the ratio is nearer 1.2, and at 95% lead nearer 0.95. All are acceptable if explained. With the above-0.1-MeV flux it is about 0.80. DP-07 then requires a factor of 1.10. Fitted half-life of the 144 h, three-capsule readings is about 15 to 15.6 h. The slow remainder after 100 h is Co-60 and Zn-65 in the reused basket.
   - The work **agrees**
4. LIMITS. Public 100 mrem a year and 2 mrem in any one hour (10 CFR 20.1301). High Radiation Area is above 100 mrem in an hour at 30 cm from the surface (10 CFR 20.1003). Existing desk dose (5.4 + 6.1 + 5.8) x 4/3 = 23 mrem a year. (100 - 23) / 96 = 0.80 mrem a move. Technicians: 96 x 2 / 3 = 64 moves each a year, so 7.8 mrem a move averaged over the two roles.
   - The work **agrees**
5. CHECK FIGURES, reference design, lead at 95%, factor 1.10 included, at 16 h. Dispatcher: 1.43 mrem/h at 9.5 ft, 0.76 mrem a move, 73 mrem a year from the cask, 96 with the existing 23. Technicians: 466 mrem a year each. At 30 cm: side 40, lid 43, bottom 88 mrem/h. Side at 1 m: 8 mrem/h. At 15 h: dispatcher 76 + 23 = 99, technicians 487, bottom 92. At 12 h: dispatcher 87 + 23 = 110, technicians 558, bottom 106, so it fails all three.
   - The work **differs, and the work is right**: Work runs about 8% higher because it keeps Mn-56; without it my rerun gives 73 and 466.
6. RULES TO CHECK A DIFFERENT DESIGN. Each extra hour of cooling multiplies every dose by 0.955. Each extra 1/8 in of lead multiplies that face's dose by about 0.87. On the side, 1/2 in of tungsten does about the work of 3/4 in of lead. Using 1.25 in place of 1.10 multiplies all doses by 1.14. Technician dose is about 30% lid and 70% side. Weight: each 1/8 in of side lead adds about 68 lb, each 1/8 in of lid or bottom lead about 10 lb. The two bevels save about 90 to 100 lb.
   - The work **agrees**
7. WEIGHT. Reference body 2,069 lb (lead 1,576, tungsten 289, steel 204). Add fittings 130 and basket 3, times 1.03 = 2,268 lb. With cart 495 and technician 230 the elevator carries 2,993 lb. On the pool crane, with about 11 lb of water and the 95 lb spreader, about 2,375 lb against 3,000, so the crane does not govern. The lid is roughly 150 lb against the 500 lb hoist.
   - The work **agrees**
8. OPTIONS. Shortest cool that meets every limit, with 1.10 factor, face-by-face lead and 2 in bevels: lead only 25.5 h (fails, past 20 h), set A 19 h, set B 15 h, set C 12 h. Without bevels: lead only about 30 h, A 22 h, B 18 h, C 14.5 h. With the 1.25 factor add about 3 h. Set B at 12 h needs about 2,350 lb of loaded cask against the 2,275 lb allowed. If the desk dose is cut to working hours only (5.5 mrem), set B comes down to about 13.5 h, still not 12. Hand methods can shift these by 1 to 2 h. Accept 14 h for set B if the arithmetic behind it is sound. Set A leaves 1 h or less before the truck. It saves \$12,300 once, while one missed truck costs about \$51,000, so B is the better buy. Larger bevels need outside forming, 8 more weeks, and miss the date.
   - The work **differs, and the work is right**: Holds run 2 to 3 h longer for sets B and C from keeping Mn-56 and a higher lid factor; same choice.
9. COOLING AND MONEY. Fixed steps after cooling: 2 + 17.5 + 6 + 0.5 = 26 h. 46 - 26 = 20 h maximum. Lu-177 at the truck is 129.6 Ci x 0.819 = 106 Ci, about \$51,000 a batch, whether the cool is 12 h or 20 h.
   - The work **agrees**
10. DATES. Order 20 October 2026. Set B ships 5 January, cask on the dock about 2 March. Latest safe order date is about 9 November, but the quote runs out 7 November. Set C ships 23 March, on the dock about 18 May. If it had to wait for the board on 28 January it would be later still.
   - The work **agrees**
11. STREAMING. With a straight drain as on TC-1, the spot would read about 4.4 x 40 = 175 mrem/h at 30 cm at 16 h, over the limit. With a straight plug the lid edge would read about 2.3 x 43 = 98 mrem/h, right at it. The lapped tungsten joint (\$980) is a sensible extra but not required.
   - The work **agrees**
12. ALTERNATIVES NOT TO CREDIT AS SOLUTIONS. Splitting the load into two lifts does not cut the dispatcher's yearly dose, since the moves double. A wall shield, a different route, a shorter hold or stripping the basket are all ruled out in the files. A lower-sodium-producing basket material is a good long-term suggestion. Julie's own idea, TC-1 plus 1/2 in of lead at 12 h, would give the dispatcher about 240 mrem a year from the cask and the technicians about 1,300.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The customer's source term is wrong. Julie's email says aluminum makes only Al-28, and the 'targets' sheet covers the target alone. Over a kilogram of aluminum in a fast flux makes Na-24. The masses are on the basket drawing, the flux in the data package and the cross section in the library. A professional corrects the source before sizing anything.
- Two fast fluxes are given, above 0.1 MeV and above 1 MeV, and the library cross section is an average over the whole fission spectrum. Neither flux goes straight in. The equivalent fission flux is the above-1-MeV value divided by about 0.69. Using the 0.1 MeV value gives 38% too much, which makes TC-1 read 20% below the calculation. The TC-1 surveys expose this.
- The dispatcher's limit is not written anywhere. The requirements only say 'unrestricted area'. It takes knowing 100 mrem a year and 2 mrem in an hour, then combining the area monitor report (23 mrem a year already), the route times and distances, and 96 moves. The yearly total governs, not the hourly limit.
- The constraints do not all fit. 12 h cooling, the elevator, the dispatcher, the \$40,000 and the 22 March date cannot all be met. Tungsten belongs against the cavity, where it saves most weight. Only cooling can give, and set B with 15 to 20 h is the best balance. Unequal face thicknesses, beveled ends and the benchmark factor each buy back several hours.
- Adam says each extra hour costs 0.4% of the batch. The week sheet shows the truck at a fixed 46 h after shutdown, so the product is decaying on the same clock either way. Extra cooling uses slack, not product. This makes set C's main advantage worth little.
- TC-1 has a straight-sided lid plug and a straight drain pipe, visible only on its drawing. The survey log shows the result: drain over 4 times the side, lid edge over 2 times the lid center. Copying those details would break the 100 mrem/h limit on TC-2 even with the right lead. A professional steps the plug and offsets the drain.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Names sodium-24 from the aluminum, not Lu-177, as what sets the shield thickness | States that Na-24 (15 h half-life, 2.75 and 1.37 MeV gammas) made by fast neutrons in the aluminum basket and capsules, Al-27(n,alpha), gives over 90% of the dose outside the cask, and that Julie's and Walter's statement that aluminum makes only Al-28 is wrong. Also shows with numbers that the other sources (Lu-177, Yb nuclides, Cu-64, Zn-65, Co-60 in the steel bail) are small behind this shield. |
| c2 | 9 | Na-24 activity in one loaded RB-6 basket at shutdown is about 7.2 Ci | 6.0 to 8.3 Ci at shutdown (about 4.1 Ci at 12 h, 3.4 Ci at 16 h), from all 1,168 g of aluminum, basket and six capsules. Reached either by turning the above-1-MeV flux into an equivalent fission flux (divide by about 0.69, giving 1.45E13), or by scaling the TC-1 surveys by aluminum mass and fast flux (factor about 2.7). |
| c3 | 8 | Checks the dose model against the TC-1 surveys and uses the result | Runs the same model on TC-1 (4.15 in measured side lead, RB-3 basket) and reports measured over calculated, about 0.9 to 1.25 with the right flux, depending on the lead thickness assumed, then applies 1.10 or the higher measured ratio to TC-2 in place of 1.25. Cites at least one survey fact that proves the source: readings fall with about a 15 h half-life, or the all-blank run C1-25-019 reads the same as loaded runs. A ratio near 0.8 that is noticed, traced to the flux choice and corrected also earns full points. |
| c4 | 10 | Sets the dispatcher's dose limit correctly as a yearly total, less what the desk already gets | Treats the dispatcher as a member of the public: 100 mrem a year (10 CFR 20.1301), less the existing desk dose of about 23 mrem a year (monitor location 14: 5.4, 6.1, 5.8 over three quarters), over 96 moves. That leaves about 0.80 mrem a move. Adds all five route steps, not only the hold. Also checks 2 mrem in any one hour. Cutting the 23 to about 5.5 for working hours only is fine if argued (about 0.98 mrem a move). |
| c5 | 7 | Sizes side, lid and bottom separately, each to its own limit | Side is set mainly by the dispatcher. Lid is set by technician dose (500 mrem a year each, 64 moves each, using the route sketch times over the lid and beside the cask). Bottom is set by the High Radiation Area limit, 100 mrem/h at 30 cm, which the worker states as a number. Final thicknesses differ accordingly, with more lead in the lid than in the bottom. |
| c6 | 9 | The chosen thicknesses really do meet every dose limit at the stated minimum cooling time | Compare with the check figures in 'answers', adjusting by the rules there. With factor and 95% lead included: dispatcher total at or under 100 mrem a year, technicians at or under 500, every face at or under 100 mrem/h at 30 cm. Example that passes: 1.5 in tungsten with 3-3/8 in side lead, 5-1/4 lid, 4-3/4 bottom, at 15 h or more. The worker's own dose rates agree with the check figures within 25%. |
| c7 | 8 | Elevator load is added up fully and is at or under 3,000 lb | Adds cask (shells, lead, tungsten at full drawing size), 130 lb fittings, basket about 3 lb, 3% growth, 495 lb cart and 230 lb technician. So the loaded cask can weigh at most 2,275 lb. The worker's cask weight is within 4% of a recalculation from the drawing, and the total is at or under 3,000 lb. Identifies the elevator, not the crane, as the governing limit. |
| c8 | 10 | Shows 12 h cooling cannot be met by anything deliverable, and picks the best way out | Compares lead only with tungsten sets A, B and C on weight, cooling time, price and date. Finds lead only too heavy even at 20 h, and that none of the choices inside the \$40,000 and the 22 March date works at 12 h. Recommends set B (1.5 in wall) with a minimum cool between 15 and 20 h (14 h if the arithmetic holds). Set A at 18.5 to 20 h earns full points only if its small margin before the truck is stated and accepted with a reason. |
| c9 | 6 | Sees that extra cooling costs no product, because the truck leaves at a fixed time | States that the truck leaves 46 h after shutdown whatever happens, so Lu-177 decays the same amount in the pool or in the cell, and Adam's 0.4% an hour loss is not real. The true cost is schedule slack: 20 h is the latest cool (46 less 26 h of fixed steps), and the chosen time leaves a stated number of hours (4 h at 16 h). |
| c10 | 5 | Works out delivery dates for the tungsten options from the 20 October order | Set B: 11 weeks, then 7 in the shop and 1 to ship, arrives about 2 March 2027, some 3 weeks early. Set C: 22 + 7 + 1 weeks, arrives about 18 May, 8 weeks late, worth roughly \$0.8 million in lost batches, and \$9,900 over the contingency. Set B at \$34,700 (or \$35,680 with the lapped joint) is inside \$40,000. |
| c11 | 8 | The drawing removes straight gaps through the shield at the lid and the drain | Lid plug is stepped (or tapered with a step) so no straight line runs from the cavity out through the gap. Drain has an offset, bend or helix, or a shield plug or shadow block, so no straight line runs out, and still drains by gravity with the cask upright. The note ties this to TC-1, where the drain reads over 4 times the side and the lid edge over 2 times the lid center, and says what that would do here (a straight drain would pass 100 mrem/h at 30 cm). |
| c12 | 7 | The DXF measures true to scale and a shop could build the shield from it | Opened in a CAD viewer, shell diameter, lead and tungsten thicknesses and height scale to the written dimensions and match the note and workbook. Shows the centerline section, drain view, every shield part with material and thickness, 5.00 x 15.50 in cavity, weight table, center of gravity and title block WSS-1304-GA. OD is at most 20 in and height at most 30 in. Text and lines are clean, with nothing overlapping. |
| c13 | 5 | Julie's page tells her plainly what changes for her, and could be forwarded unedited | One page with no shielding jargon. Says the aluminum, not the lutetium, drives the design. Gives the minimum cooling time as a firm rule, not a target. Gives the tungsten cost against her \$40,000, the elevator margin, the arrival date, the fact that the truck is still made, and what she must approve and by when. Corrects her and Walter politely. |

Fatal mistakes:

- The shield is sized for Lu-177 and the ytterbium nuclides only, leaving out the Na-24 made in the aluminum. Such a cask would give many times the allowed dose.
- The recommended cask, cart and technician together exceed the 3,000 lb elevator rating by more than 100 lb on recalculation, or the work tells the customer to overload the elevator.
- The recommended cask and cooling time would give the dispatcher well over 100 mrem a year (above 130 by the check figures) and the work presents this as acceptable.
- No drawing is supplied, or no shield thicknesses are stated.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
