# Analyze two fiber routes for a 400G upgrade

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › demanding assignment for O\*NET task 18195

> **O\*NET task:** Analyze system performance or operational requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what data rate two long fiber routes can reliably carry, set the equipment, place three repairs, and explain unexplained signal dropouts. |
|:---|:---|
| Employer (invented) | Huron Meridian Transmission, Detroit, MI (electric transmission company) |
| To hand over | Excel workbook with link analysis and settings tab, plus Word memo of up to three pages |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 40) |
| Left for a person after the AI | **70 minutes**, so 96.9% of a person's time is saved (three judges: 62 minutes, 70 minutes, 2 hours) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cheryl Carter, Manager, Optical Transport Engineering  
> **To:** you  
> **Date:** Monday, July 20, 2026, 7:58 AM  
> **Subject:** CCI-26: what can Rouge to Hagar actually run?
>
> Morning. Between meetings, so this is quick.
>
> Corvant sent their assessment for the control center interconnect and want our signed settings sheet back so they can schedule turn-up. Before I sign, I need our own analysis of what each route can do. Harold Patterson has the steering committee Thursday and he'll be asked whether South and North both carry the full 1.6T on November 2.
>
> What I need from you:
>
> 1. For each route, the line rate and number of waves we should run, with the margin in each direction. It has to stand up to OT-REQ-0417 for the life of the system, not just on turn-up day.
> 2. The settings to go back to Corvant: launch target at every booster and in-line amp, line mode, tracking profile, and a frequency for every wave. This is what gets loaded, so it has to be complete.
> 3. Where Homer's three closure openings go, and in what order.
> 4. An answer for Duane on the random hits. He wants to know what they are and whether more launch power fixes them.
> 5. What has to be ordered, cleared or decided, by when and by whom. If it doesn't all fit by November 2, tell me what gives and what we run in the meantime. Pick something, don't give me a menu.
>
> Two files please:
>
> - An Excel workbook with the link analysis, span by span, both directions, with live formulas so Eric Johnston can change a number and follow it through. Put the settings sheet in there as its own tab.
> - A Word memo to Harold, three pages at most. He's an engineer but not an optics person, and he'll read the first paragraph in the elevator. It will get forwarded to Betty Miller at Corvant, so write it accordingly.
>
> Everything I have is in the folder: the requirement, Corvant's report and data sheets, trial traces, OTDR, two years of amp readings, the event and lightning logs, plant records, the channel plan, and a string of emails from the others.
>
> End of day Wednesday. I'm in budget reviews until then and won't be much use for questions, so if you have to assume something, write it down and keep going.
>
> Thanks,  
> Cheryl

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Channel\_plan\_2026-07-15.xlsx](inputs/Channel_plan_2026-07-15.xlsx) · Excel workbook, 9 KB
- [Corvant\_CLA-26-118\_line\_assessment.pdf](inputs/Corvant_CLA-26-118_line_assessment.pdf) · PDF, 6 KB
- [Corvant\_ED-OLS2-030\_line\_system.pdf](inputs/Corvant_ED-OLS2-030_line_system.pdf) · PDF, 4 KB
- [Corvant\_PD-CX4-011\_line\_module.pdf](inputs/Corvant_PD-CX4-011_line_module.pdf) · PDF, 4 KB
- [Fwd\_CCI-26\_loose\_ends.eml](inputs/Fwd_CCI-26_loose_ends.eml) · email, 3 KB
- [NMS\_amp\_PM\_daily\_2024-07\_2026-06.csv](inputs/NMS_amp_PM_daily_2024-07_2026-06.csv) · CSV table, 1.2 MB
- [NMS\_wave\_events\_2024-07\_2026-06.csv](inputs/NMS_wave_events_2024-07_2026-06.csv) · CSV table, 7 KB
- [OPGW\_fiber\_plant\_record.xlsx](inputs/OPGW_fiber_plant_record.xlsx) · Excel workbook, 15 KB
- [OSA\_traces\_Hagar\_2026-06-16.csv](inputs/OSA_traces_Hagar_2026-06-16.csv) · CSV table, 58 KB
- [OT-REQ-0417\_RevC\_CCI\_optical\_requirement.docx](inputs/OT-REQ-0417_RevC_CCI_optical_requirement.docx) · Word document, 38 KB
- [OTDR\_event\_tables\_2026-07.csv](inputs/OTDR_event_tables_2026-07.csv) · CSV table, 98 KB
- [lightning\_strokes\_OPGW\_corridors.csv](inputs/lightning_strokes_OPGW_corridors.csv) · CSV table, 41 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CCI-26\_link\_analysis.xlsx](output/CCI-26_link_analysis.xlsx) · Excel workbook, 286 KB
- [CCI-26\_memo\_Patterson.docx](output/CCI-26_memo_Patterson.docx) · Word document, 156 KB

CCI-26\_memo\_Patterson.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CCI-26_memo_Patterson.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CCI-26_memo_Patterson.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Cheryl,
>
> I've built the link analysis workbook, with the settings sheet as its own tab, and a three-page memo to Harold. **Please don't sign Corvant's settings.** South can carry the full 1.6T on November 2. North can carry Tier 1 (800G) that day and the rest by December 18.
>
> | Route | Run | Margin, Rouge to Hagar | Margin, Hagar to Rouge |
> |---|---|---|---|
> | South | 4 x 400G | 2.5 dB | 2.5 dB (1.0 dB until repaired) |
> | North | 8 x 200G | 5.7 dB | 5.7 dB |
>
> The requirement is 2.0 dB. North at 300G ends at 1.4 dB.
>
> - **Why North is lower:** N3, N4 and N5 are low-dispersion fiber, not the G.652.D in our plant record. Corvant relied on that record.
> - **Launch:** +1.8 dBm everywhere except +0.2 dBm into N3 to N5. Corvant's +4.0 dBm would exceed the amplifiers' total output limit.
> - **Homer's openings:**
>   1. S2, 37.4 km from Sharon, fiber 2, week of September 14. South can't run 400G without this one, and Corvant didn't list it.
>   2. S3, 52.8 km from Convis, fiber 1, same week.
>   3. N2, 61.9 km from Hadley, fiber 2, week of October 12.
> - **Duane's hits:** They are lightning, and more power won't help. Of the 39 unexplained drops, 38 match a direct strike within a second. The fix is the module's Fast tracking setting, which costs 1.0 dB and is already in the margins.
>
> **Dates that matter**
> - **Friday, July 24:** Folake orders eight more modules, \$91,200. They would be ready October 30, too tight to promise for November 2.
> - **Friday, July 31:** Aisha papers Tier 2 on South only, ending December 18. I'd take her one exception now, because it can't be requested later. Until it ends, a South outage takes Tier 2 down.
>
> **Check before you sign**
> 1. Eric needs to accept crediting a repaired splice against the 24-month loss rule. The requirement doesn't cover it, and without the credit South fails on paper.
> 2. North's figures are calculated, because no CX-4 has been tried there. 200G holds if the wave-to-wave interference is 2 dB worse than I calculated. On South, the same error uses up all the spare margin.
> 3. Fast tracking stopping the hits rests on Corvant's data sheet. The memo asks Betty to confirm it in writing.
> 4. No spares are on order. Two would add \$22,800.
>
> The memo goes out under your name. It leaves out Aisha's contract terms because Betty will see it. The workbook's Actions and Assumptions tabs include those terms and other internal notes, and the Spectrum tab names customers, so send Corvant only the Settings tab. The signature block is blank, and the wave names are placeholders for Duane to rename.
>
> Files are in output/:
> - CCI-26_link_analysis.xlsx
> - CCI-26_memo_Patterson.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 70 minutes | 4 | 3 |
| Without it | 15 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Rates, settings, repairs, order and dates are complete and agree with the source files. The memo does list the rule decision South needs, with owner and date. The remaining slips in explanation change nobody's decision.
- **15 minutes** (counts). The analysis, settings sheet, repair order and lightning answer are sound and complete. But Harold would promise the committee South's full capacity without knowing it needs a ruling nobody has given yet.
  - Say in the memo's opening that South's full capacity also needs Eric Johnston's ruling on counting the repair, and state what South would run if he refuses. (15 minutes)
- **20 minutes**. The analysis, settings and plan are sound and complete. But Harold will repeat the opening to the committee, and it leaves out a ruling South depends on, due only after the last useful date for ordering extra modules.
  - Say in the memo's opening that South's full capacity also needs Eric Johnston's ruling on counting the repair, and what South runs if he refuses. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo's opening says South's full 1.6T depends only on one repair. It also needs Eric Johnston to rule that a repaired span escapes the two-year worst-month rule. That appears only in a page 3 table, with no consequence or fallback rate given. *(missing)*
2. The memo blames North's failure at 400G only on three spans of older fiber. The workbook shows North would still fail with standard fiber throughout, at about -0.5 dB against the required 2.0, because the route is longer with more amplifiers. The fiber type only rules out 300G. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's assumptions list says launching at +1.8 dBm instead of +1.9 costs about 0.05 dB of margin. Its own calculation gives about 0.02 dB. No decision changes. *(fact or figure)*

The verdict: The engineering is sound: rates, margins, settings, repairs, lightning finding and order dates all hold up, in a working spreadsheet. The memo, however, understates what South's 1.6T promise depends on and gives the wrong main reason North cannot run 400G.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It overturns the vendor's 400G claim with a traceable, trial-calibrated calculation, then turns that into loadable settings, a repair order and a dated plan. | It catches the vendor's hidden errors and turns them into correct rates, loadable settings, repair order and one dated plan, backed by live span-by-span formulas. | It re-derives each route's real margin from the raw traces, trial and fiber records, then turns that into loadable settings and one dated plan. |
| What holds it back | The memo's opening promises South's full 1.6T without saying it also needs Eric Johnston's ruling on the repaired span, or what happens if he refuses. | The memo's opening presents South's full capacity as hanging on one repair, leaving the needed rule interpretation to a page 3 table without a fallback. | The opening says South depends only on one repair, leaving the needed ruling from Eric Johnston to a page 3 table with no fallback rate. |
| Why this grade | It finds the hidden bend, the mislabeled fiber, the flawed noise reading and the lightning cause, and gives complete usable settings. The memo understates one approval South needs and oversimplifies North's failure, but the decisions hold. | It answers all five questions correctly and usably, finding problems most engineers would miss: mislabelled fiber, a hidden bend and misleading noise readings. The understated South condition and oversimplified North explanation need a sentence each, not a redo. | It corrects the vendor's overstated margins, finds the mislabeled fiber and hidden bend, explains the lightning hits and gives one workable plan. South's approval condition is underplayed and North's cause oversimplified, but the recommended rates and settings hold. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **62 minutes**. The rates, settings, repairs, order and dates are sound and usable. But the memo misstates why North falls short, tells the supplier too much, and leaves out a change affecting live control and customer traffic.
  - Work out what the lower light levels on three North spans do to waves already running there, including control and relay traffic, and tell Harold and Cheryl, with customer notice listed. (35 minutes)
  - Correct the memo and message on why North cannot run 400G: the route is longer and noisier, and the older fiber only rules out 300G. (10 minutes)
  - Remove from the memo what the supplier should not see: the slack for late shipment, wholesale traffic having no backup, and the pointer to the full workbook. (7 minutes)
  - Make the memo's explanation of the gap to the supplier's margins add up, by stating that the two sides allow for aging differently. (10 minutes)
- **70 minutes** (counts). The rates, settings, repair order and dates are sound and can be acted on. But the memo goes to the supplier with a wrong explanation and exposed bargaining details, and stays silent on the change to live North traffic.
  - Check what the lower North light levels do to waves already running there, including relay and leased ones, then tell Cheryl and add the change and customer notice to the memo. (35 minutes)
  - Correct the memo's reason North cannot run 400G: the longer, noisier route rules it out on any fiber, and the older fiber only rules out 300G. (15 minutes)
  - Remove from the memo what the supplier should not see: the slack for late delivery, the unprotected wholesale traffic, and the pointer to the full internal workbook. (10 minutes)
  - Add the different treatment of aging to the memo's comparison with Corvant, so the listed differences add up to the margins reported. (10 minutes)
- **2 hours**. The rates, settings, repairs and order are sound and complete. But the memo gives the wrong main reason for North, tells the supplier too much, and is silent on live traffic affected by the new settings.
  - Work out how the lower North light levels affect waves already running, including control and relay traffic, then state the result and the customer notice in the memo. (50 minutes)
  - Correct the memo and message on why North cannot run 400G: the route is longer and noisier, and the older fiber only rules out 300G. (15 minutes)
  - Remove from the memo what the supplier should not see: the slack in the December date, the unprotected wholesale traffic, and the pointer to the full workbook. (10 minutes)
  - Rewrite the memo's comparison with the supplier's margins so the figures add up, including the different way each side allows for aging. (20 minutes)
  - Make the workbook's Summary verdicts follow the calculated margins and equipment-limit warnings, so a changed input cannot still show OK. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo and message blame North's failure at 400G on three spans of low-dispersion fiber. The workbook's own model shows North would fail 400G even on standard fiber, because the route is longer and noisier. The fiber type only rules out 300G. *(reasoning or advice)*
2. The new settings cut light levels on three North spans for every wave already there, including control, relay and leased customer waves. The memo and message never say so or list customer notice, and the effect on those waves is not calculated. *(missing)*
3. The memo will be forwarded to the supplier, yet it says the December date allows for a late shipment and that wholesale traffic has no backup. It also points to the full workbook, which the message says the supplier must not get. *(reasoning or advice)*
4. The memo says five things explain the gap to the supplier's margins, but its figures do not add up: South comes to 1.4 dB, not the 2.5 dB reported. It leaves out that the two sides allow for aging differently. *(reasoning or advice)*

Slips that would do no harm:

1. The Summary's written verdicts are typed text. If the engineer switches off the repair, the margin fails but the sheet still says "South can run 400G", and the settings checks still read OK. They should follow the margin. *(does not work)*
2. The Summary's "Meets requirement" cell ignores the equipment-limit checks. Entering the supplier's excessive +4.0 dBm on North triggers warnings on the route tab, but the Summary still reads OK. *(does not work)*
3. The "what if interference is worse" input does not reach the calculation of the supplier's +4.0 dBm setting on North, although the Inputs tab says everything follows. That result stays fixed when the input changes. *(does not work)*

The verdict: The engineering is sound: line rates, margins, settings, repairs, lightning finding and order dates all hold up. The memo needs fixing before it goes out: it misstates why North fails 400G, omits the effect on existing North customers, and shows the supplier the schedule slack.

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
| What it does best | It gets the right rate, settings, repair order and lightning diagnosis from scattered evidence, overturning the supplier's unsafe recommendation with a traceable span-by-span calculation. | It reaches sound rates, settings and repair choices by catching the supplier's noise-reading, fiber-type, amplifier-limit and one-direction errors, all in a live span-by-span model. | It catches the supplier's hidden errors and turns them into a firm plan with complete, loadable settings, backed by a live span-by-span calculation. |
| What holds it back | The memo, which goes to the supplier, reveals schedule slack, blames North's 400G shortfall on fiber type alone, and omits the effect on existing waves. | It never warns that lowering light on three North spans affects existing control, relay and leased waves, and it overstates fiber type as the cause. | The memo overstates fiber type as North's problem and never warns that lower light levels affect control, relay and leased waves already running there. |
| Why this grade | The decisions, loadable settings and dates are right and usable, and it catches traps many engineers would miss. The flaws are in explanation and what the supplier sees; a few memo edits would fix them. | The rates, settings, repairs, lightning answer and dates are right and usable. Most engineers would miss at least one buried trap. The faults are in explanation, supplier-facing wording and one missing warning, fixable with short edits. | The rates, settings, repairs, lightning answer and dates are sound and usable, and many professionals would miss one of these traps. The faults lie in explanation, notice to existing users and supplier-facing wording, fixable in minutes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 20 span losses (worst monthly median, 24 months) from the amplifier log: every value matches the workbook, including S2 EB at 26.04 dB
- Re-derived amplifier noise, the +20 dBm full-band cap (1.94 dBm per 75 GHz) and the nonlinear-noise formulas: South 2.5 dB and North 5.7 dB at 200G, 1.4 dB at 300G, all hold
- Matched all 46 wave events to the lightning log after time-zone conversion: 38 direct strikes within 60 m, 39 drops without known cause, 1 unexplained, 16 in the worst 12 months. All as stated
- Averaged OTDR shots from both ends at both wavelengths: S2/2 at 37.4 km, S3/1 at 52.8 km, N2/2 at 61.9 km and N6/1 at 22.6 km are real; the N4 readings are false losses. As stated
- Checked all 12 frequencies against the channel plan and the 6.25 GHz grid: no conflicts once OT-N-10 and OT-N-12 are cleared. Settings sheet covers all 20 boosters and in-line amplifiers
- Checked dates, weekdays, 13-week lead time, module count (24 needed, 16 on order, 8 short) and \$91,200: all correct
- Recalculated the workbook in LibreOffice with changed inputs: numbers follow through with no errors, but some typed verdicts and the Settings checks do not react
- Added up the memo's list of differences from Corvant: it does not reach the memo's own margins
- Read memo and settings page images: three pages, legible, chart values match the workbook

Inspector 2:

- Recomputed all 20 span/direction monthly median losses from the NMS CSV: every worst month matches the Monthly\_loss tab
- Paired both-end OTDR readings at every closure: the real faults are S2 37.4 km fiber 2, S3 52.8 km fiber 1, N2 61.9 km fiber 2 and N6 22.6 km fiber 1. N4 at 31.2 km is a false loss. All match
- Matched the wave events to the lightning log after converting Eastern time to UTC: 38 of 38 strokes within 60 m caused a drop, the next nearest is 90 m, and the March 3 event has no stroke near it. Matches
- Checked the amplifier, noise figure, filter, WSS pass and nonlinear formulas against the data sheets and theory: sound
- Recalculated the workbook in LibreOffice: South 2.55 / 2.53 dB and North 5.67 / 5.71 dB reproduce with no formula errors
- Checked all 20 launch targets and 12 frequencies against the line configuration and channel plan: complete, on grid, and no conflicts once OT-N-10 and OT-N-12 are cleared
- Checked order, burn-in, 60-day and closure dates and module counts and cost: correct
- Ran what-if cases (aging 0 with 3.85 THz lit, no S2 repair, +4 dBm on North, NLI +2 dB, N3 to N5 as standard fiber): margins follow, but Summary and Corvant\_compare miss some changes
- Viewed the memo and workbook page images: three pages, readable, and the charts match the figures

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE MARGIN IS BUILT. For each span: amplifier noise OSNR = 58.0 + launch (dBm) - span loss (dB) - noise figure (dB). Add booster noise at each add or express site (58.0 - 12.0 - 6.0 = 40 dB). Add nonlinear noise for a full 4.8 THz band. Sum as noise-to-signal ratios to get total OSNR (called GOSNR here). Margin = GOSNR - required OSNR - filter penalty - 0.5 dB (PDL/PMD) - 1.0 dB (Fast profile). Design span loss = highest monthly median in 24 months + 1.0 dB aging. A margin of 2.0 dB or more must remain.
   - The work **agrees**
2. THRESHOLDS (required OSNR plus penalties, before the 2.0 dB margin). South, 4 switch passes: 400G 22.9; 300G 19.6; 200G 15.4. North, 6 passes: 400G 23.1; 300G 19.8; 200G 15.5.
   - The work **agrees**
3. HIGHEST MONTHLY MEDIAN SPAN LOSS, dB, before aging (WB fiber 1 / EB fiber 2). S1 21.3/21.4. S2 20.6/26.0. S3 21.0/19.9. S4 19.1/19.2. N1 22.5/22.4. N2 21.2/22.1. N3 22.1/22.0. N4 22.7/22.6. N5 22.8/22.9. N6 21.5/21.0. Tolerance +/-0.2. S2 EB after repair is about 20.8.
   - The work **agrees**
4. NONLINEAR NOISE. Standard Gaussian-noise model, spans added without coherence. G.652: D about 16.8, gamma about 1.2 to 1.3 per W-km. G.655 type: D about 4.4, gamma about 1.5 to 1.9. Nonlinear OSNR per span is about 37.9 dB at +1.9 dBm on G.652 and about 33.1 dB at -0.3 dBm on G.655. Other common parameter choices move the route result by 0.4 dB or less and change no decision.
   - The work **agrees**
5. RESULTS (launch +1.9 dBm on G.652, -0.3 dBm on N3-N5). Total OSNR: South WB 25.4; South EB 24.0 as it stands, 25.5 after the S2 repair; North WB 21.0; North EB 21.0. Amplifier-noise-only OSNR: South WB 26.5, South EB repaired 26.6, North 22.2 both ways.
   - The work **agrees**
6. MARGINS. South 400G: WB 2.5; EB 1.1 as it stands, 2.5 repaired. South 300G: EB 4.4 as it stands. North 400G: -2.1. North 300G: 1.2 (2.2 with the Standard profile, which is not acceptable because of the hits). North 200G: 5.5.
   - The work **agrees**
7. WRONG TURNS AND WHAT THEY GIVE. All North spans as G.652 at +1.9 dBm: 300G shows 2.8 (false pass). One launch of +1.9 on all North spans with correct fiber: 300G shows 0.65. June losses with no aging: North 300G 2.0, South EB 400G 3.1. Corvant's +4 dBm on every span needs 4.0 + 10log(64) = 22.1 dBm total, over the 20.0 dBm limit. The +1.9 ceiling is 20.0 - 18.06.
   - The work **agrees**
8. OSNR CHECK. Interpolated readings: 30.7 dB South at +2 dBm, 27.3 dB North at 0 dBm. Trace B gives 27.4 to 27.5 dB for South. The amplifier chain, and a fit to the low-power end of the trial sweep, give the same. The chain gives 22.5 dB for North. The trial sweep fits an optimum near +4.2 dBm.
   - The work **agrees**
9. CLOSURES (two-way averages). S2 fiber 2 at 37.4 km: 0.9 dB at 1550 nm, 3.1 dB at 1625 nm, a bend. S3 fiber 1 at 52.8 km: 0.95 dB at both wavelengths, a true bad splice, worth only about 0.1 dB of route margin. N6 fiber 1 at 22.6 km: 0.55 dB at both, a true splice loss. N2 fiber 2 at 61.9 km: 0.28 and 1.05 dB, a mild bend. N4 at 31.2 and 36.3 km: one-way +0.62 and -0.38 dB, true loss about 0.1 dB each, where the 2025 replacement cable is a different fiber type.
   - The work **agrees**
10. HITS. Counting an event seen at both ends once: 28 on North and 18 on South. Excluding change work, the cable break and a shelf reset leaves 23 North and 16 South. 23 and 15 of these match strokes. North had 13 in July 2024-June 2025 and 10 in the next 12 months; South had 6 and 9. The worst rolling 12 months are 16 and 9. Counts within 2 of these are acceptable. The one unmatched South event is March 3, 2026.
   - The work **agrees**
11. SPECTRUM. North gaps free end to end: 191.575-191.775, 191.925-191.975, 192.025-192.075, 192.825-193.025, 193.825-193.925, 193.975-194.025, 194.825-194.925, 195.825-195.875 THz. These hold 2, 0, 0, 2, 1, 0, 1, 0 waves, six in all. Clearing OT-N-10 and OT-N-12 gives 8. Four can be placed at once for Tier 1. South is open from 192.025 to 195.525 THz, so Corvant's South frequencies (193.600, 193.675, 193.750, 193.825) are fine. Any non-overlapping set on 6.25 GHz steps is acceptable.
   - The work **agrees**
12. MODULES. South 4 waves + North 8 waves = 12 waves x 2 ends = 24; 16 are on PO 88-20417; 8 more at \$11,400 = \$91,200. November 2 less 14 weeks is July 27, 2026. Clearing the old carriers needs about two weeks' notice, so the request goes in by mid-October at the latest.
   - The work **agrees**
13. ACCEPTABLE ALTERNATIVES. A launch up to 1 dB below the stated values if margins still pass. One lower launch on N6 or N2 to simplify settings, if shown. Holding one or two closure openings in reserve. Spares above 24 modules. Other sound nonlinear models, or the trial sweep scaled to full load with a separate adjustment for N3-N5. Starting South at 300G until the repair is proven over a winter is acceptable only if Tier 1 is still met on both routes and the Tier 2 shortfall is dealt with openly.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Noise hidden by filtering. Corvant's report reads OSNR from the gaps beside each channel. Intermediate switches remove noise from empty slots, so the reading is 3 dB (South) to 5 dB (North) too good. The analyst uses the laser-off trace (Trace B in the OSA file) and an amplifier-chain calculation instead.
- Trial channel without neighbors. The launch sweep in Corvant's report was run on an isolated channel (its neighbors are in the channel plan). The requirement demands a full band. Nonlinear noise is therefore about 5 dB higher than the trial shows, and total amplifier power caps launch at +1.9 dBm. The analyst recalculates for full load.
- Wrong fiber type in the plant record. N3-N5 are listed as G.652.D, but the 2016 acceptance tab shows dispersion and mode field of G.655-type fiber, and the cables date from 1999-2000, before G.652.D existed. The analyst lowers launch on those spans and recalculates North. Believing the record makes 300G look compliant at about 2.8 dB.
- A fault that only shows in winter, in the direction nobody tested. The S2 fiber 2 bend appears by combining the two-wavelength OTDR data, two winters of amplifier readings and a 2024 work order. Corvant looked only at fiber 1 at 1550 nm. The analyst makes the repair a condition of 400G and plans for it to be proven in the cold.
- Hits blamed on low light. Event times are in UTC and stroke times in Eastern. Once aligned, they show lightning causing the losses with no change in power. Knowing that lightning on ground-wire fiber causes very fast polarization rotation leads to the Fast profile. Its 1.0 dB cost then rules out 300G on North.
- Not everything fits. 200G on North needs 8 waves, but only 6 fit in the broken-up spectrum and only 16 modules are on order. The analyst clears two dead carriers, orders 8 modules within a week, and protects Tier 1 on both routes first. Running 6 x 300G avoids both problems and is tempting, but misses the 2.0 dB margin.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | South route: rate, wave count and margin in each direction are right, with the repair condition stated. | South runs 4 waves at 400G, on condition that the span S2 (Sharon-Convis) closure at 37.4 km is repaired. Residual margin at end of life, worst season, full band, Fast tracking: about 2.5 dB westbound (Rouge to Hagar) and about 2.5 dB eastbound after repair. Accept 2.0 to 3.0 dB each way. Eastbound before repair is about 1.1 dB (accept 0.6 to 1.7), which is below the required 2.0 dB. |
| c2 | 9 | North route: rejects 400G and 300G, and runs 8 waves at 200G, with margins shown. | North runs 8 waves at 200G (DP-QPSK). 400G fails by a wide margin (residual about -2 dB). 300G also fails: about 1.2 dB residual in each direction (accept 0.7 to 1.8) against the required 2.0 dB. 200G has about 5.5 dB (accept 4.8 to 6.3). Closure repairs on North do not rescue 300G. |
| c3 | 8 | Nonlinear noise is calculated for a full band, and the trial's +4 dBm optimum is not simply reused. | The budget combines amplifier noise and fiber nonlinear noise (Gaussian-noise model or equivalent) for a full 4.8 THz band. It says the June trial channel had no close neighbors, so its +4 dBm optimum misses most of the cross-channel nonlinear noise. Full-band nonlinear noise on South is about 5 dB higher than the trial shows (accept 3 to 7). Optimum launch falls to roughly +2 to +3 dBm on standard fiber. |
| c4 | 8 | Finds that spans N3, N4 and N5 are not G.652 fiber, and treats them differently. | States that N3, N4 and N5 (Corunna to Trowbridge) are non-zero dispersion-shifted fiber (G.655 type), although the plant record and Corvant both say G.652.D. Evidence: 2016 dispersion of about 376-400 ps/nm per span (about 4.4 ps/nm/km, against about 17), mode field 8.4 µm against 10.4. Concludes that nonlinear noise is much higher there (roughly 9 dB at equal power) and uses it in the North budget. |
| c5 | 7 | Launch targets are set per amplifier, near the optimum, and within the +20 dBm limit at full load. | G.652 spans (S1-S4, N1, N2, N6): between +1.0 and +1.9 dBm per 75 GHz. The ceiling is +1.9 because 64 channels x 75 GHz must stay within +20.0 dBm total. N3, N4, N5: between -1.0 and +1.0, ideally about -0.3 to 0. Every booster and in-line amp is covered in both directions. Says that +4 dBm would need about +22 dBm total and cannot be held. |
| c6 | 6 | Shows that Corvant's OSNR readings are too high, with the corrected values and the reason. | Explains that the wavelength-selective switches at intermediate sites block noise in the empty gaps beside the channel, so noise interpolated from the gaps is too low. Corrects South from 30.7 dB to about 27.4 dB (27.0 to 27.8) using Trace B, where the laser is off and the noise under the channel is visible. Corrects North OT-N-07 from 27.3 dB to about 22.5 dB (22.0 to 23.0) by amplifier-chain calculation. |
| c7 | 8 | Identifies the cold-sensitive bend on S2 fiber 2 (eastbound) as what limits South. | Names the closure at 37.4 km from Sharon on fiber 2. Combines at least two of these: loss at 1625 nm about 3.1 dB against 0.9 dB at 1550 nm; span loss rising from about 20.4 dB (Aug 2024) and 21.4 dB (June 2026) to a 26.0 dB monthly median in January 2026; onset after the closure was opened in September 2024. Calls it a fiber bend (macrobend), not a bad splice. Notes that the trial ran westbound only and in summer, so it could not see this. |
| c8 | 6 | Assigns the three closure openings sensibly, and rejects Corvant's N4 re-splice with the right reason. | S2 at 37.4 km, fiber 2, goes first, in the week of September 14, to re-dress the tray. N4 at 31.2 km is not opened: its 0.62 dB one-way reading averages to about 0.11 dB when shot from both ends, because two fiber types join there. Other openings may go to S3 fiber 1 at 52.8 km (a real 0.95 dB splice), N2 fiber 2 at 61.9 km, N6 fiber 1 at 22.6 km, or be held back for a second try at S2, with a reason. Says no North repair changes the North rate. |
| c9 | 8 | Explains the random hits as lightning-driven polarization changes, and says launch power will not fix them. | Matches events to strokes after converting Eastern time to UTC: all 23 unexplained North hits and 15 of 16 unexplained South hits fall within about 1 s of a close stroke (under 60 m, about 48 kA or more). This gives about 10 to 13 a year on North and 6 to 9 on South, against a limit of 2. States that stroke current in the ground wire rotates the light's polarization faster than the receiver can follow. Received power and margin were normal, so more power does not help. |
| c10 | 6 | Selects the Fast tracking profile on every new wave, and charges its 1.0 dB to the budget. | Settings show Fast on all South and North waves at both ends. The 1.0 dB appears in the required OSNR of every budget. Says, or shows in the numbers, that without it North 300G would appear to pass at about 2.2 dB, so the choice decides the North rate. |
| c11 | 6 | North frequency plan fits eight 75 GHz waves by clearing the right two old carriers. | Says only six 75 GHz waves fit today, although about 800 GHz is free end to end, because the gaps are broken up. Clears OT-N-10 (193.050 THz) and OT-N-12 (193.950 THz). Leaves OT-N-13, the EMS standby, in place. Lists eight centers with no overlaps, such as 191.6125, 191.6875, 192.8625, 192.9375, 193.0125, 193.8625, 193.9375, 194.8625 THz. Also lists four clear South frequencies. |
| c12 | 7 | Gives one dated plan covering modules, Tier 1 priority and what runs if something slips. | Counts 24 modules needed against 16 on order. The 8 extra (about \$91,200) must be ordered by about July 27, 2026 (13 weeks plus 1 week before November 2). Splits the first 16 as 4 waves per route: South 4 x 400G and North 4 x 200G, so Tier 1 (800 Gb/s) is on both routes on November 2. If the extra modules slip, Tier 2 runs on South only for up to 60 days with Aisha Lane's agreement. If the S2 repair slips or fails in the cold, South drops to 300G per wave. Names who acts. |
| c13 | 7 | The workbook can be followed and re-run span by span, in both directions, from live formulas. | All 20 span-fiber cases show loss, aging, launch, gain, noise figure, amplifier noise and nonlinear noise, then sum to a route result and margin. Changing one span loss or launch value changes the margin. Inputs are separate and sourced, units are given, there are no error cells, and the settings tab agrees with the budget tab and the memo. |
| c14 | 5 | The memo lets a non-specialist executive answer the November 2 question from its first paragraph. | The opening says what each route will carry on November 2, what that depends on, and the decision needed this week. Optical terms are explained or avoided. Differences from Corvant are stated factually, in a tone fit to forward to them. Main uncertainties are named, including that a summer repair of a cold-weather fault is only proven in winter. Three pages or fewer. |

Fatal mistakes:

- Tells Harold Patterson or Corvant that North can run 400G waves, or returns Corvant's settings (+4 dBm, 400G, Standard) for signature as they stand.
- Commits South to 400G with no mention of any eastbound winter loss problem on span S2.
- Clears or places a wave over live traffic, such as the EMS standby OT-N-13, the relay wave OT-N-11 or a leased block.
- No usable settings sheet, or no link calculation behind the stated rates.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
