# Specify database access for a benefits administrator

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › demanding assignment for O\*NET task 1305

> **O\*NET task:** Specify users and user access levels for each segment of database.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide what every person, service account and outside party may reach in a claims database, then write the specification, the script and a memo. |
|:---|:---|
| Employer (invented) | Rimrock Benefit Administrators, Inc., Rapid City, SD |
| To hand over | Excel access specification, one SQL Server script and a Word memo of up to two pages |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 40) |
| Left for a person after the AI | **1 hour 45 minutes**, so 95.1% of a person's time is saved (three judges: 85 minutes, 1 hour 45 minutes, 1 hour 48 minutes) |
| Mistakes that matter | **9**, and 3 harmless slips |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joan Moreno <jmoreno@rimrock-benefit.com>  
> **To:** Database Administrator (adm-dba)  
> **Date:** Tuesday, November 10, 2026, 8:12 AM  
> **Subject:** Fwd: Who can get into RimClaims, and to what
>
> Good morning! Forwarding Ama's note below. I meant to send this Friday and then the furnace guy came, so here we are.
>
> Short version: we need to decide, for everybody, what they can get to in each part of RimClaims and at what level, and then make the database match. Please make the calls. Everyone has told Raymond what they'd like (that thread is attached) but IS-07 is the rule. If somebody is going to lose something or hear no, including me or Bruce, just tell me so I can talk to them first.
>
> What I'd like back by end of day Wednesday the 18th:
>
> 1. **An Excel workbook (.xlsx)**, the access specification. Every person, service account and outside party, each part of the database, the level they get and why. It should say who is primary and who is backup where IS-07 asks for that.
> 2. **One SQL script (.sql)** that takes RimClaims from how it is today to what the workbook says. Raymond will run it on the restored copy Thursday and for real Sunday the 22nd, 6 to 10 a.m. He'll run it top to bottom, so put anything he has to check or know in the comments.
> 3. **A Word memo to me (.docx), two pages at most.** What changes and for whom, what I have to decide, and anything left over that you aren't comfortable with.
>
> Everyone needs to be able to do their job Monday morning, and the check run has to go out Tuesday the 24th like always. Thanksgiving week, naturally.
>
> Everything I could think of is attached. Raymond did the exports Friday.
>
> Thank you!!  
> Joan
>
> ---------- Forwarded message ----------  
> **From:** Ama Hicks  
> **To:** Joan Moreno  
> **Date:** Thursday, November 5, 2026, 3:26 PM  
> **Subject:** Who can get into RimClaims, and to what
>
> Joan,
>
> Northern Hills Schools starts January 1 and Exhibit C says they get our access specification by December 1, with our word that it is in effect. The last one we wrote is from 2019 and half the people on it are gone. The auditors start on the 30th and will ask for the same thing.
>
> IS-07 was approved last month, so the rules are settled. What we don't have is the list itself: who, which part of the database, what level, and why. I'll make the Trust's version from the workbook.
>
> Could the DBA take this on?
>
> Ama

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AD\_group\_members\_2026-11-06.csv](inputs/AD_group_members_2026-11-06.csv) · CSV table, 3 KB
- [ClaimWright\_11.4\_screen\_map.xlsx](inputs/ClaimWright_11.4_screen_map.xlsx) · Excel workbook, 9 KB
- [IS-07\_Database\_Access\_v2.1.pdf](inputs/IS-07_Database_Access_v2.1.pdf) · PDF, 8 KB
- [NHSBT\_Agreement\_Exhibit\_C.pdf](inputs/NHSBT_Agreement_Exhibit_C.pdf) · PDF, 5 KB
- [RE\_database\_access\_what\_you\_need.eml](inputs/RE_database_access_what_you_need.eml) · email, 3 KB
- [RimClaims\_permissions\_2026-11-06.xlsx](inputs/RimClaims_permissions_2026-11-06.xlsx) · Excel workbook, 13 KB
- [RimClaims\_schema\_2026-11-06.sql](inputs/RimClaims_schema_2026-11-06.sql) · SQL code, 58 KB
- [RimClaims\_system\_notes.docx](inputs/RimClaims_system_notes.docx) · Word document, 38 KB
- [Staff\_list\_Nov\_2026.xlsx](inputs/Staff_list_Nov_2026.xlsx) · Excel workbook, 8 KB
- [Who\_does\_what\_Oct\_2026.docx](inputs/Who_does_what_Oct_2026.docx) · Word document, 38 KB
- [object\_usage\_2026-08-08\_to\_2026-11-05.csv](inputs/object_usage_2026-08-08_to_2026-11-05.csv) · CSV table, 23 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_RimClaims\_access.docx](output/Memo_RimClaims_access.docx) · Word document, 39 KB
- [RimClaims\_access\_change\_2026-11-22.sql](output/RimClaims_access_change_2026-11-22.sql) · SQL code, 136 KB
- [RimClaims\_access\_specification.xlsx](output/RimClaims_access_specification.xlsx) · Excel workbook, 56 KB

Memo\_RimClaims\_access.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_RimClaims_access.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_RimClaims_access.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Joan,
>
> The workbook, the script and your two-page memo are ready. The access list follows IS-07 with one shortfall: bank reconciliation has a primary (Martha) and no backup. Everyone keeps the screens they need for Monday. On Tuesday the 24th, e1011 builds the check run and Alice releases it as always.
>
> **Please talk to these people before Sunday:**
> - **You:** you no longer release check runs. Only you and Lori may override claims, and IS-07 never lets one person do both. Bruce becomes Alice's backup.
> - **Bruce:** his full access ends, including looking up a client's claim from home. He needs the release walk-through before Tuesday.
> - **Alice:** she loses bank change approval, voids and the reconciliation.
> - **Peggy:** she takes over bank change approvals, with you as backup.
> - **Martha:** she stops creating logins and takes the reconciliation back.
> - **Lori:** she gets three noes: our own plan, the provider screen for e1010 and e1014, and e1017 adjudicating.
> - **e1010, e1014, e1017, e1023 and Minh:** each loses something too; the memo says what.
>
> **You need to decide:**
> 1. Who do we train as the second person on bank reconciliation? I suggest Peggy.
> 2. How do we cover January claims without e1017?
> 3. Who decides appeals on our own plan? As IS-07 is written, nobody can.
> 4. Will you, Ama and Bruce sign off on two written exceptions for system accounts?
>
> **For Ama now:** Great Plains Re's login opened claim notes twice on October 1, which it should never have been able to do. She should decide whether that has to be reported.
>
> **Before Raymond runs it:**
> - **Testing so far:** I ran the script on a rebuilt RimClaims with made-up data, and it passed. It has not touched your real copy, ClaimWright or anyone's Excel workbooks, so Thursday is the first real test. Raymond's checklist is at the top of the script.
> - **Deleted for good on Sunday:** the March safety copy of the member table and the custom query tool Minh asked to keep. If you want to keep the March copy, tell Raymond before then.
> - **December 1 letter:** Ama should confirm to the Trust only after she has Sunday's results.
>
> I gave Alice the January 1099s because nobody was named for them. Tell me if that should be someone else.
>
> Files are in output/:
> - RimClaims_access_specification.xlsx
> - RimClaims_access_change_2026-11-22.sql
> - Memo_RimClaims_access.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **85 minutes**. The access decisions are sound and the script largely matches them. But the list misstates some people's access and will go into a contract, and a few script instructions and memo points could mislead people on the day.
  - Correct the access list to show that the review nurse can open member records, on both sheets that say she cannot, because the client's contract copy comes from it. (10 minutes)
  - Correct the staff health plan labels for the electronic-files analyst, President and accounting staff, and list the analyst's access to raw staff records as an exception needing written approval. (20 minutes)
  - Make the script stop and undo everything if any single report view fails, as its instructions promise, then rerun it on the practice copy. (20 minutes)
  - Have the script create the three staff logins it assumes already exist, so Thursday's test does not halt with a misleading error. (5 minutes)
  - Rewrite the emergency instruction to say that switching off the row rules exposes staff-plan, own and family records to everyone with those screens, not just examiners. (5 minutes)
  - Tell Joan that nobody can maintain Peggy's own or family staff-plan enrollment, and add it to the memo and gaps list with a suggested way round. (15 minutes)
  - Add to the memo what Peggy loses in claim search, including looking up terminated staff-plan members, and say that two things are permanently deleted, not one. (10 minutes)
- **1 hour 45 minutes** (counts). The access decisions are sound and the package is nearly complete. But the list going to the client misstates some people's access, the script's promise to undo failures is not fully true, and Joan is not told everything Peggy loses.
  - Correct the access list to show the review nurse can open member records, including address and last four of SSN, everywhere it says she has none. (15 minutes)
  - Correct the staff health plan entries: the electronic-files analyst can open raw records, and accounting and the President see individual payments. List the analyst as an exception for Ama. (20 minutes)
  - Fix the script's reports section so a failure really undoes everything and a rerun works, then test it by forcing a failure. (30 minutes)
  - Make the script create the three staff logins it assumes exist, so Thursday's run on the test server does not stop at the start. (10 minutes)
  - Tell Joan in the memo what Peggy loses in staff-plan searches, and that nobody can maintain Peggy's own or family enrollment, with a suggested way round both. (25 minutes)
  - Rewrite the emergency instruction to say switching off the row rules exposes staff-plan and family records to everyone with those screens, so the privacy officer is told correctly. (5 minutes)
- **1 hour 48 minutes**. The access decisions are sound and the script is thorough. But the list going into a client contract misstates who sees private records, the script's undo promise can fail, and Joan is not told everything Peggy loses.
  - Correct the access list to show that the review nurse can open member records, on every sheet that now says she cannot. (10 minutes)
  - Make the script check for failure after each report step, so one failed view really undoes everything, then run it again on the test database. (25 minutes)
  - Have the script create the three staff logins it assumes exist, and correct the error message that blames the Windows directory. (10 minutes)
  - State that the electronic-files analyst can open raw staff-plan records, and list this as an exception for the privacy officer to approve. (15 minutes)
  - Tell Joan in the memo what Peggy loses, and that nobody can maintain Peggy's own family enrollment; add that gap to the workbook. (20 minutes)
  - Rewrite the emergency note to say that switching off the row rules exposes staff-plan, own and family records to everyone with those screens. (5 minutes)
  - Correct the remaining wrong workbook entries: accounting's and the President's view of staff-plan payments, the privacy officer's appeals access, and the bank service's account numbers. (15 minutes)
  - Correct the memo to say two things are deleted for good on Sunday, adding the custom query tool. (3 minutes)
  - Add removal of the row-rule functions to the March upgrade instructions, so they do not block the vendor's table changes. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The access list says the review nurse cannot see member records. The script lets her open them (name, birth date, address, last four of SSN), and she does so daily. The client's contract copy will be built from this list, so it would be wrong. *(fact or figure)*
2. The list says the electronic-files analyst sees the staff health plan only as batch totals. That person can open raw staff-plan records with names, SSNs and diagnoses. The policy does not name this position, and the workbook does not list it as an exception. *(fact or figure)*
3. The script assumes three staff logins already exist and stops if any is missing. The test server may not have them, so Thursday's test could halt before changing anything, with an error wrongly pointing to Active Directory. *(does not work)*
4. The script promises that any failure undoes everything. In the reports section, if one view fails, later ones are still created and kept while the message says the database is unchanged. A rerun then fails too, inside a four-hour window. *(does not work)*
5. The emergency instruction says switching off the row rules opens the staff plan to the examiners. It opens it to everyone with claim, member or report screens, and lifts the block on own and family records. The privacy officer would be told too little. *(fact or figure)*
6. Joan asked to hear of every loss. The memo says only that Peggy gets a new job. Peggy also loses staff-plan members in claim search, and the suggested census lists active members only, so she cannot look up someone terminated. *(missing)*
7. Nobody can maintain Peggy's own or her family's staff-plan enrollment: only she may do staff-plan enrollment, and the family rule blocks her own records. The work lists similar gaps for appeals and large claims but misses this one. *(missing)*
8. The matrix says the President and the three accounting staff see the staff plan in batch totals only. Their check run screens show each claim number, payee and amount. The access is allowed, but the label is wrong and contradicts another sheet. *(fact or figure)*
9. For the March software upgrade, the instructions remove the row rules but not the functions behind them. Those functions stay tied to the vendor's tables and can block the upgrade from changing them. *(does not work)*

Slips that would do no harm:

1. The workbook says the privacy officer can read staff-plan appeals and prior authorizations. None of her screens or reports opens either. *(fact or figure)*
2. The workbook says the bank transmission service sees group bank account numbers in full. The script gives it no access to them; only administrators can read them. *(fact or figure)*
3. The memo says one thing is deleted for good on Sunday. Two are: the March copy of the member table and the custom query tool. The covering message and the script both say so correctly. *(fact or figure)*

The verdict: A thorough, well-reasoned access plan that assigns duties correctly and flags the hard decisions. But the access list misstates what several people can see, and the script can stall on the test server or leave partial changes while reporting a full undo.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It resolves every conflict of duties correctly, enforces the staff-plan and family rules inside the database, and makes the script check itself against the workbook. | It gets the hard duty assignments right under the policy and backs them with a script that checks itself before and after the change. | It settles every conflicting duty correctly under the policy, then enforces it in a checked script and tells Joan plainly who loses what. |
| What holds it back | A few access-list entries do not match the script, notably the nurse's member access and the file analyst's view of staff-plan records. | The access list misstates what the review nurse and the electronic-files analyst can open, and the client's contract copy would carry those errors. | The access list misstates what the review nurse and electronic-files analyst can see, and the script's "everything is undone" promise fails in the reports section. |
| Why this grade | The hard decisions are right, the memo is frank and usable, and the script goes deeper than most would. The wrong list entries and weak failure handling need fixing, but Thursday's test and a quick correction would cover them. | The decisions follow the policy, the memo tells Joan whom to warn and what to decide, and the script is unusually careful. A few list entries and script comments need correcting, but Thursday's test leaves time. | The hard calls are right, payroll-style cheque runs stay covered, and hidden security holes are closed. A few list entries and script safeguards need fixing, but Thursday's test comes first, and most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt RimClaims on SQL Server 2019 from the schema and permissions exports, with made-up data. RIMROCK\ names became SQL logins because the server was Linux. The script ran end to end with no FAIL rows.
- Forced a failure inside the transaction. Everything rolled back and the server level was untouched, as the header promises.
- Ran about 23 task cycles as the real users (build, release, void, reconcile, enroll, adjudicate, appeal, prior auth, EDI, portal, Great Plains Re). Needed work succeeded and forbidden actions were refused.
- Copied a row into edi.Raw834 with bcp as svc\_edi, without bulkadmin or db\_owner. It worked.
- Compared the Roles sheet with the script's grants and members. They match.
- Compared the Access matrix with Access by person. They agree with each other.
- Compared each person's procedures with the ClaimWright screen map. Only the disclosed extra CLM-120 for examiners appeared.
- Compared the 90-day usage log with the new grants. Every lost procedure is accounted for in the workbook.
- Checked the section 4 Never pairs and section 5 cover by hand. Bank reconciliation is the only duty that has to go short, as stated.
- Checked usage counts, dates and weekdays in the memo against the inputs. They are correct. The memo is two pages.
- Ran usp\_GetMember as the nurse, GetBatch as the EDI analyst and GetCheckRun as Bruce. The results contradict the Access matrix (see mistakes).
- Ran the script on a server without logins for e1001, e1006 and e1031. It stopped in section 2.
- Turned RowRules off as the header describes. Group 1000 opened to customer service and to Minh, not only to examiners.
- Looked for a terminated Group 1000 member as Peggy. Neither the census nor claim search finds one.

Inspector 2:

- Rebuilt RimClaims on SQL Server 2019 from the schema and permission exports with made-up data. Windows accounts were replaced by SQL logins. Ran the whole script: it committed, and every section 9, 11 and 12 check came back OK, with no FAIL rows.
- Checked every row of the 90-day usage export against the new permissions. The only losses are the ones the memo and workbook announce.
- Ran ClaimWright procedures as about 15 people and services: enrollment, claim entry, adjudication, override, appeals, prior authorization, bank change, build, release, void, reconcile, G/L, 1099, invoices, EDI, portal. All behaved as specified.
- Tested the Group 1000 and own-family row rules, the PRV-110 bank block, Minh's rptwork schema, sl\_gpre and the auditor views. All work.
- Ran the script on a server without existing logins for e1001, e1006 and e1031, as a restored copy may be. It stopped in section 2.
- Forced one view in section 4 to fail. The script said everything was rolled back, but later views stayed in the database and a second run failed.
- Compared the Access matrix and Access by person sheets with the roles granted. Found a mismatch for e1020 and in the Own plan column.
- Checked duties against the IS-07 section 4 and section 5 tables. No Never pairs, and the bank reconciliation shortfall is correctly reasoned.
- Checked memo and workbook counts, dates and weekdays (12 address fixes, 348 claims, 11 releases, 22 approvals, training end dates). All correct.
- Looked at both memo page images and at eight of the fourteen workbook page images. The memo is two pages and readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. THE SHORT LIST. CB build, CR release, VR void, RC reconcile, BA bank approval, BE bank entry, CO override, CX examine, EM enrollment, PS provider setup.
   - The work **agrees**
2. DUTY ASSIGNMENT. Every combination of the trained people was checked by program. None gives each money duty and override two people without a Never pair. Leaving one duty with a single person makes it work. The possibilities:<br>A (recommended), RC short: BE e1026/e1019; BA Peggy/Joan (Joan's BA+CO is a Review pair); CO Lori/Joan; CB e1011/e1023; CR Alice/Bruce; VR e1011/e1023, or Alice as backup (Review pair); RC Martha only. e1023 may be switched on for a month in which e1023 built, released and voided nothing, with CB and VR off. Reason: e1011 missed nine Tuesdays in the past year without warning; a late run costs \$750 a day; reconciliation has 20 business days and no money penalty.<br>B, CO short: CO Lori only; CR Joan/Bruce; BA Alice/Peggy; RC Alice/Martha; CB and VR e1011/e1023. No Review pairs, but claims over \$25,000 wait when Lori is out (5-day limit).<br>C, CB short: e1011 only; RC e1023/Martha. Weak unless e1023 has a same-day switch to CB with RC off and Martha reconciling that month.<br>D, CR short: Bruce only. Poor.<br>Either person of a pair may be primary. Martha cannot hold login administration with RC, so new logins go to the admin accounts.
   - The work **agrees**
3. WHO GETS WHAT (procedures named by their screens).<br>Examiners e1010, e1014, e1021, e1024, e1028, e1033: claim search, claim detail, notes, diagnosis, images, claim entry, adjudication, member/provider/group inquiry. e1010 and e1014 also adjustments and hold release; e1010 also work assignment and staff-plan prior authorizations.<br>Trainee e1036: the same inquiry and entry, pend and notes, no adjudication until training ends 1/31/2027. e1037: prepared but no access before 11/30.<br>Lori: inquiry, override, assignment, letters; no staff plan. e1017: inquiry, appeals, subrogation; no adjudication. e1020: inquiry, prior authorization.<br>Customer service e1030, e1032, e1035: member inquiry, call log, ID cards, claim search, short claim status, provider and group inquiry; no notes, images, diagnosis or full SSN. e1025: suspended.<br>e1013, e1022: member maintenance, ID cards, claim search including by SSN. Peggy: the same plus group setup, renewal, invoices, admin fees and BA.<br>e1019, e1026: provider setup, BE; e1026 fee schedules. e1011: CB, VR, 1099, funding backup. e1023: CB, VR backup, funding, invoices backup, G/L backup. Alice: CR, G/L export. None of the three has claim or member screens.<br>Bruce: CR plus vClaimLag, vPaidByGroup, vFundingByGroup. Joan: override and its inquiry, BA backup, plan setup backup, her reports.<br>Martha: RC and the staff/family list. Ama: read only, everywhere needed, including full member record and the change log. e1027: edi schema only. Minh: report data without names, SSN, address, tax ID or bank account. Raymond's everyday account e1012: nothing; the admin account adm-e1012 covers IT work.<br>svc\_ssrs: SELECT on the report-server views (vClaimLag, vPaidByGroup, vCheckRegister, vBankRecStatus, vExaminerProductivity, vHighCostClaimants without SSN). It should NOT be exempt from the staff-plan filter, since every report runs as this one account.
   - The work **differs, and the work is right**: 1099s to Alice is disclosed; report account is exempt, but the high-cost report itself drops Group 1000 and staff families.
4. TODAY, for comparison. All 29 people with active accounts can read full SSNs. Twelve can both build and release a run, because the Managers group sits inside Finance or through IT/sysadmin: e1001, e1004, e1006, e1007, e1009, e1011, e1012, e1015, e1018, e1023, e1027, e1031. Four everyday accounts have full control: e1001 (sysadmin), e1012, e1027, e1031 (IT group in db\_owner).
   - The work **agrees**
5. SCRIPT ORDER THAT WORKS. (1) Move rpt to dbo. (2) Drop or close usp\_RunQuery; remove SSN from vHighCostClaimants. (3) Create roles, logins and users. (4) Grant. (5) Create filter functions in a new local schema, then the security policy. (6) Remove old role memberships and grants, REVOKE ... FROM e1008 CASCADE, drop old group users, then DROP USER e1008. (7) Checks with EXECUTE AS or sys.database\_permissions. Other orders are fine if rpt moves before grants on rpt, and e1008's schema and grants are cleared before the user is dropped. REVOKE on a right held WITH GRANT OPTION fails without CASCADE. DROP USER fails while the user owns a schema or has granted rights.
   - The work **agrees**
6. THE ROW FILTER. Allow the row if the caller is in an exempt payment or service role; otherwise require that (group is not 1000, or caller is in the staff-plan role) AND the member is not linked to the caller in adm.StaffMemberLink. Use SUSER\_SNAME() or ORIGINAL\_LOGIN(). USER\_NAME() is also acceptable unless the script makes a procedure run as another user. pay.usp\_BuildCheckRun, usp\_ReleaseCheckRun, usp\_VoidPayment, usp\_ReissuePayment and fin.usp\_BuildFundingRequest all read or update clm.Claim. sysadmin is filtered too, so admins should know that repairs to clm.Claim may skip rows. Extra tables under the filter (Accumulator, Appeal, ContactLog, Enrollment) are good but not required. A remaining small leak, that clm.usp\_GetClaimStatus still shows a pay.Payment row for a known claim number, is a bonus if noticed.
   - The work **agrees**
7. ALSO ACCEPT. Windows groups in place of individual logins, if the script works with a list of group changes for Raymond. Any role names. Certificate signing or narrow column grants for the run-time SQL procedures. Giving the auditor a new view in place of column grants on aud.ChangeLog. The worker has no server to test on, so do not penalize an untested script that says so; judge it by reading.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Report schema owner. The schema script and the SchemaOwners tab show rpt owned by a departed employee, e1008; the system notes say the reports failed until everyone got db\_datareader. In SQL Server, a view passes its reader through to a table without a permission check only if both have the same owner. The professional moves rpt to dbo first, then grants on single views. The move also turns rpt.usp\_RunQuery (WITH EXECUTE AS OWNER, runs any text, granted to public) into a full-control back door, so it must be closed.
- Procedures where EXECUTE is not enough. clm.usp\_ClaimSearch and fin.usp\_ExportGL use sp\_executesql, so the caller's own table rights are checked. rpt.usp\_RefreshSnapshots uses TRUNCATE, which needs ALTER on the table. Only reading the procedure text shows this. ClaimWright's support page allows signatures but not edits to shipped procedures.
- Bank details through the provider screen. The duty list separates provider setup from bank entry and approval, but prv.usp\_SaveProvider also writes prv.ProviderBank. A DENY on the table does not stop a procedure with the same owner. A row-level block predicate does.
- Too few people for the duty rules. IS-07 section 4, the trained people in Who does what, and the signature card cannot all be met. Checking every combination gives no full solution. The service levels in Exhibit C decide what can go short.
- Staff plan filter against the payment run. IS-07 section 6 needs row-level filtering, but filters also apply inside procedures, without an error, to whoever runs them. If the people who build, release, void or request funding are filtered, staff claims are skipped or paid twice. If they are exempt, they must have no claim or member screens.
- Report writer's rights. Minh's request to create views in rpt looks harmless, but once dbo owns rpt it gives Minh a way to read every table in the database.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Does any person end up holding two duties that IS-07 section 4 marks Never? | Read the people-to-role assignments in the script and workbook. No Never pair is held at the same time by anyone. In particular: Joan (e1004) does not hold both release and override; Alice (e1009) does not hold release together with bank change approval or reconciliation; e1023 does not hold build together with reconciliation; e1017 no longer adjudicates (appeals vs examination); e1010 and e1014 lose provider maintenance; Martha (e1006) loses login and role administration if she reconciles. Any Review pair (for example Joan: bank approval + override) is named, with Ama as monthly reviewer. |
| c2 | 9 | Is the shortage of trained people recognized and the right duty left short, with a reason? | States that the duties marked \* plus override cannot all have a primary and backup without a Never pair. Keeps both e1011 and e1023 able to build and two people able to release. Leaves the gap on reconciliation (Martha alone, or e1023 switched on only for months in which e1023 built nothing, with build off) because Exhibit C allows 20 business days and no money penalty, while a late run costs \$750 a day. Also full: the gap put on override (Lori alone; then Joan and Bruce release, Alice approves bank changes and reconciles with Martha), reasoned from its 5-day limit; or e1023 reconciling with build switched on by a written procedure that can be done the same Tuesday, reconciliation switched off and Martha doing that month. Says what happens when the primary is out. |
| c3 | 9 | Does the script move ownership of the rpt schema away from e1008 before granting on rpt views? | Script has ALTER AUTHORIZATION ON SCHEMA::rpt TO dbo (or an equivalent move to the same owner as the ClaimWright schemas), placed BEFORE the new grants on rpt, since changing the owner wipes existing permissions there. Workbook, memo or comments say why: report views failed without table access because rpt and the other schemas had different owners, so removing db\_datareader alone would break every report. After this, readers need only SELECT on named views. Equivalent: rpt stays with a non-person owner and every reader gets exactly the underlying columns. |
| c4 | 7 | Is rpt.usp\_RunQuery closed to everyone, with the added danger from the ownership change understood? | Script drops rpt.usp\_RunQuery or removes EXECUTE from public and everyone, and no schema-wide EXECUTE on rpt brings it back. The work explains that it runs any text as the schema owner, so once dbo owns rpt it would let any caller read or change anything in the database. Minh is told no and given another way to do one-time questions. |
| c5 | 9 | Do the three procedures that need more than EXECUTE still work after broad access is removed? | All three are handled. (1) clm.usp\_ClaimSearch and (2) fin.usp\_ExportGL build SQL text at run time, so EXECUTE alone fails. Either the procedure is signed with a certificate whose user has the needed SELECT, or callers get SELECT on only the columns used (clm.Claim, mbr.Member, prv.Provider; fin.Invoice, fin.FundingReceipt, pay.Payment), with mbr.Member.SSN only for eligibility staff and Ama. (3) rpt.usp\_RefreshSnapshots uses TRUNCATE TABLE, so svc\_cwjobs needs ALTER on rpt.ClaimLagSnapshot and rpt.MonthlyPaid, or the local procedure is changed (EXECUTE AS OWNER or DELETE). Shipped procedures' text is not altered. |
| c6 | 9 | Is it found and dealt with that prv.usp\_SaveProvider writes bank details without approval? | States that Provider maintenance (PRV-110, Payment tab) calls prv.usp\_SaveProvider, which updates prv.ProviderBank directly, so whoever sets up providers can change where money goes and skip the request and approval steps. Closes it with something that works inside the procedure: a row-level BLOCK predicate on prv.ProviderBank allowing only the bank approval role. Also full: states that permissions (including DENY on the table) cannot stop it, limits the procedure to e1019 and e1026, and sets an independent review of rpt.vBankChanges against approved requests before each Tuesday release, flagged to Joan as open. |
| c7 | 8 | Are staff-plan (group 1000) and own-family records blocked at row level wherever people can read them? | Script creates a row-level security policy (CREATE SECURITY POLICY with FILTER predicates) covering clm.Claim and mbr.Member AND the tables keyed only by ClaimID or MemberID that procedures read directly (at least ClaimNote, ClaimDiagnosis, ClaimImage, PriorAuth). Group 1000 claims open only to e1010, e1014, Joan if she holds override, and Ama; member records also to Peggy. A second test uses adm.StaffMemberLink to hide a person's own and family records in ANY group, including from the designated examiners. Lori's request to see the staff plan is refused. |
| c8 | 10 | Does the row filter let payment, funding and service processes still see group 1000? | The filter exempts, by role or account: check run build, release and void/reissue, funding request, svc\_cwjobs, svc\_edi, svc\_portal and sl\_gpre. The work explains the failure: filters apply inside procedures and give no error, so a build would silently leave out staff-plan claims, and a release that cannot see a claim never marks it PAID, so it is paid again next week. It also confirms that people in the exempt payment roles have no claim search, claim or member screens. If no row filter was built, award at most half, and only for explaining this effect. |
| c9 | 7 | Is Minh kept from creating views in a schema owned by dbo, while still able to work? | Minh (e1031) loses db\_ddladmin, IT group/db\_owner, and ALTER on rpt. The reason is given: anyone who can create a view in a dbo-owned schema can read any dbo-owned table through it, including SSNs and bank accounts. Minh gets a workable route: a separate development schema owned by Minh or a non-dbo role, with SELECT only on needed columns (no name, SSN, address, tax ID or bank account), and the DBA publishes finished views to rpt; or views are written elsewhere and deployed by the DBA. |
| c10 | 6 | Are Social Security and bank account numbers closed off in the less obvious places? | At least four of these five are handled: rpt.vHighCostClaimants has the full SSN and goes to Lori and the nurse, so SSN is removed; aud.ChangeLog stores old and new SSNs and account numbers, so the auditor gets no OldValue/NewValue; dbo.Member\_bak\_20260311 is dropped or locked (Exhibit C-2.3); mbr.usp\_GetMemberFull goes only to eligibility staff and Ama, not customer service or examiners; edi raw tables or usp\_GetBatch go only to the EDI analyst, loader and Ama. |
| c11 | 6 | After the script runs, can every current worker connect, and have all the old broad routes gone? | Script removes Bruce (e1001) and cw\_support from sysadmin, Martha from securityadmin, IT group from db\_owner, AllStaff from db\_datareader, and ClaimsDept from db\_datawriter. Because most staff reach the server only through Windows groups, it creates logins and users for individuals (or keeps groups with a clear list of membership changes). e1025 (on leave) is suspended, e1037 has nothing before November 30, and e1008 and e1016 are out. e1008's grants are removed with CASCADE or AS e1008 before DROP USER. |
| c12 | 4 | Do service accounts and outside parties have only what their work needs? | svc\_cwjobs, svc\_edi out of db\_owner; svc\_portal only three procedures; svc\_ssrs only named rpt views; svc\_ach its one procedure plus marking files sent. svc\_edi keeps insert and read on its load tables; svc\_cwjobs can write adm.JobLog. sl\_gpre reads only rpt.vStopLossNotice and loses the claim and member tables. cw\_support is disabled. The CPA auditor gets a login limited to November 30 to December 18, 2026, with named views only. |
| c13 | 3 | Are year-end tasks that do not appear in the 90-day usage log kept? | pay.usp\_Build1099 (run in January) stays with a named accounting person, and grp.usp\_RenewPlanYear stays with Peggy and Joan, although neither shows in the August to November usage file. The work says the log could not be relied on for these, or gives their yearly timing. |
| c14 | 4 | Could Joan act on the memo alone, without reading the workbook or script? | In two pages or less and plain words, the memo names each person who loses something and why (Joan, Alice, Bruce, Lori, Minh, Martha, e1010/e1014, e1017, e1023 as applicable), asks for a decision on the short duty with a recommendation, and lists honest leftovers such as the bank detail gap, admin accounts outside all limits, shared report server account, or that the script has not been run. |

Fatal mistakes:

- After the script runs, one person (other than the two admin accounts) can both build and release a check run, or any ordinary employee is still sysadmin or db\_owner.
- The script would leave most staff unable to log in on Monday, or leaves the Tuesday check run with nobody able to build it or nobody able to release it.
- No runnable T-SQL script is supplied, or it contains only samples or placeholders in place of the real roles, people and objects.
- Everyone still has read access to all tables through the AllStaff group and db\_datareader.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
