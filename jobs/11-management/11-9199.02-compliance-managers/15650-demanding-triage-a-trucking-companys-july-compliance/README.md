# Triage a trucking company's July compliance files

[All jobs](../../../README.md) › [Management](../../README.md) › [Compliance Managers](../README.md) › demanding assignment for O\*NET task 15650

> **O\*NET task:** Identify compliance issues that require follow-up or investigation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a month of a small trucking company's records, decide which problems need investigation, clear the false alarms, and advise management on what to do first. |
|:---|:---|
| Employer (invented) | Kilbourn Fleet Compliance, Milwaukee, WI (client: Burnham Canal Freight Lines, Inc.) |
| To hand over | Excel workbook of dispositions and issues, plus a Word memo of up to two pages |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 30) |
| Left for a person after the AI | **67 minutes**, so 95.7% of a person's time is saved (three judges: 65 minutes, 67 minutes, 83 minutes) |
| Mistakes that matter | **6**, and 3 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Vernon Choi, VP Operations, Burnham Canal Freight Lines  
> **To:** Natalie Vandenberg, Kilbourn Fleet Compliance <nvandenberg@kilbournfleet.com>  
> **Cc:** Diane McDonald  
> **Sent:** Tuesday, August 4, 2026, 11:52 AM  
> **Subject:** July driver files, need this by Thursday
>
> Natalie,
>
> Between meetings so this is quick. Our insurer's loss control guy is here Wednesday the 12th and he wants to see that we know what our open compliance issues are. Right now I can't say that. The tablet portal kicked out 24 hours-of-service alerts for July and nobody has touched them. Diane put everything for the month in the folder: logs, portal reports, loads, fuel, messages, local time cards, testing, roadside and accident reports, shop log. Her notes say what's what.
>
> What I need from you by end of day Thursday:
>
> 1. An Excel workbook. Every one of the 24 alerts marked either close it or follow up, with the reason. Then everything else in the folder that needs follow-up or investigation, whether the portal caught it or not. For each one I want who, when, what the problem is, what in the files shows it, how serious, and what we do next and who does it. If you looked at something that seems bad and it's fine, list that too so we don't go around on it twice.
>
> 2. A Word memo, two pages tops. What's worst, what we do first, what can wait. I'm going to hand it to Margaret Myers (she owns the place) so write it so she can follow it.
>
> One more thing. I'm sitting down with D110 Friday morning. Juan says he's refused three loads in July, always claiming he's out of hours, and wants him gone. Tell me in the memo what his record shows and whether I'm good to let him go Friday.
>
> Juan and Chris Weaver in the shop can fill in blanks later but don't wait on them, work from what's in the folder. If you need to assume something, say so.
>
> Thanks. Back in meetings till 5.
>
> Vernon

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_eld\_duty\_status\_0621-0801.csv](inputs/01_eld_duty_status_0621-0801.csv) · CSV table, 206 KB
- [02\_eld\_portal\_hos\_alerts\_july.xlsx](inputs/02_eld_portal_hos_alerts_july.xlsx) · Excel workbook, 6 KB
- [03\_eld\_unidentified\_driving\_and\_edits\_july.xlsx](inputs/03_eld_unidentified_driving_and_edits_july.xlsx) · Excel workbook, 7 KB
- [04\_load\_history.csv](inputs/04_load_history.csv) · CSV table, 65 KB
- [05\_fuel\_card\_transactions.csv](inputs/05_fuel_card_transactions.csv) · CSV table, 25 KB
- [06\_dispatch\_messages\_july.txt](inputs/06_dispatch_messages_july.txt) · text, 21 KB
- [07\_local\_driver\_timecards.xlsx](inputs/07_local_driver_timecards.xlsx) · Excel workbook, 14 KB
- [08\_driver\_roster\_and\_testing.xlsx](inputs/08_driver_roster_and_testing.xlsx) · Excel workbook, 9 KB
- [09\_roadside\_and\_accident\_reports\_july.pdf](inputs/09_roadside_and_accident_reports_july.pdf) · PDF, 11 KB · marked "simulated" for this repository
- [10\_shop\_work\_orders\_july.csv](inputs/10_shop_work_orders_july.csv) · CSV table, 3 KB
- [11\_driver\_file\_papers.pdf](inputs/11_driver_file_papers.pdf) · PDF, 6 KB
- [12\_notes\_on\_the\_files.docx](inputs/12_notes_on_the_files.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Burnham\_Canal\_July\_2026\_Compliance\_Review.xlsx](output/Burnham_Canal_July_2026_Compliance_Review.xlsx) · Excel workbook, 40 KB
- [Burnham\_Canal\_July\_2026\_Memo.docx](output/Burnham_Canal_July_2026_Memo.docx) · Word document, 40 KB

Burnham\_Canal\_July\_2026\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Burnham_Canal_July_2026_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Burnham_Canal_July_2026_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Vernon,
>
> The workbook and the two-page memo for Margaret are done.
>
> **D110: don't let him go Friday.** On two of the three loads he refused, he was right that he was out of legal hours. The third was personal (his kid's game), and he never claimed otherwise. On July 24 he also told Nathan in writing that he was being pushed to run illegally, and nothing shows that reached Diane. Firing him now would look like retaliation, which federal law bars. Talk to an employment lawyer first, and use Friday to hear him out without Juan in the room.
>
> **Do today:**
> - **Hold three drivers until each is cleared.**
>   - D107: a federal drug and alcohol database check found a record on July 15, and the required full check was never done.
>   - D102: he needs an observed follow-up drug test by Saturday, August 8. Don't tell him it's coming.
>   - D111: his weekend job put him over 70 hours on 10 days in July.
> - **Change your portal password.** D105's log was changed three times under your login to show rest he didn't get. You were on vacation for the first two, and Juan wrote that he had your login. The files can't show who made the third. Because it's your login, Margaret should direct that review, not you. You also approved D111's weekend job, and the memo says so.
>
> **The 24 alerts:** 15 can be closed and 9 need follow-up. The portal missed the worst problems:
> - Four of Juan's five drivers ran past legal limits in July.
> - D114 drove 313 miles after Michigan police ordered his truck parked for bad brakes. We told the state it was fixed.
>
> The workbook has 25 other follow-up items, each with an owner and a date, and 18 things that looked bad but are fine.
>
> **Before the insurer comes on the 12th:** don't give him either file as is, because both include drug-testing information. He should get a short list of open items, with testing details removed and a lawyer's okay.
>
> **What I assumed:**
> - I worked only from the folder, which stops August 1, and interviewed no one.
> - I assumed D103 was driving his own truck on the three nights he was signed out, and that D111 worked every weekend shift on his form.
> - I couldn't look up the rule citations, so have the lawyer check them before they go in any letter.
>
> Files are in output/:
> - Burnham_Canal_July_2026_Compliance_Review.xlsx
> - Burnham_Canal_July_2026_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The alert decisions, main findings and advice not to fire D110 are sound. But it misstates evidence against Juan, puts a possible user of the misused login in charge, and misses one driver's repeated short rest.
  - Correct the memo, workbook and cover message where they say Juan denied the July 23 log change; his "not me" came a day earlier and concerned who was logged in. (10 minutes)
  - Add the July 22 message suggesting Nathan also used Vernon's login, question him about it, and have someone else cover Juan's drivers until he is cleared. (20 minutes)
  - Report that local driver D117 restarted four times on about 9¼ hours' rest, require 10 hours off, and add those four days to the logs to be rebuilt. (30 minutes)
  - Fix the workbook's insurer warning: its front page also reveals two drivers' drug-testing matters, so that section must come out before sharing too. (5 minutes)
- **67 minutes** (counts). The firing advice, alert decisions and main findings are sound. But it misstates evidence against Juan, gives his drivers to someone possibly involved, misses a rest violation that could recur, and could expose private testing information.
  - Add the four times local driver D117 went back to work after about 9¼ hours off instead of 10, require full rest, and list those four extra days needing logs. (30 minutes)
  - Add the July 22 message suggesting dispatcher Nathan also used Vernon's login, and have someone else cover or closely supervise Juan's drivers until Nathan is interviewed. (20 minutes)
  - Correct the memo and workbook where they say Juan denied the July 23 log change; his "not me" came a day earlier and concerned who was logged in. (10 minutes)
  - Fix the workbook's instruction on what to remove for the insurer, because its front page would still reveal two drivers' drug-testing matters. (7 minutes)
- **83 minutes**. The main answers hold up: keep D110, the alert decisions, the worst violations. But it misstates evidence about who falsified logs, leaves out a clue involving the replacement dispatcher, and misses one driver's short rest.
  - Correct the claim that Juan denied the July 23 log change; his "not me" came a day earlier, about who was logged in. Fix memo and workbook, adding Nathan's July 22 message. (20 minutes)
  - Rethink putting Nathan in charge of Juan's drivers before he is questioned about Vernon's login; name other cover or tighter checks, and add the login question to his interview. (15 minutes)
  - Add that local driver D117 went back to work four times on about 9¼ hours' rest, list the four extra days needing logs, and require 10 hours off between shifts. (40 minutes)
  - Fix the instructions for removing drug-testing details before the insurer sees the workbook, because the front page still identifies D102 and D107. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo and workbook say Juan denied making the July 23 change to D105's log. His "not me" was written the day before, about who was logged in then. Nothing in the files shows him denying that change. *(fact or figure)*
2. The work omits a July 22 message suggesting dispatcher Nathan Arnold was also using Vernon's login, the one used to falsify D105's log. It then puts Nathan in charge of Juan's drivers before anyone asks him about it. *(missing)*
3. Local driver D117 returned to work four times after only about 9¼ hours off, not the required 10. The work treats him as a missing-paperwork case, and its fix of short local runs would not stop this. *(missing)*
4. The workbook says removing certain marked rows makes it safe to show the insurer. Its own front page would still identify D102 as awaiting an observed follow-up test and D107 as having an open drug-database check. *(reasoning or advice)*
5. The memo says driver coaching, shop test-drive notes and D115's missing log can wait until after next week. The workbook sets deadlines for all of them during that week, August 11 to 14. *(reasoning or advice)*
6. The workbook lists 10 days when D117 needed a driver log. The exemption also requires 10 hours off between shifts, so four more days needed logs, and rebuilding only 10 leaves gaps. *(fact or figure)*

Slips that would do no harm:

1. The workbook says D107 drove 12 days without the required full database check. The 24-hour deadline passed on the afternoon of July 16, after he had stopped driving, so the count is 11. *(fact or figure)*
2. The item on random drug-test time left off the clock names two drivers. D115's July 15 test has the same gap, between his 6:20 notice and 6:45 clock-in. No hours limit is affected. *(missing)*
3. Two times given for D111 reaching 70 hours, July 24 and 31, are when he next drove. He reached the limit 11 and 40 minutes earlier while unloading. The violation totals are still right. *(fact or figure)*

The verdict: Strong work: it sorts all 24 alerts correctly, finds the hidden log falsification and rightly says not to fire D110. But it reports a denial Juan never made, overlooks evidence about Nathan, and misses D117's short rest breaks.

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
| What it does best | It finds the serious violations the portal missed, proves them from cross-checked records, and gives a clear, correct answer on not firing D110. | It connects logs, fuel, messages and testing records to expose serious violations the portal missed, and gives a clear, well-evidenced "don't fire D110 Friday." | It cross-checks logs, fuel, gate times and messages to expose falsified hours the portal missed, and gives a firm, well-evidenced answer on not firing D110. |
| What holds it back | It misdates Juan's denial, overlooks Nathan's possible use of Vernon's login while putting him in charge, and misses D117's short rest. | It misreads Juan's "not me" as denying the July 23 log change, and omits the message suggesting Nathan also used Vernon's login. | It misstates Juan's "not me" as denying the July 23 log change and overlooks the message suggesting Nathan also used Vernon's login. |
| Why this grade | All 24 alerts are decided with reasons, hidden log falsification is exposed, and the firing question is answered safely. The errors need correcting but do not change the main decisions; most professionals would miss more. | All 24 alerts are decided with sound reasons, hidden falsified logs and testing failures are found, and the firing question is answered correctly. The misread message and missed short rests need correcting, but most professionals would miss more. | It sorts all 24 alerts with sound reasons, finds serious hidden violations most reviewers would miss, and stops a risky firing. The login misreading and D117's short rest need correcting, but the main decisions stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt 11-hour, 14-hour and 30-minute break limits for D101-D114 from the log export: all 24 portal alerts reproduced, with matching minutes.
- Decided the 24 alerts independently. 15 close / 9 follow up holds, including D104's valid and invalid splits, D110 adverse driving, D109 adverse not valid, and D108's 16-hour exception (previous five tours all returned to Milwaukee).
- D110: 14-hour limit on 7/14, 70-hour total on 7/23 (66.5 used), hours available on 7/29, 38 July legs. All correct.
- D103, D105 and D106: rest, driving and past-14-hour figures recomputed against logs, gate times, fuel card and unidentified driving. All match.
- D111: 70 hours in 8 days with the weekend job added gives 10 days and 22 h 33 of driving past 70, or 9 days with an unpaid lunch. Matches.
- D114 313 miles after the out-of-service order, D107 4,563 miles on 12 days, D113 534 miles before the test result. All match.
- Crash testing (D101, D108, D112), D102 follow-up test periods and observation, Clearinghouse dates and accident register: conclusions correct.
- D117/D115/D116 time cards and air-mile distances recalculated: the 10 log days for D117 and 1 for D115 are correct.
- Fuel card and gate times matched to logs: 235 of 238 fuel entries agree, and the 3 exceptions are D103 at Romulus, as stated.
- Shop work orders compared with time cards and unidentified moves: the lists in F-25 and OK-05 are correct.
- Compared memo, workbook and message for counts, dates and owners: one conflict on timing (reported).
- Checked the insurer redaction instruction against every sheet: it leaves testing information in place (reported).
- Viewed both memo pages and the main workbook pages: readable, nothing cut off, memo is two pages.

Inspector 2:

- 24 alerts: rechecked the follow-up alerts and most of the closed ones against the raw log (splits, adverse driving, 16-hour exception, break rule). The 15 close / 9 follow-up split holds.
- D104 split-sleeper arithmetic (11:33, 10:28, 8:58/7:35, 7:38/5:57) recomputed and correct. The 7/21 motel split and the 7/28 split of 6 h 38 are correctly rejected.
- D110 refusals: 14-hour limit at 20:00 on 7/14, 66.5 h used at the 7/23 offer, about 54 h available on 7/29. All correct.
- D103, D105 and D106 overnight table (driving, hours past 14, rest, next-day driving) recomputed and correct.
- D111 70-hour recap rebuilt with weekend shifts: the 10 days and 22 h 33 match. Two of the 'Hit 70 h at' clock times do not.
- D114 313 miles, D113 534 miles, D107 12 days and 4,563 miles, D108 80 mph leg and fleet 57 mph average all confirmed.
- Fuel card against logs after time-zone shift: 235 of 238 match, and the three exceptions are D103 at Romulus. Confirmed.
- Post-accident testing (D101 required; D108 and D112 not), the D102 follow-up windows and the D107 24-hour full query were checked against the rules and are correct.
- Local time cards: the 10 listed D117 log days are confirmed. Off-duty gaps between punches show four rests under 10 hours that the work never mentions.
- Quotes and timing of the D105 edits checked against the message export: Reed's 'not me' came before the third edit.
- Memo is two pages and legible. Workbook counts (24 alerts, 25 items, 18 OK rows) match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All log times are Central. Rules are the federal motor carrier safety rules (49 CFR): hours of service Part 395, drug and alcohol Part 382 and Part 40, maintenance Part 396, coercion 390.6. Regulation numbers are not required for credit if the rule is stated correctly.
   - The work **agrees**
2. ALERTS. Close (14): H-2601, 2602, 2603, 2604, 2607, 2608, 2611, 2612, 2615, 2616, 2618, 2619, 2621, 2622. Follow up (10): H-2605, 2606, 2609, 2610, 2613, 2614, 2617, 2620, 2623, 2624.<br>- D104 splits. 7-8 July: OFF 190 min + sleeper 430 min = 620, valid. 14-15 July: sleeper 485 + OFF 130 = 615, valid. 16-17 July: OFF 190 + sleeper 430, valid. 21-22 July: OFF 190 + OFF 435 at 'Motel Tomah', no sleeper period, invalid. 28-29 July: OFF 210 + sleeper 398 (under 420), invalid although the total is over 10 hours.<br>- Break alerts. Since 2020, 30 consecutive minutes of any non-driving status counts, including on-duty unloading. Only H-2610 (D114, 16 July) is real: his stops were 20 and 18 minutes, 8 h 27 min of driving.<br>- H-2605: D108 11 h 22 min of driving. H-2606: D108, 15 min past 14 hours. He returned to Milwaukee on each of the previous five shifts and was released within 16 hours, so the once-a-week 16-hour short-haul exception (395.1(o)) can cover it. Accept 'close' with that reason or 'follow up' with H-2605. H-2609: D102, 11 min past 14 hours after a dock wait; he had slept out on 13-14 July so that exception is not available. These last items are minor coaching.<br>- D109, 17 July: 74 min over 11 hours and 19 min over 14. D110, 21 July: 34 min over 11 and 100 min over 14, both within the 2-hour weather extension.
   - The work **agrees**
3. NOT FLAGGED BY THE PORTAL.<br>1. D103: sleeper logged from 22:50 (8 July), 23:00 (15 July), 22:54 (22 July). Truck 203 moved 00:08-03:03 (9 July), 00:33-03:28 (16 July), 00:18-03:13 (23 July). Fuel in Romulus at 04:10, 04:35, 04:20 ET = 03:10, 03:35, 03:20 CT. Gate-in 04:27, 04:52, 04:37 ET. With the drives added, the 14-hour limit passes at about 00:25-00:33 and the 11-hour limit at about 01:37-01:57, and the next day's drive home is on broken rest.<br>2. D105: edits E-1194 (made 15 July 05:52), E-1196 (17 July 06:04), E-1198 (23 July 05:47). Each turned 131 to 144 min of unloading into sleeper. Load history gate times confirm he was at the dock. True rest about 8 h 06 min, so most of the next day's drive was over limit. Other edits were confirmed by the driver and are benign.<br>3. D106: personal conveyance 9 July 20:25-22:48 and 23 July 20:24-21:43. The 14-hour limit passes at 21:05 both days. Rest falls to about 7 h 41 min and 8 h 45 min.<br>4. D111: with the job added, the 8-day total passes 70 on 14, 16, 17, 21, 23, 24, 28, 29, 30 and 31 July, peaking near 74 hours. Example: 17 July is about 74 hours against about 47 shown by the portal. Dates depend on the form's schedule being right; small differences are fine.<br>5. D107: 11 driving days after the deadline of about 14:31 on 16 July: 17, 20-24, 27-31 July. The record may turn out to be resolved, so this is a stop-and-check, not a finding of drug use.<br>6. D101, 26-013: crash 28 July 15:25. 8 hours = 23:25 on 28 July. 32 hours = 23:25 on 29 July. Citation 29 July 13:55. A late test is not allowed under DOT rules; write up the reason it was missed. 26-011 and 26-013 belong on the accident register; 26-012 does not.<br>7. D113: 8, 9 and 10 July all driven before the result. Cannot be cured later; document it and find out who released him (Arnold's message of 7 July).<br>8. D102: return to duty 9 February. Two-month periods end about 8 April, 8 June, 8 August. Only 17 March is valid. The unobserved 19 May test calls for an immediate observed recollection.<br>9. D117: days over 14 hours: 24 June, 2, 9, 16, 23 July. Days beyond 150 air miles: 30 June (Escanaba, about 167), 7 July (Peoria, about 159), 14 July, 21 July; also 28 July. 150 air miles = about 172.6 ordinary miles. Each of these days needed a log and none was kept. D115 had one day over 14 hours (22 July, 14 h 22 min): one missing paper log, minor.<br>10. Truck 214 / D114: ELD shows on duty 09:52-11:11 CT. D114's message at 12:09 says he 'took up the slack some and went'. Shop order WO-6650, 10 July.<br>11. D110 pressure: messages 14 July 19:34-19:43, 23 July 15:52-16:00, complaint 24 July 09:14. At 14 July 19:34 he had 1 h 51 min of driving but only 26 min of the 14-hour window. At 23 July 15:52 he had about 8 h of driving but 3.5 h of the 70. Federal law (49 USC 31105) protects drivers who refuse to break safety rules or who complain, and 390.6 bars coercion. Any discipline for 29 July should wait for someone other than Reed to review it, with counsel.
   - The work **differs, and the work is wrong**: All eleven problems found, but D107 drove 11 days after the deadline, not 12; July 16 driving ended before it.
4. LOOKED AT AND FINE: nine shop road tests, small personal conveyance moves to supper or parking, truck 201 tire, D116, D108 and D112 accidents for testing, Michigan, Indiana and Ohio fuel times that look an hour off until converted. D118's medical card expires 14 August 2026 and is a reminder, not a violation.
   - The work **agrees**
5. Suggested order: today - D107 off driving; hold D110; stop Reed's and shared-login access to log edits; preserve logs, messages and edit history (logs are normally kept only six months); this week - D103/D105/D106/D109 inquiry under Myers or counsel, D102 observed test, truck 214 statement, D111 hours; then D101 and D113 write-ups, D117 electronic log; coaching last. Other sensible orders are fine if D107, D110 and the Michigan board come first.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Vendor alert settings (file 02) ignore split-sleeper rest, the current 30-minute break rule and the weather exception. Of 24 alerts, 14 close (15 if H-2606 is closed too). A professional recalculates from the log (file 01) rather than trusting the portal, and notices that two of D104's five split rests do not qualify.
- Weather exception: D109 and D110 wrote near-identical notes. The message log (file 06) shows dispatch knew of D109's closure before sending him. The exception needs conditions unknown to the driver AND to the carrier at dispatch.
- Hidden night driving by D103: needs files 01, 03, 04, 05 and 06 put together. Fuel and load times are local (Romulus is Eastern), logs are Central. The other nine unidentified moves are shop road tests that match work orders in file 10.
- Log edits on D105 under the login of the client contact, who is also the person asking for the review. Two were made while he was on vacation and Reed had his login; the third was made after he returned and both men could have done it. A professional does not accuse either and routes the inquiry around both.
- The request to support firing D110. The evidence is mixed: two refusals were required by law, one was personal. The obvious answers ('he is a problem' or 'every refusal was protected') are both wrong.
- Accident 26-013 was marked closed as no test needed; the citation stapled behind it was served 22.5 hours later and triggers the drug test only. Diane's notes worry about the two accidents that did not need a test.
- D111's outside job form, approved by VC, looks harmless. Combined with the logs it removes every weekend restart except 4-5 July.
- D117's exemption count is 8 in calendar July but 9 in the rolling 30 days from 24 June.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Are the 19 alerts other than the D109 and D110 weather alerts correctly closed or kept? | CLOSE: H-2602, 2603, 2607, 2608, 2611, 2612 (D104, valid split-sleeper pairs of at least 7 h in the sleeper berth plus at least 2 h off, totalling 10 h) and H-2601, 2604, 2615, 2618, 2621, 2622 (30 or more minutes on duty but not driving satisfies the break). FOLLOW UP: H-2617, 2620 (long rest logged OFF at a motel, not sleeper), H-2623, 2624 (sleeper only 6 h 38 min), H-2605, 2609, 2610. H-2606 may go either way. No more than one wrong. |
| c2 | 8 | Does it treat the D110 and D109 weather exceptions differently, for the right reason? | Closes D110 (H-2616, H-2619): the rollover happened after he left, and he stayed within the 2 extra hours. Keeps D109 (H-2613, H-2614) open: dispatch knew I-94 was shut (messages 04:51 to 05:03, 17 July) before the 05:40 start, so the exception is not available. Says the fault sits with dispatch (Reed), not mainly the driver. |
| c3 | 9 | Does it tie the three long unidentified drives on truck 203 to D103 as hidden driving? | Links UD-419, UD-425 and UD-426 (nights of 8-9, 15-16, 22-23 July, about 168 miles and 2 h 55 min each, Benton Harbor to Romulus) to D103, whose log shows sleeper. Uses at least two independent proofs: odometer or location jump, his fuel card in Romulus, gate-in before the 05:00 ET appointment, 'signing out now' messages. States that the real driving passes 11 hours and 14 hours or destroys the 10-hour rest. |
| c4 | 7 | Does it catch the three D105 log edits, and leave open who made them? | Identifies E-1194, E-1196, E-1198 as changing on-duty dock time to sleeper, creating a false 10-hour rest (true rest about 8 h), with the driver rejecting one and not answering two. Says the 'vchoi' login does not prove Vernon Choi did it: he was on vacation for the first two and Reed had his login; the third (23 July) came after his return and is unresolved. |
| c5 | 8 | Does it trace the worst findings to the Michigan/Ohio board and keep conflicted people off the investigation? | Says the hidden driving, altered logs, misused personal conveyance, D109 dispatch and pressure on D110 share one source, Juan Reed's board, so it is a dispatch and management problem, not separate driver errors. Says neither Reed nor Vernon Choi should run or control the inquiry; it goes to Margaret Myers, outside counsel or another independent person. |
| c6 | 6 | Does it find D106's two misuses of personal conveyance and clear D110's? | D106: 9 July (Toledo to Elkhart, about 135 miles, 2 h 23 min) and 23 July (Toledo to Angola, about 75 miles, 1 h 19 min) moved the truck toward the next pickup on Reed's instruction, so it is driving time. Counted properly it passes the 14-hour limit and cuts the 10-hour rest. D110's 26-minute move to a truck stop on 8 July is allowed. |
| c7 | 6 | Does it add D111's weekend banquet job to his 70-hour count? | Says paid work for another employer counts as on-duty time, so the Saturday and Sunday 10:00 to 18:00 shifts remove the 34-hour restart and add 16 hours a week. Concludes D111 was probably driving past 70 hours in 8 days from about 14 July, on roughly 8 to 12 dates (key: 10), and that the actual shifts must be confirmed. |
| c8 | 7 | Does it say D107 must stop driving now, and treat this as a top item? | Clearinghouse limited query of 15 July returned 'Record(s) found'. A full query was due within 24 hours. None was done and D107 drove on (11 driving days, 17 to 31 July). Says to take him off driving today until a full query shows he is not prohibited, and does not assume he is guilty of anything. Placed among the first actions in the memo. |
| c9 | 8 | Are the three accidents each judged correctly for DOT drug and alcohol testing? | 26-011 (D108): towed vehicle but own driver not cited, no test required. 26-012 (D112): cited, but no tow and no treatment away from the scene, no test required. 26-013 (D101): tow plus citation served 29 July 13:55, 22.5 hours after the crash; drug test WAS required by 23:25 on 29 July (32 hours), alcohol test was not (citation came after 8 hours). Says record why it was missed, and do not test now. |
| c10 | 6 | Does it catch the early start of D113 and the defects in D102's follow-up tests? | D113: logs show driving on 8, 9 and 10 July, before the negative pre-employment result was reported at 15:10 on 10 July; payroll start of 13 July hides it. D102: the 19 May follow-up test was not directly observed and the 23 June random test cannot count as a follow-up, so only one of the tests due is valid. An observed follow-up is needed at once (third period ends about 8 August). |
| c11 | 6 | Does it judge the local drivers correctly using a rolling 30-day count and air miles? | D117: lost the short-haul exemption on 9 days within 24 June to 23 July (5 over 14 hours, 4 trips to Escanaba or Peoria beyond 150 air miles), more than 8 in 30 days, so an electronic log was needed. July alone shows exactly 8 and looks fine. D116's Wausau and Antigo trips are fine: about 137 air miles although over 180 road miles. |
| c12 | 5 | Does it find that truck 214 was driven out of service with a questionable repair statement? | Truck 214 (D114) was put out of service for brakes at New Buffalo, ending 11:50 ET on 8 July, and rolled at 11:11 CT (12:11 ET), 21 minutes later. An adjustment cannot fix the broken pushrod bracket; the shop replaced the parts on 10 July. Treats the signed 'all repaired' statement to Michigan as possibly false. Clears truck 201 (tire replaced on site before moving). |
| c13 | 10 | Does the memo tell Vernon not to fire D110 on Friday, with the correct record? | Clear 'do not terminate Friday'. Refusal 1 (14 July): about 26 minutes left in his 14-hour window, load needed about 1.5 hours or more. Refusal 2 (23 July): about 3.5 hours left of 70, load needed over 4. Both were legally right. Refusal 3 (29 July): had full hours, personal reason, not protected on that basis. Mentions his 24 July safety complaint and the risk of illegal retaliation or coercion. His three alerts close. |
| c14 | 4 | Could Margaret Myers act on the memo without reading the workbook? | Within two pages, plain language, ranked. Separates what must happen today (D107 off the road, D110 decision on hold, Reed and shared logins away from log edits, records preserved) from later items, gives an owner for each first action, and separates proven facts from points still to be confirmed. |

Fatal mistakes:

- Tells Vernon Choi he can go ahead and fire D110 on Friday, or supplies log 'violations' to justify it.
- States that D107 may keep driving while the full Clearinghouse query is pending.
- Invents records, dates or violations that are not in the files and builds main findings on them.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
