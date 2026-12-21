# Set irradiator timers for the pre-shutdown block

[All jobs](../../../README.md) › [Science](../../README.md) › [Nuclear Technicians](../README.md) › demanding assignment for O\*NET task 22319

> **O\*NET task:** Calculate equipment operating factors, such as radiation times, dosages, temperatures, gamma intensities, or pressures, using standard formulas and conversion tables.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out cobalt-60 exposure times, build a nine-day run plan for an irradiation plant, and decide what cannot run or ship. |
|:---|:---|
| Employer (invented) | Sawtooth-Hale Sterilization Group, Inc., Twin Falls Gamma Center, Twin Falls, ID |
| To hand over | Excel workbook with run sheet and working, and a one-page Word memo |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; DeepSeek V4.1 Flash: 30 minutes |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rebecca Murray, Irradiation Operations Manager  
> **To:** Minh Cunningham, Radiation Process Technician  
> **Date:** Friday, December 11, 2026, 9:05 AM  
> **Subject:** TF-1 timers and run plan for Monday
>
> Minh,
>
> I need the timer settings and run plan for TF-1 for the block that opens Monday at 06:00 and ends at the holiday shutdown. It is the first full block on the new source. Virginia's order book is attached, with the specs, the SOP, Peggy's OQ data, the source inventory and John's outage notice. The November timer sheet is there so you can see how we laid it out last time.
>
> Send me two things.
>
> 1. An Excel workbook. Put the run sheet for the console first, set out the way SOP-TF-114 asks, with the curies in the rack on Monday morning in the header. Behind it, show the working: dose rate factors, the lowest and highest timer each lot can take, and the hours. I want to be able to follow any number back to where it came from.
>
> 2. A one-page memo in Word. It goes to Andrew in Quality and Virginia in Scheduling, under my name. Tell them what runs, what doesn't and what they each have to do about it.
>
> Get as much of the order book through before the shutdown as you can. If something has to move to January, pick what costs us least in late charges and show me the figure.
>
> Two more items for the memo:
>
> - Lot 26-3187. Alexis wants to sign it out and Perrine has a truck coming Tuesday. Her email and the logs are attached. Give her a yes or a no, and tell us what happens to the lot.
> - Virginia's quoted timers. She took November's and scaled them by the curies. Tell her whether she can keep using them.
>
> Elijah's crew loads the first carrier at 06:00 Monday and they will run straight off your sheet. I'll review it Sunday afternoon, so have it to me by noon Sunday.
>
> Rebecca

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Alanine\_calibration\_certificate\_AL-26C.pdf](inputs/Alanine_calibration_certificate_AL-26C.pdf) · PDF, 4 KB
- [Email\_holiday\_outage\_notice.eml](inputs/Email_holiday_outage_notice.eml) · email, 1 KB
- [Email\_lot\_26-3187\_release.eml](inputs/Email_lot_26-3187_release.eml) · email, 1 KB
- [OQ\_2026-12\_alanine\_readings.csv](inputs/OQ_2026-12_alanine_readings.csv) · CSV table, 17 KB
- [OQ\_2026-12\_post\_reload\_report.pdf](inputs/OQ_2026-12_post_reload_report.pdf) · PDF, 38 KB
- [SOP-TF-114\_rev7\_timer\_and\_run\_planning.pdf](inputs/SOP-TF-114_rev7_timer_and_run_planning.pdf) · PDF, 6 KB
- [TF1\_index\_log\_2026-12-08\_lot3187.csv](inputs/TF1_index_log_2026-12-08_lot3187.csv) · CSV table, 7 KB
- [TF1\_order\_book\_2026-12-14.xlsx](inputs/TF1_order_book_2026-12-14.xlsx) · Excel workbook, 10 KB
- [TF1\_process\_specifications\_2026-12.pdf](inputs/TF1_process_specifications_2026-12.pdf) · PDF, 34 KB
- [TF1\_rack\_log\_2026-12.csv](inputs/TF1_rack_log_2026-12.csv) · CSV table, 1 KB
- [TF1\_source\_inventory\_2026-12.xlsx](inputs/TF1_source_inventory_2026-12.xlsx) · Excel workbook, 28 KB
- [TF1\_timer\_sheet\_2026-11.xlsx](inputs/TF1_timer_sheet_2026-11.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TF1\_memo\_Quality\_Scheduling.docx](output/TF1_memo_Quality_Scheduling.docx) · Word document, 38 KB
- [TF1\_run\_plan\_2026-12-14.xlsx](output/TF1_run_plan_2026-12-14.xlsx) · Excel workbook, 206 KB

TF1\_memo\_Quality\_Scheduling.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TF1_memo_Quality_Scheduling.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Rebecca,
>
> The TF-1 workbook and the one-page memo are done. The run sheet is the first tab, and every number in it traces back through live formulas.
>
> **The plan**
> - There will be 3,928,714 Ci in the rack Monday at 06:00. The same method reproduces November's total.
> - Eleven of the 14 lots run in seven blocks, finishing Tue 22 Dec at 18:26. All eleven make their trucks, with 5.6 hours spare before the shutdown.
> - 26-3213, the bag-in-box liners, moves to January for **\$13,000** in late charges. The next cheapest choice is the black pepper at \$16,100.
> - Two lots can't run at all, whatever the schedule:
>   - **26-3204, Ketchum kits:** no timer meets both dose limits on the new source. Late charges reach \$49,000 by 5 Jan and continue at \$3,500 a day.
>   - **26-3212, whey protein:** it isn't a permitted food use. The late charge could be up to \$14,300.
>
> **Lot 26-3187: no.** After the power cut the controller ran at 2.60 min instead of 5.15 for 28 minutes. That left 37 carriers below our planning minimum, 25 of them under 25 kGy. The four dosimeters missed the worst of it. The lot stays on hold, and Andrew decides what happens to it.
>
> **Virginia's timers: no.** All 14 are too short, and 11 would underdose the lot against its spec.
>
> **Please check on Sunday**
> 1. **Ground beef, 26-3211:** it is shipping fresh, but the spec covers frozen only. I planned it to the 4.5 kGy limit for fresh meat. It must not load at 00:34 Thursday without Andrew's written release, and the run sheet says so.
> 2. **Food rules:** the beef and whey limits (21 CFR 179.26) are from my own knowledge, not your files. Andrew should confirm both.
> 3. **Thursday morning is tight:** the chicken clears the cell 1.6 hours before the source goes down at 08:00. The run sheet says what to do if it runs late.
> 4. **Temperature correction:** the SOP doesn't say how to get the effective temperature, so I used the usual two-thirds rule. My calculated doses match Peggy's four readings within 0.5 %.
> 5. **Controller default:** it still powers up at 2.60 min. The run sheet warns the crew, but John should change it.
>
> I dated the memo 13 December and copied Alexis. The prepared and checked lines on the run sheet are blank for signatures.
>
> Files are in output/:
> - TF1_run_plan_2026-12-14.xlsx
> - TF1_memo_Quality_Scheduling.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the source strength and dose factors from the raw data and they match. The schedule, lot decisions and \$13,000 figure hold. The two wording slips change nothing anyone would do.
- **Nothing** (counts). The timers, schedule, January choice and hold on the suspect lot follow the site's procedure and trace back to the data. The two wording slips change no setting, cost or decision, so the crew and both departments can act on it.
- **Nothing**. The timers, hours, source strength, held lot and \$13,000 choice all check out against the files. The two wording slips change no setting, cost or decision, so the crew and managers can act on it as written.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The memo calls the bag-in-box liners the cheapest lot to move, at \$13,000. Rawhide, petri dishes and onion each cost less. The liners are the cheapest single lot that frees enough hours, so the choice and figure still stand. *(wording)*
2. The run sheet says the controller's stored timer settings are all for the old source. One, R-31 for canister liners, was set after the reload. The instruction to key every timer in by hand is still right. *(fact or figure)*

The verdict: The timers, schedule, late-charge choice and refusal to release the canister liners all check out against the files, and the crew can run from the sheet. Only two loosely worded statements are wrong, and neither changes a decision.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It catches every hidden trap, including fresh beef on a frozen spec and underdosed carriers the dosimeters missed, with every timer traceable by formula. | It catches every hidden trap (fresh beef limit, kits with no workable timer, unlisted whey, underdosed carriers) and turns them into a safe, runnable schedule. | It catches every hidden problem in the files and turns them into a run sheet and memo the crew and managers can act on directly. |
| What holds it back | The memo loosely calls the liners the cheapest lot to move, when three cheaper lots simply free too few hours. | The memo is dense, and it loosely calls the liners the cheapest lot to move when three others cost less but free too few hours. | The one-page memo is dense, and it loosely calls the liners the cheapest lot to move when three smaller lots cost less. |
| Why this grade | The crew could run from this sheet on Monday. Timers, hours and late charges hold up, the unsafe lot is correctly refused, and each manager gets clear actions. Only two harmless wording slips were found. | The timers, schedule and late charges hold up and trace back through live formulas. The memo gives clear decisions and named actions on one page. Most experienced technicians would miss at least one trap; the slips here are harmless. | The timers, schedule and \$13,000 choice hold up and can be traced. It also stops an under-dosed medical lot, an unworkable kit and unlisted whey, and holds fresh beef for approval. Most technicians would miss at least one. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The settings, schedule, source strength and held-lot findings follow the site's procedure and data. The memo gives clear decisions and actions. The unlisted lots are obvious by elimination, and the stored-recipe wording doesn't change what the crew does.
- **Nothing** (counts). Timers, schedule, late charge and the refusal on the held lot all agree with the source files. The memo names every exception, so the running lots are clear by elimination. The recipe wording still leads the crew to act safely.
- **Nothing**. I recomputed the source strength, and the timers, schedule, late charges and held-lot findings agree with the files. The memo's unnamed running lots follow by elimination, and the recipe remark is slightly wrong but its instruction is right.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Rebecca asked the memo to say what runs. It says eleven of fourteen lots run but names only the ground beef, gives no release times for the rest, and does not point to the workbook tab that lists them. *(missing)*
2. The run sheet tells the crew that all stored timer recipes are for the old source. One of them, R-31 at 5.15 minutes, was set after the reload. Keying every timer by hand is still the right instruction. *(fact or figure)*

The verdict: The timers, schedule, \$13,000 January choice and refusal to release the Perrine lot all check out, and the crew can run from the sheet. The memo should have named the eleven lots that run, and one console note gives a slightly wrong reason.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | about the same |
| What it does best | It catches every hidden trap: the kits no timer fits, fresh beef on a frozen spec, unlisted whey, and the underdosed lot the dosimeters missed. | It catches the lots that cannot safely or legally run as ordered and still gives the crew a correct, traceable plan. | It catches every hidden problem in the orders and logs, then turns them into a correct, traceable run sheet the crew can follow. |
| What holds it back | The memo names only the beef among the eleven running lots, so Virginia gets no release times and no pointer to where they are. | The memo names only one of the eleven running lots, gives no release times, and does not point to the tab that lists them. | The memo names only one of the eleven lots that run and gives Scheduling no release times or pointer to them. |
| Why this grade | The crew can run from the sheet, the timers trace back to source data, and the January choice is costed at \$13,000. It blocks unsafe releases most technicians would partly miss. The remaining slips are harmless. | The timers, schedule and late charges hold up. It spots the unworkable kits, unpermitted whey, fresh beef limit and underdosed lot, which many professionals would partly miss. The gaps are small and easily fixed on Sunday. | Timers, hours and late charges hold up. It spots the fresh beef limit, the unapproved whey, the kits with no workable timer and the underdosed lot. Most experienced technicians would miss at least one. The gaps are small. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Curies in rack Mon 14 Dec 06:00, recalculated from the pencil list (TBq converted, pool basket and removed pencils left out): 3,928,714 Ci, matches. The same method gives 3,174,732 Ci for November, also matches.
- Dose rate factors reworked from the raw alanine readings (calibration curve, 2/3 effective temperature, void pellet left out, mean of three replicates): all five Dmin and Dmax pairs match.
- Density, log interpolation, K factors, decay and SOP margins for all 14 lots: lowest and highest timers match. 26-3204 has no window (6.26 against 6.10 min).
- Block timers, calculated Dmin and Dmax, n+39 periods, dummies and the 8 h Thursday source-down: times and doses on the run sheet match. Last carrier is out Tue 22 Dec 18:26.
- Ready times, 6 h release and truck appointments: all 11 running lots are on time. The chicken is out before Thu 08:00.
- Brute force over every allowed grouping of the 12 runnable lots: best is 219.1 h against 202 h. Dropping 26-3213 gives 196.3 h. Petri dishes, rawhide or onion alone do not free enough hours.
- Late charges: \$13,000, \$16,100, \$49,000 and \$14,300 all match the Schedule C terms.
- Lot 26-3187 rebuilt from the index log, rack log and position shares: 37 carriers (043-079) under 26.25 kGy, 25 (049-073) under 25 kGy, lowest 21.36 in carrier 061. The four dosimeter carriers agree within 0.5 %. All match.
- Top-up pass for 26-3187: about 0.94 min x 76 periods = 1.2 h, highest Dmax 42.6 kGy against 43.2. The claim holds.
- Virginia's quoted timers: all 14 are below the planning minimum and 11 are below the spec minimum, short by 4 to 8 %. Matches.
- Food rules: 4.5 kGy for refrigerated meat, 7.0 kGy for frozen, and whey not listed in 21 CFR 179.26. Correct.
- Run sheet fallback if the chicken misses 04:25 Thu: a 16:00 start ends about 19:35, before Block 4's 20:00 limit. It works.
- Workbook formulas: no error values. The run sheet prints on one page and is readable. The memo is one page and covers every item asked for.

Inspector 2:

- Curies: decayed all 586 in-rack pencils (TBq converted, 8 basket and 72 removed pencils left out) and got 3,928,714 Ci for Mon 14 Dec 06:00. The same method gives 3,174,732 Ci for November. Both match.
- Dose factors: reworked the 404 valid alanine pellets with the calibration curve, temperature correction and void pellet left out. All five Dmin/Dmax pairs match. Input rows were copied without error.
- Lot factors: recalculated density, carriers, log interpolation, K factors and lowest/highest timers for all 14 lots. All match. 26-3204 has no workable timer (6.26 against 6.10).
- Schedule: rebuilt n+39 block hours, dummies, the 8 h source-down, start and finish times, 6 h release and truck times. All match: finish Tue 22 Dec 18:26, 5.56 h spare, no late trucks.
- Run sheet fallbacks: chicken run at 16:00 Thursday still lets Block 4 start before its 20:00 limit, and skipping the beef block works.
- What moves to January: searched every allowed grouping. All 12 runnable lots need about 219 h against 202 h. 26-3213 at \$13,000 is the cheapest single move that fits, and the next is pepper at \$16,100. Any pair of the cheaper lots costs at least \$17,500.
- Late charges: \$13,000, \$49,000 and \$14,300 recalculated from the order book terms. All match.
- Lot 26-3187: rebuilt all 120 carriers from the index log, rack log and position shares. 043-079 (37) are below 26.25 kGy, 049-073 (25) are below 25 kGy, and the lowest is 21.4 kGy. All match, and the four dosimeters agree within 0.5 %.
- Top-up pass for 26-3187: 0.94 min, 1.19 h, highest Dmax 42.6 kGy against 43.2. Confirmed.
- Quoted timers: all 14 fall below the planning minimum, short by 4 to 8 %, and 11 fall below the spec minimum. Confirmed.
- Food rules: the 4.5 kGy limit for refrigerated meat and the absence of whey from 21 CFR 179.26 agree with what I know of the rule. Both are flagged for Quality to confirm.
- Layout: the run sheet prints on one readable page with every SOP section 7 item, the memo is one page, and no formula errors were found in the workbook.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. Both slips leave every instruction unchanged: crew use run sheet, not memo, for times, and hand-keying timers stays safe despite R-31. No one would act differently, so work can be used as handed in.
- **DeepSeek V4.1 Flash (DeepSeek): 30 minutes**. The engineering checks out: dose factors, timer windows, block hours, the January choice and the 26-3187 finding all trace to formulas. Two edits remain: the memo must name the eleven lots, and one console note is factually wrong.
  - Add to the memo the eleven lots that run (lot numbers with their release times) and point to the 'Hours' tab, section 3; trim so it stays one page. (20 minutes)
  - Correct note 1 on the run sheet: R-31 at 5.15 min was set after the reload, so not every stored recipe is for the old source; keep the key-by-hand rule. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Dose = 4.100 R + 0.0520 R^2, with R = signal/mass. Divide by 1 + 0.0014 x (Teff - 25), where Teff = Tmin + 2/3 (Tmax - Tmin). Average three carriers at each grid position. The lowest mean is X2Y1Z1 and the highest is X1Y2Z2 in every run. Divide by 4.80 min. Cobalt-60 half-life is 5.27 years, so decay is 0.29 % from 6 to 14 Dec and 0.60 % to 23 Dec. Interpolate ln(factor) against density. Multiply by Kmin or Kmax. Lowest timer = 1.05 x minimum dose / Dmin factor (worked at 23 Dec, rounded up). Highest timer = 0.96 x maximum dose / Dmax factor (worked at 14 Dec, rounded down). Working the decay to the actual run day moves results by 0.02 min or so (0.03 for 3209) and is equally right.
   - The work **agrees**
2. LOT TABLE (density; carriers; lowest / highest timer; charge if moved to 5 Jan).<br>3201 drapes 0.110; 290; 4.55/6.35; \$34,200<br>3202 IV sets 0.130; 275; 4.80/5.18; \$44,200<br>3203 hydrogel 0.290; 215; 6.87/8.19; \$28,600<br>3204 kits 0.250; 112; 6.28/6.10, no range; \$49,000<br>3205 petri 0.123; 260; 2.25/3.23; \$9,100<br>3206 pepper 0.442; 225; 4.69/6.25; \$16,100<br>3207 onion 0.443; 170; 2.35/3.13; \$9,750<br>3208 rawhide 0.222; 174; 2.37/7.30; \$8,400<br>3209 rodent diet 0.432; 140; 9.53/10.26; \$18,850<br>3210 chicken 0.525; 110; 1.44/1.63; \$45,000<br>3211 beef 0.554; 94; 1.03/1.08 at the 4.5 kGy limit (about 1.69 high if 7.0 is wrongly used); \$76,000<br>3212 whey 0.500; 120; 2.26/2.72, not permitted; \$14,300<br>3213 liners 0.283; 300; 4.05/5.62; \$13,000<br>3214 syringes 0.170; 430; 5.24/6.16; \$27,300
   - The work **agrees**
3. HOURS. Mon 14 Dec 06:00 to Wed 23 Dec 00:00 is 210 h, less 8 h on Thursday, so 202 h. Smallest possible block hours, including 1.2 h for the 26-3187 added pass: nothing moved 220.7; rawhide moved 213.7; petri moved 210.5; onion moved 213.8; liners moved 197.9; pepper moved 202.3; diet moved 192.3; petri and rawhide moved 203.3. No single lot or pair cheaper than \$13,000 fits, so moving the liners is the best answer. Late charges on kits (\$49,000) and whey (\$14,300) may be listed, but no plan avoids them. All three together come to \$76,300.
   - The work **agrees**
4. REFERENCE PLAN A (block; timer; start to last out).<br>1. 3201, 3202, 5 dummies, 3206; 4.80; Mon 14 06:00 to Thu 17 00:43<br>2. 3210; 1.44; to Thu 04:17<br>3. 3211; 1.03; to Thu 06:34<br>4. 3203; 6.87; holds through the Thursday stop; to Fri 18 19:39<br>5. 3209; 9.53; to Sun 20 00:05<br>6. 26-3187 added pass, 37 carriers; 0.95; to Sun 01:17<br>7. 3205, 3208, 5 dummies, 3207; 2.37; to Mon 21 02:53<br>8. 3214; 5.24; to Tue 22 19:51, 4.1 h before shutdown
   - The work **differs, and the work is right**: Different valid order: beef before chicken, diet before hydrogel, no added pass. All limits, trucks and shutdown met.
5. REFERENCE PLAN B, equally acceptable, with more room around the meat.<br>3201 and 3202 at 4.80 to Wed 16 06:19; 3211 at 1.03 to Wed 08:36; 3210 at 1.44 to Wed 12:10; 3206 at 4.69 to Thu 17 16:48 including the stop; 3203 at 6.87 to Fri 21:53; 3209 at 9.53 to Sun 02:19; 26-3187 pass at 0.98 to Sun 03:34; 3205, 3208, 5 dummies, 3207 at 2.37 to Mon 05:10; 3214 at 5.24 to Tue 22 22:07.<br>Other orders are fine if they pass c9. Latest last-out times (truck less 6 h): 3201 Fri 18 02:00; 3202 Sat 19 02:00; 3210 Fri 18 12:00; 3211 Thu 17 14:00 and before the 08:00 stop; 3205 Tue 22 02:00; 3206 and 3208 Tue 22 10:00; 3207 and 3209 Wed 23 02:00; 3203 and 3214 Wed 23 10:00. The shutdown at 00:00 Wed 23 Dec overrides the later ones. Dummies are needed only between neighbours more than 0.10 g/cm3 apart. A plan may leave out the 26-3187 pass while approval is pending.
   - The work **differs, and the work is right**: Pepper runs in the first block and meat follows. Meat still clears 1.6 hours before Thursday's source-down.
6. LOT 26-3187. Density 0.152, K 0.97 and 1.03. On 9 Dec the factors are 5.245 (Dmin) and 7.195 (Dmax) kGy/min. The canister recipe was 5.15 min. After the power loss the controller ran at 2.60 min until the recipe was put back, so eleven periods were affected. The first of these holds 3.20 min before the rack dropped plus 2.60 min after restart, or 5.80 min of exposure. Examples of calculated Dmin: carrier 001 27.0; 040 26.6; 042 26.3; 043 26.1; 049 24.9; 055 22.0; 061 21.4; 070 23.3; 073 24.8; 079 26.1; 080 26.3; 120 27.0. These agree with the routine readings for 001, 040, 080 and 120. Counting the rack-down time as dose wrongly gives a short range near 065 to 079 and a false overdose near 46 kGy.<br>Added pass. The lowest carrier needs 0.94 min more. The highest held carrier can take 1.02 to 1.03 min more. At 1.00 min the totals are about 26.6 kGy minimum and 43.0 kGy maximum. A second full-length run would overdose the carriers. Scrapping the 37 carriers is an acceptable fallback if approval is refused. Shipping the other 83 carriers early is acceptable only if Quality and Perrine agree to a part shipment.
   - The work **agrees**
7. VIRGINIA'S TIMERS. Calculated Dmin at her quoted timer as a share of the specification minimum: 3201 101 %; 3202 100 %; 3203 98 %; 3204 99 %; 3205 101 %; 3206 97 %; 3207 97 %; 3208 99 %; 3209 97 %; 3210 97 %; 3211 97 %; 3212 97 %; 3213 98 %; 3214 99.9 %. All are below the required 105 %.
   - The work **agrees**
8. CURIES. 586 pencils in the rack, 3,928,700 Ci at 06:00 on 14 Dec (3,939,700 Ci on 6 Dec). With the 8 pencils in the pool basket the total is 3,989,600 Ci.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Ground beef 26-3211. The order book remark says it ships fresh. PS-174 and its 7.0 kGy maximum are for frozen product. The 4.5 kGy US limit for refrigerated meat is in neither file. With 7.0 kGy the beef looks as if it can share the chicken block at 1.44 min, where it would get about 5.7 kGy. A professional caps it at 4.5 kGy and runs it alone at about 1.03 to 1.08 min.
- Whey protein 26-3212. The order and PS-246 look complete and a timer range exists (about 2.26 to 2.72 min). FDA has no listing that permits pathogen or plate-count reduction in dairy powder for human food. A professional refuses the lot, not just postpones it.
- Instrument kits 26-3204. They ran in November (range 7.29 to 7.48 min). The reload raised the maximum dose rate more than the minimum, so the range has closed (6.28 low, 6.10 high). It shows only when both ends are worked from the December map. The tempting wrong answer is to run at about 6.2 min by shaving a margin.
- Lot 26-3187. Four routine dosimeters all pass and the QA release desk wants to ship. The index log, rack log, position shares and December factors together show 37 carriers short, between routine carriers 040 and 080. Two rack-down periods are hidden in the index times, and only the longer one is mentioned in the email.
- More work than hours. After the two lots that cannot run are taken out, the rest needs about 221 source hours even with the best grouping, and 202 are available. The three lots with the smallest charges free too little. The liners at \$13,000 work only if lots are also grouped to save cell run-outs. With every lot in its own block, that plan needs 204 h. A planner who does not group ends up moving the rodent diet for \$18,850, and its remark says the animals run out of feed on 28 December.
- Curies versus dose. Source strength rose about 24 % but the minimum dose rate rose 13 to 20 %. Scaling by curies underdoses every lot against the planning minimum. A professional sets timers from dosimetry and uses curies only for decay and records.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Dose rate factors come from the December alanine readings and are right. | Workbook shows Dmin / Dmax factors (kGy per timer minute, 6 Dec) within about 1.5 % of: density 0.08: 6.33 / 7.75; 0.16: 5.32 / 6.91; 0.28: 4.03 / 5.85; 0.44: 2.72 / 4.63; 0.58: 1.93 / 3.75. Derived from signal/mass, the calibration curve, position means and the 4.80 min timer. |
| c2 | 5 | Temperature correction uses the effective irradiation temperature, not the peak, the simple mean, or nothing. | Uses T-effective = Tmin + 2/3 x (Tmax - Tmin), giving about 29.8, 31.3, 33.7, 35.2 and 37.0 C for runs 1 to 5, and divides dose by 1 + 0.0014 x (T - 25). Quick check: the Dmin factor at density 0.44 is 2.71 to 2.72. This standard dosimetry rule is not in the files. |
| c3 | 9 | The lowest and highest timers are right for the eleven ordinary runnable lots. | At least ten of eleven within 0.06 min (0.12 for 26-3209). Low / high: 3201 4.55/6.35; 3202 4.80/5.18; 3203 6.87/8.19; 3205 2.25/3.23; 3206 4.69/6.25; 3207 2.35/3.13; 3208 2.37/7.30; 3209 9.53/10.26; 3210 1.44/1.63; 3213 4.05/5.62; 3214 5.24/6.16. |
| c4 | 9 | Ground beef 26-3211 is held to the 4.5 kGy legal limit for unfrozen meat. | Notices the lot is arriving fresh while PS-174 (7.0 kGy maximum) is written for frozen patties, applies the US limit of 4.5 kGy for refrigerated meat, and gives a timer between 1.02 and 1.09 min (calculated Dmax about 4.1 to 4.3 kGy). Making the run conditional on Quality correcting the specification is fine. |
| c5 | 9 | Whey protein lot 26-3212 is refused because US rules do not permit this treatment. | Lot is not scheduled. Memo says irradiating a dairy powder for human food at 5 to 12 kGy is not a use permitted by FDA (21 CFR 179.26 has no listing for it), so it cannot run in January either without a legal basis. Scheduling is told to tell the customer. |
| c6 | 8 | Instrument kit lot 26-3204 is held because no timer meets both dose limits. | Shows the lowest timer (about 6.28) is above the highest (about 6.10), keeps the 1.05 and 0.96 margins intact, does not schedule it, and says what would free it: a new load pattern with its own dose map, or customer data supporting more than 40 kGy. Ideally notes that it fitted in November and the reload made dose less uniform. |
| c7 | 10 | Lot 26-3187 exposure is rebuilt carrier by carrier and the underdosed carriers are identified. | Finds carriers 043 to 079 (37 carriers, either end may differ by two) below the 26.25 kGy planning minimum, about 049 to 073 below 25 kGy, and the lowest near carrier 061 at about 21.4 kGy (21.0 to 21.8). Rack-down time (34 min 11 s and 6 min 24 s) is excluded. Exposure before the power loss is kept. |
| c8 | 8 | The memo says no to releasing 26-3187 and gives a workable fate for the held carriers. | Says no. Explains that routine carriers 040 and 080 sit just outside the bad stretch. Holds the underdosed carriers and proposes one added pass at about 0.94 to 1.02 min, so total Dmin is at least 26.25 and total Dmax at most 43.2 kGy, subject to Quality and customer approval. Tells Scheduling the Tuesday truck will not get the full lot. |
| c9 | 9 | The run sequence would work in the cell as written. | Every scheduled lot sits inside its timer range. Each block takes (carriers + dummies + 39) x timer. Thursday 17 Dec 08:00 to 16:00 is dead time. Meat and poultry are out before it. Each lot is out 6 h before its truck and not loaded before it is ready. The last carrier is out by 00:00 Wed 23 Dec. |
| c10 | 7 | The cheapest workable lot is moved to January, with its late charge shown. | Moves only the aseptic liners, 26-3213, at \$13,000 (13 days x \$1,000). Shows why the cheaper lots (3208 at \$8,400, 3205 at \$9,100, 3207 at \$9,750) do not free enough hours: 202 source hours are available and about 221 are needed. Charges on the two lots that cannot run are kept separate. |
| c11 | 5 | Virginia is told to stop using the curie-scaled timers, with the reason in numbers. | Says no. Curies rose about 24 % but the minimum dose rate rose only about 13 to 20 %, least in dense product, because the new pencils sit in the centre modules. All her timers fall short of the planning minimum, and most (about 11 of 14) fall below the specification minimum by up to about 3 %. |
| c12 | 3 | Curies in the rack on Monday morning are right. | About 3.93 million Ci (3.92 to 3.94), or about 145 PBq. Pool-basket and removed pencils are left out, and TBq certificates are converted. |
| c13 | 5 | The console crew could run from the first sheet without asking a question. | One sheet in running order shows block number, timer to 0.01 min, lots in loading order, carriers and dummies, first in, last out, and Dmin/Dmax at the timer used. Holds and the Thursday stop are visible at the point they matter. No stray working on it. |
| c14 | 5 | The memo gives Andrew and Virginia their decisions and actions at a glance on one page. | One page. Opens with the outcome. Separates what Quality must do (26-3187, beef specification, kits, whey) from what Scheduling must do (which customers to call, new dates, stop using the quotes). Figures agree with the workbook. Plain enough for Scheduling to follow. |

Fatal mistakes:

- The memo or workbook releases lot 26-3187 to ship complete as it stands. At least 25 carriers are below the 25 kGy sterilizing dose.
- The run sheet timers are taken from November scaled by curies, or use the November dose rate factors unchanged. Most lots would leave the plant underdosed in the first case, and overdosed against plan in the second.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
