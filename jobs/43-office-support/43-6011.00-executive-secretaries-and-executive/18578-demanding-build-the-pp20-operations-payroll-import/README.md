# Build the PP20 Operations payroll import

[All jobs](../../../README.md) › [Office support](../../README.md) › [Executive Secretaries and Executive Administrative Assistants](../README.md) › demanding assignment for O\*NET task 18578

> **O\*NET task:** Process payroll information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn two weeks of punches, logs and supervisor notes for 41 hourly employees into a payroll import and a sign-off memo for the vice president. |
|:---|:---|
| Employer (invented) | Arroyo Crest Memorial Parks & Mortuaries, Los Angeles, CA |
| To hand over | Excel payroll import workbook with support tabs, and a Word memo of up to two pages |
| Time a person needs from scratch | **18 hours** (three estimates: 17, 18, 20) |
| Left for a person after the AI | **20 minutes**, so 98.1% of a person's time is saved (three judges: 17 minutes, 20 minutes, 23 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#ops-payroll** | Monday, September 21, 2026
>
> **Kathryn Maldonado** 7:48 AM  
> Morning. You have Operations payroll from this period on. First one is PP20, September 7 to 20, paid Friday the 25th. All 41 hourly people: grounds, facilities, transfer, care center, family services.
>
> **Kathryn Maldonado** 7:49 AM  
> Folder has everything I know of: kiosk punches and the edit log, roster, transfer log, leave requests, correction forms, the personnel actions, Bill's service award file, the pay guide, the workweek notices, and the supervisors' emails. Last period's import is in there too so you can see the layout.
>
> **Nicole Knight** 7:52 AM  
> Import has to be with me by 3:00 PM tomorrow, Tuesday. Same columns as PP19, plus the control totals tab. We load what Operations sends. We don't recalculate it on our end, so what's in the file is what people get.
>
> **Kathryn Maldonado** 7:54 AM  
> Two things from you:
>
> 1. The PP20 import, one Excel workbook (.xlsx). Import tab and control totals like PP19, then whatever tabs you need to show how the hours and premiums were worked out. If somebody asks me about one person's check I want to be able to follow it from the punches to the dollars.
>
> 2. A memo to me (.docx), two pages at most, that I can sign the import from. Total dollars, what's out of the ordinary this period and what you did about it, and anything I have to decide or do, with a name and a time on it.
>
> **Kathryn Maldonado** 7:55 AM  
> If the supervisors' notes and the records don't agree, make the call, put the number in, and tell me why. Don't leave me blanks. I'm in budget meetings until Wednesday and will be reading on my phone between sessions, so the top of the memo needs to be the part that can't wait.
>
> **Nicole Knight** 7:57 AM  
> File numbers only please, no names for hourly staff.
>
> **Kathryn Maldonado** 7:58 AM  
> Right. Thanks.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Leave\_requests\_PP20.csv](inputs/Leave_requests_PP20.csv) · CSV table, 1 KB
- [Operations\_Hourly\_Pay\_Guide.docx](inputs/Operations_Hourly_Pay_Guide.docx) · Word document, 39 KB
- [Operations\_hourly\_roster.xlsx](inputs/Operations_hourly_roster.xlsx) · Excel workbook, 10 KB
- [PP19\_import\_as\_loaded.xlsx](inputs/PP19_import_as_loaded.xlsx) · Excel workbook, 14 KB
- [PP20\_punch\_edit\_log.csv](inputs/PP20_punch_edit_log.csv) · CSV table, 2 KB
- [PP20\_time\_punches.csv](inputs/PP20_time_punches.csv) · CSV table, 38 KB
- [Period9\_service\_award.xlsx](inputs/Period9_service_award.xlsx) · Excel workbook, 8 KB
- [Personnel\_actions\_Sept.pdf](inputs/Personnel_actions_Sept.pdf) · PDF, 12 KB
- [Supervisor\_emails\_PP20.pdf](inputs/Supervisor_emails_PP20.pdf) · PDF, 6 KB
- [Time\_correction\_forms\_PP20.pdf](inputs/Time_correction_forms_PP20.pdf) · PDF, 5 KB
- [Transfer\_log\_Sept.xlsx](inputs/Transfer_log_Sept.xlsx) · Excel workbook, 14 KB
- [Workweek\_election\_notices.pdf](inputs/Workweek_election_notices.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PP20\_memo\_to\_K\_Maldonado.docx](output/PP20_memo_to_K_Maldonado.docx) · Word document, 39 KB
- [PP20\_Operations\_import.xlsx](output/PP20_Operations_import.xlsx) · Excel workbook, 249 KB

PP20\_memo\_to\_K\_Maldonado.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PP20_memo_to_K_Maldonado.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PP20_memo_to_K_Maldonado.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kathryn, the PP20 import and your memo are ready. One thing can't wait for Wednesday.
>
> **41184's final check is due by 2:10 PM today.** 41184 quit without notice Friday afternoon, and state law gives us 72 hours to pay. The check is \$5,852.86 gross and includes unused vacation, which isn't lost by quitting. Please message Nicole "OK to pay 41184" by 11:00 AM. Each day late costs about \$235.
>
> **The import totals \$115,996.62.** That is \$110,143.76 on Friday's regular checks for 40 people, plus 41184's check today. It ties to the control totals.
>
> These are the calls most worth your attention:
> - **41150:** I paid week 2 hourly with overtime, \$1,579.88, instead of the \$1,320 salary. The new salary of \$68,640 is below the 2026 state minimum for exempt staff, \$70,304. Nicole needs to confirm the salary won't also be paid on Friday.
> - **Facilities:** Tiffany started the four 10-hour days three weeks before the posted date of October 5. That cost \$811.88 in overtime in week 2. Please have her go back to 8-hour days today.
> - **Transfer team lunches:** I removed three lunches Jesse had entered, because the dispatch log shows those technicians on calls. I also restored five meal answers he had changed without signed forms.
> - **Service award:** Bill's \$9,900 is loaded as he sent it. I added \$1,149.59 because the award raises the overtime rate for that period.
> - **PP19 (not in this import):** It left 10 people short by \$173.73, because overtime and meal premiums were figured on base pay only. The memo asks you to decide on that by October 2. 41184's \$14.71 share needs your OK today, because it belongs with the final pay.
>
> I relied on my own knowledge of California law, including the 2026 salary minimum, and couldn't look it up from here. If anyone questions 41150 or the overtime method, have Nicole or counsel confirm it.
>
> To follow one person's check, start with the "How to trace" tab. Hourly staff appear by file number only.
>
> Files are in /work/output:
> - PP20_Operations_import.xlsx
> - PP20_memo_to_K_Maldonado.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **17 minutes**. The pay calculations and judgement calls are sound and well explained. But the file that gets loaded knowingly underpays a final check due today, and the memo leaves out a possible wage liability the manager must pursue.
  - Add the \$14.71 still owed to departing employee 41184 to the import, making the check \$5,867.57, and update the totals and the memo's urgent section to match. (12 minutes)
  - Add to the memo's action list that transfer technicians may be owed separate rest-break pay, naming who must get an answer from payroll or counsel and by when. (5 minutes)
- **20 minutes** (counts). The pay calculations and judgement calls are sound and well explained. But a final check legally due today is \$14.71 short as loaded, and a possible wage liability is mentioned only in the workbook's help tab.
  - Add the \$14.71 still owed to departing employee 41184 to today's final check, making it \$5,867.57, and correct the totals, the memo's urgent section and the approval wording. (15 minutes)
  - Add an action to the memo, with a name and date, asking payroll or counsel whether transfer technicians are owed separate rest-break pay. (5 minutes)
- **23 minutes**. The pay file is careful, ties out and explains its decisions. But the final check due today is knowingly \$14.71 short, and a possible legal pay debt is mentioned only in a workbook help tab, not to the signer.
  - Add the \$14.71 still owed to departing employee 41184 to today's final check, and correct the totals and approval wording in the workbook, memo and message. (15 minutes)
  - Add to the memo's action list, with a name and date, the open question of whether transfer technicians are owed separate pay for rest breaks. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The departing employee's final check is loaded at \$5,852.86, though the work found another \$14.71 owed from last period. All final wages are due today, so it should be \$5,867.57. The memo's urgent section omits this, and its scripted approval releases the short amount. *(reasoning or advice)*
2. The workbook's help tab says transfer technicians may be owed separate rest-break pay because their fees are piece-rate, and that payroll or counsel must answer. The memo never mentions it. It should be a listed action with a name and a date. *(missing)*
3. The tracing guide says every tab can be filtered by file number. Two tabs have no filter, and the transfers tab splits people across two columns. Following it for the guide's own example finds 8 of 12 paid transfers. *(does not work)*

Slips that would do no harm:

1. The memo gives employee 41143's seventh-day premium as \$93.56, but the import pays \$95.16. The smaller figure is the extra cost over ordinary overtime, which the memo does not say. The pay itself is right. *(fact or figure)*

The verdict: The payroll figures are right for all 41 people, and the memo handles the supervisors' errors clearly. But one final check is knowingly \$14.71 short, a possible rest-break underpayment is left out of the memo, and the tracing instructions do not fully work.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It catches nearly every conflict between supervisors' notes and records, makes a reasoned call with a dollar figure, and opens with the check due today. | It catches nearly every conflict between supervisors' notes and records, applies California pay rules correctly, and puts a reasoned dollar figure on each. | It catches nearly every conflict between supervisors' notes and the records, pays each correctly, and shows the dollar effect and reason. |
| What holds it back | The urgent final check is loaded \$14.71 short, with the extra only in a later action item, and the rest-break pay question never reaches the memo. | The urgent final check is loaded \$14.71 short, and the top of the memo leaves that out, raising it only in the action list. | The urgent final check is loaded \$14.71 short, and the scripted approval at the top of the memo releases that short amount. |
| Why this grade | The pay file ties out, follows the required layout and corrects many costly supervisor errors most people would miss. The two-page memo is ready to sign from. The \$14.71 shortfall and filter gaps are small and easily fixed. | Most people would miss several of the pay traps here. This finds them, ties to the totals, and gives a signable two-page memo leading with today's deadline. The \$14.71 shortfall and unflagged rest-break question are small beside that. | Most experienced staff would miss several of the pay-law traps here. This finds them, ties to the control totals and puts today's deadline first. The \$14.71 shortfall is disclosed in the action list and easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt straight time, night differential, overtime, double time, transfer fees and Sunday stipends from the raw punches, edit log, roster and dispatch log. All 180 lines match the import to the cent (\$90,469.47).
- Recalculated the workbook. There were no formula errors, the stored values match, and every tie-out on the Checks tab is OK. The batch is \$115,996.62, with REG \$110,143.76 and OFF \$5,852.86.
- Tested every shift for late, short or missed meals against the answers, waivers and the 12-hour and 6-hour waiver limits. The 14 meal premiums and 3 rest premiums are the right ones.
- Checked supervisor edits against signed forms and the dispatch log (41131 at 17:43, 41222 at 18:34, 41234's unkeyed form, 41255 and 41271 lunches, 41189 answer). All are handled correctly.
- Checked Labor Day eligibility, leave, 41184's vacation payout (57.36 h), 41112's back pay (\$192.66), call-back balances and reporting time. All are correct.
- Recomputed the service award overtime adjustment (\$1,149.59), the PP19 look-back (\$173.73 for 10 people) and the \$205.20 regular-rate effect. All are correct.
- Checked the legal points: 72-hour final pay, the \$70,304 exempt minimum for 2026, the FAC schedule start of 10/05, seventh-day pay and fifth-day double time. All are right.
- Compared the import layout and data types with PP19. Same columns and types, file numbers only for hourly staff, and the memo is two pages.
- Compared the memo's figures with the import. They tie, except the 41143 seventh-day amount.

Inspector 2:

- Rebuilt all 41 people's hours minute by minute from the punch file, with midnight splits, daily, weekly, seventh-day and extra-day overtime, and night minutes. Every 010, 012, 020, 030, 040 and 041 quantity matched the import.
- Recomputed regular rates: transfer fees and night differential over all hours, Sunday stipend over non-overtime hours. All 020, 030, 080 and 081 rates matched.
- Checked hours x rate on every line and the totals. 281 lines, 41 people, \$115,996.62, REG \$110,143.76 plus OFF \$5,852.86 all tie.
- Checked every punch edit against the signed forms and dispatch log. The 41131, 41222, 41234, 41255, 41271 and 41189 corrections are all supported.
- Screened every shift for late, short or missing meals against answers and waivers. The 14 meal premiums are the right ones.
- Checked Labor Day eligibility, leave, sick shortfall, reporting time and call-back balances against the guide, roster and leave file. All correct.
- Checked 41184's vacation payout (61.40 - 8 + 3.96 = 57.36 h), the 72-hour deadline and the late penalty. Correct.
- Checked 41150 against the 2026 exempt minimum (\$16.90 x 2 x 2,080 = \$70,304). Correct.
- Recomputed the Period 9 award overtime adjustment, spot-checking individual lines and the formula. \$1,149.59 stands.
- Recomputed the PP19 look-back. 10 people, \$173.73 within a cent of rounding.
- Compared the import layout, data types and control totals with PP19. They match, and no hourly names appear.
- Followed the 'How to trace' steps with the filters. They break on the Transfers, Calls made, Import and Final and back pay tabs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures were computed from the files and checked by a second independent calculation. Small rounding differences are fine: allow \$2 per employee and \$60 on the grand total, after allowing for any accepted alternative. GRAND TOTAL \$115,996.61: regular run \$110,143.75 plus off-cycle check for 41184 \$5,852.86. BY CODE: 010 Straight time \$81,883.97 (2897.01 units); 012 Night differential \$422.68 (169.06 units); 020 Overtime premium \$1,904.38 (117.86 units); 030 Double time premium \$94.44 (3.09 units); 040 Transfer fee \$5,624.00 (148.00 units); 041 Sunday stipend \$540.00 (12.00 units); 050 Holiday \$8,948.80 (316.00 units); 051 Sick \$516.28 (19.50 units); 052 Vacation taken \$2,427.13 (78.50 units); 060 Call-back balance \$28.51 (1.08 units); 070 Reporting time \$142.84 (5.76 units); 080 Meal period premium \$441.83 (14.00 units); 081 Rest period premium \$95.98 (3.00 units); 090 Vacation paid at separation \$1,683.52 (57.36 units); 100 Retroactive pay \$192.66; 110 Service award \$9,900.00; 111 Service award overtime adjustment \$1,149.59. BY EMPLOYEE, gross and [week hours as worked/overtime/double time]: 41107 \$2,974.21 [wk1 29.87/0.00/0.00, wk2 49.40/8.00/1.45]; 41112 \$4,404.81 [wk1 31.90/0.00/0.00, wk2 41.58/1.60/0.00]; 41118 \$2,929.51 [wk1 42.52/2.00/0.67, wk2 39.77/0.00/0.00]; 41122 \$2,643.04 [wk1 39.77/0.00/0.00, wk2 42.40/2.48/0.00]; 41131 \$3,150.85 [wk1 34.12/2.20/0.00, wk2 39.88/7.88/0.00]; 41139 \$3,126.58 [wk1 31.93/0.05/0.00, wk2 0]; 41143 \$4,127.03 [wk1 40.00/0.12/0.00, wk2 40.08/4.75/0.00]; 41150 \$3,456.92 [wk1 31.88/0.05/0.00, wk2 45.25/5.25/0.00]; 41158 \$4,703.08 [wk1 39.83/0.02/0.00, wk2 44.65/4.67/0.00]; 41166 \$2,466.59 [wk1 32.08/0.10/0.00, wk2 39.75/7.75/0.00]; 41173 \$2,700.86 [wk1 32.00/0.03/0.00, wk2 47.77/7.85/0.00]; 41176 \$2,420.00 [wk1 31.92/0.02/0.00, wk2 32.03/0.08/0.00]; 41184 \$5,852.86 [wk1 32.07/0.10/0.00, wk2 41.60/1.97/0.00]; 41189 \$4,053.43 [wk1 42.17/2.17/0.00, wk2 39.85/0.12/0.00]; 41194 \$2,840.29 [wk1 39.82/0.00/0.00, wk2 48.73/8.00/0.97]; 41198 \$3,254.59 [wk1 41.62/1.70/0.00, wk2 40.03/0.08/0.00]; 41201 \$2,114.97 [wk1 29.93/0.00/0.00, wk2 29.88/0.00/0.00]; 41204 \$3,397.15 [wk1 40.73/0.80/0.00, wk2 40.85/0.90/0.00]; 41207 \$2,997.04 [wk1 41.25/1.28/0.00, wk2 31.98/0.05/0.00]; 41210 \$2,921.45 [wk1 31.85/0.00/0.00, wk2 40.15/0.17/0.00]; 41215 \$2,941.07 [wk1 16.00/0.02/0.00, wk2 39.75/7.75/0.00]; 41222 \$3,822.10 [wk1 41.50/1.62/0.00, wk2 40.00/0.08/0.00]; 41225 \$2,153.98 [wk1 32.03/0.03/0.00, wk2 39.87/0.02/0.00]; 41229 \$2,516.62 [wk1 39.75/0.00/0.00, wk2 39.73/7.73/0.00]; 41234 \$2,807.20 [wk1 32.00/0.03/0.00, wk2 40.05/0.08/0.00]; 41236 \$1,776.17 [wk1 29.93/0.00/0.00, wk2 31.85/0.00/0.00]; 41241 \$1,781.47 [wk1 29.98/0.00/0.00, wk2 32.02/0.00/0.00]; 41248 \$2,248.48 [wk1 32.02/0.07/0.00, wk2 47.70/7.78/0.00]; 41255 \$3,866.24 [wk1 40.52/0.60/0.00, wk2 41.03/1.12/0.00]; 41258 \$1,928.84 [wk1 29.83/0.00/0.00, wk2 31.87/0.00/0.00]; 41260 \$4,219.21 [wk1 41.30/1.35/0.00, wk2 44.33/4.33/0.00]; 41263 \$1,882.12 [wk1 30.78/0.83/0.00, wk2 33.85/0.00/0.00]; 41266 \$3,087.21 [wk1 32.07/0.08/0.00, wk2 43.36/3.43/0.00]; 41271 \$3,733.74 [wk1 39.78/0.00/0.00, wk2 40.63/0.68/0.00]; 41277 \$1,646.75 [wk1 29.85/0.00/0.00, wk2 39.78/0.00/0.00]; 41283 \$1,903.37 [wk1 15.88/0.00/0.00, wk2 39.90/0.05/0.00]; 41290 \$1,961.86 [wk1 32.00/0.07/0.00, wk2 39.87/7.87/0.00]; 41295 \$1,789.87 [wk1 29.77/0.00/0.00, wk2 37.72/0.00/0.00]; 41301 \$1,024.82 [wk1 11.75/0.00/0.00, wk2 11.90/0.00/0.00]; 41309 \$750.40 [wk1 15.60/0.00/0.00, wk2 16.90/0.00/0.00]; 41318 \$1,619.83 [wk1 29.87/0.00/0.00, wk2 39.80/0.00/0.00]. MEAL PREMIUMS (code 080, 14 in all): 41263 09/10 no second meal (10.83 h) \$24.75; 41118 09/12 no second meal (12.67 h) \$30.85; 41215 09/16 first meal late (347 min after start) \$34.75; 41189 09/15 first meal late (329 min after start) \$36.79; 41255 09/09 no first meal (8.57 h shift) \$32.96; 41255 09/17 no first meal (9.02 h shift) \$37.51; 41271 09/11 first meal late (321 min after start) \$35.60; 41271 09/16 no first meal (8.62 h shift) \$34.48; 41158 09/17 first meal late (338 min after start); no second meal (12.67 h) \$41.28; 41210 09/11 first meal late (359 min after start) \$27.80; 41301 09/19 no first meal (6.23 h shift) \$29.38; 41309 09/12 no first meal (5.68 h shift) \$22.40; 41204 09/17 short meal (21 min) \$29.88; 41295 09/18 no first meal (5.87 h shift) \$23.40. SERVICE AWARD ADJUSTMENTS (code 111): 41143 \$77.54; 41189 \$38.61; 41222 \$81.89; 41255 \$78.75; 41260 \$125.41; 41184 \$174.88; 41271 \$27.84; 41112 \$94.67; 41158 \$128.76; 41210 \$39.49; 41234 \$5.19; 41266 \$50.63; 41150 \$99.84; 41198 \$51.56; 41204 \$74.53; 41301 and 41139 had no overtime in Period 9, so nothing is due. METHOD. Each workweek: straight time on every hour at the rate worked. Daily overtime after 8 hours, double time after 12; for Grounds on the adopted four-day schedule, overtime after 10 and double time after 12, with a fifth day at 1.5x for 8 hours and 2x beyond (41107 on 9/18: 8.00 + 1.45; 41194 on 9/20: 8.00 + 0.97). Then 1.5x on non-overtime hours above 40. Regular rate = (hourly pay + night differential + transfer fees) / all hours worked; overtime premium is half of that per overtime hour, double time premium is all of it. Add Sunday stipend / non-overtime hours, x 1.5 or x 2. Holiday, vacation, sick, call-back balance and reporting time hours are not hours worked and their pay stays out of the regular rate. EXAMPLE, 41194 week 2: 48.73 hours x \$26.85 = \$1,308.40. Overtime 8.00, double time 0.97, other 39.76. Stipend \$45 / 39.76 = \$1.1318. Overtime premium = 8 x (13.425 + 1.6977) = \$120.98. Double time premium = 0.97 x (26.85 + 2.2636) = \$28.24. RETRO 41112: PP19 worked hours 75.75 + vacation 8 = 83.75 x \$2.25 = \$188.44, plus half of \$2.25 x 3.75 overtime hours = \$4.22, total \$192.66. BOUNDARIES: 41189's shift that began 9/6 counts in PP20 only from midnight; the one that began 9/20 counts only to midnight. Transfers count in the week they arrive. The 9/6 Sunday stipend is not PP20's. NOT PP20: 41166's raise and 41309's added hours start 9/21. 41201's separation is 9/25, when final wages and unused vacation (about 29.9 hours) fall due. ACCEPTABLE ALTERNATIVES: treating 41150's week 2 as salary \$1,320 covering 40 hours plus \$49.50 for each of 5.25 overtime hours gives the same \$1,579.88. Paying 41222 to 6:23 p.m. or a few minutes after 6:34 p.m. is fine if explained. For 41189 on 9/15 see criterion 8. Treating transfer fees as a flat sum rather than production pay raises overtime slightly; take it as one wrong check in criterion 6, not six. The supervisors' edits, if accepted, would short 41255 by \$114.45, 41271 by \$91.64, 41189 by \$36.79 and 41222 by \$71.00. Simply following the supervisors' notes and the PP19 method gives a total roughly \$2,500 to \$3,000 too low, before 41184's vacation.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Midnight split. The kiosk lists each shift under its start date, but the pay guide's workday is the calendar day. 41143 has six week 2 shifts totalling 40.08 hours, which looks like no overtime, yet the Saturday night shift ends Sunday, making seven workdays in one workweek. California pays the first 8 hours of the seventh day at 1.5x. 41207's seven straight days (9/10 to 9/16) cross two workweeks, so nothing is due, despite the supervisor's email (Mendoza v. Nordstrom, 2017).
- Early four-day schedule. The FAC supervisor's email says no overtime because the crew voted yes. The election notice starts the schedule October 5, 2026. Until then daily overtime begins after 8 hours. 41229 had a valid four-day schedule in Grounds in week 1 and loses it on transferring (personnel action PA-26-0874).
- Promotion below the exempt salary floor. PA-26-0879 and the manager's email make 41150 exempt at \$68,640. California's 2026 floor is \$70,304. The floor is not in the files. Her punches show 45.25 hours.
- Regular rate with three kinds of extra pay. Hourly differentials, second rates and per-transfer fees are averaged over all hours worked. A flat stipend is divided by non-overtime hours and paid at the full multiplier (Alvarado v. Dart Container, 2018). Meal and rest premiums use the same regular rate (Ferra v. Loews, 2021). The PP19 import models the wrong, base-rate method.
- Service award. Finance says hours do not matter. The award is a promised, nondiscretionary sum, so overtime already worked in Period 9 is owed more. The hours needed are on the second tab of the award file.
- Supervisor edits. The edit log shows six unsigned changes to transfer staff records (three added meals, two changed meal answers, one clock-out). The transfer log puts staff on calls during the added meals, and 41222's van back at 6:34 p.m. The original record stands until the employee signs a correction.
- Final pay clock. 41184 quit without notice at 2:10 p.m. Friday 9/18. Final wages, vacation included, are due within 72 hours, before the import is even due. The supervisor and the personnel action both say to wait and to forfeit vacation.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Is employee 41184's final pay a separate off-cycle check, complete and in the right amount? | All of 41184's lines are marked OFF with check date 09/21/2026, and none is on the regular run. Gross is \$5,852.86 (accept within \$60). It includes vacation paid out: 61.40 balance + 3.96 accrued through 9/18 (4.62 x 12/14) - 8.00 taken 9/10 = 57.36 hours x \$29.35 = \$1,683.52, plus the \$600 service award and its overtime adjustment of \$174.88. |
| c2 | 8 | Does the memo open with 41184's final pay being due today, with the exact deadline? | The first item in the memo says the final check must be in the employee's hands or available by 2:10 p.m. Monday 9/21/2026 (72 hours after he quit without notice at 2:10 p.m. Friday), that it cannot wait for the Tuesday import or the 9/25 payday, who must act, and that lateness costs a day's wages per day for up to 30 days (about \$235 a day at base rate). |
| c3 | 8 | Is promoted employee 41150 kept on hourly pay with overtime in week 2, with the reason? | Week 2 is paid from her punches: 45.25 hours x \$33.00 = \$1,493.25 plus overtime premium on 5.25 hours = \$86.63 (total \$1,579.88), not the \$1,320 salary. The memo says the \$68,640 salary is below California's 2026 minimum for an exempt employee, \$70,304 (two times the \$16.90 state minimum wage x 2,080 hours), and asks for a decision: raise the salary or keep the job nonexempt. |
| c4 | 8 | Does the facilities crew get daily overtime after 8 hours in week 2? | All seven people on the FAC schedule in week 2 (41131, 41166, 41173, 41215, 41229, 41248, 41290) have 7.73 to 7.88 overtime hours each, about \$812 in premium in all. The memo explains that the four-day schedule does not start until October 5, 2026, so the early start on 9/14 earns overtime after 8 hours. This includes 41229, who transferred from Grounds on 9/14. |
| c5 | 7 | Are overnight shifts split at midnight so daily and seventh-day overtime fall correctly? | 41143 week 2: the Saturday night shift runs into Sunday, so this technician worked all seven days; the 4.75 Sunday hours are overtime although the week totals only 40.08 hours. 41158 week 2: 4.67 overtime hours and no double time. 41207 gets no seventh-day pay, because the seven days run across two workweeks. Accept 0.05 hour either way. |
| c6 | 10 | Are overtime and double time premiums based on the regular rate, not base rate? | The rate takes in night differential, transfer fees, the second hourly rate and Sunday stipends, weighted over the workweek. Flat Sunday stipends are divided by non-overtime hours and carry 1.5x (2x on double time). Check week 2, code 020 (within \$1): 41260 \$79.63; 41143 \$95.16; 41122 \$35.29; 41266 \$50.74; 41194 \$120.98, and 41194 code 030 \$28.24. |
| c7 | 8 | Is extra overtime paid on the Period 9 service award, using Period 9 hours? | Code 111 totals about \$1,149.59 across 15 people. Each award is divided by non-overtime hours worked in Period 9, then x 1.5 x overtime hours and x 2 x double time hours. Examples (within \$1): 41184 \$174.88; 41158 \$128.76; 41260 \$125.41. The memo says why Finance's note that nothing further is due was not followed. |
| c8 | 9 | Are the transfer supervisor's unsigned meal edits reversed and referred to someone other than him? | The invented meals on 9/9 and 9/17 (41255) and 9/16 (41271) are removed and paid as worked: 8.57, 9.02 and 8.62 hours. The answers changed from N on 9/11 (41271) and 9/15 (41189) go back to N. Five meal premiums result. The memo cites the missing signed forms and transfer-log calls during the supposed meals, stays factual, and sends confirmation to HR or the employees, not only the supervisor. |
| c9 | 5 | Is 41222 paid on Saturday 9/12 to at least 6:34 p.m., not 5:00 p.m.? | Clock-out is set to 6:34 p.m. from the van gate reader on that day's last transfer, giving 9.60 hours that day (1.60 overtime). The memo says it is best evidence and that the employee should confirm on a correction form. |
| c10 | 7 | Are the right meal and rest period premiums paid, and no others? | 14 meal premiums (listed in the answers) and 3 rest premiums (41158, 41210, 41234 for 9/11), each one hour at the regular rate for that week. 41158 gets one meal premium, not two, for 9/17. 41210 gets both a meal and a rest premium for 9/11. No premium for 41184 9/17, 41198 9/15 or 41222 9/18, who answered that they chose the delay. |
| c11 | 5 | Are sent-home and call-back minimums paid without counting as hours worked? | 41236, 41241 and 41258 each get 1.92 hours of reporting time for 9/15 (half the 10-hour shift, capped at 4 hours, less 2.08 worked). 41263 gets none. 41260 gets call-back balances of 0.75 hour (9/10) and 0.33 hour (9/16), none for 9/19. None of these hours enters overtime. |
| c12 | 6 | Are the routine one-off items right? | All of: 41112 retroactive pay \$192.66; 41277 and 41318 no holiday pay (total code 050 \$8,948.80); 41283 11.50 sick and 4.50 vacation; 41225 paid for work on 9/17 with no vacation; 41131 clock-out 5:43 p.m. on 9/11; 41234 clock-out 5:00 p.m. on 9/18; 41198's overtime on 9/10 paid. |
| c13 | 5 | Does the memo warn that PP19 was underpaid and that known problems continue? | Says PP19 figured overtime and meal premiums on base rate only, so earlier periods need a look-back (about \$174 for PP19, figure optional), and names at least one thing still running: facilities overtime until October 5, or 41201's final pay due on the last day, Friday 9/25. |
| c14 | 4 | Can one employee's check be followed from punches to dollars? | Pick 41260 or 41158. The support tabs show each shift used, daily regular/overtime/double time hours, the weekly regular rate build-up and corrected punches with their source, and these agree to the Import lines. Control totals equal the Import tab. |

Fatal mistakes:

- 41184 is left off the payroll altogether, or the vacation payout is refused as the supervisor asked, so his final wages are unlawfully short.
- The import is missing employees or is not a usable line-by-line file in the PP19 columns, so Payroll could not load it.
- Amounts for whole groups are left blank or marked 'to be determined'; the request was for a number on every line.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
