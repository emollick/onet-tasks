# Retest the RFID dock software before sign-off

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Radio Frequency Identification Device Specialists](../README.md) › demanding assignment for O\*NET task 16359

> **O\*NET task:** Test radio frequency identification device (RFID) software to ensure proper functioning.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recheck a supplier's RFID dock software test from raw reader data, judge the proposed fix, and advise whether to sign acceptance. |
|:---|:---|
| Employer (invented) | Harrow & Keane Seafood Co., Boston, MA |
| To hand over | Two-page Word memo, Excel workbook, and a replay pack of two CSV files |
| Time a person needs from scratch | **32 hours** (three estimates: 28, 32, 36) |
| Left for a person after the AI | **4 minutes**, so 99.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 4 minutes, 4 minutes, 8 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christina Franklin, Director of Operations, Harrow & Keane Seafood Co.  
> **Sent:** Tuesday, October 20, 2026 8:47 AM  
> **Subject:** FW: TideTrack 4.2 acceptance
>
> Gregory's note is below. Before we sign anything I'd like you to go back through the October 13 test yourself and check what TideTrack 4.2 reported against the reader log, the load scans and the spec.
>
> I need to know three things. Does the software work? Will the setting change Quayline proposes fix what failed? Do we sign and cut over on November 1, and if not, when?
>
> Please send me:
>
> 1. A memo to me, two pages at most (.docx). Evelyn Martin signs the certificate and will read it too, and she doesn't work with RFID.
> 2. An Excel workbook (.xlsx) with your own result for each of the 26 test cases and the reason for it, the acceptance measures, and a fault list I can send to Quayline as it stands.
> 3. A retest pack: a reader log (.csv) and a dock schedule (.csv) that Quayline can replay on the corrected build, with the expected results in the workbook. It should cover every fault you find and anything else you want to see working before we go live. Keep it small enough to check by hand.
>
> I need all of it by noon on Thursday, October 22. I'm meeting Gregory on Friday morning and the fault list goes to him that day.
>
> Everything from the test is in the folder.
>
> Christina
>
> ---
>
> **From:** Gregory Bryant, Quayline Systems  
> **Sent:** Monday, October 19, 2026 5:12 PM  
> **To:** Christina Franklin  
> **Subject:** TideTrack 4.2 acceptance
>
> Hi Christina,
>
> Raymond's summary of the site test is attached. 17 of 26 passed. The nine that didn't are one display item and eight radio issues at the doors. Raising the RSSI floor to -62 dBm clears all eight. It's a settings change, so there is no new build and no need to test again.
>
> If Evelyn can sign the certificate by October 30, we can cut over on Sunday, November 1 and I'll apply the \$9,500 credit.
>
> Happy to go through it on Friday.
>
> Gregory Bryant  
> Account Manager, Quayline Systems

Files that came with it ([all of them as text](inputs-as-text.md)):

- [QL-TT42-SUM-01\_supplier\_test\_summary.pdf](inputs/QL-TT42-SUM-01_supplier_test_summary.pdf) · PDF, 6 KB
- [RE\_TideTrack\_cutover\_dates.eml](inputs/RE_TideTrack_cutover_dates.eml) · email, 2 KB
- [SOW-2217\_Schedule\_C\_acceptance.pdf](inputs/SOW-2217_Schedule_C_acceptance.pdf) · PDF, 5 KB
- [TT-FS-07\_functional\_spec\_issue4.docx](inputs/TT-FS-07_functional_spec_issue4.docx) · Word document, 40 KB
- [TT42\_site\_test\_results.xlsx](inputs/TT42_site_test_results.xlsx) · Excel workbook, 9 KB
- [dock\_schedule\_2026-10-13.csv](inputs/dock_schedule_2026-10-13.csv) · CSV table, 3 KB
- [item\_and\_tote\_master.xlsx](inputs/item_and_tote_master.xlsx) · Excel workbook, 17 KB
- [load\_sheets\_2026-10-13.xlsx](inputs/load_sheets_2026-10-13.xlsx) · Excel workbook, 53 KB
- [reader\_log\_2026-10-13.csv](inputs/reader_log_2026-10-13.csv) · CSV table, 1.8 MB
- [run\_log\_13Oct\_MYoshida.txt](inputs/run_log_13Oct_MYoshida.txt) · text, 2 KB
- [tidetrack\_output\_2026-10-13.json](inputs/tidetrack_output_2026-10-13.json) · JSON data, 127 KB
- [tidetrack\_test\_config.json](inputs/tidetrack_test_config.json) · JSON data, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [retest\_dock\_schedule.csv](output/retest_dock_schedule.csv) · CSV table, 1 KB
- [retest\_reader\_log.csv](output/retest_reader_log.csv) · CSV table, 27 KB
- [TideTrack\_4.2\_acceptance\_memo.docx](output/TideTrack_4.2_acceptance_memo.docx) · Word document, 39 KB
- [TideTrack\_4.2\_test\_review.xlsx](output/TideTrack_4.2_test_review.xlsx) · Excel workbook, 54 KB

TideTrack\_4.2\_acceptance\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TideTrack_4.2_acceptance_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TideTrack_4.2_acceptance_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Christina, the memo, the workbook and the two retest files are ready.
>
> **Does the software work?** No. The doors read 99.8% of what went through them, which meets the contract. But TideTrack put only 93.3% on the right shipment with the right serial number, and the contract requires 99.5%. I make it 16 tests passed and 10 failed. That looks close to Raymond's 17, but nine individual results change. Of the 17 ship notices (ASNs) it released on its own, six were wrong, with no alert. I found six faults, and five are Severity 1. The contract doesn't let us sign with even one Severity 1 fault open.
>
> **Will the setting change fix it?** No. It fixes none of the six faults and clears one of the eight failures. It also makes iced product worse, and accuracy drops to about 92.1%.
>
> **Do we sign?** Not by October 30, and no cutover on November 1. The clocks also go back that night, and 4.2 is fixed on summer time. The earliest date is **Sunday, November 15**, and only if a corrected build passes the retest by November 12. After that the dock freeze pushes it to **Sunday, January 10**. There is no spare day before November 15. Sending the fault list today instead of Friday would gain one.
>
> **Before you use these**
> - **Clock fault:** this comes from the settings file. An October test could not show it, but the retest will.
> - **Setting change figures:** these are predictions. They come from my model of 4.2, which matches every item and time in the October 13 output.
> - **Network dropout fault:** I graded this Severity 1 although both loads were held on the day. A shorter dropout would send wrong times with no alert. If Gregory argues for Severity 2, the answer on signing is the same.
> - **Retest files:** I checked these against the spec with my own program, not on TideTrack. Five checks must still be done live on the dock, and they are listed in the workbook.
> - **Blanks to fill:** the "From" line on the memo, and the date sent on the fault list.
>
> The whole workbook can go to Quayline along with the two retest files. Keep the memo internal, because it covers costs and what to ask Gregory for on Friday.
>
> Files are in output/:
> - TideTrack_4.2_acceptance_memo.docx
> - TideTrack_4.2_test_review.xlsx
> - retest_reader_log.csv
> - retest_dock_schedule.csv

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All three questions are answered clearly and backed by evidence, and the fault list and retest files are ready to send. The loose sentence, the miscount by one and the summary label change no decision.
- **Nothing** (the middle answer). The counts and retest files agree with the raw reader log when recalculated, and the advice not to sign is sound. The few loose phrases and one miscount would not change anyone's decision.
- **Nothing**. My own replay of both reader logs gave the same correct counts. The fault list, dates and refusal to sign are sound. The loose sentence, miscounted load and odd "Required" figure change nobody's decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **4 minutes**. In the memo's fault 3 row, replace that sentence to say the goods went on the right trucks, but each customer's shipment record and notice can list the other's cases.
- **4 minutes** (counts). Reword the neighboring-doors row in the memo's fault table to say the goods left on the right trucks, but cases were listed on the wrong customer's shipment record and notice.
- **8 minutes**. Reword the memo's neighboring-doors entry to say the goods went on the right trucks but shipment records and customer notices list each other's cases; clarify similar wording in faults 4 and 5.

### Confirmed mistakes

Mistakes that matter:

1. The memo says that when two doors see a case, "two customers can get each other's cases". The goods went on the right trucks; only the shipment records and customer notices were swapped. A reader new to RFID could think product was misdelivered. *(wording)*

Slips that would do no harm:

1. The memo says six loads with the right count today would come out wrong under the supplier's setting change. It is seven: the 120-case load SH-88123 would also drop, from a correct 118 to 116. The conclusion does not change. *(fact or figure)*
2. The workbook summary lists 26 tests passed and 0 failed as "Required", beside real contract limits. The contract sets no number of passed tests, only accuracy measures, limits on open faults and each requirement shown to work. *(fact or figure)*

The verdict: Reliable work: the test results, accuracy figures, six faults, dates and advice not to sign all hold up, and the retest files give the expected results. The flaws are small: one memo line wrongly suggests misdelivered goods, one count is short by one, and one \"required\" figure is not in the contract.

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
| What it does best | It checks every item, not just totals, and so finds six real faults, including a clock fault the October test could not have shown. | It checks every item, not just totals, and finds six real faults, including a clock fault the October test could not reveal. | It traces every wrong result to a specific software or settings fault with log evidence, including a clock fault the October test could not show. |
| What holds it back | The memo says customers can get each other's cases, when only the records and ship notices were swapped, which could mislead the executive who signs. | The memo says customers can get each other's cases, when only the shipment records and notices were swapped, which could mislead the executive signing. | The memo's line that customers "can get each other's cases" could make a non-RFID reader think goods, not just records, went astray. |
| Why this grade | It answers all three questions correctly, proves the supplier's fix fails, works out the contract dates properly and supplies a small, checkable retest. One misleading sentence and a miscount of one don't change any decision. | It answers all three questions correctly with traceable evidence, realistic contract dates, a fault list ready to send and a small retest. One misleading sentence and a miscount do not change any decision. Few professionals would dig this deep. | It answers all three questions correctly, disproves the supplier's fix with evidence, works out realistic contract dates, and supplies a sendable fault list and a small retest. One loose sentence and a miscount change no decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own TT-FS-07 engine and ran the October 13 log: 980 match, 36 missing, 34 wrong = 93.3%, with correct counts for all 28 shipments and receipts. Agrees with the Measures sheet.
- Compared the Differences sheet with my own list of missing and wrong identifiers: all 70 lines match.
- Door read rate: 1,044 less 20 less 1 = 1,023 carried and 1,021 read = 99.8%. The never-read and mis-encoded cases were confirmed against the load scans and log.
- ASNs: 17 released, 6 with wrong contents, 3 of them for Bay State and Longwood. Confirmed.
- Rebuilt the 4.2.0 behaviour (arrival time, first door wins, 32-bit serial cap, no removal, door 4 at 5 reads): it reproduces every item and event time in the output, so faults F1 to F4 and F6 hold.
- Re-ran with the floor at -62: 963/53/30 = 92.1%. With all faults fixed at -62: 98.3%. Per-shipment counts match the Setting change sheet.
- Checked the fault list evidence (log line numbers, EPCs, RSSI peaks, 325 stored reads, 677 reads below the floor, 110 late times): all correct.
- F5 clock fault: the config has a fixed -04:00 offset, and clocks change on November 1, 2026 and March 14, 2027. The described effects are right.
- Contract dates: 10 working days from October 23 is November 6; retest days are November 9, 10 and 12 with Veterans Day left out; the freeze gives November 15 or January 10. Correct.
- Costs (\$46,800, \$9,500, 3 x \$3,200 = \$9,600) and the 27% Iceland and Norway share: correct.
- Ran the retest pack through my engine: 227 reads, 56 tags, all 14 shipments, every identifier, event time, status and the 3 exceptions match the expected output.
- Ran the retest pack with each fault put back one at a time: each is caught, and the stated symptoms match.
- Looked at the memo pages and the workbook page images: the memo is two pages, and I saw nothing cut off or overlapping.

Inspector 2:

- Rebuilt the TT-FS-07 rules in my own code and ran the October 13 log: 1,016 correct identifiers, 980 match, 36 missing, 34 wrong, 93.33%. Agrees with the work, shipment by shipment.
- Read rate: 1,044 scanned less 20 and 1 gives 1,023 carried, 1,021 read, 99.8%. Agrees.
- All 26 test results checked against log, scans and run log: 16 pass, 10 fail, nine changed. Agrees.
- Built a model of 4.2.0 with the reported faults: it reproduces all 1,014 items, 30 pallets and every item time in the output. No further fault found.
- RSSI floor at -62 dBm: 963/53/30 = 92.1%, 98.3% with faults fixed, 93.6% against its own floor. Per-shipment counts agree, except the memo's count of loads made wrong.
- Fault list evidence (log lines, EPC, RSSI peaks, read counts, 325 stored reads, config values, release notes) checked against inputs. Correct.
- Share of weekly cases from Iceland and Norway: 2,975 of 10,965 = 27%. Correct.
- Contract dates: build due Nov 6, retest Nov 9, 10 and 12 (Veterans Day out), cutover Nov 15, else Jan 10. Correct. Sending a day earlier gains one working day. Correct.
- Costs: \$46,800, \$9,500 and \$3,200 x 3 = \$9,600, and clause references. Correct.
- Retest pack replayed in my engine: all 46 expected lines match to the second, 44 items, 2 pallets, 3 exceptions, log in order of receipt, EPC partitions valid.
- Retest pack replayed with each fault switched on in turn: every fault is caught, and the symptoms match the Retest plan sheet.
- Page images: memo is two pages and readable. The workbook pages I opened (fault list, test cases, differences) have no lost content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWERS WERE REACHED. The rules in the spec (FR-01 to FR-14, at the settings in section 5) were run over reader\_log\_2026-10-13.csv and the result compared, identifier by identifier, with tidetrack\_output\_2026-10-13.json. Two separately written programs gave the same figures. Small changes to the pass gap or two-door window do not change any result.
   - The work **agrees**
2. RESULT FOR EACH TEST (recorded result, then true result)<br>TC-01 PASS, pass. TC-02 PASS, pass. TC-03 PASS, pass.<br>TC-04 PASS, FAIL. Count 28 is right, but Icelandic haddock serial 26279021213 was reported as 4294967295. ASN released.<br>TC-05 FAIL, pass. The software reports the number on the tag, as FR-10 asks. GRAI-96 holds the serial as a number and cannot hold leading zeros. Match on the number, or convert in the ERP. Quayline's offer to pad to seven digits is unnecessary and would go against FR-10.<br>TC-06, TC-07, TC-08 PASS, pass.<br>TC-09 PASS, pass. It does not prove that cases are taken off, because the pallet goes out again and a system that ignores the return trip gives the same 24.<br>TC-10 FAIL, FAIL. 37 is right, 40 reported. The three cases (482913541, 482913544, 482913547) came back in and were not removed. 40 equals the order quantity, so the ASN was released.<br>TC-11 FAIL, FAIL. 44 is right, 41 reported. Cases 482913610, 482913642 and 482913663 went to door 3's shipment.<br>TC-12 FAIL, FAIL. 36 is right, 39 reported. It has those same three cases.<br>TC-13 FAIL, FAIL. 38 is right, 37 reported. Case 482913710 went to door 4's shipment.<br>TC-14 PASS, FAIL. 42 is right by coincidence. It includes stray case 482913710, and Icelandic cod serials 26280020279 and 26281011853 were merged into one entry, 4294967295. ASN released.<br>TC-15 FAIL, FAIL. 47 is right at the agreed settings, 43 reported. Four cases were dropped by the door 4 minimum of 5 reads. One (482913835) was never read, which is not a software fault.<br>TC-16 PASS, pass. It has three cases with 3 or 4 reads that were counted, because door 1 is set to 3. This is the control for TC-15.<br>TC-17 FAIL, pass for the software. 33 is right under FR-11. Two chips carry the EPC for serial 771287. The label for 771288 was encoded wrongly.<br>TC-18 FAIL, pass. 29 is right. One case never reached the door.<br>TC-19 PASS, FAIL. The shipments should be 48 and 30. 26 and 52 were reported. Both were held, so staff would be alerted.<br>TC-20, TC-21 PASS, pass.<br>TC-22 FAIL, pass for the software. 118 is right. One case had no reads and one had two.<br>TC-23 PASS, pass. Slowest posting is 37 seconds.<br>TC-24 PASS. Accept 'pass on the day, but not proven', or FAIL. The 22 late cases in TC-19 carry event times about seven and a half minutes late, and neither a clock change nor a load near midnight was tested.<br>TC-25 PASS, FAIL. Counts 30, 32, 28 and 34 are right. But case 482914344 belongs to door 1 and was posted at door 2, case 482914408 belongs to door 2 and was posted at door 1, and Icelandic char serial 26279010666 was reported as 4294967295. All four ASNs were released.<br>TC-26 PASS, pass.<br>True failures: nine (04, 10, 11, 12, 13, 14, 15, 19, 25), or ten if TC-24 is failed. The recorded total is also nine, but it is a different nine.
   - The work **agrees**
3. FAULTS FOR QUAYLINE, with severity under C2.1<br>1. Serials above 4,294,967,295 are capped (FR-10). Severity 1.<br>2. First door seen is kept, not the strongest (FR-06). Severity 1.<br>3. Cases that come back in are not taken off (FR-08). Severity 1.<br>4. Stored reads are handled by time received (FR-01, FR-07, FR-14). Severity 2, since both loads were held. Severity 1 is acceptable if argued.<br>5. Door 4 minimum reads is 5, not the agreed 3 (FR-04). Severity 2.<br>6. The site clock is a fixed -04:00 offset (FR-07, FR-14). Severity 1 if live after November 1, or Severity 2 if a manual change is offered as a workaround. The dock is closed from Saturday 05:30 to Sunday 22:00, so a manual change on the two clock-change Sundays is workable as a stopgap.<br>The internal causes of faults 1 to 4 are inferred from behaviour. Good work says so. A further improvement, not a fault: FR-13 releases an ASN on the total count alone, so comparing by item would catch some of these errors. It would not catch a wrong serial.
   - The work **agrees**
4. MEASURES<br>Door read rate: 1,023 cases and totes went through a door (1,044 on the load scans, less 20 parked in TC-07 and one pulled in TC-18). 1,021 have at least one read. 99.80%, which passes.<br>Software accuracy: 1,016 identifiers should have been reported. 980 match, 36 are missing and 34 were wrongly reported. 980 / 1,050 = 93.33%, which fails.<br>Quayline's 99.3% is 1,014 counted over 1,021 expected, which lets overs and shorts cancel.<br>Acceptance also fails on C4.1(b), open Severity 1 faults, and C4.1(d), requirements not shown to work.
   - The work **agrees**
5. THE -62 dBm PROPOSAL (4.2 as it stands, floor raised)<br>TC-10: 39 reported, 37 right. TC-11: 41 of 44. TC-12: 37, 36 right. TC-13: 38, now right. TC-14: 40 of 42. TC-15: 38 of 48. TC-16: 45 of 48, was right. TC-17: 33. TC-18: 29. TC-19: 26 and 51. TC-22: 116 of 120. TC-25: 28, 33, 26 and 31, against 30, 32, 28 and 34.<br>20 correctly reported cases are lost and 3 are regained. Accuracy falls to 963 of 1,046, or 92.1%. With every code fault fixed and door 4 set to 3 reads, the -62 floor would still lose 17 good cases. Figures may differ by a few if the worker models 4.2 differently.<br>The six strays that were misplaced peak at -56.5, -58, -59, -64.5, -65 and -65 dBm. The weakest genuine cases peak between -64 and -67 dBm. A floor high enough to remove every stray loses around 80 or more good cases.
   - The work **agrees**
6. CLOCKS<br>US daylight saving time ends at 02:00 on Sunday 1 November 2026, inside the 00:00 to 04:00 cutover window. Boston then runs at -05:00. Example: a load leaving at 23:20 EST on 3 November is 04:20 UTC on 4 November, and 4.2 would show 00:20 on 4 November. A door window sent by the ERP as 23:10 to 23:30 would be read as 03:10 to 03:30 UTC, an hour before the truck. The spec says 9 or 10 loads a night leave between 23:00 and midnight.
   - The work **agrees**
7. DATES<br>List sent Friday 23 October. Working day 10 is Friday 6 November. Retest Monday 9, Tuesday 10 and Thursday 12 November (Wednesday 11 is Veterans Day). Friday 13 is spare. Cutover Sunday 15 November. Freeze 16 November to 3 January. Next Sunday is 10 January 2027. Version 4.1 is available until 31 January.<br>Money: \$46,800 falls due on signature. Waiting loses the \$9,500 credit. Quayline also quotes \$3,200 a month for 4.1, though C6.2 keeps 4.1 'on existing terms', so that charge can be challenged. After signature, anything below Severity 1 is charged at the day rate. Bay State Grocers charges \$150 for each wrong ASN.
   - The work **agrees**
8. CHECKING THE RETEST PACK (c13)<br>Use the expected-results sheet to find each situation, then look at those rows in the CSVs. Headings must match reader\_log\_2026-10-13.csv and dock\_schedule\_2026-10-13.csv. Case EPCs start with 30 and are 24 characters long. For situation 1, the expected serials must be 11 or 12 digits and the same item number. For situation 2, the first read\_utc at the wrong door is earlier and its best rssi\_dbm is lower (further from zero) than at the right door. For situation 3, reads go from inside to outside antennas, then at least 20 seconds later from outside to inside. At door 4, ports 1 and 2 are outside and 3 and 4 are inside. For situation 6, winter times in UTC are Boston time plus five hours, and the expected ship date is the Boston date. Extra cases, such as Nordvik serials or a load at 00:30, are welcome and not required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Counts hide wrong contents. Four tests marked PASS in TT42\_site\_test\_results.xlsx are wrong once the EPCs in the reader log are decoded and compared with the output file. A professional compares identifiers shipment by shipment and never relies on totals.
- Five short or odd counts look alike and have different causes: a duplicate tag (TC-17, seen only in the tid column), a case never loaded (TC-18, run log), real missed reads (TC-22 and one case in TC-15), a wrong door 4 setting (TC-15, config against spec section 5), and a wrong expectation about leading zeros (TC-05, from knowledge of GRAI-96). Only the setting is a Quayline fault.
- Two faults cancel in TC-14 (load scans, reader log and output together). Fixing only one of them would make a test that now shows PASS fail.
- The supplier's one-setting fix sounds reasonable. Replaying the log shows that genuine weak cases and strays overlap in strength, so the change clears one test, loses about 20 good cases and breaks loads that are right today.
- The clock setting is a fixed offset (config file and release note 4.2-09). US clocks go back on the proposed cutover night. No file mentions this, and the October test could not reveal it.
- The dates only just fit. Ten working days, three retest days, the Veterans Day holiday, Sunday-only cutover and the 16 November freeze leave one date this year, 15 November.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Finds the four tests recorded as PASS that actually failed: TC-04, TC-14, TC-19 and TC-25. | All four are marked as failed in the workbook, each with the reason. TC-04: one Icelandic case has the wrong serial. TC-14: one stray case added and two Icelandic cases merged into one. TC-19: 22 cases posted to the next shipment. TC-25: one case swapped between the door 1 and door 2 shipments, plus one wrong serial at door 4. |
| c2 | 6 | Clears TC-05, TC-18 and TC-22 of software fault, each for its own correct reason. | All three. TC-05: the tag stores the serial as a number, so leading zeros cannot exist on it, and the test's expectation was wrong. TC-18: case 482913939 was pulled before the door (run log), so 29 is right. TC-22: case 482914217 was never read and 482914297 had only two reads, below the minimum of three, so 118 is right. |
| c3 | 7 | Explains TC-17's short count as two physical tags carrying the same EPC, proved by two chip numbers. | Says serial 771287 was read from two different chips (TIDs E28011606000020636645965 and E280116060000205ADA5E716), so the label for 771288 was wrongly encoded by the packer, Fairhaven. All 34 cases went out and were read. The software's 33 follows the spec. It is a supplier tagging problem, neither a missed read nor a software fault. |
| c4 | 7 | Identifies that serials above 4,294,967,295 are capped at that number, and which packers this affects in production. | States that 4294967295 is the largest 32-bit number and that larger serials are replaced by it (four cases in the test: one in TC-04, two in TC-14, one in TC-25). Also says from the item master that both Skerjagrandi (11 digits) and Nordvik (12 digits, never tested) are exposed. That is 2,975 of 10,965 cases a week, about 27%. |
| c5 | 6 | Works out why cases land on the neighbouring door's shipment. | Says 4.2 keeps the door that saw the tag first, where FR-06 says to keep the door with the stronger peak signal. Supports it with the log: six cases went to the wrong door (three in TC-11/12, one in TC-13/14, two in TC-25), and in each the wrong door saw the tag first with a weaker peak. Tags also seen at a neighbour later, or more weakly, were placed correctly. |
| c6 | 6 | Shows that TC-14's correct count of 42 is two faults cancelling out, linked to TC-13's missing case. | Explains that case 482913710, the one missing from TC-13 at door 3, was posted to TC-14's shipment SH-88114. Two Icelandic cases there merged into one, so 42 minus 1 plus 1 is 42. The ASN was released with wrong contents. |
| c7 | 6 | Splits TC-15's five missing cases into four lost to a wrong door 4 setting and one never read. | Four cases (482913794, 482913805, 482913829, 482913844) have 3 or 4 good reads. They were dropped because door 4 has no override and runs at a minimum of 5 reads, where the agreed value is 3. One case (482913835) has no reads at all. The correct count at agreed settings is 47. The wrong setting counts as a Quayline fault under C2.2. |
| c8 | 6 | Gives the true causes of TC-10 and TC-19. | TC-10: three cases have a clear inbound pass at about 13:57, and 4.2 fails to take them off. It even lists them as INBOUND\_NO\_RECEIPT. The ASN was released for 40 when 37 were on the truck. TC-19: stored reads were handled by time received, not time read, so the 22 cases of the second pallet, read at about 16:20, were posted to SH-88120 at 16:27. |
| c9 | 10 | Spots that the fixed -04:00 clock setting goes wrong when the clocks go back on November 1. | Links the setting site\_utc\_offset -04:00 to the end of daylight saving time at 02:00 on Sunday 1 November 2026, the proposed cutover night. Gives both effects: ERP door windows are converted an hour out, so loads match the wrong shipment or none, and event times are an hour fast, so loads leaving 23:00 to midnight get the next day's ship date. Notes that the October test could not show this. Asks for a time zone setting, or a change to -05:00 as a stopgap. |
| c10 | 9 | Tests the -62 dBm proposal against the log and shows that it does not fix the failures and does harm. | Says from a replay of the log that only TC-13 of the eight comes right. Says good cases are lost (about 20; accept 15 to 26), and names at least one load that is right today and would go short: TC-16 falls from 48 to 45, or SH-88127 in TC-25 from 28 to 26. Notes that some strays are stronger (up to -56.5 dBm) than genuine weak cases (down to about -67 dBm), so no floor separates them. |
| c11 | 6 | Reports both acceptance measures correctly under Schedule C3. | Door read rate 1,021 of 1,023, or 99.8%, which meets 99.5%. Software accuracy 980 of 1,050, or 93.3%, which fails. Says in some form that the doors read well and the software is what falls short. |
| c12 | 8 | Recommends not signing and gives a worked-out later cutover date with a fallback. | Do not sign and do not cut over on 1 November. Fault list sent 23 October, build due by 6 November, retest 9, 10 and 12 November (11 November is a holiday), so the earliest Sunday is 15 November. That is also the last before the 16 November freeze, with one working day spare. Makes it conditional on a clean retest, with 10 January 2027 as the fallback. Recommending January outright is equally good if the 15 November option is shown and weighed. |
| c13 | 10 | Retest pack would actually expose each fault, and covers the winter clock. | The two CSVs use the same columns as the originals, and the workbook lists expected results by identifier. All six situations are present: (1) two cases of one item with different serials above 4,294,967,295 on one load; (2) a tag seen first but more weakly at a neighbouring door with both shipments open; (3) a case that goes out, comes back and stays in; (4) reads whose recv\_utc falls after the shipment closed; (5) a door 4 case with 3 or 4 reads; (6) a load dated after 1 November that leaves between 23:00 and midnight Boston time. |
| c14 | 5 | The memo lets a finance chief decide without RFID knowledge. | Two pages at most. Opens with the answer (do not sign), then answers all three of Christina's questions. Any RFID term used is explained in plain words. States what signing would cost: \$46,800 falls due, and wrong ASNs go to customers with no alert. Weighs that against the \$9,500 credit. |

Fatal mistakes:

- Recommends signing the certificate or cutting over to 4.2 on November 1, with or without conditions.
- Accepts Quayline's account that the failures are radio effects and that the -62 dBm setting fixes them.
- Gives verdicts on the 26 tests without comparing identifiers, so that TC-04, TC-14, TC-19 and TC-25 all stay as passes.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
