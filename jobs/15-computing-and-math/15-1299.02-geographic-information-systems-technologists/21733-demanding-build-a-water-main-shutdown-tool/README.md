# Build a water main shutdown tool

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 21733

> **O\*NET task:** Design, program, or model Geographic Information Systems (GIS) applications or procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a script that tells dispatchers which valves to close in a main break, test it on ten breaks, and choose which broken valves to repair. |
|:---|:---|
| Employer (invented) | Longleaf Water Service Company, Raleigh, NC |
| To hand over | Python script, Excel workbook and two-page Word memo |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 36) |
| Left for a person after the AI | **80 minutes**, so 96.3% of a person's time is saved (three judges: 65 minutes, 80 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Debra Dixon, Asset Information Manager  
> **To:** Noah Harper, GIS Technologist  
> **Date:** Monday, November 16, 2026, 8:12 AM  
> **Subject:** Shutdown tool for Dispatch, and the valve repair list
>
> Noah,
>
> Two jobs on the Holland Mill system. I need both by Friday.
>
> **1. The tool.** When a main breaks at night, Adam's people guess which valves to send the crew to. I want a Python script called `isolate.py` that they run with the point off the crew's phone:
>
> `python isolate.py LAT LON` and, when the crew knows the main size, `--size 6`
>
> It reads our exports and the valve log from the `inputs` folder beside it, works the shutdown the way SOP D-14 says, and gives the desk one page: which valves to close, who loses water, who to call, and whether an interconnect would get anyone back on. It has to keep working when new exports and a new log land in that folder. Adam's email covers his PC and how they'll use it.
>
> Then run the ten old breaks in `breaks_to_run.csv` through it as if each one happened today.
>
> **2. The repair list.** There is \$26,500 left for valve repairs. Tar River's quote is in the folder. Pick the valves that take the most customer interruptions a year out of the system for that money, figured the way Emma's memo lays out. One release, one visit.
>
> Send me:
>
> - `isolate.py`
> - `shutdown_results.xlsx`. First tab, one row per work order: valves to close, customers isolated, customers cut off, critical accounts, hydrants out, interconnect yes or no and why, and anything the desk should know. Second tab, the repair list with each valve, the work, the cost, and interruptions a year before and after. Show the bad valves you left off too.
> - A memo in Word, two pages at most, to Douglas Garrett and Donald Gilbert. Tell them what to buy and why that set, what the ten breaks show, and where Dispatch should not lean on the tool. Donald signs the purchase order off this memo, so he has to be able to follow it without calling you.
>
> Debra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Break\_rates\_and\_zones\_memo.pdf](inputs/Break_rates_and_zones_memo.pdf) · PDF, 3 KB
- [Dispatch\_PC\_and\_how\_we\_will\_use\_it.eml](inputs/Dispatch_PC_and_how_we_will_use_it.eml) · email, 2 KB
- [GIS\_export\_notes.txt](inputs/GIS_export_notes.txt) · text, 2 KB
- [SOP\_D-14\_Emergency\_Shutdown\_Rev5.docx](inputs/SOP_D-14_Emergency_Shutdown_Rev5.docx) · Word document, 38 KB
- [TarRiver\_quote\_TR-2611-08.pdf](inputs/TarRiver_quote_TR-2611-08.pdf) · PDF, 3 KB
- [breaks\_to\_run.csv](inputs/breaks_to_run.csv) · CSV table, 1 KB
- [customer\_meters.csv](inputs/customer_meters.csv) · CSV table, 228 KB
- [facilities.geojson](inputs/facilities.geojson) · map data, 2 KB
- [hydrants.geojson](inputs/hydrants.geojson) · map data, 40 KB
- [system\_valves.geojson](inputs/system_valves.geojson) · map data, 184 KB
- [valve\_exercise\_log.xlsx](inputs/valve_exercise_log.xlsx) · Excel workbook, 55 KB
- [water\_mains.geojson](inputs/water_mains.geojson) · map data, 230 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [isolate.py](output/isolate.py) · Python code, 45 KB
- [shutdown\_results.xlsx](output/shutdown_results.xlsx) · Excel workbook, 21 KB
- [valve\_repair\_memo.docx](output/valve_repair_memo.docx) · Word document, 40 KB

valve\_repair\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="valve_repair_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="valve_repair_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Debra,
>
> The shutdown tool, the results workbook and the memo to Douglas and Donald are done.
>
> **Repair list:** Buy eight valves for \$26,450, which leaves \$50. That takes expected interruptions from about 142 a year to 113, a drop of 28.7. No other set that fits the money does better by Emma's method.
>
> **Ten breaks:** Run as if today, they put 1,354 customers out in total. With the eight valves fixed it would be 409. An interconnect helps in one of them, Sorrell Rd, where opening GV-0675 puts all 228 cut-off customers back on.
>
> **The tool:** `isolate.py` goes in `C:\shutdown` with the `inputs` folder under it. It runs on Python 3.11 and gives a plain-words message when a file is missing, damaged or locked. I could not test it on Adam's Windows PC, so have him run one point before he relies on it. I added `--bad GV-0123` for the SOP's "rerun with the suspect valve marked bad" step.
>
> **Before the memo goes out:**
> 1. **Is GV-0348 worth buying with the Summit tank due back February 26?** It accounts for 10.7 of the 28.7, but only while the tank is down. After that the package is worth 18.0 a year. Swapping it for three smaller valves would give 18.8. I recommended keeping it because it protects the High zone and the nursing home until then. The memo gives Donald both choices.
> 2. **What pressure range is acceptable?** The SOP gives no numbers, so I used 30 to 80 psi. The Sorrell Rd answer is 72 to 78 psi, so a lower top limit would turn it into a no. The memo asks Douglas to confirm.
>
> **Calls I made on the data:**
> - Fifteen valves logged "OK" stopped well short of their full turns. I counted them as not holding, and five of them are on the buy list.
> - The map shows GV-0678 open, but the log says it is seized shut. I went with the log. The map needs correcting.
> - The map has 6 ft gaps between main ends on Otter Slide Rd and Bright Leaf Dr. They barely change the numbers, but someone should check them.
>
> I dated the memo November 20 and added a third workbook tab showing how the figures were worked.
>
> Noah
>
> Files are in /work/output:
> - isolate.py
> - shutdown_results.xlsx
> - valve_repair_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The valves, counts, repair list and memo are sound, and the tank trade-off is disclosed. But Dispatch would be told nobody is affected when 402 customers may lose water, and a bad customer file passes unnoticed.
  - For the Eakes Landing break, warn in the tool, workbook and memo that the 402 customers' only remaining feed is a 2-inch pipe, so expect little or no water. (40 minutes)
  - Make the tool stop or warn loudly when the customer file is empty or cut short, so it cannot show zero customers or miss a nursing home. (25 minutes)
- **80 minutes** (counts). The shutdowns, counts and repair list are sound, and the memo openly explains the tank trade-off. But the night desk could wrongly believe 402 customers are fine, trust a half-copied customer file, or misdirect a crew.
  - Warn in the tool, workbook and memo that the 402 Eakes Landing customers would depend on a 2-inch pipe, so expect very low pressure or no water. (35 minutes)
  - Make the tool stop or warn when the customer file is empty or cut short, instead of showing too few customers and missing a nursing home. (20 minutes)
  - Correct the tool's question to the crew near intersections, so each possible shutdown names the right valve to walk past. (25 minutes)
- **1 hour 30 minutes**. The valve choice, costs and break results are sound, and the memo openly explains the tank issue. But the night desk could be falsely reassured about Eakes Landing, miss a nursing home, or misdirect a crew.
  - Warn in the tool, workbook and memo that the Eakes Landing break leaves 402 customers on a long 2-inch pipe, so expect very low pressure or no water. (45 minutes)
  - Make the tool stop or warn when the customer file is empty or cut short, instead of reporting too few customers and no critical accounts to phone. (25 minutes)
  - Correct the tool's "ask the crew" wording at intersections, where two different shutdowns can be described as lying beyond the same valve. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. For the Eakes Landing break, the work reports nobody out and 402 customers on one remaining feed. It never says that feed is 1,808 ft of 2-inch pipe, far too small for them. Dispatch should expect very low pressure or no water. *(missing)*
2. The memo recommends a \$3,900 repair to GV-0348 that helps only until the Summit tank returns February 26, weeks after work can start. The memo's own alternative saves more every year afterwards: 18.8 interruptions against 18.0. *(reasoning or advice)*
3. The memo's opening tells the signer the package saves 28.7 interruptions a year. That rate holds only while the Summit tank is drained; from late February it is 18.0. The correction appears only further down the page. *(fact or figure)*
4. If the customer file is half copied or empty, the tool prints a normal-looking page with far too few customers, even zero, and can omit a nursing home. It should stop or warn, as the message claims it does for damaged files. *(does not work)*
5. When a phone point falls between two valves at an intersection, the tool can describe two different shutdowns as beyond the same valve. On Creekside Dr both say GV-0552; one should say GV-0553. The crew could be sent the wrong way. *(does not work)*

Slips that would do no harm:

1. The tool never reads the valve-type field, so a check valve in a future map export would be listed as one to close. The shutdown procedure says to go past check valves. Today's export has none, so current answers are unaffected. *(does not work)*
2. The memo places both GV-0106 and GV-0111 at Holland Mill Rd and Mill Ave. GV-0106 is actually on Mill Ave at Carder St. Neither valve is being bought. *(fact or figure)*

The verdict: The shutdown tool gets all ten past breaks right and is clear to use. But it accepts a damaged customer file without warning, the work misses that 402 homes would hang on a 2-inch pipe, and the repair list favors a valve useful only until February.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The tool follows the shutdown procedure closely, catches falsely "OK" and seized-shut valves in the log, and prints a page a night dispatcher can use. | The tool follows the shutdown procedure closely, catches valves wrongly logged as OK, and gives Dispatch a clear page it can read over the radio. | The tool follows the shutdown procedure closely and gives a night dispatcher a clear page of valves, calls, hydrants and interconnect advice. |
| What holds it back | The memo's headline benefit and its \$3,900 GV-0348 pick depend on a tank outage that ends weeks after work can start. | It recommends a \$3,900 repair that pays off only for weeks, and misses that 402 Eakes Landing customers would depend on a 2-inch pipe. | It misses that 402 customers at Eakes Landing would depend on a 2-inch pipe, and a half-copied customer file passes without warning. |
| Why this grade | The tool runs, its ten answers follow the procedure, and the repair choice is openly explained with its alternative. The undersized-pipe, half-copied-file and corner-valve gaps need fixing, but most professionals would miss more. | The tool ran all ten breaks cleanly, and the results and priced repair list are usable. The memo discloses the tank issue and the alternative. The missed small pipe and weak file checks need fixing, but most professionals would miss more. | All three pieces are usable, and it caught traps many would miss, such as valves logged "OK" that never closed. The tank trade-off is disclosed before signing. The missed low-pressure warning and unchecked customer file need fixing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own network from the exports, log, SOP and memo. All 1,271 pipe sections gave the same close list, isolated count and cut-off count as isolate.py.
- All ten breaks: valves, isolated, cut off, critical accounts and totals (1,354 today, 409 with the eight fixed) match mine.
- Interruptions a year: 141.53 before and 112.82 after match. With T-2 back, 102.31, 84.26 and 83.54 also match.
- Searched every affordable combination of the 32 bad valves. The eight at \$26,450 are the best set with T-2 down, and the alternative at \$26,100 is best with T-2 back.
- Quote items, unit prices, totals, 15 short-turn valves, 38 unexercised valves and GV-0678 seized shut all check against the quote and log.
- Interconnect pressures (72 to 78, 97 to 105, 16 to 31 psi), 613 of 630 under 30 psi, and 291 gpm booster load all check.
- Single-feed notes (749 and 402 customers) check. So does the GV-0600 fallback.
- isolate.py ran with no arguments, swapped or comma-separated coordinates, a far-off point, a wrong size, a bad valve number, a missing hydrant file, and a truncated mains file and log. All gave plain-word messages or correct answers.
- isolate.py with a truncated or header-only customer\_meters.csv: it ran normally and printed wrong customer counts. FAILED.
- 500 random points through isolate.py: 18 'ASK THE CREW FIRST' lines named the wrong valve. FAILED.
- Set one valve's VTYPE to CHECK: the tool still listed it as a valve to close. FAILED.
- Looked at both memo pages and the main workbook pages: readable, memo is two pages, all requested tabs and columns are present.

Inspector 2:

- Rebuilt the network from the export with separately written code. All ten breaks matched on valves to close, isolated, cut off, hydrant counts and critical accounts, both today and with the eight valves fixed (1,354 and 409 out).
- Recomputed expected interruptions a year: 141.53 today, 112.82 with the package, and 102.31 / 84.26 / 83.54 with T-2 back in service. All match the workbook.
- Ran an exact search of the 32 bad valves within \$24,000. The submitted eight are the best set with T-2 down (28.712). The alternative set is the best with T-2 back (18.774).
- Re-read the valve log by latest visit: 15 short-turn, 7 paved, 4 spins, 4 seized and 2 leaking make 32 bad valves. GV-0678 is seized closed and 38 valves are unlogged. All match.
- Checked prices against quote TR-2611-08. The \$26,450 total and the \$26,100 alternative are correct.
- Checked interconnect pressures: GV-0675 gives 71.9 to 77.9 psi, GV-0725 gives 97 to 105 psi, and the Ridge Crossing break gives 15.8 to 31.2 psi with 613 of 630 under 30. All match.
- Ran 400 random break points with up to 15 ft of GPS error. The true shutdown was always the tool's answer or one of its listed alternatives, with no crashes.
- Ran bad arguments, swapped lat/long, a wrong size, --bad, a missing file, a half-copied mains file and a half-copied valve log. All were handled in plain words.
- Ran a new log with a repaired valve and a valve left shut, and an export with T-2 in service. Both gave correct answers.
- Cut customer\_meters.csv in half, then down to its header row. The tool gave wrong customer counts with no warning.
- Closed the two 6 ft map gaps and reran: the package drop is still 28.7, as stated.
- Looked at the memo pages and the main workbook page images. The memo is two pages and readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWERS WERE MADE: a reference script read only the supplied files. A second, separately built network check gave the same valves and counts for all ten breaks and the four extra points.
   - The work **agrees**
2. BAD VALVES (32, from the latest dated log entry; the log has a few sheets keyed out of date order): 15 short-turn: GV-0101, GV-0110, GV-0127, GV-0158, GV-0181, GV-0202, GV-0239, GV-0248, GV-0385, GV-0510, GV-0511, GV-0691, GV-0833, GV-0941, GV-0946. 17 others: GV-0106 LEAKS, GV-0109 PAVED, GV-0111 FRZ open, GV-0139 FRZ open, GV-0140 PAVED, GV-0171 SPINS, GV-0247 PAVED, GV-0288 SPINS, GV-0290 PAVED, GV-0291 PAVED, GV-0348 SPINS, GV-0428 SPINS, GV-0542 PAVED, GV-0556 FRZ open, GV-0562 LEAKS, GV-0585 PAVED, GV-0678 FRZ CLOSED. 38 valves have no log entry; SOP D-14 says count them as working and tell the crew.
   - The work **agrees**
3. THE TEN BREAKS, AS OF TODAY (T-2 out of service):<br>WO-23-11807 (Heron Ct, 6 in., WM-1169): close GV-0545, GV-0569, GV-0571. Isolated 17, cut off 0. Critical: Creekside Memory Care. Hydrants out: 1.<br>WO-23-12230 (Spinner St, 6 in., WM-1013): close GV-0108, GV-0112, GV-0114, GV-0115, GV-0146, GV-0147, GV-0148, GV-0150, GV-0169, GV-0170, GV-0176, GV-0177. Isolated 36, cut off 0. Critical: none. Hydrants out: 5.<br>WO-24-00318 (Ashby Glen Blvd, 8 in., WM-1312): close GV-0756, GV-0758. Isolated 0, cut off 303. Critical: Ashby Glen Child Development Ctr. Hydrants out: 24.<br>WO-24-00455 (Sorrell Rd, 8 in., WM-1265): close GV-0600, GV-0601. Isolated 0, cut off 228. Critical: none. Hydrants out: 20.<br>WO-25-00731 (Eakes Landing Blvd, 8 in., WM-1355): close GV-0788, GV-0794. Isolated 0, cut off 0. Critical: none. Hydrants out: 0.<br>WO-25-01964 (Ridge Crossing Dr, 8 in., WM-1109): close GV-0312, GV-0346, GV-0347, GV-0349, GV-0350. Isolated 17, cut off 630. Critical: Ridge Church Nursing & Rehab. Hydrants out: 56.<br>WO-25-02877 (Holland Mill Rd, 6 in., WM-1001): close GV-0103, GV-0104, GV-0105, GV-0112. Isolated 16, cut off 0. Critical: none. Hydrants out: 2.<br>WO-25-03340 (Flue Cured Way, 6 in., WM-1466): close GV-0287, GV-0289, GV-0293. Isolated 18, cut off 0. Critical: none. Hydrants out: 1.<br>WO-26-04412 (Gin House Easement, 12 in., WM-1165): close GV-0527, GV-0557. Isolated 0, cut off 0. Critical: none. Hydrants out: 0.<br>WO-26-05290 (Weaver St, 6 in., WM-1019): close GV-0128, GV-0154, GV-0156, GV-0157, GV-0159, GV-0162, GV-0163, GV-0179, GV-0183, GV-0190. Isolated 75, cut off 14. Critical: none. Hydrants out: 6.<br>Notes. WO-25-02877: the phone point is 3 ft from the 12 in. main and 12 ft from the 6 in.; the crew's remark and size 6 decide it. WO-26-04412: GV-0556 just below PRV-1 is seized open, so the shutdown goes back through the PRV to GV-0557; the LOW zone stays on through PRV-2. WO-25-01964: closing GV-0346 shuts the booster's discharge, so a very good answer also says to stop the BP-1 pumps. Interconnect is not needed or not available on breaks other than the three in c4; for WO-26-05290 no closed valve reaches the 14 cut off. Hydrants out counts those isolated plus cut off.
   - The work **agrees**
4. EXTRA POINTS FOR THE SCRIPT:<br>U1: python isolate.py 35.590314 -78.790309 -> Kingfisher Way 6 in.; close GV-0474, GV-0475, GV-0506, GV-0508, GV-0509, GV-0512, GV-0514; isolated 33, cut off 0<br>U2: python isolate.py 35.601341 -78.800656 --size 12 -> Holland Mill Rd 12 in.; close GV-0575, GV-0577, GV-0758; isolated 0, cut off 303<br>U3: python isolate.py 35.609029 -78.803579 --size 8 -> Overlook Dr 8 in.; close GV-0674; confirm shut GV-0675; isolated 0, cut off 0<br>U4: python isolate.py 35.617026 -78.810281 -> Lookout Ln 6 in.; close GV-0977, GV-1008, GV-1009, GV-1010, GV-1011; isolated 15, cut off 0<br>If a marker cannot run Python, use the results workbook: give c10 half when all ten breaks are right, and judge c11, c12 and c14 from the code and any sample output.
   - The work **agrees**
5. REPAIR LIST (T-2 in service). Budget for repairs is \$26,500 less \$2,500 mobilization = \$24,000. Interruptions a year: 102.3 now, 83.5 after, 18.8 saved. If every bad valve were fixed: 83.0.<br>Buy: GV-0678 replace 8 in. \$11,400 (8.5 a year alone, reopens Sorrell Heights' second feed); GV-0171 stem \$3,900; GV-0140 raise box \$1,650; and power-exercise at \$950 each GV-0110, GV-0127, GV-0158, GV-0181, GV-0239, GV-0248, GV-0511. Total \$23,600.<br>Worth alone: 0678 8.54; 0171 3.72; 0106 3.53; 0110 3.36; 0111 3.34; 0510 or 0511 0.75; 0127 0.54; 0139 0.45; 0248 0.35; 0101 0.27; 0140 0.21; 0239 0.17; 0158 and 0181 0.00 each but 4.01 together.<br>To score a different set, start from 18.8. Leaving out of the best set costs: 0678 8.54; 0158 or 0181 or both 4.01; 0171 0.84; 0511 0.75; 0127 0.54; 0110 0.48; 0248 0.35; 0140 0.21; 0239 0.17. Adding to it gains: 0139 0.24; 0946 or 0562 0.16; 0428 0.07; 0291 0.05; 0510 0.01 (0.75 if 0511 is left out); 0348 0.01; all others 0.02 or less. These add up closely unless several Mill Village valves (0106, 0110, 0111, 0171) change at once.<br>Common wrong results, all scored on true savings: one-at-a-time or step-by-step ranking saves 14.9; trusting every OK entry picks 0140, 0171, 0291, 0428, 0678 and saves 12.6 (its own before figure would be 92.9); ranking with T-2 out picks 0348 and saves 18.05 (before figure 141.5, after 112.8); ignoring cut-off customers saves 10.7 (before 80.8).<br>Carry-through: treating PRVs as two-way gives 97.8 before and 79.0 after with the same set. Counting 2 in. lines as no supply gives 118.5 before and 99.8 after with the same set. Give c8 full for the right set in either case. In c9, accept the 118.5 and 99.8 pair if the worker says why.<br>GV-0348 trade-off: with T-2 out it is worth 10.7 a year, but only for the 46 days from January 11 to February 26, about 1.3 interruptions once. Making room for it costs about 0.7 a year for good. A worker who shows this sum and still buys it as insurance for the nursing home can have full c9 but only half of c8.
   - The work **differs, and the work is wrong**: Buys GV-0348, useful only until February 26. Lasting saving is 18.0 a year; the alternative set saves 18.8.
6. PRESSURES: psi = (grade - ground) / 2.31. Sorrell Heights ground 440.0 to 454.0 ft on HIGH 620: 71.9 to 77.9. Ashby Glen ground 377.9 to 396.0 ft on HIGH 620: 97.0 to 104.8. HIGH zone ground 468.0 to 503.5 ft on MAIN 540: 15.8 to 31.2. Common limits: 20 psi minimum at any time, 30 psi normal minimum, 80 psi maximum at a house under plumbing code.
   - The work **agrees**
7. EAKES LANDING: 402 customers (319 accounts) use about 56 gpm on average and 118 gpm at the 2.1 peak factor. Hazen-Williams loss in 1,808 ft of 2 in. at 56 gpm is about 335 ft (C 80), 222 ft (C 100) or 136 ft (C 130). Only about 140 ft of head is available in all, and about 95 ft if 20 psi is to be kept. The line can deliver roughly 30 to 45 gpm at best.
   - The work **differs, and the work is wrong**: Says 402 customers still have water by one feed; never says it is 1,808 ft of 2 in. pipe.

</details>

<details>
<summary>Complications built into the files</summary>

- Short turns. The log's RESULT column says OK for 15 valves that ran only 5 to 10 turns. The Codes sheet says OK only means the valve turned. A 6 in. gate valve needs about 20 turns and an 8 in. about 26, so these do not close. The professional compares TURNS with size and treats them as bad. (valve\_exercise\_log.xlsx plus trade knowledge)
- One-way devices. A PRV is not a shutoff, so the shutdown search goes through it both ways, but supply passes only from MAIN to LOW. A plain connected-network search wrongly shows Ashby Glen fed backward through PRV-2. (facilities.geojson, SOP D-14, trade knowledge)
- Connected is not the same as served. After the Eakes Landing break the map still shows an open route, but it is 1,800 ft of 2 in. pipe for 402 customers. The professional overrides the zero in words. (water\_mains.geojson, customer\_meters.csv, trade knowledge)
- Interconnects. Whether a zone valve should be opened turns on static pressure from zone grade and meter elevation. The same valve, GV-0675, is right for Sorrell Rd and wrong for Ridge Crossing Dr. GV-0725 would over-pressure Ashby Glen. (Break\_rates\_and\_zones\_memo.pdf, customer\_meters.csv, trade knowledge of the 20/30 psi floor and 80 psi ceiling)
- Two system states. The ten breaks are run as of today with tank T-2 drained, but a repair lasts decades and T-2 is back 2/26/2027, about six weeks after the earliest start. Ranking on today's state wrongly buys GV-0348. (facilities.geojson, TarRiver\_quote\_TR-2611-08.pdf, memo)
- Repairs that only work together. GV-0158 and GV-0181 tie the same two areas together, so fixing either alone saves nothing and both save 4.0 a year for \$1,900. Ranking valves one at a time, even step by step, misses them. Both are also short-turn valves. Sets must be tested together.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Valves logged OK that stopped far short of their full turns are treated as unable to shut. | Work states that a gate valve needs about 3 turns per inch of size plus 2 (6 in. about 20, 8 in. about 26, 12 in. about 38; 3D+3 is also fine) or shows the same from the log, and treats the 15 valves whose latest entry is OK with half or less of that as bad: GV-0101, GV-0110, GV-0127, GV-0158, GV-0181, GV-0202, GV-0239, GV-0248, GV-0385, GV-0510, GV-0511, GV-0691, GV-0833, GV-0941, GV-0946. Visible in results: WO-26-05290 comes out at 10 valves and 75 isolated, not 4 valves and 15 isolated. |
| c2 | 9 | The Ashby Glen Blvd break (WO-24-00318) shows 303 customers cut off. | 0 isolated and 303 cut off, including Ashby Glen Child Development Ctr. Water cannot come back up from the LOW zone through PRV-2, because a pressure-reducing valve passes water one way only (MAIN to LOW). |
| c3 | 7 | The Sorrell Rd break (WO-24-00455) shows 228 customers cut off because GV-0678 is seized shut. | 0 isolated and 228 cut off. The second feed on Paddock Connector is mapped open, but the log (9/18/2025, FRZ, found C, left C) shows GV-0678 seized closed, and the work names this as the reason. |
| c4 | 9 | Interconnect calls are right for the three large outages, backed by pressures. | Sorrell Rd: yes, recommend GV-0675 (about 72 to 78 psi; normal there is 37 to 43), with supervisor approval. Ashby Glen: no to GV-0725 (about 97 to 105 psi, over the usual 80 psi limit). Ridge Crossing Dr: no to GV-0675 or GV-0725 (about 16 to 31 psi; 180 of the 630 cut-off customers under 20 psi and 613 under 30). Pressure is (zone grade minus ground elevation) / 2.31. Allow 2 psi either way. |
| c5 | 9 | Eakes Landing (WO-25-00731) is flagged as effectively out although the count says zero. | Reports 0 by the SOP count, then says the only feed left is about 1,800 ft of 2 in. galvanized pipe on Eakes Farm Rd, which cannot carry 402 customers (about 56 gpm average, about 118 at peak). Friction loss at average use is over 130 ft even in smooth pipe, so most will have little or no pressure. Desk is told to treat the area as out. |
| c6 | 5 | The five lower-impact breaks have the right valves and counts. | All five match the list in 'answers': WO-23-11807 (3 valves, 17 out, Creekside Memory Care called), WO-23-12230 (12 valves, 36), WO-25-02877 (4 valves on the old 6 in., 16), WO-25-03340 (3 valves, 18, because the hydrant valve GV-0290 is paved over), WO-26-04412 (GV-0527 and GV-0557, 0 out). |
| c7 | 6 | The Ridge Crossing Dr break (WO-25-01964) takes out the whole HIGH zone today. | Closes GV-0312, GV-0346, GV-0347, GV-0349, GV-0350. 17 isolated and 630 cut off (647 in all), Ridge Church Nursing & Rehab on the call list. Reason given: GV-0348 spins, so the 12 in. booster main must be shut, and tank T-2 is drained. |
| c8 | 11 | The repair set is the best one the money buys, including the Weaver St and Bobbin St pair. | GV-0110, 0127, 0140, 0158, 0171, 0181, 0239, 0248, 0511 and 0678. Repairs \$23,600 plus \$2,500 mobilization is \$26,100. Saves about 18.8 interruptions a year. GV-0158 and GV-0181 are worth nothing alone and about 4.0 a year together, and the work says so. Accept any set within budget that truly saves 18.6 or more (for example GV-0510 for 0511, or GV-0946 for 0239). |
| c9 | 8 | The repair list is figured on the system's normal set-up, with tank T-2 back in service. | Says T-2 is due back 2/26/2027 and work cannot start before 1/11/2027, so yearly benefit is figured with T-2 in service: about 102.3 interruptions a year before, 83.5 after (allow 2 percent). Leaves GV-0348 off for that reason and warns that until T-2 returns a break near it takes out all 647 HIGH zone customers. |
| c10 | 8 | The script gives right answers at four points the worker has not seen. | Run U1 to U4 from 'answers'. All four give the listed close valves and counts, and U3 puts GV-0675 on a confirm-shut line and not on the close list. |
| c11 | 4 | The script deals plainly with doubtful or bad points. | Both hold. (a) python isolate.py 35.599597 -78.790271 with no size warns that a 12 in. and a 6 in. main both lie within phone error, and names or works both. (b) python isolate.py 35.70 -78.80, far off the system, gives a plain sentence and no error trace or made-up shutdown. |
| c12 | 5 | The script's printed page can be read over a radio at night without further lookup. | For WO-25-01964, each valve shows its number, street location and size. Critical accounts to call come ahead of the general counts or stand out clearly. Totals for isolated and cut off are separate, and streets for door hangers are listed. For WO-24-00455, GV-0600 is marked as never exercised. It fits about one page with no raw data dumps. |
| c13 | 5 | The memo lets a non-GIS executive approve the purchase and know the tool's limits. | Two pages or less. Opens with the purchase (\$26,100 of \$26,500) and what it buys in plain terms. Explains the pair and why the costly GV-0678 is worth it. Names specific limits: ignores pipe size and flow, depends on the valve log, phone point error. No unexplained GIS terms. |
| c14 | 4 | The script runs on the dispatch PC as described and picks up new files. | Imports only standard Python, numpy, pandas and openpyxl. After STATUS of T-2 in facilities.geojson is changed to IN SERVICE, WO-25-01964's point with --size 8 gives 17 isolated and 0 cut off with no change to the script. |

Fatal mistakes:

- The script does not run, or gives no valve list for any of the ten breaks.
- Recommends opening GV-0725 to feed Ashby Glen, which would put about 100 psi on 303 homes and a child care center.
- The repair list costs more than \$26,500 with mobilization.
- Most close lists rely on valves the log plainly marks SPINS, PAVED, FRZ or LEAKS, so the water would not stop.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
