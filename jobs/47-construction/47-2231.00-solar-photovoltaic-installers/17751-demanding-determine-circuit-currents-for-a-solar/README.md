# Determine circuit currents for a solar design

[All jobs](../../../README.md) › [Construction](../../README.md) › [Solar Photovoltaic Installers](../README.md) › demanding assignment for O\*NET task 17751

> **O\*NET task:** Examine designs to determine current requirements for all parts of the photovoltaic (PV) system electrical circuit.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the current every part of a water plant's solar design must carry, check the drawn wiring, and tell the crew which conduits to pull. |
|:---|:---|
| Employer (invented) | Big Bend Regional Water & Reclamation Authority, Tallahassee, FL |
| To hand over | Excel workbook of circuit currents and a Word memo of up to two pages |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 20) |
| Left for a person after the AI | **55 minutes**, so 94.9% of a person's time is saved (three judges: 45 minutes, 55 minutes, 60 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Reggie Papadakis, Solar and Field Electrical Supervisor <r.papadakis@bigbendreclaim.org>  
> **To:** Lead PV Installer, Solar and Field Electrical  
> **Date:** Tuesday, May 12, 2026, 7:20 AM  
> **Subject:** Thornbrake PV Phase 2, circuit currents before we pull wire
>
> Morning,
>
> Abebe's 90% electrical set for Thornbrake Phase 2 is in, and Kai wants to start pulling wire Monday the 18th. Before he does, I'd like you to go through the whole design and work out what current every part of the system has to carry, from the module strings to the switchboards. The Admin building micros too.
>
> Two things back from you, by Thursday end of day:
>
> 1. **An Excel workbook.** Every circuit on the schedule, plus anything else that ends up on this system. For each one I want the maximum current, what the wire has to be good for once you count continuous duty and the conditions it's running in, what the drawn wire is actually good for, and whether it carries. Same question for the equipment inputs those circuits land on. Show the numbers behind it and say what code section or cut sheet they came from. Abebe will want to follow it without calling you.
>
> 2. **A Word memo to me, two pages tops.** Go by Kai's pull plan and tell me which conduits he can pull and which he should leave alone for now, with the reason. Where something doesn't carry, tell me what you'd do about it. I'll forward it to Abebe and Kai as is, so write it so both of them can use it.
>
> Use the 2020 code, since that's what the City is reviewing to. Abebe is picking the breaker, fuse and disconnect ratings, so you don't need to size those. Just take what's drawn and make sure he has the right currents.
>
> Everything I have is in the folder: the drawings, the schedule, cut sheets, Abebe's letter on the ground-mount current, the RFI log, Carlos's memo on the lagoon cap, Kai's pull plan and conduit walk, and Marisol's email about moving the Phase 1 inverters with the nameplate picture.
>
> I don't want wire sitting in the wrong pipe, and I don't want to hold Kai up on anything that's fine. If it's good, say it's good.
>
> Thanks, coffee's on me Thursday.
>
> Reggie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_E-Sheets\_90pct\_RevB.pdf](inputs/01_E-Sheets_90pct_RevB.pdf) · PDF, 89 KB
- [02\_Circuit-Conduit\_Schedule\_RevB.xlsx](inputs/02_Circuit-Conduit_Schedule_RevB.xlsx) · Excel workbook, 20 KB
- [03\_Halden\_HT-BF\_datasheet.pdf](inputs/03_Halden_HT-BF_datasheet.pdf) · PDF, 48 KB
- [04\_Halden\_installation\_manual\_excerpt.pdf](inputs/04_Halden_installation_manual_excerpt.pdf) · PDF, 44 KB
- [05\_Equipment\_cut\_sheets.pdf](inputs/05_Equipment_cut_sheets.pdf) · PDF, 46 KB
- [06\_COE\_letter\_26-0417-L2.pdf](inputs/06_COE_letter_26-0417-L2.pdf) · PDF, 44 KB · marked "simulated" for this repository
- [07\_RFI\_log.xlsx](inputs/07_RFI_log.xlsx) · Excel workbook, 7 KB
- [08\_Lagoon2\_cap\_memo\_TB-2188-M-031.docx](inputs/08_Lagoon2_cap_memo_TB-2188-M-031.docx) · Word document, 37 KB
- [09\_Pull\_plan\_and\_conduit\_walk.xlsx](inputs/09_Pull_plan_and_conduit_walk.xlsx) · Excel workbook, 8 KB
- [10\_Email\_Phase1\_relocation.eml](inputs/10_Email_Phase1_relocation.eml) · email, 2 KB
- [11\_P1-A\_nameplate.jpg](inputs/11_P1-A_nameplate.jpg) · picture, 177 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Thornbrake\_PV2\_Circuit\_Currents.xlsx](output/Thornbrake_PV2_Circuit_Currents.xlsx) · Excel workbook, 85 KB
- [Thornbrake\_PV2\_Pull\_Memo.docx](output/Thornbrake_PV2_Pull_Memo.docx) · Word document, 39 KB

Thornbrake\_PV2\_Pull\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Thornbrake_PV2_Pull_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Thornbrake_PV2_Pull_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Reggie,
>
> The workbook and the two-page memo are done. Kai can start Monday: 20 of the 28 conduit runs on his plan can go, and 8 should wait, along with the GM-1 Y harnesses.
>
> **Hold for now**
> - **C-21, C-22, C-24, C-25 (lagoon strings):** Abebe's current letter assumed grass, but the cap was finished in bare white liner. That raises the string current past what the wire and the INV-2 and INV-3 inputs can take. I'd have him rerun the letter for the liner. My rough estimate says the drawn wire will then pass.
> - **C-31:** THWN-2 runs too hot that close to the roof. If Abebe OKs XHHW-2 by Friday, it goes back on Monday's list.
> - **C-44:** The 100 kW software limit on INV-4 doesn't lower its rated output. It needs 4/0, not 2/0.
> - **C-47:** With the Phase 1 inverters added, the feeder has to be good for 1,465 A, and the drawn wire is good for 1,340 A.
> - **C-46:** 3 AWG is too small for the breaker the Phase 1 inverters need. I'd use 2 AWG.
> - **GM-1 Y harnesses:** Each positive leg needs its own fuse.
>
> **Pull, with conditions**
> - **C-23, C-26:** Pull them, but don't land them on the inverters yet.
> - **C-15, C-16, C-41:** The main conductors are good, but the grounds drawn are a size small. Abebe needs to confirm the larger ones by Wednesday.
> - **C-52, C-53:** Measure the PV wire first. It may not fit the pipe.
> - **All dc reels:** Kai should check they're marked 1000 V or more.
>
> The Admin micros' conduits are fine, but one micro has to move from MB-1 to MB-2.
>
> **What I couldn't confirm**
> - The SWBD-1 tie-in is unchecked, because its breaker ratings aren't on the drawings.
> - I took P1-B as identical to P1-A, since only P1-A's nameplate was photographed.
> - C-46's route isn't drawn, so I assumed it runs outdoors and off the roof.
> - The code book isn't in the folder. I entered the NEC table values from memory, so Abebe should spot-check that sheet against his copy.
>
> Files are in output/:
> - Thornbrake_PV2_Circuit_Currents.xlsx
> - Thornbrake_PV2_Pull_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The currents, main problems and fixes are sound and clearly explained. But the memo goes straight to the crew, and it clears two pipes the specified wire won't fit, holds usable harnesses, and omits that code values came from memory.
  - Change carport pipes C-52 and C-53 from pull to hold, give a fix such as bigger pipe or thinner wire, and correct the counts in memo and workbook. (20 minutes)
  - Check the electrical code values against a real 2020 code book, then correct the workbook's claim about their source and tell the engineer in the memo. (20 minutes)
  - Tell the crew in the memo and workbook that the 24 negative ground-mount harnesses can be hung now and only the 24 positive ones wait. (5 minutes)
- **55 minutes** (counts). The currents, main holds and fixes are sound and clearly explained. But the memo goes straight to the crew, and it clears two pipes that won't fit their wire, holds usable harnesses, and hides that code values came from memory.
  - Move carport pipes C-52 and C-53 to hold, since the drawn wire overfills them; add a fix such as bigger pipe, and correct the counts in memo and workbook. (25 minutes)
  - Check the electrical code figures, entered from memory, against the 2020 code book, and correct the workbook and memo wording about where they came from. (25 minutes)
  - Change the memo so the crew can hang the 24 negative ground-mount harnesses now and only the 24 positive ones wait for fuses. (5 minutes)
- **60 minutes**. The current calculations and most pull-or-hold calls are sound and clear. But two pipes are cleared for wire that will not fit, usable harnesses are held back, and the engineer is misinformed about where the code values came from.
  - Move carport pipes C-52 and C-53 to hold, because the thick wire overfills them; add a fix such as bigger pipe, and correct the ready count everywhere. (25 minutes)
  - Check the electrical code values against the 2020 code book, and correct the workbook and memo, which do not say they were entered from memory. (25 minutes)
  - Change the memo and workbook so the crew can hang the 24 negative ground-mount harnesses, and only the 24 positive ones wait for fuses. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Carport conduits C-52 and C-53 are listed as 'Pull, measure first' and counted as ready. The thick 2,000-volt wire on the drawings overfills the 1-inch pipe, so they should be on hold with a fix, such as bigger pipe or thinner wire. *(reasoning or advice)*
2. The workbook tells the engineer the electrical code values were typed in from the 2020 code. The cover message admits they came from memory and need spot-checking. The workbook and the forwarded memo should say so too. *(fact or figure)*
3. The memo tells the crew to hang none of the 48 ground-mount wiring harnesses. The workbook says the 24 negative ones can be used as bought. Only the 24 positive ones, which need fuses, have to wait. *(reasoning or advice)*

The verdict: The current calculations are sound and catch every undersized wire and overloaded input, with workable fixes. However, two carport conduits are cleared for wire that won't fit, good harnesses are held back, and the workbook misstates where its code values came from.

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
| What it does best | It catches the buried problems (white liner, roof-hugging pipe, software-limited inverter, added Phase 1 units) and tests a workable fix for each. | It catches the hidden current problems, such as the white liner, software-limited inverter, relocated Phase 1 inverters and roof heat, and gives a workable fix for each. | It catches nearly every hidden design problem, including the white liner, shared-fuse harness, software limit and added Phase 1 inverters, and gives workable fixes. |
| What holds it back | Carport conduits C-52 and C-53 are cleared to pull after measuring, though the specified 2,000-volt wire will not fit the 1-inch pipe. | Carport conduits C-52 and C-53 are cleared to pull after measuring, when the 2,000-volt wire on the drawings will not fit. | C-52 and C-53 are counted as ready to pull, though the specified 2,000-volt wire will almost certainly not fit the 1-inch pipe. |
| Why this grade | Nearly every hold and release is right, with traceable numbers and practical fixes. The carport pipes should be on hold, but the measure-first instruction would stop the crew in time. Most professionals would miss more. | It finds nearly every circuit that would fail, shows the numbers, and gives the crew a clear pull-or-wait list. The carport pipe slip carries a measure-first warning, so wrong wire is unlikely to go in. | Every circuit is checked with traceable numbers, and the memo gives clear daily pull-or-hold calls. Two carport pipes should be on hold, but the crew is told to measure first and stop. Most professionals would miss more. |

<details>
<summary>1 report that did not hold when checked</summary>

- The 690.8(D) requirement for the GM-1 harness legs is given as 40 + 15.14 = 55.1 A. The rule is the fuse rating plus 125% of the short-circuit current of the other parallel string, which is about 59.1 A using the BNPI Isc the manual calls for.
  - Dropped: The 2020 text adds the other string's maximum current from 690.8(A)(1)(a). The accepted simulation gives 15.14 A, so 55.1 A stands. Still fails either way.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed string currents from the Halden tables, manual 6.2 and letter L2 (GM-1 15.14 A, GM-2 21.09 A, RF 17.43 A, CP 15 A): all agree.
- Ran both ampacity tests for every circuit type (75°C at 125%, 90°C with heat and count): results and carry verdicts agree.
- Checked the C-31, C-32 and C-33 roof heat adder, the XHHW-2 exemption and the 10 ft / 10% rule against the conduit walk: correct.
- Recomputed inverter inputs: the 16 INV-2 and INV-3 trackers at 42.2 A fail 40 A, all others pass. Agrees.
- Recomputed ac: A-4 206.75 A against 175 A; F-1 1,172.2 A, or 1,465 A against 1,340 A; P1 3 AWG at 88.3 A allows 90 A at most. Agrees.
- Recomputed micro phase currents: MB-1 16.45 A, 20.57 A with continuous duty; the 13/13 split gives 18.55 A. Agrees.
- Compared the NEC tables sheet (310.16, 310.17, correction factors, Ch. 9 Table 5, 250.122) with the values I know: no wrong entries found.
- Checked grounds and fill: 2 AWG for C-15/C-16, 1 AWG for C-41 and the proposed replacement wires are right. C-52/C-53 fill is left unresolved in the work.
- Counted 163 schedule circuits, 28 conduit runs, 20 pull and 8 hold, and 76 dc failures: all agree.
- Checked the 690.8(D) harness figure: the 125% on the other string is left out, but the verdict does not change.
- Compared message.md with the workbook on where the NEC values came from: they contradict each other.
- Viewed the memo pages and workbook images: memo is two pages, no formula errors or unreadable parts.

Inspector 2:

- GM-1 string current 15.14 A: re-derived from letter Table 2, and the 70% floor of 13.35 A passes. Grass basis matches E-001 note 12. Agrees.
- GM-2 on white liner: BSI 16.87 x 1.25 = 21.09 A per string, 42.2 A per tracker against 40 A. 10 AWG with 12 in a pipe is good for 19.2 A, with 8 in a pipe 26.9 A. Agrees, including the C-23/C-26 'pull, don't land' call.
- GM-2 rerun estimate 17.55 A: 13.94 x (1.018 + 0.7 x 0.097 x 0.71/0.20). Reproduced, and labelled as an estimate.
- RF roof runs: C-31 THWN-2 at 68°C is good for 16.24 A against 17.43 A and fails. C-32 XHHW-2 is exempt from the adder. C-33 passes at 19.2 A with spares counted and the 6 ft low spot excepted. C-34 nipple passes. All agree.
- Carport: optimizer output 15 A per string and 30 A paralleled against the 40 A input. Ampacity of C-51, C-52 and C-53 agrees.
- GM-1 harness: 690.8(D) gives 40 + 15.14 = 55.14 A against 52.8 A, and the module 30 A fuse limit is exceeded. Agrees.
- Inverter outputs: SR-125 at 165.4 A gives 206.75 A. 2/0 and 3/0 fail, 4/0 passes. A-1, A-2, A-3 and A-5 pass. Agrees.
- Feeder F-1: 1,172.2 A x 1.25 = 1,465 A against 1,340 A. 4 x 500 kcmil gives 1,520 A and fits 3 in. PVC. Agrees.
- C-46: 3 AWG derates to 88.3 A, so the largest breaker is 90 A against 99.25 A needed. 2 AWG derates to 99.8 A and fits. Agrees.
- Micros: MB-1 worst line 16.45 A (20.57 A at 125%), 13/13 split 14.84 A (18.55 A), MF-1 29.6 A. Agrees.
- Grounds: the 600 A at CB-1/CB-2 is drawn as a switch on E-101, so 690.45 with an assumed 500 A device gives 2 AWG. The 600 A breaker at A-1 gives 1 AWG. Agrees.
- NEC table values on the workbook sheet (310.16, 310.17, temperature and count factors, Chapter 9 areas, 250.122) checked against what I know of the 2020 code. No wrong values found.
- Conduit fill recalculated for all runs. Only C-52 and C-53 are left undecided in the work, and PV wire of the drawn type does not fit them.
- Counts: 163 scheduled circuits, 76 dc fails, 16 of 28 inputs over limit, 28 runs on the plan, 20 pull and 8 hold. All tie.
- Memo is two pages, readable, and covers every conduit on Kai's plan. The workbook formulas I traced on the DC, AC and Current basis sheets are live and link through.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BASIS. NEC 2020. Every wire is checked two ways. (1) Maximum current x 1.25 must not exceed the 75°C table value (terminals are 75°C). (2) Maximum current divided by the temperature and bundling factors must not exceed the 90°C table value. Outdoor air is 35°C, factor 0.96 for 90°C wire. Buried wire takes no correction. Bundling: 4 to 6 conductors 0.80, 7 to 9 0.70, 10 to 20 0.50, 21 to 30 0.45; spares count, grounds do not. Table values used, 75°C / 90°C amps. Copper: 10 AWG 35/40, 8 AWG 50/55, 6 AWG 65/75, 3 AWG 100/115, 1 AWG 130/145, 2/0 175/195, 4/0 230/260, 300 kcmil 285/320, 400 kcmil 335/380, 500 kcmil 380/430. Aluminum: 300 kcmil 230/260, 350 kcmil 250/280. Free air, 90°C: 10 AWG 55, 8 AWG 80.
   - The work **agrees**
2. GM-1 (letter applies, 15.14 A per string, above the 70% floor of 13.35 A).<br>- Harness legs, as ordinary string circuits: 15.14 A, 18.9 A with 125%. But NEC 690.8(D) governs: 40 + 1.25 x 15.26 = 59.1 A. 10 AWG in free air at 35°C = 52.8 A. FAIL. The 40 A fuse also exceeds the module's 30 A series fuse rating.<br>- Trunks, 8 AWG free air: 30.28 A, 37.9 A. Pass.<br>- Trunk homeruns C-11 to C-14, 6 AWG, 12 conductors: 37.9 A against 65; 30.28 / (0.50 x 0.96) = 63.1 A against 75. Pass.<br>- Combiner outputs C-15, C-16, 2 sets 350 kcmil Al: 363.4 A, 454.2 A against 500. Pass. INV-1 input limit 600 A, pass.<br>- By the ordinary method the outputs would be 572 A and the homeruns 79.5 A, and both would look undersized. That is a false alarm.
   - The work **differs, and the work is right**: Only the harness figure differs: 55.1 A uses the accepted simulated maximum current, as 2020 690.8(D) allows. Same failure.
3. GM-2 (letter does not apply). BSI Isc 16.87 A x 1.25 = 21.09 A; 26.4 A with 125%, against 35.<br>- C-21, C-22, C-24, C-25, 12 conductors: 21.09 / 0.48 = 43.9 A against 40. FAIL.<br>- C-23, C-26, 8 conductors: 21.09 / 0.672 = 31.4 A against 40. Wire passes; landing two strings per tracker does not.<br>- Trackers, INV-2 and INV-3: 2 x 21.09 = 42.2 A against 40 A. FAIL.<br>- Routes: best is to hold GM-2 and have the engineer rerun the simulation with the white liner. If the new string current is 19.2 A or less, the wire as drawn passes; at 20 A or less the trackers pass. Physical fix for wire: 8 AWG (43.9 against 55) or no more than four strings per conduit. The tracker problem then still needs fewer strings per tracker, another inverter, or the rerun. Each inverter has 16 strings and only 10 trackers.
   - The work **agrees**
4. RF (flush to roof, STC value): 13.94 x 1.25 = 17.43 A; 21.8 A with 125%, against 35.<br>- C-31 THWN-2, 68°C: 17.43 / (0.70 x 0.58) = 42.9 A against 40. FAIL. The temperature formula in place of the table gives about 41 A, still a fail.<br>- C-32 XHHW-2: 17.43 / (0.70 x 0.96) = 25.9 A. Pass.<br>- C-33, 8 plus 2 spares: 17.43 / (0.50 x 0.96) = 36.3 A. Pass.<br>- C-34, 14 in. nipple: 17.43 / 0.96 = 18.2 A. Pass. If C-31 is held, only its share of the nipple waits.<br>- INV-4 trackers: 34.9 A against 40 A. Pass.
   - The work **agrees**
5. CP. Strings 15 A, 18.75 A; C-52 and C-53 need 22.3 A against 40. Outputs 30 A, 37.5 A against 50; C-51 needs 44.6 A against 55. Pass. HC-80 input limit 40 A, pass.
   - The work **agrees**
6. AC, 480 V.<br>- A-1: 421 A, 526 A against 570. Pass.<br>- A-2, A-3: 165.4 A, 206.8 A against 230. Pass.<br>- A-4: 165.4 A, 206.8 A against 175. FAIL. 4/0 Cu or 300 kcmil Al.<br>- A-5: 96.2 A, 120.3 A against 130. Pass.<br>- Phase 1, C-46, 3 AWG, 6 conductors: 79.4 A, 99.3 A against 100; after correction 103.4 A against 115. Pass, with little margin.<br>- F-1: 1,172.2 A, 1,465 A against 1,340. FAIL. 4 sets of 500 kcmil Cu = 1,520 A. Without Phase 1 it would be 1,013.4 A, 1,267 A, which would pass. The drawn 1,200 A main and 175 A INV-4 breaker are also below the corrected currents; pointing this out is good, sizing them is not asked for.
   - The work **differs, and the work is right**: Currents match. It holds C-46 because 3 AWG, derated to 88.3 A, cannot take the 100 A breaker needed.
7. ADMIN, 208 V.<br>- MB-1, 14 units, 5-5-4: highest line = 1.90 x sqrt(25 + 25 + 25) = 16.45 A, 20.6 A against 20. FAIL.<br>- MB-2, 12 units, 4-4-4: 13.16 A, 16.5 A. Pass.<br>- MF-1, 9-9-8: 29.6 A, 37.0 A against 50. Pass. The balanced figure of 28.5 A is slightly low.<br>- C-61 homeruns in 10 AWG pass. The limit is the trunk cable. Moving one unit to MB-2 gives 14.8 A, 18.5 A on each branch.
   - The work **agrees**
8. ACCEPTABLE VARIATIONS. Rounding within 2%. Using the 75°C or raceway table for the harness legs (still fails). Treating GM-2 conduits as a full hold or releasing only C-23 and C-26 for pulling without landing. Any fix that meets the currents above, including listed or nameplate-re-rated control of INV-4 confirmed by the manufacturer, is acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- GM-2 surface. The engineer's letter (file 06, Table 1) gives 15.14 A for GM-1 and GM-2 on turf at albedo 0.20. The lagoon memo (file 08) shows GM-2 now sits on exposed white liner. The module manual (file 04, 6.2) calls for the BSI current on such surfaces. A professional drops the letter for GM-2, uses 16.87 x 1.25 = 21.1 A, and finds both the 12-conductor conduits and the 40 A tracker inputs (file 05) over limit. Wire alone does not fix it.
- GM-1 looks undersized by the ordinary method (572 A at the combiner outputs against 500 A) but is adequate under the sealed letter, which the City accepted in RFI-03. A professional uses the letter there, adds 125% once, and releases it.
- GM-1 harness. Detail 1 on sheet E-501 shows two strings on one 40 A fuse with no fuses in the legs. NEC 690.8(D) is not mentioned in any file. A professional sizes the leg for the fuse plus the other string and finds about 59 A against about 53 A.
- Roof conduits. Three conduits look alike, but Kai's walk notes (file 09), RFI-07 (wire type change) and NEC rules not in the files give different answers: C-31 fails on the rooftop adder, C-32 is exempt as XHHW-2, C-33 is covered by the 10 ft or 10% allowance. RFI-08 says the low pipes are OK to leave, but only for support spacing. The short nipple C-34 needs no bundling reduction.
- AC side. The schedule uses rated rather than maximum continuous inverter current, treats a SCADA set-point as a rating on INV-4, and omits the two Phase 1 inverters being moved to ACP-1 (RFI-09, file 10, nameplate in file 11). Together these put feeder F-1 at 1,465 A against 1,340 A.
- Electronics that set their own current. Carport wiring follows the 15 A optimizer output. Single-phase microinverters on a three-phase trunk load the phases unevenly when the count does not divide by three, which puts MB-1 over 20 A.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | GM-1 currents use the engineer's 15.14 A per string, with the continuous-duty 125% added once. | All four values within 2%: string 15.14 A; two-string trunk 30.28 A maximum, 37.9 A with 125%; combiner output (24 strings) 363.4 A maximum, 454 A with 125%. The bifacial gain is not added again, because the letter already includes the rear side. |
| c2 | 6 | GM-1 homeruns C-11 to C-14 and combiner outputs C-15 and C-16 are found adequate as drawn. | C-15/C-16: 454 A against 500 A (2 sets 350 kcmil Al at 250 A, 75°C). C-11 to C-14: about 63 A needed after 12-conductor (50%) and 35°C (0.96) factors, against 75 A for 6 AWG at 90°C. No upsizing asked for. Making the C-11 to C-14 pull conditional on the harness fix is acceptable. |
| c3 | 12 | Rejects the engineer's 15.14 A at GM-2 because the surface there is white liner, not grass. | States that the letter modeled turf at albedo 0.20, that the as-built Lagoon 2 cap is exposed white geomembrane (reflectance 0.71 new, 0.58 aged), and so the letter does not support GM-2. Sets 15.14 A aside for GM-2, keeps it for GM-1, and asks the engineer to rerun or reissue it for GM-2. |
| c4 | 7 | GM-2 string current is recalculated from the BSI rating, and the four 12-conductor conduits fail. | Isc 16.87 A (BSI) x 1.25 = 21.1 A maximum; 26.4 A with continuous duty. C-21, C-22, C-24, C-25 (12 conductors): about 43.9 A needed against 40 A for 10 AWG at 90°C, so they fail. C-23 and C-26 (8 conductors): about 31.4 A, wire passes. |
| c5 | 8 | Shows GM-2 also overloads the inverter tracker inputs, so heavier wire alone does not fix it. | Two strings per tracker give about 42.2 A against the 40 A short-circuit limit of the SR-125 (INV-2 and INV-3). Says upsizing to 8 AWG or splitting conduits cures only the wire, and gives a route that deals with both, such as a new simulation for the white liner, or changed stringing or inverter inputs with the wire fixed. Noting that only two spare trackers exist per inverter is a plus, not required. |
| c6 | 10 | Finds the GM-1 harness legs undersized because one 40 A fuse protects two parallel strings (NEC 690.8(D)). | Each 10 AWG leg needs the fuse rating plus 125% of the other string's Isc: 40 + 1.25 x 15.26 = about 59 A (57.4 A with the STC value, or 55.1 A with the letter value, also accepted). Available is about 53 A in free air at 35°C (55 A before correction), or 40 A by the raceway table. Legs fail and the harness hang is held. Proposes fused legs or one fuse per string. |
| c7 | 7 | Roof conduit C-31 fails once the rooftop heat adder for pipe close to the roof is applied. | 62 of its 118 ft sits 1/2 in. off the roof, under the 7/8 in. limit, so 33°C is added: 35 + 33 = 68°C, factor 0.58 for THWN-2. With 8 conductors (0.70), 17.43 A needs about 42.9 A against 40 A for 10 AWG. Fails. Proposes raising the pipe to at least 7/8 in. or pulling XHHW-2. |
| c8 | 9 | Passes C-32, C-33 and C-34 as drawn, each for the right reason (3 points each). | C-32: XHHW-2 is exempt from the rooftop adder; about 25.9 A needed against 40 A. C-33: the low section is only 6 ft of 128 ft, within the 10 ft or 10% allowance, so no adder; 10 conductors including spares give 0.50 and about 36.3 A against 40 A. C-34: a 14 in. nipple needs no bundling reduction; about 18.2 A. Award 3 points for each. |
| c9 | 6 | Carport string currents come from the optimizer's 15 A output rating, not from module short-circuit current. | 15 A per string (18.75 A with 125%) and 30 A per paired output (37.5 A with 125%). C-51 needs about 44.6 A after correction against 55 A for 8 AWG and passes. Corrects the schedule's 17.43 A and 34.85 A. |
| c10 | 7 | Inverter outputs use maximum continuous current, and INV-4 is not reduced for its 100 kW software setting. | INV-2, INV-3 and INV-4 are each 165.4 A (206.8 A with 125%), not 150.4 A or 120.3 A. C-42 and C-43 pass (230 A). INV-4's 2/0 Cu (175 A at 75°C) fails; needs at least 4/0 Cu (230 A) or equal. The set-point is an adjustable control setting, not a nameplate rating or a listed power control system. |
| c11 | 8 | Feeder F-1 total includes both relocated Phase 1 inverters and is found too large for the drawn wire. | 421 + 3 x 165.4 + 96.2 + 2 x 79.4 = 1,172.2 A maximum, 1,465 A with 125%. Drawn 4 sets of 400 kcmil Cu carry 1,340 A, so F-1 fails. Four sets of 500 kcmil Cu (1,520 A) or equal would carry it. Phase 1 rows are shown at 79.4 A each. |
| c12 | 6 | Micro branch MB-1 is worked out by phase, and found over its 20 A trunk cable limit. | 14 units split 5-5-4, so the highest line carries 8.66 x 1.90 = 16.5 A, or 20.6 A with 125%, over 20 A. MB-2 (4-4-4) is 13.2 A, 16.5 A with 125%, and passes. Suggests 13 and 13 (18.5 A) or another workable change. |
| c13 | 6 | The memo gives Kai a clear pull or hold call for every item on his plan, matching the workbook. | Holds C-21, C-22, C-24, C-25, C-31, C-44, C-47 and the GM-1 harness hang, and deals with MB-1. Releases C-15, C-16, C-32, C-33, C-41, C-42, C-43, C-45, C-51 to C-53 and C-62. Every plan item has a call, each hold has a reason and a next step, and it fits two pages. C-11 to C-14, C-23, C-26, C-34, C-46 and C-61 may go either way if explained. |

Fatal mistakes:

- The memo tells the crew that every conduit on the plan is fine to pull as drawn.
- Currents are not worked out for whole sections of the system (for example, no AC side or no ground-mount arrays), so the crew cannot act on it.
- The 125% continuous-duty factor is left out throughout, so every wire requirement is too low.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
