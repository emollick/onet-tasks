# Write the etch and bond QC procedure

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › everyday assignment for O\*NET task 16502

> **O\*NET task:** Develop formal documentation for microelectromechanical systems (MEMS) devices, including quality assurance guidance, quality control protocols, process control checklists, data collection, or reporting.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a signature-ready quality control procedure and matching Excel lot data sheet for etching and bonding a silicon gas chromatography chip, with limits worked out from this year's log. |
|:---|:---|
| Employer (invented) | Logan Branch Instruments, Inc., Bellefonte, PA |
| To hand over | QC procedure (Word) and lot data sheet (Excel) |
| Time a person needs from scratch | **18 hours** (three estimates: 17, 18, 18) |
| Left for a person after the AI | **50 minutes**, so 95.4% of a person's time is saved (three judges: 45 minutes, 50 minutes, 75 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Heather Sanchez <hsanchez@loganbranchinst.com>  
> **To:** MEMS Engineering  
> **Date:** Tuesday, October 13, 2026, 11:52 AM  
> **Subject:** FW: IA-26-07 finding 3, etch and bond inspection
>
> Between meetings, so quickly. See Joshua's note below. I need the QC procedure for LBC-2 etch and bond written and ready to sign. Two files:
>
> 1. QCP-031 Rev A, in Word, on Kelly's template. Covers Ops 040 through 080 plus the monthly shear monitor. What we check, on which wafers, with which gauge, the limits, and what the tech does when something is out.
> 2. F-031-1 Rev A, the lot data sheet that goes with it, in Excel. One file per lot. Pre-run checks for the etcher and bonder, all the readings, sign-offs. It should flag anything out as they type it in. Put the shear monitor on its own tab.
>
> Work the limits out from this year's log the way QS-012 says. Don't carry over the numbers on the bench card. The card comes down when this is released.
>
> The techs will use both at the bench, so write it for them. Jacob already keeps the running charts, so no charts needed.
>
> Gabriel wrote down what they do when things go wrong. That's attached with everything else. Leave the signatures and effective date blank.
>
> Friday noon please. Gabriel and Aisha need time to read it before Joshua comes back on the 27th.
>
> Heather Sanchez  
> Quality Manager, Logan Branch Instruments, Bellefonte, PA
>
> ---------- Forwarded message ----------  
> **From:** Joshua Warren  
> **To:** Heather Sanchez  
> **Cc:** Keisha Rios, Kelly Montgomery  
> **Date:** Friday, October 9, 2026, 3:08 PM  
> **Subject:** IA-26-07 finding 3, etch and bond inspection
>
> Heather,
>
> Finding 3, minor. LBC-2 post-etch and post-bond inspection runs from a laminated card with no document number. Nobody could show me where its limits came from. Lots 26-043 and 26-044 both have depth readings outside the card and no record that anyone acted on them. The traveler points to the card at Ops 050 and 080.
>
> I need a released procedure and form to close this. I'll recheck October 27.
>
> Joshua

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Black\_etch\_bond\_reaction\_notes.eml](inputs/Black_etch_bond_reaction_notes.eml) · email, 3 KB
- [DS-2210\_RevC\_LBC-2\_wafer\_spec.pdf](inputs/DS-2210_RevC_LBC-2_wafer_spec.pdf) · PDF, 167 KB
- [Fab\_gauge\_register.xlsx](inputs/Fab_gauge_register.xlsx) · Excel workbook, 7 KB
- [LBC-2\_etch\_bond\_log\_2026.xlsx](inputs/LBC-2_etch_bond_log_2026.xlsx) · Excel workbook, 32 KB
- [QS-012\_RevC\_SPC\_and\_sampling.pdf](inputs/QS-012_RevC_SPC_and_sampling.pdf) · PDF, 45 KB
- [QT-02\_RevD\_QCP\_template.docx](inputs/QT-02_RevD_QCP_template.docx) · Word document, 38 KB
- [TR-2210\_RevF\_traveler\_LBC-2.pdf](inputs/TR-2210_RevF_traveler_LBC-2.pdf) · PDF, 63 KB
- [bench\_card\_photo.jpg](inputs/bench_card_photo.jpg) · picture, 150 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [F-031-1\_RevA\_LBC-2\_lot\_data\_sheet.xlsx](output/F-031-1_RevA_LBC-2_lot_data_sheet.xlsx) · Excel workbook, 45 KB
- [QCP-031\_RevA\_LBC-2\_etch\_and\_bond\_inspection.docx](output/QCP-031_RevA_LBC-2_etch_and_bond_inspection.docx) · Word document, 140 KB

QCP-031\_RevA\_LBC-2\_etch\_and\_bond\_inspection.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="QCP-031_RevA_LBC-2_etch_and_bond_inspection.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="QCP-031_RevA_LBC-2_etch_and_bond_inspection.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Heather,
>
> QCP-031 Rev A and F-031-1 Rev A are ready for Gabriel and Aisha to read. I filled in the approver names. Signatures, dates, effective date, "Prepared by" and Author are blank. Check the form once in Excel before release; I tested its flags in LibreOffice with 37 made-up lots.
>
> **New limits (QS-012)**
>
> | | Spec | Control limits | Slots measured |
> |---|---|---|---|
> | Depth, lot mean | 228–252 µm | 236.2–245.8 µm | 1, 6 |
> | Width, lot mean | 95–105 µm | 99.4–103.7 µm, interim | 1, 3, 6 |
> | Non-uniformity, highest wafer | 2.5% | 1.60% | 1, 6 |
> | Void area, highest wafer | 2.0% | 1.14% | all |
> | Bow, highest wafer | 60 µm | 54.5 µm | 1, 6 |
>
> - **Baseline:** the Rev F lots, 31 for etch and 30 for bond. I left out 26-024E (engineering), 26-031 (helium leak), and 26-037 for bond only (bad thermocouple).
> - **More width work:** QS-012 now requires a third wafer, and three readings per site on CDM-03.
> - **Shear:** spec limit only, because there are just 7 monitors since Rev F.
>
> **Before Joshua returns on the 27th**
> - **Traveler:** TR-2210 still says "see bench card" at Ops 050 and 080. It needs a revision, or finding 3 stays partly open.
> - **Lots 26-043 and 26-044:** both are inside the new limits. But 23 of the 46 product lots this year had a depth reading outside the card, so he may ask about the rest.
> - **Shear monitor timing:** in 7 of 10 months, product was bonded before that month's monitor. The procedure now forbids this, so Keisha should know.
>
> **Questions for you, Gabriel and Aisha**
> 1. Can Aisha release holds when Gabriel is out? QS-012 names only Process Engineering. I wrote it Gabriel's way.
> 2. Can Gabriel change the cycle count for one lot? The traveler says exactly 390. I have him write the change on both the form and the traveler.
> 3. Can a wafer with an open edge and void area over 2.0% be rebonded? Gabriel's notes allow one rebond. QS-012 makes it an NCR first, so I followed QS-012.
> 4. Who checks the sheet when Jacob ran the lot himself? The procedure doesn't say.
> 5. Which EHS documents cover the ST-12 strip and the shear tester? The traveler names none, and section 7 says so.
>
> **Gaps I filled**
> - A failed pre-run check means don't load, and call Process Engineering.
> - Send-ahead non-uniformity over 1.60% also stops the lot.
> - Quality releases gauge problems.
> - A failed shear coupon also gets an NCR.
> - I took Keisha's role to be production scheduling.
>
> **At release**
> - Enter the effective date on the form's Limits tab. The sheets are locked without a password.
> - Jacob's charts need the new center lines and limits (section 11.2).
>
> Files are in output/:
> - QCP-031_RevA_LBC-2_etch_and_bond_inspection.docx
> - F-031-1_RevA_LBC-2_lot_data_sheet.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 50 minutes | 3 | 2 |
| Without it | 80 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The limits, sampling and layout are sound and match the company's data. But the form can close a bad lot without recorded action, the very audit finding, and one rebond instruction bypasses a hold the site standard requires.
  - Change the data sheet so a flagged lot cannot close until it shows who was told and, for out-of-specification results, the nonconformance report number. Then test it. (25 minutes)
  - Correct the rebond rule in both files: an unclosed edge with voids above 1.14% holds lot and bonder until Process Engineering releases both, and the warning survives new readings. (30 minutes)
  - Add space on the form for a second clean's bath temperature, time and rinse reading, include them in the checks, and tell technicians to record these readings for every clean. (20 minutes)
- **80 minutes** (counts). The limits, sampling and gauges are right and both files are well built. But the form can close a bad lot without recorded action, the very audit complaint, and one rebond instruction skips a hold the site standard requires.
  - Change the data sheet so an out-of-specification lot cannot be closed until a nonconformance report number and the person told are both filled in, then test it. (25 minutes)
  - Put the lot and bonder on hold before rebonding any wafer with 1.14% to 2.0% voids, in both files, and keep that warning showing after new readings go in. (35 minutes)
  - Add spaces on the form for a second clean's bath temperature, time and rinse reading, check them, and tell technicians in the cleaning steps to record all three. (20 minutes)
- **85 minutes**. The limits, sampling and layout are sound and match the company standard. But the form can close a bad lot without proof anyone was told, which was the audit complaint, and one rebond path skips a required hold.
  - Make the data sheet refuse to close an out-of-limits lot until it shows who was told and, where required, the nonconformance report number; then test it. (25 minutes)
  - Change the rebond instructions and form so voids between 1.14% and 2.0% hold the lot and bonder until Process Engineering releases both, and the warning survives new readings. (35 minutes)
  - Add space on the form for the second clean's bath temperature, time and rinse reading, include them in the checks, and tell technicians to record them for each clean. (25 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The data sheet says "OK to close" for an out-of-specification lot with no nonconformance report number and nobody recorded as told. Any initials and a date clear it. It should require both, because the audit finding was about unrecorded action. *(does not work)*
2. A wafer with an unclosed edge and 1.14% to 2.0% voids is rebonded at once, and the new readings erase the warning. The site standard puts the lot and bonder on hold until Process Engineering releases both. *(reasoning or advice)*
3. The procedure says acid bath temperature, time and rinse purity are recorded for each clean, but the form has room for only one set. A permitted second clean must overwrite the first readings or go unrecorded, and the form still says OK. *(missing)*

Slips that would do no harm:

1. The pre-bond clean steps tell the technician to type in only the spin dry time. They never say to record the bath temperature, bath time or rinse reading, although the form stays unfinished without them. *(missing)*

The verdict: The limits, sampling and gauge choices are correct and traceable to this year's log, and the procedure is clear for bench use. But the form can close a failed lot without a nonconformance number, and rebonding a wafer wipes out a required hold.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every control limit recalculates correctly from the log, with the right lots excluded, and the basis is laid out so an auditor can trace it. | Every control limit recomputes correctly from the log under the site standard, with the right lots excluded and the basis fully shown for the auditor. | Every control limit recalculates correctly from this year's log, with the right lots left out and the reasons, sampling and gauge choices fully explained. |
| What holds it back | The form can clear an out-of-specification lot for closing without a nonconformance number or anyone recorded as told, which touches the audit finding itself. | The form can say "OK to close" on an out-of-spec lot with no nonconformance number or person told, which is close to the audit finding itself. | The form lets an out-of-specification lot close without a nonconformance number or anyone recorded as told, which is the gap the auditor raised. |
| Why this grade | The limits, sampling and gauges are right, and technicians get clear steps and a form that flags problems live. The closing check and rebond rule need small fixes, but most professionals would leave more to correct. | Limits, sampling and gauge rules are all right, and technicians can follow both files at the bench. Gaps in the closing check, rebond hold and second-clean record need fixing, but most professionals would leave more. | The limits are right, the steps are easy to follow at the bench, and the form flags bad readings live. A few form checks and the rebond rule need tightening before signing, but those are small fixes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The limits recalculate correctly and the procedure is complete and clear. But the form can close a failed lot without its report number, the kind of missing record the audit found, and can hide a required hold.
  - Make the form refuse to close a lot with an out-of-specification reading until the nonconformance report number is entered, then test it. (20 minutes)
  - Make the rebond section check a wafer's first readings against the control limits too, so the required hold on lot and bonder still appears. (20 minutes)
  - Correct the procedure's rounding sentence so readings are compared with the specification unrounded, as the form already does. (5 minutes)
- **50 minutes** (counts). The limits are correct and the procedure is complete and clear. But the form can approve closing a lot with no failure report number, the kind of missing record the audit found, and rebonding can hide a required hold.
  - Make the form refuse to close a lot with an out-of-specification reading until the nonconformance report number is entered, then test it. (20 minutes)
  - Make a rebonded wafer's first void and bow readings also trigger the hold when they pass the control limit, and say so in the procedure. (25 minutes)
  - Correct the procedure's rounding sentence so readings are compared with the specification unrounded, matching what the form does. (5 minutes)
- **75 minutes**. The limits, sampling and reaction steps are sound and match the company's standard. But the form can approve closing a lot with holds or failure records missing, which is the very gap the audit found.
  - Make the form refuse to close a lot with an out-of-specification reading until the nonconformance report number is entered, then test it. (15 minutes)
  - Make the form check a rebonded wafer's first void and bow readings against the control limits too, so the required lot and bonder hold appears and needs release. (25 minutes)
  - Change the release check so one release line cannot clear several faults of the same kind, and a later fault still blocks closing. (30 minutes)
  - Correct the procedure's rounding rule so readings are compared with the specification unrounded, matching what the form already does. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The form says "OK to close" for a lot with an out-of-specification reading even when the nonconformance report number is blank. It should refuse until the number is entered, because missing records of action are what the audit found. *(does not work)*
2. When a wafer is rebonded, its first readings are checked only against the specification. A first void area of 1.80%, over the 1.14% control limit, passes as OK, so the required hold on the lot and bonder disappears. *(does not work)*
3. One release line clears every fault under the same check name. With two wafers failing the bond current check and one release entered, the form says "OK to close", so a later fault can go through unreleased. *(does not work)*

Slips that would do no harm:

1. The procedure says to round results to the decimals shown before comparing with a limit. Read literally, 2.04% void area passes the 2.0% specification, yet the form rejects it. Readings should be compared with the specification unrounded. *(wording)*
2. The "Time told" column rejects a time such as 14:35, and its error message asks only for a date. It needs date and time together, which only the pop-up hint says; the heading and error should say so too. *(does not work)*

The verdict: The limits, sampling plan, gauge choices and reaction steps are correct and follow the company standard. The form flags bad readings well, but its closing check can pass lots with a missing nonconformance number, an unreleased fault or a hidden rebond signal.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All five sets of control limits follow the company standard, match my recalculation from the log, and come with a fully documented basis an auditor can trace. | Control limits, exclusions, sampling and gauge choices all follow the company standard, recompute correctly from the log, and feed a clear bench-level reaction plan. | Every control limit matches a recalculation from the log under the company standard, with exclusions, sampling and interim status correctly handled and explained. |
| What holds it back | The form's closing check can say "OK to close" with a missing nonconformance number or a second unreleased fault, weakening the record the audit wanted. | The form's closing check can say "OK to close" with a nonconformance number missing or a second fault unreleased. | The form can say "OK to close" with a blank nonconformance number or a second unreleased fault, the same gap the audit found. |
| Why this grade | The limits are right, the bench instructions and reaction plan are clear, and real conflicts are raised for decision. The form's closing check has gaps to fix, but most professionals' forms would check far less. | The limits are right, the procedure is usable at the bench, and open questions are raised honestly. The form still flags bad readings; its closing-check gaps need fixing, but most professionals' forms would have more. | The limits are right, the procedure is usable at the bench, and the form flags bad readings as typed. The closing check has real holes needing a quick fix, but most professionals' forms would check less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all control limits from the log under QS-012 (31 etch lots, 30 bond lots, 2.66 x average moving range). All match: 236.2-245.8, 99.4-103.7, 1.60, 1.14 and 54.5.
- Recalculated Ppk: depth 1.47, width 1.22, non-uniformity 2.47, void 3.25, bow 1.52. The sampling plan and the interim status of the width limits are correct.
- Checked the exclusions (26-024E, 26-031, 26-037 for bond only) against the log notes. Correct.
- Checked the 11.6 baseline lot-point table, the send-ahead statements and the shear monitor statements (7 monitors, lowest 136 N = 15.1 MPa). Correct.
- Checked the message claims: 23 of 46 product lots had a depth reading outside the card, and product was bonded before the monitor in 7 of 10 months. Both correct.
- Compared the gauges, pre-run limits, specification limits, die map and site layout with the gauge register, traveler and DS-2210. They match.
- Compared the reaction plan with Gabriel's notes and QS-012. It agrees, apart from how R12 and R14 interact (reported).
- Filled in 15 made-up lots and recalculated them in LibreOffice. A clean lot closes, and every out-of-spec value tried, the send-ahead stop, the grass count and the reject count are flagged.
- Tested the form with an out-of-spec depth, a release and no NCR number. The form says OK to close.
- Tested the form with a first void of 1.80% recorded in the rebond section and 0.5% after rebond. No hold is shown and the form says OK to close.
- Viewed all page images of both files. No overlapping or unreadable parts found.

Inspector 2:

- Recalculated the baseline from the log: 31 etch lots and 30 bond lots, with 26-024E, 26-031 and 26-037 (bond only) left out. The exclusions follow QS-012 2.1 to 2.3.
- Recalculated all five control limits with 2.66 x average moving range. Depth 236.2-245.8, width 99.4-103.7, non-uniformity 1.60, void 1.14 and bow 54.5 all match.
- Recalculated Ppk: depth 1.47, width 1.22, non-uniformity 2.47, void 3.25, bow 1.52. The slot choices and the interim flag on width only are correct.
- Compared all 31 rows of lot points in section 11.6 with the log. They match.
- Checked claims in the message: 23 of 46 lots outside the card, 7 of 10 months bonded before the shear monitor, 7 Rev F monitors. All are true.
- Checked gauges, P/T rules, spec limits, pre-run settings and the die and site map against the register, DS-2210 and TR-2210. No errors found.
- Compared the reaction plan with Gabriel's notes and QS-012 section 6. It is consistent, and the departures are disclosed in the message.
- Ran about 35 made-up lots through the form in LibreOffice. Out-of-spec, rule 1, send-ahead, time since spin dry, shear, reject and gauge flags fired correctly.
- Tested the 'Ready to close?' logic with incomplete and repeated hold records. Two gaps found, reported below.
- Looked at the pages of both files, apart from the form's Limits page, which I checked cell by cell. Nothing clipped, overlapping or left over from the template.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Baseline: traveler Rev F lots from 21 Apr 2026 on. Engineering lot 26-024E is out everywhere. 26-031 (helium leak, NCR 26-041) is out of the etch baseline and was never bonded. 26-037 (heater thermocouple, NCR 26-058) is out of the bond baseline only. That leaves 31 lots for etch (26-015 to 26-047, 21 Apr to 2 Oct) and 30 for bond (to 5 Oct).
   - The work **agrees**
2. Channel depth, lot mean, individuals chart with mean +/- 2.66 x average moving range: center 241.0, control limits 236.2 to 245.8 um (average moving range 1.80). Specification 228 to 252 um at every site. Ppk 1.47, so 2 wafers, slots 1 and 6.
   - The work **agrees**
3. Channel width, lot mean: center 101.5, control limits 99.4 to 103.7 um (average moving range 0.79). Specification 95 to 105 um. Ppk 1.22, so 3 wafers, slots 1, 3 and 6. The baseline used 2 wafers, so these limits are interim and are recalculated after 20 lots on the new plan.
   - The work **agrees**
4. Upper control limits only, highest wafer in the lot: depth non-uniformity 1.60% (center 1.15, specification 2.5%), void area 1.14% (center 0.66, specification 2.0%), bow 54.5 um (center 39.9, specification 60 um). Bow Ppk is 1.52, so slots 1 and 6. Non-uniformity follows depth. Void imaging and visual checks are on all 6 wafers.
   - The work **agrees**
5. Gauges: depth WLI-02 (7.8%), width CDM-03 (18.6%, so three refocused readings per site, averaged), void IMG-01, bow BOW-01, visual MIC-04, shear SHR-01. PRO-01 cannot reach the trench floor, CDM-01 is over 30%, and WLI-01 is out of service.
   - The work **agrees**
6. Shear monitor: 5 coupons of 3.0 x 3.0 mm each month before product. Minimum 10 MPa on 9 mm2 is 90 N each, and the break may not follow the bond line. There are only 10 monitors this year, under the 20 needed, so only the specification limit applies.
   - The work **agrees**
7. Reaction plan: any reading out of specification means hold, NCR on F-009-1 the same shift and MRB disposition. Outside a control limit but in specification means lot and tool on hold until Process Engineering releases both in writing, with no NCR. No re-etch after strip, one extra ST-12 strip for residue, one rebond for an unclosed edge without a particle, one repeat clean if 2 h is passed. More than 4 of 21 dies rejected, etch and bond together, is out of specification.
   - The work **agrees**
8. Pre-run checks on the form match traveler Table 1: 9 for DRIE-1 and 7 for BND-1, such as platen 10 +/- 1 C, helium leak-up 15 mTorr/min maximum, heaters 380 +/- 5 C and -800 +/- 10 V. Each bonded wafer also records peak current, end current at 10% of peak or less, and at least 15 min at voltage.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
