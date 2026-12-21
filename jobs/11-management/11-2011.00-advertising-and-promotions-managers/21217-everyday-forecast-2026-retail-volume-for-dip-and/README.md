# Forecast 2026 retail volume for dip and salsa

[All jobs](../../../README.md) › [Management](../../README.md) › [Advertising and Promotions Managers](../README.md) › everyday assignment for O\*NET task 21217

> **O\*NET task:** Analyze marketing or sales trends to forecast future conditions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a week-by-week 2026 case forecast for a regional dip and salsa maker from two years of store sales data and its planned promotion calendar. |
|:---|:---|
| Employer (invented) | Canal Row Promotions, Manchester, NH |
| To hand over | Excel workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 18) |
| Left for a person after the AI | **45 minutes**, so 95.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 45 minutes, 45 minutes, 50 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jennifer Tidwell, Sales Manager, Souhegan Kitchens  
> **To:** Kayla Garza, Promotions Manager <kgarza@canalrowpromo.com>  
> **Cc:** Jamal Gray <jgray@canalrowpromo.com>  
> **Date:** Monday, January 12, 2026  
> **Subject:** 2026 volume forecast, dip and salsa
>
> Hi Kayla,
>
> The 2026 promo calendar is close enough to final that I need the volume forecast to go with it. I'm sitting down with Sanjay Singh, who runs our kitchen, on Thursday the 22nd to set the packing schedule, so please get it to me by end of day Tuesday the 20th.
>
> What I need is one Excel workbook with:
>
> - Cases by week for all 52 weeks of 2026, for each account and each product line. Split every week into base volume and what the promotions add.
> - The same thing rolled up to our 12 periods and the full year, next to 2025 actual for the year. Give me a low and a high for each line by period along with the number you'd plan on.
> - What you assumed: the trend for each account, the seasonal pattern, the lift you used for each kind of promotion, and how you got there. Sanjay will ask, so put it in words he can follow.
>
> Put everything on the calendar in the plan number, including the tentative events. Show me what the tentative ones are worth in cases, so I know what comes out if a buyer says no.
>
> One shift in the kitchen can pack 1,350 cases of dip a week. Mark every week where total dip goes over that and by how much. Go by the week it sells at the register. Sanjay will work out how far ahead he has to pack. Salsa is packed for us in Londonderry and has no limit.
>
> Attached are the weekly scan data for 2024 and 2025, Jamal's log of what ran, the 2026 calendar and my account notes.
>
> Thanks,  
> Jennifer
>
> Jennifer Tidwell  
> Sales Manager, Souhegan Kitchens  
> Milford, NH

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Souhegan\_2026\_promo\_calendar.xlsx](inputs/Souhegan_2026_promo_calendar.xlsx) · Excel workbook, 10 KB
- [Souhegan\_account\_notes\_Jan2026.docx](inputs/Souhegan_account_notes_Jan2026.docx) · Word document, 37 KB
- [Souhegan\_promo\_log\_2024-2025.xlsx](inputs/Souhegan_promo_log_2024-2025.xlsx) · Excel workbook, 10 KB
- [Souhegan\_weekly\_scan\_2024-2025.csv](inputs/Souhegan_weekly_scan_2024-2025.csv) · CSV table, 31 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Souhegan\_2026\_volume\_forecast.xlsx](output/Souhegan_2026_volume_forecast.xlsx) · Excel workbook, 116 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Jennifer,
>
> The 2026 forecast workbook is attached, with weekly, period and full-year numbers for each account and line. The plan is 70,822 cases of dip, up 14% on 2025, and 23,674 cases of salsa, up 1%.
>
> | Cases | 2026 plan | Low | High | 2025 actual |
> |---|---|---|---|---|
> | Dip | 70,822 | 65,756 | 75,742 | 62,093 |
> | Salsa | 23,674 | 22,207 | 25,141 | 23,359 |
>
> **Raise these with Sanjay**
> - **Big Game starts three days after you meet.** Dip is over one shift by 659 cases the week of January 25 and by 1,487 the week after. Even packing a full 1,350 every week since December 28, he would be about 800 cases short by February 7. Any stock on hand December 28 reduces that. I'd call him before Thursday.
> - **One shift doesn't cover the year.** 52 weeks at 1,350 is 70,200 cases, which is 622 under the plan. Packing ahead won't close that gap by itself.
> - **Eleven weeks go over 1,350.** The biggest is July 4th, at 3,234 cases (1,884 over). The same 11 weeks are over in the low and high cases too.
>
> **What comes out if a buyer says no**
>
> | Tentative event | Cases |
> |---|---|
> | Harborside Tailgate dip, October | 852 |
> | Harborside salsa end cap, August | 414 |
> | Colby Labor Day dip ad | 128 |
>
> Without Tailgate, both of its October weeks drop back under one shift. Each event has a Yes/No switch on the Tentative events tab, and changing it updates the whole workbook.
>
> **What drives the change**
> - **Harborside dip** is up 17%. I carried forward its growth of about 7% a year per store, then added the new stores and a heavier promotion calendar.
> - **Harborside salsa** keeps sliding at 7% a year per store.
> - **Fontaine's and Colby** are held flat per store. Colby's increase is mostly from having a full year.
>
> **Where I'm least sure**
> - **Fontaine's July 4th end cap** is their first, so I used Harborside's results. That adds 220 cases over an ad alone.
> - **The two Fontaine's closings** are taken out at the average store's volume. If you know what Haverhill and Salem actually sell, send it and I'll adjust.
> - **Colby** has only eight normal months of history, so its low-to-high range is wider.
>
> As a check, I ran the same method on data through June 2025 and had it forecast the rest of that year. Dip came in 1.8% under actual and salsa 0.6% over. The Assumptions tab explains the trends, seasons and lifts in plain words for Sanjay.
>
> Kayla
>
> Attached: `output/Souhegan_2026_volume_forecast.xlsx`

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 1 | 1 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Everything asked for is there, last year's totals match the store data, and the overloaded kitchen weeks are right. The two known faults barely move the range and do not change the packing schedule.
- **Nothing** (counts). Everything asked for is there, the 2025 totals match the scan data, and the over-capacity weeks are right. The typed week list is correct as delivered, and the low/high slip is too small to change any packing decision.
- **Nothing**. Everything asked for is there, last year's totals match the sales data, and the over-capacity weeks are correctly marked. The two known faults are tiny or only matter if someone later changes the settings.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The workbook says everything recalculates, but the Summary list of weeks over one shift is 11 typed dates. Change the shift size or drop an event and weeks are not added or removed. It is correct as delivered, and the Kitchen weeks tab does update. *(does not work)*
2. The low case is described as everything going wrong at once, yet it uses a smaller sales drop after each ad, and the high case a bigger one. These should be swapped. It moves the yearly dip range by only about 110 cases. *(reasoning or advice)*

The verdict: A sound, complete forecast: weekly and period volumes, 2025 actuals, tentative events and the 11 weeks over kitchen capacity all hold up, with assumptions plainly explained. Its only faults are small: a Summary list that does not update and a slight slip in the low-high range.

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
| What it does best | It separates holiday demand, store changes and account trends from promotion lift, then backs the method with a test against late-2025 sales. | It separates trend, season, holidays and promotion lift properly, handles every oddity in the history, and tests the method against late 2025. | It separates trend, season, holidays and promotion lift, explains each in plain words, and tests the method against actual late-2025 sales. |
| What holds it back | The Summary's list of weeks over one shift is typed in, so it will not add or drop weeks if assumptions change. | The Summary's list of over-shift weeks is typed in, so it will not add or drop weeks if the plan changes. | The Summary's list of over-capacity weeks is typed in, so it will not add or drop weeks if the plan changes. |
| Why this grade | Everything requested is there and correct as delivered, including the 11 over-capacity weeks and what each tentative event is worth. It catches the traps in the history and explains assumptions plainly. The two slips barely matter. | Everything asked for is there and correct: weekly cases, period ranges, overloaded kitchen weeks and tentative events. Assumptions are in plain words and backed by a test. The two small slips would not change the packing plan. | Everything requested is there and correct: weekly splits, period ranges, tentative events and over-capacity weeks. It handles the traps in the data and adds a yes/no switch for events and a running packing balance. The slips are trivial. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Everything requested is there, totals match the sales data, and the over-capacity weeks are right. Switching off tentative events corrects the numbers; only some labels stay. The loosely worded accuracy claim would not change the packing plan.
- **Nothing** (the middle answer). Every requested piece is there, totals match the sales data, all calendar events are included, and over-capacity weeks are marked correctly. The typed event labels and loosely worded promotion accuracy would not change the packing plan.
- **Nothing**. Everything requested is there, and the forecast method came within 2% when tested on late 2025. The typed-in week list and the optimistic accuracy wording don't change the plan numbers or the kitchen's packing decisions.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**. Replace the Summary's typed week list and the promotion labels on the weekly and kitchen tabs with formulas that follow the switches, leave spare rows, then test each switch.
- **45 minutes** (counts). Replace the typed list of over-limit weeks and the promotion labels on the summary, weekly and kitchen tabs with formulas that follow the Yes/No switches, then test each switch.
- **50 minutes**. Replace the typed over-capacity list and promotion labels with formulas that follow the Yes/No switches and inputs, leave room for extra weeks, then test each switch.

### Confirmed mistakes

Mistakes that matter:

1. The message says switching a tentative event off updates the whole workbook. The Summary's list of over-capacity weeks and the promotion labels are typed in, so cancelled events still show, and newly over-capacity weeks are left out if inputs change. *(does not work)*

Slips that would do no harm:

1. The assumptions say ads landed within about 10% of average, shelf tags 15% and coupons 25%. Its own evidence shows much wider swings, with dip coupons from 44% under to 73% over. These are typical misses, not outer limits. *(fact or figure)*

The verdict: A sound, complete forecast: the volumes, promotion effects, tentative-event values and 11 over-capacity weeks all hold up, with clear explanations. Its Summary list does not update properly when events or capacity change, and it understates how much promotion results have varied.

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
| What it does best | It separates promotion effects from trend, season and holidays, then warns that one shift cannot cover Big Game or the full year. | It separates trend, season, holidays and promotion lift properly, handles every oddity in the history, and turns the result into clear kitchen warnings. | It separates trend, season, holiday and promotion effects soundly, tests the method on late 2025, and warns early about the Big Game packing shortfall. |
| What holds it back | The Summary's over-capacity week list and promotion labels are typed in, so they go stale when an event is switched off. | The Summary's over-capacity week list and promotion labels are typed in, so they go stale when an event is switched off or inputs change. | The Summary's over-capacity list and promotion labels are typed in, so they go stale when events or inputs change, despite the message's claim. |
| Why this grade | Everything requested is there. Account totals match the sales data, odd weeks in the history are handled properly, and the method was tested on 2025. The stale labels are a nuisance, but the case numbers still update correctly. | Everything asked for is there and usable as delivered. It tests its method against 2025 results and warns that the kitchen falls short within days. The typed-in labels matter only if inputs change later. | Everything requested is there, the history's odd spots are handled correctly, and the kitchen problem is spelled out. The numbers as delivered hold up; the stale list matters only after changes, and the live weekly tab still updates. |

<details>
<summary>1 report that did not hold when checked</summary>

- The low case for this event removes the end cap but leaves the ad at its full planned lift. Every other event's low is cut by 15%, and section 7 says low is "every assumption in that period leaning the wrong way at once". The low should be the ad-only lift less 15%, about 230 cases, not 270.
  - Dropped: Section 7 states this as the one exception: low drops the end cap only. At 270 against 490 it is already 45% below plan.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refit the whole model from the scan file and promo log (trend, season, holiday and tactic effects, with the same history set aside). Harborside dip came out about +7%/yr, Harborside salsa about -7%/yr, and dip lifts at TPR 28%, AD 75%, AD+EC 137%, DIG 16%, week-after -6%. All match the Assumptions tab.
- Rebuilt the backtest using only data through June 28, 2025. I got dip -1.7% and salsa +0.5%, against the stated -1.8% and +0.6%. The dip forecast was under actual in every period, as claimed.
- Summed 2025 actuals by account and line from the CSV. They match: dip 62,093 cases and salsa 23,359, at 8 and 12 units per case.
- Checked all 38 calendar events (dates, tactic, status) against the Event build tab. All are present, in the right weeks, and the three tentative events are right.
- Checked store changes: Harborside +4 from week ending May 9, Fontaine's -2 from week ending July 4, with dip and salsa counts kept separate. Correct.
- Checked the odd spots in the history: cooler stockout, Colby ramp-up, the event that did not run and the late tags. All were handled correctly.
- Recalculated the workbook in LibreOffice. No stored value differed from its formula result.
- Checked the weeks over 1,350: 11 weeks, 10,731 cases over, peak 3,234, year 622 short, about 807 short by Feb 7. All are right, and the same 11 weeks are over in the low and high cases.
- Set all three tentative switches to No. Dip dropped by 980 and salsa by 414, and both October weeks fell under one shift. The numbers update, but the Summary week list and the promotion labels do not.
- Changed the shift limit to 1,200. The count updated to 13 weeks, but the Summary list still showed 11.
- Compared the half-year units-per-store table with my own normalised figures. They agree within 0.1.
- Looked at page images of the Summary, period, weekly, kitchen, tentative and assumptions tabs. They are readable, with no overlaps.

Inspector 2:

- Recalculated the whole workbook in LibreOffice: no differences from the stored values and no errors
- Checked 2025 actuals against the scan file: all six account/line unit totals match (dip 62,093 cases, salsa 23,359), on the right 52-week year
- Checked all 38 calendar events for dates, tactic, account, status and week placement: all present and in the right weeks and periods
- Ran my own log regression (trend, season, holidays, tactics) on the scan data: Harborside dip +7.0% a year, Harborside salsa -7.4%, dip lifts TPR 28%, AD 75%, AD+EC 137%, DIG 15%; the workbook's inputs agree
- Checked the odd spots in the history (cooler outage, Colby ramp-up, the event that did not run, late Fontaine's tags): all handled correctly
- Checked store changes (+4 Harborside from week ending May 9, -2 Fontaine's from week ending July 4): correct
- Rebuilt the second-half 2025 back-test: dip -1.6%, salsa +0.3%, against the claimed -1.8% and +0.6%; consistent
- Checked the weeks over 1,350 and the running balance: 11 weeks, 10,731 cases over, -807 by February 7, -622 for the year; all correct
- Set all three tentative switches to No and recalculated: dip falls by 980 and salsa by 414 as stated, and both October weeks drop under one shift
- Changed the shift capacity and the coupon lift inputs to see whether every tab follows: the Summary week list does not
- Compared the stated spread of promotion results with the Lift evidence tab: the statement does not hold
- Viewed the Summary, period, salsa, kitchen, tentative and Assumptions page images: readable, nothing overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 2025 actual volume, from scan units divided by case pack (dip 8, salsa 12): dip 62,092 cases (Harborside 38,609; Fontaine's 16,645; Colby 6,838 from 43 weeks) and salsa 23,357 cases (Harborside 14,160; Fontaine's 6,616; Colby 2,581).
   - The work **agrees**
2. 2026 plan for dip is about 70,900 cases, up about 14% on 2025, with roughly 67,000 to 75,000 reasonable. About 59,000 is base and 12,000 is promotion. By account: Harborside about 45,100, Fontaine's about 17,100, Colby about 8,700. The gain comes from Harborside per-store growth and added stores, a full year at Colby, and a heavier promotion calendar.
   - The work **agrees**
3. 2026 plan for salsa is about 23,500 cases, roughly flat on 2025, with about 22,300 to 24,800 reasonable. About 21,400 is base and 2,100 is promotion. By account: Harborside about 13,900, Fontaine's about 6,500, Colby about 3,150. Harborside's decline per store is offset by more stores and a full year at Colby.
   - The work **agrees**
4. Underlying yearly trend per store, after removing promotions, the August 2024 short-ship weeks and store count changes: Harborside dip about +6 to +7%, Fontaine's dip about +1%, Harborside salsa about -7%, Fontaine's salsa about flat. Colby has no year-over-year history, so its seasonal pattern has to be borrowed from the other two accounts, with its March to April 2025 ramp-up left out.
   - The work **agrees**
5. First-week lift over base, measured against the seasonal level: dip TPR about +28%, circular ad +75%, ad with end cap +137%, digital coupon +15%. Salsa TPR about +29 to +34%, ad +85%, ad with end cap +160%, digital coupon +14%. Second weeks run weaker, and the week after an ad event falls about 6 to 7% below base.
   - The work **agrees**
6. Dip exceeds 1,350 cases in 11 weeks of the plan. Approximate cases by week ending: 1/31 2,015; 2/7 2,840; 4/4 1,850; 5/23 2,700; 7/4 3,240 (the peak, about 1,900 over); 9/5 2,890; 10/24 1,610; 10/31 1,460; 11/28 1,820; 12/19 2,800; 12/26 2,350. The two October weeks go over only because of the tentative Harborside Tailgate ad.
   - The work **agrees**
7. The three tentative events are worth about 1,350 cases: Harborside dip Tailgate ad (HM-26-14) about 820, Harborside salsa Late summer ad with end cap (HM-26-10) about 400, Colby dip Labor Day ad (CF-26-07) about 130. All are net of the dip in the week after.
   - The work **agrees**
8. Two holidays move in the scan calendar and the seasonal lift must move with them: Easter falls in week 14 (week ending 4/4/2026) against week 16 in 2025 and week 13 in 2024, and Labor Day shopping falls in week 36 (week ending 9/5/2026) against week 35 in both prior years.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
