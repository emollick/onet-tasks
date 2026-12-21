# Redesign a filter case pack to cut material

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Manufacturing Engineers](../README.md) › everyday assignment for O\*NET task 19652

> **O\*NET task:** Redesign packaging for manufactured products to minimize raw material use or waste.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Redesign the 12-filter shipping case for a hydraulic filter so it uses the least packaging material, and issue the revised specification and cutting file. |
|:---|:---|
| Employer (invented) | Tolliver-Haines Filtration Corporation, Charleston, WV |
| To hand over | Packaging specification PDF and flat-blank DXF file |
| Time a person needs from scratch | **20 hours** (three estimates: 16, 20, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Henry Ellis, Manager, Manufacturing Engineering <h.ellis@tolliver-haines.com>  
> **To:** Minh Tucker, Manufacturing Engineer  
> **Cc:** Jonathan Espinoza; Jennifer Li  
> **Date:** Monday, June 8, 2026  
> **Subject:** FW: ECR-2026-0183, HS-4410 case pack
>
> Minh,
>
> Please see Mr. Kelley's message below. I should be grateful if you would take this redesign and complete it for release. The aim is the lowest packaging weight per case that PS-210 allows, with the quantity remaining at 12.
>
> Please provide by Friday, June 12:
>
> 1. **PKG-0417 Rev E** (PDF), the complete packaging specification, replacing Rev D and set out in the same manner. Please include one further sheet showing the case arrangements you considered, and report the present and new material per case and per year.
> 2. **PKG-0417_RevE.dxf**, one file with the full-size flat blank of every corrugated item in the new pack, on the same layers as the Rev D file. Coalbrook will cut samples directly from it on June 16.
>
> Leave the checked and approved blocks open. Mr. Espinoza and I will sign after review.
>
> The approved change request, Rev D with its shipper CAD file, the filter outline, PS-210, Coalbrook's board data and twelve months of pack history are attached.
>
> With thanks,  
> Henry Ellis
>
> ---
>
> **From:** Raymond Kelley, Plant Manager, Charleston <r.kelley@tolliver-haines.com>  
> **To:** Henry Ellis  
> **Date:** Friday, June 5, 2026  
> **Subject:** ECR-2026-0183, HS-4410 case pack
>
> Henry,
>
> The change review has approved ECR-2026-0183. Customers no longer require the unit carton, and we continue to ship this filter in a case made for a longer product, filled out with pads and paper. Please have Manufacturing Engineering issue the new pack so that samples can enter transit testing this month and the change can take effect on September 1.
>
> Ms. Patterson has confirmed the warehouse conditions recorded in the request. They should be treated as firm.
>
> Respectfully,  
> Raymond Kelley

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Coalbrook\_Board\_Data\_CB-THF-26.xlsx](inputs/Coalbrook_Board_Data_CB-THF-26.xlsx) · Excel workbook, 9 KB
- [ECR-2026-0183.pdf](inputs/ECR-2026-0183.pdf) · PDF, 4 KB
- [HS-4410\_Outline\_Drawing.pdf](inputs/HS-4410_Outline_Drawing.pdf) · PDF, 4 KB
- [HS-4410\_Pack\_History\_Jun25-May26.xlsx](inputs/HS-4410_Pack_History_Jun25-May26.xlsx) · Excel workbook, 8 KB
- [PKG-0417-01\_RevD.dxf](inputs/PKG-0417-01_RevD.dxf) · CAD drawing (DXF), 56 KB
- [PKG-0417\_RevD\_Packaging\_Specification.pdf](inputs/PKG-0417_RevD_Packaging_Specification.pdf) · PDF, 14 KB
- [PS-210\_Rev8\_Packaging\_Design\_Standard.docx](inputs/PS-210_Rev8_Packaging_Design_Standard.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PKG-0417\_RevE.dxf](output/PKG-0417_RevE.dxf) · CAD drawing (DXF), 84 KB
- [PKG-0417\_RevE.pdf](output/PKG-0417_RevE.pdf) · PDF, 30 KB

PKG-0417\_RevE.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PKG-0417_RevE.dxf, page 1" width="420"></a>

PKG-0417\_RevE.pdf (the first 2 of 5 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="PKG-0417_RevE.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="PKG-0417_RevE.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Mr. Ellis,
>
> PKG-0417 Rev E (five sheets) and its CAD file are ready for your review. The checked and approved blocks are open on every sheet.
>
> **New pack:** 12 filters, 3 x 2 in two tiers, gasket end up. Each filter has its own cell in an E-flute partition, with one layer pad between the tiers. The shipper is 32 ECT C-flute, 10-15/16 x 7-5/16 x 11-15/16 inside.
>
> | | Rev D | Rev E |
> |---|---|---|
> | Material per case | 2.767 lb | 0.730 lb |
> | Material per year (40,812 cases) | 112,927 lb | 29,793 lb |
> | Filters per pallet | 600 | 960 |
> | Box compression, required / calculated | 611 / 746 lb | 426 / 454 lb |
>
> The saving is 83,134 lb a year, or 73.6 %. The yearly figure uses cases packed from June 2025 to May 2026 and leaves out the HS-4410-10B bulk bins.
>
> **For your review**
> 1. **Pallet height.** I read PS-210 7.3 as requiring a full pallet. Stacked three layers high instead of four, the same case would pass in 26 ECT at 0.640 lb, but with only 720 filters per pallet. If you read 7.3 differently, please tell me before Coalbrook cuts on June 16.
> 2. **Stacking margin is 7 %.** It depends on aligned columns; interlocked layers fail. I suggest the laboratory add a box compression test to TL-26-058.
> 3. **Upper tier.** The upper filters stand on a 2.95 in. ring, while the caps below are only about 2.0 in. across (scaled from the outline drawing). PS-210 allows this, but the laboratory should check the layer pad, caps and paint after the drop tests.
>
> **For others to act on**
> - **Mr. James:** Rev D stock will not last to September 1. At last summer's rate (10,076 cases, June to August), pads run out in late July. The shortfall is about 8,300 pads, 3,900 shippers and 32,500 unit cartons, so he will need a small bridging order or an earlier changeover.
> - **Ms. Li:** The change request makes item 417-04, the kraft roll, obsolete, but PKG-0233 still uses it. I withdrew it from this specification only. New items are 417-11 through 417-14; 417-15 and 417-16 are unused.
>
> The transit test is shown as not yet run. I dated Rev E June 12, 2026; please change that if you release on another day.
>
> Minh Tucker
>
> Files are in output/:
> - PKG-0417_RevE.pdf
> - PKG-0417_RevE.dxf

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

- **Nothing**. Case size, stacking strength, material weights and the supplier's cutting file all agree with the company standard and supplier data. One correct percentage sits under the wrong heading, but nobody would act differently because of it.
- **Nothing** (counts). Box sizes, strength check, pallet load, yearly savings and cutting file all agree with the company standard and supplier data. One correct percentage sits in the wrong table column, but nobody would be misled by it.
- **Nothing**. The box sizes, strength check, material figures and cutting file agree with the company standard and supplier data. One correct percentage sits under the wrong column heading, but the row makes its meaning clear and nobody would be misled.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. In the sheet 4 table comparing the present and new packs, the 73.6 % weight reduction is printed in the "Cases per year" column. The figure is correct, but it belongs with the weight columns or needs its own label. *(layout or craft)*

The verdict: The specification picks the lightest case the company standard allows and cuts packaging weight by about 74 %. Its sizes, strength check, pallet load and yearly totals all hold up, and the cutting file matches the drawings. The only flaw is one percentage in the wrong column.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | It finds the lightest case the standard allows and proves it by testing other layouts, board grades and low pallet loads. | It finds the lightest case the standard allows and proves it, with sizes, stacking strength, pallet count and cutting file all agreeing. | It finds the lightest case the standard permits and proves it, with sizes, strength check and cutting file all in agreement. |
| What holds it back | The 73.6 % weight reduction sits under the "Cases per year" heading, and the arrangements sheet is dense to read. | The 73.6 % weight saving sits under the "Cases per year" heading, and the arrangements sheet is dense to read. | The 73.6% weight saving sits under "Cases per year", and the 7% strength margin is stated without comment. |
| Why this grade | Case sizes, strength check and material weights follow the company standard correctly. The cutting file is ready for the supplier, and rejected options are explained. The only slip is one misplaced percentage, so it could go straight to review. | The new pack cuts material by almost three quarters, meets every rule in the company standard, and comes with a full-size cutting file the box supplier can use. The only fault found is one misplaced percentage. | The case sizes, strength figures and cutting outlines I checked follow the company standard and supplier data. Rejected options are explained with numbers. The supplier could cut samples from it now; the one slip is a misplaced percentage. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Case size, blank dimensions, stacking strength, pallet load and yearly savings all recalculate correctly from the company standard and supplier data. The cutting file matches the drawings, and judgment calls are openly flagged for the reviewer.
- **Nothing** (counts). Case size, flat blanks, stacking strength, pallet load and yearly material all check out against the company standard and supplier data. The cutting file matches the drawings, and the judgement calls are stated openly for the reviewers.
- **Nothing**. The box sizes, strength check, pallet load, material savings and cutting file all agree with the company standard and supplier data. The cutting file is ready for samples, and the judgement calls are clearly flagged for the manager.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The specification and cutting file are complete and agree with each other. Box sizes, strength checks, pallet load and material savings all hold up when recalculated, and the thin stacking margin and old-stock shortfall are plainly flagged. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the lightest case the standard permits, and the sizes, blanks, strength check and cut file all agree with the source data. | It finds the lightest pack the standard allows, proves it against every alternative, and supplies cut-ready blanks that match the specification exactly. | It finds the lightest permitted pack and carries it correctly through sizing, stacking, pallet load and a CAD file ready to cut. |
| What holds it back | The chosen case passes the stacking check by only 7 percent, so it relies on perfectly aligned pallet layers and later laboratory confirmation. | The 7 % stacking margin and small-cap contact on the layer pad are flagged in the message but not on the specification itself. | Sheet 5 is dense, and the thin 7 % stacking margin is flagged in the message but not cautioned about in the specification notes. |
| Why this grade | The case size, board choice, pallet load and yearly savings check out against the supplied rules. The cut file is ready for samples, and the message flags stock shortages and judgment calls many engineers would miss. | Dimensions, box strength, pallet load and yearly savings all check out, and the cutting file is usable as it stands. It also warns of stock running out early and explains the one debatable reading of the standard. | The case, partitions and pad follow the company standard and supplier data, and the cutting file matches the drawings. It also warns about stock running out early and a shared item, which many engineers would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Case size from PS-210 section 5 (3.54 OD, 5.87 height, E-flute): 10.9325 x 7.2675 x 11.9275 rounds up to 10-15/16 x 7-5/16 x 11-15/16. Matches.
- Shipper blank from the Coalbrook allowances: panels, flaps, 38-1/2 x 19-13/16 and 5.297 sq ft all match the PDF and the DXF.
- Partitions and pad: lengths, 4-7/16 height, 2-9/32 slot depth, slot positions, flute directions and areas all match.
- DXF: units are inches, scale 1:1, layers are the same as Rev D. Four closed CUT outlines, scores on SCORE, and geometry agrees with the dimensions shown.
- Stacking check rerun for five arrangements and all seven RSC grades: the loads, required and calculated BCT and weights printed on sheets 4 and 5 were reproduced. 32 ECT C is the lightest passing grade for 3 x 2 x 2.
- Pallet pattern search, including mixed and pinwheel layouts: at most 20 cases per layer for the selected case and 10 for A, B and C. Height 55.3 in. and weight 1,568 lb are correct.
- Other permitted arrangements at full pallet load (4 x 3 and 6 x 2) are heavier. 6 x 1 x 2 and 12 x 1 break the Line 3 width limit, as stated.
- Pack history summed: 40,812 cases and 489,744 filters, with 216 bulk bins left out. Yearly weights of 112,927 and 29,793 lb are correct.
- Rev D stock run-out in the message: 10,076 cases for June to August, with shortfalls of about 8,300 pads, 3,900 shippers and 32,500 cartons. Correct.
- Cap diameter scaled from the outline drawing is about 2.0 in., as the message says.
- Marking, label zone, box maker's certificate, revision record, open signature blocks and the PS-210 section 11 contents are all present.
- All page images checked: legible, no overlaps, and drawings agree with the text.

Inspector 2:

- Case size from PS-210 section 5 (OD 3.54, height 5.87, E-flute 0.0625): 10-15/16 x 7-5/16 x 11-15/16, matches.
- Shipper blank from Coalbrook C-flute allowances: 38-1/2 x 19-13/16, flaps 3-3/4, 762.8 sq in.; PDF and DXF both match.
- DXF: passes audit with no errors, units inches, same layers as Rev D. All four items are present as closed outlines. Scores, slots and the tab 1/8 short of the flap scores are correct, and every dimension measures right.
- Partitions and pad: 1/8 short of the inside dimension, height 4-7/16 (75 % rounded up), half-lap slots 2-9/32 x 1/8, middle cell 3.6025 clear. All correct, and the slots mate top to bottom.
- Stacking check: load 135 lb, factor 0.318, required 426 lb, McKee 454 lb, margin 7 %, interlocked 851 lb. All reproduced.
- Pallet: a search of mixed and rotated patterns also gives 20 per layer. 4 layers, 55.3 in., 1,568 lb and 89.5 % coverage reproduced.
- Sheet 5: all five arrangements, the shipper grade table, the partition board table and the low-load table were recalculated independently. All figures match, and E in 32 ECT C is the lightest permitted at full load.
- Material: 0.730 lb new and 2.767 lb present per case; 40,812 cases a year with bulk bins excluded; 29,793 and 112,927 lb a year; 73.6 % saving. All reproduced.
- Stock run-out in the message: 10,076 cases June to August gives shortfalls of 3,926 shippers, 8,252 pads and 32,512 cartons. Matches the rounded figures given.
- Contents against PS-210 section 11, ECR decisions 1 to 10 and the brief: all items present, checked and approved blocks open, transit test shown as not yet run.
- Page images of all five sheets and the DXF: legible, no overlaps, and the drawings agree with the text. Up arrows, label zone and box maker's certificate are placed per PS-210 section 9.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The specification and full-size CAD are ready for review and sample cutting. The unrun transit test is clearly identified and was outside the requested engineering task.
- **Muse Ember (Meta): nothing**. Specification and DXF meet PS-210 and the brief, dimensions, stacking and material calculations all reconcile, and flagged test/stock points are for others to act on. It is ready for review, approval and Coalbrook sampling as it stands.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Arrangement: 3 x 2 x 2 tiers with E-flute partitions and one E-flute layer pad. Line 3 limits leave three candidates (4x3x1, 6x2x1, 3x2x2). Both single-tier packs stand 7 layers high (14 cases per column, about 800 lb required BCT) and need 48 ECT BC double wall: 1.345 lb and 1.224 lb per case against 0.730 lb for two tiers.
   - The work **agrees**
2. Shipper inside dimensions 10-15/16 x 7-5/16 x 11-15/16 in.: cell 3.54 + 1/16 = 3.6025; L = 3 cells + 2 x 0.0625 = 10.9325; W = 2 cells + 0.0625 = 7.2675; D = 2 x 5.87 + 0.0625 + 0.125 = 11.9275; each rounded up to 1/16. Outside about 11.26 x 7.63 x 12.58 in C-flute.
   - The work **agrees**
3. Shipper flat blank in C-flute: tab 1-3/8, panels 11-1/8, 7-1/2, 11-1/8, 7-3/8, depth score to score 12-5/16, flaps 3-3/4; overall 38-1/2 x 19-13/16 in., 5.297 sq ft, slots 3/8 in.
   - The work **agrees**
4. Board: 32 ECT C-flute is the lightest grade that passes. Load on bottom case about 135 lb (7 cases at 18.97 lb plus 50/20 lb); factor 0.55 x 0.68 x 1.00 x 0.85 = 0.318; required BCT about 426 lb; McKee about 454 lb. 32 ECT B (393 lb) and 26 ECT C (369 lb) fail. An interlocked pallet would fail, so layers must be column stacked.
   - The work **agrees**
5. Inner pieces in 23 ECT E-flute: per tier 1 long partition 10-13/16 x 4-7/16 (2 slots) and 2 short partitions 7-3/16 x 4-7/16 (1 slot), so 2 long and 4 short per case; 1 layer pad 10-13/16 x 7-3/16. Slots 1/8 wide, about 2-9/32 deep, long-piece slots 3.665 in. apart. Total 2.092 sq ft, 0.174 lb.
   - The work **agrees**
6. Pallet: 20 cases per layer (4 x 5), 4 layers column stacked, 80 cases and 960 filters per pallet against 600 now; load height about 55.3 in. against a 56 in. limit; gross about 1,568 lb including pallet.
   - The work **agrees**
7. Material per case: 0.730 lb and 7.39 sq ft new against 2.767 lb and 36.48 sq ft at Rev D, a cut of about 74 % by weight and 80 % by area.
   - The work **agrees**
8. Yearly: 40,812 cases packed to PKG-0417 from June 2025 to May 2026 (HS-4410-10B bulk bins are on PKG-0388 and excluded); about 112,900 lb now, 29,800 lb new, a reduction of about 83,100 lb.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
