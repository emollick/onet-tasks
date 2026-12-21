# Design the Elk Saddle nitrate pilot catalyst

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Nanosystems Engineers](../README.md) › demanding assignment for O\*NET task 19672

> **O\*NET task:** Design nanoparticle catalysts to detect or remove chemical or other pollutants from water, soil, or air.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a palladium nanoparticle catalyst that removes nitrate from cold mine water in an existing pilot skid, and write the specification the coating company will make it to. |
|:---|:---|
| Employer (invented) | Tenderfoot Palladium Company, Missoula, MT |
| To hand over | Word design report with catalyst specification at the back, plus Excel calculation workbook |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 42) |
| Left for a person after the AI | **45 minutes**, so 98.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 35 minutes, 45 minutes, 50 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Elk Saddle nitrate pilot: notes from Thursday 10 December 2026**
>
> Missoula Technical Center, small conference room. There: Walter Johnson, Beatriz Owens, Jennifer Lane, Mason Henry, Dwight Weber on the phone, me. Typed up after, so forgive the gaps.
>
> - Pilot is a go. The PS-07 skid goes in the portal building for winter 2027-28. It pulls nitrate out of the adit water with hydrogen over a palladium catalyst.
> - Jennifer says the skid is built and paid for. Small changes are fine, new vessels aren't.
> - Walter wants 30 gpm. Ed has 50 oz of palladium set aside. Beatriz wants the pilot held to the Outfall 002 limits.
> - Noah has moved over to the smelter job. His draft from October is in the folder along with his lab data, Mason's columns and the rest.
> - Bannock Range will coat it. They make it to whatever we write down, so it has to be right before it goes out.
>
> **Action item (you): design the pilot catalyst.**
>
> Settle the whole recipe: metals and ratio, particle size, loading, where the metal sits, which bead, and how many ounces. Then tell us what it'll do in that skid on our water through a full winter season, and what has to be true for it to work. Make the call, please. I don't want a menu.
>
> What I need from you:
>
> 1. **Design report, Word (.docx), about 5 or 6 pages.** Walter and Beatriz will read the first page, and Jennifer and I will read the rest. Show how you got there from the lab data. If you land somewhere different from Noah, say why.
> 2. **Catalyst specification, one or two pages, at the back of the same Word file.** It should be ready for Donna Lawson to send to Bannock Range as it stands, with the numbers they need and the limits we'd reject a lot on.
> 3. **Calculation workbook, Excel (.xlsx).** The rate fits and the sizing, with live formulas so I can change the flow or the ounces and see what happens.
>
> Friday the 18th would be great. I'm out at the mine most of next week with patchy signal, so if something isn't settled, pick what makes sense and tell me what you assumed.
>
> Thanks!
>
> Danielle Rose  
> Process Technology, Tenderfoot Palladium Company

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bannock\_Range\_capability\_sheet.pdf](inputs/Bannock_Range_capability_sheet.pdf) · PDF, 6 KB
- [MHenry\_field\_notes\_Feb-May\_2026.txt](inputs/MHenry_field_notes_Feb-May_2026.txt) · text, 2 KB
- [MPDES\_permit\_excerpt\_Outfall\_002.pdf](inputs/MPDES_permit_excerpt_Outfall_002.pdf) · PDF, 4 KB
- [NBrown\_pilot\_catalyst\_draft2.docx](inputs/NBrown_pilot_catalyst_draft2.docx) · Word document, 37 KB
- [PS-07\_skid\_data\_sheet.pdf](inputs/PS-07_skid_data_sheet.pdf) · PDF, 4 KB
- [RE\_RE\_Elk\_Saddle\_pilot\_ounces.eml](inputs/RE_RE_Elk_Saddle_pilot_ounces.eml) · email, 2 KB
- [adit\_water\_weekly.csv](inputs/adit_water_weekly.csv) · CSV table, 8 KB
- [batch\_kinetics\_2026.xlsx](inputs/batch_kinetics_2026.xlsx) · Excel workbook, 18 KB
- [catalyst\_characterization.xlsx](inputs/catalyst_characterization.xlsx) · Excel workbook, 14 KB
- [column\_tests\_2026.xlsx](inputs/column_tests_2026.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Elk\_Saddle\_catalyst\_calcs.xlsx](output/Elk_Saddle_catalyst_calcs.xlsx) · Excel workbook, 143 KB
- [Elk\_Saddle\_catalyst\_design\_report.docx](output/Elk_Saddle_catalyst_design_report.docx) · Word document, 268 KB

Elk\_Saddle\_catalyst\_design\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Elk_Saddle_catalyst_design_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Elk_Saddle_catalyst_design_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Danielle,
>
> I've finished the design report, with the Bannock Range specification as its last two pages, and the calculation workbook.
>
> **The call:** order 1,050 kg of palladium-indium on S-18 alumina beads. Use 6 nm particles (grade C60), an In:Pd ratio of 0.076, and the metal in the outer 100 µm (EG-100). That comes to 0.139 wt% palladium and uses the 50 oz Ed set aside.
>
> **What it will do:** 15 gpm all season, not 30. In February, the hardest month, I expect these monthly averages at the outlet:
>
> | mg/L as N | Skid outlet | Permit limit |
> |---|---|---|
> | Total inorganic nitrogen | 5.3 | 6.0 |
> | Ammonia | 3.4 | 3.6 |
>
> With bad or good luck, February could take anywhere from about 12.5 to 18 gpm. Getting 30 through the winter would take about 125 oz, and Bannock can't safely put more than about 74 oz in that layer.
>
> **Where I differ from Noah:**
> - **Ammonia:** his smaller particles would put it at about 4.0, over the limit.
> - **Column B:** this looks like sulfide poisoning, not scale or cold. I estimate about 11 µg/L, and the weekly samples can't see below 50.
>
> **What has to be true:**
> 1. The sand in V-110 is swapped for a sulfide guard that takes out 95%. Without one, the skid goes over the limit by mid-December.
> 2. The hydrogen saturator runs at 90 psig. At 45 the hydrogen runs out about halfway through the nitrate. Jennifer needs to check the relief setting and the pump.
> 3. The 6 nm recipe performs as the lab curve predicts. Nobody has made that exact recipe yet.
> 4. The feed stops after each 2 West round until the nitrate spike passes.
>
> **Please hold the sponge and the signed specification until about 26 March.** The specification is ready for Donna, but the guard and the 6 nm recipe should both be tested this winter first. 2 West only drains into the adit line from November to April. Waiting still gets beads here by mid-July, inside Bannock's 31 March price date.
>
> **What I assumed:**
> - Nitrate keeps rising 1 mg/L a year.
> - The bleach went through column B at its normal flow; Mason can confirm.
> - A few reject limits (crush strength, fines, size spread, CO uptake and the activity pass mark) are my judgment, so look those over before it goes out.
> - The guard media, the hydrogen probe and the winter tests are not priced.
>
> Files are in output/:
> - Elk_Saddle_catalyst_design_report.docx
> - Elk_Saddle_catalyst_calcs.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recipe, 15 gpm flow and coater specification are sound and clearly argued. The faults are small: even a filter removing only 90% keeps the discharge within permit limits, and spare beads cover any short delivery.
- **Nothing** (the middle answer). The recipe, flow and order are well supported and the risks are stated. Even a filter that only just passes the winter test keeps the water within limits; the other slips change nothing at the 50 ounces recommended.
- **Nothing**. The recipe, flow and specification hold together and match the lab data. The faults are small: a filter just scraping through the winter test would still keep February within the permit, and spare beads cover a slightly short delivery.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**
  - Work out the rate expected after 28 days with 95% sulfide removal, including normal aging, then raise the report's winter test pass mark from 80% to about 84%. (20 minutes)
  - Make the workbook's metal-limit check and verdict use the shallow-layer figure it already calculates, relabel the check, and confirm 50 oz passes while 80 oz is flagged. (15 minutes)
- **45 minutes** (counts)
  - Work out the 28-day rate expected with 95% sulfide removal plus normal aging, then raise the section 7 pass mark from 80% to about 84% and show the sum in the workbook. (25 minutes)
  - Make the workbook's layer-limit check and headline verdict use the shallowest layer the coater may deliver, relabel it on every sheet, and test at 50, 74 and 80 oz. (20 minutes)
- **50 minutes**
  - Work out the rate expected after 28 days with 95% of sulfide removed, then raise the winter test's pass mark in section 7 from 80% to about 84%. (30 minutes)
  - Make the workbook's layer-limit check and headline verdict use the shallowest layer the coater may deliver, relabel them, and test that orders above about 74 oz are flagged. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says the sulfide filter must remove 95%, but its winter test passes at 80% of first-day rate after 28 days. That mark accepts about 90% removal. Proving 95% needs about 84%, so the palladium could be released on a filter that falls short. *(reasoning or advice)*
2. The workbook's headline verdict checks the coater's metal limit only at the nominal layer depth. At 80 oz it says "WORKS ALL SEASON", though the report says anything above about 74 oz is unsafe. It should flag those orders. *(does not work)*

Slips that would do no harm:

1. The specification accepts a delivery of 1,040 kg, but filling the two vessels takes 1,042.5 kg, plus 7.5 kg for samples. The minimum should be about 1,050 kg. The spare uncoated beads would cover the small gap. *(fact or figure)*
2. The Figure 1 caption says the red zone, starting near 86 oz, is past the coater's limit at any depth they would deliver. 86 oz is the limit at nominal depth only; at the deep end of tolerance it is about 97 oz. *(fact or figure)*
3. The report says the palladium in test bead TP-232 rises to three quarters use at February temperature. The workbook gives about two thirds for that bead; three quarters is the figure for the new 6 nm recipe. *(fact or figure)*

The verdict: A firm, well-supported design: it picks the right recipe, finds the sulfide and hydrogen problems, and says plainly that 50 oz gives 15 gpm, not 30. The filter test's pass mark is too lenient, and the workbook approves palladium orders the report calls unsafe.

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
| What it does best | It finds the real constraints in the lab data (sulfide poisoning, hydrogen shortage, the ammonia limit) and turns them into one firm, buildable recipe. | It finds the real constraints (ammonia limit, hidden sulfide poisoning, hydrogen shortage, over-covered large particles) and turns them into one clear recipe and an honest 15 gpm. | It finds the real causes in the lab data (over-covered large particles, sulfide poisoning, too little hydrogen) and turns them into one firm, buildable recipe. |
| What holds it back | The winter guard test passes at about 90% sulfide removal although the design calls for 95%, so palladium could be released on a weak filter. | The winter guard test passes at 80% of first-day rate, which would accept a sulfide filter that misses the 95% removal the design relies on. | The winter test of the sulfide filter passes at about 90% removal when the design needs 95%, so palladium could be released too early. |
| Why this grade | It makes a clear call, corrects the earlier draft's serious errors with evidence, and supplies a near-ready order specification and live workbook. The loose filter test and incomplete workbook warning are easily fixed and don't change the recipe. | It makes a firm, well-supported call, corrects the earlier draft's serious errors, and supplies a near-ready order specification and a live workbook. The loose filter test and over-generous workbook verdict need quick fixes but don't undermine the design. | It makes one clear call, honestly says 15 gpm rather than 30, and corrects the earlier draft's serious errors with evidence. The loose filter test and workbook flag need fixing, but the 50 oz order itself stands. |

<details>
<summary>1 report that did not hold when checked</summary>

- The two activity limits do not work together at the planned flow. A lot that just passes both (k of 0.018 per min and 5.7% ammonia) would put February total inorganic nitrogen over 6.0 at 15 gpm. The pass mark on k alone already uses up the whole margin, as the report says, so there is no room left for ammonia above target.
  - Dropped: The sum is right (about 6.14), but it stacks two worst cases. Trimming to about 14.6 gpm fixes it, inside the stated 12.5 to 18 range.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read the brief, inputs, report and message. Checked the adit and batch data copied into the workbook against the source files: no mismatches.
- Checked the first-order fits, activation energies (44 kJ/mol powder, 35 kJ/mol bead), adit-water factor (0.71) and indium optimum (0.42 per surface Pd, so In:Pd 0.076 at 6 nm). All hold.
- Refitted the bead diffusivity: best value 2.975e-6 against 2.97e-6 used. Holds.
- Recalculated the workbook in LibreOffice at 15, 25 and 30 gpm, 125 oz, 45 psig, and 0, 90 and 95% guard. Formulas are live, there are no errors, and the report's figures reproduce.
- Checked the hydrogen balance, 82 psig break-even, 2 West spike, bleach volume, sulfide estimate (11 µg/L), wear loss, cost and dates. All hold.
- Worked back from the guard column pass mark to the removal it proves: it accepts about 90%, not the 95% the design needs.
- Recalculated the Bannock layer limit at 85, 100 and 115 µm: 74, 86 and 97 oz. The Figure 1 caption is wrong about the red zone.
- Checked the specification against capability sheet section 8. All required items are present and the activity-test numbers agree, but the minimum delivered mass is below the vessel fill mass.
- Looked at all eight report page images: no overlaps or unreadable parts.

Inspector 2:

- Refitted and traced the batch rates, 44 kJ/mol activation energy, 0.71 adit-water factor, indium-per-surface-Pd curve (peak 0.42, so In:Pd 0.076 at 6 nm) and ammonia share against size: all agree with the lab data.
- Compared the copied raw data with inputs/: 112 weekly water rows (numeric columns) and 324 batch rows (nitrate), no mismatches. The 13 Nov 2024 upset sample is left out of the means and labelled as such.
- Recalculated the workbook in LibreOffice at 12, 15, 15.6, 25 and 30 gpm, at 50, 74, 80 and 125 oz, with a 90% guard and with the rate 15% low: formulas are live, no error cells, and the report's figures reproduce.
- Checked hydrogen at 12.1 psia: 3.2 mmol/L at 45 psig, 5.65 at 90 psig, break-even 82 psig, stall near 12 mg/L nitrate. All correct.
- Checked loading: bed 1,042 kg, 94% yield, 0.139 wt% Pd, 0.47 wt% in the layer, 86 oz nominal and 74 oz shallow-layer limits. All correct.
- Checked the column B sulfide estimate (8 mg S, 11 µg/L), the bleach volume, the wear loss and Bannock's bill (\$90,750). All correct.
- Checked permit limits, season dates, the 60-day DEQ notice, 16-week lead time and 31 March price date against inputs/. All correct.
- Checked the specification against Bannock's section 8 list: every item they ask for is there. The In:Pd, size and depth tolerances match CS-14.
- Back-calculated the guard test pass mark using the workbook's own aging and sulfide-loss rates: it does not match the 95% requirement.
- Viewed all eight report pages and three figures: legible, with no overlaps. One caption statement is wrong.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE RECIPE. Pd-In on S-18 alumina, 1.8 mm. C60 colloid (6.0 nm number average, about 6.3 nm surface-weighted). EG-100 shell. In:Pd 0.075 atomic. Two beds, each 30 in across by 60 in deep, hold 1.39 m³ in total, which is 1,042 kg at 0.75 g/mL. 50 oz charged x 31.1035 g x 94% = 1,462 g on the beads = 0.14 wt% average, or 0.47 wt% in the shell. 77 oz gives 0.22 wt% average and 0.73 in the shell, still under the 0.80 limit. Above about 85 oz, EG-100 breaks that limit.
   - The work **agrees**
2. LAB FITS (first-order in nitrate). TP-205 powder, 22 °C: 1.6-1.7 L/min per g Pd, or about 6 per g of surface Pd. Surface fraction is about 1.12/d: 0.40 at 2.8 nm, 0.27 at 4.1, 0.18 at 6.2, 0.135 at 8.3. CO uptake on Pd-only TP-201 gives 0.275, which confirms it. CO uptake on finished catalysts reads low because indium covers the surface, so the large sizes Noah worked out are not sintering. Rate per surface Pd against indium coverage: 0.11 gives 1.3; 0.23 gives 3.8; 0.32 gives 5.6; 0.42 gives 6.0; 0.55 gives 5.0; 0.75 gives 1.9; 1.05 gives zero. The other sizes fall on the same curve: TP-213 (8.3 nm, coverage 0.42) gives 6.1 and TP-214 (2.8 nm, 0.43) gives 6.0. TP-210 was at 0.63 and TP-211 at 0.84. Using 0.115 on C60 gives coverage of about 0.64 and loses about 40% of the rate.
   - The work **agrees**
3. AMMONIA SHARE of nitrogen converted. Powders: about 12% at 2.8 nm, 7.4% at 4.1, 4.2% at 6.2, 2.8% at 8.3. The 100 µm bead adds about a tenth to a quarter. Column B with 4.1 nm beads made about 8%. February 2026, about 22 mg/L converted: C45 about 6.8%, total 3.8 mg/L, fails 3.6. C60 about 4.6%, total 3.3, passes. C80 about 3.1%, total 3.0, passes but needs about 95 oz at 30 gpm. January is nearly as bad.
   - The work **agrees**
4. TEMPERATURE. Powder activation energy is about 44 kJ/mol fitted (42-48 acceptable); beads give 35. The rate at 4.8 °C is about 0.32 of the 22 °C rate. The adit-water factor is about 0.70. Fraction of metal used at 22 °C: uniform bead 0.25, 100 µm shell 0.46. For the pilot shell at 4.8 °C it is about 0.74-0.81. Run B26-028 is void and should be left out.
   - The work **agrees**
5. SIZING, February 2026. Nitrate + nitrite 24.9, ammonia 2.28, 4.8 °C. The nitrogen limit of 6.0 less about 3.3 ammonia and 0.2 nitrite leaves nitrate at 2.5 or below, about 90% removal. Allowances: ageing to about 0.77 of fresh activity (column A's observed rate fell about 13%, and the underlying loss is larger because diffusion masks part of it), 8 µm wear (9% of metal), and water-film resistance of about 8%. Result: 77 oz charged at 30 gpm. Different fair allowances give 60-95. Without ageing or wear it is still 53. Other options at 30 gpm: C60 with EG-200, 102 oz; uniform, about 200 oz; C45 with EG-100, 67 oz but fails ammonia; C60 on 3.0 mm beads, about 114 oz; carbon, about 130 oz because of wear. At 50 oz and 30 gpm by season end in February: nitrate 4.7, ammonia 3.2, total nitrogen about 8.1, over the limit.
   - The work **differs, and the work is right**: Work needs about 125 oz for 30 gpm; it adds the nitrate rise and the measured 0.79 column-to-basket loss.
6. FLOW THAT 50 OZ HOLDS (aged catalyst): November 30+ gpm, December about 28, January about 22, February about 21-22, March about 23. The alternative is to ask for about 80 oz: 30 more at \$1,145 = about \$34,000 of metal, mostly recovered later. Either course earns full marks if it is chosen firmly with figures. Extra margin is also fine.
   - The work **differs, and the work is right**: Work gives 28, 21, 17, 16, 16 gpm; lower because of rising nitrate, measured bed loss and a 5.5 target.
7. HYDROGEN. Nitrate to nitrogen gas takes 2.5 H2 per N; nitrate to ammonia takes 4; dissolved oxygen takes 2 per O2. Converting 22.2 mg/L N (1.59 mmol/L) needs about 4.1 mmol/L. Oxygen at 10.3 mg/L needs 0.64 more. Total about 4.7. Solubility near 5 °C is about 0.9 mmol/L per atm. At 45 psig and 12.1 psia site pressure the total is 3.9 atm; x 98% H2 x 90% approach = about 3.1 mmol/L. That caps removal at about 13-14 mg/L N, leaving nitrate near 11. Break-even is about 74 psig; 90 psig gives about 5.6. With re-saturation between the vessels, the first stage should be at about 60 psig or more. All this is within the 125 psig vessel rating. Any reasonable solubility value (0.8-0.95) leads to the same conclusion.
   - The work **agrees**
8. SULFIDE. 50 oz of C60 has about 2.4-2.6 mol of surface palladium. 30 gpm is 164 m³ a day. At 0.05 mg/L that brings 0.26 mol of sulfur a day, so full coverage takes about 10 days at one sulfur per surface atom. Column B lost about half its rate in 13 days, which implies roughly 0.01-0.02 mg/L; the pilot would then last about 4-7 weeks, not a five-month season. Acceptable protection: sulfide-removing media in V-110 (iron-based or zinc-oxide media), or controlled oxidation ahead of the saturator with no oxidant left over. Ask for a sulfide test that reads to about 0.005 mg/L or lower, and a check at the mine in January-February. Bleach cleaning works but strips some indium (14 µg/L in the spent solution), and the 0.011 mg/L chlorine limit means the waste goes to a tote.
   - The work **agrees**
9. COPPER. Pd-Cu was slightly faster per gram at its best, but made about 14% ammonia and released 9-26 µg/L copper.
   - The work **agrees**
10. SPECIFICATION LIMITS. Markers should look for sensible numbers tied to the coater's stated tolerances, such as Pd ±5-10%, In:Pd 0.075 ±5%, colloid 6.0 ±0.5 nm, shell 100 ±15 µm, and an activity test with a stated pass mark. A pass mark on ground beads in lab water at 22 °C would be about 1.0-1.1 L/min per g Pd before tolerance (6 x 0.18). For whole beads it is lower, roughly 0.5-0.7.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Indium ratio depends on particle size. The lab optimum of 0.115 (batch log) was found on 4.1 nm particles. Larger particles have a smaller share of surface atoms, so the same ratio over-covers them. Needs the TEM counts, ICP results and the surface-fraction rule (about 1.12 divided by diameter in nm). The coater repeats 0.115 if the order is silent. A professional resets it to about 0.075 for C60.
- Ammonia, not total nitrogen, decides particle size. Small particles are faster per gram but make more ammonia, and diffusion in beads adds to it. The adit water already carries 2.3 mg/L in winter and the November-April limit is 3.6. Needs the batch data, water record and permit together.
- Bead data hide the true temperature effect. Noah's 35 kJ/mol comes from beads where diffusion limits the rate. He also used yearly average water. Powder runs give about 45. At 5 °C the reaction slows more than diffusion does, so more of the shell is used.
- Palladium, flow and limits do not all fit. With everything allowed for, 30 gpm in February needs about 77 oz and 50 oz are available. Even with no ageing or wear it needs about 53. The best answer is to turn the flow down in January-March or justify more ounces. C45 looks like the way out (about 67 oz), but fails on ammonia and still exceeds 50.
- Hydrogen is short whatever catalyst is used. The data sheet shows a single saturator at 45 psig, and no gas bubbles reach the beds. Stoichiometry, hydrogen solubility and the water's dissolved oxygen show supply is about two thirds of the need. The same sheet allows 90 psig and has a spare nozzle between the vessels.
- Sulfide poisoning is hidden behind non-detects. Column B, the field notes and the open totes used for column A point to sulfide. The weekly record says below 0.05 mg/L every time, but that reporting limit is high enough to kill the bed within weeks.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Chooses the 6 nm colloid (C60) because smaller particles break the winter ammonia limit. | Picks C60 and shows the ammonia sum for the worst month: about 2.3 mg/L already in the water plus ammonia made by the catalyst, against the 3.6 mg/L limit. Expected: C60 about 3.2-3.5 (passes); C45 about 3.65-4.0 (fails). |
| c2 | 11 | Resets the indium-to-palladium atomic ratio for the chosen particle size instead of keeping 0.115. | Works from indium atoms per surface palladium atom (best near 0.4, acceptable 0.35-0.47) and gives an In:Pd atomic ratio of 0.065-0.085 for C60, centre about 0.075. If C80 was chosen: 0.050-0.065. The figure in the specification matches. |
| c3 | 4 | Explains that 6 and 8 nm looked poor in Noah's series because they carried too much indium. | Shows with TP-213 (8 nm, In:Pd about 0.057), and ideally TP-214, that rate per surface palladium is about the same at every size once indium coverage matches: roughly 6 L/min per g surface Pd at 22 °C. |
| c4 | 9 | Carries the rate to winter temperature using powder data, treating diffusion inside the bead separately. | Activation energy of 42-48 kJ/mol from powder runs (5-35 °C), not the 35 from beads. Says the bead value is masked by diffusion. Works out the fraction of the shell in use at about 5 °C (roughly 0.65-0.85 for a 100 µm shell) instead of reusing the 22 °C value of about 0.46. |
| c5 | 7 | Chooses the 100 µm shell on 1.8 mm alumina, tested against wear, layer loading and diffusion. | Picks EG-100 on S-18. Shows that EG-50 breaks the coater's 0.80 wt% layer limit (about 0.89 wt% at 50 oz) or loses about 17% of its metal to wear, and that EG-200 or uniform needs far more palladium. Allows for about 9% metal loss on EG-100. |
| c6 | 5 | Sizes for the worst winter calendar month, not yearly averages. | Uses monthly averages close to February 2026: 4.8 °C, nitrate-N 24.7, ammonia-N 2.3 mg/L. Also applies the adit-water slowdown (about 0.7 of the lab-water rate). |
| c7 | 13 | States plainly that 50 oz will not hold 30 gpm in midwinter, and settles what gives. | Gives charged ounces needed for 30 gpm in the worst month (60-95 oz, reference 77) and the flow 50 oz will hold (18-25 gpm, reference about 21.5), including catalyst ageing and the 94% yield. Then commits to one course: 50 oz with reduced January-March flow, or a costed request for more ounces. |
| c8 | 11 | Finds that the saturator at 45 psig cannot dissolve enough hydrogen, and gives a workable fix. | Compares hydrogen needed (4.3-5.0 mmol/L, including dissolved oxygen) with that supplied at 45 psig (2.9-3.6 mmol/L). Fix: run S-150 at about 75-90 psig, or add hydrogen again between the vessels through N-6. Says less flow or more palladium does not cure it. |
| c9 | 7 | Blames sulfide, not hardness scale or cold, for column B losing half its rate. | Cites at least three facts: acid wash did nothing; bleach restored about 90%; column A saw the same hardness and held up; open totes let sulfide escape; egg smell at the tap; old-stope water November to April; no pressure rise. Drops Noah's antiscalant and citric wash. |
| c10 | 8 | Shows 'below 0.05 mg/L sulfide' is not safe, and protects the catalyst. | Compares sulfide arriving with surface palladium. At 0.05 mg/L and 30 gpm the surface is covered in about 1-3 weeks (reference 10 days), or column B implies about 0.01-0.02 mg/L. Requires sulfide removal ahead of the beds, such as new media in V-110, and a low-level sulfide test. Bleach is a backup, with chlorine kept from the outfall. |
| c11 | 6 | Specification can be sent as it stands, with consistent numbers and rejection limits. | Gives S-18, about 1,040 kg dry (1,000-1,100), average Pd wt% that agrees with the ounces (about 0.14% for 50 oz, 0.22% for 77), C60, EG-100, In:Pd ratio, ounces charged, and numerical reject limits for palladium, ratio, size, shell depth and fines, plus an activity test with a pass mark and packing condition. |
| c12 | 4 | Changing flow or ounces in the workbook changes predicted outlet nitrogen. | Flow and ounces are input cells. Changing either one updates outlet nitrate, ammonia and total nitrogen through live formulas. Rate fits trace back to the run data. No formula errors. |
| c13 | 4 | Page one gives Walter and Beatriz the answer without needing the rest. | First page states, in plain words, the recipe, ounces and cost, flow by month or season, the expected margin on the nitrogen and ammonia limits, and what must be done first (hydrogen pressure, sulfide protection). |

Fatal mistakes:

- Tells Walter that the pilot will run 30 gpm on 50 oz through January to March within the limits.
- Sends the coater a specification for a palladium-copper catalyst. Column C released 9-26 µg/L copper against a 5.2 µg/L monthly limit.
- The specification leaves out the particle size, palladium loading or promoter ratio, or contradicts the report on any of them, so the wrong catalyst would be made.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
