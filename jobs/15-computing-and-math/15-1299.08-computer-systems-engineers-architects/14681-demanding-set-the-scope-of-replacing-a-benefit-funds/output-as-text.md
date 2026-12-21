# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TrustLine\_Replacement\_Workbook.xlsx

[Open the file](output/TrustLine_Replacement_Workbook.xlsx) · Excel workbook, 90 KB

**Sheet: Start here**

| Replacing TrustLine: the numbers behind the scope and impact statement |   |   |
|---|---|---|
| Potomac Glaziers Joint Benefit Funds. Prepared March 2026 for the April 16, 2026 Board meeting (ticket OPS-2291). |   |   |
| The answers |   |   |
| Question | Answer | Where it comes from |
| Go-live date | 2027-04-01 | Dates tested: first month that passes every test. Timeline: the month-by-month check |
| One-time cost | 409800 | Costs, sections 2 and 3 |
| Left under the Board's \$415,000 | 5200 | Costs, section 2 |
| Connections Keelson must add | 4 | Connections, lines 10 to 13 |
| Left out to stay inside the limit | Death-match load | Costs, section 4 |
| Staff time freed, net, in positions | 0.7252 | Staff time, section 1. Keelson said 2.1 |
| Hours from the five leads | 1012 | Staff time, section 2 |
| All plan tests pass? | Yes | Timeline, rows 30 to 35 |
| The tabs |   |   |
| Tab |   | What it shows |
| Connections |   | 33 links, with evidence, what Keelson's draft says and what we will do |
| Evidence check |   | Every job, sign-in and file transfer matched to a connection |
| Lead hours |   | Inputs: hours the leads have and hours Keelson needs |
| Timeline |   | The recommended plan, checked month by month |
| Dates tested |   | Fifteen go-live months put to the same tests |
| Other options |   | October 1, January 1 and the two-step plans, month by month |
| Costs |   | Cost of each option; recommended cost line by line; payments by month; yearly cost |
| Staff time |   | Keelson's two positions rechecked; project hours |
| By position |   | Effect on each covered position and the Article 19 test |
| Key dates |   | Deadline arithmetic |
| Issues |   | All issues with owner and date |
| Employer reports, Time study |   | Source data the formulas read |
| Assumptions |   |   |
| 1. Regular work in 2026 and 2027 follows the 2025 pattern, month by month (stated in the time study). |   |   |
| 2. Keelson's hours in Schedule D are right, and its prices hold to signing. |   |   |
| 3. The agreement is signed between April 17 and 30, 2026, so kickoff is May 1. |   |   |
| 4. Publisher support dates are Microsoft's published ones: SQL Server 2016, July 14, 2026; Windows Server 2016, January 12, 2027. They are not in the files we were given. Tiber Island should confirm both dates and that it can supply updates for both. |   |   |
| 5. Tiber Island's price for updates is per product, per server, per 12 months or part. Only TLDB01 needs them. |   |   |
| 6. The union hall can work from a once-a-day file (it makes one look-up a day now). Not yet asked. |   |   |
| 7. The phone line needs a live query because it looks up coverage during the call. |   |   |
| 8. Reciprocity counts as one added connection because all eleven funds share one layout (draft v3, 5.2). |   |   |
| 9. If Pension and the rest go live separately, the Board's two-month rule applies to each, and two extra months are paid for. |   |   |
| 10. Keelson bills added items when Build ends or when used. This affects timing only, not the total. |   |   |
| 11. Four training days are enough. Each extra day is \$1,900 and would come from contingency. |   |   |
| 12. The cyber policy renews on October 1, 2026 with the same out-of-support clause. |   |   |
| 13. If "Pause + recheck" in January needs more than 8 hours a lead, there are at least 14 more in every case (Finance is the tightest). |   |   |
| Blue figures are inputs copied from the source named. Black figures are formulas. Covered staff are shown by position, not by name. |   |   |

**Sheet: Connections**

| Everything TrustLine feeds or that leans on it |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One row for each connection. "Added" means a Keelson Added Interface (draft statement of work, section 5.2), which costs extra and takes build time. |   |   |   |   |   |   |   |   |   |   |
| No. | Who or what | What passes | How often | Job or sign-in | Evidence | Keelson's draft v3 | What we will do | Kind | One-time cost | Our lead |
| 1 | Blue Heron Health Network | Medical enrollment | Weekly, Monday | ENR\_BHHN\_834\_WKLY | 5 files in the log, about 6,800 people each | In Keelson base fee (B1) | Move to Keelson | In base fee | 0 | G. Maldonado |
| 2 | Tidewater Rx | Pharmacy eligibility | Weekdays, before 6 a.m. | ENR\_TIDERX\_DLY | 23 files in the log | In base fee (B2) | Move to Keelson | In base fee | 0 | G. Maldonado |
| 3 | Patuxent Dental Benefits | Dental enrollment, carrier since Jan 1, 2026 | Weekly, Wednesday | ENR\_PATUX\_834\_WKLY | 5 files in the log | Not in the draft | Swap in for Colonial Crest (B3) free of charge, before Configure ends May 31, 2026 | Swap | 0 | G. Maldonado |
| 4 | Colonial Crest Dental Plan | Dental enrollment, carrier until Dec 31, 2025 | Weekly, Tuesday | ENR\_DENTAL\_834\_WKLY | STILL RUNNING: 5 files, Feb 10 to Mar 10, 6,814 to 6,822 people each. Contract and privacy agreement ended Dec 31, 2025. Late claims used the 12/31 roster, so no file was needed | In the draft by mistake (B3) | Turn off now. Privacy Officer review | Stop | 0 | J. Peters; E. Wallace |
| 5 | Chesapeake Vision Care | Vision roster | Monthly, 1st | ENR\_VISION\_MTHLY | 1 file in the log. Contract ends Dec 31, 2026 | In base fee (B4) | Move to Keelson | In base fee | 0 | G. Maldonado |
| 6 | Rock Creek Trust Bank | Lockbox deposits in | Weekdays | BNK\_LOCKBOX\_IN | 22 files in the log | In base fee (B5) | Move to Keelson | In base fee | 0 | E. Wallace |
| 7 | Rock Creek Trust Bank | Checks issued (positive pay) | Weekly, Thursday | BNK\_POSPAY\_OUT | 4 files in the log | In base fee (B6) | Move to Keelson | In base fee | 0 | E. Wallace |
| 8 | Rock Creek Trust Bank | Pension direct deposit | Monthly, 25th | PEN\_ACH\_OUT | 1 file in the log, 1,063 records | In base fee (B7) | Move to Keelson. April 1, 2027 payment still goes from TrustLine | In base fee | 0 | L. Fields |
| 9 | LedgerPoint | General ledger journal | Monthly, 4th | GL\_EXPORT\_MTHLY | Written to the accounting share, so not in the transfer log. Contract ends Dec 31, 2026 | In base fee (B8) | Move to Keelson | In base fee | 0 | E. Wallace |
| 10 | Union hall dispatch office | Morning list of members in benefit standing | Daily, 5:10 a.m., weekends too | Not a job. Sign-in hall\_ro | One sign-in a day, 31 days out of 31, from DISPATCH-SRV (10.60.1.15), straight into the database. Not in the contract register; no data agreement found | Not in the draft | Build as a daily file. The hall uses one list all day, so a live link is not needed. The hall's IT person must read a file instead | Added, Class 1 | 8000 | T. Simpson |
| 11 | VoxLine automated phone line | "Am I covered today?" look-up during the call | All day, 6 a.m. to 10 p.m. | Not a job. Sign-in ivr\_svc | 2,407 look-ups in 31 days from VOXGW2. Contract ends June 30, 2027 | Not in the draft | Build as a live query. Ask VoxLine whether it charges for its side; nothing is included for that | Added, Class 3 | 22000 | J. Peters |
| 12 | Medicare coordination (federal contractor) | Roster out, answer file back | Quarterly: 8th and 26th of Jan, Apr, Jul, Oct | HLT\_MSP\_QTR\_OUT, HLT\_MSP\_QTR\_IN | Outside the log window, so it shows only in the job list. Required by law | Not in the draft | Build as a two-way exchange. First run on Keelson: April 8, 2027 | Added, Class 2 | 14000 | G. Maldonado |
| 13 | 11 sister funds (reciprocity) | Travelers' hours, in and out | Monthly, first days | Not a job. Excel workbook on the Data Specialist's PC | 9 Excel sign-ins that write to TrustLine (2,195 writes); ReciprocityHours table, 88,604 rows. 250 to 400 members a month | Not in the draft | Build as one two-way exchange (one layout, 5.2). Retire the 2013 workbook | Added, Class 2 | 14000 | T. Simpson |
| 14 | Sentinel Life Records | Death match: roster out, likely deaths back | May and November, 5th and 12th | PEN\_DM\_OUT, PEN\_DM\_IN | Outside the log window. 14 names last round | Not in the draft | LEFT OUT to stay inside the limit. Roster from the report writer; staff type in the answers, one to two hours a round | Left out | 0 | L. Fields |
| 15 | DocVault Imaging | Member index for scanned documents | Hourly | DV\_INDEX\_SYNC | 744 sign-ins from PGAPP02. Contract ends Mar 31, 2027, the day before go-live | Replaced by Keelson's image store (Schedule A) | No connection needed. But moving the existing scans is not in section 6. Keelson to answer before signing; extend DocVault to June 30, 2027 | Question | 0 | L. Marshall |
| 16 | Bright Harbor Legal Plan | Roster for a benefit dropped in 2023 | Weekly, Friday | ENR\_LEGAL\_WKLY | Job still writes a file; none was sent in the log. Contract ended Apr 30, 2023 | Not needed | Turn off now; delete the old rosters in D:\\Outbound\\Legal | Stop | 0 | J. Peters |
| 17 | Vacation fund | Export, fund merged July 2019 | Off since 2019 | VAC\_FUND\_EXPORT | Disabled | Not needed | Nothing to do | None | 0 | J. Peters |
| 18 | Internal Revenue Service | 1099-R file for pensioners | Yearly, January | PEN\_1099R\_ANNUAL | Uploaded by hand | Function in base fee | 2026 forms come from TrustLine in January 2027. 2027 forms from Keelson, with January to March loaded (\$7,500) | Function | 0 | L. Fields |
| 19 | Internal Revenue Service | 1095-B file and print file | Yearly, January | HLT\_1095B\_ANNUAL | Uploaded by hand | Function in base fee | 2026 forms from TrustLine in January 2027; 2027 forms from Keelson, with January to March loaded (\$7,500) | Function | 0 | G. Maldonado |
| 20 | Hollis Brandt Actuaries | Valuation data | Yearly, April 10 | ACT\_VAL\_EXTRACT | Last ran April 2025 | Report writer (5.4) | Run April 2027's from TrustLine during look-up. Report writer after that | Report | 0 | L. Fields |
| 21 | Whitcomb &amp; Dray, CPAs | Audit samples | Yearly, April 20 | AUD\_SAMPLE\_EXTRACT | Last ran April 2025 | Report writer (5.4) | Run April 2027's from TrustLine during look-up. Report writer after that | Report | 0 | E. Wallace |
| 22 | Linden Print &amp; Mail | Forms, notices, ID cards | As needed | Not a job. Uploaded by hand | Contract register C-046. Contract ends Feb 28, 2027 | ID card files and notices are functions | Upload by hand goes on. Check the print layouts in October testing | Function | 0 | L. Marshall |
| 23 | Late notices to employers | Merge file | Monthly, 22nd | CONT\_LATE\_LETTERS | Written to the contributions share | Function in base fee | Replaced | Function | 0 | T. Simpson |
| 24 | Loss-of-coverage notices | Letters and self-pay offers | Quarterly, 22nd | ELIG\_TERM\_NOTICES | Ran Feb 22, 2026 | Function in base fee | Replaced. Check in February 2027 | Function | 0 | G. Maldonado |
| 25 | Emailed reports (5) | Contribution aging, Board statistics, eligibility exceptions, pension applications, claims lag | Daily to every two months | RPT\_CONT\_AGING, RPT\_BOARD\_STATS, RPT\_ELIG\_EXCEPT, RPT\_PENSION\_APPS, RPT\_CLAIMS\_LAG | All enabled | Standard reports and report writer | Rebuild as Keelson reports. The daily eligibility exceptions list comes first | Report | 0 | Each lead |
| 26 | Required distributions list (age 73) | Report to Pension | Yearly, Oct 1 | PEN\_AGE73\_LIST | Last ran Oct 1, 2025 | Function in base fee | Replaced | Function | 0 | L. Fields |
| 27 | Spreadsheets in Finance and Pension | Excel reading from TrustLine | Now and then | Not a job. Excel sign-ins | 2 sign-ins each, read only | Report writer | Rebuild as reports | Report | 0 | E. Wallace; L. Fields |
| 28 | Spreadsheet, Director of Operations | Excel reading from TrustLine | Now and then | Not a job. Excel sign-in | 1 sign-in, Feb 26. Not mentioned in the interviews | Report writer | L. Marshall to say what it is for; rebuild as a report | Report | 0 | L. Marshall |
| 29 | Employers' monthly reports (168) | Hours worked, by paper, fax or email | Monthly, by the 15th | Keyed by hand; CONT\_POST\_BATCH | 48 email, 92 paper, 28 fax | Screen entry and upload in base fee | 48 move to upload on Keelson's template. 120 stay on paper or fax | Function | 0 | T. Simpson |
| 30 | Hours to pension | Posted hours roll to service credit | Weekdays, 8:30 p.m. | HRS\_ROLL\_TO\_PENSION | Inside TrustLine | Inside Keelson in one release | Nothing to buy. In two steps this link would cross systems and become an added connection | Function | 0 | T. Simpson; L. Fields |
| 31 | Tiber Island Hosting | Two servers, backups, monitoring | Continuous | BKP\_\*, MAINT\_\*; svc\_monitor | 31 daily checks in the trace | Not needed after retirement | Keep secure to June 30, 2027; then export, wipe and certificate | Retire | 0 | J. Peters |
| 32 | TLAPP01 and DocVault application server PGAPP02 | TrustLine program share, print queues; imaging | Continuous | None | TLAPP01 is on Windows Server 2022, still supported | Not needed after retirement | Retire TLAPP01 with TrustLine; PGAPP02 when DocVault ends | Retire | 0 | J. Peters |
| 33 | Blue Heron claims repricing | Repriced claims used by the examiners | Not known | No job, sign-in or file found | Only in the contract register (C-021). It seems to reach examiners outside TrustLine's automatic links | Repricing results are a function (Schedule A) | G. Maldonado to confirm how they arrive, before signing | Question | 0 | G. Maldonado |
|   | Added connections |   |   |   |   |   |   | 4 | 58000 |   |
| Blue: needs adding to Keelson's draft. Red: should stop now. Yellow: left out, or an open question. The year-to-date loads for lines 18 and 19 are priced on the Costs tab. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Evidence check**

| Every job, sign-in and transfer, matched to a connection |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: TLDB01 job list of March 12, 2026 (all jobs, on or off); sign-in trace and transfer log, both February 9 to March 11, 2026. |   |   |   |   |   |   |
| 1. Scheduled jobs (43) |   |   |   |   |   |   |
| Job | On? | Schedule | Last run | Step | Connection no. | Treatment |
| ELIG\_QTR\_DETERMINATION | Y | Day 20 of Feb, May, Aug, Nov 18:00 | 2026-02-20 18:00 | EXEC elig.usp\_QuarterlyDetermination | Internal | Keelson function: quarterly determination. Must fall inside side-by-side running |
| ELIG\_MONTH\_STATUS | Y | Monthly day 25 20:00 | 2026-02-25 20:00 | EXEC elig.usp\_MonthEndStatus | Internal | Keelson function: monthly status |
| CONT\_POST\_BATCH | Y | Weekdays 19:00 | 2026-03-11 19:00 | EXEC cont.usp\_PostRemittanceBatches | 29 | Keelson function: posting |
| VAC\_FUND\_EXPORT | N | Monthly day 3 05:00 | 2019-06-03 05:00 | EXEC edi.usp\_VacationFund | 17 | Vacation fund: Nothing to do |
| PEN\_PAYROLL\_CALC | Y | Monthly day 20 20:00 | 2026-02-20 20:00 | EXEC pen.usp\_MonthlyPayroll | Internal | Keelson function: monthly payroll |
| HRS\_ROLL\_TO\_PENSION | Y | Weekdays 20:30 | 2026-03-11 20:30 | EXEC pen.usp\_RollPostedHours  (cont.WorkHours -&gt; pen.ServiceCredit) | 30 | Hours to pension: Nothing to buy. In two steps this link would cross systems and become an added connection |
| ACT\_VAL\_EXTRACT | Y | Annual Apr 10 06:00 | 2025-04-10 06:00 | EXEC pen.usp\_ValuationExtract; out: \\\\PGFS01\\Pension\\Actuary | 20 | Hollis Brandt Actuaries: Run April 2027's from TrustLine during look-up. Report writer after that |
| HLT\_MSP\_QTR\_OUT | Y | Day 8 of Jan, Apr, Jul, Oct 05:00 | 2026-01-08 05:00 | EXEC edi.usp\_MSPInput; out: D:\\Xfer\\BCRC\\Out | 12 | Medicare coordination (federal contractor): Build as a two-way exchange. First run on Keelson: April 8, 2027 |
| HLT\_MSP\_QTR\_IN | Y | Day 26 of Jan, Apr, Jul, Oct 05:00 | 2026-01-26 05:00 | in: D:\\Xfer\\BCRC\\In; EXEC edi.usp\_LoadMSPResponse | 12 | Medicare coordination (federal contractor): Build as a two-way exchange. First run on Keelson: April 8, 2027 |
| PEN\_1099R\_ANNUAL | Y | Annual Jan 12 20:00 | 2026-01-12 20:00 | EXEC pen.usp\_Build1099R; out: \\\\PGFS01\\Pension\\1099R\\IRSTAX.txt | 18 | Internal Revenue Service: 2026 forms come from TrustLine in January 2027. 2027 forms from Keelson, with January to March loaded (\$7,500) |
| CONT\_LATE\_LETTERS | Y | Monthly day 22 06:30 | 2026-02-22 06:30 | EXEC cont.usp\_DelinquencyExtract; out: \\\\PGFS01\\Contributions\\Merge | 23 | Late notices to employers: Replaced |
| GL\_EXPORT\_MTHLY | Y | Monthly day 4 07:00 | 2026-03-04 07:00 | EXEC fin.usp\_GLJournal; out: \\\\PGFS01\\Accounting\\Import | 9 | LedgerPoint: Move to Keelson |
| MAINT\_SHRINK\_TEMP | N | Weekly Sat 22:00 | 2018-11-24 22:00 | DBCC SHRINKFILE | 31 | Already off. Nothing to do |
| AUD\_SAMPLE\_EXTRACT | Y | Annual Apr 20 06:00 | 2025-04-20 06:00 | EXEC fin.usp\_AuditSamples; out: \\\\PGFS01\\Accounting\\Audit | 21 | Whitcomb &amp; Dray, CPAs: Run April 2027's from TrustLine during look-up. Report writer after that |
| PEN\_AGE73\_LIST | Y | Annual Oct 1 06:00 | 2025-10-01 06:00 | EXEC pen.usp\_RMDList | 26 | Required distributions list (age 73): Replaced |
| ENR\_LEGAL\_WKLY | Y | Weekly Fri 05:00 | 2026-03-06 05:00 | EXEC edi.usp\_LegalRoster; out: D:\\Outbound\\Legal | 16 | Bright Harbor Legal Plan: Turn off now; delete the old rosters in D:\\Outbound\\Legal |
| ELIG\_TERM\_NOTICES | Y | Day 22 of Feb, May, Aug, Nov 06:00 | 2026-02-22 06:00 | EXEC elig.usp\_LossOfCoverageLetters | 24 | Loss-of-coverage notices: Replaced. Check in February 2027 |
| ENR\_VISION\_MTHLY | Y | Monthly day 1 04:45 | 2026-03-01 04:45 | EXEC edi.usp\_VisionRoster; sftp push | 5 | Chesapeake Vision Care: Move to Keelson |
| ENR\_DENTAL\_834\_WKLY | Y | Weekly Tue 04:15 | 2026-03-10 04:15 | EXEC edi.usp\_Build834 @partner=CCDP; sftp push | 4 | Colonial Crest Dental Plan: Turn off now. Privacy Officer review |
| RPT\_TRAINING\_HRS | N | Monthly day 6 06:00 | 2021-09-06 06:00 | sp\_send\_dbmail | None | Already off. Nothing to do |
| RPT\_CONT\_AGING | Y | Weekly Mon 06:00 | 2026-03-09 06:00 | sp\_send\_dbmail | 25 | Emailed reports (5): Rebuild as Keelson reports. The daily eligibility exceptions list comes first |
| RPT\_BOARD\_STATS | Y | Day 5 of Feb, Apr, Jun, Aug, Oct, Dec 06:00 | 2026-02-05 06:00 | sp\_send\_dbmail | 25 | Emailed reports (5): Rebuild as Keelson reports. The daily eligibility exceptions list comes first |
| RPT\_ELIG\_EXCEPT | Y | Weekdays 06:00 | 2026-03-12 06:00 | sp\_send\_dbmail | 25 | Emailed reports (5): Rebuild as Keelson reports. The daily eligibility exceptions list comes first |
| RPT\_PENSION\_APPS | Y | Weekly Mon 06:10 | 2026-03-09 06:10 | sp\_send\_dbmail | 25 | Emailed reports (5): Rebuild as Keelson reports. The daily eligibility exceptions list comes first |
| RPT\_CLAIMS\_LAG | Y | Monthly day 2 06:00 | 2026-03-02 06:00 | sp\_send\_dbmail | 25 | Emailed reports (5): Rebuild as Keelson reports. The daily eligibility exceptions list comes first |
| PEN\_DM\_IN | Y | Day 12 of May, Nov 05:00 | 2025-11-12 05:00 | sftp pull sentinel; EXEC pen.usp\_LoadDMHits | 14 | Sentinel Life Records: LEFT OUT to stay inside the limit. Roster from the report writer; staff type in the answers, one to two hours a round |
| PEN\_DM\_OUT | Y | Day 5 of May, Nov 05:00 | 2025-11-05 05:00 | EXEC pen.usp\_DMRoster; sftp push sentinel | 14 | Sentinel Life Records: LEFT OUT to stay inside the limit. Roster from the report writer; staff type in the answers, one to two hours a round |
| ENR\_BHHN\_834\_WKLY | Y | Weekly Mon 04:00 | 2026-03-09 04:00 | EXEC edi.usp\_Build834 @partner=BHHN; sftp push | 1 | Blue Heron Health Network: Move to Keelson |
| CLM\_ACCUM\_REFRESH | Y | Weekdays 05:00 | 2026-03-12 05:00 | EXEC clm.usp\_RefreshAccumulators | Internal | Keelson function: deductible totals |
| HLT\_1095B\_ANNUAL | Y | Annual Jan 19 20:00 | 2026-01-19 20:00 | EXEC elig.usp\_Build1095B; out: \\\\PGFS01\\Health\\1095B | 19 | Internal Revenue Service: 2026 forms from TrustLine in January 2027; 2027 forms from Keelson, with January to March loaded (\$7,500) |
| BNK\_POSPAY\_OUT | Y | Weekly Thu 17:30 | 2026-03-05 17:30 | EXEC fin.usp\_PositivePay; sftp push | 7 | Rock Creek Trust Bank: Move to Keelson |
| BNK\_LOCKBOX\_IN | Y | Weekdays 06:15 | 2026-03-12 06:15 | sftp pull; EXEC cont.usp\_LoadLockbox | 6 | Rock Creek Trust Bank: Move to Keelson |
| PEN\_ACH\_OUT | Y | Monthly day 25 10:00 | 2026-02-25 10:00 | EXEC pen.usp\_BuildNacha; sftp push | 8 | Rock Creek Trust Bank: Move to Keelson. April 1, 2027 payment still goes from TrustLine |
| syspolicy\_purge\_history | Y | Daily 02:00 | 2026-03-12 02:00 | (system) | 31 | Housekeeping. Ends with TrustLine |
| MAINT\_CHECKDB\_WKLY | Y | Weekly Sun 02:00 | 2026-03-08 02:00 | DBCC CHECKDB (TrustLine) | 31 | Housekeeping. Ends with TrustLine |
| BKP\_LOG\_15MIN | Y | Every 15 min | 2026-03-12 08:45 | BACKUP LOG TrustLine | 31 | Housekeeping. Ends with TrustLine |
| MAINT\_STATS\_DLY | Y | Daily 03:15 | 2026-03-12 03:15 | EXEC sp\_updatestats | 31 | Housekeeping. Ends with TrustLine |
| BKP\_FULL\_NIGHTLY | Y | Daily 23:00 | 2026-03-11 23:00 | BACKUP DATABASE TrustLine TO DISK E:\\SQLBackup | 31 | Housekeeping. Ends with TrustLine |
| MAINT\_REINDEX\_WKLY | Y | Weekly Sun 04:00 | 2026-03-08 04:00 | EXEC dbo.usp\_IndexOptimize | 31 | Housekeeping. Ends with TrustLine |
| BKP\_COPY\_OFFSITE | Y | Daily 01:30 | 2026-03-12 01:30 | robocopy E:\\SQLBackup \\\\tih-vault02\\pgjbf | 31 | Housekeeping. Ends with TrustLine |
| DV\_INDEX\_SYNC | Y | Hourly | 2026-03-12 08:00 | EXEC img.usp\_SyncMemberIndex | 15 | DocVault Imaging: No connection needed. But moving the existing scans is not in section 6. Keelson to answer before signing; extend DocVault to June 30, 2027 |
| ENR\_TIDERX\_DLY | Y | Weekdays 04:30 | 2026-03-12 04:30 | EXEC edi.usp\_RxElig; sftp push | 2 | Tidewater Rx: Move to Keelson |
| ENR\_PATUX\_834\_WKLY | Y | Weekly Wed 04:15 | 2026-03-11 04:15 | EXEC edi.usp\_Build834 @partner=PXDB; sftp push | 3 | Patuxent Dental Benefits: Swap in for Colonial Crest (B3) free of charge, before Configure ends May 31, 2026 |
| 2. Sign-ins other than staff using the TrustLine program |   |   |   |   |   |   |
| Sign-in | Count | From | Program | What it is | Connection no. | Pattern |
| PGJBF\\ewallace | 2 | PGWS-103 (10.20.4.107) | Microsoft Office 2016 | Finance spreadsheet | 27 | 2 days; between 10:31 and 11:15; 0 writes |
| PGJBF\\lfields | 2 | PGWS-108 (10.20.4.106) | Microsoft Office 2016 | Pension spreadsheet | 27 | 2 days; between 14:23 and 15:43; 0 writes |
| PGJBF\\lmarshall | 1 | PGWS-102 (10.20.4.108) | Microsoft Office 2016 | Operations spreadsheet | 28 | 1 days; between 09:46 and 09:46; 0 writes |
| PGJBF\\svc\_docvault | 744 | PGAPP02 (10.20.4.21) | DocVault Index Service | Document imaging index | 15 | 31 days; between 00:00 and 23:00; 14,289 writes |
| PGJBF\\svc\_monitor | 31 | TIH-MON01 (10.90.0.8) | TIH Health Check | Tiber Island health check | 31 | 31 days; between 01:45 and 01:45; 0 writes |
| PGJBF\\svc\_sql | 31 | TLDB01 (127.0.0.1) | SQLAgent - TSQL JobStep | Nightly backup | 31 | 31 days; between 23:00 and 23:00; 0 writes |
| PGJBF\\svc\_trustline | 46 | TLDB01 (127.0.0.1) | SQLAgent - TSQL JobStep | Scheduled jobs above | Jobs | 23 days; between 19:00 and 20:30; 271,417 writes |
| PGJBF\\svc\_xfer | 69 | TLDB01 (127.0.0.1) | SQLAgent - TSQL JobStep | Scheduled jobs above | Jobs | 23 days; between 04:00 and 06:30; 414,094 writes |
| Contributions Data Specialist | 9 | PGWS-117 (10.20.4.109) | Microsoft Office 2016 | Reciprocity workbook (writes to TrustLine) | 13 | 7 days; between 09:12 and 15:02; 2,195 writes |
| hall\_ro | 31 | DISPATCH-SRV (10.60.1.15) | Microsoft JDBC Driver for SQL Server | Union hall dispatch server | 10 | 31 days; between 05:10 and 05:10; 0 writes |
| ivr\_svc | 2407 | VOXGW2 (10.20.9.40) | VoxLine Gateway | VoxLine phone gateway | 11 | 31 days; between 06:00 and 21:59; 0 writes |

… (12 more rows in the original file)

**Sheet: Lead hours**

| Hours the five department leads have, and hours Keelson needs from them |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sources: staff time study 2025, "Leads by month" (regular work, planned the same for 2026 and 2027); Keelson draft v3, Schedule D. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Working hours in a month | 150 |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Regular work, hours by month |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lead | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
| G. Maldonado, Eligibility and Claims | 112 | 94 | 96 | 92 | 95 | 100 | 97 | 94 | 96 | 110 | 138 | 134 | 1258 |
| T. Simpson, Contributions | 114 | 106 | 108 | 105 | 124 | 128 | 108 | 104 | 106 | 108 | 112 | 110 | 1333 |
| L. Fields, Pension | 124 | 110 | 108 | 128 | 126 | 112 | 110 | 108 | 110 | 110 | 114 | 112 | 1372 |
| E. Wallace, Finance | 128 | 128 | 129 | 134 | 132 | 126 | 124 | 124 | 126 | 126 | 128 | 130 | 1535 |
| J. Peters, IT | 114 | 116 | 116 | 114 | 116 | 116 | 114 | 116 | 116 | 114 | 116 | 118 | 1386 |
| 2. Hours left for the project (working hours less regular work; no overtime, no temporary cover) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lead | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
| G. Maldonado, Eligibility and Claims | 38 | 56 | 54 | 58 | 55 | 50 | 53 | 56 | 54 | 40 | 12 | 16 | 542 |
| T. Simpson, Contributions | 36 | 44 | 42 | 45 | 26 | 22 | 42 | 46 | 44 | 42 | 38 | 40 | 467 |
| L. Fields, Pension | 26 | 40 | 42 | 22 | 24 | 38 | 40 | 42 | 40 | 40 | 36 | 38 | 428 |
| E. Wallace, Finance | 22 | 22 | 21 | 16 | 18 | 24 | 26 | 26 | 24 | 24 | 22 | 20 | 265 |
| J. Peters, IT | 36 | 34 | 34 | 36 | 34 | 34 | 36 | 34 | 34 | 36 | 34 | 32 | 414 |
| 3. Hours Keelson needs from each lead, per month of each stage (Schedule D) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lead | Configure | Build | Test | Side by side | First month live | Pause + recheck |   |   |   |   |   |   |   |
| G. Maldonado, Eligibility and Claims | 24 | 12 | 36 | 52 | 30 | 8 |   |   |   |   |   |   |   |
| T. Simpson, Contributions | 24 | 12 | 32 | 40 | 24 | 8 |   |   |   |   |   |   |   |
| L. Fields, Pension | 20 | 10 | 24 | 36 | 20 | 8 |   |   |   |   |   |   |   |
| E. Wallace, Finance | 8 | 8 | 12 | 20 | 12 | 8 |   |   |   |   |   |   |   |
| J. Peters, IT | 20 | 30 | 24 | 24 | 30 | 8 |   |   |   |   |   |   |   |
| "Pause + recheck" is our own allowance, not Keelson's: 8 hours for each lead in January 2027 to enter the new year's plan changes and recheck fixes made after October testing. A plain "Pause" month needs no lead hours. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What drives the busy months: Eligibility - open enrollment Nov 2 to Dec 4, then rulings to year end. Contributions - new rates June 1. Pension - 1099-R in January, actuary in April and May. Finance - auditors Apr 20 to May 22. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Timeline**

| Recommended plan: one release, live April 1, 2027, checked against the leads' hours |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change a stage name in row 6 (blue) and every check below recalculates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month |   | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 |
| Stage |   | Configure | Build | Build | Build | Build | Test | Pause | Pause | Pause + recheck | Side by side | Side by side | First month live | TrustLine look-up | TrustLine look-up |
| Quarterly eligibility determination this month? |   | Day 20 |   |   | Day 20 |   |   | Day 20 |   |   | Day 20 |   |   | Day 20 |   |
| Lead |   | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 |
| G. Maldonado, Eligibility and Claims | Needed | 24 | 12 | 12 | 12 | 12 | 36 | 0 | 0 | 8 | 52 | 52 | 30 | 0 | 0 |
|   | Available | 55 | 50 | 53 | 56 | 54 | 40 | 12 | 16 | 38 | 56 | 54 | 58 | 55 | 50 |
|   | Left over | 31 | 38 | 41 | 44 | 42 | 4 | 12 | 16 | 30 | 4 | 2 | 28 | 55 | 50 |
| T. Simpson, Contributions | Needed | 24 | 12 | 12 | 12 | 12 | 32 | 0 | 0 | 8 | 40 | 40 | 24 | 0 | 0 |
|   | Available | 26 | 22 | 42 | 46 | 44 | 42 | 38 | 40 | 36 | 44 | 42 | 45 | 26 | 22 |
|   | Left over | 2 | 10 | 30 | 34 | 32 | 10 | 38 | 40 | 28 | 4 | 2 | 21 | 26 | 22 |
| L. Fields, Pension | Needed | 20 | 10 | 10 | 10 | 10 | 24 | 0 | 0 | 8 | 36 | 36 | 20 | 0 | 0 |
|   | Available | 24 | 38 | 40 | 42 | 40 | 40 | 36 | 38 | 26 | 40 | 42 | 22 | 24 | 38 |
|   | Left over | 4 | 28 | 30 | 32 | 30 | 16 | 36 | 38 | 18 | 4 | 6 | 2 | 24 | 38 |
| E. Wallace, Finance | Needed | 8 | 8 | 8 | 8 | 8 | 12 | 0 | 0 | 8 | 20 | 20 | 12 | 0 | 0 |
|   | Available | 18 | 24 | 26 | 26 | 24 | 24 | 22 | 20 | 22 | 22 | 21 | 16 | 18 | 24 |
|   | Left over | 10 | 16 | 18 | 18 | 16 | 12 | 22 | 20 | 14 | 2 | 1 | 4 | 18 | 24 |
| J. Peters, IT | Needed | 20 | 30 | 30 | 30 | 30 | 24 | 0 | 0 | 8 | 24 | 24 | 30 | 0 | 0 |
|   | Available | 34 | 34 | 36 | 34 | 34 | 36 | 34 | 32 | 36 | 34 | 34 | 36 | 34 | 34 |
|   | Left over | 14 | 4 | 6 | 4 | 4 | 12 | 34 | 32 | 28 | 10 | 10 | 6 | 34 | 34 |
| Green: enough time. Yellow: enough, but two hours or less to spare. Red: not enough. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The Board's conditions and Keelson's rules |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Result | What it checks |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No lead is ever short of hours | Pass | Minutes, item 6: no overtime and no temporary cover for the leads |   |   |   |   |   |   |   |   |   |   |   |   |   |
| At least two months side by side | Pass | Motion 2026-04 (c) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A quarterly determination falls inside them | Pass | Motion 2026-04 (c); determinations run Feb, May, Aug and Nov 20 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Build is long enough for the added connections | Pass | Draft v3, 4.1 and 4.3: two months, plus one for every two added connections |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pause is four months or less in all | Pass | Draft v3, 4.6: free up to four months |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TrustLine kept 90 days after go-live | Pass | Motion 2026-04 (d) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Added connections in the release | 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Why this shape |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| October testing: every lead has at least 4 hours to spare. January would also fit, but with only 2 hours to spare for Eligibility and Pension. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Testing in October leaves January as a reserve. If Build runs late by one to three months, testing moves to January and April 1 still holds (rule 4.6 counts the same months as pause). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| November to January is paused: open enrollment, year-end rulings and tax forms. Nobody learns the new system during open enrollment. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| February and March is the first pair of back-to-back months, with a determination in it, when all five leads have the hours. See "Dates tested". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If signing slips past April 30: a July 1 kickoff (July configure, August to November build, January test) also reaches April 1. A June 1 kickoff does not fit (Contributions has 22 hours in June and needs 24). Keelson must first extend its prices in writing. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Dates tested**

| Every go-live month from October 2026 to December 2027, put to the same tests |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One release, kickoff May 1, 2026, four added connections, two months side by side just before go-live. Figures are the hours left over; red means the lead does not have the time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Go-live | Side by side from | to | Built and tested in time? | Determination included? | A month to test in? | Elig.: side by side | Contrib.: side by side | Pension: side by side | Finance: side by side | IT: side by side | Elig.: first live month | Contrib.: first live month | Pension: first live month | Finance: first live month | IT: first live month |
| 2026-10-01 | 2026-08-01 | 2026-09-01 | No | Yes | No | 2 | 4 | 4 | 4 | 10 | 10 | 18 | 20 | 12 | 6 |
| 2026-11-01 | 2026-09-01 | 2026-10-01 | No | No | No | -12 | 2 | 4 | 4 | 10 | -18 | 14 | 16 | 10 | 4 |
| 2026-12-01 | 2026-10-01 | 2026-11-01 | No | Yes | No | -40 | -2 | 0 | 2 | 10 | -14 | 16 | 18 | 8 | 2 |
| 2027-01-01 | 2026-11-01 | 2026-12-01 | Yes | Yes | Yes | -40 | -2 | 0 | 0 | 8 | 8 | 12 | 6 | 10 | 6 |
| 2027-02-01 | 2026-12-01 | 2027-01-01 | Yes | No | Yes | -36 | -4 | -10 | 0 | 8 | 26 | 20 | 20 | 10 | 4 |
| 2027-03-01 | 2027-01-01 | 2027-02-01 | Yes | Yes | Yes | -14 | -4 | -10 | 2 | 10 | 24 | 18 | 22 | 9 | 4 |
| 2027-04-01 | 2027-02-01 | 2027-03-01 | Yes | Yes | Yes | 2 | 2 | 4 | 1 | 10 | 28 | 21 | 2 | 4 | 6 |
| 2027-05-01 | 2027-03-01 | 2027-04-01 | Yes | No | Yes | 2 | 2 | -14 | -4 | 10 | 25 | 2 | 4 | 6 | 4 |
| 2027-06-01 | 2027-04-01 | 2027-05-01 | Yes | Yes | Yes | 3 | -14 | -14 | -4 | 10 | 20 | -2 | 18 | 12 | 4 |
| 2027-07-01 | 2027-05-01 | 2027-06-01 | Yes | Yes | Yes | -2 | -18 | -12 | -2 | 10 | 23 | 18 | 20 | 14 | 6 |
| 2027-08-01 | 2027-06-01 | 2027-07-01 | Yes | No | Yes | -2 | -18 | 2 | 4 | 10 | 26 | 22 | 22 | 14 | 4 |
| 2027-09-01 | 2027-07-01 | 2027-08-01 | Yes | Yes | Yes | 1 | 2 | 4 | 6 | 10 | 24 | 20 | 20 | 12 | 4 |
| 2027-10-01 | 2027-08-01 | 2027-09-01 | Yes | Yes | Yes | 2 | 4 | 4 | 4 | 10 | 10 | 18 | 20 | 12 | 6 |
| 2027-11-01 | 2027-09-01 | 2027-10-01 | Yes | No | Yes | -12 | 2 | 4 | 4 | 10 | -18 | 14 | 16 | 10 | 4 |
| 2027-12-01 | 2027-10-01 | 2027-11-01 | Yes | Yes | Yes | -40 | -2 | 0 | 2 | 10 | -14 | 16 | 18 | 8 | 2 |
| Kickoff | 2026-05-01 | Configure 1 month, build 2 + 2 months (four added connections), test 1 month. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Earliest test month | 2026-10-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Earliest side by side | 2026-11-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours left over if testing fell in this month (needs all five leads): |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Elig. | Contrib. | Pension | Finance | IT | All five? |   |   |   |   |   |   |   |   |   |
| 2026-10-01 | 4 | 10 | 16 | 12 | 12 | Yes |   |   |   |   |   |   |   |   |   |
| 2026-11-01 | -24 | 6 | 12 | 10 | 10 | No |   |   |   |   |   |   |   |   |   |
| 2026-12-01 | -20 | 8 | 14 | 8 | 8 | No |   |   |   |   |   |   |   |   |   |
| 2027-01-01 | 2 | 4 | 2 | 10 | 12 | Yes |   |   |   |   |   |   |   |   |   |
| 2027-02-01 | 20 | 12 | 16 | 10 | 10 | Yes |   |   |   |   |   |   |   |   |   |
| 2027-03-01 | 18 | 10 | 18 | 9 | 10 | Yes |   |   |   |   |   |   |   |   |   |
| 2027-04-01 | 22 | 13 | -2 | 4 | 12 | No |   |   |   |   |   |   |   |   |   |
| 2027-05-01 | 19 | -6 | 0 | 6 | 10 | No |   |   |   |   |   |   |   |   |   |
| 2027-06-01 | 14 | -10 | 14 | 12 | 10 | No |   |   |   |   |   |   |   |   |   |
| 2027-07-01 | 17 | 10 | 16 | 14 | 12 | Yes |   |   |   |   |   |   |   |   |   |
| 2027-08-01 | 20 | 14 | 18 | 14 | 10 | Yes |   |   |   |   |   |   |   |   |   |
| 2027-09-01 | 18 | 12 | 16 | 12 | 10 | Yes |   |   |   |   |   |   |   |   |   |
| 2027-10-01 | 4 | 10 | 16 | 12 | 12 | Yes |   |   |   |   |   |   |   |   |   |
| 2027-11-01 | -24 | 6 | 12 | 10 | 10 | No |   |   |   |   |   |   |   |   |   |
| First date that works: April 1, 2027. The next are September 1 and October 1, 2027; both would need more than the four free months of pause, so Keelson would have to agree terms. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Other options**

| The other dates the Board raised, month by month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same method as the Timeline tab. Stage names in blue can be changed. Red means more hours needed than the lead has. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. One release on October 1, 2026 (Keelson's proposal) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The hours fit, but only because the plan leaves things out: no added connections (union hall, phone line, Medicare, reciprocity) and one month side by side (September), which has no eligibility determination. Both break Motion 2026-04 (c) or stop a daily service. With the four connections, … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 |
| All functions | Stage | Configure | Build | Build | Test | Side by side | First month live |   |   |   |   |   |   |   |   |
| G. Maldonado, Eligibility and Claims | Left over | 31 | 38 | 41 | 20 | 2 | 10 |   |   |   |   |   |   |   |   |
| T. Simpson, Contributions | Left over | 2 | 10 | 30 | 14 | 4 | 18 |   |   |   |   |   |   |   |   |
| L. Fields, Pension | Left over | 4 | 28 | 30 | 18 | 4 | 20 |   |   |   |   |   |   |   |   |
| E. Wallace, Finance | Left over | 10 | 16 | 18 | 14 | 4 | 12 |   |   |   |   |   |   |   |   |
| J. Peters, IT | Left over | 14 | 4 | 6 | 10 | 10 | 6 |   |   |   |   |   |   |   |   |
| Months in which a lead is short | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. One release on January 1, 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Four added connections and two months side by side. The determination of November 20 is inside. But the side-by-side months are open enrollment: Eligibility needs 52 hours a month and has 12 in November and 16 in December. Contributions is 2 hours short in November. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 |
| All functions | Stage | Configure | Build | Build | Build | Build | Test | Side by side | Side by side | First month live |   |   |   |   |   |
| G. Maldonado, Eligibility and Claims | Left over | 31 | 38 | 41 | 44 | 42 | 4 | -40 | -36 | 8 |   |   |   |   |   |
| T. Simpson, Contributions | Left over | 2 | 10 | 30 | 34 | 32 | 10 | -2 | 0 | 12 |   |   |   |   |   |
| L. Fields, Pension | Left over | 4 | 28 | 30 | 32 | 30 | 16 | 0 | 2 | 6 |   |   |   |   |   |
| E. Wallace, Finance | Left over | 10 | 16 | 18 | 18 | 16 | 12 | 2 | 0 | 10 |   |   |   |   |   |
| J. Peters, IT | Left over | 14 | 4 | 6 | 4 | 4 | 12 | 10 | 8 | 6 |   |   |   |   |   |
| Months in which a lead is short | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C. Two steps, Pension first on January 1, 2027, the rest on October 1, 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pension on January 1 fits the hours. But Pension then needs a daily hours file from TrustLine (one more added connection), and IT is on both releases and never has room for two at once, so the second starts after the first is live. TrustLine runs until the end of 2027. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 |
| Pension | Stage | Configure | Build | Build | Build | Test | Pause | Side by side | Side by side | First month live |   |   |   |   |   |
| Contributions, Eligibility, Health | Stage |   |   |   |   |   |   |   |   |   | Configure | Build | Build | Build | Build |
| G. Maldonado, Eligibility and Claims | Left over |   |   |   |   |   |   |   |   |   | 32 | 42 | 46 | 43 | 38 |
| T. Simpson, Contributions | Left over |   |   |   |   |   |   |   |   |   | 20 | 30 | 33 | 14 | 10 |
| L. Fields, Pension | Left over | 4 | 28 | 30 | 32 | 16 |   | 0 | 2 | 6 |   |   |   |   |   |
| E. Wallace, Finance | Left over | 10 | 16 | 18 | 18 | 12 |   | 2 | 0 | 10 | 14 | 13 | 8 | 10 | 16 |
| J. Peters, IT | Left over | 14 | 4 | 6 | 4 | 10 |   | 10 | 8 | 6 | 14 | 4 | 6 | 4 | 4 |
| Months in which a lead is short | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D. The same, squeezed so that both steps finish by April 1, 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The quickest two-step plan that Keelson's rules allow ends on the same day as one release. It works only if somebody else does J. Peters's share: red in the IT row. It still costs more than the limit (see Costs). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 |
| Pension | Stage | Configure | Build | Build | Build | Test | Side by side | Side by side | First month live |   |   |   |   |   |   |
| Contributions, Eligibility, Health | Stage | Configure | Build | Build | Build | Build | Pause | Pause | Pause | Test | Side by side | Side by side | First month live |   |   |
| G. Maldonado, Eligibility and Claims | Left over | 31 | 38 | 41 | 44 | 42 |   |   |   | 2 | 4 | 2 | 28 |   |   |
| T. Simpson, Contributions | Left over | 2 | 10 | 30 | 34 | 32 |   |   |   | 4 | 4 | 2 | 21 |   |   |
| L. Fields, Pension | Left over | 4 | 28 | 30 | 32 | 16 | 4 | 0 | 18 |   |   |   |   |   |   |
| E. Wallace, Finance | Left over | 2 | 8 | 10 | 10 | 4 | 4 | 2 | 8 | 10 | 2 | 1 | 4 |   |   |
| J. Peters, IT | Left over | -6 | -26 | -24 | -26 | -20 | 12 | 10 | 2 | 12 | 10 | 10 | 6 |   |   |
| Months in which a lead is short | 5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| E. Two steps, Pension last: the rest on April 1, 2027, Pension on December 1, 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The rest would go live on April 1, the same date as one release, and Pension would follow eight months later. While Pension stays on TrustLine it needs the new hours sent back every night: another added connection, and a change to TrustLine that nobody sells or supports. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 |
| Contributions, Eligibility, Health | Stage | Configure | Build | Build | Build | Build | Build | Pause | Pause | Test | Side by side | Side by side | First month live |   |   |
| Pension | Stage |   |   |   |   |   |   |   |   |   |   |   |   | Configure | Build |
| G. Maldonado, Eligibility and Claims | Left over | 31 | 38 | 41 | 44 | 42 | 28 |   |   | 2 | 4 | 2 | 28 |   |   |
| T. Simpson, Contributions | Left over | 2 | 10 | 30 | 34 | 32 | 30 |   |   | 4 | 4 | 2 | 21 |   |   |
| L. Fields, Pension | Left over |   |   |   |   |   |   |   |   |   |   |   |   | 4 | 28 |
| E. Wallace, Finance | Left over | 10 | 16 | 18 | 18 | 16 | 16 |   |   | 10 | 2 | 1 | 4 | 10 | 16 |
| J. Peters, IT | Left over | 14 | 4 | 6 | 4 | 4 | 6 |   |   | 12 | 10 | 10 | 6 | 14 | 4 |
| Months in which a lead is short | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Costs**

| One-time cost against the \$415,000 limit |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Prices: Keelson draft v3, Schedule C; Tiber Island agreement, section 3 and Exhibit A. Blue cells are inputs. |   |   |   |   |   |   |   |   |   |   |
| 1. Quantities |   |   |   |   |   |   |   |   |   |   |
| Item | Unit price | Recommended: April 1, 2027 | January 1, 2027, one release | Pension first (Jan 1), rest Oct 1, 2027 | Pension first, squeezed to April 1 | Rest April 1, Pension last Dec 1, 2027 | Recommended plus death-match load | Recommended, union hall as a live link | Recommended, hosting left to renew itself | October 1 as Keelson drafted it |
| Base fee | 248000 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Second-release charge | 36000 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| Added connection, Class 1: one-way file | 8000 | 1 | 1 | 2 | 2 | 2 | 1 | 0 | 1 | 0 |
| Added connection, Class 2: two-way exchange | 14000 | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 0 |
| Added connection, Class 3: live query | 22000 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 0 |
| Side-by-side months after the first of each release | 6000 | 1 | 1 | 2 | 2 | 2 | 1 | 1 | 1 | 0 |
| Hours and service credit before the last seven plan years | 18000 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Year-to-date load, per tax form (1099-R, 1095-B) | 7500 | 2 | 0 | 1 | 1 | 2 | 2 | 2 | 2 | 2 |
| Contingency, share of Keelson fees (Motion 2026-04 (b)) | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 |
| SQL Server 2016 extended security updates, 12-month blocks | 5400 | 1 | 1 | 2 | 1 | 2 | 1 | 1 | 1 | 1 |
| Windows Server 2016 extended security updates, 12-month blocks | 5400 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 0 |
| Hosting after Dec 31, 2026, month to month (2,600 x 125%) | 3250 | 6 | 3 | 0 | 6 | 2 | 6 | 6 | 0 | 0 |
| Hosting after Dec 31, 2026, 12-month renewal, months owed | 2600 | 0 | 0 | 12 | 0 | 12 | 0 | 0 | 12 | 0 |
| 2. Cost |   |   |   |   |   |   |   |   |   |   |
|   |   | Recommended: April 1, 2027 | January 1, 2027, one release | Pension first (Jan 1), rest Oct 1, 2027 | Pension first, squeezed to April 1 | Rest April 1, Pension last Dec 1, 2027 | Recommended plus death-match load | Recommended, union hall as a live link | Recommended, hosting left to renew itself | October 1 as Keelson drafted it |
| Keelson one-time fees |   | 345000 | 330000 | 387500 | 387500 | 395000 | 359000 | 359000 | 345000 | 281000 |
| Contingency |   | 34500 | 33000 | 38750 | 38750 | 39500 | 35900 | 35900 | 34500 | 28100 |
| Keeping TrustLine secure |   | 10800 | 10800 | 16200 | 10800 | 21600 | 10800 | 10800 | 10800 | 5400 |
| Keeping TrustLine running (hosting) |   | 19500 | 9750 | 31200 | 19500 | 37700 | 19500 | 19500 | 31200 | 0 |
| Total counted against the limit |   | 409800 | 383550 | 473650 | 456550 | 493800 | 425200 | 425200 | 421500 | 314500 |
| The Board's limit | 415000 | 415000 | 415000 | 415000 | 415000 | 415000 | 415000 | 415000 | 415000 | 415000 |
| Left under the limit (red: over) |   | 5200 | 31450 | -58650 | -41550 | -78800 | -10200 | -10200 | -6500 | 100500 |
| January 1 is cheaper but the leads do not have the hours. October 1 as drafted is cheaper because it leaves out four connections and half the side-by-side running. Neither meets the Board's conditions. |   |   |   |   |   |   |   |   |   |   |
| 3. The recommended cost, line by line |   |   |   |   |   |   |   |   |   |   |
| Line | Cost | Why it is needed |   |   |   |   |   |   |   |   |
| Keelson base fee, one release | 248000 | Draft v3, Schedule C |   |   |   |   |   |   |   |   |
| Union hall morning list (Class 1) | 8000 | Once a day at 5:10 a.m., 31 days out of 31 in the trace. A daily file does the job; a live link would cost \$22,000 |   |   |   |   |   |   |   |   |
| Automated phone line (Class 3) | 22000 | VoxLine looks up coverage while the caller is on the line: 2,407 look-ups in 31 days |   |   |   |   |   |   |   |   |
| Medicare coordination (Class 2) | 14000 | File out and answer back every quarter; required by federal law |   |   |   |   |   |   |   |   |
| Reciprocity with 11 sister funds (Class 2) | 14000 | Both directions, one shared layout, so one connection under 5.2. 250 to 400 members a month |   |   |   |   |   |   |   |   |
| Second month side by side | 6000 | Motion 2026-04 (c) |   |   |   |   |   |   |   |   |
| All hours and service credit before the last seven plan years | 18000 | Pension needs every hour since 1974 to figure a benefit; TrustLine will be gone |   |   |   |   |   |   |   |   |
| January to March 2027 loaded for 1099-R and 1095-B | 15000 | Draft v3, 6.3: without it Keelson cannot produce the 2027 forms |   |   |   |   |   |   |   |   |
| Keelson fees | 345000 |   |   |   |   |   |   |   |   |   |
| Contingency, 10% | 34500 | Motion 2026-04 (b) |   |   |   |   |   |   |   |   |
| SQL Server security updates, one 12-month block | 5400 | Publisher support ends July 14, 2026. Block runs to July 13, 2027; TrustLine retires June 30 |   |   |   |   |   |   |   |   |
| Windows Server security updates, one 12-month block | 5400 | Publisher support ends January 12, 2027. TLDB01 only; TLAPP01 is on Windows Server 2022 |   |   |   |   |   |   |   |   |
| Hosting January to June 2027, month to month | 19500 | Needs written notice by October 2, 2026. Without it: a 12-month renewal, \$31,200 |   |   |   |   |   |   |   |   |
| Total | 409800 |   |   |   |   |   |   |   |   |   |
| Check: same as section 2 | Agrees |   |   |   |   |   |   |   |   |   |
| 4. Choosing what to leave out |   |   |   |   |   |   |   |   |   |   |
| Connection not in Keelson's draft | Saves, with contingency | If we left it out |   |   |   |   |   |   |   |   |
| Union hall list | 8800 | The hall cannot dispatch members that morning. Keep. |   |   |   |   |   |   |   |   |
| Automated phone line | 24200 | About 2,400 calls a month would fall on three Member Services staff. Keep. |   |   |   |   |   |   |   |   |
| Medicare coordination | 15400 | A federal duty, and the report writer cannot load the answer file. Keep. |   |   |   |   |   |   |   |   |
| Reciprocity | 15400 | 250 to 400 travelers a month would lose hours toward coverage. Keep. |   |   |   |   |   |   |   |   |
| Death-match load (Sentinel) | 15400 | Two rounds a year; 14 names last time. The roster can come from the report writer; typing the answers takes one to two hours a round. LEAVE OUT. |   |   |   |   |   |   |   |   |
| With all five in, the total is \$425,200, which is \$10,200 over the limit. One has to go. The death match is the only one with a safe substitute. |   |   |   |   |   |   |   |   |   |   |
| 5. When the money goes out (assumes extras are billed when Build ends, or when used) |   |   |   |   |   |   |   |   |   |   |
| When | Amount | What |   |   |   |   |   |   |   |   |
| May 2026, kickoff | 62000 | 25% of base fee |   |   |   |   |   |   |   |   |
| July 2026 | 5400 | SQL Server security updates |   |   |   |   |   |   |   |   |
| September 2026, end of Build | 138000 | 25% of base fee, four connections, old history |   |   |   |   |   |   |   |   |
| October 2026, end of testing | 62000 | 25% of base fee |   |   |   |   |   |   |   |   |
| January 2027 | 5400 | Windows Server security updates |   |   |   |   |   |   |   |   |
| January to June 2027 | 19500 | Hosting, \$3,250 a month |   |   |   |   |   |   |   |   |

… (19 more rows in the original file)

**Sheet: Staff time**

| What happens to staff time: Keelson's estimate rechecked, and the hours the project takes |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Sources: Keelson draft v3, Schedule F; staff time study 2025; interview notes, March 2026. |   |   |   |   |   |   |
| 1. Keelson's "two positions", rechecked |   |   |   |   |   |   |
| Work today | 2025 hours | Keelson: share removed | Keelson: hours saved | Our count: share removed | Our count: hours saved | Why ours is different |
| Keying employer remittance reports | 2412 | 1 | 2412 | 0.398 | 960 | Only the 48 employers that email a spreadsheet can upload. Paper and fax (120 employers) may go on until May 31, 2028 and still have to be keyed. Most we can save is the emailed share, if every one of the 48 uses Keelson's template. |
| Preparing and sending carrier files | 416 | 0.9 | 374.4 | 0.9 | 374.4 | Kept at Keelson's figure, as a ceiling. The sending is already automatic, so these hours are mostly checking and fixing; the saving is unproven. |
| Eligibility calls and walk-ins | 936 | 0.6 | 561.6 | 0 | 0 | The simple "am I covered?" calls already go to the phone line. What reaches staff is disputes, short hours, divorces and travelers, which a website will not shorten. A member website is not in Keelson's function list either. |
| Late notices and letter merge | 364 | 0.75 | 273 | 0.75 | 273 | Kept at Keelson's figure, as a ceiling. |
| Pension check and direct deposit reconciliation | 228 | 0.5 | 114 | 0.5 | 114 | Kept at Keelson's figure, as a ceiling. |
| Total saved | 4356 |   | 3735 |   | 1721.4 |   |
| Less: Platform Administrator, 8 hours a week, 52 weeks |   |   | 0 |   | -416 | New work Keelson asks for (draft v3, 7.2) but leaves out of its estimate. |
| Net hours a year |   |   | 3735 |   | 1305.4 |   |
| Positions, at 1,800 hours |   |   | 2.075 |   | 0.7252 | Spread over eight people, so it frees time but does not free a position. |
| Counting only the uploads, less the administrator |   |   |   |   | 544 | The part of the saving we can trace to evidence. |
| Paper and fax keying that stays until at least May 31, 2028 |   |   |   |   | 1452 | A later saving, once all employers must report electronically. |
| IT upkeep of TrustLine that ends, not counted above |   |   |   |   | 630 | Ends after June 30, 2027. Not counted as a saving: some of it turns into watching the new connections, and nobody has measured how much. |
| 2. Hours the project takes from each lead (from the Timeline tab) |   |   |   |   |   |   |
| Lead | May 2026 to April 2027 | Heaviest month | Smallest margin in a working month |   |   |   |
| G. Maldonado, Eligibility and Claims | 250 | 52 | 2 |   |   |   |
| T. Simpson, Contributions | 216 | 40 | 2 |   |   |   |
| L. Fields, Pension | 184 | 36 | 2 |   |   |   |
| E. Wallace, Finance | 112 | 20 | 1 |   |   |   |
| J. Peters, IT | 250 | 30 | 4 |   |   |   |
| All leads | 1012 |   |   |   |   |   |
| Includes our own allowance of 8 hours each in January 2027 to recheck fixes. Without it the Keelson figures add up to 972 hours. |   |   |   |   |   |   |
| 3. Hours from everybody else (our estimates) |   |   |   |   |   |   |
| Who | Hours |   |   |   |   | How estimated |
| Systems Engineer, May 2026 to June 2027 | 560 |   |   |   |   | 14 months at 40 hours. Assumption: connection specifications and tests, security updates, retirement. Fits inside 1,280 project hours a year. |
| Training for the other TrustLine users, March 2027 | 142.5 |   |   |   |   | 19 people who are not leads use TrustLine (sign-in trace); one 7.5-hour day each. Keelson's price includes four training days. Training is paid working time (staff agreement 19.5). |
| If paper and fax reports must be keyed twice, February and March 2027 | 242 |   |   |   |   | The draft does not say how the same month's work gets into both systems. The people who key have no spare hours in the time study. |
| If claims and enrollment changes must also be entered twice | 985.833 |   |   |   |   | As above. This is why Keelson must agree, before signing, to load the same month from TrustLine by file. |

**Sheet: By position**

| Effect on each covered position, and the staff agreement test (Article 19) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Article 19 applies when new software ends a covered position, or removes or changes more than one quarter of its yearly hours. |   |   |   |   |   |   |   |   |   |
| Covered position | Department | 2025 hours | Hours removed | Share removed | Hours changed | Removed or changed | Over one quarter? | Name in the notice? | What removes or changes it |
| Contributions Data Specialist | Contributions | 1800 | 620 | 0.3444 | 264 | 0.4911 | Yes | Yes | Emailed reports are uploaded, not keyed. Reciprocity moves from the workbook to a built connection, so the work changes. Paper and fax keying (690 hours) stays. |
| Contributions Clerk A | Contributions | 1800 | 210 | 0.1167 | 0 | 0.1167 | No | As new screens | Emailed reports only. |
| Contributions Clerk B | Contributions | 1800 | 130 | 0.0722 | 0 | 0.0722 | No | As new screens | Emailed reports only. |
| Collections Specialist | Contributions | 1800 | 273 | 0.1517 | 0 | 0.1517 | No | As new screens | Late notices come out of Keelson. |
| Eligibility Specialist A | Eligibility and Claims | 1800 | 223.2 | 0.124 | 0 | 0.124 | No | As new screens | Carrier files. |
| Eligibility Specialist B | Eligibility and Claims | 1800 | 151.2 | 0.084 | 0 | 0.084 | No | As new screens | Carrier files. |
| Claims Examiner A | Eligibility and Claims | 1800 | 0 | 0 | 0 | 0 | No | As new screens | New screens, same duties. |
| Claims Examiner B | Eligibility and Claims | 1800 | 0 | 0 | 0 | 0 | No | As new screens | New screens, same duties. |
| Claims Examiner C | Eligibility and Claims | 1800 | 0 | 0 | 0 | 0 | No | As new screens | New screens, same duties. |
| Member Services Representative A | Member Services | 1800 | 0 | 0 | 0 | 0 | No | As new screens | New screens, same duties. |
| Member Services Representative B | Member Services | 1800 | 0 | 0 | 0 | 0 | No | As new screens | New screens, same duties. |
| Member Services Representative C | Member Services | 1800 | 0 | 0 | 0 | 0 | No | As new screens | New screens, same duties. |
| Pension Specialist A | Pension | 1800 | 66 | 0.0367 | 0 | 0.0367 | No | As new screens | Reconciliation. |
| Pension Specialist B | Pension | 1800 | 48 | 0.0267 | 0 | 0.0267 | No | As new screens | Reconciliation. Two death-match rounds a year to type in, one to two hours each. |
| Staff Accountant A | Finance | 1800 | 0 | 0 | 0 | 0 | No | As new screens | New screens, same duties. |
| Staff Accountant B | Finance | 1800 | 0 | 0 | 0 | 0 | No | As new screens | New screens, same duties. |
| Records Clerk | Administration | 1800 | 0 | 0 | 1290 | 0.7167 | On a wide reading | Yes | Same duty in a new program: Keelson's image store takes the place of DocVault. Over a quarter if "change" includes a new program. |
| Office Coordinator | Administration | 1800 | 0 | 0 | 0 | 0 | No | No | Does not use TrustLine. |
| All covered positions |   | 32400 | 1721.4 |   |   |   |   |   |   |
| "Changed" counts a task only where the way of doing it changes. Almost all covered staff will also see new screens for the same duties (claims, enrollment, member calls). |   |   |   |   |   |   |   |   |   |
| Plan counsel should confirm how wide "change" is in 19.1. Naming a position that turns out not to qualify costs nothing; leaving one out could hold up go-live. So the notice should name the Contributions Data Specialist and the Records Clerk, and list the others who use TrustLine. |   |   |   |   |   |   |   |   |   |
| Proposal to put to the Guild: offer the Platform Administrator duties (416 hours a year, with paid retraining) first to the Contributions Data Specialist, whose freed time is 620 hours. J. Peters keeps control of user access and is the backup. |   |   |   |   |   |   |   |   |   |
| No layoffs are planned (R. Hawkins, March 10). Article 19.4 also bars a layoff until retraining or reassignment has been offered. |   |   |   |   |   |   |   |   |   |
| By department, hours a year |   |   |   |   |   |   |   |   |   |
| Department |   |   | Hours removed |   |   |   |   |   |   |
| Contributions |   |   | 1233 |   |   |   |   |   |   |
| Eligibility and Claims |   |   | 374.4 |   |   |   |   |   |   |
| Member Services |   |   | 0 |   |   |   |   |   |   |
| Pension |   |   | 114 |   |   |   |   |   |   |
| Finance |   |   | 0 |   |   |   |   |   |   |
| Administration |   |   | 0 |   |   |   |   |   |   |
| All, before the 416-hour Platform Administrator |   |   | 1721.4 |   |   |   |   |   |   |

**Sheet: Key dates**

| How each deadline was worked out |   |   |   |
|---|---|---|---|
| Blue cells are inputs from the source named; the rest is arithmetic. |   |   |   |
| Date | Value | How worked out | Source |
| Go-live | 2027-04-01 | Recommended | Timeline tab |
| Keelson prices open through | 2026-04-30 | Sign between the April 16 vote and this date | Draft v3, 10.4; Motion 2026-04 (a) |
| Kickoff | 2026-05-01 | First business day of the month after signing (a Friday) | Draft v3, 4.2 |
| Copy of the TrustLine database due to Keelson | 2026-05-15 | Ten business days after kickoff. No copy leaves before the business associate agreement is signed | Draft v3, 6.1; contract register C-055 |
| Last day to swap a Keelson connection free of charge | 2026-05-31 | End of Configure (Patuxent for Colonial Crest; any change of vision carrier) | Draft v3, 5.3 |
| Hosting notice period, days before term ends | 90 |   | Tiber Island agreement, 2.2 |
| Hosting term ends | 2026-12-31 |   | Tiber Island agreement, 2.1 |
| Last day to give hosting notice | 2026-10-02 | Term end less 90 days. Our target is September 1 | Tiber Island agreement, 2.2 and 2.3 |
| SQL Server 2016 publisher support ends | 2026-07-14 |   | Microsoft published lifecycle date; version from server details |
| Last day covered by the cyber policy without updates | 2026-08-13 | Policy excludes software out of support more than 30 days in a row | Cyber policy, 7.1 |
| Cyber policy renewal application due | 2026-08-15 | We must confirm compliance in it | Contract register C-049; cyber policy, 7.4 |
| Windows Server 2016 publisher support ends | 2027-01-12 |   | Microsoft published lifecycle date; version from server details |
| Last day covered by the cyber policy without updates | 2027-02-11 | As above | Cyber policy, 7.1 |
| Last day for Guild notice, counting to go-live | 2026-12-02 | At least 120 days before live use | Staff agreement, 19.2 |
| Last day for Guild notice, counting to side-by-side running | 2026-10-04 | If "live use" were read to include side by side. Our target, May 1, 2026, meets both | Staff agreement, 19.2 |
| TrustLine look-up ends; retire | 2027-06-30 | 90 days after go-live | Motion 2026-04 (d) |
| SQL Server update block runs out | 2027-07-13 | After TrustLine retires, so one block is enough | Exhibit A: 12 months or part |
| Month-to-month hosting can run until | 2027-09-30 | Up to nine months; three more than we need | Tiber Island agreement, 2.3 |
| Storage wiped and certified by | 2027-07-30 | Within thirty days of the end of service | Tiber Island agreement, 6 |
| Insurer notice if the Colonial Crest files are an incident | 2026-04-15 | 30 days from the day the Privacy Officer or Administrator becomes aware; shown as if March 16, 2026 | Cyber policy, endorsement 9 |
| First eligibility determination on Keelson | 2027-05-20 |   | Job list; time study calendar |
| First pension payment made by Keelson | 2027-05-01 | TrustLine sends the April 1 payment to the bank on March 25 | Job list (PEN\_ACH\_OUT) |
| Employers may report on paper until | 2028-05-31 |   | Minutes, item 2 |

**Sheet: Issues**

| Issues, owners and due dates |   |   |   |   |   |
|---|---|---|---|---|---|
| In order of due date. |   |   |   |   |   |
| No. | Issue | What has to happen | Owner | By | Source or note |
| 1 | Old dental carrier still gets our weekly file | TrustLine has gone on sending about 6,800 people's enrollment records to Colonial Crest after its contract and privacy agreement ended on Dec 31, 2025. Turn off the job before its next run, Tuesday, March 17 at 4:15 a.m. Turn off the legal-plan roster job as well and delete its old files. | J. Peters | 2026-03-16 | Job list, transfer log, contract register C-023 and C-041 |
| 2 | Guild and the person most affected hear first | Speak to the Guild and to the Contributions Data Specialist before the packet goes out. | R. Hawkins | 2026-03-26 | Interview notes, March 10 |
| 3 | Is that a reportable privacy incident? | Privacy Officer and plan counsel decide. The cyber policy wants notice within 30 days of our becoming aware. Colonial Crest's return-or-destroy letter must cover the 2026 files too. | E. Wallace, with plan counsel | 2026-04-03 | Cyber policy endorsement 9. Outside limit April 15 if aware March 16 |
| 4 | Keelson's draft is wrong or silent in several places | Version 4 to: swap Patuxent for Colonial Crest; add four connections at \$58,000; show April 1, 2027, the pause, the January reserve for testing and two months side by side; include old history and year-to-date loads; give prices after year one. | L. Marshall | 2026-04-10 | Draft v3, all sections |
| 5 | Questions Keelson must answer in writing | (a) Is a member website included? (b) Will existing scans be moved, and at what price? (c) How does the same month's work get into both systems without being typed twice? | L. Marshall | 2026-04-10 | Draft v3, Schedules A and F, 6.2, 4.1 |
| 6 | Older claims and payments will not be on Keelson | The price brings over seven plan years of claims and payments, and all hours and service credit. Confirm that older claims (back to 2009) and pension payments (back to 1996) can stay in the TrustLine export. | L. Fields, G. Maldonado | 2026-04-10 | Draft v3, 6.2; server details |
| 7 | Will the union hall take a daily file? | If it needs a live link instead, the cost goes over the limit by \$10,200. Get the hall's answer in writing before we sign. | T. Simpson, with Systems Engineer | 2026-04-10 | Interview notes, March 5; sign-in trace; Costs tab |
| 8 | No privacy agreement with Keelson | Business associate agreement and security paperwork reviewed and signed. No data leaves until then. | E. Wallace | 2026-04-24 | Contract register C-055; interview notes, March 9 |
| 9 | Leads have almost nothing to spare | Two hours or less for Contributions (May 2026, March 2027), Eligibility (March 2027), Pension (April 2027) and Finance (February and March 2027). No leave or new work for leads in those months. | L. Marshall | 2026-04-24 | Timeline tab |
| 10 | Written notice to the Guild | Formal notice under Article 19. Meeting within 15 days. Last possible date is Dec 2, 2026. | R. Hawkins | 2026-05-01 | Staff agreement 19.2, 19.3 |
| 11 | Contracts that end during the project | Vision carrier: decide by May 29, because a swap is free only until Configure ends. Also LedgerPoint (Dec 31, 2026), Linden Print (Feb 28, 2027), VoxLine (June 30, 2027). | G. Maldonado, E. Wallace, L. Marshall, J. Peters | 2026-05-29 | Contract register C-024, C-056, C-046, C-027. The last three: by Sep 30, 2026 |
| 12 | TrustLine goes out of security support | Order SQL Server updates to be in place by July 14, 2026. Order the Windows ones by December 1 for January 12, 2027. Tiber Island to confirm in writing that it can supply both. Without them the cyber policy stops covering TrustLine 30 days later. | J. Peters | 2026-06-15 | Server details; cyber policy endorsement 7; Exhibit A |
| 13 | No starting figure for how fast hours post | Measure days from receipt to posting, so that "sooner" can be shown. | T. Simpson | 2026-07-31 | Minutes, item 6: goals |
| 14 | Cyber policy renewal | Confirm in the application that updates are in place. Ask that the same terms carry on. | E. Wallace | 2026-08-14 | Contract register C-049 (due Aug 15, a Saturday) |
| 15 | Hosting renews itself for a full year | Give written notice and choose month to month in the same letter. Last day October 2, 2026. Missing it costs \$11,700 more and puts us \$6,500 over. | J. Peters; R. Hawkins signs | 2026-09-01 | Tiber Island agreement 2.2 to 2.4; Costs tab |
| 16 | Data agreement with the union hall | The hall is a separate organization and gets members' benefit standing. Counsel to say what agreement is needed. | E. Wallace, with plan counsel | 2026-09-30 | None in the contract register |
| 17 | Who will be Platform Administrator | Eight hours a week from go-live. Name the person and a backup once the Guild has met. | L. Marshall | 2026-09-30 | Draft v3, 7.2 |
| 18 | DocVault ends the day before go-live | Extend to June 30, 2027, or have the scans moved by March 31. The price of either is not known; as we read the motion it falls outside the limit, unless Keelson charges for it. | L. Marshall | 2026-09-30 | Contract register C-040 |
| 19 | 48 employers need Keelson's template | No saving unless they use it. Send it out August to December, clear of May and June; practice in January. | T. Simpson | 2027-01-29 | Time study; draft v3, Schedule A |
| 20 | Go or no-go | Every lead signs the side-by-side results. If any will not sign, April 1 does not go ahead. | R. Hawkins, on the leads' sign-off | 2027-03-30 | Motion 2026-04 (c) |
| 21 | Death match by hand | Report-writer roster out; answers typed in by the pension specialists, who check each name anyway. | L. Fields | 2027-05-12 | Interview notes, March 4; job list |
| 22 | Retire TrustLine | Export kept for the record, storage wiped, certificate in hand. | J. Peters | 2027-06-30 | Motion 2026-04 (d); Tiber Island agreement 6; draft v3, 6.2 |

… (2 more sheets in the original file: Employer reports, Time study)

## TrustLine\_Scope\_and\_Impact\_Statement.docx

[Open the file](output/TrustLine_Scope_and_Impact_Statement.docx) · Word document, 128 KB

**Scope and impact statement** for the Joint Board of Trustees, meeting of April 16, 2026. Presented by Rebecca Hawkins, Fund Administrator.

#### 1. What we recommend

**Move everything from TrustLine to Keelson Trust Manager in one step on April 1, 2027, for a one-time cost of \$409,800.** That is \$5,200 under your \$415,000 limit.

- **Why April 1.** It is the first date that gives you two months of side-by-side running with a quarterly coverage run inside (the night the system decides who is covered for the next three months). It is also the first our department leads can staff without overtime.

- **What we leave out.** One automatic link, the twice-a-year death match for pensioners. With it, the cost would be \$10,200 over the limit. Staff can type in the results in an hour or two.

- **What it means for staff.** No layoffs are planned. Keelson’s estimate of two positions saved does not hold up. We expect about seven-tenths of one position at most, spread over eight people.

##### What we ask you to approve

1.  One release of all functions, live on April 1, 2027.

2.  One-time spending of \$409,800, including a \$34,500 contingency.

3.  Permission for Ms. Hawkins to sign with Keelson by April 30, 2026, when its prices expire, **but only after** section 7, items 4 to 7, are settled: a corrected agreement, Keelson’s written answers, the union hall’s go-ahead and a signed privacy agreement. If Keelson cannot do that by April 30, we do not sign. We ask it to hold its prices in writing. Work that starts as late as July 1 can still reach April 1.

#### 2. What we are trying to achieve, and how we will know

| **What you asked for in February**              | **How we will know we got there**                                                                                                                                                                                                                                                         |
|-------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| No pensioner paid late or wrongly               | In February and March 2027 both systems figure the pension payroll (1,063 people today). Every payment matches, or the difference is explained, before go-live. TrustLine still makes the April 1 payment. Keelson makes its first on May 1, and every payment arrives on the 1st.        |
| No member turned away because of a system error | The February 20, 2027 coverage run gives the same answer on both systems for every member, or the difference is explained. After go-live, the pharmacy file leaves before 6 a.m. every weekday, the union hall has its list before 6 a.m. every day, and no refusal is traced to Keelson. |
| Hours posted and visible to members sooner      | Reports from the 48 employers who email us are posted within one working day. We will measure today’s time by July 31, 2026, so you can see the difference. **We cannot yet promise that members will see hours online:** a member website is not in Keelson’s list of functions.         |
| An end to running on a program nobody supports  | TrustLine is shut down on June 30, 2027. Until then it never goes a day without security updates.                                                                                                                                                                                         |
| An honest account of cost and staff time        | Spending and leads’ hours are reported against this statement at every Board meeting. We measure the staff time actually saved a year after go-live.                                                                                                                                      |

#### 3. What is in, what is out, and what depends on TrustLine

**In:** employer reports and contributions, coverage, health claims, pensions, checks and bank files, notices, scanned documents, tax forms and reports. All hours back to 1974 move too, because Pension needs every hour a person worked to figure a benefit.

**Out:** automatic death match; a member website; any change to plan rules or to the right of employers to report on paper until May 31, 2028; the union hall’s own dispatch system; our accounting system. Claims and pension payments older than seven plan years stay in a saved copy of TrustLine.

We checked every scheduled job, sign-in and file transfer on the TrustLine server. **Keelson’s draft misses five links we use and lists a dental carrier we left.** It was based on visits last October.

| **Who depends on TrustLine**                                       | **What passes, and how often**                                         | **What happens to it**                                                     |
|--------------------------------------------------------------------|------------------------------------------------------------------------|----------------------------------------------------------------------------|
| Blue Heron (medical), Tidewater Rx (pharmacy), Chesapeake (vision) | Who is covered: weekly, every weekday, monthly                         | In Keelson’s price                                                         |
| 168 employers                                                      | Hours worked, every month: 48 by email, 120 on paper or fax            | In Keelson’s price. Email becomes an upload; paper and fax are still keyed |
| Rock Creek Trust Bank                                              | Employer deposits, checks issued, pension direct deposit               | In Keelson’s price                                                         |
| LedgerPoint (accounting)                                           | Monthly journal                                                        | In Keelson’s price                                                         |
| Patuxent Dental                                                    | Who is covered, weekly                                                 | **Missing.** Free swap for Colonial Crest, the old carrier                 |
| Union hall dispatch                                                | List of members in benefit standing, every morning at 5:10             | **Missing.** Add, \$8,000                                                  |
| Automated phone line (VoxLine)                                     | “Am I covered today?”, about 2,400 calls a month                       | **Missing.** Add, \$22,000                                                 |
| Medicare                                                           | Coordination file out and answers back, every quarter; required by law | **Missing.** Add, \$14,000                                                 |
| Eleven sister funds                                                | Travelers’ hours both ways, 250 to 400 members a month                 | **Missing.** Add, \$14,000                                                 |
| Sentinel (death match)                                             | Twice a year; 14 names last time                                       | **Missing.** Leave out; type in by hand                                    |
| DocVault (scanned documents)                                       | Member index, hourly                                                   | Replaced by Keelson. Moving the old scans is not in the draft              |
| IRS forms 1099-R and 1095-B                                        | Once a year                                                            | In the price, plus \$15,000 to load January to March 2027                  |
| Actuary, auditors, staff reports and spreadsheets                  | Yearly, monthly or as needed                                           | Keelson’s report writer                                                    |
| Linden Print & Mail, late notices, loss-of-coverage letters        | Monthly, quarterly or as needed                                        | In Keelson’s price; print files still sent by hand                         |
| Tiber Island (hosting, backups)                                    | All day, every day                                                     | Kept secure, then closed June 30, 2027                                     |
| Colonial Crest (old dental), Bright Harbor (old legal plan)        | Files still being produced after the contracts ended                   | **Stop now** (section 7, item 1)                                           |

The workbook lists all 33 links, with the evidence for each.

#### 4. The date: April 1, 2027

(picture: Timeline, May 2026 to June 2027: set up in May, Keelson builds June to September, leads test in October, pause November to January, side by side in February and March, live April 1, 2027, TrustLine look-up only to June 30.)

The four added links lengthen Keelson’s building time from two months to four. The leads test in October. We pause from November to January, when open enrollment, year-end rulings and tax forms fill the office, apart from a short recheck in January. Both systems then run side by side in February and March, with the February 20 coverage run inside. Each lead must sign the results before we go live.

The deciding fact is the leads’ time. This is what they have left each month after their regular work, against what side-by-side running takes:

| **Lead**                                 | **Hours needed a month** | **Nov 2026** | **Dec 2026** | **Feb 2027** | **Mar 2027** |
|------------------------------------------|--------------------------|--------------|--------------|--------------|--------------|
| George Maldonado, Eligibility and Claims | 52                       | **12**       | **16**       | 56           | 54           |
| Terrence Simpson, Contributions          | 40                       | **38**       | 40           | 44           | 42           |
| Laura Fields, Pension                    | 36                       | 36           | 38           | 40           | 42           |
| Elijah Wallace, Finance                  | 20                       | 22           | 20           | 22           | 21           |
| Jin Peters, IT                           | 24                       | 34           | 32           | 34           | 34           |

Bold means not enough. We tested every month from October 2026 to December 2027. **April 1 is the first that works.** It also gives us a cushion: if Keelson builds up to three months late, testing moves to January and April 1 still holds.

##### The other dates you raised

| **Choice**                            | **Answer** | **Why**                                                                                                                                                                                                                                                                                                                                                           | **One-time cost**                     |
|---------------------------------------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| October 1, 2026, one step             | **No**     | It fits only if we drop the union hall list, phone line, Medicare file and sister-fund hours. It allows one month side by side, not two, with no quarterly coverage run in it. With the four links added, Keelson’s own rules move it to December 1, and to January 1 with your second month.                                                                     | Not a like-for-like price             |
| January 1, 2027, one step             | **No**     | A clean start to the tax year, and about \$26,000 cheaper. But side-by-side running falls in November and December, during open enrollment. It needs 52 hours a month from George Maldonado. He has 12 in November and 16 in December, and his rulings cannot be passed on. Loading January to March gives 2027 the same clean tax year.                          | \$383,550                             |
| Two steps, Pension first on January 1 | **No**     | Pension alone could be ready, but this does not lower the risk. Pension depends on the hours Contributions posts, so splitting them means building a new link between two systems. IT cannot staff both steps at once, so the rest waits until October 1, 2027, and TrustLine stays six months longer. Even a rushed version ending April 1 would cost \$456,550. | \$473,650, over the limit by \$58,650 |
| Two steps, Pension last               | **No**     | The rest could go live April 1, but Pension would follow on December 1, 2027. TrustLine would need rework to take in hours from Keelson, and nobody sells or supports it.                                                                                                                                                                                         | \$493,800, over by \$78,800           |

**If April 1 is missed,** the next date that works is September 1, 2027. It would cost at least \$34,000 more. That would use most of the contingency, and Tiber Island and Keelson would both have to agree to extra time.

#### 5. What it will cost

| **One-time cost**                                                       | **Amount**    |
|-------------------------------------------------------------------------|---------------|
| Keelson base fee                                                        | \$248,000     |
| Four added links: union hall, phone line, Medicare, sister funds        | \$58,000      |
| Second month side by side (your condition)                              | \$6,000       |
| All hours and service credit from before the last seven plan years      | \$18,000      |
| January to March 2027 loaded, so Keelson can produce the 2027 tax forms | \$15,000      |
| Contingency, 10% of Keelson’s fees                                      | \$34,500      |
| Security updates for TrustLine until it is shut down                    | \$10,800      |
| TrustLine hosting, January to June 2027                                 | \$19,500      |
| **Total**                                                               | **\$409,800** |
| Your limit                                                              | \$415,000     |
| Left over                                                               | \$5,200       |

**Why the death match is the one to leave out.** Without the others, members could not be dispatched, calls would swamp three people, we would break federal law, or travelers would lose hours. The death match has a safe substitute: Pension runs the list from a report, and the two specialists, who already check each name by phone or letter, type in the results.

**Keeping TrustLine secure.** We chose extended security updates at \$10,800 over upgrading the server at \$15,000. Nobody has tested TrustLine on newer software here.

**What could break the limit.** We have not yet asked the union hall if it can work from a daily file. A live link would put us \$10,200 over. Hosting also renews itself for a full year unless we give notice by October 2, 2026. Missing that puts us \$6,500 over. The draft also gives no price for moving our old scanned documents, or for loading the same month’s work into both systems. If Keelson charges for either, the contingency and the \$5,200 are all we have.

**Outside the limit.** Keelson’s subscription is \$118,000 for the first year (\$88,500 of it in 2027). TrustLine hosting of \$31,200 a year stops, so running costs rise by about \$86,800 a year. The draft gives no price after year one. About \$267,400 of the one-time cost falls in 2026 and is not in this year’s budget.

#### 6. What it means for our people

##### Are the two positions real?

No. Keelson counted 3,735 hours a year. We count about 1,305 at most, or 0.7 of a position, spread over eight people.

| **Hours a year**                            | **Keelson** | **Our count** | **Why**                                                                                                 |
|---------------------------------------------|-------------|---------------|---------------------------------------------------------------------------------------------------------|
| Keying employer reports                     | 2,412       | 960           | Only the 48 employers who email can upload. The other 120 use paper or fax, and may until May 31, 2028. |
| Eligibility calls and walk-ins              | 562         | 0             | The phone line already takes the simple calls. The hard ones stay.                                      |
| Carrier files, late notices, pension checks | 761         | 761           | Keelson’s figures, not proven. Treat as the most we could save.                                         |
| Running Keelson (Platform Administrator)    | left out    | –416          | Keelson asks us for 8 hours a week, every week.                                                         |
| **Net**                                     | **3,735**   | **1,305**     |                                                                                                         |

##### Department by department

The five leads will give about 1,010 hours between May 2026 and April 2027. All of it fits in the time they have, but some months leave only an hour or two to spare.

| **Department**         | **During the project**                                                                             | **After April 1, 2027**                                                                                                                                                                                                                                                       |
|------------------------|----------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Contributions          | Terrence Simpson: about 216 hours. Helps 48 employers move to Keelson’s upload form.               | Emailed reports are no longer retyped; paper and fax are. The Contributions Data Specialist loses about 620 hours of keying, a third of the job, and the sister-fund work (264 hours) changes. Two clerks lose 340 hours of keying between them. Late notices take less time. |
| Eligibility and Claims | George Maldonado: about 250 hours, 52 in each side-by-side month. Nothing in November or December. | Same duties on new screens. Up to 374 fewer hours on carrier files. First open enrollment on Keelson is November 2027.                                                                                                                                                        |
| Member Services        | One day of training each.                                                                          | New screens. No fewer calls. The phone line carries on.                                                                                                                                                                                                                       |
| Pension                | Laura Fields: about 184 hours.                                                                     | Same duties, with the full work history on screen. Up to 114 fewer hours on reconciliation; two to four hours a year added for the death match.                                                                                                                               |
| Finance                | Elijah Wallace: about 112 hours, with one hour to spare in March 2027.                             | Same journal and bank files. Spreadsheets become reports.                                                                                                                                                                                                                     |
| IT                     | Jin Peters: about 250 hours. Systems Engineer: about 560 (our estimate).                           | TrustLine upkeep ends. Watching the new links and backing up the Platform Administrator begin.                                                                                                                                                                                |
| Administration         | Contract, Guild and Board reporting. One day of training for the Records Clerk.                    | The Records Clerk scans into Keelson instead of DocVault.                                                                                                                                                                                                                     |

**The staff agreement.** New software that removes or changes more than a quarter of a covered job calls for 120 days’ written notice to the Guild. The Contributions Data Specialist’s job is over that line, at about half. The Records Clerk’s may be, so we will name both. The last day for notice is December 2, 2026. We will give it by May 1, 2026, and meet with the Guild within 15 days. Nobody with two years’ service can be laid off over new software until retraining or other work has been offered.

**Our proposal,** to be discussed with the Guild before anything is settled: offer the Platform Administrator work, with paid training, to the Contributions Data Specialist first. It is 416 hours a year, against the 620 that go away.

#### 7. Issues, owners and dates

We will report at the meeting on every item due before April 16.

|     | **Issue and what has to happen**                                                                                                                                                                                                                        | **Owner**                         | **By**                  |
|-----|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|-------------------------|
| 1   | **The old dental carrier still gets our weekly file.** TrustLine has kept sending Colonial Crest records on about 6,800 people since its contract and privacy agreement ended December 31. Turn it off, and the old legal-plan file too.                | Jin Peters                        | Mar 16, 2026            |
| 2   | **Guild.** Talk with the Guild and the staff member most affected before this statement goes out. Written notice follows your vote.                                                                                                                     | Rebecca Hawkins                   | Mar 26 and May 1, 2026  |
| 3   | **Is the dental file a reportable privacy incident?** Decide with plan counsel. The cyber insurer wants notice within 30 days of our learning of an incident.                                                                                           | Elijah Wallace                    | Apr 3, 2026             |
| 4   | **Keelson’s draft must be corrected:** right dental carrier, four added links, April 1 schedule, second side-by-side month, old hours, tax form loads, and prices after year one.                                                                       | Leilani Marshall                  | Apr 10, 2026            |
| 5   | **Three questions Keelson must answer in writing.** Is a member website included? Will our old scans be moved, and at what price? How will February’s and March’s work get into both systems without typing it twice? Our clerks have no time for that. | Leilani Marshall                  | Apr 10, 2026            |
| 6   | **Union hall.** Nobody has talked to the hall yet. Confirm that a daily file will do, and what privacy agreement is needed (Elijah Wallace, by September 30).                                                                                           | Terrence Simpson                  | Apr 10, 2026            |
| 7   | **Privacy agreement with Keelson.** None exists. No records leave us until it is signed.                                                                                                                                                                | Elijah Wallace                    | Apr 24, 2026            |
| 8   | **Contracts that end mid-project.** Settle the vision carrier first, while a swap is free. Then accounting, printing, phone line and DocVault.                                                                                                          | Leilani Marshall with the leads   | May 29 and Sep 30, 2026 |
| 9   | **TrustLine’s security updates run out** on July 14, 2026 (database) and January 12, 2027 (Windows). Thirty days later our cyber policy stops covering it. Buy extended updates for both.                                                               | Jin Peters                        | Jun 15 and Dec 1, 2026  |
| 10  | **Cyber policy renewal.** Confirm on the application that updates are in place.                                                                                                                                                                         | Elijah Wallace                    | Aug 14, 2026            |
| 11  | **Hosting notice.** Choose month to month. The last day is October 2.                                                                                                                                                                                   | Jin Peters; Rebecca Hawkins signs | Sep 1, 2026             |
| 12  | **Platform Administrator.** Name the person and a backup after meeting the Guild.                                                                                                                                                                       | Leilani Marshall                  | Sep 30, 2026            |
| 13  | **Leads’ time.** No leave or new work for leads in May, October, February, March or April.                                                                                                                                                              | Leilani Marshall                  | Apr 24, 2026            |
| 14  | **Go or no-go.** If any lead will not sign the side-by-side results, we do not go live.                                                                                                                                                                 | Rebecca Hawkins                   | Mar 30, 2027            |

#### 8. What we assumed

- Regular work in 2026 and 2027 follows last year’s pattern, month by month, and Keelson’s estimate of the leads’ hours is right.

- The agreement is signed between April 17 and 30, so work starts May 1.

- The dates when security updates end are Microsoft’s published ones. Tiber Island, our hosting company, still has to confirm that it can supply the extended updates.

- The union hall can work from a daily file. It already looks at the list only once a day.

- If the Funds move in two steps, your side-by-side rule applies to each step.

- The four days of training in Keelson’s price are enough. Extra days cost \$1,900 each and would come from the contingency.
