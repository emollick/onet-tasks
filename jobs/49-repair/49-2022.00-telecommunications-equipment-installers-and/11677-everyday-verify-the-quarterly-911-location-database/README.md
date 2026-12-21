# Verify the quarterly 911 location database

[All jobs](../../../README.md) › [Repair](../../README.md) › [Telecommunications Equipment Installers and Repairers, Except Line Installers](../README.md) › everyday assignment for O\*NET task 11677

> **O\*NET task:** Perform database verifications, using computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check every phone on a shared building switch against the 911 location database, then produce the correction upload file and the completed verification workbook. |
|:---|:---|
| Employer (invented) | Skywalk Tenant Telephone Co., Duluth, MN |
| To hand over | 911 database update file (CSV) and verification workbook (Excel) |
| Time a person needs from scratch | **8 hours** (three estimates: 7, 8, 8) |
| Left for a person after the AI | **5 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 4 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joan Wang <joan@skywalktenantphone.com>  
> **To:** Luz Anderson <luz@skywalktenantphone.com>  
> **Date:** Thursday, December 10, 2026, 4:47 PM  
> **Subject:** 4th quarter 911 check
>
> Hi Luz,
>
> It's that time again, the quarterly 911 database check for both buildings. Gary did the last one but he's on the hospital job all month, so you're it. Thank you!!
>
> I pulled the station list off the switch and the ALI extract from Upper Lakes yesterday. They're attached, along with the work orders since Gary's September check, my tenant and room list, the MSAG pages and Upper Lakes' new file guide.
>
> Please go through every set and every ALI record, not just the ones with a work order. It's been a busy fall, I know some ALI updates never went out, and Upper Lakes moved everything to a new system in October, so who knows. If the switch and a work order disagree, go with the work order. I asked the guys and what's on the tickets is what's really out there.
>
> I need two things by noon Monday:
>
> 1. The ALI update file (.csv), ready for me to upload Monday afternoon. Date it 12/14. The last one we sent was cycle 016, so this is 017. Use the work order number on each record where there is one, and QV-2026-4 where there isn't.
> 2. The check itself as an Excel workbook, same tabs as Gary's September one (attached). James will key the switch fixes from that last tab, so put down the exact field and what it should say. Please don't change anything on the switch yourself, I want it all done in one go Tuesday.
>
> Leave the return file column blank, we won't have that until Tuesday morning.
>
> Oh, and Amy in the building office asked if the new courtesy phone on 3 is covered. I told her you'd be looking at it anyway. It'll be in the workbook, so I'll tell her from that.
>
> Cookies in the break room, courtesy of the dentists. Go easy.
>
> Joan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [911\_verification\_2026Q3.xlsx](inputs/911_verification_2026Q3.xlsx) · Excel workbook, 34 KB
- [ALI\_extract\_SKTT\_20261209.csv](inputs/ALI_extract_SKTT_20261209.csv) · CSV table, 20 KB
- [MSAG\_excerpt\_downtown\_Duluth.csv](inputs/MSAG_excerpt_downtown_Duluth.csv) · CSV table, 1 KB
- [PS-ALI\_file\_guide\_r3.0.pdf](inputs/PS-ALI_file_guide_r3.0.pdf) · PDF, 7 KB
- [switch\_list\_station\_20261209.csv](inputs/switch_list_station_20261209.csv) · CSV table, 11 KB
- [tenants\_rooms\_elins.xlsx](inputs/tenants_rooms_elins.xlsx) · Excel workbook, 12 KB
- [work\_orders\_completed\_2026-09-16\_to\_12-08.pdf](inputs/work_orders_completed_2026-09-16_to_12-08.pdf) · PDF, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [911\_verification\_2026Q4.xlsx](output/911_verification_2026Q4.xlsx) · Excel workbook, 39 KB
- [SKTT\_20261214\_017.csv](output/SKTT_20261214_017.csv) · CSV table, 5 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Joan,
>
> The 4th quarter check is done. The ALI file is ready to upload Monday, and the workbook has the same tabs as Gary's. I went through all 202 stations and all 168 ALI records.
>
> **ALI file:** 48 records: 12 inserts, 25 changes, 7 deletes and 4 unlocks for the numbers Harbor Light ported out. After it loads there should be 169 records, which matches the sets with their own number plus the 13 ELINs. Upper Lakes needs it by 5:00 pm Monday to run it that night.
>
> **Switch fixes for James:** There are 8, on the last tab. He should key 2109 only after the return file shows its record was accepted. Until then it would send a number with no record behind it.
>
> **For Amy:** The floor 3 courtesy phone (7031) isn't right yet. A 911 call from it today shows floor 2. It will be right once James keys the fix Tuesday, and the answer is at the bottom of the Summary tab.
>
> **Wrong on a 911 call right now, worst first:**
> - **Halvorson:** all six numbers still show 348 W Superior, suite 610, and they moved to the annex on 11/17. Their two phones without numbers send the floor 6 ELIN, which has no record.
> - **Chester Park:** none of their eight numbers has ever been loaded. Their conference room phone also has no record behind it.
> - **Main building floor 6:** its ELIN (2287) is missing from ALI. That also affects the floor 6 courtesy phone and Enger's deposition room.
> - **Annex floor 3:** its ELIN (2292) shows floor 2.
>
> **Errors with no work order:** There are seven. Two are the ELINs above. Five of the seven carry Upper Lakes' 10/18 changeover date:
> - 2134 is listed as a residence.
> - 2137 and 2138 show 14 South 4th Ave W.
> - 2155 has no location.
> - 2198 is back after Gary deleted it in September.
> - 2287 is the missing ELIN, so it has no date.
>
> You may want to ask Upper Lakes about these.
>
> **Two order numbers I had to choose:**
> - **2145** had both a name change and a move, and only one record per number is allowed. It carries the later order, 26-349.
> - **2198** uses QV-2026-4, because its old order was closed out last quarter.
>
> I left the Return file and Keyed columns blank, and I didn't change anything on the switch.
>
> Luz
>
> Files are in output/:
> - SKTT_20261214_017.csv
> - 911_verification_2026Q4.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the check from the source files. All 48 update records and all 8 phone-system fixes match, the file follows the new format, and the third-floor courtesy phone question is answered clearly.
- **Nothing** (counts). I rebuilt the check from the phone list, work orders and 911 records. All 48 updates and 8 switch fixes matched, the upload file follows the new rules, and Amy's courtesy phone question is clearly answered.
- **Nothing**. I rebuilt the 911 records from the phone list, work orders and room list. After the 48 updates load, all 169 match. The file format is right, the eight switch fixes are correct, and Amy's question is answered.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The update file and workbook are correct and ready to use. Once loaded, every phone's 911 record matches its real name and location, all eight switch fixes are exact, and the third-floor courtesy phone is rightly flagged as not yet covered.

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
| What it does best | Every wrong 911 record is caught, including ones with no work order, and the upload file follows the new format exactly. | All 48 update records and all eight switch fixes match an independent rebuild from the station list, work orders and room list. | All 48 database updates match an independent rebuild from the source files, with correct codes, addresses, order numbers and dates. |
| What holds it back | The summary does not call out the most urgent live gaps, such as main building floor 6 phones having no 911 record. | It does not prominently warn that some phones send the wrong location, or none, on 911 calls until Tuesday. | Bigger surprises, such as a deleted record that came back and a missing floor 6 record, sit in row notes or labels. |
| Why this grade | I rebuilt the check from the source files. All 48 corrections and 8 switch fixes were right, and nothing was missed. Most technicians would overlook at least one hidden error, such as the deleted record that came back. | The upload file is correct and follows the new format. It catches hidden errors such as a missing floor 6 record and a deleted record that returned. Switch fixes are exact, and Amy's question gets a plain answer. | The upload file is ready to send, and the eight switch fixes are exact and safely ordered. It catches hidden faults most technicians would miss at least one of, and answers the courtesy phone question plainly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I rechecked every phone and record: the upload file corrects everything, the switch fix list is complete, and Amy's answer is right. The only slips are two incomplete lists in the cover message, which change nobody's actions.
- **Nothing** (the middle answer). The upload file corrects every wrong 911 record in the required format, and the workbook gives James all eight switch fixes exactly. The two slips are only in the covering message and change nothing that gets uploaded or keyed.
- **Nothing**. I rebuilt the expected 911 records from the source files and all 169 matched. The eight switch fixes and the courtesy phone answer are right too. The slips are only in the covering message and change nothing uploaded or keyed.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **4 minutes**. In the message, change "five of the seven" to six and add 2292, whose location wrongly reads floor 2, to the list for the database company.
- **5 minutes** (counts). In the message, change "five of the seven" to six and add 2292, showing floor 2 instead of 3, to the October 18 list, after checking dates in the database extract.
- **5 minutes**. In the message to Joan, change "five" to "six" and add 2292, the annex floor 3 location number showing floor 2, to the list of October 18 errors.

### Confirmed mistakes

Mistakes that matter:

1. The message says five of the seven errors without a work order carry the database company's October 18 changeover date. Six do. It leaves out 2292, the annex floor 3 location number, so Joan would take an incomplete list to the company. *(fact or figure)*

Slips that would do no harm:

1. The message's "wrong on a 911 call right now, worst first" list omits two working phones with no 911 record at all, 2126 (Sawtooth) and 2187 (Minnesota Point). The upload file and workbook do correct both. *(missing)*

The verdict: The 911 update file and workbook are accurate and ready to use: every record and all eight phone-switch fixes check out. Only the cover message slips, miscounting the errors tied to the October changeover and leaving two unlisted phones out of its urgent list.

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
| What it does best | The upload file is fully correct: all 48 records follow the new file guide and leave every working phone with the right 911 record. | Every one of the 48 upload records and 8 switch fixes checks out, leaving the 911 database exactly matching the phones in place. | All 48 upload records and all 8 switch fixes match the source files, including hidden errors that no work order pointed to. |
| What holds it back | The cover message miscounts the changeover-date errors, saying five instead of six and leaving out the annex floor 3 number. | The cover message counts five errors dated to the October changeover when there are six, omitting the annex floor 3 number 2292. | The cover message undercounts the errors dated to the database changeover, leaving the annex floor 3 number off the list to raise. |
| Why this grade | I rebuilt the result from the source files: the upload file and all eight switch fixes were right, including traps many technicians would miss. The only errors are in the cover message and change nothing that gets loaded or keyed. | I rebuilt the expected 911 database and the upload file produces it exactly. The switch fixes are complete and correctly sequenced. The only mistakes are in the cover message, and they don't affect the files. | I rechecked every phone and record: the upload file and switch fix list are complete and correct, which most technicians would not manage. The slips are only in the cover message and leave no phone uncorrected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the expected ALI file in code from the switch list, work orders, tenant/room/ELIN list and the 12/9 extract: 12 I, 25 C, 7 D, 4 U. All 48 submitted records match on function code, address, location, name, COS, TOS and main number.
- Checked the CSV against file guide r3.0: file name, header, trailer count of 48, 21 fields per record, field lengths, one transaction per TN, D/U field layout. All correct.
- Checked order numbers and completion dates against the work order PDF, including 2145, 2198 and 2226. All correct or defensible.
- Rebuilt the switch fixes: 2109, 2120, 2193, 7031, 7052, 7061, 7062, 7141. All 8 match on field, current value and new value.
- Compared all 202 Switch to ALI rows and all 168 ALI to Switch rows with the source files. Nothing is missing and the results are right.
- Checked the Summary formulas and values: 202 stations, 157/42/3 split, 168 records, 169 after load, 8 fixes. All correct.
- Checked the floor 3 courtesy phone (7031) answer: it sends 2283 (FL 2) today and should send 2284 (FL 3). Correct.
- Checked the message's claims against the extract: the count of errors dated 10/18 is wrong, and the list of current 911 faults leaves out two live phones.
- Viewed the Summary page, the last ALI file page and the Switch fixes page. All readable.

Inspector 2:

- Rebuilt the required ALI record for every set and ELIN from the switch list, work orders, rooms, tenants and ELIN tabs, then compared with the 12/9 extract: 48 transactions needed (12 I, 25 C, 7 D, 4 U). The submitted file has the same 48 TNs and codes.
- CSV checked against guide r3.0: file name, header, trailer count 48, 21 fields on every record, field lengths, one transaction per TN. All pass.
- Address, location, name and main number on every I and C record match the room, tenant and ELIN lists. No differences.
- Order numbers and completion dates checked against the work orders. QV-2026-4 with the 12/14 file date is used only where there is no open order. Correct.
- Switch to ALI tab: all 202 stations present, and the switch fields match the 12/9 list. Every set that is wrong is flagged.
- ALI to Switch tab: all 168 records present, the contents match the extract, and the flags match my own list.
- Switch fixes tab: my own check gives the same 8 (2109, 2120, 2193, 7031, 7052, 7061, 7062, 7141) with the same fields and values.
- Summary formulas and ranges traced: 202, 157, 1, 42, 3, 168, 12 and 169 = 169 all hold. Return file and Keyed columns are blank as asked.
- Courtesy phone 7031: it sends 2283 (floor 2) today and should send 2284. The answer for Amy is correct.
- Message claims checked against the extract's LAST\_UPD dates: one is wrong (2292).

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Update file is SKTT\_20261214\_017.csv with 48 data records: 12 I, 25 C, 7 D, 4 U. Header UHL,20261214,SKTT,017. Trailer UTL,20261214,SKTT,017,48. 21 fields per record.
   - The work **agrees**
2. Inserts (12): 555-2109 (FL 1 STE 110), 2126 (FL 2 STE 220), 2187 (FL 4 STE 420), 2240 to 2247 (Chester Park Software, 14 N 4TH AVE W, FL 4 STE 410), and ELIN 2287 (main building FL 6). All are needed and absent from the extract.
   - The work **agrees**
3. Changes (25): 2140 to 2147 new name NORTH PIER RISK ADVISORS (2145 also to FL 3 STE 320); 2188 to 2193 to 14 N 4TH AVE W FL 3 STE 310; 2183 to 2185 to FL 4 STE 420; 2171 to STE 520 and 2174 to STE 510; 2226 STE 801 to STE 810; 2137 and 2138 S 4TH to N 4TH AVE W; 2134 class of service 1 to 4; 2155 blank location to FL 4 STE 410; ELIN 2292 FL 2 to FL 3.
   - The work **agrees**
4. Deletes (7): 2119, 2120 (sets removed, 26-361), 2121 (number changed, 26-341), 2148 (voice mail only, port X, 26-349), 2164, 2165 (to spare, 26-344), 2198 (old tenant, deleted in September and back in the extract).
   - The work **agrees**
5. Unlocks (4): 2160 to 2163, ported out with Harbor Light Realty on 10/30 (26-344). The file guide says U, not D, for ported numbers.
   - The work **agrees**
6. Switch fixes (8): Emergency Location Ext on 2109 from 2282 to 2109, 7031 from 2283 to 2284, 7061 and 7062 from 2287 to 2292, 7141 from 7141 to 2293; Room on 2193 from M-610 to A-310 and on 7052 from M-510 to M-BSTO; remove station 2120.
   - The work **agrees**
7. Counts: switch list has 202 stations (157 with own number and a port, including 2120 which should be gone; 42 without; 3 port X). The extract has 168 records, 168 + 12 - 7 - 4 = 169 after loading, which equals 156 remaining sets with own number plus 13 ELINs.
   - The work **agrees**
8. The third floor courtesy phone, 7031, is not right today: it sends ELIN 2283, so 911 would see floor 2. It is covered once its Emergency Location Ext is keyed as 2284. Order number and date may reasonably vary where two tickets touch a record (2145: 26-346 or 26-349) or an earlier ticket exists (2226: 26-335 or QV-2026-4; 2198: 26-291 or QV-2026-4).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
