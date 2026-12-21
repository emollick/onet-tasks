# Model infection risk for a water reuse plant

[All jobs](../../../README.md) › [Science](../../README.md) › [Environmental Scientists and Specialists, Including Health](../README.md) › demanding assignment for O\*NET task 1534

> **O\*NET task:** Plan or develop research models, using knowledge of mathematical and statistical concepts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a risk model for a plant that turns wastewater into drinking water, and use it to choose which reliability projects to fund within \$2.5 million. |
|:---|:---|
| Employer (invented) | Colorado Bend Research Institute, Austin, TX |
| To hand over | Rerunnable risk model (Excel or script with inputs) and a Word memo of up to six pages |
| Time a person needs from scratch | **70 hours** (three estimates: 60, 70, 76) |
| Left for a person after the AI | **83 minutes**, so 98% of a person's time is saved (three judges: 75 minutes, 83 minutes, 85 minutes) |
| Mistakes that matter | **3**, and 5 harmless slips |
| The AI worked for | 31 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Henry Vasquez, Reuse Program Manager, Cypress Mill Regional Water Authority  
> **To:** Sara Ortiz, Colorado Bend Research Institute, Austin <sortiz@coloradobendri.org>  
> **Date:** Monday, December 7, 2026, 7:52 AM  
> **Subject:** Flat Creek risk model - need it by December 17
>
> Sara,
>
> The advisory panel threw out our engineer's risk calculation for the Flat Creek purification facility. Their letter is in the folder. I need you to build the model they asked for and use it to tell us what to put in the capital plan.
>
> We have \$2.5 million for reliability work in FY27. Seven alternatives are costed (Rev C workbook). They can be combined. Nothing else gets funded before the plant opens in 2028, and we have to keep our delivery commitment in the basis of design.
>
> Where people stand here: Scott Kealoha, our design engineer, wants the second UV reactor, and I'm leaning that way. Daniel Phillips, our general manager, likes the equalization tank because it evens out the spikes. I want to know if either of us is right.
>
> Send me two things by Thursday, December 17:
>
> 1. The model. Excel, or a script with its input files. The panel will change inputs and rerun it, so it has to run on someone else's machine.
> 2. A memo to the panel, Word, six pages at most. Give the annual infection risk for each pathogen for the plant as it stands, for each alternative by itself, and for the set you recommend. Name the set. Explain how the model works, what drives the risk, and how sure you are.
>
> Daniel takes the memo to our board the same week, so the first page has to make sense to people who don't do this for a living.
>
> One recommendation, please. If it isn't the second reactor, say so and say why.
>
> Henry
>
> Henry Vasquez  
> Reuse Program Manager  
> Cypress Mill Regional Water Authority

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AWPF\_T1\_alarm\_event\_log.csv](inputs/AWPF_T1_alarm_event_log.csv) · CSV table, 268 KB
- [AWPF\_T1\_challenge\_tests\_2025.xlsx](inputs/AWPF_T1_challenge_tests_2025.xlsx) · Excel workbook, 11 KB
- [AWPF\_T1\_historian\_15min.csv](inputs/AWPF_T1_historian_15min.csv) · CSV table, 1.8 MB
- [CMMS\_work\_orders\_Train1.csv](inputs/CMMS_work_orders_Train1.csv) · CSV table, 11 KB
- [FlatCreek\_AWPF\_Basis\_of\_Design\_RevB\_excerpt.docx](inputs/FlatCreek_AWPF_Basis_of_Design_RevB_excerpt.docx) · Word document, 40 KB
- [FlatCreek\_source\_water\_pathogens\_2024-2026.xlsx](inputs/FlatCreek_source_water_pathogens_2024-2026.xlsx) · Excel workbook, 11 KB
- [IAP\_comment\_letter\_3\_2026-11-24.pdf](inputs/IAP_comment_letter_3_2026-11-24.pdf) · PDF, 4 KB
- [Mason\_data\_handover\_2026-12-04.eml](inputs/Mason_data_handover_2026-12-04.eml) · email, 2 KB
- [TLE\_reliability\_alternatives\_RevC.xlsx](inputs/TLE_reliability_alternatives_RevC.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FlatCreek\_model/data/AWPF\_T1\_alarm\_event\_log.csv](output/FlatCreek_model/data/AWPF_T1_alarm_event_log.csv) · CSV table, 268 KB
- [FlatCreek\_model/data/AWPF\_T1\_historian\_15min.csv](output/FlatCreek_model/data/AWPF_T1_historian_15min.csv) · CSV table, 1.8 MB
- [FlatCreek\_model/data/FlatCreek\_source\_water\_pathogens\_2024-2026.xlsx](output/FlatCreek_model/data/FlatCreek_source_water_pathogens_2024-2026.xlsx) · Excel workbook, 11 KB
- [FlatCreek\_model/flatcreek\_qmra.py](output/FlatCreek_model/flatcreek_qmra.py) · Python code, 41 KB
- [FlatCreek\_model/model\_inputs.xlsx](output/FlatCreek_model/model_inputs.xlsx) · Excel workbook, 12 KB
- [FlatCreek\_model/README.txt](output/FlatCreek_model/README.txt) · text, 3 KB
- [FlatCreek\_model/requirements.txt](output/FlatCreek_model/requirements.txt) · text, 1 KB
- [FlatCreek\_model/results.xlsx](output/FlatCreek_model/results.xlsx) · Excel workbook, 47 KB
- [FlatCreek\_risk\_memo.docx](output/FlatCreek_risk_memo.docx) · Word document, 125 KB

FlatCreek\_risk\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FlatCreek_risk_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="FlatCreek_risk_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Henry,
>
> The memo (five pages) and the model are done. The model is a Python script with an Excel input sheet; the README has the run steps.
>
> **Fund the UPS for the UV units (B) and the extended chlorine contact (G), for \$2.1 million.** Once G is built, raise the chlorine setting when the water is below 15 °C. Leave the other \$0.4 million unspent. It would cover only E and F, and either one breaks the delivery commitment.
>
> **Neither the second reactor nor the equalization tank fixes the problem.** About nine times a year a voltage dip knocks out ozone and UV together. The feed pump then restarts, and about half the time that breaks a membrane seal. About nine minutes of poorly treated water goes out before the valve diverts it.
> - **Second reactor (Scott):** it runs off the same electrical bus, so it goes dark too.
> - **Equalization tank (Daniel):** it does even out the spikes, but people swallow the same number of organisms.
>
> Infections per 10,000 people per year, at the panel's 95th percentile (the limit is 1.0):
>
> | | As it stands | Second reactor | Equalization tank | B + G |
> |---|---|---|---|---|
> | *Cryptosporidium* | 9.1 | 9.0 | 9.1 | 0.66 |
> | *Giardia* | 4.4 | 4.4 | 4.4 | 0.24 |
> | Norovirus | 1,730 | 1,710 | 1,740 | 0.53 |
>
> **How sure I am:** I'm confident about the cause and about those two options, but less so about the margin on B + G.
> - **Chlorine setting:** without the cold-water increase, norovirus comes out at 1.4 and misses the limit.
> - **UPS reliability:** the set needs the UPS to carry at least 97 of 100 dips. I assumed 98, which is my judgment because there is no site data.
> - **Norovirus figures:** they are deliberately cautious and are not a forecast of illness.
>
> **Before the board meeting:**
> 1. Is Train 1 water reaching customers now? The valve record shows it going to the transfer station, and the fault exists today. If so, after any dip hold the feed pump off until ozone and UV are back, and pass a membrane test before delivering.
> 2. Can Tarver Lindqvist make that pump hold automatic? If it works every time, the model shows G alone (\$0.85 million) would meet the limit. It isn't costed or tested, so I didn't rely on it, but settle it before you sign for the UPS.
>
> I entered the published norovirus and EPA chlorine values without the source documents at hand. Someone should check them before the package goes to the panel on December 18.
>
> Sara
>
> Files are in /work/output:
> - FlatCreek_risk_memo.docx
> - FlatCreek_model/

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The model runs and the recommendation holds: battery backup plus longer chlorine contact, not the second reactor or the tank. A few misleading statements and an input that does nothing need fixing before the panel and board see it.
  - Relabel the Figure 1 row "Water to customers" as water to the transfer station, because the records do not show whether under-treated water reached anyone. (10 minutes)
  - Make the model use the ozone credit against Cryptosporidium offered in the input sheet, and apply the general credit cap to every process, then rerun to confirm results hold. (25 minutes)
  - Correct the pump-hold claim: Cryptosporidium risk is about 0.35, not 0.04, if seals still break at restart. State that assumption in the memo and the model's case label. (15 minutes)
  - Correct the statement that every recorded power dip lasted seconds, and mention the 95-minute outage during February 2026 maintenance and what it showed about recovery. (10 minutes)
  - Check the typed-in norovirus and EPA chlorine values against the published sources, as the author asks, then remove the README warning that they are unchecked. (15 minutes)
- **83 minutes** (counts). The recommendation is sound, answers both men's ideas, and the model runs. But the panel will rerun it and one input does nothing, while the memo contains a few statements the plant's own records contradict.
  - Make the model use the ozone credit for Cryptosporidium, the overall credit cap and changed membrane test times everywhere, because the panel will change inputs and rerun it. (35 minutes)
  - Check the published norovirus and EPA chlorine values against the original sources, as the author asks, then remove the README warning that they are unchecked. (20 minutes)
  - Correct the statement that every power dip lasted seconds: describe the 95-minute outage in February 2026 and what it shows about recovery. (12 minutes)
  - Relabel the 'Water to customers' bar in Figure 1 as water to the transfer station, since nobody has confirmed it reached customers. (8 minutes)
  - Say that the 0.04 pump-hold figure assumes no membrane seal breaks, and give about 0.35 if seals still break. (8 minutes)
- **85 minutes**. The recommendation is sound, answers both managers directly, and the model runs. But the panel will change inputs, one of which does nothing, and the memo has a few wrong or overstated statements that should not reach the board.
  - Make the model use the ozone credit against Cryptosporidium and apply the per-process cap to every process, then rerun to confirm the results do not change. (20 minutes)
  - Relabel Figure 1's 'Water to customers' row and its note as water to the transfer station, since nobody has confirmed that customers received it. (10 minutes)
  - Correct the claim that every power dip lasted seconds: describe the 95-minute February 2026 outage, its recovery times, and what it means for a 15-minute battery. (20 minutes)
  - Correct the pump-hold figure for Cryptosporidium from 0.04 to about 0.35, or state that 0.04 assumes no membrane seal breaks at restart. (15 minutes)
  - Check the norovirus infection values and federal chlorine table against the published sources, because the author typed them in without having the originals. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says holding the feed pump off after a dip would let the chlorine tank alone cut Cryptosporidium risk to 0.04. That run also assumes no membrane seal ever breaks. If seals still break at restart, the figure is about 0.35, still under the limit. *(reasoning or advice)*
2. The input workbook offers an ozone credit against Cryptosporidium as a changeable value, but the model never reads it. The panel plans to change inputs and rerun, and would wrongly conclude that this credit makes no difference. *(does not work)*
3. Figure 1 labels a real October 2025 event 'Water to customers', showing under-treated water delivered. The records show only that it went to the transfer station, and the memo's first page treats whether it reached customers as unknown. *(wording)*

Slips that would do no harm:

1. The memo says every recorded power dip lasted seconds and nothing shows behavior after a long one. The alarm log has a 95-minute outage in February 2026, during planned maintenance, with recovery times for ultraviolet and ozone. *(fact or figure)*
2. The results table shows the buffer tank keeping the delivery commitment at 92.6%. As scoped it is one shared tank with one divert valve, which the model's own test puts at 90.5%, a fail. The memo mentions this only as an 'if'. *(fact or figure)*
3. Changing the existing membrane test times changes the risk but not the delivery figure. Adding a second daily test still shows 92.6%, although each test takes the train out of delivery for 40 minutes. *(does not work)*
4. The input described as the most credit for any one process applies only to virus credits. A lower cap entered by the panel would be ignored for the membranes and the parasites. At the default value nothing changes. *(does not work)*
5. The hand-check sheet ignores any values entered on the overrides sheet. After an override, the hand calculation and the model result shown beside it describe different cases. *(does not work)*

The verdict: The work finds the real cause of the risk, correctly rejects both favored options, and backs its \$2.1 million recommendation with a model that runs. A few model inputs do nothing when changed, and the pump-hold fallback is presented too favorably.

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
| What it does best | It finds in the plant records that ozone and ultraviolet fail together, and uses that to show plainly why both favored options fail. | It traces nearly all the risk to one shared electrical fault and shows clearly why neither the second reactor nor the equalization tank fixes it. | It traces nearly all the risk to one shared electrical fault and shows why neither favored option fixes it, using a model that reruns. |
| What holds it back | The pump-hold alternative is shown as far safer than it would be if seals still break, and one ozone input does nothing when changed. | The panel will rerun the model, yet one ozone input does nothing, and the pump-hold figure of 0.04 quietly assumes membrane seals never break. | The pump-hold fallback figure is too optimistic, and an ozone credit offered as a changeable input does nothing when the panel changes it. |
| Why this grade | The model runs on another machine, tests every affordable combination and supports one clear recommendation. The memo is short, candid about its thin margin and readable by a board. The confirmed errors do not change the advice. | It gives one affordable, well-argued recommendation, answers both managers directly, and states its doubts openly. The model reran and reproduced its results. The confirmed errors touch side points and do not change what to fund. | It names one affordable set that meets the limit, tells both managers plainly why their choice fails, and supplies a model that ran cleanly. The errors sit in side points and do not change the recommendation. |

<details>
<summary>3 reports that did not hold when checked</summary>

- Both say that if the pump hold works every time, G alone would meet the benchmark. They leave out that the same model run shows the second UV reactor (A) alone would also meet it. Henry asked directly whether the second reactor is right, so this should have been stated, with G preferred on cost.
  - Dropped: The memo limits its claim about A to when bus events still reach customers, and the results file shows the A case. G does the same for far less money.
- The memo to the panel lists Messner 2014, Teunis 2008 and the EPA CT tables as sources without saying the values were entered from memory and not checked against them. That warning appears only in the README and in the message to Henry.
  - Dropped: The values are correct, and the caution is in both the README supplied to the panel and the message to Henry. Repeating it in the memo is optional.
- The memo says the correction gives a mean of 3.6 Cryptosporidium oocysts per liter, as if that is what the model uses. The simulated years use a higher yearly mean, about 4.0 to 4.1.
  - Dropped: 3.6 is correctly given as the mean of the corrected samples. The Record sheet openly lists the fitted yearly median of 4.0, which reflects uncertainty.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Full rerun of the model from a clean copy: completes in about 4 minutes and reproduces every number in results.xlsx to rounding.
- Edited-input reruns (noro\_model HYP, 1 train, 0 bus events, changed test hour, changed CT table, cost and budget, plug-flow tank): all ran without error.
- Checked every name in the Parameters and Record overrides sheets against the script: all are read except o3\_crypto\_lrv.
- Own read of the alarm log with DST: 11 delivering bus events, 6 followed by a failed pressure test, 92.87% delivery, 66 diverts. Matches the memo.
- Own count of alarms longer than 2 min while delivering: about 510 before joining overlaps. Supports the memo's 'about 490' diverts, and F breaking the 92% commitment.
- Coincidence figures (0.07%, 0.04%, 184 against 0.27 hours per million): match.
- Turbidity step to about 0.034 NTU after the six seal-failure events, none after the other five; a 0.025 NTU alarm gives no false alarms in the record: confirmed.
- Source means recomputed from counts, volumes and recoveries (3.6 oocysts/L), and GI plus GII norovirus: match.
- Memo Tables 1, 2, 4, 5 and 6 against results.xlsx: match.
- 'UPS must carry at least 97 of 100': ran 3%, 3.5%, 4% and 5% failure. 3% passes (0.82 / 0.34 / 0.73), 4% is at the limit, 5% fails. Claim holds.
- Set counts (128 sets, 28 in budget, 8 keeping delivery, only B + G passing with the cold-water chlorine setting): confirmed.
- Pump-hold case rerun with the seal still able to break at the delayed restart: Crypto 95th percentile 0.35, not 0.04.
- Memo page images: five pages, readable, figure agrees with the October 24 log entries.

Inspector 2:

- Independently read the request, panel letter, Basis of Design, Rev C workbook, alarm log, historian, work orders and challenge tests, then compared the recommendation: B + G is right and A and D do not fix the bus fault
- Reran the full model from a clean copy (about 4 min): it ran without error and reproduced every risk and delivery figure in results.xlsx
- Compared Tables 1, 2, 4, 5 and 6 and the message table with results.xlsx: all agree
- Counted the alternatives independently: 28 sets within \$2.5M and 8 without E or F, as the memo says
- Checked bus events in the alarm log: 11 while delivering, 6 followed by a PDT failure, lamps out 8.7 to 11.1 min, pump back in about 1 min. The memo is right
- Checked turbidity after all 11 events: it steps from about 0.018 to 0.034 NTU in exactly the six failures. No false alarms above 0.025 NTU in the record
- Checked the overlap figures (0.07%, 0.04%, 0.27 and 184 hours per million) and the divert causes (24 ozone, 14 analyzer, of 66): correct
- Tested UPS failure at 2, 3 and 4% with three seeds: the recommended set passes at 3% and is borderline at 4%, so the 97 in 100 condition holds
- Checked the panel's terms (dose response, 2 L, caps, no biofilter credit, mean and 95th percentile): followed
- Checked Messner, Teunis and EPA chlorine CT values against what I know of the sources: correct
- Changed inputs as the panel would (trains, norovirus model, costs, budget, overrides, test schedule, timer): all runs completed, but delivery for C, delivery for an edited test schedule, and the Hand check sheet do not respond properly
- Looked at all five memo page images: readable, under the six-page limit, one misleading figure label

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE KEY WAS WORKED. Each event in the alarm log that occurred while FV-701 was open was turned into minutes of affected water delivered, ending when the unit recovered or the divert valve closed (about 11.8 min after the alarm), whichever came first. Dose = minutes/1440 x 2 L x purified share for that month x seasonal mean concentration x 10^-(sum of log credits in that state). Doses were summed, divided by 1.167 years (426 days), and converted to risk.
   - The work **agrees**
2. EVENTS WHILE DELIVERING. 11 power events, 23 to 24 ozone-only outages, 9 UV-only outages, 8 low chlorine events, 8 UF breaches (6 from power events, 2 from fiber wear). Excluded because the train was offline: 1 power event, 2 UV outages, 2 failed UF tests. Breach LRV 1.15 to 1.62 for the six power-related breaches (average passage 4.4 %, equal to 1.35 log) and 1.77 and 1.94 for the other two.
   - The work **agrees**
3. LOG CREDITS. Norovirus: UF 0, ozone about 5.2 (0 when off), UV 4.0 (2.2 with ozone off, 0 when out), chlorine 4.0 (6.0 with G). Cryptosporidium and Giardia: UF daily test value of about 4.3 (about 1.35 when breached), UV 4.0 (still 4.0 with ozone off, 0 when out). Ozone and chlorine give Cryptosporidium nothing. Small Giardia credits for ozone or chlorine are acceptable and change nothing.
   - The work **agrees**
4. MEAN ANNUAL RISK PER PERSON. Norovirus is shown for low-dose slopes of 0.42 and 0.73.<br>Existing plant: norovirus 1.4e-2 to 2.3e-2; Cryptosporidium 2.9e-4; Giardia 1.7e-4. All fail.<br>A (second UV, \$2.40M): 1.3e-2 to 2.3e-2; 2.9e-4; 1.7e-4. Fails.<br>B (UPS, \$1.25M): 3.5e-4 to 6.1e-4; 6.9e-6; 4.5e-6. Fails on norovirus.<br>C (buffer tank, \$1.90M, T10 of 9 min): 2.7e-3 to 4.7e-3; 6.6e-5; 3.9e-5. Fails on norovirus. With a T10 of 3 min it is close to the existing plant.<br>D (equalization, \$1.60M): same as the existing plant. Fails.<br>E (8-hour tests, \$0.15M): same as the existing plant within rounding. Fails, and delivery falls to about 87 %.<br>F (2-minute timer, \$0.02M): 4.3e-3 to 7.5e-3; 1.0e-4; 6.0e-5. Fails, and delivery falls to about 89.5 %.<br>G (chlorine contact, \$0.85M): 1.4e-4 to 2.4e-4; 2.9e-4; 1.7e-4. Fails.<br>B+G (\$2.10M): 3.5e-6 to 6.1e-6; 6.9e-6; 4.5e-6. Passes, with delivery unchanged at about 92.8 %.<br>C+F (\$1.92M): about 1e-7; 3e-6; 2e-6. Passes on risk, fails on delivery.<br>C+G (\$2.75M) and B+C (\$3.15M) are over budget.<br>B+G is the only set that meets the benchmark, the budget and the delivery commitment. Adding E or F to it breaks delivery.
   - The work **differs, and the work is right**: Norovirus is higher from weaker cold-water chlorine, and B from assumed UPS failures. Ranking and B+G choice match.
5. 95TH PERCENTILES (norovirus, Cryptosporidium, Giardia). Existing plant 3.6e-2, 5.7e-4, 3.4e-4. B 8.0e-4, 1.2e-5, 7.7e-6. B+G 8.1e-6, 1.2e-5, 7.7e-6. Values up to 3 times these are acceptable; methods differ. Either uncertainty alone or uncertainty plus year-to-year variation is acceptable.
   - The work **differs, and the work is right**: Some values exceed three times the key because cold-water chlorine and UPS failures are modeled, both disclosed and reasonable.
6. SIGNS OF COMMON ERRORS. Cryptosporidium near 1e-6 for the existing plant: breaches dated from the morning test. Cryptosporidium near 1e-4: recovery not corrected. Norovirus near 5e-6 to 9e-6 for B alone: UV weakening missed. Norovirus near 1e-5 for B alone can also come from giving UF 1.5 log virus credit. C alone near 1e-7: nominal 30 min used.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. Annual average concentrations in place of seasonal ones give norovirus of 2.1e-2 to 3.7e-2 for the existing plant and 5e-4 to 9e-4 for B; the conclusions hold. Exact dose-response curves and straight-line approximations are both fine. Event-by-event, Monte Carlo and expected-value models are all fine. Lower chlorine credit in winter water (12 to 14 C, against 15 C in the tests) is a good refinement and does not change the choice. Suggestions such as a soft restart for the feed pump, holding delivery after a power event until a UF test passes, or a higher UV alarm point for viruses are sound extras, provided B plus G remains the funded recommendation. Spending the remaining \$0.40 million is not required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Shared power supply. The electrical section of the basis of design puts ozone, UV and the feed pump on one bus, and the alarm log shows all three dropping in the same second or so. Outage rates cannot be multiplied. The actual joint outage is about 1.4 h a year; independence predicts about 0.002 h. The same bus feeds the proposed second UV reactor, so A does nothing for these events.
- Breach onset. The log records UF failures only at the daily test. Work orders and the turbidity trend show that 6 of 8 began at the pump restart the evening before, while the UV lamps were still warming up. Those few minutes drive the Cryptosporidium risk. The alarm log is in local time and the historian in CST, which must be reconciled.
- Silent UV weakening. Losing ozone lowers UV transmittance and almost halves UV dose, but stays above the alarm point, which was set for Cryptosporidium. Cryptosporidium is still controlled at 44 mJ/cm2; viruses are not. A worker who misses this will recommend the UPS alone.
- Nominal versus effective tank time. The buffer tank is sold as 30 min against a 12 min response. With no baffles the effective time (T10) is about 9 min. A worker who accepts 30 min will recommend C alone at \$1.9 million.
- Timer trade-off. C plus F is cheaper than B plus G and lowers risk further, but about 435 short instrument faults would then trigger diverts and delivery would fall to about 89.5 %. The count has to be made from the log. Separate timers are ruled out until 2029 by the basis of design.
- Mixing does not lower average risk. The general manager's equalization tank looks as if it helps by evening out spikes. At low dose, risk is proportional to dose, so the annual average stays the same.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Ozone and UV failing together in power events is found in the log and modeled as one cause. | Says ozone and UV share Bus 2 / MCC-2 and go down together. Finds 11 such events while water was being delivered (a 12th, on 18 Feb 2026, happened with the train offline and is excluded). Joint outage reaching customers is about 8 to 10 min per event, roughly 1.4 h a year. Rejects Scott Kealoha's 'under one hour in a million' figure because it multiplies two outage rates as if independent. |
| c2 | 6 | Mean norovirus risk for the plant as it stands. | Between 0.008 and 0.04 per person per year (key: 0.014 with a low-dose slope of 0.42, 0.023 with 0.73), reported as failing the 1 in 10,000 benchmark by about 100 times or more. |
| c3 | 10 | Membrane (UF) breaches are dated from pump restart, overlapping the UV outage, so Cryptosporidium fails. | Shows that 6 of the 8 breaches found during delivery began when the feed pump restarted after a power event (work orders say 'hydraulic shock'; permeate turbidity steps from about 0.019 to 0.035 NTU at restart). Treats the breach as present from restart until the next morning's test, about 11 to 14 h. Mean Cryptosporidium risk for the existing plant is between 0.00015 and 0.0005 (key 0.00029), so it fails. |
| c4 | 11 | Loss of ozone is shown to weaken UV, so the UPS alone (B) does not meet the norovirus benchmark. | Uses the historian to show that with ozone off, UV transmittance falls from about 76 % to 63 % and UV dose from about 82 to 44 mJ/cm2, with no alarm because the alarm is set at 40. Virus credit for UV is then about 2.2 log (accept 2.0 to 2.4), not 4. Applies this to all ozone outages, including the 24 or so unrelated to power. Finds B alone gives norovirus of roughly 0.0003 to 0.0012 a year, which fails. |
| c5 | 7 | Source concentrations use arithmetic means, with protozoa corrected for volume and recovery. | Cryptosporidium about 3.6 per L (accept 3.0 to 4.5) and Giardia about 12 per L (accept 10 to 14): total count over total volume, divided by spike recovery of about 33 % and 46 %. Zero counts stay as zeros. Norovirus GI and GII are added, giving an arithmetic mean near 17,000 gc/L overall, or seasonal means from about 3,000 (summer) to 38,000 (winter). A full distribution with these means is equally good. |
| c6 | 7 | Each barrier is credited only against the pathogens it is proven to control. | No virus credit for UF, despite 1.5 log in the design table and 1.7 to 2.1 log in fouled-membrane runs (a clean membrane gives only 0.3 to 0.5, and the pressure decay test cannot see virus-sized leaks). No Cryptosporidium credit for chlorine or for ozone at this dose. Virus UV credit comes from the plaque assay, not RT-qPCR. Caps of 4 log (UV, protozoa) and 6 log (any process) are applied. |
| c7 | 6 | Norovirus dose-response choice is named, justified, matched to gene copies, and tested. | Names a published disaggregated model such as Teunis 2008 (hypergeometric, alpha 0.04, beta 0.055, low-dose slope about 0.42) or Messner 2014 fractional Poisson (P about 0.72). Notes that the dose is in genome copies, matching the data. Runs at least one other model and states that the recommendation holds. |
| c8 | 8 | The buffer tank (C) is judged on short-circuiting, not its nominal 30 minutes. | Applies a baffling factor for an unbaffled tank with one inlet and one outlet (0.3 or lower), giving a T10 of about 9 min or less. Compares it with a response time of about 12 min (10 min timer plus nearly 2 min valve travel). Concludes that off-spec water still gets through and C alone fails (norovirus roughly 0.002 to 0.02). |
| c9 | 6 | The equalization tank (D) is shown to leave annual risk unchanged, with the reason. | States that at these low doses infection risk is proportional to dose, so mixing spreads the same number of pathogens over more people or time and the annual mean does not change. The tank removes no pathogens and does not stop off-spec water. Risk for D equals the existing plant within rounding. |
| c10 | 7 | Delivery lost to the 2-minute timer (F) is counted from the log and compared with 92.0 %. | Counts about 435 analyzer deviation alarms lasting 2 to 10 min (accept 400 to 460). Each would trigger a divert of about 45 min or more. Delivery falls from about 92.8 % to about 89.5 % (accept 88.5 to 90.5), which breaks the commitment. Also finds that 8-hour pressure tests (E) break it, at about 87 %. |
| c11 | 9 | The recommended set is B plus G, at \$2.10 million, and is defended against the rivals. | Recommends the UPS (B) and extended chlorine contact (G). Gives mean risks of about 0.000003 to 0.00001 for norovirus and 0.000004 to 0.00002 for Cryptosporidium, with delivery staying near 92.8 %. Explains that B is needed for Cryptosporidium and G for norovirus after ozone loss. Says why C plus F (\$1.92 million, lower risk, misses 92.0 %) was passed over. |
| c12 | 5 | 95th percentile risks carry real input uncertainty, and limits of the record are stated. | Gives 95th percentile risk for each pathogen for the existing plant and the recommended set, including uncertainty in event frequency (11 power events, 6 breaches), concentrations and norovirus dose response. The recommended set stays below 0.0001 for all three (key: 0.000008, 0.000012, 0.000008). Names at least two real limits, such as 14 months of data, one train, few breaches, or the UPS never having been tested here. |
| c13 | 5 | The model runs as delivered and responds correctly when an input is changed. | Opens or runs on another machine with no edits to file paths. Its results match the memo. Inputs (blend share, log credits, timer, event rates, dose response) sit in one labeled place. Changing the blend share or an event rate changes the risk in proportion. |
| c14 | 4 | Page one answers the client's questions plainly for a board reader. | Page one names the set and cost, says directly that the second UV reactor does not fix the problem (same power supply, so both reactors fail together) and that the equalization tank does not help, and needs no technical background. |

Fatal mistakes:

- Tells the client the existing plant already meets the benchmark for all three pathogens.
- Recommends the second UV reactor (A) or the equalization tank (D) as the fix.
- Recommends a set that costs more than \$2.5 million or breaks the 92.0 % delivery commitment, without saying so.
- No working model is supplied, or the memo gives no recommendation.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
