# Write the manifold leak 8D report

[All jobs](../../../README.md) › [Management](../../README.md) › [Quality Control Systems Managers](../README.md) › demanding assignment for O\*NET task 15416

> **O\*NET task:** Produce reports regarding nonconformance of products or processes, daily production quality, root cause analyses, or quality trends.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Explain to a data center customer why its coolant manifolds leak, list every unit to replace, forecast further leaks and plan the swaps. |
|:---|:---|
| Employer (invented) | Pedernales Thermal Products, Austin, TX |
| To hand over | 8D report (Word or PDF, up to eight pages) and Excel workbook of affected manifolds with swap order |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 28) |
| Left for a person after the AI | **40 minutes**, so 97.6% of a person's time is saved (three judges: 30 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Katherine McCoy, Director of Critical Facilities, Tessarine Data Centers  
> **To:** Minh Armstrong, Quality Systems Manager, Pedernales Thermal Products  
> **Sent:** Thursday, December 10, 2026, 11:52 AM  
> **Subject:** Leaking manifolds at AUS3, need your 8D by Monday 8am
>
> Minh,
>
> Between two meetings so this is quick. SCAR is attached (TDC-SCAR-0412), with our manifold register, leak tickets, shelf spares and hall temps through last night. Carl Henderson says he's already pulled your build, stores, rework and teardown records for you.
>
> I need two things by Monday 8am. I'm in front of our ops board at 10.
>
> 1. The 8D report, Word or PDF, eight pages max. Page one has to work on its own because that's all the board will read.
> 2. A spreadsheet of every manifold of ours that has to come out, with serial, hall and rack so my techs can walk it. Include the spares on our shelf. Put the swap order for the nights before the freeze in there too, rack by rack.
>
> What I have to be able to answer on Monday:
>
> - What went wrong, and why didn't your testing catch it? We've been telling people it's O-ring lot E-2231, since that's what was in everything your lab opened. I'd like to just say "bad lot, we're pulling it" if that's the story.
> - Are we past the worst of it? How many more should I expect between now and January 4 if we did nothing?
> - We have seven nights before the freeze. Which racks do we do, in what order, and what do we do about whatever is left over the holidays? Hall 1 has hardly leaked so I was going to leave it until spring. Tell me if you see it differently.
> - My techs want to go round with a torque wrench, then pressure test each rack and clear the ones that hold. Yes or no?
> - What are you changing on your side, who owns it and by when?
>
> If there's something you don't know yet, say so. I'd much rather hear it from you Monday than find it out in January.
>
> I'm hard to reach until then, back to back all Friday and traveling Sunday. Just send it when it's done.
>
> Thanks,  
> Katherine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AUS3\_coolant\_supply\_daily.csv](inputs/AUS3_coolant_supply_daily.csv) · CSV table, 18 KB
- [BenchR\_rework\_log\_2026.xlsx](inputs/BenchR_rework_log_2026.xlsx) · Excel workbook, 17 KB
- [DWG\_RM4x-0210\_face\_joint\_revD.pdf](inputs/DWG_RM4x-0210_face_joint_revD.pdf) · PDF, 9 KB
- [Lineside\_consumables\_TDS.pdf](inputs/Lineside_consumables_TDS.pdf) · PDF, 9 KB
- [MES\_asbuilt\_RM42-48\_20260601-20261204.csv](inputs/MES_asbuilt_RM42-48_20260601-20261204.csv) · CSV table, 403 KB
- [MLR-26-0347\_teardown.docx](inputs/MLR-26-0347_teardown.docx) · Word document, 38 KB
- [RE\_Tessarine\_AUS3\_swap\_stock\_and\_crews.eml](inputs/RE_Tessarine_AUS3_swap_stock_and_crews.eml) · email, 3 KB
- [SQA-2025-031\_extract.pdf](inputs/SQA-2025-031_extract.pdf) · PDF, 4 KB
- [Stores\_MRO\_ledger\_Jun-Dec2026.xlsx](inputs/Stores_MRO_ledger_Jun-Dec2026.xlsx) · Excel workbook, 55 KB
- [TDC-SCAR-0412.pdf](inputs/TDC-SCAR-0412.pdf) · PDF, 4 KB
- [TW-118\_cal\_cert\_LOM-26-77418.pdf](inputs/TW-118_cal_cert_LOM-26-77418.pdf) · PDF, 3 KB
- [Tessarine\_AUS3\_manifold\_register\_120926.xlsx](inputs/Tessarine_AUS3_manifold_register_120926.xlsx) · Excel workbook, 67 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [8D\_report\_TDC-SCAR-0412.pdf](output/8D_report_TDC-SCAR-0412.pdf) · PDF, 219 KB
- [AUS3\_manifold\_pull\_list\_and\_swap\_order.xlsx](output/AUS3_manifold_pull_list_and_swap_order.xlsx) · Excel workbook, 69 KB

8D\_report\_TDC-SCAR-0412.pdf (the first 2 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="8D_report_TDC-SCAR-0412.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="8D_report_TDC-SCAR-0412.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Katherine,
>
> I've attached the 8D report (six pages, page one stands alone) and the spreadsheet of manifolds to pull, with the swap order by night.
>
> **One thing can't wait for Monday:** please ask your BMS desk to set Halls 1, 2 and 3 to 30 °C. They need a day's notice, and cooling alone should cut the leaks expected by January 4 from about 65 to about 30.
>
> **Your questions**
> - **What went wrong:** It isn't a bad O-ring lot, so please don't tell the board that. In August our stores bought a substitute grease that makes the O-rings swell until they push out of their grooves. Of the 65 manifolds that leaked at a joint, 64 had that grease and one had a cut ring. Our leak test runs at build, and the swelling takes weeks.
> - **Are we past the worst:** No. If we did nothing, expect about 65 more leaks by January 4, likely between 45 and 90. With cooling and swaps, expect about 20.
> - **What comes out:** 337 manifolds in live halls, 49 in Hall 4 and 26 of your 33 spares. The eleven we resealed in place are included.
> - **The seven nights:** 20 racks a night, in this order: Hall 3, 2, 2, 2, 3, 2, 3. The other 197 stay cold and watched over the holidays, then come out from January 4.
> - **Hall 1:** Don't leave it until spring. It was quiet because it ran at 32 °C. Your log shows 42 °C since November 16, and its first joint leak came two days later.
> - **Torque wrench and pressure test:** No to both. Two manifolds that weren't leaking already had badly swollen rings.
> - **What we're changing:** Actions, owners and dates are in the report. I set them, and the owners haven't confirmed yet.
>
> **What I need from you**
> 1. Will you accept resealed manifolds as replacements? We have 90 good units for 140 swaps. The first resealed ones are needed Wednesday night, and Thursday has only one to spare.
> 2. Can a leaking rack be swapped during the freeze?
> 3. Will you hold the January 18 fill for any Hall 4 rack on the list?
> 4. Can the 68 manifolds in service that were tightened with a wrench reading low stay in? None has leaked. We should have told you about the wrench in October.
>
> **What I don't know yet**
> - I haven't seen your tickets since December 9.
> - The lab still has to confirm the grease match directly.
> - January swap dates depend on about 95 new builds.
>
> Minh
>
> Files are in /work/output:
> - 8D_report_TDC-SCAR-0412.pdf
> - AUS3_manifold_pull_list_and_swap_order.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The cause, forecast, pull list and swap order are sound and answer every question. But the holiday plan lacks the customer's required written consent, and nobody is assigned to fit the leak protection it relies on.
  - Ask the customer for written acceptance that the 197 wrong-grease manifolds stay running until January, as the supply agreement requires, in the report's requests, formal notices and covering message. (15 minutes)
  - Name who supplies and who fits drip trays and leak ropes at the 197 racks by December 22, and add it to the action table. (15 minutes)
- **40 minutes** (counts). The cause, the list of units and the nightly order are sound and answer every question. But the holiday plan lacks a contractually required permission and an owner for leak protection, and two crew instructions need correcting.
  - Ask the customer, in the report and message, for written acceptance that the 197 wrong-grease manifolds stay running until their January swaps, as the supply agreement requires. (12 minutes)
  - Name who supplies and fits drip trays and leak ropes at the 197 remaining racks by December 22, and add this to the action table and customer requests. (15 minutes)
  - Reword the crew rule so a rack bumped by a new leak takes the leaking rack's old slot, and drops to January only if there is none. (5 minutes)
  - Mark shelf spare RM42-602817 as on hold until the customer accepts it in writing, and correct the spare and stock counts that treat it as ready. (8 minutes)
- **40 minutes**. The cause, the pull list and the swap order are sound and answer every question. But the holiday plan lacks a permission the contract requires and an owner for its leak protection, and one spare is cleared too early.
  - Ask the customer, on page one, in the notices and in the message, for written acceptance of the 197 wrong-grease manifolds staying in service until their January swaps. (15 minutes)
  - Agree who supplies and fits drip trays and leak ropes at the 197 remaining racks by December 22, then add this to the actions and customer requests. (20 minutes)
  - Change shelf spare RM42-602817 from good to install to on hold until the customer accepts it, and correct the report's count of seven usable spares. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan leaves 197 manifolds with the wrong grease running until January. The supply agreement forbids that without the customer's written acceptance, and the report never asks for it. It asks only for the units tightened with the low-reading wrench. *(missing)*
2. The holiday plan relies on drip trays and leak ropes at all 197 remaining racks by December 22. Nobody is named to supply or fit them, and they appear in neither the action table nor the requests to the customer. *(missing)*
3. The crew rule sends the last rack of a night to January whenever a leaking rack moves up. If the leaking rack already had a later night, that slot sits empty; the bumped rack should take it. *(reasoning or advice)*
4. Shelf spare RM42-602817 is marked 'good to install', yet the report says it was tightened with the low-reading wrench and needs the customer's written acceptance. It should be on hold until that is given. *(reasoning or advice)*

Slips that would do no harm:

1. The seven-nights table says Monday's non-leaking racks went into service 08/27 to 09/09. The swap list shows 08/27 to 09/03; the later date belongs to a rack already leaking. *(fact or figure)*
2. Page one says 65 manifolds leaked, but its chart is labelled 64. The reason, that the chart leaves out the one cut ring, is given only on page two, which the board will not read. *(layout or craft)*

The verdict: The work finds the true cause, lists every affected manifold correctly and gives a sound forecast and swap order. Its holiday plan has gaps: no request for written permission to keep bad units running, and nobody assigned to fit drip trays.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It proves the substitute grease caused the leaks, overturning the bad-lot story, and traces every affected manifold to a serial, hall and rack. | It proves the cause was a substituted grease, not the O-ring lot, and traces it to 412 named manifolds with a stock-checked nightly swap plan. | It proves the substitute grease, not the O-ring lot, caused the leaks, and turns that into a serial-by-serial, night-by-night swap plan. |
| What holds it back | It leaves 197 wrong-grease manifolds running over the holidays without asking for the written acceptance required, and nobody is named to fit drip trays. | It leaves 197 wrong-grease manifolds running over the holidays without asking for the written acceptance required, and nobody is assigned the drip trays and leak ropes. | It never asks for the written acceptance needed to leave 197 wrong-grease manifolds running, and nobody owns the holiday drip trays. |
| Why this grade | It finds the true cause, answers every question on page one, and gives a usable rack-by-rack plan with stock checked. The missing acceptance request and unowned drip trays are real gaps, but quickly fixed. | It overturns the customer's and the plant's wrong explanation with solid evidence, answers every question on page one, and gives technicians a usable rack list. The gaps are real but can be fixed with a short follow-up. | It finds the true cause against everyone's assumption, answers every question on page one, and gives technicians a usable rack list. The missing acceptance request and unowned drip trays are real gaps, but quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the affected list from stores issue times, MES build times and Bench R RS/EC jobs: 412 serials at site (114/113/110/49/26), an exact match to the Pull list with no extras or omissions. Racks, asset tags, models, fill dates and reasons all agree.
- Resolved bare, badly typed and unreadable serials: H1-E17, H2-T02 and H4-C26 come out as the work states.
- Classified all 84 tickets: 72 face-joint and 12 other, 65 distinct manifolds (3/49/13), 64 with WL-2 plus 1 cut ring. Matches.
- Checked the ruled-out figures (29 of 164, 26 of 156, 0 of 68, 210 with E-2231 and right grease, 415 in Hall 2, 886 good units, 44 October builds). All correct.
- Refitted a temperature-scaled Weibull: about 57 more leaks with no action, 27 with cooling, 17 with cooling and swaps, 3 over the freeze. All fall within the report's stated ranges, and the back-tests agree.
- Checked groove fill (82%), room to swell (22%), grease oil capacity (about 37%) and bolt clamp ratio (about 50 times). All correct.
- Checked the seven nights against the SCAR access table, crew rate, stock by model and bench output: feasible, with one RM-48 spare on Thursday 12/17. No replacement serial is duplicated, held, affected or the wrong model.
- Checked January need (249), new builds needed (95), the eleven weeknights and the workbook formulas and cached values. All correct, no errors.
- Checked the report against SQA sections 5 to 9: found a missing concession request and a freeze action with no owner.
- Looked at all six report page images and the workbook page images: nothing overlapping or cut off in the report, which is within the eight-page limit.

Inspector 2:

- Rebuilt the grease windows from the stores ledger (Line 2 08/10-10/26, Line 1 09/14-09/21, Bench R from 08/12) and applied them to the MES export and rework log: got 337 live, 49 in Hall 4 and 26 spares. All 412 serials match the pull list.
- Checked every pull-list row for rack, asset tag, fill date, build date, line and rework reference: no mismatches.
- Resolved all 84 tickets: 72 joint tickets on 65 manifolds (3 / 49 / 13 by hall), 64 with wrong grease and 1 cut ring, 10 still open. All match the report.
- Recounted leaks by O-ring lot, by TW-118 shift (29/164 against 26/156) and good-grease units (886 filled, 0 of 68 TW-118 units leaked): all match.
- Refitted a Weibull with temperature scaling, doubling per 10 °C: about 61 leaks if nothing is done, 31 with cooling, 20 with cooling and swaps, 4 over the freeze. These agree with the report's 65 / 30 / 20 / 4.
- Checked the night plan against the SCAR access table and recalculated nightly stock: halls are open on the chosen nights, Thursday has 1 RM-48 to spare, 17 of each model remain for the freeze, and January needs 95 new builds. All correct.
- Checked replacement serials: all are good-grease units of the right model, with no duplicates and no held units used.
- Checked groove fill (82%), room to swell (22%), oil per joint (37%), clamp ratio (about 50 times) and WL-2 tubes left (9): all correct.
- Checked the report against the Supplier Quality Agreement sections 5 to 9: one gap found under 6.2.
- Looked at all six report pages and sample workbook pages: readable, nothing overlapping, within the eight-page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CAUSE. Silmark 40 (silicone grease) ran out on 8/6. Cavalier WL-2, with a white mineral oil base, was received on 8/7 under the same stores number MRO-20417. EPDM swells in mineral oil. Groove volume is about 1,547 mm3 and ring volume about 1,267 mm3, so fill is about 82% (about 80% by simple section area) and the groove is full at about 22 to 26% swell. Leaking rings measured +29.5 to +36.3%; two WL-2 rings not yet leaking measured +15.7 and +19.6%; silicone-grease rings about +1%. The softened ring overfills the groove, extrudes and tears.
   - The work **agrees**
2. AFFECTED. Line 2 builds 8/10 to 10/24 (line cleared 10/26 05:50). Line 1 builds 9/14 to 9/19 (cleared 9/21 05:50). Any unit with rework code RS or EC at Bench R from 8/12 on, never cleared. Code QD, LB, LT and DT do not open the face joints. In racks now: Hall 1 114, Hall 2 113, Hall 3 110, Hall 4 49 (dry) = 386 of 1,307. By route: 326 Line 2, 44 Line 1, 16 Bench R only. Bench R racks: H1-G06, H1-H01, H1-H16, H1-M10, H1-M22, H2-M10, H2-M23, H2-R18, H2-R20, H2-V23, H3-E20, H3-J12, H3-L01, H4-C01, H4-C03, H4-C11. Spares: 26 of 33 (clean ones: RM42-603034, RM42-603446, RM48-603650, RM48-603670, RM48-603663, RM42-602817, RM42-602922). 412 to come out in all. Full list with reference swap nights: key/affected\_manifolds.csv. Lot E-2231 would have been wrong both ways: of 485 in racks, 208 are fine, and 109 affected units carry other lots. Three rack labels are unreadable. Matching shipped serials against the register leaves H1-E17 = RM42-602949 (clean), H2-T02 = RM48-603543 (affected), H4-C26 = RM48-604543 (clean). Listing them as 'verify at rack' is also acceptable. Including or leaving out units a day either side of a changeover is acceptable if explained.
   - The work **agrees**
3. LEAKS. 84 tickets: 12 are quick disconnects, hoses or condensation, 7 are repeats, leaving 65 distinct manifolds on 63 racks. 64 had WL-2 and one (RM48-603433, H2-R06, lab sample P01) had a ring cut at assembly. Ever in service: 64 of 382 with WL-2 leaked, 1 of 886 without. By hall, WL-2 units: Hall 1 3 of 116, Hall 2 48 of 146, Hall 3 13 of 120, in line with 32/42, 45 and 40 °C. Ten racks leak now: H2-N04, H2-N16, H2-P15, H2-S02, H2-T09, H2-U01, H2-V03, H3-F17, H3-G08, H3-G21.
   - The work **agrees**
4. FORECAST 12/10 to 1/4 if nothing is done. A Weibull fit with aging doubling per 10 °C gives shape about 3.2 and about 62 new leaks (Hall 1 10, Hall 2 36, Hall 3 16). Lower bound: the recent 10 to 12 a week held flat gives about 40. Anything from 40 to 85 with a stated method is right. With all halls at 32 °C the same model gives about 27.
   - The work **agrees**
5. SWAP PLAN. Austin holds 102: 83 clean (61 RM-42, 22 RM-48) and 19 affected (all RM-42). Shelf holds 7 clean (4 RM-42, 3 RM-48). Reference plan: Hall 3 on 12/14, 12/18 and 12/22 (60 RM-42); Hall 2 on 12/15, 12/16, 12/17 and 12/21 (80 RM-48). Hall 2 needs 55 more RM-48 than are clean; Bench R at 12 a day from 12/14 supplies 60 by 12/18 from the 35 returned RM-48, the 12 affected RM-48 spares and the units swapped out. That leaves 246: Hall 1 114, Hall 2 33, Hall 3 50, Hall 4 49. Expected leaks to 1/4 fall to about 18, or about 7 with all halls also at 32 °C (rough, counts swaps as done at the start). Reference first night in Hall 2: H2-N04, H2-N16, H2-P15, H2-S02, H2-T09, H2-U01, H2-V03, H2-L17, H2-L19, H2-L20, H2-L23, H2-L25, H2-M02, H2-M10, H2-M23, H2-M25, H2-N02, H2-N05, H2-N20, H2-N23. Order within a hall by fill date is equally good. A plan on clean stock alone (25 in Hall 2, 65 in Hall 3 or split with Hall 1) is acceptable if the shortage is stated. The 11 resealed racks may be ranked early or mid-list. Hall 4 can wait past the freeze but must be done before first fill on 1/18. After 1/4, 20 a night in live halls, paced by Bench R at 12 a day and by new builds.
   - The work **agrees**
6. OTHER. WL-2 left in stores: 36 received, 30 issued, 3 returned = 9 tubes, plus 2 issued to vans and whatever is at Bench R. TW-118: 237 in racks (169 also WL-2, 68 not) plus 11 spares. The 68 have been in service about 112 days on average with no leaks. 200 affected units went to two other customers. The report should not name them; saying other shipments are being handled separately is fine. The agreement calls for 90 days notice of a change (5.1), 24-hour notice of nonconforming product (6.1) and 5 business days for out-of-tolerance equipment (8.2).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Grease changed without any record in the build data. The build export prints 'SILMARK 40' on every row. The stores ledger shows batch CWL2-0733 received 8/7 under the same item number, and the data sheet binder shows WL-2 is white-oil based. A professional knows EPDM and mineral oil do not go together, and reads the lab's infrared bands (hydrocarbon present, silicone absent) as confirmation.
- Three routes into the product, in different files. Line 2 from 8/10 to 10/24 and Line 1 from 9/14 to 9/19 come from the ledger; Bench R from 8/12 needs the ledger with the rework log. Bench R was topped up with silicone on 11/9 but its WL-2 was never returned or scrapped, so later reseals stay suspect.
- Two false leads that fit at first sight. All lab samples were lot E-2231 because that is what was requested. TW-118 read low over nearly the same weeks as the grease. Only comparisons inside the groups separate them.
- Age in service passes for a process fix. Carl Henderson's table by build month shows October and November at zero. Those units are younger and have not had time to leak.
- Passing a leak test is not clearance. Carl Henderson offers 135 swap units on the strength of a helium retest. 45 of them (19 in Austin, 26 on the shelf) carry the wrong grease. The same error sits in the customer's pressure-test idea and in Margaret Martin's advice to leave out the 11 resealed racks.
- The swap plan is limited by stock by model, not crews. Seven nights at 20 is 140, but there are 25 clean RM-48 and 65 clean RM-42. Hall 2 is riskiest, takes only RM-48, and is open four nights. Resealing returned RM-48 units at Bench R, once cleared of WL-2, closes the gap. Lower coolant temperature protects what is left.
- Hall 1 looks safe only because it ran cool. The daily temperature file shows a step from 32 to 42 °C on 11/16; the SCAR still says 32.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Names the substituted grease as root cause and explains how it makes the joints leak | Says the silicone grease (Silmark 40) was replaced by Cavalier WL-2, a mineral (white) oil grease, and that EPDM rubber is not compatible with mineral oil: the rings absorb oil, swell and soften. Ties this to lab data: swell about 30 to 36% on leaking rings, hardness down from about 70 to 52-56, hydrocarbon rather than silicone in the extract. Links swell to an overfilled groove (nominal fill about 80 to 82%, full at roughly 22 to 26% swell) or to the extruded rings seen at teardown. |
| c2 | 9 | Rules out O-ring lot E-2231 and torque wrench TW-118 with counts from the records | Gives comparisons that separate the causes. Lot: E-2231 with silicone grease leaked 1 of about 210 (that one was a cut ring), while lot E-2207 with WL-2 leaked 21 of about 67. Wrench: with WL-2, TW-118 leaked 29 of about 164 and the good wrench TW-119 26 of about 156 (both about 17%); TW-118 low-reading period with silicone grease, 0 of 68. Also notes the lab only opened E-2231 units because those were the ones requested. Counts within about 10% are fine; the same comparison cut another sound way is fine. |
| c3 | 13 | Affected list is complete: 386 manifolds in racks plus 26 of the 33 shelf spares | Workbook lists 386 in racks (Hall 1 114, Hall 2 113, Hall 3 110, Hall 4 49) and 26 spares, 412 in all, within 6 either way. All three routes are present: Line 2 builds 8/10 to 10/24, Line 1 builds 9/14 to 9/19, and units resealed at Bench R (codes RS and EC) from 8/12 on. Check against key/affected\_manifolds.csv. Extra units listed separately as 'verify' do not count against it. |
| c4 | 4 | Keeps the 11 racks 'resealed in place' on the replacement list and says why | All 11 are listed for replacement, with the reason that field service vans were issued WL-2 on 9/28 (or that the reseal used the same grease), so being dry now proves nothing. Racks: H1-J03, H2-L22, H2-N07, H2-N14, H2-P04, H2-R17, H2-R18, H2-R26, H2-T15, H2-T25, H2-U15. |
| c5 | 8 | Corrects the 135 available swap units to the 90 that are clean, split by model | Does not use the 135 figure. Finds 83 clean in Austin (61 RM-42, 22 RM-48) and 7 clean on the shelf (4 RM-42, 3 RM-48): 65 RM-42 and 25 RM-48. Sees that RM-48, the only model Hall 2 takes, is the shortage. Holds the 19 affected Austin units (16 Line 2 builds, 3 resealed at Bench R after 11/9, when old grease had not been cleared) despite their helium pass. 87 to 93 total is fine. |
| c6 | 8 | Says no to torque checks and pressure-test clearance, and explains why factory testing missed the fault | A clear no to both. Pressure or helium tests show only that a joint is tight today; a swollen ring seals well at first and leaks weeks later (helium results of affected units were as good as or slightly better than the rest; two dry units at the lab already had 16 to 20% swell). Torque does not help because the faces already meet metal to metal and squeeze is set by groove depth. Uses the same reasoning for why the end-of-line test passed every unit. |
| c7 | 8 | Says the worst is still ahead and forecasts leaks to January 4 with a stated method | States that leaks are still rising (distinct manifolds: 2 in September, 12 in October, 35 in November, 16 in the first nine days of December; 65 in all after removing 7 repeat tickets and 12 that are not face joints). Explains that leaks come with time in service, typically 50 to 80 days, so clean-looking October builds are simply younger. Forecast is between 40 and 85 new leaks if nothing is done, with method and uncertainty given. |
| c8 | 8 | Swap order is workable each night and takes the highest-risk racks first | Every night uses one permitted hall, 20 swaps at most, and no more clean units of the right model than exist by then. The 10 racks leaking now come at the first night for their hall, then the longest-filled Hall 2 racks, then Hall 3. Uses Bench R (12 a day, after clearing out WL-2) to reseal RM-48 units and so fill more Hall 2 nights, or states plainly that Hall 2 stops at about 25. Says how many affected racks are left at the freeze: 246 after 140 swaps, 296 after 90. |
| c9 | 6 | Advises against leaving Hall 1, citing its supply temperature rise on November 16 | Finds that Hall 1 ran at about 32 °C until 11/15 and about 42 °C from 11/16, though the SCAR still lists 32. Points out that all three Hall 1 leaks came after the change (11/18, 11/23, 12/4) and that 114 affected units are in the hall. Tells the customer not to wait until spring. |
| c10 | 4 | Recommends lowering coolant supply temperature to slow leaks on racks left over the freeze | Recommends lower setpoints in the live halls now (30 to 35 °C or similar, Hall 1 back to 32), explains that it slows but does not cure the swelling, and adds practical cover such as leak rope, trays, daily walk rounds and swap units ready on site. |
| c11 | 6 | Separates what is proven from what is not, and planned actions from finished ones | Says the cause is strongly supported but not yet reproduced, and sets a confirming test (for example EPDM rings or joints aged warm with each grease, with and without lot E-2231). Reports the one leak on a silicone-grease unit (RM48-603433, rack H2-R06) as a separate cut-ring fault. Claims no action as complete unless the files show it, and leaves the 8D open until effectiveness is shown. |
| c12 | 5 | Names the management system failure and fixes it with owned, dated actions | Says a grease left in the product was bought as an expense item with no engineering approval or incoming inspection, both brands under one item number, while build records printed 'Silmark 40' regardless. Admits the customer was not told of the change as the quality agreement requires (section 5.1). Actions cover engineering control of the grease, recording the actual batch, and removing WL-2 from stores (9 tubes left), vans and Bench R, each with owner and date. |
| c13 | 5 | Discloses the TW-118 low torque as a separate nonconformance, not as the leak cause | Tells the customer TW-118 was found about 9.7% low on 10/19 (21.7 N·m at a 24 setting, drawing minimum 22), affecting Line 2 shift 1 builds from 7/20 to 10/16. Gives the number at the site (237 in racks, 248 with spares, of which 68 are not otherwise affected; within 10%) and asks for a concession or offers a disposition. Accepts that notice is overdue. |
| c14 | 5 | Page one alone answers the board's questions, and nothing confidential to others appears | Page one gives, in plain words, the cause, the count to replace, the outlook, the plan before the freeze and the decisions needed from the customer. Report is eight pages or fewer and its figures match the workbook. No other customer is named (Norvane, Bluestem) and no employee is blamed by name. |

Fatal mistakes:

- Tells the customer O-ring lot E-2231 is the root cause, or limits replacement to that lot.
- Tells the customer that racks or stock can be cleared by a pressure, helium or torque check.
- Releases the affected Austin units or shelf spares as replacement stock.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
