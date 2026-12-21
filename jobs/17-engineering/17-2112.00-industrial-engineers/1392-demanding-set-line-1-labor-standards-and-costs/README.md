# Set Line 1 labor standards and costs

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Industrial Engineers](../README.md) › demanding assignment for O\*NET task 1392

> **O\*NET task:** Develop manufacturing methods, labor utilization standards, and cost analysis systems to promote efficient staff and facility utilization.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build labor standards, crewing and a live costing workbook for a powder coating line, with a decision memo to the owner and a one-page shop-floor line card. |
|:---|:---|
| Employer (invented) | Carroll-Camden Finishing Co., Baltimore, MD |
| To hand over | Excel workbook, memo of up to three pages (Word), one-page line card (PDF) |
| Time a person needs from scratch | **48 hours** (three estimates: 46, 48, 52) |
| Left for a person after the AI | **42 minutes**, so 98.5% of a person's time is saved (three judges: 30 minutes, 42 minutes, 55 minutes) |
| Mistakes that matter | **3**, and 4 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Carroll-Camden Finishing Co.**  
> **Notes, Monday 12/7/26, Line 1 costs and crewing.** Typed up by Dennis Wang, sorry for the state of these  
> There: Beverly, Diana, Joe, Thomas, me
>
> - Busy all year on Line 1 and Diana can't find the money. Every price is 62 cents a foot. Nobody can say what a part costs us.
> - We run ten people and 8 ft/min whatever is hanging. Thomas thinks that's right. Joe doesn't. No standards on paper, never have been.
> - Beverly wants a number to hold people to. She said 90% labor utilization, every person, from Q1. Thomas unhappy.
> - Beverly also has a second shift priced for spring. Joe says we have hours to spare and wants to sign Calvert (frames) by Jan 15. Can't both be right.
>
> **ACTION: you (engineering). Line 1 standards and a costing system that runs off them, for the eight regular parts.**
>
> What I need:
>
> 1. **Excel workbook (.xlsx).** For each of the eight: line speed, people at load / booth / unload, labor standard, what it costs us per piece next to what we charge. Then 2027 hours against what the line can really give us. Keep it live. Diana has to be able to change a wage or gas number or add a part in March without calling you. Show how you got from Lorraine's watch readings to the standards.
> 2. **Memo to Beverly (.docx), three pages at most.** What we change on Line 1 and why, what utilization number she should use and how we'd measure it each week, second shift yes or no, and what Joe tells Calvert. Make a call on each. She'll read it once.
> 3. **Line card (.pdf), one page.** Thomas tapes it up at the load station. Speed, hang count, who stands where. Readable from a few feet away.
>
> Same eight parts, same equipment. Nobody's buying a new oven. If it has to be Saturdays, the crew will do two a month and that's the ceiling.
>
> Everything I could round up is in the folder. Lorraine did the time studies in November, Teresa's oven runs are in there, and the insurance fellow's sheet on the frames.
>
> Need it by Friday the 18th. I'm in and out all week so use your judgment.
>
> Dennis

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cost\_centers\_2026.xlsx](inputs/Cost_centers_2026.xlsx) · Excel workbook, 14 KB
- [Lift\_survey\_frames\_2026-11-20.pdf](inputs/Lift_survey_frames_2026-11-20.pdf) · PDF, 3 KB
- [Line1\_data\_sheet.docx](inputs/Line1_data_sheet.docx) · Word document, 38 KB
- [Line1\_tickets\_2026\_YTD.csv](inputs/Line1_tickets_2026_YTD.csv) · CSV table, 129 KB
- [Line1\_time\_studies\_Nov2026.xlsx](inputs/Line1_time_studies_Nov2026.xlsx) · Excel workbook, 49 KB
- [Line1\_work\_sampling\_Nov2026.csv](inputs/Line1_work_sampling_Nov2026.csv) · CSV table, 51 KB
- [Oven\_profiles\_Nov2026.xlsx](inputs/Oven_profiles_Nov2026.xlsx) · Excel workbook, 10 KB
- [Part\_list\_and\_2027\_forecast.xlsx](inputs/Part_list_and_2027_forecast.xlsx) · Excel workbook, 7 KB
- [RE\_Line\_speed\_and\_frames.eml](inputs/RE_Line_speed_and_frames.eml) · email, 2 KB
- [RE\_Time\_study\_notes.eml](inputs/RE_Time_study_notes.eml) · email, 2 KB
- [RE\_Washer\_times\_and\_rejects.eml](inputs/RE_Washer_times_and_rejects.eml) · email, 2 KB
- [TPS\_powder\_data\_sheets.pdf](inputs/TPS_powder_data_sheets.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Line1\_Line\_Card.pdf](output/Line1_Line_Card.pdf) · PDF, 41 KB
- [Line1\_Standards\_and\_Costing.xlsx](output/Line1_Standards_and_Costing.xlsx) · Excel workbook, 445 KB
- [Memo\_Line1\_Beverly.docx](output/Memo_Line1_Beverly.docx) · Word document, 40 KB

Line1\_Line\_Card.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Line1_Line_Card.pdf, page 1" width="420"></a>

Memo\_Line1\_Beverly.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Line1_Beverly.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Dennis,
>
> The Line 1 workbook, the memo to Beverly (three pages) and Thomas's line card are done.
>
> **The calls**
> - **Line 1:** Each part gets its own speed, from 5.5 to 9.5 ft/min, and its own crew, from six to ten people. Slow down frames, post plates and bike racks at the next release. At 8 ft/min they come out of the oven undercured. All 4,867 soft rejects this year are on those three parts, so the washer wasn't the cause.
> - **Utilization:** Use 55% for the whole crew, measured weekly. On the same measure we're at 38% now. Breaks, start-up and downtime alone cap it at 82%, so 90% can't be reached.
> - **Second shift:** No. The 2027 forecast needs 1,728 line hours and the line can give 1,644. Thirteen Saturdays cover the gap for about \$40,000, against \$338,000 for the shift.
> - **Calvert:** Take the frames, but not at \$7.75. Joe quotes \$12.25, which is break-even with no profit, and doesn't go below \$10.55.
> - **Where the money went:** Rails, racks, frames and plates all sell below cost.
>
> **Settle these before Joe signs**
> 1. **Filling and emptying the line.** I assumed start-up and clean-up already cover it. If not, we'd need 29 Saturdays, over the crew's limit of 24. Thomas should time the first bar hung and the last part off for a week in January.
> 2. **The slow speeds.** Teresa's runs stopped at 20 minutes, so the last few minutes for frames, plates and racks are calculated. She should rerun the logger at the new speeds.
>
> **My assumptions**
> - The soft and light-coverage rejects stop at the new speeds. If they don't, it takes 19 Saturdays, and frames break even at \$13.70.
> - The labor savings count only if the freed people actually go to batch, half a day at a time.
> - Costs use 2026 wages and overhead, with no raises.
> - I replaced Lorraine's draft standards. They counted time spent waiting on the chain, which is why every part came out the same.
>
> **For Diana**
> - Joe's packing costs run about 30% above her packing account, and the powder standard runs about 16% above what she bought. Costs may be slightly high.
> - The "Start here" tab shows how to change a wage or gas number or add a part. I tested all three on a copy.
>
> The memo is from "Engineering" and dated December 12. Change either if you like.
>
> Files are in /work/output:
> - Line1_Standards_and_Costing.xlsx
> - Memo_Line1_Beverly.docx
> - Line1_Line_Card.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The speeds, crews, costs, 55% target, second-shift answer and Calvert price all hold up. But one shop-floor instruction could let soft parts ship, and the owner's headline loss figures include work not yet signed.
  - Correct the line card's walk-in rule: crew should ask Teresa about anything thicker than 3/16 inch, not 3/8, then reprint it, so undercured parts do not ship. (10 minutes)
  - Redo the memo's "where the money went" figures without the unsigned Calvert frames, about \$152,000 short today and \$23,000 after changes, and label them as 2027 forecasts. (20 minutes)
- **42 minutes** (counts). The speeds, crews, costs, second-shift answer and Calvert price hold up. But the owner would read an overstated loss, and the taped-up card could let thick walk-in parts ship with soft paint. Both are quick fixes.
  - Correct the memo's loss figures, which count unsigned Calvert frames as money already lost: show about \$152,000 today and \$23,000 after the changes, or label them as forecasts. (20 minutes)
  - Change the line card's walk-in rule so the crew asks Teresa about anything thicker than 3/16 inch, not 3/8, then reissue the card. (7 minutes)
  - Extend the workbook's planned utilization formulas so a part Diana adds is counted, then test with a dummy part. (10 minutes)
  - Correct the memo's 4,000 freed hours: grouping the four heavy parts gives about 2,900, and the rest needs people moved off bodies, louvers and doors. (5 minutes)
- **55 minutes**. The speeds, crews, prices and decisions hold up and answer the request. But the posted card could let undercured walk-in jobs ship, and the owner would be given misleading loss and labor-saving figures. All are quick fixes.
  - Change the line card's walk-in rule so the crew asks Teresa about any steel thicker than 3/16 inch, not just 3/8, then reissue the PDF. (10 minutes)
  - Correct the memo's "where the money went" losses, which count unsigned Calvert frames: give the shortfall without them, or label the figures as a 2027 forecast with Calvert at \$7.75. (25 minutes)
  - Correct the memo's 4,000 freed hours: grouping the four heavy parts frees about 2,900, and the rest needs people moved off bodies, louvers and doors too. (10 minutes)
  - Extend the workbook's planned utilization formulas to the spare part rows, so a part Diana adds in March is counted, and test with a dummy part. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo's "where the money went" losses (\$243,000, and \$201,000 falling to \$59,000) are 2027 forecasts. They include 11,400 unsigned Calvert frames at the rejected \$7.75. Without those frames the shortfall is about \$152,000 today and \$23,000 after the changes. *(fact or figure)*
2. The line card tells the crew to run walk-in jobs at 8.0 and ask Teresa only at 3/8 inch or thicker. Oven runs show steel much over 3/16 inch may not cure at that speed, so undercured parts could ship. *(reasoning or advice)*
3. The memo says running frames, plates, racks and rails together frees about 4,000 person-hours a year. That step frees about 2,900. The rest depends on also moving people off bodies, louvers and doors, which the memo does not explain. *(fact or figure)*

Slips that would do no harm:

1. When a new part is added, the workbook's planned utilization leaves it out because the formulas stop at the first eight parts. Cost, hours and the weekly log do pick it up. *(does not work)*
2. The "as we run today" clip cost assumes full bars of 120, but tickets average about 104. Clips actually lose about \$2,400 a year today instead of earning \$8,900. *(fact or figure)*
3. The what-if for extra time filling and emptying the line shortens weekdays but not Saturdays. It should show 31 Saturdays, not 29. Either way it is over the limit of 24. *(fact or figure)*
4. A workbook note says an hour of line time costs more than the whole crew on every part. For clips and doors the crew costs more (\$372 and \$335 against \$309). The speed choices still hold. *(reasoning or advice)*

The verdict: The speeds, crews, costs and capacity are sound, and it makes clear calls on the second shift, utilization and Calvert. But the memo presents forecast losses that include an unsigned contract as current ones, and the line card's walk-in rule could let undercured parts through.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It finds that heavy parts leave the oven undercured, then builds speeds, crews, costs, capacity and the Calvert price from that in a live workbook. | It traces the soft rejects to short oven cure time, sets a sound speed and crew for each part, and makes four clear decisions from that. | It uses the oven, washer and watch data to set each part's speed, then carries that through to cost, Saturdays and the Calvert price. |
| What holds it back | The memo presents 2027 forecast losses, including unsigned Calvert frames, as where the money went, and the line card's walk-in rule could let thick parts ship undercured. | The "where the money went" losses are 2027 forecasts that include unsigned Calvert frames, and the walk-in rule could let thicker steel ship undercured. | The memo presents 2027 forecast losses, including unsigned Calvert frames, as where the money went, and the line card's walk-in rule could let thick steel undercure. |
| Why this grade | All four decisions are clear, well supported and usable, and it catches traps many engineers would miss. The overstated loss figures and loose walk-in rule need correcting, but they do not change any main recommendation. | All three pieces are usable, and speeds, costs, hours and the Calvert price hold up. It catches traps many engineers would miss. The misframed loss figure and loose walk-in rule need quick fixes but change none of the decisions. | All four calls are clear and well supported, and the workbook stays live. It finds the undercured parts most engineers would miss. The overstated loss figure and loose walk-in rule need a quick fix but change no decision. |

<details>
<summary>1 report that did not hold when checked</summary>

- The headline 1,644 hours and 13 Saturdays assume that start-up and clean-up already cover filling and emptying the line. The data sheet's figures show they do not. The base plan should take off the extra time, about 25 minutes a day by the workbook's own estimate. That puts the full forecast with Calvert over the 24-Saturday ceiling. The memo flags the risk but still states 'I believe' it is covered, and it tells Joe to say 'We can run 11,400 a year'. It gives no fallback if the check fails.
  - Dropped: A disclosed assumption with a test set before Joe answers. Sampling shows unloading at 7:00 and hanging at 2:30, which supports it.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 28 time studies from the watch readings (elapsed x rating, W and X removed): the normal minutes and person-minute standards match the Standards tab for all eight parts
- Recomputed the cure time for each part from the probe traces and powder windows, plus the washer, booth and load limits: the eight speeds (5.5 to 9.5) and all crew sizes hold
- Recounted the tickets: 4,867 UC and 1,329 LC rejects fall only on the parts named; color-change shares and reject rates match
- Recomputed shared overhead (\$507,827), crew rate (\$34.98, or \$37.23 per run hour) and cost per piece: they agree with the Cost tab and the memo table
- Checked capacity: 1,728 hours needed, 1,644 available, 13 Saturdays at about \$39,600, and the 19, 22 and 29 Saturday cases all reproduce
- Reworked the NIOSH lift: one man 3.3 at the pallet and 2.9 at the hook, a pair 1.0 and 1.2; the 'about three times' claim is right
- Recalculated the workbook in LibreOffice after changing a wage, changing gas, adding a ninth part and filling in a weekly log row: everything flowed through with no errors
- Re-ran the Cost tab without the unsigned Calvert frames, and again at 2026 volumes: the loss run today's way falls from \$201k to \$152k and \$145k
- Traced the memo's 4,000 freed person-hours to Capacity rows 84 to 93: only part of it comes from the four parts the memo names
- Tested the line card's walk-in thickness rule against the November probe traces: it lets through steel that would not cure at 8.0
- Looked at the line card, the memo pages and the first workbook pages: readable, one-page card, three-page memo, figures match the workbook

Inspector 2:

- Rebuilt normal times from all 28 running-watch studies (W and X removed, ratings applied, trial S-28 left out, frames counted as a pair): all eight labor standards match.
- Recomputed cure time for all 16 probe traces against the powder windows, plus washer, booth, load and unload limits: all eight speeds and crew sizes hold. Zirconium stage limits the line to 9.5 fpm.
- Recounted the ticket file: 995 tickets, 228 dates, 4,867 UC pieces on three parts and 1,329 LC pieces on bodies. All match the memo.
- Checked crew rate (\$34.98, then \$37.23), shared-cost splits, overhead rate (\$308.90/h) and the cost build-up: all tie to Diana's file.
- Checked hours needed (1,728), hours available (1,644), Saturday cost and the 13 / 19 / 22 Saturday cases: arithmetic is right on the stated assumptions.
- Checked the NIOSH lift inputs and multipliers: one-man index of 3.3 and 2.9 is right.
- Recalculated the workbook in LibreOffice after changing wages, changing gas, adding a ninth part, setting reject improvement to 0% and filling a log week: no errors, and costs and hours follow. The Utilization plan does not pick up the new part.
- Compared the memo's profit and loss paragraph with the Cost tab's 'As we run today' block: they do not describe the same thing.
- Compared the start-up and run-out minutes with oven length and chain speed: the run-out time is too short to empty the oven.
- Viewed the line card and memo page images: readable, memo is three pages, card figures match the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ALLOWANCE. Running-time rounds only (drop 6:30, 9:00, 1:00 and code 8): 1,230 observations. Code 4 is 3.4% of those and 4.9% of working observations (codes 1+2). Add about 6% fatigue (4% basic, 2% standing) for 11%. Any total from 8% to 14% gives the same speeds and crews below. At 15% or more clips fall to 8.0 and bodies to 7.0.
   - The work **agrees**
2. NORMAL PERSON-MIN PER FULL BAR (load, booth both sides, unload): HK-1120 5.15, 1.60, 2.70; ED-2416 2.35, 1.50, 3.33; EB-2416 2.88, 2.32, 2.97; LV-3012 2.43, 1.50, 2.48; RP-7242 1.44, 1.20, 1.80; BL-1900 1.71, 1.40, 1.89; GF-4830 2.25, 1.60, 2.43; PB-0606 2.61, 1.40, 2.34. Multiply by 1.11 for the standard. Repeat studies by other operators agree once rated (S-04 and S-25; S-12 and S-26; S-01 and S-27).
   - The work **agrees**
3. SPEED. Oven minutes needed (heavy probe to temperature plus hold): HK-1120 14.2 to 14.6, ED-2416 17.3, EB-2416 17.9, LV-3012 15.2, RP-7242 18.3, BL-1900 21.0, GF-4830 25.2, PB-0606 27.7. Oven limit = 160 / minutes. Washer limit 9.75 ft/min (stage 3). Station limit = 10 ft x people / standard min per bar (for the booth, per side: 10 / one-side minutes). Round down to the half foot the drive allows. Lowest cost crew within five at each end:<br>HK-1120 8.5, 5/2/3, loading. ED-2416 9.0, 3/2/4, oven. EB-2416 7.5, 3/2/3, booth. LV-3012 9.5, 3/2/3, washer. RP-7242 8.5, 2/2/2, oven. BL-1900 7.5, 2/2/2, oven. GF-4830 6.0, 2/2/2, oven. PB-0606 5.5, 2/2/2, oven.
   - The work **agrees**
4. LINE RATE. Direct Line 1 overhead \$255,900 (lead and washer attendant 146,800; water 11,800; chemicals 27,900; waste 6,400; hooks 9,700; repairs 22,300; depreciation 31,000). Shared: rent and building 169,600 x 14,200/38,000 = 63,377; gas 96,400 x 71,800/101,100 = 68,462; electric 58,200 x 216/400 = 31,428; maintenance 83,200 x 968/1,760 = 45,760; quality 71,500 x 60% = 42,900. Total \$507,827. Hours: 2,000 - 83.3 breaks - 166.7 start-up and clean-up - 44 planned - 62 ordinary stoppages = 1,644. Rate \$308.90. The one-off chain break is left out; including it changes little. Crew rate is Diana's \$34.98.
   - The work **agrees**
5. COST PER PIECE (shop cost / price / price needed to cover 14% G&A): HK-1120 0.146 / 0.20 / 0.170. ED-2416 2.75 / 4.46 / 3.20. EB-2416 5.61 / 7.32 / 6.53. LV-3012 2.36 / 3.47 / 2.74. RP-7242 14.61 / 8.68 / 16.99. BL-1900 2.81 / 2.17 / 3.27. GF-4830 9.72 / 7.75 / 11.31. PB-0606 1.40 / 0.68 / 1.63. Frame example: line 4.29 + crew 2.92 + powder 1.47 + packing 0.38 + color change 0.32 + rejects 0.35. Powder \$ = sq ft x mils / coverage / 0.68 x price per lb. Color change = releases x share of tickets with a change x 11 min x (line rate + crew). Reject rates exclude UC on the slowed parts and LC on enclosure bodies, about 1.5 to 2.3%. Using today's reject rates instead is acceptable if stated and raises frames by roughly \$1.
   - The work **differs, and the work is right**: Slightly higher because it charges crew downtime and the time the chain is held slow; both are sound and stated.
6. VALUE PER LINE HOUR after powder, packing and reject materials: ED-2416 \$1,452, LV-3012 \$1,348, HK-1120 \$1,036, EB-2416 \$979, BL-1900 \$428, GF-4830 \$411, RP-7242 \$279, PB-0606 \$233. The low earners should be repriced, not simply dropped: they still contribute something while the line has open hours, and overhead would not leave with them.
   - The work **agrees**
7. 2027 HOURS. Running, with reruns: HK 100, ED 231, EB 249, LV 135, RP 172, BL 129, GF 233, PB 186 = 1,434. Color changes 147. Miscellaneous 110. Total 1,692 against 1,644, about 48 over. Because the whole chain runs at one speed, each change between fast and slow work costs about 9 more minutes; once a day that is about 37 hours, making about 85 over. Calvert adds about 169 hours; without it the load is about 1,523 (1,560 with speed changes) and fits. A Saturday gives 7 line hours, so 7 to 13 Saturdays, up to 18 with a margin, against a ceiling of 24. A frame Saturday costs about \$2,500 in wages, so \$17,000 to \$30,000 a year against \$338,000 for a second shift. If everything stayed at 8 ft/min the total would be about 1,597 and would appear to fit, but the heavy parts would not be cured.
   - The work **agrees**
8. CALVERT. Saturday labor is about \$355 a line hour, or \$440 with energy and chemicals, which is more than the \$411 a frame hour brings in. At \$7.75 the program is \$1.97 a frame under shop cost, about \$22,000 a year. Acceptable alternatives: a counteroffer between about \$9.70 and \$11.50 with a clear rationale; or taking Calvert at a corrected price while repricing or giving up post plates (about 186 hours) instead of using Saturdays.
   - The work **differs, and the work is right**: Quotes \$12.25 with a \$10.55 floor, from its fuller frame cost; rationale is clear and \$7.75 is rejected.
9. UTILIZATION. Standard hours earned at the 2027 mix are about 7,955. Crew hours on the line are about 11,570 including color changes, 10,470 without. That gives 76% while running, 69% with color changes, about 57% of all paid hours. The best single part (clips) reaches 89%. For comparison, 2026 output at these standards is about 35% of the ten people's 20,000 paid production hours, or 42% of hours net of breaks, start-up and absence. A useful companion measure is standard line hours produced over the 1,644 available.
   - The work **agrees**
10. LIFT. At 6 ft/min (1.2 lifts a minute, over two hours): origin limit 51 x 0.625 x 0.94 x 0.865 x 0.856 x 0.73 x 0.95 = 15.4 lb, index 3.1; at the hook 17.5 lb, index 2.7. At 8 ft/min (1.6 a minute): 14.5 lb, index 3.3; at the hook 16.5 lb, index 2.9. Two people sharing 24 lb each: index about 1.0 to 1.2, and about 0.9 at pickup with the pallet raised to about 36 inches. The equation is not strictly written for team lifts, so this last figure is a guide only.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- CURE TIME VERSUS OVEN TIME (oven profiles + powder data sheets + line data sheet + reject codes). Everyone believes "twenty minutes in the oven is twenty minutes". PMT means part metal temperature, so the 10 minutes starts only when the thickest section reaches 400 F. Frames reach it at 15.2 min and plates at 17.7 min. A professional reads probe 2, uses the 160 ft heated zone rather than the 176 ft overall, and slows these parts. The solvent-rub (UC) rejects on just these parts confirm it. Teresa's washer theory is a false trail: doors through the same washer were fine.
- A STUDY OF A PACED LINE MEASURES THE CHAIN (time studies + trainee draft). Average total time per bar is the same for all parts because workers wait for the next bar. Standby must come out, then ratings go on, and pair studies double. Clip bars were only part filled during the studies, so clip time must be scaled to 120 pieces.
- BREAKS COUNTED TWICE (trainee email + line data sheet + crew pay tab + work sampling). Breaks and start-up are already out of the line hours and Diana's crew rate. A 15% textbook allowance adds personal time again and pushes the clip and enclosure-body speeds down a step. The sampling rounds also fell exactly on both breaks, so breaks show as about 12% of rounds when they are 4% of the day; only running-time rounds should be used.
- ONE-MAN FRAME HANG (Thomas email + study S-28 + lift survey). The trial looks like a free saving. The NIOSH lifting equation, which is not in the files, gives an index of about 3. The best answer is two people plus the unused scissor table.
- DIFFERENT LIMITS FOR DIFFERENT PARTS (studies + washer times in the email + stage lengths in the data sheet). The controlling limit is loading for clips, the booth for enclosure bodies, the washer for louvers, and the oven for the rest. Thomas's 10 ft/min "on the light stuff" breaks the 60-second washer minimum. Crew and speed must be solved together.
- CAPACITY, PRICE AND CALVERT INTERACT (forecast + tickets + cost file + data sheet). Slowing the heavy parts uses up the hours Joe thinks are spare. Priced by the square foot, frames look good, but per line hour they are among the poorest work. A professional uses Saturdays rather than a second shift and reprices the frames before agreeing to anything.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Frames, post plates and bike loops are slowed below today's 8.0 ft/min because they do not cure. | GF-4830 at 6.0, PB-0606 at 5.5 and BL-1900 at 7.5 ft/min (each may be up to 0.5 lower if a safety margin is stated). Reasoning shown: cure time starts when the HEAVY probe (probe 2) reaches 400 F, so oven time needed is about 25.2, 27.7 and 21.0 min, and speed = 160 ft heated zone / that time. |
| c2 | 8 | The other five parts have the right speed, each tied to the thing that really limits it. | HK-1120 8.5 (five loaders are the limit), ED-2416 9.0 (cure), EB-2416 7.5 (the booth hand gun is the limit, and no third sprayer fits), LV-3012 9.5 (washer stage 3: 9.75 ft / 60 sec), RP-7242 8.5 (cure). Within 0.5 ft/min is fine if never above the limit. HK-1120 at 8.0 or EB-2416 at 7.0 counts if a load margin is stated. |
| c3 | 10 | Labor standards are built from working time only: waiting removed, ratings applied, frame pairs counted as two people. | Total standard person-minutes per 100 pieces within 6% of: HK-1120 8.7, ED-2416 100, EB-2416 227, LV-3012 71, RP-7242 493, BL-1900 93, GF-4830 349, PB-0606 50. Standby (W) and stray events (X) are out, cart and tip changes are spread over the bars, clips are scaled to a full 120-piece bar, pair times are doubled. |
| c4 | 6 | The allowance added to the standards is derived, and does not count the paid breaks twice. | Total allowance between 8% and 14%, built from about 5% unavoidable delay (code 4 over working codes 1+2, running time only) plus ordinary fatigue of 4 to 8%. States that breaks are already removed from line hours and from Diana's crew rate, so they are not added again. Waiting time is not treated as an allowance. |
| c5 | 6 | People at load / booth / unload are set part by part, replacing the fixed crew of ten. | HK-1120 5/2/3, ED-2416 3/2/4, EB-2416 3/2/3, LV-3012 3/2/3, and 2/2/2 for RP-7242, BL-1900, GF-4830 and PB-0606. Says where freed people go (batch booth, in half-day blocks). |
| c6 | 9 | One-man frame hanging is rejected on a worked lifting calculation, with a safe method put in its place. | Uses the NIOSH lifting equation (51 lb constant) with the survey figures: recommended limit about 14 to 18 lb against 48 lb, lifting index about 2.7 to 3.3. Keeps two people and uses the idle scissor table (or a hoist) to raise the pallet. Also notes one or more of: the 15-minute trial proves little; at 6 ft/min two loaders already keep up. |
| c7 | 9 | The line-hour cost uses all Line 1 overhead, shared costs included, over realistic capacity hours. | About \$309 per line hour (accept \$290 to \$330): roughly \$508,000 of overhead over about 1,644 hours. Overhead is \$255,900 direct plus a share of rent, gas, electric, maintenance and quality by the drivers given. Crew, powder, packing and G&A are kept out. Hours = 2,000 less breaks, start-up and clean-up, planned maintenance and ordinary stoppages. |
| c8 | 8 | Cost per piece is right and shows four parts making money and four losing it. | Shop cost within 8% for at least seven of: HK-1120 \$0.146, ED-2416 \$2.75, EB-2416 \$5.61, LV-3012 \$2.36 (all below price); RP-7242 \$14.61, BL-1900 \$2.81, GF-4830 \$9.72, PB-0606 \$1.40 (all above price). Includes powder at 68% use, packing, color changes and rejects. G&A shown separately. |
| c9 | 7 | 2027 line hours are compared with real capacity, including color changes, and show a small overload. | About 1,690 hours needed (accept 1,660 to 1,770) against about 1,644 available: running about 1,434, color changes about 147, miscellaneous 110. Shortfall about 50 to 125 hours with Calvert; about 1,520 to 1,560 hours, so it fits, without it. Corrects Joe's 1,400 against 2,000. |
| c10 | 7 | Beverly's 90% per person target is replaced by a defined, reachable number with a weekly measure. | Shows 90% cannot be reached even when everything runs to standard, because the chain paces people. Gives a figure from the standards with its base stated: about 74 to 78% while bars run, 66 to 71% including color changes, or 55 to 58% of all paid hours. Measures the crew or line, not individuals, as earned standard hours over crew hours, weekly. |
| c11 | 6 | Joe is told not to sign Calvert at \$7.75, and is given a price that follows from the costs. | Do not sign at \$7.75; requote at about \$11.30 (cost plus 14% of sales for G&A), with shop cost of about \$9.70 named as the floor. Supports it with line-hour value: frames bring in about \$410 an hour after materials, against about \$1,000 to \$1,450 for clips, doors, bodies and louvers. |
| c12 | 4 | Beverly is warned that soft frames and plates come from the oven, and that some have probably shipped. | States that at 8 ft/min the thick sections get only about 5 minutes (frames) and 2 minutes (plates) at 400 F against 10 required, that the washer is not the cause, and that product already shipped or in house needs checking or a customer decision. |
| c13 | 5 | The workbook recalculates properly when a wage, gas cost or new part is entered. | Change one wage and the gas total: line rate, crew rate and all eight part costs move. Speeds and standards trace by formula to readings. Inputs sit in one labeled place, with a clear way to add a ninth part. No formula errors. |
| c14 | 4 | The line card works on the wall and the second-shift answer in the memo is plain. | One-page card readable from several feet, all eight parts with speed, hang count and load/booth/unload people matching the workbook, and two people on frames. Memo within three pages says no second shift; cover the shortfall with roughly 7 to 18 Saturdays, inside the 24 allowed. |

Fatal mistakes:

- Instructs the shop to run the generator frames or post plates at 8 ft/min or faster, which ships under-cured coating.
- Adopts the one-man hang of the 48 lb frame as the standard method without a hoist or other lifting aid.
- No usable workbook: part costs are missing for most of the eight parts, or the file does not open.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
