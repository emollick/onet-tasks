# Write and test RIDGE data quality rules

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Clinical Data Managers](../README.md) › everyday assignment for O\*NET task 16281

> **O\*NET task:** Design and validate clinical databases, including designing or testing logic checks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the custom data quality rules for a new COPD exercise trial's REDCap database, test them on 14 dummy participants, and prepare the file that loads them. |
|:---|:---|
| Employer (invented) | Hellgate Rural Lung Institute, Missoula, MT |
| To hand over | Excel rules workbook with test results, and REDCap rules upload CSV |
| Time a person needs from scratch | **27 hours** (three estimates: 26, 27, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Heather Austin <haustin@hellgatelung.org>  
> **To:** Kavita Moretti <kmoretti@hellgatelung.org>  
> **Date:** Tuesday, October 13, 2026, 8:47 AM  
> **Subject:** RIDGE data quality rules
>
> Hi Kavita,
>
> Hope the long weekend was good. RIDGE opens Monday, November 2 and the REDCap build is done except for the custom data quality rules. Could you write and test those this week? Friday end of day is fine.
>
> Two things back from you:
>
> - **RIDGE_DQ_Rules_v1.0.xlsx**, with the same tabs as your LANTERN workbook. Same house rules too, they're on the Read me tab.
> - **RIDGE_DataQualityRules_upload.csv**, so Jacob can load them. The LANTERN one is there for the layout.
>
> The checks should come from the protocol and from what Ben and Kathryn asked for in their email. The dictionary is final, so write to the fields as they are.
>
> Denise keyed 14 dummy participants into dev last week, some tidy and some a mess. She dated everyone from January on so the Week 26 visits would fit. Jacob has the dev server down for the upgrade until next week, so you can't run the rules in REDCap. Run them against her export however you like, and show me which rules fire on which participants. If nothing in her data sets a rule off, make up a case that does.
>
> Jacob will load the file when the server's back and compare his hits with yours.
>
> Attached:
>
> - RIDGE protocol v2.0
> - data dictionary, events and form-to-event list from the build
> - Denise's export
> - the email from Ben and Kathryn
> - LANTERN rules workbook and upload file
>
> Thanks! Shout if you want a second pair of eyes before it goes to Jacob.
>
> Heather

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LANTERN\_DQ\_Rules\_v1.1.xlsx](inputs/LANTERN_DQ_Rules_v1.1.xlsx) · Excel workbook, 13 KB
- [LANTERN\_DataQualityRules\_upload.csv](inputs/LANTERN_DataQualityRules_upload.csv) · CSV table, 2 KB
- [RE\_RIDGE\_anything\_you\_want\_checked.eml](inputs/RE_RIDGE_anything_you_want_checked.eml) · email, 3 KB
- [RIDGE\_DATA\_2026-10-09\_1417.csv](inputs/RIDGE_DATA_2026-10-09_1417.csv) · CSV table, 25 KB
- [RIDGE\_DataDictionary\_2026-10-08.csv](inputs/RIDGE_DataDictionary_2026-10-08.csv) · CSV table, 15 KB
- [RIDGE\_Events\_2026-10-08.csv](inputs/RIDGE_Events_2026-10-08.csv) · CSV table, 1 KB
- [RIDGE\_InstrumentDesignations\_2026-10-08.csv](inputs/RIDGE_InstrumentDesignations_2026-10-08.csv) · CSV table, 1 KB
- [RIDGE\_Protocol\_v2.0\_2026-09-14.pdf](inputs/RIDGE_Protocol_v2.0_2026-09-14.pdf) · PDF, 180 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RIDGE\_DataQualityRules\_upload.csv](output/RIDGE_DataQualityRules_upload.csv) · CSV table, 21 KB
- [RIDGE\_DQ\_Rules\_v1.0.xlsx](output/RIDGE_DQ_Rules_v1.0.xlsx) · Excel workbook, 37 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Heather,
>
> The RIDGE rules workbook and Jacob's upload file are ready. There are 78 rules: 71 Query and 7 Confirm, with 26 running in real time. All 265 test cases came out as expected, but I ran them by script against Denise's export. REDCap hasn't seen the logic yet, so Jacob's load is the first real check.
>
> **What fired on Denise's 14 participants:** 33 hits, from 33 different rules. The other 45 rules are covered by made-up cases.
>
> | Record | Rules that fire (all start RG-) |
> |---|---|
> | T-01, T-02, T-07, T-08, T-12 | none |
> | T-03 | EL-01, VI-02, VI-06 |
> | T-04 | MW-01, MW-06, SP-01 |
> | T-05 | HS-01, RN-02, VS-01 |
> | T-06 | AE-03, AE-08, EL-07, SP-02 |
> | T-09 | EL-03, MW-04, SP-03 |
> | T-10 | CS-01, MW-03, MW-05, VS-02 |
> | T-11 | ES-01, EX-05, EX-06 |
> | T-13 | AE-09, RN-01, SP-04, VI-01 |
> | T-14 | AE-01, AE-02, AE-05, ES-04, EX-02, VI-07 |
>
> Four of T-14's hits (AE-02, ES-04, EX-02, VI-07) come from one date. End of study is 2026-05-11, but the date of death is 2026-06-11.
>
> **For Jacob**
> - RG-EX-07 and RG-ES-05 are long because REDCap can't follow an entry number typed in a field. They list adverse event entries 1 to 40 one by one.
> - Neither should fire on T-14. If one does, REDCap is reading the entry numbers differently from my script.
>
> **Questions for you**
> 1. Is Kathryn happy with RG-MW-04? It queries a lowest SpO2 that is higher than the resting one. She said the only low reading she cares about is below 80% with the test not stopped. I kept this rule because it catches swapped entries (T-09), not low readings.
> 2. Do you want to keep three Confirm rules nobody asked for? I took them from the protocol, and they are easy to drop:
>    - RG-VS-03: oxygen flow doesn't match the home oxygen answer.
>    - RG-HS-04: sessions average under 20 minutes.
>    - RG-AE-11: a grade 4 event isn't marked serious.
> 3. Should the Home Sessions limits go up by one day? The dictionary stops at 63 sessions and 2,835 minutes. Ben counts Day 0, so a Week 8 visit on Day 63 could properly have 64 sessions and 2,880 minutes. REDCap's range check would flag that. I wrote to the dictionary as it is.
>
> The Read me tab lists what I left out and why, including Borg lower after the walk. I dated the workbook and tests October 13, the day of your email.
>
> Files are in output/:
> - RIDGE_DQ_Rules_v1.0.xlsx
> - RIDGE_DataQualityRules_upload.csv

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

- **Nothing**. The checks cover the protocol and both colleagues' requests. The upload file matches the workbook, and rerunning every check on the practice data gave the same participant hits. It openly says nothing has run in REDCap yet.
- **Nothing** (counts). The 78 checks cover the protocol and both colleagues' requests, and the upload file matches the workbook. I re-ran them on the dummy participants and got the same hits, so Jacob can load and compare.
- **Nothing**. The 78 checks cover the protocol and both colleagues' requests. The upload file matches the workbook exactly, and rerunning the rules on the dummy data flagged the same participants. It can go to Jacob as it is.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The 78 checks cover the protocol and both colleagues' requests, follow the house rules, and match the upload file exactly. Re-running them on the dummy participants gave the same hits as listed. No mistakes were found, and it says plainly that nothing has run in REDCap yet.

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
| What it does best | Turns every protocol and email request into correct rules, each tested at its exact limits, with an upload file that matches the workbook. | Turns nearly every protocol limit and email request into correct, loadable logic, and tests each rule at its exact cut-off. | Every protocol and email request becomes a correctly bounded rule, tested on both sides of its limit, with workbook and upload file matching exactly. |
| What holds it back | With 78 rules, including several extras nobody asked for and two very long ones, there is a lot for Jacob to load and review. | With 78 rules, some very long and a few beyond what was asked, it is heavy to review and maintain. | With 78 rules, two of them enormous 40-clause formulas, it is a lot for Jacob to load, check and maintain. |
| Why this grade | The checks follow the protocol and both colleagues' requests, respect what they did not want queried, and catch the planted errors in the dummy data. Testing is unusually thorough, limits are stated honestly, and the file looks ready to load. | All requested checks are there, limits match the protocol and emails, both files agree exactly, and every rule has firing and non-firing tests. Most professionals would miss some checks or boundary cases. | The checks follow the protocol and both colleagues' requests, leave out what they asked not to query, and are tested at the exact limits. The file is ready to load, and no mistake that matters was found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The checks cover the protocol and both colleagues' requests, and rerunning them on the dummy data gave exactly the reported hits. The one-day slack in one history check affects no eligibility or safety decision.
- **Nothing** (counts). I re-ran all 78 checks on the practice data and got the same 33 hits. The upload file matches the workbook and the requested checks are covered. One limit is a single day loose, which changes nothing practical.
- **Nothing**. I reran the rules on the dummy participants and got the same hits. The upload file matches the workbook and the requested checks are there. The one-day slack on the 12-month check is stated openly and changes almost nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The check for a last flare-up more than 12 months before consent only fires after 366 days. In an ordinary year the limit should be 365, so a date exactly one day too old is missed, and a test case records that miss as a pass. *(fact or figure)*

The verdict: A thorough, dependable set of 78 checks: rerunning them on the dummy data gives exactly the 33 hits listed, and the upload file matches the workbook. The only fault is a one-day error in the limit of one minor history check.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It turns the protocol and both colleagues' requests into 78 working checks, each tested at its exact limits and traced to its source. | It turns the protocol and both colleagues' requests into 78 working checks, each tested at its limits, with a clear list of which dummy participants trigger what. | Turns every protocol limit and both colleagues' requests into loadable rules, each tested right at its boundary, with hits listed by participant. |
| What holds it back | The check for a flare-up over 12 months old is one day too loose, and its test case records that miss as a pass. | With 78 rules, a few nobody requested, it is a lot to review, and the 12-month flare-up check misses a date one day too old. | With 78 rules, some that nobody asked for, it is a lot to review, and the 12-month flare-up check is one day loose. |
| Why this grade | Both files are ready to load, follow the house rules and respect what the doctor did not want queried. Testing is more thorough than usual, limits are stated honestly, and the only error found is a harmless one-day slip. | Both files are ready to use and match each other. The checks follow the protocol, house rules and emailed limits, and testing is thorough and honestly described. The only confirmed error is a harmless one-day slip. | Both files are ready to use, follow the house format and respect what the doctor did not want queried. Testing is far more thorough than usual, untested risks are stated openly, and the only error is trivial. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own evaluator and ran all 78 rules from the upload file on Denise's export: 33 record/rule hits, identical to the Dummy record hits tab and the message table
- Upload CSV against Rules tab: 78 of 78 rule names, logic strings and real-time settings match, and the three-column layout matches LANTERN
- Field names, event names and choice codes in the logic: all exist in the dictionary and event list, and checkbox and repeat-instance references are well formed
- Counts claimed (71 Query, 7 Confirm, 26 real time, 265 tests, 33 fired, 45 on made-up cases): all correct
- Real-time flag against the house rule (Query and all fields on one form): correct for every rule
- Every rule has at least one firing and one non-firing case. Values quoted for T-nn cases agree with the export
- Limits checked against protocol v2.0 and the Ben and Kathryn email (eligibility cut-offs, visit windows, 15 to 30 min, 40 min, 1 m, 0.01, 150 m, 0.40 L, 15 points, 10%, SAE next day, 7.3 severity, one session a day counting Day 0): correct, including at the boundaries
- Read T-01, T-02, T-07, T-08 and T-12 by eye for missed discrepancies: none found
- Message claims (T-14's four hits from one date, 64 sessions and 2,880 minutes possible on Day 63): correct
- Workbook tabs match LANTERN's, and the Read me and Rules page images I opened are readable
- RG-MH-02 day count against a 12-month look-back: one day too loose in any year without 29 February

Inspector 2:

- Upload CSV against the Rules tab: all 78 IDs, names, logic strings and real-time settings are identical, and the header and layout match the LANTERN file.
- Ran all 78 rules from the upload file with my own evaluator on Denise's export: the same 33 record/rule hits as the Dummy record hits tab and the message table, none extra and none missing.
- Re-ran the 265 test cases: 260 came out as stated by script. The other 5 (X-53, X-82, X-86, X-87, X-111) use shorthand values my parser could not read; by reading they are right.
- Made-up cases: X-01 to X-135 are all unique, and every rule has at least one case that fires and one that does not.
- Protocol limits checked against the logic (age, ratio, FEV1 %, mMRC, pack-years, 28/365/90-day exclusions, BP and heart rate, visit windows, 15 to 30 minutes, 40 minutes, SAE 1 day): boundaries are right, including the inclusive ones.
- Ben's and Kathryn's requests (1 m, 0.01, 150 m, 0.40 L, 15 points, 10%, stratum, windows, running totals with Day 0 counted, severity, admission link, fatal events, SAE dates, SpO2 below 80%): all covered, and Borg is left out as asked.
- Field names and events checked against the dictionary and the form-to-event list: every event-prefixed field is on a form in that event.
- House rules: real time is y only for single-form Query rules (26), all 7 Confirm rules are n, and blanks are guarded except where the blank is the problem.
- Message claims: 71 Query and 7 Confirm, 26 real time, 33 hits from 33 rules, four T-14 hits from one date, and 64 sessions / 2,880 minutes at Day 63 all check out.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Visit timing limits: baseline 1 to 21 days after scr\_date; Week 4 Day 23-33, Week 8 Day 49-63, Week 26 Day 168-196, counted from rand\_date (protocol 4 and 6.1). In the export only T-03 Week 4 (Day 36) and T-13 baseline (26 days after screening) fall outside. T-07 sits exactly on the limits (21, 33, 49, 196) and must not fire.
   - The work **agrees**
2. Eligibility answers against data (protocol 3.2-3.3): T-03 age 39 with inclusion 1 Yes; T-09 FEV1 82% predicted with inclusion 3 Yes; T-06 last exacerbation ended 17 days before consent with exclusion 1 No. T-13 was marked not eligible (BP 186/98) but was randomized, and its end-of-study reason is Completed, not Screen failure.
   - The work **agrees**
3. Measurement hits: T-04 ratio recorded 0.58 against 1.42/2.96 = 0.48; T-04 baseline walk test 1 recorded 325 m against 5 laps x 60 + 52 = 352 m; T-09 screening pre-bronchodilator FEV1 3.66 above FVC 2.31; T-09 baseline walk test 2 lowest SpO2 94 above resting 89; T-05 Week 8 BP 78/132; T-06 Week 8 post-bronchodilator blow 9 minutes after albuterol; T-10 second baseline walk 25 minutes after the first (minimum 40); T-10 Week 8 SpO2 78% with test not stopped.
   - The work **agrees**
4. Confirm-type change flags from the statistician's email: T-04 walk distance +172 m at Week 8 (340 to 512; Week 26 is +130 and does not fire); T-13 FEV1 +0.49 L (1.49 to 1.98); T-10 weight -13% at Week 26 (66.2 to 57.6 kg). No participant exceeds the 15-point CAT limit, so that rule needs a made-up case.
   - The work **agrees**
5. Consent, randomization and tablet hits: T-10 screened 17 Feb, one day before consent on 18 Feb; T-05 stratum mMRC 2-4 used although screening mMRC is 1; T-05 Week 8 running totals (9 sessions, 290 min) lower than Week 4 (13 sessions, 403 min).
   - The work **agrees**
6. Safety and follow-up hits: T-06 AE 1 ends before it starts and AE 2 is serious with no reason ticked; T-13 AE 1 reported 4 days after awareness (limit 1); T-14 AE 1 began before consent and AE 2 is fatal but graded 4; T-11 admitted exacerbation graded Moderate with no AE number; T-11 Completed although Week 26 was missed; T-03 Week 26 Missed but vitals and CAT entered; T-14 end-of-study date 11 May is before the 13 May Week 8 visit and differs from the 11 Jun death date.
   - The work **agrees**
7. T-01, T-02, T-07, T-08 (a proper screen failure) and T-12 (a withdrawal) are clean and no correct rule fires on them.
   - The work **agrees**
8. House rules limit the set: no custom rules repeating REDCap rules A to H (blank required fields, ranges, hidden values, calculated fields), and none for Borg lower after the walk or for low walk SpO2 other than below 80% with the test not stopped. Checks with no hit in the export, such as Week 8 and Week 26 windows, exclusions 2-5, session and minute maximums and exacerbation before randomization, need made-up firing cases.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
