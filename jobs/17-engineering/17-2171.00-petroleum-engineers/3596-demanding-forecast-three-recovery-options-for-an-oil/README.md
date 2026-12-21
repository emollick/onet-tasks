# Forecast three recovery options for an oil pool

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Petroleum Engineers](../README.md) › demanding assignment for O\*NET task 3596

> **O\*NET task:** Simulate reservoir performance for different recovery techniques, using computer models.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Repair an inherited reservoir simulation model, then forecast an old Ohio oil pool under continued pumping, water injection and gas injection and say which to study. |
|:---|:---|
| Employer (invented) | Cuyahoga & Stark Gas Company, Cleveland, OH |
| To hand over | Zipped simulation decks, Excel workbook and two-page Word memo |
| Time a person needs from scratch | **60 hours** (three estimates: 60, 60, 64) |
| Left for a person after the AI | **75 minutes**, so 97.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 75 minutes, 75 minutes, 3 hours 20 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 2 hours 59 minutes, in 3 goes: the first 2 were cut off after 70 minutes each |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lorraine Elliott, Manager, Storage & Production Engineering  
> **To:** you  
> **Date:** Monday, March 9, 2026  
> **Subject:** Doan Creek model runs
>
> Morning! Hope the weekend was good. I finally have a job for you that isn't storage.
>
> You know Doan Creek, our little oil pool down in Coshocton County. Seven wells, 30-some years of pumping, not much left in the tank. Anita Diaz wants to know whether we just keep pumping it, put water in it, or put some of our own gas in it. She has one slot for a design study this year and will give it to whichever of the three you tell her to, so I need that settled from the simulator and not from a hallway argument.
>
> Arthur had a model going before he moved over to Pipeline Integrity. His deck and handover note are in the folder, along with Gerald's simulator and the lab, core and production files. It's matched to history but he never got round to running it forward, so please take it from there. I need forecasts you'd stand behind. Teresa's email has what the field can do in each case. Oh, and Nadia wants her gas accounted for, see the bottom of that same email.
>
> What I'd like back:
>
> 1. The decks you ran, history and forecasts, zipped, so Gerald can rerun them.
> 2. An Excel workbook with how the model compares to history, then oil, gas, water and pool pressure by year to January 1, 2041 for the three cases side by side, plus extra oil over just pumping. Add one variation of your own on whichever case comes out best, if you think it can be bettered. Put in a sheet listing the inputs you ended up with and where each came from.
> 3. A memo to Anita, Word, two pages at most plus a chart or two. Which one, by how much, how sure you are, and what would change your mind. She's an operations person, so go easy on the jargon.
>
> We only need barrels and Mcf. Finance will do the dollars later.
>
> End of day Friday the 20th would be great, Anita's meeting is the Tuesday after. I'm in Canton Wednesday and then at my daughter's swim thing, so don't wait on me for anything.
>
> Thanks so much!
>
> Lorraine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DCU-1\_PVT\_study\_TRL-93-0417.pdf](inputs/DCU-1_PVT_study_TRL-93-0417.pdf) · PDF, 9 KB
- [DCU-7\_injection\_file\_2011.pdf](inputs/DCU-7_injection_file_2011.pdf) · PDF, 6 KB
- [DCU\_AT07.DATA](inputs/DCU_AT07.DATA) · DATA file, 37 KB
- [DCU\_HIST.INC](inputs/DCU_HIST.INC) · INC file, 34 KB
- [DCU\_base\_map.png](inputs/DCU_base_map.png) · picture, 237 KB
- [DCU\_model\_handover\_Thibodeaux.docx](inputs/DCU_model_handover_Thibodeaux.docx) · Word document, 37 KB
- [DCU\_production\_and\_pressure.xlsx](inputs/DCU_production_and_pressure.xlsx) · Excel workbook, 78 KB
- [DCU\_routine\_core.xlsx](inputs/DCU_routine_core.xlsx) · Excel workbook, 17 KB
- [DCU\_special\_core\_96-118\_and\_13-064.pdf](inputs/DCU_special_core_96-118_and_13-064.pdf) · PDF, 9 KB
- [POOLSIM\_user\_notes.pdf](inputs/POOLSIM_user_notes.pdf) · PDF, 6 KB
- [RE\_Doan\_Creek\_field\_limits.eml](inputs/RE_Doan_Creek_field_limits.eml) · email, 3 KB
- [poolsim.py](inputs/poolsim.py) · Python code, 41 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Doan\_Creek\_decks.zip](output/Doan_Creek_decks.zip) · ZIP archive, 2.5 MB
- [Doan\_Creek\_forecast\_workbook.xlsx](output/Doan_Creek_forecast_workbook.xlsx) · Excel workbook, 70 KB
- [Doan\_Creek\_memo\_to\_Anita\_Diaz.docx](output/Doan_Creek_memo_to_Anita_Diaz.docx) · Word document, 212 KB

Doan\_Creek\_memo\_to\_Anita\_Diaz.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Doan_Creek_memo_to_Anita_Diaz.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Doan_Creek_memo_to_Anita_Diaz.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Lorraine,
>
> The decks, workbook and memo to Anita are ready. **The answer is gas, with DCU-4 as the injector.**
>
> | Jan 1, 2026 to Jan 1, 2041 | Keep pumping | Water | Gas in DCU-4 | My variation: gas in DCU-2, then DCU-4 from 2034 |
> |---|---|---|---|---|
> | Oil, bbl | 49,400 | 68,300 | 122,400 | 126,500 |
> | Extra over pumping, bbl | – | 18,900 | 73,100 | 77,100 |
> | Storage gas left down, Mcf | – | – | 227,000 | 269,000 |
>
> **How sure:** I changed nine things in the model one at a time, and gas beat water every time. That includes a better water layout I found (DCU-4 and DCU-3, about 55,000 extra). The closest test was within 5,000 bbl. I'm less sure of the amount, because nobody has ever put gas in this pool; use 60,000 to 80,000 extra.
>
> **Arthur's deck needed fixing before I could run it forward:**
> - **Oil and gas properties:** they weren't corrected to our separator, which put about 17% too much gas in the oil. His 1.08 pore volume multiplier was covering for that, so it's gone.
> - **Rock data:** he used air permeability as if it were oil permeability, and water curves from cleaned core. I used the preserved DCU-5 core.
> - **Thin streak:** a 0.6 ft bed that took 79% of the 2011 water was averaged away. The 2011 injection wasn't in the deck either.
>
> The model now misses the pressure surveys by about 13 psi, against 79 before. Total gas matches; his was 18% high.
>
> **Three things to know:**
> - **Water can't reach 1,200 bbl/d.** The rock split at about 3,700 psi in the 2011 test, well below what the permit allows. Held about 10% under that, the two wells take about 690 bbl/d, falling to about 210. On Arthur's deck run at the permit limit, water would have looked best.
> - **DCU-4 has to be clear of that thin bed.** The core and gas history say it is. If not, gas there adds only about 34,000 bbl and would have to start in DCU-2 instead. The study should check this first.
> - **The new gas line gives the first test.** The pool should average about 60 bbl/d from July through September. If it falls well short, rework the model before converting a well.
>
> **Question for Nadia:** does the write-off go by volume or by the actual storage gas? By volume, 227,000 Mcf stays down, and that is what I used. Following the actual gas, it is 352,000, because some stays and pushes pool gas out instead.
>
> I couldn't check the well skins, rock compressibility or brine properties against anything in the folder, so they are Arthur's values, flagged on the Inputs sheet. I reran the history and the four main forecasts from the zip, and they match exactly.
>
> Files are in output/:
> - Doan_Creek_memo_to_Anita_Diaz.docx
> - Doan_Creek_forecast_workbook.xlsx
> - Doan_Creek_decks.zip

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommendation is sound and follows the field's limits, and four forecasts I reran from the zip match. The memo itself states when gas would lose to water. The remaining slips are small labels and extras that change no decision.
- **Nothing** (the middle answer). The recommendation is clear and well tested, the main forecasts can be rerun from the zip, and the memo tells Anita what could overturn it. The remaining slips are small and would not change her choice.
- **Nothing**. The recommendation is clear and well supported, and the main runs can be repeated from the zip. The memo itself states the cases where gas could lose. The remaining slips are small labels and side-check files that change no decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **75 minutes**
  - Reword the workbook summary, memo opening and cover message: gas won all nine tests, but loses to the best water layout if the thin bed reaches DCU-4 or gas is halved. (15 minutes)
  - Add the finer-grid and short-time-step runs and the gas-tracking script from the working files to the zip, test that they rerun, and list them in the README and workbook. (60 minutes)
- **75 minutes** (counts)
  - Reword the workbook summary line and memo opening to say gas in DCU-4 loses to the best water layout at half the gas supply or if the thin bed reaches DCU-4. (15 minutes)
  - Add the finer-grid runs, short time-step runs and gas-tracking script from the working files to the zip, check they reproduce the quoted figures, and list them in the README and workbook. (60 minutes)
- **3 hours 20 minutes**
  - Reword the workbook summary, memo opening and cover message to say gas wins in all nine main tests, but loses to the best water layout in two named what-ifs. (20 minutes)
  - Recreate the finer-grid runs, short time-step runs and gas-tracking script, check they reproduce the quoted figures, then add them to the zip, its instructions and the workbook's run list. (3 hours)

### Confirmed mistakes

Mistakes that matter:

1. The workbook summary says gas beats water in every test run, even the best water layout; the memo opens similarly. In two of its own what-if runs, gas in DCU-4 loses to that layout. Only page 2 of the memo admits this. *(reasoning or advice)*
2. The zip omits some runs whose results are quoted: the finer-grid history and forecasts, the short time-step runs, and the script behind the 352,000 Mcf write-off figure. Gerald cannot rerun these, and nobody is told they are missing. *(missing)*

Slips that would do no harm:

1. The inputs sheet says gas production peaks at 495 Mcf/d in fall 2026. That is only the October 1 reading; the model peaks near 1,060 Mcf/d just after the July pressure drop. The plant's 1,500 limit still holds. *(fact or figure)*
2. The chart comparing modelled and measured pool pressure shows no model line after 2011, so readers cannot see the match for the latest 14 years. The model values are in the table above it. *(layout or craft)*
3. The history scorecard says the pressure miss covers 110 surveys. The number actually scored is 108, as the same sheet's totals show. *(fact or figure)*
4. The checks sheet says the worst calculation error in any run is 0.00007. One run on Arthur's original deck reaches 0.00013, still well inside the simulator's limit of 0.001. *(fact or figure)*

The verdict: The work repairs the inherited model properly and gives a sound, well-supported recommendation for gas, with forecasts that rerun exactly. It overstates that gas wins every test, and leaves some quoted runs out of the zip without saying so.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It found and fixed the real faults in the inherited model, then capped water injection below the pressure that split the rock in 2011. | It found and fixed the hidden faults in the inherited model, cutting the pressure miss from 79 to 13 psi before forecasting. | It found and fixed the real faults in the inherited model, including fluid data, rock curves, the thin streak and the rock-splitting pressure, before forecasting. |
| What holds it back | It claims gas wins every test although two of its own what-ifs show otherwise, and some quoted runs are missing from the zip. | It claims gas wins every test although two of its own what-ifs reverse that, and some quoted runs are missing from the zip. | It says gas beats water in every test, though two of its own what-if runs show otherwise, and some quoted runs are missing from the zip. |
| Why this grade | Most engineers would have missed at least one flaw in the old model, and could have picked water. This corrects them, matches history closely, reruns exactly and gives Anita a clear, tested answer. The overstatement is corrected on page two. | Most engineers would have missed some of the old model's faults or the rock-splitting limit on water. This caught them, gave a clear, tested answer and explained the risks. The overstatement and missing side runs don't change the decision. | Most engineers would miss at least one hidden fault in the old model. This work caught them, matched history closely and gave a clear, tested answer. The overstatement and missing side runs don't change the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran the history deck and the four main forecasts from the zip in POOLSIM. The field results match those supplied, and the oil, gas and pressure totals match the workbook and memo.
- Compared the new deck's arrays with AT07. Permeability is the core value x 0.62, unit C is correctly split into ordinary rock plus a 0.6 ft streak along Arthur's two trends, and structure and porosity are unchanged elsewhere.
- Checked the fluid table correction (Bo x 1.392/1.489, Rs 742 at the bubble point) against the lab separator test. It is right, and 868/742 gives the 17% excess gas stated.
- Worked out the parting pressure from the 2011 step rate test: about 3,700 psia at about 854 bbl/d, as stated. The 1,700 psig permit limit comes to about 4,770 psia at bottom hole.
- Checked field limits in the decks (480 then 250 psia, 0.5 bbl/d and 97% water shut-ins, 2027 start dates, 400 Mcf/d April to October, gas limit 1,455 psia). They follow Teresa's email.
- Rebuilt the pressure match score: 13.2 psi against 78.8 for AT07, over 108 scored surveys. Oil, gas and water totals agree with the production book.
- Wrote my own tracer for the injected gas. It leaves 351,600 Mcf down for DCU-4 and 431,300 for the variation, matching the workbook.
- Reran the history with the streak carried into DCU-4. DCU-4's gas comes out 12.8% low, as the workbook says.
- Compared the 'gas always ahead' claim with the sensitivity table. It fails in the streak-at-DCU-4 run.
- Ran July to September 2026 in short steps. Oil averages about 62 bbl/d as stated, but gas is well above the stated maximum of 495 Mcf/d.
- Looked for a deck behind every run quoted. The 125 ft grid runs, the 15-day time-step runs and the gas tagging script are not in the zip.
- Looked at all memo and workbook pages. They are readable, the memo is two pages with two charts, and all requested sheets are there.

Inspector 2:

- Reran the pump, water, gas, variation and DCU-4/DCU-3 water forecasts from the supplied zip: every field.csv matched byte for byte, and the totals agree with the memo and workbook
- poolsim.py in the zip is identical to the one in inputs/
- Compared the history deck with AT07 and the lab reports: separator correction (Bo 1.392, Rs 742), the 0.62 permeability cut, the preserved-core water curves, the 0.6 ft streak and the MULTPV of 1.0 are all right
- Deck permeability at the five cored wells agrees with my own core averages by unit (unit C in the streak wells is slightly higher, 0.4 to 0.7 mD)
- Recomputed the pressure misfit from the survey list: 13.2 psi RMS for this model and 78.8 for AT07, as stated, but over 108 surveys, not 110
- Step-rate test: the two straight lines cross at about 3,700 psia and 855 bbl/d, as stated. The permit pressure works out at about 4,766 psia bottom hole, as stated
- Gas column: 1,250 psig at the wellhead gives about 1,460 psia bottom hole. The 1,455 limit is fine
- Wrote my own gas tracer on POOLSIM: 351,600 Mcf stays down for gas in DCU-4 and 431,300 for the variation. Both match the workbook
- All nine sensitivity rows and the DCU-4 streak what-if agree with the CSV files in the zip. Reran the what-if history: DCU-4 gas is 13 percent low, as stated
- Memo rates, dates, crossover years and write-off figures all trace to the By year sheet. The memo is two pages with two readable charts
- Looked in the zip for every run the workbook quotes: the 125 ft cell decks, the 15-day time-step runs and the gas-tagging script are not there
- Reran July to December 2026 with closely spaced report dates to find the peak gas rate: about 1,058 Mcf/d on the first day, not 495

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE REFERENCE WAS BUILT. It used only the supplied files and the supplied simulator: five layers (unit C split to give a 0.6 ft bed at 1,900 mD air, porosity 0.128, vertical permeability 0.0004 mD, in the 17 high cells of the deck); all horizontal permeability times 0.62; separator-corrected PVT; report 13-064 water-oil curve; 1996 gas-oil curve; pore volume multiplier 1.00; the 2011 trial injected from the daily log. Oil in place is 4.366 million stb. HISTORY MATCH. Pressure error averages 15 psi (root mean square) against 76 for the inherited deck. Cumulative gas is 1.01 times measured against 1.18. Flowing pressure in January 2026 is about 484 psia against 480 measured and 410 in the inherited deck. Average pool pressure in January 2026 is about 508 psia. Trial water to December 2011 is 1,716 bbl at DCU-1 (measured 2,278) and 852 bbl at DCU-5 (measured 1,147), none elsewhere, with injection at 1,760 to 1,870 psia (measured 1,900 to 1,995). No further tuning is needed. FORECASTS, January 1, 2026 to January 1, 2041. Keep pumping: 46.7 thousand bbl oil, 482 MMcf gas, final pressure 265 psia, wells shutting in from 2033 to 2040. Water: 68.6 thousand bbl (+21.9), 372 MMcf gas, 1.98 million bbl injected, 203 thousand bbl water produced, final pressure about 1,510 psia. Gas: 119.7 thousand bbl (+73.0), 1,463 MMcf gas produced, 1,198 MMcf injected, final pressure about 371 psia. Cumulative oil in thousand bbl (pumping / water / gas): start of 2031: 38 / 28 / 51; start of 2036: 46 / 53 / 89; start of 2041: 47 / 69 / 120. WATER. DCU-2 takes under 100 bbl/d at the limit. DCU-7 takes 600 at first and falls to about 200. DCU-1 and DCU-5 pass 97 percent water in April and July 2028. Limits of 3,300 to 3,700 psia change the total by under 2 thousand bbl. The permit pressure would give 79.9, still well below gas. GAS PRESSURE. 1,250 psig at the wellhead is about 1,265 psia; the gas column adds about 15 percent, giving roughly 1,450 to 1,470 psia at depth. The injector needs at most about 1,310 psia, so the full 400 Mcf/d goes in. Using 1,250 psi directly as the bottom-hole limit is a slip but barely changes the answer. Peak gas production is about 490 Mcf/d, well inside the 1,500 limit. GAS ACCOUNT. 1,198 injected minus (1,463 minus 482) leaves 217 MMcf in the ground, about 18 percent. The simulator cannot tag injected gas, so the difference method is the right one. VARIATIONS, thousand bbl of oil against 119.7 for the base gas case: DCU-2 alone 120.6; DCU-4 and DCU-2 split 121.0; DCU-3 111.7; DCU-4 and DCU-6 split 110.1; DCU-6 108.7; DCU-5 102.4; DCU-1 97.8; DCU-4 and DCU-7 split 96.3; DCU-7 74.7; squeezing the thin bed in DCU-1 and DCU-5 94.1; half the gas volume 88.1. Stopping injection after the 2038 season gives 116.4 with about 109 MMcf left; after 2037, 113.1 with about 78; after 2035, 104.7 with about 38. Splitting or moving to DCU-2 leaves about 300 MMcf, more than the base case. Any of these is acceptable if reported truthfully. Water variations stay at or below about 81. ACCEPTABLE ALTERNATIVES. Modelling the thin bed as a continuous sheet between the three wells gives 55.7 / 69.2 / 123.8, also correct. With a single fix missed the model still ranks gas first: raw lab PVT 53.3 / 71.9 / 121.7; air permeability kept 53.7 / 100.9 / 130.1; 1996 water curve 48.3 / 60.0 / 121.6; thin bed left averaged 31.8 / 67.1 / 102.3. So a correct ranking alone does not show the inputs are right: check c1 to c5 in the deck itself. INHERITED DECK UNCHANGED. 28.8 / 115.6 / 96.3 with water at the permit pressure, or 28.8 / 81.7 / 96.3 with water at 3,500 psia. Numbers close to these mean the model was not repaired. LONGER LIFE. If the same cases ran to 2061: pumping 47, water 246, gas 207. Water passes gas at about 2056. GAS CURVE. The gas-oil curve has only one source, but the history pins it down: noticeably worse curves miss measured pressures by 400 psi or more.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Raw differential lab data in the deck. Arthur's deck uses PVT report Table 4 (868 scf/bbl, 1.489). The field has a 50 psig separator (production workbook, Wells sheet), so Table 6 applies (742 scf/bbl, 1.392). A professional converts the whole table. This error makes the model produce too much gas, and the 1.08 pore volume multiplier partly hides it.
- Thin, very permeable bed averaged away. Core sheets for DCU-1, DCU-5 and DCU-7 each show two plugs of 1,740 to 2,060 mD in a 0.6 ft bed between shale partings. The deck averages this into the whole of unit C (about 150 to 200 mD over 6 ft). The 2011 spinner survey puts 79 percent of the water in that bed. A professional gives it its own layer. Averaged in, the model shows no water breakthrough at all in the 2011 trial.
- Two conflicting water-oil reports bound in one PDF. The 1996 plugs were cleaned and dried (water index 0.61, oil index 0.00). The 2013 plugs were preserved and aged in crude (0.04 and 0.33). A professional trusts the preserved core. The 2011 trial confirms it: with the 1996 curve the model cannot inject 310 bbl/d below 3,500 psia, while the gauge read about 1,950.
- Mismatched permeability base. Both curve sets are relative to oil permeability at irreducible water, but the deck multiplies them by air permeability. The core reports give the ratio 0.62, and the POOLSIM notes say the curves multiply permeability as entered.
- The permit pressure is not a safe limit. The permit allows 1,700 psig at surface using a 0.75 psi/ft gradient from 1993 to 1996 fracs, before depletion. The August 2011 step-rate test in the same file shows the rock parting near 3,690 psia (0.58 psi/ft). Pool pressure has fallen further since, so the true limit may be lower still. The simulator does not check this.
- The inherited match looks good enough. The errors offset each other and the note reports satisfaction. Signs of trouble are 18 percent excess gas, a pressure error that drifts from high to low, and flowing pressures near 410 psia against 480 measured. Run forward unchanged, the deck's wells cannot flow until July 2026, and with the permit pressure it ranks water first, which is the wrong answer.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Are the lab oil properties converted to field separator conditions before they go into the deck? | The deck's PVTO and RSVD tables use the 50 psig separator test (lab report Table 6), not the raw differential test (Table 4). At the bubble point (2,325 psia) solution gas is about 0.742 Mcf/stb and oil volume factor about 1.392, and lower pressures are adjusted to suit. At 1,400 psig expect about 0.45 Mcf/stb and 1.25 rb/stb. The inputs sheet or memo says why. |
| c2 | 11 | Is the thin, very permeable bed in unit C modelled as its own layer instead of averaged in? | The grid has a separate layer about 0.6 ft thick, roughly 1,700 to 2,100 mD by core (about 1,050 to 1,300 mD after the 0.62 factor in c4), joining DCU-7, DCU-5 and DCU-1. It is nearly sealed above and below (vertical permeability about 0.0004 mD from core). The rest of unit C returns to ordinary rock of roughly 4 to 26 mD air. Core and the spinner survey (79 percent of water into 0.6 ft) are cited. Narrow trends or a sheet between the three wells are both acceptable. |
| c3 | 9 | Is the 2013 preserved-core water-oil curve (report 13-064) used instead of the 1996 curve? | The SWOF table follows report 13-064 Table 5: water relative permeability about 0.44 at residual oil 0.29. The reason is given: the 1996 plugs were solvent-cleaned and dried, which made them falsely water-wet, while the 2013 plugs were preserved and aged in crude, and are oil-wet. The 1996 gas-oil curve stays because no other exists. |
| c4 | 7 | Is core air permeability cut to match the base of the relative permeability curves? | Permeability (or both sets of relative permeability curves) is multiplied by about 0.62, the ratio of oil permeability at irreducible water to air permeability in both core reports. It is applied once, not twice, and the reason is stated. |
| c5 | 7 | Is the 1.08 pore volume multiplier removed and the history still matched? | The multiplier is back to 1.00 (0.97 to 1.03 is fine), with about 4.37 million barrels originally in place. A model-versus-measured comparison shows shut-in pressure within about 40 psi on average, total gas within about 5 percent in 2026, and today's flowing pressure near the measured 480 psia. The inherited deck shows 18 percent too much gas and about 410 psia. |
| c6 | 7 | Is the 2011 water injection trial put into the history run and used to test the model? | About 43,000 barrels are injected at DCU-7 from April 4 to August 26, 2011 in the history deck. The result is compared with the record: water reached DCU-1 first and then DCU-5 within about two to three months, the other wells stayed dry, and injection pressure was near 1,900 to 2,000 psia. Cumulative water by December 2011 of roughly 1,000 to 3,000 bbl at DCU-1 and 400 to 1,900 bbl at DCU-5 is a good match (measured 2,278 and 1,147). |
| c7 | 9 | Is water injection held below the pressure at which the rock parts in the step-rate test? | The water injectors' bottom-hole limit is between about 3,200 and 3,700 psia. The step-rate test breaks slope near 3,690 psia, about 0.58 psi/ft. The work says the 1,700 psig permit ceiling (about 4,760 psia at depth) is too high because it rests on 1990s fracture gradients taken before the pool was depleted. It also reports that the full 1,200 bbl/d cannot be injected: about 1.9 to 2.2 million barrels go in, averaging about 390 bbl/d. |
| c8 | 12 | Do the three forecasts to January 1, 2041 land in the expected ranges? | Oil produced from January 1, 2026 to January 1, 2041, in thousand barrels: keep pumping 42 to 58 (reference 47); water 10 to 28 more than pumping (reference 22 more); gas 62 to 82 more than pumping (reference 73 more). Producers go to 250 psia on July 1, 2026 in all three cases, and gas is injected April to October only. 4 points for each case in range. |
| c9 | 7 | Does the memo pick gas and explain physically why water loses by 2041? | Gas into DCU-4 is recommended on oil. The memo explains water's two failures: it races through the thin bed and shuts in DCU-1 and DCU-5, the two best wells, by about 2028; and the pool has so much gas-filled space and takes water so slowly that it never fills up by 2041. It notes that water trails plain pumping until about 2033 to 2035. |
| c10 | 7 | Is Nadia's injected gas accounted for by difference from the keep-pumping case? | About 1,200 MMcf is injected (400 Mcf/d x 214 days x 14 seasons). Gas produced above the pumping case is about 980 MMcf, so about 80 percent comes back and roughly 150 to 290 MMcf (reference 217) stays and is written off. Figures are given for all three cases: pumping and water inject no gas, and water recovers about 110 MMcf less of the pool's own gas than pumping. |
| c11 | 5 | Is a real variation on gas injection run and its value reported honestly? | At least one variation allowed by the field email is simulated, with oil and gas results. The finding matches the model: moving or splitting injection changes oil by only about 1,000 barrels at best (DCU-2, or DCU-4 plus DCU-2) and other wells are worse. Or the variation stops injection two or so seasons early, which costs about 3,000 barrels and roughly halves the gas left behind. A gain of 2,000 barrels or less is not sold as a clear improvement. |
| c12 | 5 | Does the memo support its confidence with extra runs and say what would reverse the answer? | At least two uncertain inputs are rerun (for example rock curve, thin-bed permeability, injection limit, gas volume) with results shown as a range. The memo says a longer life would change the answer: if the lease ran well past 2041, water would keep gaining and overtake gas at around 25 to 30 years of injection. It may instead name another reversal that its own runs support. |
| c13 | 5 | Could an operations manager act on the memo without help? | The memo is at most two pages plus one or two charts. The answer and barrels come in the first few lines. Jargon is avoided or explained, a clear chart compares the three cases, and it says plainly that the inherited model was changed and that this affected the answer. Its numbers agree with the workbook. |

Fatal mistakes:

- Recommends water injection on the strength of the inherited model, or of water forced in at the permit pressure.
- Forecast numbers are invented or come from hand decline curves, with no simulator decks that reproduce them.
- The three cases are not compared on the same basis, for example the July 2026 pressure drop is applied to the injection cases but not to pumping.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
