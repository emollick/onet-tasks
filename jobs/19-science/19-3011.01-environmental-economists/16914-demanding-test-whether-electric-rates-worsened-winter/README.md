# Test whether electric rates worsened winter smoke

[All jobs](../../../README.md) › [Science](../../README.md) › [Environmental Economists](../README.md) › demanding assignment for O\*NET task 16914

> **O\*NET task:** Conduct research to study the relationships among environmental problems and patterns of economic production and consumption.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find out how far a utility's rate increases pushed homes to burn wood, and how much of the rise in winter air pollution that explains. |
|:---|:---|
| Employer (invented) | Table Rock Power, Medford, OR |
| To hand over | Word memo of up to four pages and Excel workbook, with any analysis script |
| Time a person needs from scratch | **56 hours** (three estimates: 54, 56, 60) |
| Left for a person after the AI | **85 minutes**, so 97.5% of a person's time is saved (three judges: 80 minutes, 85 minutes, 85 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Table Rock Power | Service ticket RA-2026-0417**  
> **Opened:** Monday, August 10, 2026  
> **Requested by:** Mei Hawkins, Regulatory Affairs, Medford  
> **Assigned to:** Environmental economics  
> **Due:** Friday, August 28, 2026  
> **Subject:** Are our rates making winter smoke worse?
>
> Hi! This is the wood smoke one I kept mentioning in the hallway. Sorry it took a while, I was waiting on data from about five people.
>
> Short version: Walter Kaplan gave the county's Air Quality Advisory Committee a one-page handout in June saying our rate increases pushed people back to wood stoves and that's why winter PM2.5 in Medford is up. Vernon Salazar, who chairs the committee, asked us straight out whether we agree. Bradley Perry is answering in person on September 10 and needs real research behind him, whichever way it comes out. If Walter's right, we say so.
>
> What I think we need to know:
>
> - When our price goes up, how much less electricity do homes use in winter, and how much of that is people lighting the stove instead?
> - How much extra wood and PM2.5 does that come to, and how much of the change in winter PM2.5 does it explain? Walter compares the first three winters (2016-17 to 2018-19) with the last three (2023-24 to 2025-26), so please use the same ones.
> - Where do the mills fit? Somebody always asks about the mills.
> - How sure are we?
>
> Oh, and Bradley will get asked about each of Walter's points, so please cover those too.
>
> What I need back:
>
> 1. A memo to Bradley in Word, four pages at most including charts. He's sharp but he isn't an economist, and he'll probably forward it to Vernon, so write it with that in mind.
> 2. An Excel workbook with the estimates and the steps from price to PM2.5, so Joseph Gomez in Load Research can follow how you got there and change an assumption if he wants to. If you ran the statistics in code, send the script too.
>
> Everything I have is in the attachments: the handout, our tariff history, winter bills for Joseph's research panel, the heating survey, Hassan's rebate export, the county's monitor data and emission inventory, weather, mill numbers and prices. The email thread says who sent what. There's no budget for new data, so please work with these and use your own judgment on anything they don't cover, like stove numbers. Just tell us what you used.
>
> Thank you!! I owe you a coffee.
>
> Mei

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_wood\_smoke\_data\_pulls.eml](inputs/RE_wood_smoke_data_pulls.eml) · email, 3 KB
- [aqma\_pm25\_emission\_inventory.xlsx](inputs/aqma_pm25_emission_inventory.xlsx) · Excel workbook, 8 KB
- [forest\_products\_activity\_2016-2025.xlsx](inputs/forest_products_activity_2016-2025.xlsx) · Excel workbook, 16 KB
- [home\_energy\_rebates\_export.xlsx](inputs/home_energy_rebates_export.xlsx) · Excel workbook, 151 KB
- [home\_heating\_survey\_2019\_2025.xlsx](inputs/home_heating_survey_2019_2025.xlsx) · Excel workbook, 64 KB
- [kaplan\_handout\_rates\_and\_smoke.pdf](inputs/kaplan_handout_rates_and_smoke.pdf) · PDF, 60 KB
- [lr\_panel\_premises.xlsx](inputs/lr_panel_premises.xlsx) · Excel workbook, 61 KB
- [lr\_panel\_winter\_bills\_2016-2026.csv](inputs/lr_panel_winter_bills_2016-2026.csv) · CSV table, 1.7 MB
- [medford\_pm25\_daily\_nov-feb.csv](inputs/medford_pm25_daily_nov-feb.csv) · CSV table, 48 KB
- [price\_series\_monthly.csv](inputs/price_series_monthly.csv) · CSV table, 3 KB
- [residential\_tariff\_history.pdf](inputs/residential_tariff_history.pdf) · PDF, 6 KB
- [weather\_daily\_nov-mar.csv](inputs/weather_daily_nov-mar.csv) · CSV table, 44 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [wood\_smoke\_analysis.py](output/wood_smoke_analysis.py) · Python code, 28 KB
- [wood\_smoke\_memo.docx](output/wood_smoke_memo.docx) · Word document, 206 KB
- [wood\_smoke\_workbook.xlsx](output/wood_smoke_workbook.xlsx) · Excel workbook, 150 KB

wood\_smoke\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="wood_smoke_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="wood_smoke_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Mei, the memo to Bradley (four pages), the workbook for Joseph and the statistics script are done.
>
> **Answer:** Walter is right that higher rates push some heat onto wood stoves, but that explains only a small part of the rise he shows. Rates added about 0.4 µg/m³ to Medford's winter PM2.5, with a likely range of 0.2 to 0.6. That is about 8% of the 4.5 rise between his two periods.
>
> - **When our price goes up:** a 10% rise after inflation cuts winter use 4.3% in electrically heated homes with a stove. About 70% of that cut is heat moved to the stove. Electrically heated homes without a stove cut 1.3%.
> - **Extra wood:** this comes to about 790 cords a winter in the Medford area.
> - **What drove most of the rise:** the county's new monitor reads higher (2.3), there were more fire-smoke days (1.6), and the weather was stiller and colder (1.1). Everything else nets to −0.5, which includes our +0.4.
> - **Mills:** Walter is right that they aren't the cause. Their cuts took about 0.6 off.
> - **Illinois Valley:** this is Walter's strongest ground. We estimate about 3,000 extra cords a winter across the West, but the county has no monitor there, so we can't say what it did to the air.
>
> **What Bradley should be ready for**
> - **Inflation:** if homes react to the price on the bill and ignore inflation, the effect is about 1.1, a quarter of the rise.
> - **The smaller rise:** with fire days and the monitor change taken out, the rise is only 0.6, and 0.4 is a big share of that. The memo says so.
> - **Medford homes:** Valley prices moved too little to test them separately, so we assume they react as West homes did.
>
> **Please check before September 10**
> 1. **Leilani:** does the county have corrected readings for the new monitor? I believe EPA issued a correction for that model, but I couldn't confirm it from here.
> 2. **Someone with the EPA tables:** the stove efficiency and emission factors are from general knowledge, not your files. Please check them before anyone quotes them.
> 3. **Hassan and Joseph:** the rebate export lists about 1,600 homes with heat pumps, but the panel implies about 11,700. This doesn't affect the Medford answer, but don't quote total wood savings from the program until it's sorted out.
>
> Joseph can change any yellow cell on the Assumptions sheet and the result updates. The 0.2 to 0.6 range comes from the script and won't update. I dated the memo August 28, the ticket's due date.
>
> Files are in output/:
> - wood_smoke_memo.docx
> - wood_smoke_workbook.xlsx
> - wood_smoke_analysis.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **80 minutes**. The Medford answer is sound, clear and honest about doubt. But the ready-made quote makes an unsupported claim about the Illinois Valley, and the memo wrongly says no monitor exists there. Committee members from that area would notice.
  - Correct the claim that Josephine County has no air monitor, in memo and workbook; say the county office holds no data and existing federal readings should be requested. (25 minutes)
  - Rewrite the last sentence of the ready-made quote so the bigger wood effect refers to the whole West rate area, not the Illinois Valley, which was never estimated separately. (10 minutes)
  - Add the smoke released by the extra wood in the West, roughly 45 tons or more a winter, to the memo and workbook, with its uncertainty stated. (30 minutes)
  - Tell readers the county's table also shows home wood smoke falling, and explain how that fits with rates adding some wood burning. (15 minutes)
- **85 minutes** (counts). The main Medford answer is sound and well supported. But the memo will be forwarded to the committee, and its Illinois Valley statements are wrong or unsupported, while an awkward county figure goes unmentioned. Those need fixing first.
  - Correct the claim that Josephine County has no air monitor, wherever it appears, and ask for the existing Cave Junction and Grants Pass readings instead of a new monitor. (25 minutes)
  - Rewrite the ready-made quote for Vernon so the larger wood effect is claimed for the whole West rate area, not the Illinois Valley, which was never estimated separately. (10 minutes)
  - Say openly that the county's own table shows home wood smoke falling, and explain how that fits with rates adding some wood burning. (25 minutes)
  - Add the tons of fine-particle pollution released by the extra wood burned in the West, in both the memo and the workbook. (25 minutes)
- **85 minutes**. The main Medford answer is sound, clear and well supported. But the memo will be forwarded to an air quality committee with Illinois Valley members, and its statements about that area are partly wrong or incomplete.
  - Correct the statements that Josephine County has no air monitor, in the memo and workbook, and ask for existing Cave Junction and Grants Pass readings instead of a temporary monitor. (25 minutes)
  - Reword the ready-made quote for Vernon so the larger wood effect is claimed for the whole West rate area, not for the Illinois Valley alone. (10 minutes)
  - Say that the county's own table shows home wood smoke falling slightly, and explain how that fits with rates adding some wood burning. (20 minutes)
  - Add the tons of fine-particle pollution released by the extra wood burned in the West, in the memo and workbook, since the request asked for it. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says no air monitor exists in Josephine County and asks for a temporary one. The county said only that its office holds no data. EPA lists long-running fine-particle monitors in Cave Junction and Grants Pass, so existing data should be requested. *(fact or figure)*
2. The ready-made quote for Vernon says the wood effect is bigger in the Illinois Valley. The estimate covers the whole West area, mostly Grants Pass, and page 3 says the Illinois Valley could not be separated. A rough split gives fewer extra cords than Medford. *(reasoning or advice)*
3. The memo cites county emission cuts at mills and in vehicle exhaust but omits that the same table shows home wood smoke falling, by more than vehicles. That appears to contradict its finding that rates added wood smoke and needed explaining. *(missing)*
4. The request asked how much fine-particle pollution the extra wood makes. For the West, where most of the extra burning is, the memo stops at 3,000 cords. Tons released need no air monitor; its own factors give about 45 or more a winter. *(missing)*

Slips that would do no harm:

1. The 3,000-cord West figure is labelled as before heat pump savings, but it starts from electricity use already lowered by new heat pumps. Excluding those homes' later bills gives about 3,240 cords, and the survey cross-check becomes 0.20 instead of 0.18. *(reasoning or advice)*
2. The note under Figure 1 says dropping winter 2018-19 does not change the stove result. The stove-home cut per 10 percent price rise goes from 4.3 to about 4.8 percent; only the gap between stove and no-stove homes holds steady. *(wording)*

The verdict: The Medford answer is sound and clearly explained: rates added a little smoke, while the monitor change, fires and weather drove most of the rise. The Illinois Valley part is unreliable, wrongly saying no monitors exist, and the memo omits the county's reported fall in wood smoke.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | about the same | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It isolates the true price effect and shows that the monitor change, fire days and weather, not rates, drove most of the reported rise. | It separates the new monitor, fire smoke and weather from the rate effect, giving a fair, usable answer of about 8 percent with a range. | It separates the monitor change, fire smoke and weather from the rate effect, and gives a clear, fair, traceable answer on Medford. |
| What holds it back | The ready-made quote overstates what is known about the Illinois Valley, and the memo wrongly implies no monitor data exist there. | The ready-made quote claims a bigger wood effect in the Illinois Valley, which the analysis never isolated, and wrongly implies no air monitoring exists there. | The Illinois Valley message overreaches: the ready-made quote claims a bigger effect there without support, and the memo wrongly says no monitor exists. |
| Why this grade | The main answer is sound, fair to the critic and traceable step by step. It catches data traps many professionals would miss. The Illinois Valley wording needs correcting before the meeting, but the Medford conclusion stands. | It answers the main question soundly, catches the data traps in the handout, admits what could hurt the company, and gives a workbook others can adjust. The Illinois Valley statements need correcting before the meeting, but the Medford answer stands. | The main Medford answer is sound, well explained and honest about doubt, with a workbook that can be adjusted. The Illinois Valley lines, and the silence on falling wood smoke, need fixing before the public meeting. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the script on inputs/: it finishes cleanly, and its bills, elasticities, PM2.5 split, 788.7 cords and 0.372 µg/m³ match the workbook and memo
- Checked tariffs, Schedules 91/95/98 and the West credit start date against the PDF: correct, and all 47,435 bills rebuild to within 2 cents
- Checked Walter's figures (11.3/16.4, 9.8/14.3, 0.96, 1.6/2.7, 57%, 5/31) against the data: the memo's verdicts hold
- Checked the monitor overlap (39 days, +2.26, 38 higher), fire days (11 to 40) and weather split: correct
- Checked survey unit conversions, weighted cords (1.65 to 1.93), share burning and cost-reason figures: correct
- Recalculated the workbook in LibreOffice after changing inputs (stove response, wood-home response, inflation switch, flat 10% rise, inventory tie, rick size): results update and there are no errors
- Checked mill and inventory figures: 1,348 to 866, 47%, 10% and 0.55 µg/m³ are right, but the inventory's fall in wood smoke is not mentioned in the memo
- Recomputed West cords using homes without a rebated heat pump: 3,261 against the stated 3,023
- Looked at all four memo pages: within the page limit, and the charts are readable and match the numbers

Inspector 2:

- Ran wood\_smoke\_analysis.py on inputs/: it completes and reproduces the memo and workbook figures (0.372 µg/m³, 789 cords, 325 lb/day, 8.4%, 90% range 0.20 to 0.56).
- Rebuilt all 47,435 bills from the tariff sheets: largest error is under 2 cents, so prices, adjustments and the West exchange-credit timing are right.
- Recalculated the workbook in LibreOffice with the yellow cells changed (10% price rise, nominal prices, weaker response with no inventory tie): column B updates, column C holds, no formula errors.
- Checked every Kaplan point against the source files (11.3/16.4 cents, 9.8/14.3, correlation 0.96, 1.6/2.7 cords, 264 of 461, 5/31 advisory days): the arithmetic verdicts are correct.
- Checked the monitor overlap (39 days, 38 higher, +2.26), fire days (11 to 40), the weather regression and the decomposition: they match and sum to 4.45.
- Checked survey unit conversion, weighting, the West/Valley survey comparison and the heat pump effect: they match the memo.
- Compared the memo's Josephine County monitor statement with the county's inventory note and EPA's public AQS monitor list: the statement is wrong.
- Counted Illinois Valley panel homes by ZIP and ran the submission's own model and cords chain on them: a usable estimate results.
- Viewed all four memo pages: within the page limit, charts readable and consistent with the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures were computed from the input files. Winters are named by both years. 'First three' is 2016-17 to 2018-19 and 'last three' is 2023-24 to 2025-26. A worker's figures will differ somewhat with reasonable choices, so use the accepted ranges in the criteria.
   - The work **agrees**
2. 1. PRICES. All-in price above 1,000 kWh, including Schedules 91, 95 and 98, in December 2025 dollars. Valley: about 15.5 to 17.6 cents, up 48% nominal and 13% real. West: about 10.9 to 17.6 cents, up 111% nominal and 62% real. First 1,000 kWh: up about 28% real in the Valley and 26% real in the West. The tariff reproduces every bill to the cent. Walter's 45% is the base Valley charge before inflation and adjustments.
   - The work **agrees**
3. 2. RESPONSE OF ELECTRICITY USE. Method: log of kWh per 30 days on log real price at each home's 2016-19 usage level, with home effects, area-by-month effects and heat-type-by-month effects, electric-heat homes only. Post-heat-pump months, fire-loss homes and solar months are dropped.<br>- Extra response of homes with a wood device: -0.29 (standard error 0.02 clustered by area, group and winter; 0.035 clustered by home). Using the same price as an instrument for the actual price step gives -0.36.<br>- Own response estimated separately: -0.17 for homes without wood and -0.46 for homes with wood. About two thirds of the response is therefore stove use.<br>- With heat pumps left in: the extra response is -0.45 (-0.58 with the instrument) and the total for wood homes is -0.62.<br>- Controlling for heat pumps with an after-installation indicator instead of dropping them gives -0.30.<br>- Simple regressions: +0.38 on the actual price step, -0.50 on real average price, -0.18 on nominal average price without year effects. None of these is usable.<br>- Average price with the same fix gives an extra response of -0.7 to -0.8. This is acceptable if defended, but it moves more of the effect into the Valley: about 34 tons in the airshed and 61 in the West, or about 0.4-0.5 ug/m3 at Medford. When both prices are entered together, the marginal price explains homes with wood better, and the survey's West-Valley gap also fits it better.
   - The work **agrees**
4. 3. FROM kWh TO WOOD TO PM2.5, last three winters, using responses of -0.29 to -0.36. Electric homes with wood:<br>- Medford airshed: about 7,000 homes, 245-310 kWh per home per winter (3.9-4.9%), 1.7-2.1 GWh, 680-850 cords, 10-13 tons PM2.5.<br>- Valley outside the airshed: about 3,200 homes, 0.8-1.0 GWh, 5-7 tons.<br>- West: about 10,100 homes, 705-895 kWh per home (14-18%), 7.1-9.1 GWh, 2,600-3,400 cords, 42-54 tons.<br>- The West has about 73% of the extra PM2.5.<br>Factors used: 3,412 Btu/kWh; heat pump performance 2.6; 20 million Btu per cord; efficiency 54% uncertified, 70% certified, 45% fireplace, 78% pellet; 1.35 tons per cord; emission factors 30.6 lb/ton uncertified, 17 certified, 30 fireplace, 4 pellet (EPA AP-42 values or close to them). Other published values are fine if stated. The bills cover about 120 days a winter.
   - The work **differs, and the work is right**: Energy and cords match; Medford smoke is higher because it is scaled to the county inventory, disclosed. West tons omitted.
5. 4. MEDFORD MONITOR. Raw winter averages: 9.83 in the first three and 14.28 in the last three, a rise of 4.45 ug/m3.<br>- Monitor change: 39 overlap days average 9.74 on the filter sampler and 12.01 on the continuous, a ratio of 1.23. The fitted line is filter = -0.28 + 0.83 x continuous. Putting the late winters on the filter basis leaves a rise of about 1.8, so the monitor accounts for about 2.6-2.7.<br>- Fire days: removing flagged RT and IM days leaves a rise of about 0.6.<br>- Weather: after adjusting for heating degree days, ventilation index, month and weekend, the change is about -4% or -0.5 ug/m3 (standard error about 0.2). Using wind speed instead of the ventilation index gives about zero. There is no clear underlying increase.<br>Steps may be done in a different order, which changes the size of each part slightly.
   - The work **agrees**
6. 5. EFFECT OF RATES AT MEDFORD. 10-13 tons over 120 days is 170-215 lb/day. Divided by 8,730 lb/day of winter emissions, that is 2.0-2.5%. Applied to about 9.5-11.6 ug/m3 less a background of 2-3, it gives 0.13-0.24 ug/m3, central about 0.17, or about 4% of the raw rise. A sensible full range is about 0.1-0.3. Applying territory-wide tons (about 66) to the Medford inventory gives about 0.9 and is wrong. An effect this small sits inside the noise of the adjusted trend, so the monitor neither confirms nor rules it out.
   - The work **differs, and the work is right**: 0.4 versus about 0.17: inventory scaling and no background subtracted. Both choices defensible; memo discloses 0.2 without scaling.
7. 6. MILLS, in-airshed only. PM2.5 averaged about 245 tons in 2016-18 and 153 in 2023-25, down 38%. Bear Creek Veneer closed in February 2022 and Agate Fiberboard added controls in January 2023. Volume fell 46% for veneer and plywood, 15% for MDF and 16% for lumber. Sales in dollars fell only 6%, which reflects prices. The inventory shows 1,348 to 866 lb/day in winter, or about -0.35 ug/m3. Walter is right that the mills did not cause a rise.
   - The work **agrees**
8. 7. SURVEY. Walter's 1.6 to 2.7 is the plain average of numbers in mixed units. Converted and weighted, wood burners averaged about 1.7 cords in winter 2018-19 and 1.9-2.0 in 2024-25, which was a colder winter (2,863 against 2,563 heating degree days). For electric homes with wood that answered both waves, the West-minus-Valley change is +0.04 cord (se 0.09) with heat pump homes included and +0.27 (se 0.10) without them. The billing estimate predicts about 0.15-0.2. West homes that installed a heat pump cut wood use by about 0.3 cord while other West homes added about 0.5, a gap of about 0.8 cord per home. Across about 3,500 such homes that is roughly 2,700 cords, about the same size as the West price effect. This comparison is descriptive, since homes chose to take the rebate.
   - The work **agrees**
9. 8. ANSWER TO WALTER'S POINTS. Rates up 45%: true in nominal terms for the Valley, about 13% real. PM2.5 up 45%: true as reported, but mostly the instrument, fire days and weather. Correlation of 0.96: two rising series over ten winters, with a monitor change in the middle. Cords: mixed units. 57% cite cost: believable and consistent with some switching, but asked once and not a measure of change. Advisory days 5 to 31: called using a monitor that reads about 23% higher, in more stagnant winters. Mills: agreed.
   - The work **agrees**
10. 9. BOTTOM LINE. Higher prices do move homes with stoves from electricity to wood. In Medford this added roughly 0.1-0.3 ug/m3, a small part of the reported rise. The larger effect, about 40-55 tons a winter before counting heat pumps, is in the West, and the files hold no air monitoring there.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Heat pumps look like stove switching. The rebate export (home\_energy\_rebates\_export.xlsx) has to be matched to the bills and premise file. Heat pumps went mostly to West homes with resistance heat and a stove while West prices were rising. They lower kWh, which inflates the billing estimate, and they lower wood use, which hides the effect in the survey. A professional removes them from both, and the two sources then agree.
- The price shock and the monitor are in different places. The tariff history shows that the big real increase was in the West. The boundary sheet in the inventory shows that the West and six Valley ZIP codes are outside the Medford airshed. The estimate comes mostly from the West, but only in-airshed homes can affect the Medford monitor. The West effect is a finding in its own right, and Vernon's email asks about it.
- Most of the PM2.5 rise is not smoke from stoves. The Medford file switches from a filter sampler (method 145) to a Teledyne T640 (method 236), an instrument known to read high. The 39 overlap days give the correction. Flagged fire days and more stagnant winters account for most of the rest. The added advisory days are partly a product of the same monitor change.
- The price on a bill depends on usage. With a two-step rate, high use puts a home on the higher price, so a simple regression gives a positive or badly distorted response. Prices must be held at a fixed usage level and put in real terms. The Valley increase of 48% all-in is only about 13% after inflation.
- The path from kWh to PM2.5 needs outside knowledge: heat in a cord, stove efficiency, heat pump performance, cord weight, emission factors by device, background PM2.5, and the need to use winter-day rather than annual emissions. None of these values is in the files.
- The survey changed its question. The 2019 wave asked for full cords. The 2025 wave let people answer in ricks, pickup loads or cords, and the amounts were not edited. Walter's 1.6 to 2.7 comparison mixes units. The stated reason (57% say cost of electricity) was asked only in 2025 and shows why people say they burn wood, not how much more they burn.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Prices are built from the tariff, adjusted for inflation, and held at a fixed usage level for each home. | Uses the tariff sheets with the CPI series. Finds that the real price above 1,000 kWh rose about 13% in the Valley (accept 9-18%) and about 60% in the West (accept 53-68%), first three winters to last three. Says why the price on each actual bill cannot be used: in a two-step rate, using more power itself raises the price paid. Avoids it by pricing each home at its early or typical usage, or with an instrument built that way. |
| c2 | 10 | The stove-switching response is estimated against electric homes without a wood device and falls in the right range. | Reports separate responses for electric-heat homes with and without a wood device. The extra response of homes with wood is about -0.3, meaning a 10% real price rise cuts use about 3% more (accept -0.22 to -0.42). Total response of wood homes is about -0.45 (accept -0.35 to -0.55). Says roughly two thirds of the drop is stove use (accept 55-85%) and the rest is ordinary cutting back. If average price is used instead, accept an extra response of -0.6 to -0.95 when that choice is stated and defended. |
| c3 | 9 | Subsidized heat pumps are separated from stove switching in the electricity estimate. | Matches paid heat pump rebates to the panel by premise ID and drops or controls for months after installation. Recognizes that they were concentrated in West homes with electric resistance heat and a stove (about 45% of those, against about 14% in the Valley) at the same time West prices rose. Shows or states that leaving them in overstates switching by roughly half (about -0.45 instead of -0.3). |
| c4 | 7 | The survey is used as a second check and reconciled with the billing result. | Converts ricks/face cords (one third of a cord) and pickup loads (about 0.3-0.5 cord) before comparing waves. Follows the same homes across both waves and compares West with Valley. Finds that the West-minus-Valley change for electric homes with wood is near zero (about 0.04 cord) with heat pump homes included, and about 0.25 cord (accept 0.15-0.40) once they are removed. Says this agrees with the billing estimate. |
| c5 | 9 | Lost electricity is converted to wood and PM2.5 with sound, stated factors. | Uses a stated heat content (about 17-26 million Btu per cord), stove efficiency (about 50-60% uncertified, 65-75% certified), cord weight (about 1.2-2.0 tons) and emission factors that differ by device (uncertified about 25-35 lb/ton, certified about 12-22, pellets about 2-9). Allows for heat pump homes losing 2-3 units of heat per kWh. Result for homes in the Medford airshed is about 10-13 tons of PM2.5 per winter (accept 5-20) and for the West about 42-54 tons (accept 25-80). |
| c6 | 10 | Extra smoke is placed where it occurs, so only homes inside the Medford airshed count toward the Medford monitor. | Uses the ZIP boundary table. Counts only in-AQMA homes (about 7,000 electric homes with wood) toward the Medford monitor. Shows that most of the extra smoke, about 70-75% (accept more than 50%), is in the West area, outside the airshed, because the price rise and the share of wood homes were largest there. |
| c7 | 8 | The November 2021 monitor change is measured from the overlap days and removed from the PM2.5 comparison. | Uses the 39 days when both instruments ran (winter 2021-22). The new continuous monitor reads about 23% higher (accept 18-28%; averages 12.0 against 9.7). Says this accounts for about 2.6-2.7 of the 4.45 ug/m3 rise (accept 2.2-3.1), leaving about 1.8. |
| c8 | 6 | Fire-smoke days and weather are dealt with before drawing a conclusion about the Medford trend. | Removes or separately accounts for days flagged RT and IM (about 11 in the first three winters, about 40 in the last three), which brings the rise to about 0.6 ug/m3 (accept 0.2-1.0). Adjusts for temperature and ventilation, since the last three winters were more stagnant. Concludes there is no clear underlying increase (adjusted change between about -1.0 and +0.5 ug/m3). |
| c9 | 7 | The effect of rates on Medford winter PM2.5 is scaled from winter-day emissions above a background level. | Compares the extra tons, as lb/day over the winter, with the winter lb/day column of the inventory (about 8,730 lb/day in 2023), not annual tons. Applies that share, about 2%, to PM2.5 above a regional background of about 2-4 ug/m3. Gets about 0.15-0.2 ug/m3 (accept 0.08-0.30; up to 0.5 if average price was used), or about 3-5% of the raw rise. |
| c10 | 5 | The mills are sized using emissions and physical volume rather than sales dollars. | In-airshed mill PM2.5 fell about 38% (accept 33-42%), from about 245 to about 153 tons a year. This lowers winter PM2.5 by roughly 0.3-0.4 ug/m3 (accept 0.2-0.6), more than the rates added. Leaves out Kerby Stud, which is outside the airshed, and does not read sales dollars as output. |
| c11 | 7 | Uncertainty is stated honestly, including what ten winters of data cannot show. | Gives a range for the final Medford figure that combines the statistical estimate with the stove and emission assumptions. Says the 0.96 correlation across ten winters proves little, because both series trend upward and the monitor changed along the way. Says an effect this small could not be seen directly at the monitor. Recognizes that prices vary only by area, usage step and winter, so errors are clustered at that level or the small number of price paths is named as a limit. |
| c12 | 7 | The answer to Bradley is direct, fair to Walter, and does not clear the company everywhere. | Says near the top that Walter is right that higher prices move some homes to wood, but that rates explain only a small part of the Medford rise. Says plainly that the larger effect is in the West, including the Illinois Valley, and that no monitor data in hand can show what it did to air there. Notes that the rebated heat pumps cut wood use in the West by an amount of similar size to the price effect (about 0.7-0.8 cord per home), or at least that they work the other way. |
| c13 | 4 | A non-economist could use the memo in front of the committee without help. | Four pages or fewer. The answer comes first, terms are explained in plain words, and at least one clear chart breaks down the 4.45 ug/m3 rise or compares Valley with West. Every claim in the handout gets a specific reply: rates up 45%, PM2.5 up 45%, correlation, cords, stated reasons, advisory days and mills. The reply on advisory days notes they are called from a monitor that now reads higher. |
| c14 | 3 | The workbook lets Joseph change an assumption and see the PM2.5 result change. | The steps from price response to kWh, cords, tons and ug/m3 are live formulas tied to a labeled set of assumptions with sources. Changing stove efficiency or the price response changes the final figure. No error cells. |

Fatal mistakes:

- Tells Bradley that rate increases caused most or all of the rise in Medford winter PM2.5.
- Tells Bradley that higher prices have no effect on wood burning anywhere in the territory, or that the company is fully cleared.
- Reports the rise at the Medford monitor as a real worsening of the air, with no mention that the instrument changed in November 2021.
- Invents data or results, such as monitor readings for the West area, and presents them as coming from the files.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
