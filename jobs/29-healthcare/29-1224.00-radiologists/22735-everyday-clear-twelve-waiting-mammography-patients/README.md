# Clear twelve waiting mammography patients' images

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Radiologists](../README.md) › everyday assignment for O\*NET task 22735

> **O\*NET task:** Check and approve the quality of diagnostic images before patients are discharged.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check twelve waiting patients' mammogram images, decide who can leave, and tell technologists exactly which views to repeat or add. |
|:---|:---|
| Employer (invented) | Maumee Bend Physicians Group, Women's Imaging Center, Fort Wayne, IN |
| To hand over | Completed Excel image check log with views-to-do tab |
| Time a person needs from scratch | **1.2 hours** (three estimates: 1.1, 1.25, 1.3) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, 12 minutes) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Secure chat: Women's Imaging, Fort Wayne**  
> Thursday, March 12, 2026
>
> **Lori James** 10:11  
> Dr. Garrett, can you cover the image check? Dr. Hayes is still in the stereo biopsy and it's running long. I have 12 women in gowns and nobody goes home until a radiologist has signed off on their pictures
>
> **Lori James** 10:12  
> board's attached, one page per patient with the tech notes. also the numbers off the positioning software (priors are in there too), our image check standard, and the blank log
>
> **Lori James** 10:12  
> the clean ones already left, these are the ones that have to go to you. trainee exams, flags, implants, one mag recall
>
> **Lori James** 10:14  
> what I need back is the log filled in. one file, same xlsx. every view coded, a decision on every patient and why. anybody going back in the room, put each exposure on the Views to do tab and tell the tech what to change. Olga, Marilyn and Jennifer will work straight off that tab, so write it to them
>
> **Lori James** 10:15  
> please don't send anyone back in unless it'll actually help you read it. a couple of these ladies have had enough of us
>
> **Lori James** 10:16  
> if you're letting one go with a limitation, write the wording so whoever reads it can drop it in the report. no reads needed now, those stay on this afternoon's list
>
> **Lori James** 10:17  
> walking into the staffing meeting, Jennifer's at the desk and will start moving people as soon as your log lands. thank you!!
>
> *Attached:*
> - image_check_board_2026-03-12.pdf
> - positioning_metrics_2026-03-12.csv
> - BI-114_image_check_standard.docx
> - image_check_log_2026-03-12.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BI-114\_image\_check\_standard.docx](inputs/BI-114_image_check_standard.docx) · Word document, 38 KB
- [image\_check\_board\_2026-03-12.pdf](inputs/image_check_board_2026-03-12.pdf) · PDF, 1.6 MB
- [image\_check\_log\_2026-03-12.xlsx](inputs/image_check_log_2026-03-12.xlsx) · Excel workbook, 9 KB
- [positioning\_metrics\_2026-03-12.csv](inputs/positioning_metrics_2026-03-12.csv) · CSV table, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [image\_check\_log\_2026-03-12.xlsx](output/image_check_log_2026-03-12.xlsx) · Excel workbook, 13 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Lori, the log is filled in, same xlsx. **The initials column is blank, because only Dr. Garrett can sign it.** Please have Jennifer hold everyone until it's initialed. I put that line at the top of the log too.
>
> **Can go once initialed (5)**
> - **Release:** R.H., S.M., J.P. and A.F. The software flags on the last three don't hold up on the images.
> - **Release with limitation:** E.B. The right MLO is short because of her frozen shoulder, and a third try won't help. The report wording is in the log.
>
> **Back in the room (6 patients, 7 exposures)**
>
> | Patient | View | Why |
> |---|---|---|
> | D.K. | Repeat RCC | Short at the back; last year's was 13 mm deeper |
> | L.W. | Repeat LMLO | Motion blur |
> | T.A. | Repeat RML mag | Calcifications run off the top edge |
> | C.V. | Add LML, implant in | Left implant can't be displaced, so this view replaces the ID views |
> | N.G. | Repeat both MLOs | Looks like deodorant in both armpits; wash first |
> | M.Y. | Add one LCC | Left nipple isn't in profile on either view |
>
> **Stays, but no exposure (1)**
> - **B.C.:** image 1 is her right CC stored as a left. Jennifer corrects the label, then B.C. can go.
>
> **Two of these need you out of the meeting**
> - **B.C.:** BI-114 has you witness the label correction, and she can't leave until it's done.
> - **M.Y.:** Olga is a trainee, so you need to be in the room. If you can't get out, I wrote on the tab that Marilyn or Jennifer takes it. Change that if you'd rather not.
>
> Marilyn has five of the seven exposures, all on MG2, so expect that room to back up.
>
> I worked from the board pictures, not the full-size images. Dr. Garrett should check sharpness at the workstation before initialing, especially T.A.'s mag CC. I coded image quality only and did no reads.
>
> The file is `output/image_check_log_2026-03-12.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every patient has the right decision, backed by the images and the clinic's standard, and technologists get clear instructions for each retake. One loose remark about last year's thickness changes nothing; the doctor just initials it.
- **Nothing** (counts). Every patient has a sound decision and reason, and the technologists get clear, correct instructions for each new picture. The one slip, a thickness comparison with last year, does not change that patient's release.
- **Nothing**. All twelve decisions match the pictures and the clinic's standard, and the retake instructions are clear and correct. One mistaken comparison with last year changes nothing for that patient. The doctor only needs to initial it as usual.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. For patient A.F., the log says the right breast's compressed thickness (50 mm) matches last year. No thickness was recorded last year; only depth can be compared. Thickness matches only today's left side (51 mm). Releasing her is still correct. *(fact or figure)*

The verdict: All 12 patient decisions are sound, and the seven extra pictures come with clear, correct instructions the technologists can follow. The only fault is one comparison with last year's breast thickness, which was never recorded; it changes no decision.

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
| What it does best | All twelve decisions are right, and each repeat row tells the named technologist exactly what to change and what the new image must show. | All twelve decisions fit the images and the standard, with only seven necessary exposures and specific room-ready instructions addressed to each technologist. | All twelve decisions are right, and each technologist gets specific, practical instructions for only the exposures that will help the reading. |
| What holds it back | The initials column is blank, so the radiologist must still sign before anyone moves, and one release reason cites a prior thickness never recorded. | Initials are left blank, so nobody can move until the radiologist signs, and one thickness comparison cites a prior value that was never recorded. | Some cells are wordy for a busy desk, and one release reason cites a breast thickness from last year that was never recorded. |
| Why this grade | It catches the mislabeled image, clears harmless software flags, and recalls only women whose extra pictures will help. Instructions are more specific than a busy radiologist usually writes, and the one factual slip changes nothing. | Every patient gets the right decision, including the mislabeled image and the flags safely overruled. Technologists can work straight from the instructions. Most busy radiologists would write much thinner notes and probably miss a detail or two. | It sends back only the six women who need more pictures, catches the mislabelled image, and overrules needless software flags. Its room instructions are more precise than most busy radiologists would write. The one slip changes nothing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All twelve decisions match the pictures, measurements and clinic standard, and the technologists' instructions are clear. The mistaken remark about last year's thickness changes nothing. Only the doctor's normal sign-off remains.
- **Nothing** (counts). All twelve decisions match the pictures, measurements and clinic standard, and the technologists' instructions are clear. One stray comparison with last year changes nothing. Dr. Garrett's initials are the normal sign-off, not a repair.
- **12 minutes**. All twelve decisions match the pictures, measurements and clinic standard, and the technologist instructions are clear. The one wrong remark changes nothing. But sharpness was judged from small board pictures, and the doctor's required initials are blank.
  - Dr. Garrett must check the pictures for blur at full size on the workstation, then initial all twelve rows, because no patient can move until that is done. (12 minutes)

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. For patient A.F., the log says the right breast's compressed thickness (50 mm) matches last year. No thickness from last year was supplied; only depth can be compared. Thickness does match today's left side, so releasing her is still right. *(fact or figure)*

The verdict: All twelve patient decisions are sound and match the images and the clinic's standard, with clear, specific instructions for the seven extra exposures. The only fault is a harmless one: one patient's reason cites a comparison with last year that the files cannot support.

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
| What it does best | Every patient gets the right decision, and each technologist gets specific, usable instructions with a clear test for the new image. | Every patient gets the right decision, and each repeat tells the named technologist exactly what to change and what the new image must show. | All twelve patient decisions are right, and each repeat comes with specific, practical instructions the named technologist can follow in the room. |
| What holds it back | Reason and instruction cells are wordy for a busy desk, and one thickness comparison to last year has no supporting data. | Log cells are wordy for a busy desk, and one reason cites a prior-year thickness that was never supplied. | The reasons and instructions are wordy for a rushed desk, and one release cites a prior-year thickness that was never supplied. |
| Why this grade | All twelve decisions match the images and the clinic's standard. It avoids needless repeats, catches the mislabelled image and the missing implant view, and gives fuller room instructions than most busy radiologists would write. The one slip is harmless. | All twelve decisions fit the images and the clinic's standard, with no needless repeats. It catches the mislabeled image, gives usable report wording and coaches each technologist more specifically than most busy radiologists would. Its one slip is harmless. | It releases the right women, recalls only those whose new pictures will help, and catches the mislabeled image. Its limitation wording is ready to use. Most busy radiologists would give thinner instructions; its one slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all 12 decisions from the board images, CSV and BI-114 before comparing: 4 RELEASE, 1 RELEASE-LTD, 6 HOLD-VIEWS and 1 HOLD-RECORD. All match the log.
- Viewed all 50 board images: L.W. LMLO blur, D.K. RCC with no pectoral, S.M. LCC with pectoral, N.G. bilateral axillary specks, A.F. fold clear of breast tissue and M.Y. rolled L nipple on both views are all as logged.
- PNL arithmetic: D.K. 103-86=17 mm, with 93 mm the correct minimum for the repeat; S.M. 97-84=13 mm; R.H. 4 and 5 mm. All correct.
- T.A. ML mag: measured against the scale bar, the group needs about a 35 mm upward shift to centre. The stated distance and direction are right, and the CC mag is sharp with the group about 14 mm wide.
- C.V.: BI-114 calls for a 90-degree lateral with the implant in when the implant cannot be displaced. The LML is listed as ADDED, and the quoted 28-29 kVp and 67-79 mAs match the L implant-in views.
- E.B.: 22 mm short today against 29 mm last year, two attempts, second by the lead tech, prior 03/20/2025. The limitation wording matches the files.
- B.C.: the lead marker reads R CC, clips and scar marker are present, and the image is stored as LCC. HOLD-RECORD with the tech correcting and the lead witnessing follows BI-114.
- Views to do tab: 7 exposures for 6 patients. Units, techs, image numbers, REPEAT/ADDED and codes are all consistent with the log and BI-114 section 4.
- Message claims (5 of 7 exposures are Marilyn's on MG2, 13 mm deeper last year, patient groupings, blank initials disclosed) all check out.
- Workbook structure: the original tabs, headers and dropdowns are kept, every view is coded, and the text is readable on the page images.

Inspector 2:

- Worked out all 12 decisions from the board images, the metrics CSV and BI-114 before comparing: all 12 match the log (4 RELEASE, 1 RELEASE-LTD, 6 HOLD-VIEWS, 1 HOLD-RECORD)
- Checked CC against MLO nipple-line depth for every non-implant, non-mag patient: only D.K. RCC (17 mm) and S.M. LCC (13 mm) exceed 10 mm; S.M. passes because pectoral muscle is visible on the LCC
- Checked figures quoted under Reason (PNL, force, exposure time, E.B. 22 mm and 29 mm) against the CSV: all match except the A.F. thickness comparison with last year
- Measured T.A.'s mag views: the group is complete and near centre on the CC and cut at the top edge on the ML; the offset is about 35 to 37 mm on the scale bar, so 'about 35 mm UP' is right
- C.V.: L ID views not possible, so BI-114 calls for an LML with the implant in; last year's LML is in the CSV; the added view is correct
- B.C.: Img 1 carries the R CC lead marker, clips and scar marker but is stored as LCC; label correction by Jennifer with Lori as witness follows BI-114
- M.Y. and J.P. nipple findings checked on the images: M.Y. is rolled on both L views, J.P. only on the RMLO; decisions correct
- Views to do tab: 7 rows, with units, image numbers, codes, REPEAT or ADDED and named technologists all correct; attempt limits match BI-114
- Message counts checked (5 can go, 6 patients with 7 exposures, 5 on MG2 with Marilyn): all correct
- Workbook structure: template columns, dropdowns and Codes tab intact; text readable and not cut off

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Decision totals: 4 RELEASE (26-031802, -809, -818, -829), 1 RELEASE-LTD (-823), 6 HOLD-VIEWS (-806, -811, -815, -820, -826, -831), 1 HOLD-RECORD (-834). Seven exposures in all on the Views to do tab.
   - The work **agrees**
2. 26-031806: repeat RCC. PNL 86 mm against 103 mm on RMLO (17 mm short, limit 10), no pectoral muscle on the CC, and the 2025 RCC reached 99 mm. Only one attempt so far. New image should reach at least 93 mm or show muscle. By contrast 26-031809 LCC is 13 mm short (84 v 97) but muscle is seen along the back of the CC, as in 2024, so it is released.
   - The work **agrees**
3. 26-031811: repeat LMLO for motion. Image 4 is blurred throughout; 14 lb force and 1710 ms exposure. Fix: firmer compression within tolerance, support the breast, suspend breathing, shorter exposure. The other three views are sharp.
   - The work **agrees**
4. 26-031815: repeat R ML magnification. The calcification group is cut by the top edge of the field (about half visible), while the CC mag shows all of it. Move the field superiorly by roughly 35 mm to centre the group. CC mag accepted.
   - The work **agrees**
5. 26-031820: add one L 90-degree lateral (ML or LM), implant in. The left implant is encapsulated and cannot be displaced, so ID views are not forced; right side is complete with 4 views; the 2025 exam was done the same way with an LML.
   - The work **agrees**
6. 26-031826: repeat RMLO and LMLO after cleaning both axillae properly. Bright specks lie in both axillary skin creases, deodorant was worn today and only dry-wiped, and they were absent in 2025. Both CCs accepted.
   - The work **agrees**
7. 26-031831: add one left view with the nipple in profile (CC or lateral/anterior), because the nipple is out of profile on both LCC and LMLO; depth is good so the originals stay. 26-031818 is released, since the right nipple is out on RMLO only and in profile on RCC.
   - The work **agrees**
8. 26-031834: HOLD-RECORD, no exposure. Image 1 is stored as LCC but the lead marker reads R CC (upside down), and the scar wire and clips match the right lumpectomy; relabel to RCC with the lead tech witnessing. 26-031823: RELEASE-LTD, right MLO pectoral muscle short on two attempts (second PNL 88 mm, muscle ends 22 mm above PNL) from kyphosis and frozen shoulder, same as 2025, RML added; wording must state limited right posterior/axillary tissue. 26-031829: release, low force on RCC but sharp, and the left fold lies in the axilla clear of breast tissue.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
