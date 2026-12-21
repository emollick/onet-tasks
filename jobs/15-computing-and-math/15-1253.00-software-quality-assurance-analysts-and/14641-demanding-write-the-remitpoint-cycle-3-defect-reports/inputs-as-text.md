# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cycle3\_screenshots.pdf

[Open the file](inputs/Cycle3_screenshots.pdf) · PDF, 308 KB

7 drawn or scanned pages (308 KB). Text on it: O-01.png / O-05.png / O-06.png / O-12.png / O-16.png / O-22.png / O-37.png

## Cycle3\_session\_log.xlsx

[Open the file](inputs/Cycle3_session_log.xlsx) · Excel workbook, 12 KB

**Sheet: Observations**

| RemitPoint 6.4.0 - Test Cycle 3 - session log |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 13 to 17 July 2026. Times are Detroit time. Testers type their own rows. |   |   |   |   |   |   |   |   |   |   |   |   |
| Obs | Date | Time | Tester | Login used | Area | Build | Remittance | What I did | What I saw | What I expected | Result | Screenshot |
| O-01 | 2026-07-13 | 09:12 | Bobby Grant | qa\_emp\_0114 | Upload | rc3 | R26-070119 | Uploaded june\_0114.csv, 23 lines, Inside Electrical, June hours. | Status HELD. Message says totals do not agree. | Posted. File is clean, I added it up. | Fail | O-01.png |
| O-02 | 2026-07-13 | 09:40 | Bobby Grant | qa\_emp\_0114 | Upload | 6.4.0-rc3 | R26-070121 | Withdrew the one above, logged out and in, sent the same file again. | Posted, 107,091.33. Cannot get it to fail again. Glitch? | Posted | Pass |   |
| O-03 | 2026-07-13 | 10:05 | Ama Walker | qa\_emp\_0234 | Assessments | 6.4.0-rc3 | R26-070123 | Retest of RP-1187. April hours, late, \$1,200.00 credit memo. | LD 4,133.64. That is 10% of 41,336.40, the credit is ignored. | 4,013.64 | Fail |   |
| O-04 | 2026-07-13 | 10:30 | Juan Soto | qa\_emp\_0182 | Assessments | 6.4.0-rc3 | R26-070125 | Retest of RP-1187. April hours, late, \$850.00 credit memo. | LD 5,742.38. Correct, net of credit. | Net of credit | Pass |   |
| O-05 | 2026-07-13 | 11:15 | Anna Padilla | qa\_emp\_0331 | Upload | 6.4.0-rc3 |   | June file saved from Excel as "CSV UTF-8 (Comma delimited)". | Rejected: unrecognized column. The column name has three odd characters in front of it. | Accepted. The header is copied from the template. | Fail | O-05.png |
| O-06 | 2026-07-13 | 13:20 | Juan Soto | qa\_emp\_0166 | Upload | rc3 |   | Negative test, letter O in an hours field (16O) on row 15 of the sheet. | Error says row 14. Also the help box on that page says "Liquidated Damges". | Right row number | Fail | O-06.png |
| O-07 | 2026-07-13 | 14:10 | Ama Walker | qa\_fund\_01 | Exports | 6.4.0-rc3 |   | Exported May remittances and opened the file in Excel. | Employer numbers have lost their zeros, 00114 is 114. Same file in Notepad has 00114. | 00114 | Fail |   |
| O-08 | 2026-07-13 | 15:05 | Bobby Grant | qa\_emp\_0360 | Login | 6.4.0-rc3 |   | Left the rates page open while I took a call. | Logged out after 15 minutes. | 30 minutes, that is what my fund staff login gives me. | Fail |   |
| O-09 | 2026-07-13 | 20:47 | Juan Soto | qa\_emp\_0182 | Receipts | 6.4.0-rc3 | R26-070130 | Submitted June hours from home. | Receipt PDF is dated July 14. I think we have this one already. | July 13 | Fail |   |
| O-10 | 2026-07-14 | 09:05 | Anna Padilla | qa\_fund\_03 | Reports | 6.4.0-rc3 | R26-070130 | Daily Receipts report for July 13, to tick off what we sent on Monday. | Juan's R26-070130 is missing. It is on the July 14 report. | On the July 13 report | Fail |   |
| O-11 | 2026-07-14 | 09:55 | Anna Padilla | qa\_emp\_0331 | Upload | rc3 |   | Volume file VOL-2, 1,380 lines, June hours. Spinner for a minute, then "504 Gateway Time-out". Sent it again, same result. | Nothing on screen to say whether it went in. | Uploaded, or a clear failure | Fail |   |
| O-12 | 2026-07-14 | 10:20 | Anna Padilla | qa\_emp\_0331 | Upload | 6.4.0-rc3 | R26-070134, R26-070137, R26-070139, R26-070141 | Looked at the remittance list for June. | Four remittances for VOL-2, two Posted and two Held. Looks as if the duplicate check is catching the second copy each time. | One, or none | Question | O-12.png |
| O-13 | 2026-07-14 | 11:05 | Bobby Grant | qa\_emp\_0360 | Upload | 6.4.0-rc3 | R26-070144, R26-070145 | Volume file VOL-1, 1,212 lines. I double-clicked Submit out of habit. | Two remittances, same total. RP-0877 is back. | One | Fail |   |
| O-14 | 2026-07-14 | 11:30 | Bobby Grant | qa\_emp\_0360 | Upload | 6.4.0-rc3 | R26-070148 | Tried to repeat it with an 18-line file, double-clicked on purpose. | One remittance only. So the double-click problem is intermittent. | One | Pass |   |
| O-15 | 2026-07-14 | 13:15 | Ama Walker | qa\_fund\_01 | Roster | 6.4.0-rc3 | R26-070151 | Changed the number in the address bar from my own test remittance to another employer's. | Opened it, and the roster download too. Security hole? | Access denied | Fail |   |
| O-16 | 2026-07-14 | 14:00 | Ama Walker | qa\_emp\_0234 | Assessments | rc3 | R26-070155 | RP-1187 again, \$640.00 credit memo. | LD 2,811.19, 10% of the gross again. Fails for me, passes for Juan. Please reopen. | 2,747.19 | Fail | O-16.png |
| O-17 | 2026-07-14 | 14:40 | Juan Soto | qa\_emp\_0166 | Upload | 6.4.0-rc3 | R26-070158 | File from the payroll vendor sample, 27 lines. Not opened in Excel. | Preview shows PeÃ±a, MuÃ±oz and LefÃ¨vre. | Peña, Muñoz, Lefèvre | Fail |   |
| O-18 | 2026-07-14 | 14:50 | Juan Soto | qa\_emp\_0166 | Posting | 6.4.0-rc3 | R26-070158 | Same file after Submit. | Held, three members not matched. All three are enrolled, I checked. | Posted | Fail |   |
| O-19 | 2026-07-14 | 16:05 | Anna Padilla | qa\_fund\_03 | Search | 6.4.0-rc3 |   | Searched remittances by received date, January to today. | 14 seconds. | About 2 seconds | Fail |   |
| O-20 | 2026-07-15 | 08:55 | Bobby Grant | qa\_fund\_02 | Replay R3 | 6.4.0-rc3 | 360 remittances | Compared gross in production with line total in 6.4. | 242 of 360 differ. Nearly all are cents or a few dollars, so I read it as one rounding problem. | No differences | Fail |   |
| O-21 | 2026-07-15 | 09:30 | Bobby Grant | qa\_fund\_02 | Replay R3 | rc3 | P26-014860 | Looked at the bigger differences. They are apprentice lines. | P26-014860: production 55,150.56, 6.4 55,170.88. Apprentice pension and annuity come out higher in 6.4. | Same as production | Fail |   |
| O-22 | 2026-07-15 | 10:15 | Anna Padilla | qa\_emp\_0331 | Roster | 6.4.0-rc3 | R26-070150 | Pasted a roster download link that Bobby had sent me. It was for 00439, I was logged in as 00331. | It downloaded. 41 members with full SSNs, not my employer. | Refused | Fail | O-22.png |
| O-23 | 2026-07-15 | 10:20 | Anna Padilla | qa\_emp\_0331 | Roster | 6.4.0-rc3 | R26-070150 | Same login, opened the remittance page for the same number. | "You do not have access to this remittance." | Refused | Pass |   |
| O-24 | 2026-07-15 | 11:10 | Juan Soto | qa\_emp\_0182 | Dashboard | 6.4.0-rc3 | R26-070167 | Retest of RP-1174. Submitted, withdrew, opened Dashboard, refreshed twice. | Still listed under Outstanding. | Not listed | Fail |   |
| O-25 | 2026-07-15 | 13:00 | Ama Walker | qa\_fund\_01 | Roster | 6.4.0-rc3 | R26-070129 | Paged through the roster of a big remittance, 25 to a page. | Last member on page 2 is also first on page 3. Same again from 3 to 4. Did it twice. | No repeats | Fail |   |
| O-26 | 2026-07-15 | 13:45 | Bobby Grant | qa\_fund\_02 | Rates | rc3 | P26-015073 | Checked May hours received in June. | Charged at the old rates although the new rates began June 1. | New rates | Fail |   |
| O-27 | 2026-07-15 | 14:30 | Juan Soto | qa\_emp\_0182 | Assessments | 6.4.0-rc3 | R26-070125 | Checked the first-offense waiver, spec 5.6. First late report for this employer in over a year. | LD was charged. | Waived | Fail |   |
| O-28 | 2026-07-15 | 20:20 | Ama Walker | qa\_emp\_0234 | Assessments | 6.4.0-rc3 | R26-070179 | June hours, sent at 8:14 p.m. on the due date. | LD 5,079.87 and interest 16.70. | Nothing, it is not late until midnight. | Fail |   |
| O-29 | 2026-07-16 | 09:20 | Ama Walker | qa\_fund\_01 | Replay R3 | 6.4.0-rc3 | P26-014465 | Spot check of LD, January hours received February 17. | LD 6,977.04 in 6.4 and 6,976.42 in production. Agrees apart from the known apprentice rate correction. | Same as production | Pass |   |
| O-30 | 2026-07-16 | 10:00 | Juan Soto | qa\_emp\_0182 | Assessments | 6.4.0-rc3 | R26-070182 | RP-1187 once more for Ama, \$412.50 credit memo. | LD 7,288.61, net of credit. Correct. | Net of credit | Pass |   |
| O-31 | 2026-07-16 | 10:40 | Anna Padilla | qa\_emp\_0259 | Posting | rc3 | R26-070184 | June hours, 24 lines, Pipe Trades. | Held, totals do not agree. All members matched. | Posted | Fail |   |
| O-32 | 2026-07-16 | 11:20 | Bobby Grant | qa\_fund\_02 | Replay R3 | 6.4.0-rc3 |   | Went back to the held remittances in the replay. | Only Inside Electrical and Structural Iron, and only files with half hours. Pipe Trades and Sheet Metal are clean, so it is how those two agreements are set up. |   | Question |   |
| O-33 | 2026-07-16 | 14:00 | Anna Padilla | qa\_emp\_0259 | Posting | 6.4.0-rc3 | R26-070189 | May hours, 19 lines. One man on the list, Haddad, left before we loaded enrolment. | Held, one member not matched. | Posted | Fail |   |
| O-34 | 2026-07-16 | 15:10 | Juan Soto | qa\_emp\_0182 | Receipts | 6.4.0-rc3 | R26-070182 | Looked at the receipt e-mail. | Subject is "Receipt for  - April 2026". No agreement name. | Agreement name in the subject | Fail |   |
| O-35 | 2026-07-16 | 16:30 | Ama Walker | qa\_fund\_01 | Replay R3 | 6.4.0-rc3 |   | Filtered for LD in 6.4 but none in production. | 16 remittances. They all came in after 8 p.m., or close to it. | None | Fail |   |
| O-36 | 2026-07-17 | 09:00 | Anna Padilla | qa\_emp\_0331 | Upload | rc3 | R26-070193, R26-070196 | Volume file VOL-4, 1,168 lines, May hours. Single click. | Went through this time, but there are two of it, one Posted and one Held. | One | Fail |   |
| O-37 | 2026-07-17 | 10:15 | Bobby Grant | qa\_emp\_0114 | Roster | 6.4.0-rc3 |   | Searched the roster for O'Brien. | Error page, reference starts 9c36ce6e. Other names are fine. | One member found | Fail | O-37.png |

**Sheet: Logins**

| Login | Role | Employer | Agreement | Used by |
|---|---|---|---|---|
| qa\_emp\_0114 | Employer | 00114 Kowalczyk Power &amp; Light Services | A01 Inside Electrical | Bobby Grant |
| qa\_emp\_0360 | Employer | 00360 Harper Electric Co. | A01 Inside Electrical | Bobby Grant |
| qa\_fund\_02 | Fund staff | all | all | Bobby Grant |
| qa\_emp\_0234 | Employer | 00234 Kowalczyk Sheet Metal | A03 Sheet Metal | Ama Walker |
| qa\_fund\_01 | Fund staff | all | all | Ama Walker |
| qa\_emp\_0182 | Employer | 00182 Midtown Piping Inc. | A02 Pipe Trades | Juan Soto |
| qa\_emp\_0166 | Employer | 00166 Lakeshore Steel Erectors | A04 Structural Iron | Juan Soto |
| qa\_emp\_0331 | Employer | 00331 Livernois Rigging &amp; Steel | A04 Structural Iron | Anna Padilla |
| qa\_emp\_0259 | Employer | 00259 Romulus Mechanical | A02 Pipe Trades | Anna Padilla |
| qa\_fund\_03 | Fund staff | all | all | Anna Padilla |

## QA-STD-07\_Defect\_Reporting\_Standard.docx

[Open the file](inputs/QA-STD-07_Defect_Reporting_Standard.docx) · Word document, 39 KB

QA-STD-07, revision 5. Effective 2 March 2026. Owner: Carolyn Romero, Manager, Quality Assurance.  
Applies to all RemitPoint issues entered in the RP project.

#### 1. What counts as one issue

One issue describes one fault. Two faults seen on one screen are two issues. One fault seen on several screens is one issue, with every place it shows listed in it.

#### 2. Before a new issue is entered

Search the project, closed issues included.

- An open issue already covers the same fault: add to that issue. Correct its summary, severity and scope if they no longer fit. Do not enter a second one.

- A closed issue with resolution Cannot Reproduce covers the same fault: reopen it with the steps that now work.

- An issue marked Fixed fails its own steps in a build that contains the fix: reopen it.

- A fixed issue looks similar but the fault is a different one: enter a new issue and link it with "relates to".

#### 3. Issue types

- Defect: the software does not do what the specification, or an approved change to it, says.

- Environment: a server, configuration or data problem that is corrected without a code change.

Behavior that agrees with the specification is not entered. It is answered in the disposition list (section 8).

#### 4. Severity

Severity states the effect. It is not raised or lowered to suit the calendar.

| **Level**   | **Use when**                                                                                                                                                                          |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| S1 Critical | Money is charged, credited or posted wrongly; eligibility hours are lost, duplicated or kept back; or personal information or records can be reached by someone not entitled to them. |
| S2 Major    | A required function fails or gives a wrong result, and the user can get the work done another way.                                                                                    |
| S3 Minor    | A nuisance. The result is right, or the error is small and obvious to the user.                                                                                                       |
| S4 Trivial  | Wording and appearance.                                                                                                                                                               |

#### 5. Priority

| **Level** | **Meaning**                                |
|-----------|--------------------------------------------|
| P1        | Must be dealt with in the current release. |
| P2        | Next scheduled release.                    |
| P3        | Backlog.                                   |

QA proposes the priority and gives the reason. Triage decides.

#### 6. Personal information and restricted issues

- No Social Security number and no member name goes into an issue, an attachment or a memo, whether the data is masked or not. Crop or black out screenshots. Member numbers and remittance numbers may be used.

- An issue about access control, a security weakness or exposure of personal information has Security Level = Restricted. Everything else is Internal.

- Restricted issues are read by the Development Lead, the Manager of Quality Assurance and the Privacy Officer, Cheryl Cunningham. In any document with a wider readership, give the reference and the component and nothing about how it works.

- The Privacy Officer is told of a Restricted issue on the business day it is identified.

#### 7. Import layout

Issues are loaded from an Excel workbook. Sheet "New" has one row per new issue and the columns below in this order. Use NEW-01, NEW-02 and so on as the temporary reference. The tracker assigns the RP number on import.

| **Column**            | **Content**                                                                                                        |
|-----------------------|--------------------------------------------------------------------------------------------------------------------|
| Temp Ref              | NEW-nn                                                                                                             |
| Type                  | Defect or Environment                                                                                              |
| Summary               | One line, 120 characters at most: what fails, and when                                                             |
| Component             | Assessments, Auth, Contributions, Dashboard, Environment, Exports, Posting, Receipts, Reports, Roster, Upload, Web |
| Severity / Priority   | Two columns, S1 to S4 and P1 to P3                                                                                 |
| Status                | Open, or Needs Confirmation when it has been seen only in a build that has been superseded                         |
| Found In              | Full build string of the code that produced the failure, for example 6.3.2+b355                                    |
| Also Affects          | Other builds shown to have the fault, production included                                                          |
| Security Level        | Internal or Restricted                                                                                             |
| Preconditions / Steps | Two columns. The fewest steps that bring the failure about, with the data needed                                   |
| Expected / Actual     | Two columns. Expected cites the specification section                                                              |
| Evidence              | Remittance numbers, request ids, log times (state the time zone), file names                                       |
| Scope and Frequency   | When it happens, when it does not, and how much is affected                                                        |
| Suspected Cause       | Optional. Marked as suspected unless shown                                                                         |
| Workaround            | Or "None"                                                                                                          |
| Links                 | Related issues                                                                                                     |
| Observations          | Session log rows covered                                                                                           |

Sheet "Updates" has one row per existing issue to be changed: Key, Action (Update, Reopen or Comment), Status, Severity, Priority, Summary if changed, Comment, Observations.

#### 8. Disposition list

Sheet "Disposition" has one row per session log row: Obs, Outcome, Issue Reference, Reason. Outcomes are New, Existing, Reopened, Environment, Not a Defect and Not Entered. If a row leads to more than one issue, list them all.

## RE\_first-offense\_waiver\_6.4.eml

[Open the file](inputs/RE_first-offense_waiver_6.4.eml) · email, 1 KB

```
From: Rebecca Santiago <rsantiago@fortshelbyba.com>
To: Daniel Martin <dmartin@fortshelbyba.com>
Cc: Carolyn Romero <cromero@fortshelbyba.com>, Cheryl Cunningham <ccunningham@fortshelbyba.com>
Date: Thu, 09 Jul 2026 15:42:18 -0400
Subject: RE: First-offense waiver in 6.4

Daniel,

Confirmed. The trustees do not want the system waiving liquidated damages on its
own. The automatic first-offense waiver in section 5.6 comes out of 6.4.0 and the
fund office will keep doing waivers by hand, as it does today in 6.3.2. Change
request CR-218, approved at the July 8 meeting. I will correct 5.6 when I reissue
the specification after go-live.

Nothing else in section 5 changes. Due dates, the 10 percent and the interest rate
stand as written.

Rebecca Santiago
Product Owner, RemitPoint
Fort Shelby Benefit Administrators, Inc.


-----Original Message-----
From: Daniel Martin
Sent: Thursday, July 9, 2026 11:07 AM
To: Rebecca Santiago
Subject: First-offense waiver in 6.4

Rebecca, 5.6 is the only part of section 5 we have not built. Do you still want it
for the 27th? It is about three days of work.

Daniel
```

## RP\_tracker\_export\_2026-07-17.csv

[Open the file](inputs/RP_tracker_export_2026-07-17.csv) · CSV table, 12 KB

| Key | Type | Summary | Status | Resolution | Severity | Priority | Component | Found In | Fixed In | Reporter | Assignee | Created | Updated | Security Level | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RP-0842 | Defect | Rate table screen shows expired agreement as current | Closed | Fixed | S3 | P3 | Rates | 6.1.0 | 6.1.2 | Ama Walker | Daniel Martin | 2025-03-04 | 2025-03-28 | Internal |   |
| RP-0849 | Defect | Aging report: 90+ column sums include withdrawn remittances | Closed | Fixed | S2 | P2 | Reports | 6.1.0 | 6.1.2 | Juan Soto | Daniel Martin | 2025-03-11 | 2025-04-02 | Internal |   |
| RP-0856 | Defect | Password reset link expires immediately in Safari | Closed | Fixed | S2 | P2 | Auth | 6.1.1 | 6.1.2 | Anna Padilla | Daniel Martin | 2025-03-20 | 2025-04-02 | Internal |   |
| RP-0863 | Defect | Hold reason codes not shown to fund staff | Closed | Fixed | S3 | P3 | Posting | 6.1.1 | 6.2.0 | Bobby Grant | Daniel Martin | 2025-04-07 | 2025-06-19 | Internal |   |
| RP-0877 | Defect | Duplicate remittance when Submit is double-clicked | Closed | Fixed | S1 | P1 | Upload | 6.1.2 | 6.2.0 | Juan Soto | Daniel Martin | 2025-04-22 | 2025-06-19 | Internal |   |
| RP-0884 | Defect | Employer directory sorts by number as text | Closed | Won't Fix | S4 | P3 | Employers | 6.1.2 |   | Anna Padilla | Daniel Martin | 2025-04-30 | 2025-05-06 | Internal |   |
| RP-0890 | Defect | Eligibility summary blank for members with two employers in one month | Closed | Fixed | S1 | P1 | Eligibility | 6.1.2 | 6.1.3 | Ama Walker | Daniel Martin | 2025-05-08 | 2025-05-16 | Internal |   |
| RP-0898 | Defect | Holds page: Release button enabled for read-only staff | Closed | Fixed | S2 | P1 | Posting | 6.1.3 | 6.2.0 | Bobby Grant | Daniel Martin | 2025-05-19 | 2025-06-19 | Restricted |   |
| RP-0906 | Defect | Receipt PDF cuts off employer names over 40 characters | Closed | Fixed | S4 | P3 | Receipts | 6.1.3 | 6.2.0 | Juan Soto | Daniel Martin | 2025-05-27 | 2025-06-19 | Internal |   |
| RP-0912 | Defect | Interest shown without LD on statement when LD is zero | Closed | Not a Defect | S3 | P3 | Assessments | 6.1.3 |   | Anna Padilla | Daniel Martin | 2025-06-03 | 2025-06-05 | Internal |   |
| RP-0919 | Defect | Upload accepts hours over 400 on a single line | Closed | Fixed | S2 | P2 | Upload | 6.1.3 | 6.2.0 | Ama Walker | Daniel Martin | 2025-06-10 | 2025-07-02 | Internal |   |
| RP-0931 | Defect | Liquidated damages assessed when the 15th falls on a Sunday | Closed | Fixed | S1 | P1 | Assessments | 6.1.3 | 6.2.0 | Bobby Grant | Daniel Martin | 2025-06-16 | 2025-07-02 | Internal |   |
| RP-0938 | Defect | Rates export missing A04 vacation column | Closed | Fixed | S3 | P3 | Rates | 6.2.0 | 6.2.1 | Juan Soto | Daniel Martin | 2025-07-14 | 2025-08-05 | Internal |   |
| RP-0945 | Task | Refresh QA employer accounts | Closed | Done |   |   | Environment |   |   | Carolyn Romero | Alexander Sorensen | 2025-07-21 | 2025-07-25 | Internal |   |
| RP-0953 | Defect | Contribution total not refreshed after editing a line | Closed | Fixed | S2 | P2 | Contributions | 6.2.0 | 6.2.1 | Anna Padilla | Daniel Martin | 2025-07-30 | 2025-08-20 | Internal |   |
| RP-0960 | Defect | Dashboard widget overlaps menu at 125% zoom | Closed | Fixed | S4 | P3 | Dashboard | 6.2.0 | 6.3.0 | Ama Walker | Daniel Martin | 2025-08-06 | 2025-10-14 | Internal |   |
| RP-0968 | Defect | Bank file omits employers with credits larger than contributions | Closed | Fixed | S2 | P1 | Payments | 6.2.1 | 6.2.2 | Bobby Grant | Daniel Martin | 2025-08-19 | 2025-09-03 | Internal |   |
| RP-0975 | Defect | Search by employer name is case sensitive | Closed | Fixed | S3 | P3 | Employers | 6.2.1 | 6.3.0 | Juan Soto | Daniel Martin | 2025-08-27 | 2025-10-14 | Internal |   |
| RP-0981 | Defect | Template download gives .xls not .xlsx | Closed | Fixed | S4 | P3 | Upload | 6.2.1 | 6.3.0 | Anna Padilla | Daniel Martin | 2025-09-04 | 2025-10-14 | Internal |   |
| RP-0989 | Defect | Vacation fund omitted from pay-off letter | Closed | Fixed | S2 | P2 | Receipts | 6.2.2 | 6.3.0 | Ama Walker | Daniel Martin | 2025-09-15 | 2025-10-14 | Internal |   |
| RP-0996 | Defect | Release from hold does not record who released | Closed | Fixed | S2 | P2 | Posting | 6.2.2 | 6.3.0 | Bobby Grant | Daniel Martin | 2025-09-22 | 2025-10-14 | Internal |   |
| RP-1003 | Defect | Error page shows full stack trace to employer | Closed | Fixed | S2 | P1 | Web | 6.2.2 | 6.3.0 | Juan Soto | Daniel Martin | 2025-09-29 | 2025-10-14 | Restricted |   |
| RP-1011 | Defect | Amended hours not reversed when a remittance is withdrawn twice | Closed | Fixed | S1 | P1 | Posting | 6.3.0 | 6.3.1 | Anna Padilla | Daniel Martin | 2025-10-21 | 2025-11-04 | Internal |   |
| RP-1018 | Defect | Member grid loses filter on Back | Closed | Won't Fix | S4 | P3 | Roster | 6.3.0 |   | Ama Walker | Daniel Martin | 2025-10-28 | 2025-11-10 | Internal |   |
| RP-1026 | Defect | Interest calculated on 360-day year | Closed | Fixed | S1 | P1 | Assessments | 6.3.0 | 6.3.1 | Bobby Grant | Daniel Martin | 2025-11-05 | 2025-11-21 | Internal |   |
| RP-1034 | Defect | Account lock message names the wrong phone number | Closed | Fixed | S4 | P2 | Auth | 6.3.0 | 6.3.1 | Juan Soto | Daniel Martin | 2025-11-12 | 2025-11-21 | Internal |   |
| RP-1042 | Defect | Apprentice pension and annuity rates cut to the cent instead of rounded | Closed | Fixed | S1 | P2 | Contributions | 6.3.1 | 6.4.0-rc1 | Anna Padilla | Daniel Martin | 2025-12-03 | 2026-06-24 | Internal |   |
| RP-1049 | Defect | CSV template lacks Job Code column | Closed | Fixed | S3 | P2 | Upload | 6.3.1 | 6.3.2 | Ama Walker | Daniel Martin | 2025-12-11 | 2026-01-22 | Internal |   |
| RP-1057 | Defect | Holds list slow with more than 500 rows | Open |   | S3 | P3 | Posting | 6.3.1 |   | Bobby Grant | Daniel Martin | 2026-01-08 | 2026-02-02 | Internal |   |
| RP-1064 | Defect | Pay-by-bank confirmation lists the fund codes instead of names | Closed | Fixed | S4 | P3 | Payments | 6.3.1 | 6.4.0-rc1 | Juan Soto | Daniel Martin | 2026-01-20 | 2026-06-24 | Internal |   |
| RP-1071 | Defect | Employer contact e-mail accepts addresses without a domain | Closed | Fixed | S3 | P3 | Employers | 6.3.2 | 6.4.0-rc1 | Anna Padilla | Daniel Martin | 2026-02-04 | 2026-06-24 | Internal |   |
| RP-1080 | Defect | Eligibility summary shows last month until 9 a.m. on the 26th | Closed | Not a Defect | S3 | P3 | Eligibility | 6.3.2 |   | Ama Walker | Daniel Martin | 2026-02-26 | 2026-03-02 | Internal |   |
| RP-1088 | Defect | Statement PDF page numbers restart at 1 for each fund | Open |   | S4 | P3 | Receipts | 6.3.2 |   | Bobby Grant | Daniel Martin | 2026-03-10 | 2026-03-12 | Internal |   |
| RP-1095 | Task | Mask production copy for replay set R3 | Closed | Done |   |   | Environment |   |   | Carolyn Romero | Alexander Sorensen | 2026-03-17 | 2026-06-30 | Internal |   |
| RP-1099 | Story | Move application to .NET 8 | Closed | Done |   | P2 | Platform |   | 6.4.0-rc1 | Daniel Martin | Alexander Sorensen | 2026-03-19 | 2026-06-22 | Internal |   |
| RP-1102 | Story | Store all timestamps in UTC | Closed | Done |   | P2 | Platform |   | 6.4.0-rc1 | Daniel Martin | Alexander Sorensen | 2026-03-24 | 2026-06-22 | Internal |   |
| RP-1109 | Defect | Session ended at 15 minutes while typing in the notes box | Open |   | S3 | P3 | Auth | 6.3.2 |   | Juan Soto | Daniel Martin | 2026-04-01 | 2026-04-06 | Internal |   |
| RP-1118 | Story | New streaming file reader for uploads | Closed | Done |   | P2 | Upload |   | 6.4.0-rc1 | Daniel Martin | Daniel Martin | 2026-04-13 | 2026-06-22 | Internal |   |
| RP-1124 | Defect | Rates screen: effective date shown as 5/31 for June 1 rates | Closed | Fixed | S3 | P2 | Rates | 6.4.0-rc1 | 6.4.0-rc2 | Anna Padilla | Daniel Martin | 2026-06-23 | 2026-07-02 | Internal | relates to RP-1102 |
| RP-1131 | Story | Roster search by surname for employers | Closed | Done |   | P2 | Roster |   | 6.4.0-rc1 | Carolyn Romero | Daniel Martin | 2026-04-20 | 2026-06-22 | Internal |   |
| RP-1138 | Defect | Upload progress bar stays at 99% | Open |   | S4 | P3 | Upload | 6.4.0-rc1 |   | Ama Walker | Daniel Martin | 2026-06-23 | 2026-06-25 | Internal |   |
| RP-1145 | Defect | Login page logo missing | Closed | Fixed | S4 | P3 | Web | 6.4.0-rc1 | 6.4.0-rc2 | Bobby Grant | Daniel Martin | 2026-06-23 | 2026-07-02 | Internal |   |
| RP-1149 | Defect | Credit memo entry accepts negative amounts | Closed | Fixed | S2 | P1 | Assessments | 6.4.0-rc1 | 6.4.0-rc2 | Anna Padilla | Daniel Martin | 2026-06-24 | 2026-07-02 | Internal |   |
| RP-1156 | Story | Roster CSV download per remittance (v2) | Closed | Done |   | P2 | Roster |   | 6.4.0-rc2 | Carolyn Romero | Daniel Martin | 2026-05-06 | 2026-07-01 | Internal |   |
| RP-1163 | Story | Move line contributions from stored procedure to service | Closed | Done |   | P2 | Contributions |   | 6.4.0-rc3 | Daniel Martin | Daniel Martin | 2026-05-18 | 2026-07-10 | Internal |   |
| RP-1168 | Defect | Holds page: code H1 text reads "Unmached member" | Closed | Fixed | S4 | P3 | Posting | 6.4.0-rc1 | 6.4.0-rc2 | Juan Soto | Daniel Martin | 2026-06-25 | 2026-07-02 | Internal |   |
| RP-1174 | Defect | Withdrawn remittance still listed as outstanding on employer dashboard | Resolved | Fixed | S3 | P2 | Dashboard | 6.4.0-rc1 | 6.4.0-rc3 | Juan Soto | Daniel Martin | 2026-06-26 | 2026-07-10 | Internal |   |
| RP-1181 | Defect | Time-out page has no reference number | Open |   | S3 | P3 | Web | 6.4.0-rc1 |   | Bobby Grant | Alexander Sorensen | 2026-06-29 | 2026-07-01 | Internal |   |
| RP-1187 | Defect | LD calculated before credit memo is applied | Resolved | Fixed | S1 | P1 | Assessments | 6.4.0-rc1 | 6.4.0-rc3 | Ama Walker | Daniel Martin | 2026-06-30 | 2026-07-10 | Internal |   |
| RP-1190 | Defect | Receipt e-mail subject lacks the agreement name | Open |   | S3 | P3 | Receipts | 6.4.0-rc1 |   | Anna Padilla | Daniel Martin | 2026-06-30 | 2026-07-01 | Internal |   |
| RP-1195 | Defect | Upload rejected: "unrecognized column EmployerNo" though the header is right | Closed | Cannot Reproduce | S2 | P2 | Upload | 6.4.0-rc1 |   | Anna Padilla | Daniel Martin | 2026-07-01 | 2026-07-06 | Internal |   |
| RP-1201 | Defect | Receipt PDF shows tomorrow's date | Open |   | S4 | P3 | Receipts | 6.4.0-rc1 |   | Juan Soto | Daniel Martin | 2026-07-02 | 2026-07-03 | Internal |   |
| RP-1204 | Defect | Help page link to file format guide is broken | Open |   | S4 | P3 | Web | 6.4.0-rc2 |   | Ama Walker | Daniel Martin | 2026-07-08 | 2026-07-08 | Internal |   |

… (more columns in the original file)

## RemitPoint\_6.4.0\_build\_notes.txt

[Open the file](inputs/RemitPoint_6.4.0_build_notes.txt) · text, 2 KB

```
REMITPOINT 6.4.0 - BUILD NOTES AND RELEASE CALENDAR
Kept by: Daniel Martin, Development Lead        Last edited: 17 July 2026, 11:20
Servers and deployments: Alexander Sorensen, Platform

Production today      6.3.2 (since 22 January 2026), one application server, gateway template 1.8
6.4.0 in production   Monday 27 July 2026, 5:00 a.m., two application servers, gateway template 2.1
Next after that       6.4.1, Monday 24 August 2026

------------------------------------------------------------------------
6.4.0-rc1+b371    deployed to QA 22 June 2026
  Platform moved to .NET 8 (RP-1099)
  RP-1102  All timestamps stored in UTC
  RP-1118  New streaming file reader for uploads
  RP-1131  Roster search by surname for employers
  RP-1042  Apprentice pension and annuity rates rounded per spec 4.2
  RP-1064  Pay-by-bank confirmation shows fund names
  RP-1071  Employer contact e-mail check
  Second QA application server added

6.4.0-rc2+b398    deployed to QA 1 July 2026
  RP-1156  Roster CSV download per remittance (v2)
  RP-1124  Rates screen effective date
  RP-1145  Login logo
  RP-1149  Credit memo entry rejects negatives
  RP-1168  Holds page text

6.4.0-rc3+b412    deployed to QA 13 July 2026, 6:00 a.m. (AS)
  RP-1163  Line contributions computed in the service, stored procedure retired.
           Control total stays in the database.
  RP-1174  Withdrawn remittances no longer outstanding on the dashboard
  RP-1187  LD base net of credit memo
  No ticket: member grid component 4.1 -> 4.3, log library patch level

6.4.0-rc4         build closes Wednesday 22 July 2026, 12:00 noon
  Four code changes at most. Each change needs one developer day plus retest,
  and retest has Thursday and Friday only.
  Server and gateway configuration is not part of the build. Platform applies it
  under a change record, next window Wednesday 22 July, 6:00 p.m.

------------------------------------------------------------------------
QA environment
  Two application servers behind the gateway. A login stays on one server until logout.
  Application logs from both servers are merged by time. Server clocks run in UTC.
  Replay R3: 360 production remittances, work months December 2025 to May 2026, run
  through 6.4.0-rc3 with the original receipt times. Columns ending in _632 are the
  values production recorded. Columns ending in _640 are from the replay.

Development distribution list (remitpoint-dev@fortshelbyba.com)
  Daniel Martin, Alexander Sorensen, Rebecca Santiago, Carolyn Romero,
  Brightmoor Software Partners contract team (6)
```

## RemitPoint\_6.4\_functional\_spec\_extract.pdf

[Open the file](inputs/RemitPoint_6.4_functional_spec_extract.pdf) · PDF, 45 KB

```
--- page 1 of 3 ---
FS-640 issue 3, extract
Page 1
RemitPoint 6.4 Functional Specification
Extract for testing: sections 2 to 7 and Appendix A. Document FS-640, issue 3, 12 June 2026. Product Owner:
Rebecca Santiago. Fort Shelby Benefit Administrators, Inc., Detroit, Michigan.
2. Users and access
2.1  There are two roles. Fund staff may see and act on the remittances of every employer. Employer
users may see and act on the remittances of their own employer only. This applies to every page,
download and interface.
2.2  An employer session ends after 15 minutes without activity, a fund staff session after 30 minutes.
2.3  A full Social Security number appears only in the upload file, the enrolment record and the roster
download of the employer who reported it. Everywhere else, including messages and system logs, it is
limited to the last four digits.
2.4  Employer users can search their own roster by surname. The search takes any character that can
occur in a name.
3. File upload
3.1  Employers report monthly by CSV file, up to 5,000 lines. A line is one member on one job code.
Upload accepts UTF-8, with or without a byte order mark, and Windows-1252, and reads names
correctly in each.
3.2  Columns, in any order: EmployerNo, SSN, Surname, FirstName, Class, JobCode, WorkMonth,
Hours. Employer numbers are five-digit text with leading zeros, in uploads and in exports. Hours are in
half-hour steps.
3.3  If a file fails validation, nothing is saved. The message gives the row as it is numbered in the file,
the header being row 1.
3.4  Every submission carries a token issued with the upload page. A token creates one remittance. If a
request arrives again with a token that has been used or is being worked on, the system returns the first
remittance and creates nothing.
3.5  The user receives a result for every submission, either the remittance number or a message that
nothing was saved.
4. Contributions
4.1  Each line is charged for five funds: Health and Welfare (HW), Pension (PEN), Annuity (ANN),
Apprentice Training (APP) and Vacation (VAC). Contribution = hours x hourly rate. The rate is the one
in force in the work month, whatever the date of receipt. Rates change on June 1. See Appendix A.
4.2  Apprentices pay PEN and ANN at a percentage of the journey rate: period 1, 55 percent; period 2,
70 percent; period 3, 85 percent. The reduced rate is rounded to the cent before it is used. HW, APP
and VAC are at the full rate.
4.3  Amounts are rounded to the cent for each fund on each line. Half a cent rounds up. This also
applies to reduced rates, liquidated damages and interest. Remittance totals are the sums of the

--- page 2 of 3 ---
FS-640 issue 3, extract
Page 2
rounded amounts.
5. Receipt, due date and late charges
5.1  The received date is the calendar date in Detroit at the moment the submission is accepted. Every
screen, report and document shows the same received date. A remittance is on time if it is received by
11:59 p.m. Detroit time on the due date.
5.2  Contributions are due on the 15th of the month after the work month. If that day is a Saturday, a
Sunday or a federal legal holiday, they are due on the next day that is none of these.
5.3  Liquidated damages (LD) of 10 percent are assessed when a remittance is late.
5.4  The base for LD and interest is total contributions for all funds less any credit memo applied to the
remittance.
5.5  Simple interest of 12 percent a year on a 365-day year is added for each day after the due date, up
to and including the received date.
5.6  LD is waived automatically for an employer with no late remittance in the previous 12 months.
Interest is not waived.
6. Posting and eligibility
6.1  Before posting, the sum of the line amounts is compared with a control total calculated separately
in the database. There is no tolerance.
6.2  A remittance is held, and its hours are not released to eligibility, for either of these reasons. H1: a
member cannot be matched to enrolment. The match is on SSN and surname. H2: the line total and the
control total differ. H1 holds are released by fund staff once enrolment is corrected. H2 holds cannot be
released by hand.
6.3  The eligibility run starts on the evening of the 25th. It uses hours on posted remittances only. A
member without enough posted hours loses health coverage on the first of the following month.
6.4  The bank file takes every posted remittance and debits the employer for its total, plus late charges.
6.5  A withdrawn remittance is reversed in eligibility and is not shown as outstanding.
7. Screens and messages
7.1  Lists are paged. Each record appears once, whatever the page size.
7.2  The receipt and the receipt e-mail name the employer, the agreement, the work month, the
received date and the total. The e-mail subject is "Receipt for [agreement] - [work month]".
7.3  Search results are returned within 3 seconds with up to 20 users at work and no batch job running.
7.4  Standard terms are spelled as in the trust agreements: liquidated damages, work month,
reciprocity.

--- page 3 of 3 ---
FS-640 issue 3, extract
Page 3
Appendix A. Hourly rates
Agreement
Work months
HW
PEN
ANN
APP
VAC
A01 Inside Electrical
June 2025 to May 2026
13.15
10.25
7.35
1.05
4.00
From June 2026
13.65
10.75
7.60
1.05
4.25
A02 Pipe Trades
June 2025 to May 2026
12.60
11.34
6.54
0.90
3.50
From June 2026
12.95
11.55
6.75
0.95
3.75
A03 Sheet Metal
June 2025 to May 2026
11.80
9.34
6.14
0.80
3.00
From June 2026
12.20
9.74
6.54
0.80
3.20
A04 Structural Iron
June 2025 to May 2026
13.40
12.15
8.05
0.95
3.75
From June 2026
13.85
12.45
8.35
0.95
4.00
Journey rates in dollars per hour. Apprentice rates are derived as in 4.2.
```

## gateway\_access\_2026-07-13\_17.log

[Open the file](inputs/gateway_access_2026-07-13_17.log) · log, 233 KB

```
2026-07-13T06:30:00-04:00 req=83ed249710306d38ccace215f4ee65d8 sid=b2269a5d "POST /auth/login HTTP/1.1" 200 16559 rt=0.314 up="10.20.4.11:8443" ust="200" urt="0.312"
2026-07-13T06:30:01-04:00 req=25097377a89964ebba0277fc175e3cb7 sid=b2269a5d "GET /api/v2/dashboard HTTP/1.1" 200 686 rt=0.299 up="10.20.4.11:8443" ust="200" urt="0.297"
2026-07-13T06:30:03-04:00 req=9fcb60827a8ae55ca87087db47a70699 sid=b2269a5d "GET /api/v2/rates?workMonth=2026-06 HTTP/1.1" 200 14917 rt=0.219 up="10.20.4.11:8443" ust="200" urt="0.217"
2026-07-13T07:00:00-04:00 req=fdb5242275eb49fd8458018729e48e39 sid=62d17ad3 "POST /auth/login HTTP/1.1" 200 2054 rt=0.341 up="10.20.4.12:8443" ust="200" urt="0.339"
2026-07-13T07:00:01-04:00 req=619139ba8f1760d14100a755be04328e sid=62d17ad3 "GET /api/v2/dashboard HTTP/1.1" 200 4669 rt=0.258 up="10.20.4.12:8443" ust="200" urt="0.256"
2026-07-13T07:00:03-04:00 req=aac967196118e87566080a814988bf57 sid=62d17ad3 "GET /api/v2/rates?workMonth=2026-06 HTTP/1.1" 200 3965 rt=0.104 up="10.20.4.12:8443" ust="200" urt="0.102"
2026-07-13T07:30:00-04:00 req=6b61a771e6fb5e392d9ea472835a788d sid=19e58a77 "POST /auth/login HTTP/1.1" 200 6223 rt=0.208 up="10.20.4.11:8443" ust="200" urt="0.206"
2026-07-13T07:30:01-04:00 req=4bd11b33f37c9dabd3932d8893144be3 sid=19e58a77 "GET /api/v2/dashboard HTTP/1.1" 200 16661 rt=0.265 up="10.20.4.11:8443" ust="200" urt="0.263"
2026-07-13T07:30:03-04:00 req=5ed5e2e549a0b0c9abd2a4eb48caca82 sid=19e58a77 "GET /api/v2/rates?workMonth=2026-06 HTTP/1.1" 200 15862 rt=0.185 up="10.20.4.11:8443" ust="200" urt="0.183"
2026-07-13T08:00:00-04:00 req=f74e1d41681d88f351c1b1a78494de52 sid=90405741 "POST /auth/login HTTP/1.1" 200 20473 rt=0.289 up="10.20.4.12:8443" ust="200" urt="0.287"
2026-07-13T08:00:01-04:00 req=5c8e68726ad71d330b8dfe93d3b11821 sid=90405741 "GET /api/v2/dashboard HTTP/1.1" 200 14620 rt=0.289 up="10.20.4.12:8443" ust="200" urt="0.287"
2026-07-13T08:00:03-04:00 req=4cc0432f4ec22e4de31bfa1fc4afd7b1 sid=90405741 "GET /api/v2/rates?workMonth=2026-06 HTTP/1.1" 200 23956 rt=0.112 up="10.20.4.12:8443" ust="200" urt="0.110"
2026-07-13T08:30:00-04:00 req=2611fd7ede10022c342baee0924b2001 sid=c8462f5d "POST /auth/login HTTP/1.1" 200 8659 rt=0.306 up="10.20.4.11:8443" ust="200" urt="0.304"
2026-07-13T08:30:01-04:00 req=5ccac524ab82a825f47412e324852be6 sid=c8462f5d "GET /api/v2/dashboard HTTP/1.1" 200 811 rt=0.180 up="10.20.4.11:8443" ust="200" urt="0.178"
2026-07-13T08:30:03-04:00 req=20dbf9f65955450c26e946ad47e64671 sid=c8462f5d "GET /api/v2/rates?workMonth=2026-06 HTTP/1.1" 200 6164 rt=0.371 up="10.20.4.11:8443" ust="200" urt="0.369"
2026-07-13T08:51:00-04:00 req=0b5ccd41671ee7ca5256a2a795b80cbb sid=026b2fad "POST /auth/login HTTP/1.1" 200 2615 rt=0.225 up="10.20.4.12:8443" ust="200" urt="0.223"
2026-07-13T08:51:01-04:00 req=2f6b3cf9b1116b6bf1255b4dfe456062 sid=026b2fad "GET /api/v2/dashboard HTTP/1.1" 200 891 rt=0.411 up="10.20.4.12:8443" ust="200" urt="0.409"
2026-07-13T08:51:54-04:00 req=1362c6c9dacd37e0ba40bb7e4cc1428b sid=026b2fad "GET /api/v2/holds HTTP/1.1" 200 12118 rt=0.331 up="10.20.4.12:8443" ust="200" urt="0.329"
2026-07-13T08:52:26-04:00 req=0c67a5d33dd89abfd8e23e742c7aac5e sid=026b2fad "GET /api/v2/holds HTTP/1.1" 200 11467 rt=0.163 up="10.20.4.12:8443" ust="200" urt="0.161"
2026-07-13T08:53:03-04:00 req=b95aa4f88a380429315f88ba7462813c sid=026b2fad "GET /api/v2/holds HTTP/1.1" 200 3039 rt=0.077 up="10.20.4.12:8443" ust="200" urt="0.075"
2026-07-13T08:53:25-04:00 req=526e23bd33d70c9229f9ffca2d205cf9 sid=026b2fad "GET /api/v2/remittances?workMonth=2026-06 HTTP/1.1" 200 13911 rt=0.096 up="10.20.4.12:8443" ust="200" urt="0.094"
2026-07-13T08:53:53-04:00 req=a3e72c3feee67895e565ec0756037ed3 sid=026b2fad "GET /api/v2/remittances?workMonth=2026-06 HTTP/1.1" 200 7893 rt=0.357 up="10.20.4.12:8443" ust="200" urt="0.355"
2026-07-13T08:54:35-04:00 req=e13a76c37377b300b94eb2984a18f3e0 sid=026b2fad "GET /api/v2/rates?workMonth=2026-05 HTTP/1.1" 200 18441 rt=0.172 up="10.20.4.12:8443" ust="200" urt="0.170"
2026-07-13T08:54:55-04:00 req=34bc63594b5e096cae8a97656edb789b sid=026b2fad "GET /api/v2/rates?workMonth=2026-05 HTTP/1.1" 200 2216 rt=0.401 up="10.20.4.12:8443" ust="200" urt="0.399"
2026-07-13T08:55:11-04:00 req=4d927cd356a35a400a5677247f35f34c sid=026b2fad "GET /api/v2/rates?workMonth=2026-05 HTTP/1.1" 200 7435 rt=0.234 up="10.20.4.12:8443" ust="200" urt="0.232"
2026-07-13T08:56:02-04:00 req=82619d7610fb96c1a6abf273beeb04c8 sid=026b2fad "GET /api/v2/employers?agreement=A01 HTTP/1.1" 200 9013 rt=0.351 up="10.20.4.12:8443" ust="200" urt="0.349"
2026-07-13T08:56:54-04:00 req=235c8a5758a73ab1d18bc16e2682fdaf sid=026b2fad "GET /api/v2/dashboard HTTP/1.1" 200 12866 rt=0.340 up="10.20.4.12:8443" ust="200" urt="0.338"
2026-07-13T08:57:22-04:00 req=60744c3a4718be7923e3f6918a2d5728 sid=026b2fad "GET /api/v2/remittances?workMonth=2026-06 HTTP/1.1" 200 16225 rt=0.314 up="10.20.4.12:8443" ust="200" urt="0.312"
2026-07-13T08:58:13-04:00 req=f3c358b9fa53680356cf3c5618350b5d sid=026b2fad "GET /api/v2/reports/aging HTTP/1.1" 200 19010 rt=0.354 up="10.20.4.12:8443" ust="200" urt="0.352"
2026-07-13T08:58:32-04:00 req=c30d3c0724f32b1c9ccfef1d953339f6 sid=026b2fad "GET /api/v2/dashboard HTTP/1.1" 200 19452 rt=0.140 up="10.20.4.12:8443" ust="200" urt="0.138"
2026-07-13T09:00:00-04:00 req=e6f38ae5e593d6dd0596d4f825a67e91 sid=9809bc13 "POST /auth/login HTTP/1.1" 200 15036 rt=0.265 up="10.20.4.12:8443" ust="200" urt="0.263"
2026-07-13T09:00:01-04:00 req=52d4e7ae7e022406437e31d055c9c37d sid=9809bc13 "GET /api/v2/dashboard HTTP/1.1" 200 10494 rt=0.327 up="10.20.4.12:8443" ust="200" urt="0.325"
2026-07-13T09:00:03-04:00 req=a703c5e704a51ea3195f3e8c9329894d sid=9809bc13 "GET /api/v2/rates?workMonth=2026-06 HTTP/1.1" 200 13563 rt=0.218 up="10.20.4.12:8443" ust="200" urt="0.216"
2026-07-13T09:05:00-04:00 req=f253e5ef50b7129a07de70fb806bba26 sid=0eb2a728 "POST /auth/login HTTP/1.1" 200 7402 rt=0.227 up="10.20.4.11:8443" ust="200" urt="0.225"
2026-07-13T09:05:01-04:00 req=a1b519bb894c762fce744e4aca115659 sid=0eb2a728 "GET /api/v2/dashboard HTTP/1.1" 200 9183 rt=0.289 up="10.20.4.11:8443" ust="200" urt="0.287"
2026-07-13T09:07:12-04:00 req=7e9dfa82bd2aa50b9847ba1f2566edf6 sid=0eb2a728 "POST /api/v2/remittances HTTP/1.1" 201 1180 rt=0.912 up="10.20.4.11:8443" ust="201" urt="0.909"
2026-07-13T09:26:00-04:00 req=6b0db1c6ab4d69f9bd2533d14d33dc13 sid=01234f3a "POST /auth/login HTTP/1.1" 200 3301 rt=0.296 up="10.20.4.12:8443" ust="200" urt="0.294"
2026-07-13T09:26:01-04:00 req=491aa2b585d1aa1851cd77d9cf920f4e sid=01234f3a "GET /api/v2/dashboard HTTP/1.1" 200 8740 rt=0.139 up="10.20.4.12:8443" ust="200" urt="0.137"
2026-07-13T09:26:15-04:00 req=4b6e1c06e9eee8709cc2779c7cf7ac65 sid=01234f3a "GET /api/v2/holds HTTP/1.1" 200 20620 rt=0.033 up="10.20.4.12:8443" ust="200" urt="0.031"
2026-07-13T09:26:26-04:00 req=4665d048c7f9f3877dd567129f65a6e7 sid=01234f3a "GET /api/v2/employers?agreement=A04 HTTP/1.1" 200 16445 rt=0.295 up="10.20.4.12:8443" ust="200" urt="0.293"
2026-07-13T09:27:12-04:00 req=a2407a6e4fb633268c465b7bc60d22b3 sid=01234f3a "GET /api/v2/dashboard HTTP/1.1" 200 4317 rt=0.144 up="10.20.4.12:8443" ust="200" urt="0.142"
2026-07-13T09:27:36-04:00 req=d043c4476ad49cdd5497723b9376ad83 sid=01234f3a "GET /api/v2/reports/aging HTTP/1.1" 200 4886 rt=0.258 up="10.20.4.12:8443" ust="200" urt="0.256"
2026-07-13T09:28:30-04:00 req=f8cf99c12d29ac8546c832961c426140 sid=01234f3a "GET /api/v2/reports/aging HTTP/1.1" 200 11045 rt=0.066 up="10.20.4.12:8443" ust="200" urt="0.064"
2026-07-13T09:30:00-04:00 req=43fbd5ad4f7773c1498b1e3fae1b0daa sid=a2b5ef44 "POST /auth/login HTTP/1.1" 200 17511 rt=0.168 up="10.20.4.11:8443" ust="200" urt="0.166"
2026-07-13T09:30:00-04:00 req=a2886ed442e53832c07b27809d2950c2 sid=20fc0c43 "POST /auth/login HTTP/1.1" 200 10119 rt=0.216 up="10.20.4.11:8443" ust="200" urt="0.214"
2026-07-13T09:30:01-04:00 req=425e67578a5054ac434a5e705d49519f sid=a2b5ef44 "GET /api/v2/dashboard HTTP/1.1" 200 15335 rt=0.086 up="10.20.4.11:8443" ust="200" urt="0.084"
2026-07-13T09:30:01-04:00 req=c31d22abfb09e7f1111df4bb8be680ca sid=20fc0c43 "GET /api/v2/dashboard HTTP/1.1" 200 6110 rt=0.190 up="10.20.4.11:8443" ust="200" urt="0.188"
2026-07-13T09:30:03-04:00 req=aa0cee8a78b1de22d498ce3d014be85e sid=20fc0c43 "GET /api/v2/rates?workMonth=2026-06 HTTP/1.1" 200 13043 rt=0.033 up="10.20.4.11:8443" ust="200" urt="0.031"
2026-07-13T09:30:40-04:00 req=945588af908bc0b4aaf5a3a07ed7e7e0 sid=a2b5ef44 "POST /api/v2/remittances/R26-070119/withdraw HTTP/1.1" 200 8568 rt=0.084 up="10.20.4.11:8443" ust="200" urt="0.082"
2026-07-13T09:33:00-04:00 req=ac02685709dde64ee6e8a4668be609c2 sid=78dac87e "POST /auth/login HTTP/1.1" 200 20495 rt=0.158 up="10.20.4.12:8443" ust="200" urt="0.156"
2026-07-13T09:33:01-04:00 req=7e50cf2443839aebff524481870606a1 sid=78dac87e "GET /api/v2/dashboard HTTP/1.1" 200 6271 rt=0.085 up="10.20.4.12:8443" ust="200" urt="0.083"
2026-07-13T09:36:40-04:00 req=4aab4c1f545bd279f86f6779827d9543 sid=78dac87e "POST /api/v2/remittances HTTP/1.1" 201 1180 rt=0.903 up="10.20.4.12:8443" ust="201" urt="0.900"
2026-07-13T09:58:00-04:00 req=4a4851e2ac31edb4b9868f86adbccf04 sid=0848bde8 "POST /auth/login HTTP/1.1" 200 23190 rt=0.210 up="10.20.4.12:8443" ust="200" urt="0.208"
2026-07-13T09:58:01-04:00 req=f71fbfa12c6e6dbda925352e9fc7acb9 sid=0848bde8 "GET /api/v2/dashboard HTTP/1.1" 200 5404 rt=0.368 up="10.20.4.12:8443" ust="200" urt="0.366"
2026-07-13T10:00:00-04:00 req=e6daddcd2d748dbf9220a6b0c28caff5 sid=0441100c "POST /auth/login HTTP/1.1" 200 2062 rt=0.394 up="10.20.4.12:8443" ust="200" urt="0.392"
2026-07-13T10:00:01-04:00 req=5f6affe38f30a3f4b168be496bc88b9c sid=0441100c "GET /api/v2/dashboard HTTP/1.1" 200 11009 rt=0.202 up="10.20.4.12:8443" ust="200" urt="0.200"
2026-07-13T10:00:03-04:00 req=2da8e37dad99256335276816c908b4d0 sid=0441100c "GET /api/v2/rates?workMonth=2026-06 HTTP/1.1" 200 19374 rt=0.112 up="10.20.4.12:8443" ust="200" urt="0.110"
2026-07-13T10:01:09-04:00 req=a1f8bbed426ac6865bb538130e4b84f8 sid=0848bde8 "POST /api/v2/remittances HTTP/1.1" 201 1180 rt=0.612 up="10.20.4.12:8443" ust="201" urt="0.609"
2026-07-13T10:22:00-04:00 req=0e95ab0308ab01f6b8aef1b368d41c92 sid=cf73ee35 "POST /auth/login HTTP/1.1" 200 13262 rt=0.323 up="10.20.4.11:8443" ust="200" urt="0.321"
2026-07-13T10:22:01-04:00 req=63420b25fc60293b06af0964332637d1 sid=cf73ee35 "GET /api/v2/dashboard HTTP/1.1" 200 8724 rt=0.189 up="10.20.4.11:8443" ust="200" urt="0.187"
2026-07-13T10:26:30-04:00 req=f1f63aa959ba4916cb5aabf7451eee78 sid=cf73ee35 "POST /api/v2/remittances HTTP/1.1" 201 1180 rt=0.724 up="10.20.4.11:8443" ust="201" urt="0.721"
2026-07-13T10:30:00-04:00 req=73bd135fbafbeb199a0f886c5e36ec8c sid=64802cc0 "POST /auth/login HTTP/1.1" 200 3504 rt=0.179 up="10.20.4.11:8443" ust="200" urt="0.177"
2026-07-13T10:30:01-04:00 req=01ab1d723c163ec76405dc165a6eec99 sid=64802cc0 "GET /api/v2/dashboard HTTP/1.1" 200 2528 rt=0.171 up="10.20.4.11:8443" ust="200" urt="0.169"
2026-07-13T10:30:03-04:00 req=b9e6d56e4a1bb213923a9a62b873919a sid=64802cc0 "GET /api/v2/rates?workMonth=2026-06 HTTP/1.1" 200 16627 rt=0.276 up="10.20.4.11:8443" ust="200" urt="0.274"
2026-07-13T10:39:00-04:00 req=03ed848c44b066d107ab38d3bbfd5cb1 sid=7aa6fffb "POST /auth/login HTTP/1.1" 200 4490 rt=0.327 up="10.20.4.12:8443" ust="200" urt="0.325"
2026-07-13T10:39:01-04:00 req=d146644845dcd804398cb62e7ee4aa11 sid=7aa6fffb "GET /api/v2/dashboard HTTP/1.1" 200 20906 rt=0.166 up="10.20.4.12:8443" ust="200" urt="0.164"
2026-07-13T10:39:39-04:00 req=3157adb6b4425996eb588615db47ee10 sid=7aa6fffb "GET /api/v2/holds HTTP/1.1" 200 2695 rt=0.304 up="10.20.4.12:8443" ust="200" urt="0.302"
2026-07-13T10:40:10-04:00 req=7542644cf3ea5d8a4b3a6d21123d8d31 sid=7aa6fffb "GET /api/v2/eligibility/summary?month=2026-07 HTTP/1.1" 200 9522 rt=0.281 up="10.20.4.12:8443" ust="200" urt="0.279"
2026-07-13T10:41:02-04:00 req=ae9f53fbd2c59f2d7f9ce1ee492fab3e sid=7aa6fffb "GET /api/v2/employers?agreement=A02 HTTP/1.1" 200 14578 rt=0.277 up="10.20.4.12:8443" ust="200" urt="0.275"

… (the rest is in the original file)
```

## remitpoint-gateway.conf

[Open the file](inputs/remitpoint-gateway.conf) · CONF file, 1 KB

```
# RemitPoint gateway template
# Same file is used for QA and production; only the upstream addresses differ.
#
# 1.8  2025-06-12  AS  production with 6.2.0 (still current in production)
# 2.0  2026-06-22  AS  for 6.4.0: second app node, session affinity, try the other
#                      node if one does not answer (CHG-0412)
# 2.1  2026-07-01  AS  request id passed to the app log

log_format rp '$time_iso8601 req=$request_id sid=$cookie_rpsid "$request" $status '
              '$body_bytes_sent rt=$request_time up="$upstream_addr" '
              'ust="$upstream_status" urt="$upstream_response_time"';

upstream remitpoint_api {
    hash $cookie_rpsid consistent;
    server 10.20.4.11:8443 max_fails=0;   # qa-app-01
    server 10.20.4.12:8443 max_fails=0;   # qa-app-02
    keepalive 32;
}

server {
    listen 443 ssl;
    server_name remitpoint-qa.fortshelbyba.com;
    ssl_certificate     /etc/nginx/tls/remitpoint-qa.crt;
    ssl_certificate_key /etc/nginx/tls/remitpoint-qa.key;

    client_max_body_size 12m;
    access_log /var/log/nginx/gateway_access.log rp;

    location / {
        proxy_pass https://remitpoint_api;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Request-Id $request_id;
        proxy_set_header X-Forwarded-For $remote_addr;

        proxy_connect_timeout 5s;
        proxy_send_timeout    30s;
        proxy_read_timeout    30s;

        proxy_next_upstream error timeout http_502 http_503 non_idempotent;
    }
}
```

## remitpoint\_qa\_app\_2026-07-13\_17.log

[Open the file](inputs/remitpoint_qa_app_2026-07-13_17.log) · log, 718 KB

```
2026-07-13T10:00:43.000Z qa-app-01 INFO  [-] Host - application is shutting down
2026-07-13T10:00:50.000Z qa-app-01 INFO  [-] Host - shutdown complete
2026-07-13T10:02:11.000Z qa-app-01 INFO  [-] Host - RemitPoint.Api starting build=6.4.0-rc3+b412 runtime=.NET 8.0.17 host=qa-app-01 (10.20.4.11) env=QA
2026-07-13T10:02:14.000Z qa-app-01 INFO  [-] Host - database RemitQA2 schema=640.31 ok
2026-07-13T10:02:15.000Z qa-app-01 INFO  [-] Host - config logLevel=Information timezone=UTC culture=en-US
2026-07-13T10:02:16.000Z qa-app-01 INFO  [-] Host - now listening on https://10.20.4.11:8443
2026-07-13T10:04:02.000Z qa-app-02 INFO  [-] Host - application is shutting down
2026-07-13T10:06:02.000Z qa-app-02 WARN  [-] Host - shutdown timed out after 120s, 1 worker still active (RateCacheRefresh)
2026-07-13T10:06:03.000Z qa-app-02 WARN  [-] Deploy - package step skipped: files in use under D:\RemitPoint\app
2026-07-13T10:06:16.000Z qa-app-02 INFO  [-] Host - RemitPoint.Api starting build=6.4.0-rc2+b398 runtime=.NET 8.0.17 host=qa-app-02 (10.20.4.12) env=QA
2026-07-13T10:06:19.000Z qa-app-02 INFO  [-] Host - database RemitQA2 schema=640.31 ok
2026-07-13T10:06:20.000Z qa-app-02 INFO  [-] Host - config logLevel=Information timezone=UTC culture=en-US
2026-07-13T10:06:21.000Z qa-app-02 INFO  [-] Host - now listening on https://10.20.4.12:8443
2026-07-13T10:10:00.063Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=837MB threads=61 queue=0
2026-07-13T10:10:02.919Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=657MB threads=71 queue=0
2026-07-13T10:15:00.226Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=727MB threads=49 queue=0
2026-07-13T10:15:02.645Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=710MB threads=42 queue=0
2026-07-13T10:20:00.524Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=888MB threads=66 queue=0
2026-07-13T10:20:02.037Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=780MB threads=63 queue=0
2026-07-13T10:25:00.591Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=661MB threads=43 queue=0
2026-07-13T10:25:02.530Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=641MB threads=66 queue=0
2026-07-13T10:30:00.000Z qa-app-01 INFO  [83ed249710306d38ccace215f4ee65d8] Http - POST /auth/login user=svc_smoke role=FUND_STAFF emp=- sid=b2269a5d
2026-07-13T10:30:00.155Z qa-app-01 INFO  [83ed249710306d38ccace215f4ee65d8] Auth - session opened user=svc_smoke role=FUND_STAFF emp=- sid=b2269a5d idleLimit=30m
2026-07-13T10:30:00.310Z qa-app-01 INFO  [83ed249710306d38ccace215f4ee65d8] Http - 200 in 310ms
2026-07-13T10:30:00.779Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=789MB threads=51 queue=0
2026-07-13T10:30:01.300Z qa-app-01 INFO  [25097377a89964ebba0277fc175e3cb7] Http - GET /api/v2/dashboard user=svc_smoke role=FUND_STAFF emp=- sid=b2269a5d
2026-07-13T10:30:01.595Z qa-app-01 INFO  [25097377a89964ebba0277fc175e3cb7] Http - 200 in 295ms
2026-07-13T10:30:02.971Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=849MB threads=61 queue=0
2026-07-13T10:30:03.000Z qa-app-01 INFO  [9fcb60827a8ae55ca87087db47a70699] Http - GET /api/v2/rates?workMonth=2026-06 user=svc_smoke role=FUND_STAFF emp=- sid=b2269a5d
2026-07-13T10:30:03.215Z qa-app-01 INFO  [9fcb60827a8ae55ca87087db47a70699] Http - 200 in 215ms
2026-07-13T10:35:00.913Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=896MB threads=46 queue=0
2026-07-13T10:35:02.655Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=641MB threads=40 queue=0
2026-07-13T10:40:00.085Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=689MB threads=64 queue=0
2026-07-13T10:40:02.581Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=870MB threads=62 queue=0
2026-07-13T10:45:00.158Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=861MB threads=48 queue=0
2026-07-13T10:45:02.335Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=687MB threads=70 queue=0
2026-07-13T10:50:00.602Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=718MB threads=70 queue=0
2026-07-13T10:50:02.238Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=645MB threads=63 queue=0
2026-07-13T10:55:00.691Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=815MB threads=64 queue=0
2026-07-13T10:55:02.758Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=640MB threads=48 queue=0
2026-07-13T11:00:00.000Z qa-app-02 INFO  [fdb5242275eb49fd8458018729e48e39] Http - POST /auth/login user=svc_smoke role=FUND_STAFF emp=- sid=62d17ad3
2026-07-13T11:00:00.168Z qa-app-02 INFO  [fdb5242275eb49fd8458018729e48e39] Auth - session opened user=svc_smoke role=FUND_STAFF emp=- sid=62d17ad3 idleLimit=30m
2026-07-13T11:00:00.226Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=816MB threads=46 queue=0
2026-07-13T11:00:00.337Z qa-app-02 INFO  [fdb5242275eb49fd8458018729e48e39] Http - 200 in 337ms
2026-07-13T11:00:01.300Z qa-app-02 INFO  [619139ba8f1760d14100a755be04328e] Http - GET /api/v2/dashboard user=svc_smoke role=FUND_STAFF emp=- sid=62d17ad3
2026-07-13T11:00:01.554Z qa-app-02 INFO  [619139ba8f1760d14100a755be04328e] Http - 200 in 254ms
2026-07-13T11:00:02.904Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=812MB threads=71 queue=0
2026-07-13T11:00:03.000Z qa-app-02 INFO  [aac967196118e87566080a814988bf57] Http - GET /api/v2/rates?workMonth=2026-06 user=svc_smoke role=FUND_STAFF emp=- sid=62d17ad3
2026-07-13T11:00:03.100Z qa-app-02 INFO  [aac967196118e87566080a814988bf57] Http - 200 in 100ms
2026-07-13T11:05:00.063Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=625MB threads=47 queue=0
2026-07-13T11:05:02.889Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=892MB threads=48 queue=0
2026-07-13T11:10:00.633Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=668MB threads=55 queue=0
2026-07-13T11:10:02.427Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=819MB threads=50 queue=0
2026-07-13T11:15:00.284Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=624MB threads=48 queue=0
2026-07-13T11:15:02.563Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=681MB threads=45 queue=0
2026-07-13T11:20:00.625Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=768MB threads=59 queue=0
2026-07-13T11:20:02.695Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=703MB threads=66 queue=0
2026-07-13T11:25:00.958Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=829MB threads=55 queue=0
2026-07-13T11:25:02.330Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=708MB threads=67 queue=0
2026-07-13T11:30:00.000Z qa-app-01 INFO  [6b61a771e6fb5e392d9ea472835a788d] Http - POST /auth/login user=svc_smoke role=FUND_STAFF emp=- sid=19e58a77
2026-07-13T11:30:00.102Z qa-app-01 INFO  [6b61a771e6fb5e392d9ea472835a788d] Auth - session opened user=svc_smoke role=FUND_STAFF emp=- sid=19e58a77 idleLimit=30m
2026-07-13T11:30:00.204Z qa-app-01 INFO  [6b61a771e6fb5e392d9ea472835a788d] Http - 200 in 204ms
2026-07-13T11:30:00.887Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=883MB threads=60 queue=0
2026-07-13T11:30:01.300Z qa-app-01 INFO  [4bd11b33f37c9dabd3932d8893144be3] Http - GET /api/v2/dashboard user=svc_smoke role=FUND_STAFF emp=- sid=19e58a77
2026-07-13T11:30:01.561Z qa-app-01 INFO  [4bd11b33f37c9dabd3932d8893144be3] Http - 200 in 261ms
2026-07-13T11:30:02.839Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=722MB threads=52 queue=0
2026-07-13T11:30:03.000Z qa-app-01 INFO  [5ed5e2e549a0b0c9abd2a4eb48caca82] Http - GET /api/v2/rates?workMonth=2026-06 user=svc_smoke role=FUND_STAFF emp=- sid=19e58a77
2026-07-13T11:30:03.181Z qa-app-01 INFO  [5ed5e2e549a0b0c9abd2a4eb48caca82] Http - 200 in 181ms
2026-07-13T11:35:00.719Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=821MB threads=46 queue=0
2026-07-13T11:35:02.965Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=831MB threads=61 queue=0
2026-07-13T11:40:00.879Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=660MB threads=41 queue=0
2026-07-13T11:40:02.488Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=831MB threads=39 queue=0
2026-07-13T11:45:00.347Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=805MB threads=54 queue=0
2026-07-13T11:45:02.166Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=876MB threads=60 queue=0
2026-07-13T11:50:00.304Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=672MB threads=57 queue=0
2026-07-13T11:50:02.022Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=897MB threads=66 queue=0
2026-07-13T11:55:00.089Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=649MB threads=58 queue=0
2026-07-13T11:55:02.446Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=637MB threads=64 queue=0
2026-07-13T12:00:00.000Z qa-app-02 INFO  [f74e1d41681d88f351c1b1a78494de52] Http - POST /auth/login user=svc_smoke role=FUND_STAFF emp=- sid=90405741
2026-07-13T12:00:00.114Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=811MB threads=45 queue=0
2026-07-13T12:00:00.142Z qa-app-02 INFO  [f74e1d41681d88f351c1b1a78494de52] Auth - session opened user=svc_smoke role=FUND_STAFF emp=- sid=90405741 idleLimit=30m
2026-07-13T12:00:00.285Z qa-app-02 INFO  [f74e1d41681d88f351c1b1a78494de52] Http - 200 in 285ms
2026-07-13T12:00:01.300Z qa-app-02 INFO  [5c8e68726ad71d330b8dfe93d3b11821] Http - GET /api/v2/dashboard user=svc_smoke role=FUND_STAFF emp=- sid=90405741
2026-07-13T12:00:01.585Z qa-app-02 INFO  [5c8e68726ad71d330b8dfe93d3b11821] Http - 200 in 285ms
2026-07-13T12:00:02.257Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=836MB threads=45 queue=0
2026-07-13T12:00:03.000Z qa-app-02 INFO  [4cc0432f4ec22e4de31bfa1fc4afd7b1] Http - GET /api/v2/rates?workMonth=2026-06 user=svc_smoke role=FUND_STAFF emp=- sid=90405741
2026-07-13T12:00:03.108Z qa-app-02 INFO  [4cc0432f4ec22e4de31bfa1fc4afd7b1] Http - 200 in 108ms
2026-07-13T12:05:00.468Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=710MB threads=62 queue=0
2026-07-13T12:05:02.830Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=678MB threads=56 queue=0
2026-07-13T12:10:00.685Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=789MB threads=66 queue=0
2026-07-13T12:10:02.326Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=639MB threads=60 queue=0
2026-07-13T12:15:00.144Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=728MB threads=40 queue=0
2026-07-13T12:15:02.236Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=827MB threads=53 queue=0
2026-07-13T12:20:00.322Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=618MB threads=54 queue=0
2026-07-13T12:20:02.888Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=864MB threads=60 queue=0
2026-07-13T12:25:00.712Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=863MB threads=58 queue=0
2026-07-13T12:25:02.428Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=673MB threads=54 queue=0
2026-07-13T12:30:00.000Z qa-app-01 INFO  [2611fd7ede10022c342baee0924b2001] Http - POST /auth/login user=svc_smoke role=FUND_STAFF emp=- sid=c8462f5d
2026-07-13T12:30:00.151Z qa-app-01 INFO  [2611fd7ede10022c342baee0924b2001] Auth - session opened user=svc_smoke role=FUND_STAFF emp=- sid=c8462f5d idleLimit=30m
2026-07-13T12:30:00.302Z qa-app-01 INFO  [2611fd7ede10022c342baee0924b2001] Http - 200 in 302ms
2026-07-13T12:30:00.450Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=832MB threads=71 queue=0
2026-07-13T12:30:01.300Z qa-app-01 INFO  [5ccac524ab82a825f47412e324852be6] Http - GET /api/v2/dashboard user=svc_smoke role=FUND_STAFF emp=- sid=c8462f5d
2026-07-13T12:30:01.476Z qa-app-01 INFO  [5ccac524ab82a825f47412e324852be6] Http - 200 in 176ms
2026-07-13T12:30:02.989Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=674MB threads=53 queue=0
2026-07-13T12:30:03.000Z qa-app-01 INFO  [20dbf9f65955450c26e946ad47e64671] Http - GET /api/v2/rates?workMonth=2026-06 user=svc_smoke role=FUND_STAFF emp=- sid=c8462f5d
2026-07-13T12:30:03.367Z qa-app-01 INFO  [20dbf9f65955450c26e946ad47e64671] Http - 200 in 367ms
2026-07-13T12:35:00.289Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=718MB threads=50 queue=0
2026-07-13T12:35:02.110Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=678MB threads=40 queue=0
2026-07-13T12:40:00.388Z qa-app-01 INFO  [-] Heartbeat - ok workingSet=864MB threads=67 queue=0
2026-07-13T12:40:02.560Z qa-app-02 INFO  [-] Heartbeat - ok workingSet=835MB threads=52 queue=0

… (the rest is in the original file)
```

## replay\_R3\_lines\_640.csv

[Open the file](inputs/replay_R3_lines_640.csv) · CSV table, 281 KB

| remit\_no | line | member\_no | class | hours | hw | pen | ann | app | vac |
|---|---|---|---|---|---|---|---|---|---|
| P26-014206 | 1 | M814233 | J | 40 | 526.00 | 410.00 | 294.00 | 42.00 | 160.00 |
| P26-014206 | 2 | M763828 | J | 152 | 1998.80 | 1558.00 | 1117.20 | 159.60 | 608.00 |
| P26-014206 | 3 | M839204 | P1 | 160 | 2104.00 | 902.40 | 646.40 | 168.00 | 640.00 |
| P26-014206 | 4 | M892749 | J | 168 | 2209.20 | 1722.00 | 1234.80 | 176.40 | 672.00 |
| P26-014206 | 5 | M629683 | P1 | 80 | 1052.00 | 451.20 | 323.20 | 84.00 | 320.00 |
| P26-014206 | 6 | M878491 | J | 136 | 1788.40 | 1394.00 | 999.60 | 142.80 | 544.00 |
| P26-014206 | 7 | M516380 | J | 160 | 2104.00 | 1640.00 | 1176.00 | 168.00 | 640.00 |
| P26-014206 | 8 | M201005 | J | 120 | 1578.00 | 1230.00 | 882.00 | 126.00 | 480.00 |
| P26-014206 | 9 | M403568 | P3 | 168 | 2209.20 | 1463.28 | 1050.00 | 176.40 | 672.00 |
| P26-014206 | 10 | M875980 | P2 | 152 | 1998.80 | 1091.36 | 782.80 | 159.60 | 608.00 |
| P26-014206 | 11 | M390845 | J | 96 | 1262.40 | 984.00 | 705.60 | 100.80 | 384.00 |
| P26-014206 | 12 | M472115 | J | 40 | 526.00 | 410.00 | 294.00 | 42.00 | 160.00 |
| P26-014206 | 13 | M604586 | J | 144 | 1893.60 | 1476.00 | 1058.40 | 151.20 | 576.00 |
| P26-014206 | 14 | M241324 | P2 | 40 | 526.00 | 287.20 | 206.00 | 42.00 | 160.00 |
| P26-014206 | 15 | M613202 | J | 160 | 2104.00 | 1640.00 | 1176.00 | 168.00 | 640.00 |
| P26-014206 | 16 | M140346 | J | 96 | 1262.40 | 984.00 | 705.60 | 100.80 | 384.00 |
| P26-014206 | 17 | M574515 | J | 120 | 1578.00 | 1230.00 | 882.00 | 126.00 | 480.00 |
| P26-014206 | 18 | M112781 | J | 168 | 2209.20 | 1722.00 | 1234.80 | 176.40 | 672.00 |
| P26-014206 | 19 | M555338 | P3 | 96 | 1262.40 | 836.16 | 600.00 | 100.80 | 384.00 |
| P26-014210 | 1 | M129048 | J | 168 | 1982.40 | 1569.12 | 1031.52 | 134.40 | 504.00 |
| P26-014210 | 2 | M717064 | J | 168 | 1982.40 | 1569.12 | 1031.52 | 134.40 | 504.00 |
| P26-014210 | 3 | M389923 | J | 96 | 1132.80 | 896.64 | 589.44 | 76.80 | 288.00 |
| P26-014210 | 4 | M860028 | J | 120 | 1416.00 | 1120.80 | 736.80 | 96.00 | 360.00 |
| P26-014210 | 5 | M356244 | J | 176 | 2076.80 | 1643.84 | 1080.64 | 140.80 | 528.00 |
| P26-014210 | 6 | M280838 | J | 160 | 1888.00 | 1494.40 | 982.40 | 128.00 | 480.00 |
| P26-014211 | 1 | M887899 | P2 | 96.5 | 1215.90 | 766.21 | 441.97 | 86.85 | 337.75 |
| P26-014211 | 2 | M375887 | J | 176 | 2217.60 | 1995.84 | 1151.04 | 158.40 | 616.00 |
| P26-014211 | 3 | M883918 | J | 136 | 1713.60 | 1542.24 | 889.44 | 122.40 | 476.00 |
| P26-014211 | 4 | M844498 | J | 120.5 | 1518.30 | 1366.47 | 788.07 | 108.45 | 421.75 |
| P26-014211 | 5 | M626695 | J | 152 | 1915.20 | 1723.68 | 994.08 | 136.80 | 532.00 |
| P26-014213 | 1 | M628252 | J | 160 | 2144.00 | 1944.00 | 1288.00 | 152.00 | 600.00 |
| P26-014213 | 2 | M330665 | J | 136 | 1822.40 | 1652.40 | 1094.80 | 129.20 | 510.00 |
| P26-014213 | 3 | M199110 | J | 168.5 | 2257.90 | 2047.28 | 1356.42 | 160.08 | 631.88 |
| P26-014213 | 4 | M523082 | J | 144.5 | 1936.30 | 1755.68 | 1163.22 | 137.28 | 541.88 |
| P26-014213 | 5 | M750876 | J | 120 | 1608.00 | 1458.00 | 966.00 | 114.00 | 450.00 |
| P26-014213 | 6 | M253061 | J | 128 | 1715.20 | 1555.20 | 1030.40 | 121.60 | 480.00 |
| P26-014213 | 7 | M868297 | J | 40 | 536.00 | 486.00 | 322.00 | 38.00 | 150.00 |
| P26-014213 | 8 | M397665 | J | 96 | 1286.40 | 1166.40 | 772.80 | 91.20 | 360.00 |
| P26-014213 | 9 | M974378 | J | 160.5 | 2150.70 | 1950.08 | 1292.02 | 152.48 | 601.88 |
| P26-014213 | 10 | M410619 | J | 160.5 | 2150.70 | 1950.08 | 1292.02 | 152.48 | 601.88 |
| P26-014213 | 11 | M474784 | J | 80 | 1072.00 | 972.00 | 644.00 | 76.00 | 300.00 |
| P26-014213 | 12 | M639731 | J | 152 | 2036.80 | 1846.80 | 1223.60 | 144.40 | 570.00 |
| P26-014213 | 13 | M737837 | J | 160.5 | 2150.70 | 1950.08 | 1292.02 | 152.48 | 601.88 |
| P26-014213 | 14 | M388689 | J | 160 | 2144.00 | 1944.00 | 1288.00 | 152.00 | 600.00 |
| P26-014214 | 1 | M975894 | J | 168 | 2251.20 | 2041.20 | 1352.40 | 159.60 | 630.00 |
| P26-014214 | 2 | M748256 | J | 168 | 2251.20 | 2041.20 | 1352.40 | 159.60 | 630.00 |
| P26-014214 | 3 | M558841 | J | 168 | 2251.20 | 2041.20 | 1352.40 | 159.60 | 630.00 |
| P26-014214 | 4 | M858585 | J | 152 | 2036.80 | 1846.80 | 1223.60 | 144.40 | 570.00 |
| P26-014214 | 5 | M965656 | J | 80 | 1072.00 | 972.00 | 644.00 | 76.00 | 300.00 |
| P26-014214 | 6 | M106487 | J | 40 | 536.00 | 486.00 | 322.00 | 38.00 | 150.00 |
| P26-014214 | 7 | M364246 | J | 136 | 1822.40 | 1652.40 | 1094.80 | 129.20 | 510.00 |
| P26-014214 | 8 | M275030 | J | 144 | 1929.60 | 1749.60 | 1159.20 | 136.80 | 540.00 |
| P26-014214 | 9 | M970849 | J | 160 | 2144.00 | 1944.00 | 1288.00 | 152.00 | 600.00 |
| P26-014214 | 10 | M870046 | J | 96 | 1286.40 | 1166.40 | 772.80 | 91.20 | 360.00 |
| P26-014217 | 1 | M985055 | J | 168 | 2116.80 | 1905.12 | 1098.72 | 151.20 | 588.00 |
| P26-014217 | 2 | M266960 | P2 | 96 | 1209.60 | 762.24 | 439.68 | 86.40 | 336.00 |
| P26-014217 | 3 | M147483 | P1 | 120 | 1512.00 | 748.80 | 432.00 | 108.00 | 420.00 |
| P26-014217 | 4 | M755391 | J | 136 | 1713.60 | 1542.24 | 889.44 | 122.40 | 476.00 |
| P26-014217 | 5 | M496737 | J | 168 | 2116.80 | 1905.12 | 1098.72 | 151.20 | 588.00 |

… (4,346 more rows in the original file)

## replay\_R3\_remittances.csv

[Open the file](inputs/replay_R3_remittances.csv) · CSV table, 61 KB

| remit\_no | employer\_no | employer\_name | agreement | work\_month | received\_at\_utc | lines | hours | credit\_memo | gross\_632 | line\_total\_640 | control\_total\_640 | received\_date\_632 | received\_date\_640 | ld\_632 | ld\_640 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P26-014206 | 00439 | Midtown Electric Co. | A01 | 2025-12 | 2026-01-06T12:05:22Z | 19 | 2296 | 0.00 | 78578.32 | 78587.20 | 78587.20 | 2026-01-06 | 2026-01-06 | 0.00 | 0.00 |
| P26-014210 | 00234 | Kowalczyk Sheet Metal | A03 | 2025-12 | 2026-01-06T14:39:22Z | 6 | 888 | 0.00 | 27599.04 | 27599.04 | 27599.04 | 2026-01-06 | 2026-01-06 | 0.00 | 0.00 |
| P26-014211 | 00645 | Vernor Plumbing &amp; Heating | A02 | 2025-12 | 2026-01-07T01:08:13Z | 5 | 681.0 | 0.00 | 23234.12 | 23236.04 | 23236.04 | 2026-01-06 | 2026-01-07 | 0.00 | 0.00 |
| P26-014213 | 00451 | Gratiot Steel Erectors | A04 | 2025-12 | 2026-01-07T16:02:16Z | 14 | 1866.5 | 0.00 | 71487.05 | 71487.00 | 71487.05 | 2026-01-07 | 2026-01-07 | 0.00 | 0.00 |
| P26-014214 | 00595 | Trumbull Iron Works | A04 | 2025-12 | 2026-01-07T21:07:21Z | 10 | 1312 | 0.00 | 50249.60 | 50249.60 | 50249.60 | 2026-01-07 | 2026-01-07 | 0.00 | 0.00 |
| P26-014217 | 00210 | Telegraph Plumbing &amp; Heating | A02 | 2025-12 | 2026-01-08T13:35:34Z | 10 | 1256 | 0.00 | 40948.96 | 40957.76 | 40957.76 | 2026-01-08 | 2026-01-08 | 0.00 | 0.00 |
| P26-014218 | 00612 | Schaefer Rigging &amp; Steel | A04 | 2025-12 | 2026-01-08T15:21:41Z | 12 | 1608 | 0.00 | 61586.40 | 61586.40 | 61586.40 | 2026-01-08 | 2026-01-08 | 0.00 | 0.00 |
| P26-014219 | 00320 | Rouge Electrical Contractors | A01 | 2025-12 | 2026-01-08T19:13:39Z | 11 | 1152 | 0.00 | 41241.60 | 41241.60 | 41241.60 | 2026-01-08 | 2026-01-08 | 0.00 | 0.00 |
| P26-014220 | 00325 | Dequindre Electrical Contractors | A01 | 2025-12 | 2026-01-08T23:32:53Z | 13 | 1553.0 | 0.00 | 55597.44 | 55597.40 | 55597.44 | 2026-01-08 | 2026-01-08 | 0.00 | 0.00 |
| P26-014224 | 00158 | Schaefer Mechanical | A02 | 2025-12 | 2026-01-08T23:42:12Z | 6 | 864 | 0.00 | 29275.52 | 29278.72 | 29278.72 | 2026-01-08 | 2026-01-08 | 0.00 | 0.00 |
| P26-014226 | 00383 | Delray Electrical Contractors | A01 | 2025-12 | 2026-01-09T12:52:22Z | 4 | 440.5 | 0.00 | 15769.92 | 15769.90 | 15769.92 | 2026-01-09 | 2026-01-09 | 0.00 | 0.00 |
| P26-014228 | 00373 | Delray Iron Works | A04 | 2025-12 | 2026-01-09T16:15:29Z | 13 | 1897.5 | 0.00 | 72674.31 | 72674.28 | 72674.31 | 2026-01-09 | 2026-01-09 | 0.00 | 0.00 |
| P26-014231 | 00407 | Northville Steel Erectors | A04 | 2025-12 | 2026-01-09T21:52:20Z | 9 | 1248.5 | 0.00 | 44441.64 | 44448.12 | 44448.13 | 2026-01-09 | 2026-01-09 | 0.00 | 0.00 |
| P26-014235 | 00472 | Rouge Electric Co. | A01 | 2025-12 | 2026-01-09T23:54:08Z | 8 | 968 | 0.00 | 33405.12 | 33409.84 | 33409.84 | 2026-01-09 | 2026-01-09 | 0.00 | 0.00 |
| P26-014239 | 00166 | Lakeshore Steel Erectors | A04 | 2025-12 | 2026-01-10T02:52:07Z | 10 | 1344 | 0.00 | 48731.68 | 48736.08 | 48736.08 | 2026-01-09 | 2026-01-10 | 0.00 | 0.00 |
| P26-014241 | 00194 | Poletown Rigging &amp; Steel | A04 | 2025-12 | 2026-01-10T03:56:15Z | 15 | 2058.5 | 0.00 | 75341.13 | 75347.18 | 75347.22 | 2026-01-09 | 2026-01-10 | 0.00 | 0.00 |
| P26-014243 | 00425 | Northville Plumbing &amp; Heating | A02 | 2025-12 | 2026-01-10T15:09:10Z | 13 | 1800 | 0.00 | 61664.00 | 61669.12 | 61669.12 | 2026-01-10 | 2026-01-10 | 0.00 | 0.00 |
| P26-014247 | 00287 | Telegraph Electric Co. | A01 | 2025-12 | 2026-01-10T17:37:18Z | 10 | 1312.5 | 0.00 | 46987.52 | 46987.50 | 46987.52 | 2026-01-10 | 2026-01-10 | 0.00 | 0.00 |
| P26-014251 | 00659 | Zug Air Systems | A03 | 2025-12 | 2026-01-10T20:28:47Z | 12 | 1512 | 0.00 | 43599.36 | 43615.04 | 43615.04 | 2026-01-10 | 2026-01-10 | 0.00 | 0.00 |
| P26-014253 | 00130 | Poletown Piping Inc. | A02 | 2025-12 | 2026-01-11T01:47:27Z | 14 | 1920 | 0.00 | 63723.04 | 63732.16 | 63732.16 | 2026-01-10 | 2026-01-11 | 0.00 | 0.00 |
| P26-014255 | 00182 | Midtown Piping Inc. | A02 | 2025-12 | 2026-01-11T17:31:28Z | 8 | 843.0 | 0.00 | 28731.56 | 28736.52 | 28736.52 | 2026-01-11 | 2026-01-11 | 0.00 | 0.00 |
| P26-014257 | 00598 | Michigan Central Electric Co. | A01 | 2025-12 | 2026-01-12T02:20:39Z | 6 | 800.5 | 0.00 | 28657.92 | 28657.90 | 28657.92 | 2026-01-11 | 2026-01-12 | 0.00 | 0.00 |
| P26-014259 | 00207 | Belle River Mechanical | A02 | 2025-12 | 2026-01-12T03:57:39Z | 20 | 2538.5 | 0.00 | 84148.50 | 84162.42 | 84162.42 | 2026-01-11 | 2026-01-12 | 0.00 | 0.00 |
| P26-014262 | 00144 | Fenkell Air Systems | A03 | 2025-12 | 2026-01-12T12:50:51Z | 23 | 3024 | 0.00 | 93985.92 | 93985.92 | 93985.92 | 2026-01-12 | 2026-01-12 | 0.00 | 0.00 |
| P26-014264 | 00303 | Lakeshore Electric Co. | A01 | 2025-12 | 2026-01-12T13:54:21Z | 14 | 1736 | 0.00 | 62148.80 | 62148.80 | 62148.80 | 2026-01-12 | 2026-01-12 | 0.00 | 0.00 |
| P26-014267 | 00213 | Delray Power &amp; Light Services | A01 | 2025-12 | 2026-01-12T16:27:48Z | 14 | 1672 | 0.00 | 58418.24 | 58423.68 | 58423.68 | 2026-01-12 | 2026-01-12 | 0.00 | 0.00 |
| P26-014269 | 00417 | Northville Ductwork LLC | A03 | 2025-12 | 2026-01-12T16:45:49Z | 6 | 945.0 | 0.00 | 27819.04 | 27828.96 | 27828.96 | 2026-01-12 | 2026-01-12 | 0.00 | 0.00 |
| P26-014272 | 00348 | Huber Air Systems | A03 | 2025-12 | 2026-01-12T21:40:35Z | 10 | 1448 | 0.00 | 45003.84 | 45003.84 | 45003.84 | 2026-01-12 | 2026-01-12 | 0.00 | 0.00 |
| P26-014275 | 00538 | Livernois Sheet Metal | A03 | 2025-12 | 2026-01-13T12:46:11Z | 4 | 464 | 0.00 | 14421.12 | 14421.12 | 14421.12 | 2026-01-13 | 2026-01-13 | 0.00 | 0.00 |
| P26-014277 | 00515 | Northville Rigging &amp; Steel | A04 | 2025-12 | 2026-01-13T16:15:31Z | 11 | 1680 | 0.00 | 62813.60 | 62818.64 | 62818.64 | 2026-01-13 | 2026-01-13 | 0.00 | 0.00 |
| P26-014280 | 00117 | Delray Mechanical | A02 | 2025-12 | 2026-01-13T17:43:12Z | 11 | 1704 | 0.00 | 59435.52 | 59435.52 | 59435.52 | 2026-01-13 | 2026-01-13 | 0.00 | 0.00 |
| P26-014281 | 00114 | Kowalczyk Power &amp; Light Services | A01 | 2025-12 | 2026-01-13T23:47:50Z | 11 | 1225.5 | 363.25 | 42540.72 | 42542.34 | 42542.40 | 2026-01-13 | 2026-01-13 | 0.00 | 0.00 |
| P26-014283 | 00169 | Hamtramck Ductwork LLC | A03 | 2025-12 | 2026-01-14T14:26:07Z | 10 | 1472 | 557.50 | 41185.76 | 41202.56 | 41202.56 | 2026-01-14 | 2026-01-14 | 0.00 | 0.00 |
| P26-014285 | 00560 | Hamtramck Plumbing &amp; Heating | A02 | 2025-12 | 2026-01-14T16:23:02Z | 12 | 1656 | 0.00 | 57761.28 | 57761.28 | 57761.28 | 2026-01-14 | 2026-01-14 | 0.00 | 0.00 |
| P26-014289 | 00484 | Belle River Air Systems | A03 | 2025-12 | 2026-01-14T20:57:47Z | 17 | 2408 | 0.00 | 74840.64 | 74840.64 | 74840.64 | 2026-01-14 | 2026-01-14 | 0.00 | 0.00 |
| P26-014292 | 00508 | Vernor Piping Inc. | A02 | 2025-12 | 2026-01-15T03:49:23Z | 7 | 760 | 0.00 | 26508.80 | 26508.80 | 26508.80 | 2026-01-14 | 2026-01-15 | 0.00 | 0.00 |
| P26-014295 | 00300 | Delray Sheet Metal | A03 | 2025-12 | 2026-01-15T03:59:08Z | 9 | 1152 | 0.00 | 33961.44 | 33966.72 | 33966.72 | 2026-01-14 | 2026-01-15 | 0.00 | 0.00 |
| P26-014296 | 00460 | Boulevard Ductwork LLC | A03 | 2025-12 | 2026-01-15T12:15:19Z | 11 | 1593.5 | 0.00 | 49525.98 | 49525.98 | 49525.98 | 2026-01-15 | 2026-01-15 | 0.00 | 0.00 |
| P26-014298 | 00626 | Midtown Electrical Contractors | A01 | 2025-12 | 2026-01-15T12:19:56Z | 7 | 848 | 0.00 | 30358.40 | 30358.40 | 30358.40 | 2026-01-15 | 2026-01-15 | 0.00 | 0.00 |
| P26-014302 | 00223 | Belle River Electrical Contractors | A01 | 2025-12 | 2026-01-15T12:37:58Z | 20 | 2816 | 0.00 | 100812.80 | 100812.80 | 100812.80 | 2026-01-15 | 2026-01-15 | 0.00 | 0.00 |
| P26-014306 | 00396 | Belle River Iron Works | A04 | 2025-12 | 2026-01-15T13:03:02Z | 23 | 3268.5 | 0.00 | 122604.68 | 122613.10 | 122613.18 | 2026-01-15 | 2026-01-15 | 0.00 | 0.00 |
| P26-014308 | 00619 | Trumbull Mechanical | A02 | 2025-12 | 2026-01-15T14:59:30Z | 14 | 1640 | 0.00 | 57203.20 | 57203.20 | 57203.20 | 2026-01-15 | 2026-01-15 | 0.00 | 0.00 |
| P26-014310 | 00584 | Romulus Steel Erectors | A04 | 2025-12 | 2026-01-15T17:58:28Z | 9 | 1432 | 0.00 | 54845.60 | 54845.60 | 54845.60 | 2026-01-15 | 2026-01-15 | 0.00 | 0.00 |
| P26-014313 | 00668 | Midtown Power &amp; Light Services | A01 | 2025-12 | 2026-01-15T18:19:20Z | 11 | 1682.5 | 0.00 | 60233.60 | 60233.50 | 60233.60 | 2026-01-15 | 2026-01-15 | 0.00 | 0.00 |
| P26-014316 | 00308 | Gratiot Electrical Contractors | A01 | 2025-12 | 2026-01-15T18:25:20Z | 20 | 2676.0 | 0.00 | 93724.35 | 93727.08 | 93727.23 | 2026-01-15 | 2026-01-15 | 0.00 | 0.00 |
| P26-014317 | 00341 | Vernor Electrical Contractors | A01 | 2025-12 | 2026-01-15T19:19:59Z | 13 | 1770.5 | 0.00 | 63384.00 | 63383.90 | 63384.00 | 2026-01-15 | 2026-01-15 | 0.00 | 0.00 |
| P26-014318 | 00498 | Harper Power &amp; Light Services | A01 | 2025-12 | 2026-01-15T19:54:03Z | 11 | 1321.0 | 0.00 | 44012.88 | 44021.88 | 44021.92 | 2026-01-15 | 2026-01-15 | 0.00 | 0.00 |
| P26-014322 | 00455 | Livernois Plumbing &amp; Heating | A02 | 2025-12 | 2026-01-15T20:24:18Z | 9 | 1137.5 | 0.00 | 37308.00 | 37317.60 | 37317.60 | 2026-01-15 | 2026-01-15 | 0.00 | 0.00 |
| P26-014324 | 00134 | Ecorse Ductwork LLC | A03 | 2025-12 | 2026-01-16T00:11:17Z | 14 | 2009.0 | 0.00 | 58343.08 | 58356.52 | 58356.52 | 2026-01-15 | 2026-01-16 | 0.00 | 5835.65 |
| P26-014327 | 00203 | Woodmere Mechanical | A02 | 2025-12 | 2026-01-16T00:46:17Z | 21 | 3040 | 0.00 | 100069.92 | 100096.32 | 100096.32 | 2026-01-15 | 2026-01-16 | 0.00 | 10009.63 |
| P26-014330 | 00247 | Lakeshore Plumbing &amp; Heating | A02 | 2025-12 | 2026-01-16T01:27:39Z | 12 | 1368 | 0.00 | 47715.84 | 47715.84 | 47715.84 | 2026-01-15 | 2026-01-16 | 0.00 | 4771.58 |
| P26-014331 | 00524 | Gratiot Ductwork LLC | A03 | 2025-12 | 2026-01-16T03:04:37Z | 6 | 664 | 0.00 | 20637.12 | 20637.12 | 20637.12 | 2026-01-15 | 2026-01-16 | 0.00 | 2063.71 |
| P26-014332 | 00547 | Great Plains Plumbing &amp; Heating | A02 | 2025-12 | 2026-01-16T03:23:10Z | 7 | 864.5 | 0.00 | 30153.76 | 30153.76 | 30153.76 | 2026-01-15 | 2026-01-16 | 0.00 | 3015.38 |
| P26-014333 | 00273 | Trumbull Electrical Contractors | A01 | 2025-12 | 2026-01-19T13:58:52Z | 18 | 2434.5 | 176.00 | 82855.34 | 82865.10 | 82865.19 | 2026-01-19 | 2026-01-19 | 8267.93 | 8268.92 |
| P26-014335 | 00414 | Ecorse Steel Erectors | A04 | 2025-12 | 2026-01-25T21:20:28Z | 16 | 2264 | 0.00 | 81272.08 | 81281.84 | 81281.84 | 2026-01-25 | 2026-01-25 | 8127.21 | 8128.18 |
| P26-014339 | 00331 | Livernois Rigging &amp; Steel | A04 | 2025-12 | 2026-01-28T03:51:26Z | 21 | 2804.0 | 242.50 | 107393.36 | 107393.28 | 107393.36 | 2026-01-27 | 2026-01-28 | 10715.09 | 10715.09 |
| P26-014343 | 00360 | Harper Electric Co. | A01 | 2025-12 | 2026-02-03T12:46:32Z | 19 | 2748.0 | 0.00 | 94458.82 | 94467.57 | 94467.71 | 2026-02-03 | 2026-02-03 | 9445.88 | 9446.77 |
| P26-014345 | 00634 | Northville Electric Co. | A01 | 2025-12 | 2026-02-03T16:49:06Z | 7 | 817.5 | 0.00 | 29266.56 | 29266.50 | 29266.56 | 2026-02-03 | 2026-02-03 | 2926.66 | 2926.66 |
| P26-014346 | 00259 | Romulus Mechanical | A02 | 2025-12 | 2026-02-04T03:09:04Z | 22 | 3181.5 | 0.00 | 103445.52 | 103472.08 | 103472.08 | 2026-02-03 | 2026-02-04 | 10344.55 | 10347.21 |

… (301 more rows and more columns in the original file)
