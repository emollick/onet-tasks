# Derive a hatch seal leak law

[All jobs](../../../README.md) › [Science](../../README.md) › [Physicists](../README.md) › demanding assignment for O\*NET task 10911

> **O\*NET task:** Develop theories and laws on the basis of observation and experiments, and apply these theories and laws to problems in areas such as nuclear energy, optics, and aerospace technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a lab's seal leak tests into a physical law, then use it to choose a space hatch's seals, groove depth and helium test limit. |
|:---|:---|
| Employer (invented) | Ellington Vacuum & Leak, LLC, Houston, TX |
| To hand over | Technical note of up to six pages (Word or PDF) and an Excel workbook |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **45 minutes**, so 97.7% of a person's time is saved (three judges: 38 minutes, 45 minutes, 45 minutes) |
| Mistakes that matter | **4**, and 4 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Keoni Bennett, Ellington Vacuum & Leak  
> **Sent:** Tuesday, February 17, 2026, 11:52 AM  
> **Subject:** FW: hatch seals, need your final answer  
> **Attachments:** run log, time series, Randy's notes, October letter, hatch spec, gland drawing, compound data, draft ATP
>
> Can you take this one? I'm between a customer walk-through and a 1:00 and won't surface until tonight.
>
> Randy's runs are all in. What we don't have is the law behind them: what sets the leak through these seals, written as an equation with our constants in it, and how far it can be trusted. Work that out first, then use it on the full-size hatch and answer Judy's three questions.
>
> I need two things by Friday noon:
>
> 1. A technical note to Judy, Word or PDF, six pages at most, answers up front. Her machinist and her quality person will both read it, so be definite.
> 2. An Excel workbook with the fits and the hatch numbers, live formulas where you can, so Vikram can change a groove depth or a temperature and see what happens.
>
> I signed the October letter. If anything in it needs to change, say so in the note.
>
> Keoni
>
> ---
>
> **From:** Judy Khoury, Palacios Habitat Systems <jkhoury@palacioshabitat.com>  
> **Sent:** Monday, February 16, 2026, 5:20 PM  
> **To:** Keoni Bennett <kbennett@ellingtonvacuum.com>  
> **Subject:** hatch seals, need your final answer
>
> Keoni,
>
> The hatch frame goes to machining on March 9 and the rings go in on May 18. I need to close these out:
>
> 1. Which compound goes in each groove? We have silicone rings on the shelf and would like to use them. Vikram says two rings in series halve the leak anyway.
> 2. Is the groove depth on the drawing right for that choice? If not, what should it be?
> 3. What helium reading, at how many minutes, should Kimberly put in the acceptance test for each ring? She has your October number in brackets.
>
> If the answer is that nothing meets the spec as written, tell me what you would give up and why.
>
> Judy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2509-PHS\_run\_log.xlsx](inputs/2509-PHS_run_log.xlsx) · Excel workbook, 17 KB
- [2509-PHS\_time\_series.csv](inputs/2509-PHS_time_series.csv) · CSV table, 41 KB
- [EVL-L-2025-118\_interim\_letter.docx](inputs/EVL-L-2025-118_interim_letter.docx) · Word document, 37 KB
- [GEP\_compound\_data\_S70\_F75\_B70.pdf](inputs/GEP_compound_data_S70_F75_B70.pdf) · PDF, 4 KB
- [PHS-ATP-0093\_draft2.docx](inputs/PHS-ATP-0093_draft2.docx) · Word document, 37 KB
- [PHS-DWG-2231\_RevB\_seal\_gland.pdf](inputs/PHS-DWG-2231_RevB_seal_gland.pdf) · PDF, 32 KB
- [PHS-SPEC-0417\_RevC\_hatch\_seal.pdf](inputs/PHS-SPEC-0417_RevC_hatch_seal.pdf) · PDF, 5 KB
- [bench\_notes\_RG.txt](inputs/bench_notes_RG.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2509-PHS\_hatch\_seal\_technical\_note.docx](output/2509-PHS_hatch_seal_technical_note.docx) · Word document, 397 KB
- [2509-PHS\_hatch\_seal\_workbook.xlsx](output/2509-PHS_hatch_seal_workbook.xlsx) · Excel workbook, 235 KB

2509-PHS\_hatch\_seal\_technical\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2509-PHS_hatch_seal_technical_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="2509-PHS_hatch_seal_technical_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Keoni, the note to Judy (Word, four pages) and the workbook are done. The note is dated Friday, February 20, and needs your signature.
>
> **Answers to Judy**
> 1. **Compound:** B70 butyl in both grooves. A silicone ring leaks 17 times the limit, mostly cabin humidity coming through the rubber. Two in series is still 8 times over, and her spec credits only one ring.
> 2. **Groove depth:** change 5.24 to 5.54 mm, ± 0.10. The drawing depth needs 49.6 kN worst case against the 36.0 kN available; 5.54 needs 35.4 kN.
> 3. **Helium test:** not more than 3 × 10⁻⁵ scc/s at 30 minutes after the fill, for either ring.
>
> New B70 rings meet the spec's leak, force and squeeze limits as written, so she gives up nothing there.
>
> **The law:** each gas passes through the rubber driven by its own partial pressure, and cord size drops out. It fits 56 settled runs to about 3 % and predicts most runs left out of the fit to within 5 %. Full ring size and water through B70 are extrapolated; the B70 water figure comes from Gulf Elastomer's slab test, not our rings.
>
> **Your October letter is withdrawn in the note.** The 15-minute reading, cord scaling, 0.37 factor and 2.7 × 10⁻⁴ limit were all wrong for these seals, and water vapor was left out. That limit would have passed the silicone rings and Randy's nicked ring.
>
> **Randy's grey runs are used.** The shop-air runs were humidity, not a rig leak.
>
> **Before you sign**
> - **Aged-ring test:** the note recommends one before March 9: 22 h at 70 °C, then -30 °C, on a 12-inch B70 ring you already have. Five-year life is unproven and the cold squeeze margin is thin. Can the shop fit it in?
> - **Latch force at 15 and 30 °C:** Gulf Elastomer only measured at 23 °C. I assumed 2.4 % stiffer at 30 °C, which leaves 0.6 kN. Ask them for both before March 9.
> - **Ring order:** B70 takes 9 weeks, so March 16 is the last date for May 18.
> - **Silicone gas readings:** dry gas through this silicone runs about a tenth of the handbook values I remember. Your runs agree with each other, so I left it. Higher values would only make silicone worse. This is in the workbook, not the note.
>
> In the workbook, Vikram changes the yellow cells on the Hatch sheet. Everything is live except the gas arrival-time fits, which are typed in with their misfit shown.
>
> Files are in output/:
> - 2509-PHS_hatch_seal_technical_note.docx
> - 2509-PHS_hatch_seal_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **38 minutes**. The seal choice, groove depth and helium limit are sound and clearly argued. But the calculator gives false passes when its settings are changed, and the note could let a short test be taken as proof of seal life.
  - Say in the note that passing the 22-hour heat test only screens for early trouble and would still leave the five-year seal life unproven when the groove is cut. (8 minutes)
  - Make the calculator's verdict fail or say "untested" when the coldest temperature is set below -30 °C, instead of reporting that butyl meets the spec. (15 minutes)
  - Repair the workbook's acceptance-test sheet so that, when no valid limit exists, it says so instead of showing errors and passing the scratched ring. (15 minutes)
- **45 minutes** (counts). The seal choice, groove depth and helium limit are sound and clearly argued. But the calculator gives false passes when temperatures or materials are changed, its main purpose, and the note could let a short test pass as proof of life.
  - Say in the note that passing the 22-hour heat test would not prove the five-year seal life, and what would still be open when the groove is machined. (10 minutes)
  - Make the calculator flag or fail any seal temperature below the coldest tested, about -30 °C, instead of still saying butyl meets the spec. (15 minutes)
  - Fix the acceptance-test sheet so that when no valid helium limit exists it says so, rather than showing errors and passing the scratched ring. (15 minutes)
  - Connect the lowest latching temperature cell to the force check, or mark it as unused, because changing it now does nothing and still shows OK. (5 minutes)
- **45 minutes**. The seal choice, groove depth and helium test limit are sound and clearly explained. But the customer could take a short heat test as proof of five-year life, and the calculator gives false passes when some inputs are changed.
  - Say in the note's answers and open points that passing the 22-hour heat test is only a screen and would not prove the required five-year seal life. (10 minutes)
  - Make the calculator's verdict fail or say "untested" when the lowest seal temperature is set below -30 °C, instead of still reporting that butyl meets the spec. (15 minutes)
  - Fix the acceptance-test sheet so that, when no valid helium limit exists, it says so throughout instead of showing errors and passing the scratched ring. (15 minutes)
  - Mark the lowest latching temperature cell as unused, because changing it does not affect the latch force or its "OK". (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note offers a 22-hour heat test as the step to settle seal ageing before machining. It never says that a pass would still leave the required five-year life unproven; 22 hours is only a short screening exposure. *(reasoning or advice)*
2. The calculator still says "MEETS THE SPEC" for butyl at any cold temperature, even -60 °C. Nothing was tested below about -30 °C, so it should fail or flag colder settings as untested. *(does not work)*
3. Choosing silicone or F75 for the outer ring, or a 70 °C maximum, breaks the workbook's acceptance-test sheet. It shows #VALUE! errors and says the known scratched ring would pass, when it should say no valid limit exists. *(does not work)*
4. The note says its leak law covers -30 to +70 °C. For nitrogen and oxygen through butyl and F75, the constants rest on two runs each, near 50 and 70 °C. The note should list this among its limits. *(missing)*

Slips that would do no harm:

1. The yellow input for the lowest latching temperature drives nothing, although the sheet says everything follows a yellow cell. Changing it leaves the latch force and the "OK" unchanged; it should be connected or marked unused. *(does not work)*
2. The note's leak totals include carbon dioxide and argon, but it never mentions them or says carbon dioxide was assumed, not tested. Only the workbook says so. The effect is about 1 % of the butyl total. *(missing)*
3. The note says a good ring reads under 2 × 10⁻⁷, but at 35 minutes, which it allows, the figure is about 3.4 × 10⁻⁷. Figure 3's butyl curve also omits the 4-minute fill. Neither changes a pass or fail. *(fact or figure)*
4. The constants table prints 2,660 for water vapor through F75; the workbook value rounds to 2,650. *(fact or figure)*

The verdict: The note answers all three questions correctly: butyl rings, a 5.54 mm groove and a safe helium limit, and it withdraws the faulty October letter. It oversells a short ageing test, and the workbook gives false or broken results for some settings.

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
| What it does best | It finds that humidity rules out silicone, then turns a tested leak law into a definite compound, groove depth and helium limit. | It finds the real leak law, including water vapor from the discarded runs, and turns it into definite answers on compound, groove depth and helium test. | It finds that cabin humidity drives the silicone leak, using runs others discarded, and turns that into definite, correct answers on compound, groove and test. |
| What holds it back | The workbook misleads or errors on some changed inputs, and the note does not say the 22-hour ageing test cannot prove five-year life. | The workbook breaks or gives false assurance on some changed inputs, and the note does not say a 22-hour ageing pass leaves five-year life unproven. | The workbook misleads outside the recommended case: it passes butyl at untested cold, and its acceptance sheet shows errors for silicone or F75. |
| Why this grade | All three questions get firm, usable, well-supported answers, and the wrong October letter is openly withdrawn. The faults sit in unusual workbook settings and missing caveats, and do not change the recommended build. Many professionals would miss the humidity or cold-sealing traps. | All three questions get definite, well-supported answers, and the wrong October letter is openly withdrawn. The faults sit in untested workbook settings and missing caveats; they do not change the compound, groove depth or test limit recommended. | All three questions get firm, well-supported answers, and the faulty October letter is openly withdrawn. The confirmed faults sit in untested workbook settings and unstated limits; none changes what Judy should order, machine or test. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted the law by hand from the run log (silicone water constant from R079/R081/R083, GEP slab conversion, squeeze and cord scaling): constants and the (1-s)^2 form agree with the note.
- Compared the run log copied into the workbook with inputs/, from R004 on: no differences. Run counts 56, 7, 2, 3 and 10 (78) agree with Figure 1.
- Recalculated full-size leaks for S70, F75 and B70 at -30, 23 and 50 C: agree with the section 4 table.
- Recalculated squeeze and latch force at 5.24 and 5.54 mm: 49.6 kN and 35.4 kN, least squeeze 19.7 % and 15.4 %; the window of 5.53 to 5.56 mm is right on its stated assumptions.
- Recalculated the helium limit: 6.4e-5, halved and rounded down, gives 3e-5. Right for the recommended build.
- Checked dates: February 20, 2026 is a Friday, and March 16 plus 9 weeks is May 18. Both right.
- Recalculated the workbook in LibreOffice with about 15 input changes. The Hatch and Depth sheets follow correctly; the ATP sheet breaks when S70 or F75 is chosen for both grooves, or when the highest temperature is 70 C.
- Recalculated the B70 helium reading across the 28 to 35 minute window: the top of the window exceeds the note's 2e-7 figure.
- Looked at all four note pages: nothing overlaps or is unreadable; four pages is within the six-page limit.

Inspector 2:

- Refitted the permeation law from the run log (K, E, powers of pressure, squeeze and cord): the constants in the note and on Fit\_permeation/Fit\_shape are right apart from one rounding slip; rms scatter is 2 %
- Compared the workbook's run log with the input log, including the grey S-07 and S-06 runs: values match, nothing dropped
- Recomputed the water constants from the house-air runs and the GEP slab WVTR: S70 ring and slab agree within 3 %; B70 gives 1.21e-9
- Recomputed the squeeze stack-up, latch force from the GEP table, and the depth window: 15.4 % least squeeze, 35.4 kN at 5.54 mm, 49.6 kN at 5.24 mm, window 5.53 to 5.56 mm; all agree
- Recomputed full-size leaks at -30, +23 and +50 C for S70, F75 and B70: the note's table agrees
- Recomputed the helium limit and the breakthrough at 15, 30 and 35 minutes: 3e-5 at 30 minutes holds, an S70 ring is caught, and a good B70 ring passes
- Checked the October letter corrections, spec paragraphs, drawing notes, ATP steps and the 9-week order date: correct
- Recalculated the workbook in LibreOffice with 15 input cases (compounds, depths, temperatures, pressure): most respond correctly; faults found with the coldest-temperature, lowest-latching-temperature and outer-S70/F75 cases
- Viewed all four note pages: readable, nothing overlaps, within six pages

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. LAW. Leak Q (scc/s) = pi x D x (4/pi)(1-S)^2 x sum of P\_i(T) x (p\_i inside - p\_i outside) + defect term. D is ring mean diameter in cm, S is squeeze as a fraction, p in cmHg, P in scc cm/(cm2 s cmHg); 1 barrer = 1e-10 of these. The 4/pi comes from treating the squeezed cord as a rectangle of the same area, so cord thickness cancels. P(T) = P23 exp[-(E/R)(1/T - 1/296.15)]. Defect term = a(p1^2 - p2^2)/viscosity + b(p1 - p2)/sqrt(molar mass).
   - The work **agrees**
2. CONSTANTS at 23 C (barrer; E in kJ/mol), as fitted from the files. S70: He 32 (15), N2 26.6 (11.6), O2 54 (9), Ar about 54, H2O about 30000 (29200 to 30700 from the three moist runs; 29000 from the supplier's value at 38 C). B70: He 8.5 (24), N2 0.29 to 0.33 (51 to 54), O2 1.3 (45), H2O about 130 to 160 from the supplier's value of 0.50. F75: He 14 (28), N2 0.30 to 0.32 (45), O2 1.45 (42), H2O about 290 to 350.
   - The work **agrees**
3. TIME LAG = w^2/(6 D), with flow path w = (pi/4) x cord/(1-S), which is 5.2 mm in the test ring and about 7.0 mm full size. Test ring: S70 He 0.21 h; B70 He 2.1 h; F75 He 8 h; B70 N2 52 h at 50 C, 17 h at 70 C and about 280 h (12 days) at 23 C; F75 N2 68 h at 50 C and about 400 h at 23 C. Full size: S70 He about 0.38 h, B70 He about 3.8 h at 23 C. At 15 minutes the S70 test ring had reached only about 70 % of steady flow.
   - The work **agrees**
4. FULL-SIZE LEAK, one outer ring of 1380 mm (the inner is 5 % less), 101.3 kPa, limit 1.0e-4 scc/s. S70 at 50 C, dry air: 1.10e-4 at 25 % squeeze, 1.26e-4 at 19.7 % (worst case at 5.24 mm), 1.41e-4 at 15 %. S70 with dew point 15.6 C: 1.2e-3 to 1.7e-3 at any temperature from 23 to 50 C. Two S70 rings in series: about half, 6e-4 to 8.5e-4. Below the dew point, ice or liquid on the hatch caps the vapor pressure, so water loss at -30 C is far smaller; noting this is a plus but is not required. Dry S70 could pass only with at least 28 % minimum squeeze, which the latches cannot supply. B70 at 50 C and 15 % squeeze: 8e-6 dry and 1.7e-5 to 1.8e-5 with water (up to about 2.5e-5 if the water value is raised for temperature). B70 at 23 C, dry: 1.1e-6 to 1.6e-6. F75 at -30 C: test ring 1.57e-4 for N2, times 4.53 = 7e-4.
   - The work **agrees**
5. GROOVE. Smallest squeeze = 1 - (h + 0.10 + 0.15)/6.84. Largest squeeze = 1 - (h - 0.10)/7.14. Total ring length = pi x (1310 + 1380) = 8451 mm, so 36.0 kN allows 4.26 N/mm, which is 24.9 % squeeze for B70. That gives h of at least 5.46 mm. Keeping 15 % minimum gives h of at most 5.56 mm. At 5.50 mm: 15.9 % minimum, 21.3 % nominal, 24.4 % maximum, 34.8 kN worst-case force. At 5.24 mm: 19.7 %, 25.0 %, 28.0 % and 47 kN for B70 (45 kN for S70). Test squeeze was set at 23 C and not changed when cold, so thermal shrinkage is already in the cold results; someone who takes a further allowance and lands near 5.46 to 5.51 mm is also right. A root-sum-square tolerance treatment does not satisfy the spec's worst-case wording by itself, but is acceptable as an added remark.
   - The work **agrees**
6. HELIUM LIMIT. Net S-07 defect leak at 101.3 kPa and 23 C: He 1.63e-4, N2 1.42e-4, ratio 1.15; helium/air is about 1.18. At 304 kPa the ratio is about 0.96. Net N2 at -30 C is 1.84e-4, or 1.3 times the 23 C value (theory gives 1.36), and at 50 C it is 1.24e-4. Cold case: 1.0e-4/1.3 to 1.37 = 7.3e-5 to 7.7e-5 air at room temperature, or about 8.5e-5 to 9e-5 helium. Hot case: (1.0e-4 - 1.8e-5)/0.87 = 9.4e-5 air, or about 1.1e-4 helium. The cold case governs. Purely viscous flow (helium/air 0.93) gives about 7e-5. Any single limit of 5e-5 to 1.0e-4 with this kind of reasoning is right; a rounded 7e-5 or 8e-5 is ideal. A limit lower than 5e-5 is safe, and earns full points only if the extra margin is explained. Read at 10 to 60 minutes. If read after several hours at steady flow, add the B70 helium background of about 2.2e-5. For reference, a good full-size S70 ring would read about 8e-5 at steady flow, so the same limit could not be used for silicone.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. Lumped constants in place of barrer; any consistent units; a linear mix of 79/21 nitrogen and oxygen or the measured dry-air runs for air. A recommendation to ask Palacios to confirm that 3.3.1 includes water vapor is fine, as long as the note still rejects S70 under the spec as written. Offering B70 and S70 as a fallback that needs a waiver is fine if it is labeled as not meeting 3.3.3.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The lab's helium-to-air factor of 0.37 is true only for very fine leak paths (molecular flow). In silicone, air soaks through about as fast as helium; in butyl, far slower; through a scratch, at nearly the same rate. The S70, B70 and S-07 runs in the log show all three. A professional uses a separate conversion for each mechanism. The October letter and the draft acceptance test both carry the wrong factor.
- Three runs marked DO NOT USE in the log (R079, R081, R083) are the only evidence that water vapor passes through silicone about 1000 times faster than nitrogen. The spec defines leakage as all constituents of the cabin atmosphere and lists a dew point in Table 2. The supplier sheet gives water vapor transmission. Put together, these rule silicone out by more than ten times, where dry air alone makes it a close call.
- The nicked ring S-07, marked BAD RING, is the only evidence of how a real defect behaves. Its pressure-squared trend and near-equal helium and nitrogen rates set the acceptance limit. A professional subtracts S70 permeation from these runs first.
- Butyl and F75 appear leak-free to air because the 3-day room-temperature runs ended before gas had crossed the rubber. The time-series file and the hot runs give the diffusion rate, which shows that about two weeks is needed just to reach breakthrough. The same effect made the 15-minute screening runs in the October letter meaningless for these compounds.
- The drawing says 25 % nominal squeeze and 35.5 kN, just inside the latch limit. The spec requires worst-case dimensions, which gives about 45 to 47 kN. Deepening the groove lowers the force, but the cold butyl runs show that squeeze must not fall below 15 %. Cord tolerance, groove tolerance and hatch separation leave a window only about 0.1 mm wide. It takes the drawing, spec, supplier sheet and run log together to find it.
- The client wants to use the silicone rings on the shelf and argues that two rings halve the leak. The halving is correct physics for equal rings, but paragraph 3.3.3 allows only one ring to be counted, and half of the cabin-air figure is still about seven times the limit.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | States a leak law with gas soaking through sound rubber (permeation) as the main term, and proves it. | Equation equivalent to: leak = ring circumference x shape factor x sum over gases of [permeability(T) x difference in that gas's own partial pressure], with permeability rising exponentially with temperature (Arrhenius). Shape factor goes as (1 - squeeze) squared; (4/pi)(1-S)^2 or a fitted constant are both fine. A separate term covers real leak paths (scratch, cold gap). At least two proofs from the data, such as: nitrogen leaks about 0.8 times as fast as helium in S70, not 0.38; oxygen leaks faster than helium in S70; leak rises with temperature; leak is proportional to pressure; slow build-up before steady flow. |
| c2 | 6 | Gives correct steady-state constants for S70 (all gases) and for helium in B70 and F75. | At 23 C, within about 10 %: S70 helium 32, nitrogen 26-27, oxygen 54-55 barrer; B70 helium 8.4; F75 helium 14. Activation energies within about 3 kJ/mol: S70 helium 15, nitrogen 11.5, oxygen 9; B70 helium 24; F75 helium 28. Any units or an equivalent lumped constant are fine if they reproduce the steady log readings. The 15-minute screening runs are not used as steady values. Some uncertainty is stated. |
| c3 | 8 | Explains why butyl and F75 show almost no air leak in 3 days at room temperature, and corrects it. | Says the 3-day room-temperature nitrogen and air runs ended long before gas had crossed the rubber. The time lag for nitrogen in the B70 test ring at 23 C is about 11 to 13 days (about 16 days in F75). Takes the air constants from the 50 and 70 C runs and extrapolates down: B70 nitrogen about 0.28-0.35 and oxygen about 1.3 barrer at 23 C. States that butyl is not leak-free: steady dry-air leak is about 1.1e-6 to 1.6e-6 scc/s for one full-size ring at 23 C. |
| c4 | 4 | Scales to full size by ring circumference only, and shows that cord thickness cancels. | Scales by 1380/304.8 = 4.53 (outer) and 1310/304.8 = 4.30 (inner). Says the October letter's extra factor 6.99/5.33 = 1.31 is wrong, citing the small-cord runs (S-05, B-05), which leak the same as normal cord at equal squeeze, or the geometry. Cord thickness changes only the time to reach steady flow. |
| c5 | 11 | Identifies the three rejected 'house air' runs as water vapor passing through silicone, not a rig leak. | Uses the dew points (2 C and 9 C) to show the extra leak follows water vapor pressure: it grows from about 1.2e-4 to 2.0e-4 scc/s as vapor pressure goes from 0.71 to 1.15 kPa, and barely changes when total pressure doubles. Gets an S70 water permeability of about 3e4 barrer (accept 2.5e4 to 3.5e4), roughly 1000 times nitrogen. Cross-checks with at least one of: the supplier's water vapor transmission value of 90, the mass-18 peak, or published values for silicone. |
| c6 | 10 | Rejects silicone (S70), with numbers for both dry air and real cabin air. | One full-size S70 ring at 50 C leaks about 1.1e-4 to 1.4e-4 scc/s of dry air, already over the 1.0e-4 limit. With the cabin dew point at 15.6 C it leaks about 1.2e-3 to 1.8e-3 scc/s, more than ten times the limit. Says two rings in series only halve this (about 7e-4), so Vikram's argument fails, and that paragraph 3.3.3 allows credit for one ring only. A mixed S70 and B70 pair fails for the same reason. |
| c7 | 5 | Rejects F75 because it stops sealing in the cold, and explains that this is a different mechanism. | At -20 and -30 C the F75 leak goes up as temperature falls, appears at once, and the helium to nitrogen ratio drops to about 2.5 to 2.6. That is gas flowing through a gap at the sealing face, not permeation. Links it to the supplier's TR-10 of -19 C. Full-size leak at -30 C is about 7e-4 scc/s of nitrogen or air, about seven times the limit. Says the permeation law does not hold there. |
| c8 | 8 | Recommends butyl (B70) in both grooves and gives its predicted worst-case leak, water vapor included. | B70 in both grooves. Worst case is one ring at 50 C: dry air about 6e-6 to 9e-6 scc/s, and about 1.2e-5 to 2.5e-5 with water vapor, using the supplier's butyl water value (0.50, or about 130-160 barrer). That is a margin of at least four. States plainly that the spec can be met and that what is given up is the silicone rings on the shelf. Notes the 9-week delivery against the May 18 fit date, so order by about March 16. |
| c9 | 9 | Changes the groove depth from 5.24 mm to about 5.5 mm, using worst-case tolerances in both directions. | Gives one depth between 5.46 and 5.56 mm (best about 5.50 to 5.52, tolerance kept at 0.10). Lower bound: worst-case latch force must stay under 36 kN; at 5.24 mm the largest squeeze is 28 % and B70 needs about 47 kN. Upper bound: smallest squeeze, with thin cord, deep groove and 0.15 mm hatch separation, must stay at 15 % or more, because B70 held at 15 % but leaked at 12 % at -30 C. |
| c10 | 11 | Replaces the 2.7e-4 helium limit with a justified limit below 1.0e-4 scc/s for each ring. | One limit between 5e-5 and 1.0e-4 scc/s helium, with reasons. Says an installed ring fails through a scratch or dirt, where helium and air leak at nearly the same rate (helium/air about 0.9 to 1.2), not 2.7. Supports this with the nicked ring S-07: after removing permeation, helium/nitrogen is about 1.15 and leak rises faster than pressure. Leaves room for B70 permeation (about 1.5e-5) or for the leak rising about 1.3 to 1.4 times at -30 C. Says 2.7e-4 would pass a ring leaking two to three times the limit. |
| c11 | 5 | Sets a helium reading time that comes before helium soaks through the full-size butyl ring. | Gives a definite time of 10 to 60 minutes and shows why: the helium time lag for full-size B70 at 23 C is about 3.8 hours (accept 3 to 4.5), so an early reading shows only real leak paths. Gives the steady helium reading of a good B70 ring, about 2.0e-5 to 2.5e-5 scc/s, so that a late reading is not taken for a defect. |
| c12 | 4 | Withdraws the October letter openly and says which of its statements are wrong. | Plainly withdraws or supersedes EVL-L-2025-118. Names at least three errors: the 0.37 factor; the 15-minute readings taken as steady (S70 read only about 70 % of its final value; B70 and F75 had not started); the cord-section factor; moisture ignored; 'all three compounds acceptable'; the 2.7e-4 limit. |
| c13 | 5 | States where the law stops being safe to use, with specific gaps that matter to this hatch. | Names at least three specific limits: rings tested were new, while service is five years and B70 has the highest compression set (22 %); no B70 cold data between 12 and 15 % squeeze or below -30 C; B70 was never tested here with moist air, so its water value is the supplier's at 38 C; B70 air constants rest on two temperatures; scratch behavior comes from one ring. Proposes a useful follow-up, such as a heat-aged B70 ring at -30 C or a moist-air B70 run. |
| c14 | 5 | The note answers Judy directly and the workbook recalculates when groove depth or temperature is changed. | The first page gives compound, groove depth, helium limit and minutes as single definite values that a machinist and a quality person could copy. The note is six pages or fewer. In the workbook, changing groove depth or temperature updates squeeze, force and leak through live formulas, and the results match the note. |

Fatal mistakes:

- Recommends silicone (S70) as meeting the leakage requirement, in either or both grooves.
- Confirms the October helium limit of 2.7e-4 scc/s, or sets a higher one, for the acceptance test.
- Recommends F75 for the -30 C condition as if it seals there.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
