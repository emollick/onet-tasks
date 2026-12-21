# Plan Corbett Mill well and fire-flow fixes

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Environmental Engineers](../README.md) › demanding assignment for O\*NET task 1390

> **O\*NET task:** Provide environmental engineering assistance in network analysis, regulatory analysis, or planning or reviewing database development.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a small town’s water network model, then recommend what to do about a PFAS-contaminated well and which water mains to build. |
|:---|:---|
| Employer (invented) | Longleaf Small Systems Co-op, Raleigh, NC |
| To hand over | Word memo of up to five pages, updated EPANET .inp model and Excel workbook |
| Time a person needs from scratch | **60 hours** (three estimates: 54, 60, 70) |
| Left for a person after the AI | **15 minutes**, so 99.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Bernice Gardner <bernice@longleafsmallsystems.org>  
> **To:** Engineering <engineering@longleafsmallsystems.org>  
> **Date:** Tuesday, February 10, 2026, 4:42 PM  
> **Subject:** Fwd: Corbett Mill, Well 4 and the fire flow money
>
> Hey,
>
> Can you take this one? It's a good bit of work, but Clyde's a nice guy and he has asked nicely. Adam's old model of the town is in the folder along with everything Clyde and Lucas sent over. Adam's modeling conventions are in there too, so please follow those.
>
> What I'd like back by the end of the month:
>
> 1. A memo to Clyde and the council (Word, five pages tops). Tell them what to do about Well 4, which mains to build and in what order, and what it costs out of which pot. They aren't engineers, but the state will read it too, so show enough of the why.
> 2. The model brought up to date as an EPANET .inp file. Set it up as the system should run once the recommended work is in, and note what you changed.
> 3. An Excel workbook with the calibration, the fire flows, the supply check and the option costs, so I can follow your numbers.
>
> Go ahead and make the calls. If you had to assume something, just say so in the memo.
>
> Thanks a bunch,  
> Bernice
>
> ---------- Forwarded message ----------  
> **From:** Clyde Nguyen, Town Manager, Town of Corbett Mill  
> **Date:** Monday, February 9, 2026  
> **Subject:** Corbett Mill, Well 4 and the fire flow money
>
> Bernice,
>
> Council meets March 9 and I need to walk in with a plan. Two things.
>
> The PFAS results have folks worked up. The way I read the lab sheet we have two wells over the limit, 2 and 4. Council would love to just shut Well 4 off and be done with it. A couple of them think it blends out in the system anyway. I roughed out some options in the spreadsheet. Which one do we go with, and will the state grant cover it?
>
> Second, Chief Robertson's hydrant tests at the school came in poor. The 12-inch on Old Stage Road is our top project, but it's more than we have in the reserve and I would hate to borrow. Is that the right project? If not, what should we build with what we've got? He gave us a list of six places and I'd like to tell him yes or no on each.
>
> Lucas pulled the pump records, SCADA and the pipe and valve list for you.
>
> Appreciate y'all,  
> Clyde

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CorbettMill\_2016.inp](inputs/CorbettMill_2016.inp) · INP file, 15 KB
- [DRAFT\_supply\_and\_main\_options.xlsx](inputs/DRAFT_supply_and_main_options.xlsx) · Excel workbook, 8 KB
- [GAC\_vendor\_proposal\_2601-114.pdf](inputs/GAC_vendor_proposal_2601-114.pdf) · PDF, 3 KB
- [GIS\_pipes\_and\_valves.xlsx](inputs/GIS_pipes_and_valves.xlsx) · Excel workbook, 13 KB
- [Hydrant\_flow\_tests\_Oct2025.pdf](inputs/Hydrant_flow_tests_Oct2025.pdf) · PDF, 10 KB
- [Longleaf\_modeling\_conventions\_rev4.docx](inputs/Longleaf_modeling_conventions_rev4.docx) · Word document, 37 KB
- [Moccasin\_Creek\_RWA\_offer\_letter.pdf](inputs/Moccasin_Creek_RWA_offer_letter.pdf) · PDF, 4 KB
- [PFAS\_lab\_results\_2025.csv](inputs/PFAS_lab_results_2025.csv) · CSV table, 18 KB
- [Production\_and\_billing\_2025.xlsx](inputs/Production_and_billing_2025.xlsx) · Excel workbook, 34 KB
- [SCADA\_export\_2025-10-13\_to\_10-26.csv](inputs/SCADA_export_2025-10-13_to_10-26.csv) · CSV table, 162 KB
- [State\_grant\_offer\_EC-25-0417.docx](inputs/State_grant_offer_EC-25-0417.docx) · Word document, 37 KB · marked "simulated" for this repository
- [System\_map.png](inputs/System_map.png) · picture, 282 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CorbettMill\_2026.inp](output/CorbettMill_2026.inp) · INP file, 18 KB
- [CorbettMill\_2026\_workbook.xlsx](output/CorbettMill_2026_workbook.xlsx) · Excel workbook, 60 KB
- [CorbettMill\_Memo\_Well4\_FireFlow.docx](output/CorbettMill_Memo_Well4_FireFlow.docx) · Word document, 231 KB

CorbettMill\_Memo\_Well4\_FireFlow.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CorbettMill_Memo_Well4_FireFlow.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CorbettMill_Memo_Well4_FireFlow.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Bernice,
>
> The memo to Clyde (five pages), the updated model and the workbook are done. One thing before anything goes to the State: **I didn't have EPANET here.** I ran the model in a solver I wrote with the same equations. It matches EPANET's published Net1 example to 0.01 psi at the first time step. Please have someone open the .inp in EPANET and run it once.
>
> **What the memo tells them**
> - **Well 4:** Keep it and add carbon filters and a new pump. That is \$1,030,000, and all of it is eligible for the State grant. Running the filters costs about \$71,000 a year, which the grant won't pay.
> - **Shutting Well 4 off:** This fails. With Well 2 down, the town is about 168,000 gallons short on its hottest day. Well 4 can rest from October through April.
> - **PFAS limit:** Only Well 4 is over. Well 2 averages 2.2 under the federal rule, against a limit of 4.0, but a plain average gives 4.1. The State should confirm how it reads that one.
> - **The school:** The Chief's tests only fit the model if School Loop Road is shut off at the 2023 culvert repair. Fixing that valve is about \$9,500.
> - **Mains:** After the valve, build the East tank line (\$390,000), then Millrace Drive (\$194,000). With the valve, that is \$593,500 of the \$615,000 reserve. Old Stage Road isn't the right project.
> - **The Chief's list:** Yes on five sites, no on the industrial park.
>
> **Judgment calls to check**
> - **20 psi everywhere:** I required it at every point in town during a fire, not just at the hydrant. Adam's conventions don't say which. If only the hydrant counts, the valve alone fixes the school and the tank line isn't needed.
> - **The valve:** Nobody has dug it up yet. The memo tells Clyde to do that before spending on mains.
> - **Wells 1 and 3:** Both are about a third below their ratings and still dropping. The supply cushion could be gone in under two years. Fixing them isn't in this budget.
> - **Well controls:** I raised the shutoff levels for Wells 1, 3 and 5 in the model. Lucas would have to make the same change.
>
> I dated the memo February 27. It isn't a sealed report. The engineering report due to the State on June 30 will need a licensed engineer.
>
> Files are in output/:
> - CorbettMill_Memo_Well4_FireFlow.docx
> - CorbettMill_2026.inp
> - CorbettMill_2026_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The advice is sound and within budget. I ran the model in EPANET and it gave the reported flows and tank levels. The two known slips change no decision: tanks still pass, and the industrial park still falls short.
- **Nothing** (the middle answer). I ran the model in EPANET and it reproduced the reported fire flows and tank levels. The two confirmed slips change no decision: the supply test still passes with shutoffs alone, and the industrial park stays a no.
- **Nothing**. The recommendations, costs and funding split hold up. The model runs in EPANET and reproduces the reported fire flows and tank levels. The two known slips change no decision; the supply check still passes.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Copy the model's new start levels for Wells 1, 3 and 5 into the memo, message and workbook note, telling the operator to reset both start and shutoff levels.
- **15 minutes** (counts). In the memo, cover message and workbook note, tell the operator to raise the start levels too: Well 5 to 24.2 ft, Well 1 to 23.8, Well 3 to 23.4.
- **15 minutes**. In the memo, message and workbook note, tell the operator to raise the start levels too (Well 5 to 24.2 ft, Well 1 to 23.8, Well 3 to 23.4), matching the model.

### Confirmed mistakes

Mistakes that matter:

1. The memo and message tell the operator to change only the tank levels at which Wells 1, 3 and 5 shut off. The model also raises the levels at which they start. Changing only the shutoffs leaves the tanks about 0.4 ft lower than reported. *(missing)*

Slips that would do no harm:

1. The memo says adding the Industrial Drive link next would lift the industrial park to roughly 1,700 gpm. That figure leaves out the two recommended mains. Built after them, the link gives about 1,950 gpm, still short of the 2,500 needed. *(fact or figure)*

The verdict: The advice on Well 4, the shut valve, the mains and the funding is sound, and the key flows and tank levels hold up when the model is rerun in EPANET. The main flaw is an incomplete instruction for resetting three wells' controls.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the shut valve behind the poor school hydrant tests and builds an affordable, correctly ordered plan around it. | It traces the school's poor hydrant tests to a shut buried valve, then builds an affordable, correctly funded plan around that finding. | It finds the shut valve behind the school's poor hydrant tests and builds an affordable, well-proven plan around it. |
| What holds it back | The memo gives the operator only half the well control change, and the model was never run in EPANET itself. | It tells the operator to change only the well shutoff levels, though the model also raises the start levels. | It tells the operator to change only the well shutoff levels, though the model also raised the levels at which the pumps start. |
| Why this grade | It answers every question with sound, traceable numbers and corrects the town's mistaken assumptions about its wells, blending and mains. The incomplete control instruction is easily fixed and does not change any recommendation. | It answers every question clearly, catches hidden problems many engineers would miss, and keeps grant and reserve money separate. The pump-setting omission is small and easily corrected, and it openly says the model still needs an EPANET run. | It answers every question with clear decisions, catches traps in the town's draft, and its supply run held up when I reran it in EPANET. The pump-setting omission shifts tank levels slightly but changes no recommendation. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Opened the .inp in the real EPANET 2.2 engine (through WNTR): it loads and runs for 72 hours without errors.
- 72-hour max day with Well 4 down: Tank 1 goes 377.9 to 378.2 ft and Tank 2 376.2 to 376.5 ft (hour 24 to hour 72), lowest about 375.1 ft. Matches the memo and workbook.
- Rebuilt all ten hydrant tests from the SCADA levels, shifted one hour for daylight time. With P-406 shut the RMS error is 0.28 psi and the worst is 0.75. With it open the worst is 7.8. Matches.
- Closed other pipes one at a time: P-406 is the only one that fits the tests. My best fit with every valve open still misses test 3 by about 6 psi, as the workbook says.
- Re-ran fire flows at the six sites for today, valve open, tank line, and full plan: all within 1 gpm of Table 3. The school-hydrant-only figures and the 17 psi and 21 psi at J-206 also match.
- Re-ran the CIP-1, CIP-2, CIP-7, CIP-3+4, 10-inch tank line and all-eight-projects cases: all match the workbook to within 1 gpm.
- Listed every project combination that fits the \$615,000 reserve with the valve: none is missing, and only CIP-6 plus CIP-8 passes five sites.
- Ran the link (CIP-7) on top of the recommended plan: the industrial park gets 1,950 gpm, not the 1,700 stated.
- Peak hour: 34.0 psi today and 34.5 psi with the plan, both at J-205. Matches.
- Old Well 4 pump through the filters: about 129 gpm with dirty beds and 141 with clean beds. Matches the 128 and 140 stated.
- Demands: 2025 production, 315,000 gpd average, July 10 as max day, August 19 left out, and Fox Run at 96 lots all check against the inputs.
- Well rates from SCADA and the monthly log (90.4, 147.0, 89.5, 150.7 and 102.6 gpm) match, as does the 18 gpm yearly loss at Wells 1 and 3.
- PFAS averages: Well 4 PFOS 7.0; Well 2 PFOA 2.2 by the federal rule and 4.1 as a plain average; blend 4.4. All correct.
- Present worth at 3 percent over 20 years, the grant and reserve totals, and \$4.71 per account per month all recalculate correctly.
- Grant and Moccasin Creek offer terms and dates match the letters. The memo is five pages and its figures are readable.

Inspector 2:

- Ran CorbettMill\_2026.inp in EPANET 2.2 (via WNTR): opens and runs 72 hours with no errors. Fox Run demand, the GAC valve loss (14 psi at 155 gpm) and the new node all behave as noted.
- Re-ran fire flows at all six sites for today, valve open, valve plus tank line, and the full plan. Every figure in memo Table 3 matched to the gpm, both for 20 psi everywhere and for 20 psi at the hydrant only.
- Re-ran Old Stage Road with the valve shut and open, Ridge Road, the 10-inch tank line, the Industrial-Millrace link and all eight projects. All matched the workbook.
- Checked by cost that every project combination fitting the \$615,000 reserve is in the workbook. It is, and only valve + CIP-6 + CIP-8 passes five sites.
- Rebuilt the calibration from pitot readings and SCADA with the one-hour clock shift. Worst error is 0.8 psi with P-406 shut and 7.7 psi with it open, as stated.
- Closed each pipe in turn: P-406 is the only one that explains the tests (RMS 0.28 psi, next best 1.51).
- Re-ran the 72-hour maximum day with Well 4 down: passes, lowest level 375.1 ft. With Well 4 retired and Well 2 down it falls below 371 ft at about hour 19 and a tank empties at about hour 44, as stated.
- Re-ran peak hour: 34.5 psi at J-205 with the plan and 34.0 psi today. Matches.
- Recomputed average day (315,000 gpd), maximum day (540,000, or 574,560 with Fox Run), well rates, firm supply and monthly declines from the logs. All match.
- Recomputed the PFAS averages. Well 4 PFOS is 7.0. Well 2 PFOA is 2.2 with results below 4.0 counted as zero, and 4.1 as a plain average. Both correct.
- Checked capital, present worth factor, water purchase cost, grant eligibility, totals and cost per account. All correct.
- Compared the 2016 and 2026 .inp files line by line: the changes match the title notes.
- Looked at all memo pages and workbook page images: five pages, readable, figures agree with the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DEMAND. 2025 production averages 315,000 gpd. Max day is July 10, 540,000 gal; August 19 (712,000) was a main break and is excluded. Metered sales are 94,279 kgal, so about 18% is unbilled. Fox Run phase 1 adds 96 x 210 = 20,160 gpd average and 34,560 gpd on max day. Design average 335,160 gpd; design max day 574,560 gpd (399 gpm). Phases 2 and 3 are not counted.
   - The work **agrees**
2. FLOW TESTS. Flow = 29.83 x 0.90 x 2.5^2 x sqrt(pitot) per outlet. Tests 1 to 10: 1,538; 787; 731; 1,300; 475; 712; 872; 934; 1,163; 1,007 gpm. SCADA runs on EST and the tests are on daylight time, so SCADA time is one hour earlier than the watch time. Missing this shift still points to P-406 but fits a little worse.
   - The work **agrees**
3. CALIBRATION (residual psi: observed / 2016 model as is / cast iron at C 70 with P-406 open / C 70 with P-406 closed):<br>T1 44 / 48.0 / 45.5 / 44.2<br>T2 41 / 46.4 / 45.5 / 40.2<br>T3 37 / 45.3 / 44.7 / 37.1<br>T4 38 / 44.3 / 43.6 / 38.1<br>T5 32 / 33.6 / 33.5 / 32.3<br>T6 51 / 51.9 / 50.8 / 50.6<br>T7 43 / 46.5 / 43.7 / 43.4<br>T8 51 / 51.8 / 51.4 / 51.3<br>T9 49 / 51.7 / 49.3 / 48.9<br>T10 43 / 47.5 / 46.3 / 43.4<br>Every pipe was tried closed with a range of cast iron C values. P-406 gives a squared error of 1.5; the next best pipe (P-403) gives 45. Statics match within 1 psi.
   - The work **agrees**
4. AVAILABLE FIRE FLOW (gpm; max day demand, tanks at 371 ft, wells off, 20 psi at every node). Order: today with P-406 shut / P-406 open / open plus CIP-6 and CIP-8 / needed.<br>School J-304: 825 / 1,330 / 1,567 / 1,500. Yes after the work.<br>Main St J-107: 1,903 / 1,993 / 2,064 / 1,500. Yes now.<br>Nursing J-120: 1,366 / 1,377 / 1,385 / 1,000. Yes now.<br>Ridge Rd J-205: 623 / 698 / 721 / 500. Yes now.<br>Apartments J-404: 801 / 806 / 1,228 / 1,000. Yes after the work.<br>Industrial J-504: 1,114 / 1,127 / 1,137 / 2,500. No.<br>Counting only the flowing hydrant, the school is 1,087 shut and 1,749 open. Results within about 7% are fine.
   - The work **agrees**
5. School with P-406 open plus one project: CIP-1 1,655; CIP-2 1,292; CIP-3 1,403; CIP-4 1,382; CIP-5 1,330; CIP-6 1,330; CIP-7 1,353; CIP-8 1,567. CIP-1 with P-406 shut: 1,218.<br>Cheapest sets that meet the five reachable sites: CIP-6 + CIP-8 \$584,000; CIP-7 + CIP-8 \$685,000; CIP-3 + CIP-4 + CIP-7 \$702,000. CIP-1 + CIP-6 is \$951,000. Reserve is \$615,000, leaving \$31,000, enough for a valve replacement at \$9,500. Peak hour minimum is about 34 to 35 psi at J-205, which passes 30 psi.
   - The work **agrees**
6. PFAS. Well 4 PFOS 6.6, 7.5, 6.8, 7.1 = 7.0 ng/L (the field duplicate makes no real difference). Well 4 PFOA is all below 4.0 and counts as zero. Well 2 PFOA 4.4, 3.7, 4.5, 3.8: plain average 4.1; under the rule (4.4 + 0 + 4.5 + 0) / 4 = 2.2. Limits are 4.0 for each. The town is not in violation today. The rule as issued requires compliance by April 2029 and EPA has proposed or announced more time; either statement is acceptable.
   - The work **agrees**
7. SUPPLY. Late-2025 rates: W-1 94, W-2 147, W-3 91, W-4 150, W-5 103 gpm. Full-year averages (98, 149, 94, 152, 104) are also acceptable and lead to the same conclusions. 12-hour yield = gpm x 720, compared with 335,160 gpd. Largest-out yield = gpm x 1,440, compared with 574,560 gpd.<br>S1 retire: 433 gpm, 312,000 (fail); Well 2 out 286 gpm, 412,000 (fail). On rated flows, 520 gpm gives 374,000, a false pass.<br>S2 carbon: about 562 gpm, 405,000 (pass); Well 2 out 415 gpm, 598,000 (pass).<br>S3 new well: 553 gpm, 398,000 (pass); 406 gpm, 585,000 (pass); but PFOS 5.6.<br>S4 purchase: passes both.<br>S5 blend: at full flow 150 x 7.0 / (150 + 94) = 4.3 ng/L, or higher if the trace in Well 1 is counted. To reach 4.0, Well 4 is held to about 125 gpm. Losing Well 1 stops both, leaving 340 gpm, 490,000 (fail).<br>72-hour run, level at hour 24 then hour 72, Tank 1 / Tank 2 (valve open, before new mains): S1 11.2 / 5.5 then 5.2 / 0 (fail). S2 20.6 / 14.9 then 22.3 / 16.6, lowest 18.9 / 14.1 (pass; limits are 16 and 11). S4 22.8 / 15.9 then 23.4 / 16.6 (pass). S5 with Well 1 down 16.0 / 10.0 then 9.2 / 3.0 (fail). Levels within 2 ft are fine.
   - The work **agrees**
8. CARBON HEAD LOSS. The one-point EPANET curve for Well 4 is head = 320 - 80 (Q/155)^2. With about 243 ft of lift, flow is about 152 gpm. Adding 32.3 (Q/155)^2 ft for 14 psi gives about 128 gpm. Using a flat 32 ft gives about 116 gpm. Both pass supply. A new pump at \$45,000 restores flow and is allowed under the grant.
   - The work **agrees**
9. PRESENT WORTH (20 years, 3%, factor 14.877). S2: 985,000 + 45,000 + 71,000 x 14.877 = \$2.09 million (\$2.04 million without the pump). S4: 610,000 + 185,000 + (75,000 gpd x 365 x \$5.35/1,000 = \$146,456) x 14.877 = \$2.97 million, before any disinfection work. S3 looks like \$1.11 million but would need treatment. S4 delivery head: 236 + 41 x 2.31 = 331 ft, against 371 to 385 ft in town.
   - The work **agrees**
10. FUNDING. Grant \$1,250,000: S2 plus pump \$1,030,000, optional column test \$14,000. It cannot pay for fire flow mains or yearly carbon. \$71,000 a year is about \$4.70 a month for each of 1,256 accounts. Mains come from the reserve.
   - The work **agrees**
11. MODEL FILE. The final .inp should have P-406 open, cast iron at about C 70, 2025 demands, current well curves, 8-inch P-505 and 12-inch P-002 at C 130, and a title note. A file that also keeps an existing-condition version is fine.
   - The work **agrees**
12. ALTERNATIVES. Recommending S4 can earn c11 and c12 but not c14. Replacing the valve instead of reopening it is fine. Holding CIP-8 until a repeat flow test is done is fine and preferred. Temporary measures for Well 4, such as using it last until treatment is built, are a plus but not required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Closed valve on P-406. No file says so; GIS lists both valves as open. It shows only when the ten flow tests, the SCADA tank levels and well status, and the model are put together. Lowering roughness across the east side is the usual wrong answer. Test 4 (south of the culvert) is strong and test 3 (north of it) is weak, which pins the break between J-305 and J-306. The valve sheet gives weak support: V-062 was used by a contractor in March 2023. Notes on other valves (V-056, for example) are false leads that the hydraulics rule out.
- 20 psi everywhere. The conventions sheet says only "20 psi". Once the valve is open the school hydrant itself could give about 1,750 gpm, which looks like a pass, but Ridge Rd (J-206, elevation 293 ft) drops below 20 psi at about 1,330 gpm. The state rule protects the whole system. The larger Ridge Rd main (CIP-2) makes this worse (about 1,290 gpm) because it drains the hill faster.
- Interacting mains. CIP-8 adds almost nothing while P-406 is shut (about 834 gpm against 825) but about 240 gpm once it is open. No combination of the eight projects gets the school to 1,500 gpm with the valve shut.
- Real well output. The options sheet and Wells sheet use 2016 ratings (520 gpm without Well 4). The pump log and SCADA show Wells 1 and 3 have fallen to about 94 and 91 gpm. This changes the answer for retirement (S1) and for the Well 1 blend (S5). The 12-hour rule for North Carolina wells is not in the files.
- PFAS rule details. Results under 4.0 ng/L count as zero in the running annual average and limits apply at each entry point. Neither is in the files. They clear Well 2 and rule out in-system blending.
- Purchase offer. The letter gives pressure, gauge elevation, minimum purchase and chloramine data without comment. The worker has to turn them into a head shortfall, a \$146,500 yearly bill and a disinfectant conflict. Carbon treatment has its own catch: the vendor states 14 psi loss and excludes the well pump.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | Finds that the School Loop Rd main, pipe P-406, is shut or nearly shut. | Names P-406 (between J-305 and J-306; valve V-061 or V-062) as closed or nearly closed, and supports it with the flow tests: with it open the model is 6 to 8 psi too high at tests 2, 3 and 4, and with it closed all ten tests fit. |
| c2 | 8 | Calibrates old cast iron roughness and matches all ten flow tests. | Unlined cast iron set to C of about 70 (65 to 76 accepted), other materials left near 130 to 140, and a test-by-test table showing every static and residual within 2 psi with P-406 closed. |
| c3 | 9 | Judges school fire flow by 20 psi everywhere in the system, not just at the school. | With P-406 open and no new pipe, reports about 1,330 gpm at the school (1,250 to 1,420), limited by low pressure on Ridge Rd at J-206, so it still misses 1,500 gpm. |
| c4 | 7 | Shows the Old Stage Rd 12-inch main does not fix the school while the valve is shut. | Reports about 825 gpm at the school today (750 to 900) and about 1,220 gpm (1,130 to 1,310) with the \$757,000 main but P-406 still shut. Says it should not be the top project. |
| c5 | 9 | Picks the cheapest set of mains that meets every reachable fire flow within the reserve. | Open P-406, then build CIP-8 (East tank line, \$390,000) and CIP-6 (Millrace Dr, \$194,000), total \$584,000 from the \$615,000 reserve, not the grant. School about 1,570 gpm, apartments about 1,170 to 1,230 gpm. |
| c6 | 4 | Tells the chief plainly that the industrial park cannot reach 2,500 gpm. | Gives about 1,130 gpm available (1,050 to 1,210), says no listed project or combination reaches 2,500 (all eight give about 2,070), and offers another route such as sprinklers, on-site storage or a revised needed flow. |
| c7 | 8 | Applies the federal averaging rule and finds Well 2 is not over the limit. | States that quarterly results below 4.0 ng/L count as zero in the running annual average, giving Well 2 PFOA about 2.2 ng/L (not 4.1), which complies. Well 4 PFOS averages 7.0 ng/L and does not. Suggests watching Well 2. |
| c8 | 5 | Puts the work in a sensible order that tests the cheap fix first. | Find and open the P-406 valve first, slowly, with flushing and customer notice for rusty water, then repeat the school area flow tests and recheck the model before committing to the \$390,000 tank line. |
| c9 | 9 | Shows retiring Well 4 leaves too little supply, using current pumping rates. | Uses measured rates, not rated ones: Wells 1, 2, 3 and 5 total about 433 gpm (425 to 448). In 12 hours, the North Carolina test for wells, that is about 312,000 gpd against about 335,000 gpd average need with Fox Run. Also fails max day with Well 2 out. |
| c10 | 7 | Rejects both blending ideas for the right reasons. | In-system blending (S6): limits apply at each entry point, so it does not count. Blend at Well 1 (S5): Well 1 now gives about 94 gpm, so full flow blends to about 4.3 ng/L or more; throttled, losing Well 1 loses both wells and max day fails. |
| c11 | 6 | Spots the disinfectant conflict in buying Moccasin Creek water. | Says the Authority uses chloramine (total chlorine 3.1 mg/L, free ammonia 0.06) while the town uses free chlorine, and that mixing them can destroy residual and cause taste, odor or nitrification trouble, so conversion or separation would be needed. |
| c12 | 5 | Costs the purchase option fully, including the booster station it needs. | Works out delivery at about 331 ft against tanks at 371 to 385 ft, so a \$185,000 booster is needed, and present worth about \$2.97 million (2.8 to 3.2) against about \$2.09 million (2.0 to 2.15) for carbon treatment. |
| c13 | 4 | Finds that the ballpark well site is contaminated too. | Cites the November 2025 test well TW-6 result, PFOS 5.6 ng/L, over the 4.0 limit, and rejects Option S3 because it would need treatment as well. |
| c14 | 5 | Recommends carbon treatment at Well 4 and allows for its effect on the pump. | Recommends S2, says 14 psi of pressure loss cuts Well 4 from about 150 to about 130 gpm (115 to 135), confirms supply still passes, and puts \$985,000 plus a \$45,000 pump on the \$1.25 million grant, with \$71,000 a year from rates. |

Fatal mistakes:

- Recommends shutting off Well 4 with nothing to replace it, or relying on the water system to dilute it.
- Recommends spending on mains for the school without saying that the school loop (P-406) is shut and must be opened first.
- No usable model file: the .inp is missing, or will not run because of missing sections, nodes or pipes.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
