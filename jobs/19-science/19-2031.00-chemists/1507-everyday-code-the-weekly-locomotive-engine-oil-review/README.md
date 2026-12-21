# Code the weekly locomotive engine oil review

[All jobs](../../../README.md) › [Science](../../README.md) › [Chemists](../README.md) › everyday assignment for O\*NET task 1507

> **O\*NET task:** Compile and analyze test information to determine process or equipment operating efficiency or to diagnose malfunctions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review one week of locomotive engine oil results, code all 72 units, diagnose the faults and tell the shops what to do. |
|:---|:---|
| Employer (invented) | Allegheny & Tidewater Railway, Materials & Test Laboratory, Roanoke, VA |
| To hand over | Excel workbook (OA-2026-11) with Action List, All Units and Open Items sheets |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Amanda Fontenot  
> **To:** Jin Berry  
> **Date:** Monday, March 16, 2026, 7:52 AM  
> **Subject:** Engine oil review for week 11
>
> Good morning Jin,
>
> I hope you had a good weekend. Thank you for picking up the engine oil review while Yasmin is at the ASTM meetings. I know your own bench is full this week, and I appreciate it.
>
> Last week's run is finished. Marcus has exported the spectrometer results and Ebony has her bench results in. There are 72 units, and I've attached everything you need, including the prior samples for those units and Donna's note on where the shops stand with last week's list.
>
> Please put together OA-2026-11 as an Excel workbook, for the week ending 3/14, laid out like Yasmin's OA-2026-10:
>
> - Action List, with every unit that isn't normal, most urgent first, and for each one the results behind the code, the trend, the probable cause and what the shop should do
> - All Units, with all 72 coded and the caution and critical results shaded
> - Open Items, with everything still open from OA-2026-10 and earlier brought up to date
>
> Code the units by LP-07. It goes to Gerald Olson, and he works straight from the Action List on his Tuesday morning call with the shops, so please write the instructions so a foreman can act on them. If you see anything that reaches past a single unit, put it on the Action List too so he doesn't miss it.
>
> I'd like to send it to Gerald by the end of the day today.
>
> Thanks so much, Jin. I'm glad it's in your hands.
>
> Amanda
>
> Amanda Fontenot  
> Laboratory Manager, Materials & Test Laboratory  
> Allegheny & Tidewater Railway, Roanoke, VA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LP-07\_engine\_oil\_review\_guide.pdf](inputs/LP-07_engine_oil_review_guide.pdf) · PDF, 6 KB
- [OA-2026-10\_engine\_oil\_review.xlsx](inputs/OA-2026-10_engine_oil_review.xlsx) · Excel workbook, 17 KB
- [bench\_physicals\_wk11.xlsx](inputs/bench_physicals_wk11.xlsx) · Excel workbook, 9 KB
- [locomotive\_roster.xlsx](inputs/locomotive_roster.xlsx) · Excel workbook, 13 KB
- [oil\_history\_prior\_samples.xlsx](inputs/oil_history_prior_samples.xlsx) · Excel workbook, 50 KB
- [sample\_log\_wk11.csv](inputs/sample_log_wk11.csv) · CSV table, 6 KB
- [shop\_status\_OA-2026-10.eml](inputs/shop_status_OA-2026-10.eml) · email, 1 KB
- [spectrometer\_export\_wk11.csv](inputs/spectrometer_export_wk11.csv) · CSV table, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OA-2026-11\_engine\_oil\_review.xlsx](output/OA-2026-11_engine_oil_review.xlsx) · Excel workbook, 24 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Amanda,
>
> OA-2026-11 is ready to send to Gerald. All 72 units are coded: H 3, S 5, C 2, W 7, N 55.
>
> **Wrong oil at Portsmouth.** This is the first line of the Action List because it reaches past a single unit.
> - 3308, 4044 and 6614 all show zinc, and our oil is zinc free. All three were last topped off at Portsmouth between 3/5 and 3/7.
> - The log for 6614 says it was filled from a tote with the bulk pump down. The log doesn't name the tote for the other two, but their results work out to the same oil.
> - Zinc attacks the silver wrist pin bearings in the EMD engines. The tote should be tagged out on Tuesday's call.
> - We have only seen last week's samples, so Portsmouth needs to list every unit topped off there since 3/3.
>
> **Holds**
> - **3317, Bluefield:** silver 2.6, a wrist pin bearing failing.
> - **4052, Bluefield:** cooling water in the oil.
> - **9127, Portsmouth:** fuel 6.4%.
>
> **Shop within 3 days:** 6620, 7009, 3341, 2733 and 9119.
> - **6620** went back on the road 3/11 after its injector repair, and fuel was already at 2.3% on 3/13. Gerald should take it first of the five.
> - **9119** looks normal as measured. It took 148 gallons of make-up oil, and the LP-07 correction moves it to S. Both sets of figures are shown.
>
> **Open items**
> - **Closed:** 3329, 3322, 9140 and 2726.
> - **Still open:** 6607, 6620, 4037 and 2741. 2741 missed its 3/14 resample, and Crewe will pull it 3/18.
>
> **My judgment calls**
> - Due dates count from today's issue date: S 3/19, C 3/21, W 3/26.
> - I set 2718 earlier, at 3/20, because its early fuel leak looks like 6620's did.
> - "FLEET" in the code column is my label, not an LP-07 code.
> - I added short notes under the Action List, including two normal units with 184-day oil changes coming due: 7003 on 3/17 and 3337 on 3/29.
>
> The workbook is `output/OA-2026-11_engine_oil_review.xlsx`.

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

- **Nothing**. All 72 engine codes, results and rates match the lab data and the guide. The contaminated oil at Portsmouth is flagged first, instructions are clear enough for a foreman, and last week's open items are correctly updated.
- **Nothing** (counts). All 72 units are coded correctly under the lab's guide. The figures match the source files, the causes fit the evidence, the wrong-oil problem at Portsmouth is flagged, and foremen can follow the instructions. It can go to Gerald today.
- **Nothing**. Recalculating all 72 units gave the same codes and figures. The bad oil at Portsmouth is flagged first, earlier open items are correctly updated, and the instructions are clear enough for a foreman to act on.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 72 locomotives are coded correctly, and the figures match the lab files. The report catches the wrong oil at Portsmouth and the failed repair on 6620, and gives foremen clear, dated instructions. No mistakes were found, and it is ready to send.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It traces high zinc on three units to one wrong-oil tote at Portsmouth and tells the shops exactly how to contain it. | It traces high zinc on three locomotives to one suspect oil tote at Portsmouth and tells the shops exactly how to contain it. | It traces odd zinc readings on three locomotives to one wrong oil supply at Portsmouth and tells every shop how to contain it. |
| What holds it back | Action List cells are dense, with long causes and multi-step instructions in small print that is slow to scan on a live call. | Action List cells are dense and wordier than last week's report, so Gerald must read more on his call. | Action List cells are packed with small, dense text, so Gerald must hunt a little while talking on the call. |
| Why this grade | All 72 units are coded by the lab's rules, with the hidden traps caught: oil top-ups masking wear, a failed repair, harmless copper and silicon, and contaminated oil at one shop. Foremen get clear, dated steps. | All units are coded correctly, including the tricky ones: wear hidden by added oil, a failed repair and harmless copper and silicon. It also catches the shared bad-oil source, and foremen can act on its numbered steps. | All 72 units appear correctly coded, including the tricky oil top-up correction and failed repair. Harmless readings are separated from real faults, and shops get numbered steps with dates. Most professionals would miss something here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 72 units from the raw results and every urgency code matches the lab's guide. The contaminated oil at Portsmouth is caught, open items are current, and foremen can follow the instructions. It can go to Gerald today.
- **Nothing** (counts). I recalculated the limits and trends from the raw lab data and all 72 ratings held up. The wrong-oil problem at Portsmouth leads the list, shop instructions are clear, and earlier open items are correctly updated.
- **Nothing**. I recalculated all 72 units from the lab data and every code matched the guide. The wrong oil at Portsmouth leads the list, the shop instructions are clear, and the open items are correctly updated. It can go to Gerald today.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 72 locomotives are coded correctly under the lab's guide, the wrong oil at Portsmouth is put first, and the shop instructions are clear enough to act on. Checked against the source files, the figures, causes and open items hold up; nothing is wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 72 units are coded correctly, and it traces zinc in three locomotives to one wrong-oil tote at Portsmouth, placed first on the list. | It traces zinc in three units to one wrong-oil tote at Portsmouth and puts the stop-use order first on the Action List. | All 72 codes are right, including the hidden cases, and it traces zinc in three units to one wrong oil tote at Portsmouth. |
| What holds it back | Action List cells are dense and print small, so a superintendent on a call must hunt a little for the key step. | Action List cells are dense with small text, which makes it slower to work from on a live phone call. | Action List cells are long and dense, much wordier than Yasmin's report, which slows someone reading from it on a phone call. |
| Why this grade | I recalculated every code and they all hold, including the hidden cases: the oil-dilution correction, the failed repair and the shared wrong oil. Causes are sound and shop steps are specific. It could go out today. | All 72 engines are coded by the lab's rules, hidden traps such as diluted wear metals and a failed repair are caught, and foremen get numbered steps. Most professionals would miss or under-explain at least one of these. | I recalculated every unit from the raw data and all codes matched. It catches the shared oil problem, the failed repair and the wear masked by added oil, and gives foremen clear numbered steps. Most professionals would miss something. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recoded all 72 units from the spectrometer, bench, roster, history and log files under LP-07 sections 2 to 6: all 72 codes match (H 3, S 5, C 2, W 7, N 55).
- Compared every All Units line (lab number, shop, drawn date, days on oil, elements, bench results) with the inputs: no mismatches.
- Checked the 8 repeat burns against the 10% and 0.3 ppm silver limits: all agree, and the averages shown are right.
- Checked the spectrometer check standards: all within 10% of nominal.
- Checked make-up oil against 20% of sump: only 9119 (x1.361) and 3336 (x1.214) need correction. Both figures are shown and the corrected rates are right.
- Recalculated the rates and trend figures quoted on the Action List for 3317, 4052, 6620, 7009, 3341, 2733, 9119, 3052, 7015, 2729, 4037 and the rest: all match the history.
- Back-calculated the Portsmouth oil from gallons added and zinc rise: about 744, 813 and 843 ppm, consistent with one source. The 8 other units topped off there show normal zinc.
- Compared Na to B ratios on 4052 and 3341 with treated cooling water (about 4.8 against 4.9): the cooling water diagnosis holds.
- Checked Open Items against OA-2026-10, Donna Stephens's note and LP-07 section 7: 3329, 3322, 9140 and 2726 close correctly. 6607, 6620, 2741 and 4037 are correctly carried.
- Checked due dates and the 184-day oil change dates (3052 2/26, 7003 3/17, 7015 3/22, 3337 3/29): all correct.
- Checked cell shading against the limits and looked at all page images: shading is right and the text is readable.
- Checked the message's counts and claims against the workbook: they agree.

Inspector 2:

- Recoded all 72 units independently from the spectrometer export, bench results, roster, sample log and history under LP-07: H 3, S 5, C 2, W 7, N 55. Every code matches.
- 6620 is W on limits alone. The LP-07 rule for a reported repair that comes back at caution makes it S, as submitted.
- Compared every element, bench value, lab number, drawn date, days on oil, shop and limit group on All Units with the inputs: no differences.
- Second burns: all 8 pairs agree within LP-07 limits, the averages are right, and the list of units burned twice is correct.
- Make-up oil correction: only 9119 (x1.361) and 3336 (x1.214) exceed 20% of sump. The corrected figures and resulting codes are right.
- Rates of rise and trend figures on the Action List (3317, 4052, 7009, 3341, 2733, 9119, 3052, 2729, 4037 and others) match the history file.
- Portsmouth zinc: back-calculated make-up oil is about 744, 822 and 843 ppm Zn, which supports the stated 750 to 850. The 8 other units topped off there on 2/25 to 3/2 all have normal zinc.
- Cooling water: the Na to B ratio on 4052 and 3341 is about 4.8, against 4.9 for the treated water in LP-07.
- 184-day oil change dates: 3052 on 2/26, 7003 on 3/17, 7015 on 3/22 and 3337 on 3/29 are correct. No other sampled unit falls due by 3/31.
- Open Items checked against Donna's note, OA-2026-10 and LP-07 section 7: closures of 3329, 3322, 9140 and 2726 are valid, and 6607, 6620, 2741 and 4037 are correctly carried.
- Shading checked cell by cell: caution and critical colors are right, and the over-rate marking matches the legend.
- Viewed the page images: three sheets laid out like OA-2026-10, all readable, with no lost content.
- Counts, units, dates and claims in the cover message agree with the workbook and inputs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Code counts for 72 units under LP-07: H 3, S 5, C 2, W 7, N 55. Follows from averaging the -R burns, limits by engine group, the rate rule on the same oil charge and the make-up correction.
   - The work **agrees**
2. Hold (H): 3317 silver 2.6 ppm (was 0.9), Cu 88 with Pb rising = wrist pin bearing distress (EMD); 4052 Na 81, B 17, water 0.14% = active cooling water leak, Na:B about 4.8 matches treated cooling water; 9127 fuel 6.4%, viscosity 11.7 cSt, level rising with no oil added = fuel leak into the crankcase (GE high pressure fuel system).
   - The work **agrees**
3. Shop (S): 2733 Si 31.2, Al 12.4, Fe 96.5, Cr 15.1 all rising = dirt ingestion through intake air; 3341 Na 52.3 (19.0 ppm/10 d), B 10.8 (3.9), crackle negative = slow cooling water leak with the water boiled off; 7009 Pb 46, Cu 71.4 (18.4 ppm/10 d), Sn 17.1, Fe normal, silver normal = main or connecting rod bearing wear.
   - The work **agrees**
4. 9119 is S only after the make-up correction: 148 gal on a 410 gal sump = 36% added, factor 1.361, so Fe 71.0 becomes 96.6 (20.2 ppm/10 d) and Cr 12.8 becomes 17.4 (3.5). Ring and liner wear with high oil consumption, supported by smoke and stack oil. 3336 also needs correction (52 of 243 gal, factor 1.214) and stays N.
   - The work **agrees**
5. 6620 is S, not W: fuel 2.3% three days after the injector and oil were changed (oil changed 3/10, sampled 3/13), so the reported repair did not cure the leak. LP-07 section 6 makes a returned fault at caution or higher S.
   - The work **agrees**
6. Change oil (C): 3052 viscosity 19.4, insolubles 5.3, oxidation 31.5, TBN 3.9 at 195 days on oil, past the 184-day interval, wear metals below caution; 6614 Zn 41.2.
   - The work **agrees**
7. Issue beyond one unit: 6614 (Zn 41.2), 3308 (Zn 18.3, W) and 4044 (Zn 30.1, N because GE has no zinc limit) were all topped off at Portsmouth 3/5 to 3/7, with P up alongside Zn. Units topped off there through 3/2 have normal Zn. Back-calculation gives about 770 to 840 ppm Zn in the added oil for all three, so wrong (zinc additive) oil at Portsmouth, probably the tote noted in the log. Quarantine and sample it, and trace other units topped off there.
   - The work **agrees**
8. Other W: 2718 fuel 3.1%, viscosity 12.9; 2729 Fe 79.4, slow rise at 155 days; 4037 Cu 41.3, flat with Pb and Sn flat after the 1/22 oil cooler renewal, so cooler leaching rather than bearing; 4061 Fe 45.2 at 15 days, break-in after two power assemblies; 7015 TBN 4.6 at 171 days, oil change due 3/22; 9108 Si 22.8 with Al and Fe low after RTV resealing, so sealant rather than dirt. Open items: close 3329, 3322, 2726, 9140; keep open 6620, 4037, 2741 (sample due 3/18) and 6607 (in shop, release about 3/19).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
