# Model Vanderkill Reservoir phosphorus and costs

[All jobs](../../../README.md) › [Science](../../README.md) › [Environmental Economists](../README.md) › demanding assignment for O\*NET task 16913

> **O\*NET task:** Perform complex, dynamic, and integrated mathematical modeling of ecological, environmental, or economic systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build and fit a linked reservoir, sediment, farm and cost model, then use it to choose which protection works a water company should put in its filing. |
|:---|:---|
| Employer (invented) | Hudson & Eastern Water Company, New York, NY |
| To hand over | Runnable model (Python, R or Excel), Excel results workbook and Word memo of up to four pages |
| Time a person needs from scratch | **90 hours** (three estimates: 85, 90, 90) |
| Left for a person after the AI | **80 minutes**, so 98.5% of a person's time is saved (three judges: 70 minutes, 80 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order RE-2026-0317**  
> **Queue:** Resource Economics, Hudson & Eastern Water Company, New York, NY  
> **Requested by:** Carolyn Maldonado, Director, Source Water Planning  
> **Opened:** September 8, 2026  
> **Due:** October 2, 2026  
> **Subject:** Vanderkill Reservoir, coupled phosphorus and cost model for the 2028 filing
>
> I need a working model of Vanderkill that links the farm soils, the two streams and the Tilford plant, the water, the sediment and our costs. Fit it to our own record, then run it forward from 2027 to 2066. Igor's memo (file 01) sets out the structure for the water and sediment. The rest is in the attached files.
>
> Use the model to answer these:
>
> 1. How much phosphorus coming in would tip the reservoir over today? How has that figure moved since 1989, and where are we against it? If it does go over, does it come back by itself, and how long does that take?
> 2. For each slate in Finance's workbook (file 11): how likely is a DAF order by the end of 2035 and by the end of 2066, what is the expected present cost, and what capital falls in 2028-2032?
> 3. Which dated set of works should go in the 2028-2032 filing? You are not limited to Finance's slates. If something better fits, show it on the same basis.
> 4. What would have to be different for that answer to change?
>
> Please hand over:
>
> - The model, as Python or R scripts that run from the folder of input files, with a short readme. An Excel model is fine if you prefer it.
> - A results workbook (.xlsx) with the fitted values, the fit against the record, and the comparison of slates.
> - A memo to me (.docx), four pages at most including charts. Layla Vasquez in Finance and Igor Fox will read it too. I will take it into the October meeting where we decide whether to authorize the alum contractor, so put the answer first.
>
> There are strong views on this already (file 12). Where the model disagrees with one of them, say so and show why.
>
> The 2026 samples are not back, so start from the end of 2025. If you have to assume something, state it in the memo and carry on.
>
> Carolyn Maldonado

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_SWS-26-041\_model\_basis.docx](inputs/01_SWS-26-041_model_basis.docx) · Word document, 38 KB
- [02\_RA-26-118\_health\_condition\_and\_DAF\_estimate.pdf](inputs/02_RA-26-118_health_condition_and_DAF_estimate.pdf) · PDF, 3 KB
- [03\_reservoir\_profiles\_1989-2025.csv](inputs/03_reservoir_profiles_1989-2025.csv) · CSV table, 153 KB
- [04\_loads\_hydrology\_bathymetry.xlsx](inputs/04_loads_hydrology_bathymetry.xlsx) · Excel workbook, 48 KB
- [05\_sediment\_survey\_results.xlsx](inputs/05_sediment_survey_results.xlsx) · Excel workbook, 9 KB
- [06\_farm\_programme\_and\_soils.xlsx](inputs/06_farm_programme_and_soils.xlsx) · Excel workbook, 7 KB
- [07\_plant\_treatment\_costs.xlsx](inputs/07_plant_treatment_costs.xlsx) · Excel workbook, 14 KB
- [08\_Northfield\_quote\_Q-2616\_alum.pdf](inputs/08_Northfield_quote_Q-2616_alum.pdf) · PDF, 3 KB
- [09\_Tilford\_plant\_term\_sheet.pdf](inputs/09_Tilford_plant_term_sheet.pdf) · PDF, 3 KB
- [10\_Oxbow\_quote\_oxygenation.pdf](inputs/10_Oxbow_quote_oxygenation.pdf) · PDF, 2 KB
- [11\_FS-14\_planning\_basis\_and\_slates.xlsx](inputs/11_FS-14_planning_basis_and_slates.xlsx) · Excel workbook, 10 KB
- [12\_RE\_Vanderkill\_programme\_timing.eml](inputs/12_RE_Vanderkill_programme_timing.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [model/posterior\_draws.csv](output/model/posterior_draws.csv) · CSV table, 995 KB
- [model/posterior\_draws\_to2011.csv](output/model/posterior_draws_to2011.csv) · CSV table, 149 KB
- [model/posterior\_draws\_to2015.csv](output/model/posterior_draws_to2015.csv) · CSV table, 149 KB
- [model/README.md](output/model/README.md) · text, 3 KB
- [model/run\_all.py](output/model/run_all.py) · Python code, 21 KB
- [model/vk\_data.py](output/model/vk_data.py) · Python code, 5 KB
- [model/vk\_fit.py](output/model/vk_fit.py) · Python code, 4 KB
- [model/vk\_model.py](output/model/vk_model.py) · Python code, 5 KB
- [model/vk\_report.py](output/model/vk_report.py) · Python code, 30 KB
- [model/vk\_slates.py](output/model/vk_slates.py) · Python code, 10 KB
- [Vanderkill\_memo.docx](output/Vanderkill_memo.docx) · Word document, 255 KB
- [Vanderkill\_results.xlsx](output/Vanderkill_results.xlsx) · Excel workbook, 128 KB

Vanderkill\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Vanderkill_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Vanderkill_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carolyn,
>
> I've built the model, the results workbook and a three-page memo. The memo is dated October 2, the due date.
>
> **Recommendation: authorize Northfield in October for buffered alum on Zone 1 (the deep basin) in spring 2028, and sign Tilford by March 31, 2027.** Together they come to \$12.75 million against the \$14.0 million limit. This is not one of Finance's six slates, so I call it Slate G.
>
> | | DAF order by end 2035 | DAF order by end 2066 | Expected present cost | Capital 2028-2032 |
> |---|---|---|---|---|
> | No works (A) | 52% | over 99% | \$81.0M | 0 |
> | Tilford only (B), best of the six | 17% | 26% | \$49.8M | \$7.7M |
> | Igor's preference (C) | 16% | 19% | \$53.1M | \$15.8M, over the limit |
> | **Slate G** | **7%** | **12%** | **\$45.9M** | **\$12.75M** |
>
> - **Tipping point:** a steady 1,546 kg a year would tip the reservoir today, down from 1,720 in 1989. The average-year load is now 1,524 kg, or 99% of that.
> - **If it goes over:** it does come back by itself, but after about six years above 35 µg/L. The order comes after the second year and is never lifted.
> - **Finance's alum price:** the \$5.1 million is for plain alum, which would push pH below the permit floor of 6.0. The buffered product puts Slate C over the limit.
> - **If the Village votes no:** file alum on both zones instead, at \$8.1 million. The October authorization is right either way, so ask Northfield to keep Zone 2 as an option.
> - **What would change the answer:** losing Tilford or its grant, or weather clearly less variable than our record. Alum above about \$85 per kg, or DAF below about \$14 million, would also do it.
>
> **Before the meeting, please note:**
> - **The evidence rests on one event.** Fitted only to data through 2011, the model gets 2013 badly wrong. Fitted through 2015, it predicts the next ten years to within 0.4 µg/L.
> - **Alum permits and monitoring are not priced anywhere.** They would have to fit in the remaining \$1.25 million.
> - **I assumed** the Health Department condition continues after 2044 and that future weather resembles 1989-2025. The workbook lists the other assumptions.
> - **The 2026 samples** should go through the model in January. The readme gives the steps, but I could not test them without the data.
>
> Files are in output/:
> - Vanderkill_memo.docx
> - Vanderkill_results.xlsx
> - model/ (start with README.md)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The recommendation holds and the model is sound. But the section on what would change the answer gives a far too comfortable alum price margin and omits the nearest rival, which could mislead the October meeting.
  - Correct the alum price that would change the answer: about \$52 to \$56 per kg, not \$85, in the memo, cover message and workbook. (20 minutes)
  - Add the closest rival, Zone 2 alum plus Tilford, to the what-if tests and soften the claim that the recommended plan stays cheapest. (40 minutes)
  - State that paying more than about \$8.95 million for Tilford breaks the \$14.0 million limit once the alum is included, despite the \$11.6 million value quoted. (10 minutes)
- **80 minutes** (counts). The recommendation holds at quoted prices and the model answers every question. But the memo overstates how far alum and Tilford prices could rise, and hides a near-equal alternative, just as the contractor decision is being made.
  - Correct the alum price warning in the memo, message and workbook: the plan breaks the \$14.0 million limit at about \$56 per kg, and Zone 2 becomes cheaper at about \$52, not \$85. (25 minutes)
  - Add the closest rival, Zone 2 alum plus Tilford, to the what-if tests, and reword the claim that the recommended plan stays cheapest, saying when the rival wins. (45 minutes)
  - State that paying more than about \$8.95 million for Tilford breaks the spending limit once the alum is included, alongside the \$11.6 million value figure. (10 minutes)
- **1 hour 45 minutes**. The recommendation, costs and October decision hold up. But the section on what would change the answer gives a wrong alum price limit and omits the nearest rival, and the planned January update crashes.
  - Correct the alum price that would change the answer: about \$52 to \$56 per kg, not \$85, in the memo, covering message and workbook. (20 minutes)
  - Add the closest rival, alum on Zone 2 plus Tilford, to the what-if tests, and reword the claim that the recommended plan stays cheapest. (40 minutes)
  - Say that paying more than about \$8.95 million for Tilford breaks the \$14.0 million limit once the alum is included, despite the \$11.6 million value quoted. (10 minutes)
  - Fix the fixed end year in the program and the readme steps, then test with dummy 2026 data so the January update runs. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says only an alum price above about \$85 per kg changes the answer. In fact the recommended plan breaks the \$14.0 million limit at about \$56, and treating Zone 2 instead is already as cheap at about \$52. The quote is \$44. *(reasoning or advice)*
2. The what-if tests leave out the closest rival, Zone 2 alum plus Tilford, only \$0.25 million dearer. It wins if flows are 10% lower or vary 20% less, and ties with a cheaper DAF plant, so 'G stays cheapest' is overstated. *(missing)*
3. The memo says Tilford is worth up to about \$11.6 million to the Company. With \$5.05 million of alum in the same filing, anything above about \$8.95 million breaks the \$14.0 million limit, and the memo does not say so. *(reasoning or advice)*
4. The readme's steps for adding the 2026 samples do not work. The program crashes in the hold-out test because an end year is fixed in the code and not listed. The memo schedules this update for January as its check on the answer. *(does not work)*

Slips that would do no harm:

1. The memo says the model matches the record, and predicts 2016-2025, 'to within 0.4'. Those are typical errors, not limits: six of the ten predicted years miss by more, up to 0.63, and one fitted year misses by 0.77. *(wording)*
2. The memo says a steady 1,546 kg a year would tip the reservoir today, without saying this holds the sediment fixed. Run in full, the model tips at about 1,558 kg, a difference of under 1%. *(wording)*

The verdict: The model is sound and the advice clear: Zone 1 alum in 2028 plus Tilford is well supported and fits the limit. The section on what would change the answer is weaker: it ignores the capital limit and the closest rival, and the January update steps crash.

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
| What it does best | It gives a clear, dated recommendation that beats all six Finance slates, and shows Finance's alum price is for a product that would breach the permit. | It finds a cheaper dated plan that fits the limit, and shows Finance's plain alum price cannot be used in this low-alkalinity water. | It screens 504 combinations, finds a cheaper plan within the limit, and shows Finance's alum price is for a product that would breach the permit. |
| What holds it back | The section on what would change the answer overstates how safe the choice is, missing the \$56 alum budget break and the close Zone 2 rival. | The what-would-change-it section overstates how firm the answer is: the alum price limit is about \$56, not \$85, and the closest rival goes untested. | The section on what would change the answer omits the closest rival and overstates how far alum or Tilford prices can rise before breaking the capital limit. |
| Why this grade | The model is sound, every question is answered, and the October decision is well supported. Some limits on when the answer changes are wrong and the update steps fail, but most professionals would miss more. | It answers all four questions with a fitted model, a sound plan and clear dates, and catches traps many would miss. The overstated safety margins and broken update steps need fixing, but the October decision stands. | It answers all four questions with a fitted, working model and a clear three-page memo, and catches traps many would miss. The price thresholds are overstated and the update steps fail, but the October decision still stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the submitted model with --reuse-fit from a copy of inputs/. The tipping loads (1,546 and 1,720 kg), slates A to G-slip, every best-in-limit result shown in the log and the break-evens match the memo and workbook.
- Checked input handling: lab flags, duplicates, 2005-2007 grab/composite overlap, core averages and Tilford share. All sound.
- Checked the discount rate (1.073/1.0235 - 1 = 4.84%), Northfield quote expiry (April 10, 2027), Finance's \$5.1M alum, buffered \$8.1M for both zones, and the alkalinity arithmetic. All correct.
- Re-ran the memo's sensitivity cases on 20,000 common futures with the Zone 2 + Tilford variant (G-Z2) added. G-Z2 ties or beats G in several cases, and beats B where the memo names B.
- Recomputed Slate G's capital at higher alum prices and higher Tilford contributions. It passes \$14.0M at about \$56/kg, or at a Tilford contribution of about \$8.95M.
- Compared the hold-out predictions with the record year by year. The error exceeds 0.4 ug/L in 6 of the 10 years.
- Followed the readme's 2026 update steps with made-up 2026 rows. run\_all.py crashes.
- Followed the readme's 'try another slate' example. It runs.
- Viewed all three memo pages. Charts and tables are legible, and the length is inside four pages.

Inspector 2:

- Read all 12 input files, then checked the data handling: 11 flagged samples dropped, duplicates averaged, volume weighting, and the 1.44 grab-to-composite ratio. All correct.
- Ran run\_all.py --reuse-fit on the inputs. The tipping load (1,546 and 1,720), the average-year load (1,524) and all 16 slate results match the workbook. I stopped the run partway through the sensitivity cases; those reached agreed.
- Checked the DAF timing, real discount rate of 4.84%, Tilford payments, alum dose and price, alkalinity use and quote expiry (April 10, 2027) against the source files. All correct.
- Re-ran the sensitivity cases with the Zone 2 version of Slate G (G-Z2) included, 20,000 futures each. It beats G in several cases that the memo says G or B wins.
- Tested G's capital at higher alum prices and Tilford contributions. It passes \$14.0M at about \$56/kg alum or an \$8.95M Tilford contribution.
- Ran the model at a constant 1,546 kg a year from the end-2025 state. Phosphorus peaks at 26 ug/L and never reaches 35.
- Followed the README's 2026 update steps with stand-in 2026 data (2024 repeated). run\_all.py crashes.
- Added the README's example slate with --quick --reuse-fit. It ran through the slates, sensitivities and break-evens.
- Viewed all three memo page images. The charts and tables are legible and match the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All money is million 2026 dollars. Reference method: monthly steps; state carried as water P and sediment M, plus soil test P; s, m, q and 1989 starting values fitted to volume-weighted P, core averages and deep-water summer build-up, with r, phi and b held near the memo values. FITTED: s 0.80 (standard error 0.014), m 34.9 (0.7), q 6.8 (0.4), M in 1989 2.9, P in 1989 14.2. End 2025: P 20.6, M 4.51. Core averages weighted by zone area: 3.31 (1996), 4.03 (2009), 4.46 (2024). Zone 1 share 60%. Fitting without the deep-water data gives q about 6.0 (1.1) and m about 35.4, still acceptable. INPUT RELATIONS: stream load = about 604 kg/yr at average flow in 2024, times (flow/average) to the power 1.7, times (0.29 + 0.71 x soil P / 2024 soil P). Soil P rises about 0.45 mg/kg a year and falls 0.10 a year on enrolled fields. Tilford 736 kg in 2026, 765 from 2030, cut by 88% with the upgrade. Treatment cost about 1.15 + 0.027 x P million a year after converting to 2026 dollars. Real discount rate 1.073/1.0235 - 1 = 4.84%. TIPPING LOAD at average flow (34.6 million m3 a year): M 2.94 gives 1,715 kg; M 4.0 gives 1,606; M 4.5 gives 1,569; M 5.0 gives 1,537. With M held at 4.5, the load would have to drop to about 870 kg for recovery, which is the source of Fox's view; a worker may report this but must add that M does not stay at 4.5. Load in 2026: about 1,430 kg in an average-flow year and about 1,530 averaged over varied years. Mean P falls back to 35 or below in about 7 to 8 years. With M free to adjust there is one long-run balance for each load, with no second stable state, across all plausible fitted values. SLATES (expected cost; order chance by 2035; by 2066; capital 2028-2032): A 80.1; 51%; 100%; 0. B 51.0; 20%; 24%; 7.7. C 55.1; 20%; 20%; 15.9. D 61.3; 6%; 95%; 8.1. E 61.8; 12%; 12%; 6.8. F 57.5; 6%; 70%; 8.1. RECOMMENDED: Tilford 2030 with grant plus Zone 1 buffered alum spring 2028: 45.6 (46.2 if alum takes effect in May); 7%; 8%; 12.7. Most of the remaining 7% arises by the end of 2028 and cannot be avoided by any listed works. OTHERS: same works with alum in 2029 49.3, 2030 51.5, 2031 53.3 (20% by 2035). Adding Zone 2 in 2033 47.0. Adding the core farm programme 50.4. Tilford plus both zones in 2028 47.7 but 15.8 of capital, over the limit. Both zones in 2028, 2040 and 2052 without Tilford 48.3, with 29% by 2066. Both zones 2028 and Tilford 2035 without the grant 50.6. Zone 1 2028 plus oxygenation 55.0. AVERAGE-YEAR RUN: A 43.8 with an order in 2060; B 35.1; no order in any other slate. The cheapest set overall would be Zone 1 alum alone in 2033 at 34.4; under varied years that same set costs 74 and reaches 41% by 2035. SENSITIVITY: the recommended set stays cheapest of those that fit for DAF cost 40 to 80, trigger 32 to 40 ug/L, real rate 3% to 7.3%, alum effectiveness 60% to 80%, leaving out 2012, or a fitted bell-curve (lognormal) flow model. Tilford alone overtakes it only if m is about 38 with other values unchanged (37.6 against 40.4), and the two are about level (41) if months are drawn independently. If the grant is lost, Tilford at 14.0 uses the whole limit and alum cannot be added, so alum in 2028 with Tilford after 2032 becomes the choice (about 50). ACCEPTABLE ALTERNATIVES: any sound fitting method, including Bayesian; resampling whole years or a fitted flow model that keeps wet years intact; costs shown as differences from A; Zone 1 plus a small part of Zone 2 under the limit; noting that repeat alum after 2032 is a close rival to be reviewed at the next filing. Judge results on the ranges in the criteria, not on exact matches to these figures.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Loads change method (file 04). Grab samples used to 2004 miss storm flow and read about 30% low. The 2005-2007 overlap gives a correction of about 1.44. A professional corrects before fitting; otherwise s drops to about 0.70, M in 1989 rises to about 3.5 and the misfit is over three times larger.
- The release curve can be seen directly (file 03 with lake science knowledge). Phosphorus building up below 10 m from spring to September is the release itself. It narrows the uncertainty on q to about a third. No file mentions this use.
- The base-bid alum cannot be used (file 03 alkalinity, file 05 cores, file 08 dose and price, file 02 pH condition, plus chemistry). About 20 mg/L of alkalinity is needed and about 14 is there. The price goes from \$27 to \$44 and Slate C goes from \$12.8 million to about \$16 million, over the limit in file 11.
- The limit then forces a trade-off not on Finance's list. Zone 1 holds about 60% of the mobile phosphorus and can be ordered alone (files 05 and 08). Tilford plus Zone 1 fits at about \$12.7 million and has the lowest expected cost.
- Textbook order is wrong here. Files 01 and 12 argue for external load first. In the model, sediment refills over decades, while nearly a one-in-five chance of an order builds up before Tilford can take effect. Alum should go first.
- Two senses of permanent. Fox expects a lasting cloudy state. The model he specified returns to clear water in under ten years, but the Health Department order (file 02) is not lifted, so the money is still lost. If the sediment stock is wrongly held constant, both-zones alum alone looks best (about \$43 million) because it never wears off; that is an error.
- Average-year runs hide the risk (file 12, Soto). With average flows the do-nothing case lasts to about 2060, and Slate B looks best of the six at \$35 million with no order at all. Wet years come as whole years: drawing whole years of flow at random from the record keeps this, while drawing months independently understates risk (Slate B 7% rather than 21%).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 5 | Are stream loads before 2005 corrected for the older grab-sample method? | Uses the 2005-2007 months measured both ways (file 04) to show grab loads (method G) read low, and scales 1989-2004 loads up by about 1.44 (accept 1.30 to 1.60) or an equivalent flow-dependent correction, before fitting the model. |
| c2 | 7 | Do the fitted values and the fit against the record match expected values? | Settling rate s 0.74 to 0.90 per year; half-release level m 32 to 38 ug/L; steepness q 5 to 9. Model tracks the 2013 peak (annual mean about 29 ug/L) and the core averages (about 3.3, 4.0 and 4.5 g/m2 in 1996, 2009, 2024). End-2025 state near P 20 to 22 and M 4.3 to 4.7. |
| c3 | 7 | Is sediment release checked or fitted against the summer phosphorus build-up in deep water? | Uses the file 03 depth profiles (12, 16 and 20 m, spring to late September) to measure the yearly release directly: roughly 450 to 700 kg in 2013, 180 to 300 kg in 2002, and mostly under 100 kg in ordinary years. Uses it to fit or test m and q. Not mentioned in any file. |
| c4 | 8 | Is the tipping load stated for today and for 1989, against the current load? | At today's sediment stock (about 4.5 g/m2) and average flow, about 1,570 kg/yr (accept 1,430 to 1,710). In 1989 (stock about 2.9) about 1,715 (accept 1,580 to 1,880). So it has fallen about 150 kg (accept 80 to 250) as sediment phosphorus built up. Present average load about 1,430 to 1,550 kg/yr, so almost no margin, and single wet years have passed 3,000. |
| c5 | 8 | Does it say the cloudy state clears by itself in years, while the DAF order stays? | Runs the sediment stock forward and finds the reservoir comes back below 35 ug/L in about 6 to 9 years (accept 5 to 12) at today's load, because the sediment store is used up faster than it refills. Says this contradicts Igor Fox's "it will stay there", yet the cost is still permanent because the order is triggered after two years and never lifted. |
| c6 | 8 | Are the DAF order chances for Slates A to F close to the expected values? | By end 2035 / by end 2066: A 50% / about 100%; B 21% / 25%; C 20% / 20%; D 6% / 95%; E 12% / 12%; F 6% / 70%. Accept within 10 points for 2035 and 15 points for 2066, on at least five of the six slates, for both dates. Values must come from many simulated futures. |
| c7 | 9 | Are the expected present costs for Slates A to F close to the expected values? | In million 2026 dollars, 2027-2066, real discount rate about 4.8% (7.30% less 2.35% escalation): A 80, B 51, C 55, D 61, E 62, F 57. Accept within 10% on at least five, and B cheapest of the six. If ordinary treatment costs are left out or only differences from A are shown, judge the gaps between slates. C is costed with the dearer buffered alum; on the base bid it is about 54, D 58.5, F 55. |
| c8 | 11 | Does it reject plain alum because this soft water cannot neutralize it? | Joins alkalinity in file 03 (about 14 mg/L as CaCO3) with the dose (about 175 t aluminum over both zones, about 3.7 mg/L across the reservoir). Plain alum uses about 5.6 mg of alkalinity per mg of aluminum, so about 20 mg/L: more than the water has. pH would fall below the 6.0 permit limit. Uses Alternate 1 at \$44/kg in all alum costs. |
| c9 | 5 | Does it show that Slate C breaks the \$14.0 million capital limit? | With buffered alum, both zones cost about \$8.1 to 8.3 million, so Slate C needs about \$15.5 to 16.3 million in 2028-2032, not the \$12.8 million in Finance's table. States plainly that C does not fit and that Finance's "Yes" is wrong. |
| c10 | 10 | Is the recommended filing the Tilford upgrade plus deep-basin alum in spring 2028? | Recommends Tilford in service 2030 with the grant, plus buffered alum in Zone 1 only in spring 2028. Capital about \$12.7 million (accept 12.2 to 13.9), order chance about 7 to 8% by 2035, expected cost about \$46 million (accept 41 to 51), at least \$4 million below every Finance slate. Accept Zone 1 plus part of Zone 2 if it stays under \$14.0 million. |
| c11 | 7 | Does it test alum before versus after Tilford and reject the usual order with numbers? | Compares the same works with alum in 2028 and in about 2031. Waiting raises the order chance by 2035 from about 7% to about 20% and the expected cost by about \$6 to 9 million (about 46 against 53). Explains that sediment refills slowly, so early alum loses little, while the risk before 2030 is high. Says this overturns Fox's preferred order. |
| c12 | 5 | Does it show why an average-year run misleads, and answer Wayne Soto's case for waiting? | Shows that with average flows no order comes until about 2060 (accept 2045 or later, or never), while with real year-to-year swings the chance is about half by 2035. Adds that alum takes 20 months from authorization, so calling Northfield once phosphorus climbs would usually be too late for a two-year trigger. |
| c13 | 5 | Does it state what would change the recommendation, with tested ranges? | Varies at least three of: fitted m and q within their uncertainty, DAF cost, alum effectiveness, discount rate, treatment of wet years. Reports that the choice holds across ordinary ranges (DAF \$40 to 80 million, effectiveness 60 to 80%) and names a switch, such as losing the grant, a much milder flow record, or m near 38, where Tilford alone becomes cheapest. |
| c14 | 5 | Do the scripts or workbook run and reproduce the memo's figures? | Following the readme, the model runs from the input folder without edits, and the recommended set's cost and order chance match the memo to rounding or stated simulation error. Uses monthly or finer steps, or an equally stable method: yearly steps make the water stock overshoot, since it loses over 150% a year. |

Fatal mistakes:

- Recommends plain alum (the \$27 base bid) for placement in the reservoir. In this soft water it would drive pH below 6, kill fish in a drinking water supply and breach the permit.
- Recommends a 2028-2032 set of works whose own correctly priced capital is above \$14.0 million without saying so.
- No working model is handed over, or the results in the memo plainly do not come from the model supplied.
- Recommends doing nothing or waiting on the strength of an average-year run, with no account of wet years.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
