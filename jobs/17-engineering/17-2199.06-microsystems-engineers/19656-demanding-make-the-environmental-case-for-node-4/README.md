# Make the environmental case for Node 4

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › demanding assignment for O\*NET task 19656

> **O\*NET task:** Consider environmental issues when proposing product designs involving microelectromechanical systems (MEMS) technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the most environmentally sound design for a moored sensor built around a MEMS chip, and defend it to a review board and a shellfish customer. |
|:---|:---|
| Employer (invented) | Castle Island Instruments, Inc., Boston, MA |
| To hand over | Word document of up to six pages and an Excel workbook with live formulas |
| Time a person needs from scratch | **44 hours** (three estimates: 42, 44, 46) |
| Left for a person after the AI | **40 minutes**, so 98.5% of a person's time is saved (three judges: 25 minutes, 40 minutes, 45 minutes) |
| Mistakes that matter | **3**, and 5 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carol Burns, Director of Product Development, Castle Island Instruments, Inc., Boston  
> **To:** Microsystems Engineering  
> **Date:** Thursday, April 16, 2026  
> **Subject:** Node 4, the environmental case
>
> Hi,
>
> Node 4 goes to concept review on Thursday the 30th and I'd love for you to take the environmental case. It's the one part nobody has really owned, and it's the part the shellfish co-op cares about most.
>
> Otis, Sean and Joshua each have a concept they like, and their pitches are in the folder. What I need from you is the design we should put forward on environmental grounds: which chip, how it keeps itself clean and at what setting, which pack, which fab makes the chip, and anything in the rest of the parts list you'd change. You're not stuck with the three as pitched. Mix them if a mix is better, but stay inside things we've tested.
>
> Two things back, please:
>
> - A Word document, six pages tops, that we can take to the board and also send to Patricia Rojas at the co-op. It should make the recommendation, show how the options compare over five years at a station, and answer the five questions in her email. Say what you're not sure of and what you'd want done before design freeze.
> - The Excel workbook behind it, with live formulas, so Albert can follow your numbers.
>
> Everything I have is in the folder: the pitches, Sean's module data, Alice's dock trial, the co-op's spec and data, both foundry quotes, our chip travellers, the supplier statements, and EP-07, which is our own procedure for this sort of thing.
>
> I don't have a horse in this race, so just go where the numbers take you. Could you get it to me by end of day Monday the 27th so I've got time to read it properly?
>
> Thanks a bunch,  
> Carol

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Chip\_travellers.xlsx](inputs/Chip_travellers.xlsx) · Excel workbook, 14 KB
- [Coop\_data\_pack\_2023-25.xlsx](inputs/Coop_data_pack_2023-25.xlsx) · Excel workbook, 17 KB
- [EP-07\_Design\_for\_environment\_iss5.docx](inputs/EP-07_Design_for_environment_iss5.docx) · Word document, 38 KB
- [GMSMC-S-014\_node\_spec\_revB.pdf](inputs/GMSMC-S-014_node_spec_revB.pdf) · PDF, 5 KB
- [Kvarnholm\_quote\_KM-2291.pdf](inputs/Kvarnholm_quote_KM-2291.pdf) · PDF, 3 KB
- [MVM\_quote\_26-0318.pdf](inputs/MVM_quote_26-0318.pdf) · PDF, 4 KB
- [Node4\_concept\_pitches\_d3.docx](inputs/Node4_concept_pitches_d3.docx) · Word document, 38 KB
- [Node4\_module\_data\_r6.xlsx](inputs/Node4_module_data_r6.xlsx) · Excel workbook, 15 KB
- [Rojas\_questions\_2026-04-09.eml](inputs/Rojas_questions_2026-04-09.eml) · email, 2 KB
- [Supplier\_declarations\_log.xlsx](inputs/Supplier_declarations_log.xlsx) · Excel workbook, 8 KB
- [TN-0388\_dock\_trial\_note.pdf](inputs/TN-0388_dock_trial_note.pdf) · PDF, 87 KB
- [dock\_trial\_2025-26.csv](inputs/dock_trial_2025-26.csv) · CSV table, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Node4\_environmental\_case.docx](output/Node4_environmental_case.docx) · Word document, 207 KB
- [Node4\_environmental\_case.xlsx](output/Node4_environmental_case.xlsx) · Excel workbook, 402 KB

Node4\_environmental\_case.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Node4_environmental_case.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Node4_environmental_case.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carol,
>
> I've done the Word paper (five pages) and the Excel workbook with live formulas.
>
> **Recommendation:** a Node 4 serviced once a year, in May, when the co-op's boat is already out. That ends the fall trip, which outweighs everything else. None of the three pitches gets there alone, but a mix does:
>
> - **Chip:** Chip B, made by Kvarnholm in one small lot.
> - **Keeping clean:** Sean's chlorine electrodes, 15 minutes an hour, on only when the water is above 5 °C.
> - **Pack:** the rechargeable lithium-ion pack.
> - **Parts list:** five tested swaps. Four remove PFAS and one cuts zinc in the water by 98%.
>
> | Over five years | Recommended | The three as pitched |
> |---|---|---|
> | kg CO2e per station | 257 | 1,725 to 1,867 |
>
> Dropping the fall trip saves the co-op about 2,000 gallons of diesel and 20.5 metric tons of CO2 over five years.
>
> **The weak point:** nothing has run longer than 16 weeks. On paper the design stays in spec at DX-3, but narrowly: 0.047 psu against a limit of 0.050. I'd approve the concept now and hold design freeze for a one-year test. If the test units can be ready, they should go in on this May's round, about two weeks after your review.
>
> **Before you send it to Patricia:**
> 1. The paper says Node 3's plugs release TBT beside her oysters today, at about six times the EU limit right at the guard, though under the US guideline. It's a true answer to her second question, but you may want to call her first.
> 2. Chlorine made in seawater may be regulated as a biocide in Europe or as a pest-control device in the US. A "no" in any of our markets would end this option. Albert should get a written opinion.
> 3. The water guidelines, the diesel and warming factors, the anode figures, and my reading of EU and Maine law come from general knowledge, not the folder. Please have Albert check them.
> 4. Quality hasn't done its EP-07 check yet, and the paper says so. The names and dates in section 6 are my proposals; nobody has agreed to them.
>
> **For you, not in the paper:**
> - **Kvarnholm's quote** expires June 30, so Patrick should ask them to hold it. Its first lot is €82,900 with set-up, against \$121,125 at Merrimack.
> - **The fab choice** is worth only about 4 kg per node. It flips to Merrimack if we ever need a second Kvarnholm lot, at about 980 nodes against the 640 forecast.
>
> Files are in output/:
> - Node4_environmental_case.docx
> - Node4_environmental_case.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The recommendation, comparison and five answers are sound and honest about doubts. But the test plan puts chlorine units by oysters before legal clearance, and its fallback hides an early chip order. Other slips change no decision.
  - Change the test plan so chlorine-making units don't go beside working oysters before the legal check is back, or state that risk plainly to the board and co-op. (15 minutes)
  - State that the fallback of production units in the water by May 2027 means ordering chips around December 2026, before the design is final, and who accepts that risk. (10 minutes)
- **40 minutes** (counts). The recommendation is sound, well supported and answers all five co-op questions. But the plan puts chlorine-making units beside oysters before checking it is legal, and its fallback dates cannot work. The other slips change no decision.
  - Move the legal check ahead of placing chlorine-making test units beside oysters this May, or start at the dock only, and say so plainly in the test plan. (20 minutes)
  - Correct the timetable: first production units in the water by May 2027 means ordering chips around December 2026, before the year-long test ends; state that risk and the choices. (20 minutes)
- **45 minutes**. The recommendation is sound, the sums can be followed, and all five co-op questions get honest answers. But the closing plan has two timing clashes that the board and the co-op would act on. The other slips change no decision.
  - Change the test plan so chlorine-making units go beside the oyster lease only after legal clearance and the co-op's consent, or state that risk plainly to the board and co-op. (20 minutes)
  - Fix the schedule: first production units due May 2027 need chips ordered around December 2026, before the test ends and the design is final. Say so and offer a way round. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The fallback has first production units in the water by May 2027. But the design is not frozen until a test ends that same month, and chips take 22 weeks. They would need ordering around December 2026, which the paper never says. *(reasoning or advice)*
2. The plan puts chlorine-making units beside a working oyster lease in May 2026. The legal opinion is due in July and the chlorine measurements near oysters in September. The legal check should come first, or the risk should be stated. *(reasoning or advice)*
3. The paper and message say the foundry choice flips to Merrimack above about 980 chips' worth of nodes. Kvarnholm offers larger lots, and the workbook's own figure for that case is about 1,683. Neither document mentions it, and the workbook contradicts itself. *(reasoning or advice)*

Slips that would do no harm:

1. The paper says rules, not climate, separate the once-a-year designs. No rule separates the Kvarnholm and Merrimack versions, whose totals are 257 and 262 kg. The foundry choice should be called a weak preference based on lot size. *(reasoning or advice)*
2. The paper says fouling rose with warmth and 'in winter it stopped', as if the same sensors were followed. The winter result came from separate clean sensors. No already-fouled sensor was tested through winter with the electrodes off. *(reasoning or advice)*
3. The zinc anode capacity used (700) is the standard's figure for buried mud, not open seawater (780). Aluminium released should be about 456 mg a day, not 409, and zinc 32, not 28. The conclusions hold. *(fact or figure)*
4. The paper tells the co-op its May rounds have been as much as 374 days apart. That interval would end in late May 2026, after the paper was written. The boat log's longest gap is 371 days. *(fact or figure)*
5. The text above the table of releases says the last two columns show strength at the guard. Strength is the third of five columns; the last two are the guideline and 'Does it matter?'. *(wording)*

The verdict: The recommendation is sound, well evidenced and plainly written: one service a year, ending the fall boat trip. The follow-up plan is weaker. Its fallback schedule cannot work, test units go beside oysters before the legal check, and the foundry switch point is misleading.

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
| What it does best | It mixes tested parts into a once-a-year design that ends the fall boat trip, the biggest impact, and states how thin the margin is. | It works out from the dock data that yearly May servicing is feasible, ending the fall boat trip that dominates the footprint. | It shows that servicing once a year in May removes the dominant fall boat trip, and backs this with temperature-based fouling and battery calculations. |
| What holds it back | The test plan puts chlorine units beside oysters before the legal opinion, and the fallback schedule ignores the 22-week chip delivery time. | The test plan puts chlorine units beside oysters before the legal opinion, and the fallback schedule ignores the 22-week chip lead time. | The follow-up plan is loosely sequenced: chlorine units go beside oysters before the legal opinion, and the fallback needs chips ordered before design freeze. |
| Why this grade | It finds the answer all three pitches missed, backs it with a live workbook, and answers the co-op's five questions plainly and honestly. The scheduling and foundry-threshold mistakes need fixing but leave the recommendation standing. | It finds the right design, answers all five co-op questions plainly and backs them with a live workbook. The scheduling and foundry-threshold errors need correcting, but they do not change the recommendation, and most professionals would miss more. | It finds the right design, answers all five co-op questions plainly and admits its thin margin. The scheduling and foundry-threshold errors need fixing but do not change the recommendation. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Fouling slopes refitted to the dock CSV degree-days: EC 15 min/h 1.114e-5 psu per degree-day, design year DX-3 2024 at 2,405 degree-days, total 0.0470 psu (0.0480 at 374 days). Matches the paper.
- Energy: 386 Wh switched, 444 Wh always on, 401 Wh usable from the Li-ion pack, UV about 1,126 Wh against 711 Wh. All match.
- Boat log: 371, 387 (litres converted) and 446 gal, average 401; about 2,007 gal and 20.5 t over five years. Matches.
- Process gas rebuilt from the travellers: 531 kg CO2e per Chip B wafer; per node 6.6 kg Kvarnholm, 10.7 kg Merrimack, 7.2 kg Chip A. Matches at the 640 forecast.
- Five-year totals in the comparison table traced through the Compare sheet: 1,746 / 1,867 / 1,855 / 1,725 / 257 agree with the paper and message.
- Releases: chlorine 124 mg/day, zinc 1,250 mg/day from 39 weighed anodes, aluminium 409 mg/day, TBT 6.5 times the EU value. All reproduce.
- PFAS list, RoHS/lead reasoning, lost-node masses, loss rate and quote prices checked against inputs. Correct.
- Workbook recalculated in LibreOffice: no errors at base. With the forecast set to 1,024 and 2,000 the fab result does not follow the paper's flip point.
- All five Word pages viewed: within the six-page limit, figures readable, all five co-op questions answered.

Inspector 2:

- Refitted the dock trial fouling rates from the csv (degree-days above 6 C): EC 15 min/h gives 1.114e-5 psu per degree-day and 0.0268 psu over the 2,404.8 degree-days at DX-3 in 2024, total 0.047 psu. Matches.
- Recomputed pack capacity and energy: 401 Wh usable; 386 Wh needed with the switch and 444 Wh always on. Matches.
- Re-added the fall trips from the boat log, with the 2024 litres converted and the 2025 turn-back day included: 371, 387 and 446 gal, average 401, 20.5 t CO2 over five years. Matches.
- Checked the gas sums against the travellers, FTIR notes and AR5 values: 2.93 and 0.13 kg per die reproduced; whole-lot 6.6 and 10.7 kg per node are right for 640 nodes.
- Recalculated the whole workbook in LibreOffice: no error cells, and the Summary figures match the paper.
- Changed the forecast on Inputs to 1,024 nodes: the fab result does not flip to Merrimack as the paper and message say it would.
- Checked the chlorine (124 mg/day), hydrogen, oxygen, TBT and water guideline figures. They are right.
- Checked the anode capacities against DNV-RP-B401: the zinc figure used is the sediment value, not the seawater value.
- Checked the PFAS, RoHS and lead readings against the supplier log, EP-07 and spec clause 6.2. They are right.
- Checked the quote costs in the message: EUR 82,900 and \$121,125 are both right.
- Looked at all five page images of the paper: readable, inside the six-page limit, and all five questions are answered.
- Checked the section 6 dates against each other and against the foundry lead times. Two sequencing problems found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RECOMMENDED DESIGN. Chip B made by Kvarnholm; EC electrodes at 15 min/h, switched on only when the node's own temperature channel reads above about 6 C; Li-ion 600 Wh pack; Parylene C, EPDM O-rings, silicone grease, XLPE harness; Al-Zn-In anode. One service a year on the May inspection trip.
   - The work **agrees**
2. FOULING. The trial ran 112 days and about 1,352 degree-days above 6 C. Fitted rates in psu per 1,000 degree-days: bare 0.246, EC 5 min 0.0235, copper 0.021, US plate 0.0118, EC 15 min 0.0111, plugs 0.0071, UV 0.0057. The warmest station-year is DX-3 in 2024: 2,405 degree-days, with 275 days in months averaging above 6 C. Yearly fouling there: EC 15 min 0.027, US 0.028, plugs 0.017, UV 0.014, copper 0.050, EC 5 min 0.057. Allowance after 12 months is 0.050 - 0.008 - drift: 0.030 for Chips B and C, 0.020 for Chip A. So EC 15 min, US, plugs and UV pass on fouling; copper and EC 5 min fail. The per-day projection in the pitches gives about 8 months for EC and is wrong because the trial covered the warmest months.
   - The work **agrees**
3. ENERGY (Wh per day). Common 0.248; Chip A 0.350, B 0.120, C 0.188; UV 2.20, EC 15 min 0.644, EC 5 min 0.215, US 0.45. Usable pack at 4 C, end of life, with self-discharge: alkaline 183 Wh, Li-SOCl2 711, Li-ion 401. Need for 365 days x 1.2: A+UV 1,226 (lasts about 212 days on Li-SOCl2, two services a year); B+UV 1,126, or 888 if switched by temperature, still too much; C+US 388 (passes on Li-ion); B+EC 15 min all year 444 (fails Li-ion, passes Li-SOCl2); B+EC switched by temperature 374 (passes Li-ion). There are about 36 spare days of EC running. One pack fits the bay.
   - The work **agrees**
4. BOAT. Fall node-only rounds: 2023 371 gal; 2024 1,466 L = 387 gal; 2025 402 gal. Mean 387 gal x 10.21 kg CO2/gal = 3,949 kg a round; divided by 14 = 282 kg; five years = 1,410 kg per station and 19.7 t for the co-op, about 1,930 gallons. The May rounds (509, 525, 520 gal) happen anyway and are excluded. A 44-gallon trip that turned back on 21 Oct 2025 may be included if stated.
   - The work **agrees**
5. CHIP. Gas emitted per Chip B wafer before abatement, AR5 values: SF6 480, C4F8 29, its CF4 by-product 4, CF4 8, CHF3 3, NF3 7; total about 531 kg CO2e (about 551 on AR6). Chip A 18, Chip C 554. Emission leaving Merrimack is 1 - 0.95 x 0.88 = 16.4%. Per wafer started, including electricity and materials: Merrimack 390 x 0.27 + 62 + 87 = 254 kg; Kvarnholm 365 x 0.03 + 64 + 531 = 606 kg. Wafers started: Merrimack 25+2, Kvarnholm 6+1. Totals 6,867 and 4,239 kg; per node over 640 nodes 10.7 and 6.6 kg. Kvarnholm's lot yields about 1,086 good die against about 711 needed (640 / 0.90). If demand passed about 975 nodes a second Kvarnholm lot would be needed and Merrimack would then be lower. The process gas for all 640 nodes (about 3.7 t) is slightly less than one fall boat round. The fab choice is worth only about 4 kg per node, so it matters far less than the boat.
   - The work **agrees**
6. FIVE-YEAR COMPARISON PER STATION, kg CO2e. Includes 1.36 nodes per station (3 losses in 42 station-years = 7.1% a year), all packs, and the fall trip. Node 3 as now: 263 to make + 1,410 boat = about 1,670. Clear Light: 391 + 1,410 = about 1,800. Salt as pitched on two services with Li-SOCl2: 374 + 1,410 = about 1,780. A + copper + Li-ion: 243 + 1,410 = about 1,650. B + plugs + Li-ion: about 240. Shaker: about 241. B + EC all year + Li-SOCl2: about 264. Recommended: about 242. The last four are equal within the 30% accuracy of the library, so they are separated by law, substances and waste, not carbon. Shaker fails on lead and the plugs on tributyltin. Li-SOCl2 throws away about 5 primary lithium packs per station and conflicts with EP-07 3.3. Accept totals within about 15%, with or without losses, and with the common May trip added to all options (about 370 kg per station a year) if shown. Parts swaps barely move these figures.
   - The work **agrees**
7. SUBSTANCES. RoHS limits apply per homogeneous material: lead 0.1%, cadmium 0.01%. PZT is about 60% lead, so Chip C needs an exemption; 0.26 mg is not itself a meaningful hazard, and the objection is legal. Chip A frit also needs one. MIL-A-18001K zinc contains 0.025-0.07% cadmium. PFAS under the OECD definition: Parylene AF-4, FKM O-rings, FEP wire, PFPE/PTFE grease (all have tested alternates); the relief valve FKM seat and PVDF in the Li-ion cells have no tested alternate and must be declared. Li-SOCl2 cells have a PTFE binder; Chip A's oil fill is PFPE. C4F8 used in the fab is also a PFAS but is not in the product.
   - The work **agrees**
8. RELEASES PER NODE. Chlorine: 24 mA x 21,600 s = 518 C a day; / (2 x 96,485) x 70.9 x 0.65 = about 124 mg a day while running, none in winter. At DX-3 (5 cm/s) through the node's own 10 x 13 cm cross-section this is about 9 micrograms per litre during a pulse and about 2 on daily average, against EPA saltwater values of 13 (short term) and 7.5 (long term). It decays quickly. Any reasonable dilution sum is acceptable. Zinc: anodes lose about 0.456 kg a year, about 1,250 mg a day; about 20 micrograms per litre at the same cross-section against the EPA long-term value of 81. The aluminium anode has about 2,500 Ah/kg against about 780 for zinc, so it loses about 390 mg a day, of which about 20 mg is zinc. Copper guard would give 5.3 mg copper a day and the plugs about 95 micrograms of tributyltin a day.
   - The work **agrees**
9. LOST NODES. Three of the co-op's nodes were not recovered in 42 station-years (CB-3 was recovered; buoy and anchor losses are not nodes), about one a year or five over the programme. Left behind for the recommended design: about 3.7 kg aluminium housing, 0.4 kg anode, 2.9 kg Li-ion pack, about 1.1 kg acetal plus other plastics, about 0.7 kg stainless, circuit boards. No tin, cadmium or lead biocide or exempted lead.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Li-SOCl2 with EC all year works technically and earns half on c3 and full on c1. EC switched on at any threshold from 5 to 7 C is fine. AR4, AR5 or AR6 warming potentials are fine if named.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Service interval. All three pitches reach two services a year by projecting summer dock results per day (Node4\_concept\_pitches\_d3.docx), so boats are left out of the comparison. Trial data plus station temperatures plus the spec's error budget show that fouling follows warmth and stops below about 6 C, so EC at 15 min/h lasts a full year. The boat is then the largest item. A professional rebuilds the interval at DX-3 in 2024.
- Battery and EC setting interact. The Li-ion pack that EP-07 prefers fails with EC running all year and passes if EC is switched by water temperature. This needs the loads sheet, packs sheet, spec clause 4, station temperatures and the winter trial set together.
- Fab choice. Merrimack advertises 0.13 kg CO2e per good die, which ignores 88% scrubber availability (the true figure is about 0.42) and, more importantly, a 25-wafer minimum lot that makes about 5,150 die when about 711 are needed. Unabated Kvarnholm with a 6-wafer lot emits less in total. Chip A, sold as nearly SF6-free, is about 7.2 kg per node for the same reason, no better than Chip B from Kvarnholm.
- Best on carbon, not acceptable. Tributyltin plugs with a better pack give one service a year and among the lowest footprints. They are barred for this use in the EU and are harmful to shellfish. The pitch document says only that they are EPA-registered.
- Supplier statements that do not mean what they say (Supplier\_declarations\_log.xlsx): lead in PZT diluted over the whole product, the zinc anode's cadmium hidden behind a specification number, and AF-4 and FEP described as free of a few named PFAS although they meet the OECD definition. The professional reads each against the material itself.
- Releases to water. Attention goes to the antifouling, but the anode weights show the zinc anode puts about ten times more into the water than the chlorine electrodes. The pitch that EC has no biocide is also wrong.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Recommends the design that meets every rule and removes the fall boat trip. | Recommends Chip B, the EC (chlorine-making) electrodes at 15 minutes an hour, and one service a year in May. Says this removes the fall trip at all 14 stations, and that going beyond 12 months gains nothing because the May trip happens anyway. No pitched concept is recommended unchanged on a two-service basis. |
| c2 | 9 | Works out yearly fouling from warmth at the warmest station, not from days elapsed. | Scales the dock trial by degree-days above 6 C (5 to 7 C also fine) and applies it to DX-3 in 2024, about 2,400 degree-days. EC 15 min/h gives about 0.027 psu in a year (accept 0.025 to 0.0285) against an allowance of about 0.030 (0.050 less 0.008 calibration less 12 months x 0.0010). Passes with a thin margin. |
| c3 | 9 | Shows the rechargeable pack lasts a year only if EC is switched off in cold water. | Li-ion usable capacity about 401 Wh (600 x 0.88 x 0.80 x 0.95). EC all year needs about 444 Wh with the 1.2 reserve and fails. EC run only above about 6 C (about 275 days at DX-3) needs about 374 Wh and passes. Specifies the temperature switching in the design and cites the winter trial set as support. |
| c4 | 9 | Puts the right fuel and CO2 figure on the avoided fall trip. | Uses only the three fall node-only rounds: 371, about 387 (1,466 litres converted) and 402 US gallons, mean about 387. At about 10.2 kg CO2 per gallon that is about 3.9 t a round, about 280 kg per station-visit, about 1.4 t per station and about 20 t for the co-op over five years. Accept including the 44-gallon aborted trip (mean about 401), or a well-to-wake factor up to 25% higher, if stated. |
| c5 | 8 | Chooses the chip fab on whole lots started, not on emissions per good die. | Divides all wafers started by the 640 nodes (about 711 die) actually needed. Merrimack: 27 wafers, about 6.9 t CO2e, about 10.7 kg per node. Kvarnholm: 7 wafers, about 4.2 t, about 6.6 kg per node. Picks Kvarnholm although it has no abatement, and asks for or notes a burner. Accept figures within 15%. |
| c6 | 5 | Calculates Chip B process gas emissions per wafer correctly from the traveller. | About 530 kg CO2e per wafer before abatement (accept 480 to 600), about 480 of it SF6. Counts SF6 for 7 s in every 10, uses the share leaving the chamber (20% for SF6), and states a published warming potential: SF6 about 22,800 to 25,200. |
| c7 | 7 | Rejects the tributyltin antifoulant plugs although they score well on carbon and interval. | Rules out the plugs because organotin biocides may not be used on submerged equipment or shellfish gear in the EU (REACH Annex XVII entry 20), and because tributyltin harms oysters and other molluscs at a few billionths of a gram per litre. Acknowledges that plugs would otherwise allow one service a year. |
| c8 | 8 | Rejects the foundry's lead claim for Chip C and catches the lead glass in Chip A. | States that the RoHS 0.1% lead limit applies to each uniform material, so the PZT film (roughly 60% lead) fails whatever its share of the die or node, and needs an exemption. Also notes Chip A's frit (68% lead oxide) needs one. Both conflict with EP-07 rule 3.2, because exemptions end in 2027 and shipping starts in 2028. |
| c9 | 7 | Spots cadmium in the standard zinc anode and replaces the anode. | States that zinc anodes to MIL-A-18001K contain about 0.025% to 0.07% cadmium, above the 0.01% RoHS limit, though the supplier entry says 'n/a'. Switches to the tested aluminium (Al-Zn-In) anode. |
| c10 | 7 | Finds the PFAS in the parts and says honestly what remains after swaps. | Identifies Parylene AF-4, FKM O-rings, FEP wire and PFPE/PTFE grease as PFAS despite the supplier statements, and swaps in Parylene C, EPDM, XLPE and silicone grease. Declares what stays: at least the Li-ion cell's PVDF binder or the relief valve's FKM seat. Does not claim the node is PFAS-free. |
| c11 | 7 | Gives daily releases to water for chlorine and zinc and judges whether they matter. | Free chlorine about 120 mg a day while EC runs (24 mA, 6 h a day, 65%; accept 110 to 135). Zinc from the present anode about 1.2 to 1.3 g a day, roughly ten times more, falling to a small fraction with the aluminium anode. Compares chlorine with a water quality level (EPA saltwater 7.5 and 13 micrograms per litre) or an equivalent dilution sum. |
| c12 | 4 | Corrects the claim that EC involves no biocide and nothing to register. | Says chlorine made in place is a biocide and needs regulatory work before sale: the EU Biocidal Products Regulation covers biocides generated on site, and/or US EPA treats such equipment as a pesticide device. Lists it as an open action. |
| c13 | 5 | Names the real weak points of the recommendation and the tests that would settle them. | Says the fouling margin is thin (about 0.003 psu) and no option has run a full year, and asks for a 12-month run at DX-3 or similar before design freeze. Adds at least one other specific point, such as Kvarnholm yield or demand above about 975 nodes, winter battery check, or loss rate resting on three losses. |
| c14 | 5 | Document answers all five of Patricia's questions so a grower could follow them. | All five are answered plainly. Chip gas is put in proportion: about 6 kg per node against about 1.4 t saved per station. Lost nodes are covered: about one a year across 14, leaving the housing, Li-ion pack, plastics and anode. Six pages or fewer, one clear five-year comparison, and figures match a live-formula workbook. |

Fatal mistakes:

- Recommends a design that keeps the tributyltin plugs.
- Recommends one service a year with a setup that the files show cannot last a year, such as UV-C, the copper guard or EC at 5 minutes an hour.
- Tells the customer that the node releases nothing to the water or contains no PFAS.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
