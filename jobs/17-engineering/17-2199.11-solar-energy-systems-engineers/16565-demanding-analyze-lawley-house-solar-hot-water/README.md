# Analyze Lawley House solar hot water performance

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Solar Energy Systems Engineers](../README.md) › demanding assignment for O\*NET task 16565

> **O\*NET task:** Perform thermal, stress, or cost reduction analyses for solar systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what an aging apartment-building solar hot water system really saves, and decide which repair, replacement or retirement options in a vendor's proposal to buy. |
|:---|:---|
| Employer (invented) | Tenean Community Homes, Inc., Dorchester (Boston), MA |
| To hand over | Word memo of up to three pages and supporting Excel workbook |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 38) |
| Left for a person after the AI | **70 minutes**, so 96.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 55 minutes, 70 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Latoya Harris <lharris@teneanhomes.org>  
> **To:** Alexander Perez <aperez@teneanhomes.org>  
> **Date:** Thursday, March 12, 2026, 4:48 PM  
> **Subject:** Lawley House solar hot water: need your analysis for capital committee
>
> Hi Alexander,
>
> Hope the Savin Terrace boiler thing is behind you! OK so, Lawley. Shawmut's proposal for the solar hot water finally came in. They want to replace all 40 collectors for \$148,600, and there's also a menu of smaller items and a price to just shut it down. Walter has to take a yes or no to the capital committee on 3/24, and his question was very Walter: "Is this thing saving us money or not, and what am I signing?"
>
> So I'd like you to do the thermal and cost analysis properly, from our own data, instead of us just taking the vendor's word. What is the system really doing for us today, in MMBtu, therms and dollars? What should we buy from that proposal, line by line, yes or no? And what will we be saving a year once it's done, and is that worth it compared with the other choices, including retiring it?
>
> I need two things by end of day Thursday the 19th:
>
> 1. A memo to Walter, Word, three pages max. He's a finance guy, smart, no patience for jargon. He should be able to sign from page one. A chart or two is fine if it earns the space.
> 2. The Excel workbook behind it, with live formulas where you can. Doris's people will poke at it, and I'd like to be able to change the gas price and see what happens. If you do the heavy number crunching in something else that's fine, just bring the results in and say how you did it.
>
> Everything I have is in the folder: a year of BAS trends, the points list, Shawmut's log and proposal, the old O&M manual, gas account, the balancer's report, the glycol lab thing, etc. Doris's email has the ground rules for the money side, please stick to those. Oh, and the certificates paperwork is in there too, since that income runs through my budget.
>
> If any of this leaves us with something to do on our end, put it at the end of the memo with who and when, or I will lose it.
>
> I'm at the Worcester conference Monday and Tuesday and won't be much use, so just make your best call and write down what you assumed.
>
> Thank you!!  
> Latoya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BM-1\_config\_export.txt](inputs/BM-1_config_export.txt) · text, 1 KB
- [Capital\_plan\_2026-2035\_rev0122.xlsx](inputs/Capital_plan_2026-2035_rev0122.xlsx) · Excel workbook, 7 KB
- [Certificates\_statement\_and\_agreement\_excerpt.pdf](inputs/Certificates_statement_and_agreement_excerpt.pdf) · PDF, 4 KB
- [Glycol\_lab\_report\_MFL-26-02291.pdf](inputs/Glycol_lab_report_MFL-26-02291.pdf) · PDF, 3 KB
- [LH\_BAS\_points\_list.xlsx](inputs/LH_BAS_points_list.xlsx) · Excel workbook, 7 KB
- [LH\_DHW\_gas\_account\_2024-2026.xlsx](inputs/LH_DHW_gas_account_2024-2026.xlsx) · Excel workbook, 8 KB
- [LH\_SDHW\_trend\_15min\_2025-03\_to\_2026-02.csv](inputs/LH_SDHW_trend_15min_2025-03_to_2026-02.csv) · CSV table, 3.2 MB
- [LH\_solar\_OM\_manual\_2011\_excerpt.pdf](inputs/LH_solar_OM_manual_2011_excerpt.pdf) · PDF, 34 KB
- [RE\_numbers\_for\_capital\_committee.eml](inputs/RE_numbers_for_capital_committee.eml) · email, 2 KB
- [ShawmutSolar\_proposal\_P26-0318.pdf](inputs/ShawmutSolar_proposal_P26-0318.pdf) · PDF, 7 KB
- [ShawmutSolar\_service\_log\_2021-2026.xlsx](inputs/ShawmutSolar_service_log_2021-2026.xlsx) · Excel workbook, 13 KB
- [TAB\_report\_DHW\_25-1187.pdf](inputs/TAB_report_DHW_25-1187.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Lawley\_solar\_analysis.xlsx](output/Lawley_solar_analysis.xlsx) · Excel workbook, 111 KB
- [Lawley\_solar\_memo.docx](output/Lawley_solar_memo.docx) · Word document, 126 KB

Lawley\_solar\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Lawley_solar_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Lawley_solar_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Latoya,
>
> I've finished the memo to Walter (three pages, signature line on page one) and the Excel workbook behind it. To test a gas price, change cell B5 on the Inputs sheet.
>
> **Is it saving us money?** No, it costs us about \$835 a year more than it saves. The collectors are fine; the faults are in the valves and piping around them.
>
> | Per year | Shawmut says, today | Our data, today | After repair |
> |---|---|---|---|
> | Useful heat (MMBtu) | 269 | 104 | 373 |
> | Gas saved (therms) | 3,278 | 1,290 | 4,610 |
> | Gas saved (\$) | not stated | \$1,930 | \$7,690 |
> | Net after service and pump power | – | –\$835 | +\$4,805 |
>
> **What to buy:**
> - **Yes:** 2A, 2B, 2C, 2F, 2H and one mobilization charge, for **\$20,655**. That is under Walter's \$25,000 limit.
> - **No:** the \$148,600 replacement, 2D, 2E and 2G, and both retirement options.
>
> **Is it worth it?** The roof work takes the collectors down in June 2032, so I counted six years. In today's dollars:
> - **Repair:** about \$7,900 ahead
> - **Leave as is:** \$4,100 behind
> - **Retire in place:** \$5,900 behind
> - **New collectors:** about \$145,000 behind
>
> **What needs you soon:**
> 1. **Certificates.** We have been over-reporting to Baystate: 153 issued since April 2024, about 70 earned by my estimate. The agreement gives 30 days from learning of it to notify them in writing, so send the notice by April 17. Do not submit the meter reading in the April 1–15 window. Plan on no certificate income until about summer 2027.
> 2. **Shawmut.** Prices hold only through April 6. Two of the faults came from their own service calls, so ask for credit on 2B and 2C (\$7,730). I did not count on getting it.
>
> **Where I made a call:**
> - The "today" figure is good to about ±25 MMBtu, and we lose money even at the high end.
> - "After repair" is a computer model, checked against last year's data. It was run outside Excel and pasted in, and the Notes sheet explains how. The repair still beats retiring if we get only about 70% of the modeled heat.
> - The certificate corrections before March 2025 are estimates until the older meter history is pulled. The 35 over-issued before April 2024 is my placeholder.
> - Pump power after the repair (0.70 kW) is also assumed.
>
> I put the memo in Alexander's name and dated it March 19. The action list with names and dates is at the end of the memo; the dates without a fixed deadline are my suggestions.
>
> Files are in output/:
> - Lawley_solar_memo.docx
> - Lawley_solar_analysis.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The memo answers Walter's question, prices the order correctly and gives him a sound decision to sign. The faults sit in side switches and wording; none changes what to buy, its cost or who approves it.
- **Nothing** (the middle answer). The main heat figure matches the raw data, the gas price cell works, and the recommended order is right and under the limit. The faults sit in side features and wording, and none changes what Walter signs.
- **Nothing**. The memo answers Walter's question, the recommended order is priced correctly, and the gas price test works. The confirmed faults are side wording and Yes/No cells not offered as inputs; none changes what he signs.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **55 minutes**
  - Charge 2D's full \$10,900 when chosen without 2C, make heat, savings, certificates and value follow the chosen repairs, flag combinations never modelled, then test the switches. (45 minutes)
  - Reword the memo sentence and the matching workbook notes on the Today, Heat losses and Notes sheets to call it a consistency check sharing the same sensor readings. (10 minutes)
- **70 minutes** (counts)
  - Charge 2D at its full \$10,900, make savings, pump power and certificates follow the repairs chosen, flag combinations never modelled, then test each switch. (60 minutes)
  - Reword the memo sentence and the matching workbook notes to call the loss tally a consistency check using the same sensors, leaving the gas bills as the outside check. (10 minutes)
- **1 hour 30 minutes**
  - Charge 2D at full price, make the switches select the matching modeled savings, pump use and certificates throughout, flag combinations never modeled, then test each switch. (75 minutes)
  - Reword the memo sentence and the matching workbook notes to call the loss tally a consistency check using the same sensors, leaving the gas bills as the outside check. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook's Yes/No switches give false results. Swapping item 2C for 2D shows a \$19,055 order within Walter's limit; it really costs \$25,305 and needs lender consent. Turning off a repair also raises the project's value, because the savings never drop. *(does not work)*
2. The memo says adding up the losses confirms the 104 figure 'separately', and the workbook calls it independent. Both use the same temperature and flow readings, so a sensor error shifts both together. It is only a consistency check. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says the new check valve adds about \$460 a year, without saying this is the top of the modelled range. At the low end it would not repay its \$1,480 price. The workbook also misstates that range as 8 to 21; its table shows 9 to 21. *(fact or figure)*

The verdict: The memo answers the finance director clearly and correctly: the system loses about \$835 a year, and a \$20,655 repair beats replacing or retiring it. However, the workbook's item switches give false totals and approvals, and one supporting check is oversold as independent.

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
| What it does best | It finds the real faults from the owner's own data and turns them into a \$20,655 repair Walter can approve from page one. | It uses the building's own data to find the real piping and valve faults, then turns them into a \$20,655 order Walter can sign from page one. | It finds the real faults in the building's own data and turns them into a \$20,655 order Walter can sign from page one. |
| What holds it back | The workbook's Yes/No switches mislead: swapping 2C for 2D understates the price, and dropping a repair leaves its savings in. | The workbook's Yes/No switches give wrong totals and values when changed, which could mislead the finance staff who will test it. | The workbook's Yes/No switches mislead: swapping 2C for 2D understates the order by \$6,250, and savings never change when a repair is dropped. |
| Why this grade | It answers every question in plain words, disproves the vendor's diagnosis with evidence, and catches the certificate over-reporting. The gas-price control works. The faulty switches and one overstated check do not change the recommendation. | It answers every question, overturns the vendor's diagnosis with evidence, respects the money rules and roof date, and catches the certificate over-reporting. The faulty switches and overstated cross-check do not change the recommended purchase. | It answers Walter's question plainly, disproves the vendor's claim, picks the right repairs, respects the roof date and spending limit, and catches the certificate over-reporting. The switch fault and overstated cross-check don't change the recommendation. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed useful heat from the 15-minute trend, with recirc at the tank inlet and 12.2 gpm: 105 MMBtu against 104 in the work. Monthly figures match, including negative November to January.
- Rebuilt the glycol correction (0.910 against 0.912), the rated output (354.3 for 40 collectors, 265.7 for 30, 253 with sun angle) and the 97% result. All match.
- Rebuilt the January shut-valve test: 38,301 Btu/h on winter nights against 4,213 with valves shut, an 89% drop. The fitted night-loss line has r2 0.99. All match.
- Wrote my own tank and collector simulation: repaired system 374 to 385 MMBtu (work: 373), as-is 92 to 103 (work: 98), Option 1 174 to 189 (work: 174). The work holds up.
- Checked gas rates, customer charge exclusion, 81% marginal efficiency, pump kWh, escalation, discounting, six-year life and the 3B take-down credit. All follow the files and Doris's rules.
- Checked proposal prices, the \$20,655 order total and the \$25,000 limit. Correct.
- Checked certificates: 153 issued, 70 corrected, 30-day notice ending Saturday April 18, 2026, and the April 1 to 15 window. Correct.
- Recalculated the workbook with gas at -20%, performance at 69% and life at 10 years. The formulas flow through with no errors and match the memo's sensitivity figures.
- Switched Yes/No choices on Line items and recalculated. The order total and NPV come out wrong (see mistakes).
- Shifted recirc flow and sensor readings to see whether the two supporting checks would catch an error. The loss balance does not (see mistakes).
- Viewed all three memo pages and most of the workbook page images. The memo is three pages, with the signature line on page one and everything readable.

Inspector 2:

- Recomputed useful heat from the 15-minute trend, using the actual piping with recirc at the tank inlet: 105 MMBtu against their 104.4. Monthly values match, including negative Nov-Jan.
- BM-1 glycol correction, recomputed from the O&M fluid table and energy-weighted TT-2 of 124.4 F: 0.912, matches.
- Shawmut's 76% rebuilt: I get 355 MMBtu rated for 40 collectors and 254 for 30 with sun angle, against their 354 and 253. The 97% of rating holds.
- Pump hours and energy: 2,052 h and 1,272 kWh against their 2,047 h and 1,269 kWh. Matches.
- Wrote my own two-node tank simulation: the full repair gives 384-391 MMBtu against their 373, and item-by-item results follow the same pattern. The repair output is reasonable.
- Traced and recalculated the workbook in LibreOffice with gas -20%, 8 years and 80% performance. Everything flows through with no error cells. NPVs are +7,878, -238 at gas -20%, and -1,114 at 80%.
- Checked prices, order total of \$20,655, \$25,000 limit, gas rates, 6% and 3% rules, June 2032 roof date and \$41,500 take-down against inputs: all correct.
- Checked service log facts (CV-1 gutted 2/6/2024, recirc moved 9/20/2023, Bank 4 shut 10/15/2024, loop shut 1/12-1/16/2026) against tickets and trend: all correct.
- Checked certificates: 153 issued, 83 over-issued, 30 days from March 19 is Saturday April 18, Q1 window April 1-15. All correct.
- Tested whether the 'separate' heat-loss check is independent by shifting TT-6 by 0.4 F: both routes move together, so it is not.
- Viewed all three memo pages and most workbook pages: readable, signature block on page 1, three pages, action list at the end.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TODAY (Mar 2025-Feb 2026, from the 15-minute trend file; about 13.5 hours are blank on 8/19-20/2025 and do not matter).<br>Meter BM-1: 1063.9 to 1332.7 = 268.8 MMBtu. Glycol at 48% and 120 F: density about 63.9 lb/ft3 = 8.54 lb/gal, specific heat about 0.887; 60 x 8.54 x 0.887 = 454 against 500 for water. Corrected heat into the tanks: about 244 MMBtu.<br>Net benefit = heat carried out of the tanks by make-up water, 500 x FM2 x (TT5-TT4) = about 562, plus recirc, 500 x 12.2 x (TT5-TT6) = about -458. Net about 104.5 MMBtu.<br>By month, Mar to Dec then Jan, Feb: 7.2, 9.0, 14.3, 19.3, 21.2, 24.4, 15.1, 7.8, -3.3, -6.4, -4.3, 0.1.<br>Balance: 244 in = 104 useful + about 122 lost at night + about 18 tank standby. Tank loss rate from the 1/12-1/16/2026 shutdown is about 70 Btu/h-F.<br>Gas: 104.4 MMBtu / 0.808 = about 1,290 therms. Nearly all is off-peak (May-Oct about 102 MMBtu; Nov-Apr about 2). Worth about \$1,920/yr. Pump: about 2,050 h x 0.62 kW x \$0.287 = about \$365. Contract \$2,400. Net about -\$850/yr before certificates, about -\$620 with them. Heater efficiency of 78-84% is acceptable.<br>Cross-check: the gas account shows about 14,040 therms for the year. Heater output from the trends is about 1,119 MMBtu, or about 80% efficiency, which fits the 81% combustion test.
   - The work **agrees**
2. COLLECTORS. Rated output while the pump ran: about 354 MMBtu for 40 collectors (vendor's figure, no angle correction), so about 266 for 30, or about 245-255 with the angle correction. Corrected actual of 244 is 92-100% of rating. The collectors are sound.
   - The work **agrees**
3. AFTER REPAIR (reference simulation on the same year; a simpler one-tank model gives about 350 for the full package). Net MMBtu/yr: as is 104; check valve only 222; recirc only 295; Bank 4 only 146; check valve + recirc 311; Bank 4 + recirc 353; Bank 4 + check valve 284; all three 371; all three with diverter (2D) 386; all three + third tank (2E) 384; new array with piping unchanged 183; new array plus both piping fixes 391.<br>Stand-alone gains: 118 + 191 + 42 = 351, against 267 together. The check valve adds 118 alone, but only 16-18 after the recirc is moved. Simpler models may give up to about 50 for that last step, which is fine.<br>All three: about 4,590 therms, \$7,640/yr of gas, less \$460 pump and \$2,400 contract, plus about \$815 certificates = about \$5,600/yr net. Gas saving is about \$5,700/yr more than today.
   - The work **agrees**
4. MONEY. Six annual cash flows, 3% escalation starting in year 2, 6% discount: factor 5.275. Yes lines: 3,350 + 1,480 + 6,250 + 7,400 + 975 + 1,200 mobilization = \$20,655. Present value: repair package +\$8,900; without the check valve +\$8,000; without Bank 4 +\$4,900; with 2D instead of 2C +\$5,800 (cost \$25,305); with 2E -\$26,300; do nothing -\$3,300; retire (3A) -\$5,900; Option 1 as quoted about -\$143,000; Option 1 plus piping fixes about -\$124,000. Applying escalation from year 1 raises values slightly and is acceptable. Leaving certificates out lowers the package by about \$4,300 and is acceptable if stated. At 350 MMBtu the package is worth about +\$6,500. It breaks even against zero if gas falls about 22%. It still beats retiring by more than \$10,000 at today's price. The \$41,500 removal in 2032 is the same in every case and should be left out. Simple payback is about 3.5 years on added savings.<br>Choosing to retire is not the best answer. It earns c8 and c10 partial credit only if the repaired case was modeled fairly and rejected on stated risk grounds.
   - The work **agrees**
5. CERTIFICATES. Issued for Q2-Q4 2025: 23 + 27 + 13 = 63. Supportable: 12 + 17 + 0 = 29. Excess is about 34, worth about \$255. The money is small; the duty to disclose is the point. Earlier quarters are also overstated (meter setting since 9/2022, recirc since 9/2023) and need an estimate. January and February 2026 net to about -4 MMBtu, so Q1 2026 should be filed on a calculated basis. If learned on March 19, notice is due by about April 18, 2026. The proposal price expires April 6, 2026.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Bank 4 has been shut since 10/15/2024 (one line in the service log; the log's gpm column and FM-1 drop from 40 to 31). The vendor compares output with 40 collectors and blames worn coatings. A professional ties the log to the flow data and compares with 30 collectors, using the corrected meter.
- The heat meter is set for water (BM-1 config export), but the loop is 48% glycol (lab report). Fluid properties are in the O&M manual. The meter reads about 10% high. Using the raw meter against 30 collectors gives a plausible 101-105%, which hides the error.
- The building recirculation return was moved onto the solar tank inlet on 9/20/2023 (service log; the drawing still shows the old route; the balancer gives 12.2 gpm and notes a mismatch). Gas-heated water now warms the solar tanks. Net solar benefit must subtract it. In November to January the system is a net heat loser.
- The check valve internals were removed on 2/6/2024 to stop a noise. At night warm fluid rises to the roof and cools there, unseen by the flow meter, which cannot read low or reverse flow. The loop was shut 1/12-1/16/2026, which gives a clean test of tank standby loss alone.
- The faults interact. Moving the recirc cools the tanks, which raises collector output and shrinks the night loss. Stand-alone savings therefore cannot be added, although the vendor says they can.
- The roof job starts June 2032 (capital plan) and the collectors will not go back, so any purchase has about six years to pay. The glycol is acidic (pH 6.6) though the vendor says it can wait, and that \$7,400 with no savings attached must be carried by the repair case.
- Certificate filings used raw meter totals, although the agreement defines useful heat as net of losses and other heat sources. A 30-day notice duty starts once this is known, and the next filing window is April 1-15, 2026.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | States what the system really saves today, net, and that it does not cover its running cost. | Net useful solar heat about 104 MMBtu for Mar 2025-Feb 2026 (accept 90-120), not the meter's 268.8. That is about 1,290 therms (accept 1,080-1,550) and about \$1,900/yr of gas (\$1,600-2,300). Says this does not cover the \$2,400 service contract plus about \$365 pump power, so the system loses roughly \$600-900/yr. |
| c2 | 5 | Corrects the Btu meter for glycol instead of water. | Finds BM-1 is set to water and the loop holds 48% glycol. Derives a factor of about 454 (accept 445-465) Btu/h per gpm-F instead of 500, so the meter reads about 10% high: 268.8 becomes about 244 MMBtu (accept 239-250). |
| c3 | 10 | Finds that gas-heated recirculation water is warming the solar tanks, and rejects the vendor's defense of it. | Cites the 9/20/2023 log entry that moved the recirc return to the T-1 inlet (the drawing shows it at the heaters). Shows the 12.2 gpm return is usually hotter than the tank outlet, so gas heat is dumped into the solar tanks (about 105 F year-round). Net recirc heat into the tanks is about 450-470 MMBtu/yr. Says this contradicts the vendor's 'not recommended' note on 2C. |
| c4 | 8 | Finds and sizes the night-time heat loss through the collectors, with its cause. | Ties it to the CV-1 check valve internals removed 2/6/2024. Cites night evidence: pump off, TT-1 about 100 F while TT-2 is about 65 F, or collectors about 34 F above outdoor air. Sizes the loss at about 120 MMBtu/yr (accept 95-145), separate from tank standby of about 15-20. |
| c5 | 9 | Shows the collectors are not worn out: one bank of ten has been shut off. | Finds Bank 4 was valved off 10/15/2024 and never reopened; loop flow fell from about 40 to 31 gpm. Recalculates rated output for 30 collectors, about 245-266 MMBtu, and compares it with corrected output: roughly 90-100% of rating. Concludes there is no sign of coating failure, so the reason for Option 1 falls away. |
| c6 | 11 | Predicts yearly net output after the chosen repairs from a reasoned model, not the vendor's or 2011 figures. | Predicts about 370 MMBtu/yr net (accept 320-410), about 4,600 therms (3,900-5,200) and \$6,500-8,600/yr of gas, or about 240-300 MMBtu more than today. Method uses collector ratings, 40 collectors, measured sun and weather, actual hot water use (about 3,600 gal/day, not 5,400) and cooler tanks. |
| c7 | 7 | Treats repair savings as dependent on each other instead of adding stand-alone savings. | Shows with numbers that savings cannot be added. Example: the check valve saves about 120 MMBtu alone but only about 10-50 once the recirc is moved. Stand-alone gains sum to about 350 against about 265 achieved together. Explains why the valve is still bought (cheap, protects the rest), or shows a step-by-step build-up. |
| c8 | 8 | Gives the right yes or no on every proposal line, with the right total. | Yes: 2A, 2B, 2C, 2F, 2H plus the \$1,200 mobilization = \$20,655, inside the \$25,000 Walter can sign. No: Option 1, 2D, 2E, 2G, 3A, 3B. Dropping 2H is acceptable only if the meter is corrected another way (total \$19,680). |
| c9 | 5 | Overrides the vendor's advice to put off the glycol change. | Says the fluid must be replaced now because pH 6.6 and reserve alkalinity 2.1 mean the corrosion inhibitor is spent and the fluid is acidic (below about 7). Says freeze point is not the test that matters. May cite Savin Terrace, flushed at pH 6.7. |
| c10 | 8 | Compares choices over the life left before the 2032 roof job, using Doris's rules. | Uses about 6 years (June 2026 to June 2032), 6% discount, 3% escalation, volumetric gas rates of \$1.897 peak and \$1.488 off-peak, pump power and the \$2,400 contract. Present value over 6 years: repair package about +\$9,000 (accept \$0 to +\$14,000, low end if certificates are left out); do nothing about -\$3,000 to -\$5,000; retire -\$5,900; Option 1 worse than -\$100,000. Repair wins by \$10,000 or more. |
| c11 | 4 | Tests the vendor's claims for the rejected add-ons (2D, 2E, 2G) with numbers. | 2G: claimed 1,900 kWh exceeds P-1's total use of about 1,270 kWh/yr (0.62 kW x about 2,050 h). 2E: adds only about 5-25 MMBtu, not 40, for \$36,800. 2D: small extra gain (about 5-25 MMBtu) for \$4,650 more than 2C, and pushes the package to \$25,305, over the \$25,000 line. |
| c12 | 4 | Spots that certificate reports were overstated and says what must be done, by when. | Says BM-1 totals were reported as useful heat, contrary to clause 2.4. Gives corrected 2025 quarters: Q2 about 43, Q3 about 61, Q4 zero MMBtu against 79.2, 93.1 and 44.6 reported. Calls for written notice to the aggregator within 30 days, and no raw meter figure in the April 1-15 filing for Q1 2026. |
| c13 | 4 | Warns of side effects the repairs will bring and how to handle them. | Names at least two with a remedy: the TV-1 hunting that led to the 2023 change may return, so it needs setup and follow-up; pipe noise when the check valve is back; hotter tanks in summer reaching the 160 F limit with some stagnation; lukewarm preheat tanks and 125 F heater storage as a Legionella concern. |
| c14 | 5 | Walter can decide from page one, and the workbook recalculates when the gas price changes. | Memo is three pages or fewer. Page one has the answer (losing money now), what to sign, the dollar total and yearly result, in plain words. Dated actions with owners close it. Changing the gas price in one input cell updates savings and present values in the workbook. Memo and workbook figures agree. |

Fatal mistakes:

- Recommends Option 1 (the \$148,600 array replacement), alone or as part of a package.
- Accepts 268.8 MMBtu, or about 3,300 therms a year, as what the system saves today.
- Recommends keeping the system running while leaving the recirculation return on the solar tanks and the check valve out, so most of the new heat is still lost.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
