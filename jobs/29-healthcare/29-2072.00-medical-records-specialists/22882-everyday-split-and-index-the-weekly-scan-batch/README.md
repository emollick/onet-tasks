# Split and index the weekly scan batch

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Records Specialists](../README.md) › everyday assignment for O\*NET task 22882

> **O\*NET task:** Maintain or operate a variety of health record indexes or storage and retrieval systems to collect, classify, store, or analyze information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Split a 64-page scan of mixed faxes and paper into separate documents, match each to the right patient, and build the index file that loads them to charts. |
|:---|:---|
| Employer (invented) | Knik Arm Sleep & Lung Clinic, Anchorage, AK |
| To hand over | CSV index file and zip of split PDFs |
| Time a person needs from scratch | **4.5 hours** (three estimates: 4.5, 4.5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Betty Hicks, Clinic Manager <bhicks@knikarmsleeplung.com>  
> **To:** Abigail Payne, Medical Records <apayne@knikarmsleeplung.com>  
> **Date:** Monday, February 9, 2026, 9:07 AM  
> **Subject:** last week's scan batch, need it loaded tonight
>
> Abigail,
>
> Between meetings so this is quick. Last week's faxes, mail and walk-in paper got scanned this morning as one big file, 64 pages, Feb 2 through Feb 6. Nobody has split or indexed any of it. Dr. Sanders and Dr. Lynch are both asking where results are, so I want it in the charts tonight. The loader runs at 6.
>
> Please split it, match everything to patients and build the index, per MR-07. What I need back:
>
> - BATCH_20260209-A_index.csv
> - BATCH_20260209-A.zip, with the split PDFs in it
>
> Attached:
>
> - BATCH_20260209-A.pdf, the scan
> - MR-07_Indexing_Guide.docx, current revision
> - Patient_Index_20260209.xlsx, run this morning
> - Open_Orders_20260209.xlsx, also this morning. Please get the order numbers on there. Silvia is still chasing results that I bet are sitting in this pile.
> - BATCH_20260202-A_index.csv, the week before. It loaded clean, so copy that layout.
>
> If something can't go to a chart, put it on hold the way the guide says and I'll see it in the index. No need to write it up separately.
>
> Send me both files by 4:30 so I have time to look before it loads. I'm in the budget meeting until noon and then with the landlord.
>
> Thanks,  
> Betty

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BATCH\_20260202-A\_index.csv](inputs/BATCH_20260202-A_index.csv) · CSV table, 4 KB
- [BATCH\_20260209-A.pdf](inputs/BATCH_20260209-A.pdf) · PDF, 1.5 MB
- [MR-07\_Indexing\_Guide.docx](inputs/MR-07_Indexing_Guide.docx) · Word document, 40 KB
- [Open\_Orders\_20260209.xlsx](inputs/Open_Orders_20260209.xlsx) · Excel workbook, 10 KB
- [Patient\_Index\_20260209.xlsx](inputs/Patient_Index_20260209.xlsx) · Excel workbook, 51 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BATCH\_20260209-A.zip](output/BATCH_20260209-A.zip) · ZIP archive, 1.1 MB
- [BATCH\_20260209-A\_index.csv](output/BATCH_20260209-A_index.csv) · CSV table, 7 KB

Covering note. The graders had it too.

> Betty,
>
> The index and the zip are ready for the 6:00 load. All 64 pages are accounted for in 38 rows: 28 to file, 3 on hold and 7 not filed. The zip holds 31 PDFs. I checked each one against the scan and the index, and they all match.
>
> **Please don't let these wait for the load**
> - **SEQ 2, Lucas chest CT, for Dr. Lynch:** The imaging center marked it "significant finding, review promptly." It came in on 2/2 and they sent it again on 2/5. He should see it today.
> - **SEQ 31 and 32, Harold Ivanoff, on hold:** This is an urgent referral from Unalakleet asking for a visit within 2 weeks. He isn't in the patient index, so he needs to be registered before it can be filed.
> - **SEQ 12, Ostrander titration denial:** The peer-to-peer window is 14 days. Counting from the 1/30 letter, it closes Friday 2/13.
> - **SEQ 17 and 25, forms for a provider to complete:** Boyle's FMLA form is due 2/20 (Silvia). Merrifield's FAA certificate ends 2/28 (Dr. Lynch).
>
> **Order numbers**
> - Ten documents matched open orders: eight results and two insurance decisions.
> - Silvia's two are the Evan split-night study (SEQ 22) and the Sweeney oximetry (SEQ 30). Both go to her because she ordered them, although the index lists a different clinic provider.
> - The Petroff AFB culture (SEQ 18) is preliminary. The final is due about 2/24, so that order shouldn't be closed yet.
>
> **Worth a look in your review**
> - **SEQ 30, Sweeney:** The report shows DOB 12/10/1947 and our index has 10/12/1947. Name, address and phone all match, so I filed it. Arctic Home Respiratory should correct their record.
> - **SEQ 9 and 37:** These are two different patients named Walter J. Collins. I matched each by date of birth.
> - **SEQ 27, Quigley, on hold:** This therapy plan was meant for Knik Arm Spine & Joint. It is routed to Privacy with the sender's cover sheet.
> - **SEQ 32, Ivanoff's clinic note:** I left it routine because only the referral form was marked urgent. Change it to U if you want the pair to match.
>
> Abigail
>
> Files are in output/:
> - BATCH_20260209-A_index.csv
> - BATCH_20260209-A.zip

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

- **Nothing**. All 64 pages are accounted for and matched to the right patients, dates, orders and reviewers. Documents that cannot be filed are on hold as the guide requires, and every file name matches, so it can load tonight.
- **Nothing** (counts). All 64 pages are accounted for, each document is matched to the right patient, order and provider, misdirected or unregistered papers are on hold, and every file named in the index is in the zip.
- **Nothing**. All 64 scanned pages are accounted for and matched to the right patients, with correct dates, order numbers and routing. Every file named in the index is in the zip, so it can load tonight.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 64 scanned pages are accounted for, matched to the right patients, linked to the right orders and sent to the right people. The split files match the index exactly, and no mistakes were found, so the batch is ready to load.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | All 64 pages are accounted for, and every document is matched to the right patient, date, order number and provider, including the tricky ones. | Every one of the 64 pages is accounted for, matched to the right patient, and tied to the right open order. | Every one of the 64 pages is accounted for, and the tricky patient matches, order numbers and routings all follow the clinic's guide. |
| What holds it back | nothing | The clinic note sent with the urgent Ivanoff referral is marked routine, which a cautious clerk might have marked urgent. | The clinic note sent with the urgent referral is marked routine, which is defensible but could have been flagged to match. |
| Why this grade | It can be loaded tonight as it stands. It handles the two Walter Collinses, a merged record number, shuffled pages, a duplicate CT and a misdirected fax correctly; most experienced clerks would slip on at least one. | It handles every trap correctly: two patients named Walter Collins, a merged record number, a swapped birth date, out-of-order pages, a duplicate and a misdirected fax. The files match the index and can load tonight. | It could load tonight as is. Two patients with the same name, a changed surname, a merged record, a wrong birth date, misordered pages and a misdirected fax were all handled correctly. Most people would miss at least one. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 64 scanned pages are accounted for, each document is matched to the right patient, order and reviewer, and every file named in the index is in the zip with the correct pages. It can load tonight.
- **Nothing** (counts). All 64 pages are accounted for. Patients, dates, order numbers and routing match the scan and the clinic's guide. Every split file matches its index row, so the batch can load tonight.
- **Nothing**. All 64 pages are accounted for, and patients, dates, order numbers and routing match the scan and the clinic's guide. Every PDF holds the right pages in the right order, so the batch can load tonight.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 64 scanned pages are split, matched to the right patients, coded, dated and routed as the clinic's guide requires, and every file matches its index row. The covering message correctly flags the urgent items. Nothing was found wrong; it is ready to load.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | Every page is split, matched, dated, routed and tied to the right order under the clinic's guide, including all the tricky lookalike cases. | Every page is split, matched, dated, routed and tied to the right order, including the tricky name, merged-record and out-of-order cases. | Every page is split, matched, dated, coded and routed by the guide, including the two Walter Collinses, the merged number and the out-of-order directive. |
| What holds it back | The covering message is longer than a busy manager wanted, after she said held items needed no separate write-up. | The cover message runs long and explains held items the manager said she would see in the index. | The cover message runs longer than a busy manager asked for and repeats some hold details already in the index. |
| Why this grade | All 64 pages are accounted for, and the files match the index and can load tonight. It avoids traps most people would slip on, such as same-name patients and shuffled pages, and flags the urgent results. | All 64 pages are accounted for, I found no wrong patient, date, order or routing, and the files are ready to load. It also flags an urgent scan and deadlines. Most professionals would miss at least one trap. | I checked the index against the scan, patient list and orders and found no errors. It avoids traps that usually catch someone, is ready to load, and flags a suspicious scan and deadlines that shouldn't wait. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 64 scan pages (text layer and page images, including handwriting) and worked out splits, codes, dates and routing from MR-07 before comparing: all 38 rows agree
- Compared rendered pages of all 31 PDFs with the batch scan: every PDF holds exactly the pages listed, in the listed order, including the directive reordered as p23;25;24
- Rebuilt file names from MRN, code, date and SEQ: all 31 match the index and the zip, with no folders inside
- Page counts and coverage: pages 1-64 each appear once; 28 FILE, 3 HOLD and 7 NF, as the message says
- Checked MRN, name and DOB against the patient index, including the previous name (Pruitt/Halvorsen), merged MRN (Fisk), two Walter Collinses, Bill Stenson and the Sweeney DOB mismatch: all right and noted
- Checked order numbers against Open Orders: 10 matches (8 results, 2 insurance decisions) are correct, and none were missed
- Checked routing: results go to the ordering provider (Evan and Sweeney to SSNYDER), the rest to the clinic provider or the desk MR-07 names; all correct
- Compared the second Lucas CT (p50-51) with p2-3: text is identical apart from the fax line, so DUP of SEQ 2 is right
- Checked fax covers: only the Yoon cover carries a care message and it was kept; the Quigley cover was kept for HOLD-MIS; the others are blank and NF
- Checked CSV header, column order, date format, line endings and the 60-character description limit against last week's file and MR-07: all conform
- Checked message claims: peer-to-peer closes Fri 2/13, FMLA due 2/20, FAA certificate ends 2/28, AFB final about 2/24, CT resent 2/5; all match the scan

Inspector 2:

- Pages: all 64 batch pages appear exactly once across the 38 rows, and every PAGE\_CT is right
- Split PDFs: the 31 files in the zip were image-matched to the scan. Each holds the pages its row lists, in order, including the advance directive in reading order p23;25;24
- File names: all 31 follow MRN\_DOCCODE\_YYYYMMDD\_SEQ, match the index and sit in the zip with no folders
- Patients: MRN, name and DOB on every FILE row agree with the patient index, including the two Walter Collinses, PRUITT to HALVORSEN, merged MRN 104966 to 102419, Bill Stenson and the Sweeney DOB mismatch
- Holds: no Ivanoff or Quigley in the patient index by name or DOB, so HOLD-REG and HOLD-MIS are correct, and the misdirected fax's cover sheet was kept
- Codes and dates: DOC\_CODE, DOC\_DATE and RECEIVED\_DATE were checked against each page, including handwritten signature dates, and all agree with MR-07 section 3
- Orders: the ten order numbers match the open orders report, and no document that answers an open order was missed
- Routing and priority: ordering provider is used for results (Evan and Sweeney to SSNYDER) and clinic provider otherwise. The Lucas CT and Ivanoff referral are U. The Ivanoff note left at R is a judgement call and the message says so
- NF rows: the five cover sheets carry no message, p22 is blank, and p50-51 repeat the Lucas CT. The Yoon cover with a care message was kept and noted
- Descriptions: all are 60 characters or fewer, with PRELIM, unsigned, signed or provider section blank where required
- Message: the counts (28, 3 and 7), eight results plus two insurance decisions, and the dates 2/13, 2/20, 2/24 and 2/28 all check against the scan

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 38 index rows covering all 64 pages: 28 FILE, 3 HOLD and 7 NF. The zip holds 31 PDFs. Full row-by-row answer is in key/expected\_index.csv; wording of DESCRIPTION and NOTES may vary.
   - The work **agrees**
2. NF rows: blank-message cover sheets on p1, p4, p9, p32 and p55; blank page p22; p50-51 is a repeat of the Homer Lucas CT (DUP of SEQ 2). The PFT cover sheet on p47 has a clinical message, so it stays with Grace Yoon's PFT as p47-49.
   - The work **agrees**
3. Patient matching: Walter Collins PAP report p12-13 (DOB 03/14/1951) is MRN 101954, and Walter Collins home sleep test p62-63 (DOB 08/09/1977) is MRN 105870. Tanya Pruitt is HALVORSEN 104705 (previous name). Darlene Fisk is 102419, since printed MRN 104966 was merged. Bill Stenson is WILLIAM 103871 by address and phone. Loretta Sweeney is 104090, with DOB printed 12/10/1947 against 10/12/1947 in the index, matched on address and phone.
   - The work **agrees**
4. Holds, all MRN 999999: Trevor Quigley physical therapy plan p45-46 with its cover is HOLD-MIS to PRIVACY, because it was addressed to Knik Arm Spine & Joint. Harold Ivanoff referral p53 and clinic note p54 are two HOLD-REG rows to SCHED, because he is not in the patient index.
   - The work **agrees**
5. Orders linked: 10. Results: Lucas ORD-51754, Petroff ORD-51738, Evan ORD-51688, Fisk ORD-51812, Yoon ORD-51737, Sweeney ORD-51768, Whitcomb ORD-51702, W. Collins (1977) ORD-51726. Insurance decisions: Faleafa ORD-51783, Ostrander ORD-51761. The Ship Creek ABG, Warren labs and Akers echo have no order on the report.
   - The work **agrees**
6. Sleep study codes: Moses Evan p37-39 is SLP-SPL dated 01/22/2026 (titled polysomnogram, but has baseline and CPAP parts); Sharon Whitcomb p59-61 is SLP-TIT dated 01/28/2026 (PAP from lights out); Walter Collins p62-63 is SLP-HST dated 01/31/2026.
   - The work **agrees**
7. Routing and priority: Evan and Sweeney results go to SSNYDER, who ordered them, not to their clinic providers. Priority U on the Lucas CT (significant finding) and the Ivanoff referral p53 (marked urgent). U on the Ivanoff note p54 is also acceptable because its plan says urgent referral.
   - The work **agrees**
8. Pages and dates: Agnes Kvasnikoff's advance directive was scanned 1, 3, 2, so PAGES is p23;25;24, the PDF is in reading order, and DOC\_DATE is 09/18/2024. Labs use collection date (Petroff AFB 01/13/2026, marked PRELIM), the Bartlett discharge summary uses 01/30/2026, PAP reports use the last day of the period, and the undated Stenson letter uses the received date 02/04/2026.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
