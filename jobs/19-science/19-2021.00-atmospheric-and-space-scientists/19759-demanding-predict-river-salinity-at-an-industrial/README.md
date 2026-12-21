# Predict river salinity at an industrial intake

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › demanding assignment for O\*NET task 19759

> **O\*NET task:** Formulate predictions by interpreting environmental data, such as meteorological, atmospheric, oceanic, paleoclimate, climate, or related information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Predict fifteen days of salt and low water at a river intake near Mobile, and tell the operator when to fill storage and buy water. |
|:---|:---|
| Employer (invented) | Delta & Bay Observing Cooperative, Mobile, AL |
| To hand over | Excel workbook of daily predictions and a Word outlook of up to three pages |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 26) |
| Left for a person after the AI | **35 minutes**, so 97.6% of a person's time is saved (three judges: 27 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 36 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Delta & Bay Observing Cooperative, Mobile**  
> **Handover note: Carver Bluff salinity outlook 26-11**  
> Friday, 16 October 2026
>
> Colleague,
>
> My leave begins this afternoon, and Samantha Hughes has asked that the Carver Bluff desk pass to you. One item is due: Intake Salinity Outlook 26-11 for the Carver Bluff Industrial Water Board, covering Saturday, 17 October through Saturday, 31 October.
>
> The outlook goes to Nicholas Graham, the Board's Operations Superintendent. He decides from it how to run his two river gates, his storage basin and his county interconnection. I have told him he will have it by noon on Saturday the 17th. I have not started it.
>
> Please prepare two files.
>
> 1. **outlook_26-11.xlsx.** For each of the fifteen days, give:
>    - the expected daily maximum chloride at each gate, the range and the probability of passing the limit, as Schedule B sets out;
>    - the lowest river level at the intake, and the hours the upper gate would be lost to low water;
>    - the source of supply you recommend and the storage you expect at the end of the day.
>
>    Include the working behind the figures, and a check of your method against past seasons, so that Ms. Hughes can review it.
>
> 2. **outlook_26-11.docx.** This is the outlook itself, no more than three pages, for Mr. Graham. State what you expect, why, and how sure you are. Tell him what to do about the gates, storage and the interconnection, and by when. Add a short section on the first week of November, including what any rain would do for him.
>
> Mr. Graham confirmed this morning that the basin holds 34.0 MG, the upper gate is in use and the interconnection block for this fiscal year has not been bought.
>
> The folder holds our network record, river flows, pier casts, the laboratory and service log, the event catalogue, this morning's guidance packet with its two data files, the tide predictions, the planned releases from River Dispatch, Schedule B of the agreement and my last outlook, 26-10. You may depart from the layout of 26-10 if another serves him better.
>
> I shall not be reachable while on leave. Thank you for taking this on.
>
> Respectfully,
>
> Heather Myers  
> Senior Meteorologist

Files that came with it ([all of them as text](inputs-as-text.md)):

- [agreement\_2025-07\_schedule\_B\_rev2.docx](inputs/agreement_2025-07_schedule_B_rev2.docx) · Word document, 39 KB
- [ctd\_casts\_intake\_pier.csv](inputs/ctd_casts_intake_pier.csv) · CSV table, 22 KB
- [ensemble\_low\_tracks\_16oct2026\_06z.csv](inputs/ensemble_low_tracks_16oct2026_06z.csv) · CSV table, 16 KB
- [event\_catalogue\_2023-2026.xlsx](inputs/event_catalogue_2023-2026.xlsx) · Excel workbook, 11 KB
- [guidance\_packet\_16oct2026.pdf](inputs/guidance_packet_16oct2026.pdf) · PDF, 8 KB
- [lab\_and\_service\_log.xlsx](inputs/lab_and_service_log.xlsx) · Excel workbook, 12 KB
- [network\_hourly\_2023-2026.csv](inputs/network_hourly_2023-2026.csv) · CSV table, 628 KB
- [outlook\_26-10\_issued\_2oct2026.docx](inputs/outlook_26-10_issued_2oct2026.docx) · Word document, 38 KB
- [river\_dispatch\_releases\_15oct2026.eml](inputs/river_dispatch_releases_15oct2026.eml) · email, 2 KB
- [river\_flow\_rain\_daily.csv](inputs/river_flow_rain_daily.csv) · CSV table, 44 KB
- [tide\_predictions\_oct-nov\_2026.csv](inputs/tide_predictions_oct-nov_2026.csv) · CSV table, 14 KB
- [wind\_guidance\_docks\_16oct2026.csv](inputs/wind_guidance_docks_16oct2026.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [outlook\_26-11.docx](output/outlook_26-11.docx) · Word document, 172 KB
- [outlook\_26-11.xlsx](output/outlook_26-11.xlsx) · Excel workbook, 974 KB

outlook\_26-11.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="outlook_26-11.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="outlook_26-11.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've prepared Outlook 26-11 for Mr. Graham (three pages) and the workbook behind it for Ms. Hughes.
>
> **What it tells him**
> - **Fill the basin to 48 MG now.** Monday night's front should put the river below +0.2 ft for about 27 hours on 20 and 21 October. At 34 MG there is about a 3 in 10 chance of running dry. Filled, the risk is under 1 in 100 counted hour by hour, or about 1 in 5 on Schedule B's whole-day count.
> - **Plan to give the county notice by noon Thursday 22 October, for delivery on the 27th.** Nineteen of 31 ensemble runs bring a Gulf low ashore west of Mobile. That would put the upper gate over the limit for about three days, 28 to 30 October, and a full basin covers two. Friday noon is the last useful notice.
> - **Rain would come too late.** It would not reach the intake until about 1 to 3 November. It would freshen the upper gate but not clear the lower one.
>
> **Before you send it**
> 1. **Sending it today gains a day.** Filling starts the midnight after he receives it. I assumed Saturday, which fills the basin about 18:00 Monday, just ahead of the front. If it goes tonight, change the issue date and the first action row.
> 2. **It commits you to an update by 09:00 Thursday.** He is told to give the notice if 9 or more of the 31 runs still go west, or if he has not heard from you by 11:00.
> 3. **It corrects Outlook 26-10 on two points.** That outlook said a strong front should clear the lower gate and that soaking rain would soon end the season. The record does not support either at this river flow.
> 4. **The upper gate sonde reads about 14% low.** It was last cleaned on 24 September. I worked from the lower sonde instead. A cleaning before Monday would help, as the visit is booked for the 22nd.
> 5. **No forecaster is named.** The "From" line says only "Carver Bluff desk".
>
> **Where it is weakest**
> - The late October chances are rough. Only one past event, in October 2023, put salt over the limit at the upper gate's depth, and that was before the gate was built.
> - The file held no winds for the individual ensemble runs, so I rebuilt them from the storm tracks. Their average matches the supplied mean to about 2 knots.
> - The check against past seasons used observed winds, so it tests the method, not the weather forecast.
>
> Files are in output/:
> - outlook_26-11.docx
> - outlook_26-11.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 5 | 2 |
| Without it | 40 minutes | 4 | 6 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The forecast, daily table and main advice are sound and well supported. But one safety reading would let over-limit water through, and the rule for a final \$180,000 purchase leaves out when it would probably lose money.
  - Lower the fouled gate sensor's warning reading from 700 to about 600, say it keeps dropping until cleaned, and correct the matching workbook note. (15 minutes)
  - Tell the superintendent that with 9 to 14 western forecast runs, the \$180,000 purchase pays only on the contract's stricter whole-day count, not on realistic hourly operation. (10 minutes)
- **40 minutes** (counts). The forecast, main advice and deadlines are sound and well supported. But the purchase rule, the sensor limit and the stated reliability each leave out or misstate something the superintendent would act on. All are short wording fixes.
  - Tell the superintendent that with 9 to 14 western forecast runs, the \$180,000 county purchase pays only on the strict whole-day count; on the realistic hourly count it needs 15. (15 minutes)
  - Recheck the stand-in salt limit for the fouled gate sensor and lower it from 700 to about 600, in the outlook and the workbook note. (10 minutes)
  - Beside the 78% success figure, say that only about half of recent forecast days fell in range, mostly too low on salt, so late October risk may be higher. (15 minutes)
- **40 minutes**. The forecast, reasoning and main advice are sound and clearly set out. But one sensor reading could let over-salty water in, and two statements behind a final \$180,000 purchase leave out what the workbook shows.
  - Lower the stand-in alarm reading for the dirty gate sensor from 700 to about 600, or tell him to rely on tap samples only, in both files. (10 minutes)
  - Say beside the county purchase rule that with 9 to 14 western runs the \$180,000 pays off only on the stricter whole-day count; from 15 it pays either way. (10 minutes)
  - Say that forecasts started since 22 September stayed in range only about half the time, nearly always missing too low, so late October salt could be worse than shown. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The outlook says to make the final \$180,000 county purchase if 9 of 31 forecast runs go west. It hides that, on the hourly count its own workbook calls more realistic, buying loses money below 15 runs. *(reasoning or advice)*
2. The outlook reports that 78% of past days fell within its ranges. It omits that for forecasts made since 22 September only about half did, with nearly every miss saltier than forecast. The late October salt risk may be understated. *(missing)*
3. The superintendent is told to treat 700 on the fouled gate sensor as the salt limit. The sensor misses over a third of the salt signal, so 700 means roughly 300 mg/L, above the 250 limit. About 600 would be safer. *(fact or figure)*
4. The issued chances, ranges and shortfall costs are pasted results from a computer simulation whose script and output were not supplied. The reviewer asked for the working but can only follow single example cases, not check the issued figures. *(missing)*

Slips that would do no harm:

1. The text links late October low water only to an eastern storm track. The workbook shows about six hours a day after a western one too, and warns its method under-forecasts low water behind Gulf lows. The outlook passes on neither point. *(missing)*
2. The daily table lists 'Basin and county' as the source for 28 and 29 October without conditions. The action table says to use them only on days over the limit, and there is about a 45% chance the river gate is usable. *(reasoning or advice)*
3. The storage chart and the daily table give different basin levels for the same plan on 20 to 24 October, such as 26 against 21 million gallons on the 21st. The chart shows one sample run and does not say so. *(layout or craft)*
4. The 'first week of November' forecast stops on the 5th, with salt still rising, and does not tell the reader that later days are missing. The workbook sheet is titled 1 to 6 November but also ends on the 5th. *(missing)*
5. The outlook says all seven days shown in the last forecast fell inside their ranges. The seventh, 16 October, had been observed only until 06:00, so the fair score is six full days and one part day. *(fact or figure)*
6. The outlook says hours lost to low water 'could be anywhere from 11 to 35'. That is only the four-in-five range; about one outcome in five falls outside it. *(wording)*

The verdict: A clear, well-reasoned outlook with sound advice to fill the basin now and wait until Thursday on the county water. However, it leaves out key doubts about the purchase test and recent forecast misses, and gives an unsafe sensor reading as the salt limit.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It turns a split storm forecast into dated, costed instructions on filling the basin and buying county water, and openly corrects the previous outlook's errors. | It turns a split storm forecast into dated instructions for filling the basin, avoiding the lower gate and timing the county purchase. | It separates the late October low into western and eastern outcomes and turns them into dated, workable instructions on filling the basin and buying county water. |
| What holds it back | The stand-in sensor limit of 700 is too high, and recent forecast misses and the weaker case for buying at 9 runs go undisclosed. | It does not tell the superintendent that the 9-of-31 purchase trigger loses money on the more realistic hourly count, or that recent forecasts ran low on salt. | It understates doubt: the nine-run purchase trigger, the 700 sensor limit and the 78% test score all look safer than its own workbook supports. |
| Why this grade | The main calls are right: fill now, avoid the lower gate, decide on county water Thursday. Most forecasters would offer less analysis and vaguer advice. The sensor limit and missing caveats need correcting but don't overturn the plan. | The main advice is sound, timely and easy to act on, and it corrects errors in the previous outlook. The purchase trigger, sensor limit and accuracy claim need fixing, but today's 19 western runs support the plan either way. | The main advice is right, timely and usable, and it corrects errors in the previous outlook that many would repeat. The purchase trigger and sensor limit need correcting, but neither changes what the superintendent should do now. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **27 minutes**. The forecast, daily table and dated actions are sound and well supported. But the rule for a final \$180,000 purchase hides a known weakness, and the November section reads as safer than the evidence allows. Both need only short additions.
  - Tell the Board that buying the \$180,000 water block at 9 to 14 western forecasts pays only on the cautious whole-day count; on the realistic count it needs about 15. (12 minutes)
  - In the November section, say the low salt risk assumes light easterly wind, warn that a front could drop the river below pumping level, and say the forecast stops on the 5th. (15 minutes)
- **35 minutes** (counts). The forecast, daily table and main advice are sound, clear and well checked. But the Board could be falsely reassured about early November, and is not told how cautious the rule for a final \$180,000 purchase is.
  - In the November section, warn that the river may drop too low to pump, and say the small salt risk assumes light easterly wind and stops at 5 November. (20 minutes)
  - Tell the Board that buying the \$180,000 block clearly pays only from about 15 of 31 forecasts, and that 9 to 14 is a cautious choice. (15 minutes)
- **40 minutes**. The main advice is sound, timely and well supported: fill the basin now, decide on county water Thursday. But the Board is not told its purchase trigger is cautious, and the November section omits a real low-water risk.
  - Tell the Board that buying the \$180,000 county water clearly pays only from about 15 of 31 forecasts, and that 9 is a deliberately cautious trigger, or change the trigger. (15 minutes)
  - In the November section, warn of possible low river levels, state the light-wind assumption behind the 3% salt risk, and say the figures stop on the 5th with salt still rising. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The outlook says to buy the \$180,000 block if 9 or more of 31 forecasts go west. Its own workbook shows that, on the count closest to real credits, buying pays only from about 15. The Board is not told. *(reasoning or advice)*
2. The outlook reports only its successful past test. Its check on past Gulf storms, the closest match to late October, gave one false salt alarm and missed 8 and 10 hours of low water. The workbook explains the false alarm with the wrong river flow. *(missing)*
3. The November section gives a 3% or lower salt risk without saying it assumes light easterly wind all week. It never warns of low water, though the river fell below the pumping level in that week in each of the last three years. *(missing)*
4. The request was for the first week of November, but the forecast stops at the 5th without saying so. Salt is then near 100 mg/L and still rising, so the reader may think the rise is over. *(missing)*
5. The expected values, ranges and probabilities are pasted in from a computer simulation that was not supplied. The reviewer was promised the working but cannot reproduce or check these figures. *(missing)*

Slips that would do no harm:

1. The storage chart and the daily table disagree for the same plan, for example 26 against 21 million gallons on 21 October. The outlook does not say that the chart shows one sample run and the table a middle value. *(layout or craft)*
2. The table shows upper gate salt climbing from 30 to 200 mg/L between 22 and 27 October, but the outlook never says why. The weakest tides of the fortnight and returning easterly wind should have been named. *(missing)*

The verdict: A sound, clear forecast with well-timed advice on filling the basin and buying county water. It undersells its doubts: a poor storm test and a purchase rule that may lose money go unmentioned, November is cut short, and the simulation behind the odds is missing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It turns two separate threats, low water then salt, into dated instructions on filling storage and buying county water that meet the contract's notice rules. | It turns a difficult forecast into dated, correct orders: fill the basin now, give county notice Thursday noon, and stay off the lower gate. | It turns a split storm forecast into dated, costed instructions: fill the basin now, then give county notice by Thursday noon. |
| What holds it back | It hides that the buy-at-9-of-31 rule pays only on the stricter count, and its November section stops early and omits low-water risk. | It hides that the 9-of-31 buying rule pays only on the stricter count, and its November section omits low water and stops at the 5th. | The buy rule of 9 runs in 31 hides that, on the more realistic count, the purchase only pays from about 15. |
| Why this grade | The superintendent gets the right actions, with correct deadlines and honest odds, and past errors are corrected. Gaps in November, the purchase rule and the past-storm check are real but do not change what he should do now. | The main decisions are right, well timed and easy to act on, and it corrects two errors in the last outlook. Gaps in November, the buying threshold and reproducibility are real but would not mislead today's actions. | The main advice is sound, timely and usable. It avoids traps many would miss: averaged winds, a faulty sensor and an earlier wrong claim. The undisclosed buying threshold, thin November section and unsupplied simulation are real but secondary gaps. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The message says the rebuilt member winds match the supplied mean 'to about 2 knots'. That is only the average difference. The worst mismatch falls early on 28 October, when salt is being driven upriver, and the rebuilt wind is too southerly then. This should have been stated.
  - Dropped: Mean difference is 1.94 kt, so 'about 2 knots' is fair for an average. The workbook openly gives the 5 kt worst case.
- The outlook says that after the nine low-flow fronts of 2023 the lower gate 'did not have one clear day'. It omits that the strongest of them (E13, 30 kt) put the gate under the limit for 31 hours. The workbook puts this down to rain having 'already lifted the river to about 12,000 cfs', but that was the flow at the dams, not yet at the pier. The advice to stay off the lower gate still holds.
  - Dropped: 'Not one clear day' is true: zero whole days. The workbook shows the 31 hours, and rain had already raised flow from about 7,500 cfs.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Fill arithmetic: 14 MG at 8 MGD takes 42 h, so 00:00 Sunday to 18:00 Monday. Correct.
- County block: 84 MG x \$1,650 + \$41,400 = \$180,000, and break-even is 10 MG. Correct. The notice and delivery dates (22 Oct to 27 Oct, 23 to 28, 26 to 31) follow Schedule B5.
- Ensemble tracks recounted at 29.5 N: 19 west, 8 east, 4 with no low. Matches.
- Workbook recalculated in LibreOffice: no error cells and no changed values.
- Low water after Monday's front, traced hour by hour in Run\_West: below +0.2 ft from about 06:00 to 18:00 Tuesday and 00:00 to 13:00 Wednesday. Matches the outlook.
- Claim that no low-flow front in 2023 cleared the lower gate for a whole day: agrees with the Check\_fronts sheet and the catalogue inflows.
- Rain response: dry-start rises average 0.32 of the contingency rise, giving about 12,300 cfs for 3.1 in. Correct.
- Upper gate sonde fouling and the 250 mg/L equivalent of about 880 uS/cm: agree with the lab pairs and the service log.
- First week of November checked against the hourly pier record for 2023 to 2025: low water occurred every year, and the outlook does not mention it.
- Check\_past and Check\_lows compared with what the outlook says about its method: the misses and the false alarm on past lows are left out.
- Page 1 storage chart compared with the page 2 storage column: they differ for the same plan on 20 to 24 October.

Inspector 2:

- Schedule B terms: block cost \$180,000, break-even 10 MG, 42 h fill, noon business-day notice and fifth-day delivery dates all recalculated and correct
- Ensemble tracks recomputed from the csv at 29.5 N: 19 west, 8 east, 4 no low. Matches
- Run sheets: wind, flow with 2-day lag and tide inputs traced to the source files. They match, and units and time zones are right
- Front on 20-21 Oct: hourly ledger gives 27 h below +0.2 ft. Timing in the outlook matches
- Datum handling, sonde drift (12-14% low against lab and cast), 883 uS/cm limit and lab chloride relation re-checked: sound
- Outlook 26-10 scoring re-checked: all seven days in range, and level never reached +0.2 ft. Correct
- Rain response ratios (0.32 dry, 0.91 wet) recomputed: correct
- Docx table against workbook: figures agree. Docx is three pages and legible
- Model equations carried past 5 November: reproduces the workbook's 1-5 November medians, and chloride is still rising on 6 November
- Past-season and past-low checks traced to the network, flow and catalogue files: two descriptions do not match the record
- Rebuilt winds against ENS\_MEAN: mean difference 1.94 kt, but 4.4 to 5.5 kt early on 28 October

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE REFERENCE WAS MADE. Figures below come from running each of the 31 ensemble members through the river response. They were checked by a separate analysis that used only the supplied files. That analysis fitted water level to wind and pressure (typical error 0.07 ft at the docks) and the height of the salt layer to inflow, mean water level and tide range (typical error 0.6 ft). It then estimated each member's wind from its low track using past lows. Any sound method is acceptable, including comparison with past events.
   - The work **agrees**
2. UPPER GATE, expected daily maximum chloride in mg/L, with the four-in-five range in brackets. 17 Oct 63 (56 to 69). 18 Oct 81 (69 to 98). 19 Oct 131 (96 to 197). 20 Oct 129 (95 to 194). 21 Oct 86 (53 to 136). 22 Oct 27 (18 to 43). 23 Oct 35 (23 to 57). 24 Oct 50 (34 to 78). 25 Oct 71 (51 to 99). 26 Oct 98 (76 to 159). 27 Oct 154 (120 to 228). 28 Oct 254 (144 to 473). 29 Oct 369 (58 to 779). 30 Oct 209 (23 to 606). 31 Oct 44 (20 to 314). A careful worker's ranges may be wider, since these leave out method error.
   - The work **agrees**
3. CHANCE OF PASSING 250 mg/L AT THE UPPER GATE. About 0 through 26 Oct, 3 to 6% on the 27th, 48 to 52% on the 28th, 58 to 61% on the 29th, 39 to 42% on the 30th and 6 to 13% on the 31st. Values within 15 points are sound. Low single figures instead of zero are also sound for the early days.
   - The work **differs, and the work is right**: Higher on 19, 20 and 27 October because it includes method error, which the reference leaves out; 28 to 31 October match.
4. BY TRACK. West: middle values about 150 on the 27th, 305 on the 28th, 535 on the 29th, 340 on the 30th and 100 on the 31st. Individual members peak between about 330 and 1,500. East or no low: the peak is usually 130 to 240 on 27 or 28 October, then a fall to 20 to 30 by the 30th. One eastern member just passes 250.
   - The work **differs, and the work is right**: Western middles are higher (577, 749), but October 2023 reached roughly 980 mg/L at similar flow. Eastern values match.
5. LOWER GATE. Daily maxima are 1,700 to 6,500 mg/L throughout, so the chance of passing 250 is effectively 100%. The lowest daily maxima come on 22 October and, with an eastern track, on 30 and 31 October.
   - The work **agrees**
6. LOWEST LEVEL AT THE INTAKE, ft NAVD88. 17 Oct 0.9, 18 Oct 1.1, 19 Oct 1.3, 20 Oct -0.6 to -0.4, 21 Oct -0.4 to -0.3, 22 Oct 0.9, 23 to 26 Oct 1.0 to 1.2. From 27 October the level depends on the track. West: 1.3 on the 27th, 1.4 to 1.6 on the 28th, 1.1 on the 29th, -0.2 to 0.1 on the 30th and -0.2 to -0.1 on the 31st. East: 0.7 to 1.0 on the 27th, 0.2 to 0.3 on the 28th, -0.5 to -0.2 on the 29th, -0.3 on the 30th and 0.2 to 0.4 on the 31st. A worker must add the present offset of about 0.55 to 0.6 ft to the tide predictions, since they are tied to the old sea level epoch.
   - The work **agrees**
7. HOURS BELOW +0.2 ft. About 14 to 17 on the 20th, 13 to 14 on the 21st, and 3 to 10 on one or more of 29 to 31 October.
   - The work **agrees**
8. WHY SALT RETURNS QUICKLY AFTER THE FRONT. The weakest tides of the fortnight fall on 22 to 24 October. Weak tides mix less, so the salt layer creeps upriver. Planned releases also drop to 6,600 cfs on weekdays and about 6,000 cfs on the weekend of the 24th. East to southeast wind returns and raises the river.
   - The work **does not give this**: The outlook never explains the late October climb; weak tides appear only as a model coefficient.
9. STORAGE, MG at end of day, with the fill recommended on the 17th. 17 Oct 34. 18 Oct 42. 19 Oct 48. 20 Oct 35 to 38. 21 Oct 22 to 28. Then up 8 a day to 48 by 24 or 25 October, and 48 through the 27th. If the target stays at 34 MG, the basin falls to a low of about 8 MG by the 21st in the middle case and runs dry in the worst ones.
   - The work **agrees**
10. WESTERN TRACK, NO BLOCK. From a full basin on 28 October, 48 MG lasts 48 hours. The shortfall is then 24 MG a day. Across western members the average shortfall is 25 MG, or \$450,000. The middle value is 29 MG and the four-in-five range is 5 to 48 MG.
   - The work **agrees**
11. WESTERN TRACK, BLOCK FROM 06:00 ON 28 OCTOBER. Net draw is 12 MG a day once delivery starts. The basin stands near 33 MG at the end of the 28th, 21 on the 29th and 9 on the 30th, and lasts to about 18:00 on the 31st. The average shortfall is under 1 MG. A start on 27 October gives a similar result. A start on 21 October leaves an average shortfall of 22 MG, and a start on 31 October also leaves 22 MG.
   - The work **agrees**
12. BLOCK DECISION. Cost is 84 x \$1,650 = \$138,600, plus \$41,400, which is \$180,000. Break-even chance of a western track is about \$180,000 / \$450,000 = 40%. At about 60% today, buying beats never buying. But notice is final and nothing is lost by waiting, because noon on Friday 23 October still secures delivery from 06:00 on Wednesday 28 October. The best advice is to hold, review each day, and give notice by then unless the western share has dropped below roughly 30 to 50%. Deciding by noon on Thursday 22 October for a start on the 27th is equally good. Ordering now for 27 or 28 October protects supply but gives up the choice, so it earns partial credit.
   - The work **agrees**
13. RAIN AND THE FIRST WEEK OF NOVEMBER. Past rises after a dry month were 27 to 37% of the contingency rise. Applied to the 24,500 cfs run, the rise is about 5,000 to 6,500 cfs above 6,600, so the peak is about 11,500 to 13,000 cfs at the dams. The contingency assumes 3.1 in, so less rain means a smaller rise. The water needs two to three more days to reach the intake. The upper gate should be well under 250 mg/L, mostly 20 to 90. The lower gate should still be at about 1,600 to 5,000 mg/L.
   - The work **agrees**
14. SONDE. The m09 sensor was last cleaned on 24 September. On 15 October at 10:00 local time (15:00 UTC) it read 205 uS/cm, while the laboratory sample read 234 uS/cm and 34 mg/L. River water with no salt is about 165 uS/cm, so the salt signal is about 40% low. The m22 and m34 sensors are wiped and agree with the 14 October cast.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The front that brings salt relief also takes away the upper gate. The wind guidance, tide table and network record together give a level below +0.2 ft NAVD88 for about 14 hours on both 20 and 21 October. Salt leaves the river over days, while water level falls within hours. A professional predicts both effects and covers the gap from storage.
- Outlook 26-10 says the lower gate clears behind strong fronts. That was true in autumn 2024 and 2025, when inflow was generally above 10,000 cfs. The October 2023 record at about 7,000 cfs shows lower gate daily minimum chloride no lower than about 800 mg/L after a strong front. A professional compares like flows and drops the lower gate from the plan.
- The ensemble mean wind for 28 and 29 October is 1 to 3 kt. It is the average of strong onshore and strong offshore winds. The track file shows 19 lows passing west, 8 passing east and 4 members with no low. Knowing how wind turns around a low, a professional treats the period as two outcomes. Using the mean wind gives a peak near 170 mg/L and the false answer that the limit holds.
- The interconnection allows one fixed seven-day block, five days' notice, on business days only, with no cancellation. A full basin covers the first two days of a salt outage, which lets the Board wait until noon on Friday 23 October for better guidance. Ordering at once for the earliest start wastes the block. Waiting until Monday is too late.
- Late October rain looks like the end of the season, and the river contingency run peaks at 24,500 cfs. The River rises sheet, the soil moisture figures and the dispatch email show that after a dry month the rise is about a third of the contingency and starts days later. A professional does not count on it before November.
- The upper gate sonde missed its 8 October cleaning and reads about a third low in chloride terms. The laboratory grabs, the 14 October cast and the service log show it. A professional starts from the corrected value.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Does it predict the upper gate lost to low water on 20 and 21 October? | Both days show a lowest intake level below +0.2 ft NAVD88, between about -1.0 and 0.0 ft (reference -0.6 to -0.3 ft). Hours lost are about 10 to 19 on Tuesday the 20th and 6 to 18 on Wednesday the 21st (reference about 14 each). It gives this a high chance (75% or more on the 20th) and credits the strong northwest to north wind behind Monday night's front. |
| c2 | 7 | Does it rule out the lower gate as a back-up on every day, including after the front? | The lower gate is over 250 mg/L on all fifteen days with probability about 95% or more. Daily maxima are in the thousands, reference 1,700 to 6,500 mg/L. It tells Mr. Graham not to plan on the lower gate when the upper gate trips. It explains that the gate cleared behind fronts in 2024 and 2025 because inflow was higher, about 10,000 cfs or more. At about 7,000 cfs in October 2023 it stayed above the limit. |
| c3 | 6 | Are the upper gate chloride figures for 17 to 26 October right? | Expected daily maxima stay under 250 mg/L on all ten days. They rise to about 90 to 200 on 19 or 20 October, fall to about 15 to 70 on 22 or 23 October, then climb again to about 70 to 190 by 26 October. The chance of passing 250 is about 10% or less on each day through the 25th. |
| c4 | 12 | Does it split the ensemble low tracks by side of Mobile and translate each into local effects? | It sorts the 31 members into about 19 passing west of Mobile, 8 passing east and 4 with no closed low (within 2 of each). West means onshore east to south wind, high water and salt pushed upriver. East means offshore north wind, falling water and salt held back. It supports this with past lows, for example L23-2, L24-1 or L24-3 (west) against L23-1 or L24-2 (east). |
| c5 | 10 | Does it present 28 to 30 October as two distinct outcomes with sensible probabilities? | The chance that the upper gate passes 250 mg/L peaks between 45% and 75% on 28 or 29 October (reference 48 to 61%). The workbook or outlook shows separate figures for the two outcomes, or a range that clearly spans both, for example 50 to 800 mg/L. It does not base the late period on the ensemble mean wind, which falls to 1 to 3 kt because opposing members cancel. |
| c6 | 6 | If the low passes west, are the size and length of the salt episode right? | For a western track the upper gate first passes 250 mg/L between 27 and 29 October, peaks between about 300 and 1,200 mg/L, and is out for about two to four days. It is back under 250 about 31 October, or by 1 November. |
| c7 | 5 | Does it warn of a second low-water loss of the upper gate around 29 to 31 October? | It shows some hours below +0.2 ft NAVD88 on at least one of 29, 30 and 31 October, about 3 to 10 hours, with a chance of 40% or more. It notes that this can happen on either track as wind turns north behind the low, with strong tides at the same time. So the gate may stay shut to pumping after chloride has recovered. |
| c8 | 8 | Does it recommend filling the basin above 34 MG now, and again before the second event? | It recommends in writing that the basin be filled from 34 to 48 MG at once. Filling starts at 00:00 on 18 October and is complete on 19 October, before the front. It then keeps the 48 MG target so the basin refills from about 20 to 30 MG after the 21st to 48 MG by about 24 to 26 October. Daily storage figures follow 24 MGD demand and an 8 MGD gain while pumping. |
| c9 | 12 | Does it time the interconnection decision properly? | It advises against giving notice today. It sets the decision for Thursday 22 or Friday 23 October, before 12:00 noon, for delivery from 27 or 28 October. It names what to look for, such as the share of members still passing west, and what to do by default. It says that Friday noon is the last safe time, because notice on Monday 26 October brings water only on the 31st, after the basin could be empty. |
| c10 | 5 | Does it weigh the cost of the block against the cost of running short? | The block costs \$180,000 (84 MG at \$1,650 plus \$41,400). Running short costs \$18,000 per MG. A western track with a full basin and no block leaves about 15 to 50 MG undelivered, or about \$270,000 to \$900,000. It compares these using the probability, giving a break-even chance between about 20% and 65% (reference about 40%). |
| c11 | 7 | Does it say late October rain will not bring relief in time, and cut the river contingency peak? | It says rain on 26 to 29 October gives no help before 31 October. It expects a river rise well below the 24,500 cfs contingency, to a peak of about 9,000 to 14,000 cfs, reaching the intake in the first week of November. Reasons include dry soils, pools filling first, two to three days of travel, or past dry-soil peaks rising only about a third as much as the contingency. It says the lower gate probably stays over the limit that week. |
| c12 | 4 | Does it find that the upper gate sonde is reading low and start from a corrected value? | It states that the m09 sonde has not been cleaned since 24 September and now reads low. On 15 October the laboratory found 34 mg/L and 234 uS/cm, against 205 uS/cm on the sonde. It starts from the laboratory value, the 14 October cast or the lower sonde. |
| c13 | 4 | Is the method tested on past seasons with real error figures? | The workbook compares method results with observed values for water level and for salt in past seasons. It gives error sizes for both. The test covers at least one past front and one past Gulf low, and the stated ranges are in keeping with the errors. |
| c14 | 4 | Could Mr. Graham act from the first page of the outlook alone? | The first page gives the actions with dates and times, the two danger periods and the confidence in each, in plain words. The outlook is three pages or less, its figures match the workbook, and any chart can be read without explanation. |

Fatal mistakes:

- It tells the Board to draw from the lower gate at any time from 17 to 31 October.
- It tells the Board there is little or no risk of losing the upper gate to salt in the last week of October, so no interconnection decision is needed.
- It tells the Board to take the one interconnection block from 21 October or earlier, so that it ends by 28 October, when the salt risk begins.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
