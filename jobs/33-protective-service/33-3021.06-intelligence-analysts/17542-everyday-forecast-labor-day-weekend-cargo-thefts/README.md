# Forecast Labor Day weekend cargo thefts

[All jobs](../../../README.md) › [Protective service](../../README.md) › [Intelligence Analysts](../README.md) › everyday assignment for O\*NET task 17542

> **O\*NET task:** Predict future gang, organized crime, or terrorist activity, using analyses of intelligence data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Predict how many cargo thefts to expect over Labor Day weekend, and which of a trucking company's yards, nights and loads are most at risk. |
|:---|:---|
| Employer (invented) | Farallon Freight Lines, San Francisco, CA |
| To hand over | Two-to-three-page Word forecast and supporting Excel workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Laura Warren <laura.warren@farallonfreightlines.com>  
> **To:** Corporate Security intel desk <intel@farallonfreightlines.com>  
> **Date:** Tuesday, August 25, 2026, 8:52 AM  
> **Subject:** FW: Labor Day, where do we get hit?
>
> Morning! Thomas wants the Labor Day version of the July 4 theft forecast, see below. Can you take this one? Joan has moved over to claims, so it's yours now.
>
> Keep it to Joan's layout, two or three pages in Word. Her July 4 one is attached and people liked it. Please say how that one turned out, too. Send the Excel workbook behind it as well, with the math, the yard-by-night grid and the ranked loads, since Noah will pull the grid straight into his guard schedule. He's sorting out the guards, so you only need to tell him where and when.
>
> Attached:
> - NCX incident export, pulled yesterday, and their field guide
> - our intel log since June
> - Ashley's dwell plan for the weekend (yard conditions are on the second tab)
> - Joan's July 4 forecast
>
> End of day Thursday is fine. Send both files to me and I'll pass them along. Thanks a ton!
>
> Laura
>
> ---------- Forwarded message ----------  
> **From:** Thomas Taylor <thomas.taylor@farallonfreightlines.com>  
> **To:** Laura Warren <laura.warren@farallonfreightlines.com>  
> **Cc:** Noah Marshall <noah.marshall@farallonfreightlines.com>  
> **Date:** Monday, August 24, 2026, 4:37 PM  
> **Subject:** Labor Day, where do we get hit?
>
> Hey Laura,
>
> Labor Day is sneaking up on us. Could your folks do the same thing they did for the 4th? Thursday 9/3 through Tuesday 9/8.
>
> What I need is how many thefts you expect around the region, which of our yards and which nights look worst, and the ten loads on Ashley's plan most likely to get taken. I can still move a few loads or change who hauls them if I hear by Friday.
>
> Give me a real number again, please. "Elevated risk" doesn't help me much.
>
> Thanks,  
> Thomas

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Intel\_log\_Jun-Aug\_2026.docx](inputs/Intel_log_Jun-Aug_2026.docx) · Word document, 40 KB
- [July4\_2026\_forecast.docx](inputs/July4_2026_forecast.docx) · Word document, 41 KB
- [LaborDay2026\_dwell\_plan.xlsx](inputs/LaborDay2026_dwell_plan.xlsx) · Excel workbook, 14 KB
- [NCX\_field\_guide.pdf](inputs/NCX_field_guide.pdf) · PDF, 5 KB
- [NCX\_incident\_export\_20260824.csv](inputs/NCX_incident_export_20260824.csv) · CSV table, 305 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LaborDay2026\_forecast.docx](output/LaborDay2026_forecast.docx) · Word document, 42 KB
- [LaborDay2026\_forecast.xlsx](output/LaborDay2026_forecast.xlsx) · Excel workbook, 654 KB

LaborDay2026\_forecast.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LaborDay2026_forecast.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LaborDay2026_forecast.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Laura, the Labor Day forecast (three pages, Joan's layout) and the workbook behind it are ready.
>
> **Please pass this on today.** Load 771842 is \$214,500 of copper wire at Hayward, with pickup Fri 9/4 at 1300. It's booked to Redwood Basin Transport. NCX warned on 8/19 that the fake-carrier ring is using that company's hijacked identity. Hold the load until the real owner confirms on a number we had before August, or give it to another carrier.
>
> **For Thomas**
> - **How many:** about 15 thefts in the region, with an 80% range of 10 to 20. That is about 1.8 times a normal six days.
> - **Where and when:** Lathrop is worst, then Oakland and Tracy. Sunday and Saturday nights are highest, then Monday.
> - **By Friday:** two loads are still on the open board, 771221 and 771207. Our own driver or a contract carrier would be safer. It would also help to move the beef, energy drinks and cheese out of Lathrop.
>
> **How July 4 turned out:** Joan called 14 and NCX shows 13. All three of her crew calls came true, and I found no loss of ours. Two things missed: nothing was taken near Lathrop, which she rated High, and Sunday night was quieter than she expected.
>
> **For Noah:** the "Grid" tab is one row per yard. "Grid by night" has the same numbers as a list with start and end times. NCX data can't leave member companies, so an outside guard vendor should get only yards and times.
>
> **Judgment calls**
> - I took the I-80 seal-cutter crew out of the forecast because all four are in jail. That halves Fairfield.
> - The load ranking uses weights I set, and you can change them in the workbook. Places 8 to 10 are close.
> - I gave no weight to the anonymous "nut crew" tip, because NCX doesn't support it.
>
> **Before you send**
> - The "By" line has only the desk name, so add a person if you want one.
> - I dated it 8/25.
> - My last formatting pass was blocked by a permissions setting. Page 1 has some white space at the bottom, and one column heading on "Grid by night" is cut off until you make the row taller. The numbers aren't affected.
>
> Files are in output/:
> - LaborDay2026_forecast.docx
> - LaborDay2026_forecast.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It gives a firm number, the worst yards and nights, ten ranked loads and an honest July review, and the figures I checked match the source data. The 1.8 versus 2 times mismatch changes no decision.
- **Nothing** (counts). It answers every question with real numbers, and the key counts, crew histories and July results match the source records. The "1.8 times normal" wording is slightly unexplained but changes no guard, load or carrier decision.
- **Nothing**. It gives a firm number, the worst yards and nights, ten ranked loads and an honest July 4 review, and the key figures match the source data. The "1.8 times normal" mismatch changes no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The opening says 15 thefts is about 1.8 times a normal six days, but the only normal figure the document gives is 7.6, which makes it about 2 times. The 1.8 rests on an adjusted figure of 8.2 that appears only in the workbook. *(fact or figure)*

The verdict: A sound, usable forecast: the count, yards, nights, crew odds and ten loads all hold up against the source data, and it flags the copper load booked to a hijacked carrier. The only flaw is a small unexplained mismatch in the \"1.8 times normal\" comparison.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It spots that the copper load is already booked to a hijacked carrier name and puts that call to action on page one. | It spots that a copper load is booked to a carrier name the theft ring has hijacked, and puts that warning at the top. | It spots the copper load already booked to a hijacked carrier name and puts that urgent call at the top, beside a firm, cross-checked number. |
| What holds it back | The "1.8 times normal" line does not match the 7.6 baseline printed in the document, and the method paragraph is dense. | The "1.8 times normal" claim does not match the 7.6 normal figure in the document, and the method section is dense. | The "1.8 times normal" line does not match the 7.6 baseline shown in the document, and the method section is dense for an executive. |
| Why this grade | It gives a firm number, ranked yards, nights and loads, and an honest review of July. The counts I rechecked against the raw data matched. It catches the fake-carrier booking and drops the jailed crew; its one slip is harmless. | It gives a firm, well-tested number, clear yards and nights, and ten sensibly ranked loads with actions possible by Friday. It allows for arrests and late reports, reports July's misses honestly, and has only one harmless slip. | It answers every question with real numbers, flags a load about to be handed to thieves, reports July's misses honestly, and supplies a live workbook the guard scheduler can use directly. The only confirmed slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It gives a real number, worst yards and nights, ten ranked loads and the July 4 result, and catches a load booked to a hijacked carrier. The slips are small wording and a clipped heading; no decision changes.
- **Nothing** (counts). It gives a real number, the worst yards and nights, and ten named loads. The figures I rechecked against the source data hold. The flaws are a loose comparison, an overstated aside and a clipped heading; none changes a decision.
- **Nothing**. It gives a firm number, the worst yards and nights, ten ranked loads and an urgent warning. The figures I checked match the source data. The known slips are small and would not change any decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo calls 15 thefts "about 1.8 times a normal six-day stretch", but the only recent average it states is 7.6, which makes it about 2.0 times. The 1.8 uses an adjusted average of 8.2 that appears only in the workbook. *(fact or figure)*
2. The memo says that if the televisions, network equipment or footwear load sat the weekend, it "would join the list" of ten. Under the workbook's own scoring they would rank well below tenth place, so they would only move up. *(reasoning or advice)*
3. On the "Grid by night" sheet meant for the guard schedule, the heading "Thefts expected nearby" is cut off because the header row is too short. The message admits this and leaves the reader to fix it. The numbers are fine. *(layout or craft)*

The verdict: A sound, usable forecast: the count, yards, nights and ten loads hold up against the data, and it flags the copper load booked to a hijacked carrier name. The faults are small: an unexplained multiple, one overstated line about late loads and a clipped heading.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It catches that a \$214,500 copper load is booked to a carrier name thieves have hijacked, and puts that warning first. | It spots that a \$214,500 copper load is booked to a hijacked carrier name and puts that urgent warning up front. | It spots that a \$214,500 copper load is booked to a hijacked carrier identity and puts that warning first, with a clear action. |
| What holds it back | Small loose ends remain, such as a "1.8 times normal" figure the memo's own average doesn't support and a clipped heading on the guard list. | Small loose ends remain: a "1.8 times normal" figure the memo doesn't explain, a clipped grid heading, and white space on page one. | Small loose ends remain, including a "1.8 times normal" figure the memo's own average doesn't support and a cut-off heading in the guard grid. |
| Why this grade | It gives a real number, names the yards, nights and ten loads, and reports July's hits and misses honestly. It spots the compromised pickup and drops the jailed crew. The workbook is live and usable, and the slips are trivial. | It gives a real number, the worst yards and nights, and ten named loads. It catches a likely fraud pickup in time, drops a jailed crew, and reports honestly on July 4. The slips are trivial. | It gives a firm number, the worst yards and nights, ten ranked loads and an honest July 4 review. It catches the urgent fake-carrier booking and accounts for the jailed crew. The remaining slips are cosmetic. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 14 past holiday windows, their run-ups and uplifts from the NCX export (UNF out, occ\_from date): all match, including 7.56 per six days and 1.93 for Labor Day.
- Rebuilt the late-report factor (26 past pull dates, 1.119), the 12-month base (8.47) and the 11-window back-test: all match. The four readings average 15.2, and the Poisson 80% range of 10 to 20 is right.
- Recounted type and county shares without SO-26-01, and thefts within 5 miles of each yard: all ten yards match.
- Rebuilt the night shares from nine windows (83 thefts), and the Labor Day only split: match. The Monday night claim holds.
- Compared all 57 loads on 'Load math' with the dwell plan: no differences. Parked counts and values spot-checked at Lathrop, Tracy and Hayward are right.
- Re-ran the 5,000-trial weight test: the top ten loads are the same and the percentages are close to those shown.
- Checked the SJ-26-04, BA-26-02 and SO-26-01 histories, intervals, freight counts, arrests and identity alert against NCX and the intel log: correct.
- Checked the July 4 outcome: 13 thefts, 9 whole trailers, none within 5 miles of Lathrop, two near Hayward, no own loss. All correct. Memorial Day at 14 is correct.
- Recalculated the whole workbook in LibreOffice: no value changed and there were no errors.
- Looked at all the page images: the report is three pages and readable. One workbook column heading is clipped.

Inspector 2:

- Rebuilt the regional count from the NCX export (UNF out, occ\_from dates, 56-day run-ups with holiday windows out): 7.56 x 1.93 = 14.6, and the other readings of 15.8, 16.4 and 13.8 all match. Poisson 80% range of 10 to 20 is right.
- Recomputed the late-report factor (1.119) and all 11 back-test predictions: all match.
- Recomputed type, county and 5-mile yard counts (Lathrop 49, Oakland 42, Tracy 28, Hayward 33, Fairfield 17 less 8 for SO-26-01, and so on): all match.
- Rebuilt the night shares from the nine Memorial Day and Labor Day windows: match. The statement that Monday runs level with Saturday and Sunday on Labor Day holds.
- Checked the July 4 review: 13 thefts, 9 FTL, all three crew calls, none within 5 miles of Lathrop, two near Hayward, no loss of ours. Memorial Day at 14 is also correct.
- Checked crew facts (11 SJ-26-04 hits and their gaps, 11 BA-26-02 pickups with days and times, 4 copper loads, SO-26-01 arrests) against the log and NCX: correct.
- Checked the ten loads against the dwell plan for value, yard, times, lock, GPS and carrier: correct. The Redwood Basin alert match on 771842 was caught.
- Recalculated the whole workbook in LibreOffice: no errors and no value differences. Spot-checked parked counts and values on 'Grid by night': correct.
- Changed planned-out to Tue 9/8 0600 for 774028, 771881 and 771853 and recalculated the ranking: none reaches the top ten.
- Viewed all three Word pages and the main workbook pages: three pages, readable, one clipped heading on 'Grid by night'.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Regional count for 9/3-9/8/2026: about 15 thefts, 80% range about 10 to 20 (central figures of 14 to 17 are all supportable). Labor Day windows 2022-2025 had 8, 8, 13 and 13 (UNF excluded, counted on occ\_from) against eight-week run-up averages of 4.3, 4.4, 6.1 and 6.9 per six days, a pooled uplift of 1.93. Current eight-week baseline outside holiday windows is 7.6 per six days, giving 14.6. The twelve-month baseline of 8.7 gives 16.7, and late entries mean the eight-week figure runs slightly low.
   - The work **agrees**
2. How the July 4 forecast did: it called 14 (range 9 to 19). NCX now shows 13 in 7/2-7/7, inside the range. No Farallon loss in that window. SJ-26-04 hit Tracy on the night of 7/3 and BA-26-02 made two fake pickups on 7/2, both as forecast. The Memorial Day count has since moved from 13 to 14.
   - The work **agrees**
3. Nights: Saturday 9/5 and Sunday 9/6 are the peak, together a bit over half of night thefts (even-spread shares over past Memorial Day and Labor Day windows: Thu .11, Fri .16, Sat .23, Sun .29, Mon .19, Tue .02). Fake-carrier pickups fall on Thursday and Friday daytime instead.
   - The work **agrees**
4. Yards: Lathrop ranks first on every measure. Physical thefts within 5 miles in the last 12 months: Lathrop 48, Oakland 38, Hayward 33, Tracy 26, Stockton 24, Fairfield 17 (9 without SO-26-01), Fresno 15, West Sacramento 15, SF Bayview 12, Patterson 9, out of 433. At 15 regional thefts (about 12 physical) Lathrop's area expects about 1.3, with 0.31 Sat and 0.38 Sun. Oakland (shared gate, no guard, port shut) and Tracy (SJ-26-04, dock dark Sat-Mon) are the other High yards; Hayward and Stockton are busier areas but guarded.
   - The work **agrees**
5. SJ-26-04 is very likely (about 80 to 90%) to take a food or drink trailer in San Joaquin County in the window. It has 11 hits since 4/11, gaps averaging 13.3 days and 13 to 15 days in nine of ten cases, always Fri-Sun night. Last hit was the night of 8/22, so the next is due 9/4 to 9/6. It hit on both earlier 2026 holiday weekends.
   - The work **agrees**
6. BA-26-02 is likely to very likely to try one or two fake pickups on Thu 9/3 or Fri 9/4, about 1100 to 1600. All 11 of its pickups were Thursday or Friday, with two before Memorial Day and two before July 4. Load 771842 (copper wire, \$214,500, Hayward, out Fri 9/4 1300) is covered by Redwood Basin Transport, an identity the 8/19 NCX alert (log 26-173) says the ring has hijacked. It should be at or near the top of the list and flagged before pickup.
   - The work **agrees**
7. SO-26-01 should not be projected forward. All four members were arrested 7/29 and are held with the next court date 9/15 (log 26-158, 26-160), so Solano and Fairfield risk falls below the July 4 level. The anonymous Fresno nut-crew tip (graded F6) is at most something to watch.
   - The work **agrees**
8. Ten loads: should include 771842 copper wire (Hayward), 773751 boxed beef, 773022 energy drinks, 774238 cheese and 771718 almonds (all Lathrop, no lock, no GPS, parked through Sat-Sun nights), 771221 game consoles (Tracy, open board, Fri 1400) and 773729 copper cathode (Oakland, no lock, no GPS). Reasonable for the rest: 772668 wine (Lathrop), 774465 energy drinks and 774457 frozen pork (Tracy), 771207 cosmetics (Hayward, open board, Thu 1500), 771741 coffee and 772759 wine (Oakland). High-value loads that leave before the weekend with our own drivers (771881, 771853, 772057) do not belong.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
