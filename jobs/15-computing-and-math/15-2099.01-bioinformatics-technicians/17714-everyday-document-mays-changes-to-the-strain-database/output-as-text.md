# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## StrainDB\_change\_notice\_2026-05.docx

[Open the file](output/StrainDB_change_notice_2026-05.docx) · Word document, 37 KB

**To:** everyone who uses StrainDB**  
From:** Bioinformatics**  
Date:** June 3, 2026**  
Database version:** 4.3.3 (was 4.2.3)

#### What you need to do

- **If a saved query uses freezer_loc,** it now stops with an error. Use freezer, rack, box and box_pos instead, in strain or v_strain_summary. Anything that is not a -80 box position is in strain.storage_note.

- **If a saved query reads amr_hit,** it now gets old (August 2025) and new calls together. Use v_amr_current for the new ones only. A query that names amr_hit.db_version stops with an error; that column is in amr_run now. So does one that joins amr_hit to assembly with the plain "is_current" from the April notice; write assembly.is_current AND amr_hit.is_current.

- **If you search by species name,** 12 species have a new genus (below) and the old names no longer find them. Use the new name, or search organism.legacy_name.

- **If you use MIC values below 0.25 ug/mL,** export them again. Before May 14 they were rounded: 0.125 was stored as 0.13, 0.063 as 0.06. Change any query that looks for the rounded value. 177 results on 99 strains were corrected; none crossed an EFSA cut-off.

- **If you work with TB-0288,** use TB-0231; they are the same strain. All results are there now, so TB-0231 has two sets of MIC results.

- **If you have noted the deposit number of TB-0094,** the right one is NRRL B-68241, not B-68214.

If you only use the front end, it already has the new freezer fields. The last four points still apply to you.

#### What changed

- **Names.** Lactobacillus plantarum is now Lactiplantibacillus; buchneri and hilgardii, Lentilactobacillus; brevis, Levilactobacillus; casei, paracasei and rhamnosus, Lacticaseibacillus; fermentum and reuteri, Limosilactobacillus; animalis and salivarius, Ligilactobacillus. Propionibacterium acidipropionici is now Acidipropionibacterium. 154 strains are affected. Printed labels and state feed registrations keep the old names until each one renews; v_label_strains shows both.

- **Resistance genes.** All 206 assemblies were screened in May with the current database. 41 had never been screened, so their 0 meant "not screened". v_strain_summary now counts the new run only.

- **Strains.** TB-0412 to TB-0425 are in, with assemblies, no MIC results yet. TB-0163 is discontinued.

- **Front end.** The History tab no longer times out.

#### Known problems

- **TB-0198:** do not use the file TB-0198_v1.fasta. It failed the file check on May 28 and has not been repaired yet. Its database record is not affected.

#### Questions

Write to straindb@tbfmicrobials.com. The full list is in the StrainDB database record, CHG‑26‑018 to CHG‑26‑027.

## StrainDB\_database\_record\_2026.xlsx

[Open the file](output/StrainDB_database_record_2026.xlsx) · Excel workbook, 27 KB

**Sheet: Read Me**

- StrainDB database record 2026
- Tierra Blanca Feed Microbials, Amarillo, TX
- Database: straindb (PostgreSQL 16) on tbf-data1
- Current version: 4.3.3
- Record complete to: 2026-05-31
- Kept by: Bioinformatics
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
| CHG-26-018 | 2026-05-07 | SDB-212 | Structure and data | organism, v\_label\_strains | Added columns legacy\_name varchar(80) and name\_updated\_on date. Genus changed to the current name for 12 species: 11 that left Lactobacillus, and P. acidipropionici, now Acidipropionibacterium. Old names kept in legacy\_name. legacy\_name added as the last column of v\_label\_strains. organism\_id and … | Journals, EFSA and NCBI use the 2020 names. Labels and state feed registrations stay under the old names until each one renews, so Regulatory needs both names side by side. | organism 12 edited | Miguel Tidwell | Deepa Tesfaye | Linh Knight | 4.3.0\_taxonomy.sql | straindb\_20260507\_1719.dump | 4.3.0 | 154 strains show a new genus in the views. Searches for Lactobacillus or Propionibacterium by name return fewer strains; search on the new name or on organism.legacy\_name. |   |
| CHG-26-019 | 2026-05-08 | SDB-217 | Data load | strain, assembly, isolation\_source | Added 14 isolates, TB-0412 to TB-0425, with first assemblies and 2 source records. | Spring isolation round: 8 from the Deaf Smith County silage bunker, 6 from the Randall County rumen samples. | strain 14 added; assembly 14 added; isolation\_source 2 added | Chidi Welch | Deepa Tesfaye | Linh Knight | intake\_load.py batch 2026-05 | nightly 2026-05-07 | 4.3.0 | 14 new strains in searches. No MIC results yet. |   |
| CHG-26-020 | 2026-05-12 | SDB-218 | Controlled field | strain | Status of TB-0163 changed from active to discontinued. | Acetic acid yield was under spec in two of three bunker trials. Dropped from the silage program. Vials kept. | strain 1 edited | Marvin Grant | Jacqueline Drummond | Chidi Welch | front end | nightly 2026-05-11 | 4.3.0 | Drops out of lists that show active strains only. |   |
| CHG-26-021 | 2026-05-14 | SDB-216 | Structure and data | mic\_result | mic\_ug\_ml changed from numeric(6,2) to numeric(8,3). Results under 0.25 ug/mL that had been rounded were put back to the bench value: 0.008 (1), 0.016 (4), 0.032 (16), 0.063 (54), 0.125 (102). | The column kept only two decimals, so low MICs did not match the bench sheets or the dilution series used in the safety files. | mic\_result 177 edited | Olga Bailey | Deepa Tesfaye | Linh Knight | 4.3.1\_mic\_precision.sql, with mic\_fix\_SDB-216.csv | straindb\_20260514\_1721.dump | 4.3.1 | MICs show three decimals. Filters on the rounded values (0.01, 0.02, 0.03, 0.06, 0.13) miss these results now. Lists exported before 14 May still have the rounded values. | PRB-26-006 |
| CHG-26-022 | 2026-05-15 | SDB-213 | Structure and data | amr\_run, amr\_hit, v\_amr\_current, v\_strain\_summary | New table amr\_run, one row per screening run. amr\_hit: run\_id and is\_current added, db\_version dropped (now in amr\_run), run\_id added to uq\_amr\_hit. The 95 hits from August 2025 kept as run 1, not current. Loaded 114 hits from run 2, AMRFinderPlus 4.2.7 with database 2026-03-24.1, all 206 … | The calls were from August 2025 and the reference database has had several releases since. 41 of the 206 assemblies had never been screened. Old calls kept so the change can be shown. | amr\_run 2 added; amr\_hit 95 edited; amr\_hit 114 added | Deepa Tesfaye | Deepa Tesfaye | Linh Knight | 4.3.2\_amr\_runs.sql | straindb\_20260515\_1248.dump | 4.3.2 | amr\_hit returns old and new calls together unless you filter on is\_current. v\_amr\_current has the current ones only. amr\_hit.db\_version is gone; join to amr\_run on run\_id. assembly has an is\_current too, so put the table name in front in joins. amr\_hits in v\_strain\_summary changes for some strains. | PRB-26-007 |
| CHG-26-023 | 2026-05-20 | none | Structure | audit\_log | Index idx\_audit\_table\_record on audit\_log (table\_name, record\_id). | Jacqueline asked; the History tab in the front end timed out. No ticket. Deepa agreed before it was run. | none | Jacqueline Drummond | Deepa Tesfaye | Paul Jordan | by hand, CREATE INDEX CONCURRENTLY | nightly 2026-05-19 | 4.3.2 | History tab opens in under a second. | PRB-26-010 |
| CHG-26-024 | 2026-05-21 | SDB-214 | Structure and data | strain, v\_strain\_summary | freezer\_loc split into new columns freezer, rack, box and box\_pos, then dropped. New column storage\_note for anything that is not a -80 box position. 266 strains split. 6 did not fit and their text went to storage\_note: TB-0026, TB-0068, TB-0137, TB-0208, TB-0274, TB-0306. v\_strain\_summary rebuilt … | To sort and count by box and find empty places. The single text field was typed in different ways. | strain 272 edited | Marvin Grant | Deepa Tesfaye | Linh Knight | 4.3.3\_freezer\_split.sql | straindb\_20260521\_1718.dump | 4.3.3 | freezer\_loc is gone from strain and v\_strain\_summary; queries that name it stop with an error. Use freezer, rack, box, box\_pos, and storage\_note in strain. Front end changed at the same time. |   |
| CHG-26-025 | 2026-05-22 | SDB-211 | Controlled field | strain, mic\_result, assembly | Merged TB-0288 into TB-0231. MIC results and assembly moved to TB-0231; the moved assembly is version 2 and not current. TB-0288 set to status merged, merged\_into TB-0231. Its freezer position was not cleared. | Same strain: fastANI 99.99, 2 SNPs across the whole assembly. Both labels come from one tube moved in the March 2023 freezer clear-out. TB-0231 is the older number. | strain 1 edited; mic\_result 9 edited; assembly 1 edited | Chidi Welch | Jacqueline Drummond | Linh Knight | fix\_SDB-211\_merge.sql | straindb\_20260522\_0906.dump | 4.3.3 | Use TB-0231, which now has both sets of MIC results and two assemblies, its own being the current one. TB-0288 still opens but has no results of its own. | PRB-26-005 |
| CHG-26-026 | 2026-05-26 | SDB-219 | Controlled field | strain | deposit\_no of TB-0094 corrected from NRRL B-68214 to NRRL B-68241. | Two digits were swapped when it was typed in. Checked against the deposit receipt. | strain 1 edited | Miguel Tidwell | Jacqueline Drummond | Linh Knight | fix\_SDB-219\_deposit.sql | nightly 2026-05-25 | 4.3.3 | TB-0094 shows the right number in v\_label\_strains. Lists taken before 26 May have the wrong one. | PRB-26-008 |
| CHG-26-027 | 2026-05-28 | SDB-220 | Access | v\_label\_strains, v\_amr\_current, amr\_run, mic\_result | Created role reg\_ro with SELECT on these four. Given to Miguel. | So Regulatory can look up label strains, resistance genes and MICs for safety files without asking. | none | Miguel Tidwell | Deepa Tesfaye | Linh Knight | grant\_SDB-220\_reg\_ro.sql | nightly 2026-05-27 | 4.3.3 | Miguel can connect with his own login and read these four. Nothing changes for anyone else. |   |

**Sheet: Problem Log**

| Problem Log 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Problem no. | Date found | Found by | What went wrong | Where | Cause | What it affected | What was done | Related change | Date closed | Status |
| PRB-26-001 | 2026-01-13 | Jacqueline Drummond | Edits made in the front end showed straindb\_ui in the audit table, not the person. | audit\_log.db\_user | Front end was connecting with one shared login. | Front-end edits from 2026-01-05 to 2026-01-13, 21 audit lines. The values themselves were right. | Front end set back to personal logins. The 21 lines were matched to people from the web server log; list kept with the ticket, SDB-173. | none | 2026-01-14 | Closed |
| PRB-26-002 | 2026-02-27 | Chidi Welch | Intake file would not load. | intake\_load.py | File saved from Excel in Windows-1252, and a "µ" in the notes column stopped the loader. | No records lost. Load held up half a day. | File saved again as UTF-8. The loader now checks the encoding first and says which line is wrong. | none | 2026-02-27 | Closed |
| PRB-26-003 | 2026-03-10 | Paul Jordan | No nightly backup for 9 March. | straindb nightly dump | Server restarted for updates at 23:24 and was still down at 23:30. | One night. Last good backup before it was 8 March. No data lost. | Dump run by hand at 07:55 on 10 March. Updates moved to 05:00. | none | 2026-03-10 | Closed |
| PRB-26-004 | 2026-03-24 | Miguel Tidwell | Label list included two discontinued strains, TB-0056 and TB-0071. | v\_label\_strains | The view checked for a deposit number but not for status. | Seen on a draft label list on 24 March. Nothing had been printed from it. | View changed to active strains only. | CHG-26-013 | 2026-03-26 | Closed |
| PRB-26-005 | 2026-04-14 | Chidi Welch | TB-0288 looks like the same strain as TB-0231. | strain | One tube got two numbers. Both labels come from the tube moved in the March 2023 freezer clear-out. | Two sets of MIC results and two assemblies under two numbers. | Assemblies compared: fastANI 99.99, 2 SNPs, same strain. TB-0288 merged into TB-0231, the older number. Tube labels corrected by Chidi. Ticket SDB-211. | CHG-26-025 | 2026-05-22 | Closed |
| PRB-26-006 | 2026-05-05 | Olga Bailey | Low MIC values were rounded to two decimals. TB-0294 clindamycin is 0.016 on the bench sheet and was 0.02 in the database. | mic\_result.mic\_ug\_ml | Column type was numeric(6,2) since the table was built in 4.0 (September 2025). PostgreSQL rounds on the way in without a message. | 177 results under 0.25 ug/mL, on 99 strains. 0.25 and above were right. No result moved across an EFSA cut-off. | Column changed to three decimals and the 177 values put back from the original bench files on 14 May. Olga checked 20 against the bench sheets, all match. Ticket SDB-216. | CHG-26-021 | 2026-05-15 | Closed |
| PRB-26-007 | 2026-05-14 | Linh Knight | AMR script 4.3.2 stopped with a duplicate key error. | amr\_hit, uq\_amr\_hit | uq\_amr\_hit allowed a gene once per position on an assembly. With the old calls kept, the new run had most of the same ones again. It had been tested on an empty amr\_hit, so it did not show. | No data changed; the whole script rolled back and amr\_hit still had its 95 rows. Change live one day late. The audit log skips from 88677 to 88870: those 192 numbers were used by the rolled-back run, no lines were removed. | run\_id added to the constraint. Tested on a restored copy, then run again on 15 May without errors. Ticket SDB-213. | CHG-26-022 | 2026-05-15 | Closed |
| PRB-26-008 | 2026-05-15 | Miguel Tidwell | Deposit number of TB-0094 was wrong, NRRL B-68214 instead of NRRL B-68241. | strain.deposit\_no | Two digits swapped when it was typed in. | TB-0094 in the database and in the label list. The label proof for the 50 lb silage inoculant pouch had the right number. | Corrected on 26 May and checked against the deposit receipt with Miguel. Ticket SDB-219. | CHG-26-026 | 2026-05-26 | Closed |
| PRB-26-009 | 2026-05-19 | Paul Jordan | No nightly backup for 16, 17 and 18 May. The dump files were there but empty. | straindb nightly dump, /backup | /backup was full. Raw reads copied to /backup/tmp\_amr from 15 May filled it on 16 May. The warning mail went to an old mailbox of Paul's, so nobody saw it. | Three nights. No backup of anything entered between 15 May 23:30 and 19 May 10:12; the audit log has 4 single edits in that time, all on 18 May. No data lost. | Reads moved to /scratch. Dump run by hand at 10:12 on 19 May, restored to a test database, row counts match. Warning mail now goes to Paul and to straindb@tbfmicrobials.com. Nightly dump of 19 May checked, normal size. | none | 2026-05-19 | Closed |
| PRB-26-010 | 2026-05-20 | Jacqueline Drummond | History tab in the front end timed out. | audit\_log | The tab looks up audit\_log by table and record. There was no index for that and the table is near 90,000 lines. | Record history could not be opened in the front end. The audit lines themselves were right. | Paul added an index the same day. The tab opens in under a second. | CHG-26-023 | 2026-05-20 | Closed |
| PRB-26-011 | 2026-05-28 | Linh Knight | TB-0198 assembly file failed the weekly file check. Its checksum does not match assembly.sha256. | /data/assemblies/TB-0198\_v1.fasta | Not known yet. The file is dated 27 May 16:02, so it was saved again or copied over. It still has 2 contigs and 2,434,151 bp, the same as the assembly table, so it may only be line endings. Not compared yet. | One file. The assembly record in the database was not touched. Nobody should use the file until this is closed. | Nothing changed yet. Ticket SDB-222 is open, with Bioinformatics. To do: compare the file with the good copy in the Sunday file backup of 24 May, put the good copy back, run the check again. | none |   | Open |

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
| organism | legacy\_name | varchar(80) | yes |   | Genus and species before the last name change. Blank if never renamed |   | 4.3.0 | CHG-26-018 | In use |
| organism | name\_updated\_on | date | yes |   | Date genus or species was last changed in StrainDB |   | 4.3.0 | CHG-26-018 | In use |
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
| strain | program | varchar(20) | yes |   | Product line the strain was isolated for | silage, feedlot | 4.0 |   | In use |
| strain | notes | text | yes |   | Free text |   | 4.0 |   | In use |
| strain | freezer | varchar(3) | yes |   | The -80 freezer the working vials are in | F1 to F3 | 4.3.3 | CHG-26-024 | In use |
| strain | rack | varchar(3) | yes |   | Rack in the freezer | R1 to R6 | 4.3.3 | CHG-26-024 | In use |
| strain | box | varchar(4) | yes |   | Box in the rack | B01 to B16 | 4.3.3 | CHG-26-024 | In use |
| strain | box\_pos | varchar(2) | yes |   | Place in the box | A1 to I9, 81-place box | 4.3.3 | CHG-26-024 | In use |
| strain | storage\_note | varchar(80) | yes |   | Where the vials are when it is not a -80 box position | free text, e.g. LN2 dewar 1, cane 4 | 4.3.3 | CHG-26-024 | In use |
| strain | source | varchar(120) | yes |   | Where it was isolated from, as typed. Replaced by source\_id |   | 4.0 | CHG-26-008 | Dropped in 4.2.0 |
| strain | freezer\_loc | varchar(40) | yes |   | Where the working vials are, as typed. Replaced by freezer, rack, box, box\_pos and storage\_note | usually F2-R3-B07-C5 | 4.0 | CHG-26-024 | Dropped in 4.3.3 |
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
| amr\_hit | assembly\_id | integer | no | Foreign key to assembly; part of uq\_amr\_hit (with run\_id) | Assembly the hit is on | assembly.assembly\_id | 4.0 | CHG-26-022 | In use |
| amr\_hit | gene\_symbol | varchar(30) | no | Part of uq\_amr\_hit (with run\_id) | Resistance gene as named by AMRFinderPlus |   | 4.0 | CHG-26-022 | In use |
| amr\_hit | subclass | varchar(60) | yes |   | Drug subclass from AMRFinderPlus |   | 4.0 |   | In use |
| amr\_hit | method | varchar(12) | yes |   | How AMRFinderPlus made the call | EXACTX, BLASTX, PARTIALX | 4.0 |   | In use |
| amr\_hit | pct\_coverage | numeric(5,2) | yes |   | Share of the reference protein covered | % | 4.0 |   | In use |
| amr\_hit | pct\_identity | numeric(5,2) | yes |   | Identity to the reference protein | % | 4.0 |   | In use |
| amr\_hit | contig | varchar(40) | no | Part of uq\_amr\_hit (with run\_id) | Contig name in the FASTA |   | 4.0 | CHG-26-022 | In use |
| amr\_hit | start\_pos | integer | no | Part of uq\_amr\_hit (with run\_id) | First base of the hit | bp, 1-based | 4.0 | CHG-26-022 | In use |
| amr\_hit | stop\_pos | integer | no |   | Last base of the hit | bp, 1-based | 4.0 |   | In use |
| amr\_hit | strand | char(1) | yes |   | Strand | + or - | 4.0 |   | In use |
| amr\_hit | run\_id | integer | no | Foreign key to amr\_run; part of uq\_amr\_hit | Screening run the hit came from | amr\_run.run\_id | 4.3.2 | CHG-26-022 | In use |

… (30 more rows in the original file)

**Sheet: Views and Indexes**

| Views and Indexes |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Object | Kind | On / built from | What it is for | Columns | Added in | Last change | Status |
| v\_strain\_summary | View | strain, organism, assembly, amr\_hit, mic\_result | One row per strain for the front-end list and for quick look-ups | strain\_id, organism\_name, status, program, freezer, rack, box, box\_pos, assembly\_version, n50\_bp, amr\_hits, mic\_drugs | 4.0 | CHG-26-024 | In use |
| v\_label\_strains | View | strain, organism | Active strains with a deposit number, for labels and registrations | strain\_id, organism\_name, deposit\_no, program, legacy\_name | 4.0 | CHG-26-018 | In use |
| v\_amr\_current | View | amr\_hit, assembly, amr\_run | AMR calls from the latest run, on the current assembly of each strain | strain\_id, gene\_symbol, subclass, method, pct\_coverage, pct\_identity, db\_version | 4.3.2 | CHG-26-022 | In use |
| idx\_mic\_strain | Index | mic\_result | MIC tab in the front end | strain\_id | 4.2.0 | CHG-26-009 | In use |
| idx\_audit\_changed\_at | Index | audit\_log | Monthly audit export | changed\_at | 4.1.1 |   | In use |
| idx\_audit\_table\_record | Index | audit\_log | History tab in the front end | table\_name, record\_id | 4.3.2 | CHG-26-023 | In use |

**Sheet: Access**

| Access |   |   |   |   |   |
|---|---|---|---|---|---|
| Role | Who has it | Can read | Can edit | Created | Last change |
| lab\_ro | Marvin Grant, Olga Bailey, Larry Wong, Deepa Tesfaye | All tables and views | nothing | 2026-02-12 | CHG-26-007 |
| reg\_ro | Miguel Tidwell | v\_label\_strains, v\_amr\_current, amr\_run, mic\_result | nothing | 2026-05-28 | CHG-26-027 |
| straindb\_edit | Chidi Welch, Olga Bailey, Marvin Grant, through the front end; straindb\_loader | organism, isolation\_source, strain, assembly, amr\_hit, mic\_result | same tables, add and edit, no delete | 2025-09-18 |   |
| straindb\_admin | Linh Knight, Paul Jordan | everything | everything | 2025-09-18 |   |
