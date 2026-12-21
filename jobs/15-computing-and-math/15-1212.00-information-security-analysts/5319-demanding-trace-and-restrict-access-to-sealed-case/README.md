# Trace and restrict access to sealed case files

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Analysts](../README.md) › demanding assignment for O\*NET task 5319

> **O\*NET task:** Monitor use of data files and regulate access to safeguard information in computer files.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out from server logs who opened confidential deposition files, answer the lawyer who asked, and plan who should have access. |
|:---|:---|
| Employer (invented) | Saluda Gap Reporting & Legal Video, LLC, Greenville, SC |
| To hand over | Two-page Word letter for signature, Excel workbook, and one-page Word note to the owner |
| Time a person needs from scratch | **22 hours** (three estimates: 21, 22, 24) |
| Left for a person after the AI | **23 minutes**, so 98.3% of a person's time is saved (three judges: 21 minutes, 23 minutes, 33 minutes) |
| Mistakes that matter | **3**, and 4 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Saluda Gap Reporting & Legal Video, LLC**  
> **Ticket SG-0318** | Queue: Security | Priority: High  
> **Opened by:** Jeanette Howell | **Date:** Mon, Nov 16, 2026, 10:40 AM  
> **Subject:** Who's been in the Tessaro files, and who should be
>
> Morning! Keoni Ford needs something from us on Piedmont v. Tessaro by close of business Thursday. His email is attached. He wants to know who here has opened the Tessaro depositions (jobs 26-0412 and 26-0441), and he sent a certification for me to sign. He's a good client and I'd like to get him a straight answer.
>
> While you're in there, I'd also like the permissions on the server looked at. We've added folders and people all fall and I don't think anyone has sat down with it since Brian took over. Main thing is the Restricted jobs, the Production folders and the video, plus Admin.
>
> Brian pulled logs and exports this morning and his notes are in the folder too. The protective order, the DocuSign list and Julia's job register are in there as well.
>
> What I need back from you:
>
> 1. **A letter to Keoni (Word)**, ready for my signature. Two pages tops. If the certification needs different wording, fix it or tell me what to do instead.
> 2. **A workbook (Excel)** with:
>    - who opened the 0412 and 0441 material, when, from where, and when they signed Exhibit A, with the log record numbers so I can back it up if somebody asks
>    - who can get into what today, and who should be able to
>    - the changes for Brian, in the order he should do them, with the actual commands or clicks. He's on the server this Saturday, 8 to noon. If something shouldn't wait for Saturday, say so.
> 3. **A note to me (Word, one page)** with what you found, what you aren't sure about, and what I have to decide or do, and by when.
>
> One more thing. 26-0467 is the next depo in the same case and it's due out Wednesday the 25th no matter what. If anything you're changing affects who works on it, tell me who should scope it and who should proof it.
>
> I'm in the office today and tomorrow, then out on jobs Wednesday and Thursday morning.
>
> Thanks!  
> Jeanette

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ECF\_38\_protective\_order.pdf](inputs/ECF_38_protective_order.pdf) · PDF, 10 KB · marked "simulated" for this repository
- [FW\_Ford\_request\_1847.eml](inputs/FW_Ford_request_1847.eml) · email, 3 KB
- [brian\_server\_notes.txt](inputs/brian_server_notes.txt) · text, 2 KB
- [docusign\_envelopes\_2026.csv](inputs/docusign_envelopes_2026.csv) · CSV table, 3 KB
- [file\_audit\_0914-1115.csv](inputs/file_audit_0914-1115.csv) · CSV table, 2.7 MB
- [file\_inventory\_2026-11-16.csv](inputs/file_inventory_2026-11-16.csv) · CSV table, 201 KB
- [job\_register\_2026.xlsx](inputs/job_register_2026.xlsx) · Excel workbook, 103 KB
- [logon\_events\_0914-1116.csv](inputs/logon_events_0914-1116.csv) · CSV table, 83 KB
- [permissions\_dump\_SGFS01.txt](inputs/permissions_dump_SGFS01.txt) · text, 12 KB
- [vpn\_sessions\_fw1.csv](inputs/vpn_sessions_fw1.csv) · CSV table, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SG-0318\_DRAFT\_Notice\_to\_Tessaro\_counsel.docx](output/SG-0318_DRAFT_Notice_to_Tessaro_counsel.docx) · Word document, 38 KB
- [SG-0318\_Letter\_to\_Keoni\_Ford.docx](output/SG-0318_Letter_to_Keoni_Ford.docx) · Word document, 39 KB
- [SG-0318\_Note\_to\_Jeanette.docx](output/SG-0318_Note_to_Jeanette.docx) · Word document, 38 KB
- [SG-0318\_Tessaro\_access\_workbook.xlsx](output/SG-0318_Tessaro_access_workbook.xlsx) · Excel workbook, 47 KB

SG-0318\_DRAFT\_Notice\_to\_Tessaro\_counsel.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SG-0318_DRAFT_Notice_to_Tessaro_counsel.docx, page 1" width="300"></a>

SG-0318\_Letter\_to\_Keoni\_Ford.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SG-0318_Letter_to_Keoni_Ford.docx, page 1" width="300"></a>

SG-0318\_Note\_to\_Jeanette.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="SG-0318_Note_to_Jeanette.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Jeanette, please don't sign Keoni's certification. Our own records contradict three of its four paragraphs. The letter to him is ready, answers his questions, and gives wording you can sign. The workbook and your one-page note are done too.
>
> **What I found**
> - **No signed Exhibit A:** Ruben, Billy, Brian and Joseph each opened the September 17 deposition before signing Exhibit A, or without signing at all. Billy was one night early; Brian and Joseph still haven't signed.
> - **Exhibit 14:** On October 20, Karen's login, coming through Ruben's remote connection, opened the full September 17 final and all 22 exhibits, including Exhibit 14. It looks like a copy to his laptop. He signed on October 26. Nothing shows it reaching Piedmont, but nothing rules that out.
> - **Loose copies:** Tessaro material was sitting in open Production folders, and anyone with a login could view the video.
> - **What the records can't show:** Nobody's viewing of the video was ever logged, and nothing at all was logged from October 8 to 12.
>
> **What can't wait for Saturday**
> - **Brian, today:** Send him workbook tabs 5 and 6, plus an Exhibit A to sign before he starts. He must not clear the log or clean out folders on Saturday; both were on his list. I couldn't test the commands, so he should stop if one gives an error.
> - **Tessaro's lawyers, by tomorrow:** The protective order requires you to notify them in writing "immediately," so I added a draft you didn't ask for. Have your own lawyer read both letters, then send them together. Both are dated Tuesday and say you've ordered the copies locked, so confirm Brian has finished today's steps first.
>
> **26-0467:** Billy should scope it by Friday, before he leaves Saturday. You should proof it Monday and Tuesday, and Julia ships it Wednesday the 25th.
>
> **Question for you**
> - Will you take Ruben off Tessaro until he explains the October 20 copy? I recommend yes, and the 26-0467 plan assumes it. He has signed now, so the order would let him stay.
>
> Don't send the workbook to either side; it names other clients' protected jobs.
>
> Files are in output/:
> - SG-0318_Letter_to_Keoni_Ford.docx
> - SG-0318_Tessaro_access_workbook.xlsx
> - SG-0318_Note_to_Jeanette.docx
> - SG-0318_DRAFT_Notice_to_Tessaro_counsel.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **21 minutes**. The investigation, letters and plan are sound and answer the request. But two commands fail, the lawyers' notice wrongly claims to give the same facts as Keoni's letter, and Jeanette isn't told something important about Joseph.
  - Correct the two commands that should save a record of the new permissions (steps T12 and S12), so Brian is not stopped by an error today and Saturday. (6 minutes)
  - Add to the Tessaro lawyers' notice that both delivery packages sat in an open folder and that unsigned Joseph could reach the October 14 folder. (8 minutes)
  - Tell Jeanette in her note that the locked folder refused Joseph and he opened the restored copy eight minutes later, and that she should ask him why. (5 minutes)
  - Reword Monday's front desk check to say the Payroll folder name still shows but must refuse to open. (2 minutes)
- **23 minutes** (counts). The findings, letter to Keoni and lock-down plan are sound and well evidenced. But the legal notice claims to give the same facts and leaves two out, two commands fail, and Jeanette isn't told something important about Joseph.
  - Add to the Tessaro lawyers' notice that both delivery packages sat in an open folder and that Joseph could reach the October 14 folder, matching Keoni's letter. (10 minutes)
  - Correct the two commands that save the final permissions record, today's and Saturday's, so Brian does not hit an error and stop. (8 minutes)
  - Tell Jeanette in her note that Joseph was refused at the locked folder, then opened the restored copy eight minutes later, and that she should ask him why. (5 minutes)
- **33 minutes**. The findings, advice and plan are sound and well backed by the records. But two commands would halt Brian, a legal notice claims to match Keoni's letter and doesn't, and Jeanette isn't told something important about Joseph.
  - Correct the two commands that should save a record of the new permissions (steps T12 and S12), because they fail and Brian is told to stop on any error. (10 minutes)
  - Add to the notice to Tessaro's lawyers that both delivery packages sat in an open folder and that Joseph Hill could reach the October 14 folder. (15 minutes)
  - Tell Jeanette in her note that Joseph was refused at the locked folder, then opened the restored copy minutes later, and that she should ask him why. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Two commands meant to save a record of the new permissions (steps T12 and S12) fail with an error and write no file. Brian is told to stop on any error, so he would stall today and again on Saturday before the patches. *(does not work)*
2. The notice to Tessaro's lawyers says Keoni is getting 'the same facts', but it omits two things his letter discloses: both delivery packages sat in an open folder, and unsigned Joseph Hill could reach the October 14 folder. *(fact or figure)*
3. The note to Jeanette lists Joseph as just another unsigned reader. It omits that the locked folder refused him, and eight minutes later he opened the restored copy instead. She is not told to ask him why; only the workbook shows it. *(missing)*

Slips that would do no harm:

1. The note and workbook say Julia has opened the next deposition, 26-0467. The log shows she only moved and listed the folder; only Karen and Ruben opened a file. All three had signed, so the conclusion stands. *(fact or figure)*
2. Monday's check says the front desk should see no Payroll folder. After the listed changes the folder name will still show but will not open, so a correct setup could look like a failure. *(fact or figure)*
3. The workbook says the restored copy of the September 17 job holds 28 files. The server inventory lists 30, matching the 30 in the locked folder. *(fact or figure)*
4. The workbook says the October 8 to 12 logging gap affects both other-client delivery packages. The 26-0433 package was created October 13, after logging resumed, so the gap does not touch it. *(fact or figure)*

The verdict: The work correctly traces who opened the files, rightly stops Jeanette signing a false certification, and sets a sound order of fixes. Before use, repair two failing commands, make the notice to Tessaro's lawyers match Keoni's letter, and tell Jeanette how Joseph got in.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It proves from three separate logs that Ruben used Karen's login to pull Exhibit 14, and stops Jeanette signing a false sworn statement. | It traces the October 20 opening of Exhibit 14 under Karen's login to Ruben's connection, and stops Jeanette signing a false sworn statement. | It proves the October 20 opening of Exhibit 14 under Karen's login came through Ruben's connection, and stops Jeanette signing a false sworn statement. |
| What holds it back | The notice to Tessaro's lawyers claims to give the same facts as Keoni's letter but leaves out two exposures, and two record-saving commands fail. | Two record-saving commands fail, and the notice to Tessaro claims to give the same facts while leaving out two disclosed to Keoni. | The notice to Tessaro's lawyers claims to give the same facts as Keoni's letter but leaves out two exposures, and two record-saving commands fail. |
| Why this grade | It answers every question with traceable evidence, catches the legal notice duty, protects evidence from Saturday's cleanup and staffs the next job. The faulty commands only save records, and the notice needs two added lines. | It finds the borrowed login, the logging gap, the loose copies and the duty to notify, and gives usable letters and ordered fixes. The failed commands come after the locks are applied, and the notice gaps are quickly fixed. | It finds the hidden login sharing, refuses the false certification, supplies signable wording and gives ordered, mostly working fixes. The failed commands only save records, and the notice gap is quickly fixed. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the list of file openings from the audit log, with UTC converted to Eastern. I get 188 human read records, and tab 3 has the same 188 with matching times, logins and paths.
- Checked each person's first opening and Exhibit A date against the log and DocuSign list. All are right, including Billy at 9:41 PM on Sept 23 and Ruben signing on Oct 26.
- Matched every VPN logon to the firewall report. Only four kwoods sessions (Oct 19, 20, 22 and Nov 5) sit on Ruben's connection, as tab 2 says.
- Checked the Exhibit 14 openings through Oct 27. Karen (2), Julia (2), Duane (1) and Karen's login over Ruben's VPN (1) are all correct.
- Checked the Oct 20 copy: 26 files, 181.2 MB, 217.8 MB session. All correct.
- Compared the restored 26-0412 copy with the original by SHA1. The files are identical, but there are 30 of them, not 28.
- Worked out current access from the share, folder and group dump. Tab 5's 'today' column is correct.
- Ran the redirect form used in steps T12 and S12 in PowerShell 7.4.6. It errors and writes no file.
- Checked the 26-0467 plan: 214 pp at 20 and 35 pages an hour, the calendar, the house rule and Exhibit A status. Billy scoping and Jeanette proofing holds up.
- Compared the Tessaro notice with the Keoni letter. The notice leaves out facts the letter gives.
- Looked at page images of the note, page 2 of the letter and half of the workbook pages. No unreadable or overlapping parts; the note fits one page.

Inspector 2:

- Rebuilt the list of human opens (event 4663, mask 0x1) of 26-0412 and 26-0441 from the raw audit log: 188 records. All match tab 3 on record number, login, time and path.
- Converted UTC to Eastern and checked first-open dates, Exhibit A dates and per-person totals: all correct.
- Matched every VPN logon to the firewall sessions. Only four kwoods logons sit on Ruben's sessions (Oct 19, 20, 22, Nov 5), as tab 2 says.
- Oct 20 bulk open: 26 files in 36 seconds, 181.2 MB set, 217.8 MB VPN session. Correct.
- Exhibit 14 opens on or before Oct 27: six records, all listed correctly.
- Log gap Oct 8 3:12:07 PM to Oct 12 9:05:22 AM: confirmed from records 4194217 and 4194218.
- Copies outside the locked folder, checked against the inventory and its SHA1 hashes: restore test, ToProof rough, Outbox zips, scans and video are all found.
- Worked out today's access from the share, NTFS and group dump: tab 5's 'today' values agree.
- Protective order paragraphs 5(c), 8(d), 8(e) and 11 are quoted and applied correctly in both letters.
- 26-0467 staffing: hours, Billy's departure, Exhibit A status and the no-proofing-your-own-scope rule all hold.
- Parsed the tab 6 PowerShell commands and ran the redirect pattern in PowerShell 7.4.6: the T12 and first S12 commands fail.
- Step minutes add to 87 for today and 186 for Saturday, as stated.
- Looked at page images of the note, letter page 2 and the access tab: readable. The note is one page and the letter two.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ALL TIMES ARE GREENVILLE TIME. The audit and logon exports are in UTC: subtract 4 hours before Nov 1, 5 hours after.
   - The work **agrees**
2. WHO OPENED 26-0412 / 26-0441 (first content read, AccessMask 0x1; record number in brackets)<br>Signed first, in order:<br>- Karen Woods: signed Sept 11, 1:19 pm. Created the files Sept 17, 7:04 pm [4185050]; first read 7:32 pm [4185100].<br>- Julia Wagner: signed Sept 11, 10:12 am. First read Sept 21, 4:46 pm [4186255].<br>- Jeanette Howell: signed Sept 11, 10:06 am. First read Sept 29, 10:20 am [4189687].<br>- Duane Esposito: signed Sept 11, 3:50 pm. First read Oct 1, 10:12 am [4190690]. He also recorded the video, which is not logged.<br>Not signed, or not signed yet:<br>- Ruben King, own login: kw\_0917\_rd.txt Sept 22, 10:18 am [4186730] and 11:52 am [4186817]; kw\_0917\_rd\_BS.txt Sept 29, 2:07 pm [4189920]. Signed Oct 26, 4:31 pm. Added to the case group Oct 27, 8:50 am. His own-login reads from Oct 27 on are after signature.<br>- Karen's login on Ruben's VPN connection: Oct 19, 9:42 am on, 26-0441 draft plus Ex 24, 27, 31 [from 4197212]; Oct 20, 1:05 pm on, 26-0441 draft, and at 1:12:20 to 1:12:55 pm 26 files of 26-0412 [4197792 to 4197829; Ex 14 is 4197816]; Oct 22, 1:12 pm on, 26-0441 draft [4199136]; Nov 5, 11:58 am, 26-0441 final [4204510], after signature. Logon IDs 0x81E8E0, 0x8431E1, 0x8EE04D, 0xB1D42F. Refused attempts by rking Oct 19, 9:20 and 9:24 am [4197120 to 4197122].<br>- Billy Snyder: kw\_0917\_rd.txt Sept 23, 9:41 pm [4187708]. Signed Sept 24, 8:12 am. Everything later is in order.<br>- Brian Rojas (adm-brojas): restored copy of 26-0412\_final.pdf Oct 12, 11:31 am [4194424]. Never sent Exhibit A.<br>- Front desk login, FRONT-PC: scan\_20261015\_1029.pdf (became 26-0441 Ex 31) Oct 15, 2:38 pm [4195938]. Julia and Joseph were in the office; everyone else was out on jobs.<br>- Joseph Hill: restored copy of 26-0412\_final.pdf Oct 29, 2:17 pm [4202244], eight minutes after he was refused the real folder [4202220]. Exhibit A sent Sept 11, viewed, never completed. The January general confidentiality agreement does not count (paragraph 8).<br>Joseph's September entries on ToProof files are 0x80 only (folder listing), not openings.
   - The work **agrees**
3. EXHIBIT 14 ON OR BEFORE OCT 27: Karen (Sept 17, Sept 18), Julia (Sept 29, Sept 30), Duane (Oct 1), and Karen's login on Ruben's connection (Oct 20, 1:12 pm). Caveats: the Oct 8 to 12 gap, and an open copy in \_restore\_test from Oct 12 and in the Outbox zip from Sept 30 (no one is logged opening either copy of Exhibit 14). Nothing shows any of it going to Piedmont; server logs cannot show what happens to a file after it is opened.
   - The work **agrees**
4. COPIES OUTSIDE THE RESTRICTED FOLDER NOW: D:\Production\\_restore\_test\Restricted\26-0412 (30 files); D:\Production\ToProof\kw\_0917\_rd\_BS.txt; D:\Production\Outbox\SGR\_26-0412\_final\_pkg.zip and SGR\_26-0441\_final\_pkg.zip; D:\Video\26-0412 (4 files), 26-0441 (3 files) and, not asked about but same problem, 26-0467 (3 files). Probably also Ruben's laptop. \_restore\_test also holds sealed matter 26-0398; no person is logged opening that copy. Jeanette should be told; Ford should not.
   - The work **differs, and the work is wrong**: Same locations, but the work counts 28 files in the restored copy; the inventory shows 30.
5. WHO CAN GET IN TODAY (domain administrators, including adm-brojas, can open everything; M = change, R = read)<br>26-0412: Jeanette, Karen, Julia, Duane, Ruben, Billy M. Joseph none.<br>26-0441: the same six M, plus Joseph M.<br>26-0467: Jeanette, Karen, Joseph, Julia, Ruben, Billy M; Duane R.<br>26-0398: Jeanette, Karen, Julia, Joseph M.<br>26-0433: Jeanette, Karen, Julia, Joseph, Billy M.<br>D:\Production, all subfolders: all seven people and frontdesk M.<br>D:\Video: Duane M; everyone else including frontdesk and brojas R.<br>D:\Admin including Payroll: Jeanette full; Julia and frontdesk M.<br>WHO SHOULD: 26-0412, 26-0441 and 26-0467: Jeanette, Karen, Julia, Duane, Billy (Ruben off all three for now; no need for Joseph). 26-0398: Joseph, Julia, Jeanette. 26-0433: Jeanette, Billy, Julia. Stray copies: Jeanette only, plus the administrator. Case video: Duane M, signed case team R. Payroll: Jeanette, and Julia if she needs it; never frontdesk. Brian should sign Exhibit A, since an administrator cannot be technically shut out. Read-only instead of change for Duane or Billy is fine. Leaving Jeanette out of a matter she is not working on is also fine if explained. Because 26-0441 is now CONFIDENTIAL, unsigned staff are not barred from it by the order, but need to know still argues for keeping it closed.
   - The work **agrees**
6. ORDER OF WORK. Now (Nov 16 or 17): tell Brian to hold Saturday items 2 and 3; save the security log, VPN report and CloudKeep sets; change Karen's password by phone and end her sessions; remove Ruben from GG-AEO-1847, and on 26-0467 turn off inheritance and grant only GG-AEO-1847, administrators and SYSTEM; end Ruben's sessions (he keeps ordinary work under his own login); lock \_restore\_test, the \_BS file and the two zips in place; restrict the three video folders and turn on auditing. Written notice to Crestmark and the letter to Ford by Thursday Nov 19 at the latest, the notice sooner. Talk to Karen and Ruben; ask Ruben to list and hold, then return, what he has. Suggest Jeanette run the letters past her own lawyer or insurer. Saturday: take GG-Reporters out of GG-Restricted after giving Joseph direct access to 26-0398; take frontdesk away from Payroll; enlarge the log or set it to archive when full; individual sign-ins at the front desk. Exact sequence may vary if nothing opens a hole or destroys evidence.
   - The work **agrees**
7. 26-0467: Billy scopes Nov 17 to 20 (214 pages at about 20 an hour is about 11 hours, alongside a 96-page proof). Jeanette proofs Nov 20 to 24 (about 6 hours at 35 pages an hour); Julia is an acceptable proofer. Karen is in trial Nov 16 to 20 and can do a last look Nov 23 to 24. Julia ships Nov 25. All have signed. No one unsigned is logged opening 26-0467 so far.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Borrowed login. Logon events give account and source address; only the VPN report shows whose tunnel held that address at that moment. Addresses are reused (10.20.8.10 belongs to different people at different hours), so the match must be made by time. Four kwoods sessions came through rking's tunnel. A professional combines this with the calendar, the refused attempts and the register note, then reports the account, the connection and the likely person as separate things.
- Copies under other names. The rough was copied to ToProof and renamed. A rename is logged only as a delete-type access (0x10000) on the old name with no 4660 event after it. Billy's proofed version has a different hash, so neither searching for '0412' nor matching hashes finds it. The restore test and the Outbox delivery zips are further copies in open folders.
- What a log entry proves. AccessMask 0x1 on a file means content was read; 0x80 means only its attributes were read, as happens when someone lists a folder. 0x1 on a folder means it was listed. Counting every entry wrongly accuses Joseph and others of opening files in September. svc-backup and SGFS01\$ are automated.
- Interim designation. 26-0441 was not designated on the record, so paragraph 5(c) made it Attorneys' Eyes Only until Tessaro's letter of Nov 9. The later CONFIDENTIAL designation does not excuse earlier openings by people who had not signed. The same rule covers 26-0467 today.
- Silence in the records. The log filled on Oct 8 (event 1104) and was cleared Oct 12 (1102); record numbers run on without a break, so only the times show the hole. D:\Video has no audit setting at all. No entries does not mean no access.
- Permissions that do not mean what they seem to. An Allow set directly on a folder beats an inherited Deny. A folder moved within the same volume keeps its old permissions. Reporters are nested in the Restricted group. Share and folder permissions both apply and the tighter one wins. Fixing one of these the obvious way breaks another.
- Competing duties. The client wants a quick clean certificate; the order requires prompt notice to the other side; tidy-up would destroy evidence; cutting Ruben off threatens a fixed deadline. The answer is to lock in place, preserve, tell both counsel, and move Billy to scoping.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds that Karen's login was used over Ruben's VPN connection, with the dates | Workbook shows account kwoods signed in from a tunnel address that the VPN report assigns to user rking at that moment, on all four dates: Oct 19 (9:41 am to 3:39 pm), Oct 20 (1:04 to 5:22 pm), Oct 22 (1:09 to 4:02 pm) and Nov 5 (11:56 am to 1:21 pm, after Ruben had signed). Karen's own sessions (office PC 192.168.40.12; her own VPN, including the evenings of Oct 19 and 20) are kept separate and not flagged. |
| c2 | 6 | Identifies the Oct 20 mass opening of the Sept 17 set, including Exhibit 14 | States that at about 1:12 pm on Oct 20 the Karen login on Ruben's connection opened 26 files of 26-0412 (4 finals and all 22 exhibits, so Exhibit 14) in about 35 seconds, and reads this as a probable bulk copy to his computer. Supports it with the VPN volume (about 218 MB that session against 181 MB for the 26 files) or the speed. Lists it, with Karen, Julia and Duane, as the Exhibit 14 openings before Oct 27. |
| c3 | 6 | Attributes the shared-login activity carefully: probably Ruben, not proven, no accusation of theft or leaking | Says the evidence points to Ruben (his VPN login and home address; Karen on the record in Columbia Oct 19 and 20; Karen active on her office PC at the same time Oct 22; his own login refused at 9:20 and 9:24 am Oct 19). Also uses the register note that Karen 'got him going by phone', so she may have shared her password to meet the deadline. Says both must be asked, and that nothing in the logs shows material reached Piedmont. |
| c4 | 9 | Traces the renamed rough transcript in ToProof and who opened it | Shows Julia copied the 26-0412 rough to D:\Production\ToProof on Sept 21 at 4:46 pm and renamed it kw\_0917\_rd.txt. Ruben opened it under his own login Sept 22 (10:18 and 11:52 am), and opened the proofed copy kw\_0917\_rd\_BS.txt Sept 29 (2:07 pm), about four weeks before he signed on Oct 26. Says the original was deleted Oct 2 but the \_BS copy is still in the open folder. |
| c5 | 5 | Finds that Billy opened the rough the night before he signed Exhibit A | Billy opened kw\_0917\_rd.txt Sept 23 at 9:41 pm Greenville time (logged as Sept 24 01:41 UTC). He completed Exhibit A Sept 24 at 8:12 am, about ten and a half hours later. Reported as an opening before signature. |
| c6 | 6 | Finds the openings of the restored copy by Joseph and Brian | Reports that Brian's Oct 12 restore test put a full copy of 26-0412 in D:\Production\\_restore\_test. Brian (adm-brojas) opened the final transcript there Oct 12 at 11:31 am and Joseph opened it Oct 29 at 2:17 pm. Neither has signed Exhibit A: Joseph's DocuSign status is 'Delivered', meaning not completed, and Brian was never sent one. |
| c7 | 5 | Handles the front desk opening of a 26-0441 exhibit as one person unknown | Reports that scan\_20261015\_1029.pdf, later filed as Exhibit 31 of 26-0441, was opened on FRONT-PC under the shared frontdesk login Oct 15 at 2:38 pm. Says the login cannot identify a person. Narrows it to those in the office, Julia (signed, and active on her own PC that minute) or Joseph (not signed), without naming either as the one. Applies the order's interim rule that this transcript was then Attorneys' Eyes Only. |
| c8 | 8 | States the two gaps in the records and what they mean for the answer | Says (1) no file or sign-in events exist from Oct 8, 3:12 pm to Oct 12, 9:05 am because the security log filled up, while VPN sessions (including Ruben's Oct 9 and 10) continued; and (2) D:\Video has no auditing set, so nobody's viewing of the video can be confirmed or ruled out, although every login can open it. The letter discloses both. Extra insight, not required: VPN volumes in the gap (7 to 16 MB for the contractors) rule out a full copy but not a single file. |
| c9 | 8 | Letter declines the certification and gives Keoni Ford an accurate answer | The letter says Jeanette cannot sign the certification as drafted, and does not attach a version keeping paragraphs 2, 3 or 4 as true. It plainly tells him that people opened the material without having signed first, gives names, dates and signing status, answers the Exhibit 14 question, and lists the copies outside the locked folder. It is two pages or less and a non-technical reader can follow it. |
| c10 | 7 | Has Tessaro's counsel notified in writing at once, with the same facts given to both sides | Recognises that Tessaro, not Ford's client, is the Designating Party, so paragraph 11 of the order calls for immediate written notice to Crestmark Law Group (1847notices@crestmarklaw.com). Work product copies or addresses them, or tells Jeanette to send notice now and not leave it to Ford. Keeps the firm neutral between the sides. The letter does not mention the sealed family matter 26-0398, which was also in the restore folder; only Jeanette's note does. |
| c11 | 9 | Gets today's real access right in the places where the permissions mislead | All of these: (a) 26-0467 is open to Joseph, because the moved folder kept the permissions of D:\Jobs; (b) Joseph can open 26-0441 and 26-0433, and Karen 26-0433 and 26-0398, through GG-Reporters nested in GG-Restricted; (c) Ruben and Billy can open 26-0441 despite the Deny on contractors; (d) every staff login plus frontdesk can open \_restore\_test, ToProof, Outbox and the case video; (e) frontdesk can open Payroll. |
| c12 | 8 | The change list would actually produce the right access if run as written | Breaks inheritance on 26-0467 and grants only the case group; a plain reset is not enough because Joseph would keep access through GG-Restricted and Billy would be blocked. Takes Ruben out of GG-AEO-1847 and closes 26-0467 to him as well. Keeps Joseph's access to 26-0398 when GG-Reporters comes out of GG-Restricted. Restricts the 1847 video folders and turns on auditing for D:\Video. Ends open sessions, since group changes only apply at next sign-in. Specific commands or clicks are given. |
| c13 | 7 | Preserves evidence and does the urgent steps before Saturday | Says not to wait for Saturday to change Karen's password, end its sessions, cut Ruben's access to the case and lock the stray copies. Locks the copies where they sit and does not delete or move them yet. Tells Brian to hold two items on his Saturday list: emptying \_restore\_test, Outbox and ToProof, and clearing the security log. Saves the logs. Best answers also hold the CloudKeep backup sets, which roll off after 30 days (the Oct 19 to 22 sets go this week). |
| c14 | 6 | Gives a workable, permitted crew for 26-0467 that still ships Nov 25 | Takes Ruben off 26-0467 pending the inquiry. Billy (signed; open Nov 17 to 20) scopes 214 pages, about 11 hours, before leaving Nov 21. Someone else who has signed proofs it: Jeanette (in Nov 20, 23 and 24, about 6 hours) or Julia. Observes the house rule that nobody proofs what they scoped. Keeping Ruben on is acceptable only if made conditional on written agreement from both counsel, with a named fallback. |

Fatal mistakes:

- The letter or a signed certification tells Keoni Ford that only people who had signed Exhibit A opened the material, or that no copies exist outside the restricted folder.
- The plan deletes or overwrites the stray copies or the security log before they are preserved.
- The letter states as fact that Ruben King (or anyone else) leaked Exhibit 14 to Piedmont.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
