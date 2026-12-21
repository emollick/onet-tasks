# Draw the 2026 donor health survey sample

[All jobs](../../../README.md) › [Science](../../README.md) › [Epidemiologists](../README.md) › everyday assignment for O\*NET task 5425

> **O\*NET task:** Provide expertise in the design, management and evaluation of study protocols and health status questionnaires, sample selection, and analysis.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The donor records in this assignment, with their names, birth dates, addresses and health codes, are made up. None of them belongs to a real person.

| What was asked | Build a sampling frame from blood donor records, size and draw a stratified random sample, and produce the mail file, sample master and protocol sampling record. |
|:---|:---|
| Employer (invented) | River Bluff Community Blood Center, Peoria, IL |
| To hand over | CSV mail file, Excel sample master and Word sample selection record |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, 15 minutes) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket DHR-1187** | Queue: Donor Health & Research | Priority: High  
> **Opened:** Tue 12 May 2026, 10:52 | **Requester:** Beverly Lopez | **Assigned:** Wei Grant  
> **Due:** Thu 21 May 2026, end of day  
> **Subject:** DHSS Wave 4: pull the sample
>
> Wei, typing this between budget meetings, sorry. IRB approved v4.0 on 30 April, so we can draw the Wave 4 sample. Jordan ran the donor extract Friday (DR-4471) and it's attached with his field list. Please build the frame and draw per Section 4 of the protocol.
>
> I need three things back:
>
> 1. **Mail file for Galena Road** (CSV), one file, both drops, to Maria Miller's spec. Her cutoff is Friday the 22nd at 5 and I want a day in hand. Put the 21st in the file name and I'll upload it.
> 2. **Wave 4 sample master** (Excel), same columns as Wave 3. Lisa's desk logs returns in it from day one, so leave the disposition columns empty.
> 3. **Appendix C for Wave 4** (Word), same sections as the one Terrence did last year. Omar reviews it, then Charlotte files it with the IRB before we mail. Fill in your own sign-off line and leave theirs blank.
>
> Wave 3 yields and refusals come out of the Wave 3 master. It's closed and final.
>
> The print order covers up to 4,400 packets. If the release comes in over that, stop and tell me before you draw.
>
> Use whatever software you like, just record it and the seed. If a stratum won't make the 6 points, say so plainly in the notes section, because Omar will ask.
>
> In board prep until Thursday. Thanks!  
> Beverly
>
> **Attachments**
> - DHSS_Protocol_v4.0.docx
> - donor_extract_DR-4471_20260508.csv
> - DR-4471_field_list_and_codes.xlsx
> - DHSS_W3_sample_master.xlsx
> - DHSS_W3_AppendixC_Sample_Selection_Record.docx
> - GalenaRoad_Mail_File_Spec_Job_26-0583.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DHSS\_Protocol\_v4.0.docx](inputs/DHSS_Protocol_v4.0.docx) · Word document, 42 KB
- [DHSS\_W3\_AppendixC\_Sample\_Selection\_Record.docx](inputs/DHSS_W3_AppendixC_Sample_Selection_Record.docx) · Word document, 40 KB
- [DHSS\_W3\_sample\_master.xlsx](inputs/DHSS_W3_sample_master.xlsx) · Excel workbook, 216 KB
- [DR-4471\_field\_list\_and\_codes.xlsx](inputs/DR-4471_field_list_and_codes.xlsx) · Excel workbook, 8 KB
- [GalenaRoad\_Mail\_File\_Spec\_Job\_26-0583.pdf](inputs/GalenaRoad_Mail_File_Spec_Job_26-0583.pdf) · PDF, 4 KB
- [donor\_extract\_DR-4471\_20260508.csv](inputs/donor_extract_DR-4471_20260508.csv) · CSV table, 1.6 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DHSS\_W4\_AppendixC\_Sample\_Selection\_Record.docx](output/DHSS_W4_AppendixC_Sample_Selection_Record.docx) · Word document, 41 KB
- [DHSS\_W4\_draw.py](output/DHSS_W4_draw.py) · Python code, 8 KB
- [DHSS\_W4\_sample\_master.xlsx](output/DHSS_W4_sample_master.xlsx) · Excel workbook, 223 KB
- [RBCBC\_DHSS\_W4\_MAIL\_20260521.csv](output/RBCBC_DHSS_W4_MAIL_20260521.csv) · CSV table, 258 KB

DHSS\_W4\_AppendixC\_Sample\_Selection\_Record.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DHSS_W4_AppendixC_Sample_Selection_Record.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DHSS_W4_AppendixC_Sample_Selection_Record.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Beverly,
>
> The Wave 4 sample is drawn. The release is **4,114 packets**, which is under the 4,400 print order. The mail file, the sample master and Appendix C are ready. I've added the short program that made the draw, so it can be rerun.
>
> | Stratum | Frame | Mailed | Expected completes | Margin of error, points |
> |---|---|---|---|---|
> | 1 Apheresis | 312 | 312 (all) | 138 | **± 6.2** |
> | 2 New donor | 2,290 | 1,241 | 240 | ± 6.0 |
> | 3 Repeat female, lower | 2,514 | 725 | 242 | ± 6.0 |
> | 4 Repeat female, higher | 722 | 447 | 195 | ± 6.0 |
> | 5 Repeat male, lower | 2,211 | 832 | 239 | ± 6.0 |
> | 6 Repeat male, higher | 1,426 | 557 | 225 | ± 6.0 |
> | **Total** | **9,475** | **4,114** | **1,280** | **± 2.9** |
>
> **For Omar**
> - **Apheresis won't make the 6 points.** It needs 145 completes, which at the Wave 3 yield means mailing 328, and there are only 312 donors. We are mailing all of them, as the protocol provides. This is in the notes section.
> - **The other five strata have no slack.** They make 6.0 only if yields hold. Wave 3 brought in 1,213 usable questionnaires against 1,288 expected, because yields fell in every stratum. Another drop like that would put all six strata over 6 points.
>
> **Before you upload**
> - **Please ask Jordan one question.** Could a later deferral hide an infectious marker deferral? The extract shows only each donor's most recent deferral. I removed everyone with a marker code showing, but 296 sampled donors carry some other deferral code. If he finds any hidden ones, hold the file and tell me.
> - **File name:** it carries the 21st, as you asked. Maria's spec wants the date it is sent, so rename it if the upload slips. It should go through her transfer site, not email.
>
> **Counts to check against Maria's confirmation**
>
> | | English | Spanish | Total |
> |---|---|---|---|
> | Drop 1 | 2,017 | 42 | 2,059 |
> | Drop 2 | 2,012 | 43 | 2,055 |
>
> **Appendix C:** I dated the draw and my sign-off 21 May; correct that if you need a different date. Omar's and Charlotte's lines and the filing date in the footer are blank. The seed is 20260430, and the software versions are in C.3.
>
> **For the analysis, not the mailing:** 1,009 of the 4,114 were also in the Wave 3 sample, including 228 of the 312 apheresis donors. The protocol treats overlap between waves as negligible, so we should revisit that before testing change from Wave 3.
>
> Wei
>
> Files are in output/:
> - RBCBC_DHSS_W4_MAIL_20260521.csv
> - DHSS_W4_sample_master.xlsx
> - DHSS_W4_AppendixC_Sample_Selection_Record.docx
> - DHSS_W4_draw.py

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I re-ran the draw and got the same files. The exclusions, sample sizes, weights and tables match the protocol, the mail file meets the printer's rules, and the one group missing its precision target is plainly flagged.
- **Nothing** (counts). Rerunning the program gave the identical mailing list. Exclusions, group sizes, weights and precision follow the protocol, the list meets the mail house's rules, and the one group that falls short is plainly disclosed.
- **Nothing**. Rerunning the draw reproduced both files exactly. The donor exclusions, group sizes and mail file follow the protocol and printer's rules, and the record plainly says which group will miss its precision target.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The sample is drawn as the protocol requires, rerunning the program reproduces both data files exactly, and the mail file meets the printer's specification. The record says plainly that the apheresis group will miss the precision target. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | The frame, sample sizes and draw follow the protocol exactly, including refusals traceable only through retired donor IDs, and rerunning the program reproduces the mail file. | Every frame rule, count and release size follows the protocol, and the supplied program reproduces the same draw and mail file exactly. | Every exclusion, stratum count, release and weight follows the protocol, and rerunning the supplied program reproduces the mail file exactly. |
| What holds it back | It has no short cover note giving Beverly the release total, the drop and language counts and the apheresis shortfall at a glance. | The new-donor group's sharp fall in average age and the smaller apheresis group since last year pass without comment. | No short cover note gives Beverly the headline counts and the apheresis shortfall; she must open Appendix C to find them. |
| Why this grade | All three files can be used as they stand. Exclusions, weights and counts checked out, the mail file meets the printer's rules, and the one group missing its precision target is plainly explained. Many professionals would slip somewhere here. | All three files can be used as they stand. The easy-to-miss steps, such as merged donor IDs and flags on duplicate records, were handled correctly, and the one group that misses its precision target is stated plainly. | All three files are ready to use. It caught easily missed points, such as past refusals listed under old donor IDs, stated the one group that falls short, and can be reproduced exactly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Rerunning the draw reproduced the mailing file exactly. Counts, exclusions and file format match the protocol and the printer's rules. The one wrong figure, 1,009 instead of 1,012, is a side note in the message and changes nothing.
- **Nothing** (counts). Rerunning the draw reproduced the mailing list and master file exactly. Exclusions, sample sizes and printer format follow the rules, and the apheresis shortfall is stated plainly. The overlap miscount of three donors changes nothing.
- **15 minutes**. Rerunning the draw reproduced both files exactly, and they match the protocol and the printer's rules. One privacy check, which the sender flagged, should be settled before names go out. The overlap miscount changes nothing.
  - Ask the data analyst whether any of the 296 sampled donors with another deferral code also have an older infectious-disease deferral, which would bar them from the mailing. (15 minutes)

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says 1,009 of the 4,114 sampled donors were also in last year's sample. The right count is 1,012, because three donors appear there under the ID of a duplicate record that was merged away. The point about overlap still holds. *(fact or figure)*

The verdict: The sample is drawn correctly, reruns to an identical mail file, meets the mail house's rules, and says plainly that the apheresis group will miss its precision target. The only error is a side figure in the message, three donors too low, which changes nothing.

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
| What it does best | The frame, exclusions, sample sizes and draw all follow the protocol correctly, and rerunning the supplied program reproduces the mail file exactly. | It applies every protocol rule correctly, including refusals traceable only through retired donor IDs, and the draw reruns to an identical mail file. | The sample follows every protocol rule, including merged donor IDs and duplicates, and rerunning the supplied program reproduces the mail file exactly. |
| What holds it back | The covering message is dense, and its count of donors also sampled last year is off by three. | The message slightly miscounts donors also sampled last year, giving 1,009 instead of 1,012, which changes nothing in the mailing. | The question about hidden infectious deferrals is left for Beverly to chase on upload day, and is not recorded in Appendix C. |
| Why this grade | All three files can be used as they stand. It catches refusals hidden under old donor IDs, says plainly which group misses the precision target, and raises a real privacy question before mailing. The only slip is trivial. | All three files are correct and ready to use. The stratum that misses its precision target is stated plainly, and a real privacy question is raised before upload. Many professionals would miss a duplicate or refusal rule. | All three files can be used as they stand. The counts are right, the mail file meets the printer's rules, the apheresis shortfall is stated plainly, and the message raises real risks. The only error is a trivial overlap count. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Profiled the extract independently: 11,581 unique IDs, 43 duplicate pairs on name, date of birth and sex, no near-duplicates missed, no stray case, spacing or date-format problems
- Checked the exclusion rules and their order against protocol Sections 3 and 4.2, then re-ran the frame build: every C.1 count and the 9,475 frame agree
- Traced Wave 3 refusals: 139 in total, 92 matched on DONOR\_ID plus 4 on PRIOR\_ID, 3 removed at earlier steps, leaving 93 as stated
- Checked stratum logic, required completes, unrounded Wave 3 yields, releases and base weights: all agree; total release 4,114, under the 4,400 limit
- Recomputed expected margins: stratum 1 is 6.23, strata 2 to 6 are 5.99 to 6.00, all donors 2.94, design effect 1.15, effective sample size 1,111: all agree
- Ran DHSS\_W4\_draw.py with the recorded Python and NumPy versions: mail file reproduced byte for byte
- Mail file against the Galena Road spec: header, field lengths, upper case, five-digit ZIP, sort order, unique IDs and no extra columns all pass
- Joined mail file, master and extract: all 4,114 rows agree on address, language, drop, stratum, age, county and site type
- Drop split by stratum and by language: equal halves with the odd donor in Drop 1; 2,059 and 2,055 match the message and C.3
- Sample master against Wave 3: same sheets, columns and order; disposition columns empty
- Recomputed the C.4 frame and sample comparison: all figures agree and every difference is under 2 standard errors
- Checked the message's other claims: 296 sampled with other deferral codes, 1,009 overlap with Wave 3, 228 of 312 apheresis, 1,213 against 1,288, yields down in every stratum, all six strata over 6 points with another such drop: all true
- Viewed all three Appendix C pages: same sections as Wave 3, stratum 1 shortfall stated in C.6, reviewer and filing lines blank, header updated, nothing unreadable

Inspector 2:

- Rebuilt the frame independently from the extract (dedupe, seven exclusion steps, strata). Every C.1 count and all six stratum frames match: 11,581 records down to 9,475 donors.
- Recomputed Wave 3 yields, required completes, releases, base weights, expected completes and margins of error. All match, including total release 4,114, deff 1.15, effective n 1,111 and ±2.9.
- Reran DHSS\_W4\_draw.py with the recorded Python and NumPy versions. The mail file came out byte-identical to the one submitted.
- Checked the mail file against Galena Road's spec: header, field lengths, upper case, ZIP5, sort order, unique IDs, LANG and DROP codes, file name. No faults.
- Matched all 4,114 mail rows to the master and the extract on name, address, language and drop. No mismatches.
- Checked master columns, formats, blank disposition columns, stratum, age and county against the extract and the Wave 3 layout. All correct.
- Checked that drops split evenly within each stratum, with the odd donor in Drop 1, and recounted the drop by language table. Correct.
- Recomputed the C.4 frame and sample comparison and the 'all under 2 standard errors' claim. Correct; the largest is about 1.85.
- Checked the C.6 refusal trace (139, 96, 4 by PRIOR\_ID only, 3 removed earlier, 93). Correct.
- Checked the message's other figures: 1,213 against 1,288 completes, yields down in every stratum, 296 with another deferral code, 228 apheresis overlap. Correct.
- Recounted the overlap with the Wave 3 sample: 1,012 donors, against 1,009 stated.
- Viewed all Appendix C pages and compared sections, header and footer with Wave 3. Complete and readable, with reviewer lines left blank as asked.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Sampling frame is 9,475 donors. From 11,581 extract records: 43 duplicates resolved (11,538 left); 787 with no allogeneic collection in the window or autologous/therapeutic (10,751); 668 under 18 on 30 April 2026 (10,083); 28 deceased (10,055); 59 infectious marker deferrals (9,996); 231 research opt-outs (9,765); 93 Wave 3 refusals (9,672); 197 without a deliverable address (9,475).
   - The work **agrees**
2. The 93 refusals depend on matching Wave 3 donor IDs with disposition 2.11 to both DONOR\_ID and PRIOR\_ID. In the raw extract 96 records match, 4 of them only through PRIOR\_ID.
   - The work **agrees**
3. Stratum frame counts are 312, 2,290, 2,514, 722, 2,211 and 1,426 for strata 1 to 6. Combining the 43 duplicate pairs matters here: in all 43 one of the two records would otherwise look like a new donor.
   - The work **agrees**
4. Completes required for plus or minus 6 points with the finite population correction are 145, 240, 242, 195, 239 and 225 (total 1,286). Using N/(N+n0) in place of N/(N+n0-1) for the correction gives 144 and 239 in strata 1 and 2, which is also acceptable.
   - The work **agrees**
5. Wave 3 yields, (1.1 + 1.2) / all mailed, are 140/316 = 44.3%, 218/1,127 = 19.3%, 230/689 = 33.4%, 186/426 = 43.7%, 224/779 = 28.8% and 215/532 = 40.4%.
   - The work **agrees**
6. Release is 312 (take all), 1,241, 725, 447, 832 and 557, total 4,114, under the 4,400 packet limit (4,109 with the alternative correction). Drops are 2,059 and 2,055, with odd donors in Drop 1. Survey IDs run 400001 to 404114.
   - The work **agrees**
7. Base weights are 1.0000, 1.8453, 3.4676, 1.6152, 2.6575 and 2.5601, and they sum to 9,475 across the sample within rounding.
   - The work **agrees**
8. Stratum 1 (apheresis) cannot meet the precision target: 145 completes at 44.3% yield would need a release of 328 from a frame of 312. Taking all 312 gives about 138 expected completes and a margin of plus or minus 6.2 points. The other strata meet 6.0. Overall expected completes are about 1,280, Kish design effect 1.15, effective sample about 1,111, margin plus or minus 2.9 points.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
