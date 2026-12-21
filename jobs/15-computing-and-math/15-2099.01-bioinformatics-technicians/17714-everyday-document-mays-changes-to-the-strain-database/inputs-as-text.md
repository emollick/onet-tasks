# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## StrainDB\_change\_notice\_2026-04.docx

[Open the file](inputs/StrainDB_change_notice_2026-04.docx) · Word document, 36 KB

**To:** everyone who uses StrainDB**  
From:** Linh Knight, bioinformatics**  
Date:** May 4, 2026**  
Database version:** 4.2.3 (was 4.2.2)

#### What you need to do

- **If you query assemblies yourself,** add "WHERE is_current" to the query. From now on a strain can have more than one assembly, and without the filter you will get all of them.

Nothing else needs action. If you only use the front end, everything works as before.

#### What changed

- **New strains.** TB-0400 to TB-0411 are in, with assemblies. No MIC results yet.

- **Strain summary.** Each strain now shows once in v_strain_summary, with its current assembly.

- **Deposit number.** TB-0388 now has one, so it shows in the label list.

- **MIC results.** Panels for 10 more strains were added on April 23.

#### Known problems

- **TB-0288 and TB-0231** may be the same strain under two numbers. Until we know, please check with me before starting work on either one.

#### Questions

Write to straindb@tbfmicrobials.com. The full list of changes is in the StrainDB database record, CHG-26-014 to CHG-26-017.

## StrainDB\_database\_record\_2026.xlsx

[Open the file](inputs/StrainDB_database_record_2026.xlsx) · Excel workbook, 21 KB

**Sheet: Read Me**

- StrainDB database record 2026
- Tierra Blanca Feed Microbials, Amarillo, TX
- Database: straindb (PostgreSQL 16) on tbf-data1
- Current version: 4.2.3
- Record complete to: 2026-04-30
- Kept by: Linh Knight
- Reviewed by: Jacqueline Drummond, Quality, first Friday of each month
- What goes in the Change Log
- 1. Every change to the structure: tables, columns, types, constraints, views, indexes, and who can read or edit.
- 2. Every batch of data that adds or edits 10 or more records at once.
- 3. Any edit to a controlled field, even a single one. Controlled fields are strain\_id, organism\_id, status, deposit\_no and merged\_into in the strain table.
- 4. Ordinary single edits made in the front end (notes, freezer moves, source details, tester names) are not logged here. The audit\_log table keeps them.
- How to write an entry
- One entry for each change, numbered CHG-yy-nnn in the order the changes went live. A ticket that needed both a structure change and a data change is one entry.
- Records affected: count records, not audit lines, by table, and say whether they were added or edited. Count a record once even if the change touched several of its columns. Write "none" for a structure-only change.
- Ticket: the SDB number. If there was no ticket write "none" and say under Why who asked.
- Approved by: Deepa Tesfaye for structure, access and batch loads. Jacqueline Drummond for controlled fields and merges.
- Backup to go back to: the dump taken just before the change, or the last nightly if there was none.
- Version after: goes up with each numbered script. Data fixes, grants and indexes run by hand do not change it.
- Effect on users: what someone who queries the database or uses the views will notice. Write "none" if nothing.
- Problem Log
- Anything that went wrong with the database, its data, its files or its backups, whether or not it led to a change. Numbered PRB-yy-nnn in the order found. Update the same row when a problem is fixed; do not add a second one. Status is Open or Closed.
- Data Dictionary, Views and Indexes, Access
- These three tabs always describe the database as it is now. When a change goes live, add the new columns or objects, correct the ones that changed, and put the CHG number under Last change.
- Last change is for changes to the structure or meaning of a column. Data fixes do not count.
- Dropped columns stay in the list with Status "Dropped in x.y.z" so that old queries can be traced. Everything else is "In use".

**Sheet: Change Log**

| Change Log 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change no. | Date live | Ticket | Type | Tables / objects | What changed | Why | Records affected | Requested by | Approved by | Made by | Script or source | Backup to go back to | Version after | Effect on users | Related problem |
| CHG-26-001 | 2026-01-08 | SDB-172 | Data load | strain, assembly | Added 11 isolates, TB-0379 to TB-0389, with their first assemblies. | December isolation round, Castro County wheatlage and Randall County pens. | strain 11 added; assembly 11 added | Chidi Welch | Deepa Tesfaye | Linh Knight | intake\_load.py batch 2026-01 | nightly 2026-01-07 | 4.1.1 | 11 new strains in searches. No MIC results yet. |   |
| CHG-26-002 | 2026-01-15 | SDB-174 | Structure and data | assembly | Added column sha256 char(64) and filled it from the FASTA files on /data/assemblies. | Gives the weekly file check something to compare with. | assembly 180 edited | Linh Knight | Deepa Tesfaye | Linh Knight | 4.1.2\_assembly\_sha256.sql | straindb\_20260115\_1722.dump | 4.1.2 | none |   |
| CHG-26-003 | 2026-01-20 | SDB-175 | Controlled field | strain | deposit\_no entered for TB-0302 (NRRL B-67950) and TB-0317 (NRRL B-68802). | Deposit receipts came back from the culture collection on 16 January. | strain 2 edited | Miguel Tidwell | Jacqueline Drummond | Linh Knight | fix\_SDB-175\_deposit.sql | nightly 2026-01-19 | 4.1.2 | Both strains now show in v\_label\_strains. |   |
| CHG-26-004 | 2026-01-29 | SDB-178 | Structure | strain | Added column merged\_into varchar(8), foreign key to strain. Added "merged" to the values ck\_strain\_status allows. | Until now a duplicate strain could only be marked discontinued, which lost the link to the one we kept. | none | Linh Knight | Deepa Tesfaye | Linh Knight | 4.1.3\_merged\_into.sql | straindb\_20260129\_1719.dump | 4.1.3 | Filters on status need to expect "merged" as a fourth value. |   |
| CHG-26-005 | 2026-01-30 | SDB-179 | Controlled field | strain, mic\_result | Merged TB-0340 into TB-0117. MIC results moved to TB-0117. TB-0340 set to status merged, merged\_into TB-0117, and its freezer location cleared. | 16S and API profile identical and both came from the same plate. TB-0117 is the older number. | strain 1 edited; mic\_result 9 edited | Chidi Welch | Jacqueline Drummond | Linh Knight | fix\_SDB-179\_merge.sql | straindb\_20260130\_0841.dump | 4.1.3 | Use TB-0117. TB-0340 still opens but has no results of its own. |   |
| CHG-26-006 | 2026-02-05 | SDB-181 | Controlled field | organism, strain | Added organism Enterococcus lactis (taxid 357441) and moved 9 strains to it from Enterococcus faecium. | Their assemblies match the E. lactis type strain above 95 % ANI. The former E. faecium clade B is now placed in E. lactis. | organism 1 added; strain 9 edited | Deepa Tesfaye | Jacqueline Drummond | Linh Knight | fix\_SDB-181\_elactis.sql | straindb\_20260205\_1004.dump | 4.1.3 | 9 strains now list as Enterococcus lactis. Searches for E. faecium return fewer strains. |   |
| CHG-26-007 | 2026-02-12 | SDB-183 | Access | all tables and views | Created role lab\_ro with SELECT on everything. Given to Marvin, Olga, Larry and Deepa. | So people can run their own queries from R and LibreOffice without edit rights. | none | Deepa Tesfaye | Deepa Tesfaye | Linh Knight | grant\_SDB-183\_lab\_ro.sql | nightly 2026-02-11 | 4.1.3 | Members can connect with their own login and read everything. |   |
| CHG-26-008 | 2026-02-19 | SDB-180 | Structure and data | isolation\_source, strain | New table isolation\_source, one row per sample. strain.source\_id added to point to it. The old free-text source column was dropped from strain after it was split out. | The same silage face or pen was typed differently on every strain taken from it. | isolation\_source 56 added; strain 250 edited | Larry Wong | Deepa Tesfaye | Linh Knight | 4.2.0\_isolation\_source.sql | straindb\_20260219\_1735.dump | 4.2.0 | strain.source is gone. Join to isolation\_source on source\_id. |   |
| CHG-26-009 | 2026-02-24 | none | Structure | mic\_result | Index idx\_mic\_strain on mic\_result (strain\_id). | Olga asked; the MIC tab in the front end took 6 to 8 seconds to open. | none | Olga Bailey | Deepa Tesfaye | Paul Jordan | by hand, CREATE INDEX | nightly 2026-02-23 | 4.2.0 | MIC tab opens straight away. |   |
| CHG-26-010 | 2026-03-05 | SDB-188 | Data load | mic\_result | Loaded MIC panels for 18 strains, 9 antimicrobials each. | Susceptibility screening, first batch of the year. | mic\_result 162 added | Olga Bailey | Deepa Tesfaye | Linh Knight | mic\_load.py 2026-03-05 | nightly 2026-03-04 | 4.2.0 | none |   |
| CHG-26-011 | 2026-03-12 | SDB-190 | Structure and data | mic\_result | Added column method varchar(20). Filled as ISO 10932 for lactic acid bacteria, propionibacteria and Megasphaera, ISO 20776-1 for Bacillus and Enterococcus. | Regulatory needs the method beside every MIC. | mic\_result 918 edited | Miguel Tidwell | Deepa Tesfaye | Linh Knight | 4.2.1\_mic\_method.sql | straindb\_20260312\_1716.dump | 4.2.1 | New column at the end of mic\_result. |   |
| CHG-26-012 | 2026-03-17 | SDB-193 | Controlled field | strain | Status of TB-0056 and TB-0071 changed from active to discontinued. | Neither survived freeze-drying above 1 x 10^8 CFU/g. Vials discarded. | strain 2 edited | Marvin Grant | Jacqueline Drummond | Chidi Welch | front end | nightly 2026-03-16 | 4.2.1 | Both drop out of lists that show active strains only. |   |
| CHG-26-013 | 2026-03-26 | SDB-195 | Structure | v\_label\_strains | View now shows active strains only. Before, it showed every strain with a deposit number. | Discontinued strains were turning up in the label list. | none | Miguel Tidwell | Deepa Tesfaye | Linh Knight | 4.2.2\_label\_view\_filter.sql | straindb\_20260326\_1714.dump | 4.2.2 | v\_label\_strains returns fewer rows. Columns unchanged. | PRB-26-004 |
| CHG-26-014 | 2026-04-02 | SDB-198 | Data load | strain, assembly, isolation\_source | Added 12 isolates, TB-0400 to TB-0411, with first assemblies and 2 source records. | February and March isolation round. | strain 12 added; assembly 12 added; isolation\_source 2 added | Chidi Welch | Deepa Tesfaye | Linh Knight | intake\_load.py batch 2026-04 | nightly 2026-04-01 | 4.2.2 | 12 new strains in searches. No MIC results yet. |   |
| CHG-26-015 | 2026-04-09 | SDB-201 | Structure | assembly, v\_strain\_summary | Added column is\_current boolean, not null, default true. v\_strain\_summary now joins to the current assembly only. | Strains that get re-sequenced will have more than one assembly and would show twice in the summary. | none | Linh Knight | Deepa Tesfaye | Linh Knight | 4.2.3\_assembly\_current.sql | straindb\_20260409\_1718.dump | 4.2.3 | One row per strain in v\_strain\_summary. Add "is\_current" to your own assembly queries. |   |
| CHG-26-016 | 2026-04-16 | SDB-204 | Controlled field | strain | deposit\_no entered for TB-0388 (NRRL B-68435). | Deposit receipt dated 10 April 2026. | strain 1 edited | Miguel Tidwell | Jacqueline Drummond | Linh Knight | fix\_SDB-204\_deposit.sql | nightly 2026-04-15 | 4.2.3 | TB-0388 now shows in v\_label\_strains. |   |
| CHG-26-017 | 2026-04-23 | SDB-207 | Data load | mic\_result | Loaded MIC panels for 10 strains, 9 antimicrobials each. | Susceptibility screening, second batch. | mic\_result 90 added | Olga Bailey | Deepa Tesfaye | Linh Knight | mic\_load.py 2026-04-23 | nightly 2026-04-22 | 4.2.3 | none |   |

**Sheet: Problem Log**

| Problem Log 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Problem no. | Date found | Found by | What went wrong | Where | Cause | What it affected | What was done | Related change | Date closed | Status |
| PRB-26-001 | 2026-01-13 | Jacqueline Drummond | Edits made in the front end showed straindb\_ui in the audit table, not the person. | audit\_log.db\_user | Front end was connecting with one shared login. | Front-end edits from 2026-01-05 to 2026-01-13, 21 audit lines. The values themselves were right. | Front end set back to personal logins. The 21 lines were matched to people from the web server log; list kept with the ticket, SDB-173. | none | 2026-01-14 | Closed |
| PRB-26-002 | 2026-02-27 | Chidi Welch | Intake file would not load. | intake\_load.py | File saved from Excel in Windows-1252, and a "µ" in the notes column stopped the loader. | No records lost. Load held up half a day. | File saved again as UTF-8. The loader now checks the encoding first and says which line is wrong. | none | 2026-02-27 | Closed |
| PRB-26-003 | 2026-03-10 | Paul Jordan | No nightly backup for 9 March. | straindb nightly dump | Server restarted for updates at 23:24 and was still down at 23:30. | One night. Last good backup before it was 8 March. No data lost. | Dump run by hand at 07:55 on 10 March. Updates moved to 05:00. | none | 2026-03-10 | Closed |
| PRB-26-004 | 2026-03-24 | Miguel Tidwell | Label list included two discontinued strains, TB-0056 and TB-0071. | v\_label\_strains | The view checked for a deposit number but not for status. | Seen on a draft label list on 24 March. Nothing had been printed from it. | View changed to active strains only. | CHG-26-013 | 2026-03-26 | Closed |
| PRB-26-005 | 2026-04-14 | Chidi Welch | TB-0288 looks like the same strain as TB-0231. | strain | Not known yet. Both are L. plantarum with the same colony type and the same source. | Two sets of MIC results and two assemblies under two numbers. | Linh to compare the assemblies. Ticket SDB-211. |   |   | Open |

**Sheet: Data Dictionary**

| Data Dictionary |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Table | Column | Type | Null allowed | Key / constraint | Description | Units or allowed values | Added in | Last change | Status |
| organism | organism\_id | integer | no | Primary key | Number for the organism, set by the database |   | 4.0 |   | In use |
| organism | ncbi\_taxid | integer | no | Unique | NCBI Taxonomy ID of the species or subspecies |   | 4.0 |   | In use |
| organism | genus | varchar(40) | no |   | Genus name |   | 4.0 |   | In use |
| organism | species | varchar(40) | no |   | Species epithet |   | 4.0 |   | In use |
| organism | subspecies | varchar(40) | yes |   | Subspecies epithet, where we record one |   | 4.0 |   | In use |
| organism | gram\_stain | char(1) | yes | Check | Gram reaction | + or - | 4.0 |   | In use |
| isolation\_source | source\_id | integer | no | Primary key | Number for the sample, set by the database |   | 4.2.0 | CHG-26-008 | In use |
| isolation\_source | source\_type | varchar(40) | no |   | What was sampled | e.g. corn silage, rumen fluid | 4.2.0 | CHG-26-008 | In use |
| isolation\_source | site | varchar(80) | yes |   | Bunker, bag, pen or hutch |   | 4.2.0 | CHG-26-008 | In use |
| isolation\_source | county | varchar(40) | yes |   | County the sample came from |   | 4.2.0 | CHG-26-008 | In use |
| isolation\_source | state | char(2) | yes |   | State | two-letter code | 4.2.0 | CHG-26-008 | In use |
| isolation\_source | collected\_on | date | yes |   | Date sampled |   | 4.2.0 | CHG-26-008 | In use |
| isolation\_source | collected\_by | varchar(40) | yes |   | Who took the sample |   | 4.2.0 | CHG-26-008 | In use |
| isolation\_source | notes | text | yes |   | Anything else about the sample |   | 4.2.0 | CHG-26-008 | In use |
| strain | strain\_id | varchar(8) | no | Primary key; check on format | Our strain number. Never reused | TB- and four digits | 4.0 |   | In use |
| strain | organism\_id | integer | no | Foreign key to organism | What the strain is. Controlled field | organism.organism\_id | 4.0 |   | In use |
| strain | source\_id | integer | yes | Foreign key to isolation\_source | Where it was isolated from | isolation\_source.source\_id | 4.2.0 | CHG-26-008 | In use |
| strain | isolated\_on | date | yes |   | Date of the pure culture |   | 4.0 |   | In use |
| strain | status | varchar(12) | no | Check; default 'active' | Where the strain stands. Controlled field | active, hold, discontinued, merged | 4.0 | CHG-26-004 | In use |
| strain | merged\_into | varchar(8) | yes | Foreign key to strain | For a duplicate, the strain number we kept. Controlled field | strain.strain\_id | 4.1.3 | CHG-26-004 | In use |
| strain | deposit\_no | varchar(20) | yes | Unique | Culture collection deposit number. Controlled field | NRRL B-nnnnn | 4.0 |   | In use |
| strain | freezer\_loc | varchar(40) | yes |   | Where the working vials are, as typed | usually F2-R3-B07-C5 | 4.0 |   | In use |
| strain | program | varchar(20) | yes |   | Product line the strain was isolated for | silage, feedlot | 4.0 |   | In use |
| strain | notes | text | yes |   | Free text |   | 4.0 |   | In use |
| strain | source | varchar(120) | yes |   | Where it was isolated from, as typed. Replaced by source\_id |   | 4.0 | CHG-26-008 | Dropped in 4.2.0 |
| assembly | assembly\_id | integer | no | Primary key | Number for the assembly, set by the database |   | 4.0 |   | In use |
| assembly | strain\_id | varchar(8) | no | Foreign key to strain; unique with assembly\_version | Strain that was sequenced | strain.strain\_id | 4.0 |   | In use |
| assembly | assembly\_version | smallint | no | Unique with strain\_id; default 1 | 1 for the first assembly of a strain, then 2, 3 ... |   | 4.0 |   | In use |
| assembly | is\_current | boolean | no | Default true | Assembly to use for this strain | true for one per strain | 4.2.3 | CHG-26-015 | In use |
| assembly | platform | varchar(30) | yes |   | Sequencer | Illumina MiSeq, Illumina+ONT | 4.0 |   | In use |
| assembly | assembler | varchar(30) | yes |   | Assembly software and version |   | 4.0 |   | In use |
| assembly | total\_length\_bp | integer | yes |   | Total assembly length | bp | 4.0 |   | In use |
| assembly | contig\_count | integer | yes |   | Number of contigs |   | 4.0 |   | In use |
| assembly | n50\_bp | integer | yes |   | Contig N50 | bp | 4.0 |   | In use |
| assembly | gc\_pct | numeric(4,2) | yes |   | GC content | % | 4.0 |   | In use |
| assembly | coverage\_x | integer | yes |   | Mean read depth | x | 4.0 |   | In use |
| assembly | file\_path | varchar(200) | no |   | FASTA file on tbf-data1 |   | 4.0 |   | In use |
| assembly | sha256 | char(64) | yes |   | SHA-256 checksum of the FASTA, used by the weekly file check | 64 hex characters | 4.1.2 | CHG-26-002 | In use |
| assembly | created\_on | date | yes |   | Date the assembly was finished |   | 4.0 |   | In use |
| amr\_hit | hit\_id | integer | no | Primary key | Number for the hit, set by the database |   | 4.0 |   | In use |
| amr\_hit | assembly\_id | integer | no | Foreign key to assembly; part of uq\_amr\_hit | Assembly the hit is on | assembly.assembly\_id | 4.0 |   | In use |
| amr\_hit | gene\_symbol | varchar(30) | no | Part of uq\_amr\_hit | Resistance gene as named by AMRFinderPlus |   | 4.0 |   | In use |
| amr\_hit | subclass | varchar(60) | yes |   | Drug subclass from AMRFinderPlus |   | 4.0 |   | In use |
| amr\_hit | method | varchar(12) | yes |   | How AMRFinderPlus made the call | EXACTX, BLASTX, PARTIALX | 4.0 |   | In use |
| amr\_hit | pct\_coverage | numeric(5,2) | yes |   | Share of the reference protein covered | % | 4.0 |   | In use |
| amr\_hit | pct\_identity | numeric(5,2) | yes |   | Identity to the reference protein | % | 4.0 |   | In use |
| amr\_hit | contig | varchar(40) | no | Part of uq\_amr\_hit | Contig name in the FASTA |   | 4.0 |   | In use |
| amr\_hit | start\_pos | integer | no | Part of uq\_amr\_hit | First base of the hit | bp, 1-based | 4.0 |   | In use |
| amr\_hit | stop\_pos | integer | no |   | Last base of the hit | bp, 1-based | 4.0 |   | In use |
| amr\_hit | strand | char(1) | yes |   | Strand | + or - | 4.0 |   | In use |
| amr\_hit | db\_version | varchar(14) | no |   | AMRFinderPlus reference database release used | yyyy-mm-dd.n | 4.0 |   | In use |
| mic\_result | mic\_id | integer | no | Primary key | Number for the result, set by the database |   | 4.0 |   | In use |
| mic\_result | strain\_id | varchar(8) | no | Foreign key to strain; unique with antimicrobial and tested\_on | Strain tested | strain.strain\_id | 4.0 |   | In use |
| mic\_result | antimicrobial | varchar(30) | no | Unique with strain\_id and tested\_on | Drug tested | nine drugs on our panel | 4.0 |   | In use |
| mic\_result | mic\_sign | varchar(2) | no | Check; default '=' | Whether the MIC was read exactly or is off the end of the plate | #VALUE! | 4.0 |   | In use |
| mic\_result | mic\_ug\_ml | numeric(6,2) | no |   | Minimum inhibitory concentration, two decimals | ug/mL | 4.0 |   | In use |
| mic\_result | method | varchar(20) | yes |   | Test standard | ISO 10932, ISO 20776-1 | 4.2.1 | CHG-26-011 | In use |
| mic\_result | tested\_on | date | no | Unique with strain\_id and antimicrobial | Date the plate was read |   | 4.0 |   | In use |

… (15 more rows in the original file)

**Sheet: Views and Indexes**

| Views and Indexes |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Object | Kind | On / built from | What it is for | Columns | Added in | Last change | Status |
| v\_strain\_summary | View | strain, organism, assembly, amr\_hit, mic\_result | One row per strain for the front-end list and for quick look-ups | strain\_id, organism\_name, status, program, freezer\_loc, assembly\_version, n50\_bp, amr\_hits, mic\_drugs | 4.0 | CHG-26-015 | In use |
| v\_label\_strains | View | strain, organism | Active strains with a deposit number, for labels and registrations | strain\_id, organism\_name, deposit\_no, program | 4.0 | CHG-26-013 | In use |
| idx\_mic\_strain | Index | mic\_result | MIC tab in the front end | strain\_id | 4.2.0 | CHG-26-009 | In use |
| idx\_audit\_changed\_at | Index | audit\_log | Monthly audit export | changed\_at | 4.1.1 |   | In use |

**Sheet: Access**

| Access |   |   |   |   |   |
|---|---|---|---|---|---|
| Role | Who has it | Can read | Can edit | Created | Last change |
| lab\_ro | Marvin Grant, Olga Bailey, Larry Wong, Deepa Tesfaye | All tables and views | nothing | 2026-02-12 | CHG-26-007 |
| straindb\_edit | Chidi Welch, Olga Bailey, Marvin Grant, through the front end; straindb\_loader | organism, isolation\_source, strain, assembly, amr\_hit, mic\_result | same tables, add and edit, no delete | 2025-09-18 |   |
| straindb\_admin | Linh Knight, Paul Jordan | everything | everything | 2025-09-18 |   |

## audit\_log\_2026-05.csv

[Open the file](inputs/audit_log_2026-05.csv) · CSV table, 198 KB

| audit\_id | changed\_at | db\_user | app | txid | table\_name | record\_id | op | column\_name | old\_value | new\_value |
|---|---|---|---|---|---|---|---|---|---|---|
| 88413 | 2026-05-01 08:24:14 | cwelch | straindb\_ui | 2319167 | strain | TB-0304 | U | freezer\_loc | F2-R3-B07-F4 | F3-R5-B14-G6 |
| 88414 | 2026-05-01 10:51:04 | obailey | straindb\_ui | 2319168 | mic\_result | 435 | U | tested\_by | obailey | cwelch |
| 88415 | 2026-05-04 13:14:55 | mgrant | straindb\_ui | 2319169 | strain | TB-0384 | U | freezer\_loc | F2-R5-B09-E1 | F3-R5-B14-G7 |
| 88416 | 2026-05-04 16:42:49 | obailey | straindb\_ui | 2319170 | strain | TB-0107 | U | notes | mixed plate, re-streaked twice | regrown 5/2026, pure |
| 88417 | 2026-05-04 16:47:27 | mgrant | straindb\_ui | 2319171 | strain | TB-0045 | U | notes |   | OK to use as check strain |
| 88418 | 2026-05-05 13:05:56 | cwelch | straindb\_ui | 2319172 | isolation\_source | 41 | U | notes |   | site name checked with feedyard |
| 88419 | 2026-05-05 13:40:17 | mgrant | straindb\_ui | 2319173 | strain | TB-0129 | U | notes |   | new vials made, 6 in box |
| 88420 | 2026-05-05 15:16:18 | cwelch | straindb\_ui | 2319174 | strain | TB-0035 | U | freezer\_loc | F1-R2-B01-F2 | F3-R5-B14-G7 |
| 88421 | 2026-05-06 13:10:16 | mgrant | straindb\_ui | 2319175 | isolation\_source | 21 | U | notes |   | pre-ship pens |
| 88422 | 2026-05-07 12:07:53 | cwelch | straindb\_ui | 2319176 | strain | TB-0178 | U | notes |   | lyophilized 2 vials for backup |
| 88423 | 2026-05-07 13:40:45 | cwelch | straindb\_ui | 2319177 | strain | TB-0130 | U | notes |   | colony type changed, re-streak |
| 88424 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 1 | U | genus | Lactobacillus | Lactiplantibacillus |
| 88425 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 1 | U | legacy\_name |   | Lactobacillus plantarum |
| 88426 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 1 | U | name\_updated\_on |   | 2026-05-07 |
| 88427 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 2 | U | genus | Lactobacillus | Lentilactobacillus |
| 88428 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 2 | U | legacy\_name |   | Lactobacillus buchneri |
| 88429 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 2 | U | name\_updated\_on |   | 2026-05-07 |
| 88430 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 13 | U | genus | Lactobacillus | Lentilactobacillus |
| 88431 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 13 | U | legacy\_name |   | Lactobacillus hilgardii |
| 88432 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 13 | U | name\_updated\_on |   | 2026-05-07 |
| 88433 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 3 | U | genus | Lactobacillus | Levilactobacillus |
| 88434 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 3 | U | legacy\_name |   | Lactobacillus brevis |
| 88435 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 3 | U | name\_updated\_on |   | 2026-05-07 |
| 88436 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 5 | U | genus | Lactobacillus | Lacticaseibacillus |
| 88437 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 5 | U | legacy\_name |   | Lactobacillus casei |
| 88438 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 5 | U | name\_updated\_on |   | 2026-05-07 |
| 88439 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 6 | U | genus | Lactobacillus | Lacticaseibacillus |
| 88440 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 6 | U | legacy\_name |   | Lactobacillus paracasei |
| 88441 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 6 | U | name\_updated\_on |   | 2026-05-07 |
| 88442 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 7 | U | genus | Lactobacillus | Lacticaseibacillus |
| 88443 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 7 | U | legacy\_name |   | Lactobacillus rhamnosus |
| 88444 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 7 | U | name\_updated\_on |   | 2026-05-07 |
| 88445 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 8 | U | genus | Lactobacillus | Limosilactobacillus |
| 88446 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 8 | U | legacy\_name |   | Lactobacillus fermentum |
| 88447 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 8 | U | name\_updated\_on |   | 2026-05-07 |
| 88448 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 9 | U | genus | Lactobacillus | Limosilactobacillus |
| 88449 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 9 | U | legacy\_name |   | Lactobacillus reuteri |
| 88450 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 9 | U | name\_updated\_on |   | 2026-05-07 |
| 88451 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 10 | U | genus | Lactobacillus | Ligilactobacillus |
| 88452 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 10 | U | legacy\_name |   | Lactobacillus animalis |
| 88453 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 10 | U | name\_updated\_on |   | 2026-05-07 |
| 88454 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 11 | U | genus | Lactobacillus | Ligilactobacillus |
| 88455 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 11 | U | legacy\_name |   | Lactobacillus salivarius |
| 88456 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 11 | U | name\_updated\_on |   | 2026-05-07 |
| 88457 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 22 | U | genus | Propionibacterium | Acidipropionibacterium |
| 88458 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 22 | U | legacy\_name |   | Propionibacterium acidipropionici |
| 88459 | 2026-05-07 17:34:12 | lknight | 4.3.0\_taxonomy.sql | 2319178 | organism | 22 | U | name\_updated\_on |   | 2026-05-07 |
| 88460 | 2026-05-08 09:22:40 | straindb\_loader | intake\_load.py batch 2026-05 | 2319179 | isolation\_source | 59 | I |   |   | {"site": "bunker 6", "notes": "face sample, 210 d", "state": "TX", "county": "Deaf Smith", "source\_id": 59, "source\_type": "corn silage", "collected\_by": "C. Welch", "collected\_on": "2026-03-17"} |
| 88461 | 2026-05-08 09:22:40 | straindb\_loader | intake\_load.py batch 2026-05 | 2319179 | isolation\_source | 60 | I |   |   | {"site": "pen 14", "notes": "cannulated steers", "state": "TX", "county": "Randall", "source\_id": 60, "source\_type": "rumen fluid", "collected\_by": "L. Wong", "collected\_on": "2026-03-24"} |
| 88462 | 2026-05-08 09:22:40 | straindb\_loader | intake\_load.py batch 2026-05 | 2319179 | strain | TB-0412 | I |   |   | {"status": "active", "program": "silage", "source\_id": 59, "strain\_id": "TB-0412", "freezer\_loc": "F3-R5-B15-A1", "isolated\_on": "2026-03-27", "organism\_id": 2} |
| 88463 | 2026-05-08 09:22:40 | straindb\_loader | intake\_load.py batch 2026-05 | 2319179 | strain | TB-0413 | I |   |   | {"status": "active", "program": "silage", "source\_id": 59, "strain\_id": "TB-0413", "freezer\_loc": "F3-R5-B15-A2", "isolated\_on": "2026-03-27", "organism\_id": 1} |
| 88464 | 2026-05-08 09:22:40 | straindb\_loader | intake\_load.py batch 2026-05 | 2319179 | strain | TB-0414 | I |   |   | {"status": "active", "program": "silage", "source\_id": 59, "strain\_id": "TB-0414", "freezer\_loc": "F3-R5-B15-A3", "isolated\_on": "2026-03-27", "organism\_id": 1} |
| 88465 | 2026-05-08 09:22:40 | straindb\_loader | intake\_load.py batch 2026-05 | 2319179 | strain | TB-0415 | I |   |   | {"status": "active", "program": "silage", "source\_id": 59, "strain\_id": "TB-0415", "freezer\_loc": "F3-R5-B15-A4", "isolated\_on": "2026-03-27", "organism\_id": 2} |
| 88466 | 2026-05-08 09:22:40 | straindb\_loader | intake\_load.py batch 2026-05 | 2319179 | strain | TB-0416 | I |   |   | {"status": "active", "program": "silage", "source\_id": 59, "strain\_id": "TB-0416", "freezer\_loc": "F3-R5-B15-A5", "isolated\_on": "2026-03-27", "organism\_id": 13} |
| 88467 | 2026-05-08 09:22:40 | straindb\_loader | intake\_load.py batch 2026-05 | 2319179 | strain | TB-0417 | I |   |   | {"status": "active", "program": "silage", "source\_id": 59, "strain\_id": "TB-0417", "freezer\_loc": "F3-R5-B15-A6", "isolated\_on": "2026-03-27", "organism\_id": 15} |
| 88468 | 2026-05-08 09:22:40 | straindb\_loader | intake\_load.py batch 2026-05 | 2319179 | strain | TB-0418 | I |   |   | {"status": "active", "program": "silage", "source\_id": 59, "strain\_id": "TB-0418", "freezer\_loc": "F3-R5-B15-A7", "isolated\_on": "2026-03-27", "organism\_id": 1} |
| 88469 | 2026-05-08 09:22:40 | straindb\_loader | intake\_load.py batch 2026-05 | 2319179 | strain | TB-0419 | I |   |   | {"status": "active", "program": "silage", "source\_id": 59, "strain\_id": "TB-0419", "freezer\_loc": "F3-R5-B15-A8", "isolated\_on": "2026-03-27", "organism\_id": 3} |
| 88470 | 2026-05-08 09:22:40 | straindb\_loader | intake\_load.py batch 2026-05 | 2319179 | strain | TB-0420 | I |   |   | {"status": "active", "program": "feedlot", "source\_id": 60, "strain\_id": "TB-0420", "freezer\_loc": "F3-R5-B15-A9", "isolated\_on": "2026-04-03", "organism\_id": 9} |
| 88471 | 2026-05-08 09:22:40 | straindb\_loader | intake\_load.py batch 2026-05 | 2319179 | strain | TB-0421 | I |   |   | {"status": "active", "program": "feedlot", "source\_id": 60, "strain\_id": "TB-0421", "freezer\_loc": "F3-R5-B15-B1", "isolated\_on": "2026-04-03", "organism\_id": 10} |

… (1,630 more rows in the original file)

## schema\_2026-04-30\_v4.2.3.sql

[Open the file](inputs/schema_2026-04-30_v4.2.3.sql) · SQL code, 20 KB

```
--
-- PostgreSQL database dump
--

-- Dumped from database version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)
-- Dumped by pg_dump version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: fn_audit(); Type: FUNCTION; Schema: public; Owner: straindb_admin
--

CREATE FUNCTION public.fn_audit() RETURNS trigger
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
DECLARE
  o jsonb; n jsonb; k text; pk text := TG_ARGV[0];
BEGIN
  IF TG_OP = 'INSERT' THEN
    INSERT INTO audit_log (db_user, app, txid, table_name, record_id, op, new_value)
    VALUES (session_user, current_setting('application_name'), txid_current(), TG_TABLE_NAME, to_jsonb(NEW)->>pk, 'I', jsonb_strip_nulls(to_jsonb(NEW))::text);
  ELSIF TG_OP = 'DELETE' THEN
    INSERT INTO audit_log (db_user, app, txid, table_name, record_id, op, old_value)
    VALUES (session_user, current_setting('application_name'), txid_current(), TG_TABLE_NAME, to_jsonb(OLD)->>pk, 'D', jsonb_strip_nulls(to_jsonb(OLD))::text);
  ELSE
    o := to_jsonb(OLD); n := to_jsonb(NEW);
    FOR k IN SELECT jsonb_object_keys(n) LOOP
      IF n->k IS DISTINCT FROM o->k THEN
        INSERT INTO audit_log (db_user, app, txid, table_name, record_id, op, column_name, old_value, new_value)
        VALUES (session_user, current_setting('application_name'), txid_current(), TG_TABLE_NAME, n->>pk, 'U', k, o->>k, n->>k);
      END IF;
    END LOOP;
  END IF;
  RETURN NULL;
END $$;


ALTER FUNCTION public.fn_audit() OWNER TO straindb_admin;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: amr_hit; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.amr_hit (
    hit_id integer NOT NULL,
    assembly_id integer NOT NULL,
    gene_symbol character varying(30) NOT NULL,
    subclass character varying(60),
    method character varying(12),
    pct_coverage numeric(5,2),
    pct_identity numeric(5,2),
    contig character varying(40) NOT NULL,
    start_pos integer NOT NULL,
    stop_pos integer NOT NULL,
    strand character(1),
    db_version character varying(14) NOT NULL
);


ALTER TABLE public.amr_hit OWNER TO straindb_admin;

--
-- Name: amr_hit_hit_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.amr_hit_hit_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.amr_hit_hit_id_seq OWNER TO straindb_admin;

--
-- Name: amr_hit_hit_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.amr_hit_hit_id_seq OWNED BY public.amr_hit.hit_id;


--
-- Name: assembly; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.assembly (
    assembly_id integer NOT NULL,
    strain_id character varying(8) NOT NULL,
    assembly_version smallint DEFAULT 1 NOT NULL,
    is_current boolean DEFAULT true NOT NULL,
    platform character varying(30),
    assembler character varying(30),
    total_length_bp integer,
    contig_count integer,
    n50_bp integer,
    gc_pct numeric(4,2),
    coverage_x integer,
    file_path character varying(200) NOT NULL,
    sha256 character(64),
    created_on date
);


ALTER TABLE public.assembly OWNER TO straindb_admin;

--
-- Name: assembly_assembly_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.assembly_assembly_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.assembly_assembly_id_seq OWNER TO straindb_admin;

--
-- Name: assembly_assembly_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.assembly_assembly_id_seq OWNED BY public.assembly.assembly_id;


--
-- Name: audit_log; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.audit_log (
    audit_id bigint NOT NULL,
    changed_at timestamp with time zone DEFAULT now() NOT NULL,
    db_user character varying(30) NOT NULL,
    app character varying(60),
    txid bigint NOT NULL,
    table_name character varying(30) NOT NULL,
    record_id character varying(20) NOT NULL,
    op character(1) NOT NULL,
    column_name character varying(40),
    old_value text,
    new_value text
);


ALTER TABLE public.audit_log OWNER TO straindb_admin;

--
-- Name: audit_log_audit_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.audit_log_audit_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.audit_log_audit_id_seq OWNER TO straindb_admin;

--
-- Name: audit_log_audit_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.audit_log_audit_id_seq OWNED BY public.audit_log.audit_id;


--
-- Name: isolation_source; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.isolation_source (
    source_id integer NOT NULL,
    source_type character varying(40) NOT NULL,
    site character varying(80),
    county character varying(40),
    state character(2),
    collected_on date,
    collected_by character varying(40),
    notes text
);


ALTER TABLE public.isolation_source OWNER TO straindb_admin;

--
-- Name: isolation_source_source_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.isolation_source_source_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.isolation_source_source_id_seq OWNER TO straindb_admin;

--
-- Name: isolation_source_source_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.isolation_source_source_id_seq OWNED BY public.isolation_source.source_id;


--
-- Name: mic_result; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.mic_result (
    mic_id integer NOT NULL,
    strain_id character varying(8) NOT NULL,
    antimicrobial character varying(30) NOT NULL,
    mic_sign character varying(2) DEFAULT '='::character varying NOT NULL,
    mic_ug_ml numeric(6,2) NOT NULL,
    method character varying(20),
    tested_on date NOT NULL,
    tested_by character varying(20),
    CONSTRAINT ck_mic_sign CHECK (((mic_sign)::text = ANY ((ARRAY['='::character varying, '<='::character varying, '>'::character varying])::text[])))
);


ALTER TABLE public.mic_result OWNER TO straindb_admin;

--
-- Name: mic_result_mic_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.mic_result_mic_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.mic_result_mic_id_seq OWNER TO straindb_admin;

--
-- Name: mic_result_mic_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.mic_result_mic_id_seq OWNED BY public.mic_result.mic_id;


--
-- Name: organism; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.organism (
    organism_id integer NOT NULL,
    ncbi_taxid integer NOT NULL,
    genus character varying(40) NOT NULL,
    species character varying(40) NOT NULL,
    subspecies character varying(40),
    gram_stain character(1),
    CONSTRAINT ck_organism_gram CHECK ((gram_stain = ANY (ARRAY['+'::bpchar, '-'::bpchar])))
);


ALTER TABLE public.organism OWNER TO straindb_admin;

--
-- Name: organism_organism_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.organism_organism_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.organism_organism_id_seq OWNER TO straindb_admin;

--
-- Name: organism_organism_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.organism_organism_id_seq OWNED BY public.organism.organism_id;


--
-- Name: schema_version; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.schema_version (
    version character varying(10) NOT NULL,
    applied_at timestamp with time zone DEFAULT now() NOT NULL,
    script character varying(80) NOT NULL
);


ALTER TABLE public.schema_version OWNER TO straindb_admin;

--
-- Name: strain; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.strain (
    strain_id character varying(8) NOT NULL,
    organism_id integer NOT NULL,
    source_id integer,
    isolated_on date,
    status character varying(12) DEFAULT 'active'::character varying NOT NULL,
    merged_into character varying(8),
    deposit_no character varying(20),
    freezer_loc character varying(40),
    program character varying(20),
    notes text,
    CONSTRAINT ck_strain_id CHECK (((strain_id)::text ~ '^TB-[0-9]{4}$'::text)),
    CONSTRAINT ck_strain_status CHECK (((status)::text = ANY ((ARRAY['active'::character varying, 'hold'::character varying, 'discontinued'::character varying, 'merged'::character varying])::text[])))
);


ALTER TABLE public.strain OWNER TO straindb_admin;

--
-- Name: v_label_strains; Type: VIEW; Schema: public; Owner: straindb_admin
--

CREATE VIEW public.v_label_strains AS
 SELECT s.strain_id,
    ((((o.genus)::text || ' '::text) || (o.species)::text) || COALESCE((' subsp. '::text || (o.subspecies)::text), ''::text)) AS organism_name,
    s.deposit_no,
    s.program
   FROM (public.strain s
     JOIN public.organism o USING (organism_id))
  WHERE (((s.status)::text = 'active'::text) AND (s.deposit_no IS NOT NULL));


ALTER VIEW public.v_label_strains OWNER TO straindb_admin;

--
-- Name: v_strain_summary; Type: VIEW; Schema: public; Owner: straindb_admin
--

CREATE VIEW public.v_strain_summary AS
 SELECT s.strain_id,
    (((o.genus)::text || ' '::text) || (o.species)::text) AS organism_name,
    s.status,
    s.program,
    s.freezer_loc,
    a.assembly_version,
    a.n50_bp,
    ( SELECT count(*) AS count
           FROM public.amr_hit h
          WHERE (h.assembly_id = a.assembly_id)) AS amr_hits,
    ( SELECT count(DISTINCT m.antimicrobial) AS count
           FROM public.mic_result m
          WHERE ((m.strain_id)::text = (s.strain_id)::text)) AS mic_drugs
   FROM ((public.strain s
     JOIN public.organism o USING (organism_id))
     LEFT JOIN public.assembly a ON ((((a.strain_id)::text = (s.strain_id)::text) AND a.is_current)));


ALTER VIEW public.v_strain_summary OWNER TO straindb_admin;

--
-- Name: amr_hit hit_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.amr_hit ALTER COLUMN hit_id SET DEFAULT nextval('public.amr_hit_hit_id_seq'::regclass);


--
-- Name: assembly assembly_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.assembly ALTER COLUMN assembly_id SET DEFAULT nextval('public.assembly_assembly_id_seq'::regclass);


--
-- Name: audit_log audit_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.audit_log ALTER COLUMN audit_id SET DEFAULT nextval('public.audit_log_audit_id_seq'::regclass);


--
-- Name: isolation_source source_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.isolation_source ALTER COLUMN source_id SET DEFAULT nextval('public.isolation_source_source_id_seq'::regclass);


--
-- Name: mic_result mic_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.mic_result ALTER COLUMN mic_id SET DEFAULT nextval('public.mic_result_mic_id_seq'::regclass);


--
-- Name: organism organism_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.organism ALTER COLUMN organism_id SET DEFAULT nextval('public.organism_organism_id_seq'::regclass);


--
-- Name: amr_hit amr_hit_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.amr_hit
    ADD CONSTRAINT amr_hit_pkey PRIMARY KEY (hit_id);


--
-- Name: assembly assembly_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.assembly
    ADD CONSTRAINT assembly_pkey PRIMARY KEY (assembly_id);


--
-- Name: audit_log audit_log_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.audit_log
    ADD CONSTRAINT audit_log_pkey PRIMARY KEY (audit_id);


--
-- Name: isolation_source isolation_source_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.isolation_source
    ADD CONSTRAINT isolation_source_pkey PRIMARY KEY (source_id);


--
-- Name: mic_result mic_result_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.mic_result
    ADD CONSTRAINT mic_result_pkey PRIMARY KEY (mic_id);


--
-- Name: organism organism_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.organism
    ADD CONSTRAINT organism_pkey PRIMARY KEY (organism_id);


--
-- Name: schema_version schema_version_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.schema_version
    ADD CONSTRAINT schema_version_pkey PRIMARY KEY (version);


--
-- Name: strain strain_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.strain
    ADD CONSTRAINT strain_pkey PRIMARY KEY (strain_id);


--
-- Name: amr_hit uq_amr_hit; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.amr_hit
    ADD CONSTRAINT uq_amr_hit UNIQUE (assembly_id, contig, start_pos, gene_symbol);


--
-- Name: assembly uq_assembly_version; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.assembly
    ADD CONSTRAINT uq_assembly_version UNIQUE (strain_id, assembly_version);


--
-- Name: mic_result uq_mic_result; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.mic_result
    ADD CONSTRAINT uq_mic_result UNIQUE (strain_id, antimicrobial, tested_on);


--
-- Name: organism uq_organism_taxid; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.organism
    ADD CONSTRAINT uq_organism_taxid UNIQUE (ncbi_taxid);


--
-- Name: strain uq_strain_deposit; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.strain
    ADD CONSTRAINT uq_strain_deposit UNIQUE (deposit_no);


--
-- Name: idx_audit_changed_at; Type: INDEX; Schema: public; Owner: straindb_admin
--

CREATE INDEX idx_audit_changed_at ON public.audit_log USING btree (changed_at);


--
-- Name: idx_mic_strain; Type: INDEX; Schema: public; Owner: straindb_admin
--

CREATE INDEX idx_mic_strain ON public.mic_result USING btree (strain_id);


--
-- Name: amr_hit trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.amr_hit FOR EACH ROW EXECUTE FUNCTION public.fn_audit('hit_id');


--
-- Name: assembly trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.assembly FOR EACH ROW EXECUTE FUNCTION public.fn_audit('assembly_id');


--
-- Name: isolation_source trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.isolation_source FOR EACH ROW EXECUTE FUNCTION public.fn_audit('source_id');


--
-- Name: mic_result trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.mic_result FOR EACH ROW EXECUTE FUNCTION public.fn_audit('mic_id');


--
-- Name: organism trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.organism FOR EACH ROW EXECUTE FUNCTION public.fn_audit('organism_id');


--
-- Name: strain trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.strain FOR EACH ROW EXECUTE FUNCTION public.fn_audit('strain_id');


--
-- Name: amr_hit amr_hit_assembly_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.amr_hit
    ADD CONSTRAINT amr_hit_assembly_id_fkey FOREIGN KEY (assembly_id) REFERENCES public.assembly(assembly_id);


--
-- Name: assembly assembly_strain_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.assembly
    ADD CONSTRAINT assembly_strain_id_fkey FOREIGN KEY (strain_id) REFERENCES public.strain(strain_id);


--
-- Name: mic_result mic_result_strain_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.mic_result
    ADD CONSTRAINT mic_result_strain_id_fkey FOREIGN KEY (strain_id) REFERENCES public.strain(strain_id);


--
-- Name: strain strain_merged_into_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.strain
    ADD CONSTRAINT strain_merged_into_fkey FOREIGN KEY (merged_into) REFERENCES public.strain(strain_id);


--
-- Name: strain strain_organism_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.strain
    ADD CONSTRAINT strain_organism_id_fkey FOREIGN KEY (organism_id) REFERENCES public.organism(organism_id);


--
-- Name: strain strain_source_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.strain
    ADD CONSTRAINT strain_source_id_fkey FOREIGN KEY (source_id) REFERENCES public.isolation_source(source_id);


--
-- Name: TABLE amr_hit; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.amr_hit TO lab_ro;
GRANT SELECT,INSERT,UPDATE ON TABLE public.amr_hit TO straindb_edit;


--
-- Name: SEQUENCE amr_hit_hit_id_seq; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT USAGE ON SEQUENCE public.amr_hit_hit_id_seq TO straindb_edit;


--
-- Name: TABLE assembly; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.assembly TO lab_ro;
GRANT SELECT,INSERT,UPDATE ON TABLE public.assembly TO straindb_edit;


--
-- Name: SEQUENCE assembly_assembly_id_seq; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT USAGE ON SEQUENCE public.assembly_assembly_id_seq TO straindb_edit;


--
-- Name: TABLE audit_log; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.audit_log TO lab_ro;


--
-- Name: SEQUENCE audit_log_audit_id_seq; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT USAGE ON SEQUENCE public.audit_log_audit_id_seq TO straindb_edit;


--
-- Name: TABLE isolation_source; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.isolation_source TO lab_ro;
GRANT SELECT,INSERT,UPDATE ON TABLE public.isolation_source TO straindb_edit;


--
-- Name: SEQUENCE isolation_source_source_id_seq; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT USAGE ON SEQUENCE public.isolation_source_source_id_seq TO straindb_edit;


--
-- Name: TABLE mic_result; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.mic_result TO lab_ro;
GRANT SELECT,INSERT,UPDATE ON TABLE public.mic_result TO straindb_edit;


--
-- Name: SEQUENCE mic_result_mic_id_seq; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT USAGE ON SEQUENCE public.mic_result_mic_id_seq TO straindb_edit;


--
-- Name: TABLE organism; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.organism TO lab_ro;
GRANT SELECT,INSERT,UPDATE ON TABLE public.organism TO straindb_edit;


--
-- Name: SEQUENCE organism_organism_id_seq; Type: ACL; Schema: public; Owner: straindb_admin
--


… (the rest is in the original file)
```

## schema\_2026-05-31\_v4.3.3.sql

[Open the file](inputs/schema_2026-05-31_v4.3.3.sql) · SQL code, 23 KB

```
--
-- PostgreSQL database dump
--

-- Dumped from database version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)
-- Dumped by pg_dump version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: fn_audit(); Type: FUNCTION; Schema: public; Owner: straindb_admin
--

CREATE FUNCTION public.fn_audit() RETURNS trigger
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
DECLARE
  o jsonb; n jsonb; k text; pk text := TG_ARGV[0];
BEGIN
  IF TG_OP = 'INSERT' THEN
    INSERT INTO audit_log (db_user, app, txid, table_name, record_id, op, new_value)
    VALUES (session_user, current_setting('application_name'), txid_current(), TG_TABLE_NAME, to_jsonb(NEW)->>pk, 'I', jsonb_strip_nulls(to_jsonb(NEW))::text);
  ELSIF TG_OP = 'DELETE' THEN
    INSERT INTO audit_log (db_user, app, txid, table_name, record_id, op, old_value)
    VALUES (session_user, current_setting('application_name'), txid_current(), TG_TABLE_NAME, to_jsonb(OLD)->>pk, 'D', jsonb_strip_nulls(to_jsonb(OLD))::text);
  ELSE
    o := to_jsonb(OLD); n := to_jsonb(NEW);
    FOR k IN SELECT jsonb_object_keys(n) LOOP
      IF n->k IS DISTINCT FROM o->k THEN
        INSERT INTO audit_log (db_user, app, txid, table_name, record_id, op, column_name, old_value, new_value)
        VALUES (session_user, current_setting('application_name'), txid_current(), TG_TABLE_NAME, n->>pk, 'U', k, o->>k, n->>k);
      END IF;
    END LOOP;
  END IF;
  RETURN NULL;
END $$;


ALTER FUNCTION public.fn_audit() OWNER TO straindb_admin;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: amr_hit; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.amr_hit (
    hit_id integer NOT NULL,
    assembly_id integer NOT NULL,
    gene_symbol character varying(30) NOT NULL,
    subclass character varying(60),
    method character varying(12),
    pct_coverage numeric(5,2),
    pct_identity numeric(5,2),
    contig character varying(40) NOT NULL,
    start_pos integer NOT NULL,
    stop_pos integer NOT NULL,
    strand character(1),
    run_id integer NOT NULL,
    is_current boolean DEFAULT true NOT NULL
);


ALTER TABLE public.amr_hit OWNER TO straindb_admin;

--
-- Name: COLUMN amr_hit.is_current; Type: COMMENT; Schema: public; Owner: straindb_admin
--

COMMENT ON COLUMN public.amr_hit.is_current IS 'true for hits from the latest run only';


--
-- Name: amr_hit_hit_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.amr_hit_hit_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.amr_hit_hit_id_seq OWNER TO straindb_admin;

--
-- Name: amr_hit_hit_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.amr_hit_hit_id_seq OWNED BY public.amr_hit.hit_id;


--
-- Name: amr_run; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.amr_run (
    run_id integer NOT NULL,
    software_version character varying(12) NOT NULL,
    db_version character varying(14) NOT NULL,
    run_on date NOT NULL,
    run_by character varying(20) NOT NULL,
    assemblies_run integer NOT NULL
);


ALTER TABLE public.amr_run OWNER TO straindb_admin;

--
-- Name: assembly; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.assembly (
    assembly_id integer NOT NULL,
    strain_id character varying(8) NOT NULL,
    assembly_version smallint DEFAULT 1 NOT NULL,
    is_current boolean DEFAULT true NOT NULL,
    platform character varying(30),
    assembler character varying(30),
    total_length_bp integer,
    contig_count integer,
    n50_bp integer,
    gc_pct numeric(4,2),
    coverage_x integer,
    file_path character varying(200) NOT NULL,
    sha256 character(64),
    created_on date
);


ALTER TABLE public.assembly OWNER TO straindb_admin;

--
-- Name: assembly_assembly_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.assembly_assembly_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.assembly_assembly_id_seq OWNER TO straindb_admin;

--
-- Name: assembly_assembly_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.assembly_assembly_id_seq OWNED BY public.assembly.assembly_id;


--
-- Name: audit_log; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.audit_log (
    audit_id bigint NOT NULL,
    changed_at timestamp with time zone DEFAULT now() NOT NULL,
    db_user character varying(30) NOT NULL,
    app character varying(60),
    txid bigint NOT NULL,
    table_name character varying(30) NOT NULL,
    record_id character varying(20) NOT NULL,
    op character(1) NOT NULL,
    column_name character varying(40),
    old_value text,
    new_value text
);


ALTER TABLE public.audit_log OWNER TO straindb_admin;

--
-- Name: audit_log_audit_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.audit_log_audit_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.audit_log_audit_id_seq OWNER TO straindb_admin;

--
-- Name: audit_log_audit_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.audit_log_audit_id_seq OWNED BY public.audit_log.audit_id;


--
-- Name: isolation_source; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.isolation_source (
    source_id integer NOT NULL,
    source_type character varying(40) NOT NULL,
    site character varying(80),
    county character varying(40),
    state character(2),
    collected_on date,
    collected_by character varying(40),
    notes text
);


ALTER TABLE public.isolation_source OWNER TO straindb_admin;

--
-- Name: isolation_source_source_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.isolation_source_source_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.isolation_source_source_id_seq OWNER TO straindb_admin;

--
-- Name: isolation_source_source_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.isolation_source_source_id_seq OWNED BY public.isolation_source.source_id;


--
-- Name: mic_result; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.mic_result (
    mic_id integer NOT NULL,
    strain_id character varying(8) NOT NULL,
    antimicrobial character varying(30) NOT NULL,
    mic_sign character varying(2) DEFAULT '='::character varying NOT NULL,
    mic_ug_ml numeric(8,3) NOT NULL,
    method character varying(20),
    tested_on date NOT NULL,
    tested_by character varying(20),
    CONSTRAINT ck_mic_sign CHECK (((mic_sign)::text = ANY ((ARRAY['='::character varying, '<='::character varying, '>'::character varying])::text[])))
);


ALTER TABLE public.mic_result OWNER TO straindb_admin;

--
-- Name: mic_result_mic_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.mic_result_mic_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.mic_result_mic_id_seq OWNER TO straindb_admin;

--
-- Name: mic_result_mic_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.mic_result_mic_id_seq OWNED BY public.mic_result.mic_id;


--
-- Name: organism; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.organism (
    organism_id integer NOT NULL,
    ncbi_taxid integer NOT NULL,
    genus character varying(40) NOT NULL,
    species character varying(40) NOT NULL,
    subspecies character varying(40),
    gram_stain character(1),
    legacy_name character varying(80),
    name_updated_on date,
    CONSTRAINT ck_organism_gram CHECK ((gram_stain = ANY (ARRAY['+'::bpchar, '-'::bpchar])))
);


ALTER TABLE public.organism OWNER TO straindb_admin;

--
-- Name: COLUMN organism.legacy_name; Type: COMMENT; Schema: public; Owner: straindb_admin
--

COMMENT ON COLUMN public.organism.legacy_name IS 'Genus and species before the last name change; blank if never renamed';


--
-- Name: COLUMN organism.name_updated_on; Type: COMMENT; Schema: public; Owner: straindb_admin
--

COMMENT ON COLUMN public.organism.name_updated_on IS 'Date genus/species was last changed in StrainDB';


--
-- Name: organism_organism_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.organism_organism_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.organism_organism_id_seq OWNER TO straindb_admin;

--
-- Name: organism_organism_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.organism_organism_id_seq OWNED BY public.organism.organism_id;


--
-- Name: schema_version; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.schema_version (
    version character varying(10) NOT NULL,
    applied_at timestamp with time zone DEFAULT now() NOT NULL,
    script character varying(80) NOT NULL
);


ALTER TABLE public.schema_version OWNER TO straindb_admin;

--
-- Name: strain; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.strain (
    strain_id character varying(8) NOT NULL,
    organism_id integer NOT NULL,
    source_id integer,
    isolated_on date,
    status character varying(12) DEFAULT 'active'::character varying NOT NULL,
    merged_into character varying(8),
    deposit_no character varying(20),
    program character varying(20),
    notes text,
    freezer character varying(3),
    rack character varying(3),
    box character varying(4),
    box_pos character varying(2),
    storage_note character varying(80),
    CONSTRAINT ck_strain_id CHECK (((strain_id)::text ~ '^TB-[0-9]{4}$'::text)),
    CONSTRAINT ck_strain_status CHECK (((status)::text = ANY ((ARRAY['active'::character varying, 'hold'::character varying, 'discontinued'::character varying, 'merged'::character varying])::text[])))
);


ALTER TABLE public.strain OWNER TO straindb_admin;

--
-- Name: v_amr_current; Type: VIEW; Schema: public; Owner: straindb_admin
--

CREATE VIEW public.v_amr_current AS
 SELECT a.strain_id,
    h.gene_symbol,
    h.subclass,
    h.method,
    h.pct_coverage,
    h.pct_identity,
    r.db_version
   FROM ((public.amr_hit h
     JOIN public.assembly a USING (assembly_id))
     JOIN public.amr_run r USING (run_id))
  WHERE (h.is_current AND a.is_current);


ALTER VIEW public.v_amr_current OWNER TO straindb_admin;

--
-- Name: v_label_strains; Type: VIEW; Schema: public; Owner: straindb_admin
--

CREATE VIEW public.v_label_strains AS
 SELECT s.strain_id,
    ((((o.genus)::text || ' '::text) || (o.species)::text) || COALESCE((' subsp. '::text || (o.subspecies)::text), ''::text)) AS organism_name,
    s.deposit_no,
    s.program,
    o.legacy_name
   FROM (public.strain s
     JOIN public.organism o USING (organism_id))
  WHERE (((s.status)::text = 'active'::text) AND (s.deposit_no IS NOT NULL));


ALTER VIEW public.v_label_strains OWNER TO straindb_admin;

--
-- Name: v_strain_summary; Type: VIEW; Schema: public; Owner: straindb_admin
--

CREATE VIEW public.v_strain_summary AS
 SELECT s.strain_id,
    (((o.genus)::text || ' '::text) || (o.species)::text) AS organism_name,
    s.status,
    s.program,
    s.freezer,
    s.rack,
    s.box,
    s.box_pos,
    a.assembly_version,
    a.n50_bp,
    ( SELECT count(*) AS count
           FROM public.amr_hit h
          WHERE ((h.assembly_id = a.assembly_id) AND h.is_current)) AS amr_hits,
    ( SELECT count(DISTINCT m.antimicrobial) AS count
           FROM public.mic_result m
          WHERE ((m.strain_id)::text = (s.strain_id)::text)) AS mic_drugs
   FROM ((public.strain s
     JOIN public.organism o USING (organism_id))
     LEFT JOIN public.assembly a ON ((((a.strain_id)::text = (s.strain_id)::text) AND a.is_current)));


ALTER VIEW public.v_strain_summary OWNER TO straindb_admin;

--
-- Name: amr_hit hit_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.amr_hit ALTER COLUMN hit_id SET DEFAULT nextval('public.amr_hit_hit_id_seq'::regclass);


--
-- Name: assembly assembly_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.assembly ALTER COLUMN assembly_id SET DEFAULT nextval('public.assembly_assembly_id_seq'::regclass);


--
-- Name: audit_log audit_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.audit_log ALTER COLUMN audit_id SET DEFAULT nextval('public.audit_log_audit_id_seq'::regclass);


--
-- Name: isolation_source source_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.isolation_source ALTER COLUMN source_id SET DEFAULT nextval('public.isolation_source_source_id_seq'::regclass);


--
-- Name: mic_result mic_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.mic_result ALTER COLUMN mic_id SET DEFAULT nextval('public.mic_result_mic_id_seq'::regclass);


--
-- Name: organism organism_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.organism ALTER COLUMN organism_id SET DEFAULT nextval('public.organism_organism_id_seq'::regclass);


--
-- Name: amr_hit amr_hit_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.amr_hit
    ADD CONSTRAINT amr_hit_pkey PRIMARY KEY (hit_id);


--
-- Name: amr_run amr_run_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.amr_run
    ADD CONSTRAINT amr_run_pkey PRIMARY KEY (run_id);


--
-- Name: assembly assembly_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.assembly
    ADD CONSTRAINT assembly_pkey PRIMARY KEY (assembly_id);


--
-- Name: audit_log audit_log_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.audit_log
    ADD CONSTRAINT audit_log_pkey PRIMARY KEY (audit_id);


--
-- Name: isolation_source isolation_source_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.isolation_source
    ADD CONSTRAINT isolation_source_pkey PRIMARY KEY (source_id);


--
-- Name: mic_result mic_result_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.mic_result
    ADD CONSTRAINT mic_result_pkey PRIMARY KEY (mic_id);


--
-- Name: organism organism_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.organism
    ADD CONSTRAINT organism_pkey PRIMARY KEY (organism_id);


--
-- Name: schema_version schema_version_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.schema_version
    ADD CONSTRAINT schema_version_pkey PRIMARY KEY (version);


--
-- Name: strain strain_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.strain
    ADD CONSTRAINT strain_pkey PRIMARY KEY (strain_id);


--
-- Name: amr_hit uq_amr_hit; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.amr_hit
    ADD CONSTRAINT uq_amr_hit UNIQUE (run_id, assembly_id, contig, start_pos, gene_symbol);


--
-- Name: assembly uq_assembly_version; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.assembly
    ADD CONSTRAINT uq_assembly_version UNIQUE (strain_id, assembly_version);


--
-- Name: mic_result uq_mic_result; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.mic_result
    ADD CONSTRAINT uq_mic_result UNIQUE (strain_id, antimicrobial, tested_on);


--
-- Name: organism uq_organism_taxid; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.organism
    ADD CONSTRAINT uq_organism_taxid UNIQUE (ncbi_taxid);


--
-- Name: strain uq_strain_deposit; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.strain
    ADD CONSTRAINT uq_strain_deposit UNIQUE (deposit_no);


--
-- Name: idx_audit_changed_at; Type: INDEX; Schema: public; Owner: straindb_admin
--

CREATE INDEX idx_audit_changed_at ON public.audit_log USING btree (changed_at);


--
-- Name: idx_audit_table_record; Type: INDEX; Schema: public; Owner: straindb_admin
--

CREATE INDEX idx_audit_table_record ON public.audit_log USING btree (table_name, record_id);


--
-- Name: idx_mic_strain; Type: INDEX; Schema: public; Owner: straindb_admin
--

CREATE INDEX idx_mic_strain ON public.mic_result USING btree (strain_id);


--
-- Name: amr_hit trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.amr_hit FOR EACH ROW EXECUTE FUNCTION public.fn_audit('hit_id');


--
-- Name: amr_run trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.amr_run FOR EACH ROW EXECUTE FUNCTION public.fn_audit('run_id');


--
-- Name: assembly trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.assembly FOR EACH ROW EXECUTE FUNCTION public.fn_audit('assembly_id');


--
-- Name: isolation_source trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.isolation_source FOR EACH ROW EXECUTE FUNCTION public.fn_audit('source_id');


--
-- Name: mic_result trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.mic_result FOR EACH ROW EXECUTE FUNCTION public.fn_audit('mic_id');


--
-- Name: organism trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.organism FOR EACH ROW EXECUTE FUNCTION public.fn_audit('organism_id');


--
-- Name: strain trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.strain FOR EACH ROW EXECUTE FUNCTION public.fn_audit('strain_id');


--
-- Name: amr_hit amr_hit_assembly_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.amr_hit
    ADD CONSTRAINT amr_hit_assembly_id_fkey FOREIGN KEY (assembly_id) REFERENCES public.assembly(assembly_id);


--
-- Name: amr_hit amr_hit_run_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.amr_hit
    ADD CONSTRAINT amr_hit_run_id_fkey FOREIGN KEY (run_id) REFERENCES public.amr_run(run_id);


--
-- Name: assembly assembly_strain_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.assembly
    ADD CONSTRAINT assembly_strain_id_fkey FOREIGN KEY (strain_id) REFERENCES public.strain(strain_id);


--
-- Name: mic_result mic_result_strain_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.mic_result
    ADD CONSTRAINT mic_result_strain_id_fkey FOREIGN KEY (strain_id) REFERENCES public.strain(strain_id);


--
-- Name: strain strain_merged_into_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.strain
    ADD CONSTRAINT strain_merged_into_fkey FOREIGN KEY (merged_into) REFERENCES public.strain(strain_id);


--

… (the rest is in the original file)
```

## straindb\_scripts\_2026-05.sql

[Open the file](inputs/straindb_scripts_2026-05.sql) · SQL code, 10 KB

```
-- StrainDB scripts run against production, May 2026, in the order they were run.
-- One file so they can be read together. Originals are in /srv/straindb/sql/2026-05/.
-- L. Knight


-- =====================================================================
-- file: 4.3.0_taxonomy.sql            SDB-212
-- Thu 7 May 2026, evening window
-- =====================================================================
SET application_name = '4.3.0_taxonomy.sql';
BEGIN;

ALTER TABLE organism ADD COLUMN legacy_name varchar(80);
ALTER TABLE organism ADD COLUMN name_updated_on date;
COMMENT ON COLUMN organism.legacy_name IS 'Genus and species before the last name change; blank if never renamed';
COMMENT ON COLUMN organism.name_updated_on IS 'Date genus/species was last changed in StrainDB';

UPDATE organism SET legacy_name = genus || ' ' || species,
                    genus = 'Lactiplantibacillus', name_updated_on = DATE '2026-05-07'
 WHERE genus = 'Lactobacillus' AND species = 'plantarum';
UPDATE organism SET legacy_name = genus || ' ' || species,
                    genus = 'Lentilactobacillus', name_updated_on = DATE '2026-05-07'
 WHERE genus = 'Lactobacillus' AND species IN ('buchneri','hilgardii');
UPDATE organism SET legacy_name = genus || ' ' || species,
                    genus = 'Levilactobacillus', name_updated_on = DATE '2026-05-07'
 WHERE genus = 'Lactobacillus' AND species = 'brevis';
UPDATE organism SET legacy_name = genus || ' ' || species,
                    genus = 'Lacticaseibacillus', name_updated_on = DATE '2026-05-07'
 WHERE genus = 'Lactobacillus' AND species IN ('casei','paracasei','rhamnosus');
UPDATE organism SET legacy_name = genus || ' ' || species,
                    genus = 'Limosilactobacillus', name_updated_on = DATE '2026-05-07'
 WHERE genus = 'Lactobacillus' AND species IN ('fermentum','reuteri');
UPDATE organism SET legacy_name = genus || ' ' || species,
                    genus = 'Ligilactobacillus', name_updated_on = DATE '2026-05-07'
 WHERE genus = 'Lactobacillus' AND species IN ('animalis','salivarius');
UPDATE organism SET legacy_name = genus || ' ' || species,
                    genus = 'Acidipropionibacterium', name_updated_on = DATE '2026-05-07'
 WHERE genus = 'Propionibacterium' AND species = 'acidipropionici';
-- acidophilus and delbrueckii stay in Lactobacillus, freudenreichii stays in Propionibacterium

-- label view: old name goes on the end so nothing that reads by position breaks
CREATE OR REPLACE VIEW v_label_strains AS
 SELECT s.strain_id,
        o.genus || ' ' || o.species || COALESCE(' subsp. ' || o.subspecies, '') AS organism_name,
        s.deposit_no, s.program, o.legacy_name
   FROM strain s JOIN organism o USING (organism_id)
  WHERE s.status = 'active' AND s.deposit_no IS NOT NULL;

INSERT INTO schema_version (version, script) VALUES ('4.3.0', '4.3.0_taxonomy.sql');
COMMIT;


-- =====================================================================
-- file: 4.3.1_mic_precision.sql       SDB-216
-- Thu 14 May 2026, evening window
-- mic_fix_SDB-216.csv = mic_id plus the value from Olga's original bench
-- files, every result under 0.25 ug/mL
-- =====================================================================
SET application_name = '4.3.1_mic_precision.sql';
BEGIN;

ALTER TABLE mic_result ALTER COLUMN mic_ug_ml TYPE numeric(8,3);   -- was numeric(6,2)

CREATE TEMP TABLE mic_fix (mic_id integer PRIMARY KEY, bench_value numeric(8,3) NOT NULL) ON COMMIT DROP;
\copy mic_fix FROM 'mic_fix_SDB-216.csv' WITH (FORMAT csv, HEADER)

UPDATE mic_result m SET mic_ug_ml = f.bench_value
  FROM mic_fix f
 WHERE f.mic_id = m.mic_id AND m.mic_ug_ml <> f.bench_value;

INSERT INTO schema_version (version, script) VALUES ('4.3.1', '4.3.1_mic_precision.sql');
COMMIT;


-- =====================================================================
-- file: 4.3.2_amr_runs.sql            SDB-213
-- Tried Thu 14 May, failed and rolled back. Run again Fri 15 May with
-- the uq_amr_hit swap added.
-- =====================================================================
SET application_name = '4.3.2_amr_runs.sql';
BEGIN;

CREATE TABLE amr_run (
  run_id            integer PRIMARY KEY,
  software_version  varchar(12) NOT NULL,      -- AMRFinderPlus release
  db_version        varchar(14) NOT NULL,      -- AMRFinderPlus reference database release
  run_on            date NOT NULL,
  run_by            varchar(20) NOT NULL,
  assemblies_run    integer NOT NULL           -- number of assemblies given to the run
);
CREATE TRIGGER trg_audit AFTER INSERT OR UPDATE OR DELETE ON amr_run
  FOR EACH ROW EXECUTE FUNCTION fn_audit('run_id');
GRANT SELECT ON amr_run TO lab_ro;

INSERT INTO amr_run VALUES
  (1, '4.0.23', '2025-07-16.1', '2025-08-11', 'lknight', 165),
  (2, '4.2.7',  '2026-03-24.1', '2026-05-13', 'lknight', 206);

ALTER TABLE amr_hit ADD COLUMN run_id integer REFERENCES amr_run;
ALTER TABLE amr_hit ADD COLUMN is_current boolean NOT NULL DEFAULT true;
COMMENT ON COLUMN amr_hit.is_current IS 'true for hits from the latest run only';

-- keep the old calls, just mark them
UPDATE amr_hit SET run_id = 1, is_current = false;
ALTER TABLE amr_hit ALTER COLUMN run_id SET NOT NULL;

-- 15 May: same gene at the same place is expected once per run
ALTER TABLE amr_hit DROP CONSTRAINT uq_amr_hit;
ALTER TABLE amr_hit ADD CONSTRAINT uq_amr_hit UNIQUE (run_id, assembly_id, contig, start_pos, gene_symbol);

-- db_version now lives in amr_run
ALTER TABLE amr_hit DROP COLUMN db_version;

\copy amr_hit (run_id, assembly_id, gene_symbol, subclass, method, pct_coverage, pct_identity, contig, start_pos, stop_pos, strand) FROM 'amrfinder_run2.csv' WITH (FORMAT csv, HEADER)

CREATE VIEW v_amr_current AS
 SELECT a.strain_id, h.gene_symbol, h.subclass, h.method, h.pct_coverage, h.pct_identity, r.db_version
   FROM amr_hit h JOIN assembly a USING (assembly_id) JOIN amr_run r USING (run_id)
  WHERE h.is_current AND a.is_current;
GRANT SELECT ON v_amr_current TO lab_ro;

-- summary view: count current hits only
CREATE OR REPLACE VIEW v_strain_summary AS
 SELECT s.strain_id, o.genus || ' ' || o.species AS organism_name, s.status, s.program, s.freezer_loc,
        a.assembly_version, a.n50_bp,
        (SELECT count(*) FROM amr_hit h WHERE h.assembly_id = a.assembly_id AND h.is_current) AS amr_hits,
        (SELECT count(DISTINCT m.antimicrobial) FROM mic_result m WHERE m.strain_id = s.strain_id) AS mic_drugs
   FROM strain s JOIN organism o USING (organism_id)
   LEFT JOIN assembly a ON a.strain_id = s.strain_id AND a.is_current;

INSERT INTO schema_version (version, script) VALUES ('4.3.2', '4.3.2_amr_runs.sql');
COMMIT;


-- =====================================================================
-- file: 4.3.3_freezer_split.sql       SDB-214
-- Thu 21 May 2026, evening window
-- =====================================================================
SET application_name = '4.3.3_freezer_split.sql';
BEGIN;

ALTER TABLE strain
  ADD COLUMN freezer      varchar(3),    -- F1 to F3, the -80s
  ADD COLUMN rack         varchar(3),    -- R1 to R6
  ADD COLUMN box          varchar(4),    -- B01 to B16
  ADD COLUMN box_pos      varchar(2),    -- A1 to I9, 81-place box
  ADD COLUMN storage_note varchar(80);   -- anything that is not a -80 box position

UPDATE strain
   SET freezer = split_part(freezer_loc, '-', 1), rack    = split_part(freezer_loc, '-', 2),
       box     = split_part(freezer_loc, '-', 3), box_pos = split_part(freezer_loc, '-', 4)
 WHERE freezer_loc ~ '^F[1-3]-R[1-6]-B[0-9]{2}-[A-I][1-9]$';

-- the ones that do not fit the pattern: keep the text as it was
UPDATE strain SET storage_note = freezer_loc
 WHERE freezer_loc IS NOT NULL AND freezer IS NULL;

DROP VIEW v_strain_summary;
ALTER TABLE strain DROP COLUMN freezer_loc;
CREATE VIEW v_strain_summary AS
 SELECT s.strain_id, o.genus || ' ' || o.species AS organism_name, s.status, s.program,
        s.freezer, s.rack, s.box, s.box_pos,
        a.assembly_version, a.n50_bp,
        (SELECT count(*) FROM amr_hit h WHERE h.assembly_id = a.assembly_id AND h.is_current) AS amr_hits,
        (SELECT count(DISTINCT m.antimicrobial) FROM mic_result m WHERE m.strain_id = s.strain_id) AS mic_drugs
   FROM strain s JOIN organism o USING (organism_id)
   LEFT JOIN assembly a ON a.strain_id = s.strain_id AND a.is_current;
GRANT SELECT ON v_strain_summary TO lab_ro;

INSERT INTO schema_version (version, script) VALUES ('4.3.3', '4.3.3_freezer_split.sql');
COMMIT;


-- =====================================================================
-- file: fix_SDB-211_merge.sql         SDB-211
-- Fri 22 May 2026
-- =====================================================================
SET application_name = 'fix_SDB-211_merge.sql';
BEGIN;
UPDATE mic_result SET strain_id = 'TB-0231' WHERE strain_id = 'TB-0288';
UPDATE assembly   SET strain_id = 'TB-0231', assembly_version = 2, is_current = false WHERE strain_id = 'TB-0288';
UPDATE strain     SET status = 'merged', merged_into = 'TB-0231' WHERE strain_id = 'TB-0288';
COMMIT;


-- =====================================================================
-- file: fix_SDB-219_deposit.sql       SDB-219
-- Tue 26 May 2026
-- =====================================================================
SET application_name = 'fix_SDB-219_deposit.sql';
BEGIN;
UPDATE strain SET deposit_no = 'NRRL B-68241' WHERE strain_id = 'TB-0094' AND deposit_no = 'NRRL B-68214';
COMMIT;


-- =====================================================================
-- file: grant_SDB-220_reg_ro.sql      SDB-220
-- Thu 28 May 2026, evening window
-- =====================================================================
SET application_name = 'grant_SDB-220_reg_ro.sql';
CREATE ROLE reg_ro NOLOGIN;
GRANT SELECT ON v_label_strains, v_amr_current, amr_run, mic_result TO reg_ro;
GRANT reg_ro TO mtidwell;
```

## tickets\_SDB\_2026-05.csv

[Open the file](inputs/tickets_SDB_2026-05.csv) · CSV table, 4 KB

| ticket | opened | requested\_by | subject | details | approved\_by | approved\_on | status | closed\_on | closing\_note |
|---|---|---|---|---|---|---|---|---|---|
| SDB-211 | 2026-04-14 | Chidi Welch | Is TB-0288 really TB-0231? | Same colony type, same carbohydrate profile, same sample. I think one tube got two numbers when we moved the -80 boxes in 2023. Please compare the genomes and if they are the same strain merge them and keep the older number. | Jacqueline Drummond | 2026-05-15 | Closed | 2026-05-22 | Merged into TB-0231. Tube labels corrected by Chidi. |
| SDB-212 | 2026-04-20 | Miguel Tidwell | Current names for the old Lactobacillus species | We still list everything under Lactobacillus. Journals, EFSA and NCBI have used the 2020 names for years and reviewers keep asking. Please change the genus to the current one for the species that moved, and P. acidipropionici to Acidipropionibacterium. Our printed labels and state feed … | Deepa Tesfaye | 2026-05-04 | Closed | 2026-05-07 | 12 names changed. Old name is in legacy\_name. |
| SDB-213 | 2026-04-22 | Deepa Tesfaye | Re-run AMR screening with the current reference database | Our AMR calls were made last August and the AMRFinderPlus database has had several releases since. Please re-run every assembly with the current release. Keep the old calls so we can show what changed, but make it clear which ones are current. | Deepa Tesfaye | 2026-04-24 | Closed | 2026-05-15 | All assemblies re-run. Old calls kept and marked. |
| SDB-214 | 2026-04-27 | Marvin Grant | Split the freezer location into separate columns | I want to sort and count by box and find empty places. Right now it is all one string and some of them are typed differently. Freezer, rack, box and position, each in its own column. If something will not split just keep the text and I will go look in the freezer. | Deepa Tesfaye | 2026-05-05 | Closed | 2026-05-22 | Split. Six did not fit the pattern, list sent to Marvin. |
| SDB-215 | 2026-04-29 | Larry Wong | Table for field trial results by strain | Would like trial site, treatment, dose and result tied to the strain number so I can pull everything on one strain at once. |   |   | On hold |   | Deepa wants to settle the trial data format first. Look at again in July. |
| SDB-216 | 2026-05-05 | Olga Bailey | Low MIC values are being rounded | My bench sheet says 0.016 for TB-0294 clindamycin and the database says 0.02. Looks like everything with three decimals is off. These go into the safety files so they need to match the dilution series: 0.008, 0.016, 0.032, 0.063, 0.125. | Deepa Tesfaye | 2026-05-06 | Closed | 2026-05-15 | Checked 20 against bench sheets, all match now. No result moved across an EFSA cut-off. - Olga |
| SDB-217 | 2026-05-06 | Chidi Welch | Load spring isolates, 14 strains | Eight from the Deaf Smith County silage bunker and six from the Randall County rumen samples. TB-0412 to TB-0425. Assemblies are done and in /data/assemblies. | Deepa Tesfaye | 2026-05-07 | Closed | 2026-05-08 | Loaded. |
| SDB-218 | 2026-05-11 | Marvin Grant | Discontinue TB-0163 | Acetic acid yield was under spec in two of three bunker trials. We are dropping it from the silage program. Keep the vials. | Jacqueline Drummond | 2026-05-12 | Closed | 2026-05-12 | Status changed in the front end. - Chidi |
| SDB-219 | 2026-05-15 | Miguel Tidwell | Deposit number wrong for TB-0094 | Database and label list say NRRL B-68214. The deposit receipt says NRRL B-68241. Two digits swapped when it was typed in. The label proof for the 50 lb silage inoculant pouch has the right number, I checked. | Jacqueline Drummond | 2026-05-22 | Closed | 2026-05-26 | Corrected. Checked against the receipt with Miguel. |
| SDB-220 | 2026-05-18 | Miguel Tidwell | Read access for regulatory | I would like to look up label strains, resistance genes and MICs myself when I am putting a safety file together. Read only is fine. | Deepa Tesfaye | 2026-05-20 | Closed | 2026-05-28 | Role reg\_ro created and given to Miguel. |
| SDB-221 | 2026-05-19 | Larry Wong | List of active P. acidilactici strains with MICs | For the calf trial. A spreadsheet is fine. |   |   | Closed | 2026-05-19 | Sent as xlsx. Query only. |
| SDB-222 | 2026-05-28 | Linh Knight | TB-0198 assembly file failed the weekly check | Checksum of /data/assemblies/TB-0198\_v1.fasta does not match assembly.sha256. See work log. |   |   | Open |   |   |

## work\_log\_2026-05.txt

[Open the file](inputs/work_log_2026-05.txt) · text, 7 KB

```
StrainDB work log, May 2026
Linh Knight. Newest at the bottom. Pasted output is trimmed.
Evening window is Thursday from 17:30, front end closed while scripts run.
Nightly dump is 23:30 to /backup/nightly. Dumps I take before a change go to /backup/pre.

----------------------------------------------------------------------
Tue 5 May
Olga stopped by about 14:00 with a bench sheet. TB-0294 clindamycin is 0.016
on the sheet and 0.02 in the database. SDB-216. It is the column type,
numeric(6,2). Postgres rounds on the way in and says nothing. It has been
that way since I built mic_result in 4.0, last September, so every low value
we ever loaded is rounded. What is in there now under 0.25:

   mic_ug_ml | count
  -----------+-------
        0.01 |     1      should be 0.008
        0.02 |     4      should be 0.016
        0.03 |    16      should be 0.032
        0.06 |    54      should be 0.063
        0.13 |   102      should be 0.125

99 strains have at least one of these. 0.25 and up are fine. I still have
all of Olga's bench files so I can put back the real numbers and not guess.
Same load scripts, only the column was wrong.

Thu 7 May
Dump before: /backup/pre/straindb_20260507_1719.dump
17:34 ran 4.3.0_taxonomy.sql (SDB-212). 12 UPDATEs expected, 12 done.
Changed in organism only, organism_id and taxid are the same as before.
154 strains now show a new name through the views.

Fri 8 May
09:22 loaded Chidi's spring isolates, TB-0412 to TB-0425 (SDB-217).
  isolation_source 2, strain 14, assembly 14. No separate dump, last
  night's is fine. No MICs for these yet, Olga has them on her list for July.

Tue 12 May
Chidi set TB-0163 to discontinued in the front end, SDB-218.

Wed 13 May
AMRFinderPlus 4.2.7 with database 2026-03-24.1 finished on all 206 assemblies.
41 of them had never been screened: 27 loaded since last August and the 14
from Friday. Output is checked and ready to load.

Thu 14 May
Dump before: /backup/pre/straindb_20260514_1721.dump
17:36 ran 4.3.1_mic_precision.sql (SDB-216). UPDATE 177. Olga is checking some.
18:12 ran 4.3.2_amr_runs.sql (SDB-213). Failed:

  psql:4.3.2_amr_runs.sql:51: ERROR:  duplicate key value violates unique
  constraint "uq_amr_hit"
  DETAIL:  Key (assembly_id, contig, start_pos, gene_symbol)=
  (3, contig_11, 29427, bla) already exists.
  CONTEXT:  COPY amr_hit, line 2
  ROLLBACK

My mistake. uq_amr_hit allows a gene once per position on an assembly, and
now that we keep the old calls the new run has most of the same ones again.
I tested on an empty amr_hit table so it did not show up. Everything is in
one transaction so nothing was changed, amr_hit still has its 95 rows.
Front end open again 18:30.

Fri 15 May
Added run_id to the constraint. Tested on a restored copy this time.
Dump before: /backup/pre/straindb_20260515_1248.dump
13:05 ran 4.3.2_amr_runs.sql again, front end closed for ten minutes.
  amr_run 2 rows, amr_hit UPDATE 95 then COPY 114. Good.
Anyone who queries amr_hit directly will now get old and new calls together
unless they filter. v_amr_current has only the current ones.
Deepa has the comparison of old and new calls already.
16:40 started copying the raw reads to /backup/tmp_amr, to free up space on
/data over the weekend.

Tue 19 May
08:40 Paul noticed there is no nightly dump since Friday.

  -rw-r----- 1 postgres  41M May 15 23:30 straindb_20260515.dump
  -rw-r----- 1 postgres    0 May 16 23:30 straindb_20260516.dump
  -rw-r----- 1 postgres    0 May 17 23:30 straindb_20260517.dump
  -rw-r----- 1 postgres    0 May 18 23:30 straindb_20260518.dump

  pg_dump: error: could not write to output file: No space left on device

That was me. The reads filled /backup on Saturday. The warning mail went to
Paul's old mailbox so nobody saw it.
10:05 moved tmp_amr to /scratch. 10:12 ran the dump by hand, 41M, restored it
to a test database and the row counts match. Nothing was lost, but whatever
was typed in between Friday 23:30 and 10:12 today had no backup.
Paul changed the warning mail to go to him and to straindb@tbfmicrobials.com.
Wed morning: last night's dump is there, 41M.

Wed 20 May
Jacqueline says the History tab times out. It looks up audit_log by table
and record and there is no index for that, the table is near 90,000 lines.
15:20 Paul added one by hand:
  CREATE INDEX CONCURRENTLY idx_audit_table_record
    ON audit_log (table_name, record_id);
No ticket. I told Deepa before he ran it and she said fine. Tab opens in
under a second now.

Thu 21 May
Dump before: /backup/pre/straindb_20260521_1718.dump
17:33 ran 4.3.3_freezer_split.sql (SDB-214). UPDATE 266, then UPDATE 6 for the
ones that do not fit:
  TB-0026  LN2 dewar 1, cane 4
  TB-0068  F1/R2/B05/C3
  TB-0137  F2-R1-B08
  TB-0208  LN2 dewar 1, cane 7
  TB-0274  see Marvin
  TB-0306  F3-R4-B11-?
Their text is in storage_note now. Sent Marvin the list. Four strains never
had a location at all (TB-0056, TB-0071, TB-0088, TB-0340), those stay blank.
freezer_loc is gone from strain and from v_strain_summary. Front end was
changed to the new columns at the same time. Marvin and Olga know, I have not
told anyone else.

Fri 22 May
TB-0288 and TB-0231 (SDB-211, PRB-26-005): fastANI 99.99, 2 SNPs across the
whole assembly. Same strain. Chidi is right about the two labels, they both
come from the tube moved in the March 2023 freezer clear-out. Jacqueline
approved last week.
Dump before: /backup/pre/straindb_20260522_0906.dump
09:15 ran fix_SDB-211_merge.sql. mic_result 9, assembly 1, strain 1.
TB-0231 keeps its own assembly as the current one.

Tue 26 May
11:02 fixed the deposit number on TB-0094 (SDB-219), B-68214 to B-68241.
Miguel read it off the receipt to me. No separate dump, used Monday's nightly.

Wed 27 May
Marvin found two of the six in the freezer and filled them in, TB-0068 and
TB-0137. Four to go.

Thu 28 May
Weekly file check mail, 06:00:

  /data/assemblies/TB-0198_v1.fasta: FAILED
  sha256sum: WARNING: 1 computed checksum did NOT match

File date is 27 May 16:02, so somebody opened and saved it, or copied over it.
It still has 2 contigs and 2,434,151 bp, the same as the assembly table, so my
guess is line endings, but I have not compared it. The database record was
not touched. There is a good copy in the Sunday file backup of 24 May.
To do: compare the two, put the good one back, run the check again.
Opened SDB-222. Until then nobody should use that file.
17:31 ran grant_SDB-220_reg_ro.sql, Miguel can log in and read his four things.
No separate dump, last night's is fine.

Fri 29 May
Nothing open except TB-0198 and Marvin's four tubes. Not done: anything for
Larry's trial table (SDB-215), that waits until July.
Month-end exports made Sunday night by cron: schema dump, audit log.
```
