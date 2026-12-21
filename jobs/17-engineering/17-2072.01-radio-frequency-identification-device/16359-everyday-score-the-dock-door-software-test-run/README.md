# Score the dock door software test run

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Radio Frequency Identification Device Specialists](../README.md) › everyday assignment for O\*NET task 16359

> **O\*NET task:** Test radio frequency identification device (RFID) software to ensure proper functioning.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check an RFID dock door software build against its lab test data, record 26 test results, log the defects and recommend whether to release it. |
|:---|:---|
| Employer (invented) | Cosumnes Returnable Packaging, Sacramento, CA |
| To hand over | Completed test script workbook (Excel) with results, defect log and release summary |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tammy Berry <tammy.berry@cosumnesreturnables.com>  
> **To:** Jacqueline Hussain <jacqueline.hussain@cosumnesreturnables.com>  
> **Cc:** Tuan Yang; Billy Snyder  
> **Date:** Thursday, June 11, 2026, 8:06 AM  
> **Subject:** DockLine 5.3.0-rc2 lab results
>
> Good morning Jacqueline,
>
> Billy and Selam finished the lab runs on DockLine 5.3.0-rc2 yesterday, and Billy has the files together for you. Please score the runs and complete the test script, so we know whether this build is fit to go on doors 1 to 12 this weekend.
>
> Attached:
>
> - your test script, TS-DD-014 rev 6, with the defect log, the tag list and a blank summary
> - the functional spec and Tuan's release notes
> - Billy's run sheet
> - the raw reads, the app log and the CrateHub event export for both days
>
> What I need back is the one workbook (.xlsx), filled in:
>
> - **Test Cases:** the actual result, status and evidence for all 26 cases.
> - **Defect Log:** the four rc2 fixes marked with their retest result, and any new defects written up well enough for Tuan to reproduce them without asking you.
> - **Summary:** the release criteria, what is still open and your recommendation. Pamela will read only this tab, so please write it for someone who runs docks, not software.
>
> Pamela and I decide at 9:00 tomorrow, so the end of today would be perfect. If the answer is "not yet", that's fine. I would much rather hear it from you now than from the dock crew on Monday.
>
> Thank you for this. I know rev 6 was a lot of work, and I'm glad we have it for this one.
>
> Warmly,  
> Tammy
>
> Tammy Berry  
> Automation and Tracking Manager  
> Cosumnes Returnable Packaging, Sacramento, CA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DockLine\_5.3.0-rc2\_release\_notes.txt](inputs/DockLine_5.3.0-rc2_release_notes.txt) · text, 1 KB
- [FS-DD-003\_DockLine\_Functional\_Spec\_v5.3.pdf](inputs/FS-DD-003_DockLine_Functional_Spec_v5.3.pdf) · PDF, 7 KB
- [Lab\_run\_sheet\_D99\_June\_9-10.docx](inputs/Lab_run_sheet_D99_June_9-10.docx) · Word document, 38 KB
- [TS-DD-014\_rev6\_DockLine\_5.3.0-rc2.xlsx](inputs/TS-DD-014_rev6_DockLine_5.3.0-rc2.xlsx) · Excel workbook, 29 KB
- [cratehub\_test\_events\_export\_20260610.json](inputs/cratehub_test_events_export_20260610.json) · JSON data, 41 KB
- [dockline\_D99\_app\_20260609-10.log](inputs/dockline_D99_app_20260609-10.log) · log, 22 KB
- [reader\_FX-D99\_raw\_reads\_20260609-10.csv](inputs/reader_FX-D99_raw_reads_20260609-10.csv) · CSV table, 655 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TS-DD-014\_rev6\_DockLine\_5.3.0-rc2\_results.xlsx](output/TS-DD-014_rev6_DockLine_5.3.0-rc2_results.xlsx) · Excel workbook, 35 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Tammy,
>
> My recommendation is **not yet**: keep doors 1 to 12 on 5.2.4 this weekend. The completed workbook opens on the Summary tab for Pamela.
>
> Of the 26 cases, 19 pass, 6 fail and 1 was not run. Five of the six failures are P1 cases. TC-26, the 5,000-event buffer test, was not run because the event generator is at Lathrop until June 22.
>
> **Two faults would each stop the release on their own:**
> - **DEF-240, an unwashed crate can ship.** If a load is short and also carries a hold crate, the light shows amber instead of red, the horn stays off and the shipment goes out.
> - **DEF-241, 2026 crates get the wrong serial number.** All ten in the test were recorded wrong, on a green light.
>
> **Three more are Sev 2:**
> - **DEF-236:** slow inbound pallets are still read as outbound. This fix did not work, so I reopened it.
> - **DEF-239:** crates read at exactly the -62.0 dBm limit are dropped from the shipment.
> - **DEF-242:** loads stored during a CrateHub outage get the time the link came back, not the time they left.
>
> There is also a Sev 3 (DEF-238): the time zone offset is an hour off. The other three rc2 fixes, DEF-231, DEF-234 and DEF-235, passed and are closed.
>
> **Two questions for Tuan:**
> 1. Does 5.2.4 record the 2026 crates correctly? This test did not cover it, and those crates may already be moving through doors 1 to 12.
> 2. Does the wash-hold check use the same shortened serial? If so, a 2026 crate on hold could pass on green. No 2026 crate in the test was on hold, so we don't know.
>
> **Two gaps in the script to close before the next build:** a hold crate on an over-count load, and a hold crate while CrateHub is down. Neither has been tested.
>
> I dated the new defects June 11. "Results entered by", the date entered and the sign-off lines are blank for the people signing. I also changed the Summary tab to print in portrait so it reads better on paper.
>
> Files are in output/:
> - TS-DD-014_rev6_DockLine_5.3.0-rc2_results.xlsx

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

- **Nothing**. All 26 tests are scored and match the raw scanner data when recalculated. The faults are documented clearly enough to reproduce, and the summary gives managers a plain, well-supported "do not release". Only names and dates remain for signing.
- **Nothing** (counts). All 26 results are filled in and agree with the raw scanner data, log and event records. Every fault is found and clearly described, and the one-page summary gives a plain, well-supported "do not release".
- **Nothing**. All 26 tests are scored, and the results match the raw scanner data when recalculated. The faults are written up so the developer can repeat them, and the summary gives managers a clear, well-supported "do not release".

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 26 cases are scored correctly against the raw tag reads, and the six faults are written up clearly enough to reproduce. The "do not release" advice is sound and in plain dock language. No mistakes were found.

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
| What it does best | It finds every hidden fault by checking raw reads against the events, then writes each up so the developer can replay it without asking. | It finds all six real faults in the raw data, including the truncated serials and the exact-threshold reads, and documents each so the developer can reproduce it. | It catches every hidden fault, including the exact-threshold reads and cut-off serials, and proves each with session, time and replay details the developer can use. |
| What holds it back | Evidence and defect cells are dense, and "results entered by" and the date are left blank for the tester to complete. | The "results entered by" name and date are left blank without a note, and some evidence cells are dense to read. | The "entered by" name and date are left blank, and the evidence and defect cells are dense to read. |
| Why this grade | All 26 cases are scored with traceable evidence, and subtle faults many testers would miss are caught. The summary tells a dock manager plainly not to release, why, and what must happen next. | All 26 cases are scored with traceable evidence, subtle faults hidden behind green lights are caught, and the summary gives a dock manager a clear "do not release" with reasons and next steps. | All 26 cases are scored, and the read counts and directions I recalculated from the raw data match. Defects can be reproduced as written, and the summary gives a dock manager a clear, justified "do not release". |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the runs from the raw tag reads, log and event export, and the results match. All 26 cases are scored, the faults can be reproduced, and the one-page summary gives a clear, justified "do not release".
- **Nothing** (counts). All 26 results match the raw reads, app log and event export when recalculated. The faults are written up so the developer can replay them, and the summary gives a clear, well-supported "do not release" in plain language.
- **Nothing**. All 26 cases are scored and match the raw reads, log and event export when recalculated. The defects can be reproduced from the write-ups, and the summary gives the operations director a clear, well-supported "do not release".

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook scores all 26 tests correctly against the raw data, writes up each fault so the developer can reproduce it, and gives the dock director a clear, well-supported "do not release". No mistakes were found.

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
| What it does best | It scores all 26 cases correctly against the raw reads and traces each hidden fault to a likely cause the developer can reproduce. | It catches every hidden fault from the raw data, including two reads exactly at the signal limit, and gives the developer replayable evidence. | It scores all 26 cases correctly against the raw reads and traces each fault to a cause the developer can replay. |
| What holds it back | Some defect log and evidence cells are dense, and print very small on the landscape pages. | Defect Log cells are dense and print very small, and the tester's name and entry date are left blank. | The risk that new crates are already misrecorded on today's live software appears only in the message, not on the tab Pamela reads. |
| Why this grade | My recheck of the raw reads and events matched its results. It catches faults that many testers would miss, gives a clear "do not release" in plain dock language, and raises useful follow-up risks. | All 26 cases are scored with traceable evidence, and no mistake that matters was found. The "do not release" advice is clear to a dock manager, and it raises risks many testers would miss. | My recount of the raw data matched its read counts and travel directions. It catches every hidden fault, follows the scoring rules, gives a clear "do not release" in dock language, and raises useful follow-up questions. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 22 sessions from the raw reads (8,300 reads) using FR-02, FR-03 and FR-04. Read, tag, filtered, rejected and accepted counts match the log everywhere except S004120, as the work reports.
- Scored all 26 cases independently: 19 Pass, 6 Fail (TC-06, 09, 16, 17, 22, 24), 1 Not Run (TC-26). All statuses match the submission.
- TC-09: 37 crates qualify and the event lists 35. B12 and B27 each have a read at exactly -62.0 dBm, and no other session has such a read. DEF-239 is right.
- TC-16: S004127 log order, AMBER light, horn off and published event with H01 confirmed. Sev 1 fits the script's definition.
- TC-17: mean read times are YARD 14:41:08.913 and WH 14:41:13.557, so direction is IN by 4.64 s. The first qualifying read is D03 on antenna 2. Reopening DEF-236 is right.
- TC-22: decoded C15 to C24 and all ten serials in the event equal the true serial mod 2^32. The listed pairs match, and the printed labels agree with the EPCs.
- TC-23 and TC-24: three buffered events arrived once each and in order. eventTime is late by 15:01, 10:53 and 6:44, as stated.
- TC-05: recomputed publish times for the 13 link-up events, range 0.603 to 4.120 s, as stated.
- TC-06: offset is -08:00 on all 16 events, where June in Sacramento should be -07:00. The report times do print one hour early.
- TC-01, 19, 20, 21 and 25: session close, repeat-pass, back-to-back and alarm timings recomputed and all match.
- Defect numbering, severities, closed and reopened statuses and retest runs checked against the Cover rules. All are consistent.
- Summary formulas are intact and give 11/5/0/0 for P1 and 8/1/0/1 for P2. 25 of 26 cases run is 96%, and the three criteria answers are right.
- Compared the workbook cell by cell with the original script. Only result fields were filled in, and no source text or tags were altered.
- Rendered the Defect Log pages and viewed the Summary page. No text is cut off, and the Summary prints on one portrait page as the message says.
- Checked the claims in message.md against the workbook and inputs. They agree, and the blank sign-off fields are disclosed.

Inspector 2:

- Decoded every GRAI-96 and SSCC-96 tag with own code and compared the GRAI tags with their printed labels: all agree, including the 12-digit serials on C15 to C24.
- Applied the FR-03 read rule to the raw reads for all 21 closed sessions: accepted and rejected counts match the log everywhere except S004120 (38 and 9, against 36 and 11 logged), as reported in TC-09 and DEF-239.
- Compared childEPCs in all 16 events with the raw reads: they match except run 03 (B12 and B27 missing) and run 15 (ten wrong serials), as reported.
- Checked the foil tags one by one: B12 and B27 each have one read at exactly -62.0 dBm and qualify, B19 qualifies, and B08, B31 and B36 do not. No other session has a read at -62.0.
- Recalculated FR-04 mean times: run 11B is IN by 4.64 s but logged OUT, run 12 is 0.13 s apart, and all other sessions are right.
- Checked the first-read explanation for DEF-236 against first WH and first YARD reads in every session: it fits, including run 12.
- Run 10 log order is COUNT\_SHORT, AMBER, SANITATION\_HOLD, published, with H01 in the event: DEF-240 and Sev 1 are correct.
- All ten serial pairs in DEF-241 equal the true serial modulo 2^32, and all are in the event export.
- Recalculated publish latency: 13 live events, 0.603 to 4.120 s, so the TC-05 pass is right.
- Recalculated buffered event times: late by 15:01, 10:53 and 6:44, each event sent once and in order, so the TC-23 pass and TC-24 fail are right.
- All 16 events carry offset -08:00, where Sacramento in June is -07:00: the TC-06 fail and Sev 3 are right.
- Checked repeat-pass, back-to-back, session-close and reader-offline timings against the log: 5:58, 12:09, 4.6 s, 3.005 s, 21.0 s and 17.6 s are all right.
- Summary formulas are intact and give 11/5/0/0 for P1, 8/1/0/1 for P2 and 19/6/0/1 overall. The three release criteria are answered correctly (25 of 26 is 96%).
- Compared the workbook with the blank script: only the fields meant to be filled in changed, all 26 cases are scored, the four rc2 retests are marked, and new defects take the next free numbers.
- Severities agree with the definitions on the Cover tab.
- Rendered all the filled-in tabs: no text is cut off or overlapping, and the file opens on the Summary tab, in portrait, as the message says.
- Checked the message against the workbook: counts, defects and recommendation agree, and the fields left blank are disclosed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Overall result: 19 Pass, 6 Fail (TC-06, TC-09, TC-16, TC-17, TC-22, TC-24), 0 Blocked, 1 Not Run (TC-26, event generator on loan). By priority: P1 11 Pass and 5 Fail; P2 8 Pass, 1 Fail (TC-06) and 1 Not Run. 25 of 26 run is 96.2%, so the 95% criterion is met.
   - The work **agrees**
2. Recommendation: do not release 5.3.0-rc2. Two of the three criteria are not met: five P1 cases fail, and Sev 1 and Sev 2 defects are open. Doors 1 to 12 stay on 5.2.4.
   - The work **agrees**
3. TC-22 fails, Sev 1: in run 15 (session S004136) the ten 2026-lot crates C15 to C24 are published with the serial cut to its low 32 bits (serial mod 4,294,967,296). Example: C15 260400036995 became 2701999235. The other 14 crates are right and the light was green, so the dock sees nothing wrong.
   - The work **agrees**
4. TC-16 fails, Sev 1: in run 10 (S004127) COUNT\_SHORT (39 of 40) and SANITATION\_HOLD on H01 (serial 4856695) were both logged, but the light was AMBER with no horn and the shipping event was published with the unwashed crate in it. It should be RED, horn on, event withheld. A hold alone (run 09) works.
   - The work **agrees**
5. TC-17 fails, DEF-236 reopened, Sev 2: in run 11B (S004129, not void run 11) the WH mean read time is about 4.6 s later than the YARD mean, so the direction is IN. DockLine logged OUT, NO\_ORDER, RED, and sent no receiving event. The first qualifying reads are on antenna 2, so it still acts as if the first read decides.
   - The work **agrees**
6. TC-09 fails, Sev 2: in run 03 (S004120) 37 crates meet the read rule but the event has 35. B12 and B27 are left out; each needs a read at exactly -62.0 dBm to qualify, so the software tests for above the threshold, not at or above. B08, B31 and B36 are rightly left out and B19 is rightly in.
   - The work **agrees**
7. TC-24 fails, Sev 2: the three run 16 events (S004137, S004138, S004139) were sent once and in order, but eventTime is the sending time (about 11:10:10 local), not session open (10:55:08, 10:59:17, 11:03:26). They are late by about 15:01, 10:53 and 6:44, which shifts the start of rental days. TC-23 passes. TC-06 fails, Sev 3: eventTimeZoneOffset is -08:00 on every event, but Sacramento in June is -07:00. The UTC eventTime is right for events sent with the host link up.
   - The work **agrees**
8. Retests of the four rc2 fixes: DEF-231 (TC-07), DEF-234 (TC-23) and DEF-235 (TC-13) pass and close; DEF-236 (TC-17) fails and reopens. The five new defects (TC-06, TC-09, TC-16, TC-22, TC-24) are numbered DEF-238 to DEF-242. DEF-233 stays deferred at Sev 4.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
