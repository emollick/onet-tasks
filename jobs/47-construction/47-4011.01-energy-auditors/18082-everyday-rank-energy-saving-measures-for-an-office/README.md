# Rank energy-saving measures for an office building

[All jobs](../../../README.md) › [Construction](../../README.md) › [Energy Auditors](../README.md) › everyday assignment for O\*NET task 18082

> **O\*NET task:** Identify and prioritize energy-saving measures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Match walkthrough findings at a 1971 medical office building to energy-saving measures, rank them by return, and fit them to the owner's yearly budgets. |
|:---|:---|
| Employer (invented) | Harbison Teague Property Management, Philadelphia, PA |
| To hand over | Excel workbook with ranked measure list |
| Time a person needs from scratch | **18 hours** (three estimates: 15, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Gemini 4 Hydrogen: nothing; Muse Ember: nothing |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Harbison Teague Property Management**
>
> **MEMO**
>
> **To:** Emma Yang, Energy Auditor  
> **From:** Deepa Snyder, Director of Engineering and Energy  
> **Date:** Monday, April 13, 2026  
> **Re:** Ranked measure list for the Ellery Building
>
> Emma,
>
> Thank you for picking this up while Carlos is out at the King of Prussia sites. He and Floyd had a good day at the Ellery and left you careful notes. What we need now is the ranked list of energy-saving measures for the building.
>
> Please go through the field notes, the counts and the BAS trend, decide which measures in our library fit what they found, and rank them by our usual method. Then set them against the money Gregory has lined up, so we can see what goes in 2026, what goes in 2027, what belongs with the boiler replacement in 2028, and what waits.
>
> I'd like one Excel workbook, with:
>
> 1. The ranked list on the first sheet, set to print on one 11x17 page. Gregory will put this page in front of Douglas Henry, the owner's representative. For each measure, show cost, incentive, yearly savings in energy and dollars, payback, SIR, and the year and budget it falls in.
> 2. The measures you considered and set aside, with the reason for each.
> 3. A line for every one of Carlos's findings, showing where it ended up.
> 4. Your working, with live formulas, so David Sorensen can check it.
>
> No written report is needed. That comes later, once the owner has chosen.
>
> Could you get it to me by the end of Friday, April 17? Gregory meets Douglas the following Wednesday, and that gives us time to look it over together.
>
> I know this one has a lot of small pieces. I'm glad it's with you.
>
> Warmly,  
> Deepa
>
> **Files**
>
> - Ellery_field_notes_2026-03-24.docx
> - Ellery_equipment_and_counts.xlsx
> - Ellery_BAS_trend_2026-03-16_to_03-22.csv
> - Ellery_2025_energy_and_rates.xlsx
> - HT_measure_library_2026.xlsx
> - Bennett_email_Ellery_funding_2026-04-09.eml
> - Boiler_budget_quote_Q26-0318.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bennett\_email\_Ellery\_funding\_2026-04-09.eml](inputs/Bennett_email_Ellery_funding_2026-04-09.eml) · email, 2 KB
- [Boiler\_budget\_quote\_Q26-0318.pdf](inputs/Boiler_budget_quote_Q26-0318.pdf) · PDF, 3 KB
- [Ellery\_2025\_energy\_and\_rates.xlsx](inputs/Ellery_2025_energy_and_rates.xlsx) · Excel workbook, 8 KB
- [Ellery\_BAS\_trend\_2026-03-16\_to\_03-22.csv](inputs/Ellery_BAS_trend_2026-03-16_to_03-22.csv) · CSV table, 75 KB
- [Ellery\_equipment\_and\_counts.xlsx](inputs/Ellery_equipment_and_counts.xlsx) · Excel workbook, 12 KB
- [Ellery\_field\_notes\_2026-03-24.docx](inputs/Ellery_field_notes_2026-03-24.docx) · Word document, 39 KB
- [HT\_measure\_library\_2026.xlsx](inputs/HT_measure_library_2026.xlsx) · Excel workbook, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Ellery\_ranked\_measures\_2026-04.xlsx](output/Ellery_ranked_measures_2026-04.xlsx) · Excel workbook, 191 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Deepa,
>
> The Ellery workbook is ready. The ranked list is on the first sheet and prints on one 11x17 page. Behind it are the measures set aside, a line for each of Carlos's 36 findings, the assumptions, and the live working for David (tabs W1 to W9).
>
> 23 measures pass at SIR 1.0 or better:
>
> | | Measures | Cost after incentives | Available | Savings a year |
> |---|---|---|---|---|
> | 2026 operating | 15 | \$22,307 | \$22,500 | \$30,404 |
> | 2027 capital | 5 | \$73,838 | \$75,000 | \$17,381 |
> | 2028, extra cost for condensing boilers | 1 | \$61,400 | to be requested | \$5,965 |
> | Waits for a later budget | 2 | \$12,250 | not set | \$1,784 |
>
> With everything in place from 2028, the building saves about \$54,400 a year. That is 25% of its 2025 electricity and 40% of its gas.
>
> **Before Gregory meets Douglas**
>
> 1. **The condensing boilers pass by our method (SIR 1.24), but I would not call them settled.** The method measures savings from today's boilers, tested at 76%. New cast-iron boilers would already do better than that. If they run at 79% or above, the extra cost does not pay back; at 82% the SIR is about 0.75. The front page carries a note on this. I'd like you and David to agree the basis before anyone asks the partnership for the money.
> 2. **Air handler 2 should not wait.** It still runs every night and weekend for QuickCare, who left in December. Putting it back on schedule costs \$650 and saves about \$13,700 a year.
> 3. **The dock door seal misses 2026 by \$1,257.** If Floyd's crew can do some of the work in-house for less than library cost, it could fit this year. The other item that waits is the duct pressure reset, at \$10,800.
>
> **Results that may draw questions**
>
> - **Office occupancy sensors:** they pass alone, then drop to 0.48 once the LED tubes are in.
> - **Chilled water pump drive:** it fails once the two valve changes it needs are included.
> - **Air handler 1:** the trend confirms its outside air damper is stuck near 20% open. Air handler 2's damper works.
>
> **What I assumed**
>
> - I read Gregory's note on the 6th floor corridor as "common area, not part of the Suite 600 gut", so its 12 lights are in. Leaving them out would not move any measure to another year.
> - I used the 2026 incentive amounts for 2027 and 2028. They need confirming before we order.
>
> **One question for Port Richmond:** can one new boiler carry a design day if the other is down? Each gives about 80% of the output of one present boiler.
>
> The workbook is `output/Ellery_ranked_measures_2026-04.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. My recalculation of the main savings and budget figures matched the list. The owner's page prints on one sheet, all 36 findings are accounted for, formulas are live, and the uncertain boiler saving is plainly flagged.
- **Nothing** (counts). All four requested parts are there. The figures I rechecked follow the firm's method and Gregory's budget rules, the first page prints on one 11x17 sheet, and the open boiler question is stated plainly.
- **Nothing**. The savings I recalculated matched, the house ranking method and budget rules were followed, and every finding is accounted for. The owner's page prints on one sheet and openly flags the one real doubt, about the boilers.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook ranks the 23 worthwhile measures correctly, fits them to each year's money, and accounts for all 36 findings with live formulas. It also warns that the 2028 condensing boilers may not earn their extra cost. No real mistakes were found.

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
| What it does best | Every ranked figure follows the firm's own method correctly, with overlapping savings handled properly and live formulas a checker can trace. | It follows the house ranking method exactly, catches every trap in the files, and warns that the condensing boiler case may not hold up. | It applies the firm's stacking and ranking method correctly, fits measures to each budget, and tests which assumptions could change the list. |
| What holds it back | The owner's page is dense with small type, and the warning that condensing boilers may not pay back sits in a footnote. | The one-page list is dense, with small type and technical footnotes that the owner's representative may need explained. | The owner's page is dense with small type, and the key doubt about boiler savings sits in a footnote there. |
| Why this grade | My recalculation of the main savings matched. All four requested parts are there, the budget rule is followed, the usual traps are avoided, and the boiler doubt is flagged. Few professionals would be this complete and correct. | All four requested parts are there, the sums trace through live formulas, and the budget rules are applied correctly. It also flags which assumptions could change the decision, which most auditors would leave out. | All four requested parts are there, the figures I checked hold up, and the traps in the files are handled. It also warns that the boiler upgrade may not pay, which many professionals would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The ranking, costs, savings and budget years follow the company's method and the field notes, and all four requested parts are there. The one confirmed slip, in a boiler side test, changes no conclusion.
- **Nothing** (counts). The ranking, costs and budget years follow the firm's method and fit the money available. The one confirmed slip is in a side test on boilers; its warning and conclusion stay the same.
- **Nothing**. The ranking, costs, budget years and reasons follow the company's method and the front page is ready to show. The one slip slightly misstates a boiler side test, but its warning and every ranking stay the same.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The side test of condensing boilers against new 82% standard boilers starts from the gas today's older boilers burn. The savings-to-cost ratio should be about 0.69, not 0.75, and break-even about 78.5%, not 78.9%. The conclusion and ranking do not change. *(reasoning or advice)*

The verdict: The ranked list, budget placement, set-aside reasons and all 36 findings check out against the source files, and the front page is ready to use. The only error is a slightly overstated side test on the 2028 boilers, which changes no recommendation.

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
| What it does best | It follows the firm's ranking method and budget rules correctly from start to finish, and warns that the condensing boiler case rests on a shaky baseline. | It applies the house ranking method correctly through every overlap and budget rule, then warns that the condensing boiler result rests on a shaky baseline. | It applies the firm's ranking method correctly, avoids double-counted savings, and places every measure in the right year and budget with checkable live formulas. |
| What holds it back | The boiler side test gives a slightly wrong ratio, 0.75 instead of about 0.69, and the front page is dense for an owner. | The boiler side test is slightly off, giving 0.75 where about 0.69 is right, though the conclusion holds. | The side test of condensing against standard new boilers is slightly off, showing 0.75 where about 0.69 is right. |
| Why this grade | All four requested parts are there, the ranking and budget years are right, the traps in the files were caught, and the formulas are live for checking. The one slip changes no decision. | The ranking, budgets and all 36 findings are handled correctly, with live working and a clean one-page list for the owner. It avoids the traps most people would hit; its only error is in a side check. | The owner's page is ready to use, the ranking and budgets are right, and all 36 findings are accounted for. It also warns that the boiler case is shaky. The one slip changes no decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Priced all measures from the library, counts and rates myself: every quantity, net cost and SIR I checked agrees with the ranked list
- Checked the stack on W5 (lighting side effects, remaining pools, LT-10 removed and rerun, BL-03 worked without BL-01): follows Methods 4 to 6
- Worked the budgets down the ranking: 2026 operating \$22,307 of \$22,500 and 2027 capital \$73,838 of \$75,000; EN-02 and CT-04 held. Agrees
- Boiler extra cost: \$296,400 - \$221,000 - \$14,000 = \$61,400, SIR 1.24. Agrees
- Recalculated the whole workbook in LibreOffice: no cell changed; turning the LT-10 switch on gives a valid first pass with the same order and budgets
- Compared W2 with the library, W3 with the lighting count and all 672 trend rows on W9 with the CSV: no data differences
- Trend check on fan kW, outside air share and chiller hours (53 h): agrees; AHU-1 about 20% outside air, AHU-2 follows its command
- All 36 findings have a line, every library measure is ranked or set aside, and the first sheet is set to one 11x17 landscape page and is readable
- Assumptions tests re-derived: all the ones I worked agree except the like-for-like boiler test (item 1)

Inspector 2:

- Built the full method independently in code (stand-alone test, stack, LT-10 drop and rerun, ranking, budgets) before comparing. All 23 measures match on cost, kWh, therms, dollars, payback, SIR and rank.
- Budget walk-down: \$22,307 of \$22,500 for 2026 and \$73,838 of \$75,000 for 2027, with the dock seal and duct static reset held. Matches my run.
- Totals of \$54,447 a year, 25% of electricity and 40% of gas: recomputed, with the tune-up left out. Correct.
- Lighting scope checked line by line: 378 + 126 troffers, 88 wraparounds, 34 lamps, 26 exterior fixtures, 88 rooms, Suite 600 excluded. Correct.
- Copied library and lighting count compared cell by cell with the inputs. No differences.
- BAS trend re-analysed: AHU-1 outside air is about 20% at every command, AHU-2 follows its command, AHU-2 draws 14.5 kW at night, and the chiller ran 53 h for AHU-1 only. All confirmed.
- All 45 library measures are either ranked or set aside, and all 36 findings have a line. Complete.
- Page setup is 11x17 landscape, one page, and the first sheet prints on one readable page. No formula errors found.
- Boiler sensitivity on the Assumptions sheet re-derived from fuel burned. It does not hold: see the mistake reported.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Gemini 4 Hydrogen (Google): nothing**. Every field finding, equipment count, utility rate, and budget limit is accounted for accurately with live formulas, clear explanations for excluded items, and a clean one-page 11x17 summary ready for the owner's meeting.

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The only confirmed fault is an immaterial side-test value (0.75 vs 0.69; 78.9 vs 78.5); it does not change the ranking, budgets or boiler recommendation, so the workbook can be used as it stands.
- **Muse Ember (Meta): nothing**. The only error is in the flagged boiler side test: 0.75 vs 0.69 at 82% and 78.9% vs 78.5% break-even. It still fails at 82%, so ranking, totals, budget years and decisions are unchanged, and settlement is already required before 2028.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Top of the ranking: return AHU-2 to its 70 h/week schedule (CT-01). 5,096 hours removed x 14.5 kW plus outside air = about 82,900 kWh and 5,050 therms, \$13,700/yr for \$650, SIR about 131. The trend shows AHU-2 on all nights and weekend, left over from a tenant that moved out 12/31/2025. Next are toilet exhaust schedule (SIR 21), heating water reset (10.9), lobby PAR38 LED (10.1) and supply air reset (8.1).
   - The work **agrees**
2. 2026 operating pot, \$22,500: 15 measures fit for \$22,307, saving about 151,700 kWh, 13,200 therms and \$30,300/yr. In rank order: CT-01, CT-02, HW-01, LT-06, CT-05, HW-02, PI-01, PL-01, DW-02, PI-03, DW-01, CT-03, EN-01, PI-04, BL-01. The dock door seal (EN-02, \$1,450, SIR 1.23) does not fit and waits for 2027 operating money.
   - The work **agrees**
3. 2027 capital pot, \$75,000 net: five jobs fit for \$73,838 net (\$83,976 gross), saving about \$17,400/yr: LED tube kits LT-01/02 (378 + 126 fixtures, net \$28,098, SIR 2.52), heating pump VFD HW-03 (\$8,900, 1.87), stair and corridor lights LT-05 (88 fixtures, \$17,160, 1.74), exterior LED LT-07/08 (\$11,220, 1.49), window joints EN-03 (\$8,460, 1.44). Static pressure reset CT-04 (\$10,800, SIR 1.20) passes but waits for 2028 capital.
   - The work **agrees**
4. 2028 with boiler replacement: condensing boilers BL-03 are ranked on the extra cost only: \$296,400 quote - \$221,000 reserve - \$14,000 incentive = \$61,400. Savings are 28,300 therms remaining x (1 - 76.0/91) = about 4,670 therms, \$5,970/yr, payback 10.3 yr, SIR about 1.24.
   - The work **agrees**
5. AHU-1 economizer repair (CT-03) is supported by the trend: damper command at 100% while mixed air stays near 68 F with about 50 F outside (about 20% outside air), chilled water valve open and chiller on, while AHU-2 mixed air reaches 55 F. Saves about 18,800 kWh, SIR 2.39.
   - The work **agrees**
6. Occupancy sensors LT-10 (88 rooms outside Suite 600) pass alone at SIR about 1.18 but fall to about 0.48 once the LED tubes are in, so they are set aside. Suite 600 lighting (146 + 44 troffers, 22 offices) is left out because the space is gutted after October 2027; the 6th floor corridor stays in.
   - The work **agrees**
7. Set aside below SIR 1.0: chilled water pump VFD with two 3-way valve conversions (net \$15,200, about 0.86), zone DDC (about 0.38 alone), interior storm panels (0.30), window replacement (0.13), burner O2 trim (about 0.1, life cut to about 2 years by the 2028 replacement). New LED panels are the weaker alternative to tube kits (LT-03 1.30, LT-04 0.76).
   - The work **agrees**
8. All 36 findings have a disposition. No measure for F-04, F-06, F-07, F-10, F-19, F-25, F-26 and F-36. F-17 (space heaters, draft) ties to the window joint work, and F-15 to the Suite 600 exclusion.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
