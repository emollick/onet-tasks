# Build a hospice referral diagnosis reference workbook

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Records Specialists](../README.md) › everyday assignment for O\*NET task 22879

> **O\*NET task:** Consult classification manuals to locate information about disease processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Look up 42 diagnosis wordings in ICD-10-CM pages and give a referring clinic the right codes, order, book notes and better wording for hospice referrals. |
|:---|:---|
| Employer (invented) | Alapaha Hospice & Home Care, Valdosta, GA |
| To hand over | Excel workbook: diagnosis reference list with a front tab of wordings to stop using |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 12) |
| Left for a person after the AI | **10 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Adaeze Bishop, Coding Desk, Alapaha Hospice & Home Care <abishop@alapahahospice.example>  
> **From:** Andrea Barnes, Practice Manager, Troupville Internal Medicine & Geriatrics, Valdosta  
> **Date:** Tuesday, March 10, 2026  
> **Subject:** Hospice referral diagnosis list: need it by Thursday
>
> Adaeze,
>
> Your intake has sent back 11 of our 34 hospice referrals since New Year's, all over the diagnosis line. Our pick list is old and I want it fixed once. Raul Allen says you're the person.
>
> Attached is our list, 42 items, with the codes loaded now and the 11 returns. Raul also sent me his intake notice and your desk's code book pages, so we're all on the same edition.
>
> Please look up every item and send me one Excel workbook I can also print for the exam rooms. For each item, in our numbering:
>
> - the correct code or codes with the book's title, in the order they have to go, one code per cell, since Tiffany loads from it
> - keep or change, against what we have now
> - whether it can go on the terminal diagnosis line
> - what the book counts as the same disease, and what it says is a different one and codes elsewhere
> - what must go ahead of it or along with it
> - what the provider should write to get a better code, in words a doctor would use
> - the extract page, because Dr. Ellis will check
>
> Code the wording as it stands. If a better code needs more from the provider, that goes in the "what to write" column. If a wording could mean two things, say so and give both.
>
> Put the wordings that can't go on the terminal line unless the provider names some other disease on their own tab at the front, with what to write instead. That's the page I'm taping up.
>
> Keep it short enough to read standing up. Providers meet Friday at noon, so I need it by end of day Thursday.
>
> Thanks,
>
> Andrea Barnes  
> 229-555-0142
>
> Attachments:  
> Troupville_HR-02_diagnosis_list.xlsx  
> Alapaha_intake_notice_IN-14.docx  
> ICD-10-CM_FY2026_extract_Alapaha.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Alapaha\_intake\_notice\_IN-14.docx](inputs/Alapaha_intake_notice_IN-14.docx) · Word document, 37 KB
- [ICD-10-CM\_FY2026\_extract\_Alapaha.pdf](inputs/ICD-10-CM_FY2026_extract_Alapaha.pdf) · PDF, 45 KB
- [Troupville\_HR-02\_diagnosis\_list.xlsx](inputs/Troupville_HR-02_diagnosis_list.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Troupville\_HR-02\_corrected\_codes\_FY2026.xlsx](output/Troupville_HR-02_corrected_codes_FY2026.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Andrea,
>
> The workbook is ready: all 42 items in your numbering, looked up in the FY 2026 extract. 26 need a code change and 16 stay as they are. New codes alone won't stop the returns: 6 of your 11 came from wordings the doctors have to change.
>
> **The three tabs**
> 1. **Not on line 1** is your page to tape up (one page). It lists vascular dementia, senile dementia, cachexia, failure to thrive, debility, and old age/frailty, with what to write instead. Their codes are right for the words, but they can only go on lines 2 to 4.
> 2. **Codes to load** is for Tiffany and Dr. Ellis (4 pages). It has old and new codes, book titles, keep or change, terminal line yes or no, and extract pages.
> 3. **What to write** is for the exam rooms (6 pages). It has the wording for a better code, what goes ahead or along, and what the book counts as the same or a different disease.
>
> **Before Tiffany loads**
> - **Item 34, "Metastatic lung ca," means two things.** It could be cancer that started in the lung or cancer that spread to it. I coded both, as 34A and 34B. Please replace it with two picks.
> - **Items 18 and 21 need three codes.** Your export shows only two code slots.
> - **The six "NO" items must not load on line 1.**
>
> **How I read the unclear ones**
> - **Item 8, "Parkinson's with dementia":** Parkinson's disease. Lewy body dementia, or dementia with parkinsonism, is G31.83 with F02.80.
> - **Item 22, "COPD / emphysema":** COPD with emphysema, J43.9. COPD alone is J44.9.
> - **Item 11, right hemiplegia:** right side dominant, which is the book's default. A left-handed patient is I69.353.
> - **Item 12, dysphagia after stroke:** R13.10 stays on line 2 only until the provider names the swallowing phase.
> - **Item 37, brain mets, unknown primary:** the brain goes first because care is for the metastasis. The usual order is primary first, so Dr. Ellis may ask; the rule is on extract page 2.
>
> **For Friday's meeting**
> - **Hypertension changes the first code.** For heart failure (14, 16, 17) and ESRD (26), a hypertension code goes ahead. For ESRD, so does a diabetes code. Providers should write yes or no for each.
> - **The examples show wording only.** The physician decides the terminal diagnosis, and the chart has to support it.
>
> These codes are from the October 2025 edition. Have the list rechecked when the new one takes effect October 1, 2026, and ask us about any mid-year update before then.
>
> Questions on any code: Coding Desk, 229-555-0171.
>
> Files are in output/:
> - Troupville_HR-02_corrected_codes_FY2026.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every item has the right codes in the right order, the taping-up page is clear, and double meanings are flagged. One page reference stops a page short, but the entry plainly runs on to the next page.
- **Nothing** (counts). All 42 items are answered. The codes, their order and the first-line rulings agree with the supplied book pages and intake notice. One page reference stops a page short, but the reader just turns the page.
- **Nothing**. All 42 items carry the right codes in the right order, and the tape-up page is clear and correct. One page reference stops a page short, but the reader would simply turn the page.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. For hepatic encephalopathy (item 32), the page reference stops at page 12. The alternative names and the instruction to code the liver disease too are printed at the top of page 13, which should also be listed. The code itself is right. *(missing)*

The verdict: All 42 items carry the right codes in the right order, and the front page correctly names the six wordings that cannot stand as the terminal diagnosis. The only fault found is one incomplete page reference, for hepatic encephalopathy, which does no harm.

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
| What it does best | All 42 items carry correct, properly ordered codes, one per cell, with a clear front page of the six wordings that get referrals returned. | All 42 items carry correct, properly ordered codes, with a one-page front sheet telling doctors exactly what to write instead. | Every one of the 42 wordings gets correct, properly ordered codes, and the six unusable ones sit on a clear one-page sheet for taping up. |
| What holds it back | The "What to write" tab is dense small print over several pages, hard to read standing up, and one page reference is incomplete. | The full reference runs to about ten dense, small-print pages, which is hard to read standing up in an exam room. | The detailed tabs print as ten dense, small-type pages, which is a lot to read standing in an exam room. |
| Why this grade | Every code checked out, including tricky pairings and the two-meaning cancer item. The tape-up page is usable as is and the load sheet is clean. Most experienced coders would slip somewhere across 42 items. | Every code checks out, in the right order, with clear keep-or-change reasons and a usable front page to tape up. The only confirmed slip is one missing page reference. Most experienced coders would make several small errors across 42 items. | The codes I checked match the code book, the traps (linked conditions, outdated codes, double meanings) are handled, and the front page is ready to post. The only confirmed slip is one missing page number. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All 42 items are answered with codes that match the supplied code book pages, and the tape-up page is right. The kidney and heart failure gap is covered in neighbouring rows; the missing page numbers are trivial.
- **Nothing** (the middle answer). All 42 wordings have sound codes in the right order, and the tape-up page is ready. The gaps are a few page references and one rare kidney-heart combination, which the neighbouring row already covers.
- **Nothing**. All 42 items have correct, loadable codes in the right order, and the front page is ready to tape up. The kidney-with-heart-failure rule appears on the neighbouring row, and the missing page references are easily found.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. In items 26 and 28, limit I12.0 to patients without heart failure, add I13.2 plus the heart failure code for those with it, and check page references and print fit.
- **10 minutes** (counts). In items 26 and 28 of "What to write", add that high blood pressure plus heart failure needs I13.2 and a heart failure code, not I12.0; update page references and check printing.
- **10 minutes**. In the "along with it" notes for items 26 and 28, add that high blood pressure plus heart failure needs I13.2 and a heart failure code, not I12.0; recheck the printed page.

### Confirmed mistakes

Mistakes that matter:

1. For end-stage kidney disease (items 26 and 28), the sheet asks about heart failure but says high blood pressure always adds code I12.0. When the patient has heart failure too, the book requires I13.2 plus a heart failure code. Only item 27 mentions this. *(reasoning or advice)*

Slips that would do no harm:

1. The end-stage kidney disease row (item 26) says I12.0 goes first when there is high blood pressure, but none of its listed extract pages shows that code. It is on pages 4 and 10. *(missing)*
2. The hepatic encephalopathy row (item 32) sends the checking doctor to page 12 only. The matching terms and the note to code the liver disease as well are at the top of page 13, which should be listed. *(missing)*

The verdict: All 42 wordings get the right codes in the right order, and the tape-up page names the right six. The main fault is kidney-failure advice that gives the wrong code when high blood pressure and heart failure are both present; two page references are incomplete.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | about the same |
| What it does best | All 42 items get sound codes in the right order, with a clear one-page front sheet telling doctors what to write instead. | All 42 wordings carry the right codes in the right order, one per cell, with a clean one-page sheet to tape up. | All 42 wordings get correct, properly ordered codes with book titles, and the one-page front sheet tells doctors plainly what to write instead. |
| What holds it back | Two kidney failure rows give the wrong hypertension code when the patient also has heart failure; only the neighbouring row gives the right one. | Two kidney failure rows ask about heart failure but give the wrong lead code when high blood pressure and heart failure are both present. | The kidney failure rows give the wrong hypertension code to add when the patient also has heart failure; only item 27 points to I13.2. |
| Why this grade | The codes are right as the wordings stand, every requested column is there, and the page to tape up works. The kidney failure gap affects only some patients, and most coders would leave more errors across 42 items. | Every listed code checks out, all requested columns are there, and unclear wordings are explained. One side note on kidney failure is incomplete and two page references fall short, but most professionals would leave more errors. | The loaded codes check out against the code book, unclear wordings are flagged, and the tape-up page works. One add-on instruction for kidney failure is incomplete and the exam-room pages are dense, but most professionals would deliver less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Looked up all 42 wordings in the FY 2026 extract (Index, then Tabular, then notes) and compared: all codes and their order are supported, including both readings of item 34.
- Checked the book titles on 'Codes to load' against the Tabular List: they match.
- Compared the old codes and wordings with the Troupville list: all copied correctly; item 34 is split into 34A and 34B on purpose.
- Compared codes and terminal-line answers between 'Codes to load' and 'What to write' by script: no differences in 43 rows.
- Counted keep and change: 16 keep, 26 change, as the message says. 6 of the 11 returns came from the six NO wordings, as claimed.
- Tested terminal-line answers against intake notice IN-14: items 3, 6, 39, 40, 41 and 42 are correctly NO; the conditions on items 13, 14, 16, 17 and 26 are right.
- Checked the same-disease, different-disease and goes-with notes against the Includes, Excludes, Code first and Use additional notes: supported.
- Checked cited extract pages against the PDF: good except item 32, which leaves out page 13.
- Rendered the workbook: 11 pages (1, 4 and 6 per tab), headers repeat, no text cut off.

Inspector 2:

- Looked up all 42 items independently in the FY 2026 extract and compared codes, order and book titles: all the loaded codes agree with the extract, including 34A and 34B
- Compared the 'code now' columns and wordings with the HR-02 export: they match
- Counted KEEP and CHANGE: 16 and 26, as the message says; 6 of the 11 returns trace to the NO items, as stated
- Checked the terminal line answers against intake notice IN-14: the six NO items and the conditional YES answers are right
- Checked the front-tab examples and their line 1 and line 2 codes: valid and in the right order
- Searched the extract for every code cited in 'What to write' and compared the pages listed: one code not on any listed page (item 26, I12.0)
- Checked notes that run over a page break: item 32's notes continue on page 13, which is not listed
- Looked at all 11 printed pages: 1, 4 and 6 pages as claimed, headers repeat, no text cut off

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Wordings that cannot go on the terminal line unless another disease is named (front tab): items 3 vascular dementia (F01.50, code first), 6 senile dementia (F03.90, intake rule 4), 39 cachexia (R64; E88.A after the cause once a cause is named), 40 failure to thrive (R62.7), 41 debility (R53.81), 42 old age/frailty (R54). Vascular dementia needs the cerebrovascular cause or its sequela code ahead of it.
   - The work **agrees**
2. Etiology/manifestation pairs, in order: 1 Alzheimer's dementia G30.9 + F02.80; 2 early onset with agitation G30.0 + F02.811; 4 Lewy body G31.83 + F02.80; 5 FTD G31.09 + F02.80; 8 Parkinson's with dementia G20.A1 + F02.80 ('dementia with parkinsonism' is different: G31.83). Severity is unspecified because the wording does not give it; mild, moderate or severe moves the F02 code to F02.A-, F02.B- or F02.C-.
   - The work **agrees**
3. Stroke: 11 old CVA with right hemiplegia I69.351 (right side defaults to dominant; I63.9 is acute only); 12 dysphagia after CVA I69.391 + R13.10; 13 current ICH I61.9, keep.
   - The work **agrees**
4. Hypertension, heart and kidney combinations: 15 CHF with HTN I11.0 + I50.9; 18 HTN, CHF, CKD 4 I13.0 + I50.9 + N18.4; 27 ESRD with HTN I12.0 + N18.6; 28 ESRD from type 2 DM E11.22 + N18.6 (add Z99.2 if on dialysis, Z79.4 if on insulin). Items 14 CHF I50.9 and 26 ESRD N18.6 are usable alone only if there is no hypertension (or, for ESRD, diabetes).
   - The work **agrees**
5. Other code changes: 7 Parkinson's G20.A1 (G20 is not a valid code); 9 ALS G12.21; 16 chronic systolic CHF I50.22; 17 end-stage heart failure I50.84 plus type if known; 21 COPD exacerbation with pneumonia J44.0 + J44.1 + J18.9 (J44.0 and J44.1 in either order); 22 COPD/emphysema J43.9 by the Index (J44.9 if chronic bronchitis is documented); 24 IPF J84.112; 25 J96.11 + Z99.81; 29 renal failure N19 (586 is ICD-9); 30 K70.31; 32 hepatic encephalopathy K76.82 plus the underlying liver disease (code also, order not fixed).
   - The work **agrees**
6. Cancer: 34 'metastatic lung ca' has two meanings: lung primary that has spread, C34.90 + C79.9 (or the named secondary site), or spread to lung from elsewhere, primary site (C80.1 if unknown) with C78.00. 35 C50.919 + C79.51; 36 C18.9 + C78.7 (153.9 is ICD-9); 37 C79.31 + C80.1.
   - The work **agrees**
7. Loaded code is already right for the wording as it stands, 16 items: 3, 6, 10, 13, 14, 19, 20, 23, 26, 31, 33, 38, 39, 40, 41, 42. Six of those (3, 6, 39-42) still cannot stand on the terminal line. The other 26 change (item 34 depends on the meaning; C34.90 alone is incomplete).
   - The work **agrees**
8. Invalid codes loaded now: 331.19, 586 and 153.9 are ICD-9 codes (items 5, 29, 36); G20 lacks required characters (items 7, 8).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
