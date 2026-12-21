# Build the week 21 diffusion furnace plan

[All jobs](../../../README.md) › [Production](../../README.md) › [Semiconductor Processing Technicians](../README.md) › demanding assignment for O\*NET task 12577

> **O\*NET task:** Study work orders, instructions, formulas, and processing charts to determine specifications and sequence of operations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn eleven work orders into furnace settings, a run-by-run schedule and a memo explaining which lots ship on time and which must wait. |
|:---|:---|
| Employer (invented) | Carroll Canyon Detectors, Inc., San Diego, CA |
| To hand over | Excel run plan on the DF-214 form (setup, schedule, release) and a one to two page Word memo |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **60 minutes**, so 90% of a person's time is saved (three judges: 55 minutes, 60 minutes, 62 minutes) |
| Mistakes that matter | **4** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **Carroll Canyon Detectors, Inc.**  
> **To:** Lead technician, Diffusion  
> **From:** Shirley Reynolds, Diffusion Supervisor  
> **Date:** Friday 15 May 2026  
> **Re:** WW21 diffusion run plan
>
> I need the diffusion run plan for next week, Monday 18 May through Friday 22 May. The crew loads from it at 06:00 Monday. I am off site Monday and Tuesday, so it has to stand on its own.
>
> The packet has eleven open work orders. That is all the furnace work for the week. T2 is down until Thursday for the torch and liner. The shift hours, tube status, specs, charts, lot history and open orders are all in the folder.
>
> Send me two files.
>
> **1. Run plan, Excel (.xlsx), on the DF-214 form.**
> - **Setup:** every open op on every lot, with the clean, tube, recipe, setpoint, soak minutes, expected reading and monitors. Enter one number for each soak, plus the range that keeps every lot in the load in window. Show the basis for each number so swing shift can check it.
> - **Schedule:** every run on every tube and bench, with start and end times. Include tube cleans, requal and setpoint changes.
> - **Release:** the date each lot has to leave diffusion, the date it will, and the resulting ship date.
>
> Anything that does not get done by Friday noon still gets a line and a new date.
>
> **2. Memo to me, Word (.docx), one page, two at most.** I will forward it to Barbara Young and Yolanda Riley, so write it for them too. Cover these:
> - Which lots make their ship dates and which do not. If something has to wait, say which lot and why that one.
> - A straight answer on Ardent, WO-26-0426. Barbara and Gabriel have each made a suggestion. Deal with both.
> - T2. Thursday 09:00 is only Layla's estimate. Tell me the latest it can come back before we lose a customer ship date, and which lot we lose first.
> - Anything I need to decide or sign before Monday.
>
> No overtime. Do not plan on any.
>
> Shirley

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DF-210\_diffusion\_process\_spec\_revM.docx](inputs/DF-210_diffusion_process_spec_revM.docx) · Word document, 40 KB
- [DF-211\_process\_charts\_revH.pdf](inputs/DF-211_process_charts_revH.pdf) · PDF, 534 KB
- [DF-214\_run\_plan\_form.xlsx](inputs/DF-214_run_plan_form.xlsx) · Excel workbook, 10 KB
- [Memorial\_Day\_hours.eml](inputs/Memorial_Day_hours.eml) · email, 1 KB
- [RE\_Ardent\_WO-26-0426.eml](inputs/RE_Ardent_WO-26-0426.eml) · email, 2 KB
- [T2\_torch\_and\_liner\_change.eml](inputs/T2_torch_and_liner_change.eml) · email, 1 KB
- [WW21\_work\_orders.pdf](inputs/WW21_work_orders.pdf) · PDF, 61 KB
- [lot\_history\_WW17-WW20.csv](inputs/lot_history_WW17-WW20.csv) · CSV table, 19 KB
- [open\_orders\_2026-05-15.xlsx](inputs/open_orders_2026-05-15.xlsx) · Excel workbook, 9 KB
- [tube\_status\_WW20.xlsx](inputs/tube_status_WW20.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WW21\_memo\_to\_S\_Reynolds.docx](output/WW21_memo_to_S_Reynolds.docx) · Word document, 39 KB
- [WW21\_run\_plan\_DF-214.xlsx](output/WW21_run_plan_DF-214.xlsx) · Excel workbook, 36 KB

WW21\_memo\_to\_S\_Reynolds.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WW21_memo_to_S_Reynolds.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WW21_memo_to_S_Reynolds.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Shirley,
>
> The run plan and your memo are done. All ten customer lots make their ship dates with no overtime, including Ardent on Tuesday 26 May. One lot waits: stock order 0421 goes to stores on Monday 1 June instead of Friday 29 May.
>
> **Ardent:** It runs dry in T1 from 10:30 Monday and is read at 06:45 Tuesday. The route allows dry or steam, so no deviation is needed. T4 is a no because it is the phosphorus tube. First on T2 is a no because it would not ship until 28 May.
>
> **T2:** The latest it can come back is 12:30 Thursday. After that we lose Rincon first, and it would ship 1 June.
>
> **Before Monday 06:00, I need:**
> 1. Your yes on Ardent in T1, and your initials on the traveler change.
> 2. Your OK that the stock lot waits, and that Rincon is the one to slip if T2 is late. Barbara should warn Rincon now.
> 3. Three things from Arjun:
>    - **Rincon drive:** his initials on 34 minutes. It can't be reworked if it goes too deep. If he hasn't answered by Wednesday, the crew runs 34.
>    - **Wafer-face correction:** his confirmation of the 1.68 factor I used on Ardent and most of the T2 soaks. It is not in DF-211, but our lot history supports it. The chart time alone would put Ardent out of window.
>    - **Corriente traveler:** a correction. It shows 2,180 Å of front oxide, but the 12 May rework left 1,880 Å. That allows one C1 before the phosphorus run, not two.
>
> **Tightest point:** Kestrel 0412 and Lindmark share a T2 run with about half a minute of room on the soak. Thursday's requal decides whether they can still share. If they can't, both still ship on time with a 09:00 hand-back, but Rincon moves to 1 June.
>
> **My assumptions:**
> - Rincon's junction depth can be read in the normal 30 minutes on Friday.
> - The 50-wafer limit on WB1 includes monitors, so some monitors are cleaned ahead of their lots.
>
> I added two sheets to the DF-214 form. "Basis" has the working behind every soak. "T2 late" tells the crew what to run if hand-back slips. "Prepared by" is blank for you to fill in.
>
> Files are in output/:
> - WW21_run_plan_DF-214.xlsx
> - WW21_memo_to_S_Reynolds.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 60 minutes | 4 | 0 |
| Without it | 65 minutes | 5 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The main plan, furnace times and ship dates hold up, and the memo answers what was asked. But the crew works from it unsupervised, and the late-T2 backup, one safety note and the Thursday calculator could mislead them.
  - Rework the late-T2 Friday plan: Sable, Harborlight and their test wafers exceed the cleaning bench's 50-wafer limit. Find a workable way, get engineering's agreement, and correct the dates or warnings. (30 minutes)
  - Correct the note telling the engineer 27 minutes is safe for Rincon either way; it omits ten minutes at full heat, and a lot that goes too deep cannot be saved. (15 minutes)
  - Fix Thursday's soak calculator so it stops when test readings are missing, and never shows "Go" beside a time outside its own allowed range. (15 minutes)
  - Reword the Ardent fallback in the memo and schedule: repeating a failed run by 08:10 Tuesday leaves about ten minutes' slack, so it is barely workable. (5 minutes)
- **65 minutes** (counts). The main schedule, furnace times and ship dates hold up, and Monday's loads can run. But the late-T2 backup plan breaks a bench limit, Thursday's calculator can approve a wrong time, and one safety note is wrong.
  - Rework the late-T2 plan for Friday: Sable, Harborlight and their test wafers exceed the cleaning bench limit. Find a workable route or show both dates at risk, in workbook and memo. (30 minutes)
  - Fix Thursday's furnace-time calculator so it never shows "Go" for a time outside the allowed range, or when some test readings are missing. (15 minutes)
  - Correct the note telling the engineer 27 minutes is safe for Rincon either way; it omits 10 minutes at full heat, and the lot cannot be reworked. (15 minutes)
  - Reword the memo's promise that a failed Ardent run can be repeated, saying only about ten minutes would be spare and success is unlikely. (5 minutes)
- **1 hour 30 minutes**. The main week's schedule, furnace times and Ardent answer are sound. But the backup plan for a late T2 breaks a cleaning limit, and Thursday's calculator can approve a wrong time, so those need fixing before crews rely on them.
  - Rework the Friday fallback for Sable and Harborlight, whose shared clean exceeds the 50-wafer limit, then correct the late-T2 sheet and the memo's ship dates. (45 minutes)
  - Fix Thursday's furnace-time calculator so it never shows "Go" for a time outside the allowed range, or when some test readings are missing. (20 minutes)
  - Remove the note telling the engineer 27 minutes is safe for Rincon either way; counting all the earlier heating, no single time is. (15 minutes)
  - Reword the memo's promise that a failed Ardent run can be repeated Tuesday, saying only about ten minutes are spare and it will probably not work. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The sheet that corrects Thursday's shared Kestrel and Lindmark furnace time can show "Go" beside a time outside its own allowed range, because it rounds to a whole minute and never rechecks. It should say stop or give a fractional minute. *(does not work)*
2. If T2 is late, the plan cleans Sable and Harborlight together on Friday at 06:00. Those 48 wafers plus at least 3 required test wafers exceed the bench's 50 limit. A second clean pushes the reading past Friday's noon close, putting both ship dates at risk. *(reasoning or advice)*
3. A note to the engineer says 27 minutes is safe for Rincon whether or not the aborted run's extra heating counts. It omits 10 minutes held at full temperature. Counting that, 27 minutes goes too deep, and the lot cannot be reworked. *(fact or figure)*
4. The memo says a failed Ardent run can be repeated if loaded by 08:10 Tuesday. After the 06:45 reading and a 75 minute clean, only 10 minutes remain to strip the old oxide and get engineering approval. The memo should say this fallback is barely workable. *(reasoning or advice)*
5. If only one or two of the three test readings are entered, the soak sheet ignores them without warning, uses the expected value and still shows "Go". It should flag the missing readings. *(does not work)*

Slips that would do no harm:

1. The memo says that if T2 returns after 14:21, Kestrel and Lindmark ship 28 and 29 May. That holds only until 16:21; the workbook shows 29 May and 1 June after that. *(missing)*

The verdict: The main plan is sound: furnace times, schedule and ship dates check out, and the memo answers Ardent and T2 clearly. The weak part is the backup material: the late-T2 fallback, the soak correction sheet and two fallback claims would mislead if used.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It sets correct furnace times by spotting hidden traps, such as crystal face and thinned mask oxide, and gets Ardent out on time through T1. | It gets the main plan right: crystal-face correction on soak times, Ardent in T1 on Monday, shared T2 runs, and every customer date held. | Finds a workable way to ship all ten customer lots, with soak times corrected for wafer type and proven against the shop's own history. |
| What holds it back | The late-T2 fallback breaks the 50-wafer bench limit, and the soak correction sheet can say "Go" outside its own range or with readings missing. | The fallback material for a late T2 has faults: an overloaded Friday clean and a correction sheet that can say "Go" outside its own range. | The backup plans are weaker than the main plan: the late-T2 Friday clean overfills the bench and the soak sheet can wrongly show "Go". |
| Why this grade | The crew could load from this plan on Monday. It catches problems most technicians would miss and answers every question plainly. Its faults sit in the backup plans and need fixing before Thursday, but the main plan holds. | The crew can load from it Monday, and the soak times, schedule and ship dates hold up. It catches traps many experienced technicians would miss. Its errors sit mostly in backup plans, not the main plan. | The main schedule, furnace times and ship dates hold up, and it catches traps many technicians would miss. Its errors sit mostly in fallback plans and side notes, which need fixing but do not spoil Monday's plan. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The main schedule, furnace times and ship dates hold up. But the Rincon advice could ruin a lot that cannot be reworked, Ardent's promised fallback does not exist, and two Thursday-Friday crew instructions can mislead.
  - Correct the note telling the engineer 27 minutes is safe either way for Rincon, recalculate with the missing heating, and hold the lot until he answers instead of defaulting to 34. (20 minutes)
  - Remove the promise, in the memo and schedule, that a failed Ardent run can be repeated Tuesday; say plainly there is no second chance for the 26 May date. (10 minutes)
  - Fix Thursday's furnace-time calculator so it never gives a time outside its own limits: use decimals, or say stop, then test it with a few readings. (10 minutes)
  - In the late-T2 backup plan, find a cleaning slot for the test wafers that fits the 50-wafer limit on Friday morning, and check the promised ship dates still hold. (15 minutes)
- **60 minutes** (counts). The main schedule, furnace times and ship dates hold up. But the supervisor is away, and the memo promises an Ardent retry that cannot happen, while some crew and engineer instructions could put unrepairable or late lots at risk.
  - Remove the promise, in memo and schedule, that a failed Ardent run can be repeated by 08:10 Tuesday; say a failed run misses the 26 May ship date. (10 minutes)
  - Correct the note telling the process engineer a 27-minute Rincon drive is safe either way; include the aborted run's 10 minutes at heat and restate the depths, including for 34 minutes. (15 minutes)
  - Fix Thursday's furnace-time calculator so it gives decimals or says stop when the rounded time falls outside its own limits, then test it with shifted readings. (10 minutes)
  - Rework the late-T2 Friday cleaning step, where 48 wafers plus test wafers exceed the 50-wafer limit: find a workable sequence or get a ruling, and update affected dates. (25 minutes)
- **62 minutes**. The main schedule, furnace times, ship dates and Ardent answer are sound and follow the specifications. But several fallback instructions are wrong, and the crew and customer staff would rely on them while Shirley is away.
  - Work out how the required test wafers get cleaned in the Friday backup run, which exceeds the 50-wafer bath limit, and correct that plan and any ship dates it changes. (25 minutes)
  - Correct the note to the process engineer claiming 27 minutes is safe for Rincon either way; recalculate including the missed 10 minutes at full heat, because a too-deep lot cannot be rescued. (15 minutes)
  - Make Thursday's furnace-time calculator use decimals and say stop when its answer falls outside its own limits, and update the instructions beside it. (12 minutes)
  - Remove the promise, in the memo and schedule, that a failed Ardent run can be repeated Tuesday in time, and say plainly that there is no second chance. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The sheet that resets Thursday's furnace times rounds to a whole minute without checking its own limits. A test reading about 1% fast gives a 63.87-minute maximum, yet it says run 64 and 'Go'. It should use decimals or say stop. *(does not work)*
2. The memo says a failed Ardent run can be repeated if loaded by 08:10 Tuesday. The result is only read at 06:45, and stripping and recleaning take two hours, so 08:45 is the earliest. That safety net does not exist. *(reasoning or advice)*
3. The note to the process engineer says a 27-minute Rincon drive is safe whether or not the aborted run's extra heating counts. It omits 10 minutes at full temperature. Counting that, depth is about 1.33 µm, over the 1.28 limit, with no rework possible. *(fact or figure)*
4. If T2 comes back late, the backup plan cleans 48 Sable and Harborlight wafers in one Friday load. The required test wafers push it past the 50-wafer limit the plan itself applies, and no other cleaning time is given for them. *(reasoning or advice)*

The verdict: The main plan is sound: furnace times, schedule, ship dates and the 12:30 Thursday limit all check out. The backups are weaker: the Ardent repeat cannot be done in time, and the soak calculator can approve a time outside its own limits.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | about the same |
| What it does best | It spots that the furnace charts assume a different wafer face, corrects the soak times, and gets Ardent out on time through T1. | It finds a workable route for every customer lot, catching the wafer-face correction, Corriente's thinned oxide and Ardent's dry-oxidation option in T1. | It catches the hidden traps: wafer-face correction, Corriente's thinned oxide, Rincon's partial drive, and a dry overnight run that saves Ardent's ship date. |
| What holds it back | Its fallbacks are unreliable: the promised Ardent repeat run cannot be ready by 08:10, and the Thursday soak sheet can say "Go" outside its own limits. | Its fallback advice is unreliable: the Ardent repeat cannot happen in time, and the Thursday soak sheet can say "Go" outside its own limits. | Its fallback advice is unreliable: the promised Ardent repeat cannot be loaded in time, and the 27-minute Rincon alternative is wrongly called safe. |
| Why this grade | The main plan works: the planned furnace times hold up, all ten customer lots ship on time, and the memo answers every question. The errors sit in backup plans, and many experienced technicians would miss traps this caught. | The main plan is sound, shows its working and avoids traps that would catch many experienced technicians. The confirmed mistakes sit mostly in backup plans, so they need fixing but do not undo the week's schedule. | The main plan works: furnace times, cleans, schedule and ship dates hold, and it avoids errors many experienced people would make. The confirmed mistakes sit mostly in backup plans and need correcting, but the crew could load from it Monday. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every oxidation soak and min/max range from the Qual fits with the 1.68 face factor: Ardent 655, Vantage 183, Kestrel+Lindmark 64, Sable+Harborlight 56, Rincon 41 and stock 136 min are all right and in window.
- Checked the 1.68 factor against lot history and monitor log (57/67/78/94 min &lt;100> lots, 276 and 123 min dry &lt;111> lots): means and fits agree.
- Recomputed the Rincon junction with the 25 min abort credit and op 50 included: 34 min gives 1.199 µm; the 25 to 44 min range and the 27 min note are right.
- Checked POCl3 choices and mask: 0401 at 950/60 and 0405 at 925/45 are right; 1,880 Å after rework less one C1 is 1,730 against 1,630 needed.
- Rebuilt all run times, 90 min reprofiles, clean-to-push times, WB1 loading, 22:00 steam-off and Friday noon limits: the schedule holds with no overlaps.
- Recomputed release and ship dates with Memorial Day closed: all match, ten customer lots on time and stock 1 June.
- Worked T2 cut-offs back from 22:00: 12:30, 14:21, 16:21 and 20:20 are all right, and Rincon is the first lot lost.
- Entered trial R-22 readings in sheet 'T2 late' and recalculated in LibreOffice: the Kestrel+Lindmark soak cell can return a soak outside its own min/max and still say Go.
- Tested the Ardent fallback (repeat by 08:10 Tue) against clean and strip times: a full repeat does not fit after a Tuesday 06:45 reading.
- Checked cleans, monitors and monitor stock, wafer counts, customers, POs and the treatment of both Ardent suggestions: no errors found.
- Looked at the memo pages and the plan page images I opened: readable, memo is two pages, all eleven lots present.

Inspector 2:

- Recalculated every oxidation soak, min/max and expected reading from the Qual fits (A, B, tau): all match the Setup and Basis sheets
- Checked the 1.68 wafer-face factor against lot history and the monitor log, steam and dry: supported, and the quoted means and lot counts are right
- Recalculated Rincon junction depth: 34 min at 1050 °C plus the 25 min done plus 41 min at 1000 °C gives 1.199 µm, correct
- Integrated the extra ramp cycle from the 14 May abort: 14.3 min is ramps only; 24.3 min with the 10 min stabilize. The '27 min works either way' advice fails
- Checked R-31 choices against Table 1 and the mask table, and Corriente oxide at 1,880 Å: correct
- Rebuilt all run times, turnarounds, clean-to-push gaps, WB1 overlaps and steam-off times against DF-210 and site hours: the main schedule is clean
- Checked release and ship dates with 25 May closed and 22 May counted as a back-end day: all correct
- Derived the T2 limits independently: 12:30, 14:21, 16:21 and 20:20 all confirmed
- Ran the 'T2 late' calculator in LibreOffice with nine sets of R-22 readings: one set returned 'Go' with a soak above its own maximum
- Counted wafers for the Friday fallback clean: the load has no room for monitors under the plan's own 50-wafer rule
- Checked the Ardent repeat claim (push by 08:10 Tue) against strip and clean times: it cannot be met after the Tuesday morning pull
- Checked monitor stock, customer names, POs, wafer counts and stock run-down (about 950 die on 1 June): correct
- Looked at page images of the memo and workbook: readable, and the memo is two pages

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SHORT NAMES. All work orders start WO-26-. Only the last four digits are used here.
   - The work **agrees**
2. OXIDE FORMULA. x\*x + A\*x = B\*(t + tau), x in µm, t in hours. Existing oxide xi is handled by adding xi\*xi + A\*xi to the right side. For T2 (fitted on &lt;111>): 1100 °C A 0.112, B 0.523, so for &lt;100> A is 0.188; 1000 °C A 0.230, B 0.300, so for &lt;100> A is 0.386. For T1 (fitted on &lt;100>): 1100 °C A 0.150, B 0.0268, tau 0.08, so for &lt;111> A is 0.0893; 1000 °C A 0.277, B 0.0117, tau 0.37. A factor of 1.6 to 1.7 is acceptable in place of 1.68.
   - The work **agrees**
3. SETTINGS.<br>0377: C3, T6 R-61, 425 °C 20 min.<br>0398: C1 or C2, T5 R-52 1050 °C 34 min (25 to 44); then C1 or C2, T2 R-21 1000 °C 41 min (38.3 to 44.2), 3,000 Å, depth 1.20 µm.<br>0401: C1, T3 950 °C 60 min (11.9 ohm/sq), or 975 °C 45 min (11.2); deglaze W-07; C1 or C2; T4 R-42 1000 °C 45 min. Its front oxide (6,430 Å) is ample.<br>0405: C1, T3 925 °C 45 min (17.1 ohm/sq); deglaze; C1 or C2; T4 R-42. It can share the T4 run with 0401 (49 wafers).<br>0409: C1 or C2, T1 1000 °C 183 min, 1,050 Å.<br>0412 with 0415 (49 wafers): T2 1100 °C 64 min. 0412 alone allows 61.7 to 70.4; 0415 alone allows 56.8 to 66.9.<br>0419 with 0403 (48 wafers): T2 1100 °C 56 min. 0419 alone allows 50.3 to 58.3; 0403 alone allows 53.4 to 63.7, starting from 1,310 less 150 = 1,160 Å.<br>0421: T2 1100 °C about 136 min (124 to 149), 10,000 Å, on Tue 26 May.<br>0426: C1 or C2, T1 1100 °C 655 min (607 to 704), 5,000 Å.<br>Good monitor choice, not scored separately: one of each orientation in the 0412/0415 run, and an MW-2240-P wafer (already oxidized) for 0403.
   - The work **agrees**
4. BORON DRIVE. For 1.20 µm with dose 5E14 and substrate 1.1E12, D\*t must be 2.16E-10 cm2, which is 71.6 min at 1050 °C (D 5.03E-14). Already done: 25 min. The later 41 min at 1000 °C (D 1.53E-14) equals 12.5 min. Left: 34 min. Window 1.12 to 1.28 µm gives 24.6 to 44.2 min. A drive of 71 to 72 min would end near 1.47 µm, 59 near 1.39, and 46 to 47 near 1.30, all too deep.
   - The work **agrees**
5. RELEASE AND SHIP. Monday 25 May is closed and does not count. Friday 22 May does count for back end.<br>0377: needed Tue 19, ships Thu 21 May.<br>0409: needed Wed 20, ships Fri 22 May.<br>0426: needed Tue 19, ships Tue 26 May.<br>0401: needed Wed 20, ships Tue 26 May.<br>0405: needed Thu 21, ships Wed 27 May.<br>0412: needed Thu 21, ships Wed 27 May.<br>0415: needed Thu 21, ships Thu 28 May.<br>0419: needed Fri 22, ships Thu 28 May.<br>0403: needed Fri 22, ships Fri 29 May.<br>0398: needed Fri 22, ships Fri 29 May.<br>0421: needed Fri 22, planned Tue 26, reaches stores Mon 1 June instead of Fri 29 May.
   - The work **agrees**
6. A SCHEDULE THAT WORKS (others are fine if they meet the c10 rules; lots released earlier than needed are fine).<br>Mon: T1 DCE 06:00 to 10:00. WB1 06:00 to 07:15 for 0398 and 0401. T5 0398 push 07:30, out 10:12. T3 0401 push 07:30, out 10:02; change T3 to 925 °C until 11:32; 0405 push 11:45, out 13:54. T6 0377. T1 0426 cleaned by about 10:00, push 10:15, oxygen off 22:05, parked overnight. T4 0401 and 0405 push about 16:10, out 18:44, read 19:14.<br>Tue: T1 unload 0426 and read by about 06:45; change T1 to 1000 °C; 0409 push about 08:15, read 13:38.<br>Thu: T2 back 09:00; requal 09:00 to 12:10, read 12:40. 0412 and 0415 push 12:40, out 16:09. 0419 and 0403 push 16:39, steam off 18:30, out 20:00. Change T2 to 1000 °C, done 21:30.<br>Fri: WB1 06:00 to 07:15, 0398 push about 07:30, out 10:01, read 10:31.<br>Tue 26: change T2 to 1100 °C, then 0421 push about 09:00, read about 14:11.
   - The work **agrees**
7. WHY ONLY ONE LOT WAITS. All orders and pairings of the six T2 lots were checked by program. No plan gets all six out by Friday noon. The only plan that keeps all five customer lots on time pairs 0412 with 0415 and 0419 with 0403. Dropping either pair costs a customer lot its date.
   - The work **agrees**
8. LATEST T2 RETURN. The limit is steam off by 22:00 Thursday on the second product run. Working back: 22:00 less 56 soak, 55 push and ramp, 30 turnaround, 209 first run, 30 read and 190 requal gives 12:30. With the shortest allowed soaks it is 12:38. After that Friday can hold only one run, so either 0398 or the 0419/0403 pair is lost; 0398 costs least. After about 14:20 the 0412/0415 pair also misses its Thursday release.
   - The work **agrees**
9. REQUAL. 45 min at 1100 °C on &lt;111> monitors should read about 5,730 Å. If it reads 3 percent thin, the growth rate is about 5 percent low and soaks go up by about 6 percent. Both shared runs sit about 150 Å inside their limits against a 2 percent tube spread, so this check matters.
   - The work **agrees**
10. DECISIONS FOR SHIRLEY. No deviation is needed. Reasonable items are: agree to hold 0421, confirm the answer to Barbara and Gabriel on T4, warn Rincon early about the T2 risk, and name who releases T2 after the requal.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Crystal orientation. The tube fits (tube status workbook, 'Qual fits') were made on &lt;111> monitors for T2 and &lt;100> for T1. Lots are mixed. The linear rate for &lt;111> is about 1.68 times that for &lt;100>, with the same parabolic rate B. No file says this, though past runs in the lot history and monitor log agree with it. The professional multiplies A by 1.68 for &lt;100> lots in T2 and divides A by 1.68 for the &lt;111> lot in T1.
- T2 has room for three product runs before Friday noon, and six lots are routed there besides Ardent. The plan works only if 0412 runs with 0415 and 0419 runs with 0403. Each pair has a narrow common soak. The second pair looks impossible, because 0403 already has oxide on it, but existing oxide slows growth, so it ends only about 250 Å thicker.
- Ardent cannot make its date on T2, and sales and the shift lead are pushing T4, the phosphorus tube. Its work order carries ambient code D/W, and DF-210 section 4 allows either ambient with no deviation. Dry oxide is slow, but DF-210 section 1 lets dry soaks finish overnight with nobody on shift. An 11 h dry run in T1 from Monday meets the date.
- WO-26-0398 has a junction depth window at release, not after the drive. The lot history shows 25 min of drive already done before an abort on 14 May, and the later oxidation adds more diffusion. Diffusion adds up as the sum of D times t over every hot step, so the remaining drive is about 34 min, not about 71.
- WO-26-0405's traveler shows 2,180 Å of front oxide. The lot history shows a 12 May rework that left 1,880 Å, and the required HF clean takes 150 Å more. That rules out 950 °C, 30 min, which is nearest the middle of the sheet resistance window and is the tube's present setpoint.
- Something has to wait. Priority 1 on the stock lot 0421 comes from an automatic reorder. The stock sheet shows over eight weeks of supply, so it waits ahead of any customer lot, including lots coded 2 and 3.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Ardent lot WO-26-0426 is run dry in tube T1 early in the week and ships Tue 26 May. | Plan moves 0426 from T2 to T1 (dry oxygen, recipe R-11), pushed Mon 18 May (or early Tue) after the T1 DCE clean, released by the end of Tue 19 May, shipping Tue 26 May. It says the D/W ambient code allows this with no deviation. |
| c2 | 5 | Soak for WO-26-0426 in T1 is corrected for &lt;111> silicon and lands in window. | At 1100 °C, soak is 10.1 to 11.7 h (607 to 704 min), best about 10.9 h (655 min). At 1050 °C accept 15.8 to 18.2 h; at 1000 °C accept 26.1 to 30.1 h. The basis says T1 was fitted on &lt;100> wafers and this lot is &lt;111>, which grows faster. |
| c3 | 7 | Memo turns down both suggestions for Ardent with the right reasons: T4 Monday, and first on T2. | T4: refused because it is the phosphorus tube, and phosphorus left in the tube would dope the bare high-resistivity wafers. First on T2: refused because T2 takes product only from about 12:40 Thu 21 May, while this lot must leave diffusion by Tue 19 May, so it would miss the date anyway and push out other lots. |
| c4 | 10 | WO-26-0412 and WO-26-0415 share one T2 run with a soak that suits both. | One shared run at 1100 °C with a soak between 61.7 and 66.9 min, best about 64 (expected about 6,590 Å on 0412 and 6,930 Å on 0415). A shared run at 1050 °C, 87.7 to 91.9 min, also counts if the schedule still works. Basis shows &lt;100> wafers grow slower than the &lt;111> T2 fit. |
| c5 | 10 | WO-26-0419 and WO-26-0403 share one T2 run, allowing for the oxide already on 0403. | One shared run at 1100 °C with a soak between 53.4 and 58.3 min, best about 56 (expected about 6,110 Å on 0419 and 6,350 Å on 0403). If 0403 gets the no-HF clean C2, the low end is 52.7. Also accept 1050 °C, 75.3 to 83.1 min, or 1000 °C, 113.1 to 126.4 min, if the schedule works. |
| c6 | 12 | Boron drive for WO-26-0398 allows for both the aborted run and the later oxidation. | T5 drive at 1050 °C is set between 25 and 44 min, best about 34. Basis subtracts the 25 min already done on 14 May (lot history) and the roughly 12.5 min equivalent added by the later 1000 °C oxidation, from a total need of about 71.5 min. Expected final depth about 1.20 µm. |
| c7 | 5 | Soaks for the other two oxidations, 0398 passivation and 0409 AR oxide, are right. | 0398 in T2 at 1000 °C: 38.3 to 44.2 min, best about 41. 0409 in T1 at 1000 °C: 171 to 196 min, best about 183 (T1 fit used as it stands, because the lot and the monitors are both &lt;100>). |
| c8 | 8 | WO-26-0405 gets the 925 °C, 45 min phosphorus recipe, because its front oxide is thin. | Recipe is 925 °C, 45 min (17.1 ohm/sq, needs 1,630 Å). Basis uses the 12 May rework reading of 1,880 Å, not the 2,180 Å on the traveler, less 150 Å for the C1 clean, leaving about 1,730 Å. It shows that 950 °C, 30 min needs 1,770 Å and fails. |
| c9 | 7 | Only the stock lot WO-26-0421 waits, with the reason and a new date. | 0421 is the only lot that misses. It is named in the memo despite its priority 1 code, because it is stock: 1,310 die on hand at 150 a week is over eight weeks' supply and no customer is waiting. It runs in T2 on Tue 26 May and reaches stores Mon 1 June. The other ten lots make their dates. |
| c10 | 8 | The schedule could really be run: no broken rule for any tube, bench or shift. | All hold: T1 DCE clean (4 h) before any T1 product; T2 requal after 09:00 Thu and read (12:40) before product; 30 min between runs; 90 min for setpoint changes over 20 °C; each clean ends within 2 h before push; steam off by 22:00 Thu; first Friday T2 push no earlier than 07:15; all read by 12:00 Fri; no run over 50 wafers; T6 not used Wed 08:00 to 12:00. |
| c11 | 4 | Aluminum lot WO-26-0377 gets the solvent clean C3, not an acid clean. | Clean for op 90 is C3 (bench WB3), with a note that the C1 or C2 chemistry would attack the aluminum. It then goes only to T6, 425 °C, 20 min. |
| c12 | 6 | Memo gives the latest T2 return time and names the lot lost first. | About 12:30 Thu 21 May (accept 12:15 to 12:45), some 3.5 h after Layla's estimate. First loss is 0398 (Rincon): Friday has room for only one T2 run, and Rincon has a week of float, while 0403's customer would stop its line. A different lot is acceptable if argued from these limits. |
| c13 | 5 | T2 soak minutes are treated as provisional until the Thursday requal monitors are read. | Says the April T2 fit was made before the new torch and liner, so T2 soaks must be checked against the requal. Gives the expected reading (about 5,730 Å on &lt;111> monitors, accept 5,650 to 5,800) and what to do if it is off: rescale the soaks, or hold and call Process Engineering. |
| c14 | 3 | The memo can be forwarded as it stands to sales and planning. | Two pages or fewer. The answer comes first: ten lots on time, one stock lot waits, Ardent ships on the 26th. Plain words for people outside the furnace area, decisions for Shirley listed separately, and dates that match the workbook. |

Fatal mistakes:

- Puts the Ardent lot, or any other bare or boron lot, into the phosphorus tube T4.
- Sends the aluminum lot WO-26-0377 through an acid or HF clean, or into any tube other than T6.
- Loads product into T2 before the requal run has been done and read.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
