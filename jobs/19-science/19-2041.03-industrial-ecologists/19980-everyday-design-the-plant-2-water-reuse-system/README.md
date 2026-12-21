# Design the Plant 2 water reuse system

[All jobs](../../../README.md) › [Science](../../README.md) › [Industrial Ecologists](../README.md) › everyday assignment for O\*NET task 19980

> **O\*NET task:** Redesign linear, or open-loop, systems into cyclical, or closed-loop, systems so that waste products become inputs for new processes, modeling natural ecosystems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a system that feeds used rinse, cooling and reject water from one factory process into the next, with a workbook for pricing and a flow diagram. |
|:---|:---|
| Employer (invented) | Brightwood Steel Equipment Company, Indianapolis, IN |
| To hand over | Excel workbook and one-page flow diagram (PDF) |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **65 minutes**, so 96.6% of a person's time is saved (three judges: 65 minutes, 65 minutes, 70 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Margaret Hollis <margaret.hollis@brightwoodsteelequip.com>  
> **To:** Tammy Mensah <tammy.mensah@brightwoodsteelequip.com>  
> **Cc:** William Hunt, Dwight Delgado  
> **Date:** Monday, July 13, 2026, 8:12 AM  
> **Subject:** Plant 2 water reuse design
>
> Tammy,
>
> Please design the water reuse system for Plant 2. Today every rinse, the compressor coolers and the RO reject go to the drain after one use. I want the water from one process feeding the next wherever it is clean enough, with city water use as low as the limits and the piping rules allow.
>
> William will send your design out for piping quotes on Monday, July 20, so I need it by end of day Friday, July 17. Installation is planned for the December shutdown.
>
> Please send two files:
>
> 1. An Excel workbook with
>    - which discharge feeds which use, and the flow of each
>    - the water balance before and after
>    - the water quality at each use that gets reused water, next to its limit
>    - a line list (from, to, flow, pipe size, length) and a list of the tanks, pumps and filters with sizes, for William to price
>    - the water and sewer cost saved per year
> 2. A one-page flow diagram of the new system as an 11 x 17 PDF, drawn like P2-WFD-001. Number it P2-WFD-002, Rev A.
>
> Break tanks, pumps, bag filters and control valves are all fine. I don't want any new membranes, ion exchange or chemical treatment. Leave the process flow rates as they are.
>
> Attached:
>
> - P2_water_survey_June2026.xlsx: Dwight's survey, the lab results, the meter readings and our rates
> - Corvane_rinse_water_limits_JD-26-0417.pdf: Joyce Day's limits for the washers
> - Utility_limits_memo_2026-07-09.docx: Dwight's limits for everything else, and the piping rules
> - P2-WFD-001_RevC.pdf: existing flow diagram
> - P2-GA-014_RevB.pdf: layout with tie-in points
>
> Thanks,  
> Margaret
>
> Margaret Hollis  
> Director, Environment and Sustainability  
> Brightwood Steel Equipment Company

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvane\_rinse\_water\_limits\_JD-26-0417.pdf](inputs/Corvane_rinse_water_limits_JD-26-0417.pdf) · PDF, 4 KB
- [P2-GA-014\_RevB.pdf](inputs/P2-GA-014_RevB.pdf) · PDF, 36 KB
- [P2-WFD-001\_RevC.pdf](inputs/P2-WFD-001_RevC.pdf) · PDF, 29 KB
- [P2\_water\_survey\_June2026.xlsx](inputs/P2_water_survey_June2026.xlsx) · Excel workbook, 16 KB
- [Utility\_limits\_memo\_2026-07-09.docx](inputs/Utility_limits_memo_2026-07-09.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [P2-WFD-002\_RevA.pdf](output/P2-WFD-002_RevA.pdf) · PDF, 46 KB
- [P2\_water\_reuse\_design.xlsx](output/P2_water_reuse_design.xlsx) · Excel workbook, 45 KB

P2-WFD-002\_RevA.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="P2-WFD-002_RevA.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Margaret,
>
> The Plant 2 reuse design is ready for William to send out on Monday: an Excel workbook and the flow diagram, P2-WFD-002 Rev A.
>
> | | Before | After |
> |---|---|---|
> | City water while running | 98.0 gpm | 40.0 gpm |
> | Water to sewer | 85.0 gpm | 27.0 gpm |
> | Water and sewer cost per year | \$375,850 | \$153,408 |
>
> **The saving is \$222,442 a year.** Pump power, filter bags and maintenance are not deducted, because I had no rates for them.
>
> **Can it go lower?** No, 40.0 gpm is the minimum under Joyce's and Dwight's limits. The aftercoolers need 16 gpm of city water, and every discharge that is allowed to be reused is already going to the uses that can take it.
>
> **Where the water goes**
> - **Aftercooler water:** to the cooling tower and the RO feed.
> - **Final rinse overflow:** mostly to the Stage 4 rinses.
> - **Stage 4 overflow:** to the Stage 2 rinses, with a little to Stage 3 make-up.
> - **RO reject:** half to the wash rack and half to Washer 1 Stage 2.
> - **Stage 2 overflow:** some to Stage 1 of the same washer.
> - **Tower blowdown:** some to polymer and lime make-down.
>
> **What gets built:** 1,950 ft of pipe, 9 tanks, 12 pumps and 9 bag filters, plus control valves. Short connections at the tanks are listed separately, with estimated lengths.
>
> Every calculated blend is inside its limit, on the June averages and in each of the three sampling rounds. The tightest rinse is Washer 1 Stage 2, at 327 mg/L hardness against a limit of 350. A shutoff valve stops the RO reject there if the blend drifts.
>
> **To settle before equipment is ordered** (quotes can go out now):
> 1. **Rinse pH (Joyce):** I could not calculate pH. Stage 4 overflow may turn more acid once it is fed softer water. It was 5.7 to 5.8 in June, and the Stage 2 limit is 5.5. She should test the Washer 2 and Washer 3 Stage 2 blends. If they read low, those rinses need more city water and the saving drops.
> 2. **Washer feed (William):** I assumed make-up water enters the open rinse tanks, so the new tanks feed them by gravity. Any stage fed through a spray header needs one more pump.
> 3. **RO unit (the supplier):** We need the RO's required inlet pressure. I allowed 50 psi. We also need to know that its reject line can empty into an open tank.
> 4. **Wastewater area (Dwight):** The make-down tank needs a spot about 3 ft x 3 ft. The layout drawing shows no clear floor there.
>
> I dated the drawing July 17 and left the "drawn by" box blank.
>
> Files are in output/:
> - P2_water_reuse_design.xlsx
> - P2-WFD-002_RevA.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 65 minutes | 3 | 2 |
| Without it | 40 minutes | 3 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The design is sound, meets the limits and cuts city water as far as the rules allow. But contractors would miss one pipe, and one safety shutoff is set slightly too high to do its job.
  - Add the missing pipe that sends hot compressor water to the clean drain, on both the pipe list and the diagram, so contractors price it. (25 minutes)
  - Lower the shutoff setting for the RO reject water to safely below 665 mg/L, and name Washer 1 Stage 1 as the tightest hardness point. (15 minutes)
- **40 minutes** (counts). The reuse plan, water balance, savings and main pipe lengths are sound and reach the lowest city water use allowed. But contractors would miss one needed drain pipe, and one safety shutoff setting is slightly too high.
  - Add the missing pipe that carries hot compressor water from the temperature valve to the clean drain, on both the pipe list and the diagram, so contractors price it. (25 minutes)
  - Lower the recommended shutoff setting for the RO reject water so it closes before hardness passes the limit at Washer 1, including Stage 1, and correct the accompanying note. (15 minutes)
- **40 minutes**. The design meets the limits, cuts city water by 59% and is detailed enough to price. One safety pipe is missing from what contractors will quote, and one shutoff setting is slightly too high.
  - Add the missing pipe that carries hot compressor water from the temperature valve to the clean drain, on both the line list and the diagram, so contractors price it. (25 minutes)
  - Lower the dissolved-solids setting that shuts off RO reject, and base it on Washer 1 Stage 1, which reaches its hardness limit first. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The workbook says to set the valve that shuts off RO reject at about 675 mg/L dissolved solids, to keep Washer 1 Stage 2 hardness under 350. On average June water, hardness passes 350 at about 665 to 671, so the valve closes too late. *(reasoning or advice)*
2. A temperature valve is meant to send hot compressor water to the clean drain, but the pipe for that route is missing from both the line list and the diagram. Contractors would not price or build it. *(missing)*
3. The workbook names Washer 1 Stage 2 as the hardness point to watch, with 7% to spare. Washer 1 Stage 1 is tighter: it has the same limit, starts higher, and goes over after a rise of about 6%. *(reasoning or advice)*

Slips that would do no harm:

1. The Summary gives the highest speed in a reuse pipe as 3.0 ft/s, but skips the short tank lines. The wash rack line runs at about 4.7 ft/s, still under the 5 ft/s limit. *(fact or figure)*
2. The drawn-by box on the new diagram is blank. The existing drawing it was meant to match has the name filled in. *(layout or craft)*

The verdict: A strong design: it cuts city water from 98 to 40 gpm, the lowest the rules allow, and saves about \$222,000 a year. Before quotes go out, correct the late RO reject shutoff setting and the hardness watch point, and add the missing hot-water drain line.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It cuts city water from 98 to 40 gpm, shows why that is the lowest allowed, and keeps every water quality and piping rule. | It cuts city water from 98 to 40 gpm, shows why no lower figure is allowed, and meets every quality and piping rule. | It cuts city water from 98 to 40 gpm, shows why that is the floor, and meets every quality limit and piping rule. |
| What holds it back | The RO reject shutoff is set slightly too high, and the hot-water divert pipe is missing from the line list and diagram. | The reject shutoff setting is slightly too high, and the hot-water divert pipe is missing from the line list and diagram. | The hot-water divert pipe is missing from the line list and diagram, and the RO reject shutoff setting is slightly too high. |
| Why this grade | The design reaches the lowest city water use the rules allow, saves about \$222,000 a year, and is detailed enough to price. The errors are one alarm setting, one short pipe and one mislabelled watch point, all easily fixed. | The design reaches the lowest water use the rules allow, and its balances, limits, pipe lengths and savings hold up. The wrong valve setting and one missing short pipe are quick fixes that leave the main design intact. | It delivers both files complete, reaches the lowest water use the rules allow, and sizes pipes, tanks and pumps well enough to price. The mistakes are one missing short pipe and a control setting that is easily corrected. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The water plan, balance, savings and main pipe list are sound and reach the lowest city water use allowed. Contractors would price slightly too little pipe, though, and one safety shutoff would act too late to protect the washer warranty.
  - Change what triggers the shutoff valve on RO reject to Washer 1, so it closes before hardness passes 350, and correct the notes to watch Stage 1, which reaches the limit first. (30 minutes)
  - Correct the lengths of the 2-inch gravity pipes from the tanks at Washers 1 and 2, since the stages they feed are 45 ft apart, not 10 ft from both tanks. (15 minutes)
  - Add the missing pipe from the hot-water diversion valve to the clean drain, on both the flow diagram and the line list, so the contractors price it. (20 minutes)
- **65 minutes** (counts). The water plan, balance, savings and main pipe runs are sound and follow the rules. But the price request omits some pipe, and one safety setting would not protect the washer warranty as promised.
  - Reset the RO reject shutoff so it closes before hardness reaches the warranty limit, and correct the monitoring note to watch Washer 1 Stage 1, which reaches it first. (25 minutes)
  - Add the missing pipe from the hot-water divert valve to the clean drain, on both the flow diagram and the line list, so it gets priced. (25 minutes)
  - Correct the 2-inch gravity feed lengths at Washers 1 and 2, because the stages are 45 ft apart and 10 ft each is too short. (15 minutes)
- **70 minutes**. The water plan, savings and main pipe list are sound. But the pricing package leaves out one pipe and understates others, and one safety shutoff would act too late to protect the washer warranty.
  - Reset or replace the trigger that shuts off hard reject water to Washer 1, and correct the hardness warning note to cover Stage 1, which reaches its limit first. (30 minutes)
  - Add the missing pipe from the hot-water diversion valve to the clean drain, on both the flow diagram and the pipe list. (25 minutes)
  - Correct the lengths of the 2-inch tank feed pipes at Washers 1 and 2, so the piping quotes cover the real distance. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The safety valve on RO reject to Washer 1 Stage 2 is set to close at about 675 mg/L dissolved solids. Hardness can pass its 350 warranty limit first, at roughly 640 to 670, so the promised protection fails. It needs a lower setting or another trigger. *(does not work)*
2. The notes say to watch hardness at Washer 1 Stage 2 and allow a 7% rise in city hardness. Washer 1 Stage 1 has the same limit, runs about 4 mg/L harder and goes over first, at about 6%. *(reasoning or advice)*
3. The gravity feed pipes from the tanks at Washers 1 and 2 are listed at 10 ft each. Both tanks share one small floor area, but the stages they feed are 45 ft apart, so the 2-inch pipe quantity sent for pricing is short. *(fact or figure)*

Slips that would do no harm:

1. A valve is listed to send hot compressor water to the clean drain when the RO feed nears 85 F. The pipe from that valve to the drain is missing from both the flow diagram and the line list. *(missing)*
2. The Summary gives 3.0 ft/s as the highest speed in a reuse line. It skips the short lines; the wash rack line runs at 4.7 ft/s. That is still under the 5 ft/s limit. *(fact or figure)*

The verdict: A strong design that cuts city water from 98 to 40 gpm, the lowest the rules allow, with sound balances and savings. Before relying on it, fix the hardness shutoff setting, watch Washer 1 Stage 1 too, and correct the short tank-feed pipe lengths.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It reaches the true minimum of 40 gpm city water, explains why it cannot go lower, and checks every blend against its limit. | It reaches the lowest city water use the rules allow, 40 gpm, and shows every reused blend inside its limit after recalculating each rinse. | It reaches the lowest city water flow the rules allow, 40 gpm, proves why, and recalculates how reused water changes every downstream rinse. |
| What holds it back | The RO reject shutoff setting of 675 mg/L is too high to protect the hardness limit at Washer 1 Stage 2. | The shutoff setting protecting Washer 1 from hard RO reject is too high, and the tank-to-rinse pipe lengths sent for pricing are short. | The shutoff setting on RO reject to Washer 1 Stage 2 can let hardness pass the warranty limit before it trips. |
| Why this grade | The design cuts city water from 98 to 40 gpm within every limit, with a priceable parts list and clear drawing. One valve setting and some short pipe lengths need correcting, but neither changes the design or saving. | The design cuts city water by 59%, follows the supplier and piping rules, and is detailed enough to price. The wrong shutoff setting and short pipe lengths are quick to correct before anything is built. | The design cuts city water from 98 to 40 gpm, meets every limit at June conditions, and can go out for quotes. The wrong shutoff setting and short feed pipes are easily corrected before the December installation. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out the minimum city water use myself from the source rules: 98 - (16 + 15 + 17 + 5 + 3.5 + 1.5) = 40.0 gpm. The claimed floor is correct.
- Recalculated every blend (TDS, hardness, phosphate, oil and grease, TSS) on the June averages and on each of the three rounds. All are inside limits and match the workbook.
- Checked the source rules (RO reject, tower blowdown, same-washer limits, two sources maximum, 1 gpm overhead minimum). All are met.
- Recalculated the savings: 13,920 kgal x \$15.98 = \$222,441.60. The meter check of 2,070 kgal also agrees.
- Water balance before and after closes: 85 to 27 gpm to sewer, and 23 gpm into WWT against the 15 gpm minimum.
- Recomputed all 8 overhead run lengths from the P2-GA-014 coordinates. All match, and the total is 1,950 ft.
- Recomputed pipe velocities, tank volumes and turnover, TK-17 storage, RO feed temperature and pump heads. All are sound, except that the highest-velocity figure on Summary is wrong.
- Compared the copied lab data with the survey. The only differences are non-detects entered at the reporting limit, as disclosed.
- Checked the drawing at high zoom: 11 x 17, flows sum correctly at each node, number, revision and tags are right, nothing unreadable.
- Tested the XV-02 trip setting of 675 mg/L TDS against the hardness limit. It does not trip before hardness passes 350 mg/L.

Inspector 2:

- City water minimum worked out from the source rules: 58 gpm can be reused at most, so 40.0 gpm is the floor. It matches.
- Blends and rinse-tank pick-up recalculated for all uses, on June averages and for each of the three rounds. All are inside the limits and match the workbook.
- Water balance, WWT flow and WWT oil and TSS loads recalculated. They close and match.
- Savings recalculated: 13,920 kgal x \$15.98 = \$222,442. It matches, and the June meter check is right.
- All 8 overhead run lengths recalculated from P2-GA-014 coordinates, plus 40 ft each, with 10 jumpers at 25 ft. The total of 1,950 ft is right.
- Pipe velocities recalculated. All are under 5 ft/s, but the Summary maximum is not the true maximum.
- Tank volumes, turnover times and the TK-17 storage sizing recalculated. They are right.
- XV-02 conductivity trip tested against rising city hardness and against too much RO reject. It trips too late in both cases.
- Tank positions checked against the clear-floor note and tie-in points on P2-GA-014. The 10 ft gravity feed lengths do not fit at Washers 1 and 2.
- P2-WFD-002 checked against the Reuse flows sheet: flows, tags, sheet size, number and revision agree. The D-15 divert to clean drain is not drawn.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Existing balance: 98.0 gpm city water in, 85.0 gpm to sewer, 13.0 gpm lost (8.0 tower evaporation plus 5.0 Stage 1 and Stage 3 make-up). At 94.08 kgal/day x 22 days this is 2,069.8 kgal, against 2,070.0 kgal on meter PM-2 for June.
   - The work **agrees**
2. New city water demand: about 40 to 43 gpm is a good design. The lowest possible under all limits and piping rules is 40.0 gpm (linear and integer program check). Saving is therefore 55 to 58 gpm, or 56 to 59 percent. A worked design with simple runs gives 41.2 gpm in and 28.2 gpm to sewer. A figure below 40.0 breaks a limit or counts water twice, for example forgetting that the compressors still take 16 gpm of city water.
   - The work **agrees**
3. Core loops: final RO rinse overflow feeds Stage 4 of the same washer (D-05 6.0 to U-04, D-10 5.0 to U-09, each with about 3.0 city) and Washer 3 Stage 2 (D-13 4.0 to U-12); Stage 4 overflow feeds Stage 2 and Stage 3 make-up; Stage 2 overflow feeds Stage 1 make-up of the same washer (1.5, 1.2 and 0.8 gpm).
   - The work **differs, and the work is right**: Sends 3.0 of D-13 to Washer 1 Stage 4; allowed by Corvane, and still reaches 40.0 gpm.
4. Rinse quality must be recalculated with constant pick-up. With full Stage 5 reuse, Washer 1 Stage 4 overflow becomes about TDS 410, hardness 105, PO4 48 mg/L, and Washer 2 Stage 4 overflow about TDS 568, hardness 120, PO4 91 mg/L.
   - The work **differs, and the work is right**: Washer 2 matches. Washer 1 is softer (296 TDS, 14 hardness) because D-13 replaces city water there.
5. Washer 2 Stage 4 overflow cannot supply all 8.0 gpm of Washer 2 Stage 2. The PO4 limit of 60 mg/L caps it at about 5.2 gpm with low-phosphate water for the rest. RO reject in that blend is then capped by TDS 700 mg/L at about 1.36 gpm when the remainder is city water. About 1.3 gpm reject plus 1.5 gpm city gives TDS 692, hardness 317, PO4 60.
   - The work **differs, and the work is right**: Uses 3.8 D-09, 1.7 D-04 and 2.5 city, no reject; phosphate is 54, under 60.
6. Compressor discharge, 16.0 gpm, is fully reused in place of city water, mainly at the tower (up to 12.0) and the RO feed. RO feed temperature of 85 F limits it to 10 gpm of the 20 (94 F with 76 F city). 12 to the tower and 4 to the RO gives 79.6 F at the RO.
   - The work **agrees**
7. Loose uses: RO reject suits the hanger wash rack (2.5) and Stage 2 blends; tower blowdown may only go to polymer and lime make-down (1.5); RO reject exceeds the scrubber limits, so the scrubber fill (1.0) takes Stage 4 overflow. Tanks must cover batches: about 900 gal usable at the rack and about 455 gal at the scrubber fill per shift.
   - The work **differs, and the work is right**: Scrubber fill stays on city water because all Stage 4 overflow is already used; total is still 40.0 gpm.
8. Annual saving is gpm saved x 240 kgal/yr per gpm x \$15.98 per kgal: \$222,442 at 40.0 gpm, \$217,839 at 41.2 gpm, \$212,470 at 42.6 gpm. WWT inflow falls from 60.0 to about 25 to 27 gpm, above the 15 gpm minimum, with oil and grease about 24 mg/L and TSS about 60 mg/L, inside 150 and 400.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
