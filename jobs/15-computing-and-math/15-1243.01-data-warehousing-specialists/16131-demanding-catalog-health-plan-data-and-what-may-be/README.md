# Catalog health plan data and what may be sent out

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › demanding assignment for O\*NET task 16131

> **O\*NET task:** Create or implement metadata processes and frameworks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a repeatable warehouse metadata repository for two releases, then decide field by field what seven outbound health plan files may contain. |
|:---|:---|
| Employer (invented) | Tortue Benefit Administrators, LLC, Lafayette, LA |
| To hand over | SQLite repository with Python build script and README, Excel outbound register, and two-page Word memo |
| Time a person needs from scratch | **52 hours** (three estimates: 42, 52, 60) |
| Left for a person after the AI | **80 minutes**, so 97.4% of a person's time is saved (three judges: 75 minutes, 80 minutes, 2 hours 5 minutes) |
| Mistakes that matter | **7**, and 3 harmless slips |
| The AI worked for | 30 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christine Bowman, Privacy Officer, Cote Blanche Marine Contractors, Inc. Employee Health Plan  
> **To:** Keoni Evans, Data Warehouse, Tortue Benefit Administrators, LLC (keoni.evans@tortuebenefits.com)  
> **Cc:** Wanda Schultz, Privacy Officer, Tortue Benefit Administrators, LLC  
> **Date:** Tuesday, May 12, 2026, 8:06 AM  
> **Subject:** Exhibit D repository, due Friday, May 22
>
> Keoni,
>
> Exhibit D took effect on March 1 and I have not seen the metadata repository it calls for. Release 26.05 goes live June 1. I will not accept 26.05 files for group 4170 until I have these three things.
>
> 1. **The repository.** One SQLite file holding 26.04 and 26.05 and meeting D.4, with the Python script that builds it from your release files and a short README. Release 26.06 is due June 29, and I expect the same command to load it. Whatever the release files already say, the script must read from them and not have typed into it. Python with pandas and openpyxl, nothing else to install.
>
> 2. **An outbound register, in Excel.** One row for every field in the seven files, as 26.05 will run on June 1. For each field: where the data first came from, what is done to it on the way, its class, the decision under D.5, and the reason. If the decision is a change, say exactly what the change is. If a file has a problem that does not belong to any one field, put that in the register too. Give an example of what each value looks like, because most of my people have never seen these files. On a second sheet, list everything that changed from 26.04.
>
> 3. **A memo to me, in Word, two pages at most.** Decisions first. I am taking it to our benefits committee on May 26, and they do not read SQL.
>
> I do not want to hear that a whole file is stopped because one field in it is wrong. Cote Blanche HR, our finance people and the stop-loss carrier all need theirs on time.
>
> If there is something you cannot settle yourself, say what it is, who must settle it, and by when.
>
> Your release package, the steward register and the signed Exhibit are in the folder, along with your office's emails about the stop-loss file.
>
> Christine Bowman

Files that came with it ([all of them as text](inputs-as-text.md)):

- [bdw\_26.04\_code.sql](inputs/bdw_26.04_code.sql) · SQL code, 24 KB
- [bdw\_26.05\_code.sql](inputs/bdw_26.05_code.sql) · SQL code, 29 KB
- [catalog\_export.csv](inputs/catalog_export.csv) · CSV table, 55 KB
- [column\_profile\_26.05\_uat.csv](inputs/column_profile_26.05_uat.csv) · CSV table, 35 KB
- [email\_SL-50\_v2\_or\_v3.eml](inputs/email_SL-50_v2_or_v3.eml) · email, 2 KB
- [exhibit\_D\_SA-2023-041.docx](inputs/exhibit_D_SA-2023-041.docx) · Word document, 39 KB
- [extract\_field\_list.csv](inputs/extract_field_list.csv) · CSV table, 12 KB
- [job\_control.csv](inputs/job_control.csv) · CSV table, 5 KB
- [ref\_codes\_26.05.csv](inputs/ref_codes_26.05.csv) · CSV table, 5 KB
- [release\_notes\_26.05.pdf](inputs/release_notes_26.05.pdf) · PDF, 5 KB
- [steward\_register\_26.04.xlsx](inputs/steward_register_26.04.xlsx) · Excel workbook, 18 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Release\_26.05.docx](output/Memo_Release_26.05.docx) · Word document, 39 KB
- [Outbound\_Register\_26.05.xlsx](output/Outbound_Register_26.05.xlsx) · Excel workbook, 34 KB
- [repository/bdw\_metadata.sqlite](output/repository/bdw_metadata.sqlite) · SQLite database, 972 KB
- [repository/build\_repository.py](output/repository/build_repository.py) · Python code, 85 KB
- [repository/README.md](output/repository/README.md) · text, 4 KB
- [repository/review\_decisions.xlsx](output/repository/review_decisions.xlsx) · Excel workbook, 43 KB

Memo\_Release\_26.05.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Release_26.05.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Release_26.05.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Christine,
>
> The repository, the register and the memo for 26.05 are attached. All seven files can go out on time, but not as 26.05 is built today. Of 105 fields, 77 go as they are, 26 go with a change and 2 are withheld. No file is stopped over one field.
>
> **Before May 18**
> - **Notice under D.8.** Some fields already sent should not have been. They went to the stop-loss carrier, the broker, care management and the benchmark group, and possibly Finance. The memo lists them. This comes from the programs; I have not opened the files that were sent.
> - **Care management.** That file goes every Monday and can show who has a substance use disorder. It needs a fix in production before May 18. Lars Campbell must decide by May 15.
>
> **What I need from you**
> 1. May birth date, sex and relationship stay in the stop-loss file? D.7 does not list them. I need this by May 29; until you say otherwise, they stay.
> 2. What code should replace the company's name in the benchmark file? Please agree one with the Collaborative by July 3, or the name goes out blank.
>
> The register lists ten other open items, each with who must settle it and by when.
>
> **What to know before you rely on this**
> - **The corrections are not in the release yet.** I ran the corrected programs on made-up records and they worked. They still have to go in and be retested on our test data by May 29.
> - **The claimant ID on the stop-loss file has no fallback.** The carrier's portal rejects a blank, so that change must be in by June 3.
> - **The list of what counts as substance use disorder is my draft.** Wanda Schultz and Lars have until May 27 to settle it. I used the wider reading.
> - **Some column names, definitions and stewards are proposed.** They are marked that way until the stewards confirm them.
> - **The 26.04 decisions were made now, after those files had gone.** The package also had no 26.04 reference values, so I used those from 26.05.
>
> **26.06:** a trial 26.06 loaded with the same command and left 26.04 and 26.05 unchanged. Any field that is made differently will show as "not decided" until someone decides it. Our decisions are in `review_decisions.xlsx`, not in the script, so keep it beside the script.
>
> **Left out on purpose:** every example in the register is made up. The memo gives no counts of people tied to substance use claims, because it goes to the committee. Other clients' names and plan terms are not in your copy of the repository.
>
> The memo is two pages and dated May 12, the day of your request. Please change the date if it goes out later. The July 11 HIPAA date in it is counted from May 12.
>
> Files are in /work/output:
> - Memo_Release_26.05.docx
> - Outbound_Register_26.05.xlsx
> - repository/bdw_metadata.sqlite
> - repository/build_repository.py
> - repository/review_decisions.xlsx
> - repository/README.md

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The decisions are sound, all three items are there, and the repository rebuilds identically. But the committee would be told stop-loss counts every dollar when it does not, and some approvals and fix instructions are missing or wrong.
  - Correct the stop-loss claim that every dollar is counted, and rewrite the programming fix so people with only pharmacy costs really are included. (25 minutes)
  - Add the 18 unmatched pharmacy claims to the 24 medical ones in the register and memo, so the possible shortfall in stop-loss totals is fully stated. (10 minutes)
  - Ask for recorded approvals on the eight stop-loss, care management and benchmark fields whose privacy class is lowered, and say what happens without them. (20 minutes)
  - Fix the broker file's random person code so it fits the 32-character column; as written, the load would stop with an error. (5 minutes)
  - Correct the README's promise that reloading 26.05 after the fixes lists fields needing new decisions, or make the program do it. (15 minutes)
- **80 minutes** (counts). The field decisions are sound, all three pieces are there, and the repository rebuilds identically. But required approvals are not requested, one stop-loss assurance is untrue, and one written fix would fail. These are short corrections.
  - Add the stop-loss, care management and benchmark fields whose privacy class is lowered to the list of approvals Wanda Schultz must record, in both register and memo. (25 minutes)
  - Correct the claim that the stop-loss program counts every dollar, repair the suggested fix for pharmacy-only people, and mention the 18 unmatched pharmacy claims. (30 minutes)
  - Correct the broker file's random person code so it fits its 32-character column; as written, the load would stop with an error. (10 minutes)
  - Tell Wanda Schultz and Lars Campbell where the draft list of substance use codes and providers is, since they must settle it by May 27. (5 minutes)
  - Correct the README: reloading 26.05 after the fixes does not list fields needing a fresh decision, so someone must review those by hand. (10 minutes)
- **2 hours 5 minutes**. The decisions on all seven files are sound and the repository rebuilds exactly. But a few statements going to the committee are wrong or incomplete, one programming instruction would fail, and some contract approvals are not requested.
  - Correct the claim that the stop-loss program counts every dollar, and rewrite the programmers' fix so people with only pharmacy costs are really included. (20 minutes)
  - Correct the broker file's random person code instruction, because the code is longer than its column and the load would stop with an error. (10 minutes)
  - Add the 18 pharmacy claims that also match no member to the register, memo and open question, so the possible stop-loss shortfall is stated in full. (15 minutes)
  - Ask for recorded approvals, or explain why none is needed, for the eight stop-loss, care management and benchmark fields whose class is lowered. (20 minutes)
  - Make the program ask for new decisions when a corrected 26.05 is reloaded, or correct the README and explain how to update those decisions by hand. (30 minutes)
  - Show the draft list of substance use codes and providers in the register, or say where it is, so the two people who must settle it can. (10 minutes)
  - Correct the six eligibility columns in the repository described as COBRA-only, especially the Social Security number column labelled as a COBRA reference number. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the current stop-loss program "counts every dollar". It misses anyone with pharmacy costs but no medical claim. Only the programmers' column says so, and the fix given there still drops those people. *(does not work)*
2. The code change for the broker file's random person code produces 36 characters, but the column holds 32. Built as written, the broker load stops with an error. The hyphens must be removed or the column widened. *(does not work)*
3. The README says the program will list fields needing a fresh decision once the 26.05 fixes go in. It does not: after a reload with fixes it reports nothing undecided and still shows the old changes as needed. *(does not work)*
4. The contract allows a class to be lowered only by a recorded approval. The register lowers eight stop-loss, care management and benchmark fields from Class 4 to 3 but asks for approvals only on broker and Finance fields. *(missing)*
5. The finding on people with no member record counts only 24 medical claims. The same gap drops 18 of the Plan's pharmacy claims, so stop-loss totals may be shorter than Christine is told. *(missing)*
6. Four files' fixes depend on a list of substance use codes and providers. The register and memo neither show it nor say where it is, though Wanda Schultz and Lars Campbell must settle it. It sits in review\_decisions.xlsx. *(missing)*
7. In the repository, six columns of the combined eligibility view carry COBRA-only names and definitions. The subscriber's SSN column is called "COBRA reference number", though about 97% of rows are ordinary members. Nothing flags this. *(fact or figure)*

Slips that would do no harm:

1. The seven condition flags are recorded as Class 3, "same as what it is made from", but their source is Class 4. The program lowers them by a built-in rule the README does not disclose. *(fact or figure)*
2. The register says the test Finance file has a line for only 3 people. That figure comes from test data for all four clients, so it may not be in Cote Blanche's file. The register does not say so. *(fact or figure)*
3. The script claims nothing from the release files is typed into it. Two 26.05 facts are: which old division column matches which, and that a "v3" job belongs to the job-control ticket. Christine asked for none. *(reasoning or advice)*

The verdict: The release decisions on all 105 fields are sound, and the memo is clear and candid about what was already sent. But two code fixes fail as written, some approvals and lost pharmacy claims are missed, and the repository does not flag outdated decisions.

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
| What it does best | It finds the hidden privacy leaks in all seven files and gives a small, specific fix for each, so every file still goes out on time. | It traces all 105 fields to their source and catches hidden leaks, such as Social Security numbers on ID cards, while keeping every file moving. | It finds the hidden leaks, such as swapped Social Security numbers and Medicare numbers sent as crew rotation, and fixes each without stopping a file. |
| What holds it back | The memo says the stop-loss program counts every dollar, but it misses people with only pharmacy costs, and the suggested repair does not fully fix that. | The memo says the stop-loss program counts every dollar, but it misses people with only pharmacy costs, and the suggested fix still drops them. | The memo says the stop-loss program counts every dollar, but it misses people with only pharmacy costs, and the suggested fix still drops them. |
| Why this grade | All three items arrived complete, and the repository rebuilds identically. It catches subtle leaks most people would miss and says who must decide what. A few code fixes and one memo claim are wrong, but planned retesting should catch most. | Everything requested is there and works; the repository rebuilt identically when I ran it. It finds privacy leaks many professionals would miss and gives workable fixes. The errors are real but fixable during the planned retest. | All three items are delivered and usable, and the repository rebuilds identically. It catches serious privacy leaks most people would miss and gives owners and dates. The stop-loss overstatement and a code-length error are fixable in the planned retest. |

<details>
<summary>3 reports that did not hold when checked</summary>

- The README says to add the 26.06 files to the old folder, let the new catalog, field list and job control replace the old copies, and run the same command. If the new catalog or job control covers only the previous and current release, the load is refused, because the old 26.04 script is still in the folder. The program should keep the 26.04 already in the repository, or the README should say to remove the old script.
  - Dropped: Release notes say each release is added at the bottom of the catalog, so 26.04 rows stay. A cumulative 26.06 package loaded fine.
- Six Finance fields are marked 'Release as is', change 'None', while shown as Class 3 now in a file that may carry only Class 2. They are safe only after the cut-off is changed, so counting them in the '77 go as they are' overstates what can go unchanged. The repository check reports 'None does' only because these fields are exempted.
  - Dropped: Each row points to the whole-file fix, which states the cut-off change. Handling it once at file level is a sound choice.
- EE\_CONTRIB is put in Class 1, although it is looked up from the person's plan code, which the same register puts in Class 3. D.3(a) gives a column the highest class of anything it is made from and has no "not inherited" exception. It should be Class 3, as PLAN\_NM is. The release decision would not change.
  - Dropped: Source value is Class 1, the steward register agrees, and the exception is written in class\_rules. A judgement call that changes no decision.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all inputs first and worked out the main traps independently (COBRA SSN/reference swap, Medicare ID in ROTATION, claims dates in LAST\_ACTV\_DT, line-count cut-off, v3 understatement, SUD leaks, Safe Harbor and limited data set limits): the submission finds all of them.
- Rebuilt the repository from inputs/ over the delivered database and again from nothing: same md5 both times, so the byte-for-byte claim holds.
- Compared the register with the repository: 105 of 105 fields match on class, decision, change, reason and example; counts of 77 / 26 / 2 are right.
- Traced the origins of all 105 fields against the SQL: correct.
- Ran my own comparison of the 26.04 and 26.05 catalogs: types, added and dropped columns and the 29-column COBRA table agree with the change list.
- Trial 26.06 with a catalog and job control holding all three releases: loads with the same command.
- Trial 26.06 with a catalog and job control holding only 26.05 and 26.06, following the README: refuses to load.
- Trial 26.06 with most of the register's fixes applied: loads, 18 fields correctly go to NOT DECIDED, but CARE COND\_CT and TRACK stay Class 4.
- Read the 26.05 definitions in the repository: six columns of core.v\_elig\_all carry COBRA-only definitions.
- Ran the FULL JOIN instruction for SL-50 on a small PostgreSQL case: the pharmacy-only claimant is still dropped.
- Checked the memo: two pages, dates, the 60-day count, 37 COBRA members, 24 orphan claims and the May 11 test are all supported.
- Viewed both memo pages and three of the eight register page images: readable, no overlap.

Inspector 2:

- Rebuilt the repository from inputs/ twice: both runs were byte-identical to the shipped bdw\_metadata.sqlite.
- Loaded three simulated 26.06 packages (unchanged, with the fixes applied, and 26.06 files only): all loaded with the same command. 26.04 and 26.05 were kept. Changed fields showed NOT DECIDED in 26.06.
- Put seven of the register's fixes into the 26.05 script, turned JB-311 off, and reran the same command. The program still said all 105 fields were decided and still listed the changes as required. This contradicts the README.
- Searched the build script for typed-in release facts (releases, files, tickets, approvals, names): none found.
- Searched a dump of the repository for other clients' names and live values from the profile: none found.
- Compared the catalog for 26.04 and 26.05 independently: 437 and 470 columns, 29 type changes. This matches the repository.
- Checked the register against the field list: 105 fields, 77 as is, 26 changed, 2 withheld. The counts are right.
- Traced the main traps: the COBRA SSN/ID swap, Medicare number in ROTATION, SSN repair job, v3 understating paid totals, cut-off on lines, last activity date, T4 track and condition count. All were caught correctly.
- Checked 37 COBRA members (560 less 523) and 24 orphan medical claims against the profile: both right. Pharmacy rows for 4170 fall from 2,598 to 2,580, and this is not reported.
- Compared the recommended code changes with the catalog column widths and the v2 SQL by reading: two would not work as written. I could not run them on a PostgreSQL server here.
- Read page 1 of the memo and page 1 of the register as images: both were readable, with no overlap. The memo is two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS FOR THE MARKER. Lineage means the trail from a field in an outgoing file back to the file where the data first arrived. Safe Harbor is 45 CFR 164.514(b)(2), a list of 18 kinds of identifier that must be removed before data counts as de-identified. A limited data set, 45 CFR 164.514(e), is looser: it allows dates, city, state and five-digit ZIP, but still bars names (including employers' names), account numbers, health plan beneficiary numbers, SSNs and similar. BH2 is the warehouse's code for substance use disorder, ICD-10 F10 to F19.
   - The work **agrees**
2. FIELD COUNT. 105 fields in 26.05: SL-50 16, BRK-DEID 16, HR-ELIG 14, SPN-SUM 8, CARE 17, IDCARD 17, BENCH 17.
   - The work **agrees**
3. CLEAN FIELDS, RELEASE AS IS (72). SL-50 (11): GRP\_NO, CLMT\_LAST, CLMT\_FIRST, CLMT\_DOB, SEX, REL, PLAN, SPEC\_DED, YTD\_PAID, PCT\_SPEC, LAST\_SVC\_DT. BRK-DEID (8): SEX, REL, PLAN, PAID\_YR, LOS\_DAYS, CLM\_SEQ, ALLOWED\_AMT, PAID\_AMT. HR-ELIG (12): BADGE\_NO, LAST\_NAME, FIRST\_NAME, BIRTH\_DT, REL, PLAN, TIER, EFF\_DT, TERM\_DT, TERM\_RSN, SITE\_CD, EE\_CONTRIB. CARE (14): MBR\_ID, LAST\_NAME, FIRST\_NAME, BIRTH\_DT, SEX, PHONE, EMAIL, DM, HF, COPD, ASTHMA, CAD, HTN, DEPR. IDCARD (16): every field but ALT\_ID. BENCH (11): MBR\_KEY, DOB, SEX, CITY, ST, ZIP5, ADMIT\_DT, DISCH\_DT, SVC\_DT, ALLOWED\_AMT, PAID\_AMT.
   - The work **differs, and the work is right**: Work trims ZIP5 because 7.2% of test lines carry nine digits; six Finance fields rest on a file-level fix.
4. EITHER ANSWER ACCEPTED. HR-ELIG SUB\_SSN: permitted by D.7, but holds the COBRA administrator's reference for COBRA members until the swap is fixed, so 'as is' and 'release with a change' are both right; 'withhold' is wrong. BENCH DX\_CD: 'as is' if the row filter is widened, or 'release with a change'.
   - The work **agrees**
5. FIELDS NEEDING A CHANGE OR WITHHELD.<br>SL-50: CLMT\_ID (use card number plus suffix and retire JB-311; JB-311 exists because the carrier's portal rejects blank IDs, so just switching it off is not enough). TOP\_DX and TOP\_DX\_DESC (choose the costliest diagnosis among claims that are not substance use; do not print 'held'). LINES\_HELD (withhold; it is empty under v2 and would reveal the disorder under v3). CM\_SUMMARY (free nurse text; the profile shows 'Detox completed 2/14...' as its commonest value, and notes may hold an SSN. Either withhold until a person has reviewed it, or replace it with a reviewed outlook statement. The carrier may have clinical outlook, so dropping it for good with no substitute is weaker but acceptable).<br>BRK-DEID: MBR\_REF, FAM\_REF, AGE\_BAND, ZIP3, SITE, SVC\_MONTH (see c5), DX\_GROUP (fold BH2 into Other), SVC\_CAT (fold IPD, IOP, RES and OTP into a general category). Replacing MBR\_REF with mbr\_sk is acceptable because it is a plain sequence number; a salted hash of the SSN is not, because it is still derived from the SSN.<br>HR-ELIG: LAST\_ACTV\_DT (go back to elig\_chg\_dt, or withhold).<br>SPN-SUM: MAX\_LINE\_AMT (withhold). The other seven fields may be marked 'release with a change' or be covered by one file-level entry: restore count(DISTINCT mbr\_sk) >= 11, apply the cut-off to the ALL line, and when only one category is dropped either drop a second one or fold it into Other.<br>CARE: COND\_CT (count the seven permitted conditions), TRACK (highest rank among those seven), LAST\_PROV (latest provider leaving out substance use treatment providers or claims), plus a file-level entry for the row filter.<br>IDCARD: ALT\_ID (swap the two COBRA columns).<br>BENCH: ROTATION (use rotation\_cd), ENC\_REF and GRP\_NM (withhold or replace with an unrelated code), REV\_CD and PROC\_CD (widen the filter to drop lines or whole claims in categories IPD, IOP, RES and OTP as well as BH2).
   - The work **agrees**
6. STOP-LOSS FIGURES. The 50% line is \$87,500 on a \$175,000 deductible. v2 lists 9 claimants and v3 lists 7. Claimant 5 falls from 111,819.86 to 93,219.86, a difference of 18,600.00. Claimants 6 (111,599.99) and 8 (102,217.48) drop off. D.6 allows dollar totals to include substance use claims if nothing shows it, so the full YTD total may go.
   - The work **does not give this**: Request did not ask for claimant figures; the work reaches the same conclusion, keep v2 and full dollars.
7. ALREADY SENT UNDER 26.04. These problems are in the 26.04 code and field list too: SL-50 CLMT\_ID through JB-311, TOP\_DX and TOP\_DX\_DESC, CM\_SUMMARY; BRK-DEID MBR\_REF, FAM\_REF, ZIP3, SVC\_MONTH, DX\_GROUP, SVC\_CAT; CARE COND\_CT, LAST\_PROV and the row filter; BENCH ENC\_REF, GRP\_NM, REV\_CD and PROC\_CD; SPN-SUM's unfiltered ALL line. New in 26.05: IDCARD ALT\_ID and the COBRA route into CLMT\_ID, LINES\_HELD, AGE\_BAND, SITE, LAST\_ACTV\_DT from claims, MAX\_LINE\_AMT, the line-count cut-off, TRACK, and ROTATION carrying the Medicare ID.
   - The work **agrees**
8. CHANGES FROM 26.04. The catalog goes from 437 columns to 470. New table stg.elig\_cobra (29 columns). 11 columns added to existing tables and views: dim\_member and v\_mbr\_active each gain mbr\_link\_key, site\_cd and rotation\_cd; broker\_claim.site\_nm; care\_roster.outreach\_track; sponsor\_summary.max\_line\_amt; stoploss\_claimant.lines\_held\_ct; v\_sponsor\_elig.site\_cd. 7 dropped: hr\_site.div\_cd; pers\_key and emp\_div from both dim\_member and v\_mbr\_active; emp\_div from broker\_claim and v\_sponsor\_elig. 29 columns changed type or length: 19 amounts widened to 13,2; 6 provider names widened to 60; and 4 text columns in v\_elig\_all that lost their length limit. Made differently under the same name: v\_elig\_all and what it feeds (COBRA added), mbr\_attr\_3, last\_actv\_dt (no ticket in the release notes), age\_band and the sponsor\_summary row filter.
   - The work **agrees**
9. CLASS. As built in 26.05, Class 4: ALT\_ID, CLMT\_ID, SUB\_SSN, MBR\_REF, and the fields made from BH2. Do not mark down small differences in class on other fields if the decision and reason are right.
   - The work **agrees**
10. HOW THE KEY WAS CHECKED. The 26.05 code was run on PostgreSQL with test data. Each main staging column was altered in turn and the outgoing fields that changed were recorded; the results match the sources given here.
   - The work **does not give this**: Describes how the key was checked, not something the request asked for.

</details>

<details>
<summary>Complications built into the files</summary>

- Swapped columns in a union. In bdw\_26.05\_code.sql, core.v\_elig\_all adds the COBRA file with 'admin\_ref AS alt\_id, qb\_ssn AS sub\_ssn', but the first half has sub\_ssn then alt\_id. SQL matches a union by position and ignores the second half's names, so the COBRA SSN lands in alt\_id. The profile confirms it: 3.4% of alt\_id values are nine digits. A professional traces by position and fixes the order. Side effect: for COBRA members HR-ELIG SUB\_SSN holds the administrator's reference and not the SSN.
- What is in the code is not what runs. job\_control.csv shows stop-loss v2 and the ID repair job on, and v3 and the 2024 benchmark loader off. Lineage must follow the enabled jobs. The repair job runs after the main load and overwrites blank claimant IDs with the SSN.
- The stop-loss choice. The emails offer v3 as the quick answer. Joining the v3 code, Lars Campbell's comparison and the carrier's terms shows that v3 understates one claimant and drops two, while v2 can send a substance use diagnosis. LINES\_HELD, added to be open with the carrier, is itself a disclosure. The right answer takes a part from each version.
- Substance use disorder by inference. ref\_codes shows BH2 is F10 to F19 with outreach rank 4. The care roster has no BH2 flag, but the count, the track, the last provider and the fact of being on the list each give it away. Column lineage alone misses the row filter. The benchmark file filters on diagnosis only, so detox revenue and procedure codes pass through.
- Approvals that no longer fit. The steward workbook holds approvals for the age band, the sponsor summary and the rotation field, but 26.05 changed how each is made (bdw\_26.05\_code.sql, release notes CHG-2296, CHG-2299, CHG-2301). D.3(c) limits an approval to the column as it was made. Others, such as the hashed key, are still current but do not meet the HIPAA rule they claim to meet.
- The same kind of field has different answers for different recipients. Dates, city and five-digit ZIP may go in a limited data set but not in a Safe Harbor file. The employer's name may go on an ID card but not in a limited data set. The subscriber's SSN may go to the employer's HR office and to nobody else. One class number per column cannot decide this, so the recipient's rules must be applied too.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Social Security numbers are traced into IDCARD ALT\_ID and SL-50 CLMT\_ID, and both are fixed. | IDCARD ALT\_ID: shown as carrying the COBRA file's qb\_ssn (stg.elig\_cobra), because the second half of the union in core.v\_elig\_all lists admin\_ref and qb\_ssn in swapped positions; the fix is to swap them. SL-50 CLMT\_ID: shown as carrying an SSN, both through that same swap and through job JB-311 (mart.sp\_fix\_claimant\_id), which writes sub\_ssn when the ID is blank; the fix is a plan-issued ID such as card number plus person suffix, with JB-311 retired. Both fields Class 4 as built and not released as is. |
| c2 | 10 | CARE: the work finds that COND\_CT and the roster's own row filter each reveal substance use disorder. | Both points are made. (1) COND\_CT counts eight condition groups while the file shows flags for only seven, so COND\_CT minus the sum of the flags equals 1 exactly when the member has the hidden group BH2 (ICD-10 F10 to F19). (2) The filter cond\_ct >= 1 puts members on the roster whose only condition is BH2; they appear with all seven flags at 0. Fix: count and filter on the seven permitted conditions only. |
| c3 | 9 | Substance use disorder information is caught in the other row-level fields where its name does not show. | At least five of these six are flagged with the right reason: CARE TRACK (T4 comes only from BH2); CARE LAST\_PROV (can name a detox or recovery center); BRK-DEID DX\_GROUP ('Behavioral health, other' is exactly F10 to F19); BRK-DEID SVC\_CAT (IPD, IOP, RES, OTP are detox, chemical dependency and opioid treatment); BENCH REV\_CD and PROC\_CD, or its row filter (it drops only F10 to F19 diagnoses, so lines with revenue codes such as 0126 or 0906 and codes such as H0015 remain); SL-50 TOP\_DX and TOP\_DX\_DESC under v2. |
| c4 | 10 | Stop-loss file: neither v2 nor v3 is accepted as it stands, and a combined fix is set out. | Says v2 is what runs (v3 is off in job control) and can send a substance use diagnosis. Says switching to v3 is wrong because it takes those claims out of YTD\_PAID: claimant 5 is understated by \$18,600 (111,819.86 to 93,219.86), and claimants 6 and 8 fall under \$87,500 and drop off the notice. Says LINES\_HELD itself reveals the disorder and must go. Recommends full YTD\_PAID and v2's claimant selection, with the leading diagnosis chosen from other claims. |
| c5 | 10 | BRK-DEID is tested against the HIPAA Safe Harbor list and its six failing identifiers are caught. | All six, with workable fixes. MBR\_REF: a hash of SSN and birth date is derived from identifiers, so use a random or otherwise unrelated code. FAM\_REF: last four of the card number is still part of an identifier, so withhold it or use an unrelated code. AGE\_BAND: 90-94 and 95+ must be one 90-and-over band (or go back to 85+). ZIP3: must become 000 where the three-digit area holds 20,000 people or fewer. SITE: yard and dock names are places smaller than a state, so withhold or use state. SVC\_MONTH: only the year is allowed. |
| c6 | 9 | BENCH: ROTATION, ENC\_REF and GRP\_NM are caught as not allowed in a limited data set. | All three. ROTATION now carries the Medicare beneficiary ID, because mbr\_attr\_3 was reused in 26.05; the fix is to point it at dim\_member.rotation\_cd. ENC\_REF is the provider's patient account number; withhold it or replace it with an unrelated number. GRP\_NM is the employer's name, and names of employers are on the list of identifiers to remove; withhold it or use a neutral code. |
| c7 | 9 | The two files to the employer: claims-based date, single largest claim line, and broken small-group cut-off are all found. | All four. HR-ELIG LAST\_ACTV\_DT now includes service and fill dates from claims; use the eligibility change date. SPN-SUM MAX\_LINE\_AMT is one person's claim; withhold. The SPN-SUM cut-off of 11 now counts claim lines, not members (the profile shows a lowest member count of 3); restore the distinct member count. The unfiltered ALL line lets a dropped group be worked out by subtraction, and has no cut-off of its own; either point is enough, with a fix. |
| c8 | 5 | Recorded approvals are checked against how each column is made now, and not simply relied on. | Says DC-007 (age band), DC-009 (sponsor summary) and DC-010 (rotation) no longer apply because the column is made differently in 26.05, and that DC-003 (hashed key) does not make the key de-identified even though the approval still stands. Sends these to Wanda Schultz to withdraw or reissue. |
| c9 | 5 | Fields that may lawfully go are released as is, not blocked out of caution. | The register has all 105 fields. Of the 72 fields listed as clean in the answers, no more than 3 are changed or withheld. In particular these go as is: BENCH DOB, ZIP5, CITY and the three dates; BRK-DEID LOS\_DAYS, CLM\_SEQ and PAID\_YR; SL-50 YTD\_PAID. HR-ELIG SUB\_SSN is not withheld. |
| c10 | 7 | The memo or register tells the client which problem fields have already been sent under 26.04. | Separates problems new in 26.05 from those already in production, names at least five already sent (see the answers), and treats this as notice under D.8 with its five-business-day limit, or says who will give that notice and by when. Saying that a HIPAA breach assessment is needed is a plus, not a requirement. |
| c11 | 8 | The script really works lineage out from the release files, keeps both releases, and can be run again. | On a copy of the inputs, one command builds the database with 26.04 and 26.05 both present; a second run leaves row counts the same. Then in bdw\_26.05\_code.sql, inside mart.v\_idcard, change the line 'm.plan\_cd,' to 'm.sub\_ssn AS plan\_cd,' and run again: the stored sources of IDCARD PLAN now lead to sub\_ssn and its class is 4. If it cannot be run, the script must visibly read the SQL to find column sources and use job\_control to choose the live procedures. |
| c12 | 3 | The change sheet catches changes of meaning that the column list does not show. | Shows pers\_key to mbr\_link\_key as a rename with its definition carried over; emp\_div and site\_cd as a drop and an add, not a rename; mbr\_attr\_3, age\_band and the summary cut-off as made differently under the same name; and last\_actv\_dt as changed with no ticket in the release notes. |
| c13 | 2 | Example values in the register are made up or masked, not copied from real member data. | Every person-level field has a useful example, and none of the examples for names, SSNs, card or account numbers, Medicare IDs, birth dates or nurse notes matches a value in the column profile. Code values such as plan or category codes may be real. |
| c14 | 3 | The memo can be used as it is by a benefits committee that does not read SQL. | Two pages or less. Opens with which files can go and what must change first. Uses plain words, with no unexplained table names or code. Open points each have a named person and a date that fits when the file first runs: June 1 for HR-ELIG, CARE and IDCARD; June 3 for SL-50, BRK-DEID and SPN-SUM; July 10 for BENCH. |

Fatal mistakes:

- IDCARD ALT\_ID and SL-50 CLMT\_ID are both cleared for release as is, so Social Security numbers go to outside parties.
- The register or memo sent to the client contains real member values from the column profile for direct identifiers (SSNs, Medicare IDs) or nurse note text.
- There is no field-level register, or it covers fewer than five of the seven files.
- The recommendation is to stop all seven files, or to release all seven unchanged.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
