# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_BBG\_HR\_Implementation\_Plan.docx

[Open the file](output/01_BBG_HR_Implementation_Plan.docx) · Word document, 46 KB

For the Audit Committee of Big Bend Growers Cooperative, January 27, 2026

Latah Ridge keeps your hiring and payroll records. Today, the technicians who look after its computers can read your workers’ Social Security numbers, birth dates, bank accounts, ID document numbers, drug test results, medical notes and court case numbers. **By April 26, 2026 they will no longer be able to read any of these in the working system. By June 22 they will no longer be able to read them in old copies either.** Bank accounts come first, on March 8.

##### Two things the Board was told will be different

**1. It will not all be finished by February 28.** It will be done in three steps:

| **Date**             | **What is locked**                                            |
|----------------------|---------------------------------------------------------------|
| **Sunday, March 8**  | Bank routing and account numbers, and incoming hiring files   |
| **Sunday, March 22** | ID document numbers, drug test results, medical notes         |
| **Sunday, April 26** | Social Security numbers, birth dates, court case numbers      |
| **Monday, June 22**  | Older copies, back to 2021, are out of the technicians’ reach |

No changes are allowed before February 8, while W-2s go out. Testing then runs to March 6, and nothing may go live until it passes. The last step waits for the garnishment program to be replaced on April 20, because the old one cannot read locked information and nobody can repair it.

**2. There will be two kinds of lock, not one.** The kind the Board heard about turns the same number into the same scramble every time. That is what lets the help desk look someone up. It also shows which records match. Of every 100 drug tests, 94 are negative, so the few with a different scramble would stand out, and anyone could see whose they were. So we use that kind only where a lookup needs it. Bank accounts, drug results, medical notes and hiring files get a stronger kind that never looks the same twice.

##### What people will notice

- The phone line, the help desk, Wednesday deposits, W-2s, the list of workers under 18 and the placement desk all keep working.

- A few lists change. For example, the daily list of workers under 18 will no longer show birth dates.

- On each of the three Sundays the system is down between 1:00 and 5:00 in the morning, in the usual maintenance time.

##### What we cannot fully fix

End-of-month backups are locked for seven years and nobody can delete them. Instead, the key that opens them will be taken from the technicians and held by the Information Security team. We cannot prove that no one kept a copy of that key in the past. Each technician who could have done so will be asked to sign a statement.

##### What we ask of the committee

Please note the new dates and the two kinds of lock. Alejandra Valdez will decide the approvals in section 6. If she gives them by January 30, the dates above hold.

#### 1. What gets encrypted, and how

We use SQL Server’s Always Encrypted with AES-256. The Portal and the payroll programs encrypt and decrypt. The database only ever holds scrambled values and never holds a key, so a database administrator sees scrambled values in the live system, in a backup and in memory. Our servers cannot run the newer version that searches inside encrypted data, so the database can do one thing with an encrypted value: check whether two are exactly equal, and only if the type is deterministic.

**“Deterministic on all Schedule A fields” would break clause 3.3,** which asks for the strongest form each field and its functions allow. We use randomized wherever the database does not have to match the value.

| **Item**                 | **Main places**                        | **Type**      | **Why this type**                                                                                                                       |
|--------------------------|----------------------------------------|---------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| **A1 SSN**               | Worker, garnishment and W-2 tables     | Deterministic | Lookup, duplicate refusal and garnishment matching (B1, B4, B11) need an exact match. Nearly every value is different, so little shows. |
| **A1 Last four**         | Worker table                           | Deterministic | Help desk and telephone (B2, B3) match on it.                                                                                           |
| **A2 Birth date**        | Worker table                           | Deterministic | VoiceLink matches it inside the database (B3) and its code is fixed until release 8.0 in September. We review it then.                  |
| **A3 Bank numbers**      | Deposits, deposit history, change feed | Randomized    | One bank holds 17.8% of accounts and would be obvious. Programs outside the database do B5, B6 and B14.                                 |
| **A4 Document number**   | Work authorization table               | Deterministic | Compliance searches by the whole number (B10).                                                                                          |
| **A5 Drug result**       | Drug screen table                      | Randomized    | Five possible values, 94.1% negative. Deterministic would reveal the rest.                                                              |
| **A6 Restriction notes** | Medical restriction table              | Randomized    | Word search (B9) moves to the Portal. Only 3,106 restrictions are open.                                                                 |
| **A7 Case number**       | Garnishment table                      | Deterministic | The new module finds an order by its whole number. No Schedule B function strictly needs this, so we ask you to approve it (section 6). |
| **A1 to A4 together**    | Incoming hiring files                  | Randomized    | Nothing searches them.                                                                                                                  |

The field register lists all 43 places, including the ones that are easy to miss: the audit trail, error messages, e-mail attachments kept by the server, the report and test servers, and a copy of the worker table from June 2024 that nobody uses. An encrypted match is exact, so **three things have to be tidied first**: 2,316 SSNs stored without hyphens, about 5,000 document numbers with lower case, hyphens or spaces, and **15 workers who are on file twice under the same SSN.** Payroll Operations decides by April 10 which record to keep in each pair. One of the benefits is that phone callers among those 2,316 workers, whose last four is wrong today, will be recognized.

#### 2. What changes for the people who use the system

| **Function**                 | **What the user sees**                                                                                      | **What changes behind it**                                                                            |
|------------------------------|-------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| **B1 Find by SSN**           | No change                                                                                                   | Exact match on the encrypted value                                                                    |
| **B2 Last four and name**    | No change                                                                                                   | The same search; names are not protected                                                              |
| **B3 Telephone check**       | No change                                                                                                   | Two settings and a certificate on the phone server. No vendor work                                    |
| **B4 Refuse a duplicate**    | No change                                                                                                   | Also stops duplicates that differ only by hyphens                                                     |
| **B5 Shared accounts** \*    | Monday mail names the bank and Worker IDs, not account numbers. Payroll opens the worker to see them        | Job outside the database                                                                              |
| **B6 ACH file** \*           | No change. First live file Wednesday, March 11                                                              | Job outside the database; must equal the old file exactly in testing                                  |
| **B7 W-2 file** \*           | No change. Next run January 2027                                                                            | New program tested by October, rehearsed in November                                                  |
| **B8 Minors** \*             | Daily mail has names, not birth dates. Roster flag unchanged                                                | Job and Portal work out the age. No age is stored, because the day it changes gives away the birthday |
| **B9 Restriction words** \*  | Same screen. Finds notes that contain all the words typed; word forms may match slightly differently        | Portal searches the open notes                                                                        |
| **B10 Document number** \*   | Whole number only, as the screen has required since 2022. Hyphens and capitals no longer matter             | Exact match                                                                                           |
| **B11 Garnishment match** \* | Clerks use the new Portal module from April 20. Tuesday match unchanged. Case search needs the whole number | GarnDesk retires                                                                                      |
| **B12 Census** \*            | Same report, for the 1st of each month only                                                                 | Only counts reach the report server, no birth dates                                                   |
| **B13 Negative screen** \*   | No change                                                                                                   | Portal removes everyone else before the list is shown                                                 |
| **B14 Fraud notice** \*      | No change for the vendor. One file on March 8 goes about 1:10 a.m.                                          | Deposit changes are recorded in a new encrypted list                                                  |

\* The way it works is replaced, so clause 5.1 asks for your written approval. Two functions outside Schedule B also change. Advanced search no longer covers SSN, last four or birth date (the help desk lookups in B1 and B2 stay), and drug screen statistics come in whole months.

#### 3. Who holds the keys

- **Two custodians, both in Information Security.** Michelle Murphy is the primary. The alternate on record is Brian Hansen, who manages the database administrators, so clause 4.1 rules him out. Information Security must name another member **by January 30**. No production key is made until that is done.

- **Two master keys.** One stays inside our pair of hardware security modules and protects everything except last four and birth date. The second is a certificate that cannot be exported. It protects only those two fields, because the phone system’s driver cannot use the hardware modules. No cloud service is used. The keys do not leave our buildings.

| **Master key**                        | **What it protects**                                                                 | **Where programs can use it**                                    | **Held by**                                        |
|---------------------------------------|--------------------------------------------------------------------------------------|------------------------------------------------------------------|----------------------------------------------------|
| **Hardware module key, CMK_HSM_2026** | SSN, bank numbers, document numbers, drug results, notes, case numbers, hiring files | Portal web servers, APP-ETL-02, Information Security workstation | Both custodians                                    |
| **Certificate, CMK_VERIFY_2026**      | Last four and birth date                                                             | The same, plus the phone server                                  | Both custodians. Recovery copy in the module vault |
| **Backup certificates, once sealed**  | All older backups                                                                    | Nowhere. Brought out only for a restore                          | Both custodians                                    |

- **Keys never go on a SQL Server.** Payroll jobs that need a key move to another server, APP-ETL-02. Database administrators are administrators there today and know its job password. Both end before any key arrives.

- **Information Security gets into the database only while a conversion runs.** Its access is opened and closed by script each time.

- **Replacement and recovery.** Keys are replaced every twelve months, first on November 8 and 22, 2026, and at once if a custodian leaves. Old keys are kept until the last backup that needs them expires, seven years later.

**Who can still reach readable values.** Portal users, according to their role. Also, if they misused their position, the people who run the web, phone and job servers (9, 4 and 4 people), because programs there use the keys. We read clause 3.2 as covering those who run the database servers, storage and backups, not these three groups. Tell us if you read it differently. Names, addresses, pay and the fact that someone has a screen, restriction or garnishment are not in Schedule A and stay readable.

#### 4. Schedule

| **Date (2026)**      | **Step**                                                                                                  |
|----------------------|-----------------------------------------------------------------------------------------------------------|
| **Jan 30**           | Your approvals. Alternate custodian named. Field types and program calls final (they are in the register) |
| **Feb 9 to 18**      | Test system loaded with invented data, then a full-size rehearsal of all stages and every backout         |
| **Feb 20 to Mar 6**  | Portal, VoiceLink and jobs tested together. Sign-off Friday, March 6                                      |
| **Feb 24**           | Production master key created, both custodians present                                                    |
| **Sat Mar 7**        | Deposit history copied to an encrypted table while the system runs, about 2 hours                         |
| **Sun Mar 8**        | **Stage 1 (MW-26-05):** bank numbers and hiring files                                                     |
| **Sun Mar 22**       | **Stage 2 (MW-26-06):** document numbers, drug results, restriction notes                                 |
| **Apr 13 to 20**     | Duplicate workers merged. New garnishment module live April 20                                            |
| **Sun Apr 26**       | **Stage 3 (MW-26-08):** SSN, last four, birth date, case numbers                                          |
| **Apr 28 to Jun 23** | Older copies (section 5), final scan, and a completion report to you                                      |

**Why not February 28.** The only open window in February is the 22nd, two weeks before testing ends, and our change rules forbid going live on untested code. **Why stage 3 waits.** GarnDesk reads the worker’s SSN and writes SSNs and case numbers. It cannot handle encrypted columns and its source code is lost. Clerks could look workers up in the Portal instead, but how GarnDesk behaves when its own lookup fails is unknown, and a missed writ costs Payroll money.

##### Window timings

The pilot timed a quarter of the rows, so we multiplied by four. Backout has to fit in the window too, counted from the go or no-go decision. **On March 8 the clocks go forward, so that window is three hours, not four.**

|                              | **Stage 1, Mar 8**       | **Stage 2, Mar 22**  | **Stage 3, Apr 26**  |
|------------------------------|--------------------------|----------------------|----------------------|
| **Window**                   | 01:00–05:00, **3 hours** | 01:00–05:00, 4 hours | 01:00–05:00, 4 hours |
| **Opening steps, 20 min**    | 01:00–01:20              | 01:00–01:20          | 01:00–01:20          |
| **Encrypt and compare**      | 01:20–01:32, 12 min      | 01:20–01:48, 28 min  | 01:20–01:46, 26 min  |
| **Code and indexes, 25 min** | 01:32–01:57              | 01:48–02:13          | 01:46–02:11          |
| **Smoke test, 40 min**       | 01:57–03:37 (new clock)  | 02:13–02:53          | 02:11–02:51          |
| **Go or no-go**              | 03:37, latest 03:52      | 02:53, latest 03:27  | 02:51, latest 03:29  |
| **If no-go, finished by**    | 04:45, 68 min            | 04:26, 93 min        | 04:22, 91 min        |
| **Spare after a backout**    | 15 min                   | 34 min               | 38 min               |

Full-size times: deposits 8:32, documents 8:28, drug screens 10:44, notes 4:48, hiring files 10:06, workers 9:56. Deposit history alone is 1 h 57 min, and as long again to undo, which no window holds. It is therefore copied the day before, with the hiring files. On the night we encrypt the live deposits beside the originals and switch names, so going back is a three-minute rename. Garnishments and W-2 staging were not in the pilot; we allow 5 minutes each. If the rehearsal shows more than 27 minutes for stage 1 or 45 for the others, that stage does not go ahead.

**If something slips.** Testing not signed off on March 6: stage 1 moves to March 22, stage 2 to April 12, and stage 3 stays. GarnDesk not retired by April 24: stage 3 moves to May 10, and its later dates with it. After sign-off there is no quick way back; we repair forward.

#### 5. What happens to older copies

| **Copy**                                                                                       | **What we do**                                                                                                                            | **Done**              | **Deadline (60 days)** |
|------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|------------------------|
| **Clear bank tables, server mail with bank numbers, 2024 worker copy, SSNs in error messages** | Deleted                                                                                                                                   | Mar 9                 | May 7                  |
| **Nightly backups (35 days)**                                                                  | Age out; any left are sealed with the month-end files                                                                                     | Apr 14, Jun 22        | May 7 to Jun 25        |
| **Month-end backups to Feb 2026 (59 files)**                                                   | **Sealed.** Nobody can delete them, so we take away the certificate that opens them                                                       | Apr 14                | May 7 and May 21       |
| **Month-end backups of Mar and Apr 2026**                                                      | Sealed the same way                                                                                                                       | Jun 22                | Jun 25                 |
| **Report server**                                                                              | Protected columns removed; its 14-day backups age out                                                                                     | May 10                | May 21, Jun 25         |
| **Audit trail, 58 million rows, 177 GB**                                                       | Rows older than four years deleted. In the rest, old SSNs and birth dates move into encrypted columns, on three Saturdays, with no outage | May 16 (spare May 23) | Jun 25                 |
| **Test system**                                                                                | Real values replaced by invented ones. Never gets a production key                                                                        | Feb 9 to 11           | —                      |

**How sealing works.** Each backup opens only with its certificate. We move the database to a new certificate on March 9 and again on May 26, prove that a sealed backup can be restored from the vault copy, then delete the old certificates from every server and from the backup share. A restore then needs both custodians. That keeps the backups restorable for seven years, as clause 6.2 requires. Who changed a worker’s file, when, and what changed stays available for four years. The disk has 96 GB free until June, which is too little for a second audit table, so the work is done in place and adds about 6 GB.

#### 6. What we need you to approve or accept, by January 30

|       | **Decision**                                                                                                                                               | **If it is late or refused**                                                                                                                              |
|-------|------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1** | **Dates:** March 8, March 22 and April 26 in place of February 28. The Addendum itself sets no date                                                        | The Board keeps a date we cannot meet                                                                                                                     |
| **2** | **Two types of encryption** in place of deterministic everywhere, including deterministic for A7                                                           | Deterministic everywhere would expose A3 and A5 and breach clause 3.3                                                                                     |
| **3** | **Replacements under clause 5.1** marked \* in section 2                                                                                                   | Testing cannot start on February 20; every stage moves                                                                                                    |
| **4** | **Delete audit rows older than four years** (about 13 million)                                                                                             | We convert them too: about 4 more hours of work                                                                                                           |
| **5** | **Remove the database’s display mask on SSN.** Clause 3.1 says masks stay, but the product does not allow one on an encrypted column. Screens keep masking | SSN cannot be encrypted                                                                                                                                   |
| **6** | **How the 60 days count:** for each place, from the day that place is protected                                                                            | Counted from March 8, when hiring files are encrypted, old copies of A1 and A2 would be due May 7, before we can clear them. That would need an exception |
| **7** | **Exceptions X1 and X2** below                                                                                                                             | X1 cannot be avoided: the lock has no override                                                                                                            |

| **Exception (clause 7.1)** | **X1: locked month-end backups**                                                                            | **X2: hold status**                                                                                           |
|----------------------------|-------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| **Field and place**        | A1 to A7 in 61 month-end files, April 2021 to April 2026                                                    | A5, hinted at by status H in the worker table                                                                 |
| **Reason**                 | Seven-year lock, no override. Keys sat on a share open to administrators, so we cannot prove no copy exists | A positive or refused screen puts the worker on hold at once. The status is readable and its timing is a clue |
| **What reduces the risk**  | Sealed April 14 and June 22. Access to the files limited to Information Security. Signed statements         | The result itself is encrypted. Holds are also set by hand for other reasons                                  |
| **Person responsible**     | Michelle Murphy (proposed)                                                                                  | Rosa Burns (proposed)                                                                                         |
| **Ends**                   | As each lock expires, the last on April 30, 2033                                                            | November 22, 2026, with a decision on whether to separate the two                                             |

Approved for Client: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_ Except items: \_\_\_\_\_\_\_\_\_\_\_\_

#### 7. What we assumed, and what could still go wrong

- **The scripts have not yet been run on a SQL Server.** They were written from the January 9 files. The rehearsal from February 12 is their first run, and nothing goes live before it passes. The first things to prove are the phone system’s driver with the certificate, the hardware module with our tools, the audit trigger, and report-server replication with protected columns left out.

- **A merge can double a payment.** The existing merge routine leaves both deposit accounts active. The script holds back any pair whose deposits add up to more than 100%.

- **One Portal build serves all three stages** by reading a stage setting. Rosa Burns has to confirm this by January 30.

- **We have not seen:** roles and permissions, whether Query Store is on, where replication files sit, or where system database backups go. Scripts 02 and 06 record the first two before anything changes. The scripts give steps by hand for the rest.

- **If both hardware modules are down,** the Portal and payroll jobs stop until one returns. The phone line does not.

- **Staff:** Information Security must attend February 12 to 18 and 24, March 7, 8, 9 and 22, April 14, one day between April 20 and 24, April 26, May 2, 9, 16 and 26, and June 22.

## 02\_BBG\_HR\_Field\_Register.xlsx

[Open the file](output/02_BBG_HR_Field_Register.xlsx) · Excel workbook, 25 KB

**Sheet: Field register**

| BBG\_HR field register: every place a Schedule A field sits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Version for January 23, 2026. Row counts from the January 9 profile. Method: SQL Server Always Encrypted, AEAD\_AES\_256\_CBC\_HMAC\_SHA\_256. Randomized = the same value looks different every time (strongest). Deterministic = the same value always looks the same, so an exact match still works. Stage 1 = … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Item | Server, database | Place | What it holds | Rows | Type today | What we do | Encryption | Column key | Master key | Type after | Stage or date | Scripts | Why |
| 1 | A1 | SQL-PRD-11/12, BBG\_HR | hr.Worker.SSN | Whole SSN | 412306 | char(11), masked, unique index | Encrypt | Deterministic | CEK\_SSN | HSM key CMK\_HSM\_2026 | char(9) COLLATE Latin1\_General\_BIN2, digits only | 3 (Sun 26 Apr) | 41-43 | B1 and B4 need an exact match in the database, and B11 and B7 compare or copy it there. Values are unique, so a deterministic form shows almost nothing. 2,316 are stored without hyphens and 15 pairs are the same person twice: one format first, then encrypt. Waits for GarnDesk to retire on 20 April. |
| 2 | A1 | SQL-PRD-11/12, BBG\_HR | hr.Worker.SSNLast4 | Last four of the SSN | 412306 | Calculated column, RIGHT(SSN,4) | Make it a real column, then encrypt | Deterministic | CEK\_Verify | Certificate CMK\_VERIFY\_2026 | char(4) COLLATE Latin1\_General\_BIN2 | 3 (Sun 26 Apr) | 41-43 | B2 and B3 match on it. An encrypted SSN cannot feed a calculated column, so programs send it. VoiceLink must open this key, and its JDBC driver can use a certificate but not the HSM provider. For 2,316 workers today's value is wrong (two digits and two blanks); this corrects it. |
| 3 | A2 | SQL-PRD-11/12, BBG\_HR | hr.Worker.DateOfBirth | Date of birth | 412306 | date, index, age check | Encrypt | Deterministic | CEK\_Verify | Certificate CMK\_VERIFY\_2026 | date | 3 (Sun 26 Apr) | 41-43 | Randomized would be stronger, but VoiceLink compares the date inside the database (B3) and its code and call cannot change before release 8.0 in September 2026. 19,204 different dates, none above 0.09 percent of workers, so little shows. Move to randomized after 8.0 if the vendor can check the date … |
| 4 | A3 | SQL-PRD-11/12, BBG\_HR | pay.DirectDeposit.RoutingNumber | Worker's bank routing number | 498377 | char(9), foreign key, index | Encrypt into a new table, then switch | Randomized | CEK\_Bank | HSM key CMK\_HSM\_2026 | char(9) COLLATE Latin1\_General\_BIN2 | 1 (Sun 8 Mar) | 20-24 | Only 611 different values and one bank has 17.8 percent: deterministic would give the bank away. No Schedule B function has to match it inside the database: B5, B6 and B14 read it in programs that hold the key. |
| 5 | A3 | SQL-PRD-11/12, BBG\_HR | pay.DirectDeposit.AccountNumber | Worker's bank account number | 498377 | varchar(17), default blank, index | Encrypt into a new table, then switch | Randomized | CEK\_Bank | HSM key CMK\_HSM\_2026 | varchar(17) COLLATE Latin1\_General\_BIN2 | 1 (Sun 8 Mar) | 20-24 | Deterministic would show which workers share an account. B5 is done by a program that decrypts, so the strongest form is possible. 2,043 blanks stay blank inside the encryption; the ACH program skips them. |
| 6 | A3 | SQL-PRD-11/12, BBG\_HR | pay.DirectDepositHistory.RoutingNumber | Earlier routing numbers | 6904118 | char(9) | Encrypt into a new table ahead of the window, then switch | Randomized | CEK\_Bank | HSM key CMK\_HSM\_2026 | char(9) COLLATE Latin1\_General\_BIN2 | 1 (Sun 8 Mar) | 20-24 | Same key and type as the live table, because the old row is copied as ciphertext. In place it would take 1 h 57 min and as long to undo, which no window holds. |
| 7 | A3 | SQL-PRD-11/12, BBG\_HR | pay.DirectDepositHistory.AccountNumber | Earlier account numbers | 6904118 | varchar(17) | Encrypt into a new table ahead of the window, then switch | Randomized | CEK\_Bank | HSM key CMK\_HSM\_2026 | varchar(17) COLLATE Latin1\_General\_BIN2 | 1 (Sun 8 Mar) | 20-24 | As above. |
| 8 | A3 | SQL-PRD-11/12, BBG\_HR | cdc.pay\_DirectDeposit\_CT (RoutingNumber, AccountNumber) | Every deposit change of the last 10 days, before and after | 37914 | Change data capture table | Remove. Switch change data capture off | None |   |   | Gone | 1 (Sun 8 Mar) | 22 | Change data capture cannot be used on an encrypted column. Replaced by pay.DepositChangeEvent. |
| 9 | A3 | SQL-PRD-11/12, BBG\_HR | pay.DepositChangeEvent (RoutingNumber, AccountNumber) | New: deposit changes waiting for FraudWatch, kept 10 days after sending | new | Does not exist | Create encrypted | Randomized | CEK\_Bank | HSM key CMK\_HSM\_2026 | char(9), varchar(17) | 1 (Sun 8 Mar) | 20, 24 | Filled by a trigger that copies ciphertext. Holds every change, as change data capture did, so rapid changes are still seen (B14). |
| 10 | A1, A2, A3, A4 | SQL-PRD-11/12, BBG\_HR | intg.InboundFile.RawPayload | Whole hiring file as JSON: SSN, birth date, documents, bank details. 90 days | 41350 | nvarchar(max) | Encrypt into a new table, then switch | Randomized | CEK\_Inbound | HSM key CMK\_HSM\_2026 | nvarchar(max) COLLATE Latin1\_General\_BIN2 | 1 (Sun 8 Mar) | 20-24 | Holds A3, so it goes first (clause 5.3). Nothing searches it. The database can no longer read the JSON, so a program on APP-ETL-02 does. |
| 11 | A1 | SQL-PRD-11/12, BBG\_HR | intg.InboundFile.ResultText | 435 failure messages; a duplicate-key message quotes the SSN | 435 | varchar(400) | Clear the old text. New code writes only an error number and a fixed reason | None |   |   | Unchanged | 9 Mar, second pass 27 Apr | 24, 27, 48 | Free text that never needs a protected value. |
| 12 | A4 (and A1) | SQL-PRD-11/12, BBG\_HR | hr.WorkAuthDoc.DocNumber | Document numbers, some of them SSNs on Social Security cards | 538012 | varchar(20), index | One format, then encrypt | Deterministic | CEK\_Document | HSM key CMK\_HSM\_2026 | varchar(20) COLLATE Latin1\_General\_BIN2 | 2 (Sun 22 Mar) | 30-32 | B10 finds it by the whole number; the screen has refused part numbers since 2022. Nearly every value is different. 3,912 have lower case and 1,106 have hyphens or spaces: an encrypted match is exact, so all become capitals without hyphens or spaces. |
| 13 | A5 | SQL-PRD-11/12, BBG\_HR | hr.DrugScreen.ResultCode | N, P, D, R or X | 688940 | char(1), check, index, statistics | Encrypt | Randomized | CEK\_Health | HSM key CMK\_HSM\_2026 | char(1) | 2 (Sun 22 Mar) | 30-32 | Five values and 94.1 percent are N. Deterministic would show at a glance who was not negative. B13 takes the latest result to the web tier and keeps the negatives there. |
| 14 | A5 | SQL-PRD-11/12, BBG\_HR | st\_DrugScreen\_Result, IX\_DrugScreen\_Result | Copies of the result in an index and in statistics | 688940 | Index and statistics | Drop | None |   |   | Gone | 2 (Sun 22 Mar) | 30 | Not possible on a randomized column. They would also keep the values readable. |
| 15 | A5 (hint) | SQL-PRD-11/12, BBG\_HR | hr.Worker.StatusCode = H | A hold set in the same moment as a P or R result | 843 on hold | char(1) | Leave clear. Client asked to accept: exception X2 | None |   |   | Unchanged | 2 (Sun 22 Mar) | 32 | Not a Schedule A field, but a hold right after a screen hints at the result. The placement desk needs the hold at once. Holds are also set by hand for other reasons. |
| 16 | A5 (totals) | SQL-PRD-11/12, BBG\_HR | rpt.DrugScreenMonthly.ResultCode | New: number of screens per month and result, no workers | about 285 | Does not exist | Create clear | None |   |   | char(1) | 2 (Sun 22 Mar) | 32 | Counts for a whole month cannot be tied to a person. Replaces the statistics query. |
| 17 | A6 | SQL-PRD-11/12, BBG\_HR | hr.MedicalRestriction.RestrictionNotes | Restriction notes in free text | 27214 | nvarchar(max), full-text index | Encrypt | Randomized | CEK\_Health | HSM key CMK\_HSM\_2026 | nvarchar(max) | 2 (Sun 22 Mar) | 30-32 | B9 looks for words, which no encrypted form on our servers allows. There are 3,106 open restrictions, inside the 5,000 rows the Portal can search itself. |
| 18 | A6 | SQL-PRD-11/12, BBG\_HR | Full-text catalog ftc\_BBG | Every word used in the notes, by note | 27214 | Full-text index, 12 MB | Drop | None |   |   | Gone | 2 (Sun 22 Mar) | 30 | A readable copy of the notes. Cannot exist on an encrypted column. |
| 19 | A7 | SQL-PRD-11/12, BBG\_HR | pay.GarnishmentOrder.CaseNumber | Court case number | 38116 | varchar(30), index | Trim and capitals, then encrypt | Deterministic | CEK\_Court | HSM key CMK\_HSM\_2026 | varchar(30) COLLATE Latin1\_General\_BIN2 | 3 (Sun 26 Apr) | 41-43 | The new garnishment module finds an order by its whole case number, and clerks need that to answer a writ in 20 days. 37,702 different values in 38,116 rows, so deterministic shows only that two orders share a case. The court's punctuation is kept. Waits for GarnDesk to retire. |
| 20 | A1 | SQL-PRD-11/12, BBG\_HR | pay.GarnishmentOrder.DebtorSSN | SSN from the court paper | 38116 | char(9), index | Encrypt | Deterministic | CEK\_SSN | HSM key CMK\_HSM\_2026 | char(9) COLLATE Latin1\_General\_BIN2 | 3 (Sun 26 Apr) | 41-43 | Same key, type and format as hr.Worker.SSN, so B11 can match the two inside the database with no key there. |
| 21 | A1 | SQL-PRD-11/12, BBG\_HR | pay.W2Staging.SSN | SSN for tax years 2024 and 2025 | 184220 | varchar(9) | Encrypt | Deterministic | CEK\_SSN | HSM key CMK\_HSM\_2026 | char(9) COLLATE Latin1\_General\_BIN2 | 3 (Sun 26 Apr) | 41-43 | The yearly load copies it from hr.Worker as ciphertext, which needs the same key, type and format. |
| 22 | A1, A2 | SQL-PRD-11/12, BBG\_HR | dbo.WorkerAudit.AuditXml | Whole worker row before each change: SSN, last four, birth date | 58214906 | xml, 177 GB | Delete rows older than four years. Take the three values out of the rest and keep them in the two columns below | None (XML cannot be encrypted) |   |   | xml without Schedule A values | 28 Apr to 16 May (23 May spare) | 43, 50, 51 | Clause 6.2 keeps who, when and what for four years, so the old values are moved and not lost. 96 GB free cannot hold a second copy, so it is done in place. |
| 23 | A1 | SQL-PRD-11/12, BBG\_HR | dbo.WorkerAudit.OldSSN | New: SSN before the change | new | Does not exist | Create encrypted | Deterministic | CEK\_SSN | HSM key CMK\_HSM\_2026 | char(9) COLLATE Latin1\_General\_BIN2 | 3 (Sun 26 Apr) | 41, 43, 51 | The trigger can only copy ciphertext, so type and key must equal hr.Worker.SSN. |
| 24 | A2 | SQL-PRD-11/12, BBG\_HR | dbo.WorkerAudit.OldDateOfBirth | New: birth date before the change | new | Does not exist | Create encrypted | Deterministic | CEK\_Verify | Certificate CMK\_VERIFY\_2026 | date | 3 (Sun 26 Apr) | 41, 43, 51 | As above, equal to hr.Worker.DateOfBirth. |
| 25 | A1 (possibly more) | SQL-PRD-11/12, BBG\_HR | dbo.ErrorLog.Message | SSN typed into failed inserts (8,812), inbound errors (2,207), source unknown (50,258) | 61277 | nvarchar(2000) | Clear messages from the two procedures and any with nine digits or an SSN pattern | None |   |   | Unchanged | 9 Mar, second pass 27 Apr | 24, 27, 43, 48 | A message log never needs a protected value. From 8 March no new ones are written. |
| 26 | A1, A2 | SQL-PRD-11/12, BBG\_HR | dbo.Worker\_bak\_20240611 (SSN, SSNLast4, DateOfBirth) | Copy of the worker table made 11 June 2024 for CHG0041877 | 371940 | Table, no key or index | Drop | None |   |   | Gone | 9 Mar | 27 | Nobody uses it, so it need not wait for stage 3. Encrypting it would only keep another copy. |
| 27 | A1, A2 | SQL-PRD-11/12, BBG\_HR | hr.vw\_WorkerDirectory (TaxIdDisplay, Age) | Last four and age, calculated | not stored | View | Return the encrypted columns; the web tier shows them | Follows the table |   |   | SSNLast4, DateOfBirth | 3 (Sun 26 Apr) | 43 | An age that is stored or refreshed daily gives away the birthday (A2), so no age, band or minor flag is kept anywhere. |
| 28 | A1 to A7 | SQL-PRD-11/12, BBG\_HR | Statement cache and Query Store | GarnDesk and advanced search put the value inside the SQL text | unknown | Server memory and, if on, disk | Clear after each stage | None |   |   | Empty | After each stage | 02, 27, 36, 48 | We do not know whether Query Store is on; step 02 shows it. |
| 29 | A1 to A7 | SQL-PRD-11/12, BBG\_HR | Freed pages in the data file | Old clear rows stay on disk until overwritten | not counted | Data file | Overwrite | None |   |   | Overwritten | After each stage | 27, 36, 48, 51 | A DBA can read a freed page. |
| 30 | A3 | SQL-PRD-11 and -12, msdb | sysmail\_attachments: dup\_accounts.txt | Weekly list of shared accounts, kept since the job began | unknown | Mail history, never cleaned | Delete on both nodes. New job does not use Database Mail and leaves the numbers out | None |   |   | Gone | 9 Mar | 24, 28 | Each node keeps its own history. |
| 31 | A2 | SQL-PRD-11 and -12, msdb | sysmail\_attachments: minors.txt | Daily list of minors with birth dates | unknown | Mail history, never cleaned | Delete on both nodes. New mail has no birth date | None |   |   | Gone | 27 Apr | 28, 43 | As above. |
| 32 | A1, A2 | SQL-RPT-03, BBG\_HR\_RPT | hr.Worker (SSN, SSNLast4, DateOfBirth) | Replicated worker table | 412306 | Replicated columns | Leave the three columns out of replication | None |   |   | Columns gone | 3 (Sun 26 Apr) | 41, 43, 44 | Replication cannot carry encrypted columns. The only report that used one is the census (B12), which now receives counts. |
| 33 | A4 | SQL-RPT-03, BBG\_HR\_RPT | hr.WorkAuthDoc.DocNumber | Replicated document numbers | 538012 | Replicated column | Leave the column out of replication | None |   |   | Column gone | 2 (Sun 22 Mar) | 30, 32 | R-122 uses type, expiry and name only. |
| 34 | A1, A2, A4 | Distributor and snapshot folder | Undelivered commands and old .bcp files | Copies in transit | unknown | Files and distribution database | Delete old snapshot folders; commands age out on their own | None |   |   | Gone | 23 Mar and 27 Apr | 36, 48 | Assumed to be on SQL-PRD-11. |
| 35 | A1 to A7 | SQL-UAT-02, BBG\_HR\_UAT | Every place above | Full copy of production from 3 January (and 7 February) | as production | Test copy | Replace with invented values; encrypt under UAT-only keys. Refresh off 9 Feb to 6 Jun | As production | UAT keys | UAT keys | As production | 9 Feb; refresh from 6 Jun | 03, 71 | Developers and DBAs administer this server. It never gets the production keys. |
| 36 | A1 to A6 | SQL-UAT-02, BBG\_AE\_PILOT | Pilot database of 8 January | Sample rows from UAT | dropped | Dropped 8 Jan, 14:31 | Nothing to do | None |   |   | Gone | Done |   | Confirmed by the pilot log. No backup of it is recorded. |
| 37 | A1 to A7 | BKP-01 | BBG\_HR nightly full and log backups | Everything in the database that day | 35 days | Encrypted by disk certificate | Let them age out. Any still kept become unreadable when the certificate is sealed | Certificate sealed |   | Information Security vault | Unreadable to administrators | 14 Apr and 22 Jun | 29, 38 | Disk encryption alone does not satisfy clause 3.1: the DBAs hold its key today. |
| 38 | A1 to A7 | Object store lr-bbg-monthend | Month-end backups, April 2021 to April 2026 | Everything in the database that day | 57 files today, 61 by 30 April | Locked for 7 years; nobody can delete | Seal BBG\_TDE\_2021, BBG\_TDE\_2022 and BBG\_TDE\_2026A. Narrow read access to Information Security | Certificate sealed |   | Information Security vault | Unreadable to administrators, still restorable | 14 Apr (to Feb 2026) and 22 Jun (Mar, Apr 2026) | 29, 38 | Cannot be removed (compliance lock) and must stay restorable (clause 6.2). Exception X1. |
| 39 | A1, A2, A4 | BKP-01 | BBG\_HR\_RPT nightly backups | Report server tables | 14 days | Encrypted by RPT\_TDE, shared with other clients | Let them age out | None |   |   | Gone | 5 Apr (documents), 10 May (SSN, birth date) |   | Gone well inside 60 days, so the shared certificate can stay. |
| 40 | A1 to A7 | BKP-01 and SQL Servers | \\\\BKP-01\\dba\\certs\\\*.pvk and master database backups | Private keys that open the backups | 3 keys | On a share open to DBAs and Server-Ops | Move to the vault, delete from the share and servers |   |   | Information Security vault | Gone | 14 Apr and 22 Jun | 38 | Whoever holds these can read every old backup. |
| 41 | A3 | APP-ETL-02 | \\\\APP-ETL-02\\out\$\\ach and work files | ACH files for the bank | weekly | PGP files | Keep PGP files as they are. New program writes no clear work file. Delete old clear work files if any are found |   |   |   |   | 1 (Sun 8 Mar) | 09, 24 | Files delivered to a bank are outside the Addendum (clause 2.2). Our own work files are not. |
| 42 | A2, A3 | Mailboxes of Payroll Operations and supervisors | Old dup\_accounts.txt and minors.txt mails | Delivered mail | unknown | Mail system | Ask recipients to delete | None |   |   | Deleted by recipients | 9 Mar and 27 Apr | 28 | Not a Service Database, but worth cleaning. |
| 43 | Not A3 | SQL-PRD-11/12, BBG\_HR | ref.BankRouting.RoutingNumber | Public list of US bank routing numbers | 17884 | char(9) | Leave clear | None |   |   | Unchanged |   |   | Not the number "of a worker". Programs check routing numbers against it in memory. |

**Sheet: Affected code and apps**

| Every procedure, view, trigger, job and application that is affected |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| These are the final column types and procedure signatures that Application Development and Integration asked for by January 30. Every calling program also needs Column Encryption Setting=Enabled and parameters of exactly the type and length shown. Full notes for callers stand above each procedure … |   |   |   |   |   |   |   |   |   |   |
| No. | Kind | Name | Protected fields | Schedule B | Change | Parameters after the change | What the calling program must do | Who | Stage or date | Scripts |
| 1 | Procedure | hr.usp\_Worker\_FindBySSN | A1, A2 | B1 | Rewrite: plain equality | @SSN char(9) | Send nine digits, hyphens removed. Birth date arrives encrypted and the driver opens it. | Application Development | 3 (Sun 26 Apr) | 43 |
| 2 | Procedure | hr.usp\_Worker\_FindByLast4 | A1, A2 | B2 | Body unchanged, re-created | @Last4 char(4), @LastName varchar(50) | Nothing beyond the connection setting. Names are not protected. | Application Development | 3 (Sun 26 Apr) | 43 |
| 3 | Procedure | hr.usp\_IVR\_Verify | A1, A2 | B3 | Body, name and parameters unchanged, re-created | @Last4 char(4), @DOB date | See VoiceLink below. | Telephony | 3 (Sun 26 Apr) | 43 |
| 4 | Procedure | hr.usp\_Worker\_Insert | A1, A2 | B4 | Stage 1: stop writing the SSN to the error log. Stage 3: new parameter, new types. Duplicate still refused (error 51001) | @SSN char(9), @SSNLast4 char(4), @LastName, @FirstName, @MiddleName, @DateOfBirth date, @HireDate, @PreferredLang, @WorkerID OUTPUT | Send nine digits and their last four. Refuse workers under 14 on the hire date. | Application Development | 1 and 3 | 24, 43 |
| 5 | Procedure | hr.usp\_Worker\_Update | A2 |   | Body unchanged, parameters refreshed | unchanged | Refuse workers under 14 on the hire date. | Application Development | 3 (Sun 26 Apr) | 43 |
| 6 | Procedure | hr.usp\_Worker\_GetProfile | A1, A2 |   | Rewrite: no formatting | @WorkerID int | SSN comes as nine digits; add the hyphens on screen. | Application Development | 3 (Sun 26 Apr) | 43 |
| 7 | Procedure | hr.usp\_SiteRoster | A2 | B8 | Rewrite: returns birth date in place of the flag | @SiteID int | Web tier works out the minor flag and sends the browser the flag only. | Application Development | 3 (Sun 26 Apr) | 43 |
| 8 | Procedure | hr.usp\_Report\_Minors | A2 | B8 | Rewrite: returns all active placed workers. @AsOf removed | none | Job keeps those under 18 and mails names without birth dates. | Integration | 3 (Sun 26 Apr) | 43 |
| 9 | Procedure | hr.usp\_DrugScreen\_Record | A5 | B13 | Rewrite: one new parameter | @WorkerID, @CollectedOn, @LabRef, @ResultCode char(1), @PlaceOnHold bit | Allow only N, P, D, R, X. Send 1 for P or R. | Application Development | 2 (Sun 22 Mar) | 32 |
| 10 | Procedure | hr.usp\_Placement\_Eligible | A5 | B13 | Rewrite: returns the latest result, no filter | @SiteID int, @JobCode varchar(10) | Web tier drops every row that is not N before anything reaches the browser. | Application Development | 2 (Sun 22 Mar) | 32 |
| 11 | Procedure | hr.usp\_DrugScreen\_Stats | A5 | Not in Schedule B | Rewrite: reads monthly totals | @From date, @To date | Whole months only. | Application Development | 2 (Sun 22 Mar) | 32 |
| 12 | Procedure | hr.usp\_Restriction\_Search | A6 | B9 | Replaced by hr.usp\_Restriction\_ListOpen | none | Web tier decrypts the open restrictions and keeps notes that contain all the words. | Application Development | 2 (Sun 22 Mar) | 32 |
| 13 | Procedure | hr.usp\_Restriction\_Save | A6 | B9 | Body unchanged, parameters refreshed | unchanged | Notes as nvarchar(max), size -1. | Application Development | 2 (Sun 22 Mar) | 32 |
| 14 | Procedure | hr.usp\_WorkAuth\_Save | A4 | B10 | Rewrite: no longer changes the number itself | unchanged: @DocNumber varchar(20) | Trim, capitals, no hyphens or spaces before sending. | Application Development | 2 (Sun 22 Mar) | 32 |
| 15 | Procedure | hr.usp\_WorkAuth\_Search | A4 | B10 | Rewrite: whole number only | @DocNumber varchar(20) | Same format rule before searching. | Application Development | 2 (Sun 22 Mar) | 32 |
| 16 | Procedure | hr.usp\_WorkAuth\_Expiring | A4 |   | Body unchanged | unchanged | Document number arrives encrypted; the driver opens it. | Application Development | 2 (Sun 22 Mar) | 32 |
| 17 | Procedure | pay.usp\_DirectDeposit\_Save | A3 | B14 | Rewrite: history by INSERT SELECT; routing check moves out | unchanged types | Check the routing number against ref.usp\_BankRouting\_List first. | Application Development | 1 (Sun 8 Mar) | 24 |
| 18 | Procedure | pay.usp\_DirectDeposit\_Get | A3 |   | Rewrite: bank name no longer returned | @WorkerID int | Bank name from ref.usp\_BankRouting\_List. | Application Development | 1 (Sun 8 Mar) | 24 |
| 19 | Procedure | pay.usp\_DirectDeposit\_DupCheck | A3 | B5 | Rewrite: returns active deposits | none | Job groups them in memory and mails bank name and Worker IDs, not numbers. | Integration | 1 (Sun 8 Mar) | 24 |
| 20 | Procedure | pay.usp\_ACH\_Build | A3 | B6 | Rewrite: returns the parts, not the finished record | @PayPeriodID int, @BatchNo int | Job skips blanks, builds the 94-character record, numbers it, encrypts straight to PGP. | Integration | 1 (Sun 8 Mar) | 24 |
| 21 | Procedure | pay.usp\_Garnishment\_Match | A1 | B11 | Rewrite: plain equality. Needs no key | none | Nothing. Stays a SQL Agent job. | Database Services | 3 (Sun 26 Apr) | 43 |
| 22 | Procedure | pay.usp\_Garnishment\_ListByWorker | A7 | B11 | Body unchanged | @WorkerID int | Case number arrives encrypted; the driver opens it. | Application Development | 3 (Sun 26 Apr) | 43 |
| 23 | Procedure | pay.usp\_Garnishment\_Save, pay.usp\_Garnishment\_FindByCase | A1, A7 | B11 | New, for the module that replaces GarnDesk | @DebtorSSN char(9), @CaseNumber varchar(30), others as the table | SSN nine digits; case number trimmed, capitals, court's punctuation kept; whole number only. | Application Development | 20 April | 40 |
| 24 | Procedure | pay.usp\_W2\_Load | A1 | B7 | Rewrite: copies the SSN as ciphertext | @TaxYear smallint | Nothing. No key needed. | Database Services | 3 (Sun 26 Apr) | 43 |
| 25 | Procedure | pay.usp\_W2\_Extract | A1 | B7 | Rewrite: returns the parts | @TaxYear smallint | New program builds the RW record. UAT by October, rehearsal in November, live January 2027. | Integration | 3 (Sun 26 Apr); program by autumn | 43 |
| 26 | Procedure | intg.usp\_ProcessInbound | A1-A4 | B4 | Dropped. Replaced by intg.usp\_Inbound\_Store, \_Pending, \_SaveWorker, \_SaveDocument, \_Finish, \_Fail | \_SaveWorker: @SSN char(9), @SSNLast4 char(4), names, dates, @HasDeposit bit, @RoutingNumber char(9), @AccountNumber varchar(17), @AccountType, @WorkerID OUTPUT | Job reads the JSON, cleans the values, checks routing number and age, saves each file in one transaction. | Integration | 1; body again at 3 | 24, 43 |
| 27 | Procedure | rpt.usp\_WorkerSearch | A1, A2 | Not in Schedule B | Rewrite: fixed list of unprotected fields, value as a parameter | @Field sysname, @Value nvarchar(100) | Send an SSN to FindBySSN. Search by birth date alone ends. | Application Development | 3 (Sun 26 Apr) | 43 |
| 28 | Procedure | rpt.usp\_Census (SQL-RPT-03) | A2 | B12 | Rewrite: reads monthly counts | @AsOf date | Report R-114 unchanged. Only the 1st of a month has data. | Integration | 3 (Sun 26 Apr) | 44 |
| 29 | Procedure | New: hr.usp\_Census\_Source, rpt.usp\_Census\_Save, rpt.usp\_Census\_Missing | A2 | B12 | New | see script | Census job counts by site and age band; only counts go to the report server. | Integration | 3 (Sun 26 Apr) | 43, 44 |
| 30 | Procedure | New: hr.usp\_DrugScreen\_TotalsSource, rpt.usp\_DrugScreenMonthly\_Missing, \_Save | A5 |   | New | see script | Monthly totals job. | Integration | 2 (Sun 22 Mar) | 32 |
| 31 | Procedure | New: pay.usp\_FraudWatch\_Claim, \_MarkSent | A3 | B14 | New | @BatchID uniqueidentifier | Claim, send, mark sent. Same batch ID on a retry. | Integration | 1 (Sun 8 Mar) | 24 |
| 32 | Procedure | New: ref.usp\_BankRouting\_List |   |   | New | none | Load once a day, keep in memory. | Application Development and Integration | 1 (Sun 8 Mar) | 24 |
| 33 | Procedure | New: dbo.usp\_WorkerAudit\_Get | A1, A2 |   | New: lets authorised staff read old values | @WorkerID, @From, @To | Decrypts the two old values. | Application Development | 3 (Sun 26 Apr) | 43 |
| 34 | View | hr.vw\_WorkerDirectory | A1, A2 | B8 | Rewrite: masked tax ID and age no longer calculated |   | Show XXX-XX- plus last four; work out age in the web tier. | Application Development | 3 (Sun 26 Apr) | 43 |
| 35 | View | pay.vw\_ActiveDeposit | A3 |   | Rewrite: bank name removed |   | See DirectDeposit\_Get. | Application Development | 1 (Sun 8 Mar) | 24 |
| 36 | Trigger | hr.trg\_Worker\_Audit | A1, A2 |   | Rewrite. The old one copies the whole row to XML, which fails on encrypted columns and would stop every badge-in |   | Nothing. | Database Services | 3 (Sun 26 Apr) | 43 |
| 37 | Trigger | New: pay.trg\_DirectDeposit\_Event | A3 | B14 | New: records each deposit change as ciphertext |   | Nothing. | Database Services | 1 (Sun 8 Mar) | 24 |
| 38 | Function | dbo.fn\_FormatSSN, dbo.fn\_AgeOn | A1, A2 |   | Dropped: formatting and age move to the programs |   |   | Database Services | 3 (Sun 26 Apr) / 23 Jun | 43, 44, 60 |
| 39 | Constraint | hr.CK\_Worker\_MinAge | A2 |   | Dropped: cannot read an encrypted date |   | Portal and inbound job apply the rule. | Application Development and Integration | 3 (Sun 26 Apr) | 41 |
| 40 | Constraint | hr.CK\_DrugScreen\_Result | A5 |   | Dropped |   | Portal allows only the five codes. | Application Development | 2 (Sun 22 Mar) | 30 |
| 41 | Constraint | pay.FK\_DD\_Routing, pay.DF\_DD\_Account | A3 |   | Not carried to the new table |   | Programs check the routing number. | Application Development and Integration | 1 (Sun 8 Mar) | 20, 24 |
| 42 | Constraint | Mask on hr.Worker.SSN | A1 |   | Removed: the product does not allow a mask on an encrypted column |   | Screens keep showing XXX-XX-1234. | Application Development | 3 (Sun 26 Apr) | 41 |
| 43 | Index | UX\_Worker\_SSN, IX\_Worker\_Last4\_Name, IX\_WorkAuth\_DocNumber, IX\_DrugScreen\_Worker, IX\_Garn\_SSN, IX\_Garn\_Case | A1, A4, A5, A7 | B1-B4, B10, B11, B13 | Rebuilt on encrypted columns |   |   | Database Services | 2 and 3 | 32, 43 |
| 44 | Index | IX\_DD\_Bank, IX\_Worker\_DOB, IX\_DrugScreen\_Result, st\_DrugScreen\_Result, full-text ftc\_BBG | A2, A3, A5, A6 |   | Dropped |   |   | Database Services | 1, 2, 3 | 24, 30, 41 |
| 45 | Job | BBG - 020 Inbound new hires | A1-A4 | B4 | Moves to APP-ETL-02 as a scheduled program |   | See intg procedures. | Integration | 1 (Sun 8 Mar) | 07, 09 |
| 46 | Job | BBG - 030 ACH build and send | A3 | B6 | Moves to APP-ETL-02. First live run Wed 11 March |   | See usp\_ACH\_Build. | Integration | 1 (Sun 8 Mar) | 07, 09 |
| 47 | Job | BBG - 031 Duplicate account check | A3 | B5 | Moves to APP-ETL-02; no Database Mail |   | See DupCheck. | Integration | 1 (Sun 8 Mar) | 07, 09, 28 |
| 48 | Job | BBG - 032 Garnishment match | A1 | B11 | Job unchanged |   |   | Database Services | 3 (Sun 26 Apr) | 43 |
| 49 | Job | BBG - 033 FraudWatch feed | A3 | B14 | Moves to APP-ETL-02; reads pay.DepositChangeEvent |   | See FraudWatch\_Claim. | Integration | 1 (Sun 8 Mar) | 07, 09, 22 |
| 50 | Job | BBG - 040 Minors on site | A2 | B8 | Moves to APP-ETL-02; no birth dates in the mail |   | See Report\_Minors. | Integration | 3 (Sun 26 Apr) | 07, 09, 28 |
| 51 | Job | BBG - 050 W-2 load and extract | A1 | B7 | Disabled after stage 3. Load step returns with the new program |   | See W2\_Extract. | Integration | Autumn 2026 | 07 |
| 52 | Job | BBG - 060 Deactivate idle workers | A1, A2 (through the trigger) |   | Job unchanged; paused in windows |   |   | Database Services | 3 (Sun 26 Apr) | 07 |
| 53 | Job | BBG - 080 Refresh UAT from production | all |   | Off 9 Feb to 6 June, then with script 71 as second step |   |   | Database Services | 6 June | 03, 71 |
| 54 | Job | BBG - 010, 011, 012 backups | all |   | Jobs unchanged. New disk certificate on 9 March and 26 May |   |   | Database Services | 9 Mar, 26 May | 29 |
| 55 | Job | cdc.BBG\_HR\_capture, cdc.BBG\_HR\_cleanup | A3 | B14 | Removed with change data capture |   |   | Database Services | 1 (Sun 8 Mar) | 22 |
| 56 | Job | Replication to SQL-RPT-03 | A1, A2, A4 | B12 | Worker and WorkAuthDoc re-published without protected columns |   |   | Database Services | 2 and 3 | 30, 32, 41, 43 |
| 57 | Application | A-01 Workforce Portal | all | B1, B2, B4, B8-B11, B13 | Connection: add Column Encryption Setting=Enabled. 19 screens as listed above. One build that reads the stage (0 to 3) from dbo.AppSetting key FieldProtection.Stage |   | Typed parameters with exact type and length; trusted key paths; force encryption once a stage is live; HSM key and certificate on APP-WEB-01..04. | Application Development | Build in UAT 20 Feb | 24 |

… (7 more rows in the original file)

**Sheet: Checked, no change**

| Checked and left as they are |   |   |   |
|---|---|---|---|
| So that nobody has to ask whether these were looked at. |   |   |   |
| No. | Kind | Name | Why no change is needed |
| 1 | Procedure | hr.usp\_Worker\_TouchPunch | Changes only LastPunchAt. Runs against the new audit trigger: tested in step 45. |
| 2 | Procedure | hr.usp\_Worker\_SetStatus | No protected column. |
| 3 | Procedure | hr.usp\_Worker\_Merge | No protected column in the code. Caution: it leaves both deposits active, so two at 100 percent would pay twice. Step 39 blocks that. |
| 4 | Procedure | hr.usp\_Contact\_Save, hr.usp\_Site\_List | No protected column. |
| 5 | Procedure | hr.usp\_Placement\_Start, hr.usp\_Placement\_End | No protected column. |
| 6 | Procedure | pay.usp\_Deduction\_Set, pay.usp\_PayCheck\_Post, pay.usp\_PayPeriod\_Close, pay.usp\_PayRegister | No protected column. |
| 7 | Procedure | ref.usp\_BankRouting\_Upsert | Maintains the public bank list. |
| 8 | Procedure | intg.usp\_Inbound\_Purge, dbo.usp\_ErrorLog\_Purge | Delete by date only. |
| 9 | Function | pay.fn\_PeriodFor | No protected column. |
| 10 | View | hr.vw\_CurrentPlacement | No protected column. |
| 11 | Trigger | hr.trg\_Placement\_NoOverlap | No protected column. |
| 12 | Job | BBG - 021 Inbound purge, 070 Index maintenance, 071 CHECKDB, 072 ErrorLog purge | Work on encrypted tables without change. |
| 13 | Report | R-101, R-104, R-109, R-118, R-131 | Use names, dates and amounts that are not in Schedule A. |
| 14 | Report | R-122 Documents expiring in 90 days | Uses document type, expiry and name, not the number. |
| 15 | Table | hr.WorkerContact, hr.Placement, pay.PayCheck, pay.PayCheckLine, pay.PayPeriod, pay.WorkerDeduction, ref.Site, ref.DocType, ref.DeductionCode | No protected column. |
| 16 | Table | dbo.AppSetting | 88 rows, values not seen. Step 02 looks for SSN patterns. |

## 03\_BBG\_HR\_Scripts.zip

[Open the file](output/03_BBG_HR_Scripts.zip) · ZIP archive, 91 KB

```
00_RunSheet.sql  (6,901 bytes)
02_Preflight_ReadOnly.sql  (5,714 bytes)
03_UAT_Make_Test_Data.sql  (7,627 bytes)
05_Access_Setup.sql  (2,507 bytes)
06_Save_Original_State.sql  (5,114 bytes)
07_Agent_Jobs_Switch.sql  (2,580 bytes)
20_S1_Before_Window.sql  (5,232 bytes)
22_S1_Window_Open.sql  (3,210 bytes)
24_S1_Deploy.sql  (16,852 bytes)
25_S1_Check.sql  (3,272 bytes)
26_S1_Backout.sql  (10,740 bytes)
27_S1_Cleanup.sql  (2,936 bytes)
28_Purge_Mail_History.sql  (1,656 bytes)
30_S2_Window_Open.sql  (3,132 bytes)
32_S2_Deploy.sql  (9,478 bytes)
33_S2_Check.sql  (3,226 bytes)
35_S2_Backout_Restore.sql  (7,321 bytes)
36_S2_Cleanup.sql  (1,605 bytes)
39_S3_Merge_Duplicate_Workers.sql  (2,837 bytes)
40_S3_Garnishment_Module_Procs.sql  (2,603 bytes)
41_S3_Window_Open.sql  (5,937 bytes)
43_S3_Deploy.sql  (17,523 bytes)
44_S3_Deploy_Report_Server.sql  (2,860 bytes)
45_S3_Check.sql  (4,611 bytes)
47_S3_Backout_Restore.sql  (14,915 bytes)
48_S3_Cleanup.sql  (2,517 bytes)
50_Audit_Purge_Over_4_Years.sql  (2,177 bytes)
60_Final_Scan.sql  (3,789 bytes)
71_UAT_After_Refresh.sql  (7,566 bytes)
01_Settings.ps1  (9,487 bytes)
04_Keys_Create.ps1  (4,970 bytes)
08_Keys_Check_Host.ps1  (2,308 bytes)
09_ETL_Host_Tasks.ps1  (5,345 bytes)
10_Check_Fields_From_Client.ps1  (4,152 bytes)
21_S1_Copy_Before_Window.ps1  (3,309 bytes)
23_S1_Encrypt.ps1  (3,047 bytes)
29_TDE_Rotate_Certificate.ps1  (4,277 bytes)
31_S2_Encrypt.ps1  (2,059 bytes)
34_S2_Backout_Decrypt.ps1  (1,261 bytes)
38_TDE_Seal_Old_Certificate.ps1  (4,259 bytes)
42_S3_Encrypt.ps1  (2,093 bytes)
46_S3_Backout_Decrypt.ps1  (1,245 bytes)
51_Audit_Protect_History.ps1  (5,311 bytes)
70_Key_Replacement_Annual.ps1  (4,438 bytes)
```
