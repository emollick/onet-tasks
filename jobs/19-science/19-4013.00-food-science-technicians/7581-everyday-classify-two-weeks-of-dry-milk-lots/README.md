# Classify two weeks of dry milk lots

[All jobs](../../../README.md) › [Science](../../README.md) › [Food Science Technicians](../README.md) › everyday assignment for O\*NET task 7581

> **O\*NET task:** Analyze test results to classify products or compare results with standard tables.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Grade and heat-classify 37 nonfat dry milk lots from lab results, then match the released lots to five open customer orders. |
|:---|:---|
| Employer (invented) | Iron Mound Dairy Ingredients, Inc., Salina, KS |
| To hand over | Excel workbook (completed QF-214 lot classification and order match) |
| Time a person needs from scratch | **4 hours** (three estimates: 3.5, 4, 4) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work Order QA-26-0317**  
> **Iron Mound Dairy Ingredients, Inc., Salina Plant**
>
> | | |
> |---|---|
> | Opened | Wed 02/18/2026, 10:52 AM |
> | Requested by | Margaret Reid, QA Manager (mreid@ironmounddairy.com) |
> | Assigned to | QA Lab, food science technician |
> | Copies to | Clyde Hart, Customer Service; Robert Hansen, Warehouse |
> | Priority | High |
> | Due | Thu 02/19/2026, noon |
>
> **Subject: Grade and heat class, NFDM lots 02/02 to 02/14, and match to open orders**
>
> Between meetings so this is quick. Lab results are in on all 37 NFDM lots from 2/2 through 2/14 except Salmonella on the last day's lots. Floyd's powder grading is done too. I need every lot classified: heat class, grade, status, product code, and whether it gets retagged. Go by QA-214. It was a rough two weeks on the dryer so don't assume they came out the way they were run.
>
> Then match them to the five open orders Clyde pulled this morning. First truck is Friday. If an order comes up short, put it on the sheet so Clyde can call the customer before they call us.
>
> Fill in the blank QF-214 workbook, both tabs, and send it back as .xlsx. Robert retags and stages from it and Clyde books trucks from it, so it has to be usable as is. No write-up needed.
>
> Attached:
> - LIMS export (csv)
> - Powder grading bench sheet, QF-209
> - WPNI table, curve 26-01
> - QA-214 rev 6
> - Open orders and customer specs
> - QF-214 blank, lots and locations already filled in
>
> Not on the sheets: nothing older than 2/2 is available, it's all shipped or spoken for.
>
> Margaret

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LIMS\_export\_NFDM\_lots\_0202-0214.csv](inputs/LIMS_export_NFDM_lots_0202-0214.csv) · CSV table, 27 KB
- [NFDM\_open\_orders\_and\_specs.xlsx](inputs/NFDM_open_orders_and_specs.xlsx) · Excel workbook, 7 KB
- [Powder\_grading\_QF-209\_Feb02-14.xlsx](inputs/Powder_grading_QF-209_Feb02-14.xlsx) · Excel workbook, 7 KB
- [QA-214\_NFDM\_grading\_rev6.pdf](inputs/QA-214_NFDM_grading_rev6.pdf) · PDF, 7 KB
- [QF-214\_NFDM\_lot\_classification\_0202-0214\_BLANK.xlsx](inputs/QF-214_NFDM_lot_classification_0202-0214_BLANK.xlsx) · Excel workbook, 9 KB
- [WPNI\_table\_curve\_26-01.xlsx](inputs/WPNI_table_curve_26-01.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [QF-214\_NFDM\_lot\_classification\_0202-0214.xlsx](output/QF-214_NFDM_lot_classification_0202-0214.xlsx) · Excel workbook, 11 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Margaret,
>
> The QF-214 workbook is done, with all 37 lots classified and all five orders matched. Only one order is short.
>
> **For Clyde: call High Plains Frozen Desserts (SO-41218, ships 02/25).** They ordered 3 loads and we can fill 2.
> - N26045A and N26045B would both fit, but Salmonella is still pending. If it comes back negative, N26045A is the third load.
> - Recent Salmonella results came back 2 to 3 days after the first lab run. That would make these due today or tomorrow, so please confirm with the outside lab.
> - If neither lot clears, the nearest released, unassigned lot is N26038C. It misses their spec only on WPNI (4.94 against 4.50 max), so it would need their approval.
>
> **Loads assigned**
>
> | Order | Customer | Ships | Lots |
> |---|---|---|---|
> | SO-41207 | Flint Ridge | Fri 02/20 | N26040A, N26041B |
> | SO-41211 | Cottonwood | 02/23 | N26034A, N26035B |
> | SO-41213 | Kaw Prairie | 02/24 | N26037A, N26037B |
> | SO-41218 | High Plains | 02/25 | N26037C, N26044A, **1 short** |
> | SO-41220 | Republican Valley | 02/27 | N26033A, N26033B, N26035A |
>
> Friday's two lots are released and already tagged correctly. They are the only two that meet Flint Ridge's spec, so there is no spare if one is damaged.
>
> **For Robert: 15 lots need retagging.** They are marked Y on the first tab. Only N26037A is on an order; it needs an NF-MHS tag before it loads on 02/24.
>
> **Your decision: four lots are on HOLD-Q**
> - **N26038B:** coliform is 40 cfu/g. It still grades Extra.
> - **N26040C:** no grade, scorched particles at disc D.
> - **N26042C:** no grade, plate count 82,000.
> - **N26044B:** no grade, definite scorched flavor.
>
> **Heat class:** three lots tested differently from how they were run.
> - **N26036A:** run medium, tests low.
> - **N26039A:** run high, tests medium. That also drops it to Standard, because the tighter solubility limit applies.
> - **N26042A:** run low, tests medium.
>
> "Completed by" and "Date" are blank for whoever signs. I also set the first tab to print on one page.
>
> The file is `output/QF-214_NFDM_lot_classification_0202-0214.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 37 lots are graded, coded and tagged correctly under the plant's procedure. The orders are matched to the right lots, and the one shortage is clearly flagged with its backup lots. Warehouse and customer service can act on it.
- **Nothing** (counts). I recalculated all 37 lots and all five orders from the lab data, and every grade, code, retag and load assignment matched. The one short order is clearly flagged for a customer call. Only the sign-off name and date are blank.
- **Nothing**. I recalculated all 37 lots and five orders from the lab data and rules, and every class, grade, status, code and match agrees. The one shortage is clearly flagged for the customer call.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 37 lots are correctly classified, and the five orders are matched to the right lots, with the one-load shortage clearly flagged for a customer call. No errors found; only the "Completed by" and date lines remain to be signed.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 37 lots and all five order matches are correct when recalculated, including the set-aside reruns, rounding and heat class changes. | Every lot's heat class, grade, status and code follows the procedure, and the order match avoids every rounding, rerun and customer-limit trap. | All 37 lots and five order matches are correct, including the rerun results, rounding cases, off-class lots and tight customer limits. |
| What holds it back | The "Completed by" and "Date" fields are blank, and the short order and held lots are not highlighted. | The "Completed by" and date boxes are blank with no flag, and the order tab omits warehouse locations for the assigned lots. | The "Completed by" and "Date" lines are left blank, and some retagged lots carry no remark for the warehouse. |
| Why this grade | Every grade, hold, retag and truck assignment checks out against the lab data and plant rules. The one short order is flagged with backup lots named. Most technicians would slip somewhere across this many lots. | I checked the lots and orders against the lab data and found no errors. The one short order is flagged clearly with backup lots named. Most technicians would slip somewhere across 37 lots and five customer specifications. | Every classification and truck assignment checks out against the lab data and plant procedure. The one short order is clearly flagged with backup lots. Most technicians would slip on at least one of the many traps here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Checked against the lab results, plant procedure and customer specs, all 37 lots, retags and order matches are right. The one short order is clearly flagged, so warehouse and customer service can work from it now.
- **Nothing** (counts). I recalculated all 37 lots and five orders from the lab data and plant procedure, and every result matched. The shortage, holds and retags are clearly marked, so the warehouse and customer service can act on it.
- **Nothing**. I recalculated every lot's class, grade, status, code and retag flag, and every order match, from the source files. All agree. The one short order is clearly flagged, so warehouse and customer service can act on it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 37 milk powder lots are correctly graded, classed and coded, and the five orders are matched by the plant's rules. The one short order is clearly flagged with its possible replacement lots. Nothing was found wrong; the workbook can be used as is.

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
| What it does best | All 37 lot classifications and all five order matches are correct, including the reruns, rounding and heat class changes that usually trip people up. | All 37 lots and five order matches are correct, including the reruns, rounding, shifted heat classes and the one short order. | Every lot and order match follows the plant procedure correctly, including reruns, rounding, changed heat classes and the one short order. |
| What holds it back | The cover message is longer than needed, given she asked for no write-up, and the one-page print of the first tab is small. | The cover message runs long for a manager who said no write-up was needed, and repeats some of the sheet. | The covering message is fairly long for a manager who said no write-up was needed. |
| Why this grade | I recalculated every lot and order from the lab data and found no errors. Warehouse and customer service can act on it directly, and the one short order is flagged with a practical fallback. | I recalculated every lot and order from the lab files and found no errors. The warehouse and customer service can act on it directly, and the shortage comes with a practical fallback. Most technicians would slip somewhere. | All 37 lots and five orders check out against the lab data and rules, traps included. The warehouse and customer service can act from it directly, and the shortage comes with a practical fallback. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated WPNI for all 37 lots from final %T and curve 26-01, with interpolation and 5 rounding up: all match the sheet
- Classified heat class, grade, status, product code and retag for all 37 lots in code from LIMS, the QF-209 bench sheet and QA-214: no differences; 15 retags confirmed
- Set-aside (S) runs on N26035B, N26037C, N26039C and N26043A: the final reruns were used correctly
- Checked the factors outside Extra for each lot, including flavor and appearance: complete, and results match the source files
- Matched lots to all five customer specs, including full-lot, REL and rounding rules: all five lists of qualifying lots match
- Assigned loads in ship date order, oldest lot first, one order per lot: all load lots match; only SO-41218 is short, by 1, with N26045A and N26045B as the HOLD-P candidates
- Compared the workbook with the blank: no pre-filled cells were changed, both tabs are filled in, and the page images are readable
- Checked the message's claims: 15 retags with only N26037A on an order, four HOLD-Q lots, three heat class changes, N26038C missing HPD-05 only on WPNI at 4.94, Salmonella turnaround of 2 to 3 days, and first tab set to one page: all true

Inspector 2:

- Recomputed WPNI for all 37 lots from the final %T and curve 26-01, interpolated and rounded half up: all match the sheet, including N26036A at 6.20 and N26039A at 1.71
- Rebuilt heat class, grade, status, product code and retag flag from QA-214 Tables 1-5: no differences on any of the 37 lots
- Checked superseded (S) results: the final rerun was used for N26035B SPC, N26037C moisture, N26039C %T and N26043A solubility
- Checked the factors-outside-Extra column against LIMS and the QF-209 bench sheet: complete and correct, including the multi-factor lots N26037A, N26040B, N26040C, N26041A and N26044B
- Rebuilt the qualifying-lot list for each of the five orders (REL, 800 bags, every customer limit): all five lists match
- Re-ran the allocation by ship date and oldest lot first: all load assignments match; SO-41218 is 1 short, with N26045A and N26045B correctly named as the HOLD-P lots
- Compared the submission with the blank form: both tabs are present, no prefilled cell was changed, and the first tab is set to fit one page
- Checked the message: 15 retags, 4 HOLD-Q lots, 3 heat class changes, N26038C missing only on WPNI, and the 2-3 day Salmonella turnaround (due 02/18-02/19) are all supported by the files
- Viewed both page images: no cut-off or overlapping text that would affect use

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Grades: 24 Extra, 10 Standard, 3 no grade. Standard: N26033C (moisture 4.31), 034B (SPC 14,000), 034C (definite feed), 037A (moisture 4.27, moderate lumps), 038A (TA 0.16), 039A (solubility 1.4), 040B (disc C, definite cooked, dark particles MF), 041A (solubility 2.2, grainy RF), 043B (slight oxidized), 044C (milkfat 1.31). No grade: 040C (disc D; also definite cooked, slight scorched, slight color, MF), 042C (SPC 82,000), 044B (definite scorched; also disc C, MF).
   - The work **agrees**
2. Heat class from %T via curve 26-01: three lots differ from the class they were run as: N26036A run MH tests LH (44.5 %T, WPNI about 6.20); N26039A run HH tests MH (76.5 %T, about 1.71); N26042A run LH tests MH (48.5 %T, about 5.61). Totals: 15 LH, 15 MH, 7 HH.
   - The work **agrees**
3. N26039A is Standard, not Extra: it tests medium heat, so the 1.2 mL solubility limit applies to its 1.4 mL. N26039B, 039C, 040A and 041B (1.5 to 1.8 mL) are Extra under the 2.0 mL high-heat limit.
   - The work **agrees**
4. N26033B is Extra: moisture 4.04 rounds to 4.0. N26035B (final SPC 2,100), N26037C (final moisture 3.62), N26039C (final 83.0 %T) and N26043A (final solubility 0.3) are judged on status F results, not the superseded S runs; all four are Extra.
   - The work **agrees**
5. Status: 30 REL; 3 HOLD-P (N26045A, B, C, Salmonella pending); 4 HOLD-Q (N26038B, coliform 40, though graded Extra; N26040C, 042C, 044B, no grade).
   - The work **agrees**
6. 15 lots to retag (final code differs from tagged code): N26033C, 034B, 034C, 043B to NF-LHS; 036A to NF-LHX; 037A, 038A, 039A, 044C to NF-MHS; 042A to NF-MHX; 040B, 041A to NF-HHS; 040C, 042C, 044B to NF-NG.
   - The work **agrees**
7. Loads, oldest qualifying first in ship date order: SO-41207 N26040A, 041B; SO-41211 N26034A, 035B; SO-41213 N26037A, 037B; SO-41218 N26037C, 044A; SO-41220 N26033A, 033B, 035A. SO-41218 (High Plains) is 1 load short; N26045A or N26045B would qualify if Salmonella clears (045C is a 515-bag partial).
   - The work **agrees**
8. All qualifying lots: SO-41207: 040A, 041B. SO-41211: 034A, 035B, 043A. SO-41213: 037A, 037B, 037C, 038C, 039A, 039B, 039C, 040A, 041B, 042A, 044A. SO-41218: 037C, 044A. SO-41220: 033A, 033B, 034A, 035A, 035B, 035C, 036A, 042B, 043A, 043C.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
