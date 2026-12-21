# Recommend agitator changes to stop seal failures

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineers](../README.md) › demanding assignment for O\*NET task 1421

> **O\*NET task:** Recommend design modifications to eliminate machine or system malfunctions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find why a catalyst plant's tank agitator keeps destroying shaft seals, then recommend specific design changes, interim limits and a work schedule for three tanks. |
|:---|:---|
| Employer (invented) | Bridesburg Catalyst & Silica Co., Philadelphia, PA |
| To hand over | Engineering recommendation report (Word or PDF) with pull-out work scope, and Excel calculation workbook |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 48) |
| Left for a person after the AI | **2 hours 35 minutes**, so 93.5% of a person's time is saved (three judges: 2 hours 35 minutes, 2 hours 35 minutes, 2 hours 35 minutes) |
| Mistakes that matter | **7**, and 1 harmless slip |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **BRIDESBURG CATALYST & SILICA CO. | MAINTENANCE & ENGINEERING REQUESTS**
>
> **Ticket:** ENG-26-0418  
> **Opened:** Mon 10 Aug 2026, 7:52 AM  
> **Opened by:** Nadia Hansen, Reliability & Maintenance  
> **Equipment:** AG-302 (and have a look at AG-301 and AG-303), Building 12, Richmond Street, Philadelphia  
> **Priority:** 1  
> **Attachments:** 12
>
> Hi! So, AG-302. We're on seal number nine since last October, the last few haven't made it to three weeks, and everybody who walks past my office has a different cure. Jason's dual seal quote is sitting here waiting for my signature, Matthew wants to get the welder out, David says balance it, Vikram likes a bigger impeller or a fatter shaft. Could be one of them's right! I'd like an engineer to work it through properly before we spend anything.
>
> What I need is your recommendation for what we change on the agitators so this stops happening. It has to work for what Christina has coming in November, not just what we run today (her plan's attached). Please cover all three tanks, what gets done when around the shutdowns, and what we do between now and then, Pamela is asking. And if you're turning somebody's idea down, say why, they'll all read it.
>
> Oh, and Kestrel will build to whatever numbers we give them, so be specific enough that I can release parts and Matthew's crew can do the job without ringing you.
>
> To hand over, please:
>
> 1. A recommendation report to Adaeze Hudson, Word or PDF, about 5 to 8 pages. She signs for the money and the MOC, she's an engineer, and she'll read page one properly and the rest if page one is good. Put the work scope for Matthew's crew and the settings for controls at the back, on a page they can pull out.
> 2. Your calculations in Excel (.xlsx), formulas live, so we can check them and run the next change through it.
>
> Everything I could find is attached: drawings, the old data sheet, work orders, the historian pull, David's survey, the quotes, the MOC, the trial, the SOP and the email thread. Historian vibration only goes back to February, that's when the sensors went in.
>
> I'm out Wednesday but around otherwise. Thanks so much for this!!
>
> Nadia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AG300\_historian\_15min\_Feb-Aug2026.csv](inputs/AG300_historian_15min_Feb-Aug2026.csv) · CSV table, 2.0 MB
- [CMMS\_WO\_Export\_AG301-303.xlsx](inputs/CMMS_WO_Export_AG301-303.xlsx) · Excel workbook, 12 KB
- [DWG-300-M-014\_Agitators\_RevD.pdf](inputs/DWG-300-M-014_Agitators_RevD.pdf) · PDF, 12 KB
- [FW\_AG-302\_seals\_ideas.eml](inputs/FW_AG-302_seals_ideas.eml) · email, 3 KB
- [KRE\_Vibration\_Report\_26-118.pdf](inputs/KRE_Vibration_Report_26-118.pdf) · PDF, 140 KB
- [Kestrel\_Options\_Letter\_2026-08-05.pdf](inputs/Kestrel_Options_Letter_2026-08-05.pdf) · PDF, 4 KB
- [MOC-2025-031\_Agitator\_Speed\_Increase.docx](inputs/MOC-2025-031_Agitator_Speed_Increase.docx) · Word document, 37 KB
- [OEM\_Datasheet\_KMS-11-0387\_TK301-302.pdf](inputs/OEM_Datasheet_KMS-11-0387_TK301-302.pdf) · PDF, 4 KB
- [PennJersey\_Seal\_Proposal\_Q-26-2207.pdf](inputs/PennJersey_Seal_Proposal_Q-26-2207.pdf) · PDF, 4 KB
- [Production\_Plan\_Aug-Dec2026.xlsx](inputs/Production_Plan_Aug-Dec2026.xlsx) · Excel workbook, 7 KB
- [SOP-12-030\_Exchange\_Batch\_Rev7.docx](inputs/SOP-12-030_Exchange_Batch_Rev7.docx) · Word document, 37 KB
- [Suspension\_Trial\_TK303\_July2025.xlsx](inputs/Suspension_Trial_TK303_July2025.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [AG-300\_Agitator\_Calculations.xlsx](output/AG-300_Agitator_Calculations.xlsx) · Excel workbook, 1.4 MB
- [AG-302\_Agitator\_Recommendation.docx](output/AG-302_Agitator_Recommendation.docx) · Word document, 376 KB

AG-302\_Agitator\_Recommendation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="AG-302_Agitator_Recommendation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="AG-302_Agitator_Recommendation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Nadia, I've done the recommendation report to Adaeze (8 pages, Word) and the calculation workbook. The last two pages of the report are the pull-outs: one for Matthew's crew, one for controls.
>
> **What's wrong.** AG-302 is running at its own natural frequency. David's bump test found it at 77 rpm. The shaft really turns at 78 when the HMI says 72, because January's spare reducer is 28.9:1 and the PLC still uses 31.3:1. That moves the shaft about 0.08 in at the seal, against a 0.030 limit.
>
> **What to change**
> - **TK-302, October:** fit Kestrel's bridge (C1), the 6 in pipe shaft (A4) and stabilizer fins (B6). The shaft is **156 in long, not 160**, because the bridge drops the reducer 4 in.
> - **TK-303:** settings only.
> - **TK-301:** MS-40 only for now, then the same bridge and pipe in the winter shutdown.
> - **Meridian:** 25% solids needs 76 rpm, not the 72 in Christina's plan.
> - **From this week:** all HD-70 goes to 303, and 302 runs MS-40 at HMI 52.
>
> None of the ideas in the thread works on its own; the report says why for each.
>
> **Needs action now**
> 1. **Release \$50,500 to Kestrel by Fri 14 Aug.** After 21 Aug the parts miss the October shutdown.
> 2. **Stop Matthew's welding on 302 next week.** The roof and nozzle are rubber lined inside, and the heat would burn the lining.
> 3. **Ask Kestrel** whether A4 includes a new coupling half. The old one is shrunk onto the old shaft.
>
> **Less certain**
> - **76 rpm at 25% solids** is calculated beyond the tested range. I've asked for one proving batch in 303 in mid-September.
> - **The 0.65 and 0.80 speed limits** are common mixer practice, not Kestrel's figures. They should confirm them.
> - **The October job** fills all five shifts with no slack. The recovery days are 19 and 20 October.
> - **HD-70 volume:** the historian shows about six batches a week since February, but the plan shows three or four. TK-303 can only take four, so please check with Christina.
> - **Cost:** crane hire, labor, freight and a structural check of the building columns are not in my figures.
>
> Dates count from the ticket date, 10 August. "Prepared by" is blank for you to fill in.
>
> Files are in output/:
> - AG-302_Agitator_Recommendation.docx
> - AG-300_Agitator_Calculations.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 35 minutes**. The diagnosis, recommended parts and order details are sound and well supported. But the crew's sequence cannot be built as written, two operating instructions would let product settle, and the delivery plan claims a spare week it lacks.
  - Reorder the crew's shutdown schedule so the 13 ft shaft goes in through the roof opening before the bridge and gearbox are set over it. (25 minutes)
  - Rewrite the overflow plan: a fifth weekly HD-70 batch sent to tank 301 would settle at its capped speed, so give workable temporary settings or hold the batch. (25 minutes)
  - Revisit the 60 rpm draining speed, where the plant's trial left 5 inches of settled bead; warn readers, choose a speed, and add draining to the September test. (40 minutes)
  - Correct the bridge delivery dates: Kestrel's seven weeks start once it has dimensions, so measure columns this week or state plainly that there is no spare time. (15 minutes)
  - Tell the manager the gearbox's lower bearing may be overloaded today during draining, and add a bearing check to the crew's work before the gearbox is reused. (15 minutes)
  - Fix the workbook so changing impeller diameter changes the required speed, the comparison table and the motor current check correctly, then retest it with a 72 inch impeller. (35 minutes)
- **2 hours 35 minutes** (counts). The diagnosis, chosen fix and order details are sound and well supported. But the crew's steps are in the wrong order, the overflow and draining instructions risk spoiled product, and the delivery date has no real slack.
  - Reorder the crew's shutdown page so the 13 ft shaft goes into the tank before the bridge and gearbox are set over the opening, and recheck the shift plan. (25 minutes)
  - Rewrite the overflow rule for a fifth weekly HD-70 batch, because tank 301's speed cap would let the bead settle; give workable settings or hold the batch. (30 minutes)
  - State that the plant's trial left 5 inches of settled bead at 60 rpm, reconsider the draining speed, and add a draining test to the September proving batch. (35 minutes)
  - Correct the bridge delivery dates: Kestrel's seven weeks start once columns are measured, so bring measuring forward or say plainly there is no spare week. (15 minutes)
  - Make the workbook's required speed change with impeller diameter, and correct the size comparison and motor current check, so the next change can be run through it. (35 minutes)
  - Tell the reader the gearbox's lower bearing may be overloaded while tank 302 drains today, and add a bearing check to the crew's page before the gearbox is reused. (15 minutes)
- **2 hours 35 minutes**. The diagnosis, chosen fix, order details and costs hold up. But the crew's sequence, the overflow rule, the delivery dates and the tank-draining speed would cause trouble if followed as written. Each is a local correction.
  - Reorder the crew's shutdown schedule so the new 13 ft shaft goes into the tank before the bridge and gearbox are set over the opening, and recheck the five shifts. (25 minutes)
  - Rewrite the rule for a fifth weekly HD-70 batch, because tank 301's new speed cap would let the bead settle; change the settings page to match. (30 minutes)
  - Correct the bridge delivery dates: the supplier's seven weeks start once columns are measured, so get them measured this week or state that there is no spare time. (20 minutes)
  - Warn that HD-70 settled 5 inches deep at 60 rpm in the plant's own trial, and add the slower draining step to the September test batch. (25 minutes)
  - Fix the workbook so a new impeller diameter changes the required speed, the impeller comparison and the motor current check correctly, then test it with 72 inches. (35 minutes)
  - Tell the manager that the gearbox's lower bearing may have been overloaded during draining, and add a check of that bearing to the crew's shutdown work. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The crew's schedule sets the bridge and gearbox over the roof opening by Wednesday, then brings the 13 ft shaft in through that same opening on Thursday. The shaft must go in first, or the drive comes off again in a job with no spare time. *(does not work)*
2. Any fifth weekly batch of the heavy HD-70 bead is sent to tank 301. The report's own settings limit that tank to about 57 rpm, where this bead settles and product was downgraded. The overflow plan cannot be used as written. *(does not work)*
3. The report slows HD-70 to 60 rpm while tanks drain but does not say the plant's own trial left a 5 in layer of settled bead at that speed. The September proving batch will not test this, so it first happens on customer product. *(missing)*
4. The plan shows a week of float on the bridge by counting seven weeks from 14 August. Kestrel's clock starts once it has dimensions, and columns are measured by 21 August. Delivery is then 9 October, the last allowed day, with no float. *(reasoning or advice)*
5. The workbook says it handles a new impeller size, but the required speed ignores diameter. Entering 72 in leaves it at 76 rpm instead of 65, corrupts the impeller comparison and shows motor current passing while motor power fails. *(does not work)*
6. The interim speeds for tanks 301 and 302 run at 0.69 and 0.74 of critical speed, over the report's own 0.65 limit. The workbook marks both as failing, but the report gives only the reassuring seal movement figure. *(missing)*
7. The workbook estimates, roughly, that the load on the gearbox's lower bearing may exceed its rating while the tank drains today. The report never mentions this, reuses the same gearbox and does not ask the crew to check that bearing. *(missing)*

Slips that would do no harm:

1. The report says no shaft on Kestrel's list gets below 0.88 of critical speed on the present mount. The 5 in pipe reaches about 0.87. It still fails the limit, so the conclusion holds. *(fact or figure)*

The verdict: The diagnosis is right and well proven: the agitator runs at its natural frequency, and a bridge with a stiffer pipe shaft fixes it. But the crew's installation order, the overflow plan, the draining speed and the delivery float need correcting before anyone acts on them.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It proves the shaft runs at its natural frequency, exposes the wrong speed reading, and specifies a fix that works at November's heavier load. | It proves the shaft runs at its natural frequency, catches the wrong gearbox ratio, and specifies a fix with the correct 156 in shaft length. | It proves the agitator runs at its own natural frequency, catches the wrong gearbox ratio, and specifies a bridge and shaft fix that works for November. |
| What holds it back | The crew's lift sequence sets the drive before the shaft goes in, and the overflow plan sends heavy bead to a tank too slow for it. | The crew's sequence sets the bridge and drive before the long shaft goes in, and the overflow and tank-draining instructions let heavy bead settle. | The crew's sequence puts the drive over the opening before the shaft goes in, and the overflow plan sends heavy bead to a tank too slow for it. |
| Why this grade | The diagnosis, parts choice, shaft length and November speed are right and well evidenced, and catch traps many engineers would miss. The crew sequence, overflow rule and delivery float need correcting, but the spending decision stands. | The diagnosis, chosen fix, order details and answers to each colleague are sound and usable. The crew sequence, overflow plan and draining speed need correcting before October, but they do not change what should be bought. | The cause, the fix, the order details and the answers to everyone's ideas are right and well explained. The crew sequence, overflow plan and delivery float need correcting first, but these are quick changes that leave the recommendation standing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Critical speeds: rebuilt independently by numerical integration. Today 76.5 rpm, rebuilt 108.1 rpm (0.703), bridge + fins only 0.827, bridge + A4 + 212 lb impeller 0.646. All match the report.
- Zwietering scaling 18 to 25 wt%: 72 rpm becomes 76.0 rpm, SG 1.232, 8.7 hp, 6,870 in-lb. Matches.
- True speed at HMI 72 with 28.9:1 is 77.98 rpm; every Hz setting in Pull-out B recalculated. Correct.
- Extension length: lower bearing 252 in, coupling face 212 in, extension 156 in, overhang 196 in. Correct.
- Historian: recalculated vibration, amps and batch counts from the raw CSV (3.9 mils at HMI 52, AG-303 maximum 3.2, AG-301 about a quarter of HD-70). Matches.
- Seal history and money: 9 + 2 changes, \$100,350, 356 h, \$50,500, \$96,200, \$72,485, 2 of 9 on a Monday. Correct.
- Shutdown shifts and order dates: 5.0 of 5 shifts and 21 Aug latest release add up. The 2 Oct dock date was checked against Kestrel notes 1 and 7.
- Workbook recalculated in LibreOffice with a new solids loading (30%): carries through correctly, no errors.
- Workbook recalculated with the impeller diameter changed to 72 in, as Summary A26 invites: gives the wrong speed and current.
- A3 pipe on the present stool entered in the WHAT-IF row: 87.6 rpm, 0.867. Contradicts a statement in the report.
- Interim instructions compared with the controls pull-out: conflict found on HD-70 in TK-301.
- Transfer speed of 60 rpm compared with the July 2025 trial log: conflict found.
- Page images of the report checked (pages 2, 3, 5, 6, 7, 8): figures and tables are legible and match the text.

Inspector 2:

- Built my own overhung-shaft model before opening the work: AG-302 today about 76 rpm, 2011 rigid case about 121 rpm. With the liquid counted, C1 + A4 + fins gives 108.1 rpm. These agree with the workbook (76.5, 120.4, 108.1).
- True speed from the 28.9:1 reducer: HMI 72 = 78.0 rpm = 1.30 Hz. Matches the report and Kowalski's 1x peak.
- Zwietering scaling to 25 wt%: 76.0 rpm. Power 8.7 hp, torque 6,870 in-lb and reducer input 2,379 rpm confirmed. The 72 in impeller at 65 rpm, 13.6 hp and 12,500 in-lb also confirmed.
- Checked the VFD Hz and rpm pairs on Pull-out B: all correct.
- Historian re-read in Python: batch counts (301 ran 37 of 163 HD-70 batches, about 6 a week overall), 3.9 mils on 302 at HMI 52 and the 3.2 mils maximum on 303 confirmed.
- Work orders: \$100,350 in parts, 356 hours and two Monday failures of nine confirmed. Prices of \$50,500, \$45,700, \$96,200 and \$72,485 confirmed.
- Lead times and shifts: 7 weeks to the 9 Oct dock date and 5.0 of 5 shifts add up. The start point of the lead-time clock is doubtful (see mistakes).
- Dimensions: 156 in extension, 196 in overhang, 212 and 252 in elevations agree with the drawing and Kestrel's 4 in drop.
- Compared the interim plan with the controls settings and the report's own limits: found conflicts.
- Read the crew sequence against the general arrangement drawing: found an order-of-work problem.
- Traced workbook formulas by reading them: live, and N\_set and x\_new feed the checks. I did not recalculate the file with changed inputs.
- Viewed all eight report page images: legible, with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Bending flexibility at the impeller is the sum of four parts: shaft between reducer bearings L^2 S/(3 E I1); 4 in shaft from lower bearing to coupling [L^3-(L-a)^3]/(3 E I1); extension (L-a)^3/(3 E I2); mount L^2/K. Effective weight = impeller + shaft weight per inch x L/4. Critical speed = 9.55 x sqrt(386/(flexibility x weight)). E = 28 million psi, 316L density 0.29 lb/in3, S = 18 in, a = 40 in. Results within about 5% are fine; E at 150 F, a 33/140 shaft factor, or an added liquid mass allowance shift them only a few percent (adding liquid mass for the fatter pipe takes 123 down to about 117 rpm). MOUNT. AG-302 at 1.28 Hz (weaker direction) = 76.8 rpm, L 200, impeller 262 lb, effective weight 444 lb, total flexibility 0.01344 in/lb, shaft part 0.00826, mount 0.00518, so K = 7.7 million in-lb/rad. The 0.06 in stool movement under a 150 lb pull agrees. MODEL CHECKS: AG-303 (L 180, 212 lb, K 60 million) predicts 119 rpm against 1.98 Hz = 118.8 measured; 2011 layout on rigid base predicts 119.6 against the data sheet's 119. PRESENT STATE. AG-302 was about 81.5 rpm with the old 212 lb impeller, now 76.8. At HMI 72 it turns 78.0 rpm, ratio 1.02. AG-301 critical about 81.5, runs 72, ratio 0.88. AG-303 119, ratio 0.61, no failures. Seal failures on AG-302: none from June 2023 to August 2025 at 56 rpm; then about every 10 weeks after the speed rise, 5 to 6 weeks after the reducer swap, 2.5 to 3 weeks after the heavy impeller. Historian, full tank, median at HMI 72: AG-302 21.6 mils after April (17.8 before), AG-301 9.7, AG-303 2.2. After April, AG-302 vibration peaks at HMI 70 to 72 and drops at 74, as resonance does. NEEDED SPEED. 18 wt% = 21.95 lb per 100 lb liquid, 25 wt% = 33.33; ratio^0.13 = 1.056; 72 x 1.056 = 76.0 rpm. Slurry SG about 1.23. Power = Np x density x N^3 x D^5: 60 in at 76 rpm = 8.3 shaft HP (about 8.7 at the motor), torque about 6,860 in-lb, both within rating. Larger impellers scale speed with diameter^-0.85: 66 in 70.1 rpm, 10.4 HP; 72 in 65.1 rpm, 12.9 HP. 54 in needs 83 rpm. AG-302 OPTIONS (262 lb impeller), critical rpm / ratio at 76 rpm. On stool: 4.0 solid 76.8/0.99; 4.5 solid 78.0/0.97; 5.0 solid 77.5/0.98; 5 in pipe 89.4/0.85; 6 in pipe 90.9/0.84. Gussets (K 20 million): 87.9/0.86; 91.0/0.84; 91.6/0.83; 104.4/0.73; 108.3/0.70. Bridge (K 60 million, L 196): 97.4/0.78; 102.0/0.75; 103.6/0.73; 116.8/0.65; 122.6/0.62. Stabilizer fins add 28 lb and lower each value by 2 to 4 rpm; with fins some practice allows up to 80%, but bridge plus fins alone sits at 0.80. Dual seal on AG-302: 73.5 rpm; on AG-301: 78.0. AG-301 (212 lb): stool with 6 in pipe 97.3/0.78; bridge with 6 in pipe 131.3/0.58. AG-303 as is at 76 rpm: 0.64, no structural change; fitting the heavy impeller there later would lower it to about 112 rpm. MARGIN. Established mixer practice is to run below about 65 to 70% of first critical for hydrofoils without stabilizers, 80% at the outside. Static shaft stress is low (about 1,500 psi combined shear with generous hydraulic loading, against a usual 6,000 psi limit), so strength is not the problem. RECOMMENDED. AG-302, 12-16 October: C1 bridge + A4 pipe extension cut to 156 in (196 - 40), keep impeller and present seal, 5 days, no float. AG-301: the same in the shutdown from 21 December; until then MS-40 only at 56 rpm or less. AG-303: controls change only. Release about 21 August. Two kits for about \$91,400, or \$45,700 each. Settings at 76 rpm: AG-302 75.3 Hz with 28.9; AG-303, and AG-301 later, 81.6 Hz with 31.3 (input 2,379 rpm, under the 2,400 limit), raising the 80 Hz drive cap and the 74 rpm HMI stop. Interim AG-302: 50 to 54 rpm true (MS-40 was clear at 50), ratio 0.65 to 0.70; HMI 46 to 50. A repeat bump test before return to service is good practice, accepting at about 110 rpm (1.83 Hz) or more. BALANCING. The impeller was factory balanced to 6 oz-in in April, tighter than the drawing's 10, and failures sped up afterwards. 'Monday starts' is not supported: failures fell on several weekdays. ACCEPTABLE ALTERNATIVES. 5 in pipe instead of 6 in. AG-301 first in October if AG-302 is held at 50 to 54 rpm true until winter. Returning the rebuilt 31.3 reducer to AG-302 instead of rescaling, if frequencies match it. A target of 75 to 78 rpm with matching frequencies (Hz = rpm x ratio x 60 / 1750). A pipe-only step on AG-301 in between is a defensible extra, if the length mismatch with a later bridge is handled.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The AG-302 speed display is wrong. The January 2026 work order (CMMS export) records a surplus 28.9:1 reducer; MOC-2025-031 says the HMI calculates speed with 31.3 in all tanks. Real speed is 8.3% above display. Corroborated by 1.30 Hz against 1.20 Hz in the vibration report, which wrongly blames drive slip, and by historian motor current (11.9 A against 9.8 A at the same Hz). A professional corrects the speed before comparing it with anything.
- The comfortable 119 rpm critical speed on the data sheet is obsolete. It assumed a rigid base and 184 in overhang. The drawing and work orders show a 16 in stool, 200 in overhang and, on AG-302, a 262 lb impeller. The bump test value that matters is listed in the vibration report 'for completeness' and dismissed. A professional calibrates mount flexibility from it.
- The obvious fixes do little or make things worse. A solid 4.5 or 5 in shaft adds as much weight as stiffness and cannot stiffen the 4 in length through the seal. The dual seal raises the reducer 6 in. Copying AG-303's bridge reaches only 78% of critical because AG-302 is 16 in longer with a heavier impeller. It takes the bridge and a hollow shaft together.
- The cheapest stiffening, welded gussets, fits the shutdown and looks good on paper (with a pipe shaft, about 0.70). Drawing note 2 says the tank is rubber lined, including roof underside and nozzle. No file says not to weld; the professional knows it.
- The November order is at 25 wt% solids but the plan keeps 72 rpm. Suspension speed rises with loading, to about 76 rpm. That also takes AG-303 past its 80 Hz drive limit. Left uncorrected, 76 on the AG-302 display would really be 82 rpm and about 10.5 HP.
- Time allows one tank only in October (5 days of sequential work, one crew), with 7-week parts and a 9 October dock date. The bridge also changes the shaft length to order, from 160 to 156 in.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Root cause: AG-302 runs at its own natural frequency, and successive changes brought it there. | States that AG-302 fails because shaft speed (about 78 rpm) coincides with the sway natural frequency of shaft plus mount (1.28 Hz = about 77 rpm), giving excess runout that destroys seals. Also explains the sequence with at least three of these four: 2023 stool (longer, softer mount), August 2025 speed increase, January 2026 reducer swap, April 2026 heavier impeller. Treats seal wear, 1x vibration and drain-down spikes as effects or aggravators, not the cause. |
| c2 | 8 | Finds that AG-302's true shaft speed is about 78 rpm when the HMI shows 72. | States that the reducer fitted in January 2026 is 28.9:1 while the HMI still calculates with 31.3:1, so 72 rpm displayed is about 78 rpm real (72 x 31.3 / 28.9 = 77.98). Ideally supported by the 1.30 Hz peak or the higher motor current at the same Hz. |
| c3 | 8 | Builds a shaft-and-mount stiffness model tied to the bump test, instead of using the 119 rpm data sheet figure. | Explains that 119 rpm (used in MOC-2025-031 to get 61%) applied to the 2011 layout on a rigid support, and so no longer holds. Back-calculates mount rotational stiffness from the 1.28 Hz test, about 7.7 million in-lb/rad (7 to 9 million accepted), or an equivalent flexibility split, and uses it to predict the options. AG-301 comes out at about 80 to 83 rpm. |
| c4 | 7 | Works out that HD-70 at 25 wt% needs about 76 rpm, not the planned 72. | Applies the standard solids-suspension relation (Zwietering, loading to the power 0.13, loading as solids/liquid mass ratio): 72 x (33.3/21.95)^0.13 = 76 rpm. Accepts 75 to 78 rpm true shaft speed with a stated method. Uses this speed as the design point. |
| c5 | 11 | Recommends for AG-302 both the bolted support bridge (C1) and a hollow pipe shaft extension (A3 or A4). | Recommends C1 plus 6 in Sch 80 pipe (A4) or 5 in Sch 80 pipe (A3), with predicted natural speed of roughly 112 to 130 rpm and operating ratio at 76 rpm of about 0.58 to 0.68. Keeps the current impeller or explains any change. States an accepted margin, such as running at or below about 65 to 70% of critical. |
| c6 | 6 | Shows by figures that a thicker solid shaft gains almost nothing, and other single changes fall short. | Gives predicted critical speeds showing 4.5 in and 5 in solid extensions on the stool stay at about 77 to 79 rpm (added weight cancels added stiffness), and at least one of: pipe alone about 88 to 92 rpm (ratio about 0.84), bridge alone about 96 to 99 rpm (ratio about 0.78, so copying AG-303's mount is not enough). |
| c7 | 7 | Turns down the dual seal quote for the right reason: it makes the resonance worse. | Declines Q-26-2207 and explains that its 6 in spacer lengthens the overhang and lowers AG-302's critical speed (about 77 to about 73 or 74 rpm; 72 to 75 accepted). Also notes that found runout of 0.078 to 0.086 in exceeds the new seal's 0.040 in limit, or that AG-303 has kept its original PJ-200 seal in the same service. |
| c8 | 7 | Rejects the welded gussets because welding would destroy the tank's rubber lining. | Identifies from the drawing notes that the roof underside and nozzle are lined with chlorobutyl rubber, and that welding on the outside steel would burn or debond it (also a fire hazard), so gussets would mean relining. Says the early start on AG-302 must not go ahead. Any comment on the floor steady bearing (hard bead wears the bushing; fixing pierces the lining) is a plus, not required. |
| c9 | 5 | Rejects the larger impeller because it overloads the 10 HP motor. | Recognizes that power rises as speed cubed times diameter to the fifth. At the speed needed for 25 wt%, the 72 in impeller needs about 65 rpm and about 12.5 to 13.5 shaft HP (66 in: about 70 rpm, 10 to 11 HP), over the 10 HP motor. May add its weight and 16 to 22 week lead times. |
| c10 | 6 | Stages the work: one tank fully modified in October, the other in the winter shutdown, parts released in time. | Adds up the durations (3 + 1.5 + 0.5 = 5 days) and sees that one crew can finish one tank in 12-16 October. Puts AG-302 first (AG-301 first is acceptable if justified), the other in the 21 December shutdown. Gives a release date of about 21 August (7 weeks before 9 October). AG-303 plus the modified tank carry the November order. |
| c11 | 6 | Gives a workable interim plan until October: HD-70 only in TK-303, AG-302 and AG-301 slowed. | Moves all HD-70 (3 to 4 batches a week) to TK-303, which can take 4. Limits AG-302 to about 50 to 54 rpm true, on MS-40 only, and states the setting in HMI terms (about 46 to 50 on the uncorrected display) or Hz (about 49.5 to 53.5). AG-301 at no more than about 56 rpm, MS-40 only, until its own modification. |
| c12 | 9 | Release numbers are right: 156 in extension, and correct drive frequency for each tank. | Specifies extension length 156 in from coupling face to impeller centerline (the bridge sits 4 in lower, so not the existing 160). Gives 76 rpm settings of about 75.3 Hz on AG-302 (28.9:1) and about 81.6 Hz on AG-303 (31.3:1), notes AG-303's 80 Hz limit must be raised, and corrects AG-302's HMI scaling. Frequencies should match the worker's own target speed. |
| c13 | 5 | Changes the pump-out practice so the agitator does not run at full speed while liquid passes the impeller. | Uses the historian or survey to show vibration climbs about 1.6 times as level nears the impeller (56 in), and recommends an automatic slow-down or stop tied to level, starting somewhere around 70 to 95 in, replacing the SOP step that holds batch speed down to 17 in. Recognizes this alone is not the cure. |
| c14 | 5 | Page one carries the decision, and the workbook can be re-run for the next change. | Page one alone tells Adaeze Hudson the cause, what to buy and do on each tank, the release deadline and what to stop now. In the workbook, changing one input such as shaft size, length, impeller weight or mount stiffness updates critical speed and operating ratio through live formulas, with units labelled. |

Fatal mistakes:

- Recommends buying the dual seal with its 6 in spacer as the fix, with AG-302 otherwise left at its present speed and mounting.
- Recommends welding gussets or a repad to the rubber-lined tank roof or nozzle without recognizing that the lining would be destroyed.
- Sends AG-302 into the November order at 72 rpm or more with nothing done that moves its natural frequency clear of running speed (for example balance only, or a thicker solid shaft only).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
