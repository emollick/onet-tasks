# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## retest\_dock\_schedule.csv

[Open the file](output/retest_dock_schedule.csv) · CSV table, 1 KB

| shipment | type | door | ship\_to | open\_local | close\_local | order\_qty | erp\_order | trailer |
|---|---|---|---|---|---|---|---|---|
| SH-99101 | SHIP | 1 | Retest, summer time | 10/30/2026 23:20 | 10/30/2026 23:40 | 2 | RETEST-01 | TRL 114 |
| SH-99102 | SHIP | 1 | Retest, long serials | 11/15/2026 22:05 | 11/15/2026 22:20 | 8 | RETEST-02 | TRL 114 |
| SH-99103 | SHIP | 2 | Retest, taken back off | 11/15/2026 22:05 | 11/15/2026 22:25 | 5 | RETEST-03 | TRL 208 |
| RC-99104 | RET | 3 | Retest, returns | 11/15/2026 22:05 | 11/15/2026 22:25 | 3 | RETEST-04 | TRL 131 |
| SH-99105 | SHIP | 4 | Retest, short link loss | 11/15/2026 22:05 | 11/15/2026 22:25 | 2 | RETEST-05 | TRL 219 |
| SH-99106 | SHIP | 2 | Retest, off and on again | 11/15/2026 22:35 | 11/15/2026 22:55 | 3 | RETEST-06 | TRL 208 |
| SH-99107 | SHIP | 3 | Retest, passes and unknown tag | 11/15/2026 22:35 | 11/15/2026 22:55 | 2 | RETEST-07 | TRL 131 |
| SH-99108 | SHIP | 4 | Retest, weak tags | 11/15/2026 22:35 | 11/15/2026 22:55 | 4 | RETEST-08 | TRL 219 |
| SH-99109 | SHIP | 1 | Retest, late evening | 11/15/2026 23:05 | 11/15/2026 23:20 | 3 | RETEST-09 | TRL 114 |
| SH-99110 | SHIP | 2 | Retest, two doors | 11/15/2026 23:05 | 11/15/2026 23:25 | 3 | RETEST-10 | TRL 208 |
| SH-99111 | SHIP | 3 | Retest, two doors | 11/15/2026 23:05 | 11/15/2026 23:25 | 3 | RETEST-11 | TRL 131 |
| SH-99112 | SHIP | 4 | Retest, link loss past close | 11/15/2026 23:05 | 11/15/2026 23:20 | 4 | RETEST-12 | TRL 219 |
| SH-99113 | SHIP | 4 | Retest, next load after link loss | 11/15/2026 23:24 | 11/15/2026 23:45 | 2 | RETEST-13 | TRL 219 |
| SH-99114 | SHIP | 1 | Retest, after midnight | 11/16/2026 00:05 | 11/16/2026 00:20 | 2 | RETEST-14 | TRL 114 |

## retest\_reader\_log.csv

[Open the file](output/retest_reader_log.csv) · CSV table, 27 KB

| seq | read\_utc | recv\_utc | reader | ant | epc | tid | rssi\_dbm |
|---|---|---|---|---|---|---|---|
| 1 | 2026-10-31T03:30:00.000000Z | 2026-10-31T03:30:00.060Z | RDR-D1 | 1 | 30542DAAD46B86001CC9D7B1 | E280116060000202D69C2C34 | -56.0 |
| 2 | 2026-10-31T03:30:01.000000Z | 2026-10-31T03:30:01.091Z | RDR-D1 | 1 | 30542DAAD46BC1001CC9D7B2 | E2801160600002036D42D5CF | -56.0 |
| 3 | 2026-10-31T03:30:02.000000Z | 2026-10-31T03:30:02.097Z | RDR-D1 | 2 | 30542DAAD46B86001CC9D7B1 | E280116060000202D69C2C34 | -48.5 |
| 4 | 2026-10-31T03:30:02.000000Z | 2026-10-31T03:30:02.122Z | RDR-D1 | 1 | 31542DAAD618B12C59000000 | E28011606000020558BC2F5D | -56.0 |
| 5 | 2026-10-31T03:30:03.000000Z | 2026-10-31T03:30:03.128Z | RDR-D1 | 2 | 30542DAAD46BC1001CC9D7B2 | E2801160600002036D42D5CF | -48.5 |
| 6 | 2026-10-31T03:30:04.000000Z | 2026-10-31T03:30:04.079Z | RDR-D1 | 2 | 31542DAAD618B12C59000000 | E28011606000020558BC2F5D | -48.5 |
| 7 | 2026-10-31T03:30:04.000000Z | 2026-10-31T03:30:04.134Z | RDR-D1 | 3 | 30542DAAD46B86001CC9D7B1 | E280116060000202D69C2C34 | -52.0 |
| 8 | 2026-10-31T03:30:05.000000Z | 2026-10-31T03:30:05.085Z | RDR-D1 | 3 | 30542DAAD46BC1001CC9D7B2 | E2801160600002036D42D5CF | -52.0 |
| 9 | 2026-10-31T03:30:06.000000Z | 2026-10-31T03:30:06.116Z | RDR-D1 | 3 | 31542DAAD618B12C59000000 | E28011606000020558BC2F5D | -52.0 |
| 10 | 2026-11-16T03:08:00.000000Z | 2026-11-16T03:08:00.112Z | RDR-D2 | 1 | 30542DAAD46B8C001CC9D7B3 | E280116060000205C2BD8B6E | -56.0 |
| 11 | 2026-11-16T03:08:01.000000Z | 2026-11-16T03:08:01.063Z | RDR-D2 | 1 | 30542DAAD46B8C001CC9D7B4 | E280116060000206B6B5B730 | -56.0 |
| 12 | 2026-11-16T03:08:02.000000Z | 2026-11-16T03:08:02.069Z | RDR-D2 | 2 | 30542DAAD46B8C001CC9D7B3 | E280116060000205C2BD8B6E | -48.5 |
| 13 | 2026-11-16T03:08:02.000000Z | 2026-11-16T03:08:02.094Z | RDR-D2 | 1 | 30542DAAD46BED401CC9D7B5 | E28011606000020318957E8B | -56.0 |
| 14 | 2026-11-16T03:08:03.000000Z | 2026-11-16T03:08:03.100Z | RDR-D2 | 2 | 30542DAAD46B8C001CC9D7B4 | E280116060000206B6B5B730 | -48.5 |
| 15 | 2026-11-16T03:08:03.000000Z | 2026-11-16T03:08:03.125Z | RDR-D2 | 1 | 30542DAAD46BED401CC9D7B6 | E28011606000020D3DE9F65D | -56.0 |
| 16 | 2026-11-16T03:08:04.000000Z | 2026-11-16T03:08:04.076Z | RDR-D2 | 1 | 33142DAAD409CF40000010C2 | E28011606000020ADA877997 | -56.0 |
| 17 | 2026-11-16T03:08:04.000000Z | 2026-11-16T03:08:04.106Z | RDR-D2 | 3 | 30542DAAD46B8C001CC9D7B3 | E280116060000205C2BD8B6E | -52.0 |
| 18 | 2026-11-16T03:08:04.000000Z | 2026-11-16T03:08:04.131Z | RDR-D2 | 2 | 30542DAAD46BED401CC9D7B5 | E28011606000020318957E8B | -48.5 |
| 19 | 2026-11-16T03:08:05.000000Z | 2026-11-16T03:08:05.082Z | RDR-D2 | 2 | 30542DAAD46BED401CC9D7B6 | E28011606000020D3DE9F65D | -48.5 |
| 20 | 2026-11-16T03:08:05.000000Z | 2026-11-16T03:08:05.137Z | RDR-D2 | 3 | 30542DAAD46B8C001CC9D7B4 | E280116060000206B6B5B730 | -52.0 |
| 21 | 2026-11-16T03:08:06.000000Z | 2026-11-16T03:08:06.088Z | RDR-D2 | 3 | 30542DAAD46BED401CC9D7B5 | E28011606000020318957E8B | -52.0 |
| 22 | 2026-11-16T03:08:06.000000Z | 2026-11-16T03:08:06.113Z | RDR-D2 | 2 | 33142DAAD409CF40000010C2 | E28011606000020ADA877997 | -48.5 |
| 23 | 2026-11-16T03:08:07.000000Z | 2026-11-16T03:08:07.119Z | RDR-D2 | 3 | 30542DAAD46BED401CC9D7B6 | E28011606000020D3DE9F65D | -52.0 |
| 24 | 2026-11-16T03:08:08.000000Z | 2026-11-16T03:08:08.070Z | RDR-D2 | 3 | 33142DAAD409CF40000010C2 | E28011606000020ADA877997 | -52.0 |
| 25 | 2026-11-16T03:10:00.000000Z | 2026-11-16T03:10:00.073Z | RDR-D1 | 1 | 30555B8F44659046207F2FD1 | E280116060000205F5371AE8 | -56.0 |
| 26 | 2026-11-16T03:10:01.000000Z | 2026-11-16T03:10:01.104Z | RDR-D1 | 1 | 30555B8F44659046207F2FD2 | E28011606000020D3A975A00 | -56.0 |
| 27 | 2026-11-16T03:10:02.000000Z | 2026-11-16T03:10:02.110Z | RDR-D1 | 2 | 30555B8F44659046207F2FD1 | E280116060000205F5371AE8 | -48.5 |
| 28 | 2026-11-16T03:10:02.000000Z | 2026-11-16T03:10:02.135Z | RDR-D1 | 1 | 305218FF200EA6DD68E6D591 | E280116060000208CFDD77B5 | -56.0 |
| 29 | 2026-11-16T03:10:03.000000Z | 2026-11-16T03:10:03.061Z | RDR-D1 | 2 | 30555B8F44659046207F2FD2 | E28011606000020D3A975A00 | -48.5 |
| 30 | 2026-11-16T03:10:03.000000Z | 2026-11-16T03:10:03.086Z | RDR-D1 | 1 | 305218FF200EA6DD68E6D592 | E280116060000202D89CF1E7 | -56.0 |
| 31 | 2026-11-16T03:10:04.000000Z | 2026-11-16T03:10:04.067Z | RDR-D1 | 3 | 30555B8F44659046207F2FD1 | E280116060000205F5371AE8 | -52.0 |
| 32 | 2026-11-16T03:10:04.000000Z | 2026-11-16T03:10:04.092Z | RDR-D1 | 2 | 305218FF200EA6DD68E6D591 | E280116060000208CFDD77B5 | -48.5 |
| 33 | 2026-11-16T03:10:04.000000Z | 2026-11-16T03:10:04.117Z | RDR-D1 | 1 | 3055CC37846784409CD82151 | E28011606000020F91887737 | -56.0 |
| 34 | 2026-11-16T03:10:05.000000Z | 2026-11-16T03:10:05.068Z | RDR-D1 | 1 | 304C4DF3E8A12EC001E16A31 | E280116060000206D80C0425 | -56.0 |
| 35 | 2026-11-16T03:10:05.000000Z | 2026-11-16T03:10:05.098Z | RDR-D1 | 3 | 30555B8F44659046207F2FD2 | E28011606000020D3A975A00 | -52.0 |
| 36 | 2026-11-16T03:10:05.000000Z | 2026-11-16T03:10:05.123Z | RDR-D1 | 2 | 305218FF200EA6DD68E6D592 | E280116060000202D89CF1E7 | -48.5 |
| 37 | 2026-11-16T03:10:06.000000Z | 2026-11-16T03:10:06.074Z | RDR-D1 | 2 | 3055CC37846784409CD82151 | E28011606000020F91887737 | -48.5 |
| 38 | 2026-11-16T03:10:06.000000Z | 2026-11-16T03:10:06.099Z | RDR-D1 | 1 | 30483342C8851AC0000C0DF1 | E28011606000020BB548484A | -56.0 |
| 39 | 2026-11-16T03:10:06.000000Z | 2026-11-16T03:10:06.129Z | RDR-D1 | 3 | 305218FF200EA6DD68E6D591 | E280116060000208CFDD77B5 | -52.0 |
| 40 | 2026-11-16T03:10:07.000000Z | 2026-11-16T03:10:07.080Z | RDR-D1 | 3 | 305218FF200EA6DD68E6D592 | E280116060000202D89CF1E7 | -52.0 |
| 41 | 2026-11-16T03:10:07.000000Z | 2026-11-16T03:10:07.105Z | RDR-D1 | 2 | 304C4DF3E8A12EC001E16A31 | E280116060000206D80C0425 | -48.5 |
| 42 | 2026-11-16T03:10:07.000000Z | 2026-11-16T03:10:07.130Z | RDR-D1 | 1 | 305434ACAC687F00002D9FB1 | E2801160600002048834DEE0 | -56.0 |
| 43 | 2026-11-16T03:10:08.000000Z | 2026-11-16T03:10:08.081Z | RDR-D1 | 1 | 31542DAAD40040125A000000 | E28011606000020EF2B950EE | -56.0 |
| 44 | 2026-11-16T03:10:08.000000Z | 2026-11-16T03:10:08.111Z | RDR-D1 | 3 | 3055CC37846784409CD82151 | E28011606000020F91887737 | -52.0 |
| 45 | 2026-11-16T03:10:08.000000Z | 2026-11-16T03:10:08.136Z | RDR-D1 | 2 | 30483342C8851AC0000C0DF1 | E28011606000020BB548484A | -48.5 |
| 46 | 2026-11-16T03:10:09.000000Z | 2026-11-16T03:10:09.062Z | RDR-D1 | 3 | 304C4DF3E8A12EC001E16A31 | E280116060000206D80C0425 | -52.0 |
| 47 | 2026-11-16T03:10:09.000000Z | 2026-11-16T03:10:09.087Z | RDR-D1 | 2 | 305434ACAC687F00002D9FB1 | E2801160600002048834DEE0 | -48.5 |
| 48 | 2026-11-16T03:10:10.000000Z | 2026-11-16T03:10:10.093Z | RDR-D1 | 3 | 30483342C8851AC0000C0DF1 | E28011606000020BB548484A | -52.0 |
| 49 | 2026-11-16T03:10:10.000000Z | 2026-11-16T03:10:10.118Z | RDR-D1 | 2 | 31542DAAD40040125A000000 | E28011606000020EF2B950EE | -48.5 |
| 50 | 2026-11-16T03:10:11.000000Z | 2026-11-16T03:10:11.124Z | RDR-D1 | 3 | 305434ACAC687F00002D9FB1 | E2801160600002048834DEE0 | -52.0 |
| 51 | 2026-11-16T03:10:12.000000Z | 2026-11-16T03:10:12.075Z | RDR-D1 | 3 | 31542DAAD40040125A000000 | E28011606000020EF2B950EE | -52.0 |
| 52 | 2026-11-16T03:12:00.000000Z | 2026-11-16T03:12:00.089Z | RDR-D3 | 3 | 33142DAAD409CF40000010C3 | E280116060000205F3FDD914 | -55.0 |
| 53 | 2026-11-16T03:12:01.000000Z | 2026-11-16T03:12:01.120Z | RDR-D3 | 3 | 33142DAAD409CF40000010C4 | E280116060000204C83E0208 | -55.0 |
| 54 | 2026-11-16T03:12:02.000000Z | 2026-11-16T03:12:02.071Z | RDR-D3 | 3 | 30542DAAD46D05001CC9D7B7 | E28011606000020E819C728B | -55.0 |
| 55 | 2026-11-16T03:12:02.000000Z | 2026-11-16T03:12:02.126Z | RDR-D3 | 2 | 33142DAAD409CF40000010C3 | E280116060000205F3FDD914 | -49.0 |
| 56 | 2026-11-16T03:12:03.000000Z | 2026-11-16T03:12:03.077Z | RDR-D3 | 2 | 33142DAAD409CF40000010C4 | E280116060000204C83E0208 | -49.0 |
| 57 | 2026-11-16T03:12:04.000000Z | 2026-11-16T03:12:04.083Z | RDR-D3 | 1 | 33142DAAD409CF40000010C3 | E280116060000205F3FDD914 | -57.5 |
| 58 | 2026-11-16T03:12:04.000000Z | 2026-11-16T03:12:04.108Z | RDR-D3 | 2 | 30542DAAD46D05001CC9D7B7 | E28011606000020E819C728B | -49.0 |
| 59 | 2026-11-16T03:12:05.000000Z | 2026-11-16T03:12:05.114Z | RDR-D3 | 1 | 33142DAAD409CF40000010C4 | E280116060000204C83E0208 | -57.5 |

… (168 more rows in the original file)

## TideTrack\_4.2\_acceptance\_memo.docx

[Open the file](output/TideTrack_4.2_acceptance_memo.docx) · Word document, 39 KB

**Memo**

**To:** Christina Franklin, Director of Operations

**Copy:** Evelyn Martin, Chief Financial Officer

**From:** \[name\]

**Date:** October 22, 2026

**Subject:** TideTrack 4.2: do not sign by October 30

**Do not sign, and do not cut over on November 1.** TideTrack 4.2 reads the tags well but then records some loads wrongly, and it does so without warning us. Quayline's setting change fixes none of the faults. The earliest date I can support is **Sunday, November 15**, and only if a corrected build passes our retest by Thursday, November 12. If it does not, the next date is Sunday, January 10.

#### Does the software work? No.

The doors read 1,021 of the 1,023 cases and totes that went through them (99.8%; the contract asks for 99.5%). The software then has to put each one on the right shipment with the right serial number. It scored **93.3%** there, against 99.5% required. Quayline's 99.3% compares totals only, so a case added to one load cancels a case missing from another.

On my check 16 of the 26 tests pass and 10 fail. The total is close to the 17 on the site sheet, but nine results change. Five tests that were passed on count have wrong contents or times. Four that were failed are right: the cause was the script, a tag or the way the test was run, not TideTrack.

TideTrack sends the customer's ship notice (ASN) by itself when its count equals the order. On October 13 it released 17. **Six of them were wrong**, and nothing warned anyone. Three were for Bay State Grocers and Longwood Dining, who book our notice straight into stock. The Bay State one listed 40 cases with 37 on the truck, the kind of mismatch they charge us \$150 for.

| **Fault**             | **What goes wrong**                                                                                                                                                                                     | **Grade**  |
|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| 1\. Long serials      | Any case serial above 4,294,967,295 is replaced by that number. That is every case from Iceland and Norway, 27% of our weekly cases. We could not trace them in a recall.                               | Severity 1 |
| 2\. Cases taken off   | A case brought back off the truck stays on the shipment.                                                                                                                                                | Severity 1 |
| 3\. Neighboring doors | A case seen at two doors goes to the door that saw it first, not the one it went through. Two customers can get each other's cases.                                                                     | Severity 1 |
| 4\. Network dropouts  | Reads stored while a door is offline are filed by when they arrive. On October 13, 22 cases went on the next shipment. After a short dropout the count is right but the times are wrong, with no alert. | Severity 1 |
| 5\. Clock             | The clock is fixed at summer time. From November 1 loads go on the wrong shipment, and the 9 or 10 that leave from 23:00 to midnight each night get the next day's date.                                | Severity 1 |
| 6\. Door 4 setting    | Door 4 was set to need five reads, not the agreed three. Iced cases are left off. The notice is held, so staff can correct it.                                                                          | Severity 2 |

Severity 1 means wrong information goes out with no alert. The contract does not allow us to sign with even one open (C4.1).

#### Will the setting change fix it? No.

The change tells the doors to ignore weaker signals. Weak signals are not what went wrong. I ran the October 13 log through the change. Of the eight failures it is meant to clear, it clears one (TC-13). Iced product gives weak signals, so the iced load at door 4 falls from 43 cases counted to 38, when 47 is right. Six loads with the right count today would come out wrong. Accuracy drops to **92.1%**. Even with every fault fixed, that setting would hold it to 98.3%, still a fail. The contract also says a changed setting is retested like a changed build (C5.3).

#### When can we cut over?

November 1 is also the night the clocks go back, at 2:00 a.m., inside the cutover window. Fault 5 would start that night. If the fault list goes to Gregory on Friday, the contract dates are:

| **Date**                       | **Step**                                                                                     |
|--------------------------------|----------------------------------------------------------------------------------------------|
| Fri, October 23                | Fault list goes to Quayline.                                                                 |
| Fri, November 6                | Last day for the corrected build (10 working days).                                          |
| Mon 9, Tue 10, Thu 12 November | Our three retest days. Wednesday 11 is Veterans Day.                                         |
| Fri, November 13               | Evelyn signs, if the retest passes.                                                          |
| **Sun, November 15**           | **Cutover, 00:00 to 04:00.** Last Sunday before the dock freeze of November 16 to January 3. |
| **Sun, January 10**            | **Next date if anything slips.** 4.1 carries on until then.                                  |

There is no spare day before November 15. If you send the list today (Thursday), the build is due November 5 and we gain one. I would not shorten the retest to keep the date: Thanksgiving week is about 100 loads a night, against the usual 70.

#### What it costs

Signing releases the final \$46,800. After that Quayline corrects only Severity 1 faults free, and only for 60 days. Not signing by October 30 puts the \$9,500 credit at risk. Quayline quotes \$3,200 a month for 4.1 from November, but C6.2 says 4.1 stays on existing terms if we do not accept. If we did pay it through January it would be \$9,600.

#### What to ask Gregory for on Friday

- A corrected build by November 6 with all six faults fixed. The signal setting stays where it is.

- Written confirmation that 4.1 stays on existing terms until we accept, including after January 31 if needed.

- The \$9,500 credit kept open to the new date. The delay comes from faults in the build.

- No change to the tote serials. He plans to add leading zeros, but 4.2 already reports them as the specification asks.

On our side, please keep Mason and the dock free on the retest days. Fairhaven Fillet Works should also be told that two boxes carried the same tag number (771287).

**How sure I am.** Faults 1 to 4 and 6 are in the October 13 records. Fault 5 comes from the settings file, because an October test could not show it. The figures for the setting change are predictions, from a model of 4.2 that matches every item and time in its October 13 output.

## TideTrack\_4.2\_test\_review.xlsx

[Open the file](output/TideTrack_4.2_test_review.xlsx) · Excel workbook, 54 KB

**Sheet: Summary**

| TideTrack 4.2 site test of October 13, 2026: independent check |   |   |   |
|---|---|---|---|
| Every case, tote and pallet in the TideTrack 4.2.0 output was compared with what specification TT-FS-07 issue 4 gives from the reader log, and with the load scans and run log. |   |   |   |
| Measure | Result | Required | Remark |
| Test cases passed | 16 | 26 | The site sheet had 17. Nine results change. |
| Test cases failed | 10 | 0 |   |
| Door read rate (C3.1) | 0.998 | 99.5% | Met. The tags and readers work. |
| Software accuracy (C3.2) | 0.9333 | 99.5% | Not met. |
| Severity 1 faults open | 5 | 0 | F1 to F5. |
| Severity 2 faults open | 1 | 2 at most | F6. Needs an agreed workaround to stay open. |
| ASNs released with wrong contents | 6 of 17 | 0 | SH-88104, 88110, 88114, 88125, 88126, 88128. |
| Accuracy with the floor at -62 dBm, predicted | 0.9207 | 99.5% | The proposed setting change makes it worse. |
| The release does not meet the conditions for signing in C4.1. Details are at the foot of the Measures sheet. |   |   |   |
| Sheets |   |   |   |
| Fault list | The six faults, for Quayline |   |   |
| Test cases | My result and reason for each of the 26 |   |   |
| Measures | Read rate, accuracy by shipment, conditions for signing |   |   |
| Setting change | What a floor of -62 dBm would do |   |   |
| Requirement cover | What has and has not been shown to work |   |   |
| Differences | The 70 identifiers that were missing or wrong |   |   |
| Retest plan | Steps, 14 replay tests with expected results, 5 live checks |   |   |
| Retest expected output | Every line the replay should produce |   |   |
| Retest hand check | Each pass in the retest log, with line numbers |   |   |

**Sheet: Fault list**

| TideTrack 4.2.0 (build 4207): fault list, site test of October 13, 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From Harrow &amp; Keane Seafood Co. to Quayline Systems under SOW-2217, Schedule C5.1. Six faults: five Severity 1, one Severity 2. Requirements are from TT-FS-07 issue 4. |   |   |   |   |   |   |   |
| Date sent: \_\_\_\_\_\_\_\_\_\_\_\_   A corrected build is due within 10 working days, not counting the day sent. If sent Friday, October 23, it is due by Friday, November 6, 2026. |   |   |   |   |   |   |   |
| Log lines are seq numbers in reader\_log\_2026-10-13.csv. Times are Boston time. Likely sources are taken from your release notes and are for you to confirm. |   |   |   |   |   |   |   |
| No. | Severity (C2.1) | Fault, requirement and tests | What should happen | What TideTrack 4.2.0 did | Effect in production | What we need | Retest that must pass |
| F1 | 1 | Long case serials are cut off<br>FR-10<br>TC-04, TC-14, TC-25 | The serial is reported in full, as the decimal number in the tag. SGTIN-96 serials run to 38 bits. | Any serial above 4294967295 is reported as 4294967295.<br>SH-88104: 26279021213 (EPC 30555B8F446591861E5A0A9D, log line 1757).<br>SH-88114: 26281011853 and 26280020279 (lines 7053, 7048). Both became the same number and were listed once.<br>SH-88128: 26279010666 (line 14402).<br>All three ASNs were … | Wrong serial sent to the customer and the ERP with no alert. Two or more cases of one item also count as one.<br>Affects every case from Skerjagrandi (11-digit serials) and Nordvik (12-digit). No Nordvik case was on a test load. | Serials carried in full, to 38 bits, everywhere: reader, database, ERP post and ASN.<br>Likely source: 4.2-05, new storage engine. | R02, R12, R14 |
| F2 | 1 | A case taken back off stays on the shipment<br>FR-08<br>TC-10 (also seen in TC-09) | A case or tote that comes back in before close comes off the shipment. If it goes out again it goes back on. | SH-88110: cases 482913541, 482913544 and 482913547 went out at 13:49 and came back in at door 3 at 13:57 (log lines 5258 to 5288, 8 to 14 reads each, best -38.5 to -49 dBm). TideTrack listed them as INBOUND\_NO\_RECEIPT and left them on. Count 40, order 40, ASN released. Correct count 37, … | The customer and the ERP are told goods shipped that are still on the dock. No alert when the count before the change equals the order. | An inbound pass takes the item off the open shipment. The exception list is only for items that are not on it.<br>Likely source: 4.2-04 or 4.2-06. | R03, R06, R11 |
| F3 | 1 | A case read at two doors goes to the first door, not the stronger one<br>FR-06<br>TC-11, 12, 13, 14, 25 | When one tag has counting passes at two doors that overlap or start within 10 s, the pass with the stronger peak RSSI is kept. | The pass that starts first is kept. Six cases went to the wrong door:<br>482913610, 482913642, 482913663: door 2 stronger, given to door 3 (SH-88111, SH-88112).<br>482913710: door 3 at -40.5, door 4 at -64.5, given to door 4 (SH-88113, SH-88114).<br>482914344: door 1 at -44, door 2 at -58, given to … | Cases listed on the wrong customer's shipment. When doors swap one case each, both counts still match and both ASNs are released. That happened on SH-88125 and SH-88126. | Wait until both doors' passes are complete, then keep the stronger. Do this before direction is judged.<br>Likely source: 4.2-06, passes settled as soon as they are seen. | R10, R11 |
| F4 | 1 | Reads stored during a link loss are filed by arrival time<br>FR-01, FR-07, FR-14<br>TC-19, TC-24 | Read time (read\_utc) counts throughout. The result is the same as if the link had not dropped. If the shipment has closed, its record is completed and posted again. | 325 reads taken at door 4 from 16:18:24 to 16:27:39 arrived from 16:27:41 (log lines 9988 to 10313). TideTrack used recv\_utc. The second pallet of SH-88119 (SSCC 007482130041077590, 22 cases, out at 16:20) went on SH-88120 with times of 16:27.<br>SH-88119 reported 26, correct 48. SH-88120 reported … | After a link loss, loads go on the wrong shipment. In this test both were held. If the link comes back before close, the count is right, the ASN is released and the wrong times post with no alert. That makes it Severity 1. | Use read\_utc for passes, the open shipment and event times. Complete and repost a closed shipment when its stored reads arrive. | R05, R12, R13 |
| F5 | 1 | The site clock is fixed at summer time<br>FR-07, FR-14<br>Found in the configuration. Could not show on October 13. | Door times from the ERP and event times are in Boston local time (America/New\_York), which is UTC-5 from November 1, 2026 and UTC-4 again from March 14, 2027. | tidetrack\_test\_config.json has site\_utc\_offset "-04:00". Release note 4.2-09 says this replaced site\_tz. A fixed offset is wrong for part of every year.<br>October 13 was in summer time, so every result that day was right on this point. | From 02:00 on November 1 door windows open and close an hour early, so loads go on a later shipment or on none. Event times are an hour late. A load leaving between 23:00 and midnight falls on the next day's date. | Use the America/New\_York time zone, so the change is automatic. A change of the number to "-05:00" is not a fix: it fails again in March, and R01 will show it. | R01, and R02 to R14 |
| F6 | 2 | Door 4 needs 5 reads instead of 3<br>FR-04, section 5<br>TC-15 | Minimum reads is 3 at all four doors (agreed value, changed from 5 to 3 in issue 3). | read\_profile.min\_reads is 5. Doors 1, 2 and 3 have an override of 3. Door 4 has none.<br>SH-88115: 482913794 and 482913805 (3 reads each), 482913829 and 482913844 (4 each) were read and not counted. Reported 43, correct 47.<br>The same build at door 1 (SH-88116) counted three cases with 3 or 4 … | Iced and wet cases at door 4 are left off. The count comes up short, the ASN is held and staff can correct it by hand, so Severity 2. | Set 3 reads for door 4, or set the site value to 3. Please also send us the full production configuration to check.<br>Likely source: 4.2-10. | R08 |
| The proposed change of RSSI floor, -70 to -62 dBm |   |   |   |   |   |   |   |
| We do not accept this as the correction. It fixes none of the six faults, clears one of the eight tests (TC-13) and makes others worse. Please leave the floor at the agreed -70 dBm. The detail is on the Setting change sheet. Under C5.3 a changed setting is retested in the same way as a changed … |   |   |   |   |   |   |   |
| Failed on site but not faults |   |   |   |   |   |   |   |
| TC-05 | Tote serials 4381 and so on are right under FR-10. Please do not pad them to seven digits in 4.2.1. |   |   |   |   |   |   |
| TC-15 | One of the five missing cases (482913835) was never read. The other four are F6. |   |   |   |   |   |   |
| TC-17 | Two boxes were encoded with the same number (771287). Log line 8777 on shows two chips. 33 is right. |   |   |   |   |   |   |
| TC-18 | Box 482913939 was pulled before it reached the door. 29 is right. |   |   |   |   |   |   |
| TC-22 | 482914217 was never read and 482914297 was read twice. 118 is right. |   |   |   |   |   |   |

**Sheet: Test cases**

| Result for each of the 26 test cases |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PASS means TideTrack 4.2.0 reported what specification TT-FS-07 requires from the reads in the log, at the agreed settings. Each identifier was compared, not only the count. |   |   |   |   |   |   |   |   |   |   |   |   |
| Missing = should have been reported and was not. Wrong = reported and should not have been. Fault numbers refer to the Fault list sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Title | Requirement | Shipment | Site test result | My result | Order qty | Correct count | TideTrack count | Missing | Wrong | Fault | Reason |
| TC-01 | Single mixed pallet out | FR-03, FR-05, FR-07 | SH-88101 | PASS | PASS | 36 | 36 | 36 | 0 | 0 |   | 36 of 36 identifiers and the pallet match the log and the load scan. |
| TC-02 | Two pallets, one shipment | FR-07, FR-11 | SH-88102 | PASS | PASS | 64 | 64 | 64 | 0 | 0 |   | Both pallets and all 64 cases on the one shipment, each listed once. |
| TC-03 | Domestic suppliers | FR-10 | SH-88103 | PASS | PASS | 30 | 30 | 30 | 0 | 0 |   | All 30 GTINs and serials match the labels, not only the ones spot-checked. |
| TC-04 | Mixed load with imports | FR-10, FR-13 | SH-88104 | PASS | FAIL | 28 | 28 | 28 | 1 | 1 | F1 | The count is right but one serial is wrong. Iceland haddock 26279021213 was reported as 4294967295. The ASN was released with it. |
| TC-05 | Totes out | FR-10, FR-11 | SH-88105 | FAIL | PASS | 24 | 24 | 24 | 0 | 0 |   | All 24 serials are right. FR-10 asks for the decimal number in the tag, and the tag holds 4381. A GRAI-96 tag cannot hold leading zeros. The script should have compared numbers, not text. |
| TC-06 | Totes returned | FR-09 | RC-40221 | PASS | PASS | 22 | 22 | 22 | 0 | 0 |   | All 22 totes booked in. |
| TC-07 | Pallet parked by open door | FR-05 | SH-88107 | PASS | PASS | 20 | 0 | 0 | 0 | 0 |   | Nothing reported, which is right. The tags were read on the inside antennas only. |
| TC-08 | Stop in the doorway | FR-03, FR-05 | SH-88108 | PASS | PASS | 32 | 32 | 32 | 0 | 0 |   | 32 of 32. The stop stayed one pass. |
| TC-09 | Out, back for restack, out again | FR-08 | SH-88109 | PASS | PASS | 24 | 24 | 24 | 0 | 0 |   | Final list is right, but by luck. TideTrack did not take the pallet off when it came back. It put all 24 cases and the pallet on the exception list (INBOUND\_NO\_RECEIPT) and left the count at 24. This test does not show FR-08 working. See TC-10. |
| TC-10 | Part load taken back off | FR-08, FR-13 | SH-88110 | FAIL | FAIL | 40 | 37 | 40 | 0 | 3 | F2 | The log shows the 3 cases going back in through door 3 at 13:57:52, with 8 to 14 strong reads each, before close. They were real inbound passes, not strays. TideTrack left them on, the count of 40 equalled the order, and the ASN was released with 37 on the truck. It should have been held. |
| TC-11 | Two doors at once (a) | FR-06 | SH-88111 | FAIL | FAIL | 44 | 44 | 41 | 3 | 0 | F3 | 3 cases loaded here were given to door 3. They were read at door 2 with the stronger signal every time (best -40 to -52 dBm, against -56.5 to -65 at door 3), so FR-06 puts them here. |
| TC-12 | Two doors at once (a) | FR-06 | SH-88112 | FAIL | FAIL | 36 | 36 | 39 | 0 | 3 | F3 | Has the 3 cases that belong to TC-11. |
| TC-13 | Two doors at once (b) | FR-06 | SH-88113 | FAIL | FAIL | 38 | 38 | 37 | 1 | 0 | F3 | Case 482913710 was given to door 4. Door 3 read it at -40.5 dBm, door 4 at -64.5. The case was read well at door 3, so this is not a radio miss. |
| TC-14 | Two doors at once (b) | FR-06 | SH-88114 | PASS | FAIL | 42 | 42 | 42 | 2 | 2 | F1, F3 | The count is right by accident. Two Iceland cod loin cases (26281011853, 26280020279) were both cut to 4294967295 and became one line, so the count lost a case. The TC-13 case was added, so it gained one. The ASN was released with 2 cases missing and 2 wrong. |
| TC-15 | Iced product, door 4 | FR-02, FR-04 | SH-88115 | FAIL | FAIL | 48 | 47 | 43 | 4 | 0 | F6 | 4 cases had 3 or 4 good reads and should have counted. Door 4 was set to need 5 reads. The agreed value is 3. The fifth missing case (482913835) was never read, which is a radio miss and not a fault. Correct count is 47. |
| TC-16 | Iced product, door 1 | FR-02, FR-04 | SH-88116 | PASS | PASS | 48 | 48 | 48 | 0 | 0 |   | 48 of 48. Three of these cases had only 3 or 4 reads. Door 1 is set to 3, so they counted. That is the difference from TC-15. |
| TC-17 | Single supplier pallet | FR-11 | SH-88117 | FAIL | PASS | 34 | 33 | 33 | 0 | 0 |   | 33 is right. Two boxes carry the same number: the box labelled 771288 was encoded as 771287. The log shows two chips with that one number. FR-11 lists it once. The tag was encoded wrongly by the packer. |
| TC-18 | Single item pallet | FR-11 | SH-88118 | FAIL | PASS | 30 | 29 | 29 | 0 | 0 |   | 29 is right. Box 482913939 split and was pulled before the door (run log, 15:59). TideTrack held the ASN, as it should. |
| TC-19 | Reader loses network mid-load | FR-01 | SH-88119, SH-88120 | PASS | FAIL | 78 | 78 | 78 | 22 | 22 | F4 | 26 + 52 = 78 hides the error. The second pallet (22 cases) went out at 16:20 for SH-88119. Its reads arrived at 16:27, after the lead went back in, and TideTrack put them on SH-88120. SH-88119 should be 48 and SH-88120 30. SH-88119 was never completed and posted again. |
| TC-20 | Reader power cycle | FR-16 | SH-88121 | PASS | PASS | 26 | 26 | 26 | 0 | 0 |   | 26 of 26 after the reader restart. A restart of the TideTrack service was not tried. |
| TC-21 | Tags that are not ours | FR-12 | SH-88122 | PASS | PASS | 24 | 24 | 24 | 0 | 0 |   | 24 counted. The 3 unknown tags are listed with the right raw EPCs. |
| TC-22 | High volume | FR-04, FR-07 | SH-88123 | FAIL | PASS | 120 | 118 | 118 | 0 | 0 |   | 118 is right. Case 482914217 was never read and case 482914297 was read twice, below the minimum of 3. Both are radio misses. TideTrack held the ASN, as it should. |
| TC-23 | Posting time | FR-15 | All | PASS | PASS |   |   |   |   |   |   | Every shipment posted 7 to 37 s after close. |
| TC-24 | Times and ship date | FR-14 | All | PASS | FAIL |   |   |   |   |   | F4 | The 22 cases and the pallet in TC-19 show 16:27. They went out at 16:20. The other times are right to within a second, and the ship dates are right for this day. The test ran in summer time and finished before 19:00, so it could not show the clock fault (F5). |
| TC-25 | All four doors | FR-06, FR-07 | SH-88125 to SH-88128 | PASS | FAIL | 124 | 124 | 124 | 3 | 3 | F1, F3 | All four counts are right and three of the four lists are wrong. Doors 1 and 2 each have one of the other's cases (482914344, 482914408). On door 4, Iceland char 26279010666 was reported as 4294967295. All three ASNs were released. |
| TC-26 | Cases and totes together | FR-10, FR-11 | SH-88129 | PASS | PASS | 32 | 32 | 32 | 0 | 0 |   | 20 cases and 12 totes, all right. |
|   |   |   | Passed | 17 | 16 |   |   |   |   |   |   |   |
|   |   |   | Failed | 9 | 10 |   |   |   |   |   |   |   |
| Passed on site but fails: TC-04, TC-14, TC-19, TC-24, TC-25. Failed on site but passes: TC-05, TC-17, TC-18, TC-22. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Measures**

| Acceptance measures, SOW-2217 Schedule C |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C3.1 Door read rate. Required 99.5%. |   |   |   |   |   |   |   |   |   |   |   |
| Cases and totes on the load scans |   |   |   | 1044 |   |   |   |   |   |   |   |
| Less: TC-07 pallet, parked inside and never loaded |   |   |   | -20 | SH-88107 |   |   |   |   |   |   |
| Less: box 482913939, split and pulled before the door |   |   |   | -1 | TC-18 |   |   |   |   |   |   |
| Carried through a door |   |   |   | 1023 |   |   |   |   |   |   |   |
| Never read: 482913835 |   |   |   | -1 | TC-15, door 4 |   |   |   |   |   |   |
| Never read: 482914217 |   |   |   | -1 | TC-22, door 1 |   |   |   |   |   |   |
| Read at least once |   |   |   | 1021 |   |   |   |   |   |   |   |
| Door read rate |   |   |   | 0.998 | Meets 99.5% |   |   |   |   |   |   |
| The box labelled 771288 (TC-17) counts as read: its chip is in the log under the wrong number. If it is left out the rate is 99.7%, which still meets the measure. |   |   |   |   |   |   |   |   |   |   |   |
| C3.2 Software accuracy. Required 99.5%. |   |   |   |   |   |   |   |   |   |   |   |
| Match / (match + missing + wrong), by identifier, cases and totes only. The correct count and status are also the expected result when the October 13 files are replayed on the corrected build. |   |   |   |   |   |   |   |   |   |   |   |
| Shipment | Door | Test | Order qty | TideTrack count | Match | Missing | Wrong | TideTrack status | Correct count | Correct status | Remark |
| SH-88101 | 1 | TC-01 | 36 | 36 | 36 | 0 | 0 | RELEASED | 36 | RELEASED |   |
| SH-88102 | 2 | TC-02 | 64 | 64 | 64 | 0 | 0 | RELEASED | 64 | RELEASED |   |
| SH-88103 | 1 | TC-03 | 30 | 30 | 30 | 0 | 0 | RELEASED | 30 | RELEASED |   |
| SH-88104 | 3 | TC-04 | 28 | 28 | 27 | 1 | 1 | RELEASED | 28 | RELEASED | Released with wrong contents |
| SH-88105 | 1 | TC-05 | 24 | 24 | 24 | 0 | 0 | RELEASED | 24 | RELEASED |   |
| RC-40221 | 2 | TC-06 | 22 | 22 | 22 | 0 | 0 | POSTED | 22 | POSTED |   |
| SH-88107 | 1 | TC-07 | 20 | 0 | 0 | 0 | 0 | HELD | 0 | HELD |   |
| SH-88108 | 2 | TC-08 | 32 | 32 | 32 | 0 | 0 | RELEASED | 32 | RELEASED |   |
| SH-88109 | 1 | TC-09 | 24 | 24 | 24 | 0 | 0 | RELEASED | 24 | RELEASED |   |
| SH-88110 | 3 | TC-10 | 40 | 40 | 37 | 0 | 3 | RELEASED | 37 | HELD | Released with wrong contents |
| SH-88111 | 2 | TC-11 | 44 | 41 | 41 | 3 | 0 | HELD | 44 | RELEASED |   |
| SH-88112 | 3 | TC-12 | 36 | 39 | 36 | 0 | 3 | HELD | 36 | RELEASED |   |
| SH-88113 | 3 | TC-13 | 38 | 37 | 37 | 1 | 0 | HELD | 38 | RELEASED |   |
| SH-88114 | 4 | TC-14 | 42 | 42 | 40 | 2 | 2 | RELEASED | 42 | RELEASED | Released with wrong contents |
| SH-88115 | 4 | TC-15 | 48 | 43 | 43 | 4 | 0 | HELD | 47 | HELD |   |
| SH-88116 | 1 | TC-16 | 48 | 48 | 48 | 0 | 0 | RELEASED | 48 | RELEASED |   |
| SH-88117 | 1 | TC-17 | 34 | 33 | 33 | 0 | 0 | HELD | 33 | HELD |   |
| SH-88118 | 2 | TC-18 | 30 | 29 | 29 | 0 | 0 | HELD | 29 | HELD |   |
| SH-88119 | 4 | TC-19 | 48 | 26 | 26 | 22 | 0 | HELD | 48 | RELEASED |   |
| SH-88120 | 4 | TC-19 | 30 | 52 | 30 | 0 | 22 | HELD | 30 | RELEASED |   |
| SH-88121 | 1 | TC-20 | 26 | 26 | 26 | 0 | 0 | RELEASED | 26 | RELEASED |   |
| SH-88122 | 2 | TC-21 | 24 | 24 | 24 | 0 | 0 | RELEASED | 24 | RELEASED |   |
| SH-88123 | 1 | TC-22 | 120 | 118 | 118 | 0 | 0 | HELD | 118 | HELD |   |
| SH-88125 | 1 | TC-25 | 30 | 30 | 29 | 1 | 1 | RELEASED | 30 | RELEASED | Released with wrong contents |
| SH-88126 | 2 | TC-25 | 32 | 32 | 31 | 1 | 1 | RELEASED | 32 | RELEASED | Released with wrong contents |
| SH-88127 | 3 | TC-25 | 28 | 28 | 28 | 0 | 0 | RELEASED | 28 | RELEASED |   |
| SH-88128 | 4 | TC-25 | 34 | 34 | 33 | 1 | 1 | RELEASED | 34 | RELEASED | Released with wrong contents |
| SH-88129 | 3 | TC-26 | 32 | 32 | 32 | 0 | 0 | RELEASED | 32 | RELEASED |   |
| Total |   |   | 1044 | 1014 | 980 | 36 | 34 |   | 1016 |   |   |
| Software accuracy |   |   |   | 0.9333 | Does not meet 99.5% |   |   |   |   |   |   |
| ASNs released |   |   |   | 17 |   |   |   |   |   |   |   |
| Released with wrong contents |   |   |   | 6 |   |   |   |   |   |   |   |
| The supplier summary gives 99.3% (1,014 / 1,021). That divides total counts, so a case wrongly added to one load cancels a case missing from another. |   |   |   |   |   |   |   |   |   |   |   |
| C4.1 Conditions for signing |   |   |   |   |   |   |   |   |   |   |   |
| (a) Both measures met |   |   |   |   |   | No. Read rate met, software accuracy not. |   |   |   |   |   |
| (b) No Severity 1 fault open |   |   |   |   |   | No. Five are open (F1 to F5). |   |   |   |   |   |
| (c) No more than two Severity 2 faults, each with an agreed workaround |   |   |   |   |   | No. One is open (F6), with no workaround agreed. |   |   |   |   |   |
| (d) Every requirement shown to work by at least one test |   |   |   |   |   | No. See Requirement cover. |   |   |   |   |   |

**Sheet: Setting change**

| What raising the RSSI floor to -62 dBm would do |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Method: the rules 4.2.0 follows were rebuilt from the reader log. The rebuild gives every identifier and every event time in the October 13 output, with no differences. The same log was then run again with the floor at -62. |   |   |   |   |   |   |   |   |
| The figures at -62 are therefore predictions, not a test on TideTrack itself. "Correct" is at the agreed settings. |   |   |   |   |   |   |   |   |
| The eight failures the change is meant to clear |   |   |   |   |   |   |   |   |
| Test | Shipment | Correct count | TideTrack count at -70 | Predicted count at -62 | Missing at -62 | Wrong at -62 | Cleared? | Why |
| TC-10 | SH-88110 | 37 | 40 | 39 | 1 | 3 | No | The 3 cases still show as on the truck. Their reads coming back in are strong (-38.5 to -49 dBm), so the floor does not touch them. One good case is lost instead. |
| TC-11 | SH-88111 | 44 | 41 | 41 | 3 | 0 | No | 2 of the 3 cases still go to door 3. The third comes back, but another good case is lost. |
| TC-12 | SH-88112 | 36 | 39 | 37 | 1 | 2 | No | 2 of the 3 wrong cases are still there and one good case is lost. |
| TC-13 | SH-88113 | 38 | 37 | 38 | 0 | 0 | Yes | Clears. The stray at door 4 was weak enough to be ignored. |
| TC-15 | SH-88115 | 47 | 43 | 38 | 9 | 0 | No | Worse. Iced cases give weak signals, so more of them are ignored. |
| TC-17 | SH-88117 | 33 | 33 | 33 | 0 | 0 | Already right | 33 was already right. The tag is encoded wrongly and no setting changes that. |
| TC-18 | SH-88118 | 29 | 29 | 29 | 0 | 0 | Already right | 29 was already right. The box never went out. |
| TC-22 | SH-88123 | 118 | 118 | 116 | 2 | 0 | No | Worse. 118 was already right, and 2 more cases are lost. |
| Other loads whose count is right today and would become wrong |   |   |   |   |   |   |   |   |
| Test | Shipment | Correct count | TideTrack count at -70 | Predicted count at -62 | Missing at -62 | Wrong at -62 | Result | Remark |
| TC-14 | SH-88114 | 42 | 42 | 40 | 3 | 1 | Worse | Count falls to 40. The two Iceland serials are still wrong. |
| TC-16 | SH-88116 | 48 | 48 | 45 | 3 | 0 | Worse | Three iced cases lost at door 1. This load is right today. |
| TC-25 | SH-88125 | 30 | 30 | 28 | 2 | 0 | Worse |   |
| TC-25 | SH-88126 | 32 | 32 | 33 | 0 | 1 | Worse | One over. |
| TC-25 | SH-88127 | 28 | 28 | 26 | 2 | 0 | Worse | This load is right today. |
| TC-25 | SH-88128 | 34 | 34 | 31 | 4 | 1 | Worse |   |
| Software accuracy over the whole test (C3.2, required 99.5%) |   |   |   |   |   |   |   |   |
| Case |   |   | Match | Missing | Wrong | Accuracy |   | Remark |
| 4.2.0 as tested, floor -70 |   |   | 980 | 36 | 34 | 0.9333 |   |   |
| 4.2.0 with floor -62 |   |   | 963 | 53 | 30 | 0.9207 |   | The change Quayline proposes. |
| All six faults fixed, floor -62 |   |   | 999 | 17 | 0 | 0.9833 |   | 17 good cases lost to the higher floor. Still below 99.5%. |
| All six faults fixed, floor -70 |   |   | 1016 | 0 | 0 | 1 |   | What the specification gives from this log. |
| If -62 were the agreed floor, 4.2.0 would still score only 93.6% against that floor. |   |   |   |   |   |   |   |   |

**Sheet: Requirement cover**

| Has each requirement been shown to work? (C4.1(d)) |   |   |   |   |
|---|---|---|---|---|
| The last column says how it will be shown: by the replay tests R01 to R14, or live on the dock (L1 to L5), both on the Retest plan sheet. |   |   |   |   |
| Requirement | Title | Shown to work? | Evidence from October 13 | How it will be shown |
| FR-01 | Reads stored during link loss | No | TC-19 fails (F4). | R05, R12, R13, L1 |
| FR-02 | RSSI floor | No | 677 reads were below the floor, but no result on October 13 depended on it. The output would have been the same without a floor. | R08 |
| FR-03 | Passes | Yes | TC-08 and TC-09. The 20 s limit itself was not tested: the longest gap in TC-08 was 8.6 s. | R07 |
| FR-04 | Minimum reads | In part | Cases with 3 reads counted at door 1 (TC-16). Door 4 fails (F6). | R08, L2 |
| FR-05 | Direction | Yes | TC-01, TC-06, TC-07. | R07 |
| FR-06 | Seen at two doors | No | TC-11 to TC-14 and TC-25 fail (F3). | R10, R11, L3 |
| FR-07 | Open shipment | In part | Right in summer time with the link up. Fails after link loss (F4) and will fail in winter time (F5). | R01, R06, R12, R14 |
| FR-08 | Changes before close | No | TC-10 fails (F2). TC-09 gave the right list by luck. | R03, R06, R11 |
| FR-09 | Returns | In part | TC-06 shows totes booked in. An outbound pass on a return was never tried. | R04 |
| FR-10 | Identifiers | No | Fails for Iceland serials (F1), and would for Norway. Other GTINs, SSCCs, GRAIs and serials are all right. | R01, R02, R09 |
| FR-11 | One entry per identifier | Yes | TC-02, TC-17. | R06 |
| FR-12 | Unknown tags | Yes | TC-21. | R07 |
| FR-13 | Close and ASN | In part | Released or held correctly on the count it had. No record that the dock supervisor got an alert. | R03, L5 |
| FR-14 | Times and ship date | No | Wrong times after link loss (F4). Winter time and loads near midnight were never tested (F5). | R01, R05, R09, R14 |
| FR-15 | Posting time | Yes | TC-23. Slowest 37 s. | L1 to L5 |
| FR-16 | Restart | In part | Reader restart shown in TC-20. A service restart was not tried. | L4 |
| Points in the specification to agree |   |   |   |   |
| S1 | A load with a window that runs over midnight: is the ship date the day the door closed or the day of the last pass? FR-14 says "the date on which the shipment left". The retest avoids this case. |   |   |   |
| S2 | A case that comes back in after its shipment has closed: FR-08 covers only the time before close. |   |   |   |
| S3 | A return that is short of its order quantity: FR-13 holds and alerts on shipments. Nothing says what happens on a receipt. |   |   |   |
| S4 | Tote serials: the tote register shows seven digits with leading zeros. The tag and the output carry the number only. Match on the number. |   |   |   |

**Sheet: Differences**

| Every identifier that was missing or wrong on October 13 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 70 lines: 36 missing and 34 wrong. A case put on the wrong shipment appears twice, as missing from one and wrong on the other. |   |   |   |   |   |   |   |   |
| Shipment | Door | Missing or wrong | Item | Description | GTIN | Serial | Fault | What happened |
| SH-88104 | 3 | Missing | SK-4006 | Haddock portion, Iceland, MAP | 15694417040067 | 26279021213 | F1 | Reported as 4294967295 |
| SH-88104 | 3 | Wrong | SK-4006 | Haddock portion, Iceland, MAP | 15694417040067 | 4294967295 | F1 | Serial cut off |
| SH-88110 | 3 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913541 | F2 | Came back in before close |
| SH-88110 | 3 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913544 | F2 | Came back in before close |
| SH-88110 | 3 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913547 | F2 | Came back in before close |
| SH-88111 | 2 | Missing | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913610 | F3 | Given to SH-88112 |
| SH-88111 | 2 | Missing | HK-1140 | Chowder mix, frozen | 10748213114073 | 482913642 | F3 | Given to SH-88112 |
| SH-88111 | 2 | Missing | HK-1163 | Swordfish loin | 10748213116367 | 482913663 | F3 | Given to SH-88112 |
| SH-88112 | 3 | Wrong | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913610 | F3 | Belongs to SH-88111 |
| SH-88112 | 3 | Wrong | HK-1140 | Chowder mix, frozen | 10748213114073 | 482913642 | F3 | Belongs to SH-88111 |
| SH-88112 | 3 | Wrong | HK-1163 | Swordfish loin | 10748213116367 | 482913663 | F3 | Belongs to SH-88111 |
| SH-88113 | 3 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913710 | F3 | Given to SH-88114 |
| SH-88114 | 4 | Missing | SK-4001 | Cod loin, Iceland, MAP | 15694417040012 | 26280020279 | F1 | Reported as 4294967295 |
| SH-88114 | 4 | Missing | SK-4001 | Cod loin, Iceland, MAP | 15694417040012 | 26281011853 | F1 | Reported as 4294967295 |
| SH-88114 | 4 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913710 | F3 | Belongs to SH-88113 |
| SH-88114 | 4 | Wrong | SK-4001 | Cod loin, Iceland, MAP | 15694417040012 | 4294967295 | F1 | Serial cut off |
| SH-88115 | 4 | Missing | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913794 | F6 | 3 good reads, door 4 set to need 5 |
| SH-88115 | 4 | Missing | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913805 | F6 | 3 good reads, door 4 set to need 5 |
| SH-88115 | 4 | Missing | HK-1034 | Cod loin, fresh | 10748213103404 | 482913829 | F6 | 4 good reads, door 4 set to need 5 |
| SH-88115 | 4 | Missing | HK-1034 | Cod loin, fresh | 10748213103404 | 482913844 | F6 | 4 good reads, door 4 set to need 5 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914003 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914006 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914007 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914010 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914011 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914012 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914013 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914014 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914016 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914019 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914021 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914022 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914023 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914026 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914027 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914029 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914030 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914031 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914033 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914036 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914039 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88119 | 4 | Missing | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914040 | F4 | Out at 16:20, reads arrived at 16:27, given to SH-88120 |
| SH-88120 | 4 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914003 | F4 | Out at 16:20, reads arrived at 16:27, belongs to SH-88119 |
| SH-88120 | 4 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914006 | F4 | Out at 16:20, reads arrived at 16:27, belongs to SH-88119 |
| SH-88120 | 4 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914007 | F4 | Out at 16:20, reads arrived at 16:27, belongs to SH-88119 |
| SH-88120 | 4 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914010 | F4 | Out at 16:20, reads arrived at 16:27, belongs to SH-88119 |
| SH-88120 | 4 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914011 | F4 | Out at 16:20, reads arrived at 16:27, belongs to SH-88119 |
| SH-88120 | 4 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914012 | F4 | Out at 16:20, reads arrived at 16:27, belongs to SH-88119 |
| SH-88120 | 4 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914013 | F4 | Out at 16:20, reads arrived at 16:27, belongs to SH-88119 |
| SH-88120 | 4 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914014 | F4 | Out at 16:20, reads arrived at 16:27, belongs to SH-88119 |
| SH-88120 | 4 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914016 | F4 | Out at 16:20, reads arrived at 16:27, belongs to SH-88119 |
| SH-88120 | 4 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914019 | F4 | Out at 16:20, reads arrived at 16:27, belongs to SH-88119 |
| SH-88120 | 4 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914021 | F4 | Out at 16:20, reads arrived at 16:27, belongs to SH-88119 |
| SH-88120 | 4 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914022 | F4 | Out at 16:20, reads arrived at 16:27, belongs to SH-88119 |
| SH-88120 | 4 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914023 | F4 | Out at 16:20, reads arrived at 16:27, belongs to SH-88119 |
| SH-88120 | 4 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914026 | F4 | Out at 16:20, reads arrived at 16:27, belongs to SH-88119 |
| SH-88120 | 4 | Wrong | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482914027 | F4 | Out at 16:20, reads arrived at 16:27, belongs to SH-88119 |

… (13 more rows in the original file)

**Sheet: Retest plan**

| Retest of the corrected build |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Files: retest\_reader\_log.csv (227 reads, 56 tags) and retest\_dock\_schedule.csv (14 shipments). Same columns and formats as the live files (TT-FS-07 section 7). Serials, shipments and orders are made up for the test. |   |   |   |   |   |   |   |   |   |   |
| Steps |   |   |   |   |   |   |   |   |   |   |
| 1. Quayline loads the corrected build with the settings from section 5: floor -70 dBm, pass gap 20 s, minimum reads 3 at all doors, two-door window 10 s, auto-release on, site time zone America/New\_York. |   |   |   |   |   |   |   |   |   |   |
| 2. Replay the retest pack. Every line must match this sheet and the Retest expected output sheet: identifiers, times to the second, ship dates and status. |   |   |   |   |   |   |   |   |   |   |
| 3. Replay the October 13 reader log and dock schedule. Each shipment must give the correct count and status on the Measures sheet (1,016 identifiers in all), with only the 3 unknown tags as exceptions. The October 13 test is the "whole test" for C3.2. |   |   |   |   |   |   |   |   |   |   |
| 4. Do the five live checks below on the dock. Replay cannot show them. |   |   |   |   |   |   |   |   |   |   |
| 5. Any wrong line, identifier, time or status is an open fault, graded under C2.1. Sign only if the conditions in C4.1 are met. |   |   |   |   |   |   |   |   |   |   |
| Replay tests |   |   |   |   |   |   |   |   |   |   |
| Test | Shipment | Door | Window, local | Order qty | Expected count | Expected status | Expected ship date | What it checks | Covers | What you would see if the fault is still there |
| R01 | SH-99101 | 1 | Oct 30 23:20 to 23:40 | 2 | 2 | RELEASED | 2026-10-30 | Summer time, late evening. Pallet label with extension digit 9. Times must end -04:00. | F5 | Passes if the clock is still -04:00. 0 of 2 if it has been set to -05:00. |
| R02 | SH-99102 | 1 | Nov 15 22:05 to 22:20 | 8 | 8 | RELEASED | 2026-11-15 | Serials of 11 and 12 digits, two each of the same item. Also 10, 8, 7 and 6 digits, and five lengths of company prefix. | F1 | 6 counted, held, two lines showing 4294967295. |
| R03 | SH-99103 | 2 | Nov 15 22:05 to 22:25 | 5 | 3 | HELD | 2026-11-15 | 5 go out, a case and a tote come back in before close. | F2 | 5 counted and released. |
| R04 | RC-99104 | 3 | Nov 15 22:05 to 22:25 | 3 | 3 | POSTED | 2026-11-15 | 3 booked in on a return. 1 tote goes out and is an exception. | FR-09 | Not tried on October 13. 4 counted would be wrong. |
| R05 | SH-99105 | 4 | Nov 15 22:05 to 22:25 | 2 | 2 | RELEASED | 2026-11-15 | Link down from 22:10 to 22:14, back before close. Times must be 22:11. | F4 | Count right and released, but times of 22:14. |
| R06 | SH-99106 | 2 | Nov 15 22:35 to 22:55 | 3 | 3 | RELEASED | 2026-11-15 | One case out, in, out again. One pass that starts before the door opens. One case comes in that was never on the truck (exception). | F2 | Count right, but the returning case is listed as an exception. |
| R07 | SH-99107 | 3 | Nov 15 22:35 to 22:55 | 2 | 2 | RELEASED | 2026-11-15 | Pass gap: 18 s is one pass, 26 s is two. A parked case. An unknown tag. | FR-03, 05, 12 | 3 counted if the gap in use is longer than 26 s, 1 if it is shorter than 18 s. |
| R08 | SH-99108 | 4 | Nov 15 22:35 to 22:55 | 4 | 4 | RELEASED | 2026-11-15 | Weak tags at door 4: 3 and 4 reads count, 2 do not. Reads at -70.0 count, reads below do not. | F6 | 1 counted if door 4 still needs 5 reads, or if the floor is -62. 5 counted if there is no floor. |
| R09 | SH-99109 | 1 | Nov 15 23:05 to 23:20 | 3 | 3 | RELEASED | 2026-11-15 | Totes and a case after 23:00 in winter time. Ship date must be November 15. Tote serials with no leading zeros. | F5 | With the clock at -04:00, has the 8 cases from R02 in place of its own. |
| R10 | SH-99110 | 2 | Nov 15 23:05 to 23:25 | 3 | 3 | RELEASED | 2026-11-15 | Two doors at once, with R11. The weaker door starts first on three cases. Also one parked case, one pass of 2 reads, and one case moved from this door to door 3. | F3, F2 | 3 counted and released, but two of the three cases are wrong (F3 alone). |
| R11 | SH-99111 | 3 | Nov 15 23:05 to 23:25 | 3 | 3 | RELEASED | 2026-11-15 | See R10. | F3 | 4 counted, held. |
| R12 | SH-99112 | 4 | Nov 15 23:05 to 23:20 | 4 | 4 | RELEASED | 2026-11-15 | Link down from 23:10 to 23:28, past close at 23:20. One case is half way through when it drops. Must be completed and posted again after 23:28. Includes an Iceland case. | F4, F1 | 1 counted. The others go to R13 or are lost. |
| R13 | SH-99113 | 4 | Nov 15 23:24 to 23:45 | 2 | 2 | RELEASED | 2026-11-15 | The next load, open when the stored reads arrive. | F4 | 4 counted. |
| R14 | SH-99114 | 1 | Nov 16 00:05 to 00:20 | 2 | 2 | RELEASED | 2026-11-16 | After midnight. Ship date must be November 16. Includes a Norway case. | F5, F1 | With the clock at -04:00, has the 3 items from R09. |
| Expected in all: 44 cases and totes, 2 pallets and 3 exceptions. A pallet is listed but not counted. |   |   |   |   |   |   |   |   |   |   |
| Live checks on the dock |   |   |   |   |   |   |   |   |   |   |
| L1 | Door 4: pull the network lead during a load, send a second pallet, and plug it back in after the next shipment opens. |   |   |   |   |   |   | Both shipments right. The first is posted again. (FR-01, FR-15) |   |   |
| L2 | Door 4: one iced pallet, as TC-15. |   |   |   |   |   |   | Every case with 3 or more good reads is listed. (FR-04) |   |   |
| L3 | Doors 2 and 3, then 3 and 4: load side by side, as TC-11 to TC-14. Include Iceland and Norway cases. |   |   |   |   |   |   | Serials match the load scans at both doors, not only the counts. (FR-06, FR-10) |   |   |
| L4 | Restart the TideTrack service with a shipment open, then send a pallet. |   |   |   |   |   |   | Counting resumes with nobody touching it and nothing is lost. (FR-16) |   |   |
| L5 | Close a shipment one case short. |   |   |   |   |   |   | ASN held, and the dock supervisor sees the alert on the tablet. (FR-13) |   |   |

**Sheet: Retest expected output**

| Retest pack: every case, tote and pallet the output file should contain |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Event time is the end of the pass that put the item there, cut to the whole second as the October 13 output does. Serials are plain numbers. |   |   |   |   |   |   |   |
| Test | Shipment | Type | Item | Description | GTIN-14, GRAI or SSCC-18 | Serial | Event time |
| R01 | SH-99101 | Case | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482990001 | 2026-10-30T23:30:04-04:00 |
| R01 | SH-99101 | Case | HK-1034 | Cod loin, fresh | 10748213103404 | 482990002 | 2026-10-30T23:30:05-04:00 |
| R01 | SH-99101 | Pallet |   | Pallet, listed not counted | 907482130041990014 |   | 2026-10-30T23:30:06-04:00 |
| R02 | SH-99102 | Case | SK-4001 | Cod loin, Iceland, MAP | 15694417040012 | 26315010001 | 2026-11-15T22:10:04-05:00 |
| R02 | SH-99102 | Case | SK-4001 | Cod loin, Iceland, MAP | 15694417040012 | 26315010002 | 2026-11-15T22:10:05-05:00 |
| R02 | SH-99102 | Case | NL-5003 | Salmon side, trim D, pin-bone out | 17038521650039 | 126314010001 | 2026-11-15T22:10:06-05:00 |
| R02 | SH-99102 | Case | NL-5003 | Salmon side, trim D, pin-bone out | 17038521650039 | 126314010002 | 2026-11-15T22:10:07-05:00 |
| R02 | SH-99102 | Case | DB-6001 | Sea scallop 20/30, IQF | 17540193060011 | 2631410001 | 2026-11-15T22:10:08-05:00 |
| R02 | SH-99102 | Case | AN-2011 | Oysters, Cape select, 100 ct | 10817394022115 | 31550001 | 2026-11-15T22:10:09-05:00 |
| R02 | SH-99102 | Case | FF-3007 | Sea scallop 10/20, dry | 10860014725071 | 790001 | 2026-11-15T22:10:10-05:00 |
| R02 | SH-99102 | Case | PB-7004 | Lobster tail 4 oz | 10863019070047 | 2990001 | 2026-11-15T22:10:11-05:00 |
| R02 | SH-99102 | Pallet |   | Pallet, listed not counted | 007482130041990028 |   | 2026-11-15T22:10:12-05:00 |
| R03 | SH-99103 | Case | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482990003 | 2026-11-15T22:08:04-05:00 |
| R03 | SH-99103 | Case | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482990004 | 2026-11-15T22:08:05-05:00 |
| R03 | SH-99103 | Case | HK-1051 | Pollock fillet | 10748213105170 | 482990005 | 2026-11-15T22:08:06-05:00 |
| R04 | RC-99104 | Tote | TB60 | Insulated tote 60 L, blue | 00748213100451 | 4291 | 2026-11-15T22:12:04-05:00 |
| R04 | RC-99104 | Tote | TB60 | Insulated tote 60 L, blue | 00748213100451 | 4292 | 2026-11-15T22:12:05-05:00 |
| R04 | RC-99104 | Case | HK-1163 | Swordfish loin | 10748213116367 | 482990007 | 2026-11-15T22:12:06-05:00 |
| R05 | SH-99105 | Case | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482990008 | 2026-11-15T22:11:04-05:00 |
| R05 | SH-99105 | Case | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482990009 | 2026-11-15T22:11:06-05:00 |
| R06 | SH-99106 | Case | HK-1140 | Chowder mix, frozen | 10748213114073 | 482990010 | 2026-11-15T22:35:02-05:00 |
| R06 | SH-99106 | Case | HK-1140 | Chowder mix, frozen | 10748213114073 | 482990011 | 2026-11-15T22:40:04-05:00 |
| R06 | SH-99106 | Case | HK-1140 | Chowder mix, frozen | 10748213114073 | 482990012 | 2026-11-15T22:48:04-05:00 |
| R07 | SH-99107 | Case | PB-7001 | Lobster meat, CK, frozen | 10863019070016 | 2990002 | 2026-11-15T22:40:04-05:00 |
| R07 | SH-99107 | Case | AN-2005 | Littleneck clams, 100 ct | 10817394022054 | 31550002 | 2026-11-15T22:42:54-05:00 |
| R08 | SH-99108 | Case | HK-1034 | Cod loin, fresh | 10748213103404 | 482990015 | 2026-11-15T22:40:04-05:00 |
| R08 | SH-99108 | Case | HK-1034 | Cod loin, fresh | 10748213103404 | 482990016 | 2026-11-15T22:40:15-05:00 |
| R08 | SH-99108 | Case | HK-1034 | Cod loin, fresh | 10748213103404 | 482990017 | 2026-11-15T22:40:24-05:00 |
| R08 | SH-99108 | Case | HK-1034 | Cod loin, fresh | 10748213103404 | 482990018 | 2026-11-15T22:40:34-05:00 |
| R09 | SH-99109 | Tote | TB60 | Insulated tote 60 L, blue | 00748213100451 | 4294 | 2026-11-15T23:10:04-05:00 |
| R09 | SH-99109 | Tote | TB60 | Insulated tote 60 L, blue | 00748213100451 | 4295 | 2026-11-15T23:10:05-05:00 |
| R09 | SH-99109 | Case | HK-1102 | Monkfish tail | 10748213110259 | 482990021 | 2026-11-15T23:10:06-05:00 |
| R10 | SH-99110 | Case | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482990022 | 2026-11-15T23:10:07-05:00 |
| R10 | SH-99110 | Case | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482990024 | 2026-11-15T23:14:13-05:00 |
| R10 | SH-99110 | Case | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482990027 | 2026-11-15T23:20:04-05:00 |
| R11 | SH-99111 | Case | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482990028 | 2026-11-15T23:09:04-05:00 |
| R11 | SH-99111 | Case | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482990023 | 2026-11-15T23:12:05-05:00 |
| R11 | SH-99111 | Case | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482990025 | 2026-11-15T23:16:07-05:00 |
| R12 | SH-99112 | Case | HK-1051 | Pollock fillet | 10748213105170 | 482990029 | 2026-11-15T23:08:04-05:00 |
| R12 | SH-99112 | Case | HK-1051 | Pollock fillet | 10748213105170 | 482990030 | 2026-11-15T23:10:03-05:00 |
| R12 | SH-99112 | Case | SK-4006 | Haddock portion, Iceland, MAP | 15694417040067 | 26315010003 | 2026-11-15T23:14:04-05:00 |
| R12 | SH-99112 | Case | HK-1051 | Pollock fillet | 10748213105170 | 482990031 | 2026-11-15T23:14:06-05:00 |
| R13 | SH-99113 | Case | HK-1163 | Swordfish loin | 10748213116367 | 482990032 | 2026-11-15T23:35:04-05:00 |
| R13 | SH-99113 | Case | HK-1163 | Swordfish loin | 10748213116367 | 482990033 | 2026-11-15T23:35:06-05:00 |
| R14 | SH-99114 | Case | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482990034 | 2026-11-16T00:10:04-05:00 |
| R14 | SH-99114 | Case | NL-5008 | Salmon portion 6 oz | 17038521650084 | 126314010003 | 2026-11-16T00:10:05-05:00 |
| Exceptions the output file should contain |   |   |   |   |   |   |   |
| Test | Shipment | Type | Item | Why | Identifier or raw EPC | Serial | Event time |
| R04 | RC-99104 | Tote | TB60 | Outbound pass on a return (FR-09) | 00748213100451 | 4293 | 2026-11-15T22:16:04-05:00 |
| R06 | SH-99106 | Case | HK-1140 | Inbound pass, not on the shipment (section 6) | 10748213114073 | 482990013 | 2026-11-15T22:50:04-05:00 |
| R07 | SH-99107 | Unknown |   | Unknown tag, raw EPC shown (FR-12) | E2003412A00000000000A001 |   | 2026-11-15T22:49:04-05:00 |

**Sheet: Retest hand check**

| Retest pack: each pass, for checking by hand |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line for each tag at each door, in time order. "Log lines" are seq numbers in retest\_reader\_log.csv. Times are Boston time. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Good reads are those at -70 dBm or stronger. In = starts outside and ends inside. Out = starts inside and ends outside. None = starts and ends on the same side. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Test | Door | EPC | Item | Serial or SSCC | Log lines | Start | End | Reads | Good reads | Strongest, dBm | Direction | What should happen |
| 1A | R01 | 1 | 30542DAAD46B86001CC9D7B1 | HK-1010 | 482990001 | 1, 3, 7 | Oct 30 23:30:00 | Oct 30 23:30:04 | 3 | 3 | -48.5 | Out | Loaded. |
| 1B | R01 | 1 | 30542DAAD46BC1001CC9D7B2 | HK-1034 | 482990002 | 2, 5, 8 | Oct 30 23:30:01 | Oct 30 23:30:05 | 3 | 3 | -48.5 | Out | Loaded. |
| 1P | R01 | 1 | 31542DAAD618B12C59000000 | Pallet | 907482130041990014 | 4, 6, 9 | Oct 30 23:30:02 | Oct 30 23:30:06 | 3 | 3 | -48.5 | Out | Pallet label with extension digit 9. Listed, not counted. |
| 3A | R03 | 2 | 30542DAAD46B8C001CC9D7B3 | HK-1012 | 482990003 | 10, 12, 17 | Nov 15 22:08:00 | Nov 15 22:08:04 | 3 | 3 | -48.5 | Out | Loaded. |
| 3B | R03 | 2 | 30542DAAD46B8C001CC9D7B4 | HK-1012 | 482990004 | 11, 14, 20 | Nov 15 22:08:01 | Nov 15 22:08:05 | 3 | 3 | -48.5 | Out | Loaded. |
| 3C | R03 | 2 | 30542DAAD46BED401CC9D7B5 | HK-1051 | 482990005 | 13, 18, 21 | Nov 15 22:08:02 | Nov 15 22:08:06 | 3 | 3 | -48.5 | Out | Loaded. |
| 3D | R03 | 2 | 30542DAAD46BED401CC9D7B6 | HK-1051 | 482990006 | 15, 19, 23 | Nov 15 22:08:03 | Nov 15 22:08:07 | 3 | 3 | -48.5 | Out | Loaded, then taken back off. |
| 3E | R03 | 2 | 33142DAAD409CF40000010C2 | TB60 | 4290 | 16, 22, 24 | Nov 15 22:08:04 | Nov 15 22:08:08 | 3 | 3 | -48.5 | Out | Loaded, then taken back off. |
| 2A | R02 | 1 | 30555B8F44659046207F2FD1 | SK-4001 | 26315010001 | 25, 27, 31 | Nov 15 22:10:00 | Nov 15 22:10:04 | 3 | 3 | -48.5 | Out | Loaded. |
| 2B | R02 | 1 | 30555B8F44659046207F2FD2 | SK-4001 | 26315010002 | 26, 29, 35 | Nov 15 22:10:01 | Nov 15 22:10:05 | 3 | 3 | -48.5 | Out | Loaded. |
| 2C | R02 | 1 | 305218FF200EA6DD68E6D591 | NL-5003 | 126314010001 | 28, 32, 39 | Nov 15 22:10:02 | Nov 15 22:10:06 | 3 | 3 | -48.5 | Out | Loaded. |
| 2D | R02 | 1 | 305218FF200EA6DD68E6D592 | NL-5003 | 126314010002 | 30, 36, 40 | Nov 15 22:10:03 | Nov 15 22:10:07 | 3 | 3 | -48.5 | Out | Loaded. |
| 2E | R02 | 1 | 3055CC37846784409CD82151 | DB-6001 | 2631410001 | 33, 37, 44 | Nov 15 22:10:04 | Nov 15 22:10:08 | 3 | 3 | -48.5 | Out | Loaded. |
| 2F | R02 | 1 | 304C4DF3E8A12EC001E16A31 | AN-2011 | 31550001 | 34, 41, 46 | Nov 15 22:10:05 | Nov 15 22:10:09 | 3 | 3 | -48.5 | Out | Loaded. |
| 2G | R02 | 1 | 30483342C8851AC0000C0DF1 | FF-3007 | 790001 | 38, 45, 48 | Nov 15 22:10:06 | Nov 15 22:10:10 | 3 | 3 | -48.5 | Out | Loaded. |
| 2H | R02 | 1 | 305434ACAC687F00002D9FB1 | PB-7004 | 2990001 | 42, 47, 50 | Nov 15 22:10:07 | Nov 15 22:10:11 | 3 | 3 | -48.5 | Out | Loaded. |
| 2P | R02 | 1 | 31542DAAD40040125A000000 | Pallet | 007482130041990028 | 43, 49, 51 | Nov 15 22:10:08 | Nov 15 22:10:12 | 3 | 3 | -48.5 | Out | Pallet. Listed, not counted. |
| 5A | R05 | 4 | 30542DAAD46B86001CC9D7B8 | HK-1010 | 482990008 | 62, 63, 64, 66, 68 | Nov 15 22:11:00 | Nov 15 22:11:04 | 5 | 5 | -47.5 | Out | Passes while the link is down. Reads arrive at 22:14. |
| 5B | R05 | 4 | 30542DAAD46B86001CC9D7B9 | HK-1010 | 482990009 | 65, 67, 69, 70, 71 | Nov 15 22:11:02 | Nov 15 22:11:06 | 5 | 5 | -47.5 | Out | Passes while the link is down. Reads arrive at 22:14. |
| 4A | R04 | 3 | 33142DAAD409CF40000010C3 | TB60 | 4291 | 52, 55, 57 | Nov 15 22:12:00 | Nov 15 22:12:04 | 3 | 3 | -49 | In | Booked in. |
| 4B | R04 | 3 | 33142DAAD409CF40000010C4 | TB60 | 4292 | 53, 56, 59 | Nov 15 22:12:01 | Nov 15 22:12:05 | 3 | 3 | -49 | In | Booked in. |
| 4C | R04 | 3 | 30542DAAD46D05001CC9D7B7 | HK-1163 | 482990007 | 54, 58, 60 | Nov 15 22:12:02 | Nov 15 22:12:06 | 3 | 3 | -49 | In | Booked in. |
| 3D | R03 | 2 | 30542DAAD46BED401CC9D7B6 | HK-1051 | 482990006 | 61, 73, 75 | Nov 15 22:14:00 | Nov 15 22:14:04 | 3 | 3 | -49 | In | Comes back in before close, so it comes off the shipment. |
| 3E | R03 | 2 | 33142DAAD409CF40000010C2 | TB60 | 4290 | 72, 74, 76 | Nov 15 22:14:01 | Nov 15 22:14:05 | 3 | 3 | -49 | In | Comes back in before close, so it comes off the shipment. |
| 4D | R04 | 3 | 33142DAAD409CF40000010C5 | TB60 | 4293 | 77, 78, 79 | Nov 15 22:16:00 | Nov 15 22:16:04 | 3 | 3 | -48.5 | Out | Goes out during a return. Exception, not booked in. |
| 6A | R06 | 2 | 30542DAAD46CCBC01CC9D7BA | HK-1140 | 482990010 | 80, 81, 82 | Nov 15 22:34:58 | Nov 15 22:35:02 | 3 | 3 | -48.5 | Out | Pass starts before the door opens and ends after. The end counts. |
| 6B | R06 | 2 | 30542DAAD46CCBC01CC9D7BB | HK-1140 | 482990011 | 85, 89, 93 | Nov 15 22:40:00 | Nov 15 22:40:04 | 3 | 3 | -48.5 | Out | Loaded. |
| 7A | R07 | 3 | 305434ACAC687E40002D9FB2 | PB-7001 | 2990002 | 84, 88, 92 | Nov 15 22:40:00 | Nov 15 22:40:04 | 3 | 3 | -48.5 | Out | Loaded. |
| 8A | R08 | 4 | 30542DAAD46BC1001CC9D7BF | HK-1034 | 482990015 | 83, 86, 90 | Nov 15 22:40:00 | Nov 15 22:40:04 | 3 | 3 | -65 | Out | Wet case, 3 reads. Counts. |
| 6C | R06 | 2 | 30542DAAD46CCBC01CC9D7BC | HK-1140 | 482990012 | 87, 91, 94 | Nov 15 22:40:02 | Nov 15 22:40:06 | 3 | 3 | -48.5 | Out | Loaded. |
| 8B | R08 | 4 | 30542DAAD46BC1001CC9D7C0 | HK-1034 | 482990016 | 95, 96, 97, 98 | Nov 15 22:40:10 | Nov 15 22:40:15 | 4 | 4 | -64.5 | Out | Wet case, 4 reads. Counts. |
| 8C | R08 | 4 | 30542DAAD46BC1001CC9D7C1 | HK-1034 | 482990017 | 99, 100, 101 | Nov 15 22:40:20 | Nov 15 22:40:24 | 3 | 3 | -69.5 | Out | 3 reads at the floor. -70.0 is not weaker than -70, so they count. |
| 8D | R08 | 4 | 30542DAAD46BC1001CC9D7C2 | HK-1034 | 482990018 | 102, 103, 104, 105, 106 | Nov 15 22:40:30 | Nov 15 22:40:34 | 5 | 5 | -47.5 | Out | Strong case, 5 reads. Counts. |
| 8E | R08 | 4 | 30542DAAD46BC1001CC9D7C3 | HK-1034 | 482990019 | 107, 108 | Nov 15 22:40:40 | Nov 15 22:40:43 | 2 | 2 | -64 | Out | 2 reads. Too few to count. |
| 8F | R08 | 4 | 30542DAAD46BC1001CC9D7C4 | HK-1034 | 482990020 | 109, 110, 111, 112, 113 | Nov 15 22:40:50 | Nov 15 22:40:54 | 5 | 2 | -68 | Out | 5 reads, 3 of them below the floor. 2 left, too few to count. |
| 7B | R07 | 3 | 304C4DF3E8A12D4001E16A32 | AN-2005 | 31550002 | 114, 115, 116, 117 | Nov 15 22:42:00 | Nov 15 22:42:54 | 4 | 4 | -49 | Out | Stops in the doorway. Gaps of 18 s, so one pass. |
| 6C | R06 | 2 | 30542DAAD46CCBC01CC9D7BC | HK-1140 | 482990012 | 118, 119, 120 | Nov 15 22:44:00 | Nov 15 22:44:04 | 3 | 3 | -49 | In | Comes back in. Off the shipment. |
| 7C | R07 | 3 | 30483342C8851980000C0DF2 | FF-3002 | 790002 | 121, 122, 123 | Nov 15 22:45:00 | Nov 15 22:45:03 | 3 | 3 | -52 | None | Inside reads only. Not a movement. |
| 7C | R07 | 3 | 30483342C8851980000C0DF2 | FF-3002 | 790002 | 124, 125, 126 | Nov 15 22:45:29 | Nov 15 22:45:32 | 3 | 3 | -55 | None | 26 s after the last read, so a new pass. Outside reads only. Not a movement. |
| 7D | R07 | 3 | 30542DAAD46C2CC01CC9D7BE | HK-1077 | 482990014 | 127, 128, 129 | Nov 15 22:47:00 | Nov 15 22:47:06 | 3 | 3 | -47 | None | Parked inside. Not a movement. |
| 6C | R06 | 2 | 30542DAAD46CCBC01CC9D7BC | HK-1140 | 482990012 | 130, 131, 132 | Nov 15 22:48:00 | Nov 15 22:48:04 | 3 | 3 | -48.5 | Out | Goes out again. Back on the shipment, once. |
| 7E | R07 | 3 | E2003412A00000000000A001 | Unknown |   | 133, 134, 135 | Nov 15 22:49:00 | Nov 15 22:49:04 | 3 | 3 | -48.5 | Out | Unknown tag. Exception with its raw EPC. |
| 6D | R06 | 2 | 30542DAAD46CCBC01CC9D7BD | HK-1140 | 482990013 | 136, 137, 138 | Nov 15 22:50:00 | Nov 15 22:50:04 | 3 | 3 | -49 | In | Comes in but was never on this truck. Exception. |
| 10G | R10/R11 | 2 | 30542DAAD46B8C001CC9D7CC | HK-1012 | 482990028 | 139, 140, 141 | Nov 15 23:07:00 | Nov 15 23:07:04 | 3 | 3 | -48.5 | Out | Loaded at door 2 by mistake. |
| 10G | R10/R11 | 2 | 30542DAAD46B8C001CC9D7CC | HK-1012 | 482990028 | 143, 146, 149 | Nov 15 23:08:00 | Nov 15 23:08:04 | 3 | 3 | -49 | In | Comes back in. Off SH-99110. |
| 12A | R12 | 4 | 30542DAAD46BED401CC9D7CD | HK-1051 | 482990029 | 142, 144, 145, 147, 148 | Nov 15 23:08:00 | Nov 15 23:08:04 | 5 | 5 | -47.5 | Out | Loaded before the link drops. |
| 10G | R10/R11 | 3 | 30542DAAD46B8C001CC9D7CC | HK-1012 | 482990028 | 150, 151, 152 | Nov 15 23:09:00 | Nov 15 23:09:04 | 3 | 3 | -48.5 | Out | Loaded at door 3. Not near the door 2 passes in time, so both doors stand. |
| 12B | R12 | 4 | 30542DAAD46BED401CC9D7CE | HK-1051 | 482990030 | 153, 154, 155, 200, 201 | Nov 15 23:09:57 | Nov 15 23:10:03 | 5 | 5 | -48 | Out | Link drops at 23:10:00, part way through. One pass by read time. |
| 9A | R09 | 1 | 33142DAAD409CF40000010C6 | TB60 | 4294 | 157, 160, 166 | Nov 15 23:10:00 | Nov 15 23:10:04 | 3 | 3 | -48.5 | Out | Loaded. |
| 10A | R10/R11 | 3 | 30542DAAD46B8C001CC9D7C6 | HK-1012 | 482990022 | 156, 159, 164 | Nov 15 23:10:00 | Nov 15 23:10:03.5 | 3 | 3 | -60 | Out | Picked up at door 3 first but weaker. Discarded. |
| 9B | R09 | 1 | 33142DAAD409CF40000010C7 | TB60 | 4295 | 158, 163, 168 | Nov 15 23:10:01 | Nov 15 23:10:05 | 3 | 3 | -48.5 | Out | Loaded. |
| 9C | R09 | 1 | 30542DAAD46C6C401CC9D7C5 | HK-1102 | 482990021 | 162, 165, 169 | Nov 15 23:10:02 | Nov 15 23:10:06 | 3 | 3 | -48.5 | Out | Loaded. |
| 10A | R10/R11 | 2 | 30542DAAD46B8C001CC9D7C6 | HK-1012 | 482990022 | 161, 167, 170 | Nov 15 23:10:02 | Nov 15 23:10:07 | 3 | 3 | -44 | Out | Really loaded here. Stronger, kept. |
| 10B | R10/R11 | 3 | 30542DAAD46B8C001CC9D7C7 | HK-1012 | 482990023 | 171, 173, 175 | Nov 15 23:12:00 | Nov 15 23:12:05 | 3 | 3 | -44 | Out | Really loaded here. Stronger, kept. |
| 10B | R10/R11 | 2 | 30542DAAD46B8C001CC9D7C7 | HK-1012 | 482990023 | 172, 174, 176 | Nov 15 23:12:02 | Nov 15 23:12:05.5 | 3 | 3 | -60 | Out | Weaker, second. Discarded. |
| 10C | R10/R11 | 3 | 30542DAAD46B8C001CC9D7C8 | HK-1012 | 482990024 | 177, 178, 179 | Nov 15 23:14:00 | Nov 15 23:14:03.5 | 3 | 3 | -60 | Out | Weaker and over before door 2 starts, but starts within 10 s. Discarded. |

… (13 more rows in the original file)
