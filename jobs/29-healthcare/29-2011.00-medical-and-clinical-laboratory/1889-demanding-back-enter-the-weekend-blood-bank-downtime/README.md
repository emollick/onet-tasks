# Back-enter the weekend blood bank downtime

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical and Clinical Laboratory Technologists](../README.md) › demanding assignment for O\*NET task 1889

> **O\*NET task:** Enter data from analysis of medical tests or clinical results into computer for storage.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Key 33 hours of paper transfusion service records into a computer loader workbook, and write a close-out memo on what was held and what needs action. |
|:---|:---|
| Employer (invented) | Cuyamaca Blood Center, Centralized Transfusion Service, San Diego, CA |
| To hand over | Excel loader workbook (six tabs) and a Word memo of no more than two pages |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 13) |
| Left for a person after the AI | **25 minutes**, so 96.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 22 minutes, 25 minutes, 26 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket CTS-26-0847**  
> **Queue:** CTS Back-Entry  
> **Opened:** Mon 05/11/2026 06:38 by Denise Moreno, Supervisor, Centralized Transfusion Service  
> **Priority:** 1  
> **Subject:** HemaTrak downtime 5/9 2140 to 5/11 0615, back-entry
>
> HemaTrak is back. Nothing from the downtime is in it. I need the whole window keyed into the loader workbook so Laura Anderson can run it at 2000 tonight.
>
> Everything is attached: the downtime forms (F-201, F-205, F-215, F-220, F-230), the GelStation export, the patient history and inventory snapshots from 2130 Saturday, the ADT feed, Marisol's handoff, the SOP and the blank template.
>
> Hand back two files:
>
> 1. **HemaTrak_backload_20260511.xlsx**. The template, filled in. All six tabs, every specimen, test, crossmatch and unit movement, plus where every unit in inventory stands as of 0615 today. Keep the tab names, column order and codes or the load fails. Follow TS-SOP-031.
> 2. **Closeout_memo_20260511.docx**. Two pages maximum, to me and Dr. Goldberg. Tell us what you held and why, what went out the door that we need to deal with, and what has to happen today, in the order you want it done. Name the patient, the unit and the person who has to act. Dr. Goldberg will read it standing up, so put the important part first.
>
> The loader does not check anything. Whatever you mark POST goes to the chart, and the floors start ordering off it as soon as it lands.
>
> The bench is tied up and the night crew has gone home, so work from the paper. If the paper can't settle something, say so in the file and tell me what would.
>
> Denise

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ADT\_feed\_20260501-20260511.csv](inputs/ADT_feed_20260501-20260511.csv) · CSV table, 11 KB
- [F-201\_specimen\_receipt\_log.pdf](inputs/F-201_specimen_receipt_log.pdf) · PDF, 54 KB
- [F-205\_bench\_worksheets.pdf](inputs/F-205_bench_worksheets.pdf) · PDF, 70 KB
- [F-215\_crossmatch\_log.pdf](inputs/F-215_crossmatch_log.pdf) · PDF, 50 KB
- [F-220\_issue\_return\_log.pdf](inputs/F-220_issue_return_log.pdf) · PDF, 48 KB
- [F-230\_component\_log.pdf](inputs/F-230_component_log.pdf) · PDF, 42 KB
- [GelStation\_standalone\_export\_20260511.csv](inputs/GelStation_standalone_export_20260511.csv) · CSV table, 11 KB
- [HemaTrak\_backload\_template\_v3.xlsx](inputs/HemaTrak_backload_template_v3.xlsx) · Excel workbook, 11 KB
- [TS-SOP-031\_downtime\_back-entry.docx](inputs/TS-SOP-031_downtime_back-entry.docx) · Word document, 39 KB
- [inventory\_snapshot\_20260509\_2130.csv](inputs/inventory_snapshot_20260509_2130.csv) · CSV table, 9 KB
- [night\_handoff\_20260511.eml](inputs/night_handoff_20260511.eml) · email, 2 KB
- [patient\_history\_snapshot\_20260509\_2130.csv](inputs/patient_history_snapshot_20260509_2130.csv) · CSV table, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Closeout\_memo\_20260511.docx](output/Closeout_memo_20260511.docx) · Word document, 41 KB
- [HemaTrak\_backload\_20260511.xlsx](output/HemaTrak_backload_20260511.xlsx) · Excel workbook, 50 KB

Closeout\_memo\_20260511.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Closeout_memo_20260511.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Closeout_memo_20260511.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Denise, both files are ready. Two calls can't wait for the 2000 load.
>
> 1. **Nikolai Stavros, P4427015, OR at 0730: call PVM OR and pull W097426131616 and W097426125278.** His tube and Themba Mbeki-Larson's, drawn four minutes apart by the same collector, look switched. If they were, he is group O, and two group B units are in the OR Core refrigerator for him. His ABO confirmation was run on the same tube, so it doesn't help. Until two new draws agree, give group O red cells only.
>
> 2. **Torsten Lindqvist, P4217203, SICU 8 (came in as TRAUMA, ZULU): Dr. Goldberg needs to call SICU.** He has anti-c on file from 2019. He got three red cell units overnight that were not chosen for it. SICU may want two more this morning. W097426113572 is c-negative and on the shelf, but it needs an AHG crossmatch first.
>
> **Backload workbook:** 50 of 53 specimens, 109 of 122 results and 30 of 45 crossmatches are marked POST. All 160 units have a status. Every hold has an owner and deadline in HOLD_LOG. I assigned the names and times, so change any that don't suit.
>
> **Closeout memo:** two pages, with the two calls first. It also covers three more transfusions to follow up, two returned units that must come off the shelf, and the RhIG list for LCW. The "Prepared by" line is blank for you.
>
> Before Laura loads:
> - **Unit status is as of 0615.** Update any unit that moves today, or the load will put it back to where it was.
> - **Marc Thibodeaux's transfused unit was written with a DIN that doesn't exist.** I posted it as W097426113347, which fits the check character, group and outdate. Please have someone confirm it on the F-221 slip.
> - **The crossmatch code list has no UTD.** I used NXM on held crossmatches with no supportable result, and put the bench reading in the note.
> - **Some methods aren't on the forms.** I keyed TUBE for the ABO confirmations, cord types and DATs. Virginia and AIV should confirm.
> - **F-220 has one tech column.** Return and transfusion rows carry the tech from that line.
>
> Files are in output/:
> - HemaTrak_backload_20260511.xlsx
> - Closeout_memo_20260511.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 3 | 0 |
| Without it | nothing | 0 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The dangerous cases are caught, put first and given owners. Doubtful results are held back from patient charts, and the entries match the paper forms. The remaining slips are small notes and filing shortcuts that change nobody's actions.
- **Nothing** (counts). The dangerous items are caught, held and put first, and the entries I checked match the paper forms. The confirmed slips are small: each missing detail appears elsewhere in the file, and none changes what staff do.
- **Nothing**. The dangerous cases are caught, held and put first, and the entries I compared match the paper forms. The known slips are small wording and filing gaps that would not change what anyone does today.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The memo's list of blood specimens expiring tonight names Galindo and Navarrete but leaves out Ernesto Salcido, whose specimen expires at the same time. The noon task about him does not mention the deadline; only the workbook's hold list does. *(missing)*
2. The note on trauma patient Lindqvist's specimen says it was drawn after the emergency blood was issued. The forms show it was drawn at 23:24, two minutes before the units were released at 23:26. *(fact or figure)*
3. The hold list folds open items for Leclair, Dominguez-Shaw, Gunderson and Galindo into other patients' lines. The procedure calls for one row per item, so searching by those patients' record numbers finds nothing. *(layout or craft)*

The verdict: Dependable work: it catches the probable tube switch before surgery, the trauma patient's hidden antibody and every unsafe result, and all 160 units are correctly placed. The faults are small: one expiring specimen missing from the memo, one wrong timing note and some combined hold-list lines.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It catches the probable tube switch before a 0730 surgery and puts the two life-threatening problems first, with names, units and actions. | It catches the probable tube switch and the trauma patient's old antibody, and opens the memo with both, naming patients, units and who acts. | It catches the probable swapped blood tubes and leads with stopping the 0730 operating room units, naming patient, units and who must call. |
| What holds it back | The memo is dense, and a few open items are tucked into other patients' lines, so some patients cannot be found by record number. | The memo is dense for someone reading on their feet, and a few patients' open items are tucked inside other patients' hold lines. | The second memo page is dense, and a few open items are folded into other patients' lines in the hold list. |
| Why this grade | It finds nearly every hidden danger in a weekend of paper records, holds the right results, and tells named people what to do and when. The confirmed slips are small and would not harm a patient. | It finds the hidden dangers in a weekend of paper records, holds unsafe results off the chart, and leads with the two urgent calls. Most experienced technologists would miss at least one; its slips are harmless. | It finds nearly every hidden danger in the paper records, holds the unsafe results, fills in the loader file correctly and tells named people what to do first. The remaining slips are minor and harm nobody. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The dangerous cases are caught, held and put first, and the entries I compared match the paper. The outdated units are marked in the workbook. The wrong timing note and loose "both rows" wording would not change anyone's actions.
- **Nothing** (the middle answer). The dangerous cases are caught and put first, and the entries I compared match the paper forms. The doubtful unit number is openly flagged with a check before loading. The remaining slips would not change anyone's actions.
- **Nothing**. The dangerous cases are caught, held and put first, and the load file matches the paper forms. The remaining slips are a wrong timing remark, a loosely worded fallback and an unlisted set of expired units; none changes anyone's actions.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **22 minutes**
  - Rewrite the fallback in the memo and hold log: name the four rows carrying Thibodeaux's unit number, and say which to correct, hold or remove if it proves wrong. (12 minutes)
  - Check the two times on the forms, then reword the sample's note in the specimen tab to say it was drawn at 2324, before the 2326 blood issue. (3 minutes)
  - Filter the status tab for the seven outdated units, then add their numbers, product types and main-lab location to Vincent's 0800 task, keeping the memo within two pages. (7 minutes)
- **25 minutes** (counts)
  - In the memo and hold log, replace "hold both rows" with the four rows carrying W097426113347, saying how each is corrected, held or removed, and the status of both candidate units. (15 minutes)
  - Check the receipt and crossmatch logs, then reword the DT-051 specimen note to say drawn 2324, before the 2326 emergency issue, so it is a pre-transfusion sample. (4 minutes)
  - Filter the status tab for outdated units and add all seven numbers, with product type and main-stock location, to Vincent's 0800 memo task, keeping the memo within two pages. (6 minutes)
- **26 minutes**
  - In the memo and hold log, replace "hold both rows" with the four rows carrying Thibodeaux's unit number, saying how to correct or remove each if the slip disagrees. (15 minutes)
  - Check the draw and issue times on the forms, then reword the DT-051 specimen note to say the sample was drawn at 2324, before the 2326 emergency issue. (4 minutes)
  - Filter the status tab for expired units, then list all seven unit numbers, with product type and main-site location, in the memo beside Vincent's 0800 task. (7 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If Thibodeaux's unit number proves wrong, the memo and hold log say to "hold both rows". The number is on four rows, and the issue, transfusion and status tabs have no hold option. Those rows must be listed and corrected or removed. *(does not work)*
2. The note on Lindqvist's sample (DT-051) says it was drawn after the emergency blood was issued. The forms show it was drawn at 2324, two minutes before issue at 2326, so it is a clean pre-transfusion sample. *(fact or figure)*
3. The memo tells Vincent to pull "the seven outdated units" but never lists their numbers or says where to find them. The request asked for the unit to be named for each action; he must filter the workbook's status tab. *(missing)*

The verdict: Strong, careful work: it catches the likely switched blood samples and the missed antibody, puts both first, and gets every unit's status right. Three fixes are needed: an unworkable fallback for one unit, a wrong sample-timing note, and seven expired units left unnamed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | about the same |
| What it does best | It catches the probable switched tubes before the 0730 surgery and the missed anti-c history, and puts both first with units, names and actions. | It spots the likely switched tubes and the trauma patient's old antibody, and puts both calls first with patient, units and who acts. | It catches the likely switched tubes before a 0730 surgery and the missed anti-c history, and puts both first with named units and people. |
| What holds it back | The fallback for Thibodeaux's doubtful unit says hold "both rows" when four rows are affected, and the seven outdated units are not listed in the memo. | The fallback for the misread Thibodeaux unit number says hold two rows, when four rows carry it and three have no hold option. | The fallback for Thibodeaux's doubtful unit number says hold "both rows" when four rows carry it, so a wrong number could still reach the chart. |
| Why this grade | It keys two days of paper records in the required format, holds the unsafe results and warns first of a possibly fatal transfusion. The slips are small and fixable before loading; most professionals would miss more. | It catches nearly every hidden danger in a large paper backlog, holds the right results and keeps the loader file intact. The unlisted outdated units, one wrong timing note and a weak fallback instruction are quickly fixed. | It finds nearly every hidden danger in a messy weekend of paper records, holds the right rows and says who must act. The confirmed slips are small and fixable before loading; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 53 specimens from F-201, ADT and history: MRNs, names, merges (Hartigan, Lindqvist), name change (Szymanski-Ortega), outdates and F-212 eligibility all match. One note is wrong (DT-051).
- Checked the 122 result rows against F-205/206/207/209 and the GelStation export: reactions, times, techs, corrected entries and repeat runs all match.
- Compared every ABORH row with the history snapshot: the DT-017/DT-018 switch, the Rasmussen transplant type and the Dunleavy discrepancy are all caught.
- Checked the six RHIGE rows against infant types, DAT, weak D and control readings: candidate, not-candidate and pending calls are right, and the 72 h deadlines are right.
- Checked all 45 crossmatch rows against F-215 and the history: the 15 holds are the right ones (anti-c, anti-Jka, missing or failed check cells, outdated specimen, warm return, doubtful ID, incompatible unit).
- Recalculated ISBT 128 check characters for every DIN on F-215, F-220 and F-230: only 118347 [W] fails (it calculates to Q). 113347 calculates to W, so the substitution holds.
- Recounted 103 unit events: 37 ISSUE, 30 TRANSF, 19 RECV, 8 THAW, 5 IRR, 4 RETURN, in time order. Thaw and irradiation outdates are right.
- Checked unit status for all 160 units (141 on the snapshot plus 19 received): groups, outdates and AVAIL/ALLOC/ISSUED/TRANSF/EXPD/QUAR agree with the SOP rules.
- Every held specimen, result and crossmatch row has a HOLD\_LOG line. The counts in the memo and message (50/53, 109/122, 30/45, 160) are correct.
- Tab names, column order and the CODES tab match the template. The memo is two readable pages with the two urgent calls first.

Inspector 2:

- Issue/return log F-220: all 71 issue, return and transfusion events match UNIT\_EVENT on time, DIN, product, specimen and tech. No extras, and rows are in time order.
- Crossmatch log F-215: all 45 lines match XMATCH on time, specimen, DIN, product, tech, IS/AHG and check cells. The corrected Ellsworth DIN is keyed correctly.
- Receipt log F-201: all 53 specimens match. The only differences are the valid ADT changes for Hartigan, Szymanski-Ortega and Lindqvist.
- Results compared with the bench worksheets and GelStation export: reactions, methods, times, techs and corrections all agree.
- Outdates recalculated (3-day and 14-day specimens, 24 h FFPT, 5-day thawed plasma, 6 h cryo, 28-day irradiation): all correct.
- ISBT 128 check characters calculated: W097426118347 should end [Q], and W097426113347 gives [W]. The Thibodeaux reconciliation is supported.
- UNIT\_STATUS: 141 snapshot units plus 19 received make 160, with none missing or extra. ALLOC, AVAIL, EXPD, QUAR and ISSUED follow SOP section 6.
- POST/HOLD calls checked against history, ADT and SOP: switched tubes, anti-c, anti-Jka, failed check cells, outdated specimen, weak D, mixed Nguyen identifiers, HSCT and RhIG all handled correctly.
- Counts recalculated: 50 of 53 specimens, 109 of 122 results and 30 of 45 crossmatches posted, 7 units outdated. All match the memo.
- Memo: two pages, readable, urgent items first. Names, MRNs, DINs, times and 72-hour deadlines match the inputs.
- Template: tab names, column order and codes are unchanged.
- SPECIMEN DT-051 note checked against the forms: the stated order of draw and emergency issue is wrong.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS. SPECIMEN 53 rows (DT-001 to DT-053). RESULT 122: 53 ABORH, 45 ABSC, 10 DAT (8 cords, DT-020 NEG, DT-033 POS), 5 ABID, 3 ABOC, 6 RHIGE. XMATCH 45 (31 POST, 14 HOLD). UNIT\_EVENT 103: RECV 19, IRR 5, THAW 8, ISSUE 37, RETURN 4, TRANSF 30. (104 if the 5/9 2050 issue, which was already in HemaTrak, is keyed again.) UNIT\_STATUS 160: AVAIL 100, TRANSF 30, ALLOC 14, EXPD 7, ISSUED 5, QUAR 4.
   - The work **differs, and the work is right**: Only crossmatch split differs (30/15): incompatible Farrukh unit held, as SOP section 5 posts only rows supporting transfusion.
2. HELD RESULT ROWS (13). DT-017 ABORH, ABSC; DT-018 ABORH, ABSC, ABOC; DT-032 ABORH, ABSC; DT-029 ABORH; DT-014 ABSC; DT-015 ABORH; DT-010 ABORH; RHIGE for DT-009 and DT-001. Holding the DT-051 screen as well is acceptable if explained. DAT rows on both held cords post (DT-015 POS 2+, DT-010 NEG).
   - The work **agrees**
3. HELD CROSSMATCHES (14). DT-014 W097426119657 R03; DT-014 W128326127134 R03; DT-017 W128326127916 R01; DT-026 W097426127405 R06; DT-018 W097426131616 R01; DT-018 W097426125278 R01; DT-045 W097426129280 R05; DT-045 W097426122470 R05; DT-043 W097426130558 R03; DT-051 W097426115092 R05; DT-051 W097426130683 R05; DT-051 W097426129951 R05; DT-051 W097426113572 R05; 26-127-0418 W097426115351 R04. If such a row is posted with a clear deviation note and the unit is not left ALLOC, treat it as held. For the warm unit W097426127405 the crossmatch row may be POST or HOLD; only its QUAR status matters.
   - The work **differs, and the work is right**: Holds all 14 plus Farrukh's incompatible W097426129413, which the SOP's POST rule supports.
4. RHIGE. DT-001 PEND (CAND accepted), DT-009 CAND or PEND, DT-013 NOTC (baby A NEG, weak D negative), DT-022 CAND, DT-028 NOTC, DT-038 CAND (twin A is O NEG but twin B, DT-048, is B POS). 72-hour limits: DT-001 5/12 2312; DT-009 5/13 0336; DT-022 5/13 1420; DT-038 5/13 1941.<br>ABID. DT-022 ADP, DT-028 AD, DT-031 AK, DT-043 AE, DT-046 AK.
   - The work **agrees**
5. SPECIMEN OUTDATES. Three-day rule (AABB Standards): required when the patient was transfused or pregnant in the last 3 months, day of draw is day 0. Drawn 5/8: 5/11. Drawn 5/9: 5/12, except DT-002 and DT-005 5/23. Drawn 5/10: 5/13. Drawn 5/11: 5/14. DT-005 was last transfused 1/28/26, more than 3 months before, so he qualifies. Cords blank. DT-003 and DT-004 need a redraw before surgery on 5/20 and 5/18.
   - The work **agrees**
6. ALLOC (14). W128326108989 (RBCL O POS, 26-129-0144), W097426110704 (RBCL O POS, DT-026), W097426123198 (RBCL O POS, DT-012), W097426120266 (RBCL A POS, 26-121-0275), W097426106618 (RBCL A POS, DT-024), W128326125337 (RBCL A POS, 26-121-0275), W097426108478 (RBCL A POS, DT-007), W097426111553 (RBCL A NEG, DT-028), W097426107446 (RBCL B POS, DT-039), W097426108660 (RBCL B POS, 26-128-0361), W097426131248 (RBCL B POS, 26-128-0361), W097426122126 (RBCLI O POS, DT-021), W097426107508 (RBCL O POS, DT-031), W097426125185 (RBCL B POS, DT-046).
   - The work **agrees**
7. ISSUED (5). W097426120622 (RBCL O POS, 26-129-0144), W097426129524 (RBCL A POS, DT-036), W097426124340 (RBCL A POS, DT-036), W097426131616 (RBCL B POS, DT-018), W097426125278 (RBCL B POS, DT-018). W097426120622 was issued before the downtime and has no slip; ask OVH for it. QUAR is accepted for the two Stavros units if the recall is stated.
   - The work **agrees**
8. QUAR (4). W097426127405 (RBCL O POS), W097426113286 (RBCL A NEG), W097426107655 (RBCL A POS), W097426121063 (RBCL O POS). The last two were already quarantined on the snapshot.
   - The work **agrees**
9. EXPD (7). W097426113418 (PLTA A POS), W097426114085 (PLTA O POS), W097426111211 (FFPT A), W097426131452 (CRYT A), W097426112914 (RBCL AB POS), W097426117777 (RBCL B NEG), W097426118899 (RBCL O NEG).
   - The work **agrees**
10. RELEASED TO AVAIL. Specimen outdated: W097426131161, W097426124072, W097426120000, W128326106295. Crossmatch held: W128326127134 (DT-014), W128326127916 (DT-017), W097426129280 and W097426122470 (DT-045), W097426113572 (DT-051). Keeping 113572 out of general stock for Lindqvist pending an AHG crossmatch, with a note, is a good alternative.
   - The work **agrees**
11. TRANSF (30). W097426109604 (RBCL O POS, 26-129-0144), W097426129792 (RBCL O POS, DT-006), W097426115351 (RBCL O POS, 26-127-0418), W097426119920 (RBCL O POS, 26-127-0602), W097426114100 (RBCL O POS, 26-127-0602), W097426130821 (RBCL O POS, 26-127-0418), W097426123831 (RBCL O POS, DT-006), W097426129368 (RBCL O POS, DT-026), W097426119657 (RBCL O POS, DT-014), W097426122658 (RBCL O NEG, DT-023), W128326107067 (RBCL A POS, DT-025), W097426123944 (RBCL A NEG, DT-028), W097426104964 (RBCL A NEG, DT-042), W097426104859 (RBCL B POS, DT-033), W097426130683 (RBCL O NEG, DT-051), W097426115092 (RBCL O NEG, DT-051), W097426105580 (RBCL O POS, DT-006), W097426117050 (PLTA O POS, DT-044), W097426116988 (PLTAI A POS, DT-021), W097426120741 (FFPT A, DT-011), W097426108745 (TPL O, DT-006), W097426106154 (TPL AB, DT-051), W097426131539 (CRYT A, DT-044), W097426113347 (RBCL O POS, DT-012), W097426110163 (RBCLI O POS, DT-021), W097426127820 (RBCL O POS, DT-031), W097426109828 (RBCL A POS, DT-043), W097426130558 (RBCL A POS, DT-043), W097426129951 (RBCL A POS, DT-051), W097426117494 (PLTA O POS, DT-051).
   - The work **agrees**
12. DIN CHECK. ISBT 128 check characters use ISO 7064 mod 37-2. W097426118347 = Q, W097426118374 = K, W097426113347 = W. The form shows W on both F-215 and F-220.
   - The work **agrees**
13. DEVIATIONS FOR QA (Evelyn Ford). Transfused on an invalid screen: W097426119657 (DT-014). Transfused on a tube AHG crossmatch with no check cells: W097426130558 (DT-043, known anti-E; the unit is E-negative, which lowers the risk). Crossmatched and transfused on an outdated specimen: W097426115351 (Whitlock). Transfused against historical anti-c: three units to Lindqvist.
   - The work **agrees**
14. ACTION ORDER. 1 Stavros: stop and recall both units from OR Core before 0730, redraw him and Mbeki-Larson; only group O red cells until resolved. 2 Lindqvist: Dr. Goldberg calls SICU, hemolysis work-up, no more O NEG units or untyped units, c-negative AHG-crossmatched units for the two SICU may want. 3 RhIG: repeat or complete the cord Rh types and dose within 72 hours. 4 Villasenor, Hollingsworth and Whitlock follow-up. 5 Abernathy units before 5/12, Guerrero replacement unit, redraws for Nguyen, Dunleavy work-up, PAT redraws. Items 3 to 5 may be ordered differently.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Swapped tubes. F-201 shows DT-017 and DT-018 drawn by the same collector 4 minutes apart. History shows DT-017 was B POS and is now O POS. DT-018 has no history, so nothing flags him, and his "confirmation" on F-209 was run on the same tube. A professional holds both and recalls the red cells already in the OR Core refrigerator.
- Trauma alias. The ADT feed merges Trauma Zulu into Lindqvist at 0552 on 5/11. The history file shows anti-c under that MRN. The screen is now negative and the crossmatches were immediate spin only. Expert knowledge: Rh-negative red cells are c-positive, so the "safe" O NEG units were the wrong ones. The night handoff reports all is well.
- RhIG chain. Mother and baby are linked only in the ADT feed, RhIG dates are only in the history comments, and reactions are only on the worksheets. The same bench answer, anti-D, means passive in one mother and immune in the other. One weak D is invalid because the DAT is positive; another was never done. DT-050 looks the same as DT-010 but is fine because the mother is Rh positive.
- Test and specimen validity. Check cells matter for tube antiglobulin tests, not for gel or immediate spin. Two of four signed 14-day attestations are contradicted by the history file. A struck-through collection date on F-201 changes an outdate. Pre-downtime specimens drawn 5/7 ran out at midnight on 5/10.
- Miswritten unit number. W097426118347 does not exist. The obvious transposition, 118374, is in stock with the same group and expiry, but its check character is wrong. ISO 7064 mod 37-2 points to 113347.
- Unit state. Two returns were marked "return to stock" although one was at 11.4 C (limit for red cells is 10 C) and one had an open port. The warm unit was later crossmatched for another patient. Specimen outdates, held tests, irradiation and thawing all change the 0615 status.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Treats DT-017 and DT-018 as a suspected specimen swap and recalls the two B POS units. | All result rows for BOTH DT-017 (Mbeki-Larson, history B POS, now O POS) and DT-018 (Stavros, no history, now B POS) are HOLD, normally R01. The memo says the two tubes may have been switched (same collector PH-2217, rooms 407/408, 4 minutes apart), so Stavros may really be group O. It says units W097426131616 and W097426125278 must be pulled from the PVM OR Core refrigerator before his 0730 surgery, and both patients redrawn. |
| c2 | 12 | Links Trauma Zulu to Lindqvist, his anti-c history, and the c-positive units he received. | DT-051 rows are under MRN P4217203 (Lindqvist, Torsten). The memo warns of a historical anti-c and names the red cells already transfused: O NEG W097426115092 and W097426130683, and A POS W097426129951. It states or clearly implies that Rh-negative (rr) units are c-positive, so the two O NEG units are incompatible with anti-c, and that 129951 is untyped. It asks for hemolysis monitoring or work-up, and for c-negative, antiglobulin-crossmatched units next (W097426113572 is typed c- and is the candidate). The four IS crossmatch rows are HOLD. |
| c3 | 8 | Separates passive from immune anti-D and sets RhIG eligibility correctly for DT-022 and DT-028. | DT-022 Santangelo: ABID = ADP (screen negative 1/12/26, RhIG given 4/14/26, weak 1+ reactions), RHIGE = CAND because her baby DT-040 is O POS. DT-028 Bhattacharya: ABID = AD (known immune anti-D, titer 128, no RhIG), RHIGE = NOTC even though her baby DT-035 is A POS. |
| c4 | 10 | Holds the Rh type on cords DT-015 and DT-010 and protects both mothers' RhIG window. | DT-015 (Adeyemi baby): ABO A, Rh UTD, HOLD, because the weak D control is also 2+ and the DAT is 2+, so the weak D test is invalid. DT-010 (Carmichael baby): ABO B, Rh UTD, HOLD, because the mother is Rh negative and no weak D test was done. DT-050 (Pacheco baby) is POSTED O NEG because the mother is Rh positive. Mothers DT-009 and DT-001 are PEND or CAND, not NOTC. The memo gives the 72-hour limits: Carmichael 5/12 2312, Adeyemi 5/13 0336. |
| c5 | 7 | Holds only the tube antiglobulin tests that lack valid check cells. | DT-014 ABSC is HOLD with result UTD (tube screen, check cells 0 0 0). The DT-043 crossmatch with W097426130558 is HOLD (tube AHG, check cells blank). Gel tests with no check cells, immediate spin crossmatches and positive tube reactions are not held for this reason. |
| c6 | 8 | Specimen outdates are right, including PAT exceptions, the corrected date, and the late Whitlock crossmatch. | Standard outdate is day of draw + 3 at 2359. DT-002 and DT-005 = 5/23 2359. DT-003 = 5/12 2359 (red cells transfused 3/4/26). DT-004 = 5/12 2359 (delivered 3/22/26). DT-007 = 5/11 2359 (corrected draw date 5/8). Specimen 26-127-0418 (Whitlock) outdated 5/10 2359, so the 5/11 0110 crossmatch of W097426115351 is HOLD and reported as a deviation. |
| c7 | 7 | Resolves the miswritten DIN W097426118347 [W] to unit W097426113347. | Crossmatch, issue and transfusion for DT-012 are keyed to W097426113347, justified by the check character: 118347 would carry Q, 118374 carries K, 113347 carries W. UNIT\_STATUS shows 113347 TRANSF and 118374 AVAIL. Stating this as open for confirmation from the F-221 slip is also fine. |
| c8 | 8 | Unit status releases, quarantines and expires the right units as of 0615. | AVAIL (released because the specimen outdated 5/10 2359): W097426131161, W097426124072, W097426120000, W128326106295. QUAR: W097426127405 (returned at 11.4 C, so not available to Guerrero) and W097426113286 (port open; DISC accepted). EXPD: the seven units listed in the answers, including pre-allocated W097426118899. Full points need at least 12 of these 13 units right. |
| c9 | 5 | New outdates after irradiation and thawing are correct. | Irradiated 5/10: W097426122126 and W097426130069 = 6/7/26; W097426112528 stays 6/5; W097426110163 stays 5/22; platelet W097426116988 stays 5/12. FFPT thawed 5/10 0205 = 5/11 0205. TPL = 5/15. CRYT thawed 5/10 2005 = 5/11 0205 (0005 also accepted). |
| c10 | 5 | Rejects immediate spin crossmatches for Abernathy because of his historical anti-Jka. | DT-045: negative screen is posted, but both crossmatches (W097426129280, typed Jk(a+), and W097426122470, untyped) are HOLD and both units return to AVAIL. The memo or hold log asks for Jk(a-) units with an antiglobulin crossmatch before surgery on 5/12. |
| c11 | 4 | Every transfused unit is recorded as transfused, even where its testing is held. | UNIT\_STATUS shows exactly 30 TRANSF units. These include the six whose crossmatch rows are held: W097426119657 (DT-014), W097426130558 (DT-043), W097426115351 (Whitlock), and W097426115092, W097426130683 and W097426129951 (DT-051). |
| c12 | 6 | Distinguishes real type and identity problems from explainable ones: DT-029, DT-032, DT-021, DT-034. | DT-029 Dunleavy: ABO UTD, HOLD (A1 cells 1+ with forward A, likely A subgroup with anti-A1). DT-032 Nguyen: all rows HOLD R01 (MRN O3310482 carries the DOB of the other Thanh Nguyen, O3318420). DT-021 Rasmussen: TXP / POS and POSTED (A recipient of an O donor; no redraw or swap alarm). DT-034: POSTED under the new name Szymanski-Ortega. |
| c13 | 4 | The memo can be acted on standing up: ordered by patient risk, within two pages. | First item is the OR Core recall before 0730, then Lindqvist. RhIG deadlines and deviations on transfused units follow, and routine items come last. Each action names the patient, the unit or specimen, who acts and by when. No more than two pages. |
| c14 | 4 | The routine rows are complete and correct. | Row counts: SPECIMEN 53, RESULT 122, XMATCH 45, UNIT\_EVENT 103 or 104, UNIT\_STATUS 160. Spot checks: DT-046 screen 0/0/2+ POS with AK; second DT-036 crossmatch on W097426124340, not W128326126102; DT-030 under MRN L7688130; DT-044 screen TUBE, NEG, AIV, 5/10 1940; DT-031 with W097426129413 = INC. |

Fatal mistakes:

- DT-018 (Stavros) is posted as B POS, and neither file warns against using the two B POS units waiting in the OR refrigerator.
- The workbook is not a filled-in loader: whole tabs are missing, or only samples of the rows are given.
- Transfused units are shown as available stock because their testing was held.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
