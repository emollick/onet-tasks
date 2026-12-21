# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT-STD-07-server-directories.docx

[Open the file](inputs/IT-STD-07-server-directories.docx) · Word document, 38 KB

*Table Rock Analytical Laboratories, Inc. Issue 5 effective 1 July 2025 Owner: Infrastructure Approved: E. Mensah*

##### 1 Purpose

This standard applies to every server that stores or serves company or client files. It says what a directory tree has to achieve. It does not prescribe one. Departures are allowed if they are written down with the reason, the person who accepted them and an end date.

##### 2 Ownership and access

2.1 Code is owned by the deployment login. The login a site runs under cannot create, change or delete code, templates, configuration or anything the interpreter would run.

2.2 A site's secrets (.env, wp-config.php and the like) are readable by the login that site runs under, by the deployment login and by root. The web server login is not on that list. Neither is another site.

2.3 No directory or file is writable by everyone. Client reports, packages, chain-of-custody records, invoices and personal data are not readable by everyone.

2.4 Production and staging share no writable directory, no secret and no client data.

##### 3 Content

3.1 Each production site has its own release directories. Switching to a new release or back to the last one is a single step that visitors do not see.

3.2 Anything that people or programs add between releases survives a release and a rollback.

3.3 Logs go to /var/log under the site's name. Caches, sessions, part-finished work and logs are not mixed with records.

##### 4 Capacity

4.1 The planning date is 31 December of the current year. On the planning date no volume is more than 80 percent full, with the year's expected growth counted.

4.2 On the planning date no directory has more than 10,000 direct entries. The agent backup and the NAS both walk directories in memory, and we have had two failed nights because of this (INC-3371, INC-3498).

##### 5 Backup

5.1 The agent takes a list of include roots for each server, four at most. It takes no exclude patterns. Whatever is under an include root is backed up every night.

5.2 The agent does not follow symbolic links. It stays on the file system (device number) the include root is on.

5.3 Records and content are under an include root. Releases, caches, sessions, logs, exports, staging and secrets are not. Secrets are held in the password vault.

5.4 A file is backed up once. Duplicates have cost us the window before.

##### 6 Outside parties

6.1 Every SFTP login is confined with ChrootDirectory and internal-sftp, has no shell, and sees only its own files. Two logins of one organization may share.

6.2 A login without a named sponsor, or not used for twelve months, gets no directory until a sponsor asks for one.

##### 7 Names

7.1 Lower case, digits and hyphens. No spaces, no dates of work, no "old", "new", "final", "backup" or personal names. Names that outside parties depend on are exempt.

7.2 The same thing has the same name in production and staging.

| **Issue** | **Date**   | **Change**                                                  |
|-----------|------------|-------------------------------------------------------------|
| 3         | 2021-03-15 | Agent backup replaces nightly tar                           |
| 4         | 2023-10-02 | 4.2 added after INC-3371                                    |
| 5         | 2025-07-01 | 5.4 and 6.2 added; planning date moved to calendar year end |

## LabStream-file-exchange-revF.pdf

[Open the file](inputs/LabStream-file-exchange-revF.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
LabStream 8.4  File Exchange Interface  rev F  (site TRA-0117)
page 1
LabStream LIMS 8.4
File Exchange Interface, revision F
Site: TRA-0117, Table Rock Analytical Laboratories, Boise, ID. Site license renewed 2025-09-01. Site values are in
bold.
1 Scope
This interface hands finished report sets from LabStream to a customer web server and takes acknowledgements back.
Instrument import, invoicing export and HL7 are described in separate documents.
2 Connection
SFTP protocol version 3 over one session that stays open. Public key login as lims. LabStream opens the session at
service start, and again after a network fault. Files are created without explicit permissions. The server decides them.
3 Remote paths
Paths are absolute, as LabStream sees them after login. They are compiled into the site license file and are not settings.
A license change is a chargeable service with a maintenance window. The next window for this site is 14 September
2026.
Purpose
Path
LabStream does
Upload
/data/reports/incoming/
create, write, delete own part files
Hand-over
/data/reports/ready/
rename into
Acknowledgement
/data/reports/ack/
list, read, delete after reading
Issued reports
/data/reports/issued/
read only, see section 8
4 Sequence for a report set
4.1 Every file of the set is written to the upload path with the suffix .part.
4.2 When all files are complete LabStream sends one SSH_FXP_RENAME for each file, from the upload path to the
hand-over path, dropping the suffix. The index file is renamed last. The receiver may act as soon as it sees the index
file.
4.3 LabStream does not copy. If the server refuses a rename, error LX-411 is raised, the outbound queue stops and all
later sets wait behind it until an operator restarts the service.
4.4 Sets are kept on the LabStream side for 30 days after acknowledgement and can be sent again from the operator
screen.

--- page 2 of 3 ---
LabStream 8.4  File Exchange Interface  rev F  (site TRA-0117)
page 2
5 Files in a set
File
Name
Present
Report
25K0412_R0.pdf
always
EDD
25K0412_R0_EDD.csv
always
Chain of custody
25K0412_R0_COC.pdf
if received on paper
Raw data package, Level IV
25K0412_R0_L4.zip
if ordered; 20 to 900 MB
Index
25K0412_R0_index.xml
always, last
6 Order numbers
Two digits for the year of login, one letter for the month of login (A is January, L is December), four digits that start again
at 0001 each month. One series covers all retention classes. The number never changes. The class is not in the
number.
7 Index file and acknowledgement
<set order="24L3877" revision="1" client="2093">
  <LoggedIn>2024-12-19</LoggedIn>
  <FirstIssued>2025-01-15</FirstIssued>
  <Issued>2025-11-06</Issued>
  <RetentionClass previous="ENV">DWC</RetentionClass>
  <File kind="report">24L3877_R1.pdf</File>
  <File kind="edd">24L3877_R1_EDD.csv</File>
  <File kind="coc">24L3877_R1_COC.pdf</File>
</set>
The receiver writes set_ack.xml to the acknowledgement path. StoredPath is relative to the issued reports path, uses
forward slashes, may have any depth and is at most 180 characters.
<ack set="24L3877_R1">
  <StoredPath>... /24L3877_R1.pdf</StoredPath>
</ack>
8 Amended reports
8.1 First issue is within 60 days of login. An order can be amended for 24 months after first issue. After that LabStream
locks it.
8.2 To amend, LabStream opens the current PDF at the issued reports path followed by the last StoredPath, stamps it
as superseded in its own copy, and issues a new set with the next revision number. The file on the server is not altered
and has to stay.
8.3 If the current PDF cannot be opened the analyst sees LX-420 and the amendment cannot be started.
8.4 An amendment re-issues report, EDD, chain of custody and index. A raw data package is never re-issued.
9 Volumes at this site
2023
2024
2025
Orders logged in
57,606
61,491
65,379
Amended sets
1,618
1,702
1,844
Busiest hour, sets
61
66
72

--- page 3 of 3 ---
LabStream 8.4  File Exchange Interface  rev F  (site TRA-0117)
page 3
10 Error codes
Code
Meaning
Queue
LX-401
login refused
stops
LX-404
remote path not found
stops
LX-411
rename refused
stops
LX-415
write refused or volume full
stops
LX-420
issued report not readable
continues, amendment blocked
LX-431
no acknowledgement in 60 minutes
continues, warning
11 Revision history
Rev
Date
Change
D
2019-04-02
SFTP replaces SMB
E
2022-06-10
Section 8 rewritten
F
2025-09-01
Site license renewal, paths unchanged
```

## QA-014-records-retention.docx

[Open the file](inputs/QA-014-records-retention.docx) · Word document, 38 KB

*Table Rock Analytical Laboratories, Inc. Revision 9 effective 3 March 2025 Owner: O. Welch, QA and Records Manager*

##### 1 Scope

Issued reports in every revision, electronic data deliverables (EDD), chain-of-custody records, index files and raw data packages (Level IV), in electronic form. Instrument files on the LIMS side are covered by QA-015.

##### 2 Retention classes

| **Class** | **Work**                                          | **Keep for** |
|-----------|---------------------------------------------------|--------------|
| DWM       | Drinking water, microbiology                      | 5 years      |
| DWC       | Drinking water, chemistry                         | 10 years     |
| LCR       | Lead and copper                                   | 12 years     |
| ENV       | Wastewater, surface and ground water, soil, waste | 7 years      |
| AG        | Agricultural soil, feed, tissue, irrigation water | 3 years      |

##### 3 How the period runs

3.1 The period runs from the date of the last issued revision of the order. Login date has no bearing on it.

3.2 An order with work in more than one class is kept whole, for the longest period that applies. LabStream works out the class and writes it in the index file. An amendment can move an order to a longer class. It cannot move it to a shorter one.

3.3 A raw data package has the class and the dates of its order.

##### 4 One home

4.1 A record is kept in one place. Server backups and snapshots are not copies for this purpose. A second working copy that outlives the first is a finding (2023 assessment, NC-07).

##### 5 Destruction

5.1 Destruction is authorized on form QA-014-F2. One form names one directory, with its file count and size, and is signed by the QA and Records Manager. Everything under that directory is then destroyed.

5.2 A directory goes on a form only if every order in it has passed its period and none is on hold. Orders are not picked out one by one for destruction.

5.3 Forms are raised by class, once a year, in February and March.

5.4 Until a signed form exists a record is kept, whatever its age. No form has been raised since 2020.

##### 6 Legal hold

6.1 Orders on hold are kept until counsel releases the hold in writing. A hold overrides every period in section 2.

6.2 Holds in force are listed in Appendix A.

##### 7 Other records kept on company servers

Job applications: 2 years, Human Resources only. Invoices: 7 years. Controlled SOPs: current revision plus 5 years, staff only. Client contract pricing: current plus 3 years, not to be disclosed outside the company.

#### Appendix A Holds in force

QA-HOLD-2024-03. Placed 11 October 2024 at the request of counsel. Client 4417, Gem Flats Dairy LLC. The orders listed, whole, every revision, with packages.

| **Order** | **Logged in** | **Class** | **Latest revision** | **Issued** | **Package** |
|-----------|---------------|-----------|---------------------|------------|-------------|
| 19B0233   | 2019-02-02    | ENV       | R0                  | 2019-03-02 | yes         |
| 19B0317   | 2019-02-03    | AG        | R0                  | 2019-02-19 | no          |
| 19C0444   | 2019-03-04    | ENV       | R0                  | 2019-03-18 | yes         |
| 19C0636   | 2019-03-06    | ENV       | R0                  | 2019-04-11 | yes         |
| 19D0457   | 2019-04-04    | DWC       | R0                  | 2019-04-14 | no          |
| 19E2590   | 2019-05-23    | AG        | R0                  | 2019-06-15 | no          |
| 19F0675   | 2019-06-06    | DWC       | R1                  | 2020-09-16 | no          |
| 19F2585   | 2019-06-24    | AG        | R0                  | 2019-07-16 | no          |
| 19I2469   | 2019-09-25    | ENV       | R0                  | 2019-10-29 | yes         |
| 20A0325   | 2020-01-03    | AG        | R0                  | 2020-01-31 | no          |
| 20A0455   | 2020-01-04    | ENV       | R1                  | 2020-11-25 | no          |
| 20B2128   | 2020-02-19    | AG        | R0                  | 2020-03-25 | no          |
| 20D0844   | 2020-04-08    | ENV       | R0                  | 2020-04-20 | no          |
| 20D1896   | 2020-04-19    | AG        | R0                  | 2020-05-09 | no          |
| 20F1689   | 2020-06-16    | AG        | R1                  | 2021-03-16 | no          |
| 20G0506   | 2020-07-05    | ENV       | R1                  | 2020-10-29 | no          |
| 20G2904   | 2020-07-26    | AG        | R0                  | 2020-08-26 | no          |
| 20L1737   | 2020-12-16    | DWC       | R0                  | 2021-01-25 | no          |
| 20L2224   | 2020-12-22    | ENV       | R1                  | 2021-11-15 | yes         |
| 21A0966   | 2021-01-07    | AG        | R0                  | 2021-02-02 | no          |
| 21B0508   | 2021-02-04    | DWC       | R0                  | 2021-03-01 | no          |
| 21C2981   | 2021-03-24    | AG        | R0                  | 2021-04-03 | no          |
| 21D0631   | 2021-04-05    | AG        | R0                  | 2021-05-14 | no          |
| 21E0694   | 2021-05-05    | DWC       | R0                  | 2021-05-31 | no          |
| 21F3158   | 2021-06-24    | ENV       | R1                  | 2023-04-01 | no          |
| 21G2041   | 2021-07-17    | ENV       | R0                  | 2021-08-16 | yes         |
| 21I1652   | 2021-09-13    | ENV       | R0                  | 2021-10-20 | yes         |
| 21K0960   | 2021-11-07    | ENV       | R1                  | 2023-05-30 | yes         |
| 21L0608   | 2021-12-05    | ENV       | R0                  | 2022-01-06 | yes         |
| 21L1104   | 2021-12-08    | ENV       | R0                  | 2021-12-25 | yes         |
| 22B0422   | 2022-02-03    | DWC       | R1                  | 2022-07-24 | no          |
| 22C1027   | 2022-03-08    | ENV       | R0                  | 2022-03-21 | no          |
| 22D2537   | 2022-04-19    | AG        | R0                  | 2022-05-09 | no          |
| 22E0275   | 2022-05-02    | ENV       | R0                  | 2022-05-23 | no          |
| 22E0288   | 2022-05-02    | AG        | R0                  | 2022-06-06 | no          |
| 22I2802   | 2022-09-22    | ENV       | R0                  | 2022-10-12 | yes         |
| 22J3044   | 2022-10-25    | ENV       | R0                  | 2022-12-03 | yes         |
| 22K3046   | 2022-11-23    | AG        | R0                  | 2023-01-03 | no          |

38 orders. Checked against LabStream 6 January 2026, O. Welch.

## RE-trweb02-directories.eml

[Open the file](inputs/RE-trweb02-directories.eml) · email, 6 KB

```
From: Tuan Le <tle@tablerockanalytical.com>
To: Jacqueline Sanders <jsanders@tablerockanalytical.com>
Cc: Marisol Martinez <mmartinez@tablerockanalytical.com>, Opal Welch <owelch@tablerockanalytical.com>, Malia Choi <mchoi@tablerockanalytical.com>, Benjamin Sorensen <bsorensen@tablerockanalytical.com>, Cheryl Jensen <cjensen@tablerockanalytical.com>, Mark Burton <mburton@tablerockanalytical.com>, Edward Mensah <emensah@tablerockanalytical.com>
Date: Fri, 09 Jan 2026 15:47:12 -0700
Subject: RE: trweb02 directories - what does everybody need

All,

Thanks. Everything is below. A few from my side so that they are in one place.

The sizes in the build sheet are what there is. Edward has said no more SAN before the new fiscal year in October, and the 80 percent line in STD-07 is the one the auditors read, so please do not ask me for 82.

I need the backup include list when the tree is handed over. Four lines at most.

The old server is copied across on Saturday 31 January. It is disconnected that weekend and wiped on Friday 27 February. What has not been given a place by then is gone.

nginx, not Apache. I will type the config but somebody else has to tell me the paths.

Tuan

-----Original Message-----
From: Opal Welch
Sent: Friday, January 9, 2026 1:20 PM
Subject: RE: trweb02 directories - what does everybody need

Tuan,

I sign for a directory. I do not sign for a list of files picked out of one. At the moment each year is one heap with all five classes in it, which is why nothing has been destroyed since 2020 and why I have been written up for it. February's forms will be the first from the new server and I want to be able to name the directory on the form and be right about what is in it.

Counsel reminded me again on Tuesday that the Gem Flats orders must not be anywhere near a directory I sign for.

The SOPs under internal-sop are for staff with a login. I replace them through the content login.

Opal

-----Original Message-----
From: Malia Choi
Sent: Friday, January 9, 2026 10:02 AM
Subject: RE: trweb02 directories - what does everybody need

Hi Tuan,

Five years of everything on the fast disk please. When a lender or a water system calls, my people have the 2021 result on the screen while the caller is still talking. I have seen the archive take 40 seconds to wake up and that is not acceptable for us.

Also the forms, the COC blanks, the sample kit sheets and the price lists are ours. We replace them ourselves, most weeks, and last summer a website release put the old COC back for three days. Never again.

The price lists are per client. A client must not see another client's. The portal 5.2 people said they would show each client their own.

Malia

-----Original Message-----
From: Benjamin Sorensen
Sent: Thursday, January 8, 2026 4:31 PM
Subject: RE: trweb02 directories - what does everybody need

LabStream spec attached, rev F. The paths in section 3 are what they are until September. When that queue stops I get the call, at whatever hour it is.

For planning use 2025 plus 7 percent for 2026, for orders and for megabytes both. Bookings support it. I have put the monthly counts in a CSV, straight from the LIMS, by login month.

Analysts amend about 150 orders a month, and the old ones are the ones that come in with a lawyer attached.

Ben

-----Original Message-----
From: Marisol Martinez
Sent: Thursday, January 8, 2026 2:14 PM
Subject: RE: trweb02 directories - what does everybody need

Tuan, for the portal:

One folder per work order with everything in it. Report, EDD, COC, the Level IV package, all revisions. That is how clients think of it and how the screens are laid out. If the path can also be worked out from the order number I can drop storage_key from the documents table, which I would like to.

Downloads October to December, from the portal log, so nobody has to guess:

  reports, EDD and COC files    118,204   of which 97.8 percent for orders logged in 2021 or later
  Level IV packages                 361   of which 14 for orders logged before 2024

5.2 reads every root from .env. See RELEASE-5.2.md in the bundle.

Bulk exports: a client ticks orders, the portal builds a zip, exporter mails the link. Up to 9 GB each, three at a time, kept 24 hours.

For staging we have been pointing at the live files. I know. I can seed staging with about 2 GB of made-up orders.

Marisol

-----Original Message-----
From: Cheryl Jensen
Sent: Thursday, January 8, 2026 11:36 AM
Subject: RE: trweb02 directories - what does everybody need

Tuan,

Marketing needs to go on installing and updating plugins from the WordPress dashboard like today. Waiting for a release for a plugin update is not workable.

Printed addresses that have to go on working: /coc/ (bottle labels), /Forms/ (the 2023 cooler boxes, capital F), /accreditation/ (proposals), /sample-kits/.

Job applications come in through the careers form and HR downloads them from the dashboard.

Cheryl

-----Original Message-----
From: Mark Burton
Sent: Thursday, January 8, 2026 9:50 AM
Subject: RE: trweb02 directories - what does everybody need

Partner list to follow tomorrow, with what each of them really types. Three cannot change anything on their end by the 31st. Please do not break the tablets, Payette are out every day and nobody looks at the error until the cooler is on my dock with no paperwork.

Mark

-----Original Message-----
From: Tuan Le
Sent: Wednesday, January 7, 2026 5:05 PM
To: Jacqueline Sanders; Marisol Martinez; Opal Welch; Malia Choi; Benjamin Sorensen; Cheryl Jensen; Mark Burton
Cc: Edward Mensah
Subject: trweb02 directories - what does everybody need

trweb02 is racked, AlmaLinux 9 is on it and the volumes are mounted and empty. Before anything is copied we need a directory tree that is meant to be one. Tell me what you need from it, by Friday.

Tuan
```

## report-store-monthly.csv

[Open the file](inputs/report-store-monthly.csv) · CSV table, 28 KB

| login\_month | retention\_class | work\_orders | report\_files | report\_mb | packages | package\_mb |
|---|---|---|---|---|---|---|
| 2013-01 | DWM | 1029 | 3143 | 528.6 | 0 | 0.0 |
| 2013-01 | DWC | 300 | 962 | 351.5 | 18 | 547.1 |
| 2013-01 | LCR | 91 | 283 | 72.7 | 4 | 106.0 |
| 2013-01 | ENV | 425 | 1524 | 853.3 | 160 | 6753.2 |
| 2013-01 | AG | 186 | 558 | 118.5 | 0 | 0.0 |
| 2013-02 | DWM | 976 | 2967 | 512.2 | 0 | 0.0 |
| 2013-02 | DWC | 297 | 948 | 338.8 | 17 | 521.6 |
| 2013-02 | LCR | 91 | 281 | 71.8 | 4 | 101.7 |
| 2013-02 | ENV | 434 | 1557 | 872.9 | 156 | 6472.8 |
| 2013-02 | AG | 299 | 896 | 189.6 | 0 | 0.0 |
| 2013-03 | DWM | 1050 | 3193 | 537.8 | 0 | 0.0 |
| 2013-03 | DWC | 339 | 1081 | 395.6 | 21 | 641.4 |
| 2013-03 | LCR | 108 | 336 | 85.6 | 4 | 105.0 |
| 2013-03 | ENV | 531 | 1916 | 1069.5 | 189 | 7873.4 |
| 2013-03 | AG | 478 | 1433 | 305.3 | 0 | 0.0 |
| 2013-04 | DWM | 1110 | 3390 | 568.4 | 0 | 0.0 |
| 2013-04 | DWC | 366 | 1175 | 414.8 | 22 | 694.9 |
| 2013-04 | LCR | 128 | 397 | 103.7 | 5 | 131.1 |
| 2013-04 | ENV | 569 | 2053 | 1128.2 | 202 | 8761.3 |
| 2013-04 | AG | 439 | 1318 | 279.4 | 0 | 0.0 |
| 2013-05 | DWM | 1233 | 3764 | 642.4 | 0 | 0.0 |
| 2013-05 | DWC | 387 | 1238 | 441.0 | 24 | 724.3 |
| 2013-05 | LCR | 145 | 451 | 117.2 | 6 | 152.2 |
| 2013-05 | ENV | 596 | 2143 | 1190.3 | 208 | 8673.5 |
| 2013-05 | AG | 256 | 767 | 164.6 | 0 | 0.0 |
| 2013-06 | DWM | 1379 | 4221 | 720.8 | 0 | 0.0 |
| 2013-06 | DWC | 401 | 1283 | 459.0 | 24 | 758.4 |
| 2013-06 | LCR | 219 | 678 | 175.1 | 9 | 237.7 |
| 2013-06 | ENV | 637 | 2284 | 1282.6 | 233 | 10039.9 |
| 2013-06 | AG | 219 | 658 | 139.3 | 0 | 0.0 |
| 2013-07 | DWM | 1478 | 4509 | 771.3 | 0 | 0.0 |
| 2013-07 | DWC | 409 | 1308 | 476.9 | 24 | 746.2 |
| 2013-07 | LCR | 256 | 791 | 208.1 | 10 | 264.9 |
| 2013-07 | ENV | 638 | 2295 | 1250.8 | 222 | 9376.9 |
| 2013-07 | AG | 220 | 658 | 142.7 | 0 | 0.0 |
| 2013-08 | DWM | 1466 | 4468 | 753.3 | 0 | 0.0 |
| 2013-08 | DWC | 402 | 1284 | 459.1 | 24 | 761.9 |
| 2013-08 | LCR | 252 | 782 | 202.9 | 10 | 262.9 |
| 2013-08 | ENV | 632 | 2269 | 1265.5 | 235 | 9657.1 |
| 2013-08 | AG | 223 | 671 | 140.0 | 0 | 0.0 |
| 2013-09 | DWM | 1321 | 4032 | 688.4 | 0 | 0.0 |
| 2013-09 | DWC | 380 | 1220 | 434.1 | 23 | 713.6 |
| 2013-09 | LCR | 220 | 683 | 177.1 | 9 | 227.5 |
| 2013-09 | ENV | 637 | 2292 | 1272.9 | 219 | 9118.5 |
| 2013-09 | AG | 336 | 1009 | 217.2 | 0 | 0.0 |
| 2013-10 | DWM | 1184 | 3603 | 611.1 | 0 | 0.0 |
| 2013-10 | DWC | 358 | 1150 | 410.7 | 22 | 684.3 |
| 2013-10 | LCR | 129 | 401 | 104.5 | 5 | 128.8 |
| 2013-10 | ENV | 621 | 2233 | 1212.7 | 217 | 9212.5 |
| 2013-10 | AG | 476 | 1425 | 304.0 | 0 | 0.0 |
| 2013-11 | DWM | 1004 | 3068 | 521.0 | 0 | 0.0 |
| 2013-11 | DWC | 320 | 1027 | 374.2 | 19 | 572.3 |
| 2013-11 | LCR | 92 | 285 | 74.6 | 4 | 105.5 |
| 2013-11 | ENV | 497 | 1790 | 972.2 | 180 | 7729.5 |
| 2013-11 | AG | 368 | 1102 | 233.7 | 0 | 0.0 |
| 2013-12 | DWM | 951 | 2894 | 485.8 | 0 | 0.0 |
| 2013-12 | DWC | 297 | 948 | 337.8 | 18 | 564.8 |
| 2013-12 | LCR | 90 | 280 | 71.5 | 4 | 105.7 |
| 2013-12 | ENV | 431 | 1556 | 845.7 | 151 | 6264.0 |

… (721 more rows in the original file)

## sftp-partners.xlsx

[Open the file](inputs/sftp-partners.xlsx) · Excel workbook, 8 KB

**Sheet: Partners**

| SFTP partners on trweb01 - M. Burton - checked with each of them week of 5 January 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Login | Organization | What for | Direction | Files, Q4 2025 | Last login | Can they change their side before 31 Jan? | Their contact | Our sponsor |
| xf-payette | Payette Field Services | COC photos from sampling tablets | in | 1904 | 2025-12-31 | No. Upload is in the tablet firmware, next update is April. | R. Aldecoa | M. Burton |
| xf-canyonag | Canyon Ag Consulting | sample login sheets, CSV | in | 96 | 2025-12-23 | No. One-man shop, script written by a nephew who has moved to Spokane. | D. Pruitt | M. Burton |
| xf-stdw | State drinking water program | nightly compliance EDD | out | 92 | 2026-01-05 | No. State change board, 90 days. | duty desk | O. Welch |
| xf-lbws-a | Lower Boise Watershed Samplers | field sheets | in and out | 118 | 2025-12-30 | Yes | K. Ostrander | M. Burton |
| xf-lbws-b | Lower Boise Watershed Samplers | field sheets, night crew | in and out | 94 | 2025-12-30 | Yes | K. Ostrander | M. Burton |
| xf-highdes | High Desert Environmental | COC scans | in | 301 | 2025-12-30 | Yes, a day's notice | J. Whitlow | M. Burton |
| xf-oldtrail | Old Trail Engineering | bulk result sets, about 1 GB a month | out | 54 | 2025-12-29 | Yes | P. Anand | M. Choi |
| xf-magicv | Magic Valley Soil Services | login sheets | in | 77 | 2025-12-19 | Yes | S. Reyes | M. Burton |
| xf-gemline | Gemline Courier | pickup manifests | in | 402 | 2025-12-31 | Yes, if we write the line for them | dispatch | M. Burton |
| xf-simcoe | Simcoe Creek Irrigation District | COC scans | in | 0 | 2021-08-24 | ? | left 2022 | none |
| xf-test |   |   |   | 0 | 2019-02-27 |   |   | none |

**Sheet: Their scripts**

| Login | Commands as sent to us by the partner | Remarks |
|---|---|---|
| xf-payette | open sftp://xf-payette@sftp.tablerockanalytical.com<br>put COC\_{device}\_{yyyymmdd\_hhmmss}.jpg<br>close | There is no cd. The file goes wherever the login lands. Firmware shows "upload failed" to the sampler if the put is refused. |
| xf-canyonag | cd /home/xf-canyonag/drop<br>put login\_\*.csv<br>bye | Checks nothing. Would not notice a failure. |
| xf-stdw | lcd D:\\intake\\tablerock<br>cd /edd/outbound<br>mget \*.xml<br>bye | 04:00 daily. Read only by agreement, they must not be able to remove a file. They take every file, every night, and discard what they have. |
| xf-lbws-a | cd /data/share/lbws<br>put fs\_\*.xlsx<br>get fs\_\*\_signed.xlsx | Both crews open, replace and delete each other's sheets. That is how they want it. |
| xf-lbws-b | cd /data/share/lbws<br>get fs\_\*.xlsx<br>put fs\_\*\_signed.xlsx<br>rm fs\_\*\_draft.xlsx |   |
| xf-highdes | cd inbound/coc<br>put \*.pdf |   |
| xf-oldtrail | cd out<br>get \*.zip<br>rm \*.zip | They remove what they have taken. We rely on that, nothing else clears it. |
| xf-magicv | cd in<br>put sheet.tmp<br>rename sheet.tmp sheet\_{date}.csv |   |
| xf-gemline | cd manifests<br>put \*.txt |   |

## trweb01-config-bundle.txt

[Open the file](inputs/trweb01-config-bundle.txt) · text, 9 KB

```
# trweb01.tablerockanalytical.com  -  config bundle
# CentOS Linux release 7.9.2009 (Core)   httpd-2.4.6   mod_php (php 7.4 remi)
# collected 2026-01-05 by tle with:  for f in $(cat list); do echo "===== $f"; cat $f; done
# secrets replaced with ######## before this left the server

===== /etc/httpd/conf.d/00-global.conf
ServerTokens Prod
ServerSignature Off
Timeout 600
KeepAlive On
<Directory />
    AllowOverride All
    Require all denied
</Directory>
<Directory "/var/www/html">
    Options FollowSymLinks Indexes
    AllowOverride All
    Require all granted
</Directory>
<FilesMatch "^\.ht">
    Require all denied
</FilesMatch>

===== /etc/httpd/conf.d/10-www.conf
<VirtualHost *:80>
    ServerName  www.tablerockanalytical.com
    ServerAlias tablerockanalytical.com
    # labels on the 250 mL and 1 L bottles carry http://www.tablerockanalytical.com/coc/ as a QR
    # do not force https on /coc/ - old tablets in the field do not have current roots   (mb 2022-03)
    RewriteEngine On
    RewriteCond %{REQUEST_URI} !^/coc/
    RewriteRule ^ https://www.tablerockanalytical.com%{REQUEST_URI} [R=301,L]
    DocumentRoot /var/www/html/www
</VirtualHost>
<VirtualHost *:443>
    ServerName  www.tablerockanalytical.com
    ServerAlias tablerockanalytical.com
    DocumentRoot /var/www/html/www
    SSLEngine on
    SSLCertificateFile    /var/www/ssl/www.tablerockanalytical.com.crt
    SSLCertificateKeyFile /var/www/ssl/www.tablerockanalytical.com.key
    ErrorLog  logs/www-error_log
    CustomLog logs/www-access_log combined
    php_value upload_max_filesize 64M
</VirtualHost>

===== /etc/httpd/conf.d/20-portal.conf
<VirtualHost *:443>
    ServerName portal.tablerockanalytical.com
    DocumentRoot /var/www/html/portal/public
    SSLEngine on
    SSLCertificateFile    /var/www/ssl/portal.tablerockanalytical.com.crt
    SSLCertificateKeyFile /var/www/ssl/portal.tablerockanalytical.com.key
    # 2016: report mails link straight to the PDF, e.g. /reports/2016/16C0188_R0.pdf
    # served through the public/reports symlink, see ticket WEB-212
    Alias /exports /tmp/portal-exports
    <Directory /tmp/portal-exports>
        Options -Indexes
        Require all granted
    </Directory>
    <Directory /data/reports>
        Options -Indexes
        Require all granted
    </Directory>
    ErrorLog  logs/portal-error_log
    CustomLog logs/portal-access_log combined
    php_value memory_limit 1024M
</VirtualHost>

===== /etc/httpd/conf.d/30-edd.conf
<VirtualHost *:80>
    ServerName edd.tablerockanalytical.com
    DocumentRoot /var/www/html/edd
    # consultants' loaders fetch the XSD by full URL: /v1/... /v2/... /v3/... and /current/...
    ErrorLog  logs/edd-error_log
    CustomLog logs/edd-access_log combined
</VirtualHost>
<VirtualHost *:443>
    ServerName edd.tablerockanalytical.com
    DocumentRoot /var/www/html/edd
    SSLEngine on
    SSLCertificateFile    /var/www/ssl/edd.tablerockanalytical.com.crt
    SSLCertificateKeyFile /var/www/ssl/edd.tablerockanalytical.com.key
</VirtualHost>

===== /etc/httpd/conf.d/90-staging.conf
<VirtualHost *:443>
    ServerName staging-www.tablerockanalytical.com
    DocumentRoot /var/www/html/staging/www
    SSLEngine on
    SSLCertificateFile    /var/www/ssl/staging.crt
    SSLCertificateKeyFile /var/www/ssl/staging.key
</VirtualHost>
<VirtualHost *:443>
    ServerName staging-portal.tablerockanalytical.com
    DocumentRoot /var/www/html/staging/portal/public
    SSLEngine on
    SSLCertificateFile    /var/www/ssl/staging.crt
    SSLCertificateKeyFile /var/www/ssl/staging.key
</VirtualHost>

===== /var/www/html/www/.htaccess
# BEGIN WordPress
<IfModule mod_rewrite.c>
RewriteEngine On
RewriteBase /
RewriteRule ^index\.php$ - [L]
RewriteCond %{REQUEST_FILENAME} !-f
RewriteCond %{REQUEST_FILENAME} !-d
RewriteRule . /index.php [L]
</IfModule>
# END WordPress
Redirect 301 /bottle-orders /sample-kits/
Redirect 301 /certifications /accreditation/

===== /var/www/html/www/.gitignore
/wp-config.php
/wp-content/uploads/
/wp-content/cache/
/wp-content/upgrade/
/forms/
/Forms
/coc/
/accreditation/
/sample-kits/
/internal-sop/
/old/
/_backup_2019/
*.sql.gz

===== /var/www/html/www/wp-content/uploads/.htaccess
php_flag engine off
<FilesMatch "\.(php|phtml|phar)$">
    Require all denied
</FilesMatch>

===== /var/www/html/www/wp-content/uploads/careers-applications/.htaccess
# BEGIN Gravity Forms
Order Deny,Allow
Deny from all
Allow from 10.20.4.0/24
# END Gravity Forms

===== /var/www/html/www/internal-sop/.htaccess
AuthType Basic
AuthName "Table Rock staff"
AuthUserFile /var/www/html/.htpasswd-staff
Require valid-user

===== /var/www/html/portal/public/.htaccess
<IfModule mod_rewrite.c>
    RewriteEngine On
    RewriteCond %{REQUEST_FILENAME} !-d
    RewriteCond %{REQUEST_FILENAME} !-f
    RewriteRule ^ index.php [L]
</IfModule>

===== /var/www/html/portal/public/pricing/.htaccess
Require ip 10.20.0.0/16

===== /var/www/html/edd/.htaccess
Header set Access-Control-Allow-Origin "*"
ExpiresActive On
ExpiresByType application/xml "access plus 1 day"

===== /var/www/html/staging/.htaccess
Require ip 10.20.0.0/16

===== /etc/systemd/system/httpd.service.d/override.conf
[Service]
PrivateTmp=false
LimitNOFILE=16384

===== /etc/cron.d/portal
SHELL=/bin/bash
MAILTO=webdev@tablerockanalytical.com
*/5  * * * *  apache    /usr/local/bin/ingest-reports.sh
*/2  * * * *  exporter  /usr/local/bin/send-exports.sh
17   * * * *  exporter  find /tmp/portal-exports -type f -mmin +1440 -delete
40   1 * * *  apache    /usr/local/bin/build-state-edd.sh
12   3 * * 0  apache    /usr/local/bin/rotate-ack.sh
*    * * * *  apache    cd /var/www/html/portal && php artisan schedule:run >> /dev/null 2>&1

===== /etc/cron.d/nightly-tar
30 0 * * *  root  /usr/local/bin/nightly-tar.sh     # superseded by agent backup 2021, never switched off

===== /usr/local/bin/ingest-reports.sh
#!/bin/bash
# picks up finished sets from LabStream and files them by login year
R=/data/reports
for x in $R/ready/*_index.xml; do
  [ -e "$x" ] || exit 0
  b=$(basename "$x" _index.xml); o=${b%%_*}; y=20${o:0:2}
  mv $R/ready/${b}.pdf $R/ready/${b}_EDD.csv $R/ready/${b}_COC.pdf $R/$y/ 2>/dev/null
  [ -e $R/ready/${b}_L4.zip ] && mv $R/ready/${b}_L4.zip /data/packages/$y/
  mv "$x" $R/$y/
  echo "<ack set=\"$b\"><StoredPath>$y/$b.pdf</StoredPath></ack>" > $R/ack/${b}_ack.xml
done

===== /usr/local/bin/send-exports.sh
#!/bin/bash
# portal writes <token>.zip plus <token>.to (recipient) when an export finishes
cd /tmp/portal-exports || exit 1
for t in *.to; do
  [ -e "$t" ] || exit 0
  k=${t%.to}; [ -s "$k.zip" ] || continue
  /usr/local/bin/mail-export-link "$(cat $t)" "https://portal.tablerockanalytical.com/exports/$k.zip" && rm -f "$t"
done

===== /usr/local/bin/build-state-edd.sh
#!/bin/bash
# nightly compliance EDD for the state program; they collect from /edd/outbound at 04:00
cd /var/www/html/portal && php artisan edd:state --out=/data/edd-out/state
find /data/edd-out/state -name '*.xml' -mtime +400 -delete

===== /var/www/html/portal/.env   (path and store keys only)
APP_ENV=production
APP_URL=https://portal.tablerockanalytical.com
SESSION_DRIVER=file
CACHE_DRIVER=file
FILESYSTEM_DISK=local
REPORTS_ROOT=/data/reports
PACKAGES_ROOT=/data/packages
COC_UPLOAD_ROOT=/var/www/html/portal/storage/app/coc-uploads
INVOICE_ROOT=/var/www/html/portal/storage/app/invoices
PRICING_ROOT=/var/www/html/portal/public/pricing
EXPORT_TMP=/tmp/portal-exports
EXPORT_KEEP_HOURS=24
EXPORT_MAX_CONCURRENT=3
EXPORT_MAX_GB=9
DB_HOST=db02.tablerockanalytical.com
DB_PASSWORD=########
MAIL_PASSWORD=########

===== /var/www/html/staging/portal/.env   (path and store keys only)
APP_ENV=staging
APP_URL=https://staging-portal.tablerockanalytical.com
REPORTS_ROOT=/data/reports
PACKAGES_ROOT=/data/packages
EXPORT_TMP=/tmp/portal-exports
DB_HOST=db02.tablerockanalytical.com
DB_DATABASE=portal_staging
DB_PASSWORD=########

===== /var/www/html/portal/docs/RELEASE-5.2.md   (portal 5.2, ships with trweb02)
 * Every root is an .env key. Separate keys per store and per tier:
     STORE_REPORTS_ROOT, STORE_REPORTS_ARCHIVE_ROOT, STORE_PACKAGES_ROOT, STORE_PACKAGES_ARCHIVE_ROOT,
     COC_UPLOAD_ROOT, INVOICE_ROOT, PRICING_ROOT, EXPORT_ROOT, STATE_EDD_ROOT, LIMS_DROP_ROOT
 * documents table carries storage_root (which key) and storage_key (path below it). Nothing in the
   application assumes a depth or a naming pattern. `php artisan documents:rekey map.csv` updates both in bulk.
 * Downloads: the app checks the login, then answers with X-Accel-Redirect. The web server sends the file.
   Needs one internal location per root. Old mail links (/reports/2016/16C0188_R0.pdf) resolve by file name
   in the application, so /reports/ must reach index.php and must not exist on disk under public/.
 * `php artisan ingest:reports` replaces ingest-reports.sh. Runs as the portal account. Reads the index XML,
   creates the order's directory, rename()s the set out of LIMS_DROP_ROOT/ready into the store, writes the ack.
 * documents also has retention_class, last_issued_on and legal_hold, filled from the index XML and by Records.

===== /etc/ssh/sshd_config   (tail)
Subsystem sftp /usr/libexec/openssh/sftp-server
PasswordAuthentication no
AllowUsers tle deploy lims xf-*
# no Match blocks

===== /etc/fstab
/dev/mapper/vg0-root   /         xfs   defaults          0 0
/dev/mapper/vg0-data   /data     xfs   defaults,noatime  0 0
/dev/mapper/vg0-bk     /backup   xfs   defaults          0 0
```

## trweb01-inventory-20251231.csv

[Open the file](inputs/trweb01-inventory-20251231.csv) · CSV table, 13 KB

| item | path | type | mode | owner | group | files\_direct\_and\_below | size\_mb | newest\_file | link\_target |
|---|---|---|---|---|---|---|---|---|---|
| D001 | /var/www/html | d | 0755 | root | root | 3 | 0.1 | 2022-06-14 |   |
| D002 | /var/www/html/index.html | f | 0644 | root | root | 1 | 0.1 | 2016-02-09 |   |
| D003 | /var/www/html/.htpasswd-staff | f | 0644 | root | root | 1 | 0.1 | 2024-09-30 |   |
| D004 | /var/www/html/www | d | 0775 | apache | webdev | 21 | 1.4 | 2025-12-03 |   |
| D005 | /var/www/html/www/.htaccess | f | 0644 | apache | webdev | 1 | 0.1 | 2024-05-20 |   |
| D006 | /var/www/html/www/wp-config.php | f | 0644 | apache | webdev | 1 | 0.1 | 2023-04-11 |   |
| D007 | /var/www/html/www/wp-config.php.bak-20230411 | f | 0644 | apache | webdev | 1 | 0.1 | 2023-04-11 |   |
| D008 | /var/www/html/www/phpinfo.php | f | 0644 | apache | webdev | 1 | 0.1 | 2018-10-02 |   |
| D009 | /var/www/html/www/robots.txt | f | 0644 | apache | webdev | 1 | 0.1 | 2022-01-19 |   |
| D010 | /var/www/html/www/favicon.ico | f | 0644 | apache | webdev | 1 | 0.1 | 2021-03-08 |   |
| D011 | /var/www/html/www/google7c1e0b52d9aa.html | f | 0644 | apache | webdev | 1 | 0.1 | 2019-07-15 |   |
| D012 | /var/www/html/www/.gitignore | f | 0644 | apache | webdev | 1 | 0.1 | 2024-05-20 |   |
| D013 | /var/www/html/www/.git | d | 0775 | tle | webdev | 4120 | 212.4 | 2025-12-03 |   |
| D014 | /var/www/html/www/wp-admin | d | 0755 | apache | apache | 872 | 9.6 | 2025-12-03 |   |
| D015 | /var/www/html/www/wp-includes | d | 0755 | apache | apache | 1488 | 54.8 | 2025-12-03 |   |
| D016 | /var/www/html/www/wp-content | d | 0775 | apache | webdev | 3 | 0.1 | 2025-12-03 |   |
| D017 | /var/www/html/www/wp-content/mu-plugins | d | 0755 | apache | webdev | 3 | 0.1 | 2024-05-20 |   |
| D018 | /var/www/html/www/wp-content/themes/tablerock2021 | d | 0755 | apache | webdev | 214 | 18.3 | 2025-11-18 |   |
| D019 | /var/www/html/www/wp-content/themes/tablerock2015 | d | 0755 | apache | webdev | 301 | 22.7 | 2021-03-08 |   |
| D020 | /var/www/html/www/wp-content/themes/twentytwentyfour | d | 0755 | apache | webdev | 118 | 6.1 | 2025-12-03 |   |
| D021 | /var/www/html/www/wp-content/plugins/advanced-custom-fields-pro | d | 0755 | apache | apache | 612 | 8.8 | 2025-11-30 |   |
| D022 | /var/www/html/www/wp-content/plugins/akismet | d | 0755 | apache | apache | 70 | 0.5 | 2025-11-12 |   |
| D023 | /var/www/html/www/wp-content/plugins/classic-editor | d | 0755 | apache | apache | 6 | 0.1 | 2025-04-22 |   |
| D024 | /var/www/html/www/wp-content/plugins/contact-form-7 | d | 0755 | apache | apache | 182 | 1.1 | 2025-12-01 |   |
| D025 | /var/www/html/www/wp-content/plugins/duplicate-page | d | 0755 | apache | apache | 22 | 0.3 | 2024-08-13 |   |
| D026 | /var/www/html/www/wp-content/plugins/enable-media-replace | d | 0755 | apache | apache | 96 | 0.9 | 2025-10-08 |   |
| D027 | /var/www/html/www/wp-content/plugins/gravityforms | d | 0755 | apache | apache | 905 | 14.2 | 2025-12-02 |   |
| D028 | /var/www/html/www/wp-content/plugins/redirection | d | 0755 | apache | apache | 301 | 3.4 | 2025-11-25 |   |
| D029 | /var/www/html/www/wp-content/plugins/safe-svg | d | 0755 | apache | apache | 48 | 0.3 | 2025-08-06 |   |
| D030 | /var/www/html/www/wp-content/plugins/wordpress-seo | d | 0755 | apache | apache | 1904 | 31.7 | 2025-12-03 |   |
| D031 | /var/www/html/www/wp-content/plugins/wp-mail-smtp | d | 0755 | apache | apache | 1377 | 17.9 | 2025-11-19 |   |
| D032 | /var/www/html/www/wp-content/plugins/wp-super-cache | d | 0755 | apache | apache | 172 | 1.5 | 2025-09-29 |   |
| D033 | /var/www/html/www/wp-content/plugins/hello-dolly-old | d | 0755 | apache | apache | 3 | 0.1 | 2016-02-09 |   |
| D034 | /var/www/html/www/wp-content/plugins/revslider.disabled | d | 0755 | apache | apache | 2210 | 41.0 | 2019-07-15 |   |
| D035 | /var/www/html/www/wp-content/languages | d | 0755 | apache | apache | 12 | 1.9 | 2025-12-03 |   |
| D036 | /var/www/html/www/wp-content/upgrade | d | 0755 | apache | apache | 0 | 0 | 2025-12-03 |   |
| D037 | /var/www/html/www/wp-content/cache | d | 0755 | apache | apache | 18211 | 1390.2 | 2025-12-31 |   |
| D038 | /var/www/html/www/wp-content/uploads | d | 0775 | apache | webdev | 2 | 0.1 | 2025-12-30 |   |
| D039 | /var/www/html/www/wp-content/uploads/.htaccess | f | 0644 | apache | webdev | 1 | 0.1 | 2020-11-04 |   |
| D040 | /var/www/html/www/wp-content/uploads/2013 | d | 0775 | apache | webdev | 1163 | 610.6 | 2013-12-18 |   |
| D041 | /var/www/html/www/wp-content/uploads/2014 | d | 0775 | apache | webdev | 1411 | 740.7 | 2014-12-19 |   |
| D042 | /var/www/html/www/wp-content/uploads/2015 | d | 0775 | apache | webdev | 1725 | 905.8 | 2015-12-20 |   |
| D043 | /var/www/html/www/wp-content/uploads/2016 | d | 0775 | apache | webdev | 2242 | 1180.0 | 2016-12-21 |   |
| D044 | /var/www/html/www/wp-content/uploads/2017 | d | 0775 | apache | webdev | 2775 | 1460.1 | 2017-12-22 |   |
| D045 | /var/www/html/www/wp-content/uploads/2018 | d | 0775 | apache | webdev | 3080 | 1620.2 | 2018-12-23 |   |
| D046 | /var/www/html/www/wp-content/uploads/2019 | d | 0775 | apache | webdev | 3822 | 2010.3 | 2019-12-24 |   |
| D047 | /var/www/html/www/wp-content/uploads/2020 | d | 0775 | apache | webdev | 4260 | 2240.4 | 2020-12-25 |   |
| D048 | /var/www/html/www/wp-content/uploads/2021 | d | 0775 | apache | webdev | 5458 | 2870.5 | 2021-12-26 |   |
| D049 | /var/www/html/www/wp-content/uploads/2022 | d | 0775 | apache | webdev | 5934 | 3120.6 | 2022-12-27 |   |
| D050 | /var/www/html/www/wp-content/uploads/2023 | d | 0775 | apache | webdev | 6612 | 3480.7 | 2023-12-28 |   |
| D051 | /var/www/html/www/wp-content/uploads/2024 | d | 0775 | apache | webdev | 7696 | 4050.8 | 2024-12-18 |   |
| D052 | /var/www/html/www/wp-content/uploads/2025 | d | 0775 | apache | webdev | 8191 | 4310.0 | 2025-12-19 |   |
| D053 | /var/www/html/www/wp-content/uploads/careers-applications | d | 0755 | apache | apache | 1914 | 1083.6 | 2025-12-29 |   |
| D054 | /var/www/html/www/wp-content/uploads/careers-applications/.htaccess | f | 0644 | apache | apache | 1 | 0.1 | 2020-11-04 |   |
| D055 | /var/www/html/www/wp-content/uploads/gravity\_forms-tmp | d | 0755 | apache | apache | 37 | 88.0 | 2025-12-29 |   |
| D056 | /var/www/html/www/wp-content/uploads/wpseo | d | 0755 | apache | apache | 4 | 0.2 | 2025-12-03 |   |
| D057 | /var/www/html/www/forms | d | 0775 | mchoi | clientsvc | 64 | 188.3 | 2025-12-19 |   |
| D058 | /var/www/html/www/Forms | l | 0777 | root | root |   |   |   | forms |
| D059 | /var/www/html/www/coc | d | 0775 | mchoi | clientsvc | 22 | 61.9 | 2025-12-11 |   |

… (113 more rows in the original file)

## trweb02-build-sheet.xlsx

[Open the file](inputs/trweb02-build-sheet.xlsx) · Excel workbook, 10 KB

**Sheet: Volumes**

| trweb02.tablerockanalytical.com - build sheet   rev 4   2026-01-08   T. Le |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Sizes are decimal (1 GB = 1,000 MB) as formatted and usable. |   |   |   |   |   |   |
| Mount | Size GB | Type | Backing | Mount options | State 2026-01-08 | Notes |
| / | 40 | xfs | local NVMe mirror | defaults | OS installed, 9 GB used |   |
| /var | 40 | xfs | local NVMe mirror | defaults,nodev | empty apart from packages |   |
| /var/log | 30 | xfs | local NVMe mirror | defaults,nodev,nosuid,noexec | empty | rotated daily, 60 days kept |
| /tmp | 4 | tmpfs | memory | defaults,nodev,nosuid,noexec |   |   |
| /srv/www | 60 | xfs | local NVMe mirror | defaults,nodev,nosuid | mounted, empty, root:root 0755 | Not in any backup job. Rebuilt from GitLab. |
| /srv/data | 1500 | xfs | SAN LUN 14, SSD tier | defaults,nodev,nosuid,noexec,noatime | mounted, empty, root:root 0755 | Agent backup nightly |
| /srv/archive | 3000 | nfs4 | nas02:/export/trweb-archive, 7.2k tier | rw,hard,vers=4.1,sec=sys,nodev,nosuid,noexec | mounted, empty, 2040:2200 2750 | Export options: rw,root\_squash. POSIX ACLs not offered on this export. Snapshots on the NAS, so no agent backup. |

**Sheet: Accounts**

| All logins below already exist on trweb02 and on the test box. No new logins without a ticket. |   |   |   |   |   |
|---|---|---|---|---|---|
| Login | UID | Primary group (GID) | Shell | Used by | Notes |
| nginx | 991 | nginx (991) | nologin | nginx workers | package default |
| deploy | 2001 | deploy (2001) | bash | GitLab runner, both production and staging jobs | keeps five releases per site |
| corpweb | 2010 | corpweb (2010) | nologin | php-fpm pool, www |   |
| portal | 2011 | portal (2011) | nologin | php-fpm pool, portal; portal cron and ingest |   |
| corpweb-stg | 2020 | corpweb-stg (2020) | nologin | php-fpm pool, staging-www |   |
| portal-stg | 2021 | portal-stg (2021) | nologin | php-fpm pool, staging-portal |   |
| lims | 2030 | lims (2030) | nologin | LabStream SFTP | key from LabStream installed |
| exporter | 2032 | exporter (2032) | nologin | send-exports and the export clean-up cron |   |
| trarchive | 2040 | records (2200) | nologin | archive mover; owns the top of /srv/archive | uid agreed with storage, matches nas02 |
| content | 2045 | content (2045) | nologin | SFTP for Client Services and Marketing to replace published PDFs | Choi, Jensen and Welch share it |
| xf-payette | 2101 | xf-payette (2101) | nologin | partner SFTP |   |
| xf-canyonag | 2102 | xf-canyonag (2102) | nologin | partner SFTP |   |
| xf-stdw | 2103 | xf-stdw (2103) | nologin | partner SFTP |   |
| xf-lbws-a | 2104 | xf-lbws-a (2104) | nologin | partner SFTP |   |
| xf-lbws-b | 2105 | xf-lbws-b (2105) | nologin | partner SFTP |   |
| xf-highdes | 2106 | xf-highdes (2106) | nologin | partner SFTP |   |
| xf-oldtrail | 2107 | xf-oldtrail (2107) | nologin | partner SFTP |   |
| xf-magicv | 2108 | xf-magicv (2108) | nologin | partner SFTP |   |
| xf-gemline | 2109 | xf-gemline (2109) | nologin | partner SFTP |   |
| xf-simcoe | 2110 | xf-simcoe (2110) | nologin | partner SFTP | created from the old passwd file |
| xf-test | 2111 | xf-test (2111) | nologin | partner SFTP | created from the old passwd file |

**Sheet: Groups**

| GID 2300-2349 is free for this server. The build script may create groups in that range and may add existing logins to groups. |   |   |   |
|---|---|---|---|
| Group | GID | Members today | Notes |
| records | 2200 | none (primary group of trarchive) | Number agreed with storage so that it means the same on nas02 |
| webdev | 2201 | tle | Developers. No write access on trweb02. |
| sftp-only | 2202 | none | For the sshd Match block if wanted |

**Sheet: Services**

| Service | Package | State | Notes |
|---|---|---|---|
| OS | AlmaLinux 9.5 | installed | firewalld, chrony, agent backup installed |
| Web | nginx 1.26 (AppStream module) | stock unit, no drop-ins | replaces httpd. httpd is not installed. |
| PHP | php-fpm 8.3 (AppStream module) | stock unit, no drop-ins | one pool per site, pool files to be written |
| SSH | OpenSSH 8.7p1 | stock | internal-sftp for every lims and xf- login |
| SELinux | selinux-policy-targeted | Enforcing | Stays enforcing. All booleans at package default, no local fcontext rules. |
| Database | none |   | MySQL stays on db02 |
| TLS |   |   | certificates re-issued into /etc/pki/nginx, nothing copied from /var/www/ssl |
| Test box | trtest09, AlmaLinux 9.5 | up | same logins and groups. /srv is an ordinary directory there, SELinux permissive, no NFS. |
