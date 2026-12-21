# Forecast operator error rates for ammonia jobs

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Human Factors Engineers and Ergonomists](../README.md) › everyday assignment for O\*NET task 16394

> **O\*NET task:** Apply modeling or quantitative analysis to forecast events, such as human decisions or behaviors, the structure or processes of organizations, or the attitudes or actions of human groups.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Predict how often cold storage technicians will make critical errors on three ammonia jobs, today and after approved changes, so a safety review team can use the numbers. |
|:---|:---|
| Employer (invented) | Fall Line Refrigeration Safety, LLC, Macon, GA |
| To hand over | Excel workbook with summary, seven event worksheets and demand counts |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 16) |
| Left for a person after the AI | **15 minutes**, so 98.3% of a person's time is saved (three judges: 15 minutes, 15 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Wanda Mensah <wanda@falllinesafety.com>  
> **To:** Svetlana Nakamura <svetlana@falllinesafety.com>  
> **Cc:** Olga Day <olga@falllinesafety.com>  
> **Date:** Tuesday, February 10, 2026, 8:14 AM  
> **Subject:** Echeconnee human error numbers for the LOPA (26-014)
>
> Good morning Svetlana,
>
> I hope the weekend with your folks was lovely. I have a nice one for you.
>
> Olga is running the LOPA for Echeconnee Cold Storage on Thursday the 19th, and she needs our forecast of how often their technicians will get it wrong on three jobs: draining the oil pots, opening evaporator lines, and answering the high level alarm on LTR-1. Please do the SPAR-H quantification for the seven human events on her list, using our method card.
>
> She needs every event two ways: as the plant runs today, and with the changes Bruce has approved. His email from yesterday says what is in and what is not. Jeremy's walk-down notes have what you need to rate the factors, and the 2025 logs will give you the demand counts.
>
> Please send back one Excel workbook with:
>
> - a summary sheet Olga can put on the screen in the session, with the three scenarios, today and after the changes, what is driving each one, and whether the team can credit the alarm response
> - a worksheet for each event, with the rating on every factor and the evidence behind it
> - the demand counts and how you got them
>
> Keep the formulas live, because somebody in that room will want to change a rating and see what happens.
>
> Monday the 16th would be perfect, so Olga has time to read it. Thank you, as always. I sleep better when these are yours.
>
> Warmly,  
> Wanda
>
> Attached: Olga's event list, Jeremy's notes, the three SOPs, the 2025 work and alarm logs, Bruce's email, method card HF-03

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-014\_LOPA\_human\_event\_list.xlsx](inputs/26-014_LOPA_human_event_list.xlsx) · Excel workbook, 8 KB
- [26-014\_walkdown\_notes.docx](inputs/26-014_walkdown_notes.docx) · Word document, 39 KB
- [Contreras\_approved\_changes\_2026-02-09.eml](inputs/Contreras_approved_changes_2026-02-09.eml) · email, 2 KB
- [Echeconnee\_2025\_work\_and\_alarm\_logs.xlsx](inputs/Echeconnee_2025_work_and_alarm_logs.xlsx) · Excel workbook, 27 KB
- [Echeconnee\_SOP-07\_SOP-12\_SOP-21.pdf](inputs/Echeconnee_SOP-07_SOP-12_SOP-21.pdf) · PDF, 41 KB
- [HF-03\_SPAR-H\_method\_card.pdf](inputs/HF-03_SPAR-H_method_card.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Echeconnee\_26-014\_human\_error\_forecast.xlsx](output/Echeconnee_26-014_human_error_forecast.xlsx) · Excel workbook, 67 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Wanda,
>
> The workbook for Olga is ready. The team can't credit the LTR-1 alarm response, today or after the approved changes.
>
> | Scenario | Demands a year | Today, per year | After changes, per year |
> |---|---|---|---|
> | S1: release at the oil pot drain | 88 | 0.14 | 0.013 |
> | S2: release when an evaporator line is opened | 18 | 0.023 | 0.00028 |
> | S3: LTR-1 feed not stopped in time | 14 | 6.5 (fails 0.47 of the time) | 5.4 (fails 0.38 of the time) |
>
> **What drives each one**
> - **S1:** The oil inlet valve has no readable tag on any pot, and SOP-07 never says what "pumped down" means. The new tags give almost all of the improvement.
> - **S2:** Tags are missing or unreadable on 9 of 16 valve groups, and SOP-12 uses different unit numbers from the panel and tags.
> - **S3:** Five of the 14 alarms came when nobody was on site. On-call is at least 30 minutes away, and the cutout comes in 25. Even a perfect on-shift response would leave failure at 0.36, and credit needs 0.1. Closing HV-118 from home would change that, but it isn't approved.
>
> **Olga should run S2 both ways.** Our card treats a skipped permit check as a times-five factor. Jeremy found the lead never went up on 6 of the last 10 permits. If a check that isn't made catches nothing, S2 is about 0.15 a year today and 0.0032 after. The table shows the card's numbers; the Checks sheet has both. Bruce has put off the permit question, and this is a good reason to settle it.
>
> The other forecasts that the 2025 logs can test agree with them. The logs can't test HFE-02 or HFE-05.
>
> **Judgment calls**
> - I rated HFE-02 (pump-down not confirmed) as action only. Adding a diagnosis doubles S1 today and barely moves it after.
> - I kept HFE-06 (on-shift alarm response) at moderate complexity after the new SOP-21 page. Easing it doesn't change the credit answer.
> - None of the changes will be in place by the 19th; the last is due April 10. The "after" numbers assume a full year with all of them working.
>
> **Two things to handle before it goes on the screen**
> - The permit finding points to the shift lead, though the workbook doesn't name him. Mark was open with Jeremy about it, so someone might warn him first.
> - All three isolation slips logged in 2025 list T2 as first technician. The log doesn't say who turned the valve, and three is a small number. I left it out of the workbook and it didn't change any rating.
>
> Ratings change from drop-down lists on the event sheets, and the Summary numbers follow. The written explanations don't update.
>
> The workbook is `output/Echeconnee_26-014_human_error_forecast.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 2 |
| Without it | 18 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The forecasts, counts and evidence are sound and match the source files. But people will change ratings live in the meeting, and two menu choices would give a falsely safe answer without any warning.
  - Remove the two diagnosis-only choices from the action-step rating lists on all seven event sheets, because picking one silently turns the error rate to almost zero. (10 minutes)
  - Make the summary's advice on crediting the alarm response follow the YES/NO answer, or label it as fixed text written for the issued ratings. (5 minutes)
- **18 minutes** (counts). The forecasts, counts and evidence are sound and follow the method card. But people will change ratings live in the meeting, and two list choices give wildly low risk without warning. The fixes are quick.
  - Remove the two diagnosis-only choices from the action-step rating lists on all seven event sheets, then test that no choice silently turns an error rate to almost zero. (12 minutes)
  - Make the summary's "no credit" advice on the alarm response change with the YES/NO answer, or label it as applying only to the ratings as issued. (6 minutes)
- **20 minutes**. The forecasts, counts and evidence are sound and answer the request. But people will change ratings live in the meeting, and two spots could then show a badly wrong number or advice that contradicts the answer beside it.
  - Remove or block the two rating choices on the action lists that don't apply there, because picking one silently turns the error rate into almost nothing. (15 minutes)
  - Make the summary's advice on crediting the alarm response follow the live YES/NO answer, or label it as written for the issued ratings only. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Rating lists for action steps offer two levels meant only for diagnosis. Picking one multiplies the error rate by zero without warning, so the evaporator line release can jump from 1 in 43 years to 1 in 390,000. Those choices should be removed or blocked. *(does not work)*
2. The summary's advice to take no credit for the alarm response is typed text, though the page implies it updates. If the team tests remote valve closing, the answer turns to "YES" while the advice still says no credit. It should update or be labelled fixed. *(does not work)*

Slips that would do no harm:

1. The workbook says 2025 gives no evidence on skipped pump-down checks. Its own procedures note cites a May 20 oil drain with at most 26 minutes left for the repeat pump-down and drain, against a normal 30 or more. Both statements should mention it. *(fact or figure)*

The verdict: The forecasts, demand counts and no-credit conclusion are correct and well evidenced as issued. The weakness is live use: two invalid rating choices silently give falsely safe numbers, and the credit advice does not change when the answer beside it does.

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
| What it does best | All seven events, demand counts and the no-credit answer are right, and it flags that skipped permit checks could make the line-opening forecast too low. | All seven events are rated correctly to the method card with cited evidence, and it warns that the skipped permit check may make S2 too low. | All seven event forecasts follow the method card, trace to cited evidence, and are checked against 2025, flagging that the permit-check figure looks too low. |
| What holds it back | Action-step rating lists include two diagnosis-only choices that silently drive the error rate to almost nothing if picked live in the session. | Two diagnosis-only choices in the action rating lists silently zero the error rate, a trap in a session where people will change ratings live. | Changing ratings live can mislead: two menu choices silently zero an error rate, and the alarm-credit advice stays fixed when the answer flips. |
| Why this grade | The issued numbers follow the method card and match the plant logs, with evidence beside every rating. The faults appear only when someone picks certain options live, and are quick to fix. Most professionals would deliver less. | The issued numbers, demand counts and no-credit answer are right and well evidenced, with useful checks against 2025. The dropdown trap and fixed advice text need a quick fix, but most professionals would deliver less. | The issued numbers, demand counts and "no credit" answer are right and well evidenced, with a useful warning about skipped permit checks. The faults appear only when someone changes certain settings, and are quick to fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The forecasts, counts and no-credit answer are sound as issued. But people will change ratings live in the safety session, and two list choices silently make a release look almost impossible. That needs a quick fix first.
  - Remove the two diagnosis-only choices from the complexity and procedures lists for actions on all seven event sheets, then test that no choice gives a zero multiplier. (15 minutes)
- **15 minutes** (counts). The forecasts, counts and no-credit answer are sound as issued. But people will change ratings live in the safety meeting, and two choices on offer silently make a release look almost impossible.
  - Remove or block the two diagnosis-only choices in the action rating lists on all seven event sheets, then test that no choice turns the error chance to zero. (15 minutes)
- **25 minutes**. The forecasts, demand counts and no-credit answer are sound and follow the method card. But the ratings will be changed live in the meeting, and two list choices give a falsely safe result without warning.
  - Remove or block the two diagnosis-only choices in the action rating lists on all seven event sheets, so picking one cannot silently cut the error chance to almost nothing. (15 minutes)
  - Flag the May 20 oil drain as a possible skipped wait, and correct the event sheet, Checks sheet and cover message, which say the 2025 logs show nothing. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The rating lists for actions offer two choices the method card allows only for diagnosis. Picking one silently multiplies the error chance by zero: the evaporator-line release forecast drops from 1 in 43 years to 1 in 390,000. Those choices should be removed or blocked. *(does not work)*

Slips that would do no harm:

1. The work says the 2025 logs show nothing about skipping the pump-down wait. Its own evidence cites a May 20 drain with at most 26 minutes for the repeat pump-down and drain, against a normal 30 or more. That should be flagged as a possible case. *(reasoning or advice)*
2. The summary's advice to give the alarm response no credit is typed text, though the sheet's note implies it updates. If someone tests remote valve closing, the answer beside it turns to "YES" while the advice still says no credit. *(does not work)*

The verdict: The forecasts, demand counts and no-credit conclusion are all correct, well evidenced and clearly explained. The main fault is in the live workbook: two rating choices that should not be offered make a risk look almost zero, which could mislead the session.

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
| What it does best | Every rating is tied to evidence and the method card, and it warns that the skipped permit check could make the evaporator-line forecast about six times too low. | It gets all seven events, dependence and demand counts right, then shows the permit check could make evaporator releases far likelier than the method says. | Ratings, dependence and demand counts follow the method card and logs, and it shows the skipped permit checks could make S2 about six times worse. |
| What holds it back | Action rating lists include two diagnosis-only choices that silently collapse an error chance to almost nothing if someone picks one during the live session. | Action rating lists offer two diagnosis-only choices that silently turn the error chance to almost nothing, a trap in a live session. | Action drop-downs offer two diagnosis-only choices that silently zero the error chance, a trap when someone changes ratings live in the session. |
| Why this grade | The forecasts, demand counts and no-credit answer hold up against the source files, and the added checks go beyond what most would supply. The faulty list choices need a quick fix but don't affect the issued numbers. | The forecasts as issued are right, traceable and tested against the plant's 2025 record, with a clear no on alarm credit. The drop-down fault needs a quick fix but affects no reported number. | The delivered numbers are sound, traceable and checked against 2025 experience, with a clear answer on alarm credit. The drop-down trap needs a quick fix, but most professionals would deliver less insight and testing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted demands from the raw logs: 88 completed oil drains, 18 line openings, 14 LTR-1 demands (9 staffed, 5 on-call). All match.
- Worked all seven HEPs, the dependence levels and the three scenarios from card HF-03 before comparing. S1 0.14 / 0.013, S2 0.023 / 0.00028, S3 0.47 / 0.38 all match.
- Compared the Method sheet with the card: multipliers, three-factor adjustment, dependence table, 1E-5 floor and 0.1 credit limit all match.
- Checked the approved and not-approved changes and their dates against the Contreras email. All correct.
- Recalculated the Checks sheet alternatives (unmade permit check 0.15 / 0.0032, HFE-02 as a diagnosis, remote HV-118). All correct.
- Checked the log facts quoted: cutouts at 27 to 34 minutes, quickest arrival 36 minutes, 11 of 18 openings on badly tagged groups, T2 on all three slips. All correct.
- Changed ratings, dependence, travel time and demand overrides, then recalculated in LibreOffice. Summary follows correctly, except when two diagnosis-only levels are picked in an action block.
- Viewed the rendered Summary, HFE-02, Demands and Method pages. Nothing is cut off or unreadable.

Inspector 2:

- Worked all seven HEPs, dependence levels and three scenario results out independently from card HF-03, the notes, SOPs and event list: every figure matches (S1 0.14 / 0.013, S2 0.023 / 0.00028, S3 0.47 / 0.38).
- Recounted the 2025 logs: 88 completed drains, 18 line openings, and 14 LTR-1 demands (9 staffed, 5 on-call). All match.
- Compared the 116 copied SOP-07 and SOP-12 rows with the source log: no differences.
- Checked Bruce's approved and not-approved items and dates against the after ratings: correct, including the permit check and HV-118 operator left out.
- Checked the permit-check alternative (0.15 and 0.0032), the HFE-02 diagnosis case and the other sensitivity rows: correct.
- Recalculated the whole workbook in LibreOffice: no errors and no changed values.
- Changed ratings, travel time, dependence and demand override and recalculated: most follow correctly, but two drop-down choices on action factors break the result.
- Checked the message's claims (T2 on all three slips, 5 of 14 off-shift, quickest arrival, AU/EV mismatch) against the files: true.
- Viewed the Summary, HFE-02, HFE-06 and Demands pages as rendered: readable, nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 2025 demand counts from the logs: S1 = 88 completed SOP-07 oil drains (OP-1 51, OP-2 25, OP-3 12; 4 cancelled rows excluded). S2 = 18 completed SOP-12 pump-outs with line opened (22 completed, 4 with no line opening, 2 cancelled). S3 = 14 real LAH-LTR1 demands (17 rows less 2 re-alarms within 60 min and 1 function test), 9 while staffed and 5 while unstaffed.
   - The work **agrees**
2. S1 today: HFE-01 = 0.010 (ergonomics poor x10); HFE-02 = 0.020 (procedures incomplete x20), moderate dependence gives 0.16. Probability 0.0016 per drain, x 88 = 0.14 per year, about one in 7 years. After changes: 0.001 and 0.001 (0.144 with dependence), 1.4E-4 per drain, 0.013 per year, about 11 times lower.
   - The work **agrees**
3. S2 today: HFE-03 has three negative factors (complexity x2, procedures poor x5, ergonomics poor x10 = 100), so the adjustment applies: 0.091. HFE-04 = 0.05 (ergonomics x10, work processes x5), low dependence gives 0.0975. HFE-05 = 0.002 (stress x2), raised to moderate dependence because it is third in sequence: 0.145. Product 0.00128 per opening, x 18 = 0.023 per year.
   - The work **agrees**
4. S2 after changes: HFE-03 = 0.002 (complexity stays), HFE-04 = 0.005 (permit signing was not approved, so work processes stay poor), 0.055 with low dependence, HFE-05 unchanged at 0.145. Product 1.6E-5 per opening, 2.8E-4 per year, about 80 times lower.
   - The work **agrees**
5. S3 staffed (HFE-06) today: diagnosis time 25 - 5 = 20 min against 8 nominal, over 2 times but under 30 min so x1; action time 17 against 5 is 3.4 times, so x1. Diagnosis stress x2, complexity x2, procedures poor x5 = 20 with adjustment gives 0.168; action stress x2 gives 0.002; total 0.17. After changes procedures go to nominal: 0.040 + 0.002 = 0.042.
   - The work **agrees**
6. S3 unstaffed (HFE-07): quickest on-call arrival is 36 min against a 25 min window and there is no remote control, so time is inadequate and HEP = 1.0 both today and after changes.
   - The work **agrees**
7. S3 combined over 14 demands: today (9 x 0.170 + 5 x 1)/14 = 0.47, 6.5 failures per year; after changes (9 x 0.042 + 5)/14 = 0.38, 5.4 per year. Both exceed 0.1, so the alarm response cannot be credited in the LOPA either way. After-hours alarms drive it.
   - The work **agrees**
8. Check against plant history in the logs: one oil inlet found open in 2025 against 0.9 expected (88 x 0.010), two bad isolations caught at permit against 1.6 expected (18 x 0.091), and 5 of 14 high level demands reached the cutout (1 of 9 staffed, 4 of 5 unstaffed) against 6.5 forecast.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
