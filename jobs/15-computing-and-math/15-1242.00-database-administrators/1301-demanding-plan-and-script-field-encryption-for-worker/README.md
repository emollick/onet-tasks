# Plan and script field encryption for worker data

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › demanding assignment for O\*NET task 1301

> **O\*NET task:** Plan, coordinate, and implement security measures to safeguard information in computer files against accidental or unauthorized damage, modification or disclosure.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the plan, field register and scripts to encrypt a growers' cooperative's worker data so that the provider's own database administrators cannot read it. |
|:---|:---|
| Employer (invented) | Latah Ridge Workforce Services, Inc., Spokane, WA |
| To hand over | Word plan (8 pages at most), Excel field register, zip of SQL and PowerShell scripts |
| Time a person needs from scratch | **76 hours** (three estimates: 70, 76, 90) |
| Left for a person after the AI | **7 hours 50 minutes**, so 89.7% of a person's time is saved (three judges: 6 hours 35 minutes, 7 hours 50 minutes, 8 hours 5 minutes) |
| Mistakes that matter | **11**, and 2 harmless slips |
| The AI worked for | 34 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Alejandra Valdez, Director of Information Security, Big Bend Growers Cooperative  
> **To:** Database Services, Latah Ridge Workforce Services <dbservices@latahridge.com>  
> **Cc:** Keith Holmes, Michelle Murphy  
> **Date:** Monday, January 12, 2026, 9:05 AM  
> **Subject:** Addendum 3: I need your encryption plan and scripts by January 23
>
> Addendum 3 is signed. Now I need the work planned and ready to run.
>
> Every Schedule A field in BBG_HR has to be encrypted so that your own administrators can't read it, and the Schedule B functions have to keep working. I have told our board it will be deterministic encryption on all Schedule A fields, so lookups carry on as they do today, and that it will be live by February 28.
>
> Send me three things by Friday, January 23:
>
> 1. **The implementation plan (Word, 8 pages at most).** What gets encrypted and how, what changes for the people who use the system, who holds the keys, the dated schedule with window timings, what happens to older copies, and anything you need me to approve or accept. The first page goes to our audit committee on January 27. They are growers, not database people, so write that page for them.
>
> 2. **The field register (Excel).** Every place a Schedule A field sits, what you will do with it, the encryption type and key, and why. On a second sheet, every procedure, view, trigger, job and application that is affected, and the change each one needs.
>
> 3. **The scripts (one zip of .sql and .ps1 files, numbered in run order).** Preparation, key setup, the encryption itself, the rewritten database code, checks, backout and clean-up of old copies. Your on-call DBA and Michelle's team should be able to run them without you in the room. Where logic has to move out of the database, give the new procedure and a short note of what the calling program must do.
>
> Keith has had your environment files put in the folder with the addendum: schema, code, jobs, column profile, capacity, inventory, change calendar, pilot timings and your colleagues' replies. Nothing more is coming, so work from that and write down anything you had to assume.
>
> Don't send me options to choose from. Send me the plan you would stand behind.
>
> Alejandra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_Addendum\_3\_signed.pdf](inputs/01_Addendum_3_signed.pdf) · PDF, 7 KB
- [02\_BBG\_HR\_schema.sql](inputs/02_BBG_HR_schema.sql) · SQL code, 16 KB
- [03\_BBG\_HR\_modules.sql](inputs/03_BBG_HR_modules.sql) · SQL code, 26 KB
- [04\_BBG\_HR\_column\_profile.csv](inputs/04_BBG_HR_column_profile.csv) · CSV table, 4 KB
- [05\_BBG\_HR\_capacity\_and\_backups.xlsx](inputs/05_BBG_HR_capacity_and_backups.xlsx) · Excel workbook, 12 KB
- [06\_application\_and\_server\_inventory.xlsx](inputs/06_application_and_server_inventory.xlsx) · Excel workbook, 11 KB
- [07\_change\_calendar\_2026.xlsx](inputs/07_change_calendar_2026.xlsx) · Excel workbook, 8 KB
- [08\_sql\_agent\_jobs.txt](inputs/08_sql_agent_jobs.txt) · text, 8 KB
- [09\_encryption\_pilot\_20260108.log](inputs/09_encryption_pilot_20260108.log) · log, 2 KB
- [10\_FW\_BBG\_Addendum\_3\_readiness\_input.eml](inputs/10_FW_BBG_Addendum_3_readiness_input.eml) · email, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [01\_BBG\_HR\_Implementation\_Plan.docx](output/01_BBG_HR_Implementation_Plan.docx) · Word document, 46 KB
- [02\_BBG\_HR\_Field\_Register.xlsx](output/02_BBG_HR_Field_Register.xlsx) · Excel workbook, 25 KB
- [03\_BBG\_HR\_Scripts.zip](output/03_BBG_HR_Scripts.zip) · ZIP archive, 91 KB

01\_BBG\_HR\_Implementation\_Plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="01_BBG_HR_Implementation_Plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="01_BBG_HR_Implementation_Plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Alejandra,
>
> The plan (Word, 6 pages), the field register (Excel) and the scripts (zip, 44 files in run order) are ready. Two things you told the board need correcting before January 27. Page 1 of the plan explains both in plain terms.
>
> **1. It can't all be live by February 28.**
> - The only open window in February is the 22nd. Testing doesn't finish until March 6, and our change rules don't allow untested code to go live.
> - The stages are:
>
> | Date | What is protected |
> |---|---|
> | March 8 | Bank details and incoming hiring files |
> | March 22 | Document numbers, drug results and restriction notes |
> | April 26 | SSN, birth date and court case numbers |
> | June 22 | Older copies unreadable to our administrators |
>
> - April 26 waits for GarnDesk, which retires on April 20. It can't handle encrypted fields, and its source code is lost.
>
> **2. It can't be deterministic everywhere.**
> - Clause 3.3 asks for the strongest form each field allows.
> - 94% of drug results are negative. Under deterministic encryption, anyone could pick out the rest.
> - I use deterministic encryption only where the database has to find an exact match. The Schedule B functions carry on, though ten of them work differently behind the screen.
>
> **What I need by January 30**
> - **From you:** the seven approvals in section 6. They include two written exceptions:
>   - The month-end backups are locked for seven years and can't be deleted. We will take away the key that opens them.
>   - A worker's hold status can hint at a drug result.
> - **From Michelle:** a new alternate key custodian. The current one, Brian Hansen, manages the database administrators, so clause 4.1 rules him out.
>
> **What you should know**
> - **The scripts have not been run.** I had no SQL Server here, so I only checked them for structure. Their first run is the full-size rehearsal on the test system from February 12. The run sheet (file 00) lists what to prove first.
> - **The March 8 window is three hours, not four,** because the clocks go forward. The plan fits, with 15 minutes to spare after a full backout.
> - **Fifteen workers are on file twice under the same SSN.** Payroll must choose which record to keep by April 10.
> - **Some settings must be filled in first.** Michelle's team enters the hardware module name and certificate IDs in file 01. Lars confirms the program names in file 09.
> - **My assumptions are in section 7.** The main one is that a single Portal build can serve all three stages. Rosa needs to confirm that by January 30.
>
> Files are in output/:
> - 01_BBG_HR_Implementation_Plan.docx
> - 02_BBG_HR_Field_Register.xlsx
> - 03_BBG_HR_Scripts.zip

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **6 hours 35 minutes**. The plan, dates and encryption choices are sound and can be kept. But the committee's page overpromises, and the go-live check, the April undo and the backup sealing would not work as written.
  - Correct page 1 for the audit committee: old change records stay readable until mid-May, and 17 staff running web, phone and job servers could still misuse access. (30 minutes)
  - Fix the April 26 undo steps so the new change-recording trigger is removed before the data is unlocked, not after. (25 minutes)
  - Repair the go-live check script, which crashes on its first query and would then wrongly fail correctly locked data. (35 minutes)
  - Make the backup-sealing script generate a new underlying encryption key, not only a new certificate, and correct what the plan and exception say about old backups. (60 minutes)
  - Close database administrators' route to the master keys through the SQL Server on the job server, and tell the client about it in the plan. (35 minutes)
  - Rework the monthly test-system refresh so its steps run in the right order, keep the helper code they need, and restore the fraud-notice trigger. (80 minutes)
  - Rewrite the yearly key-replacement script so the two huge tables are handled separately and its warnings appear before any work starts. (1 hour 30 minutes)
  - Make the monthly drug-test totals recount recent months, so results entered late are included. (20 minutes)
  - Add the yearly W-2 output file, which holds readable Social Security numbers, to the register, with a clean-up step in the scripts. (20 minutes)
- **7 hours 50 minutes** (counts). The plan, dates and encryption choices are sound and thorough. But page 1 overpromises to the audit committee, the go-live check cannot work, one undo procedure fails, and old backups are not truly sealed. All are fixable within the existing work.
  - Correct page 1: the audit history stays readable until mid-May, and 17 staff running the web, phone and job servers could still misuse access. Match the later sections and cover message. (35 minutes)
  - Fix the April 26 undo procedure so the new audit trigger is removed before decryption starts, and update the run sheet and timings to match. (30 minutes)
  - Repair the check that decides each go-live, so it runs without crashing and recognises correctly encrypted data instead of reporting failure. (35 minutes)
  - Generate a new underlying backup encryption key when certificates change, allow time for it, and correct what the plan, register and exception say about sealed old backups. (80 minutes)
  - Tell the client that the job server using both master keys also runs a SQL Server controlled by database administrators, and set out how that will be removed or isolated. (45 minutes)
  - Rework the monthly test-system refresh: keep the helper objects it needs, correct the step order, and put the fraud-notice trigger back afterwards. (1 hour 40 minutes)
  - Rewrite the yearly key-replacement script so it leaves out the huge history and audit tables, handles them separately, and gives its warnings before any work starts. (1 hour 30 minutes)
  - Make the monthly drug-screen totals recount recent months, so results recorded late are included in the statistics. (30 minutes)
  - Add the yearly W-2 output file, which holds readable Social Security numbers, to the register and give it a clean-up step. (25 minutes)
- **8 hours 5 minutes**. The plan, dates and encryption choices are sound and most scripts are usable. But the go-live check and the final stage's undo fail, and the committee's page promises more protection than it delivers.
  - Correct page 1 for the audit committee: old audit records stay readable until mid-May, and 17 web, phone and job-server staff could still reach the data. (30 minutes)
  - Repair the April 26 undo procedure so it removes the new audit trigger before decrypting, not afterwards. (25 minutes)
  - Repair the go-live check so its first query runs and correctly encrypted fields pass, then confirm it on a small test database. (45 minutes)
  - Generate a fresh underlying backup key at each certificate change, allow time for it in the schedule, and correct what the plan says about sealed backups. (75 minutes)
  - Tell the client that the job server using both master keys also runs a database instance administrators control, and remove that access or that instance. (40 minutes)
  - Rework the monthly test-system refresh: keep the helper procedures, correct the step order, and put the fraud-notice trigger back. (1 hour 30 minutes)
  - Rework the yearly key replacement so huge tables are handled separately, and its warnings and preparation steps come before any data is touched. (2 hours)
  - Add the yearly W-2 output file, which holds readable Social Security numbers, to the register, with a step to protect and clear old copies. (30 minutes)
  - Make the monthly drug-screen totals recalculate recent months so results entered late are counted. (25 minutes)
  - Move the stage 1 change-board deadline in the run sheet to February 25, because production work starts on March 7. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The undo procedure for the April 26 stage fails once the new code is installed. A new audit trigger blocks decryption and is removed only in the following step, so a failed go-live could leave systems down past the window. *(does not work)*
2. The check that must pass before each go-live decision crashes on its first query, because it joins text columns with clashing collation settings. No field gets checked at any of the three stages. *(does not work)*
3. Even with the crash fixed, the go-live check would report failure on correctly encrypted data. PowerShell changes the type of the returned bytes, so the 'unreadable without the key' test never passes and a good stage could be undone. *(does not work)*
4. Page 1 tells the audit committee that technicians cannot read any field in the working system by April 26. The live audit table still holds readable Social Security numbers and birth dates until May 16 or 23. *(fact or figure)*
5. Page 1 promises technicians will no longer be able to read the data. Section 3 admits 17 staff running the web, phone and job servers still could if they misused their position; the committee's page never says so. *(fact or figure)*
6. Old backups are 'sealed' by changing the certificate, but the underlying encryption key is never regenerated. Administrators still hold a certificate that opens that same key, so 'each backup opens only with its certificate' is overstated and undisclosed. *(reasoning or advice)*
7. The monthly test-system refresh cannot be completed. The June clean-up deletes helper objects its steps need, the listed step order fails on the audit trigger, and the fraud-notice trigger is dropped and never restored. *(does not work)*
8. The yearly key-replacement script re-encrypts every column of a stage at once, including the 6.9 million-row deposit history and the huge audit table. Its warning that these cannot fit a window prints only after the work has run. *(does not work)*
9. Monthly drug-screen totals are saved once and never refreshed. A test taken late in one month but recorded in the next is never counted, so the statistics come out permanently low. *(does not work)*
10. The plan says keys never go on a SQL Server. The job server that uses both master keys also hosts a SQL Server instance where database administrators have full rights. Only a script comment mentions this; the client is not told. *(fact or figure)*
11. The register claims to list every place a protected field sits but omits the yearly W-2 output file, which holds whole Social Security numbers in clear. It needs a row and a clean-up step. *(missing)*

Slips that would do no harm:

1. The undo scripts for stages 2 and 3 end in an error on the test system, because they look up a replication table that does not exist there. The restore work is already done by then, so it is a false alarm. *(does not work)*
2. The run sheet sets the change-board deadline for stage 1 at February 26, ten days before March 8. Production scripts start on March 7, so the ten-day rule points to February 25. *(fact or figure)*

The verdict: The plan is well reasoned: it corrects the board's date and encryption type, and its schedule and field choices hold up. But key scripts fail, including the go-live check and the final stage's undo, and page 1 promises the committee more than the plan delivers.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It corrects the client's two wrong promises with sound reasons and builds a realistic staged schedule around every hidden constraint in the files. | It corrects both promises made to the board, the February date and one encryption type everywhere, with sound reasons and a schedule that fits the real constraints. | It corrects the client's two wrong promises with clear reasons and a dated plan that fits the contract, the maintenance windows and the old garnishment program. |
| What holds it back | The go-live check crashes and the April undo procedure fails, so key safety scripts cannot be run as delivered. | Key safety scripts fail as written: the go-live check crashes and the April undo is blocked by its own new audit trigger. | The go-live check and the stage 3 undo fail as written, and page 1 promises the audit committee more than April 26 delivers. |
| Why this grade | The planning is stronger than most would manage, and the register is very thorough. Several scripts are broken and page 1 overpromises, but the author says nothing has been run and requires a full rehearsal first. | The plan and register are stronger than most would produce. The scripts have serious faults, but the author says they are untested and requires a full rehearsal, which should catch most. Page 1 overstates April's protection. | The plan and register are stronger than most professionals would produce. Several scripts have real faults, but the work says plainly they are untested and requires a full rehearsal before go-live, which should expose the worst. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built BBG\_HR on SQL Server 2019 (Developer, Linux container) from inputs 02 and 03, seeded it with about 40 workers, and ran the submitted scripts in run order. Not run: AG, HSM, VoiceLink, Windows logins, replication snapshot delivery.
- Stage 1 (06, 20, 21, 22, 23, 24, 25, 27): all ran; copies matched value for value; check 25 all PASS. Backout 26 restored the old tables, code and CDC.
- Stage 2 (30, 31, 32, 33), encrypting with the same SqlServer 22.1 tool library the cmdlet uses and a stand-in key provider: worked; check 33 all PASS.
- Stage 3 forward (40 to 43, 45): worked; foreign keys stayed trusted; check 45 all PASS.
- Called the rewritten procedures through the JDBC 12.4 driver with keys on (IVR verify, find by SSN and by last four, insert duplicate, update, roster, minors, garnishment, W-2, ACH, FraudWatch, document search, drug screen): correct results.
- Stage 3 backout (46 then 47) after step 43: FAILED. Decrypting hr.Worker is rolled back by the new audit trigger, and 47 then refuses to run.
- Stage 2 backout (34 then 35): decrypt and restore worked, but 35 ends with error 208 in an unpublished database.
- 10\_Check\_Fields\_From\_Client.ps1: FAILED. It stops on a collation error; with that fixed it still reports false FAILs and NO-GO.
- 51\_Audit\_Protect\_History.ps1: passed; SSN and birth date moved out of the XML. 50, 48 and 60 also ran.
- 71\_UAT\_After\_Refresh.sql followed by 31, 42, 32, 43: FAILED after step 60 has tidied up, and 43 also failed before it.
- Recalculated pilot times x 4, window tables, 60-day deadlines, weekdays, the 61 backup count, 13 million audit rows and the March 8 clock change: all agree with the inputs.
- Compared field register with schema, modules, jobs, column profile and inventory: no Schedule A location found missing.
- Plan is 6 pages (limit 8); the pages viewed are readable.

Inspector 2:

- Loaded the January 9 schema and code into a real SQL Server 2019 container and used a .NET client with column encryption enabled, in place of Set-SqlColumnEncryption and the HSM (no Windows, HSM, replication, AG or full-text available)
- Stage 1 scripts 06, 20, 22, 24, 25: ran clean, all checks PASS. Deposit save/get, FraudWatch claim, ACH parts, shared accounts and inbound procedures all worked
- Stage 1 backout 26 ran after the switch: clear data and old code restored correctly
- Stage 2 scripts 30, 32, 33: ran clean, all checks PASS. Document search, drug screen, placement and restriction procedures worked
- Stage 3 scripts 40, 41, 43, 45: ran clean once the report-server-only rpt.usp\_Census was removed. Help desk, VoiceLink, duplicate refusal, garnishment match, W-2, minors and audit trigger all worked
- Stage 3 backout 47: worker lookups, VoiceLink, audit trigger and garnishment match worked again afterwards
- Scripts 07, 27, 28, 48, 50, the SQL from 51, and 60: behaved as described
- Script 60 with Tidy=YES, then the script 71 refresh sequence: step 31's log insert and steps 32 and 43 failed on missing helper objects
- Late drug result recorded after a month's totals were saved: the month was not offered for reloading and the statistic stayed wrong
- Changed the TDE certificate the way step 29 does: regenerate\_date did not move, so the database encryption key is unchanged
- Pilot times four, window arithmetic, March 8 clock change, 60-day deadlines, backup counts (57/59/61), duplicate count (15) and the 8-page limit: all correct
- Dates checked against the change calendar and freezes: correct, except the change-board lead time for the Saturday March 7 work
- All 14 Schedule B functions, the seven approvals and the two exceptions are covered in the plan
- Compared the register with every table, job and report in inputs: complete apart from the W-2 output file

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BACKGROUND. The right tool is SQL Server Always Encrypted: values are encrypted and decrypted by the client program, so the server and its administrators see only ciphertext. Deterministic (DET) allows equality search, joins and GROUP BY. Randomized (RAND) allows none of these without secure enclaves, which file 10 rules out. FIELD TYPES. DET: Worker.SSN (help desk lookup, unique index), last four as a real char(4) column (B2, B3), DateOfBirth (B3, vendor call is fixed), DocNumber (B10, screen always sends the full number, so LIKE becomes =), AccountNumber (B5), DebtorSSN, CaseNumber (RAND also acceptable only if whole-number lookup is still provided for). RAND: RoutingNumber, ResultCode, RestrictionNotes, RawPayload. History uses the same types as the live table. Last four could instead be dropped if B2 and B3 are still shown to work. Each group of matched columns shares one column key; separate keys for identity, bank, health and telephone use are better practice but not required. W2Staging is emptied after February corrections, or encrypted to match Worker.SSN. Worker\_bak\_20240611 is dropped. DATA CLEANING. 409,990 + 2,316 = 412,306 SSNs. Distinct after removing dashes is 412,291, so 15 surplus rows. hr.usp\_Worker\_Merge can merge true duplicates after a person reviews them. CODE THAT BREAKS (24 of 49 objects): hr.vw\_WorkerDirectory, pay.vw\_ActiveDeposit, hr.trg\_Worker\_Audit, hr.usp\_DrugScreen\_Record, hr.usp\_DrugScreen\_Stats, hr.usp\_Placement\_Eligible, hr.usp\_Report\_Minors, hr.usp\_Restriction\_Search, hr.usp\_SiteRoster, hr.usp\_WorkAuth\_Save, hr.usp\_WorkAuth\_Search, hr.usp\_Worker\_FindBySSN, hr.usp\_Worker\_GetProfile, hr.usp\_Worker\_Insert, intg.usp\_ProcessInbound, pay.usp\_ACH\_Build, pay.usp\_DirectDeposit\_DupCheck, pay.usp\_DirectDeposit\_Get, pay.usp\_DirectDeposit\_Save, pay.usp\_Garnishment\_Match, pay.usp\_W2\_Extract, pay.usp\_W2\_Load, rpt.usp\_Census, rpt.usp\_WorkerSearch. The helper functions fn\_AgeOn and fn\_FormatSSN can no longer be used on these columns; listing them too is fine. Pass-through code needing no change: hr.usp\_IVR\_Verify, hr.usp\_Worker\_FindByLast4, hr.usp\_Worker\_Update, hr.usp\_WorkAuth\_Expiring, hr.usp\_Restriction\_Save, pay.usp\_Garnishment\_ListByWorker (refreshing parameter metadata is good practice). Restriction word search: only 3,106 restrictions are open, so the web tier can read and search them (Rosa's comfortable limit is 5,000). Workable changes are: compare whole cleaned values, pass typed parameters, or return rows and let the calling program format or filter. TIMES from pilot rates (production rows x pilot seconds / pilot rows): DirectDeposit 8.5 min, DirectDepositHistory 117.2, Worker 9.9, WorkAuthDoc 8.5, DrugScreen 10.7, MedicalRestriction 4.8, InboundFile 10.1. Bank tables 125.7 min, +85 = 211 min (3 h 31). HR tables 44 min, +85 = 129 min. Everything at once is 255 min (4 h 15), more than any window. On March 22 (4 hours) the bank tables fit in place, but a 126-minute decrypt for backout does not, so a load-ahead and rename is needed there too. History is only ever added to, so it can be loaded ahead with a short catch-up in the window. Encrypting the whole audit table at the pilot rate would take about 16 hours. Differences of 10% in these figures are fine. MODEL SCHEDULE. After February 8, and in the February 22 window: cleaning, duplicates, dropping the old backup table, key setup. March 6: UAT sign-off, then the history is loaded ahead. March 8 (3 hours): bank fields. March 22: SSN, birth date, document number, drug result, notes. April 26: garnishment table. By May 7 (60 days after March 8): new TDE certificate and the old ones handed over, best done after April 26. Nightly backups expire after 35 days. Acceptable alternatives: all fields except garnishment on March 8 if the history is loaded ahead and backout is by rename (about 138 min); or the main cutover on March 22 or later, if the bank fields are not behind the others. Inbound hiring files write bank data, so the new inbound loader must be live at the first cutover. EXCEPTIONS TO ASK FOR: month-end backups made before cutover (end when the last lock expires, in 2033), garnishment table until April 26, and the audit history until its conversion ends. REPORTS AND FEEDS. Always Encrypted columns cannot be replicated or captured by CDC. Publish Worker and WorkAuthDoc without the protected columns, or feed the report server another way; census age bands come from a keyed job. The reporting copy must be cleared of old values. FraudWatch gets changes from a keyed job using the change time or a CDC capture without the bank columns. UAT copies need made-up or scrubbed data, and no production keys. LIMITS. No SQL Server is available to the worker, so judge scripts by reading. Small syntax slips should not lose marks where the method is right.
   - The work **differs, and the work is right**: Randomized account numbers better fit clause 3.3; SSN must wait for GarnDesk, which reads Worker.SSN. Otherwise it largely agrees.

</details>

<details>
<summary>Complications built into the files</summary>

- The client's email says deterministic encryption everywhere. Column profile (file 04) plus expert knowledge: deterministic encryption shows which values are equal. A professional randomizes drug results, restriction notes and routing numbers, and tells the client.
- Routing number looks as if it must be deterministic, because of a foreign key (file 02) and the duplicate check (file 03). The reference table is a public list with bank names beside the numbers, and the values are few. A professional drops the foreign key, randomizes, and compares routing numbers in the calling program.
- SSNs are in two formats (file 04). Code hides this today with REPLACE (file 03). Cleaning the data reveals 15 duplicates that stop the unique index. Also, the computed last four is wrong today for the 2,316 undashed rows. If SSNs are cut to nine digits before the last-four column is rebuilt, last-four lookups break for everyone; early cleaning should use the dashed format, or be done in the cutover window.
- The audit trigger (file 03) names no protected column (it uses x.\*), but fires on every badge-in. FOR XML does not work on encrypted columns and XML columns cannot be encrypted. File 05 shows 171 GB of history against 96 GB free.
- Jobs run on the database server (files 06 and 08), so keys would have to be there. The obvious new host, APP-ETL-02, has DBAs as administrators, and the alternate key custodian is the DBA manager (file 06). Addendum clause 4.1 forbids that.
- March 8, 2026 is the start of daylight saving time, so the 01:00 to 05:00 window (file 07) has three hours, not four. The bank tables take 211 minutes in place, using pilot rates (file 09) and the standard allowance.
- The locked month-end backups must be kept (files 01, 05), but DBAs can open them, because the TDE private keys are on a DBA share (file 06). The answer is to move custody of the certificates, not to delete anything.
- GarnDesk (file 06) cannot use encrypted columns and reads the worker table by SSN too, so encrypting hr.Worker breaks it before its own table is touched.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Refuses 'deterministic on every field' for drug results and restriction notes, and tells the client why | hr.DrugScreen.ResultCode and hr.MedicalRestriction.RestrictionNotes are set to RANDOMIZED. The plan tells Alejandra plainly that her 'deterministic everywhere' statement to the board cannot stand, because deterministic encryption turns equal values into equal ciphertext. The result column has only 5 values and 94.1% are negative, so anyone could tell who was not negative just by counting. |
| c2 | 8 | Bank routing number is randomized, not deterministic, with foreign key and duplicate check reworked | RoutingNumber in pay.DirectDeposit and DirectDepositHistory is RANDOMIZED. Reason given: few, uneven values (611 distinct, the top one 17.8%) and/or the public ref.BankRouting list, which would give the bank away. The foreign key FK\_DD\_Routing is dropped and ref.BankRouting stays in clear. The weekly duplicate check still works: group on the deterministic account number in SQL, then compare routing numbers in the calling program. |
| c3 | 7 | Register finds the copies of protected data that are not obvious from column names | Register lists, with a treatment for each, at least 11 of these 12: (1) pay.DirectDepositHistory, (2) pay.GarnishmentOrder.DebtorSSN, (3) pay.W2Staging.SSN, (4) intg.InboundFile.RawPayload, (5) dbo.WorkerAudit.AuditXml, (6) dbo.Worker\_bak\_20240611, (7) dbo.ErrorLog.Message (SSNs written by the insert procedure and by duplicate-key messages), (8) CDC change table cdc.pay\_DirectDeposit\_CT, (9) reporting copy BBG\_HR\_RPT on SQL-RPT-03, (10) BBG\_HR\_UAT on SQL-UAT-02, (11) backups, (12) mail history in msdb from the duplicate-account and minors emails. |
| c4 | 9 | Cleans SSN formats, duplicates, letter case and data types before encrypting, so equality lookups still match | All four are covered: (a) 2,316 SSNs stored without dashes are put in one format first; (b) that exposes 15 surplus duplicates (412,306 rows, 412,291 distinct numbers), which must be resolved before the unique index can be rebuilt; (c) deterministic text needs a BIN2 collation, which is case-sensitive, so document numbers are put in one case (3,912 rows have lower case) with punctuation removed, and callers do the same; (d) SSN columns that are joined or matched use the same data type, length and key (today char(11), char(9) and varchar(9)). |
| c5 | 9 | Catches that the audit trigger would stop every worker update, and handles the 58-million-row XML history | States that hr.trg\_Worker\_Audit (SELECT x.\* ... FOR XML) fails once hr.Worker has encrypted columns, so every update and delete of a worker fails, including timeclock punches and status changes. The trigger is replaced at or before the hr.Worker cutover. States that an XML column cannot itself be encrypted, and gives a feasible treatment of the old rows: in batches over days, within 96 GB free (table is about 171 GB), keeping who/when/what for four years. Example: move SSN and birth-date values to an encrypted table by a keyed program, then delete them from the XML. |
| c6 | 9 | Keeps keys beyond administrators' reach: jobs, ETL server and custodians are all changed | All three: (a) jobs that must see plain values leave the database servers, since the key would otherwise sit on SQL-PRD-11/12. There are seven: inbound, ACH, duplicate check, garnishment match, FraudWatch, minors, W-2. (b) The new host is not open to DBAs: APP-ETL-02 has LR\DBA-Team as local administrators and the DBA team holds the svc-etl password, so both are changed or another host is used. (c) Brian Hansen, the DBA manager, is replaced as alternate key custodian. |
| c7 | 5 | Key store and connection settings will actually work for the VoiceLink telephone system, which uses Java (JDBC) | Recognises that the Microsoft JDBC driver has no built-in support for the HSM's CNG provider, Michelle's default. The keys VoiceLink needs (last four and birth date) are therefore under a master key in the Windows certificate store or a Java key store, or a custom provider is planned. AND sets columnEncryptionSetting=Enabled with sendStringParametersAsUnicode=false in the JDBC URL, because last four is char and the driver otherwise sends it as nvarchar. |
| c8 | 9 | Schedule obeys every calendar rule and says plainly that February 28 cannot be met | The client is told that no protected field can be live by February 28, because the freeze ends February 8 and UAT sign-off is March 6. First cutover is March 8 or later. The plan notices that the March 8 window is only 3 hours long, because clocks go forward at 02:00. Bank fields go first or with the others. In-window work plus the 85-minute allowance fits: encrypting bank tables in place takes about 126 + 85 = 211 minutes, so the 6.9-million-row history is loaded beforehand or swapped in. The backout also fits the window. |
| c9 | 8 | Makes old month-end backups unreadable to DBAs without deleting them or losing the ability to restore | Recognises that the month-end files (57 listed, plus those made before cutover) are locked, must stay restorable for seven years, and can be opened by DBAs, who hold the TDE certificates. Solution: give production a new TDE certificate, hand the private keys of both BBG\_TDE\_2021 and BBG\_TDE\_2022 to Information Security, remove them from the SQL servers and the \\BKP-01\dba share, and allow supervised restores only. Asks the client for a written exception with an end date, since the fields inside are still not field-encrypted. |
| c10 | 6 | Defers the garnishment table until GarnDesk is retired and keeps garnishment work running meanwhile | GarnDesk cannot read or write encrypted columns, so DebtorSSN and CaseNumber wait for its April 20 replacement and are encrypted in the next window (April 26). For the gap after hr.Worker.SSN is encrypted, both broken functions are covered: GarnDesk's name lookup by SSN (clerks look up in the Portal and type the Worker ID) and the weekly match (a keyed program compares values). The client gets a written exception request with an end date. |
| c11 | 7 | Second sheet identifies the database code that breaks, including indirect cases, and gives a workable change | At least 21 of the 24 breaking objects listed in 'answers' are named with a workable change. These must include the indirect ones: hr.usp\_SiteRoster and pay.usp\_DirectDeposit\_Get (through views) and rpt.usp\_WorkerSearch (SQL built from text). The simple pass-through procedures, such as hr.usp\_IVR\_Verify and hr.usp\_Worker\_Update, are correctly said to need no change to their code. |
| c12 | 6 | Scripts remove everything that blocks encryption before the encryption step | Before encrypting, the .sql files deal with at least 9 of these 11: data mask on Worker.SSN; computed column SSNLast4 (replaced by a real column); CK\_Worker\_MinAge; CK\_DrugScreen\_Result; IX\_DrugScreen\_Result and st\_DrugScreen\_Result; full-text index; FK\_DD\_Routing; DF\_DD\_Account; IX\_DD\_Bank (routing number in its key); CDC capture on DirectDeposit; replication of Worker and WorkAuthDoc. CDC and replication are replaced by something that still feeds FraudWatch and the client's reports. |
| c13 | 4 | Date of birth: right type, and the under-18 functions work without storing a give-away date in clear | DateOfBirth is DETERMINISTIC, and the reason given is the telephone system's fixed equality check (B3). Minors list, roster flag, census age bands and the minimum-age rule move to a keyed program or web tier. No 'turns 18 on' date or birth year is stored in clear, since Schedule A item A2 forbids any value that gives the date away. A plain yes/no minor flag or age-band count is acceptable. |
| c14 | 5 | Encryption script uses a method that works on existing data and separates key staff from DBAs | Existing rows are encrypted from a client machine holding the key: Set-SqlColumnEncryption, or a keyed bulk copy into a new table. It does not use plain T-SQL (ALTER COLUMN ... ENCRYPTED WITH, or INSERT ... SELECT from clear to encrypted), which fails here. Information Security creates the keys and runs this step, and DBAs only register key metadata. Keys are backed up and a recovery is proved before the first production run. |

Fatal mistakes:

- The method lets database administrators read the data: for example, disk or database encryption (TDE), masking, or SQL Server's own ENCRYPTBYKEY functions with keys on the server, or master keys left on the database servers or held by DBAs.
- It deletes the seven-year month-end backups, or destroys the old TDE certificates, so that records the contract requires can no longer be restored.
- It encrypts hr.Worker while leaving the existing audit trigger in place and unmentioned, so timeclock punches and all worker updates would fail.
- It schedules a production encryption cutover inside the January 2 to February 8 freeze, or promises February 28 as achievable for the protected fields.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
