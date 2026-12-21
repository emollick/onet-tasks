# Prepare Thursday's orthopaedic clinic x-ray list

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Radiologic Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22809

> **O\*NET task:** Determine patients' x-ray needs by reading requests or instructions from physicians.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read 45 patients' doctor plans and referrals for one clinic day and work out which x-rays each needs, with side, views, exam codes and questions to settle. |
|:---|:---|
| Employer (invented) | Camellia Orthopaedic Medical Group, Sacramento, CA |
| To hand over | Excel workbook: x-ray list, no-films list and ask-first list |
| Time a person needs from scratch | **3.5 hours** (three estimates: 3, 3.5, 4) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Teresa Cole, Imaging Supervisor <tcole@camelliaortho.com>  
> **To:** Vikram Greene, R.T.(R) <vgreene@camelliaortho.com>  
> **Date:** Wednesday, August 19, 2026, 7:40 AM  
> **Subject:** X-ray list for Thursday, Arden
>
> Vikram,
>
> I need the x-ray list for tomorrow's clinic at Arden. 45 patients: Guzman, Kowalski and Morgan.
>
> Go through every patient. Read the last plan or the referral, check what's already in PACS, and work out what we're shooting before they go in the room. Where the doctor didn't spell it out, use the standing orders.
>
> Fill in the blank list, all three tabs:
>
> - X-ray list: side, views, weight-bearing or not, exam code, and what has to come off or stay on. Time order, all three doctors together.
> - No films: everyone else, with a short reason.
> - Ask first: anything the doctor or the front desk has to settle before we shoot. Write the question so they can answer it in one line.
>
> Every patient should be on the X-ray list or on No films.
>
> Attached:
> - Clinic schedule
> - Last plans and referrals (Judith's chart pull)
> - Standing x-ray orders
> - PACS history
> - Exam codes
> - Blank list
>
> Send it back as one Excel file, XRay_List_2026-08-20.xlsx, by 3:00 today. It gets printed and posted in both rooms, and Judith gets a copy so the cast room knows who's coming. Keep it readable from the console.
>
> Teresa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Clinic\_Schedule\_2026-08-20\_Arden.xlsx](inputs/Clinic_Schedule_2026-08-20_Arden.xlsx) · Excel workbook, 8 KB
- [Exam\_Codes.csv](inputs/Exam_Codes.csv) · CSV table, 1 KB
- [Last\_Plans\_and\_Referrals\_0820.pdf](inputs/Last_Plans_and_Referrals_0820.pdf) · PDF, 16 KB
- [PACS\_History\_Arden\_0820.csv](inputs/PACS_History_Arden_0820.csv) · CSV table, 7 KB
- [Standing\_XRay\_Orders\_Rev\_2026-01.docx](inputs/Standing_XRay_Orders_Rev_2026-01.docx) · Word document, 38 KB
- [XRay\_List\_BLANK.xlsx](inputs/XRay_List_BLANK.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [XRay\_List\_2026-08-20.xlsx](output/XRay_List_2026-08-20.xlsx) · Excel workbook, 14 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Teresa,
>
> Thursday's list is done in the blank you sent. All 45 patients are placed: 35 on X-ray list (42 exams) and 10 on No films. It prints on four landscape pages, with HOLD rows shaded.
>
> **Three answers needed before we shoot (Ask first tab)**
> - **E.S., 08:00, Dr. Morgan:** The referral asks for C-spine films, and our standing orders don't cover them. His shoulder films can go ahead. He's in the first slot, so please get this answered today if you can.
> - **K.E., 09:20, Dr. Kowalski:** She called 8/17 to say she is 22 weeks pregnant. The plan calls for right foot films, so she is on hold.
> - **I.H., 14:00, front desk:** The schedule says left knee and the referral says right. I left the side open. They should also check which knee the HMO auth covers.
>
> **For you, not on the posted list:** K.E. also had foot films here on 7/30. Going by her dates, she was about 19 weeks then. You may want to pull her pregnancy form from that visit.
>
> **Calls you may get asked about**
> - **Z.L., no films:** The same two clavicle views were done at Roseville on 8/18, within the 7-day rule, even though his plan says XR.
> - **R.T., F.L. and C.N., missing views only:** Their outside films from the last 90 days cover the rest.
> - **N.A., long leg only:** Her 6/11 knee films are still in date for pre-op.
> - **A.N., full hip set listed with CHECK DISC:** The front desk needs to load the Reno disc at check-in before we shoot.
> - **J.W., weight-bearing:** He has a foot ulcer, but he is walking and nothing in the chart says NWB. The MA takes the dressing off first.
>
> **For Judith**
> - **N.K., 08:20:** Goes to the cast room before films, then back for a short arm cast if the fracture has held.
> - **Y.S., 09:00:** Splint off and sutures out before films, boot on after.
> - **A.V., 13:40:** Her cast stays on.
>
> "Prepared by" is blank on all three tabs, so it needs a name before it's posted.
>
> The file is output/XRay_List_2026-08-20.xlsx.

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

- **Nothing**. All 45 patients are placed, and the views, sides, codes and warnings match the doctors' plans and standing orders. The blank "Prepared by" line changes nothing about how the list is used.
- **Nothing** (counts). All 45 patients are placed correctly, and sides, views, codes and warnings match the doctors' plans and standing orders. The three real questions are flagged. The blank "Prepared by" line changes nothing for anyone using it.
- **Nothing**. All 45 patients are accounted for, and the sides, views, codes and precautions match the doctors' plans and standing orders. The blank "Prepared by" line changes nothing anyone does and can be signed on the printout.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Prepared by" line at the top of all three tabs is left blank, though the date and office are filled in. It should carry Vikram Greene's name before the list is posted. *(missing)*

The verdict: All 45 patients are placed correctly, with the right side, views, weight-bearing and codes, and the three open questions are clear and quick to answer. The only slip is that the preparer's name is left blank on each tab.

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
| What it does best | It gets every patient's side, views, weight-bearing and code right, including the tricky cases where outside films count only in part. | Every one of the 45 patients is placed correctly, with the right side, views, weight-bearing and code, including the easily missed prior-film exceptions. | Every one of the 45 patients is placed correctly, with the right views, side, weight-bearing and codes, including the tricky prior-film cases. |
| What holds it back | The "Prepared by" line is blank on all three tabs, and the printed X-ray list is dense with small type. | The "Prepared by" line is blank on all three tabs, and the printed text is fairly small for posting in the rooms. | The "Prepared by" line is blank on all three tabs, so the posted list does not say who made it. |
| Why this grade | All 45 patients are placed correctly, with the right films and clear warnings on pregnancy, splints and wrong-side risk. Most technologists would miss at least one of these traps. Only a blank name line needs filling. | I checked the list against the charts, standing orders and film history and found no wrong exam. It catches the pregnancy, wrong-knee and neck-film questions, and can be posted once a name is added. Most technologists would miss something. | I checked the patients against charts, standing orders and past films and found no wrong exam. The three real questions are flagged for one-line answers. Most technologists would miss at least one trap; only a name is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 45 patients are placed correctly, and the views, sides, codes and precautions match the doctors' plans and standing orders. The three real questions are held and clearly worded. Only a name on the "Prepared by" line remains.
- **Nothing** (counts). All 45 patients are placed correctly. Sides, views, codes and safety notes match the doctors' plans, standing orders and past films. The three real questions are flagged and easy to answer. It only needs a name written on it when posted.
- **Nothing**. All 45 patients are placed correctly, with the right side, views, codes and precautions. The three real questions are flagged for the right people. It prints cleanly; only a name needs writing in the blank.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The list places all 45 patients correctly, with the right side, views, weight-bearing status and codes for each. It holds the three cases that need an answer first and prints clearly. Checking it against the charts, prior films and standing orders turned up no mistakes.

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
| What it does best | All 45 patients are placed correctly, with the right views, side, weight-bearing and codes, including the tricky cases where recent outside films count. | Every one of the 45 patients is placed correctly, with the right views, side, codes and removal instructions, including the tricky partial-film cases. | Every one of the 45 patients is placed correctly, with the right side, views, weight-bearing and code under the standing orders. |
| What holds it back | The posted pages are dense with small print, and "Prepared by" is left blank for someone to fill in. | "Prepared by" is left blank on all three tabs, and the dense list prints in fairly small type for a posted sheet. | "Prepared by" is left blank on all three tabs, and the printed list is dense with small type for a posted sheet. |
| Why this grade | I checked the list against charts, standing orders and film history and found no errors. It caught the pregnancy, the wrong-knee conflict and the uncovered neck films. Most technologists would slip on at least one patient. | I checked the list against the charts, standing orders and film history and found no errors. It catches the pregnancy, wrong-side and unordered-neck-film problems, asks one-line questions, and can be posted once a name is added. | I checked it against the charts, imaging history and standing orders and found no errors. It catches the pregnancy, the wrong-knee conflict and recent outside films, where a busy technologist would likely miss one or two. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out films for all 45 patients from the schedule, last plans/referrals, standing orders and PACS before comparing: every placement, side, view set and WB/NWB entry matches.
- Scripted check against the schedule: all 45 MRNs are present, none is on both X-ray list and No films, and time, provider, initials, age and sex match on every row. Rows are in time order.
- Exam codes and CPTs against Exam\_Codes.csv: every code and CPT matches, and view counts fall within each code's range.
- PREG Q: present for every female aged 12 to 55 having films (T.M., Y.S., K.E., L.G., A.R., A.V., O.F.) and on no one else.
- Look-back rules (90 days, 7 days, 6 and 12 months): correct for R.T., F.L., C.N., R.D., A.R., Z.L., E.P., N.A., H.O., C.V. and H.M. The 5/22/2026 disc cut-off for A.N. is exactly 90 days.
- Plan overrides: correct for I.C. (sling on, Velpeau), P.W. (in splint), A.V. (in cast), W.K. (added femur), and the NWB plans for G.R., Y.S., K.E. and B.A.
- Ask first: the E.S. C-spine, K.E. pregnancy and I.H. side conflict are all caught, worded for a one-line answer, and carried as HOLD on the X-ray list.
- Message claims: 35 patients, 42 exams, 10 no films, four landscape pages and K.E. about 19 weeks on 7/30 all check out.
- Page images: all four pages are legible, with no cut-off or overlapping text. Header rows repeat and HOLD rows are shaded.

Inspector 2:

- Worked out films for all 45 patients from the plans and referrals, standing orders and PACS before opening the list: every side, view set and film/no-film decision matched
- Placement: 45 of 45 patients placed, 35 on X-ray list (42 rows) and 10 on No films, none on both or missing
- Script check of time, provider, MRN, initials, sex and age against the schedule: no mismatches, and rows are in time order
- Exam code, CPT and view count against Exam\_Codes.csv min/max: all agree
- PREG Q rule (females 12 to 55 having films): on every row that needs it, and on no others
- 90-day rule for R.T., F.L., C.N., R.D., A.R. and A.N.: correct views kept or dropped, and the 5/22/2026 disc cutoff is right
- 12-month, 6-month and 7-day limits for E.P., C.V., H.M., N.A., H.O. and Z.L.: applied correctly
- WB/NWB and stays-on/comes-off instructions against the plans (G.R., Y.S., B.A., A.V., I.C., P.W., N.K.): correct
- Ask first: E.S. C-spine, K.E. pregnancy and I.H. side conflict are all there, answerable in one line, and marked HOLD on the list
- Message claims (35 patients, 42 exams, 10 no films, four landscape pages, about 19 weeks pregnant on 7/30): all true
- Page images and a fresh PDF conversion: 4 pages, header row repeats, no clipped or overlapping text, HOLD rows shaded

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 35 of 45 patients go on the X-ray list (Guzman 13, Kowalski 11, Morgan 11), making 41 exam rows with right and left on separate rows, counting the two on hold. If every listed view is shot, that is 121 views.
   - The work **differs, and the work is right**: Same 35 patients and 121 views; the 42nd row is the C-spine hold, which the form's instructions call for.
2. 10 patients need no films: 415530 (gel injection, WB set 5/14/26), 409906 (2 wk TKA), 419250 (MRI results, films 7/23), 416602 (Achilles repair), 398450 (ankle arthritis, WB set 2/12/26), 418307 (gastroc/fascia release), 420436 (carpal tunnel), 415877 (cuff repair), 412740 (trigger finger), 417093 (clavicle views already done at Roseville 8/18).
   - The work **agrees**
3. Prior films cut the set for three new patients: 418862 R knee needs WB AP, Rosenberg and Merchant only (3 views, KNE3/73562); 420519 L needs only the WB ankle 3 views plus Saltzman (4 views, ANK3/73610), since the 6/23 WB foot set counts; 420709 L shoulder needs Grashey, axillary and Zanca (3 views, SHO2/73030), since the ED scapular Y counts.
   - The work **agrees**
4. Prior films do not count for four others: 420611 R ankle, full WB 3 views (urgent care films were NWB); 420645 R wrist, full 4 views with scaphoid view (always a new set); 411094 R hip, AP pelvis and cross-table lateral with 25 mm ball (March films had no ball); 388127 both knees, 4 views each (last set 6/17/25, over 12 months).
   - The work **agrees**
5. Written plans that override or go past the standing order: 406681 L hip 3 views plus L femur AP/lateral at 3 months (HIP3 + FEM2); 419166 R shoulder Grashey, Y, Velpeau with sling on, no axillary; 418540 R ring finger PA/lateral in splint; 419377 R ankle 3 views in cast; NWB films for 417765 L ankle, 414218 R foot, 418119 L heel and 419083 R foot.
   - The work **agrees**
6. Standing orders that take some reading: 413349 long leg only (LLA/77073, knee set 6/11 still good); 385264 R total ankle 5 views with max dorsiflexion and plantarflexion laterals; 392876 two exams, L knee 3 views and R hip AP pelvis/frog; 420371 L hip 3 views with Dunn (age 44); 420681 both elbows 3 views each (age 12); 420733 L THA 3 views, no frog-leg, CHECK DISC.
   - The work **agrees**
7. Ask first has three patients: 420790 (schedule says L knee, referral says R knee), 419083 (22 weeks pregnant, R foot 3V NWB planned, hold for Dr. Kowalski), 420417 (referral asks for C-spine films, not on the standing orders; R shoulder 3 views can go ahead).
   - The work **agrees**
8. PREG Q goes on six patients, women 12 to 55 having films and not known to be pregnant: 420588, 420402, 414218, 419377 (age 13), 420645, 420627.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
