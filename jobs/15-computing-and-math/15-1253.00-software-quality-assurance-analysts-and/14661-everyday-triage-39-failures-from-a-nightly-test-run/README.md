# Triage 39 failures from a nightly test run

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14661

> **O\*NET task:** Perform initial debugging procedures by reviewing configuration files, logs, or code pieces to determine breakdown source.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Trace each failed test from a freight software nightly run to its source using logs, configuration files and code changes, then fill in the triage workbook. |
|:---|:---|
| Employer (invented) | Shades Valley Motor Lines, Birmingham, AL |
| To hand over | Excel triage workbook |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5.5, 5.5, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Handover: nightly triage, run of Tuesday 12 May 2026**
>
> From: Tyler Bryant, QA, Shades Valley Motor Lines, Birmingham  
> To: whoever has the nightly from today
>
> I moved to the driver app this morning. Last night was the first nightly on DockLine 4.18.0-rc2 and it went badly: 39 of 190 tests did not pass. Monday's run on rc1 had 4. I have not started on it.
>
> Find out what broke each one. Hand back `triage_2026-05-12_rc2.xlsx`, filled in to the same layout as Monday's `triage_2026-05-11_rc1.xlsx` (the Routing tab stays as it is). Julia Wheeler takes it into the 14:00 triage call, and the people on the Routing tab work straight from it.
>
> In the folder:
>
> - `results_2026-05-12.xml`: test results
> - `dockline-app_2026-05-12.log`: application log, from the deploy to the end of the run
> - `deploy_2026-05-11.log`: Monday evening's deploy
> - `dockline-qa_rev40.yaml`, `dockline-qa_rev41.yaml`: QA config under rc1 and rc2
> - `rc1_to_rc2.patch`: every code change between the two builds
> - Monday's triage workbook
>
> How I keep it, and how I want it kept:
>
> - One row per test that failed or errored. No grouping, no "various".
> - A source is the thing that has to be corrected, not the message the test printed. Forty tests do not mean forty sources.
> - If a test would still fail after its source is corrected, put the second source under Also.
> - Evidence is a file and a line, a config key or a request ID. Someone should be able to open it and see it.
> - "Correct before rerun" is the actual change: which key, which value, which line, which script.
> - Where the files only point to a source and do not prove it, say so in that row and say what would settle it.
> - If a source would follow the build into production, say so and copy Wanda Snyder.
>
> Do not correct anything yourself. QA stays as it is until the call.
>
> Tyler

Files that came with it ([all of them as text](inputs-as-text.md)):

- [deploy\_2026-05-11.log](inputs/deploy_2026-05-11.log) · log, 3 KB
- [dockline-app\_2026-05-12.log](inputs/dockline-app_2026-05-12.log) · log, 170 KB
- [dockline-qa\_rev40.yaml](inputs/dockline-qa_rev40.yaml) · YAML, 1 KB
- [dockline-qa\_rev41.yaml](inputs/dockline-qa_rev41.yaml) · YAML, 2 KB
- [rc1\_to\_rc2.patch](inputs/rc1_to_rc2.patch) · PATCH file, 11 KB
- [results\_2026-05-12.xml](inputs/results_2026-05-12.xml) · XML, 78 KB
- [triage\_2026-05-11\_rc1.xlsx](inputs/triage_2026-05-11_rc1.xlsx) · Excel workbook, 32 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [triage\_2026-05-12\_rc2.xlsx](output/triage_2026-05-12_rc2.xlsx) · Excel workbook, 15 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> I've filled in `triage_2026-05-12_rc2.xlsx` in Monday's layout, with the Routing tab unchanged. The 39 tests come down to nine sources: seven new, and two known (DKL-2240 and DKL-2256).
>
> | Ref | What broke | Tests | Route to |
> |---|---|---|---|
> | S1 | Migration 0187 was skipped, so every appointment booking fails | 7 | Lisa Stone, copy Wanda Snyder |
> | S2 | The fuel table key was renamed in rc2 but not in rev 41, so the wrong fuel table is used | 8, plus 2 under Also | Wei Thomas, copy Wanda Snyder |
> | S3 | Weights exactly on a break are rated one break too low | 6 | Daniel Griffin, copy Wanda Snyder |
> | S4 | The business time zone was changed to UTC, so evening dates move to the next day | 4 | Wei Thomas |
> | S5 | The AS2 partner stub's certificate expired Monday evening | 7 | Wei Thomas |
> | S6 | Two pickup payload files carry a fixed date of 11 May | 4 | Billy Turner |
> | S7 | The nightly backup overlapped the Atlanta manifest report | 1 | Wei Thomas |
> | S8 | DKL-2240, consignee name cut on the BOL | 1 | Anita Sims, copy Wanda Snyder |
> | S9 | DKL-2256, ZIP 351 loaded against Huntsville | 1 | Lisa Stone |
>
> **For the call**
> - **Production:** S1, S2 and S3 would follow 4.18 into production. Appointment bookings would fail, and customers would be overcharged for fuel and at break weights. The S1 and S2 production effects are inferred, because no production config or schema is in the folder. S8 also ships with 4.18, as already planned.
> - **Rerun:** S1 and S3 need a new build. Once everything is corrected, DOC-006 and TRM-002 will still fail.
> - **Two sources:** BIL-010 and RAT-030 need both S2 and S3 corrected.
>
> **Not proven**
> - **S7:** the timing fits, but a pass on the rerun won't prove it. Correcting S5 shortens the run, so it should finish before the backup starts. The row gives the check that would settle it.
> - **S6:** the payload files aren't in the folder. The date comes from the error message, so Billy should open them to confirm.
> - **BIL-013:** it may also meet S2. The rest of that test isn't in the folder.
>
> "Triaged by" is blank for you to fill in. I put today's 14:00 call under "Sent to triage call". I corrected nothing in QA.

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

- **Nothing**. All 39 failures are listed and traced to nine causes. The evidence I checked holds, and fixes, owners and production risks are clear. The blank "Triaged by" box changes nothing anyone would do.
- **Nothing** (counts). All 39 failures are listed and traced to nine causes that match the logs, settings and code changes. Fixes are specific, go to the right people, and doubts are stated. The blank name field changes nothing anyone does.
- **Nothing**. All 39 failed tests are listed and traced to nine causes, and the evidence I checked matches the logs. Each cause has an owner and an exact fix. The blank "Triaged by" name changes nothing anyone does.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Triaged by" field on the Run tab is blank, and nothing says it still needs a name. Monday's workbook, the model to follow, names the person there. *(missing)*

The verdict: All 39 failed tests are traced to the right nine causes, with log references that check out, workable corrections and the right people named. The one unproven cause is clearly marked as such. The only slip is a blank \"Triaged by\" field.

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
| What it does best | Traces all 39 failures to nine correctable sources, with exact log lines, precise fixes, second causes and clear production warnings. | It traces all 39 failures to nine correctable sources, with checkable line references, second sources worked out in figures, and production risks flagged. | Traces all 39 failures to nine real sources, each with log lines, exact corrections, second causes and production risk spelled out. |
| What holds it back | Some Sources cells are packed with long text that is slow to scan in a call, and "Triaged by" is blank. | The explanation cells on the Sources tab are long and dense for a live call, and the "Triaged by" name is left blank. | Some Sources cells are long and dense to read in a live call, and the "Triaged by" name is left blank. |
| Why this grade | Every failed test has the right cause, checkable evidence and a specific fix sent to the right person. It catches double causes, admits the one unproven case and flags production risks. Only a blank name field and dense text detract. | Every failed test is listed, correctly explained and sent to the right person with an exact correction. It catches traps many would miss, such as hidden second causes, and admits what is unproven. Only a name is missing. | Every failed test has its own row, a correct cause and evidence that checks out. It catches hidden second causes, admits the one unproven case and flags production risks. Most testers would miss some of that. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 39 failures have their own row, and the causes I checked match the logs, settings and code changes. Corrections are specific, routing is right, production risks are flagged, and unproven points are labelled. It can go into the call.
- **Nothing** (counts). All 39 failed tests are traced to causes the files support, each with evidence, an owner and an exact correction. Unproven points and production risks are clearly marked, so it can go straight into the call.
- **Nothing**. All 39 failed tests are listed and traced to believable causes, with evidence that checks out in the logs. Fixes and owners are clear, and unproven points are marked. Only the triager's name is blank.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook correctly traces all 39 failed tests to nine causes, with log references that check out, exact corrections and the right people named. It flags what would reach production and says plainly what is not proven. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It traces all 39 failures to nine real sources with evidence anyone can open, and catches the two tests with two separate causes. | Traces all 39 failures to nine real sources with checkable line references, including two tests that need two separate corrections. | It traces all 39 failures to nine real sources, including two tests with two causes, each backed by log lines that can be opened. |
| What holds it back | Some cells on the Sources tab are dense paragraphs, so the production warnings take effort to spot during a live call. | The Sources tab packs long paragraphs into narrow cells, so it is slow to scan during a live call. | The Sources tab packs long, dense paragraphs into cells, so production warnings and settling checks take effort to find during a live call. |
| Why this grade | Every failure is correctly explained, sent to the right person and given an exact fix. It avoids the misleading clues, admits what is unproven and warns which faults would reach customers. Most professionals would miss some of this. | Every failure has a correct cause, openable evidence, an exact correction and the right owner. It separates proof from suspicion and warns which faults would reach production, more thoroughly than most testers would manage before a 14:00 call. | Every failure is correctly explained with checkable evidence and an exact correction. It catches overlapping causes, production risks and tests that pass by luck, and it admits what is unproven. Most testers would miss some of that. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 39 failed or errored tests in the results XML with the Failures sheet: same TC, test name, result and order, none missing or grouped
- Checked the Run sheet: 190 run, 151 passed, 36 failed, 3 errors, start 01:30:02, finish 02:16:36 (start plus 2794 s), 9 sources. All correct
- Counted tests per source (7, 8, 6, 4, 7, 4, 1, 1, 1 = 39): the Failures sheet, Sources sheet and message agree
- Opened the cited app log lines, request IDs and message IDs, plus deploy log line 30, XML line 722, the YAML lines and the patch lines: each shows what the row says
- Recalculated fuel on the ten total failures: expected totals fit 28.6%, 28.1% and 27.4% against DOE\_US 31.4%, 31.0% and 30.2%. All 63 ratings in the log used DOE\_US
- Recalculated BIL-010 and RAT-030 with one source corrected at a time: 723.51 / 947.55 and 424.78 / 517.69 are right, so both need S2 and S3
- Checked S3: bisect\_left puts an exact break weight one row low and bisect\_right corrects it. RAT-023, 025 and 027 pass only through the deficit rating, as stated
- Checked S1: 0188 was applied on 6 May, so 0187 is skipped. Renumbering to 0190 works in QA and production, and the warning about allow\_out\_of\_order is sound
- Checked S4: evening times roll over under UTC, and SHP-009 has the wrong ship date but still gives 8 June
- Checked S5: the stub certificate expired 2026-05-11T23:59:59Z, every send failed on it, and the 5 to 3 attempts change is correctly ruled out
- Checked S6: the refusal shows ready\_date 2026-05-11, the log supports the passing pickups named, and UTC is correctly ruled out
- Checked S7: the 11.2 s query ran inside the dump of manifest\_history. It is marked as not proven, with a check that would settle it
- Checked routing against the Routing tab, copies to Wanda Snyder, known DKL numbers, and that the Routing tab, headers, widths and frozen panes match Monday's workbook
- Looked at the Failures and Sources page images: no text is cut off or unreadable

Inspector 2:

- Parsed the results XML: 190 tests, 36 failures and 3 errors. All 39 are listed once each, in run order, with the right name and FAIL or ERROR result.
- Run tab: the start, finish, passed, failed, error and source counts all match the XML.
- Opened every cited app log line and request or message ID in the Failures tab. Each one shows what the row says.
- Checked the cited deploy log line 30, rev 41 lines 33, 38 and 64, XML line 722, and the patch lines. All are correct.
- Derived the sources independently from the config diff, patch, deploy log and app log. I reached the same nine sources and the same assignment of tests.
- Recalculated every expected total at the back-solved fuel rates (28.6, 28.1 and 27.4%). All match to the cent.
- Recalculated the S2-alone and S3-alone totals for BIL-010 (947.55 and 723.51) and RAT-030 (517.69 and 424.78). All match, so both tests do need two corrections.
- Traced bisect\_left against the old loop. Exact break weights drop one break, bisect\_right restores the old result, and line numbers 2 and 12 are right.
- Checked the claim that RAT-023, 025 and 027 pass only because of deficit rating. The log shows 'deficit' on all three.
- Counted the rating lines: 63 of 63 use DOE\_US, as stated.
- Checked the time zone cases, including the SHP-009 masked pass and the weekend ETA logic. They are correct.
- Checked the S7 timing: the query falls inside the manifest\_history dump, the other terminals took 0.8 to 1.1 s, and about 7 minutes were lost to S5. It holds and is marked as not proven.
- Checked the migration advice: renumbering to 0190 applies in both QA and production, and the allow\_out\_of\_order warning is sound.
- Source test counts add up to 39. The routing follows the Routing tab, and Wanda Snyder is copied on the sources that follow the build.
- Layout, headers, column widths and Routing tab match Monday's workbook. The page images I viewed are readable with no lost text.
- The message agrees with the workbook on counts, routing, caveats and what will still fail on the rerun.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Totals: 190 tests run, 151 passed, 36 failed, 3 errored in setup, so 39 rows. Nine sources: seven new, two already open. Run 01:30:02 to about 02:16:36 on rc2, config rev 41. Primary counts: fuel key 10 (2 of them shared with the weight break), weight break 4, migration 7, certificate 7, time zone 4, stale payload date 4, backup overlap 1, open defects 2.
   - The work **agrees**
2. Configuration, fuel table: rc2 reads rating.fuel\_surcharge.table (engine.py:20, commit DKL-2281) but rev 41 still has rating.fsc\_table at line 38, so the app falls back to DOE\_US (warning at app log line 288; fsc\_table=DOE\_US on every rated line). Example: RAT-028 fuel used 31.0%, the expected total implies 28.1%. Tests BIL-007, 008, 009, RAT-028, 029, 031, 032, 033, plus BIL-010 and RAT-030. Change: set rating.fuel\_surcharge.table: DOE\_PADD3 in the QA file. Route to Wei Thomas. The production file needs the same key at release.
   - The work **agrees**
3. Code, weight break: DKL-2277 replaced 'weight >= break\_min' with bisect\_left (breaks.py:12), so a shipment exactly on a break is rated one break too low. RAT-021 (5000 lb, M2M for M5M), RAT-022 (1000), RAT-024 (10000), RAT-026 (500). Change: bisect\_right, keeping the minus 1. Route to Daniel Griffin, copy Wanda Snyder. Break-weight tests on the deficit-rated tariffs (RAT-023, 025, 027) pass only because deficit rating reaches the same charge. Two tests have two sources: BIL-010 (5000 lb, linehaul 736.82, break M2M, DOE\_US) and RAT-030 (2000 lb, linehaul 404.13, break M1M, DOE\_US). Each still fails if only the fuel key or only the weight break is corrected. No other test needs two corrections; confirmed by rerunning the system with each correction alone and all together.
   - The work **agrees**
4. Database, migration: deploy log line 30 shows 0187\_appointment\_window.sql skipped because hotfix 0188 was already applied and allow\_out\_of\_order is false. Column appt\_window\_end is missing, so every appointment insert returns HTTP 500 (first at app log line 184). APT-008, 009, 010, 011, 012, BIL-013, TRK-009; APT-010 to 012 are setup errors. Change: apply 0187 to dockline\_qa. Route to Lisa Stone, copy Wanda Snyder, because production received 0188 in 4.17.3 and would skip 0187 in the same way.
   - The work **agrees**
5. Environment, certificate: the AS2 stub certificate expired 2026-05-11T23:59:59Z (certwatch warning, app log line 149; CERTIFICATE\_VERIFY\_FAILED on every send from line 292). EDI-012, 013, 014, 015, 020, 022, 023. Change: renew the stub certificate. Route to Wei Thomas. Neither the AS2 header change in rc2 nor the cut from 5 to 3 attempts is the source.
   - The work **agrees**
6. Configuration, time zone: rev 41 line 33 changed calendar.timezone from America/Chicago to UTC, so events after 19:00 Central fall on the next date (tz=UTC at app log lines 962, 965, 971). SHP-007, SHP-008, SHP-010, TRK-007. Change: restore America/Chicago. Route to Wei Thomas. SHP-009 passes because a Friday evening pickup gives the same Monday date either way.
   - The work **agrees**
7. Test data: PKP-004, 005, 010, 013 post payload files with a fixed ready\_date of 2026-05-11, which was still valid on Monday and is past on Tuesday. The application is right to return 422 and the pickup code did not change. Change: compute the date in pickup\_dock\_high.json and pickup\_liftgate.json payloads. Route to Billy Turner. Open defects: DOC-006 is DKL-2240, TRM-002 is DKL-2256.
   - The work **agrees**
8. RPT-004, indicated and not proven: the manifest query took 11,249 ms against a 10 s client limit (app log line 1142) while pg\_dump was copying the same table (lines 1139 to 1144). The same query took 0.8 to 1.1 s in RPT-003, 008 and 009. Monday's run ended at 02:10:34, before the 02:15 backup; the certificate failures added about seven minutes of waiting. A rerun clear of the backup window would settle it. Route to Wei Thomas.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
