# Schedule backup heat for 18 geothermal dwellings

[All jobs](../../../README.md) › [Repair](../../README.md) › [Geothermal Technicians](../README.md) › everyday assignment for O\*NET task 17951

> **O\*NET task:** Determine whether emergency or auxiliary systems will be needed to keep properties heated or cooled in extreme weather conditions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide which of 18 senior-living homes with geothermal heat pumps need auxiliary heat, emergency heat or loaner cooling in extreme weather, and schedule the equipment, settings and order. |
|:---|:---|
| Employer (invented) | Lakestrand Senior Communities, Detroit, MI |
| To hand over | Excel workbook: Extreme Weather Schedule, purchase order list, electrical work and winter move list |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#geo-crew** | Tuesday, June 9, 2026
>
> **Jennifer Romero** 8:12 AM  
> Morning Scott! ok so, backup heat. After January I promised Nicole we'd know well before fall which of the geo cottages and townhomes need strip heat and which are fine as they are. Nobody wants another round of moving residents to guest rooms at 11 at night
>
> **Jennifer Romero** 8:14 AM  
> It's all 18, Rouge Meadow and Harbor Grove. Can you work them through FS-23 and make me the Extreme Weather Schedule? Excel please. One line per dwelling: does it need aux, does it need emergency heat, what goes in (or stays), how the board gets set, breakers. Keep the numbers behind it in there too, Terrence will want to check a few
>
> **Jennifer Romero** 8:15 AM  
> oh and cooling!! same file. We have 6 loaner window units in the cage at Harbor Grove and I'd like to get them out before the first real heat wave, so who gets one
>
> **Jennifer Romero** 8:17 AM  
> Also a tab for Carol with the order, part numbers and quantities. She's doing one PO for everything on Friday
>
> **Tariq Sims** 8:21 AM  
> panel survey's in the folder. if something won't fit, put down how much it's short and I'll price the service work. a tab with just those would be great
>
> **Jennifer Romero** 8:24 AM  
> yes do that, and put the winter move list temps on it, Nicole needs those
>
> **Jennifer Romero** 8:26 AM  
> Everything's in the folder: Bradley's May survey, the engineer's loads (those are final, no need to redo them), the Kestrel book, and the thermostat gateway logs for last summer and last winter. Just the one workbook back to me by end of day Thursday. Thank you!! 🙏

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Dwelling\_Load\_Summary.xlsx](inputs/Dwelling_Load_Summary.xlsx) · Excel workbook, 9 KB
- [FS-23\_Extreme\_Weather\_Standard.docx](inputs/FS-23_Extreme_Weather_Standard.docx) · Word document, 39 KB
- [Geo\_Field\_Survey\_May2026.xlsx](inputs/Geo_Field_Survey_May2026.xlsx) · Excel workbook, 8 KB
- [Kestrel\_KG\_Series\_Engineering\_Data.pdf](inputs/Kestrel_KG_Series_Engineering_Data.pdf) · PDF, 16 KB
- [Panel\_Survey\_May2026.xlsx](inputs/Panel_Survey_May2026.xlsx) · Excel workbook, 6 KB
- [Stat\_Gateway\_Daily\_Summer\_2025.csv](inputs/Stat_Gateway_Daily_Summer_2025.csv) · CSV table, 62 KB
- [Stat\_Gateway\_Daily\_Winter\_2025-26.csv](inputs/Stat_Gateway_Daily_Winter_2025-26.csv) · CSV table, 81 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Extreme\_Weather\_Schedule\_2026.xlsx](output/Extreme_Weather_Schedule_2026.xlsx) · Excel workbook, 52 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Morning Jennifer, the Extreme Weather Schedule is done for all 18 dwellings. It has one line each, with the order, electrical, and cooling tabs and the numbers behind them.
>
> **Winter**
> - Sixteen of the 18 need aux heat, and all 18 need emergency heat under FS-23.
> - 15 dwellings get a new heat kit. Two of those replace kits that are too small, at RM-05 and HG-03.
> - RM-04 keeps its kit. HG-06 keeps its kit but needs one new element.
> - RM-03 needs no kit because its gas wall heater covers it.
>
> **Cooling:** RM-10, HG-02 and HG-07 each get one loaner window unit. That leaves three in the cage.
>
> **Electrical work and winter move list**
>
> | Dwelling | What's short | Offer a guest room when the forecast low is at or below | Nights that cold last winter |
> |---|---|---|---|
> | RM-06 | 3.7 kW | 17°F | 42 |
> | RM-08 | 2 breaker spaces | 11°F | 21 |
> | HG-04 | 2.3 kW | 13°F | 24 |
>
> Nicole should see those night counts now. Without the electrical work, this is a regular winter move, not a once-a-year one. The list also assumes all the other kits are in before the cold.
>
> **Before Friday's PO**
> - **Breakers:** Tariq, what make is each panel? The survey doesn't say, so the 21 breakers on Carol's tab have sizes and quantities but no part numbers. The kits and the element are ready to order.
> - **Held breakers:** Six of the 21 are for the three dwellings above. Take them off if the service work will bring new panels.
> - **Wire:** It isn't on the order because the run lengths weren't measured.
>
> **Don't wait for fall on these**
> - **RM-04:** Reset the control board now. It can run 14.4 kW of heat alongside the compressor, and the panel allows 12.8.
> - **RM-03 and RM-07:** Book gas wall heater service before October 14. After that date they stop counting as backup heat.
>
> On every kit job, the board has to be set before the kit is switched on. Left at the factory setting, most of them would overload the panel's allowance.
>
> One call of mine for Terrence to check: HG-02's blower is too low for its new kit, and FS-23 doesn't say how far to raise it. I chose tap 3, the factory setting. It still needs the loaner after that.
>
> The file is `output/Extreme_Weather_Schedule_2026.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 18 homes are worked through correctly, and the kits, settings, loaner units, order and move temperatures agree with the source files. Breaker part numbers await a panel make the survey never gave, and the order says so.
- **Nothing** (counts). All 18 homes are worked through correctly from the source files, and the order, loaner units, panel shortfalls and move temperatures agree. The missing breaker brand was never in the survey, and the order tab says so plainly.
- **40 minutes**. The heating, cooling, kit, board-setting and move-list results follow the standard and match the source files. Only the 21 breakers cannot be ordered yet, because the panel brands were missing from the survey, as the workbook openly says.
  - Get the electrical panel brand for each home receiving new breakers from Tariq, then split the three breaker lines by brand and add part numbers so Carol can order them. (40 minutes)

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook correctly decides backup heat, board settings, breakers, parts, loaner coolers and move temperatures for all 18 homes, with the figures shown. No mistakes were found; breaker part numbers are openly left until the panel makes are known.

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
| What it does best | Every heating, kit, breaker and cooling decision follows the standard correctly, with live formulas Terrence can trace back to the source figures. | Every dwelling's kit, board setting, breakers and loaner decision is right and traces through live formulas to the survey, loads and Kestrel book. | All 18 dwellings are sized correctly under the standard, with live formulas and source figures behind each kit, board setting, breaker and loaner decision. |
| What holds it back | Breaker lines have no part numbers because the panel makes are unknown, so Carol must get those from Tariq before Friday's order. | Breaker lines on Carol's order have no part numbers, because the panel make is missing and Tariq must supply it before Friday. | Breaker lines on the order carry no part numbers, so Carol must get panel makes from Tariq before Friday's purchase order. |
| Why this grade | All 18 homes are worked correctly, including the tricky ones most people would slip on. The order, electrical and move lists are ready to use, and results were checked against last winter's and summer's actual records. | It avoids the traps in the files, such as old load runs, lower voltage, a dead element and a low blower. It gives each reader a usable tab and checks results against last winter's indoor temperatures. Few would be this thorough. | It avoids the traps in the files, such as outdated loads, lower voltage, a dead element and a slow blower. Each reader gets a usable tab, and it checks its results against last winter's and summer's logs. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 18 homes are sized correctly against the standard, and the order, electrical, cooling and move lists agree. Breaker brands are missing only because the panel survey never recorded them, and this is clearly flagged.
- **Nothing** (counts). All 18 homes are worked through the standard correctly. The kits, settings, breakers, loaners and move temperatures agree with the source files. The missing breaker brand was never in the folder and is clearly flagged.
- **Nothing**. Every dwelling's heating, cooling, kit, control setting and breaker result follows the company standard and source files. Missing breaker part numbers come from a gap in the panel survey, which is clearly flagged for Tariq.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The schedule correctly works out backup heat, control settings, breakers, the order, electrical shortfalls, move temperatures and loaner coolers for all 18 homes. Its figures match the source files, and it openly flags the missing breaker part numbers and wire. Nothing was found wrong.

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
| What it does best | Every dwelling's kit, board setting, breakers and cooling result is right, traceable through live formulas, and cross-checked against last winter's and summer's logs. | Every dwelling is correctly sized under the standard with live, checkable formulas, then cross-checked against what actually happened last January and last summer. | Every dwelling's heat kit, board setting, breakers and cooling result follows the standard correctly, with live formulas Terrence can trace back to source. |
| What holds it back | Breakers have no part numbers because the panel make is unknown, so Carol's order needs one more answer from Tariq before Friday. | Breaker lines on the order still lack part numbers because the panel make is unknown, so Carol cannot place the whole order yet. | Breaker lines on the purchase order have no part numbers, so Carol needs the panel makes from Tariq before Friday. |
| Why this grade | All 18 homes are worked correctly through the standard, avoiding traps like outdated loads, lower voltage and a dead element. The order, electrical and move lists are usable now, and urgent risks are flagged. Few professionals would be this complete. | It answers everything asked for all 18 homes without a mistake that matters, avoids the traps in the source files, and flags urgent items like the unsafe RM-04 setting. Most professionals would miss something here. | All 18 homes are worked correctly, including superseded loads, lower-voltage townhomes, a dead element and gas heaters. It flags urgent fixes and checks results against last winter's records. Most professionals would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated heating and cooling capacity for all 18 dwellings from the Kestrel tables, with flow and EWT interpolation and the airflow, fluid and entering-air factors. Every figure matches the workbook.
- Compared the 70 transcribed Kestrel capacity rows (35 heating, 35 cooling) with the PDF. No differences.
- Found the lowest winter and highest summer EWT per dwelling in the gateway logs and applied the 2°F margin. All match, including the blank log days.
- Checked loads (Current runs only, RM-09 rev 1 and RM-10 rev 1), addresses, survey flows, airflows and fluids, and panel figures against inputs. All match.
- Scaled loads to -10°F at 70°F and 60°F indoors, then worked out shortfalls, balance points, AUX LIMIT and AUX LOCKOUT. All are correct, including the -10°F setting for RM-09 and HG-05.
- Checked kit selection against FS-23: 208 V output at Harbor Grove, gas wall heaters counted at RM-03 and RM-07, HG-01 log set excluded, and the HG-06 dead element replaced. Correct.
- Checked kit minimum airflow. Only HG-02 is below its minimum, and the workbook flags it with a tap change.
- Checked panel fit in kW and breaker spaces. Only RM-06 (3.7 kW), RM-08 (2 spaces) and HG-04 (2.3 kW) are short, as stated.
- Tallied the order: 15 kits, 1 element, and 21 breakers (7 at 50 A, 7 at 45 A, 7 at 25 A), with held quantities. It agrees with the schedule.
- Counted nights at or below 17, 11 and 13°F in the winter log: 42, 21 and 24, as stated.
- Checked loaners: RM-10, HG-02 and HG-07 are each more than 1,000 Btu/h short and get one unit each. HG-02 still needs one at tap 3.
- Checked the Notes tab against the logs (January indoor lows, summer indoor highs) and the what-if kits for RM-03 and RM-07. All true.
- Checked formulas for consistency down the rows and looked at the page images for the Schedule, Order, Electrical, Heating, Kits, Cooling and Notes tabs. No broken formulas or unreadable parts.
- Compared the counts and claims in message.md with the workbook and inputs. They agree.

Inspector 2:

- Recomputed heating capacity (EWT minus 2°F, flow interpolation, airflow and fluid factors), loads at −10°F, aux shortfall and balance point for all 18 dwellings in separate code: all match the workbook.
- Recomputed cooling capacity (EWT plus 2°F, 75/63 factor) against the 97°F total load: only RM-10 (4,984), HG-02 (2,576) and HG-07 (2,882) are over 1,000 Btu/h short, so 3 loaners is right. HG-02 is still 1,756 short at tap 3.
- Checked load runs: only Current runs are used, with rev 1 for RM-09 and RM-10.
- Checked kit choice, 208 V and 240 V output, cabinet letter, gas heater credit, log set exclusion, dead element, AUX LIMIT and AUX LOCKOUT for each dwelling: all follow FS-23 and the Kestrel book.
- Checked panel fit for heat pump running, heat pump locked out and breaker spaces: only RM-06 (3.7 kW), RM-08 (2 spaces) and HG-04 (2.3 kW) fail, as stated.
- Added up the order: 15 kits, 1 element and 21 breakers (7 each of 50 A, 45 A and 25 A), with 3 kits and 6 breakers held. Quantities and dwelling lists agree with the schedule.
- Checked move list temperatures (17, 11 and 13°F) and counted nights in the winter log: 42, 21 and 24, all correct.
- Checked the list of kits that overload the panel at the factory board setting: correct.
- Checked the Notes tab against the logs (January indoor lows, summer indoor highs, blank log days, loss of the gas heater at RM-03 and RM-07): all true.
- Compared the typed Kestrel table values used with the PDF, sampled the formulas, and viewed the Schedule, Order, Electrical and Kits page images: no errors, nothing cut off or overlapping.
- Checked the message against the workbook and the request: all requested tabs are present, and the missing breaker part numbers are openly flagged because the survey gives no panel make.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Auxiliary heat: 16 of 18 dwellings fall short at -10°F with the heat pump running; only RM-09 and HG-05 do not (capacity about 27,800 vs 26,100 and 22,900 vs 20,200 Btu/h). Load = current 5°F loss x 80/65; capacity from the Kestrel tables at lowest logged EWT minus 2°F, corrected for flow, airflow and antifreeze. Gas wall heaters cover the auxiliary shortfall at RM-03 and RM-07.
   - The work **agrees**
2. Emergency heat (current 5°F loss x 70/65, heat pump off): every dwelling needs a source. RM-03 is covered by its 28,000 Btu/h gas wall heater (load 25,850), so no kit. RM-04 keeps its existing HK-B15 (34,350 vs 49,130). HG-06 keeps its HK-A10 but needs the dead element replaced. The other 15 need a new kit.
   - The work **agrees**
3. Kits by dwelling: HK-A10 at RM-01, HG-01, HG-02, HG-03, HG-05, HG-07; HK-B05 at RM-07 (gas heater carries 20,000 of 33,400); HK-B10 at RM-09; HK-B15 at RM-05, RM-06, HG-04, HG-08; HK-C15 at RM-02, RM-08; HK-C20 at RM-10. Harbor Grove is 208 V, so each element gives 3.6 kW (12,280 Btu/h); that is why HG-04 and HG-08 need 15 kW-size kits.
   - The work **agrees**
4. Order totals: HK-A10 x6, HK-B05 x1, HK-B10 x1, HK-B15 x4, HK-C15 x2, HK-C20 x1 (15 kits), plus HK-E48 element x1 for HG-06. Kits for RM-06, RM-08 and HG-04 are ordered and held in stores.
   - The work **agrees**
5. AUX LIMIT: 2 at RM-02 and RM-10; 0 at RM-07, RM-09 and HG-05; 1 at all other dwellings with a kit, including RM-04 (found at 3). AUX LOCKOUT (balance point rounded up to 5°F): 20°F at RM-01, 02, 04, 05, 06, 10 and HG-03; 15°F at RM-08, HG-01, 02, 04, 07, 08; 5°F at HG-06; not applicable at RM-03, RM-07, RM-09, HG-05.
   - The work **differs, and the work is right**: Limits match; it gives RM-07, RM-09 and HG-05 valid lockouts, noting they have no effect at limit 0.
6. Electrical work: RM-06 is 3.7 kW short (14.4 needed, 10.7 available), HG-04 is 2.3 kW short (10.8 needed, 8.5 available), RM-08 has the kW but is 2 breaker spaces short (needs 4, has 2, no tandems). HG-03 fits but needs heavier wire and a 45 A breaker in place of 25 A on 10 AWG.
   - The work **agrees**
7. Winter move list trigger temperatures (balance points): RM-06 about 17°F, RM-08 about 11°F, HG-04 about 13°F.
   - The work **agrees**
8. Added cooling at 97°F: one 8,000 Btu/h loaner each at RM-10 (about 5,000 Btu/h short), HG-02 (about 2,600 short) and HG-07 (about 2,900 short), 3 of the 6 in stock. HG-02 also needs its blower tap raised, as 645 cfm is under the 700 cfm kit minimum; it stays more than 1,000 Btu/h short on cooling afterwards.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
