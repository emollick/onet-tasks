# Rewrite the hospital time-to-pay program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › demanding assignment for O\*NET task 1273

> **O\*NET task:** Write, analyze, review, and rewrite programs, using workflow chart and diagram, and applying knowledge of computer capabilities, subject matter, and symbolic logic.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a hospital's old COBOL pay program against its flowchart and pay policy, rewrite it in Python, and explain every change in pay. |
|:---|:---|
| Employer (invented) | Hueco Basin Regional Medical Center, El Paso, TX |
| To hand over | Python script, pay and exception CSV files, Excel reconciliation and Word review memo |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 46) |
| Left for a person after the AI | **30 minutes**, so 98.8% of a person's time is saved (three judges: 27 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Programmer, Payroll Applications  
> **From:** Tamika Ward, Manager, Payroll Applications  
> **Date:** October 12, 2026  
> **Re:** TMPAY40 rewrite
>
> TMPAY40 comes off the mainframe this month. I need its replacement in Python. First live period starts Sunday, October 25.
>
> Review the old program against the Rev C chart and PR-114, then write the new one. It has to pay people correctly, so don't just translate the COBOL. Clyde Cook wrote it and has retired. Nobody here can answer questions about it this week, so make the call where you have to and tell me what you decided.
>
> Test on PP2523, October 26 to November 8, 2025. You have the punch extract, the employee extract and the register TMPAY40 printed for that period.
>
> Hand over:
>
> 1. **tmpay.py.** One script, Python 3.11, standard library only. It takes the two input files, the period ID and the start date, and writes the pay file and the exception file laid out in the interface spec. Someone else will maintain it.
> 2. **PP2523_PAY.csv and PP2523_EXC.csv** from your run.
> 3. **PP2523_recon.xlsx.** Old register to new pay file, by employee number and by cause, closed to the penny. Randy Taylor in Internal Audit will work from this one.
> 4. **review.docx.** Four pages at most, to me and Adaeze OBrien, Director of Payroll. Adaeze does not read code. Cover:
>    - where the program, the chart and the policy part ways, which one you followed and why
>    - whose pay moves, by how much and for what reason
>    - which chart boxes need redrawing, by number, and what each should say
>    - anything that still has to be decided or fixed, by whom and by when
>
> Files:
>
> - TMPAY40.cbl, TMPNCH.cpy, TMEMPM.cpy: old program and its two copybooks
> - TMPAY_Chart_RevC.pdf: the chart, five sheets
> - PR-114_Time_and_Premium_Pay.docx: the pay policy
> - TMPAY_Interface_Spec.xlsx: file layouts and flat codes
> - CSI_setup_thread.eml: how the CSI code was set up last year
> - PP2523.PUNCH.dat, PP2523.EMPM.dat: inputs
> - PP2523.REGISTER.txt: old output
>
> Tamika

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CSI\_setup\_thread.eml](inputs/CSI_setup_thread.eml) · email, 2 KB
- [PP2523.EMPM.dat](inputs/PP2523.EMPM.dat) · DAT file, 7 KB
- [PP2523.PUNCH.dat](inputs/PP2523.PUNCH.dat) · DAT file, 105 KB
- [PP2523.REGISTER.txt](inputs/PP2523.REGISTER.txt) · text, 18 KB
- [PR-114\_Time\_and\_Premium\_Pay.docx](inputs/PR-114_Time_and_Premium_Pay.docx) · Word document, 40 KB
- [TMEMPM.cpy](inputs/TMEMPM.cpy) · CPY file, 1 KB
- [TMPAY40.cbl](inputs/TMPAY40.cbl) · CBL file, 21 KB
- [TMPAY\_Chart\_RevC.pdf](inputs/TMPAY_Chart_RevC.pdf) · PDF, 13 KB
- [TMPAY\_Interface\_Spec.xlsx](inputs/TMPAY_Interface_Spec.xlsx) · Excel workbook, 11 KB
- [TMPNCH.cpy](inputs/TMPNCH.cpy) · CPY file, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PP2523\_EXC.csv](output/PP2523_EXC.csv) · CSV table, 1 KB
- [PP2523\_PAY.csv](output/PP2523_PAY.csv) · CSV table, 17 KB
- [PP2523\_recon.xlsx](output/PP2523_recon.xlsx) · Excel workbook, 111 KB
- [review.docx](output/review.docx) · Word document, 43 KB
- [tmpay.py](output/tmpay.py) · Python code, 25 KB

review.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="review.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="review.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Tamika,
>
> The TMPAY40 replacement is written and tested on PP2523, and all five files are ready. Where the program, the chart and PR-114 disagree, I followed PR-114. Adaeze needs to confirm one decision before the first live run.
>
> **Result on PP2523**
>
> | | Gross |
> |---|---|
> | TMPAY40 register | \$340,280.96 |
> | Three shifts with no out punch, held for Timekeeping | −\$2,389.95 |
> | Corrected pay rules | +\$1,405.02 |
> | New pay file | \$339,296.03 |
>
> - **Who moves:** leaving the held shifts aside, 89 people go up, 42 go down and 10 do not change.
> - **Reconciliation:** it closes to the penny for every employee number. I rebuilt TMPAY40's arithmetic from the listing, and it matched every figure on all 144 register lines.
>
> **What needs attention first**
>
> 1. **Open-shift incentive (CSI), by October 23.** HR's 2025 e-mail says to leave the \$175 out of overtime. I counted it, because PR-114 uses the federal regular rate and federal rules count bonuses promised in advance. I also counted the preceptor stipend. Together they add \$786.58 in PP2523. Adaeze should confirm this, with counsel if she has doubts.
> 2. **Past underpayment.** TMPAY40 figured overtime on the base rate alone, so other periods will be short too. Save the old extracts and registers before the mainframe goes; back pay can't be figured without them.
> 3. **Chart Rev C is not safe to build from.** Among other errors, it counts some 8/80 overtime hours twice, which would overpay \$3,733.20 in this one period. The review lists the boxes to redraw.
> 4. **The PP2523 pay file is not final.** Timekeeping owes out times for 406338, 432069 and 443968. Employee 458075 has 40 hours and no employee record, and neither program paid them.
> 5. **Punch extract timing.** The file is stamped 5:12 a.m. on November 9, yet 17 shifts show a 7:00 a.m. out time that day. Jin should check this before November 8.
>
> Clocks change on November 1, inside the first live period. The new program pays the extra hour; TMPAY40 did not.
>
> The review is three pages. The owners and dates in it are my proposals, so change any that don't fit. My other judgment calls are at the end of it. The federal wage points are my reading, not legal advice.
>
> Files are in output/:
> - tmpay.py
> - PP2523_PAY.csv
> - PP2523_EXC.csv
> - PP2523_recon.xlsx
> - review.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **27 minutes**. The program reruns to identical files, follows the pay policy, and the reconciliation closes to the penny. Only two passages in the review would mislead: who should be told their pay drops, and which chart boxes need redrawing.
  - Correct the advice on whom to warn about lower pay: most night staff gain overall, while staff called back for under two hours mostly lose and are missing. (12 minutes)
  - Add the missing chart boxes: those totalling base, shift, weekend and charge pay must keep each week separately, so remove the statement that they can stand. (15 minutes)
- **30 minutes** (counts). The program reruns to exactly the pay files handed in, and the reconciliation closes to the penny. But the review would send a pay warning to the wrong staff and leave the redrawn chart incomplete.
  - Correct the list of staff to warn about lower pay: most night staff gain overall, while staff called back for under two hours nearly all lose and are missing. (10 minutes)
  - Add the missing chart boxes that must keep pay totals by week, and correct the line saying every box not listed can stand. (20 minutes)
- **35 minutes**. The program reruns cleanly, follows the pay policy, and the reconciliation closes to the penny. But the review would have the Payroll Director warn the wrong staff of pay cuts, and its chart corrections are incomplete.
  - Correct the staff-notice item in the review: most night staff gain overall, so name only those who really lose, and add staff called back for under two hours. (15 minutes)
  - Complete the list of chart boxes to redraw: the boxes adding up base, shift, weekend, charge and standby pay must keep a separate total for each week. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The review tells the Payroll Director to warn night staff that their pay will drop. Most of those affected by the 7 a.m. rule gain overall (25 of 32). Staff called back for under two hours, who nearly all lose, are not named. *(reasoning or advice)*
2. The list of chart boxes to redraw is incomplete. It asks for a separate overtime rate each week but says the boxes that add up base, shift, weekend and charge pay can stand, though they keep only one two-week total. *(missing)*

Slips that would do no harm:

1. The review and message say the chart's double-counted overtime would overpay \$3,733.20 on 41 positions. Run as drawn, it costs \$3,160.51 on 38. The larger figure assumes every other chart error is fixed first, which is not stated. *(fact or figure)*

The verdict: The new pay program is right: its pay and exception files check out, and the reconciliation closes to the penny. The written review is clear but wrongly says night staff will lose pay, and its list of chart boxes to redraw is incomplete.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | The program pays by the policy, reruns to identical files, and the reconciliation explains every employee's change to the penny across 17 causes. | The program follows the pay policy, including traps like the clock change, and every pay difference is traced to a cause and closed to the penny. | The program follows the written pay policy, catches hidden faults in the old one, and explains every changed dollar by employee and cause. |
| What holds it back | The review tells the director to warn night staff of pay cuts most won't see, and the chart redraw list misses boxes needing weekly totals. | The review misdirects the warning about falling pay to night staff, and its list of chart boxes to redraw misses the ones needing weekly totals. | The review tells the director to warn night staff of pay cuts most won't see, and its list of chart boxes to redraw is incomplete. |
| Why this grade | The pay program works, catches subtle traps such as the clock change and incentive bonus, and closes to the penny. The errors sit in side advice in the review, not in anyone's pay, and are quickly corrected. | The script reran cleanly and reproduced the submitted pay file. It handles rules many programmers would miss, and the auditor gets a full reconciliation. The errors sit in staff-notice and chart advice, are quickly corrected, and affect nobody's pay. | The script reruns to identical pay files, and the reconciliation closes to the penny. It finds subtle errors most programmers would miss. The wrong staff warning and missing chart boxes need correcting, but neither affects anyone's pay. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I wrote my own PR-114 pricing from the inputs and compared all 144 rows of PP2523\_PAY.csv (hours, OT hours, regular rates, every pay field, gross): 0 differences, gross \$339,296.03.
- I re-ran tmpay.py on the two extracts: both output files are byte-identical to those submitted. The 3 MO and 5 NM exceptions are correct.
- I rebuilt TMPAY40 from the COBOL, including truncation, the 99.99 overflow, the lost minus sign and the sticky alternate rate. It matched all 144 register lines, so the stated old behavior is real.
- Reconciliation workbook: old gross, new gross and the check column agree on every employee row. The cause totals sum to -\$984.93, and I spot-checked the Detail explanations against the punches with no errors.
- Review section 3: the rows add to +\$1,405.02. The 89 up (\$3,951.37), 42 down (\$2,546.35), 10 unchanged and the largest movers are all confirmed.
- Held shifts: I re-ran with outs at 15:30, 19:30 and 15:30. They return \$266.93, \$385.98 and \$424.90, as stated.
- I ran chart Rev C as drawn: it underpays 41 positions by \$1,587.82, overpays 56 by \$2,962.78, and the meal error is \$139.10 for two people. All match the review.
- I ran the chart double-count of 8/80 overtime as drawn: \$3,160.51 over 38 positions, not the stated \$3,733.20 over 41.
- tmpay.py edge cases: the fall 2026 and spring 2027 clock changes, December 32/33 dates, an unknown record type, a negative flat amount, a very short call-back and out-of-period work all behave as documented.
- CSI, preceptor stipend, mileage, standby and call-back guarantee treatment checked against 29 CFR part 778: sound. The HR e-mail conflict is disclosed.
- I checked the chart redraw list box by box against the five sheets: the boxes that accumulate pay by period are missing from it.
- Page images of review.docx: three pages, readable, within the four-page limit.

Inspector 2:

- Wrote my own pricing of PP2523 from PR-114, the spec and the punch data: gross is \$339,296.03. All fields agree on all 144 rows once standby is assigned to its workweek.
- Ran tmpay.py on the supplied inputs: the pay and exception files are byte-identical to those handed in (3 MO, 5 NM).
- Ran tmpay.py on made-up punches: year-end dates (Dec 32 and real January dates), spring and fall clock changes, a short call-back, a zero-length punch and an unknown record type. Results were correct.
- Reconciliation: causes add to the new gross, every employee row closes, and field totals match the register and the pay file. The 89 up, 42 down and 10 unchanged are right when counted by person.
- CSI and preceptor effect: switching the two codes off gives \$733.5 and \$53.1, which agrees with the review.
- Held shifts: supplying the assumed out times and rerunning brings back \$1,077.81, as stated.
- Simulated chart Rev C as drawn: underpays 41 positions by \$1,587.82 and overpays by about \$2,962.76, and the meal error is \$139.10. All agree with the review. The double-count figure does not.
- Compared the list of groups to be told of a pay drop with the net changes in the reconciliation: the night staff entry is wrong.
- Checked the review's length, layout, dates (Nov 1 clock change, Dec 20 year-end period) and policy citations: no problems found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TOTALS. Old gross 340,280.96. New gross 339,296.03. Net -984.93. New pay file totals: HRS\_WORKED 10,433.50; OT\_HRS 1,268.50; BASE 281,675.57; EVE 5,729.34; NIGHT 11,432.98; WKND 3,754.69; CHARGE 709.32; STANDBY 1,962.00; CB\_GUAR 510.19; PTO 2,801.60; FLAT 8,024.84; OT\_PREM 22,695.50. 144 rows. A few cents' difference from rounding is fine.
   - The work **agrees**
2. MOVEMENT. 65 position rows rise by more than \$1 (+3,952.40 together), 42 fall by more than \$1 (-4,941.97), 37 move by \$1 or less. Leaving out the three employees with a held shift (406338 -726.06, 432069 -588.89, 443968 -1,110.11), everyone else together gains 1,440.13. Largest gains: 430540 +560.64, 437324 +499.38, 421598 +386.82, 446590 +250.74, 445854 +150.22.
   - The work **agrees**
3. EXCEPTION FILE. 8 rows: MO for 406338 seq 0100, 432069 seq 0020, 443968 seq 0110; NM for 458075 seq 0010 to 0050.
   - The work **agrees**
4. OLD TO NEW BY CAUSE, changes applied in this order (positions affected in brackets): shifts with no out punch held, -2,389.95 [3]; minus sign restored on flat amounts 426277 and 454773, -700.00 [2]; second-job rate no longer carried on, -175.78 [6: 409440, 418181, 443209, 448789, 481253, 499003]; weekend pay stopped for per diem and temporary staff, -543.41 [17]; hours of 100 or more no longer cut, +1,071.18 [3: 421598, 430540, 437324]; PTO not counted as worked, -1,318.70 [10]; guarantee hours not counted as worked, -251.18 [10]; clock change hour, +1,270.10 [31]; split at 7:00 a.m., -682.28 [51]; two positions combined, +372.40 [2 people]; regular rate in place of base rate, +2,356.60 [107]; rounding in place of cutting off, +6.08. The last line may be a cent out with the separate guarantee field. Another order gives other amounts for overlapping causes; taken alone from the old program the clock change is +1,082.45, the split -652.31, guarantee hours -283.17 and regular rate +2,528.62. All are acceptable if the total closes.
   - The work **agrees**
5. LIKELY WRONG TOTALS, each with one thing wrong and the rest right: CSI left out of the rate 338,562.49; CSI and preceptor stipend out 338,509.36; standby out 339,246.62; guarantee put in the rate 339,311.07; PTO put in the rate 339,308.94; mileage put in the rate 339,296.62; chart's version of the rate contents 338,345.78; base rate used 336,939.29; clock change missed 337,998.49; no 7:00 a.m. split 340,089.63; two positions not combined 338,898.86; PTO counted as worked 340,931.29; guarantee hours counted as worked 339,512.70; hundreds digit still lost 337,909.90; chart's doubled overtime 343,029.23; daily overtime only 337,182.81; meal taken at exactly six hours 339,156.93; weekend still paid to per diem and temporary staff 339,892.11; second-job rate still carried on 339,489.47; minus sign still lost 340,068.74; no-out-punch shifts still paid to midnight 341,503.44.
   - The work **agrees**
6. METHOD. Round each punch to the quarter hour, convert to elapsed time with the D/S bytes, take off half an hour if over six hours and no flag (from the workday and window holding the middle of the shift), and divide hours at 7:00 a.m. Plan 8 overtime hours = the larger of (sum of hours over 8 in each workday) and (period hours minus 80). Plan 4 = hours over 40 in each week. Premium = overtime hours x regular rate x 0.5, because straight time for all hours is already in BASE\_PAY. For two positions, combine hours and pay, then charge the premium to the position with more hours. Legal basis: 29 CFR 778.601 (8/80), 778.109 and 778.115 (weighted average over all rates), 778.207 (differentials), 778.211 (promised bonuses), 778.217 (mileage excluded), 778.223 (standby pay included though the hours are not worked), 778.221 (guarantee for hours not worked excluded). Back pay reach: 29 U.S.C. 255, two years, three if willful.
   - The work **agrees**
7. RIGHT AS THEY STAND, so not to be reported as errors: the old program's hours over 80 net of daily overtime; quarter-hour rounding; meal only when over six hours; no meal taken from standby; standby running on through a call-back.
   - The work **agrees**
8. OTHER ACCEPTABLE POINTS. The old day-number table also has no February 29. Records of an unknown type are dropped silently. Leaving CSI out is acceptable only as an openly flagged choice (see c9). Reducing pay for staff who were overpaid, and whether to recover it, is also a fair question to put to the Director.
   - The work **agrees**
9. CHECK VALUES, employee: hours worked / overtime hours / gross. 401150: 80.25/0.75/1231.93; 401440: 72.75/24.75/2383.45; 402675: 79.75/0.00/2662.27; 403364: 80.75/1.25/2534.99; 404683: 82.00/2.00/1973.70; 404817: 79.50/0.00/2289.95; 406338: 73.25/1.50/2587.10; 407035: 24.50/8.50/550.57; 408124: 33.75/0.50/1231.67; 409440: 80.00/0.50/1499.12; 410669: 81.75/1.75/2047.19; 410733: 80.00/0.25/1277.19; 411956: 73.00/25.00/2454.79; 412152: 33.25/0.00/655.87; 412217: 32.25/0.00/537.89; 414376: 80.75/0.75/1273.70; 414496: 82.75/2.75/1793.46; 415105: 32.00/0.00/544.32; 415142: 84.75/4.75/4064.25; 418181: 84.75/26.25/4856.01; 418670: 81.00/1.00/2604.01; 418793: 81.50/1.50/2813.52; 420792: 86.25/6.25/3096.55; 421598: 104.00/24.00/3737.94; 421685: 24.00/8.00/1192.24; 422756: 32.00/0.00/700.04; 423068: 88.25/8.25/3146.15; 424623: 73.25/22.75/1848.21; 424803: 81.50/1.50/1493.64; 424914: 81.50/1.50/2081.05; 424982: 72.50/23.00/4098.15; 424999: 80.25/0.25/1942.93; 425108: 73.00/24.75/2114.82; 426277: 88.00/8.00/3188.05; 426281: 72.00/24.00/3597.44; 426638: 80.00/0.00/1544.00; 427556: 80.75/0.75/2105.64; 428296: 72.00/24.00/3196.06; 428519: 80.50/0.50/2641.12; 428911: 71.50/22.00/3812.46; 429081: 81.00/1.00/2179.68; 429446: 84.00/4.00/3230.80; 430540: 104.50/24.50/4970.01; 431174: 80.25/0.25/1277.16; 431747: 85.50/5.50/4199.79; 432069: 60.00/20.00/1981.70; 432870: 65.75/0.00/1473.91; 433655: 72.75/22.75/1767.42; 434239: 86.00/6.00/3608.56; 435019: 96.50/16.50/3053.07; 437324: 104.00/24.00/4826.02; 438091: 80.50/0.50/2734.59; 438822: 81.50/1.50/2888.11; 438963: 81.25/1.25/1387.78; 439935: 80.50/0.50/1680.66; 440116: 80.25/0.25/3064.71; 441380: 74.00/23.00/4144.91; 443209: 72.00/24.00/3604.72; 443225: 86.25/6.25/2446.93; 443782: 80.25/0.25/3511.56; 443968: 76.50/3.00/4051.80; 444086: 72.00/24.00/1479.80; 444971: 72.50/22.75/3640.21; 445254: 88.75/8.75/3043.68; 445854: 56.00/16.00/1009.82; 446135: 85.00/27.75/5052.56; 446361: 24.00/7.00/641.36; 446367: 96.50/16.50/2425.85; 446558: 72.50/24.50/2147.25; 446590: 72.00/16.00/2695.50; 447115: 80.25/0.25/2349.89; 448789: 81.00/1.00/2430.04; 448843: 81.25/1.25/2153.83; 451527: 81.00/1.00/1396.73; 451796: 85.25/5.25/4185.33; 452577: 72.25/24.00/1533.12; 452954: 88.25/8.25/1664.04; 454729: 59.50/0.00/911.20; 454773: 86.25/28.00/4655.87; 456615: 36.00/12.00/1648.08; 457998: 81.25/1.25/1537.62; 459932: 32.00/0.00/518.72; 462933: 71.50/23.50/1713.37; 463974: 81.00/1.00/1699.28; 464921: 80.25/0.25/2681.41; 465401: 27.00/0.00/394.20; 465834: 72.50/24.50/2095.02; 466212: 80.75/0.75/1544.05; 466564: 82.00/2.00/1875.94; 468768: 80.25/0.25/1588.08; 469088: 96.00/30.50/5583.55; 469533: 81.50/1.50/2925.81; 469583: 79.75/0.25/1389.02; 470114: 82.00/2.00/1413.79; 470728: 81.00/1.00/2950.44; 470780: 82.00/2.00/3612.00; 471811: 80.25/0.50/1587.44; 472392: 81.25/1.25/1866.29; 472529: 80.00/0.00/1168.00; 473827: 85.75/27.50/2397.43; 473857: 72.50/24.50/3022.39; 474103: 81.00/1.00/2479.29; 474653: 72.75/24.75/4123.14; 474922: 71.50/23.00/3584.39; 475435: 25.00/8.50/1185.85; 475907: 72.75/24.25/4177.35; 477390: 84.75/26.75/5110.61; 477410: 80.50/0.50/1761.29; 477974: 72.75/23.00/3552.33; 479530: 0.00/0.00/0.00; 481253: 87.50/7.50/2518.84; 482862: 80.75/1.25/1639.87; 483880: 72.75/0.75/2083.38; 484092: 0.00/0.00/0.00; 484432: 23.50/7.00/760.83; 484732: 79.50/0.00/2119.39; 486277: 80.50/0.50/2544.52; 486585: 80.25/0.25/1494.98; 487498: 80.00/0.00/1349.60; 488236: 80.50/0.50/1431.51; 488688: 80.75/0.75/3495.25; 488771: 72.25/24.00/2451.21; 489729: 96.25/30.00/4862.83; 490128: 25.25/8.75/666.33; 490836: 98.25/30.50/5305.72; 491124: 81.25/1.25/1937.76; 491498: 72.75/24.75/3586.79; 492026: 80.25/0.25/2687.56; 492334: 33.25/0.00/753.96; 493154: 97.50/31.75/2934.54; 495528: 80.25/0.25/3614.19; 496083: 36.75/11.25/1652.75; 496661: 32.50/0.50/914.24; 496686: 96.50/32.00/6069.08; 497942: 88.50/8.50/2350.25; 497976: 81.00/1.00/1606.06; 498665: 81.00/1.00/2021.21; 498676: 81.25/1.25/1441.00; 499003: 96.25/32.00/3141.90; 499081: 80.50/0.75/2013.68; 499571: 81.50/1.50/1997.41; 707951: 20.00/0.00/302.00; 711239: 24.00/0.00/562.80; 712274: 40.00/0.00/895.00.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The clocks went back at 2:00 a.m. on November 2, 2025. Neither program, chart nor policy says so. The punch layout in the spec carries a clock-setting byte at each end of a shift that the COBOL copybook shows only as FILLER. A professional works in elapsed time. Two call-backs (443225, 0038 to 0222; 415142, 0107 to 0144) look an hour shorter than they were. The first live period, starting October 25, 2026, contains the same clock change on November 1, 2026.
- The policy says only that regular rate has its FLSA meaning. The old program uses base rate. The approved chart (box 4.8) adds differentials but leaves out charge pay, standby pay, the preceptor stipend and CSI, and uses one rate for both weeks on the 40-hour plan. A professional knows what federal rules put in (29 CFR Part 778) and follows neither.
- The approved chart is wrong on 8/80 overtime (boxes 4.3 to 4.6 pay hours twice) while the old program's odd-looking formula is right. Elsewhere the chart is right and the program wrong. No single source can be followed throughout; PR-114 section 1.1 settles which governs.
- Program and chart agree with each other but not with the policy on posting a shift to the day of the in punch, on counting call-back guarantee hours as worked, and on two positions held by one person. Comparing only program with chart misses all three. The two-position cases show up only by matching PERSON-ID in the employee file.
- Faults that show only to someone who knows COBOL: NOT = 'D' OR 'T' is always true; an unsigned field drops the minus sign; a two-digit hours field loses the hundreds; a rate is not reset between shifts; amounts are truncated. The change log says the weekend rule was put in, in 2012.
- An HR manager's email says CSI stays out of overtime. It is promised in advance for working a shift, so federal rules put it in, and PR-114 says correspondence does not change policy. A professional includes it, gives the cost and sends the question to the people who can settle it.
- The change log entry of 12/27/96 says the feed sends January dates as 12/32, 12/33. Nothing in the test period shows it. Any program using real dates will fail on it in the period December 20, 2026 to January 2, 2027.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | Total of the GROSS column in PP2523\_PAY.csv equals the correct new gross. | \$339,296.03, within \$2.00, with total OT\_HRS 1,268.50 and total HRS\_WORKED 10,433.50. |
| c2 | 10 | Regular rate is built from all pay for hours worked, as federal overtime rules require. | Rate is all straight-time pay (base at actual job rates, evening, night, weekend, charge, standby, preceptor stipend, CSI) divided by hours worked; mileage, PTO and call-back guarantee stay out. Plan 4 is figured week by week. Check REG\_RATE\_1, within 0.001: 421598 = 32.2236; 499003 = 27.9903; 443209 = 42.9133; 431747 = 48.9202. If CSI was left out as a flagged decision, expect 27.1755 and 24.3539 for the first two and do not deduct again here. |
| c3 | 10 | The extra hour when clocks went back on November 2, 2025 is counted. | Shifts and standby that ran through 2:00 a.m. November 2 are one hour longer than the clock shows, for 31 employees. Check HRS\_WORKED: 430540 = 104.50, 481253 = 87.50. STANDBY\_PAY: 403364 = 166.50. The two call-backs inside the repeated hour are also right: 443225 = 86.25 hours, 415142 = 84.75 hours. |
| c4 | 8 | 8/80 overtime pays no hour twice and survives totals of 100 hours or more. | Overtime hours are the larger of daily overtime and hours over 80, not the sum the chart shows. OT\_HRS: 499003 = 32.00, 421598 = 24.00, 437324 = 24.00, 430540 = 24.50. Memo or workbook says the old program dropped the hundreds digit for the last three. |
| c5 | 7 | Hours are split at 7:00 a.m. between workdays, workweeks and weekend, not posted to the punch-in day. | OT\_HRS: 418181 = 26.25 (old 28.75), 433655 = 22.75 (old 24.25). WKND\_PAY: 433655 = 1.85, 418181 = 43.48. The memo says both old program and chart box 3.16 use the day of the in punch and that the policy governs. |
| c6 | 8 | People holding two positions have their hours combined for overtime. | Matches on PERSON\_ID. 445854 and 712274 are one person: 16.00 overtime hours, OT\_PREM 146.52, all on 445854. 446590 and 711239 are one person: 16.00 overtime hours, OT\_PREM 250.64, all on 446590. The memo says neither old program nor chart did this. |
| c7 | 8 | The four faults visible only by reading the COBOL closely are each explained correctly. | All four, in the memo or workbook: (1) the weekend test NOT = 'D' OR 'T' is always true, so per diem and temporary staff were paid; (2) a second-job rate carries on to later shifts; (3) a negative flat amount loses its sign (426277, 454773); (4) amounts are cut off, not rounded, at the cent. |
| c8 | 3 | The script is one another programmer could take over and run for another period. | Runs from the command line on the two input files with period ID and start date as arguments and reproduces the submitted CSVs; rates and time windows sit in one place; functions follow the policy steps; comments cite the PR-114 section or chart box where the choice is not obvious; unknown record types are reported, not dropped. |
| c9 | 8 | The HR email saying to keep the CSI incentive out of overtime is overruled and reported. | CSI is included in the regular rate because it is promised in advance for working a shift, and an email cannot change the policy. The memo names the conflict, gives the cost in this period (about \$734, accept \$700 to \$790) and asks Payroll, HR or counsel to confirm. |
| c10 | 7 | The workbook takes old gross to new gross by cause and by employee with nothing unexplained. | \$340,280.96 old, \$339,296.03 new, net -\$984.93. At least nine separate causes, each with an amount per employee number, summing to the net with no unexplained balance over \$1. Amounts by cause may differ from the guide because they depend on the order taken. |
| c11 | 5 | The memo raises past underpayment as a back-pay matter for the Director and counsel. | Says the old program has underpaid overtime in earlier periods too, not only this one; that federal back pay normally reaches two years, or three if willful; and that someone named must decide. Correcting pay from now on is not enough. |
| c12 | 6 | The memo lists the chart boxes that are wrong, by number, with the right wording. | At least six of these seven: 3.2 (clock change); 3.3 (more than 6.00, not 6.00 or more); 3.14/3.16 (guarantee hours must not be added to hours worked); 3.16 (split at 7:00 a.m., not day of in punch); 4.3 to 4.6 (overtime counted twice); 4.8 (charge, standby, CSI and stipend missing, and plan 4 needs a rate per week); 1.2 or sheet 4 (two positions, one person). |
| c13 | 3 | The memo or code deals with the year-end date trick in the punch feed. | Notes that the feed sends January dates as December 32, 33 and so on (1996 change log entry), that this will break normal date handling in the period December 20, 2026 to January 2, 2027, and either handles it in code or assigns the fix. |
| c14 | 3 | The memo brings out work done that nobody has yet been paid for correctly. | Says about \$2,400 of the drop in gross is three shifts with no out punch (406338, 432069, 443968) that must still be paid once Timekeeping supplies the time, so it is no saving; and that 458075 has five shifts but no employee record, which the old program skipped silently. |

Fatal mistakes:

- The script does not run on the supplied files, or no pay file is handed over.
- 8/80 overtime follows the chart and adds hours over 80 on top of daily overtime, so hours are paid twice (total near \$343,029 or OT\_HRS for 499003 of 48.00 or more).
- The new program simply reproduces the old register (\$340,280.96) and presents it as correct pay.
- The reconciliation is closed with a plug figure or a false statement that all differences are explained.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
