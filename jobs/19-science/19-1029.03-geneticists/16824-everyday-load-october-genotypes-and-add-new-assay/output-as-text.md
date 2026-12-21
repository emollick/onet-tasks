# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## rcgd\_2026-10.sqlite

[Open the file](output/rcgd_2026-10.sqlite) · SQLite database, 2.7 MB

**Table: donor** (865 rows)

| donor\_id | sex | birth\_year | abo\_rh | program | status | merged\_into | added\_on |
|---|---|---|---|---|---|---|---|
| KD1707887 | M | 1966 | O+ | GEN | active |   | 2026-02-05 |
| KD1863839 | M | 1953 | B+ | SCP | merged | KD1088339 | 2026-02-05 |
| KD2564472 | F | 1991 | A+ | SCP | active |   | 2026-02-05 |
| KD2197508 | M | 1978 | A+ | SCP | active |   | 2026-02-05 |
| KD2592990 | F | 1952 | B+ | SCP | active |   | 2026-02-05 |
| KD1396905 | F | 1963 | A- | SCP | active |   | 2026-02-05 |
| KD2492082 | M | 1995 | O+ | SCP | active |   | 2026-02-05 |
| KD1847734 | M | 1975 | O+ | SCP | active |   | 2026-02-05 |
| KD1926165 | F | 1959 | O+ | SCP | active |   | 2026-02-05 |
| KD1256326 | F | 1987 | B+ | SCP | merged | KD2217604 | 2026-02-05 |
| KD2660137 | M | 2000 | O+ | GEN | active |   | 2026-02-05 |
| KD2989325 | F | 1967 | O+ | GEN | active |   | 2026-02-05 |
| KD1250245 | F | 1977 | B+ | GEN | active |   | 2026-02-05 |
| KD1583276 | F | 2003 | B+ | GEN | active |   | 2026-02-05 |
| KD2763864 | M | 2002 | A+ | GEN | active |   | 2026-02-05 |

… (850 more rows in the original file)

**Table: specimen** (906 rows)

| specimen\_id | donor\_id | collected\_on | site |
|---|---|---|---|
| W097826105441 | KD1707887 | 2026-01-09 | Jamaica |
| W097826100984 | KD1088339 | 2026-01-02 | Downtown Brooklyn |
| W097826105111 | KD2564472 | 2026-01-09 | Mobile 5 |
| W097825321749 | KD2197508 | 2025-12-30 | Mobile 5 |
| W097826105524 | KD2592990 | 2026-01-10 | Jamaica |
| W097826104141 | KD1396905 | 2026-01-07 | Jamaica |
| W097826101354 | KD2492082 | 2026-01-03 | Fordham |
| W097826101486 | KD1847734 | 2026-01-03 | Union Square |
| W097825321498 | KD1926165 | 2025-12-30 | Harlem |
| W097826102903 | KD2217604 | 2026-01-05 | Mobile 2 |
| W097826106029 | KD2660137 | 2026-01-10 | Fordham |
| W097826101608 | KD2989325 | 2026-01-03 | Mobile 5 |
| W097826104773 | KD1250245 | 2026-01-08 | Mobile 2 |
| W097826102578 | KD1583276 | 2026-01-05 | Harlem |
| W097826105589 | KD2763864 | 2026-01-10 | Mobile 2 |

… (891 more rows in the original file)

**Table: assay** (2 rows)

| assay\_id | name | vendor | marker\_count | rule\_set | active\_from | retired\_on | export\_strand |
|---|---|---|---|---|---|---|---|
| EP18 | ErythroPlex 18 | Calloway Biosystems | 18 | RS-2 | 2024-11-04 | 2026-09-15 | coding |
| EP24 | ErythroPlex 24 | Calloway Biosystems | 24 | RS-3 | 2026-10-06 |   | plus |

**Table: marker** (24 rows)

| marker\_id | marker\_code | gene | system | transcript | hgvs\_c | ref\_base | var\_base | meaning | gene\_strand |
|---|---|---|---|---|---|---|---|---|---|
| 1 | GYPA\_59 | GYPA | MNS | NM\_002099.8 | c.59C&gt;T | C | T | C = M, T = N | minus |
| 2 | GYPB\_143 | GYPB | MNS | NM\_002100.6 | c.143C&gt;T | C | T | C = s, T = S | minus |
| 3 | RHCE\_307 | RHCE | RH | NM\_020485.8 | c.307C&gt;T | C | T | C = c, T = C | minus |
| 4 | RHCE\_676 | RHCE | RH | NM\_020485.8 | c.676G&gt;C | G | C | G = e, C = E | minus |
| 5 | RHCE\_733 | RHCE | RH | NM\_020485.8 | c.733C&gt;G | C | G | G = VS | minus |
| 6 | LU\_230 | BCAM | LU | NM\_005581.5 | c.230G&gt;A | G | A | G = Lub, A = Lua | plus |
| 7 | KEL\_578 | KEL | KEL | NM\_000420.3 | c.578C&gt;T | C | T | C = k, T = K | minus |
| 8 | KEL\_841 | KEL | KEL | NM\_000420.3 | c.841C&gt;T | C | T | C = Kpb, T = Kpa | minus |
| 9 | KEL\_1790 | KEL | KEL | NM\_000420.3 | c.1790T&gt;C | T | C | T = Jsb, C = Jsa | minus |
| 10 | FY\_125 | ACKR1 | FY | NM\_002036.4 | c.125G&gt;A | G | A | G = Fya, A = Fyb | plus |
| 11 | FY\_m67 | ACKR1 | FY | NM\_002036.4 | c.-67T&gt;C | T | C | C = GATA box, no red cell expression | plus |
| 12 | JK\_838 | SLC14A1 | JK | NM\_015865.7 | c.838G&gt;A | G | A | G = Jka, A = Jkb | plus |
| 13 | DI\_2561 | SLC4A1 | DI | NM\_000342.4 | c.2561C&gt;T | C | T | C = Dib, T = Dia | minus |
| 14 | YT\_1057 | ACHE | YT | NM\_000665.5 | c.1057C&gt;A | C | A | C = Yta, A = Ytb | minus |
| 15 | SC\_169 | ERMAP | SC | NM\_001017922.2 | c.169G&gt;A | G | A | G = Sc1, A = Sc2 | plus |

… (9 more rows in the original file)

**Table: assay\_marker** (42 rows)

| assay\_id | marker\_id | probe\_id |
|---|---|---|
| EP18 | 1 | GYPA\_59 |
| EP18 | 2 | GYPB\_143 |
| EP18 | 3 | RHCE\_307 |
| EP18 | 4 | RHCE\_676 |
| EP18 | 5 | RHCE\_733 |
| EP18 | 6 | BCAM\_230 |
| EP18 | 7 | KEL\_578 |
| EP18 | 8 | KEL\_841 |
| EP18 | 9 | KEL\_1790 |
| EP18 | 10 | ACKR1\_125 |
| EP18 | 11 | ACKR1\_m67 |
| EP18 | 12 | SLC14A1\_838 |
| EP18 | 13 | SLC4A1\_2561 |
| EP18 | 14 | ACHE\_1057 |
| EP18 | 15 | ERMAP\_169 |

… (27 more rows in the original file)

**Table: run** (12 rows)

| run\_id | assay\_id | run\_date | operator | source\_file | load\_id |
|---|---|---|---|---|---|
| R26-002 | EP18 | 2026-01-15 | JO | EP18\_R26-002.csv | 2026-01 |
| R26-006 | EP18 | 2026-02-12 | JO | EP18\_R26-006.csv | 2026-02 |
| R26-009 | EP18 | 2026-03-12 | BB | EP18\_R26-009.csv | 2026-03 |
| R26-013 | EP18 | 2026-04-14 | JO | EP18\_R26-013.csv | 2026-04 |
| R26-016 | EP18 | 2026-05-14 | BB | EP18\_R26-016.csv | 2026-05 |
| R26-019 | EP18 | 2026-06-11 | JO | EP18\_R26-019.csv | 2026-06 |
| R26-022 | EP18 | 2026-07-16 | JO | EP18\_R26-022.csv | 2026-07 |
| R26-025 | EP18 | 2026-08-13 | BB | EP18\_R26-025.csv | 2026-08 |
| R26-028 | EP18 | 2026-09-15 | JO | EP18\_R26-028.csv | 2026-09 |
| R26-031 | EP24 | 2026-10-06 | JO | EP24\_R26-031.csv | 2026-10 |
| R26-033 | EP24 | 2026-10-15 | BB | EP24\_R26-033.csv | 2026-10 |
| R26-036 | EP24 | 2026-10-27 | JO | EP24\_R26-036.csv | 2026-10 |

**Table: genotype** (17,802 rows)

| specimen\_id | marker\_id | run\_id | call |
|---|---|---|---|
| W097825321498 | 1 | R26-002 | CT |
| W097825321498 | 2 | R26-002 | CC |
| W097825321498 | 3 | R26-002 | CC |
| W097825321498 | 4 | R26-002 | GC |
| W097825321498 | 5 | R26-002 | CC |
| W097825321498 | 6 | R26-002 | GG |
| W097825321498 | 7 | R26-002 | CC |
| W097825321498 | 8 | R26-002 | CC |
| W097825321498 | 9 | R26-002 | TT |
| W097825321498 | 10 | R26-002 | AA |
| W097825321498 | 11 | R26-002 | CC |
| W097825321498 | 12 | R26-002 | GA |
| W097825321498 | 13 | R26-002 | CC |
| W097825321498 | 14 | R26-002 | CC |
| W097825321498 | 15 | R26-002 | GG |

… (17,787 more rows in the original file)

**Table: antigen** (37 rows)

| isbt\_no | symbol | system | prevalence |
|---|---|---|---|
| 002001 | M | MNS | poly |
| 002002 | N | MNS | poly |
| 002003 | S | MNS | poly |
| 002004 | s | MNS | poly |
| 002005 | U | MNS | high |
| 004002 | C | RH | poly |
| 004003 | E | RH | poly |
| 004004 | c | RH | poly |
| 004005 | e | RH | poly |
| 004010 | V | RH | low |
| 004020 | VS | RH | low |
| 005001 | Lua | LU | low |
| 005002 | Lub | LU | high |
| 006001 | K | KEL | low |
| 006002 | k | KEL | high |

… (22 more rows in the original file)

**Table: phenotype\_rule** (330 rows)

| rule\_id | rule\_set | isbt\_no | result |
|---|---|---|---|
| 1 | RS-2 | 002001 | + |
| 2 | RS-2 | 002001 | + |
| 3 | RS-2 | 002001 | - |
| 4 | RS-2 | 002002 | - |
| 5 | RS-2 | 002002 | + |
| 6 | RS-2 | 002002 | + |
| 7 | RS-2 | 002003 | - |
| 8 | RS-2 | 002003 | + |
| 9 | RS-2 | 002003 | + |
| 10 | RS-2 | 002003 | - |
| 11 | RS-2 | 002004 | + |
| 12 | RS-2 | 002004 | + |
| 13 | RS-2 | 002004 | - |
| 14 | RS-2 | 002004 | - |
| 15 | RS-2 | 002005 | + |

… (315 more rows in the original file)

**Table: rule\_condition** (550 rows)

| rule\_id | marker\_id | call |
|---|---|---|
| 1 | 1 | CC |
| 2 | 1 | CT |
| 3 | 1 | TT |
| 4 | 1 | CC |
| 5 | 1 | CT |
| 6 | 1 | TT |
| 7 | 2 | CC |
| 8 | 2 | CT |
| 9 | 2 | TT |
| 10 | 2 | DEL |
| 11 | 2 | CC |
| 12 | 2 | CT |
| 13 | 2 | TT |
| 14 | 2 | DEL |
| 15 | 2 | CC |

… (535 more rows in the original file)

**Table: predicted\_phenotype** (30,701 rows)

| donor\_id | isbt\_no | result | rule\_set | specimen\_id | updated\_on |
|---|---|---|---|---|---|
| KD1043688 | 002001 | + | RS-3 | W097826272236 | 2026-11-09 |
| KD1043688 | 002002 | - | RS-3 | W097826272236 | 2026-11-09 |
| KD1043688 | 002003 | + | RS-3 | W097826272236 | 2026-11-09 |
| KD1043688 | 002004 | + | RS-3 | W097826272236 | 2026-11-09 |
| KD1043688 | 002005 | + | RS-3 | W097826272236 | 2026-11-09 |
| KD1043688 | 004002 | + | RS-3 | W097826272236 | 2026-11-09 |
| KD1043688 | 004003 | - | RS-3 | W097826272236 | 2026-11-09 |
| KD1043688 | 004004 | - | RS-3 | W097826272236 | 2026-11-09 |
| KD1043688 | 004005 | + | RS-3 | W097826272236 | 2026-11-09 |
| KD1043688 | 004010 | - | RS-3 | W097826272236 | 2026-11-09 |
| KD1043688 | 004020 | - | RS-3 | W097826272236 | 2026-11-09 |
| KD1043688 | 005001 | - | RS-3 | W097826272236 | 2026-11-09 |
| KD1043688 | 005002 | + | RS-3 | W097826272236 | 2026-11-09 |
| KD1043688 | 006001 | - | RS-3 | W097826272236 | 2026-11-09 |
| KD1043688 | 006002 | + | RS-3 | W097826272236 | 2026-11-09 |

… (30,686 more rows in the original file)

**Table: hold** (17 rows)

| hold\_id | specimen\_id | run\_id | well | reason | detail | opened\_on | closed\_on | resolution |
|---|---|---|---|---|---|---|---|---|
| 1 | W097826122940 | R26-006 | F05 | LOWCALL | 14 of 18 markers called | 2026-03-05 | 2026-04-07 | Repeat passed in R26-009 |
| 2 | W097826159387 | R26-013 | E02 | LOWCALL | 15 of 18 markers called | 2026-05-06 | 2026-06-04 | Repeat passed in R26-016 |
| 3 | W097826178640 | R26-016 | C08 | LOWCALL | 12 of 18 markers called | 2026-06-04 | 2026-07-08 | Repeat passed in R26-019 |
| 4 | W097826189021 | R26-019 | B02 | LOWCALL | 14 of 18 markers called | 2026-07-08 | 2026-09-03 | No material left, redraw not received |
| 5 | W097826215791 | R26-022 | F04 | LOWCALL | 12 of 18 markers called | 2026-08-06 | 2026-09-03 | Repeat passed in R26-025 |
| 6 | W097826254531 | R26-028 | E03 | LOWCALL | 14 of 18 markers called | 2026-10-07 | 2026-11-09 | Repeat passed in R26-036 |
| 7 | W097826252219 | R26-028 | H06 | LOWCALL | 13 of 18 markers called | 2026-10-07 |   |   |
| 8 | W097826266935 | R26-031 | C09 | LOWCALL | 17 of 24 markers called | 2026-11-09 | 2026-11-09 | Repeat passed in R26-036 |
| 9 | W097826263598 | R26-031 | A10 | LOWCALL | 13 of 24 markers called | 2026-11-09 | 2026-11-09 | Repeat passed in R26-036 |
| 10 | W097826266286 | R26-031 | B10 | DISCORD | Differs from W097826249641 (R26-028, EP18) at 1 of 18 shared markers, on file / new: JK\_838 GA/GG. All other shared markers agree and no other donor on file matches, so this looks like one wrong JK\_838 call (a missed A allele on R26-031 or a false one on R26-028), not a sample mix-up. | 2026-11-09 |   |   |
| 11 | W097826268218 | R26-031 | E12 | LOWCALL | 16 of 24 markers called. Repeat on R26-036 C01: 16 of 24 | 2026-11-09 |   |   |
| 12 | W097826266985 | R26-033 | C03 | LOWCALL | 15 of 24 markers called | 2026-11-09 |   |   |
| 13 | W097826270322 | R26-033 | C05 | DISCORD | Differs from W097826211212 (R26-022, EP18) at 6 of 17 shared markers, on file / new: GYPA\_59 TT/CC, RHCE\_733 CC/CG, FY\_125 GA/AA, FY\_m67 TC/CC, JK\_838 GA/GG, DO\_793 GG/AA. Calls match KD2312918 (file specimen W097826233166) at all 18 shared markers, and KD2312918's new specimen W097826269695 is in … | 2026-11-09 |   |   |
| 14 | W097826269695 | R26-033 | D05 | DISCORD | Differs from W097826233166 (R26-025, EP18) at 7 of 18 shared markers, on file / new: GYPA\_59 CC/TT, RHCE\_307 CC/CT, RHCE\_733 CG/CC, FY\_125 AA/GA, FY\_m67 CC/TC, JK\_838 GG/GA, DO\_793 AA/GG. Calls match KD2589692 (file specimen W097826211212) at all 17 shared markers, and KD2589692's new specimen … | 2026-11-09 |   |   |
| 15 | W097826270708 | R26-033 | E08 | NOREG | 24 of 24 markers called. DIN was scanned, not typed. It is not in the October donor extract and not on file, and no extract DIN is one digit or one swapped pair away. | 2026-11-09 |   |   |

… (2 more rows in the original file)

**Table: load\_log** (10 rows)

| load\_id | loaded\_on | loaded\_by | runs | specimens\_loaded | holds\_opened | donors\_added | note |
|---|---|---|---|---|---|---|---|
| 2026-01 | 2026-02-05 | S. Mitchell | R26-002 | 73 | 0 | 73 |   |
| 2026-02 | 2026-03-05 | S. Mitchell | R26-006 | 76 | 1 | 76 |   |
| 2026-03 | 2026-04-07 | S. Mitchell | R26-009 | 75 | 0 | 75 |   |
| 2026-04 | 2026-05-06 | S. Mitchell | R26-013 | 75 | 1 | 75 |   |
| 2026-05 | 2026-06-04 | S. Mitchell | R26-016 | 70 | 1 | 67 |   |
| 2026-06 | 2026-07-08 | S. Austin | R26-019 | 74 | 1 | 74 |   |
| 2026-07 | 2026-08-06 | S. Mitchell | R26-022 | 67 | 1 | 67 |   |
| 2026-08 | 2026-09-03 | S. Mitchell | R26-025 | 77 | 0 | 74 |   |
| 2026-09 | 2026-10-07 | S. Mitchell | R26-028 | 70 | 2 | 68 |   |
| 2026-10 | 2026-11-09 | S. Mitchell | R26-031,R26-033,R26-036 | 249 | 10 | 216 | First EP24 load. Database structure 2.4. KD1256326 merged into KD2217604, KD1863839 into KD1088339. R26-033 A11 loaded as W097826267564 (typing error in export, bench correction). |

**Table: schema\_change** (5 rows)

| version | applied\_on | applied\_by | description |
|---|---|---|---|
| 2.0 | 2024-12-02 | S. Austin | Moved from the Access file to SQLite. EP18 panel set up as the only assay; pre-EP18 results left in the old file. |
| 2.1 | 2025-03-18 | S. Austin | Added hold table (holds were a separate spreadsheet). |
| 2.2 | 2025-08-26 | S. Mitchell | Phenotype rules moved out of the load script into phenotype\_rule and rule\_condition. |
| 2.3 | 2026-01-20 | S. Mitchell | Results before 2026 archived to rcgd\_archive\_2025. Added v\_rare\_donor and donor.merged\_into. |
| 2.4 | 2026-11-09 | S. Mitchell | EP24 added: assay row, six markers (FY\_265, GYPB\_230, GYPB\_270p5, DO\_323, DO\_350, RHCE\_1006), antigens Hy and Joa, rule set RS-3. New columns assay.export\_strand and marker.gene\_strand. EP18 retired, last run 2026-09-15. |

## RCGD\_Database\_Guide\_v2.4.docx

[Open the file](output/RCGD_Database_Guide_v2.4.docx) · Word document, 45 KB

Database guide: structure, conventions and monthly load

| **Version** | **Date**   | **By**      | **Change**                                                                                                                        |
|-------------|------------|-------------|-----------------------------------------------------------------------------------------------------------------------------------|
| 2.0         | 2024-12-02 | S. Austin   | First SQLite version. Replaces the Access file.                                                                                   |
| 2.1         | 2025-03-18 | S. Austin   | Hold table added.                                                                                                                 |
| 2.2         | 2025-08-26 | S. Mitchell | Phenotype rules moved into tables (section 6).                                                                                    |
| 2.3         | 2026-01-20 | S. Mitchell | 2025 results archived. Rare donor view and donor merges added.                                                                    |
| 2.4         | 2026-11-09 | S. Mitchell | EP24 added: six markers, Hy and Joa, rule set RS-3 (section 6). Export strand and gene strand recorded (section 4). EP18 retired. |

#### 1. What it is for

RCGD holds array genotypes for donors in our typing program and the red cell antigen phenotypes predicted from them. Hospital Services searches it for antigen-negative units, the Immunohematology Reference Laboratory (IRL) uses it for rare donor requests and relabeling, and the bench uses it to see what still needs repeating. One file is released per load, named rcgd_YYYY-MM.sqlite for the month in which the runs were done. Released files are never edited; the next load starts from a copy.

#### 2. Tables

| **Table**                      | **One row per**             | **Notes**                                                                                                                                                                                       |
|--------------------------------|-----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| donor                          | donor                       | donor_id comes from the donor system (KD + 7 digits). status is active, inactive or merged. merged_into is filled only for merged records. added_on is the load date.                           |
| specimen                       | accepted specimen           | specimen_id is the 13-character DIN (section 3). Held specimens are not here.                                                                                                                   |
| assay                          | assay version               | rule_set names the phenotype rules that go with it. retired_on is the date of its last run. export_strand is the strand the vendor export reports: coding or plus.                              |
| marker                         | variant                     | HGVS coding description on the listed transcript. ref_base and var_base are coding-strand bases. meaning is a short plain note. gene_strand is the GRCh38 strand the gene is on: plus or minus. |
| assay_marker                   | marker on an assay          | probe_id is the column name in the vendor export.                                                                                                                                               |
| run                            | array run                   | load_id links it to the load that brought it in.                                                                                                                                                |
| genotype                       | specimen and marker         | One result per marker per specimen, including NC. Comes from the run that was accepted.                                                                                                         |
| antigen                        | antigen                     | ISBT number without spaces, e.g. 008001 for Fy(a). prevalence is high, low or poly.                                                                                                             |
| phenotype_rule, rule_condition | rule; marker call in a rule | See section 6.                                                                                                                                                                                  |
| predicted_phenotype            | donor and antigen           | The current prediction, with the specimen and rule set it came from. updated_on is the load date on which the row was last rebuilt.                                                             |
| hold                           | specimen kept out           | See section 5. closed_on is empty while it is open.                                                                                                                                             |
| load_log                       | monthly load                | runs is a comma-separated list. specimens_loaded counts new specimen rows, holds_opened new hold rows, donors_added new donor rows.                                                             |
| schema_change                  | version of the database     | Same version number as this guide.                                                                                                                                                              |
| v_rare_donor (view)            | active donor and antigen    | Donors predicted negative for a high-prevalence antigen, plus U variant (U reported as +w). Hy+w donors are listed under Joa, because they are Jo(a-).                                          |

#### 3. Identifiers

A DIN is stored as the 13 characters of the ISBT 128 donation number: facility code (5), year (2), sequence (6). Barcode scans carry a leading = and two flag characters at the end (00 for us). Hand-typed ones usually have spaces. Remove all of that before matching. The DIN belongs to the donation, so one donor can have several.

The donor extract is the authority on which donor a DIN belongs to. It lists everything drawn for genotyping in the period, whether or not it has been run yet, plus any earlier specimen that was repeated. Only donors with a loaded specimen are added to the donor table.

When the donor system finds that one person was registered twice, the extract shows the retired number in merged_from next to the surviving donor_id. Add the surviving donor if it is not here yet, move the retired donor's specimens to it, set the retired record to merged with merged_into filled, and delete its predictions. The survivor's predictions are then rebuilt from all its specimens. Do merges before anything else in the load.

#### 4. Calls

Genotypes are stored as two coding-strand bases with no separator, reference base first: GG, GA, AA. Exports are not all on the coding strand. assay.export_strand says which strand an assay reports, and marker.gene_strand says which strand the gene is on.

- EP18 reports coding. The bases go in as they come, apart from the separator and the order.

- EP24 reports the plus strand of GRCh38. For a gene on the minus strand, complement both bases, then put the reference base first: KEL_578 A/G is stored as CT. For a gene on the plus strand, only the separator and the order change.

- RHCE_676 and RHCE_733 must be complemented too. Their two bases pair with each other, so an unconverted call still looks valid but means the opposite: RHCE_676 C/C on EP24 is GG, which is E- e+. At every other minus-strand marker an unconverted call shows a base that is not in ref_base or var_base.

NC means no call. DEL means no signal at any GYPB probe, which is how a homozygous GYPB deletion shows up; it counts as a called marker. EP24 reports it at all three GYPB probes and it is stored at all three. A donor with one deleted GYPB copy looks homozygous for the other allele.

#### 5. Monthly load

1.  Copy the last released file and work on the copy. Make any structural or reference changes first (section 9).

2.  Check the controls on each run. The positive control must match the product insert at every marker (the EP24 insert prints its control as exported, on the plus strand) and the NTC must be NC throughout. If either fails, the whole run is held as CONTROL. Control wells are not loaded.

3.  Take the runs in date order. Match each DIN to the donor extract, using any corrections from the bench. A DIN that cannot be matched is held as NOREG.

4.  A specimen needs a call at 90% or more of the assay's markers (EP18: 17 of 18, EP24: 22 of 24). Below that it is held as LOWCALL.

5.  If the donor already has an accepted specimen, compare every marker the two have in common, ignoring NC. Any difference holds the new specimen as DISCORD. What is on file stays as it is. Put the markers and both calls in detail, with anything that helps the bench decide what to pull.

6.  Load the rest: donor if new, specimen, genotypes. Nothing from a held specimen goes in apart from its hold row.

7.  Rebuild predictions for every donor who gained a specimen or was part of a merge.

8.  Fill in load_log and produce the load workbook (section 8).

There is one hold row per specimen, kept on the run and well where the problem was first seen. If a repeat is loaded, close the row with the load date and say in resolution which run passed. This applies to holds from earlier loads and to holds opened in the same load. EP18 is retired, so its open holds are repeated on EP24 and need 22 of 24. If a repeat fails again, the row stays open and the repeat is added to detail.

#### 6. Phenotype rules

Predictions are built from phenotype_rule and rule_condition and from nothing else. Each rule gives one result for one antigen. It applies when the specimen has every call listed for it in rule_condition. Each assay has its own rule set; older sets stay in place because older specimens still use them.

- Write out every combination of calls at the markers an antigen depends on, plus DEL where GYPB is involved, so that exactly one rule fits any full set of calls.

- Results are + , +w (weak or variant expression), - and IND (combination that cannot be resolved).

- If any marker the antigen depends on is NC, no rule fits and the prediction is NT (not typed).

RS-2, the EP18 set, treats FY c.-67C as being on the FY\*B allele unless the donor has too few FY\*B copies to account for it. It predicts V+ VS+ for any c.733G, because EP18 cannot separate V+ VS+ from V- VS+.

RS-3, the EP24 set, has the same rules as RS-2 for every antigen not in the table below, including VS, s and Fya. It reports V and VS separately, using RHCE_1006.

| **Antigen** | **Markers**                    | **RS-3 result**                                                                                                                                                                                                 |
|-------------|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| S           | GYPB_143, GYPB_230, GYPB_270p5 | Each c.230T or c.270+5T silences one c.143T copy. + if any c.143T copy is left, otherwise -. DEL is -.                                                                                                          |
| U           | GYPB_143, GYPB_230, GYPB_270p5 | +w if no GYPB copy is left unsilenced (the donor is S- s-), otherwise +. DEL is -.                                                                                                                              |
| V           | RHCE_733, RHCE_1006            | \+ if any c.733G copy is without c.1006T, otherwise -.                                                                                                                                                          |
| Fyb         | FY_125, FY_m67, FY_265         | Leave out FY\*B copies silenced by c.-67C, as in RS-2. + if any remaining copy is without c.265T, +w if all have it, - if none remain. c.-67C and c.265T are taken to be on separate copies, so AA TC CT is +w. |
| Hy          | DO_323, DO_350                 | \- for c.323 TT. +w for c.350 TT, or for one c.323T with one c.350T. Otherwise +.                                                                                                                               |
| Joa         | DO_323, DO_350                 | \- for c.323 TT, c.350 TT, or one of each. Otherwise +.                                                                                                                                                         |

RS-3 gives IND when there are more copies of a change than of the allele it is found on:

- S and U: c.230T and c.270+5T together outnumber c.143T.

- V: c.1006T outnumbers c.733G.

- Fyb: c.265T outnumbers c.125A. FY_125 GA with FY_m67 TC and FY_265 CT is also IND, because one FY\*B copy cannot be given both changes and the array does not show phase.

- Hy and Joa: c.323T and c.350T together come to more than two.

#### 7. Which specimen a prediction comes from

Predict each specimen with the rule set of the assay it was run on. Then, for each antigen, use the most recently collected specimen that gives something other than NT. If all are NT, the prediction is NT. Donors have rows for every antigen covered by at least one of their specimens' rule sets, so someone only ever run on EP18 has no row for an antigen EP18 does not cover (Hy and Joa).

#### 8. Load workbook

RCGD_load_YYYY-MM.xlsx goes out with the database. It has three sheets.

| **Sheet**           | **Used by** | **Contents**                                                                                                                                                                                                                                                                                                                     |
|---------------------|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Summary             | Director    | For each run: date, assay, specimens on the plate, control result, loaded, held by reason. Then totals for the load and for the database: active donors, specimens, donors in the rare donor view.                                                                                                                               |
| Holds               | Bench       | Every hold open at the end of the load, including those from earlier loads: DIN, donor, run, well, reason, detail, date opened, what the bench needs to do.                                                                                                                                                                      |
| Changed predictions | IRL         | Every donor and antigen where a prediction of +, +w or - on file before the load now reads differently: donor, ABO/Rh, antigen, old, new, old and new specimen, and the calls behind the change. NT that has been filled in is not a change. For merged donors, compare with what was on file under either number and show both. |

#### 9. Changing the database

New assays, markers, antigens and columns are added; existing ones are not renamed or removed, because Hospital Services queries them directly. Reference rows for a new assay come from its product insert. Always fill export_strand for a new assay and gene_strand for a new marker, because calls cannot be converted without them. Any change to structure or reference tables gets the next version number, a row in schema_change, and the same version of this guide with the tables and appendices brought up to date.

#### Appendix A. Assays

| **Assay** | **Name**                             | **Markers** | **Rule set** | **Export strand** | **First run** | **Last run** |
|-----------|--------------------------------------|-------------|--------------|-------------------|---------------|--------------|
| EP18      | ErythroPlex 18 (Calloway Biosystems) | 18          | RS-2         | coding            | 2024-11-04    | 2026-09-15   |
| EP24      | ErythroPlex 24 (Calloway Biosystems) | 24          | RS-3         | plus              | 2026-10-06    |              |

#### Appendix B. Markers

| **Code**   | **Transcript** | **Variant** | **Gene strand** | **Meaning**                          | **EP18 probe** | **EP24 probe** |
|------------|----------------|-------------|-----------------|--------------------------------------|----------------|----------------|
| GYPA_59    | NM_002099.8    | c.59C\>T    | minus           | C = M, T = N                         | GYPA_59        | GYPA_59        |
| GYPB_143   | NM_002100.6    | c.143C\>T   | minus           | C = s, T = S                         | GYPB_143       | GYPB_143       |
| RHCE_307   | NM_020485.8    | c.307C\>T   | minus           | C = c, T = C                         | RHCE_307       | RHCE_307       |
| RHCE_676   | NM_020485.8    | c.676G\>C   | minus           | G = e, C = E                         | RHCE_676       | RHCE_676       |
| RHCE_733   | NM_020485.8    | c.733C\>G   | minus           | G = VS                               | RHCE_733       | RHCE_733       |
| LU_230     | NM_005581.5    | c.230G\>A   | plus            | G = Lub, A = Lua                     | BCAM_230       | BCAM_230       |
| KEL_578    | NM_000420.3    | c.578C\>T   | minus           | C = k, T = K                         | KEL_578        | KEL_578        |
| KEL_841    | NM_000420.3    | c.841C\>T   | minus           | C = Kpb, T = Kpa                     | KEL_841        | KEL_841        |
| KEL_1790   | NM_000420.3    | c.1790T\>C  | minus           | T = Jsb, C = Jsa                     | KEL_1790       | KEL_1790       |
| FY_125     | NM_002036.4    | c.125G\>A   | plus            | G = Fya, A = Fyb                     | ACKR1_125      | ACKR1_125      |
| FY_m67     | NM_002036.4    | c.-67T\>C   | plus            | C = GATA box, no red cell expression | ACKR1_m67      | ACKR1_m67      |
| JK_838     | NM_015865.7    | c.838G\>A   | plus            | G = Jka, A = Jkb                     | SLC14A1_838    | SLC14A1_838    |
| DI_2561    | NM_000342.4    | c.2561C\>T  | minus           | C = Dib, T = Dia                     | SLC4A1_2561    | SLC4A1_2561    |
| YT_1057    | NM_000665.5    | c.1057C\>A  | minus           | C = Yta, A = Ytb                     | ACHE_1057      | ACHE_1057      |
| SC_169     | NM_001017922.2 | c.169G\>A   | plus            | G = Sc1, A = Sc2                     | ERMAP_169      | ERMAP_169      |
| DO_793     | NM_021071.4    | c.793A\>G   | minus           | A = Doa, G = Dob                     | ART4_793       | ART4_793       |
| CO_134     | NM_198098.4    | c.134C\>T   | plus            | C = Coa, T = Cob                     | AQP1_134       | AQP1_134       |
| LW_299     | NM_001544.5    | c.299A\>G   | plus            | A = LWa, G = LWb                     | ICAM4_299      | ICAM4_299      |
| FY_265     | NM_002036.4    | c.265C\>T   | plus            | T = weak Fyb (FY\*X)                 |                | ACKR1_265      |
| GYPB_230   | NM_002100.6    | c.230C\>T   | minus           | T = GYPB(NY), S silenced, U variant  |                | GYPB_230       |
| GYPB_270p5 | NM_002100.6    | c.270+5G\>T | minus           | T = GYPB(P2), S silenced, U variant  |                | GYPB_270p5     |
| DO_323     | NM_021071.4    | c.323G\>T   | minus           | T = Hy- Jo(a-)                       |                | ART4_323       |
| DO_350     | NM_021071.4    | c.350C\>T   | minus           | T = Hy+w Jo(a-)                      |                | ART4_350       |
| RHCE_1006  | NM_020485.8    | c.1006G\>T  | minus           | T with 733G = V- VS+                 |                | RHCE_1006      |

#### Appendix C. Antigens

| **System** | **Antigens (ISBT number)**                                                     | **High prevalence** |
|------------|--------------------------------------------------------------------------------|---------------------|
| MNS        | M (002001), N (002002), S (002003), s (002004), U (002005)                     | U                   |
| RH         | C (004002), E (004003), c (004004), e (004005), V (004010), VS (004020)        | none                |
| LU         | Lua (005001), Lub (005002)                                                     | Lub                 |
| KEL        | K (006001), k (006002), Kpa (006003), Kpb (006004), Jsa (006006), Jsb (006007) | k, Kpb, Jsb         |
| FY         | Fya (008001), Fyb (008002)                                                     | none                |
| JK         | Jka (009001), Jkb (009002)                                                     | none                |
| DI         | Dia (010001), Dib (010002)                                                     | Dib                 |
| YT         | Yta (011001), Ytb (011002)                                                     | Yta                 |
| SC         | Sc1 (013001), Sc2 (013002)                                                     | Sc1                 |
| DO         | Doa (014001), Dob (014002), Hy (014004), Joa (014005)                          | Hy, Joa             |
| CO         | Coa (015001), Cob (015002)                                                     | Coa                 |
| LW         | LWa (016005), LWb (016007)                                                     | LWa                 |

## RCGD\_load\_2026-10.xlsx

[Open the file](output/RCGD_load_2026-10.xlsx) · Excel workbook, 11 KB

**Sheet: Summary**

| RCGD load 2026-10 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Loaded 2026-11-09. Database file rcgd\_2026-10.sqlite, structure 2.4. |   |   |   |   |   |   |   |   |   |
| Runs |   |   |   |   |   |   |   |   |   |
| Run | Date | Assay | Specimens on plate | Control result | Loaded | Held LOWCALL | Held DISCORD | Held NOREG | Held CONTROL |
| R26-031 | 2026-10-06 | EP24 | 94 | Pass. EC-24 as insert at 24 of 24, NTC all NC. | 90 | 3 | 1 | 0 | 0 |
| R26-033 | 2026-10-15 | EP24 | 94 | Pass. EC-24 as insert at 24 of 24, NTC all NC. | 89 | 2 | 2 | 1 | 0 |
| R26-036 | 2026-10-27 | EP24 | 72 | Pass. EC-24 as insert at 24 of 24, NTC all NC. | 70 | 2 | 0 | 0 | 0 |
| Total |   |   | 260 |   | 249 | 7 | 3 | 1 | 0 |
| Held columns count plate wells. W097826268218 failed on both R26-031 and R26-036 and has one hold row, so the 11 held wells make 10 new hold rows. R26-036 included five repeats: four passed and are counted as loaded. |   |   |   |   |   |   |   |   |   |
| This load |   |   |   |   |   |   |   |   |   |
| Item | Count | Note |   |   |   |   |   |   |   |
| Specimens loaded | 249 |   |   |   |   |   |   |   |   |
| Donors added | 216 | Includes KD2217604, the surviving number of a merge. |   |   |   |   |   |   |   |
| Donors merged | 2 | KD1256326 into KD2217604, KD1863839 into KD1088339. |   |   |   |   |   |   |   |
| Holds opened | 10 | 6 LOWCALL, 3 DISCORD, 1 NOREG. Three of these also closed in this load. |   |   |   |   |   |   |   |
| Holds closed | 4 | 3 from this load and W097826254531 from September. All repeats passed in R26-036. |   |   |   |   |   |   |   |
| Changed predictions | 11 | In 10 donors. See the Changed predictions sheet. |   |   |   |   |   |   |   |
| Database |   |   |   |   |   |   |   |   |   |
| Item | Before load | After load |   |   |   |   |   |   |   |
| Active donors | 627 | 841 |   |   |   |   |   |   |   |
| Specimens | 657 | 906 |   |   |   |   |   |   |   |
| Donors in the rare donor view | 15 | 28 |   |   |   |   |   |   |   |
| Open holds | 2 | 8 |   |   |   |   |   |   |   |

**Sheet: Holds**

| DIN | Donor | Run | Well | Reason | Detail | Opened | What the bench needs to do |
|---|---|---|---|---|---|---|---|
| W097826252219 | Not in RCGD, see September extract | R26-028 | H06 | LOWCALL | 13 of 18 markers called | 2026-10-07 | Repeat from original DNA, on EP24 because EP18 is retired. It is on the November list. Needs 22 of 24 to pass. |
| W097826266286 | KD1198460 | R26-031 | B10 | DISCORD | Differs from W097826249641 (R26-028, EP18) at 1 of 18 shared markers, on file / new: JK\_838 GA/GG. All other shared markers agree and no other donor on file matches, so this looks like one wrong JK\_838 call (a missed A allele on R26-031 or a false one on R26-028), not a sample mix-up. | 2026-11-09 | Repeat this DIN and W097826249641 together on EP24 from original DNA and compare JK\_838. If this DIN reads GA it can load. If both read GG, the R26-028 result on file is the wrong one. Serology for Jk(b) would confirm either way. |
| W097826268218 | KD1981246 | R26-031 | E12 | LOWCALL | 16 of 24 markers called. Repeat on R26-036 C01: 16 of 24 | 2026-11-09 | The same DNA has now failed twice. Make a new extraction from the original sample. If there is none left, ask for a redraw. |
| W097826266985 | KD2824090 | R26-033 | C03 | LOWCALL | 15 of 24 markers called | 2026-11-09 | Repeat from original DNA. It is on the November list. |
| W097826270322 | KD2589692 | R26-033 | C05 | DISCORD | Differs from W097826211212 (R26-022, EP18) at 6 of 17 shared markers, on file / new: GYPA\_59 TT/CC, RHCE\_733 CC/CG, FY\_125 GA/AA, FY\_m67 TC/CC, JK\_838 GA/GG, DO\_793 GG/AA. Calls match KD2312918 (file specimen W097826233166) at all 18 shared markers, and KD2312918's new specimen W097826269695 is in … | 2026-11-09 | Check the plate map and tube labels for C05 and D05. Re-extract from both original samples and rerun W097826270322 and W097826269695 on EP24. Do not just exchange the two results. |
| W097826269695 | KD2312918 | R26-033 | D05 | DISCORD | Differs from W097826233166 (R26-025, EP18) at 7 of 18 shared markers, on file / new: GYPA\_59 CC/TT, RHCE\_307 CC/CT, RHCE\_733 CG/CC, FY\_125 AA/GA, FY\_m67 CC/TC, JK\_838 GG/GA, DO\_793 AA/GG. Calls match KD2589692 (file specimen W097826211212) at all 17 shared markers, and KD2589692's new specimen … | 2026-11-09 | Same job as W097826270322: rerun the two together from new extractions. |
| W097826270708 | Not known | R26-033 | E08 | NOREG | 24 of 24 markers called. DIN was scanned, not typed. It is not in the October donor extract and not on file, and no extract DIN is one digit or one swapped pair away. | 2026-11-09 | Check the DIN on the tube. If it is right, ask the donor system team for the registration. The calls are good, so it can load from this run once the DIN has a donor. No rerun needed unless the tube says something else. |
| W097826277706 | KD2997774 | R26-036 | C08 | LOWCALL | 19 of 24 markers called | 2026-11-09 | Repeat from original DNA. New this load and not on the November list, so please add it. |

**Sheet: Changed predictions**

| Donor | ABO/Rh | Antigen | Old | New | Old specimen | New specimen | Calls behind the change |
|---|---|---|---|---|---|---|---|
| KD1146159 | O+ | V | + | - | W097826107018 | W097826268260 | EP18: RHCE\_733 CG. EP24: RHCE\_733 CG, RHCE\_1006 GT. The only c.733G copy also carries c.1006T, which gives V- VS+. VS stays +. |
| KD1208123 | A+ | S | + | - | W097826134311 | W097826264074 | EP18: GYPB\_143 TT. EP24: GYPB\_143 TT, GYPB\_230 CC, GYPB\_270p5 TT. Every S copy is GYPB(P2), so no S. |
| KD1208123 | A+ | U | + | +w | W097826134311 | W097826264074 | EP18: GYPB\_143 TT. EP24: GYPB\_143 TT, GYPB\_230 CC, GYPB\_270p5 TT. No GYPB copy without GYPB(P2): U variant. The donor is now in the rare donor view. |
| KD1240470 | O+ | Fyb | + | +w | W097826133028 | W097826275377 | EP18: FY\_125 GA, FY\_m67 TT. EP24: FY\_125 GA, FY\_m67 TT, FY\_265 CT. The only FY\*B copy is FY\*X, so weak Fy(b). |
| KD1447219 | O- | S | + | - | W097826139799 | W097826276452 | EP18: GYPB\_143 CT. EP24: GYPB\_143 CT, GYPB\_230 CT, GYPB\_270p5 GG. The one S copy is GYPB(NY), so no S. s and U stay +. |
| KD1941962 | A+ | V | + | - | W097825321986 | W097826269000 | EP18: RHCE\_733 CG. EP24: RHCE\_733 CG, RHCE\_1006 GT. The only c.733G copy also carries c.1006T, which gives V- VS+. VS stays +. |
| KD1944836 | B+ | S | + | - | W097826104260 | W097826267330 | EP18: GYPB\_143 CT. EP24: GYPB\_143 CT, GYPB\_230 CC, GYPB\_270p5 GT. The one S copy is GYPB(P2), so no S. s and U stay +. |
| KD2217604<br>(was KD1256326) | B+ | S | + | - | W097826102903 | W097826268141 | EP18: GYPB\_143 CT. EP24: GYPB\_143 CT, GYPB\_230 CT, GYPB\_270p5 GG. The one S copy is GYPB(NY), so no S. s and U stay +. |
| KD2526760 | A+ | V | + | - | W097826104313 | W097826262745 | EP18: RHCE\_733 CG. EP24: RHCE\_733 CG, RHCE\_1006 GT. The only c.733G copy also carries c.1006T, which gives V- VS+. VS stays +. |
| KD2598381 | A+ | V | + | - | W097826140100 | W097826279967 | EP18: RHCE\_733 CG. EP24: RHCE\_733 CG, RHCE\_1006 GT. The only c.733G copy also carries c.1006T, which gives V- VS+. VS stays +. |
| KD2608209 | A+ | Fyb | + | +w | W097826101387 | W097826260572 | EP18: FY\_125 AA, FY\_m67 TC. EP24: FY\_125 AA, FY\_m67 TC, FY\_265 CT. One FY\*B copy is silenced by c.-67C and the other is FY\*X, so weak Fy(b). |
| Merged donors: KD2217604 was on file only as KD1256326, and its old value is from that number. KD1088339 and KD1863839 were compared under both numbers and nothing changed. |   |   |   |   |   |   |   |
| KD1198460, KD2312918 and KD2589692 have new specimens on hold as DISCORD. Their predictions on file are unchanged. |   |   |   |   |   |   |   |
