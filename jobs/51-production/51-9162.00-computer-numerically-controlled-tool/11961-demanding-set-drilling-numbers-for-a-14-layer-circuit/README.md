# Set drilling numbers for a 14-layer circuit board

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › demanding assignment for O\*NET task 11961

> **O\*NET task:** Analyze job orders, drawings, blueprints, specifications, printed circuit board pattern films, and design data to calculate dimensions, tool selection, machine speeds, and feed rates.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out drill sizes, speeds, feeds, depths and panel scaling for a circuit board drilling job, and write the customer a one-page note. |
|:---|:---|
| Employer (invented) | Torresdale Drill & Rout, Inc., Philadelphia, PA |
| To hand over | Excel workbook and one-page Word note to the customer |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **15 minutes**, so 98.2% of a person's time is saved (three judges: 10 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Frank Robertson <frank@torresdaledrill.com>  
> **To:** Jin Webb <jin@torresdaledrill.com>  
> **Date:** Monday, April 13, 2026, 7:52 AM  
> **Subject:** Brandywine 7714, need the numbers
>
> Morning Jin,
>
> The Brandywine midplane finally came through. 24 panels, 14 layers, on the truck to us tomorrow. Regina wants first drill back Friday, and then we see them again for backdrill and again for final rout. Everything she sent is in the folder, plus our drill room sheet and Brandon's crib count from Friday.
>
> Can you work up the numbers for all three trips? Brandon keys straight off what you give him, so I'd like it final.
>
> Two things from you:
>
> 1. An Excel workbook (.xlsx). One line for every tool we'll run: what size we drill with from what's in the crib, which machine, rpm, infeed, hits, how many drills to pull, and depth wherever it's depth work. Same for the rout bits. Also which panels run on which scale factors. Put your working in there too, so I can see how you got the sizes and that the holes land on the pads. I'm going to get asked.
>
> 2. A one-page Word note (.docx) to Regina that I can forward as is. Tell her how we're running it and what we need from her, if anything, and by when. She's good but she's busy, so keep it plain.
>
> No need to write any programs yet, I'll have you do those once the numbers are settled. Don't worry about pricing, that's done.
>
> I'm at the dentist until about 11 and then around the rest of the day. No rush this minute, but Brandon would love to set up first thing tomorrow.
>
> Thanks,  
> Frank

Files that came with it ([all of them as text](inputs-as-text.md)):

- [7714D\_films\_and\_drill\_data.zip](inputs/7714D_films_and_drill_data.zip) · ZIP archive, 122 KB
- [BMI-7714\_revD\_print.pdf](inputs/BMI-7714_revD_print.pdf) · PDF, 143 KB
- [DR-07\_drill\_room\_sheet\_rev9.docx](inputs/DR-07_drill_room_sheet_rev9.docx) · Word document, 38 KB
- [HX8-PCB-04\_connector\_board\_spec.pdf](inputs/HX8-PCB-04_connector_board_spec.pdf) · PDF, 4 KB
- [MS-26-131\_microsection\_report.pdf](inputs/MS-26-131_microsection_report.pdf) · PDF, 4 KB
- [PO\_BMI-26-0418\_drill\_and\_rout.pdf](inputs/PO_BMI-26-0418_drill_and_rout.pdf) · PDF, 4 KB
- [RE\_7714\_midplane\_questions.eml](inputs/RE_7714_midplane_questions.eml) · email, 2 KB
- [tool\_crib\_count\_2026-04-10.xlsx](inputs/tool_crib_count_2026-04-10.xlsx) · Excel workbook, 9 KB
- [xray\_panel\_targets\_7714.csv](inputs/xray_panel_targets_7714.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [7714\_drill\_and\_rout\_numbers.xlsx](output/7714_drill_and_rout_numbers.xlsx) · Excel workbook, 50 KB
- [7714\_note\_to\_Regina.docx](output/7714_note_to_Regina.docx) · Word document, 38 KB

7714\_note\_to\_Regina.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="7714_note_to_Regina.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Frank,
>
> The workbook and the note to Regina are done. Brandon can set up Drill 1 first thing tomorrow. The numbers are final except for the held lines, marked amber on the run sheet.
>
> **Needs you today**
> - **Buy .0110 long-flute drills (0.28 mm, .133 flute or more).** We need 118 and have 80, so get at least 38, on the bench by Wednesday. What we have covers 15 panels. Without more, we miss Friday.
> - **Send Regina the note.** Igor's OK is needed by noon tomorrow, before Drill 2 starts the vias.
>
> **On hold until Brandywine answers**
> - **64 vias per board at U2:** their L5 pads are smaller, so they need a .0098 drill. That is up to 10.6 to 1, past Igor's 10 to 1.
> - **J1/J2 backdrill:** the print leaves at most .044 of plated hole, and the connector spec wants .0472. That is Kestrel's call, and their board takes about a week. First drill isn't affected.
> - **Panel -17:** one x-ray target is about .005 out, and as read the vias run off the pads. Without it we still have 46 boards against 44 owed.
>
> **What you'll get asked about**
> - **Vias are .0110, not .0118.** The .0118 leaves .0007 of ring, and Class 3 wants .001. The .0110 leaves .0011, so there is almost nothing to spare. Each panel has to be zeroed on its own target centre; the offsets are on the Panels tab.
> - **Panel -09 is scribed 4471A but measures like 4471B.** It runs with the B panels on all three trips.
> - **Backdrill is .0276, not the .0295 our rule gives.** The .0295 gets too close to a trace at J5. We need 12 and have 14, so please keep other jobs off them.
> - **Power blades are .0650, not .0669.** The .0669 finishes right at the top limit.
> - **Final rout runs at 1.00000.** Scaled, the B boards come out under size.
>
> **My calls, please check**
> - I used the RO4350B chart column for everything, because every hole cuts that material.
> - T6 and T7 go deeper into the backup than our .020, because their points are longer than that.
> - I slowed the T8 rout infeed to 31 ipm, because our chart only covers profiles.
> - Drill pulls have no breakage allowance.
>
> Files are in output/:
> - 7714_drill_and_rout_numbers.xlsx
> - 7714_note_to_Regina.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. Sizes, speeds, depths, pulls and the customer note are sound and raise the right questions. But one fallback instruction, if the operator follows it, would put holes outside the print's position limit on expensive panels.
  - Correct the Panels tab fallback for Drill 1: if its spindles cannot be offset separately, run one panel at a time, not just move T3 to Drill 2. (10 minutes)
- **15 minutes** (counts). Sizes, speeds, depths, counts and the customer note are sound and usable. But one backup instruction for Drill 1, which the operator could follow tomorrow morning, would put holes outside the print on costly panels.
  - Correct the Panels tab fallback for Drill 1: if its spindles cannot be offset separately, run one panel at a time, because moving only T3 leaves other holes out of position. (15 minutes)
- **15 minutes**. The sizes, speeds, depths and note to Regina are sound. But one backup instruction, which the operator may well follow tomorrow, would put holes outside the print's position limit on some expensive panels.
  - Correct the Panels tab fallback for Drill 1: if its spindles cannot be offset separately, run one panel at a time, not just move the T3 holes. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Panels tab says that if Drill 1's spindles cannot be offset separately, only T3 must move. Zeroed on the pin alone, T5, T6, T7 and T9 land up to .0091 off position on some panels; the print allows .0070. *(reasoning or advice)*

The verdict: A thorough, accurate set of drilling numbers with a clear one-page customer note that catches the mislabelled panel, the bad panel and the connector conflict. One backup instruction for Drill 1 is wrong: following it would put some larger holes outside the print's position limit.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | It catches the job's hidden problems: mis-scribed panel -09, the bad -17 target, small U2 pads, the connector conflict and the drill shortage. | It catches the problems hidden in the files: undersized U2 pads, the mislabelled panel -09, the bad -17 reading, and the J1/J2 backdrill conflict. | It catches the buried problems: 64 undersized via pads, the mislabelled panel, the bad x-ray reading and the print-versus-connector conflict, with working shown. |
| What holds it back | The fallback for Drill 1 without separate spindle offsets moves only T3, which could put other holes outside the print's position limit. | The Drill 1 fallback says only T3 must move, which could put several other holes out of position if the spindles cannot be offset separately. | The fallback for Drill 1 without separate spindle offsets is wrong and could put several larger hole sizes outside the print's position limit. |
| Why this grade | The run sheet is ready to set up from, sizes and depths are backed by working, and real conflicts are held for the right person. The one confirmed error sits in a fallback instruction, not the main plan. | Sizes, speeds, depths and drill counts follow the shop sheet and lab data, with working shown. It finds costly traps many programmers would miss. The one real error sits in a fallback note, not the main plan. | The run sheet can be keyed from directly, and risky items are clearly held. It finds conflicts most programmers would miss. The one real error sits in a backup instruction, used only if the normal setup is impossible. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Scale factors reworked from the x-ray file: load A .99979/.99966, load B (with -09) .99958/.99932, worst left over .00031 and .00028. All match. -09 measures like load B, and the -17 upper right target is .0048 out. Both confirmed.
- Parsed all 14 films and 3 drill files: hole counts match the print. 64 vias per board have .0196 L5 lands, at the U2 coordinates given. The other 1,456 are .0208.
- Via ring: .0110 leaves .0011 and .0118 leaves .0007. The small L5 lands need the .0098 drill, at 10.1 and 10.6 to 1. All confirmed.
- Finished sizes for T1 to T9 at .0010, .0012 and .0016 plate, checked against print limits and crib bins: all in print. .0650 for T5, .0935 for T7 and the .0335 slot drill are sound.
- Slot hits: largest step .0081, so 8 steps and 9 hits, scallop .00043. Correct.
- Backdrill size: nearest copper is the L12 trace at J5, .0237 from hole centre, 36 sites. .0276 passes note 10 and clears the barrel; .0295 and .0256 fail. Confirmed from the film.
- Backdrill depths recalculated from the microsection report, .0014 plate and the 130 degree point: .0672, .0716, .0309 and .0345. All match.
- J1/J2 barrel at print maximum stub is .0435 and .0443 against Halden's .0472. The conflict is real and correctly raised. The standby depths also check.
- rpm, infeed, retract, pecks, hits, drill life and pulls recalculated against DR-07: all match. The T1 shortage is 118 less 80, or 38, and 80 drills cover 15 panels, as stated.
- Flute lengths checked against panel, entry and backup: A04 and A03 are too short, A05 and A02 clear.
- Rout: path length 49.85 in. per board, 108.1 in. per panel, 2 panels per bit, 12 bits, 47 and 31 ipm, corner R.0469. Load B would be undersize if scaled. All correct.
- True position at the worst hole is .0063 against .0070. Confirmed.
- Note to Regina: one page, readable, and its figures and dates agree with the workbook, PO and e-mail. Message claims agree with the files.
- Page images and a fresh render of the workbook: no formula errors, cut-off text or overlaps on the pages viewed.

Inspector 2:

- Scale factors, panel centres and leftover recalculated from the x-ray CSV: A .99979/.99966 and B .99958/.99932, worst leftover .0003. -09 fits load B, and the -17 UR target is .0048 out. All match.
- Hit counts parsed from the three drill files (1520/648/64/112/24/10/8/4/6, backdrill 96 and 192): all match. The 64 small L5 lands (.0196 film) are at the listed U2 coordinates.
- Land sizes, etch and ring budgets worked out from all 14 films: .0118 via fails, .0110 leaves .0011, .0098 is needed on the 64. Agrees.
- Drill edge to nearest foreign copper measured in the Gerbers: agrees. The L12 trace at J5 is .0237 from centre at 36 sites, so .0276 is the only backdrill size in the crib that passes both checks.
- Backdrill tip depths recalculated from the microsection, .0014 plate and the 130 degree point: .0672/.0716/.0309/.0345. All correct, and the stub stays inside .002 to .010.
- J1/J2 barrel length against the Halden .0472 minimum: the conflict is real (.0435/.0443 at most) and is correctly raised.
- Rpm, infeed, life, pecks and pulls recalculated from the DR-07 RO4350B column, per spindle: all match. T1 is 38 drills short.
- Slot step, hits and scallop, flute lengths, finished sizes and crib bins: all correct.
- Rout path length, bit life, bits to pull, notch radius, and board size if the rout were scaled: all correct.
- Fallback zeroing for Drill 1 (Panels tab) tested against print note 5 true position using each panel's actual offset: fails.
- Note to Regina and run sheet checked for page fit, legibility and agreement with the workbook: fine.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All dimensions in inches. 1 mil = .001.
   - The work **agrees**
2. SCALE. Factor = measured target span / CAD span (16 in X, 22 in Y), averaged over the group. Group A = panels 01-08, 10, 11, 12: X .99979, Y .99966, worst leftover .0003. Group B = panels 09, 13-16, 18-24: X .99958, Y .99932, worst leftover .0003. Panel 09 left in group A would miss by about .0042. Panel 17 misses by about .0035 on the group B factor and about .0024 on its own. One factor for the whole lot leaves about .0019-.0024. Good panels: 23 (11 + 12), 46 boards; 44 are owed.
   - The work **agrees**
3. LOCATION ERROR (added straight): layer-to-layer .0020 (A) / .0021 (B) + machine (Drill 2 .0010, Drill 1 .0020) + leftover .0003 = .0033 / .0034 on Drill 2, .0043 / .0044 on Drill 1.
   - The work **agrees**
4. INNER RING = (finished land - drill)/2 - location error; must be .001 or more. IPC-6012 Class 3: .001 inner, measured from the drilled hole; .002 outer, measured from the plated hole. Results on Drill 2 (A / B): land .0200 with .0118 = .0008 / .0007 fails; .0200 with .0110 = .0012 / .0011 passes; .0188 with .0110 = .0006 / .0005 fails; .0188 with .0098 = .0012 / .0011 passes; press-fit land .0310 with .0217 = .00135 / .00125 passes, with .0225 = .00095 / .00085 fails. On Drill 1 the .0110 via has .0002 / .0001. Outer rings are comfortable (about .0033 for .0110 in a .022 land), so inner layers decide. Using the film size without removing the etch allowance (.0208) makes .0118 look acceptable; that is the trap.
   - The work **agrees**
5. THICKNESS / DRILL, limit 10: at .0110, .0988/.0110 = 9.0 and .1040/.0110 = 9.5. At .0098, 10.1 and 10.6 (10.7 at the thickest reading, .1044). Using .0098 for every via passes ring but puts 1,520 vias per board past the plater's limit; that is a weaker answer than using it for 64 and earns no more than half of c1.
   - The work **agrees**
6. FLUTE: panel .104 + entry .008 + backup .020 = about .132. The .0110 std (.118) and .0098 std (.110) drills are too short. Re-pointed drills are barred on Class 3 work.
   - The work **agrees**
7. PLATING: .0012 a side average, range .0010 to .0016. Finished hole = drill - .0020 to .0032.
   - The work **agrees**
8. TOOL TABLE (tool: drill, machine, rpm, ipm, hits for 23 panels, drills):<br>T1 ordinary vias (1,456/bd): .0110 long, Drill 2, 125,000, 65, 66,976, 112 (115 if changed every panel), two pecks. Crib has 80, so 32-35 short.<br>T1 at U2 (64/bd): .0098 long, Drill 2, 140,500, 73, 2,944, 5, two pecks. Hold for approval.<br>T2 (648/bd): .0217, Drill 2, 68,500, 96, 29,808, 30 (46 if changed every panel at 1,296 hits).<br>T3 (64/bd): .0315, either, 48,500, 92, 2,944, 3.<br>T4 (112/bd): .0420, either, 36,500, 88, 5,152, 5.<br>T5 (24/bd): .0650, Drill 1, 23,000, 60, 1,104, 2.<br>T6 (10/bd): .1285, Drill 1, 11,000, 27-28, 460, 1.<br>T7 (8/bd, not plated): .0935, Drill 1, 15,000, 37-38, 368, 1.<br>T9 (6 slots/bd, 9 hits each): .0320 slot drill, either, 47,500, 68, 2,484, 3. Drilled length .0924, centre travel .0604.<br>BD-B (192/bd): .0276, Drill 2, 55,500, 63, 8,832, 8.<br>BD-A (96/bd): .0276, Drill 2, same speed, 4,416, 4. Held.<br>Rout: .0937 bit, 26,000 rpm, 47 ipm. Outline about 49.6 in. per board, about 2,280 in. for 46 boards plus about 110 in. for T8, at 250 in. per bit = 10 bits. T8 centre feed = 47 x (.2775 - .0937)/.2775 = about 31 ipm. A .0787 bit (28,000 rpm, 42 ipm) is acceptable.<br>Quantities for 24 panels instead of 23 are about 4% higher; accept if the worker says so.
   - The work **differs, and the work is right**: T3 .0320, T4 .0433, T9 .0335 follow the shop's finish-plus-.004 rule; pulls are correctly rounded up per spindle for 24 panels.
9. BACKDRILL DIAMETER: must be at least .0217 + 2 x .0025 = .0267. At J5 columns 2-10, rows a b d e, the L12 trace centre is .0262 from the hole centre, finished edge .0237. Radius + .0045 + .005 must not exceed that: largest bit .0284. Only .0276 in the crib fits. The printed clue is revision D, L12 re-routed at J5.
   - The work **agrees**
10. BD-B DEPTH: L14 face to the bottom of L10 as pressed = .0988 - .0684 = .0304 (A); .1040 - .0700 = .0340 (B). Add .0014 plated copper. Take off .006, the middle of the .002-.010 stub. Add the point: (.0217/2)/tan 65 = .0051. Total .0309 (A), .0345 (B). The window that keeps the stub in print with +/-.003 is .0299-.0319 and .0335-.0355. Someone who allows for the full cone of the .0276 bit (.0064) lands at .0322 and .0358; accept as full credit if they say so.
   - The work **agrees**
11. BD-A: depth of L5 bottom .0321 (A) / .0329 (B), + .0014 plated copper + .010 maximum stub = .0435 / .0443, under the .0472 the connector needs. The print cannot be met. Suggested compromise: aim for a .0502 barrel so it is never under .0472, stub about .0167 / .0159, tip depth .0565 / .0617. Going ahead with first drill is right because backdrill is a separate visit about April 27. Any clearly reasoned option is acceptable so long as it is put to the customer and not simply run.
   - The work **agrees**
12. TIMING: plating approval is Igor Cole's and can come the same day. BD-A goes through Kestrel's review board, about a week, so it should be asked now and answered before April 27. First drill is due back Friday April 17.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Via window. The shop rule (finish + .004) points to .0118 and the film looks big enough, but films carry etch allowance and Class 3 needs .001 inner ring from the drilled hole. With the plater's 10:1 limit only .0110 fits, and only on Drill 2 with separate scale factors. Combines film, film note, microsection report, shop sheet, e-mail and IPC knowledge.
- Small lands. On the L5 film only, 64 vias per board in the middle four columns of U2 use a .0196 aperture (.0188 finished) instead of .0208 (.0200). The print just says .020 TYP and artwork governs. Nothing meets every rule: .0110 fails ring, .0098 exceeds 10:1. Best call is .0098 with the plater's prior approval, which is quick, rather than a Kestrel deviation, which takes a week and misses the plating slot.
- Panels. The two press loads shrank differently, so they need separate factors. Panel 09 is labelled with the wrong load (scale and thickness both prove it), which also matters for backdrill depth. Panel 17 is distorted in one corner and no scale factor rescues it.
- Backdrill diameter. The shop rule (+.008) gives .0295. At J5 the L12 trace was moved close to 36 press-fit holes per board; only the film shows it. .0276 is the one crib size that both takes out the barrel and clears the trace.
- Backdrill depth. Depth must come from each load's section, not the print; panels come back with .0014 more copper on the face; the programmed depth is to the drill tip, and the cone only reaches the barrel wall about .005 behind the tip.
- BD-A against the connector. Backdrilling to L5 as printed leaves at most .044 of barrel; the connector needs .0472. This needs a customer decision, but it does not hold up first drill.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | The ordinary vias (T1, 1,456 per board) are drilled with the .0110 long-flute drill, backed by a ring calculation. | Picks .0110 in. (0.28 mm), HAR long, .177 flute. Shows that .0118 is too big and .0098 too small for this group: inner ring at .0110 is about .0011-.0012, at .0118 about .0007-.0008 (needs .0010); thickness/drill is about 9.0 to 9.5 at .0110 and over 10 at .0098. |
| c2 | 11 | Finds the 64 vias with smaller L5 lands at U2 and gives them a separate, defensible answer. | States that 64 vias per board at U2 have .0188 finished lands on L5 (film .0196 less .0008), that .0110 leaves only about .0005-.0006 ring there, and recommends a .0098 long-flute drill (ring about .0011-.0012) subject to Igor Cole approving about 10.1:1 to 10.6:1 plating. Must not release these 64 holes without a written yes. Reason given: plating limit is settled the same day, a ring deviation takes Kestrel about a week. |
| c3 | 6 | Ring check uses Class 3 limits correctly and the full location error. | Uses .001 minimum on inner layers measured from the DRILLED hole, and .002 on outer layers measured from the PLATED hole. Takes finished land (film less etch allowance) and subtracts about .0033 (4471A) / .0034 (4471B): layer-to-layer .0020/.0021 + Drill 2 .0010 + scale left over about .0003. Accept .0031-.0035 total. |
| c4 | 7 | Gives two separate scale factor pairs, correct to about .00002. | Group A: X 0.99979, Y 0.99966. Group B: X 0.99958, Y 0.99932. Each within +/-.00002. Says or shows why one common factor fails (leaves about .002 at the corners). Panel-by-panel factors that match are equally good. |
| c5 | 7 | Catches both odd panels: 7714-09 and 7714-17. | Panel 09 is labelled 4471A but its scale (about .99958/.99932) and thickness (about .1037) match 4471B, so it runs with the 4471B group for scale and depth, and Regina is told. Panel 17 is distorted (one corner out by about .0045, about .0035 left after the group factor, .0024 even with its own), would fail ring, and is held out. 23 panels / 46 boards still covers the 44 owed. |
| c6 | 9 | Backdrill bit is .0276, chosen from the trace clearance on the L12 film. | .0276 in. (0.70 mm). Shows the L12 trace at J5 (columns 2-10, rows a b d e, 36 sites per board) has its edge .0237 from hole centre (about .0233 on film); .0138 + .0045 + .005 = .0233 fits, while .0295 needs .02425 and fails. Also shows the bit is at least .0267 (.0217 + 2 x .0025). A separate .0276 tool for only the J5 sites, with .0295 elsewhere, is also full credit. |
| c7 | 10 | BD-B backdrill point depth is right for each press load, with point length and plated copper included. | From the plated L14 face to the tip: 4471A group about .0309, 4471B group (with panel 09) about .0345; accept .0299-.0322 and .0335-.0358. Working shows: measured depth to L10 (.0304 / .0340), + .0014 plated copper, - about .006 target stub, + about .005 for the 130-degree point (.0045 to .0064 accepted). Stub then stays within .002-.010 with the +/-.003 machine tolerance. |
| c8 | 9 | Sees that BD-A as printed leaves too little plated hole for the press-fit pin, and holds it. | States that stopping .002-.010 past L5 leaves at most about .0435-.0443 of plated hole from L1, under the connector minimum of .0472 (1.20 mm), so print and connector spec cannot both be met. BD-A (96 per board, J1-J2) is NOT released; asks for a decision and offers a workable option, such as barrel of about .050 (stub about .016-.017, tip depth about .0565 / .0617), or leaving those sites undrilled. |
| c9 | 8 | Speeds and feeds are right and based on the RO4350B column. | RO4350B column used for every tool because the drill passes through both materials and it is the harsher one. Expected rpm / ipm: .0110 125,000 / 65; .0098 140,500 / 73; .0217 68,500 / 96; .0315 48,500 / 92; .0420 36,500 / 88 (or .0433 35,500 / 85); .0650 23,000 / 60 (or .0669 22,500 / 58-59); .1285 11,000 / 27-28; .0935 15,000 / 37-38; slot .0320 47,500 / 68 (or .0335 45,500 / 65); backdrill .0276 55,500 / 63. Other sizes: rpm = 3.82 x SFM / diameter. At least 8 of 10 lines within 3%. |
| c10 | 5 | Each tool goes on a machine that can hold it. | Drill 2 for all T1 vias, T2 press-fit holes and backdrill (Drill 1 location error .0020 drops via ring to about .0001-.0002 and press-fit ring to about .0003; Drill 1 also tops out at 110,000 rpm and has no depth control). Drill 1 for T5, T6 and T7, which need under 30,000 rpm. T3, T4 and T9 may go on either. |
| c11 | 6 | Remaining drill sizes and the slot dimensions are right for the finished size and plating. | T2 .0217 (connector spec fixes this; .0225 fails ring). T3 .0295-.0320. T4 .0420 or .0433. T5 .0650 or .0669. T6 .1285 or .1299. T7 .0935, with no plating allowance (.0925 and .0945 sit on the tolerance limits). T9 slot drill .0320 or .0335, drilled length about .092-.093, 9 hits per slot. At least 6 of 7 right, T2 among them. |
| c12 | 4 | T8 (.276) is routed at the last visit, with a suitable bit and a slowed feed. | T8 is left out of first drill and routed at final rout to about .277-.278, because it is over the .2500 drill limit and the .200 cover limit. Bit .0937 or smaller for the outline (inside corner R.047), 26,000 rpm / 47 ipm. Centre feed on the small circle is reduced to roughly 31 ipm (25-36), since the cutting edge travels faster than the bit centre. |
| c13 | 4 | Drill pull quantities follow hit limits, and the .0110 shortage is reported. | For 23 panels the .0110 vias are 66,976 hits at 600 per drill, so 112-115 drills against 80 usable in the crib: short about 32-35 (117-120 and 37-40 if 24 panels). Says so to Frank in the workbook or covering message. .0217 count is 30-46, backdrill 8 for BD-B (about 12 with BD-A), new drills only. |
| c14 | 5 | Regina note separates what stops first drill now from what can wait until backdrill. | One page, plain words. Asks for the plating yes on the 64 vias as a same-day answer before drilling those holes (Tuesday April 14 or so), and for the BD-A decision before the panels return about April 27, noting Kestrel review takes about a week and first drill is not held by it. Tells her about panels 09 and 17. Every request says who decides and by when. |

Fatal mistakes:

- Releases BD-A or BD-B backdrill at a depth that would cut into the layer that must not be cut (on BD-B, tip depth more than about .034 for the 4471A group or .0375 for 4471B).
- Releases .0118 or larger for all T1 vias with no ring check and no warning: drilled holes cannot be undone and rings would fall below Class 3.
- Gives no usable drill size, rpm and infeed for most of the tools, so nothing could be set up.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
