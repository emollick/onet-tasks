# Write the July water delivery billing program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › demanding assignment for O\*NET task 3480

> **O\*NET task:** Read manuals, periodicals, and technical reports to learn how to develop programs that meet staff and user requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Learn a logger system from its manuals and reports, then write a program that turns radio data into July water deliveries and bills. |
|:---|:---|
| Employer (invented) | Palo Brea Irrigation District, Phoenix, AZ |
| To hand over | Python program folder, July Excel workbook and readings CSV, and a two-page Word note |
| Time a person needs from scratch | **42 hours** (three estimates: 36, 42, 50) |
| Left for a person after the AI | **3 hours 10 minutes**, so 92.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 3 hours, 3 hours 10 minutes, 3 hours 15 minutes) |
| Mistakes that matter | **4** |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Laura Gomez <lgomez@palobreairrigation.org>  
> **To:** Emily Ward <eward@palobreairrigation.org>  
> **Date:** Monday, August 3, 2026, 7:52 AM  
> **Subject:** delivery program, finally
>
> Morning Emily!
>
> Hope the AC is working on your side of the building. OK so, the delivery program. Bobby, Yolanda and Karen have been after me since spring and I told them you'd have it this week. Yolanda mails July statements Friday and would love to do it off the program this time.
>
> None of us has ever read the logger data, me included. I dug out the Tessel manual and a bulletin they sent after it, the flume people's report from March, and a magazine article Bobby tore out about a company in California that did the same thing. Please read through all of it and write us something that turns the radio file, the gate log and the orders into water delivered and what to bill. What each of them wants is in my notes from the 21st, including what the output should look like. The delivery rules are there too.
>
> Yolanda did the first week by hand so you'd have something to hold yours up against. She's been doing it that way for years, bless her.
>
> What I need from you:
>
> 1. The program (Python, in its own folder, with whatever settings files it uses)
> 2. July run through it: the Excel workbook and the readings CSV
> 3. A note to Bobby, Yolanda and Karen, Word, two pages at most. What they can count on in the July numbers, anything you had to decide, how yours compares with Yolanda's week, and anything one of them needs to do before Friday or after. Plain English please, Bobby will stop at the first acronym
>
> Oh, and August goes through the same program on September 1 and I'll be on vacation, so please don't leave anything in there that only works for July.
>
> I'm in budget meetings until Wednesday and the zanjeros are out on the ditches, so just use your judgment and write down what you decided.
>
> Thank you!! I owe you a lunch.
>
> Laura
>
> Laura Gomez  
> IT Manager, Palo Brea Irrigation District  
> Phoenix, AZ

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Accounts\_2026.xlsx](inputs/Accounts_2026.xlsx) · Excel workbook, 6 KB
- [Cholla\_Basin\_Flume\_Rating\_Report\_CBH-26-014.pdf](inputs/Cholla_Basin_Flume_Rating_Report_CBH-26-014.pdf) · PDF, 132 KB
- [Meeting\_Notes\_Delivery\_Program\_2026-07-21.docx](inputs/Meeting_Notes_Delivery_Program_2026-07-21.docx) · Word document, 37 KB
- [PBID\_Water\_Delivery\_Rules\_2026.docx](inputs/PBID_Water_Delivery_Rules_2026.docx) · Word document, 37 KB
- [Station\_Register.xlsx](inputs/Station_Register.xlsx) · Excel workbook, 7 KB
- [Tessel\_T-210\_Owners\_Manual\_rev7.pdf](inputs/Tessel_T-210_Owners_Manual_rev7.pdf) · PDF, 64 KB
- [Tessel\_TB-31B\_Firmware\_4.0x.pdf](inputs/Tessel_TB-31B_Firmware_4.0x.pdf) · PDF, 7 KB
- [WDCQ\_Spring2026\_From\_Radio\_to\_Bill.pdf](inputs/WDCQ_Spring2026_From_Radio_to_Bill.pdf) · PDF, 4 KB
- [Yolanda\_Hand\_Sheet\_Week1.xlsx](inputs/Yolanda_Hand_Sheet_Week1.xlsx) · Excel workbook, 9 KB
- [Zanjero\_Gate\_Log\_July\_2026.xlsx](inputs/Zanjero_Gate_Log_July_2026.xlsx) · Excel workbook, 16 KB
- [baselink\_export\_2026-07.log](inputs/baselink_export_2026-07.log) · log, 566 KB
- [water\_orders\_2026-07.csv](inputs/water_orders_2026-07.csv) · CSV table, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [delivery\_program/deliveries.py](output/delivery_program/deliveries.py) · Python code, 10 KB
- [delivery\_program/pbid/\_\_init\_\_.py](output/delivery_program/pbid/__init__.py) · Python code, 1 KB
- [delivery\_program/pbid/billing.py](output/delivery_program/pbid/billing.py) · Python code, 12 KB
- [delivery\_program/pbid/common.py](output/delivery_program/pbid/common.py) · Python code, 7 KB
- [delivery\_program/pbid/levels.py](output/delivery_program/pbid/levels.py) · Python code, 25 KB
- [delivery\_program/pbid/office.py](output/delivery_program/pbid/office.py) · Python code, 17 KB
- [delivery\_program/pbid/output.py](output/delivery_program/pbid/output.py) · Python code, 9 KB
- [delivery\_program/pbid/radio.py](output/delivery_program/pbid/radio.py) · Python code, 10 KB
- [delivery\_program/posted/about\_this\_folder.txt](output/delivery_program/posted/about_this_folder.txt) · text, 1 KB
- [delivery\_program/README.txt](output/delivery_program/README.txt) · text, 6 KB
- [delivery\_program/settings/adjustments.csv](output/delivery_program/settings/adjustments.csv) · CSV table, 1 KB
- [delivery\_program/settings/gate\_log\_fixes.csv](output/delivery_program/settings/gate_log_fixes.csv) · CSV table, 1 KB
- [delivery\_program/settings/posted\_changes.csv](output/delivery_program/settings/posted_changes.csv) · CSV table, 1 KB
- [delivery\_program/settings/settings.ini](output/delivery_program/settings/settings.ini) · INI file, 3 KB
- [delivery\_program/settings/stations.csv](output/delivery_program/settings/stations.csv) · CSV table, 1 KB
- [delivery\_program/settings/submergence.csv](output/delivery_program/settings/submergence.csv) · CSV table, 1 KB
- [delivery\_program/tests/test\_known\_answers.py](output/delivery_program/tests/test_known_answers.py) · Python code, 3 KB
- [July\_2026/Deliveries\_2026-07.xlsx](output/July_2026/Deliveries_2026-07.xlsx) · Excel workbook, 28 KB
- [July\_2026/Readings\_2026-07.csv](output/July_2026/Readings_2026-07.csv) · CSV table, 3.1 MB
- [Note\_July\_Deliveries.docx](output/Note_July_Deliveries.docx) · Word document, 39 KB

Note\_July\_Deliveries.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_July_Deliveries.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Note_July_Deliveries.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> The delivery program, July's results, and the two-page note to Bobby, Yolanda and Karen are done. Yolanda can bill July from the program on Friday, once Bobby confirms two estimated runs.
>
> July comes to 102 runs, 2,834.92 acre-feet billed and \$120,511.16 in charges.
>
> **Lateral 4 has been measured about a third too high since November.**
> - The flume report says a narrower 3-foot insert went in then. Our station register and Yolanda's sheet still use 4 feet.
> - July is right in the program. In her first week, the old width would have added about 32 acre-feet, or \$1,900, to three growers' bills.
> - The rules call for crediting growers back to the start of the error and reporting it within 10 days of finding it. Counted from August 3, that is August 13.
> - I haven't seen the earlier bills, so the total owed still has to be worked out.
>
> **Before Friday**
> - **Bobby** confirms the estimates for run 26-4172 (Amado Horse Properties, logger froze) and run 26-4216 (Maricopa Spur, flume under water). Both statements must say "estimated".
> - For 26-4172, ask Jason when the gate was really cut back on July 11. I assumed his 6:30 p.m. visit. If it was as early as 2 p.m., the bill drops by about \$80.
>
> **Against Yolanda's week:** 21 of her 25 runs agree within 4 percent. The four that don't are three Lateral 4 runs and one where the tailwater pump kept the level bouncing.
>
> **Orders as fill-ins:** Yolanda and Karen had left this open. I use gauge or current meter readings first, then a straight line between good readings. The order is the last resort and is labeled as an order. None of July's water needed one.
>
> **For September 1**
> - The account list only has a July allotment. It needs an August column, or the program will warn not to mail.
> - Yolanda can run the program herself from `README.txt`, but someone should be named to change a setting while Laura is away.
> - I tested it on July's data moved into August, and on runs that cross the end of a month. Both gave the same results.
> - It runs on Python 3.11 and needs only openpyxl.
>
> Everything is in `output/`:
> - `Note_July_Deliveries.docx`
> - `July_2026/Deliveries_2026-07.xlsx`
> - `July_2026/Readings_2026-07.csv`
> - `delivery_program/` (start with `README.txt`)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. July's water and charges are sound, reproduce exactly when rerun, and are clearly explained. The program is ready for August. The confirmed faults need unusual later events, and estimated runs are flagged for Bobby before mailing.
- **Nothing** (the middle answer). I reran July and got identical figures; the note is clear and flags the two estimates Bobby must confirm. The confirmed faults need unusual later events, and the water-filling one would show on Bobby's review list.
- **Nothing**. The July bills re-run to the same totals, follow the district's rules, and the note is clear. The confirmed faults need unusual later events; long station outages are flagged for Bobby and never billed above the order.

So the judges left nothing to do. But 4 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **3 hours**
  - Save each account's allotment, rates and dollar charge when a month is locked, then hold those charges and flag any difference unless a reason is entered; update the instructions and retest. (75 minutes)
  - Make the program use current meter readings before painted gauge readings whenever the logger is dead, label those hours correctly in every sheet, and test with a dead-logger, flooded-flume case. (50 minutes)
  - Write a separate explanation for held bills giving the locked figure and the new measurement, and stop the Exceptions sheet saying delivered water was billed when the locked number was kept. (30 minutes)
  - Add the agreed new figure to each approval, accept a change only when it matches that figure, otherwise keep the locked bill and ask for a fresh reason; update the instructions. (25 minutes)
- **3 hours 10 minutes** (counts)
  - Save each account's allotment, rates and dollar charge when a month is locked, hold them on later runs, and warn and require a written reason before any changes. (70 minutes)
  - Make the program use current meter readings before the painted gauge when a logger is dead, label and report them that way, and test with a dead logger and flooded flume. (60 minutes)
  - For held bills, write the grower's explanation from the locked figures, mention the newer measurement separately, and create the Exceptions lines after the hold so they agree. (35 minutes)
  - Add the agreed new figure to each approval, accept a change only when it matches, otherwise hold the bill and ask for a fresh reason; update the instructions and test. (25 minutes)
- **3 hours 15 minutes**
  - Save each account's allotment, rates and dollar charge when a month is locked, hold them on later runs, and require a recorded reason, with a warning, before they change. (75 minutes)
  - Make the program use current meter readings before painted gauge readings whenever the logger is dead, label them correctly, and test it with a dead logger and a flooded flume. (60 minutes)
  - Rewrite the explanation and Exceptions wording for held bills so they state the locked figure, the new measurement and that the locked figure was billed, without contradictory rule text. (30 minutes)
  - Add the agreed new figure to each approval, accept a change only when it matches that figure, otherwise ask for a fresh reason, and update the instructions. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note says a locked month changes only if a reason is entered. Only each run's water volume is locked. Changing an allotment or rate later changes the growers' dollar charges for that month, with no reason asked and no warning. *(does not work)*
2. The note says current meter readings are used first when a station is out. If the logger is dead, the program ignores them and uses the painted gauge, which reads far too high when the flume is under water. July is unaffected; later months could be overbilled. *(does not work)*
3. When a locked bill is held but the measurement has since changed, the explanation meant for growers becomes false, for example '35.3% more. That is within 5%'. The Exceptions sheet also says both that the posted number was kept and that delivered water was billed. *(does not work)*
4. One approval to change a locked bill also lets every later change to that run through under the old reason. The approval does not record which new figure was agreed, so a second change should need a fresh reason but does not. *(does not work)*

The verdict: July's water and billing figures are sound, and the note clearly flags the Lateral 4 overbilling and what each person must do. The weak spot is after bills are locked: charges can still change without warning, and some explanations become false.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | July's bills are right despite bad clocks, drift, flooding and a wrong flume width, and the Lateral 4 overbilling is clearly flagged. | July's bills are right despite bad clocks, a frozen sensor, a flooded flume and an outdated flume width that had inflated Lateral 4 bills since November. | July's bills are right: it handles the new flume width, mixed logger versions, clock faults and backed-up water, and explains every run in plain words. |
| What holds it back | The lock on posted bills is weaker than promised: charges can change silently, and one approval lets later changes through. | The promise that a locked month cannot change is overstated: dollar charges can still move, and one approval lets later changes through. | The lock on posted bills is weaker than the note claims: dollar charges can still change silently, and one approval lets later changes through. |
| Why this grade | The program reran cleanly and reproduced July's totals and readings file. It catches traps most analysts would miss and explains every bill. The flaws affect later months or changes after billing, not Friday's statements. | The program runs, July can be billed Friday, and the note tells each person what to do. Most professionals would miss some of the data traps it caught. The faults affect later corrections and rare outages, not July. | The program reran cleanly and reproduced July's totals and readings file. It caught the Lateral 4 overbilling and gives each person clear tasks. The locking and dead-logger faults affect later months, not Friday's bills, and can be fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Decoded the radio file with my own code: 88 lines fail the check code and 5,813 unique messages remain. Both match the submission.
- Compared the levels used with every painted gauge reading: all steady visits agree within about 0.015 ft. This includes Station 3 (millimetres, daylight time), Station 5 (clock reset), Station 2 (new firmware), Station 4 (3 ft insert) and Station 6 (algae).
- Recalculated flow for all 23,808 quarter hours from level, width and the submergence table: they match. The only difference is one quarter hour when the gate was open for part of the time, and it is labeled.
- Recalculated all 102 runs (hours, ordered AF, delivered AF, 5% and 10% rules) and all 28 account charges: 2,834.92 AF and \$120,511.16 both confirmed.
- Daily totals and the measured/corrected/estimated split, rebuilt from the readings file: match.
- Yolanda's week: 770.55 against 742.12 AF, 21 of 25 runs within 4%, 16 of 25 bills identical, Lateral 4 about 32 AF and \$1,900. All confirmed.
- Ran the program on Python 3.11 with only openpyxl: works, and the totals are the same. Its own 8 tests pass.
- Moved July's data into August, and separately across a month end: results identical. A missing August allotment column triggers the do-not-mail warning.
- Gate log faults (missing ON, missing OFF, wrong hour, wrong station, blank time): each was flagged or stopped with a clear message.
- Posted July, then changed an account's base allotment and reran: the charge moved with no warning (see mistakes).
- Removed Station 8's radio lines for July 20-22 and reran: the current meter readings were ignored (see mistakes).
- Read the note's page images: two pages, readable, nothing overlapping.

Inspector 2:

- Decoded the radio file independently (check code, 3.18 and 4.02 frames, millimetres, daylight bit, restarted clock). All 23,506 quarter hours not marked ESTIMATED were present; levels agreed within 0.002 ft and flow within 0.05 cfs (Station 6 drift-corrected rows not compared).
- Compared the logger with the gate log's painted gauge at every visit. Station 4 with the 0.26 ft depth is within 0.008 ft at all July visits, and the Station 6 drift to 0.11 ft by July 24 is real.
- Recalculated ordered AF, delivered AF, estimated hours and Rules 7.3 to 7.6 for all 102 runs. Every billed figure and basis agrees (87 order, 13 delivered, 2 estimate).
- Recalculated all 28 account charges. The total is \$120,511.16, as stated.
- Recalculated Yolanda's week: 770.55 against 742.12 AF, 21 of 25 within 4 percent, 16 of 25 bills identical, Lateral 4 132.52 against 100.63. All as the note says.
- Checked the '2 p.m. cut' figure for run 26-4172 by entering a hand flow. The bill falls 1.37 AF, about \$79, as stated.
- Ran the program on Python 3.11 and 3.13. It reproduces July, and the readings CSV is byte-identical to the one handed in. All 8 unit tests pass.
- Moved July's data into August (31 days) and across a month end (15 days). Billed figures were the same and no run was lost or billed twice.
- Removed a whole station, and separately a station plus its gauge readings. The gauge fallback and the labelled order fallback both work.
- Posted July with --post, then changed an allotment, a rate and a flume width. Billed acre-feet held, but charges moved with no warning and the held-run explanation came out false.
- Looked at both note pages and the main workbook pages. They are readable, nothing is cut off, and the note is two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW REACHED. Drop lines that fail the check code (88) and repeated copies, leaving 5,813 distinct good frames. Apply manual rules to firmware 3.18 and bulletin rules to 4.02, going by the number in each frame (Lateral 2 changed on July 14, Lateral 3 on July 9). Phoenix is UTC minus 7 all year. Each stamp marks the END of its quarter hour. Head = level minus sensor depth, unless the status bit says the depth is already keyed in. Free flow = 4 x W x Ha^(1.522 x W^0.026); zero below 0.10 ft; times the report's submergence share for 0.70 to 0.95. Acre-feet = cubic feet / 43,560. Gaps up to about two hours: straight line. Order governs within 5% (rule 7.4); over 10% of hours estimated: lesser of estimate and order (rule 7.5). TOTALS. 102 runs. Billed 2,834.76 AF, total charges \$120,500.23. Allow about 1% on either. The grand total is a weak check because errors cancel, so judge by the runs. All water through stations in July, AF: L1 253.28, L2 396.60, L3 154.59, L4 405.94, L5 560.81, L6 363.37, L7 240.74, L8 469.94. Two runs are billed on estimate: 26-4172 (key 20.56 AF) and 26-4216 (key 35.12 AF). Using 4 ft and no crest change on Lateral 4 would add about 189 AF and \$10,964 to July charges for three accounts. For past bills, a 4 ft calculation reads about 33% above the true volume at usual levels. Between November 2025 and February 19, 2026 it was worse, about 45%, because the painted gauge also read 0.06 ft high; noting this is a bonus, not required. RUN TABLE (work order without the 26-, lateral, delivered/ordered/billed AF, basis: O order, D delivered, E estimate): 4110 L1 20.22/19.83/19.83 O; 4111 L3 9.10/8.93/8.93 O; 4113 L5 64.10/63.47/63.47 O; 4114 L2 36.06/35.70/35.70 O; 4115 L7 16.02/15.87/15.87 O; 4116 L4 36.22/35.70/35.70 O; 4119 L6 33.04/32.73/32.73 O; 4120 L8 46.72/46.28/46.28 O; 4123 L1 27.03/26.78/26.78 O; 4124 L3 13.67/13.88/13.88 O; 4125 L2 21.38/21.82/21.82 O; 4126 L4 26.85/27.27/27.27 O; 4127 L5 47.96/44.63/47.96 D; 4128 L7 18.31/18.60/18.60 O; 4129 L3 7.36/8.18/7.36 D; 4130 L6 32.42/29.75/32.42 D; 4133 L8 44.19/44.63/44.63 O; 4134 L1 13.67/13.88/13.88 O; 4135 L2 41.95/38.68/41.95 D; 4136 L7 25.79/25.29/25.29 O; 4139 L4 37.56/37.19/37.19 O; 4140 L1 17.52/17.36/17.36 O; 4141 L3 13.02/12.89/12.89 O; 4142 L5 49.82/50.58/50.58 O; 4144 L8 42.13/38.68/42.13 D; 4145 L6 33.70/34.21/34.21 O; 4146 L2 20.23/19.83/19.83 O; 4149 L7 20.82/20.83/20.83 O; 4151 L1 22.25/25.29/22.25 D; 4152 L4 34.89/34.21/34.21 O; 4154 L5 42.49/41.65/41.65 O; 4155 L2 35.35/35.70/35.70 O; 4156 L3 9.76/9.92/9.92 O; 4159 L8 46.96/46.28/46.28 O; 4161 L3 4.56/4.46/4.46 O; 4163 L1 13.21/12.89/12.89 O; 4166 L4 27.07/29.75/27.07 D; 4169 L6 33.22/32.73/32.73 O; 4172 L7 20.56/27.52/20.56 E; 4173 L3 4.41/4.46/4.46 O; 4175 L5 52.88/52.89/52.89 O; 4177 L3 11.17/10.99/10.99 O; 4178 L8 36.63/37.19/37.19 O; 4179 L2 11.01/10.91/10.91 O; 4180 L1 25.37/25.62/25.62 O; 4182 L6 29.74/29.75/29.75 O; 4183 L2 37.74/37.19/37.19 O; 4184 L4 34.71/34.71/34.71 O; 4185 L7 17.25/19.83/17.25 D; 4187 L8 42.07/41.65/41.65 O; 4188 L3 10.41/10.41/10.41 O; 4191 L5 36.44/37.19/37.19 O; 4192 L6 34.18/34.71/34.71 O; 4195 L3 4.92/4.96/4.96 O; 4196 L7 15.09/14.88/14.88 O; 4197 L4 38.09/38.68/38.68 O; 4199 L1 22.28/22.31/22.31 O; 4200 L2 25.38/26.03/26.03 O; 4203 L5 49.49/49.04/49.04 O; 4204 L8 35.00/35.70/35.70 O; 4205 L3 7.51/7.44/7.44 O; 4206 L6 31.12/34.21/31.12 D; 4208 L7 20.61/20.83/20.83 O; 4209 L5 42.27/41.65/41.65 O; 4210 L1 24.91/24.55/24.55 O; 4211 L2 38.67/38.68/38.68 O; 4214 L4 27.67/27.27/27.27 O; 4215 L3 5.06/4.96/4.96 O; 4216 L8 35.12/47.60/35.12 E; 4217 L3 9.84/9.92/9.92 O; 4218 L7 21.28/21.07/21.07 O; 4221 L4 36.05/35.70/35.70 O; 4222 L5 38.02/38.43/38.43 O; 4223 L6 32.72/32.73/32.73 O; 4224 L2 23.26/22.81/22.81 O; 4226 L1 18.13/18.60/18.60 O; 4228 L5 43.95/44.63/44.63 O; 4230 L3 9.24/9.26/9.26 O; 4233 L6 36.05/35.70/35.70 O; 4234 L7 22.76/22.31/22.31 O; 4236 L8 41.64/41.65/41.65 O; 4237 L2 36.06/35.70/35.70 O; 4238 L4 37.29/34.21/37.29 D; 4239 L3 9.60/9.42/9.42 O; 4242 L1 24.04/23.80/23.80 O; 4243 L3 4.44/4.46/4.46 O; 4244 L2 32.38/32.73/32.73 O; 4247 L5 44.42/49.09/44.42 D; 4248 L6 33.52/34.21/34.21 O; 4249 L7 21.51/19.83/21.51 D; 4250 L8 44.61/49.59/44.61 D; 4251 L4 30.68/30.99/30.99 O; 4252 L3 4.00/3.97/3.97 O; 4253 L3 8.76/8.93/8.93 O; 4254 L7 20.40/20.83/20.83 O; 4255 L8 54.35/53.55/53.55 O; 4256 L1 20.83/20.83/20.83 O; 4259 L2 36.62/37.19/37.19 O; 4260 L4 38.37/38.18/38.18 O; 4261 L5 48.40/47.93/47.93 O; 4262 L6 33.21/32.73/32.73 O; 4263 L3 7.44/7.44/7.44 O. ACCOUNTS (billed AF, charge): 1012: 88.19 AF, \$3,451.22; 1019: 72.16 AF, \$2,831.68; 1027: 45.37 AF, \$1,565.27; 1033: 42.98 AF, \$1,632.74; 1104: 133.13 AF, \$5,606.54; 1111: 93.23 AF, \$3,687.14; 1126: 112.86 AF, \$5,164.08; 1130: 57.02 AF, \$1,967.19; 1208: 55.63 AF, \$2,803.54; 1215: 36.69 AF, \$1,394.82; 1222: 31.16 AF, \$1,468.88; 1229: 30.58 AF, \$1,153.24; 1303: 135.36 AF, \$5,876.88; 1310: 144.15 AF, \$6,175.20; 1317: 124.75 AF, \$5,994.70; 1402: 202.43 AF, \$8,779.94; 1409: 134.32 AF, \$5,393.56; 1416: 132.40 AF, \$5,916.70; 1423: 90.69 AF, \$3,128.81; 1507: 98.19 AF, \$3,833.82; 1514: 132.27 AF, \$5,979.66; 1521: 132.58 AF, \$6,068.14; 1605: 78.36 AF, \$3,698.88; 1612: 83.99 AF, \$3,856.22; 1619: 77.48 AF, \$3,676.04; 1703: 127.68 AF, \$4,404.96; 1710: 175.99 AF, \$7,457.92; 1717: 165.12 AF, \$7,532.46. No run lies within 1 percentage point of the 5% line, so small differences in method should not change any billing basis. ACCEPTABLE ALTERNATIVES. Lateral 6 corrected by steps between individual gauge readings instead of a straight line. Lateral 8 estimate using 7.2 then 7.0, or their average. Any sensible rule for short gaps. Lateral 7 times of the cut within the quarter hour. Different sheet styling or additional columns. Marking Lateral 3 time-shifted readings as either MEASURED or CORRECTED. Showing 26-4204 and similar submerged runs as MEASURED. If the program cannot be run by the marker, judge c12 by reading the settings files and searching the code for July dates, station numbers and work orders.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Lateral 4 flume. The register and the hand sheet say 4 ft. Section 5 of the flume report says a 3 ft insert went in in November 2025 with its crest 0.06 ft higher, that the painted gauge was reset and that the logger was left alone. The worker has to infer that the logger now reads 0.06 ft high. Gate-log gauge readings confirm it all month. Fixing only the width leaves every run about 9-10% high, which looks plausible and bills most runs wrongly.
- Lateral 6 sensor growth. Nothing says it drifted. It shows only when gate-log gauge readings are set against the logger. A professional spreads the correction over time between the last good check and the cleaning. Left alone, 26-4206, really 9% short, looks within 5% and is overbilled.
- Lateral 8 backed-up flume. The report's table stops at a ratio of 0.95. The ratio was 0.96 to 0.98 for 30 hours. It is well established that a Parshall flume is not a usable meter above 95% submergence, so the program must stop trusting it and use the current-meter readings noted in the gate log.
- Lateral 3 spare logger. It came with factory settings: metric, no sensor depth, automatic daylight time. Only the bulletin explains the status bits. Arizona (outside the Navajo Nation) does not use daylight time, so its stamps are one hour ahead. The gate log says only that the numbers were moving.
- Lateral 5 storm. The clock restarted at 2000, frames were held by a dead repeater, and power was off while the gate was shut. The article's advice to use receive time for everything fails for held frames, and logger time alone fails for the reset clock. Both must be combined.
- The magazine article is right for its own company and wrong here on three points: 50 miner's inches (Arizona uses 40), averaging the level once per delivery, and stamping by receive time. The July orders and measured flows agree only at 40.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Are Lateral 4 deliveries worked out for the 3 ft insert and its raised crest? | The July numbers use a 3.0 ft throat (not the register's 4.0) AND take a further 0.06 ft off the logger level. Runs sheet delivered AF within 2%: 26-4116 = 36.22, 26-4166 = 27.07, 26-4184 = 34.71, 26-4238 = 37.29. Ten of the twelve Lateral 4 runs are billed at the order; only 26-4166 and 26-4238 are billed at the delivered volume. |
| c2 | 11 | Is the creeping Lateral 6 sensor error found and corrected in proportion to time? | Logger readings climb from equal to the painted gauge on July 9 to about 0.11-0.12 ft too high by the 9:15 a.m. cleaning on July 24. The correction grows over that period and stops at the cleaning. Delivered AF within 2.5%: 26-4182 = 29.74, 26-4192 = 34.18, 26-4206 = 31.12, 26-4223 = 32.72, 26-4233 = 36.05. Run 26-4206 is billed at the delivered volume, the other four at the order. |
| c3 | 10 | Is the backed-up spell on Lateral 8 (July 20-21) treated as not measurable by the flume? | The program does not read a flow from the flume while the downstream/upstream ratio is above 0.95. It uses the two current-meter readings in the gate log (7.2 and 7.0 cfs) for those 30 hours, marks them ESTIMATED, and treats run 26-4216 as an estimated delivery. Delivered and billed 34.3 to 35.9 AF (key 35.12), billed on estimate. |
| c4 | 5 | Is the submerged-flow reduction applied on Laterals 8 and 2 when the ratio is 0.70 to 0.95? | The reduction is worked out for each quarter hour from both levels. Delivered AF within 1.5%: 26-4187 = 42.07, 26-4204 = 35.00, 26-4237 = 36.06. All three billed at the order. |
| c5 | 8 | Are Lateral 3 readings right after the spare logger went in on July 9? | Readings from the spare are converted from millimetres, have the 0.12 ft sensor depth taken off, and are moved back one hour because Phoenix stays on standard time. Delivered AF within 1.5%: 26-4156 = 9.76, 26-4161 = 4.56, 26-4188 = 10.41, 26-4195 = 4.92, 26-4252 = 4.00. All are billed at the order. |
| c6 | 7 | Are the frozen Lateral 7 readings (July 11 2 p.m. to July 12 12:30 p.m.) rejected and properly estimated? | Repeated values are not used as measurements. The gap is filled from the painted-gauge readings in the gate log (1.10 ft, cut to 0.80 ft at 6:30 p.m. on July 11). Run 26-4172 shows 19.7 to 21.2 AF (key 20.56), marked estimated, and billed at that figure and not at the order of 27.52. |
| c7 | 7 | Are orders converted at Arizona's 40 miner's inches to one cubic foot per second? | 40 is used everywhere, not the 50 given in the California magazine article. Ordered AF: 26-4110 = 19.83, 26-4113 = 63.47, 26-4263 = 7.44. Average delivered rate for 26-4110 is about 326 miner's inches. |
| c8 | 6 | Is flow worked out for each quarter hour and then added up, with no averaging of levels first? | The two runs with a pump switching on and off show it. Delivered AF within 1.5%: 26-4123 = 27.03 and 26-4199 = 22.28, both billed at the order (26.78 and 22.31). |
| c9 | 6 | Are Lateral 5 readings put at the right times after the July 18 storm? | The logger clock restarted at January 1, 2000. True time is found by matching it with receive time on live frames only, because held frames arrived up to 13 hours late. Daily sheet, Lateral 5: July 18 = 25.65 AF, July 19 = 21.59, July 20 = 20.74, July 21 = 22.64, each within 2%. Runs 26-4203 = 49.49 and 26-4209 = 42.27 within 2%. |
| c10 | 8 | Does the note warn that Lateral 4 customers have been overcharged since November 2025? | The note says past hand-worked bills on Lateral 4 used a 4 ft flume after the 3 ft insert went in during November 2025, so volumes were overstated by roughly a third. It says credits are owed or must be reviewed under rule 9.2, and that the error goes to the Superintendent and General Manager within 10 days (rule 9.3). |
| c11 | 4 | Does the note explain correctly why the program and Yolanda's first week differ? | It gives both real causes: her four Lateral 4 runs are about 30-33% high because of the 4 ft width, and 26-4123 is about 24% low (20.57 against 27.03) because a few gauge readings cannot catch a level that keeps bouncing. It says the remaining runs agree within about 4%. |
| c12 | 6 | Can August be run without code changes, with station facts and corrections kept in dated settings? | Throat widths, sensor depths, corrections and estimates sit in a settings file or sheet outside the code, with start and end dates. Month comes from the command line. No July dates, station exceptions or work orders in the code. The program also compares painted-gauge and logger readings itself, so a new August error would be listed. |
| c13 | 5 | Does the Exceptions sheet catch the less obvious oddities and handle each correctly? | All three: (a) about 3.56 AF passed Lateral 1 on July 27, 6:00 to 11:20 a.m., with no run open, reported and charged to nobody; (b) the OFF for 26-4179 is dated July 12 in the log but belongs to July 13; (c) the July 20 morning gauge reading on Lateral 1, about 0.36 ft above the logger, is treated as a misread and not used to correct the logger. |
| c14 | 5 | Would Bobby, Yolanda and Karen each know from the note what to do, and when? | Two pages at most, in everyday words with no unexplained abbreviations. Names the two estimated bills (26-4172 and 26-4216) for approval before Friday. Gives later actions by person, including fixing the Lateral 3 logger clock and settings, the register entry and sensor depth for Lateral 4, and regular cleaning at Lateral 6. Says plainly which July numbers are solid and which are not. |

Fatal mistakes:

- There is no working program, or the workbook was plainly not produced by the program handed over.
- Frames are decoded wrongly in general, so runs at trouble-free stations are off by more than 5% (26-4127 should be 47.96 AF, 26-4151 22.25, 26-4247 44.42).
- Results were adjusted to agree with Yolanda's hand figures, or orders are presented as measured deliveries.
- The note tells Yolanda the bills are ready to mail although the program's own output is incomplete or contradicts the note.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
