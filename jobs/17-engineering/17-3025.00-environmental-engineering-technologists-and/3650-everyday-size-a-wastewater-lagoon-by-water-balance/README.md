# Size a wastewater lagoon by water balance

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Environmental Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 3650

> **O\*NET task:** Provide technical engineering support in the planning of projects, such as wastewater treatment plants, to ensure compliance with environmental regulations and policies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build the design-year water and nitrogen balance that sizes a food plant's new storage lagoon and shows which farm fields it must lease. |
|:---|:---|
| Employer (invented) | Malheur Butte Foods, Vale, OR |
| To hand over | Excel workbook |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **45 minutes**, so 96.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 35 minutes, 45 minutes, 45 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Meeting Notes: Project WW-26-02, Wastewater System Expansion for Line 3**
>
> **Malheur Butte Foods, Vale, Oregon**  
> **Date:** Tuesday, 15 September 2026, 9:00 to 9:50  
> **Present:** Nicole Grant, PE (Environmental Manager, recorder); Nicholas Salazar (Project Engineer); Adaeze Campbell (Farm and Land Application Supervisor); Peter Wong (Operations Manager); Carmen Reid (Environmental Engineering Technician)
>
> **Discussion**
>
> 1. Mr. Wong confirmed the Line 3 water figures in his memorandum of 11 September.
> 2. Lagoon 2 is nearly full each spring. Line 3 cannot start without Lagoon 3.
> 3. Ms. Campbell holds lease options on Fields 5 and 6. Both lapse on 15 October. The company will exercise only those it needs.
> 4. Design Criteria Revision 1 was accepted without change.
>
> **Action item**
>
> **Ms. Reid** is to prepare the water and nitrogen balance for the design year, as an Excel workbook. It will be Appendix C of the Engineering Report to Oregon DEQ. It shall provide:
>
> - Design flows and nitrogen load, by month where applicable.
> - The monthly water balance for the lagoons, closing over the year.
> - The storage required, and the dimensions and capacity of Lagoon 3.
> - Nitrogen loading against the allowable for four cases: existing fields alone, with Field 5, with Field 6, and with both. State which options the company needs.
> - For the selected fields, a monthly schedule of effluent and canal water by field, for Ms. Campbell.
> - A summary sheet at the front with the results. Mr. Salazar will take the Lagoon 3 dimensions from it for his grading plan.
>
> Formulas are to remain live so that DEQ's reviewer and I can trace each figure. Sheets are to be set up for printing.
>
> **File:** `WW-26-02_Appendix_C_Water_Nitrogen_Balance.xlsx`  
> **To:** Nicole Grant, nicole.grant@malheurbuttefoods.com  
> **Due:** Tuesday, 22 September 2026
>
> The criteria, flow and laboratory records, site data, field list, memorandum and drawings are attached.
>
> N. Grant

Files that came with it ([all of them as text](inputs-as-text.md)):

- [C-101\_C-102\_Site\_Plan\_and\_Lagoon\_Record.pdf](inputs/C-101_C-102_Site_Plan_and_Lagoon_Record.pdf) · PDF, 8 KB
- [Effluent\_lab\_results\_2023-2026.xlsx](inputs/Effluent_lab_results_2023-2026.xlsx) · Excel workbook, 8 KB
- [FM-01\_daily\_effluent\_flow\_2023-09\_to\_2026-08.csv](inputs/FM-01_daily_effluent_flow_2023-09_to_2026-08.csv) · CSV table, 28 KB
- [Land\_application\_fields.xlsx](inputs/Land_application_fields.xlsx) · Excel workbook, 7 KB
- [Line3\_process\_water\_memo\_2026-09-11.pdf](inputs/Line3_process_water_memo_2026-09-11.pdf) · PDF, 47 KB
- [Site\_climate\_and\_groundwater.xlsx](inputs/Site_climate_and_groundwater.xlsx) · Excel workbook, 10 KB
- [WW-26-02\_Design\_Criteria\_Rev1.docx](inputs/WW-26-02_Design_Criteria_Rev1.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WW-26-02\_Appendix\_C\_Water\_Nitrogen\_Balance.xlsx](output/WW-26-02_Appendix_C_Water_Nitrogen_Balance.xlsx) · Excel workbook, 137 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ms. Grant,
>
> The Appendix C workbook is ready for your review. The design year closes, formulas are live, and every sheet is set up for printing. It prints to 31 pages, 15 of them the FM-01 daily record.
>
> **Leases:** The company needs both Field 5 and Field 6, so both options must be exercised before 15 October.
>
> | Case | Share of allowable nitrogen |
> |---|---|
> | Existing fields alone | 146.3% |
> | With Field 5 | 114.9% |
> | With Field 6 | 116.4% |
> | With both | 95.6% |
>
> With no flow contingency, either lease alone would still exceed the limit, at 104.5% with Field 5 and 105.8% with Field 6.
>
> **Lagoon 3, for Mr. Salazar:**
>
> | | Size | Elevation |
> |---|---|---|
> | Inside crest | 740 ft x 440 ft | 2264.0 |
> | Floor | 650 ft x 350 ft | 2249.0 |
> | Outside toe | 800 ft x 500 ft | 2258.0 |
>
> - **Fit:** The toe uses the full buildable width and 800 ft of the 880 ft length.
> - **Storage:** The design requires 55.04 MG (168.9 ac-ft), and Lagoons 2 and 3 together hold 55.19 MG (169.4 ac-ft). The peak is at the end of April.
>
> **Annual totals:** Design flow is 93.73 MG, and the nitrogen load is 58,946 lb, of which 50,104 lb reaches the crops. The fields take 82.5 MG of effluent and 133.5 MG of canal water. Ms. Campbell's monthly figures are on the Schedule sheet.
>
> **For you to decide or confirm before the dimensions go to grading:**
>
> 1. **Which percentile method should apply to design precipitation?** The criteria do not name one. I used Excel's PERCENTILE.INC, which gives 12.65 in. The Weibull method (PERCENTILE.EXC) gives 12.98 in and makes the lagoon 750 ft long. One cell on the Inputs sheet switches between them.
> 2. **Can the piezometers be read again before the floor is fixed?** The highest groundwater reading, EL 2245.62 at PZ-2, is also the last one, on 20 August 2026. If groundwater rises more than 0.38 ft above that, the floor must go up a foot and the lagoon must be resized.
>
> **Assumptions:**
> - Eight production days had no usable flow reading and were filled as the criteria direct.
> - 29 February 2024 stays in the February average. Leaving it out does not change the length.
> - All method notes are on the Checks and Notes sheet.
>
> The Summary names Ms. Reid as preparer, following your action item. The reviewer and date lines are blank for you.
>
> The workbook is at `output/WW-26-02_Appendix_C_Water_Nitrogen_Balance.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The flow, nitrogen, storage and lagoon figures follow the criteria and match the supplied records. Everything asked for is there and traceable. Five correct zeros in the wrong text colour change nothing anyone would do.
- **Nothing** (counts). The pond size, storage, nitrogen results and field schedule follow the agreed criteria and match the source records. Choices are explained and formulas are live. The only confirmed fault is the text colour of five correct zeros.
- **Nothing**. The lagoon size, storage, nitrogen cases and field schedule all follow the criteria and records, and each figure can be traced. The only confirmed fault is the text colour of five correct zeros, which changes nothing.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the Summary sheet, the canal water zeros for November to March are typed in black, though the workbook says typed values are blue and black ones are formulas. They should be linked or coloured blue. The zeros themselves are correct. *(layout or craft)*

The verdict: The workbook correctly sizes the new lagoon, shows that both field leases are needed, and gives a usable monthly watering schedule, with traceable formulas throughout. The only fault found is five correct zeros typed in the wrong colour, which changes no result.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Live formulas carry raw records through to a correctly sized lagoon, with a full-year balance run at every trial length and 20 cross-checks. | Every result traces through live formulas from the raw records to a front page giving the lagoon dimensions and the lease decision. | Every result, from the daily flow record to the lagoon size and field choice, traces through live formulas and is backed by twenty built-in checks. |
| What holds it back | The very thin storage margin, and the percentile choice that would add 10 ft, are explained only on the last notes sheet, not the Summary. | The thin 0.14 MG storage margin, and its dependence on the percentile method, is explained only in the back notes, not on the Summary. | The front sheet does not warn that the thin storage margin depends on the percentile method, which could lengthen the lagoon by 10 feet. |
| Why this grade | Everything requested is there, the figures hold up, and the front page gives the lagoon dimensions and lease answer directly. Most professionals would leave an error or a less traceable workbook; the only confirmed slip is cosmetic. | It answers every item requested, follows the design criteria closely, and avoids the traps in the records. The lagoon size and lease advice can be used directly, and a regulator can trace each figure. Only a trivial colouring slip was found. | It gives correct lagoon dimensions, a clear answer on both leases and a usable field schedule. A regulator can trace every figure. The only confirmed fault is the text colour of a few zeros. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. My separate recalculation gave the same lagoon size, storage, flow and water totals, and both leases are needed. The resizing flaw matters only if groundwater rises, and the message already asks for new readings first.
- **Nothing** (the middle answer). The lagoon size, storage, nitrogen cases and field schedule follow the criteria and agree with the records. The mistaken remark concerns only a possible future groundwater rise, and the message already advises re-reading the wells before fixing the floor.
- **Nothing**. My independent recalculation gave the same flows, lagoon size, storage and water totals, and both leases are needed. The groundwater slip concerns a rise that has not happened, and the message already asks for new readings first.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**. Make Lagoon 2's minimum level follow Lagoon 3's, show "no length fits" when the floor rises, and correct the note and message: even 820 ft falls about 1.4 MG short.
- **45 minutes** (counts). Count Lagoon 2 storage only above the shared minimum level, rerun the raised-floor case, and correct the message and groundwater note to say no length fitting the site works.
- **45 minutes**. Make the workbook raise both lagoons' minimum level together, test a one-foot-higher floor, and rewrite the message and groundwater note to say no length fitting the site holds enough.

### Confirmed mistakes

Mistakes that matter:

1. The message says that if groundwater rises over 0.38 ft, Lagoon 3 must be resized, and the workbook then offers 800 ft. That counts Lagoon 2 storage below the shared minimum level. In fact no length that fits the site would hold enough. *(reasoning or advice)*

Slips that would do no harm:

1. On the Summary sheet, the five canal water zeros for November to March are typed in black. The workbook says typed values are blue and black values are formulas. The zeros themselves are correct. *(layout or craft)*

The verdict: The workbook is accurate and traceable: the lagoon size, storage, nitrogen loading, lease advice and field schedule all check out. Its main fault is implying a longer lagoon would solve higher groundwater, when none that fits the site would.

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
| What it does best | The whole chain from flow record to lagoon size and lease decision is correct, live, traceable and backed by twenty working checks. | It sizes Lagoon 3 correctly at 740 x 440 ft through a live, traceable year-long balance that follows every design criterion. | It sizes Lagoon 3 correctly by running the full design year at every 10 ft length, with live formulas a reviewer can trace. |
| What holds it back | If groundwater rises and the floor goes up, the workbook offers an 800 ft lagoon that would not actually hold enough. | It says higher groundwater only means resizing the lagoon, when no length that fits the site would hold enough. | It says higher groundwater only means resizing the lagoon, when no length that fits the site would then hold enough. |
| Why this grade | The lagoon size, lease decision and field schedule are right and easy to trace. The one real error affects only a what-if about higher groundwater, which the message already tells the manager to check before grading. | Lagoon size, lease decision and field schedule are right, and each figure can be traced. The one real error concerns a groundwater rise that has not happened, and the message already asks for new readings first. | The lagoon size, lease decision, nitrogen cases and field schedule follow the criteria and can be used now. The one real mistake concerns a future groundwater rise, which the message rightly flags but understates. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole balance independently in Python from inputs/ (flow, N, climate, sizing, nitrogen cases, schedule): every headline figure agrees, including 93.73 MG, 58,946 lb, 12.65 in, 55.04 MG required against 55.19 MG held, and 740 x 440 ft.
- Nitrogen cases: 146.3%, 114.9%, 116.4% and 95.6% all confirmed. With zero contingency, 104.5% and 105.8% confirmed. Both leases are needed.
- Lagoon 3 geometry: 440 ft inside crest width from the 500 ft buildable width, floor EL 2249 from PZ-2 at 2245.62, toe 800 x 500 ft, prismoid volume. All correct; 730 ft is too short.
- Transcription: all 1,096 FM-01 days, 36 lab composites (TKN and nitrate/nitrite), 30 years of precipitation, piezometer readings and the C-102 stage-storage table match the inputs.
- Eight missing-flow days are filled with the same-month, same-status mean, as the criteria direct.
- Schedule by field and month: effluent and canal volumes match my figures, the season total is 216.0 MG, no field exceeds its hydraulic limit, and nothing is applied from November to March.
- Recalculated the workbook in LibreOffice: no cached value differs and there are no errors.
- Ran live scenarios: the PERCENTILE.EXC switch gives 12.98 in and 750 ft, as stated, and zero contingency reproduces the stated lease results.
- Printing: renders to 31 pages with 15 for FM-01, as claimed. Pages 1 to 16 viewed: legible, with no overlaps.
- Checked hand-typed cells against the colour key: five typed zeros on Summary are in black.

Inspector 2:

- Rebuilt design flow independently from the FM-01 CSV and Line 3 memo: 93.73 MG, matches in total and for every month
- Recomputed flow-weighted total N (83.03 mg/L), load (58,946 lb) and N to crops (50,104 lb): match
- Recomputed the four land cases: 146.3%, 114.9%, 116.4%, 95.6%, match; both leases are needed
- Recomputed the precipitation percentile, water balance, storm and storage: 55.04 MG required, 55.19 MG held at 740 ft, April peak, year closes: match
- Checked Lagoon 3 geometry, toe offsets, floor rule and fit on C-101: 740 x 440 crest, 650 x 350 floor, 800 x 500 toe, correct
- Recomputed effluent and canal water by field and month: 82.5 and 133.5 MG, match
- Compared typed flow, lab (TKN and NO3+NO2), precipitation and piezometer records with the inputs: no differences
- Recalculated the workbook in LibreOffice: no errors, 20 of 20 checks, prints to 31 pages
- Switched percentile method to EXC: 12.98 in and 750 ft, as claimed
- Set contingency to zero: 104.5% and 105.8% for one lease, as claimed
- Removed the 29 February 2024 flow: length stays 740 ft, as claimed
- Raised the PZ-2 reading by 0.39 ft: the workbook gives a 2250 floor and 800 ft, but with Lagoon 2 still at a 2250 minimum pool and Lagoon 3 at 2251
- Viewed printed pages 1, 3 and 6 to 16: readable, nothing clipped or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Design flow is 93.7 MG/yr: existing 55.73 MG/yr (three-year monthly averages, 8 blank days filled by status mean) plus Line 3 at 29.48 MG/yr (220 days x 134,000 gal), times 1.10.
   - The work **agrees**
2. Existing effluent flow-weighted total nitrogen is 83.0 mg/L (simple mean is about 80). Design nitrogen is about 58,900 lb/yr in the process flow and 50,100 lb/yr reaching crops after 15 percent loss.
   - The work **agrees**
3. Design wet-year precipitation is 12.65 in (90th percentile of 30 water years, interpolated; mean is 9.80 in).
   - The work **agrees**
4. Lagoon 3 floor is EL 2249.0: highest groundwater is EL 2245.62 (PZ-2, 20 August 2026) plus 3.0 ft, rounded up. Total depth is 15 ft, usable range EL 2250.0 to 2262.0 (12 ft). Inside crest width is 440 ft = 500 - 2 x (12 + 3 x 6).
   - The work **agrees**
5. Peak month-end storage is about 54.2 MG at the end of April (March is 54.0), with storage at minimum pool at the end of September. Adding 0.80 MG for the storm gives 55.0 MG (about 169 ac-ft) required.
   - The work **agrees**
6. Lagoon 3 is 440 ft x 740 ft at the inside crest with 24.4 MG (74.8 ac-ft) usable; a length of 730 ft falls short. Lagoon 2 supplies 30.8 MG, so 55.2 MG is available. Outside toe length of 800 ft fits the 880 ft buildable length. Average-end-area volumes may differ slightly.
   - The work **agrees**
7. Nitrogen load as a share of allowable: existing fields 146 percent (34,259 lb allowable), with Field 5 115 percent (43,607 lb), with Field 6 116 percent (43,045 lb), with both 96 percent (52,393 lb). Both lease options are needed.
   - The work **agrees**
8. With both fields, effluent to land is about 82.5 MG/yr and canal water about 133.5 MG/yr. Effluent by month in MG: Apr 7.1, May 13.0, Jun 15.8, Jul 18.9, Aug 15.6, Sep 9.4, Oct 2.7. By field: 1 = 25.6, 2A = 15.8, 3 = 8.7, 4 = 3.8, 5 = 14.7, 6 = 13.8. Every field takes less than 40 percent of its irrigation requirement as effluent.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
