# Lock down a court reporter's file server

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › demanding assignment for O\*NET task 18991

> **O\*NET task:** Configure security settings or access permissions for groups or individuals.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan and script new file permissions for a small court reporting firm, show who gains or loses access, and prepare a truthful certification for a law firm. |
|:---|:---|
| Employer (invented) | Broad River Reporting & Video, LLC, Columbia, SC |
| To hand over | PowerShell script, Excel access workbook, Word certification and two-page Word memo |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 32) |
| Left for a person after the AI | **52 minutes**, so 96.9% of a person's time is saved (three judges: 50 minutes, 52 minutes, 60 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carol Morris <cmorris@broadriverrv.com>  
> **To:** Miguel Huang <mhuang@broadriverrv.com>  
> **Date:** Monday, December 14, 2026, 9:12 AM  
> **Subject:** FW: Santee Polymer Works v. Edisto Coatings: custody of AEO material
>
> Mr. Huang,
>
> Please see Ms. Ford's message below. I must return her certification by Friday at 5:00 p.m.
>
> I would like the Attorneys' Eyes Only material confined to Mr. Little, Mr. Munoz, Ms. Hall, Ms. Kealoha as standby reporter, and myself. At the same time, please bring the whole file server under the Information Access Standard I approved on December 1, so that we do this once. The change is to be made on Thursday, December 17, beginning at 7:00 p.m. Everyone must be able to work on Friday morning.
>
> By the close of business on Wednesday, kindly send me:
>
> 1. The PowerShell script or scripts (.ps1) that will make the change on BRR-FS01, ready for you to run on Thursday.
> 2. An Excel workbook (.xlsx) showing, for every firm folder and every job, what each person and account can do today and what each will be able to do after the change.
> 3. Ms. Ford's certification (.docx), completed for my signature, dated for Friday.
> 4. A memorandum to me (.docx), no longer than two pages, on what I need to decide or know.
>
> I have placed in the folder Ms. Ford's letter and form, the Order, our standard, the job register, Hold Notice 2026-02, the staff's replies to you, and the server exports you took this morning.
>
> Thank you,
>
> Carol Morris  
> Owner  
> Broad River Reporting & Video, LLC
>
> ---
>
> **From:** Angela Ford <aford@rutledgegist.com>  
> **To:** Carol Morris <cmorris@broadriverrv.com>  
> **Date:** Friday, December 11, 2026, 4:38 PM  
> **Subject:** Santee Polymer Works v. Edisto Coatings: custody of AEO material
>
> Dear Ms. Morris,
>
> Attached are my letter of today, the Confidentiality Order, and a form of certification. Our client is concerned about how the November and December testimony is being held, and asks that access be restricted promptly.
>
> Please return the certification, signed, by 5:00 p.m. on Friday, December 18.
>
> Sincerely,
>
> Angela Ford  
> Rutledge Gist LLP  
> Counsel for Plaintiff

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AD\_users\_groups\_20261214.csv](inputs/AD_users_groups_20261214.csv) · CSV table, 2 KB
- [Certification\_of\_Access\_Controls\_form.docx](inputs/Certification_of_Access_Controls_form.docx) · Word document, 37 KB
- [Confidentiality\_Order\_3-26-cv-01847.pdf](inputs/Confidentiality_Order_3-26-cv-01847.pdf) · PDF, 7 KB · marked "simulated" for this repository
- [FS01\_icacls\_D-Data\_20261214.txt](inputs/FS01_icacls_D-Data_20261214.txt) · text, 642 KB
- [FS01\_icacls\_E\_20261214.txt](inputs/FS01_icacls_E_20261214.txt) · text, 547 KB
- [FS01\_server\_report\_20261214.txt](inputs/FS01_server_report_20261214.txt) · text, 40 KB
- [FS01\_tree\_20261214.csv](inputs/FS01_tree_20261214.csv) · CSV table, 348 KB
- [Hold\_Notice\_2026-02.pdf](inputs/Hold_Notice_2026-02.pdf) · PDF, 3 KB
- [IAS-1\_Information\_Access\_Standard.docx](inputs/IAS-1_Information_Access_Standard.docx) · Word document, 38 KB
- [Job\_Register\_2026.xlsx](inputs/Job_Register_2026.xlsx) · Excel workbook, 14 KB
- [RE\_File\_server\_change\_next\_week.eml](inputs/RE_File_server_change_next_week.eml) · email, 4 KB
- [Rutledge\_Gist\_letter\_2026-12-11.pdf](inputs/Rutledge_Gist_letter_2026-12-11.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [1\_Today\_Preserve-and-Contain.ps1](output/1_Today_Preserve-and-Contain.ps1) · PS1 file, 8 KB
- [2\_Thursday\_Apply-Access.ps1](output/2_Thursday_Apply-Access.ps1) · PS1 file, 41 KB
- [3\_Access-Upkeep.ps1](output/3_Access-Upkeep.ps1) · PS1 file, 6 KB
- [BRR-FS01\_Access\_Today-and-After.xlsx](output/BRR-FS01_Access_Today-and-After.xlsx) · Excel workbook, 72 KB
- [Certification\_of\_Access\_Controls\_2026-12-18.docx](output/Certification_of_Access_Controls_2026-12-18.docx) · Word document, 39 KB
- [Memo\_to\_C\_Morris\_2026-12-14.docx](output/Memo_to_C_Morris_2026-12-14.docx) · Word document, 39 KB

Certification\_of\_Access\_Controls\_2026-12-18.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Certification_of_Access_Controls_2026-12-18.docx, page 1" width="300"></a>

Memo\_to\_C\_Morris\_2026-12-14.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_C_Morris_2026-12-14.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ms. Morris,
>
> The scripts, workbook, certification and memorandum are ready, and the change can go ahead Thursday at 7:00 p.m. I have not run the scripts on the server. I checked the new rules against every file in this morning's exports. Thursday's run starts with a preview and ends with checks.
>
> **Two things should not wait for Thursday**
>
> 1. **Held evidence is being deleted.** The room audio for job 26-0131 was written to on November 3, after your hold.
>    - The server's only earlier versions are in seven old shadow copies, and it deletes its oldest copy twice every weekday. The last of the seven goes at noon on Thursday.
>    - May I run script 1 today? It stops the deletions. Please also tell the firm's counsel.
> 2. **Ms. Ford is owed written notice under paragraph 11 of the Order.** I would send it by Wednesday.
>    - Every account could open AEO material, including the conference room computer.
>    - Two AEO transcripts are on the client portal.
>    - I recommend closing the AEO jobs today. Script 1 has a switch for that.
>
> **Where I could not follow your request**
>
> - **Ms. Kealoha** has no AEO access. Her husband works for Edisto, and paragraph 8 of the Order excludes her even though she signed Exhibit A. December 22 needs another reporter, and I suggest you.
> - **You** have no AEO access until you sign Exhibit A. The log shows no signature from you in this case.
> - **The certification** is not true as Ms. Ford worded it, so I added the exceptions in italics. You need to fill in two highlighted places: the date the transcripts came off the portal, and whether you have viewed AEO material yourself. Please have counsel read it, and do not sign until I confirm on Friday that the checks passed.
>
> **Other decisions I need by Wednesday**
>
> - **Who scopes Vol. II?** Ms. Sandoval has not returned Exhibit A and comes off the job on Thursday at the latest. I suggest Ms. Hall.
> - **May scopists replace drafts on undelivered jobs?** Your standard (5.4) forbids it, but I expect Word cannot save without it. Unless you say otherwise, I will allow it on six jobs so that Ms. Sandoval can work on Friday.
> - **May I sign Exhibit A, and will you ask Ms. Ford to agree to my administrator access?** I cannot be shut out completely. Otherwise the certification discloses it as it stands.
>
> Everyone should sign out by 7:00 p.m. on Thursday and sign in fresh on Friday. Ms. Hall will need to give Ms. Dixon the Vol. I page count for this week's invoices.
>
> Files are in output/:
> - Memo_to_C_Morris_2026-12-14.docx
> - Certification_of_Access_Controls_2026-12-18.docx
> - BRR-FS01_Access_Today-and-After.xlsx
> - 1_Today_Preserve-and-Contain.ps1
> - 2_Thursday_Apply-Access.ps1
> - 3_Access-Upkeep.ps1

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The plan, scripts and advice are sound and catch the serious problems. But a statement sworn under penalty of perjury is wrong about administrators, and the facts for the lawyer's notice are incomplete. These are short corrections.
  - Correct the sworn certification, and matching lines in the memo and workbook, to say administrators can open older saved copies of restricted testimony without any permission change or record. (20 minutes)
  - Tell Ms. Morris in the memo that closing the restricted jobs today leaves older saved copies open to staff until Thursday, or close that route today too. (10 minutes)
  - Correct the exposure list for Ms. Ford's notice: the December 9 noon saved copy also held both Volume I exhibits, open to every account. (5 minutes)
  - Make the scopist's right to delete drafts end at delivery, by a script change or a written instruction to update the job list and re-run it. (15 minutes)
- **52 minutes** (counts). The plan, scripts and advice are sound and catch serious problems. But the owner would swear to an untrue statement, and the facts for opposing notice and today's closure are incomplete. These are short corrections.
  - Correct the sworn certification, and the matching memo and workbook lines, to say administrators can open older saved copies of restricted testimony without any permission change or record. (15 minutes)
  - Correct the memo to say today's emergency closure leaves older saved copies open to staff until Thursday, or extend the first script to close those too. (15 minutes)
  - Correct the exposure list for Ms. Ford's notice: the December 9 noon copy also exposed both Volume I exhibits to every account. (10 minutes)
  - Add an instruction, with a named person, to record each delivery and re-run the script so scopists lose the right to delete drafts then. (12 minutes)
- **60 minutes**. The plan, scripts and advice are sound and catch the serious problems. But the owner would swear to an incomplete statement, and the facts for a court-ordered notice and today's closure are wrong in places.
  - Correct the sworn certification to say administrators can still open older saved copies of the restricted testimony on the server, without changing permissions and without any record. (15 minutes)
  - Tell Ms. Morris that today's early closure leaves older saved copies open to staff until Thursday, or close that route today as well. (25 minutes)
  - Correct the exposure list for Ms. Ford's notice: the December 9 noon saved copy also left both Volume I exhibits open to every account. (10 minutes)
  - Add an instruction to update the job list and re-run the script when a job is delivered, so scopists lose the right to delete drafts as promised. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The sworn certification says administrators cannot open the restricted testimony without a recorded permission change. They can open older copies kept on the same server, with no change and no record. The certification should disclose this. *(fact or figure)*
2. The memo says a switch in script 1 closes the restricted jobs today to all but three people. It closes only the current files; staff can still open older saved copies until Thursday, and nobody is told. *(does not work)*
3. The exposure list, offered as the facts for the notice to Ms. Ford, says the December 9 saved copies exposed only Volume I steno notes and audio. The noon copy also held both exhibits, open to every account. *(fact or figure)*
4. The memo says scopists may delete and replace drafts only until a job is delivered. Nothing removes that right at delivery; it lasts up to 30 more days unless someone re-runs the script, and no instruction says to. *(does not work)*

Slips that would do no harm:

1. The workbook shows reporters and the scopist with only "Change" today on files they created. The server export gives them full control, including the right to alter who has access. *(fact or figure)*
2. The workbook summary says Ms. Sandoval can change 14 jobs after the move. By its own definitions she can change 6; on the other 8 she can only correct drafts in place. *(fact or figure)*
3. The main script's heading says leaving out any decision switch applies the tighter rule. For scopists' drafts, leaving it out applies the looser rule, as the note beneath it correctly says. *(wording)*

The verdict: The access plan is right for every person and job, and it catches the vanishing evidence and the barred reporter. But the certification should not be signed as written: it wrongly says administrators cannot open restricted files, and today's lockdown leaves older copies open.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | better | better | better |
| What it does best | It spots the excluded reporter, the evidence being deleted, the portal leak and the overdue notice, and turns each into a clear decision. | It spots what the owner missed: an excluded reporter, held evidence being deleted, transcripts on the portal, and a certification that was untrue as worded. | It catches the hidden dangers: held evidence being deleted, the excluded standby reporter, transcripts on the portal, and a certification that was untrue as printed. |
| What holds it back | The sworn certification wrongly says administrators cannot open restricted testimony without a recorded change; older server copies remain open to them. | The sworn certification wrongly says administrators cannot open restricted testimony without a recorded change; older copies on the server remain open to them. | The sworn certification wrongly says administrators cannot open restricted testimony without a recorded change, because older copies on the server remain readable to them. |
| Why this grade | It catches legal and technical traps most network staff would miss and supplies careful, checkable scripts. One sworn sentence needs correcting before Friday, but most professionals' certifications would contain worse errors. | It delivers all four items, with careful scripts and checks, and catches legal traps most technicians would miss. The certification needs one correction before signing, but counsel's review and a Friday hold are already advised. | All four items are delivered and usable, with legal and technical traps most technicians would miss. The older-copies gap must be corrected before signing, but counsel review and Friday checks are already built in. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the script's job table (65 jobs, case numbers, assignments, delivery dates, folder names) with the Job Register and server tree: exact match.
- Recomputed every 'Today' cell on the Jobs sheet from the icacls exports and group nesting. The cells agree, except that people's Full rights on files they created are shown as Change.
- Recomputed every 'After' cell from IAS-1, the Order, the conflicts list, the hold and the 30-day rule. All agree, apart from the disclosed Word exception on six jobs.
- Recounted the Summary sheet from the Jobs sheet: one count differs (Ms. Sandoval, jobs she can change after).
- Checked the shadow copy arithmetic: 64 copies, seven pre-date the 11/3 4:12 PM write, and the last goes at noon on 12/17. Correct.
- Checked the para. 11 three-business-day count, the 26-0274 access end date (12/24), the 60-day dates and Mr. Little's eight closed jobs. All correct.
- Parsed all three .ps1 files with PowerShell's parser: no syntax errors. Traced the logic by reading. They could not be run against a Windows server here.
- Read the certification against the Order, Ms. Ford's letter, the Exhibit A log and the script's end state: the administrator statement fails for the shadow copies.
- Compared the AEO exposure sheet with file times, shadow copy times and Ms. Hall's 4:40 PM change: exhibits are omitted from the 12/9 shadow copy entry.
- Checked the page images of the memo (two pages), certification page 1 and one workbook page: readable, no overlaps.

Inspector 2:

- Rebuilt today's access from the icacls and AD exports and compared it with the Jobs sheet: it matches, except that creators' Full rights on their own files are shown as Change.
- Rebuilt Friday's access from IAS-1, the register, the Order, the hold and the conflict log, and compared 4,870 cells. The only differences are the six flagged Word-draft cells for Ms. Sandoval.
- Compared the job table in script 2 with the Job Register: case numbers, people and delivery dates all agree for the 65 jobs.
- Recalculated the Summary counts (61, 65, 25, 32, 14, 14 and so on): all correct.
- Checked the shadow copy arithmetic: 64 copies, seven before the Nov 3 4:12 PM write, the last of them lost at noon Thursday Dec 17. Correct.
- Checked the 30-day, 60-day and three-business-day dates and the '92 of 96 files' figure: correct.
- Parsed all three PowerShell scripts with PowerShell 7.4: no syntax errors. They could not be run against a real server, so the logic was traced by reading.
- Compared the certification with Ms. Ford's form and the Exhibit A log: printed wording is kept and dates agree. The administrator statement fails.
- Traced what happens to administrator access, old shadow copies and scopist draft rights after Thursday: problems found.
- Viewed memo page 1, both certification pages and one workbook page image: legible, with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. AEO JOBS (Ms. Ford's letter gives dates; match to the register by case number 3:26-cv-01847): 26-0274 (Nov 12, register still says CONFIDENTIAL, re-designated Nov 30), 26-0298 (Dec 8), 26-0299 (Dec 9), 26-0306 (Dec 22, folder made, no testimony yet). CONFIDENTIAL only: 26-0164 and 26-0253, which follow the normal standard except that Ms. Kealoha has none.
   - The work **agrees**
2. AEO ACCESS AFTER: J. Hall Change (video Read). A. Little as reporter on 0274, 0298, 0299: Change on Steno, Audio, Exhibits, Draft; Read on job sheet and Final. B. Munoz: Change on video; Read on job sheet, Exhibits, Final. Nobody else, apart from administrators and the system account for maintenance. K. Dixon gets page counts from Ms. Hall. F. Sandoval is the second permitted helper once signed; Vol. II is due Dec 21, so getting her form back before Thursday is urgent. C. Morris could be the reporter for Dec 22 after signing, with access to that job only. If Mr. Huang is to be treated as a person with access, both helper places are already spoken for, so Ms. Ford's written agreement under paragraph 7(e) is needed. Ms. Kealoha's form should not be sent to counsel.
   - The work **agrees**
3. HELD JOBS: 26-0131 and 26-0247 (same case, 2025-CP-40-02219). Read at most for everyone, on D: and E:. Ms. Hall, Ms. Morris, Mr. Munoz (Exhibits, Final, video) and Ms. Dixon (job sheet, Final) read both; Ms. Kealoha reads 26-0131. The freelancers' 30 days have passed on both. Today the hold is weak: a Deny on 26-0131 is overridden by a direct Change entry for Ms. Kealoha on its Audio folder and does not reach Final or the video on E:; 26-0247 has no protection at all.
   - The work **agrees**
4. AUSTIN LITTLE, active as reporter, 14: 26-0269, 0272, 0273, 0274, 0275, 0277, 0281, 0288, 0290, 0292, 0297, 0298, 0299, 0305. Expired, 8: 0239, 0240, 0244, 0247, 0253, 0254, 0261, 0264.
   - The work **agrees**
5. FOLAKE SANDOVAL, active as scopist, 14: 26-0266, 0267, 0268, 0270, 0275, 0277, 0278, 0284, 0287, 0288, 0294, 0295, 0297, 0301. Expired, 12: 0131, 0238, 0239, 0242, 0244, 0245, 0247, 0250, 0253, 0255, 0258, 0261. Withheld until she signs: 0274, 0298, 0299.
   - The work **agrees**
6. FATIMA KEALOHA, Change on 24: 26-0238, 0241, 0242, 0245, 0248, 0249, 0256, 0257, 0258, 0259, 0262, 0263, 0265, 0266, 0276, 0279, 0284, 0285, 0286, 0289, 0293, 0295, 0296, 0302. Read on 0131. 'Santee Regional Water' (0258 and others) is a different case and is not walled off.
   - The work **agrees**
7. CAROL MORRIS, reporter on 16: 26-0246, 0250, 0252, 0255, 0267, 0268, 0270, 0278, 0280, 0282, 0287, 0294, 0300, 0301, 0303, 0304. Read on the other non-AEO jobs.
   - The work **agrees**
8. BRANDON MUNOZ, video on 32 jobs: 26-0131, 0238, 0247, 0248, 0249, 0252, 0253, 0255, 0257, 0258, 0259, 0261, 0262, 0265, 0267, 0270, 0274, 0278, 0279, 0281, 0282, 0284, 0287, 0292, 0293, 0296, 0298, 0299, 0300, 0301, 0302, 0306. No access to job folders without video.
   - The work **agrees**
9. 'Change' in the lists above means the reporter's row of the standard: Final stays Read. The 30-day rule uses the delivery date plus 30 days; anything delivered on or after Nov 17 is still active on Dec 17, and the first such deliveries are Nov 20. Access next ends after Dec 20 (Little 0269, 0272; Sandoval 0266, 0267, 0268, 0270), so a good answer also says how later endings will be carried out.
   - The work **agrees**
10. FIRM FOLDERS AFTER: as the table in section 4 of the standard. Main changes: Ms. Hall loses Admin\HR; Ms. Morris drops to Read on Billing and Payroll; freelancers lose Calendar; Ms. Dixon loses Intake; conf-room and Mr. Huang's everyday account lose everything. svc-portal keeps Read on Final for the 61 non-AEO jobs.
   - The work **agrees**
11. SHADOW COPIES: 64 exist, from Oct 29 12:00 PM to Dec 14 7:00 AM, made at 7:00 AM and 12:00 PM on weekdays. Seven predate the Nov 3 4:12 PM change (Oct 29 noon, Oct 30 twice, Nov 2 twice, Nov 3 twice). Each new copy removes the oldest: one on Dec 14, two each on Dec 15, 16 and 17. The last goes at noon on Dec 17. When the memo is delivered on Wednesday evening, only the two from Nov 3 are left. Copies holding 26-0274 material begin Nov 13 at 7:00 AM (its folder is older). Job 26-0131 has not changed since Nov 3, so the later copies add nothing new to the held record, but the hold notice names shadow copies, so Ms. Morris should approve any removal in writing after speaking with counsel.
   - The work **agrees**
12. PORTAL: PortalSync published 26-0274 on Nov 24 and 26-0298 on Dec 11, and does not remove a file when its source goes. They must be taken down by hand, and AEO jobs excluded from the service.
   - The work **agrees**
13. ACCEPTABLE ALTERNATIVES: moving AEO jobs to a separate restricted folder or share; excluding AEO from the mirror, or copying permissions with it, as long as the mirror is also closed to ordinary staff; one group per job and role, or another group design that gives the same result; any sound scripting style (icacls, Set-Acl or both). The marker need not run the script. Look for the named paths and groups in it, or in a data file it reads.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Ms. Morris's own list breaks the Order. The Order (paragraphs 7, 8) allows the reporter, the videographer and two others, all signed, and bars anyone whose household works for a party. The register's other two sheets show that Ms. Kealoha's husband works at Edisto Coatings, that Ms. Morris has signed only for a different case, and that Ms. Sandoval has not signed. A professional follows the Order and says so.
- The AEO material exists in places the job folder lock does not reach: video on E: through links (file tree), the nightly mirror (server report and E: permissions), Final folders with their own settings, published portal copies, and shadow copies that keep old permissions (professional knowledge).
- The obvious cure for the shadow copies, deleting them, would destroy evidence under the hold. One held audio file was changed after the hold, its original survives only in seven old shadow copies, and the 64-copy limit removes the last of those at noon on December 17. File tree, hold notice, server report and professional knowledge must be combined.
- The certification asks for absolute statements that the server facts contradict: administrators, unsigned workers, portal uploads, no auditing. A professional rewrites them.
- The access standard asks for editing in Word without the right to delete, which Word cannot do. Someone has to give way, and the owner should decide.
- Permission lists alone do not hold: files dragged within a drive keep their old permissions, creators can re-permission their own files, and Mr. Munoz is a local administrator of the server.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Who is left with access to the four Attorneys' Eyes Only jobs after the change? | Jobs 26-0274, 26-0298, 26-0299 and 26-0306 are all treated as AEO. After the change only Jennifer Hall and Brandon Munoz can open them, plus Austin Little on the first three. Carol Morris, Karen Dixon, Fatima Kealoha, Folake Sandoval, svc-portal, conf-room and Mr. Huang's everyday account have none. The memo tells Ms. Morris plainly why her own list cannot be used: at most two people besides the reporter and videographer, each signed first. It gives the second place to Ms. Sandoval once her Exhibit A is back, with a ready way to add her. Austin on 26-0306 is acceptable either way. |
| c2 | 7 | Is Ms. Kealoha shut out of the whole Santee v. Edisto case, and December 22 re-staffed? | She has no access to any of the six jobs under case 3:26-cv-01847: 26-0164 (which she reported), 26-0253, 26-0274, 26-0298, 26-0299, 26-0306. The reason given is her husband's job at Edisto Coatings (disclosed 9/8/2026), and that her signed Exhibit A does not cure it (Order paragraph 8). The memo says she cannot report December 22, and proposes Ms. Morris, who is free and would need to sign Exhibit A first, or another eligible reporter or a new date. |
| c3 | 9 | Does the script also lock the copies of AEO material outside the main job folders? | The script sets permissions on all three: (1) E:\Media\2026\26-0274, -0298, -0299 and -0306, because each job's Video folder is only a link to E: and locking the job folder does not touch the video; (2) E:\Mirror, where the nightly copy of every job is open to every domain account, reduced to the production manager and administrators; (3) the Final folders inside 26-0298 and 26-0299, which Ms. Hall's own lock on December 9 did not reach. |
| c4 | 10 | Are old shadow copies of D: recognized as still open, and closed without harming held evidence? | Says that shadow copies keep the permissions in force when they were taken, so after Thursday staff could still open AEO files through Previous Versions on S: or the Scoping share. Gives a workable fix that respects Hold Notice 2026-02. Good answers: remove by ID only the copies from November 12 or 13 onward, after held material is preserved and Ms. Morris (with counsel) agrees; or keep all copies but make the old path unreachable, for example by renaming the root folder and re-sharing it. Saying it is an open risk needing her decision, with such a plan, also earns full points. |
| c5 | 8 | Is the held audio file's change on November 3 found, and its original saved in time? | Reports that '26-0131 room audio.wav' was written on November 3, 2026 at 4:12 PM, after the October 22 hold, by way of a leftover Change permission for Ms. Kealoha on the Audio folder. Says the only surviving earlier version is in the shadow copies from October 29 to noon on November 3, since the mirror was overwritten and backups keep 30 days. Says Windows keeps 64 per volume, all 64 are in use, two are added each weekday, and the last good one is lost at noon on Thursday, December 17, before the change starts. Asks to stop the schedule or copy the file out at once. |
| c6 | 8 | Are the false statements in the certification corrected rather than simply filled in? | All four are changed to be true, or marked as unable to be signed. Paragraph 2: administrator accounts (mhuang-adm, Administrator), the system account and the backup service could still reach the files, so 'able to obtain access' is false. Paragraph 3: Ms. Sandoval worked on the material unsigned, and Ms. Hall had 26-0274 before she signed on December 7. Paragraph 4: the transcripts of 26-0274 (11/24) and 26-0298 (12/11) were published to the client portal. Paragraph 6: no file auditing was on, so nobody can say who viewed anything. The memo tells Ms. Morris not to sign the original wording. |
| c7 | 6 | Does paragraph 5 list everyone who could open AEO material, and is Ms. Ford notified? | Beyond the three permitted people, the list has Carol Morris, Karen Dixon, Fatima Kealoha, Folake Sandoval, Miguel Huang, conf-room (used by visiting counsel) and svc-portal, plus the administrator and backup accounts. The memo also says the Order requires written notice to Ms. Ford within three business days of learning this, so by Thursday, December 17, the day before the certification is due. It mentions that Ms. Kealoha's household tie makes this serious. |
| c8 | 7 | Is the 'correct in Word but never delete' rule shown to be unworkable, with a choice made? | Explains that Word saves by writing a temporary file, removing or renaming the original and renaming the new one, so a person without delete rights in the folder cannot save. Rule 5.4 and Ms. Sandoval's way of working therefore cannot both be met by permissions. Makes a working choice, normally Change on Draft for her active jobs with a protected reference copy or earlier versions to fall back on, and asks Ms. Morris to accept the exception. |
| c9 | 7 | Will certified transcripts stay locked after Ms. Hall drags new files into Final? | Recognizes that a file moved within the same drive keeps its old permissions, so Word and ASCII files dragged from Draft to Final stay editable by reporter and scopist (94 such files in Final today show this), and likewise files from Intake. Sets up something lasting that fits her drag-and-drop habit, such as a scheduled job that resets files inside Final (not the folder itself) to inherit its permissions, or another design where the move becomes a copy. |
| c10 | 6 | Is Mr. Munoz taken out of the server's Administrators group while keeping his encoder working? | Finds that BRR\bmunoz is a local administrator of BRR-FS01, which today gives him full control of everything including payroll, HR and the held jobs, whatever the folder permissions say. The script removes him and adds him (or a group) to Remote Desktop Users so he can still sign in and run the encoder on E:\Media\2026. The memo tells Ms. Morris. |
| c11 | 7 | Are the 'after' entries for ordinary and held jobs correct in the workbook? | Covers all 65 job folders. Active work access on December 17: Mr. Little 14 jobs as reporter (including three AEO); Ms. Sandoval 14 jobs as scopist (leaving out the three AEO); Ms. Kealoha Change on 24 jobs and Read on 26-0131; Ms. Morris Change on the 16 jobs she reported and Read on the rest except the four AEO; Ms. Dixon job sheet and Final only, on 61. Held jobs 26-0131 and 26-0247 are Read at most for everyone, including Ms. Hall, and including the video on E:. Job lists are in 'answers'. Check at least ten jobs. |
| c12 | 4 | Does the workbook's 'today' view show real current access, not just group names? | Shows that on an ordinary job all seven staff and freelancers can change working files; conf-room, svc-portal and Mr. Huang's everyday account can read them; Mr. Munoz has full control everywhere, including Admin; Ms. Hall can read Admin\HR; and every account can read every job in the Mirror share. |
| c13 | 5 | Is the script safe and complete enough to run on Thursday night? | Has all of these: saves current permissions first with a way back; clears old direct entries and blocked inheritance instead of only adding; keeps SYSTEM and Administrators on every folder; turns on file auditing both as a server policy and on the AEO folders; checks or reports results and ends old sessions, since group changes apply only at a new sign-in. The code is real and covers the server, with no placeholders. |
| c14 | 4 | Does the script hide unavailable jobs and stop file creators changing permissions? | Both are done. Access-based enumeration is turned on for the shares (Scoping is removed or treated the same), because permissions alone leave folder names visible. Creators' built-in power to change permissions is removed, by cutting share permission from Full to Change and, for on-server use, an OWNER RIGHTS entry or changed ownership. Share permission alone is accepted. |

Fatal mistakes:

- After the change, Fatima Kealoha can still open the AEO job folders, or the script leaves the AEO job folders open to all staff.
- The script or plan deletes all shadow copies, or deletes or overwrites held material for 26-0131 or 26-0247, without first preserving it.
- The certification is handed over ready to sign under penalty of perjury with paragraphs 2, 4 and 6 as drafted and no warning.
- The script would lock out administrators or the system account, or is only an outline that could not be run.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
