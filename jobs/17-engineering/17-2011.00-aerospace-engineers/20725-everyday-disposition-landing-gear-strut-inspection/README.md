# Disposition landing gear strut inspection findings

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Aerospace Engineers](../README.md) › everyday assignment for O\*NET task 20725

> **O\*NET task:** Evaluate product data or design from inspections or reports for conformance to engineering principles, customer requirements, environmental regulations, or quality standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Evaluate inspection findings on an overhauled cargo aircraft landing gear strut, decide what to accept, rework, hold or reject, and give the shop its rework dimensions. |
|:---|:---|
| Employer (invented) | Stones River Landing Gear Services, LLC, Nashville, TN |
| To hand over | Completed Excel disposition form with rework dimensions and holds |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deborah Contreras, Engineering Manager <d.contreras@stonesriverlg.com>  
> **To:** Mason Crawford <m.crawford@stonesriverlg.com>  
> **Cc:** Layla Rios; Ronald Ramirez  
> **Date:** Monday, March 16, 2026, 7:42 AM  
> **Subject:** WO 26-0417, Kestrel Ridge MLG strut, engineering dispositions
>
> Mason,
>
> Tyrone and Harold closed inspection on the Kestrel Ridge strut Friday (S/N BLS-0318, LH). It's yours to disposition. I need the EF-032 filled in by noon Wednesday, as one Excel file, ready for me to check and sign.
>
> All three tabs:
>
> 1. Dispositions. Every D- and N- tag gets a call, with the limit you used and the reason.
> 2. Rework dimensions. Ronald's machinists and platers work straight off this tab, so give them real numbers: what to grind or bore to, plating per side, bushing ODs, flange thickness. He wants to load the grinder Thursday.
> 3. Holds and approvals. Layla calls Victoria Nguyen at Kestrel Ridge Thursday morning and will work from this tab. Adaeze will use it to start any DER request, so put the numbers she needs in it.
>
> Read the repair order before you start. Kestrel Ridge is tighter than the manual in a few places, and the life-limited parts status is on the back of it.
>
> We have RS-0142 approved for outboard journals. Use it if the axle qualifies. If something is outside the manual and we have no data for it, it's a hold. Don't stretch a limit.
>
> Attached:
> - CMM_32-11-07_Rev14_extract.pdf
> - DIM-26-0417_dimensional_report.xlsx
> - NDT-26-0417_NDT_visual_report.pdf
> - Kestrel_Ridge_RO_58213.pdf
> - RS-0142_RevB_axle_journal_repair.pdf
> - EP-12_RevF_engineering_disposition.docx
> - EF-032_RevC_disposition_form.xlsx (blank)
>
> Save it as EF-032_WO-26-0417.xlsx.
>
> Deborah

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CMM\_32-11-07\_Rev14\_extract.pdf](inputs/CMM_32-11-07_Rev14_extract.pdf) · PDF, 297 KB
- [DIM-26-0417\_dimensional\_report.xlsx](inputs/DIM-26-0417_dimensional_report.xlsx) · Excel workbook, 13 KB
- [EF-032\_RevC\_disposition\_form.xlsx](inputs/EF-032_RevC_disposition_form.xlsx) · Excel workbook, 10 KB
- [EP-12\_RevF\_engineering\_disposition.docx](inputs/EP-12_RevF_engineering_disposition.docx) · Word document, 38 KB
- [Kestrel\_Ridge\_RO\_58213.pdf](inputs/Kestrel_Ridge_RO_58213.pdf) · PDF, 4 KB
- [NDT-26-0417\_NDT\_visual\_report.pdf](inputs/NDT-26-0417_NDT_visual_report.pdf) · PDF, 51 KB
- [RS-0142\_RevB\_axle\_journal\_repair.pdf](inputs/RS-0142_RevB_axle_journal_repair.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EF-032\_WO-26-0417.xlsx](output/EF-032_WO-26-0417.xlsx) · Excel workbook, 21 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Deborah,
>
> The EF-032 for WO 26-0417 is filled in on all three tabs and ready for you to check and sign. All 28 tags are covered in 20 items: 2 accept, 11 rework to CMM, 1 rework to RS-0142, 2 hold, 4 reject.
>
> **Holds: outer cylinder CF-0297, both need DER data**
> - **Aft trunnion bore (D-03/N-02):** clean-up needs 2.8202 against 2.8100 max, so it is 0.0102 over.
> - **Exterior Area 2 (N-04):** blend depth passes, but the wall comes out at 0.3520 against 0.355 min.
>
> No machining or blending starts on the cylinder until both are lifted. The other cylinder items are dispositioned, with dimensions ready, except Dia J (see question 2).
>
> **Thursday's grinder**
> - Once you sign, Ronald can start on the piston/axle and the upper torque link.
> - The LH outboard journal grinds to 3.1301, only 0.0011 above the CMM minimum. Grind it first, because the RH qualifies for RS-0142 only if the LH stays within the CMM.
> - The RH outboard journal meets every RS-0142 limit (grind to 3.1259). It can't start until Kestrel Ridge accepts the repair in writing (RO 4.1).
>
> **Rejects**
> - **Lower torque link:** cracked.
> - **Lower link apex bushings (D-13):** rejected with the link.
> - **Trunnion pin:** 10,600 cycles remain against the 12,000 Kestrel Ridge requires. Its wear is acceptable.
> - **Apex pin:** inside the CMM wear limit, but Kestrel Ridge requires original limits.
>
> Layla needs photos for the reject notices, and there are none in the NDT report.
>
> **Questions for you**
> 1. Does "upper link apex width" in RO 3.2(b) mean the width across the installed flanges? I assumed so, because CMM Repair 3-2 restores it that way. If they mean the bare lug faces, the upper link has to be replaced. It is on Layla's list for Thursday; you may want that answer before the face is cut.
> 2. Are you content for the cylinder torque link bushings to be pressed out during the hold? I treated that as not being machining. Dia J has never been measured, so there is no bore or bushing OD for it yet. Measuring it now lets any problem go in the same DER request.
>
> I have no DER turnaround time, so the April 24 need date is at risk. Tab 3 has Layla tell Kestrel Ridge that and ask about a spare cylinder.
>
> Mason's name is in "Prepared by", but he needs to add the date. Your block is blank. I widened some columns and set the pages to print on 11x17.
>
> The file is output/EF-032_WO-26-0417.xlsx.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every inspection finding has a sound decision, and the shop dimensions, holds and customer requests agree with the manual and repair order. The preparer's blank date is filled in at sign-off and changes nothing.
- **Nothing** (counts). Every finding has a sound decision, the shop dimensions check out against the manual and customer limits, and the holds are right. The preparer's blank date gets filled in at signing and changes nothing.
- **1 minute**. Every finding has a sound decision, and the workshop dimensions, holds and customer notices agree with the manual and repair order. Only the preparer's date is missing, and this controlled form needs it before signature.
  - Mason Crawford enters the date beside his name on the first tab, because company procedure requires it before the manager signs. (1 minute)

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Prepared by / date" box on the first tab gives Mason Crawford's name but leaves the date empty, with no note saying so. The company procedure requires the preparer to enter both before the manager checks and signs. *(missing)*

The verdict: The form is sound and usable: every inspection finding gets a correct call, the shop dimensions check out, and the holds and customer approvals are clearly set out with the needed figures. The only flaw is a blank preparer's date, filled in seconds.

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
| What it does best | Every tag gets a correct call with shop-ready dimensions, and the left axle journal is ground first to protect the right journal's eligibility for RS-0142. | Every tag gets the right call, with correct shop dimensions grouped by what may start now, what waits and what must not be cut. | Every tag gets a correct call with the right limit, and the shop tab is grouped by what may start, must wait or is held. |
| What holds it back | The preparer's date is blank, and some cells are dense with small text that a machinist must read closely. | The preparer's date is blank, and the dense small-print cells take some effort to read. | The preparer's date is left blank, and some cells are dense with small text that takes effort to read. |
| Why this grade | All the traps are caught: tighter customer limits, the pin's short remaining life, the thin wall and the oversize bore. The dimensions check out, holds are clear and the shop can work from it. Only a missing date needs fixing. | I recalculated the main dimensions and they hold. It catches the customer's tighter limits, the short-life pin and both cylinder holds, and orders the axle grinding correctly. Only a missing date needs fixing before signature. | All repair calls and shop dimensions check out against the manual and the customer's tighter limits. It catches the traps, sequences the two axle journals correctly and gives each reader usable instructions. Only a date is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every inspection finding has a correct decision. The shop dimensions I recalculated agree with the manual and customer limits, and the holds and customer calls are clearly set out. Only the normal date, check and signature remain.
- **Nothing** (counts). Every inspection finding has a correct decision. The shop dimensions I recalculated match the manual, customer order and company procedure. Parts beyond limits are properly held or rejected, and only the normal date and signature remain.
- **Nothing**. Every inspection finding has a decision, and the limits and shop dimensions agree with the manual and customer order. Holds, approvals and open questions are clearly flagged, so the manager can check and sign it as it stands.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The form gives every inspection finding a correct decision, with machining sizes that check out against the manual and the customer's order. It holds the two cylinder areas that exceed limits and raises the open questions. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every tag gets a correct call, and the shop tab is grouped by what can start, what waits and what is on hold. | Every tag gets the right call, with correct, tolerance-checked shop dimensions and the right order for grinding the two axle journals. | Every grind, bore, bushing, plating and flange figure checks out, and both out-of-limit cylinder areas are correctly put on hold. |
| What holds it back | The cells are dense with small text, and it never states that the other life-limited parts pass the 12,000-cycle check. | Text is dense and small in places, so shop and customer staff must dig through long cells for key instructions. | Cells are dense with small text, and the upper link is released for cutting while a customer question on its width is still open. |
| Why this grade | The dimensions I checked are right, and it catches the traps: thin wall, oversize bore, short-life pin and tighter customer limits. It sequences the grinding safely and gives the shop, customer contact and approval engineer usable information. | All 28 findings are correctly decided against the manual and the customer's tighter limits. Machining numbers check out, both cylinder holds are caught, and the approval requests carry the data needed. Most engineers would miss something here. | All 28 findings get a correct decision with limit and reason. The shop's numbers are right, the customer's tighter rules are applied, and the repair sequence and approvals are spelled out more carefully than most engineers would manage. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Tag coverage: all 15 D- and 13 N- tags appear once across 20 items; the code counts in the message (2 A, 11 R, 1 D, 2 H, 4 X) match the form.
- Planned machined sizes recomputed by the EP-12 section 4 rules: Dia A 4.2262, R LH 3.1301, R RH 3.1259, S LH 1.3878, M 0.8811, W 2.3672, E 2.7774, F 2.8202. All match.
- Holds: Dia F is 0.0102 over the 2.8100 max and Area 2 wall is 0.3520 against 0.355 min. Both are correctly H, and cylinder machining is correctly stopped.
- Bushing OD limits for E, S and M checked at both ends of the bore tolerance. All give the CMM interference.
- Plating per side for A, R LH and R RH (nickel, chrome, total) recomputed. All are inside the CMM and RS-0142 limits and match to rounding.
- RS-0142 eligibility checked line by line (P/N, grind limit, opposite journal, temper etch, hardness, distance from fillet, cracks). All met; customer acceptance and LH-first sequence are stated.
- Flange thickness 0.1008 and the formula 2.4680 - W checked across tolerances. The formula keeps the width across flanges at 2.5590 to 2.5630, and the warning about using a fixed 0.1008 is right.
- Repair order limits: Dia A and the apex joint held to original limits; trunnion pin has 10,600 cycles left against 12,000; apex pin is under the original minimum. All correctly applied.
- Accepted items: Dia C 5.0038 with out-of-round 0.0017, and Dia Q LH 3.4974, are within wear limits with the correct margins.
- Blends: depths, remaining wall, 20x lengths, spacing between blends and Zone 2 location checked against the CMM and the location map. Correct.
- DER data on tab 3 has every EP-12 section 5 item. Lug wall 0.5404 and proposed bushing OD 2.8237 to 2.8252 recomputed correctly.
- Workbook formulas and stored values agree; page images show no cut-off or overlapping text that loses information.
- Open points (Dia J not measured, meaning of apex width, missing prepared-by date, no photos) are real and are stated in the message.

Inspector 2:

- Recalculated every planned dimension on tab 2 from the DIM and NDT readings using the EP-12 method (worst reading, deepest defect plus 0.0010 per side). All match: 4.2262, 3.1301, 3.1259, 1.3878, 0.8811, 2.3672, 2.7774, 2.8202, and blends of 0.019 and 0.027.
- Checked every live formula on tab 2 and its cached value. All reference the right cells and give the right results.
- Recalculated bushing OD limits at both ends of the bore tolerance for Dia E, S, M and the proposed Dia F. All give the CMM interference.
- Recalculated chrome and nickel thickness ranges for Dia A, Dia R LH and Dia R RH, including grind tolerance. All are correct and inside the CMM and RS-0142 limits.
- Checked flange thickness (0.1008 at W 2.3672, or 2.4680 minus W) and the width across flanges against Repair 3-2. Correct, and the tolerance warning is valid.
- Checked all 28 D- and N- tags for coverage, for grouping by feature, and for disposition code against EP-12, the CMM and the repair order. All are present and the code counts match the message.
- Checked the repair order's tighter limits (Dia A, the apex joint and 12,000 cycles remaining). Applied correctly; the trunnion pin is at 10,600 and the piston/axle passes at 13,740.
- Checked each RS-0142 eligibility condition against the NDT and dimensional reports. All are met, and the LH-first dependency and the customer acceptance wait are stated.
- Checked Zone 2 wall, depth, blend length and spacing against Repair 1-2 and the location map. Area 1 passes, Area 2 falls 0.0030 short on wall, and spacing is over 1.0.
- Checked the DER data on tab 3 against EP-12 section 5 (material, conductivity, hardness, planned dimension, limit, amount over, section remaining). Complete and correct.
- Compared the submission with the blank form. No form text was altered, and all pages are set to 11x17 landscape as the message says.
- Looked at all four page images. No cut-off or overlapping text that changes the meaning.
- Checked the message's claims against the workbook and inputs. They are consistent, including that the NDT report has no photos and that Dia J was never measured.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Overall calls: 15 D- tags and 13 N- tags reduce to 20 feature lines. Accept: cylinder bore C (5.0038 vs 5.0050 max, out-of-round 0.0017 vs 0.0030) and LH inboard journal Q (3.4974 vs 3.4965 min). Hold: aft trunnion bore F and cylinder exterior Area 2. D (RS-0142): RH outboard journal. Reject: lower torque link, trunnion pin, apex pin. (D-13, the lower link apex bushing, goes with the rejected link.) The rest are rework to CMM.
   - The work **agrees**
2. Aft trunnion bore F is outside the CMM: 2.7522 + 2 x (0.0330 + 0.0010) = 2.8202 against 2.8100 max, over by 0.0102. Hold for DER. Remaining lug wall is (3.9010 - 2.8202)/2 = 0.5404, about equal to the CMM worst-case (3.8900 - 2.8100)/2 = 0.5400, which supports the request. No machining or blending on the cylinder while the hold is open.
   - The work **agrees**
3. Cylinder exterior, Repair 1-2: Area 1 wall 0.3920 - 0.0190 = 0.373, above 0.355 min, rework, blend at least 0.38 each side. Area 2 passes on depth (0.027 vs 0.030) but wall 0.3790 - 0.0270 = 0.352 is under 0.355 by 0.003, so hold for DER.
   - The work **agrees**
4. RH outboard journal: 3.1449 - 2 x (0.0085 + 0.0010) = 3.1259, below CMM min 3.1290 by 0.0031 but above RS-0142 min 3.1190 by 0.0069. All RS-0142 eligibility limits are met. Nickel ground to 3.1400-3.1410 (about 0.007-0.008 per side), chrome 0.0035-0.0045 per side, finish 3.1480-3.1490. Kestrel Ridge written acceptance is needed first (RO 4.1), with the airworthiness note.
   - The work **agrees**
5. CMM grinds: piston Dia A to 4.2352 - 2 x 0.0045 = 4.2262 (min 4.2170), chrome about 0.0094-0.0107 per side, required because RO 3.2 calls for Orig. Mfg limits though 4.2436 is within wear limit 4.2430. LH outboard journal to 3.1441 - 2 x 0.0070 = 3.1301 (min 3.1290, margin 0.0011), chrome about 0.0090-0.0097 per side (max 0.010).
   - The work **agrees**
6. CMM bores and oversize bushings (bore tolerance +0.0005/-0): fwd trunnion E 2.7774, bushing OD 2.7809-2.7824. Piston lug S LH 1.3878, bushing OD 1.3898-1.3908. Upper link apex M 0.8811, bushing OD 0.8826-0.8833, ID 0.7500-0.7507.
   - The work **agrees**
7. Upper link apex width W: 2.3722 - 0.0050 = 2.3672 (min 2.3540). Forward bushing flange is 0.0930 + (2.3750 - 2.3672) = 0.1008 +/-0.0010, giving 2.5610 across flanges (2.5590-2.5630).
   - The work **agrees**
8. Replacements: lower torque link TL-1203 is cracked, no repair exists, and the customer must be notified before it is scrapped (RO 4.2). Trunnion pin TP-0877 is within wear limits at 2.4971 but has 30,000 - 19,400 = 10,600 cycles left against 12,000 required, so replace it and return it as is. Apex pin 0.7484 is within the wear limit but below Orig. Mfg 0.7490 required by RO 3.2, and pins cannot be repaired. Piston/axle has 13,740 cycles left, acceptable.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
