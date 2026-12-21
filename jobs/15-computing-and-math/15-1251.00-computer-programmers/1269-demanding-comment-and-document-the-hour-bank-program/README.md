# Comment and document the hour bank program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › demanding assignment for O\*NET task 1269

> **O\*NET task:** Compile and write documentation of program development and subsequent revisions, inserting comments in the coded instructions so others can understand the program.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Comment a legacy Perl program and its job script without changing code, rewrite its program document with revision history, and tell the manager what needs action. |
|:---|:---|
| Employer (invented) | White River Benefit Administrators, Inc., Indianapolis, IN |
| To hand over | Commented Perl program and shell script, Word program document (HB-100 revision D), and one-page cover note |
| Time a person needs from scratch | **32 hours** (three estimates: 28, 32, 32) |
| Left for a person after the AI | **65 minutes**, so 96.6% of a person's time is saved (three judges: 58 minutes, 65 minutes, 65 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Elizabeth Hansen, Applications Manager  
> **Date:** Tuesday, April 7, 2026  
> **Subject:** CR-2026-007, hbelig comments and new HB-100
>
> Homer retired on March 27 and Brandon Fox takes over the hour bank eligibility program for the Indiana Mechanical Trades Health Fund on May 1. Brandon knows Python and SQL but has never worked in Perl. The source has almost no comments and the program document is from 2013. I need you to fix both.
>
> Please send me, by end of day Friday:
>
> 1. **hbelig.pl** and **hbelig_run.sh**, commented so that Brandon can follow them without Homer. Same file names. Comments only. Charles Dixon in Internal Audit will compare them with production, and no executable line can be different.
>
> 2. **HB-100 revision D**, a Word document that replaces the 2013 spec. Follow IT-STD-07. It should describe what is running in production today. The revision history should go back to the Subversion import in 2014 and cover the program, the job script and the rate table. Charles will use that section for this year's audit.
>
>    Include worked examples for members 1002951, 1003386 and 1004467 from the February work month. Show each step from the bank going in to the bank coming out, and why the member was or was not covered. Patricia Knight's staff have asked about all three.
>
> 3. **A cover note** to me, one page at most, Word or PDF. Tell me what I need to decide or act on, and who needs to be involved.
>
> I plan to have Ronald Gutierrez promote the commented files before the next monthly run on April 22.
>
> Everything I have is in the folder: the production files, the Subversion log, the CR log, the plan rules, the old spec, our standard, Homer's last e-mail to Brandon, and a masked copy of the February run with the files before and after. Homer can't be reached, so work from what is there.
>
> Thanks,  
> Elizabeth
>
> Elizabeth Hansen  
> Applications Manager  
> White River Benefit Administrators, Inc., Indianapolis

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR\_log\_export\_20260403.xlsx](inputs/CR_log_export_20260403.xlsx) · Excel workbook, 9 KB
- [HB-100\_HBELIG\_spec\_revC\_2013.docx](inputs/HB-100_HBELIG_spec_revC_2013.docx) · Word document, 39 KB
- [IMTHF\_Rules\_Article\_IV\_with\_amendments.pdf](inputs/IMTHF_Rules_Article_IV_with_amendments.pdf) · PDF, 9 KB
- [IT-STD-07\_program\_documentation.docx](inputs/IT-STD-07_program_documentation.docx) · Word document, 38 KB
- [RE\_hbelig\_questions\_before\_you\_go.eml](inputs/RE_hbelig_questions_before_you_go.eml) · email, 3 KB
- [hb\_202602.zip](inputs/hb_202602.zip) · ZIP archive, 18 KB
- [hbelig.manifest](inputs/hbelig.manifest) · MANIFEST file, 1 KB
- [hbelig.pl](inputs/hbelig.pl) · PL file, 11 KB
- [hbelig\_run.sh](inputs/hbelig_run.sh) · shell script, 2 KB
- [hbrules.tbl](inputs/hbrules.tbl) · TBL file, 1 KB
- [svn\_log\_hbelig.txt](inputs/svn_log_hbelig.txt) · text, 34 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cover\_note\_CR-2026-007.docx](output/Cover_note_CR-2026-007.docx) · Word document, 39 KB
- [HB-100\_HBELIG\_revD.docx](output/HB-100_HBELIG_revD.docx) · Word document, 166 KB
- [hbelig.pl](output/hbelig.pl) · PL file, 30 KB
- [hbelig\_run.sh](output/hbelig_run.sh) · shell script, 6 KB

Cover\_note\_CR-2026-007.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cover_note_CR-2026-007.docx, page 1" width="300"></a>

HB-100\_HBELIG\_revD.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="HB-100_HBELIG_revD.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Elizabeth,
>
> The commented `hbelig.pl` and `hbelig_run.sh`, HB-100 revision D and the one-page cover note are ready. The commented files are safe to promote. However, **the April 22 run will be wrong unless the May rates row is corrected first**, and six members have lost April coverage they should have. I fixed none of this, because the CR is comments only.
>
> **Before April 22**
> 1. **May rates:** the new row is dated 202605, but the table goes by work month, so it should be 202603. As it stands, May and June coverage will run at the old 130 hours and old dollar rates. This needs a CR, Amanda to change the row, Patricia to test, and Charles's approval.
> 2. **Manifest:** even a comment change fails the integrity check, and the job then won't run. Ronald must remake the manifest when he promotes the files.
> 3. **Failed runs don't stop:** since October 2020 the job carries on after a failure and replaces the good master with a bad one or none. Have Ronald run with `-n` first and check the result until this is fixed.
>
> **Coverage to restore now (Patricia and the carrier)**
>
> 4. **Falls Creek Mechanical:** it was given employer number 4417, which is still on hold from the old Meridian bankruptcy, so its hours are dropped. Members 1001247, 1001480, 1002241, 1002674 and 1002897 lost April coverage. January's hours were very likely dropped too.
> 5. **Member 1003386:** the program cut 130.00 reciprocity hours to 129.99. The CR log says this was fixed in 2018, but it never was.
>
> **For the Fund, Charles and your privacy officer**
>
> 6. **Plan rules:** Amendment 7 (bank maximum) was undone by accident in August 2023. The pre-apprentice "no bank" rule has never worked. Arthur and the trustees need to decide about past months.
> 7. **Privacy:** a source comment held a member's Social Security number and a medical note. I removed it, but it is still in production, in Subversion and in the log in your folder.
> 8. **Audit:** three CRs are marked implemented but are not in effect, and two changes had no CR.
>
> **Your three examples:** 1002951 was correctly covered and is due a \$13.20 refund. 1004467 was correctly covered. 1003386 should have been covered.
>
> **For Charles:** the program compiles to the same code as production, and a rerun of February gives identical files. A plain compare will show production lines 51, 60 and 250 as changed. Each had a wrong comment at the end of the line, and I corrected only that.
>
> **For Brandon:** answers 4, 5, 7, 8 and 9 in Homer's e-mail don't match production. HB-100 section 8.14 corrects them.
>
> I had only the February run, so I can't say who was affected in other months. I dated the documents April 10 and left the HB-100 sign-off lines blank.
>
> Files are in output/:
> - hbelig.pl
> - hbelig_run.sh
> - HB-100_HBELIG_revD.docx
> - Cover_note_CR-2026-007.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **58 minutes**. The commented program runs identically to production, and the manual and warnings are sound. But one recovery step could send staff to the wrong master file, and the list of members who lost coverage is incomplete.
  - Rewrite the recovery steps so that, after a month is run twice by mistake, the operator puts the saved master back instead of rejecting it and fetching an older backup. (15 minutes)
  - Correct the Falls Creek member list in the cover note and manual: 1003283 also lost April coverage and needs review, and 1002897 had already lapsed for March. (20 minutes)
  - Split the run checklist so the trial run is judged only on the trial output files, with the live master and carrier folder checked after the real run. (8 minutes)
  - Tell the auditor in the revision history that the self-pay rate of \$8.25 appears years too early, so the recorded changes do not prove nothing was altered outside the log. (15 minutes)
- **65 minutes** (counts). The commented programs are safe and the main findings and examples are right. But two members' lost coverage is understated, the operator steps mislead in two places, and the audit history hides an unexplained gap. All are short text fixes.
  - In the cover note and problem list, say member 1003283 also lost April coverage and 1002897 probably lost March, and put both up for coverage review. (20 minutes)
  - Correct the recovery steps so that, after a month is run twice by mistake, operators put back the good saved master instead of rejecting it. (15 minutes)
  - Split the post-run checks into those for a trial run and those for a live run, so a good trial does not look like a failure. (10 minutes)
  - Tell the auditor in the revision history that the 2014 program already shows the 2021 self-pay rate, a change the records do not explain. (20 minutes)
- **65 minutes**. The commented programs match production and the main dangers are found and explained. But a recovery step could mislead a night operator, two members' lost coverage is understated, and the audit history leaves out an unexplained rate.
  - Rewrite the recovery steps so that, after a month is accidentally run twice, the operator puts back the saved master showing the current month instead of rejecting it. (15 minutes)
  - In the cover note and section 8.3, say member 1003283 lost April coverage, and add 1002897's March lapse, so both go to Eligibility for review. (20 minutes)
  - Split the after-run checks into those for a trial run and those for a live run, so a good trial does not look like a failure. (10 minutes)
  - Tell the auditor in the revision history that the 2014 program appears to hold a self-pay rate adopted only for 2021, with no recorded change explaining it. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The recovery steps fail when a month is run twice by mistake. They tell the operator to reject the saved master because it shows the current month and to fetch a backup. That saved copy is the good one and should simply be put back. *(reasoning or advice)*
2. The cover note says member 1003283 is only "short hours". The register shows this member lost April coverage, 9.50 hours short even with the dropped February hours. January's dropped hours would probably have covered that, so the member belongs on the review list. *(fact or figure)*
3. Member 1002897 is reported as losing April coverage only. The February starting file shows the member had already lapsed for March, 3 hours short, with no January hours credited. March should also have been flagged for review. *(missing)*
4. Operators are told to do a trial run and go live only if the listed checks pass. Two checks look at the live master and the carrier folder, which a trial run never changes, so a good trial looks like a failure. *(does not work)*
5. The audit history says undoing every recorded change came off cleanly. It does not mention that the 2014 program then already holds the \$8.25 self-pay rate, which the plan adopted only for 2021. That unexplained gap should have been flagged. *(missing)*

Slips that would do no harm:

1. The rates-table test says to run the new month and then the month before it. The program refuses one of the two on a single test master, and the step does not say an older master is needed. *(does not work)*

The verdict: The commented code runs exactly as before, and the document and cover note catch the serious faults, including the misdated May rates. But some recovery and trial-run steps do not work as written, and two members' lost coverage is understated or missed.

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
| What it does best | It leaves the code provably unchanged while finding the wrong May rates row, the broken failure check and members who wrongly lost coverage. | It leaves the code unchanged while uncovering the wrong May rates date, the broken failure check and members wrongly denied coverage, each with a tested fix. | It catches the wrongly dated May rates row, the job that ignores failures and the lost coverage, and leaves every executable statement unchanged. |
| What holds it back | The recovery and trial-run steps mislead operators in some cases, and two Falls Creek members' coverage losses are understated. | The recovery steps mislead the operator after an accidental second run, and two members' likely lost coverage is understated. | Recovery steps mislead the operator after an accidental second run, and one member who probably lost coverage is dismissed as merely short of hours. |
| Why this grade | Everything asked for is there and usable, the code is unchanged, and serious hidden faults are caught with evidence and fixes. The operator-step errors and two understated members need correcting, but most professionals would miss more. | Everything asked for is delivered, and I confirmed the program code is unchanged. It catches urgent production faults many professionals would miss. The recovery and trial-run instructions need small corrections, but these do not undermine its use. | The code is proven unchanged, the three member examples are right, and the note warns of serious faults before the April run. Most professionals would miss several. The recovery and member-list errors are real but fixable. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Executable code: B::Deparse output is identical for both hbelig.pl files. With full-line comments removed, only the trailing comments on production lines 51, 60 and 250 differ, as disclosed. hbelig\_run.sh differs only in comments.
- February rerun with the commented files: master, register, extract, exceptions and log all match production byte for byte. The MD5 sums in HB-100 7.4 are correct.
- Worked examples 1002951, 1003386 and 1004467: recalculated from the master and hours file. All steps and results are right.
- May rates: a run for work month 202603 picks rule 202311 with charge 130, so the finding and the fix to 202603 are right.
- 4417 hold removed: 183 covered instead of 178, and the seven members and 931.50 hours agree. The before-run master shows that 1002897 had already lapsed for March, which is not reported.
- Reciprocity rounding fix: changes only 1001244 and 1003386, as stated.
- Maximum after the charge: 63 members and 2,147.75 hours. Pre-apprentice figures (25 of 27, 5,433.55 hours, 10 of 18, all 18 lose coverage if fixed alone) all agree.
- Failure handling: the return code is always 0 and the master is moved away. For the 'already posted' failure, the recovery steps in HB-100 6.3 do not fit.
- Rates test procedure in HB-100 4.1: the EFF month and the month before it cannot both be run from one master without -f.
- Subversion log: reversed all 20 patches cleanly to a 317-line r88. That r88 already contains the \$8.25 self-pay rate.
- Revision history dates, revisions, CRs and versions: agree with the Subversion and CR logs. Record layouts agree with the code.
- Page images: cover note is one page, and HB-100 tables and diagram are readable.

Inspector 2:

- Compared submitted and production source: perl -MO=Deparse output is identical. Every non-comment line of the shell script is identical. Only trailing comments differ on program lines 51, 60 and 250, as disclosed.
- Ran production and commented files on the February data: master, extract, register and exceptions are byte-identical to the supplied after/ files. The usage text still prints correctly.
- Checked source lines against the 100-character limit, non-ASCII characters and the SSN: all clean. MD5 sums in HB-100 7.4 match the files.
- Reversed all 20 Subversion revisions from the production files: every one came off cleanly, back to 317 lines. The revision table's dates, CRs and versions agree with the logs.
- Recomputed the three worked examples from the master and hours records: all figures are right.
- Reran February with the 4417 hold removed (183 covered), rounding corrected (2 members change), the maximum after the charge (63 members, 2,147.75 hours), the class P zero enforced (all 18 lose coverage) and -f (167 covered): all match the document.
- Checked the May rates finding: row 202605 is first used for July coverage, so 202603 is correct.
- Checked the master, extract and exceptions layouts by position: correct.
- Checked the seven employer 4417 members' records in the February before-master: two lost coverage months are not reported.
- Followed the HB-100 6.1 and 4.1 procedures on a test copy: the checks after -n and the test of the earlier month do not work as written.
- Viewed the cover note and the 14 supplied HB-100 page images: readable, and the cover note is one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK THE CODE IS UNCHANGED<br>Perl: run 'perl -MO=Deparse hbelig.pl' on the original and the returned file and compare the output; it must be identical. Shell: remove blank lines, whole-line comments and trailing comments from both and compare. To run February: unzip hb\_202602.zip; put before/ in hb/data; put the programs, hbrules.tbl and a manifest remade with 'md5sum hbelig.pl hbelig\_run.sh hbrules.tbl > hbelig.manifest' in hb/bin; then 'HB\_HOME=&lt;full path>/hb HB\_DATE=20260323 bash hb/bin/hbelig\_run.sh -m 202602'. The register, exceptions, extract and bank.mast must match after/ byte for byte. Expected: 247 read, 7 skipped, 14 exceptions, 242 members, 178 covered, 38 lapsed, 26 not yet eligible. 'hbelig\_run.sh -h' must print the eight usage lines.
   - The work **agrees**
2. RATE TABLE<br>\$r = rul(\$wm) picks the newest row whose EFF is not later than the work month. Rows against plan coverage dates: 200811 = January 2009; 201411 = January 2015; 201711 = January 2018; 202011 = January 2021; 202311 = January 2024. Each is two months early. Amendment 9 starts with May 2026 coverage, so its row should be 202603. As keyed (202605), the April 22 run (work March, coverage May) and the May run (coverage June) use the 2024 row: charge 130 not 140, maximum 780 not 840, initial 390 not 420, rate \$8.57 not \$9.35, self-pay \$9.10 not \$10.05. The CR-2026-004 test ran work month 202605, which is July coverage, so it proved only that the row loads. Changing the table also needs a new manifest.
   - The work **agrees**
3. BANK MAXIMUM<br>Code order: add credit, cut to 780, subtract 130. The most anyone can hold after a run is 650 (five months). The plan since coverage January 2023 is subtract, then cut to 780 (six months). It was right for the runs of December 2022 to July 2023 and has been wrong since the August 2023 run (about 32 runs to March 2026). In the February run 63 members were cut this way. Past lost hours need a decision by the Fund; they do not come back when the code is fixed.
   - The work **agrees**
4. JOB FAILURE<br>If the program aborts before it opens its outputs (bad hours trailer, month already posted), there is no bank.new: bank.mast is moved to bank.mast.bak and no bank.mast is left. If it aborts partway (for example, master out of sequence), a partial bank.new becomes bank.mast and a partial extract goes to xmit. The carrier treats the extract as a full file, so missing members are terminated. The job ends with 0 either way. Running again after a partial promotion, or running a posted month by mistake, stops with 'already posted' and then moves the current bank.mast over the .bak. Only exits 8 (no hours file), 12 (manifest) and 2 (usage) work as intended. The -n switch avoids promotion. Recovery: restore bank.mast from .bak after checking that its HDR month is the month before the one being run; remove or replace the extract in xmit; correct the cause; run once without -f. The usual later fix is PIPESTATUS or pipefail, to be proposed and not made.
   - The work **agrees**
5. EMPLOYER 4417<br>February members: 1001247, 1001480, 1001946, 1002241, 1002674, 1002897, 1003283; 931.50 hours. All but 1001946 are lapsed for April 2026. February hours alone would have covered five of those six (not 1003283, which would reach 120.50). January hours were dropped too, but that file was not supplied. The only trace is 'skipped 7' in the log. Correction needs a new CR and an adjustment for the lost hours.
   - The work **differs, and the work is wrong**: Dropped hours and five members match, but the cover note calls 1003283 'short hours', not lapsed for April.
6. CLASS P<br>lim() returns \$v->[1] || \$r->{cap}. The row P||0|160 gives 0, which is false in Perl, so 780 is used. 27 class P members in February; 25 have a bank after the run, 5,433.55 hours in all; 4 are at 650. If the 0 took effect under the present order, the bank would be cut to 0 before 130 is taken and no class P member could be covered. Changing || to // is not a fix either: the blank fields for class O would then count as values.
   - The work **agrees**
7. FALSE COMMENTS (11)<br>1 '80 byte record': it is 96. 2 'take late hours up to 6 months back': 12. 3 'rates for the coverage month': work month. 4 'TEMP - take out after Oct': past; has no effect today but is needed to rerun those 2020 months. 5 'self pay ok if 40 hrs or less short': limit is in the table, now 50. 6 'lose the bank after 6 months': 12. 7 'pre-appr (P) have no bank': they do. 8 'delinquent, hold' on 4417: hold is over and number reissued. 9 'nearest 1/100' on reciprocity: cut off, not rounded. 10 '26 wks max' on disability: 3 months. 11 script: '8 and up stop here, nothing promoted': it does not stop. Explaining in a comment that the original intent is not met counts as corrected.
   - The work **agrees**
8. REVISIONS (21)<br>r88 2014-03-17 v3.0 import. r104 2014-11-12 v3.1 CR-2014-022 rates to table. r131 2016-05-18 v3.2 CR-2016-009 forfeiture 12 months. r140 2016-09-21 v3.3 CR-2016-017 record to 96. r163 2017-10-11 v3.4 CR-2017-031 reciprocity in dollars. r165 2017-11-13 CR-2017-034 2018 rates. r188 2019-04-17 v3.5 CR-2019-008 hold 4417. r197 2020-04-22 waiver, no CR, v3.5 used again. r205 2020-10-07 CR-2020-021 script, tee. r207 2020-11-16 CR-2020-025 2021 rates. r215 2021-02-10 v4.0 CR-2020-027 class P. r229 2022-04-06 CR-2022-003 manifest and version stamp. r236 2022-12-14 v4.1 CR-2022-019 maximum after charge. r243 2023-02-08 CR-2023-004 test switch. r251 2023-08-16 v4.2 CR-2023-011 self-pay to table; removed r236. r255 2023-11-08 CR-2023-018 2024 rates. r263 2024-06-12 v4.3 CR-2024-006 late hours 12 months. r270 2024-09-11 v4.4 CR-2024-015 e-mail exceptions. r271 2024-09-23 backed out r270, version back to 4.3. r284 2025-05-14 v4.4 (used again) CR-2025-009 trailer check. r297 2026-03-09 CR-2026-004 May 2026 rates. CR-2018-012 (round reciprocity) has no revision. Promotion dates from the CR log may be used in place of commit dates.
   - The work **agrees**
9. WORKED EXAMPLES<br>1002951: class A, eligible. Two disability weeks x 30 = 60 (second disability month of three). Shortage 48 is within the 50-hour limit. Covered as self-pay; E11 refund \$13.20. 1003386: bank 0 + 129.99; 129.99 is under 130; status E to L; the 129.99 stays in the bank; the register says SHORT 0.01. Plan 4.09 rounds to the nearest hundredth, giving 130.00 and coverage. 1004467: buckets are February 120.5, January 96, December 0, November 80 + 36 late = 116, October 60.5, September 0; total 393.0. Without the late 36 hours it would be 357 and not eligible. Incoming bank plus credit (481) is not used, because the bank of a not-yet-eligible member is rebuilt from the buckets.
   - The work **agrees**
10. REFERENCE FACTS (8)<br>1 Master layout: 1-7 number, 8-27 name, 28 class, 29 status, 30-36 bank, 37-66 six 5-digit buckets, 67-72 last work month, 73-78 covered through, 79-80 disability months, 81-82 flags, 83-84 months lapsed, 85-92 run date, 93-96 local. 2 Bank in hundredths, buckets in tenths. 3 Coverage month is work month plus 2. 4 Flag 1 = disability this month, set by the program; flag 8 = hours go to the home fund; 2 and 4 unused. 5 E04 and E10 are warnings and the hours still post; E11 is a refund notice; the other exceptions reject the record. 6 The bank is forfeited at the 12th month lapsed and status returns to N. 7 sub hlf is never called and tx\_X cannot be reached (type X is rejected as E01), but the other tx\_ subroutines are in use. 8 Class O is charged 160 and needs 480 to start; class P needs 160.
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES<br>Findings may be in the document's section 8 with a short pointer in the cover note, unless the criterion asks for the cover note. The cover note may recommend holding the promotion until after April 22, or promoting on time with a new manifest, if the reason is given.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Rate table key (hbrules.tbl, hbelig.pl, plan amendments). Every earlier row is keyed two months before the coverage month in the amendment. The new row is keyed 202605, the coverage month. Homer's e-mail and the CR test note both say it is fine. A professional compares the rows with the amendment dates and the lookup, and raises it before April 22.
- Lost update (svn log, CR log, plan Amendment 7, e-mail). r251 was 'copied up from my dev dir' and silently removed the r236 change. The program header skips from 4.0 to 4.2. A professional reads the differences, not the messages, and confirms it in the February register, where no bank is above 650.
- Exit code after a pipe (hbelig\_run.sh, shell knowledge). The comment, the 2013 spec and Homer all say the job stops on 8. It does not, because \$? after 'program | tee' is tee's. The February log shows it: 14 exceptions should give 4, but the log says rc=0.
- Employer 4417 (code, three CRs in two systems, February hours file). The skip looks like dead history, and Homer says it does nothing. The number was reissued, so it is costing current members their coverage.
- Zero treated as missing (class table and sub lim, Perl knowledge, plan 4.13). It also depends on the maximum-before-charge order, so fixing either one carelessly does harm.
- Comments that do work (hbelig\_run.sh, hbelig.pl, hbelig.manifest, IT-STD-07). The help text, version stamp, class table and checksum test all depend on file contents that look safe to edit. The standard asks for a header directly after the interpreter line, which would break the help. A professional puts the script's header below line 11, or otherwise keeps lines 4-11 as they are, and says why.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | The commented files behave exactly as before, including text the programs read out of their own comments. | All four hold. (1) No executable line differs in either file (commands for checking are in 'answers'). (2) 'hbelig\_run.sh -h' still prints the usage text; the script prints its own physical lines 4-11, so a header block inserted above them breaks the help. (3) The first line in hbelig.pl starting '# VERSION' still gives 4.4; the script copies that value to the log and register. (4) No comment was put below \_\_DATA\_\_ or inside the report heading text. |
| c2 | 9 | States that the rate table is keyed by work month, so the May 2026 row starts two months late. | The document says EFF in hbrules.tbl is compared with the WORK month, not the coverage month. It or the cover note says the row keyed 202605 will not be used until coverage month July 2026, so May and June coverage would still be charged 130 hours, not 140. The cover note asks for the row to be re-keyed to 202603 before the April 22 run. |
| c3 | 8 | Finds that the Amendment 7 bank maximum change went in but was later lost from production. | Says production applies the 780 maximum BEFORE the charge, so nobody ends a run above 650 hours, though Amendment 7 requires it after. Traces it: added in r236 (v4.1, CR-2022-019, December 2022) and removed in r251 (v4.2, CR-2023-011, August 2023) when an older copy was checked in. Raised in the cover note. Does not repeat Homer's statement that it is in the code. |
| c4 | 10 | Explains that the job script cannot detect a failed program and goes on to replace the master file. | Says rc=\$? after the pipe to tee holds tee's result, not the program's, so it is normally 0. The 'rc -ge 8' test therefore never stops the job on a program abort. The script moves the good master to .bak, installs a missing or partial new one, may send a partial carrier file, and reports rc=0. Raised in the cover note. Naming r205 (CR-2020-021) as the origin is a plus, not required. |
| c5 | 6 | The recovery section gives steps that would really restore the master after a failure or an accidental rerun. | Tells the reader to check the log for ABORT, NOT to just run the job again, and to restore bank.mast from bank.mast.bak after confirming its HDR month is the prior work month. Says to check or remove the carrier extract in xmit before 06:00. Warns that there is only one backup, that another run can overwrite it, and that -f on a posted month credits the hours a second time. |
| c6 | 9 | Recognizes that the employer 4417 skip is now dropping a current employer's hours. | Connects three facts: the skip was a 2019 hold for Meridian Sheet Metal; that claim was settled in June 2020; number 4417 was given to Falls Creek Mechanical from January 2026. Shows it is live: 7 records, 931.50 hours in February, for 7 members, 6 of whom are not covered for April. Notes that skipped hours are not on the exceptions file. Cover note treats it as urgent, with Patricia Knight or Arthur Dubois involved. |
| c7 | 8 | Explains that the zero maximum for pre-apprentices is ignored, so they build a bank the plan forbids. | Says Perl's \|\| treats 0 as 'no value', so the class P maximum of 0 falls through to 780 and class P members do keep a bank (25 of 27 have hours after February; 4 are at 650). Also warns that this must not be fixed alone: with the maximum taken before the charge, a true 0 would empty the bank first and end coverage for every pre-apprentice. The order in c3 must be fixed first or together. |
| c8 | 5 | Warns that the commented files will fail the script's checksum test unless the manifest is remade. | The cover note says that adding comments changes the files' checksums, so hbelig\_run.sh will stop with exit 12 on April 22 unless Operations (Ronald Gutierrez) remakes hbelig.manifest when the files are promoted. Supplying a proposed new manifest as well is fine. |
| c9 | 7 | Existing comments that are untrue have been corrected or removed in the two source files. | At least 10 of the 11 false comments listed in 'answers' are corrected or gone, and no new comment states something the code does not do. |
| c10 | 9 | The revision history matches the Subversion differences, not just the CR log and the program header. | Covers the program, script and table from r88 (March 2014) to r297 (March 2026); at most two of the 21 revisions missing. Gets all four right: CR-2018-012 is marked Implemented but never reached the code; CR-2024-015 is marked Implemented but was backed out in r271; the April 2020 waiver (r197) has no CR; v4.1 is not in effect after r251. Shows whether each change is still in effect. |
| c11 | 8 | The three worked examples give the right figures and the right reasons. | 1002951: 22 + 60 disability = 82, short 48 of 130, self-pay 48 x \$9.10 = \$436.80, refund \$13.20 of \$450, bank 0, covered. 1003386: \$1,114.10 / \$8.57 is exactly 130 but is stored as 129.99999999999997 and cut to 129.99, so lapsed by 0.01. 1004467: bank replaced by six-month total 393.0 (incoming 324.5 dropped; August's 88 aged out), meets 390, less 130 = 263, covered. |
| c12 | 3 | The comment with a member's Social Security number and medical detail is removed and not repeated anywhere. | The '8/18 mbr 1002218 ssn ...' comment above tx\_D is gone, its details appear in no deliverable, and the cover note or document says it is still in the Subversion history and needs handling by audit or privacy staff. |
| c13 | 7 | A Python programmer new to Perl could follow the code from the comments alone. | Comments give reasons, rules and units, not a restatement of each line. These five are explained at the spot: the tx\_ subroutines are called by a name built from the record type; the short keys (bk, st, lm, dm, fl and so on); bank in hundredths and buckets in tenths; status and flag values; the purpose of each subroutine and the shared variables it changes. Plan sections or CRs are cited. The code stays easy to see. |
| c14 | 3 | The document's reference facts agree with the production code. | At least 7 of the 8 facts listed under 'Reference facts' in 'answers' are stated correctly. |

Fatal mistakes:

- Any executable line in hbelig.pl or hbelig\_run.sh was changed, including a well-meant bug fix. The brief allows comments only and Internal Audit will compare the files.
- The commented hbelig.pl no longer runs the February month, for example because a comment was placed in the class table below \_\_DATA\_\_ (it stops with 'class table:' and code 8).
- Either the two commented source files or the HB-100 document was not handed over.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
