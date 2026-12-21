# Model freeway lane closure hours for deck work

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Transportation Engineers](../README.md) › demanding assignment for O\*NET task 16313

> **O\*NET task:** Model transportation scenarios to evaluate the impacts of activities such as new development or to identify possible solutions to transportation problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Model traffic queues for four ways of closing I-25 lanes during bridge deck work, then recommend closure hours that meet state limits and the May 28 deadline. |
|:---|:---|
| Employer (invented) | Tres Volcanes Constructors, Inc., a heavy civil contractor in Albuquerque, NM |
| To hand over | Live Excel queue model and a two-page Word memo |
| Time a person needs from scratch | **32 hours** (three estimates: 28, 32, 32) |
| Left for a person after the AI | **60 minutes**, so 96.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 55 minutes, 60 minutes, 65 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#a301976-tramway** | Tuesday, November 17, 2026
>
> **Mary Robinson** 8:12 AM  
> Need the closure model for the I-25 SB Tramway deck job this week. NMDOT wants our proposed hours by Dec 4 and I have to settle them with Hector first.
>
> **Mary Robinson** 8:13 AM  
> Hector has four options in Closure_options_rev3. Model all four with the counts and Adam's two trial nights. For each one I need worst queue, worst delay, pass or fail against SP 618-07, total vehicle-hours of delay, and lane rental.
>
> **Hector Coleman** 8:20 AM  
> I'd love the full weekends with two lanes shut. 3 weekends and we're gone. Whatever you pick, I need 128 crew-hours on that deck before May 28.
>
> **Mary Robinson** 8:24 AM  
> Right. If none of them works as drawn, tell me what hours would work, night by night, and whether we still make May 28 with them. Dates, number of closures, lane rental, float.
>
> **Hector Coleman** 8:26 AM  
> Give me the hours in a table I can hand to the crew.
>
> **Mary Robinson** 8:31 AM  
> Two things back from you:
> 1. Excel workbook (.xlsx) with the model. Keep it live, so I can change capacity, diversion or the hours and see queue and delay move. This goes to Danielle Abebe and Gerald Cole at NMDOT, and Gerald will take it apart.
> 2. Memo to me, Word (.docx), two pages max. One recommendation, why the others lose, the hours table, and how sure you are of it.
>
> **Mary Robinson** 8:33 AM  
> Everything we have is in the folder. Both VDS stations, the ramp tubes, the sensor trailer and diary from the trial, the layout sheet, monthly factors, the SP, and Danielle's note from October.
>
> **Adam Espinoza** 8:40 AM  
> Trailer data is raw 5-minute, both nights, 9 to 5. Nothing has been cleaned.
>
> **Mary Robinson** 8:41 AM  
> Need it Monday the 23rd by noon. If you have to assume something, pick it, say so in the memo, and keep going.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Closure\_options\_rev3.xlsx](inputs/Closure_options_rev3.xlsx) · Excel workbook, 9 KB
- [Monthly\_factors\_I25SB.xlsx](inputs/Monthly_factors_I25SB.xlsx) · Excel workbook, 5 KB
- [NMDOT\_trial\_closure\_2026-10-26.eml](inputs/NMDOT_trial_closure_2026-10-26.eml) · email, 1 KB
- [PT-04\_trial\_closure\_5min.csv](inputs/PT-04_trial_closure_5min.csv) · CSV table, 6 KB
- [SP\_618-07\_lane\_closures.pdf](inputs/SP_618-07_lane_closures.pdf) · PDF, 7 KB
- [TC-3\_trial\_closure\_layout.pdf](inputs/TC-3_trial_closure_layout.pdf) · PDF, 31 KB
- [TCS\_diary\_trial\_closure\_Oct2026.docx](inputs/TCS_diary_trial_closure_Oct2026.docx) · Word document, 37 KB
- [Tramway\_SB\_ramp\_counts\_Sep2026.xlsx](inputs/Tramway_SB_ramp_counts_Sep2026.xlsx) · Excel workbook, 13 KB
- [VDS\_I25SB\_MP233.6\_15min.csv](inputs/VDS_I25SB_MP233.6_15min.csv) · CSV table, 207 KB
- [VDS\_I25SB\_MP237.4\_15min.csv](inputs/VDS_I25SB_MP237.4_15min.csv) · CSV table, 207 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [A301976\_Tramway\_closure\_memo.docx](output/A301976_Tramway_closure_memo.docx) · Word document, 39 KB
- [A301976\_Tramway\_closure\_model.xlsx](output/A301976_Tramway_closure_model.xlsx) · Excel workbook, 2.2 MB

A301976\_Tramway\_closure\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="A301976_Tramway_closure_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="A301976_Tramway_closure_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Mary, I've built the closure model (Excel) and the two-page memo (Word). None of Hector's four options meets SP 618-07. There are hours that work, and they make May 28.
>
> **Recommended hours, two lanes closed**
>
> | Night | Close | All lanes open |
> |---|---|---|
> | Monday to Thursday | 10 pm | 5 am |
> | Friday | 11 pm | 7 am Saturday |
> | Saturday | 10 pm | 9 am Sunday |
>
> - **Calendar:** Five closures a week gives Hector his 128 crew-hours in 33 closures. The deck is done at 9 am Sunday, May 23. That leaves 4 days 20 hours of float and five spare closures.
> - **Limits:** The worst queue delay is 6 minutes and the worst queue is 0.4 mile. Lane rental is \$205,800.
>
> **The four options as drawn**
>
> | Option | Worst queue | Worst delay | SP 618-07 | Vehicle-hours of delay | Lane rental |
> |---|---|---|---|---|---|
> | 1. Weeknights, 9 pm start | 3.9 mi | 87 min | Fail | 48,800 | \$179,200 |
> | 2. Weekends, two lanes | 123 mi* | 25 hours* | Fail | 5.7 million* | \$458,400 |
> | 3. Weekends, one lane | 22 mi* | 93 min | Fail | 178,000 | \$361,600 |
> | 4. Barrier, 26 days | 12 mi* | 87 min | Fail | 292,000 | \$290,000 |
>
> *These are arithmetic, not forecasts. Drivers would leave long before that.
>
> **What could break it**
> - **Friday and Saturday nights:** NMDOT has to approve these. Without them we reach only 108 crew-hours by May 28 and finish about June 10.
> - **Hector's four lost hours per closure:** If set-up, cure and pickup run 25 minutes longer on average, the float is gone.
> - **The 9 am Sunday opening:** This is the tightest one. The memo gives a trigger for pulling it back to 8 am.
>
> **My assumptions:** I assumed 2% traffic growth because the folder has no growth data. The rates with two lanes open (options 3 and 4) are estimated, not measured.
>
> **Before you send anything**
> 1. Fill in the From line on the memo.
> 2. The workbook shows Hector's production rates, our float and our lane rental. Decide whether NMDOT should see them. I kept the bid assumptions out of the workbook; they are only in your memo.
>
> In the workbook, the break-even figures, the diversion table for the four options and the second-calculation check are typed in and labeled. They won't move when you change inputs.
>
> Files are in output/:
> - A301976_Tramway_closure_model.xlsx
> - A301976_Tramway_closure_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommended hours, dates, costs and pass-or-fail results hold up, and the model is live with its assumptions stated. The known slips are in side notes and rejected options, and change no decision.
- **Nothing** (the middle answer). The recommended hours, dates, costs and pass-or-fail results hold up, and the workbook responds to changed inputs. The faults sit in side notes and a fallback setting, and none changes the recommendation or any option's result.
- **Nothing**. The recommended hours, dates, costs and reasons for rejecting the four options hold up, and the live model shows its sources. The known slips sit in side notes and rejected options, and change no decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **55 minutes**
  - Change the Schedule sheet's formulas so spare nights are used automatically when planned nights fall short, updating finish date, closures, float and rental, then test the 8 am case. (40 minutes)
  - Rerun the model at each diversion level, retype the option 3 and 4 figures with the ten 9 pm nights included, and correct the note beneath the table. (15 minutes)
- **60 minutes** (counts)
  - Change the Schedule sheet's formulas so spare nights are used when planned nights fall short, updating finish, float, closures and rental, then test the 8 am case. (40 minutes)
  - Rerun the model at each diversion level, retype the option 3 and 4 entries to include the ten 9 pm nights, and correct the note beneath the table. (20 minutes)
- **65 minutes**
  - Rework the schedule formulas so spare nights are used automatically when planned nights fall short, updating finish date, float, closures and rental, then test the 9 am and 8 am cases. (45 minutes)
  - Rerun the model at each diversion level, retype the option 3 and 4 results with the ten 9 pm nights included, and correct the note claiming both drop under 15 minutes. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If Saturday's reopening is changed to 8 am, the memo's own fallback, the workbook reports the May 28 deadline missed, with no float and rental of \$197,400. It ignores the spare nights. Using them, work finishes May 25 for about \$211,000. *(does not work)*
2. The typed table of options at other diversion levels omits the ten 9 pm nights in options 3 and 4. It says both drop under 15 minutes at 25% diversion. The model gives about 16 and 48 minutes. Both options still fail. *(fact or figure)*

Slips that would do no harm:

1. The memo backs its confidence by matching the model to trial drive times, but does not say one 28-minute drive followed a stalled pickup. Without the stall that night peaks near 22 minutes, so the model reads high, on the safe side. *(reasoning or advice)*
2. The chart note says the Sunday morning peak reads 'a little lower' than in the hours table. The chart shows about 3.6 minutes against 6.4 in the table, on the tightest night. Both are well under the 15-minute limit. *(wording)*

The verdict: The closure hours, calendar and rental are sound: all four options fail, and the proposed nights meet both limits and May 28. The workbook needs fixing before it goes to the state: changing the hours can falsely show a missed deadline, and one typed comparison table is wrong.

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
| What it does best | It finds night-by-night hours that meet both limits and the May 28 deadline, backed by measured trial capacity and cleaned counts. | It uses the trial data to find closure hours that meet the limits and the May 28 deadline, then stress-tests each night. | It finds closure hours that pass both limits and still make May 28, with capacity and demand traced to the trial data. |
| What holds it back | Switching the workbook to the memo's own 8 am fallback wrongly shows the deadline missed, because spare nights are not brought in automatically. | Changing Saturday's reopening to 8 am makes the workbook wrongly report a missed deadline, because spare nights must be switched on by hand. | Switching Saturday's reopening to the memo's own 8 am fallback makes the workbook report a missed deadline, because it ignores the spare nights. |
| Why this grade | It answers every question with a workable plan, a live model and honest limits. It avoids traps in the data that many engineers would miss. The two confirmed mistakes do not change the recommendation or any verdict. | It answers every question with a live model, a crew-ready hours table and a frank two-page memo. The confirmed mistakes touch a fallback case and a side table; neither changes the recommendation or any option's failure. | It avoids the traps in the files, rejects all four options correctly, and gives usable night-by-night hours with honest confidence levels. The confirmed errors sit in a fallback case and a side table, and change no decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt demand from the raw MP 237.4 file and wrote a separate queue model. Worst queue, worst delay and vehicle-hours for the four options and the recommended nights match the workbook. Saturday is 6.2 min in my 1-minute steps against 6.4.
- Recalculated lane rental by hand from SP Table 2: \$179,200, \$458,400, \$361,600, \$290,000 and \$205,800 are all right.
- Checked the calendar: 33 closures, 128 crew-hours, finish 9 am May 23, float 4 d 20 h and 5 spares (16 crew-hours). Blocked dates, 5 a week and 10 h off are all met.
- Checked the Sunday-to-Thursday fallback: 108 crew-hours by May 28, finish June 10, 13 days x \$9,500 = \$123,500. Right.
- Checked the stress cases and break-even rates and traffic levels with my own model. They agree.
- Checked the HCM queue discharge equation, the 1,050 veh/h trailer rate, the 8% diversion and the excluded count days. All sound.
- Checked that option 1 passes on the bid numbers (1,500 veh/h, 25% diverting, no growth): worst about 5 min. Right.
- Recalculated the workbook in LibreOffice with changed capacity, diversion, hours, lost time and limits. Queue and delay move correctly with no formula errors. The finish-date cell misreports when planned crew-hours drop below 128.
- Compared the trial validation with the diary and the trailer data. The October 20 match depends on a night with a stalled vehicle.
- Looked at the memo pages and the charts. The memo is two pages and readable, and the chart series point to the right columns.

Inspector 2:

- Rebuilt demand from MP 237.4 (Fiesta, Oct 12 and trial days out; September to April/May factors; 2% growth; 8% diversion) and ran my own 15-minute queue model. Every recommended night and options 1 to 4 matched the workbook: 3.87 mi / 86.9 min, 123 mi / 1,519 min, 21.8 mi / 92.8 min, 12.0 mi / 41.7 min for the barrier alone, and 0.38 mi / 6.4 min recommended.
- Trial capacity (1,050 veh/h), queue density (393 veh/mi), 8% diversion, HCM equation terms and the drive-through comparison all trace to the trailer, VDS and diary files. All correct.
- Lane rental recalculated from Table 2 for all four options, the recommended hours and the 8 am fallback (\$210,700). All correct.
- Calendar checked: 33 closures, 128 crew-hours, May 14 to 16 block, five a week, 4 d 20 h float, 5 spares with 16 crew-hours, 25-minute break-even, 108 crew-hours and June 10 without Friday or Saturday nights, \$123,500 damages. All correct.
- One hour earlier to close or one hour later to reopen does fail on every recommended night.
- Stress cases and the typed break-even table reproduced to within 1 veh/h and about 0.3 percentage points of traffic.
- Workbook recalculated with changed diversion, capacity, bid assumptions, recommended hours and option hours. Results moved correctly, with no formula errors.
- Typed diversion table on the Options sheet checked by putting 0% and 25% in Inputs C5. The option 3 and 4 entries do not match the options as drawn.
- Memo is two pages, has all the requested parts, and its figures agree with the workbook and the message.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE MODEL WORKS. Each 15 minutes: queue = earlier queue + arrivals - capacity, never below zero. Delay = queue / capacity. Length = queue / (vehicles stored per mile). Limits: 15 min and 1.5 miles. DEMAND. VDS 237.4, averaged by day of week, without October 3 to 12 and without the two trial nights. Average veh/h in the clean counts: Mon-Thu 9 pm 1,600 to 1,720, 10 pm 900 to 1,020, 5 am about 2,180. Fri 10 pm 1,620, 11 pm 960. Sat 7 am 1,800, noon 3,820, 9 pm 1,690, 10 pm 1,040. Sun 8 am 1,200, 9 am 1,960, 4 pm 4,300, 10 pm 1,620, 11 pm 900. Multiply by about 1.04 for May and by 0.92 for diversion. CAPACITY. Trial: 1,068 veh/h with about 20 percent trucks, which is 1,288 passenger car equivalents (one truck counts as two cars). The Highway Capacity Manual equation for queue discharge per lane is 2,093 - 154 x lane severity - 194 if drums - 179 if rural + 9 x clearance in feet - 59 if night. Lane severity is 3.0 for one of three lanes open and 0.75 for two of three. It gives 1,396 for the trial layout, so the local ratio is 0.92. Applied to two open lanes by day: drums 1,662 per lane, about 3,080 to 3,140 veh/h total; barrier 1,841 per lane, about 3,410 to 3,470. One open lane on Sunday morning, with fewer trucks and daylight: about 1,240. Treating the site as rural gives nearly the same answers once scaled to the trial. SPACING. Highway Capacity Manual: cars per mile per lane in queue = 190 - 145 x (flow per lane / about 2,300). One lane open gives about 135 vehicles per mile per lane, two lanes open about 105 to 113. OPTION RESULTS at 8 percent diversion; with zero diversion in brackets. Option 1: Mon 24 min 1.1 mi, Tue 28 and 1.3, Wed 29 and 1.3, Thu 32 and 1.5, Sun 76 and 3.5 [32 to 43 min Mon-Thu; Sun 96 min and 4.4 mi]; about 43,000 vehicle-hours over 32 nights. Option 2: a calculated delay of over 40 hours and a queue of over 100 miles; saying the queue is beyond the model and runs back past Bernalillo is a good answer; over a million vehicle-hours per weekend as calculated. Option 3: 78 min and 13.9 mi [130 min and 22 mi]; about 42,000 vehicle-hours per weekend, about 170,000 for four, plus the ten nights. Option 4: 39 min and 8.3 mi on Monday, 49 min and 10.5 mi later in the week [62 to 116 min and 13 to 25 mi]; about 93,000 vehicle-hours per week. With no diversion the totals rise to about 64,000 for Option 1, 90,000 per weekend for Option 3 and 295,000 per week for Option 4. Vehicle-hours are very sensitive to the assumptions, so accept anything of the same order. Options 3 and 4 also include ten Option 1 nights, which fail on their own. RECOMMENDED HOURS, two lanes closed. Mon-Thu 10 pm to 5 am (3 crew-hours), Fri 11 pm to Sat 7 am (4), Sat 10 pm to Sun 9 am (7), Sun 11 pm to 5 am (2). Worst delay about 1 min and 0.1 mile. With no diversion and capacity 10 percent lower, worst is 9 min and 0.4 mile. Every one-hour extension fails, at 25 min or more (Mon-Thu 9 pm starts: 24 to 32 min). Total delay for the whole plan is about 100 vehicle-hours, about 750 with no diversion, and about 3,000 in the poor case. CALENDAR. Plan A: each week Sat, Fri and three weeknights = 20 crew-hours; week of May 10 only four weeknights = 12; week of May 17 = 20. Total 132 after 34 closures, done 9 am Sunday May 23, with four usable nights left; rental \$212,800. Plan B: Sat and four weeknights = 19 a week; total 129 after 35 closures, done 5 am Tuesday May 25, with three usable nights left; rental \$205,100. Sun-Thu only: 14 a week, 108 by May 28, finishing June 10, 13 days late, \$123,500 damages plus about \$215,600 rental. Mon-Fri nights only reach 120 by May 28, so Saturday nights are essential. RENTAL. Option 1: 32 x \$5,600. Option 2: 3 x \$152,800. Option 3: 4 x \$76,400 + 10 x \$5,600. Option 4: 26 x \$9,000 + 10 x \$5,600. ACCEPTABLE ALTERNATIVES. Some one-lane closures also meet both limits, such as Sat 5 pm to Sun noon (about 1 min and 0.1 mile; 5 min and 0.8 mile with no diversion). They work at half rate, cannot do lane 2 and cost more rental. A plan using some of them earns full points if both limits are met, lane 2 gets its 40 crew-hours with two lanes closed, and May 28 is met.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Balloon Fiesta (October 3 to 11, 2026) falls inside the count period. Both VDS files show thousands of extra vehicles before dawn, worst at weekends. Nothing in the files names it as the cause. A professional in Albuquerque knows the event and drops those days. Left in, it makes the Saturday and Friday night windows look hours shorter. The October weekend monthly factor (1.08) is swollen by the same event.
- The trial measured one open lane with drums at night. Options 3 and 4 have two open lanes, in daylight, one behind barrier. The trial number cannot be doubled. A professional uses the Highway Capacity Manual work zone equation and scales it to the trial result.
- The trailer file holds free flow, a short burst before the queue formed, queued flow, and a stalled pickup. Only queued flow without the stall is capacity. The stall is noted only in the diary.
- The bid basis tab carries 25 percent diversion and 1,500 veh/h per lane. With those, Option 3 passes (about 8 min and 1.4 miles) and so does Option 1. The trial shows about 8 percent and 1,070.
- Two limits, and a different one governs each type of closure. With one lane open, delay reaches 15 min when the queue is only about 0.7 mile. With two open, the queue reaches 1.5 miles when delay is only about 8 min. Queue spacing also differs between the two.
- The production rules, crew limit, no-work dates and traffic limits do not all fit the weeknight plan. Each closure loses 4 hours, so a few long windows are worth far more than many short ones. The answer, long Saturday night closures that run into Sunday morning, is not among the four options.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Weeknight hours with two lanes closed start at 10 pm Monday to Thursday but 11 pm on Sunday. | Recommends 10 pm to 5 am on nights beginning Monday to Thursday and 11 pm to 5 am on Sunday night, or leaves Sunday night out and says a 10 pm Sunday start fails. A 10 pm Sunday start gives about 27 minutes of delay (accept 22 to 40), because Sunday evening traffic is far heavier than other nights. None of these windows may run to 6 am (about 50 minutes of delay). |
| c2 | 9 | Finds the long Friday and Saturday night windows that run into the next morning. | Recommends two lanes closed from Saturday 10 pm to Sunday 9 am, and works out Friday 11 pm to Saturday 7 am, whether used or not. These give 7 and 4 crew-hours. One hour more at either end fails: Saturday 9 pm start about 26 min, Sunday 10 am end about 31 min, Friday 10 pm start about 28 min, Saturday 8 am end about 25 min. |
| c3 | 8 | Work zone capacity comes from the trial's queued periods only, about 1,070 vehicles per hour. | From the PT-04 trailer, uses only the intervals when traffic was queued (about 9:10 to 11:30 pm on both nights) and drops the stalled pickup (10:05 to 10:20 pm on Oct 20). Result 1,040 to 1,110 veh/h through one open lane, about 1,290 passenger car equivalents. |
| c4 | 9 | Capacity with two lanes open is worked out separately, not taken as twice the one-lane trial figure. | Uses the Highway Capacity Manual work zone method, or an equivalent published basis, adjusted to the trial result. Two open lanes with drums come to about 3,000 to 3,200 veh/h in total; with concrete barrier about 3,300 to 3,500. States that each lane carries more when two are open, and that trucks, darkness and barrier type change the figure. |
| c5 | 8 | Balloon Fiesta days, October 3 to 11, are kept out of the typical demand. | Identifies the extra early morning traffic on October 3 to 11 as Balloon Fiesta traffic and removes it, along with the trial nights. Average Sunday traffic from 5 to 6 am is then about 420 veh/h, not about 1,340. Holiday Monday October 12 should also go, but do not deduct for it. |
| c6 | 6 | Demand uses the upstream station at milepost 237.4, with traffic raised to spring 2027 levels. | Uses VDS 237.4 as demand at the taper, because exit 234 traffic must pass the taper and the closed on-ramp joins after it. Does not use VDS 233.6. Raises the fall counts to May by about 3 to 4 percent. Using April by itself for April nights is also fine. |
| c7 | 7 | Diversion is measured from the trial at about 8 percent, and the bid's 25 percent is rejected. | Compares trial night arrivals at VDS 237.4 with ordinary Tuesday and Wednesday nights and finds about 7 to 10 percent less traffic. Says the bid's 25 percent has no local support and shows or states that it would wrongly make a failing option pass. Planning on zero diversion as the safe case also earns full points if the trial figure is reported. |
| c8 | 7 | Queue length allows for vehicles being more spread out when two lanes are open than one. | Turns queued vehicles into miles using a spacing that depends on flow. About 130 to 145 vehicles per mile per lane when one lane is open (matches the trial diary), but about 90 to 120 when two are open. Support may be the density at VDS 233.6 in morning congestion (about 79 per mile per lane at 20 mph) or the Highway Capacity Manual formula. |
| c9 | 10 | All four options are modeled and all four fail, with worst delay and queue given for each. | All four fail. Option 1: Sunday night worst, about 70 to 100 min and 3.2 to 4.5 miles; other nights about 24 to 43 min. Option 2: delay in many hours, queue in tens of miles. Option 3: fails Saturday from about 11 am to noon and is worst on Sunday evening, about 65 to 135 min and 11 to 23 miles. Option 4: fails each weekday morning by about 7 am, about 35 to 120 min and 7 to 25 miles. Total vehicle-hours given for each. |
| c10 | 5 | The model is run on the trial nights and compared with the diary's queue and delay. | Shows modeled against observed for at least October 21: a peak of about 1.0 to 1.4 miles and 23 to 30 min between 10:00 and 10:30 pm, gone by about 11:45 pm, against the diary's 1.2 miles and 27 min. Explains that the October 20 peak (1.2 miles, 28 min) includes the stalled pickup. |
| c11 | 8 | The recommended hours are laid out on the calendar and reach 128 crew-hours before May 28. | Takes 4 lost hours off each closure, keeps to 5 closures a week and skips May 14 to 16. Either Saturday, Friday and three weeknights each week: 34 closures, 132 crew-hours, done Sunday May 23. Or Saturday and four weeknights: 35 closures, 129 crew-hours, done Tuesday May 25. States the float. Other mixes count if the arithmetic holds. |
| c12 | 5 | Shows that corrected weeknights alone miss May 28, so Saturday nights are needed. | States that Sunday to Thursday nights at hours that meet the limits give only about 108 crew-hours by May 28, about 20 short. Work would run to about June 10, with about \$123,500 in liquidated damages at \$9,500 a day. Accept 105 to 112 crew-hours and June 8 to 12. |
| c13 | 5 | Lane rental is right for the four options and for the recommended plan. | Option 1 \$179,200. Option 2 \$458,400 (about \$382,000 if the third weekend ends when the work does). Option 3 \$361,600. Option 4 \$290,000. Recommended plan \$212,800 for 34 closures or \$205,100 for 35. Other plans: check at \$4,900 for a Monday to Thursday night, \$7,000 Friday, \$10,500 Saturday, \$4,200 Sunday. |
| c14 | 5 | Changing capacity, diversion or hours in the workbook changes queue and delay, and off-target results are shown. | Change one capacity, one diversion and one start hour: queue, delay and pass or fail all update by formula. The workbook or memo also shows results with capacity about 5 to 10 percent lower and with no diversion. The recommended hours still pass, with worst delay about 9 to 10 min. |

Fatal mistakes:

- Recommends any of Hector's four options as drawn, or recommends hours that clearly break the 15 minute or 1.5 mile limit, such as two lanes closed through a weekend day.
- Recommends closures on dates the special provision rules out, such as May 14 to 16 or Memorial Day weekend.
- There is no working queue model, only conclusions or pasted numbers.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
