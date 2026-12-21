# Design a moving-wire laser enamel stripping station

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › demanding assignment for O\*NET task 18190

> **O\*NET task:** Design laser machining equipment for purposes such as high-speed ablation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a four-sided laser station that strips enamel from moving copper wire, with calculations, arrangement drawing, scan recipe and a short design note. |
|:---|:---|
| Employer (invented) | Kessling Drive Systems, Columbia e-Drive Plant, Columbia, SC |
| To hand over | Excel design workbook, DXF arrangement drawing with PDF plot, CSV scan recipe, and design note of up to four pages |
| Time a person needs from scratch | **72 hours** (three estimates: 66, 72, 76) |
| Left for a person after the AI | **3 hours 5 minutes**, so 95.7% of a person's time is saved (three judges: 1 hour 40 minutes, 3 hours 5 minutes, 3 hours 10 minutes) |
| Mistakes that matter | **6**, and 3 harmless slips |
| The AI worked for | 42 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carolyn Maldonado, Laser Process Equipment, Kessling Drive Systems  
> **To:** Hassan Novak  
> **Date:** Monday, April 13, 2026  
> **Subject:** ST-030 enamel strip station, design needed for Cell 4
>
> Hassan,
>
> We are building the Cell 4 strip station ourselves and I'd like you to do the optical and machine design. Alejandra freezes the Cell 4 concept on Thursday, April 23. Purchasing places the long-lead orders from your parts list the next day, and Anthony starts detailing from your drawing.
>
> The job is to take the enamel off the 5.00 x 1.80 hairpin wire with lasers, all the way round, while the wire keeps moving. The requirements are in ES-4417. The Musts are settled and I won't reopen them. If you can't give Alejandra all of the Shoulds, tell her which ones go, why, and what it would take to get each one back.
>
> Please send me:
>
> 1. **strip_station_design.xlsx**. Your working: spot and pulse settings, enamel removal, time per head, the running of a full kit from the sequence file, checks against each Must, and a priced parts list. Keep the formulas live. Dwight will want to change the enamel build or the pulse energy and see what happens.
> 2. **ST-030_arrangement.dxf**, full size in mm, with a **PDF** plot of it. Plan, elevation and end view of the station in the LY-0430 space, plus an enlarged section of the wire showing what each beam covers. Anthony should be able to place every head, guide, dump, nozzle and guard from it without asking you.
> 3. **scan_recipe.csv**, the first recipe we will load, for both zone lengths and all heads, in the CS-0192 format.
> 4. **design_note**, Word or PDF, four pages at most. The design you chose, what you turned down and why, laser safety and fume, and what we should prove on the bench before we cut metal. Alejandra, Laura and Lisa Stevens will all read this one. Lisa signs from it.
>
> I want one design, not a list of options.
>
> Dwight's February trials are in the folder, along with the wire drawing, the approved equipment list, Anthony's space drawing, the feed position log and Roger's mail about what went wrong on Line 1. Use what is on the approved list as it stands. There is no time to go back for new quotes.
>
> Where you have had to assume something, write it down where I'll see it.
>
> Thanks,  
> Carolyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AEL-07\_approved\_equipment\_list.xlsx](inputs/AEL-07_approved_equipment_list.xlsx) · Excel workbook, 12 KB
- [CS-0192\_scan\_recipe\_format.txt](inputs/CS-0192_scan_recipe_format.txt) · text, 2 KB
- [ES-4417\_revC\_strip\_station\_requirements.docx](inputs/ES-4417_revC_strip_station_requirements.docx) · Word document, 40 KB
- [LY-0430\_revA\_cell4\_ST-030\_space.dxf](inputs/LY-0430_revA_cell4_ST-030_space.dxf) · CAD drawing (DXF), 63 KB
- [PL-2603\_enamel\_ablation\_trials.xlsx](inputs/PL-2603_enamel_ablation_trials.xlsx) · Excel workbook, 20 KB
- [RE\_Line\_1\_stripper\_2025\_failures.eml](inputs/RE_Line_1_stripper_2025_failures.eml) · email, 2 KB
- [WD-20871\_rev\_B\_magnet\_wire.pdf](inputs/WD-20871_rev_B_magnet_wire.pdf) · PDF, 6 KB
- [kit\_8L48S\_feed\_sequence.csv](inputs/kit_8L48S_feed_sequence.csv) · CSV table, 8 KB
- [wire\_position\_2026-03-18.csv](inputs/wire_position_2026-03-18.csv) · CSV table, 53 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [design\_note.docx](output/design_note.docx) · Word document, 176 KB
- [scan\_recipe.csv](output/scan_recipe.csv) · CSV table, 52 KB
- [ST-030\_arrangement.dxf](output/ST-030_arrangement.dxf) · CAD drawing (DXF), 413 KB
- [ST-030\_arrangement.pdf](output/ST-030_arrangement.pdf) · PDF, 5.6 MB
- [strip\_station\_design.xlsx](output/strip_station_design.xlsx) · Excel workbook, 674 KB

ST-030\_arrangement.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ST-030_arrangement.dxf, page 1" width="420"></a>

ST-030\_arrangement.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="ST-030_arrangement.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="ST-030_arrangement.pdf, page 2" width="420"></a>

design\_note.docx:

<a href="preview/4.webp"><img src="preview/4.webp" alt="design_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Carolyn,
>
> The ST-030 design is ready: the workbook, the drawing (DXF and a two-sheet PDF), the recipe and the design note.
>
> **Design:** two L500 lasers feed four scan heads set at 45° round the wire, each pair sharing a laser through a beam switch. The wire runs at 415 mm/s, slowing to 160 mm/s for the two lead runs. A kit takes 219 s against 225 s. Purchased equipment is \$523,000 against \$540,000.
>
> **Musts:** on paper the design meets them, with three you should know about:
> - **M3, edge position:** this is the tightest. About 10 zones a kit, next to the lead runs, meet the 0.40 mm limit in the worst case only after the heads are trimmed on a first strip.
> - **M9, Class 1:** this has to be measured. My estimate of light out of a wire port is about a quarter of the limit, which is not enough for Lisa to sign on.
> - **M11, approved list:** AEL-07 has no turning mirrors or beam tubes, and the switches need them. I treated them as made in house.
>
> **Shoulds:**
>
> | Should | Result | What it takes to get it back |
> |---|---|---|
> | S1, one wire speed | Lost | One laser per head, each about 1.3 times faster than an L500; none on AEL-07 |
> | S2, half rate with a laser out | Lost | A third L500 in place, about \$111,000 more |
> | S3, parts common with Line 1 | Scan heads only | Relaxing M5 to at least 265 s |
> | S4, 176 s kit | Lost | A second station or a faster laser |
>
> **Before April 24:** Dwight should run bench test 1. It uses the evaluation laser with the expander taken out. Our pulses are closer together than any he tried. If the enamel needs five passes instead of four, the kit time fails. The laser setting can only lie between 1.52 and 1.59 mJ.
>
> **Other assumptions to check:**
> - Sizes marked A on the drawing are mine, because AEL-07 gives none. Anthony needs the makers' outline drawings before he details those parts.
> - A. Cruz should confirm two readings of CS-0192 before the recipe is loaded: which way z runs, and whether one line position can have several rows.
> - The list of what is in the fume comes from general chemistry. Nobody has sampled our wire.
>
> The full list is on the Assumptions sheet. I left the drawing number, "Drawn" and "Checked" blank.
>
> **Questions for you:**
> 1. Can the mirrors and beam tubes count as made in house? If not, M11 needs your ruling. \$17,000 is left in the budget.
> 2. Will you buy one spare L500 (\$86,400, spares budget)? Without it, a dead laser stops the line for 12 weeks.
>
> Files are in output/:
> - strip_station_design.xlsx
> - ST-030_arrangement.dxf
> - ST-030_arrangement.pdf
> - scan_recipe.csv
> - design_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 40 minutes**. The design is sound, complete and within budget, and its main risks are openly stated. But one mandatory limit is wrongly shown as met, and the drawing conflicts with the guard and the safety statement people will sign.
  - Correct the worst strip-edge figure in the workbook and design note: it exceeds the 0.35 mm limit after lead runs unless the heads are trimmed, so say so. (30 minutes)
  - Shorten or move the beam dump plates for heads 1 and 4, which are drawn through the guard's end walls, then update the drawing, placement table and PDF. (30 minutes)
  - Close the 2 mm gap drawn at each wire port, or reword the safety section, so the safety officer signs for what is actually drawn. (15 minutes)
  - State that the 79 K heating figure is probably low, because the trials counted light that missed the wire, and that the margin depends on bench test 3. (15 minutes)
  - Correct what it takes to share Line 1 parts: 265 s covers only the shorter lens, while using Line 1's lasers and lenses together needs roughly 530 s. (10 minutes)
- **3 hours 5 minutes** (counts). The design is sound, complete and mostly honest about its risks. But one compulsory limit is wrongly shown as met, two parts run into the guard walls, and the safety text describes something not drawn.
  - Correct the strip-edge position sum, which leaves out a case and really exceeds the 0.35 mm limit, then show in workbook, note and message that it passes only after trimming. (60 minutes)
  - Move or shorten the beam dump plates for heads 1 and 4, drawn running into the guard's end walls, and update both drawing files, the position table and the no-clash statement. (45 minutes)
  - Close the 2 mm gap drawn between each wire port and the neighboring machine, or rewrite the safety section, so the safety officer signs for what is actually drawn. (30 minutes)
  - State that the 79 K heating figure is probably low, because the trials counted light that missed the wire, and make the bench heat test decide whether the limit is met. (25 minutes)
  - Give the encoder wheels real running clearance by setting a smaller maximum size or shifting them, and correct the 40 mm free space quoted in the workbook. (15 minutes)
  - Correct what sharing parts with Line 1 would cost: 265 s covers only the lens, while using its lasers and lenses together needs roughly 530 s. (10 minutes)
- **3 hours 10 minutes**. The design is sound, complete and candid about most risks. But one mandatory accuracy limit is wrongly shown as met, two plates are drawn through walls, and the safety text does not match the drawing people will build from.
  - Rework the strip-edge accuracy figure to include the missed case, then bring it back inside the 0.35 mm limit or state plainly that it depends on the set-up trim. (75 minutes)
  - Move or shorten the beam-stopping plates at heads 1 and 4 so they clear the enclosure's end walls, and update the drawing, its table and the PDF. (40 minutes)
  - Close the 2 mm gap drawn at both wire openings, or correct the safety section, so the safety officer signs for what is actually drawn. (25 minutes)
  - State that the 79-degree heating figure is probably low, because the trials counted light that missed the wire, and correct the claimed margin. (25 minutes)
  - Give the measuring wheels running clearance on the drawing by reducing their maximum size, and correct the stated free space. (15 minutes)
  - Correct the message on sharing Line 1 parts: 265 seconds covers only the lens, and using both lasers and lenses takes about 530 seconds. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The work says the worst strip edge is 0.345 mm from nominal, inside the 0.35 mm limit. Its formula skips a case that occurs at the first head just after a lead run. Including it gives at least 0.353 mm, and about 0.38 mm line by line. *(fact or figure)*
2. The beam dump plates for heads 1 and 4 are drawn running through the end walls of the guard, yet the workbook says every part was checked and nothing clashes. The plates must be moved or cut before detailing. *(does not work)*
3. The message says sharing parts with Line 1 returns if the kit limit is relaxed to 265 s. That covers only the shorter lens with the new lasers. Using Line 1's lasers and lenses together would take roughly 530 s. *(reasoning or advice)*
4. The safety section says each wire port butts against the neighboring machine's guide, so nobody can reach the opening. The drawing's coordinates leave a 2 mm open gap at both ends, so the safety officer would sign on something not drawn. *(fact or figure)*
5. The 79 K heating figure comes from trials that counted light missing the wire. This design puts all its light on the wire, so real heating will be higher. The 21 % margin is overstated and the work does not say so. *(reasoning or advice)*
6. The workbook's feed-speed check rejects only 200 to 320 mm/s, and its wire-movement figures stay fixed. The log shows the wire also shaking more at 480 mm/s, so someone who speeds up the line can get a false pass. *(does not work)*

Slips that would do no harm:

1. The encoder wheels have no running clearance. The workbook says 40 mm is free, but the drawing leaves exactly 38 mm for wheels of up to 38 mm, touching the guide's envelope on one side and the beam field on the other. *(fact or figure)*
2. The drawing and workbook give the longest unsupported wire span as 260 mm. The span from the last guide to the cutter's fixed guide is 264 mm. *(fact or figure)*
3. The message says the laser pulses are closer together than any tried in the trials. The trials did try closer spacing when testing for charred edges. The design note says it correctly: closer than any tried for depth or copper. *(wording)*

The verdict: A well-reasoned, affordable four-head design with live calculations and mostly frank warnings. However, one edge-position limit it claims to meet is actually missed, two dump plates cut through the guard walls, and some safety, heating and trade-off statements need correcting before sign-off.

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
| What it does best | It derives a workable four-head, two-laser design from the trial data and proves the timing of every zone across three full kits. | It settles on one buildable design that fits laser, timing, space and budget limits together, backed by live calculations and targeted bench tests. | It reaches one workable, affordable design by simulating every zone of three kits, and says plainly which wishes are lost and what must be tested. |
| What holds it back | Its tightest claims are overstated: edge position slightly exceeds the limit, and two dump plates cut through guard walls despite a "no clash" statement. | Some pass claims are too confident: worst strip edge slightly exceeds its limit, and two dump plates are drawn through the guard walls. | It claims passes it has not earned: worst edge position slightly exceeds its limit, and two dump plates run through the guard despite a "no clash" statement. |
| Why this grade | The core design is sound, within budget and time, and unusually well worked and explained. The edge, clash and port-gap errors are real but can be fixed in detailing, and most professionals would miss more. | The core design works on paper and is honest about thin margins, lost wishes and tests needed before ordering. The edge-position, guard-clash and wire-port errors are real but can be fixed before detailing without changing the concept. | The core design, equipment order and budget hold up, and it handles traps many engineers would miss. The edge-position miss, dump plate clash and port gap need correcting, but can be fixed before detailing without changing the concept. |

<details>
<summary>1 report that did not hold when checked</summary>

- The L500's +/-3 % pulse energy stability is applied only upward, for copper melting. It is never applied downward, for enamel removal at the 90 % energy level. With -3 % included, 1.55 mJ no longer clears the greatest enamel build in four passes by the workbook's own test. The stated setting window of 1.52 to 1.59 mJ is too wide at the bottom.
  - Dropped: M6 defines the test at 90 % energy. Pulse scatter averages over many pulses for depth but not for melting, so upward-only use is sound.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted the trial data: spot 0.103 mm, threshold 1.30 J/cm2, remelt ceiling 10.06 J/cm2, 0.83 um taper per um of spot. All agree with the workbook.
- Recalculated spot (0.192 mm), transmission (0.886), energy at the wire (1.37 mJ), fluence, pitches and mean power. All correct.
- Kit length is 79,104 mm. My kit time with ramps and two 23 s lead runs is 218.9 s, which agrees.
- Checked the shared-laser job tables for A and B over three kits. No late jobs; least time to spare is 0.041 s.
- Recipe: 1,136 rows, 142 per head and zone type, alternating direction, right zone lengths, u signs right for all four roll angles, edge-correction sign consistent with z toward ST-040.
- Ran my own line-by-line depth check at 90 % energy with worst shift and twist. Lowest depth / enamel was about 1.03, so the enamel clears.
- Wire log by speed: 415 and 160 mm/s are in quiet regions. The shift inputs of 0.137 and 0.162 mm are confirmed.
- Recalculated the workbook in LibreOffice with changed energy, build, passes and feed. It stays live with no formula errors, but the feed-speed check passes 480 mm/s.
- Parts list: every price matches AEL-07 and the total is \$523,000.
- Measured the DXF: head, guide, field and guard positions match the table and LY-0430. Dumps H1 and H4 run into the guard end walls.
- Recalculated the 'what it takes' figures for the Shoulds. S3 is wrong when its three parts are combined.
- Checked the fume mass, air speed, HCN/CO scaling, Class 1 limit, air-change time and L500 delivery date. All correct.
- Looked at both PDF sheets and the first two note pages. They are legible, and the note is within four pages.

Inspector 2:

- Rebuilt the kit from the sequence file: 204 conductors, 79,104 mm, 180 zones of 18 mm and 24 of 31 mm. Matches the workbook.
- Simulated three kits with both shared lasers: 218.93 s per kit, no unfinished jobs, 0.041 s least spare. Matches.
- Refitted the craters, removal law, tilt, copper ceiling, taper and edge heat from PL-2603. The spot, threshold, 10.06 J/cm2 ceiling and 78.6 K all hold.
- Added up the parts list against AEL-07: prices are right and the total is \$523,000.
- Checked all 1,136 recipe rows: 142 per head and zone type, u ranges and signs right for each roll, directions alternate, zone lengths exact, lean correction has the right sign.
- Recomputed edge position for every zone and head from the recipe and the feed profile: one case is missing from the workbook's M3 check.
- Recalculated the workbook in LibreOffice with changed enamel build, pulse energy, energy floor and lead speed: formulas are live and no formula errors appeared.
- Measured the DXF: dimensions, head positions, 120 mm clearance and 624 mm reach agree with the workbook and LY-0430. Small clearance issues at the ports and encoder.
- Checked the feed log at each speed: shift and twist allowances are about right, and the 220 to 300 mm/s band is real.
- Checked the Class 1 limit, fume arithmetic, lead-time date and Should cost figures: they reproduce.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO USE. The reference below is one good answer. Others pass if they meet every Must by the same checks. Times vary by about 5 % with scan settings.
   - The work **agrees**
2. PROCESS. Peak fluence F = 2E/(pi w^2). Crater fit (diameter squared against log energy) gives w = 51.6 um, threshold 1.7 J/cm2 at one pulse and 1.3 at ten. Removal fit: depth per pass = (pi w^2/4) x 3.4 um x [ln(F cos(angle)/1.3)]^2 / (pulse pitch x line pitch). Most enamel per joule is at about e^2 x 1.3 = 9.6 J/cm2, just under copper damage at about 10.2. Beam angles of 60 degrees or more leave residue above 5 % whatever the passes. Spot diameter = 4 M2 wavelength f/(pi D) = 1.341/D mm for L500 with F330, D in mm.
   - The work **agrees**
3. REFERENCE DESIGN. Two L500, each with one expander and one BS2 switch, four SH20 heads, four F330 lenses, heads at rolls 45, 135, 225, 315 degrees. Set A: x1.4 expander, D 7.0 mm, spot 192 um, 1.55 mJ at the laser, 1.39 mJ at the work (x 0.895), F 9.6 J/cm2 (9.9 with +3 %), 323 kHz, 7.0 m/s, pulse pitch 21.7 um, line pitch 96 um, 29 lines, 148 line-passes in total. Set B: x1.2, spot 224 um, 2.0 mJ, F 9.1, 250 kHz, 5.9 m/s, line pitch 89 um, 31 lines, 4 to 5 passes, 129 line-passes. Depth per pass in the worst case is 23 um (A) or 29 um (B) at 45 degrees, 36 or 44 um square-on. The thick corner enamel sits where the beam is square-on, which is why this layout balances. Time per head: 0.44 s for 18 mm zones, 0.72 to 0.73 s for 31 mm. Rayleigh length is 9 to 12 mm, so focus error of about 2.4 mm costs under 7 % fluence. Energy is about 38 J per mm of zone, giving about 83 K rise against 100 K. Edge taper is about 0.16 to 0.19 mm. Enamel outside size 5.23 x 2.03 mm; the middle of each wide face is at u = 0.64 mm and of each narrow face at u = 1.77 mm on the other side (bare copper), corner at 1.13 mm.
   - The work **agrees**
4. KIT. 204 pieces, 79,104 mm: 60 each of 392, 408, 424 mm, and 24 leads of 236 mm in two runs of 12. 180 zones of 18 mm, 24 of 31 mm. Head axes for example at x = 140, 335, 635, 830 mm. Pair 1 and 2 on laser A, pair 3 and 4 on laser B. At 430 mm/s for U types and 155 mm/s for leads, kit time is about 213 s. Time in the field is 202/430 = 0.47 s and 189/155 = 1.22 s. Two jobs plus change-overs take 0.91 s against a shortest gap of 392/430 = 0.912 s. Kit time against pair spacing, best speeds: 165 mm 224 s, 180 mm 217 s, 190 mm 211 s, 200 mm 214 s, 210 mm 220 s, 220 mm 226 s, 280 mm 255 s. Four axes at even 280 mm spacing with any pairing miss 225 s. If head time is 0.47 s the kit takes about 226 s, so there is little to spare. Encoder error of 0.03 % over 690 mm is 0.21 mm, inside 0.40 mm. Extra guides fit at about x = 485 and 965 mm.
   - The work **agrees**
5. STRAY LIGHT. A zone followed to the edge of the 220 mm field puts the beam 101 mm off axis at 17 degrees. It lands 384 x tan 17 = 117 mm further on at the level of the facing lens: 218 mm from its own axis. Add 60 mm lens radius: about 280 mm.
   - The work **agrees**
6. WHAT FAILS. Heads square to faces on L500 and F330: wide face 0.58 s, or 0.52 s if the narrow-side heads take more of the corners, narrow 0.28 to 0.36 s; kit about 251 s, or about 230 s at very best, and side heads need 806 mm. F254: field time (160-18)/415 = 0.34 s. One L200 per head: about 1.0 s. C400: residue 7 to 8 % and no approved optics. L1000: see complications. Two heads: two corners are edge-on. Three heads at 120 degrees: 60 degree angles leave residue. Six heads: USD 610,000 to 680,000.
   - The work **agrees**
7. COST. Lasers 172,800; heads 58,400; cards 19,200; lenses 18,800; expanders 3,300; switches 24,800; cover glass 7,800; nozzles 3,400; extractor 33,500; mounts 15,600; four dumps 3,600; two guides 6,200; encoder 6,400; enclosure 44,000; two ports 5,400; frame 29,500; safety PLC 27,800; chiller 14,900; camera 24,500. Total 519,900 against 540,000. SH14 is not allowed because its 300 W limit is below the roughly 480 W reaching it. Longest lead time is L500, 12 weeks.
   - The work **differs, and the work is right**: \$523,000 includes a third wire guide at \$3,100; all prices match the approved list.
8. BENCH PROOF worth naming: stripping on moving wire at 430 mm/s, residue at 45 degrees with the field edge added, laser sharing on a mixed-length run, edge heat with four heads, wire movement with the added guide, light leakage at the ports. Equal choices are fine.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Rolls other than 45 degrees that keep all angles at about 55 degrees or less; pair spacing of about 600 mm; opposite or neighboring heads paired on a laser; different speeds for each U length; different order of heads along the wire.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Field time, not laser power, rules out the usual layout of one head square to each face. Needs the lens field (AEL-07), zone and conductor lengths (kit sequence), removal rates (PL-2603) and M5 together. A professional finds the 5 mm face head needs 0.52 to 0.60 s against at most 0.49 s in the field and rolls the heads to face the corners, so each does a quarter.
- Two heads share a laser and the zones arrive at uneven spacing (392, 408, 424, 236 mm). Only some axis spacings avoid a clash at speed. A professional draws the timeline for every length and places each pair about 195 mm apart.
- That short spacing conflicts with keeping stray beams out of the other heads, which needs about 280 mm. A professional pairs heads on the same laser at about 195 mm, because the closed switch port protects the laser, and keeps the two pairs about 290 to 300 mm apart. Roger's mail gives the evidence; the maker's explanation is incomplete.
- Lead conductors are short (236 mm) and have long zones (31 mm), so at one constant speed they would set the pace of the kit. A professional slows the wire for them, counts the length of the station in the slow time and avoids the 220 to 300 mm/s band where the wire shakes.
- Trial pulse energies belong to a 103 um spot and were measured at the work. A professional converts to fluence, then to the new spot, then back through the losses to a laser setting, between removal at 90 % energy on a tilted face and copper damage at full energy on a square-on corner.
- The 1 kW laser looks like the answer to speed but only gives full power at 10 mJ and 100 kHz. With the spot held under 0.30 mm for edge taper and fluence under the copper limit it can use only about 3.6 mJ, or 360 W.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | Are the enamel threshold, trial spot size and copper limit correctly extracted from Dwight's trials as peak fluence? | Workbook gets, from the crater and removal sheets: trial spot about 103 um diameter (1/e2 radius 50 to 53 um), enamel threshold about 1.3 J/cm2 peak for repeated pulses (1.2 to 1.4; single-pulse value about 1.7 may also be shown), removal constant about 3.4 um (3.1 to 3.7), and copper damage starting between 10.0 and 10.5 J/cm2 peak (0.42 to 0.44 mJ in the trial spot). Average-fluence values are fine if exactly half these and used consistently. |
| c2 | 8 | Do the chosen laser, spot and pulse energy put the right fluence on the wire? | Uses L500 with F330. Peak fluence at the work is 8 to 9.8 J/cm2 after losses of about 10.5 % (transmission about 0.895 with expander, switch, scan head, lens, glass). It stays under 10 J/cm2 with the +3 % pulse variation and the check is shown. Spot is 130 to 300 um and follows from M2, focal length and beam diameter. Typical sets: x1.4 expander, 192 um, 1.45 to 1.55 mJ, 320 to 345 kHz; x1.2, 224 um, 1.9 to 2.0 mJ, 250 to 263 kHz; x1.6, 168 um, 1.15 to 1.2 mJ. The note says the energy scales with spot area, so the trial energy (about 0.4 mJ) cannot be carried over. |
| c3 | 7 | Is removal worked out for the worst case: tilted surface, thickest enamel, 90 % energy, out of focus? | Passes are set at 0.115 mm on flats and 0.140 mm at corners, with energy at 90 %, with the cosine of the beam angle applied to fluence (45 degree depth per pass about 0.65 to 0.70 of square-on), plus the 17 degree field-edge angle and some loss for focus. Passes change from line to line across the wire (for example 4 and 5, or 5 and 6) instead of one number everywhere. Pulse pitch is at least 0.10 and line pitch at most 0.50 of the spot. |
| c4 | 11 | Do four heads face the corners (about 45 degrees), because a wide-face head runs out of field time? | Four heads, each looking at one corner (roll about 45, 135, 225, 315; any roll that keeps every surface within about 55 degrees of a beam is fine). The note or workbook shows the reason with numbers: at 415 mm/s or more an 18 mm zone is wholly inside the 220 mm field for at most about 0.49 s; a head square to the 5 mm face needs about 0.52 to 0.60 s, while a corner head needs about 0.44 s because the four share the work equally. Also notes that square-on side heads need 806 mm (384+92+210+120) against 700 and 760 mm available, or that two heads cannot reach all corners. |
| c5 | 7 | Is time per head per zone complete and about right? | Time = sum over lines of passes x (zone length / scan speed + end-of-line time). Includes end-of-line time from the SH20 table (about 0.40 to 0.45 ms at 6 to 8 m/s), overscan at both sides for wire position (about 0.1 to 0.2 mm) and corner passes. For corner-facing heads on L500: 0.42 to 0.47 s for the 18 mm zone and 0.68 to 0.77 s for the 31 mm zone. Compared with the time the whole zone is in the field: (220 - zone length) / wire speed. |
| c6 | 10 | Does the sharing of each laser between two heads work in time for every conductor length? | Shows by timeline or simulation that the two heads on one laser never need it together, for zone spacings of 392, 408, 424 and 236 mm, including the 12 ms change-over. Their axis spacing along the wire is in the range that works, about 180 to 210 mm (best about 190 to 200). 165 to 218 mm passes at the fastest settings. About 600 mm also works. Spacing of 280 to 300 mm between heads on the same laser does not work at the needed speed and earns nothing here. |
| c7 | 7 | Are the lead conductors handled by slowing the wire, with a correct full-kit time? | Wire runs about 415 to 435 mm/s for U types and about 145 to 165 mm/s while 31 mm zones are in the station. Kit time is 208 to 225 s, worked from the sequence file, and includes the extra slow length as the two lead runs clear all four heads (about 3 to 4 s per run) and ramps. Lead speed avoids 220 to 300 mm/s, where the position log shows 0.22 to 0.39 mm of wire movement. Slowing needs less money than sizing the machine for 24 leads. |
| c8 | 9 | Is laser light passing or bouncing off the wire kept out of heads fed by the other laser? | States that overscan passes the wire and reaches the opposite head, and that bare copper acts as a mirror (from a face at 45 degrees it goes towards the neighboring head). Heads on different lasers are at least about 280 mm apart along the wire with F330, or an equal dump or shutter is drawn; heads on one laser are protected by the closed switch port. Dumps are placed where the beams land. Says the Line 1 isolator failures fit head 1 firing into open head 2 opposite, and that Roger's power cut and order change happened together, so the cause is not proved. |
| c9 | 6 | Does the arrangement drawing fit the LY-0430 space with correct dimensions? | DXF opens at full size in mm. Lens front is 384 mm from the wire, head length 92+210 mm plus 120 mm clear behind; corner-facing heads then reach about 610 to 630 mm sideways and above/below, inside 700 (aisle), 760 (column) and 1150 (floor). All four head axes lie in x = about 110 to 1070 so every 220 mm field is clear of fixed guides. An added guide stands between the two head pairs, outside all fields, and free spans are no more than about 480 to 500 mm. Positions agree with the workbook and recipe. |
| c10 | 5 | Could Anthony detail the station from the drawing alone? | Plan, elevation, end view and enlarged wire section all present and legible, on layers, with dimensions from the datum to every head, guide, dump, nozzle, port and guard. The wire section shows each beam's width, angle and which surface it covers, overlapping at the middle of each face. PDF is clean, with no overlapping text. |
| c11 | 7 | Would the recipe file run on the card and strip the whole wire? | All heads and both S18 and S31, in CS-0192 columns with HEAD and FEED lines. For corner-facing heads each has lines from about 0.7 to 0.9 mm on one side of u = 0 to about 1.8 to 2.0 mm on the other (30 or so lines), with the sign mirrored correctly between neighboring heads. Long side for rolls 45 and 225 is negative, for 135 and 315 positive. Lines run about +/- 9 mm and +/- 15.5 mm. Adding up the rows gives the workbook's time within 3 %. Laser energy is the laser setting, not the value at the work, and energy x pulse rate is 500 W or less. |
| c12 | 6 | Do the laser safety and fume sections answer Lisa's two questions with specifics? | Wire ports: light-tight labyrinth or tunnel at both ends with no straight or single-bounce path, checked by measurement, plus interlocked doors that stop emission and windows or panels rated at 1064 nm. Fume: names hydrogen cyanide and carbon monoxide among the gases from burning polyamide-imide, plus nitrogen oxides or aromatic vapors and fine carbon particles; capture at each head, HEPA plus carbon, flow interlock, and air testing because carbon does not hold carbon monoxide. Upward-looking heads get air jets and shorter glass-change intervals (Line 1: every 2 shifts). |
| c13 | 7 | Does the note say plainly which Shoulds are dropped, why, and what each would cost to recover? | S1 dropped: a constant speed must be 352 mm/s or more, when a 31 mm zone is in the field about 0.54 s but needs about 0.72 s, so more lasers do not buy it back. S2 dropped: each laser feeds fixed corners, so losing one gives no good wire; the practical cover is a spare L500 at USD 86,400, outside the purchase limit. S3: SH20 heads are common, L200 and F254 are not (L200 about 1.0 s per head; F254 field allows about 0.34 s). S4 dropped: even four L500s (about USD 670,000) reach only about 190 to 200 s. Priced list is USD 505,000 to 540,000. |
| c14 | 4 | Does changing an input in the workbook change the results right through? | Changing enamel build, pulse energy or wire speed in an input cell changes passes or depth margin, head times, the field and laser-sharing checks and the kit result or pass/fail flags. Assumptions are listed in one place. A pasted simulation is fine if a live check shows when it no longer holds. |

Fatal mistakes:

- Some part of the wire's surface, such as two corners, is never reached by a beam within 60 degrees of square-on.
- The recipe's fluence on the wire is above 10.5 J/cm2 peak, so it melts copper, or too low to clear the enamel in the passes given.
- The zone leaves the scan field, or the shared laser is needed at two heads at once, at the programmed speed, and the work claims it passes.
- The design relies on stopping the wire, or on equipment that is not on the approved list.
- The drawing or the scan recipe is missing or cannot be opened.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
