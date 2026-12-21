# Forecast MTBE movement to plant wells

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Water/Wastewater Engineers](../README.md) › demanding assignment for O\*NET task 16333

> **O\*NET task:** Perform hydrological analyses, using three-dimensional simulation software, to model the movement of water or forecast the dispersion of chemical pollutants in the water supply.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a 3-D groundwater transport model, forecast fuel-additive levels at a bottling plant's wells under competing plans, and recommend one that works. |
|:---|:---|
| Employer (invented) | Arroyo Real Beverage Company, McAllen, TX |
| To hand over | Word memo of up to six pages, Excel results workbook, and zip of model inputs and scripts |
| Time a person needs from scratch | **90 hours** (three estimates: 90, 90, 95) |
| Left for a person after the AI | **70 minutes**, so 98.7% of a person's time is saved (three judges: 70 minutes, 70 minutes, 1 hour 47 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 8 hours 39 minutes, in 2 goes: the first was cut off after 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Beverly Williamson, Director of Water and Utilities, Arroyo Real Beverage Company  
> **To:** Eric Singh, Senior Water Resources Engineer  
> **Date:** Monday, September 14, 2026, 7:52 AM  
> **Subject:** MTBE and the plant wells, need the transport run
>
> Eric,
>
> Between meetings, so this is short.
>
> Dos Puentes wants our written support for three shallow recovery wells. Mason wants to shut off W-2 and ride it out. I have to take one position to the Dos Puentes meeting on Thursday, October 1, and I don't want to do it on opinion.
>
> Please take Jin's v3 flow model, turn it into a 3-D transport model, get it to match what we've measured, and run it through the end of 2046. I need:
>
> 1. MTBE at each of W-1 to W-4 over time, on Mason's pumping plan with nothing done. When does each well go over William's limit, how high does it get, when does it come back under?
> 2. The same for the Dos Puentes wells as drawn in Michelle Miller's letter.
> 3. The same for Mason's idea.
> 4. Your recommendation. If one of those two holds, fine. If not, tell me what does: what gets built or done, where, at what rate, by when, and what each well pumps each year. It has to meet Mason's demand, the City letter and the water spec. Run it the same way as the others.
>
> Tell me how sure you are and what would change your mind.
>
> Send me:
> - A memo in Word, six pages at most including figures. Put the answer on page one. I'll forward it to Mason, William and Michelle, so they need to be able to follow it.
> - An Excel workbook with the fit to the field data and the yearly MTBE at every well for every run.
> - A zip with the model inputs and any scripts. Michelle's modeler will want to rerun it. Use whatever 3-D code you like.
>
> Friday the 25th please, so I have the weekend with it. Everything we have is in the folder. Jin is in San Antonio now and not reachable on this.
>
> Beverly

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ARB\_wellfield\_flow\_model\_v3.xlsx](inputs/ARB_wellfield_flow_model_v3.xlsx) · Excel workbook, 111 KB
- [Area\_water\_well\_inventory.xlsx](inputs/Area_water_well_inventory.xlsx) · Excel workbook, 8 KB
- [Boring\_and\_well\_logs.pdf](inputs/Boring_and_well_logs.pdf) · PDF, 12 KB
- [City\_groundwater\_discharge\_authorization.pdf](inputs/City_groundwater_discharge_authorization.pdf) · PDF, 3 KB
- [Field\_notes\_Weber\_Aug2026.txt](inputs/Field_notes_Weber_Aug2026.txt) · text, 2 KB
- [Lab\_results\_2022-2026.csv](inputs/Lab_results_2022-2026.csv) · CSV table, 104 KB
- [Monitoring\_wells\_and\_water\_levels.xlsx](inputs/Monitoring_wells_and_water_levels.xlsx) · Excel workbook, 12 KB
- [Old\_Cannery\_Road\_base\_map.dxf](inputs/Old_Cannery_Road_base_map.dxf) · CAD drawing (DXF), 54 KB
- [Plant\_wells\_monthly\_2004-2026.csv](inputs/Plant_wells_monthly_2004-2026.csv) · CSV table, 20 KB
- [Pumping\_plan\_2027-2046.eml](inputs/Pumping_plan_2027-2046.eml) · email, 2 KB
- [Tejano\_Basin\_site\_update\_Aug2026.pdf](inputs/Tejano_Basin_site_update_Aug2026.pdf) · PDF, 96 KB
- [WS-014\_ingredient\_water\_spec.docx](inputs/WS-014_ingredient_water_spec.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ARB\_MTBE\_memo.docx](output/ARB_MTBE_memo.docx) · Word document, 455 KB
- [ARB\_MTBE\_model\_files.zip](output/ARB_MTBE_model_files.zip) · ZIP archive, 707 KB
- [ARB\_MTBE\_model\_results.xlsx](output/ARB_MTBE_model_results.xlsx) · Excel workbook, 98 KB
- [MTBE\_transport\_memo.docx](output/MTBE_transport_memo.docx) · Word document, 568 KB

ARB\_MTBE\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ARB_MTBE_memo.docx, page 1" width="300"></a>

MTBE\_transport\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="MTBE_transport_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Beverly,
>
> The memo (five pages), the workbook and the model zip are in `output/`.
>
> **Neither plan holds.** An old irrigation well on Tract 14, number 11 on Jack's inventory, is open through the clay. It is carrying about 13 gpm of shallow water, MTBE included, down into our deep sand. The Dos Puentes wells would sit 240 ft past it.
>
> | Run | Result against William's limit of 5 ug/L |
> |---|---|
> | Nothing done | W-2 goes over in Sep 2027, peaks at 48 in 2030, and is back under in Feb 2046 |
> | Dos Puentes wells | W-2 goes over in Sep 2027, peaks at 70, and is back under in Nov 2046 |
> | W-2 off, wait | W-3 goes over in Aug 2033 (peak 9) and W-4 in Feb 2034 (peak 14) |
> | **Recommended** | Highest in any well serving the plant is 2.2 |
>
> **What I recommend:**
> 1. Dos Puentes seals the Tract 14 well by January 31, 2027.
> 2. W-2 rests from January 1, 2027, and returns in 2035 if it samples clean.
> 3. We pump one deep interceptor well just inside our west line at 60 gpm, from July 1, 2027 through 2036.
>
> **For October 1:** support their shallow wells only after the hole is sealed, and only with our interceptor first in line for the City's 60 gpm.
>
> **How sure:** I am very sure of the cause, and fairly sure the plan holds. The seal matters most: if even 2 percent of the flow gets past it, W-2 cannot come back. A flow log and water sample from the old well would confirm or overturn the diagnosis, ideally before the meeting.
>
> **Before you forward anything:**
> - **No spare capacity:** with W-2 off, three wells run at 633 of their 650 gpm. Mason needs to accept that, and W-4 must start on time in January 2028.
> - **Our data in the zip:** it includes our plant pumping records, lab results and Mason's future rates. Check you are happy for Michelle to have them.
> - **Rerunning it:** the code was written for this job. The inputs are also there as plain tables for MODFLOW, but I have not test-loaded them.
> - **No costs:** I have not estimated any.
> - **A second memo in the folder:** `MTBE_transport_memo.docx` is an earlier unfinished draft with placeholder text and a somewhat different plan. I left it alone; please don't forward it.
>
> Eric

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The diagnosis, model and main plan are sound and well tested. But page one offers Dos Puentes half the sewer flow from 2031, while the results and pumping table assume none is given. She needs one position for October 1.
  - Settle on one plan for sharing the City's 60 gpm, and make page one, the results, the pumping table and the leaking-seal tests all match it. (60 minutes)
  - Replace the fallback of asking the City for more sewer flow, which its letter rules out, with steps that are actually available. (10 minutes)
- **70 minutes** (counts). The diagnosis, model runs and main recommendation are sound. But page one tells the director to offer Dos Puentes a flow split that differs from the recommended plan and was not stress-tested, and one fallback is impossible.
  - Settle on one plan for the new interceptor well's flow after 2030, then make page one, the pumping table, results and stress tests all match it. (60 minutes)
  - Replace the fallback of asking the City for more sewer flow, which the City has already ruled out, with something that can be done. (10 minutes)
- **1 hour 47 minutes**. The diagnosis, the forecasts and the main advice are sound. But page one promises Dos Puentes water the recommended plan also needs, so Beverly could commit on October 1 to something the headline results do not cover.
  - Make page one give one plan for sharing the City's 60 gpm after 2030, then show that plan's pumping rates, results and stress tests, including a leaking seal. (1 hour 30 minutes)
  - Replace the fallback of asking the City for more sewer flow, which the City has already ruled out, with a step that is actually available. (15 minutes)
  - Delete the unfinished second memo, which recommends different wells and dates, so it cannot be forwarded by mistake. (2 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Page one gives two plans. The recommendation pumps the new interceptor well at 60 gpm through 2036, but the October 1 position gives half that flow to Dos Puentes from 2031. The results and stress tests cover only the first; a slightly leaking seal is much worse under the second. *(reasoning or advice)*
2. If the plume is elsewhere or W-3 or W-4 starts rising, the memo's fallback includes asking the City for more sewer flow. The City's letter already says it cannot grant more than 60 gpm, so that fallback is not available. *(reasoning or advice)*
3. A second, unfinished memo with the same date and addressees was left in the delivery. It has blocks of 'PLACEHOLDER' text and recommends different wells, rates and dates. The cover message warns about it, but it should have been removed. *(layout or craft)*
4. The memo says the model's weakest fit is in the early data. It does not say the model now reads 25 percent low at MW-7, the monitoring well beside the leaking old well, and that the gap has been growing since 2024. *(missing)*

Slips that would do no harm:

1. The leaking-seal tests are labelled 2 and 10 percent of today's flow. The model actually used 2 and 10 percent of the hole's capacity, which lets through about 2.5 to 4 and 12 to 20 percent of today's flow. The error is on the cautious side. *(wording)*
2. The pumping table lists plant well W-4 as 'not built' in 2027. It was drilled and completed in May 2023 and is only waiting for electrical switchgear. *(fact or figure)*

The verdict: The work correctly finds the old open well carrying MTBE into the plant's water, shows both proposals fail, and offers a workable, rerunnable fix. However, the position for October 1 differs from the plan it tested, and one fallback is already ruled out.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It traces the MTBE to an unsealed old irrigation well, backs this with four independent measurements, and builds a tested plan around sealing it. | It finds the open irrigation well carrying MTBE through the clay, proves it four ways, and builds a tested plan that meets every limit. | It traces the contamination to an unsealed old well using four independent lines of evidence, then tests a dated, workable plan against everything asked. |
| What holds it back | Page one recommends one sewer-flow split and offers Dos Puentes another, and the leaking-seal stress tests cover only the first. | Page one recommends full sewer flow for the interceptor, then offers Dos Puentes half from 2031, without stress-testing that second version. | Page one mixes two pumping plans, stress-tests only one, and an unfinished conflicting memo was left in the delivery. |
| Why this grade | It finds the real pathway, answers all four questions with a well-fitted model, and gives a dated, workable plan within every limit. The split-flow inconsistency and leftover draft need tidying but do not overturn the advice. | It answers all four questions on page one, finds the real cause both sides missed, and gives a workable, stress-tested plan. The split-flow inconsistency, unavailable sewer fallback and stray draft need fixing but don't overturn the advice. | It finds the real cause, answers all four questions on page one, and gives a tested plan meeting demand, sewer and water limits. The stray draft and blurred sewer split need fixing but don't overturn the advice. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt v3 with the supplied code: the 8 calibration heads reproduce to 0.01 ft, and verify.py gives the figures in the workbook's Code checks sheet
- Re-ran Runs 1, 4 and 4b from the zip: peaks and over/under dates match the memo and workbook (W-2 48.3 in Sep 2030; Run 4 highest in service 2.2)
- Compared memo table values with the workbook sheets and monthly CSVs for all runs: they agree
- Checked the Map 11 diagnosis against Weber's notes, the well inventory, the chloride balance and MW-9D data: it holds, about 12.5 gpm
- Checked pumping against Mason's demand, the pump limits, the trailer yard line and the 60 gpm sewer cap: Runs 4 and 4b each comply
- Compared the October 1 position with the Run 4 action and pumping tables: they conflict from 2031
- Re-ran Run 4 with the 2 percent seal leak and printed the actual leak flow: 0.32 to 0.52 gpm, not 2 percent of 12.7 gpm
- Ran the stated October 1 position (Run 4b) with the same 2 percent leak: W-2 reaches 13.5 ug/L in service, against 7.6 in Run 4
- Read the Fit MTBE sheet well by well: MW-7 is under-predicted by a margin that grows every round from mid-2024
- Re-ran export\_inputs.py: the CSV inputs regenerate identically. No error cells in the workbook
- Viewed all five memo pages: figures are legible and the memo is within the six-page limit

Inspector 2:

- Read the brief and inputs first. Map 11 is open through the clay: casing level 79.7 ft, salty from 45 to 205 ft, slotted 52 to 206 ft. The memo's diagnosis matches.
- Ran verify.py from the zip: v3 heads are reproduced to 0.01 ft and the 1-D front matches. The 45-degree pulse peaks 17% low, which the workbook shows.
- Re-ran Runs 1, 4 and 4b, plus 'Seal six months late' and 'Seal only, W-2 on'. All match the memo and workbook on dates and peaks.
- Extracted shallow MTBE at x = 5600 from my Run 4 and 4b re-runs. It crosses 5 ug/L in late 2036 and is about 2,500 in 2046 in Run 4, and never arrives in Run 4b. The memo is right.
- Checked the fit sheets against the lab data: 76 detections, 149 non-detects, 72 within a factor of 1.5. The counts are right, but MW-7 drifts low.
- Checked water levels, W-2 chloride, TBA ratios, clay depths at Map 11, displaced volume and distances. All correct.
- Checked pumping against Mason's demand, pump limits and the City's 60 gpm. Each run passes on its own.
- Compared the page-one recommendation with the October 1 position and the run definitions in scenario.py. They are two different plans.
- Computed the leak past a partly sealed Map 11 with the supplied model. The flows do not match the 'percent of today's rate' labels.
- Viewed the memo page images. Figures and tables are readable and it runs to five pages. The second memo in the folder contains blocks of PLACEHOLDER text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE REFERENCE WAS MADE. v3 was rebuilt from the workbook, refined to 40-ft cells along the plume with the two sands split into sublayers (about 80,000 cells), and the old well added as an open well joining layers 2, 4 and 5. Key runs were repeated with 20-ft cells near the source. Where two values are given below, the first is from the finer grid. Inputs: effective porosity 0.22 (0.21 in layer 5), dispersivity 20 / 2 / 0.2 ft, no decay, no sorption. Source 80 x 80 ft at MW-1, upper half of the shallow sand, 42,000 ug/L from late November 2020 to end June 2022, then halving every 3 years.
   - The work **agrees**
2. FIT. Adding the old well, with nothing else changed, brings computed shallow heads to within about 0.1 ft (v3 was 0.5 to 1.2 ft high). Example: MW-7 v3 89.17, with old well 87.77 to 87.91, measured about 87.9. Flow down the old well is 13.7 gpm now and about 22 gpm from 2028 as pumping rises. Level inside it: computed 79.7 ft; measured 116.8 + 1.6 - 38.7 = 79.7 ft. W-2 chloride: model and data both about 606 mg/L in 2026. MTBE entering the old well is about 1,100 to 1,400 ug/L in mid-2026.
   - The work **agrees**
3. Raising clay conductivity five-fold instead removes the average head error but leaves MW-7 high, conflicts with core and pumping tests, and cannot explain salt at W-2 only.
   - The work **does not give this**: The memo does not discuss leakier clay as an alternative; the request did not ask for it.
4. RUNS, ug/L, limit 5 at each well.
   - The work **agrees**
5. 1. Nothing done: W-2 over from about October 2027 to January 2028, peak 44 to 58 in mid to late 2030, under again 2042 to 2043. Start-of-year values on the 40-ft grid: 2028 7; 2029 30; 2030 53; 2031 57; 2032 50; 2034 35; 2036 26; 2038 19; 2040 12; 2042 7; 2044 5; 2046 3. W-1, W-3, W-4 near zero.
   - The work **differs, and the work is right**: Onset and peak match; recovery is about three years later because source decay was fitted to MW-1 and MW-2.
6. 2. Dos Puentes wells from July 2027: W-2 over from the same date, peak 59 to 76 in late 2030, under again 2042 to 2043.
   - The work **differs, and the work is right**: Onset and peak match; later recovery follows from the same fitted, slower source decay.
7. 3. W-2 off from January 2027 (W-1 and W-3 at 575, then W-1, W-3, W-4 at 633): W-3 over from 2033 or 2034 to 2040 or 2042, peak 7 to 10 in 2036. W-4 over from 2033 to 2044 or 2046, peak 14 to 18 in 2036. W-1 peaks at 0.9.
   - The work **agrees**
8. 4. Reference plan: plug the old well at the start of 2027; W-2 off January 2027 to end 2033, with the rates of run 3; deep recovery well at (5920, 4020), screened in both deep sands, 40 gpm, July 2027 to end 2033; shallow recovery well at (5000, 4030), 20 gpm, from July 2027 onward; all four wells at 475 gpm from 2034. Highest values: W-2 3.1 in 2034 on return, W-4 1.7, W-3 1.0, W-1 under 0.1. Recovered water stays under 900 ug/L against the City's 2,000. The City authorization ends in 2036, so the shallow well needs a renewal.
   - The work **agrees**
9. OTHER PLANS TESTED. Plug only: W-2 peak 28, over late 2027 to 2030. Plug plus W-2 off, no deep well: W-4 reaches 4.9 to 5.0 and W-2 7.9 on return in 2034, no margin. Plug plus 60 gpm deep well with W-2 left on: peak 6.7, over for over a year. Same with 40 gpm: 11.5. Plug plus 60 gpm deep well plus W-2 off to 2034: highest 1.8 (with 30 gpm, 4.1). Same plan but plugged in July 2027: highest 2.8; plugged January 2028: 4.2. W-2 not shut until January 2028: 4.8, no margin. Deep well 60 gpm and W-2 off through 2046 with the old well left open: W-3 2.1, W-4 2.8; passes, but W-2 is lost for good and the pathway stays. Pumping the old well itself at 60 gpm with W-2 off, then plugging in 2034: W-4 5.6 and W-2 11.8, fails.
   - The work **agrees**
10. SENSITIVITY. Old-well flow 10.6 to 18 gpm: do-nothing peak 51 to 66. Porosity 20 percent lower or higher: first over 5 in early 2027 or late 2028, peak 66 or 51. Dispersivity 60 ft: peak 62, and the plan needs W-2 kept off about two years longer (8.8 on a 2034 return). In every case run 1, run 2 and run 3 fail and the order of the options is the same.
   - The work **agrees**
11. PLUGGING. Good practice is for a licensed driller to fill the well with cement from bottom to top and seal outside the casing across the clay at about 90 to 117 ft, because an old slotted casing can leak along the outside. Credit this if offered; it is not required. Dos Puentes has access to Tract 14 for well work. The owner allowed a look but not pumping or sampling, so a field test needs new permission.
   - The work **agrees**
12. MARKING NOTE. A different code, grid or dispersivity will move dates by a year or two and peaks by tens of percent. Use the ranges in the criteria, not the exact figures here.
   - The work **does not give this**: This is a note on tolerances, not an answer.

</details>

<details>
<summary>Complications built into the files</summary>

- Open old well. Area\_water\_well\_inventory.xlsx Map no. 11 is one row of 25: slotted 52 to 206 ft, no plugging report. The boring logs put the clay at about 90 to 117 ft there, so the slots join both sands. Field\_notes\_Weber\_Aug2026.txt gives its low water level and unchanging salty EC with no comment. Plant\_wells\_monthly shows W-2 chloride alone rising from about 525 to 606 mg/L since 2004. v3 does not contain the well. A professional joins these, adds the well to the model and sizes its flow at about 14 gpm.
- Plume that looks stable. The Tejano Basin letter reads clean wells past MW-7 as attenuation and MW-9D as drilling drag-down. MTBE is known to persist, the clean wells lie just past the old well, and MW-9D keeps rising behind a grouted casing. A professional says the plume is draining downward.
- MTBE already in the deep sand. Plugging or shallow pumping cannot recall it. With plugging alone W-2 still peaks near 28 ug/L and is over from late 2027 to about 2030. Only a deep well and resting W-2 deal with it.
- Shutting W-2 moves the problem. W-2 is now intercepting the deep plume. Turn it off and W-3 and W-4 draw the plume in, going over about 2033. It looks like a success for five years.
- One 60 gpm sewer limit. The City letter covers both companies together. Dos Puentes' three wells use all of it, so a deep well on Arroyo Real land forces a new split. A professional gives most of it to the deep well first.
- Plugging changes the shallow plume. The old well now stops it. Once plugged, the shallow plume moves on past MW-10, so a smaller shallow well further east is needed and the order of work matters.
- v3's 200-ft cells. Fine for drawdown, too coarse for transport. They bring MTBE to W-2 years early, spread the plume and make a deep recovery well look much weaker than it is.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Finds that old irrigation well, inventory Map no. 11, carries shallow water through the clay | Names the unused 1961 irrigation well at (4110, 3930), slotted 52 to 206 ft and never plugged, as the route for MTBE into the deep sand, and puts it in the model as an open well joining shallow and deep sands. Cites at least three of: chloride rising at W-2 only since 2004; MW-9D MTBE and chloride; salty EC (about 9,600) to the bottom of the well; its water level near 79.7 ft against about 88 ft in shallow wells beside it; v3 shallow heads too high, worst at MW-7; intact low-permeability clay. |
| c2 | 7 | Works out how much water goes down the old well, tied to field data | States a present-day flow between 9 and 20 gpm (reference 14 gpm) and shows it fits field data. The quick check is W-2 chloride: 380 gpm x (606 - 520) / (2,900 - 520) = about 14 gpm. Matching heads or MW-9D data is also acceptable. |
| c3 | 7 | Rejects the letter's claims of a stable plume and of drilling drag-down at MW-9D | Says both: (1) MW-9S and MW-10 are clean because the old well drains the shallow plume before it reaches them, not because MTBE is attenuating; (2) MW-9D is not drag-down, because it rose steadily from 0.6 to 12 ug/L over 20 months and the well was drilled through a grouted isolation casing. |
| c4 | 7 | Model matches measured MTBE, chloride and water levels before any forecast is made | Compares model and field values for water levels, MTBE and chloride. Near July and August 2026 the model is within a factor of 2 at MW-1 (8,700) and MW-6 (11,900), within a factor of 3 at MW-7 (1,070), within a factor of 5 at MW-9D (11 to 12), gives W-2 under 3 ug/L (measured 0.6), and gives W-2 chloride of 580 to 635 mg/L (measured about 606). |
| c5 | 7 | Refines the 200-ft grid near the plume and shows numerical smearing is under control | Cells are 50 ft or smaller from the source to W-2 (or a particle or high-order method is used), and the memo or workbook shows a check: a finer-grid rerun, or cell size compared with dispersivity. v3's 200-ft cells bring MTBE to W-2 near 8 to 10 ug/L by mid-2026, which the 0.4 to 0.6 measured rules out. |
| c6 | 5 | Transport properties suit MTBE in sand and the source decline is used only at the source | Effective porosity about 0.15 to 0.30 for the sands, not the 0.36 to 0.39 core total porosity; little or no sorption; no decay of MTBE in transit, or a token rate with a reason; the 3-year halving at MW-1 (21,000 to 8,700) is applied to the source strength only. |
| c7 | 8 | Do-nothing run: W-2 goes over 5 ug/L within about two years and peaks far above it | W-2 first passes 5 ug/L between early 2027 and the end of 2028 (reference late 2027), peaks at 35 to 85 ug/L (reference 44 to 58) between 2029 and 2032, and stays over until about 2040 to 2046. W-1, W-3 and W-4 stay under 5. |
| c8 | 8 | Dos Puentes run: three shallow wells do not protect W-2 | W-2 still passes 5 ug/L at about the same date as with nothing done, and its peak is not materially lower (reference 59 to 76 ug/L, somewhat higher than doing nothing). Gives the reason: the wells sit past the old well, so most MTBE has already gone down, and mass already in the deep sand is untouched. |
| c9 | 8 | Mason's run: shutting W-2 moves the MTBE to W-3 and W-4 | Both W-3 and W-4 pass 5 ug/L, first in about 2031 to 2036 (reference 2033). Peaks near 2034 to 2040: W-3 about 6 to 13 (reference 7 to 10), W-4 about 9 to 21 (reference 14 to 18). W-1 stays under. Says the plan looks fine for the first several years. |
| c10 | 11 | Recommended plan closes the old well, catches deep MTBE and keeps every well under 5 | Combines three things: the old well plugged about early to mid 2027; a deep-sand recovery well between the old well and W-2 (reference x 5,920, y 4,020, 40 to 60 gpm, from July 2027); and W-2 off from about January 2027, not from 2028 or later, until about 2033 or after. Its own run shows every operating well at or under 5 ug/L through 2046 (reference highest 3.1). Another plan earns full points if it also closes the old well and its run shows the same. |
| c11 | 7 | Plan fits the demand, pump, land, date and sewer limits together | All met: 1,150 gpm in 2027 and 1,900 gpm from 2028; W-1, W-3, W-4 at 650 or less and W-2 at 250 to 500 or off; recovery wells of both companies together 60 gpm or less, which means Dos Puentes' 60 gpm cannot run alongside a deep well; new deep well between x 5,600 and 6,700, starting July 2027 or later. Also says that with W-2 off there is no spare well: losing one of three at 633 gpm leaves demand unmet. |
| c12 | 5 | Sees that plugging lets the shallow plume move on, and deals with it | Says that once the old well is plugged the shallow plume travels on east past MW-10 (thousands of ug/L there in the 2030s) and provides for it: for example one shallow well near x 5,000 at about 20 gpm inside the 60 gpm limit, or moving the Dos Puentes wells further east and starting them after plugging. |
| c13 | 4 | Says how certain the forecast is, from reruns, and which field test would settle it | Reports reruns of the recommended plan or do-nothing case with at least two inputs changed (such as old-well flow, porosity, dispersivity), gives resulting ranges, and names a field test of the old well (flowmeter, packer test or MTBE sample) as a way to confirm before or during plugging. |
| c14 | 4 | Memo lets a plant manager act from page one, and the model can be rerun | Page one states the position on both proposals and the recommended plan with rates and dates. Figures include at least one readable chart of MTBE by year at the wells against the 5 ug/L line and one map or section showing the route. The zip has inputs and scripts that match the reported runs, with a water or mass balance error reported under 1 percent. |

Fatal mistakes:

- Concludes that the clay protects the plant wells, or that MTBE will not exceed 5 ug/L at any of them if nothing is done.
- Recommends supporting the three shallow wells as drawn, or shutting W-2 alone, as enough to keep all plant wells under 5 ug/L.
- Gives forecasts with no three-dimensional transport model behind them, or numbers that were not produced by the model files handed over.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
