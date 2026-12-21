# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BAS\_schedule\_rev7.xlsx

[Open the file](inputs/BAS_schedule_rev7.xlsx) · Excel workbook, 13 KB

**Sheet: Tasks**

| BAS Replacement - project schedule, rev 7 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Status date Fri 05/15/26. Maintained by P. Mendez. Baseline = rev 2 (12/05/25). |   |   |   |   |   |   |   |   |
| ID | Task | Owner | Start | Finish | Baseline finish | % done | Pred. | Notes |
| 1 | INITIATE &amp; CONTRACT |   | 2025-10-06 | 2026-05-29 | 2026-03-06 |   |   |   |
| 1.1 | Select platform, Trustees approve | M. Adams | 2025-10-06 | 2025-11-13 | 2025-11-13 | 1 |   |   |
| 1.2 | MSA signed | M. Adams | 2025-11-14 | 2025-11-18 | 2025-11-18 | 1 | 1.1 |   |
| 1.3 | MSA Exhibit D executed | L. Lopez | 2025-12-01 | 2026-05-29 | 2026-03-06 | 0.5 | 1.2 | Redlines with Tessaly legal since 02/19. Moved 3x. |
| 1.4 | Tessaly SOC 2 report received and read | P. Mendez | 2025-12-08 | 2026-01-16 | 2026-01-16 | 1 | 1.2 | Type II, period to 09/30/25. Two low findings, closed. |
| 1.5 | Kickoff | J. Khoury | 2025-12-10 | 2025-12-10 | 2025-12-10 | 1 | 1.2 |   |
| 2 | DESIGN |   | 2025-12-15 | 2026-04-24 | 2026-03-27 |   |   |   |
| 2.1 | Pension rules workshops (4) | C. Espinoza | 2025-12-15 | 2026-01-30 | 2026-01-30 | 1 | 1.5 | Three legacy accrual formulas, 1976 / 1989 / 2004 |
| 2.2 | Contributions &amp; eligibility workshops (5) | O. Gutierrez | 2026-01-05 | 2026-02-13 | 2026-02-06 | 1 | 1.5 |   |
| 2.3 | Annuity rules workshop (2) | C. Espinoza | 2026-01-12 | 2026-01-23 | 2026-01-23 | 1 | 1.5 | Loans, hardship, termination withdrawals |
| 2.4 | Design sign-off | M. Adams | 2026-02-16 | 2026-03-13 | 2026-02-27 | 1 | 2.1,2.2,2.3 |   |
| 2.5 | Configure pension, annuity, contributions | J. Khoury | 2026-02-16 | 2026-04-24 | 2026-03-27 | 1 | 2.4 |   |
| 3 | DATA CONVERSION |   | 2026-02-02 | 2026-09-07 | 2026-09-07 |   |   |   |
| 3.1 | BenTrak extract programs v1 | K. Whitfield | 2026-02-02 | 2026-04-03 | 2026-03-20 | 1 | 2.2 |   |
| 3.2 | Mock 1 (full production extract, all plans) | J. Khoury | 2026-04-06 | 2026-04-10 | 2026-03-27 | 1 | 3.1 |   |
| 3.3 | Mock 2 (full production extract, all plans) | J. Khoury | 2026-05-04 | 2026-05-08 | 2026-04-24 | 1 | 3.2 | Incl. paid re-run of contributions load |
| 3.4 | Mock 3 extract programs v3 | K. Whitfield | 2026-07-13 | 2026-07-17 | 2026-07-10 | 0 | 3.3 | 16 h |
| 3.5 | Mock 3 - dress rehearsal (full production extract) | J. Khoury | 2026-07-20 | 2026-07-29 | 2026-07-17 | 0 | 3.4 |   |
| 3.6 | Mock 3 results reviewed | O. Gutierrez | 2026-07-30 | 2026-07-31 | 2026-07-24 | 0 | 3.5 |   |
| 3.7 | Source data correction (MSA Ex. B item 3) | O. Gutierrez | 2026-04-13 | 2026-08-21 | 2026-04-30 | 0.15 | 3.2 | April 30 level not reached. Working it every day. |
| 3.8 | Member letters for missing documents | F. Watkins | 2026-06-08 | 2026-08-14 | 2026-05-15 | 0 | 3.7 | Letter drafted, not mailed |
| 3.9 | Final extract | K. Whitfield | 2026-09-04 | 2026-09-05 | 2026-09-05 | 0 | 7.1 |   |
| 4 | INTERFACES |   | 2026-03-02 | 2026-07-31 | 2026-06-26 |   |   |   |
| 4.1 | Eligibility file to medical claims TPA | P. Mendez | 2026-03-02 | 2026-06-26 | 2026-05-29 | 0.6 | 2.5 | Weekly full file. TPA test slot confirmed 06/22 |
| 4.2 | Eligibility file to pharmacy manager | P. Mendez | 2026-04-06 | 2026-07-10 | 2026-06-12 | 0.35 | 2.5 |   |
| 4.3 | Pension ACH file to bank | J. Hoffman | 2026-05-18 | 2026-07-24 | 2026-06-26 | 0 | 2.5 | Bank test window is 5 business days |
| 4.4 | Annuity recordkeeper balance feed | C. Espinoza | 2026-04-20 | 2026-07-17 | 2026-06-19 | 0.2 | 2.5 |   |
| 4.5 | General ledger export | J. Hoffman | 2026-06-01 | 2026-07-31 | 2026-06-26 | 0 | 2.5 |   |
| 4.6 | SFTP keys and firewall rules | P. Mendez | 2026-04-13 | 2026-05-08 | 2026-05-08 | 1 | 1.4 |   |
| 5 | TEST |   | 2026-06-15 | 2026-08-21 | 2026-08-07 |   |   |   |
| 5.1 | UAT environment refresh from full production extract | K. Whitfield | 2026-06-15 | 2026-06-17 | 2026-06-03 | 0 | 3.3 | Delivered to Tessaly SFTP Mon 06/15 |
| 5.2 | UAT cycle 1 - pension &amp; annuity | C. Espinoza | 2026-06-22 | 2026-07-10 | 2026-06-26 | 0 | 5.1 |   |
| 5.3 | UAT cycle 1 - contributions &amp; eligibility | O. Gutierrez | 2026-06-22 | 2026-07-10 | 2026-06-26 | 0 | 5.1 |   |
| 5.4 | Defect fix and retest | J. Khoury | 2026-07-06 | 2026-07-31 | 2026-07-17 | 0 | 5.2,5.3 |   |
| 5.5 | UAT cycle 2 - pension &amp; annuity | C. Espinoza | 2026-08-03 | 2026-08-21 | 2026-08-07 | 0 | 3.6,5.4 | On Mock 3 data |
| 5.6 | UAT cycle 2 - contributions &amp; eligibility | O. Gutierrez | 2026-08-03 | 2026-08-21 | 2026-08-07 | 0 | 3.6,5.4 | On Mock 3 data |
| 5.7 | Access roles reviewed | P. Mendez | 2026-07-27 | 2026-08-07 | 2026-07-31 | 0 | 5.4 |   |
| 6 | PEOPLE |   | 2026-06-08 | 2026-09-18 | 2026-09-11 |   |   |   |
| 6.1 | Employer portal registration (164 employers) | F. Watkins | 2026-06-08 | 2026-09-04 | 2026-08-28 | 0 |   | 82 have replied to the first email |
| 6.2 | Staff training, 4 groups | J. Khoury | 2026-08-10 | 2026-08-27 | 2026-08-21 | 0 | 5.4 | 31 staff |
| 6.3 | Write member notice for website and lobby | F. Watkins | 2026-08-17 | 2026-08-21 | 2026-08-21 | 0 |   |   |
| 6.4 | Phone script and extra phone cover | F. Watkins | 2026-08-24 | 2026-09-18 | 2026-09-11 | 0 | 6.3 |   |
| 7 | CUTOVER |   | 2026-08-21 | 2026-10-09 | 2026-10-09 |   |   |   |
| 7.1 | Go / no-go meeting | M. Adams | 2026-08-21 | 2026-08-21 | 2026-08-21 | 0 | 5.5,5.6,3.7 |   |
| 7.2 | Annuity loans and withdrawals stop | C. Espinoza | 2026-08-27 | 2026-08-27 | 2026-08-27 | 0 | 7.1 | Per runbook |
| 7.3 | September pension file to bank (from BenTrak) | C. Espinoza | 2026-08-28 | 2026-08-28 | 2026-08-28 | 0 |   |   |
| 7.4 | Cutover weekend | J. Khoury | 2026-09-04 | 2026-09-07 | 2026-09-07 | 0 | 7.1,3.9 | Labor Day weekend |
| 7.5 | GO-LIVE | M. Adams | 2026-09-08 | 2026-09-08 | 2026-09-08 | 0 | 7.4 |   |
| 7.6 | Annuity loans and withdrawals reopen | C. Espinoza | 2026-09-15 | 2026-09-15 | 2026-09-15 | 0 | 7.5 |   |
| 7.7 | First pension payroll on Tessaly (for 10/01) | C. Espinoza | 2026-09-21 | 2026-09-29 | 2026-09-29 | 0 | 7.5 | File to bank 09/29 |
| 7.8 | BenTrak off, Harborline ends | P. Mendez | 2026-09-30 | 2026-09-30 | 2026-09-30 | 0 | 7.7 |   |
| 7.9 | Close-out report | M. Adams | 2026-10-01 | 2026-10-09 | 2026-10-09 | 0 | 7.8 |   |

**Sheet: Planned hours**

| Planned project hours by week, Fund Office staff (rev 7) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Week beginning Monday. Includes only tasks already in the schedule. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Person | Task | What | 2026-06-01 | 2026-06-08 | 2026-06-15 | 2026-06-22 | 2026-06-29 | 2026-07-06 | 2026-07-13 | 2026-07-20 | 2026-07-27 | 2026-08-03 | 2026-08-10 | 2026-08-17 | 2026-08-24 |
| K. Whitfield | 3.x | Defect fixes to extract programs | 14 | 12 |   | 8 | 8 |   |   |   | 4 | 2 |   |   |   |
| K. Whitfield | 3.4 | Mock 3 extract programs v3 |   |   |   |   |   |   | 16 |   |   |   |   |   |   |
| K. Whitfield | 3.5 | Mock 3 run and support |   |   |   |   |   |   |   | 20 | 12 |   |   |   |   |
| K. Whitfield | 5.1 | UAT refresh |   | 2 | 18 |   |   |   |   |   |   |   |   |   |   |
| K. Whitfield | 5.2-5.6 | UAT questions |   |   |   | 4 | 4 |   |   |   |   | 8 | 12 | 14 |   |
| K. Whitfield | 3.9/7.x | Cutover prep, final extract, after-care |   |   |   |   |   |   |   |   |   |   |   |   | 20 |
| O. Gutierrez | 3.7 | Source data correction - review and sign-off | 8 | 8 | 8 | 4 | 4 | 8 | 10 | 10 | 10 |   |   |   |   |
| O. Gutierrez | 5.3 | UAT cycle 1 |   |   |   | 10 | 10 | 6 |   |   |   |   |   |   |   |
| O. Gutierrez | 5.6 | UAT cycle 2 |   |   |   |   |   |   |   |   |   | 14 | 14 | 14 |   |
| O. Gutierrez | 6.2/7.x | Training and cutover |   |   |   |   |   |   |   |   |   |   |   |   | 10 |
| C. Espinoza | 5.2 | UAT cycle 1 | 2 | 2 | 4 | 10 | 10 | 6 | 2 | 2 | 2 |   |   |   |   |
| C. Espinoza | 5.5 | UAT cycle 2 |   |   |   |   |   |   |   |   |   | 12 | 12 | 12 |   |
| C. Espinoza | 6.2/7.x | Training and cutover |   |   |   |   |   |   |   |   |   |   |   |   | 10 |
| P. Mendez | 4.x | Interfaces, access, network | 14 | 14 | 12 | 16 | 12 | 12 | 8 | 8 | 10 | 10 | 8 | 6 |   |
| P. Mendez | 7.x | Cutover |   |   |   |   |   |   |   |   |   |   |   |   | 12 |
| F. Watkins | 3.8/6.x | Member letters, portal sign-ups, notices | 2 | 4 | 4 | 4 | 4 | 3 | 3 | 3 | 3 | 3 | 4 | 4 | 8 |
| J. Hoffman | 4.3/4.5 | Bank file and GL export | 2 | 2 | 4 | 4 | 4 | 6 | 6 | 6 | 6 | 2 | 2 | 2 | 4 |

… (more columns in the original file)

**Sheet: Availability**

| Hours a week each person can give the project |   |   |   |
|---|---|---|---|
| Agreed with M. Adams 04/27/26. After regular duties. Leave is on the office calendar, not netted here. |   |   |   |
| Person | Regular role | Hours / week | Note |
| K. Whitfield | Senior programmer/analyst (BenTrak) | 20 | Only person who maintains BenTrak. Keeps nightly jobs and monthly pension run going in the other half of the week. |
| O. Gutierrez | Contributions &amp; eligibility supervisor | 14 | 4 h/week in the two weeks of a quarterly eligibility run. |
| C. Espinoza | Pension &amp; annuity manager | 12 |   |
| P. Mendez | Network &amp; systems administrator | 18 |   |
| F. Watkins | Member services manager | 12 | July and August are the slow months on the phones. |
| J. Hoffman | Controller | 6 | Less during audit close-out. |

## FP-14\_Project\_Risk\_Policy.pdf

[Open the file](inputs/FP-14_Project_Risk_Policy.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
FP-14  Project Risk Policy  12/12/2024
Page 1
Project Risk Policy
Local 317 Benefit Funds  |  FP-14  |  Adopted by the Trustees December 12, 2024  |  Owner: Fund
Administrator
1. Purpose
This policy applies to any project the Funds expect to cost more than $100,000, or that touches how
benefits are determined or paid. It sets out how risks are rated, who may accept them and how
contingency money is used.
2. Who does what
The project manager keeps the risk register and recommends responses. Each risk has one owner, a
named member of the Fund Office staff. Vendors may carry out actions but do not own risks. The
Administrator approves the register. The Trustees decide anything Section 6 or 7 reserves to them.
3. Rating
Rate each risk as it stands today and again as it will stand once the responses are in place. Use the
highest impact that applies in any column. Score = likelihood x impact.
Level
Likelihood
Chance of happening before project close
1
Rare
Under 10%
2
Unlikely
10% to 25%
3
Possible
Over 25% to 50%
4
Likely
Over 50% to 75%
5
Almost certain
Over 75%
Level
Cost
Delay to
go-live
Members and employers
Legal and regulatory
1
Under $5,000
Under 1 week
Handful inconvenienced
None
2
$5,000 to
$20,000
1 to 2 weeks
Complaints, fixed in a day or
two
Internal correction
3
Over $20,000 to
$50,000
Over 2 to 6
weeks
A group of members waits
more than a week
Late or amended filing
4
Over $50,000 to
$100,000
Over 6 to 12
weeks
Coverage wrongly denied, or
annuity money late for many
Notice to members or an
agency
5
Over $100,000
Over 12 weeks
Monthly pensions late, missed
or wrong
Penalty, or breach of
fiduciary duty
Score
Rating
What is required
1 to 5
Low
Owner watches it
6 to 11
Moderate
Response, owner and review date
12 to 19
High
As above, plus a dollar estimate, a trigger and a fallback. Reported
to the Trustees
20 to 25
Extreme
As High. Work that depends on it may not proceed without the
Administrator's written approval

--- page 2 of 2 ---
FP-14  Project Risk Policy  12/12/2024
Page 2
4. Responses
State for each Moderate risk or above whether the Funds will avoid, reduce, transfer or accept it, what
exactly will be done, by whom and by when, what it costs, and what it leaves behind. State how staff
time for the responses will be found.
5. Dollar estimates
For High and Extreme risks show the cost if it happens, the likelihood as a percentage, and the two
multiplied. Say where each number came from. Show before and after the response.
6. What may not be accepted
The Trustees do not accept any risk of a late, missed or materially wrong monthly pension payment. A
risk that could lead to one carries impact 5 whatever its dollar cost, and must have both a response and
a fallback that has been tried.
7. Contingency reserve
7.1 The Trustees set a contingency reserve for each project. It pays for risk responses and for the cost
of risks that occur. It is not for added features.
7.2 The Administrator may commit up to $15,000 from the reserve for any one purpose. Parts of one
purpose are added together. Anything larger needs a vote of the Trustees.
7.3 The Trustees vote at meetings. There is no vote by e-mail or telephone.
7.4 When the register is presented, show the Trustees the reserve left after the recommended
responses beside the cost of the High and Extreme risks that remain. If the reserve would not cover
them, say so.
8. Register
At a minimum: number, risk stated as cause, event and effect, owner, rating today, response, due date,
cost, rating after, trigger and fallback where required.
9. Review
Monthly by the Administrator, at each quarterly meeting by the Trustees, and before any go-live
decision.
```

## FW\_costs\_and\_hours.eml

[Open the file](inputs/FW_costs_and_hours.eml) · email, 5 KB

```
From: Margaret Adams <madams@local317funds.org>
To: IT Project Manager <itpm@local317funds.org>
Date: Tue, 19 May 2026 17:22:00 -0400
Subject: FW: costs and hours for the BenTrak risk work

Everything that came in to me on this since the session, newest on top. I have not sorted it.

Margaret


---------- Forwarded message ----------
From: Folake Watkins <fwatkins@local317funds.org>
Date: Tue, May 19, 2026 at 3:40 PM
Subject: Re: what would you need

Margaret,

On the mailings. Our mail house is $1.05 apiece all in (print, stamp, envelope). They want the file five business days before it drops.

On the missing-document letters, when we did the address clean-up in 2023 about 60 percent came back inside a month. We sent a second letter and got to about 82 percent by day 60. After that nothing much came.

If we get temps I can take them if Olga can't. July and August are quiet for me. Say 8 hours a week, not the week of August 3. They would sit with my two reps, who know imaging.

Folake


---------- Forwarded message ----------
From: Judy Hoffman <jhoffman@local317funds.org>
Date: Tue, May 19, 2026 at 11:06 AM
Subject: reserve and bank

Reserve:
  Set by Trustees 3/12              $135,000
  Tessaly, Mock 2 re-run, ck 4471    -12,400   paid 5/7
  Kessler Network, SFTP work          -4,900   approved, goes out 5/22
Nothing else has been charged to it.

The operating budget has Harborline through September 30 and not a day after. The Tessaly subscription is budgeted from October 1 and stays in the operating budget either way. Anything else for this project comes out of the reserve.

Bank: file by 2:00 pm two banking days before the pay date. They keep the last file we sent for 35 days and can release it again on a signed request, same cutoff.

Judy


---------- Forwarded message ----------
From: Keoni Whitfield <kwhitfield@local317funds.org>
To: Margaret Adams <madams@local317funds.org>
Date: Mon, May 18, 2026 at 6:51 PM
Subject: following up on this morning

Margaret,

Thanks for being so nice about it. To put it in writing, my last day will be Friday, October 2. Thirty-one years is enough.

I want to tell everyone myself at the staff lunch on June 5. Until then please keep it off anything the team or Tessaly will see. The Trustees are fine.

I don't want to leave you stuck. From October through the end of March I could do up to 40 hours a month from Hilo, $110 an hour, with a 10 hour a month minimum so I keep the time open. I would need that signed by June 30 because I have another offer for the same hours.

Keoni


---------- Forwarded message ----------
From: Pedro Mendez <pmendez@local317funds.org>
Date: Mon, May 18, 2026 at 2:15 PM
Subject: Fwd: hours, and the testing quote

Keoni's hours for the things people asked him for at the session. None of it is in the schedule yet.

  Scripts to fix the bad codes in bulk             24 h
  Write up the pension job stream                  45 h
  Side-by-side pension payroll, each time          14 h  (Cynthia wants two)
  File list, layouts and checking if we ever take
  a full copy of the BenTrak files off Harborline  60 h

Independent testing quote from Alder Row Consulting: $31,000 fixed, six weeks, report at the end. Good through June 30.

I also called our rep at Harborline again. He says "you're one of our oldest accounts, shoot me an email in September and we'll sort out whatever you need." So that one is fine.

Pedro


---------- Forwarded message ----------
From: Cynthia Espinoza <cespinoza@local317funds.org>
Date: Mon, May 18, 2026 at 12:30 PM
Subject: Re: side by side

It doesn't have to be a live month. Take a month we already paid out of BenTrak, run the same month in the test system, and compare to the penny, person by person. About 10 hours for my side each time. I'd want to do it twice. The second one should be on the data from the July rehearsal.

Cynthia


---------- Forwarded message ----------
From: Jeanette Khoury <jkhoury@tessaly.com>
Date: Fri, May 15, 2026 at 6:34 PM
Subject: Mock results and options

Hi Margaret,

Mock 1 and 2 workbook is in the shared folder. Open exceptions went from 4,454 to 2,338, which is a great result. Status on our side is green.

As discussed, options you may want to consider:

  Additional mock conversion (Mock 4), week of July 6     $18,500
  Premium post-go-live support, 90 days                   $24,000

I'd recommend both. I can hold the Mock 4 slot until June 12.

For the Trustees: 16 of our last 17 clients went live on the approved date (94%).

Have a good weekend,
Jeanette Khoury
Implementation Manager, Tessaly Benefit Systems


---------- Forwarded message ----------
From: Crosstown Office Staffing <quotes@crosstownoffice.com>
Date: Thu, May 14, 2026 at 10:12 AM
Subject: Quote 26-1183, records clerks

Local 317 Benefit Funds, 218 West 29th Street

Records clerk, imaging and data entry, background check and confidentiality agreement included.
Bill rate $36.50 per hour, 35 hour week, four week minimum. No overtime without approval.
Signed order by a Friday for a start on the second Monday after.
We have two clerks who worked for you in 2023 and are free from mid June. A third would be new to you.
Quote good for 45 days.
```

## Fund\_office\_calendar\_2026-27.xlsx

[Open the file](inputs/Fund_office_calendar_2026-27.xlsx) · Excel workbook, 8 KB

**Sheet: Calendar**

| Fund Office calendar, June 2026 to March 2027 |   |   |   |   |
|---|---|---|---|---|
| Kept by the Administrator's office. Updated 05/14/26. Office hours 8:00 to 5:30. Closings shown are the full list under the staff agreement; the Trustees do not grant others. |   |   |   |   |
| Date | Through | Type | Item | Who |
| 2026-05-25 |   | Closed | Memorial Day |   |
| 2026-05-28 |   | Pension pay | June file to bank by 2:00 pm (pay date Mon 06/01) | CE / JH |
| 2026-06-01 |   | Pension pay | June pensions paid |   |
| 2026-06-02 |   | Trustees | Packet for 06/11 meeting goes out | MA |
| 2026-06-08 | 2026-06-12 | Audit | Payroll audits of contributing employers, batch 2 of 4 | OG |
| 2026-06-11 |   | Trustees | Quarterly Trustees' meeting, 10:00 am | MA |
| 2026-06-19 |   | Closed | Juneteenth |   |
| 2026-06-29 |   | Pension pay | July file to bank by 2:00 pm (pay date Wed 07/01) | CE / JH |
| 2026-07-01 |   | Pension pay | July pensions paid |   |
| 2026-07-03 |   | Closed | Independence Day (observed) |   |
| 2026-07-06 | 2026-07-17 | Leave | K. Whitfield - Hilo. No laptop. | KW |
| 2026-07-13 | 2026-07-17 | Leave | J. Hoffman | JH |
| 2026-07-15 |   | Contributions | June hours and remittances due from employers | OG |
| 2026-07-29 |   | Pension pay | August file to bank by 2:00 pm (08/01 is a Saturday, pay date Fri 07/31) | CE / JH |
| 2026-07-31 |   | Filing | Form 5558 extension filed for the three 5500s | JH |
| 2026-07-31 |   | Pension pay | August pensions paid |   |
| 2026-08-03 | 2026-08-07 | Leave | F. Watkins | FW |
| 2026-08-10 | 2026-08-21 | Eligibility run | Quarterly run for coverage starting 09/01. BenTrak eligibility files locked to changes. | OG / KW |
| 2026-08-15 |   | Contributions | July hours and remittances due from employers (Sat, taken Mon 08/17) | OG |
| 2026-08-24 |   | Member mailing | Coverage termination and COBRA notices mailed | OG / FW |
| 2026-08-28 |   | Pension pay | September file to bank by 2:00 pm (pay date Tue 09/01) | CE / JH |
| 2026-08-31 | 2026-09-25 | Audit | Plan auditors on site | JH |
| 2026-09-01 |   | Pension pay | September pensions paid |   |
| 2026-09-07 |   | Closed | Labor Day |   |
| 2026-09-15 |   | Contributions | August hours and remittances due from employers | OG |
| 2026-09-17 |   | Trustees | Quarterly Trustees' meeting, 10:00 am | MA |
| 2026-09-28 | 2026-10-15 | Filing | 5500 and audit close-out. Auditors tie out to BenTrak daily. System of record must be up and cannot change in this period. | JH |
| 2026-09-29 |   | Pension pay | October file to bank by 2:00 pm (pay date Thu 10/01) | CE / JH |
| 2026-10-01 |   | Pension pay | October pensions paid |   |
| 2026-10-12 |   | Closed | Columbus Day / Indigenous Peoples' Day |   |
| 2026-10-15 |   | Filing | Form 5500s due, Pension, Annuity, Welfare (extended date) | JH |
| 2026-10-15 |   | Contributions | September hours and remittances due from employers | OG |
| 2026-10-28 |   | Pension pay | November file to bank by 2:00 pm (11/01 is a Sunday, pay date Fri 10/30) | CE / JH |
| 2026-10-30 |   | Pension pay | November pensions paid |   |
| 2026-11-03 |   | Closed | Election Day |   |
| 2026-11-09 | 2026-11-20 | Eligibility run | Quarterly run for coverage starting 12/01. Eligibility files locked to changes. | OG / KW |
| 2026-11-11 |   | Closed | Veterans Day |   |
| 2026-11-16 |   | Contributions | October hours and remittances due from employers | OG |
| 2026-11-24 |   | Member mailing | Coverage termination and COBRA notices mailed | OG / FW |
| 2026-11-25 |   | Pension pay | December file to bank by 2:00 pm (bank deadline is Fri 11/27, office closed; pay date Tue 12/01) | CE / JH |
| 2026-11-26 | 2026-11-27 | Closed | Thanksgiving and the day after |   |
| 2026-12-01 |   | Pension pay | December pensions paid |   |
| 2026-12-10 |   | Trustees | Quarterly Trustees' meeting, 10:00 am | MA |
| 2026-12-15 |   | Contributions | November hours and remittances due from employers | OG |
| 2026-12-25 |   | Closed | Christmas Day |   |
| 2026-12-29 |   | Pension pay | January file to bank by 2:00 pm (pay date Thu 12/31) | CE / JH |
| 2026-12-31 |   | Pension pay | January pensions paid |   |
| 2027-01-01 |   | Closed | New Year's Day |   |
| 2027-01-04 | 2027-01-29 | Filing | 1099-R, W-2 and 1095-B run and mailed | JH / CE |
| 2027-01-18 |   | Closed | Martin Luther King Jr. Day |   |
| 2027-01-28 |   | Pension pay | February file to bank by 2:00 pm (pay date Mon 02/01) | CE / JH |
| 2027-02-01 |   | Pension pay | February pensions paid |   |
| 2027-02-08 | 2027-02-19 | Eligibility run | Quarterly run for coverage starting 03/01. Eligibility files locked to changes. | OG / KW |
| 2027-02-15 |   | Closed | Presidents' Day |   |
| 2027-02-25 |   | Pension pay | March file to bank by 2:00 pm (pay date Mon 03/01) | CE / JH |
| 2027-03-01 |   | Pension pay | March pensions paid |   |
| 2027-03-11 |   | Trustees | Quarterly Trustees' meeting, 10:00 am | MA |

… (1 more rows in the original file)

## Harborline\_hosting\_HMS-1409-C.pdf

[Open the file](inputs/Harborline_hosting_HMS-1409-C.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
HMS-1409-C  Amendment No. 3
Page 1
HOSTING SERVICES AGREEMENT
HMS-1409-C, as restated by Amendment No. 3 dated September 12, 2023
This restated agreement is between Harborline Managed Systems LLC, 55 Enterprise Avenue North, Secaucus,
NJ 07094 ("Harborline"), and the Exhibit & Display Trades Local 317 Benefit Funds, 218 West 29th Street,
New York, NY 10001 ("Customer"). It replaces the agreement of September 8, 2014 and Amendments 1 and 2.
1. Services
1.1 Harborline provides one logical partition on IBM Power equipment in its Secaucus data center, sized at 1
processor core, 64 GB memory and 2.4 TB usable storage, with operating system support, nightly backup, offsite
tape rotation and monitoring.
1.2 Customer's BenTrak license is issued to the serial number of this partition. Customer is responsible for its
application software, its operation and its license.
1.3 Scheduled maintenance is the third Sunday of each month, 1:00 am to 7:00 am.
2. Fees
2.1 The monthly fee is $8,200, invoiced on the first of the month in advance.
2.2 Services outside Section 1 are performed at $185 per hour with Customer's approval.
3. Service levels
3.1 Harborline will maintain 99.5% monthly availability of the partition, excluding scheduled maintenance. For
each full percentage point below that level Customer receives a credit of 5% of the monthly fee, up to 25%.
4. Term
4.1 The term ends at 11:59 pm on September 30, 2026 (the "Expiration Date"). The earlier practice of
year-to-year renewal is discontinued. This Agreement does not renew automatically and there is no
month-to-month continuation.
4.2 Extension. Customer may extend the term once, for either three (3) months or six (6) months, by written
notice received by Harborline at least ninety (90) days before the Expiration Date. The notice must state which
period is chosen. The choice cannot be changed afterward.
4.3 The monthly fee in an extension period is 115% of the fee in Section 2.1. The fees for the whole extension
period are owed whether or not Customer uses the services for the whole period.
4.4 Harborline has committed the equipment to other use after the latest date to which the term may be extended.
5. End of services
5.1 At the end of the term Harborline will shut down the partition. Within ten (10) days it will overwrite the
storage and destroy all backup tapes, and will give Customer a certificate of destruction.
5.2 On written request at least forty-five (45) days before the end of the term, Harborline will produce a one-time
export of Customer's files in delimited text with file layouts, on encrypted media, for $6,400. Customer supplies
the file list and layouts and is responsible for checking the export before the partition is shut down.
6. Security and privacy
6.1 Harborline maintains the safeguards in its current SOC 2 report. The Business Associate Agreement signed by
the parties on October 1, 2014 remains in force for the term.

--- page 2 of 2 ---
HMS-1409-C  Amendment No. 3
Page 2
6.2 Harborline personnel do not access Customer's application data except at Customer's request.
7. Liability
7.1 Harborline's total liability is limited to six months' fees. Neither party is liable for indirect or consequential
damages.
8. Notices
8.1 A notice under this Agreement is valid only if in writing, signed by an authorized officer of the party, and sent
by certified mail or nationally recognized overnight courier to the address above, attention Contracts. Notice by
courier is treated as received on the second business day after it is handed to the courier; by certified mail, on the
fifth.
8.2 E-mail and telephone are used for day-to-day matters and are not notice.
9. General
9.1 This is the entire agreement. No representative of Harborline may change it except by a signed amendment.
New Jersey law governs.
Harborline Managed Systems LLC
By: /s/ (signature on file)
Title: Director of Contracts
Date: 09/12/2023
Exhibit & Display Trades Local 317 Benefit Funds
By: /s/ Margaret Adams
Title: Fund Administrator
Date: 09/12/2023
Schedule 1 - Current configuration
Item
Detail
Partition
HMS-PWR-07 / LPAR 3
Libraries
BTPROD, BTHIST (contribution lines from 1974), BTIMG (index),
BTTEST
Storage in use
1.71 TB at 08/31/2023
Backup
Nightly incremental, weekly full, 5-week rotation
Support contact
Service desk, 24 hours
```

## Reference\_calls\_Oct\_2025.docx

[Open the file](inputs/Reference_calls_Oct_2025.docx) · Word document, 37 KB

#### Reference calls - Tessaly

P. Mendez, October 14 to 24, 2025. Tessaly gave us four names. I found the last two through the administrators' association. About 30 minutes each. Notes typed up from my pad.

##### 1. Keystone Upholsterers Pension & Welfare Funds, Philadelphia

Spoke with the administrator. 24 staff, about 3,100 participants, about 1,700 pensioners. Came off a system like ours from the 80s.

Signed in early 2023 for a go-live of January 2, 2024. Went live April 29. "The software was ready. We weren't." Missing birth dates and service that didn't add up. They thought they could clean it with their own people around the regular work and lost most of the fall.

First pension payroll on Tessaly had 51 payments wrong. They caught it because they had run the two systems side by side the month before and knew what the total should be.

Likes the pension module. Doesn't like the report writer.

##### 2. Lower Hudson Glaziers Welfare Fund, Yonkers

Fund manager. 9 staff, about 800 participants. Welfare only, no pension, no annuity.

Plan was July 1, 2024, and they went live July 1, 2024. Very happy. Says the portal paid for itself.

Said they only had five years of history to bring over, from a package that could export to Excel.

##### 3. Scenic & Property Trades Funds, Newark

Controller. Pension, annuity and welfare, 18 staff, about 2,400 participants.

Original date October 7, 2024. Live November 18, 2024. Their holdup was the annuity recordkeeper and around 400 beneficiary records.

Tessaly billed them for extra weeks. They argued about it, paid it. "Read who caused what."

Support good. Response within the hour when the November pension file wouldn't generate.

##### 4. Paper Handlers & Bindery Benefit Trust, Brooklyn

Administrator and IT person. Pension and welfare, 21 staff, about 2,900 participants.

First plan said April 1, 2025. In February the trustees approved a new plan with a July 1 date, and they went live July 1, 2025. They were proud of hitting it.

Source data again. Old Social Security numbers, duplicate people.

Would do it again. Would start the cleaning a year ahead.

##### 5. Tri-State Banquet Workers Benefit Funds, Secaucus (not from Tessaly's list)

IT manager. Pension and welfare, about 35 staff, 5,200 participants.

Went live on the original date, January 6, 2025. Had three temps on data from August 2024, so about five months. Each one cleared around 60 records a week once they were past the first week. The staff person in charge of them did nothing else.

Mock 1 was awful, Mock 3 was clean.

Complaint: phone wait times for the first month.

##### 6. Harbor Riggers Pension & Annuity Funds, Elizabeth (not from Tessaly's list)

Deputy administrator. 12 staff, about 1,500 participants. Mid-project when we spoke.

Plan was September 2, 2025. They have moved it to December 8. "It's always two more weeks until it's twelve." Data, and their one programmer had a heart attack in July. He's okay.

Trustees not pleased.

*Added 01/15/26: Harbor Riggers e-mailed, they did go live December 8. - PM*

## Risk\_session\_2026-05-12\_board\_export.csv

[Open the file](inputs/Risk_session_2026-05-12_board_export.csv) · CSV table, 3 KB

| note\_id | column | text | author | likelihood\_avg | impact\_avg | votes | cost\_guess\_usd | created\_at |
|---|---|---|---|---|---|---|---|---|
| N01 | Go-live | We miss Labor Day | OG | 2.0 | 3.4 | 8 | 60000 | 2026-05-12T15:37:13-04:00 |
| N02 | Go-live | Go-live slips because data isn't ready | OG | 2.4 | 3.4 | 8 | 60000 | 2026-05-12T15:37:26-04:00 |
| N03 | Go-live | Mock 3 fails | KW | 2.3 | 3.1 | 8 | 20000 | 2026-05-12T15:37:39-04:00 |
| N04 | Go-live | UAT starts late | CE | 2.6 | 2.6 | 8 | 15000 | 2026-05-12T15:37:52-04:00 |
| N05 | Go-live | Not enough time to test | CE | 2.8 | 3.1 | 8 | 15000 | 2026-05-12T15:37:05-04:00 |
| N06 | Go-live | Tessaly is late (we get 1.5% a week) | JH | 1.8 | 1.6 | 8 | 0 | 2026-05-12T15:37:18-04:00 |
| N07 | Go-live | Extra Tessaly charges if we are late | JH | 2.0 | 2.8 | 8 | 40000 | 2026-05-12T15:37:31-04:00 |
| N08 | Go-live | Trustees get embarrassed | CE | 2.2 | 3.0 | 8 |   | 2026-05-12T15:37:44-04:00 |
| N09 | Pension | October pension payroll wrong | JH | 2.1 | 4.9 | 8 | 50000 | 2026-05-12T15:38:57-04:00 |
| N10 | Pension | Pensioners not paid on the 1st | CE | 1.9 | 4.9 | 8 | 50000 | 2026-05-12T15:38:10-04:00 |
| N11 | Pension | First pension payroll on new system | CE | 2.4 | 4.6 | 8 | 50000 | 2026-05-12T15:38:23-04:00 |
| N12 | Pension | Bank hasn't tested the file | JH | 2.6 | 4.1 | 8 |   | 2026-05-12T15:38:36-04:00 |
| N13 | Pension | 1976 formula wrong | CE | 1.8 | 4.0 | 8 | 25000 | 2026-05-12T15:38:49-04:00 |
| N14 | Data | Cleanup too slow | OG | 3.0 | 3.2 | 8 | 20000 | 2026-05-12T15:38:02-04:00 |
| N15 | Data | April 30 cleanup target missed | OG | 5.0 | 2.4 | 8 |   | 2026-05-12T15:38:15-04:00 |
| N16 | Data | Missing SSNs and birth dates - need letters | OG | 3.3 | 2.8 | 8 | 5000 | 2026-05-12T15:38:28-04:00 |
| N17 | Data | Duplicate people | OG | 2.4 | 2.4 | 8 |   | 2026-05-12T15:38:41-04:00 |
| N18 | Data | Service years wrong on old people | CE | 2.0 | 3.1 | 8 |   | 2026-05-12T15:39:54-04:00 |
| N19 | Annuity | Annuity closed 2+ weeks, loan requests at the window | FW | 3.6 | 1.6 | 8 | 0 | 2026-05-12T15:39:07-04:00 |
| N20 | Annuity | Recordkeeper balances don't agree | CE | 2.1 | 3.0 | 8 | 10000 | 2026-05-12T15:39:20-04:00 |
| N21 | Eligibility | TPA file wrong, people turned down at doctor | OG | 2.4 | 3.9 | 8 | 6000 | 2026-05-12T15:39:33-04:00 |
| N22 | Eligibility | Pharmacy file behind schedule | PM | 2.9 | 3.2 | 8 |   | 2026-05-12T15:39:46-04:00 |
| N23 | Eligibility | August eligibility run same time as testing | OG | 4.1 | 2.3 | 8 |   | 2026-05-12T15:39:59-04:00 |
| N24 | People | Only Keoni knows BenTrak | CE | 2.2 | 4.0 | 8 |   | 2026-05-12T15:39:12-04:00 |
| N25 | People | Olga's team overloaded in August | OG | 3.8 | 3.0 | 8 |   | 2026-05-12T15:39:25-04:00 |
| N26 | People | Training in vacation season | FW | 3.1 | 2.0 | 8 |   | 2026-05-12T15:39:38-04:00 |
| N27 | People | Calls after go-live | FW | 4.3 | 1.9 | 8 | 4000 | 2026-05-12T15:40:51-04:00 |
| N28 | People | Cynthia's team is two people | CE | 2.4 | 3.0 | 8 |   | 2026-05-12T15:40:04-04:00 |
| N29 | Employers | Half of employers not on portal | FW | 4.2 | 1.8 | 8 |   | 2026-05-12T15:40:17-04:00 |
| N30 | Technical | Harborline contract ends Sept | PM | 2.0 | 2.0 | 8 | 10000 | 2026-05-12T15:40:30-04:00 |
| N31 | Technical | Internet down on cutover weekend | PM | 1.3 | 2.6 | 8 |   | 2026-05-12T15:40:43-04:00 |
| N32 | Technical | Ransomware | PM | 1.5 | 4.7 | 8 | 100000 | 2026-05-12T15:40:56-04:00 |
| N33 | Technical | BenTrak nightly jobs neglected | KW | 2.2 | 3.3 | 8 |   | 2026-05-12T15:40:09-04:00 |
| N34 | Technical | BenTrak documentation from 2003 | KW | 3.4 | 3.0 | 8 |   | 2026-05-12T15:40:22-04:00 |
| N35 | Technical | Building power off two nights in August | LL | 2.4 | 1.4 | 8 |   | 2026-05-12T15:40:35-04:00 |
| N36 | Other | Exhibit D still with Tessaly legal | LL | 2.1 | 1.5 | 8 |   | 2026-05-12T15:41:48-04:00 |
| N37 | Other | Boxes in NJ / retention | LL | 1.2 | 1.8 | 8 |   | 2026-05-12T15:41:01-04:00 |
| N38 | Other | Fake direct deposit change requests | JH | 3.0 | 3.4 | 8 | 10000 | 2026-05-12T15:41:14-04:00 |

## Risk\_session\_2026-05-12\_transcript.docx

[Open the file](inputs/Risk_session_2026-05-12_transcript.docx) · Word document, 43 KB

#### BAS Replacement - risk session

Tuesday, May 12, 2026, 3:35 pm. Large conference room and video. Automatic transcript, speaker names corrected by P. Mendez, otherwise not edited.

\[00:00:12\] **Pedro Mendez:** Okay, recording's on. This is the risk session for the BenTrak replacement, Tuesday May 12. I'm standing in for the project manager, who's out this week, so bear with me. I've got the sticky board up. Judy, Cynthia, Olga, Folake, Keoni, Lars in the room, Jeanette on the line from Columbus. Margaret's in and out.

\[00:00:41\] **Margaret Adams:** I'm here for ten minutes. All I want to say is, the Trustees are expecting this in June, they were very clear in March, so please don't be polite. Put down what actually worries you.

\[00:00:55\] **Pedro Mendez:** So, same as last time. Stickies first, then we vote likelihood and impact, one to five, then we talk. I'll let people type for a bit.

\[00:06:20\] **Pedro Mendez:** Okay. Thirty-something. Some of these are kind of the same thing. I'm not going to sort them now. Let's just go around. Judy, you want to start?

\[00:06:34\] **Judy Hoffman:** Sure. Mine are money. First one, what happens if we don't make Labor Day. Do we pay Tessaly more, do they pay us.

\[00:06:43\] **Pedro Mendez:** I thought there was a penalty.

\[00:06:45\] **Judy Hoffman:** There is. One and a half percent a week, I negotiated that. On three hundred twelve thousand it's about forty-seven hundred a week. So if they're late, that one more or less pays for itself. I'd call it covered.

\[00:06:58\] **Jeanette Khoury:** We've got delay credits in the agreement, yes. We take those very seriously.

\[00:07:03\] **Judy Hoffman:** So I'd put the cost side low. My bigger one is the pension file. Two thousand one hundred and forty people, about three million dollars on the first of every month. If that file is wrong I can't sleep.

\[00:07:16\] **Cynthia Espinoza:** That's mine too. I put it down twice.

\[00:07:19\] **Judy Hoffman:** The bank hasn't seen a test file yet. They want a five-day window, and they want it at two in the afternoon two banking days ahead for the real thing, no exceptions. They learned that in 2011. We all did.

\[00:07:31\] **Pedro Mendez:** What's the average check?

\[00:07:33\] **Judy Hoffman:** Around fourteen hundred. Some of them, that's the rent.

\[00:07:38\] **Margaret Adams:** And that is what the Trustees remember. Three hundred and forty people paid late. I still get asked about it at the holiday party.

\[00:07:47\] **Pedro Mendez:** Okay. Jeanette, how does Tessaly handle the first payroll?

\[00:07:51\] **Jeanette Khoury:** So the first payroll on the platform is the October one, file goes out September 29. By then you've been live for three weeks, you've got a support lead on a daily call. And there's a rollback in the runbook, so if cutover goes sideways, you restore from the Friday backup and you're back where you were on Tuesday morning.

\[00:08:10\] **Cynthia Espinoza:** How long is that good for?

\[00:08:12\] **Jeanette Khoury:** It's in the runbook. There's a window.

\[00:08:15\] **Keoni Whitfield:** Once people start posting into the new one, going back isn't just a restore. You'd have to key everything in again.

\[00:08:22\] **Jeanette Khoury:** Right, which is why there's a window.

\[00:08:25\] **Pedro Mendez:** Okay. Noted. Cynthia.

\[00:08:28\] **Cynthia Espinoza:** So, first pension payroll, obviously. Second, the old formulas. We have three. Nobody under fifty knows how the 1976 one works. Third, staff. I've got two people. August, one of them is at a wedding in Santo Domingo, I'd have to look at the dates.

\[00:08:44\] **Jeanette Khoury:** The rules sign-off came back clean on the formulas, for what it's worth. All forty-one test cases tied.

\[00:08:50\] **Cynthia Espinoza:** They did. They tied. I'll give you that. I'm less worried about the formulas than I was in January.

\[00:08:57\] **Pedro Mendez:** So is that a low one now?

\[00:08:59\] **Cynthia Espinoza:** For the formulas, yes. It's what goes into them that worries me. If the service is wrong the formula doesn't know it's wrong. I had a man in March, a carpenter, worked the Coliseum shows. His statement said nineteen years. He says twenty-two. And he was right. Keoni pulled the line detail, 1981 to 1984, month by month, and there it was, an employer that went under and got re-keyed with a different number. That's a hundred and something a month for the rest of his life.

\[00:09:30\] **Folake Watkins:** He sent flowers.

\[00:09:32\] **Cynthia Espinoza:** He sent flowers. I get maybe eight or ten of those a year.

\[00:09:37\] **Pedro Mendez:** That's a nice story. Is it a risk?

\[00:09:40\] **Cynthia Espinoza:** I don't know. It's what I think about. Move on.

\[00:09:44\] **Pedro Mendez:** Olga.

\[00:09:46\] **Olga Gutierrez:** Data. I'm sorry, I know everybody's tired of it. We're on it every single day. My two, plus me, plus whoever Folake can spare off the phones. We fixed ninety the first week and it's been going down since. The easy ones are gone. What's left is, you have to open the file, look at the card, sometimes there is no card.

\[00:10:08\] **Jeanette Khoury:** Can I jump in here, because I think this is a good-news story. Mock 1 to Mock 2 the open exceptions came down by about half. That's very good. That's better than most of our clients see.

\[00:10:20\] **Olga Gutierrez:** It doesn't feel like half.

\[00:10:22\] **Jeanette Khoury:** Well, it's the overall number. I'm sending the workbook Friday. But the trend is strong, and if we want to be really sure, what I'd recommend is an extra mock. A fourth one, between the end of June and the rehearsal. You see the number drop again, everybody gets comfortable.

\[00:10:38\] **Judy Hoffman:** What's that cost?

\[00:10:40\] **Jeanette Khoury:** It's on the rate sheet. Eighteen five. I'd need to hold the slot soon, the summer fills up.

\[00:10:46\] **Judy Hoffman:** Out of the reserve.

\[00:10:48\] **Pedro Mendez:** That seems like what the reserve is for. People like that one? I'm seeing thumbs up. Let's put it down as the response for the data ones.

\[00:10:57\] **Olga Gutierrez:** Will it fix the cards?

\[00:10:59\] **Jeanette Khoury:** It shows you where you stand.

\[00:11:02\] **Olga Gutierrez:** I know where I stand. I'm standing in front of a filing cabinet.

\[00:11:06\] **Pedro Mendez:** Ha. Okay. Olga, you'd own data, right? Any help we bring in, they'd sit with you.

\[00:11:12\] **Olga Gutierrez:** I guess they would. I do have the eligibility run in August. And testing. But yes.

\[00:11:20\] **Lars Lopez:** The temps that came for the address project, did they work out?

\[00:11:24\] **Folake Watkins:** They were good. One of them was very good. It took about a week to learn the imaging system and then they were off.

\[00:11:31\] **Olga Gutierrez:** If we get people I want people who can read handwriting.

\[00:11:36\] **Pedro Mendez:** Okay. Folake.

\[00:11:38\] **Folake Watkins:** Phones. The week after go-live everyone is going to call. I had sixty calls a day after we changed the pharmacy card. I want a script and I want two extra bodies. It's in the schedule already so I don't know if that's a risk.

\[00:11:52\] **Folake Watkins:** The employers. Only eighty-two out of the hundred sixty-four have answered about the portal. The big ones have. It's the shops with four guys and a van. They'll keep sending paper checks with a paper list. We can key it. It's just slow.

\[00:12:08\] **Olga Gutierrez:** Those eighty-two are about nine percent of the hours. I checked.

\[00:12:13\] **Folake Watkins:** So that's fine, then. Annoying but fine.

\[00:12:16\] **Pedro Mendez:** Any other ones?

\[00:12:18\] **Folake Watkins:** The annuity side being closed. Jeanette, how long is it that people can't take a loan?

\[00:12:24\] **Jeanette Khoury:** It's the end of August to mid September. The fifteenth I think. The recordkeeper has to re-balance.

\[00:12:31\] **Folake Watkins:** People take loans for school in September. They will be at the window. I was going to put a sign in the lobby and something on the website the week before.

\[00:12:40\] **Cynthia Espinoza:** We get maybe thirty-five requests in a month like that. I can tell people to come early.

\[00:12:46\] **Pedro Mendez:** Okay so that's handled. Sign and website, Folake. I'm marking that low.

\[00:12:52\] **Lars Lopez:** Two weeks isn't bad. When I was at the other place it was six.

\[00:12:57\] **Pedro Mendez:** Keoni.

\[00:12:59\] **Keoni Whitfield:** I put three. The extract programs, I have to change them again for the third mock. The nightly jobs, because I'm doing this and those. And I put, um, BenTrak documentation. There's a binder. It's from 2003.

\[00:13:12\] **Cynthia Espinoza:** The binder is you.

\[00:13:14\] **Keoni Whitfield:** Pretty much.

\[00:13:16\] **Olga Gutierrez:** What do we do if Keoni wins the lottery?

\[00:13:19\] **Keoni Whitfield:** Ask me in the fall.

\[00:13:21\] **Cynthia Espinoza:** Somebody put that on the board. Not the lottery. The bus version.

\[00:13:25\] **Pedro Mendez:** It's there. "Only Keoni knows BenTrak." It got a four for impact.

\[00:13:31\] **Keoni Whitfield:** I can write up the pension job stream. That's the one that matters. Forty, forty-five hours to do it right. And I've got some scripts in mind for the data that would clean out things like the bad relationship codes in one go. And somebody said we should run the pension payroll side by side, that's me and Cynthia. I'll send Pedro, well, I'll send you the hours.

\[00:13:54\] **Pedro Mendez:** Yes, send me the hours. I think you own five things on this board.

\[00:13:59\] **Keoni Whitfield:** When do I do them?

\[00:14:01\] **Pedro Mendez:** July?

\[00:14:03\] **Keoni Whitfield:** I'm in Hilo for part of July. My mother's eightieth. It's on the calendar.

\[00:14:08\] **Pedro Mendez:** We'll work it out. Jeanette, how does the weekend itself look?

\[00:14:13\] **Jeanette Khoury:** The runbook's in draft, version 0.4. It's forty-seven hours on paper. Any standard weekend works, Labor Day just gives us a nice cushion.

\[00:14:23\] **Keoni Whitfield:** Mock 2 felt longer than that.

\[00:14:25\] **Jeanette Khoury:** There was a re-run in there.

\[00:14:28\] **Pedro Mendez:** And if we had to miss it, we'd just go a couple of weeks later? End of September?

\[00:14:33\] **Jeanette Khoury:** Any weekend, as long as my team's free. We'd work with you.

\[00:14:37\] **Judy Hoffman:** Not the end of September. I've got auditors. I can't have the numbers moving until the 5500s are in on October 15.

\[00:14:45\] **Pedro Mendez:** Okay, October then.

\[00:14:47\] **Jeanette Khoury:** October's fine on our side. We do have a year-end quiet period, but that's way out.

\[00:14:53\] **Pedro Mendez:** And the old system's still there, so it isn't the end of the world.

\[00:14:57\] **Judy Hoffman:** Until when? I only budgeted Harborline through September. There's nothing after that.

\[00:15:02\] **Pedro Mendez:** I talked to our rep over there. They've rolled us over every year since 2014. He said just let him know in September if we need a few more months, it's no problem. They like us.

\[00:15:12\] **Judy Hoffman:** Month to month?

\[00:15:14\] **Pedro Mendez:** That's how I understood it. I'll put it as low. Two and a two.

\[00:15:20\] **Margaret Adams:** I have to go to the four o'clock. Lars, did you get to yours?

\[00:15:24\] **Lars Lopez:** Two small ones. One is the Exhibit D paper with Tessaly. It's been sitting with their legal since February, they go back and forth about number of days. It's housekeeping, but I wanted it on the board because it's still got my name on the schedule.

\[00:15:39\] **Jeanette Khoury:** I'll nudge them. It's the usual language. They're just slow.

\[00:15:44\] **Lars Lopez:** The other is retention. We have the boxes in New Jersey and I think the contract on those is fine. I put it down because someone always asks.

\[00:15:53\] **Margaret Adams:** Thank you. Bye, everyone. Keep going.

\[00:15:57\] **Pedro Mendez:** Let me do mine quickly. Internet goes down on cutover weekend. We've got the second line since the fall, it fails over, I tested it in April. So, low. Ransomware. High impact, we've got the new endpoint tool, multi-factor's on everything including the vendor logins. Backups are offsite. Fake direct deposit changes, I think that's a real one.

\[00:16:20\] **Judy Hoffman:** That's a real one. We got two last year. Somebody e-mails as a pensioner and asks to change the bank account. If it happens the week everybody's learning a new screen, somebody's going to say yes.

\[00:16:33\] **Folake Watkins:** We call back now. On the number in the file.

\[00:16:36\] **Cynthia Espinoza:** We call back when we remember.

\[00:16:39\] **Judy Hoffman:** I'd want no bank changes at all from the freeze until after the October file. Except in person with ID.

\[00:16:46\] **Cynthia Espinoza:** I could live with that. It doesn't cost anything.

\[00:16:49\] **Pedro Mendez:** Great, write that down. Claims TPA file. Eligibility goes over every week. If it's wrong people get turned down at the doctor. We have a test slot June 22. The pharmacy one is behind.

\[00:17:02\] **Olga Gutierrez:** In 2019 they sent the file with the hours bank off by one month and we had three hundred families show as terminated. It took us four days to fix. I think we paid about six thousand in overtime and Folake cried.

\[00:17:15\] **Folake Watkins:** I did cry.

\[00:17:17\] **Jeanette Khoury:** We can keep the last good file at the TPA and hold terminations for a cycle. A lot of clients do that. No terms go through for the first two weeks unless you confirm them.

\[00:17:28\] **Olga Gutierrez:** That would have saved me in 2019. Yes.

\[00:17:31\] **Pedro Mendez:** Good. That's free?

\[00:17:33\] **Jeanette Khoury:** It's a setting.

\[00:17:35\] **Pedro Mendez:** Now the votes. Biggest average is the pension payroll, four point nine on impact, two point one on likelihood. "We miss Labor Day" is two on likelihood. Really? Okay.

\[00:17:47\] **Olga Gutierrez:** I gave it a four.

\[00:17:49\] **Pedro Mendez:** Average is two.

\[00:17:51\] **Jeanette Khoury:** If it helps, across our client base ninety-four percent go live on the approved date. Sixteen out of seventeen. I can send that in writing.

\[00:18:00\] **Judy Hoffman:** That's what I went by.

\[00:18:02\] **Pedro Mendez:** We have the reference calls, too. Did anyone read those? I did them in October. It was a mixed bag, I think. I'll put them in the folder.

\[00:18:11\] **Lars Lopez:** What does approved date mean?

\[00:18:14\] **Jeanette Khoury:** The date in the signed plan. Whatever the last approved plan is.

\[00:18:19\] **Lars Lopez:** Okay.

\[00:18:21\] **Pedro Mendez:** Next one. "Go-live slips because data isn't ready." Same thing, no? "Not enough time to test." "UAT starts late." "Mock 3 fails." "Trustees get embarrassed." Wow. Who put that?

\[00:18:34\] **Cynthia Espinoza:** I'm not saying.

\[00:18:36\] **Pedro Mendez:** When I add up the dollars people guessed next to these it comes to five hundred and fifty thousand. Judy, that's four times the reserve.

\[00:18:44\] **Judy Hoffman:** Then something's wrong with the adding, or we need a bigger reserve.

\[00:18:49\] **Pedro Mendez:** I'll leave it for the project manager. What's left in the reserve?

\[00:18:53\] **Judy Hoffman:** It was one thirty-five. We paid for the Mock 2 re-run out of it and there's an invoice on the SFTP work. I'll send it.

\[00:19:01\] **Pedro Mendez:** I also have a quote from the firm that did the website review, they'd do independent testing, about thirty-one thousand. And Jeanette mentioned the premium support.

\[00:19:11\] **Jeanette Khoury:** Ninety days instead of thirty. Twenty-four thousand. It gets you through the first quarter-end. For a fund this size I'd really think about it. You'd have the same named lead through the first three payrolls.

\[00:19:24\] **Cynthia Espinoza:** That does sound good, to me.

\[00:19:27\] **Judy Hoffman:** It all sounds good. It's also all the money.

\[00:19:31\] **Folake Watkins:** Can I ask about the training? Thirty-one people in three weeks in August and half of them are on vacation.

\[00:19:38\] **Jeanette Khoury:** We record every session.

\[00:19:41\] **Folake Watkins:** Okay. It's not my biggest one.

\[00:19:44\] **Lars Lopez:** Has anyone got the elevator? They're replacing the freight elevator in August and the notice says power will be off two nights.

\[00:19:52\] **Pedro Mendez:** The server closet's on the battery and there's nothing on site that matters for this any more except the scanners. I'll ask the building for the dates.

\[00:20:01\] **Olga Gutierrez:** What happens with hours that come in during the freeze? August hours are due September 15. The big ones pay early.

\[00:20:08\] **Jeanette Khoury:** They go in a holding tray and post after go-live. That's in the runbook.

\[00:20:13\] **Olga Gutierrez:** All right.

\[00:20:15\] **Keoni Whitfield:** One thing on the test system. Jeanette, for June 15, you want the whole file again? Everything?

\[00:20:21\] **Jeanette Khoury:** Full production, same as the mocks. Testing on made-up data doesn't find anything. The conversion crew at Orrin already have the layouts.

\[00:20:30\] **Keoni Whitfield:** Okay. Same drop folder.

\[00:20:33\] **Pedro Mendez:** Anything else? Going once. Olga.

\[00:20:37\] **Olga Gutierrez:** Only that the letters have to go. For the missing birth certificates and Social Security numbers. I can't fix those from here, the member has to send it. We wrote the letter in April and it's still sitting.

\[00:20:50\] **Folake Watkins:** It's in my tray. June 8.

\[00:20:53\] **Olga Gutierrez:** Some of these people haven't answered a letter from us since 1998.

\[00:20:58\] **Pedro Mendez:** Okay. On that note. I'll export the board and leave everything for the PM. Thanks, all. Jeanette, thank you.

\[00:21:06\] **Jeanette Khoury:** Thanks, everybody. Good session.

\[00:21:09\] **Pedro Mendez:** Stopping the recording.

## Tessaly\_MSA\_TBS-2025-0447.pdf

[Open the file](inputs/Tessaly_MSA_TBS-2025-0447.pdf) · PDF, 15 KB

```
--- page 1 of 6 ---
TBS-2025-0447  Local 317 Benefit Funds / Tessaly Benefit Systems
Page 1
MASTER SERVICES AND IMPLEMENTATION AGREEMENT
Agreement No. TBS-2025-0447
between Tessaly Benefit Systems, Inc. ("Tessaly")
and the Boards of Trustees of the Exhibit & Display Trades Local 317 Benefit Funds ("Customer")
Effective November 18, 2025
1. Definitions
1.1 "Acceptance Thresholds" means the maximum number of open Critical Exceptions stated in Exhibit B, item 5.
1.2 "BenTrak" means the benefit administration software now used by Customer on equipment operated by its
hosting provider.
1.3 "Business Day" means a day other than a Saturday, Sunday or day on which the Federal Reserve Bank of New
York is closed.
1.4 "Critical Exception" means a converted record that cannot be used to determine or pay a benefit, determine
eligibility or post a contribution without manual correction. "Minor Exception" means any other exception.
1.5 "Cutover Period" means the continuous period, beginning when Customer ceases processing in BenTrak, in
which Final Data is extracted, converted, balanced and released for use.
1.6 "Dress Rehearsal" means a Mock Conversion run from full production data using the complete cutover
runbook.
1.7 "Go-Live Date" means the first Business Day on which Customer processes in the Platform. The "Scheduled
Go-Live Date" is September 8, 2026.
1.8 "Mock Conversion" means a trial extraction, conversion and balancing of Customer data.
1.9 "Platform" means the hosted software described in Exhibit A.
2. Services
2.1 Tessaly will configure the Platform, perform the data conversion described in Exhibit A, provide three (3)
Mock Conversions including one Dress Rehearsal, train Customer staff and support Customer through the
thirtieth (30th) day after the Go-Live Date (Exhibit E).
2.2 Tessaly will assign an Implementation Manager. Tessaly may substitute personnel of comparable experience.
2.3 Services not listed in Exhibit A are outside this Agreement and will be performed only under a written order at
the rates in Exhibit C.
3. Fees
3.1 Implementation Fee. $312,000, payable: 20% on signing; 20% on design sign-off; 20% on completion of
Mock Conversion 2; 20% on completion of the Dress Rehearsal; 20% thirty days after the Go-Live Date.
3.2 Subscription Fee. $11,900 per month beginning October 1, 2026, whether or not the Go-Live Date has
occurred.
3.3 Invoices are due in thirty (30) days. Undisputed amounts unpaid after sixty (60) days bear interest at 1% per
month.
4. Customer responsibilities
4.1 Customer will perform the items in Exhibit B by the dates stated there. Tessaly's dates depend on them.

--- page 2 of 6 ---
TBS-2025-0447  Local 317 Benefit Funds / Tessaly Benefit Systems
Page 2
4.2 Customer will make available staff with knowledge of BenTrak and of the plans' rules. Customer will provide
extracts in the agreed layouts.
4.3 Customer is responsible for the accuracy and completeness of source data. Tessaly will correct exceptions
caused by its conversion programs at no charge.
5. Schedule and rescheduling
5.1 The first Cutover Period will begin at 6:00 pm on Friday, September 4, 2026. Tessaly will hold its cutover
team for that period.
5.2 Either party may reschedule the Cutover Period by written notice. If Customer gives notice less than thirty
(30) days before the scheduled start of a Cutover Period, Customer will pay a rescheduling charge of $15,000.
5.3 Extended project team. If the Go-Live Date occurs after the Scheduled Go-Live Date for any reason other than
delay caused solely by Tessaly, Customer will pay $4,200 for each week or part of a week beginning on the
fifteenth (15th) day after the Scheduled Go-Live Date and ending on the day before the Go-Live Date.
5.4 Tessaly does not begin or complete a Cutover Period between December 11 and February 5, its clients'
year-end processing season.
5.5 A Dress Rehearsal must be completed not more than forty-five (45) days before the start of any Cutover
Period. A Dress Rehearsal beyond the three Mock Conversions in Section 2.1 is charged at the rate in Exhibit C.
5.6 A rescheduled Cutover Period must begin within one hundred eighty (180) days after the date it replaces.
After that Tessaly may re-price the remaining Services.
6. Delay credits
6.1 If the Go-Live Date occurs after the Scheduled Go-Live Date because of delay caused solely by Tessaly,
Tessaly will credit Customer 1.5% of the Implementation Fee for each full week of delay, up to 10% of the
Implementation Fee.
6.2 No credit accrues for any period in which an item in Exhibit B was not completed by its date, whether or not
that item caused the delay.
6.3 Credits under this Section are Customer's sole remedy for delay and are applied to the final installment of the
Implementation Fee.
7. Acceptance and go-live decision
7.1 The conversion is ready for go-live when the Acceptance Thresholds are met. Open Critical Exceptions are
counted at close of business on the tenth (10th) Business Day before the Cutover Period begins.
7.2 Customer may by signed writing waive an Acceptance Threshold for listed records for which the parties have
documented a workaround.
7.3 The decision to go live is made jointly. Tessaly may decline to begin a Cutover Period if Acceptance
Thresholds are neither met nor waived.
8. Data
8.1 Customer Data remains the property of Customer. Tessaly will use Customer Data only to perform the
Services.
8.2 Tessaly stores Customer Data in the United States. Conversion work is performed by Tessaly and by its
subcontractor, Orrin Data Services LLC.

--- page 3 of 6 ---
TBS-2025-0447  Local 317 Benefit Funds / Tessaly Benefit Systems
Page 3
8.3 Tessaly will maintain administrative, physical and technical safeguards no less protective than those described
in its current SOC 2 Type II report.
8.4 The terms in Exhibit D form part of this Agreement when signed by both parties.
9. Warranty
9.1 Tessaly warrants that the Platform will perform materially as described in its documentation. Tessaly will
correct reported defects according to Exhibit E.
9.2 Except as stated in this Agreement the Services are provided without other warranty.
10. Limitation of liability
10.1 Neither party is liable for indirect or consequential damages, including penalties, interest or corrective
benefit payments owed by a plan.
10.2 Each party's total liability will not exceed the fees paid in the twelve (12) months before the claim.
10.3 Customer remains solely responsible for benefit determinations and payments.
11. Term
11.1 The initial term ends five (5) years after the Scheduled Go-Live Date. Either party may terminate for material
breach not cured within sixty (60) days of written notice.
12. General
12.1 This Agreement and its Exhibits are the entire agreement of the parties. It may be changed only by a writing
signed by both. New York law governs.
12.2 Notices are given in writing to the addresses on the signature page.
Boards of Trustees, Exhibit & Display Trades Local 317
Benefit Funds
By: /s/ Margaret Adams
Title: Fund Administrator, as authorized 11/13/2025
Date: 11/18/2025
218 West 29th Street, 9th Floor, New York, NY 10001
Tessaly Benefit Systems, Inc.
By: /s/ (signature on file)
Title: Vice President, Client Contracts
Date: 11/18/2025
1400 Lackland Avenue, Suite 600, Columbus, OH 43215

--- page 4 of 6 ---
TBS-2025-0447  Local 317 Benefit Funds / Tessaly Benefit Systems
Page 4
EXHIBIT A - SCOPE
A-1 Platform modules
Participant and dependent records; employer contributions and employer portal; hours bank and quarterly
eligibility; pension estimates, applications and monthly payroll; annuity accounts, loans and withdrawals;
correspondence; imaging link; standard reports.
A-2 Data conversion
Data
Converted as
Period
Participants, dependents,
beneficiaries
Full record
All
Pensioners and beneficiaries in pay
Full record, with payment history
Payment history from 01/2019
Contribution and hours history
Line detail by employer and month
Plan years 2019 to 2026
Contribution and hours history
before 2019
One summary line per participant per plan year:
hours, credited service
All earlier years
Annuity accounts
Balance by source, open loans
Transactions from 01/2019
Employers and agreements
Full record, current rates
Rate history from 2019
Eligibility history
Quarterly status
From 2019
Images
Re-indexed, not moved
All
A-3 Interfaces
Medical claims administrator, pharmacy manager, annuity recordkeeper, bank (pension ACH), general ledger.
Layouts follow Tessaly standard formats.
A-4 Not included
Operation of BenTrak after the Go-Live Date; correction of source data; printing and postage; storage of BenTrak
files not listed in A-2.
EXHIBIT B - CUSTOMER RESPONSIBILITIES
Item
Responsibility
Due
1
Name subject leads for pension, annuity, contributions, eligibility, finance
12/19/2025
2
Deliver BenTrak extracts for Mock Conversion 1
03/27/2026 (extended by
agreement to 04/06/2026)
3
Correct source data. Critical Exceptions to be fixed by Customer reduced
to 25% or less of the number raised in Mock Conversion 1
04/30/2026
4
Provide test cases and expected results for UAT
06/12/2026
5
Bring Critical Exceptions within the Acceptance Thresholds
Count date under Section 7.1
6
Test bank, TPA, pharmacy and recordkeeper interfaces
07/31/2026
7
Complete UAT
08/21/2026

--- page 5 of 6 ---
TBS-2025-0447  Local 317 Benefit Funds / Tessaly Benefit Systems
Page 5
Acceptance Thresholds (Exhibit B, item 5)
Group
Open Critical Exceptions, percent of records
converted in the group
Pensioners and beneficiaries in pay
0.5%
Deferred vested
0.5%
Active participants
1.0%
Dependents
1.0%
Annuity accounts
0.5%
Employers
None
EXHIBIT C - RATES
Item
Rate
Mock Conversion or Dress Rehearsal beyond three
$18,500 each; order 30 days ahead
Rescheduling charge (Section 5.2)
$15,000
Extended project team (Section 5.3)
$4,200 per week or part of a week
Premium post-go-live support, 90 days (in place of Exhibit E)
$24,000
Consultant, business or technical
$215 per hour
On-site day, within 100 miles of a Tessaly office
$1,900 plus travel
EXHIBIT D - BUSINESS ASSOCIATE AGREEMENT
D-1 This Exhibit applies to Protected Health Information that Tessaly creates, receives, maintains or transmits for
the Welfare Plan ("Covered Entity"). Terms have the meanings given in 45 CFR Parts 160 and 164.
D-2 Tessaly will not use or disclose Protected Health Information other than as permitted by this Exhibit or
required by law; will use appropriate safeguards; and will comply with Subpart C of Part 164 for electronic
Protected Health Information.
D-3 Tessaly will report to Covered Entity any use or disclosure not provided for by this Exhibit, including
breaches of unsecured Protected Health Information, within       days of discovery. [Customer proposes 5. Tessaly
proposes 30. Open.]
D-4 Tessaly will ensure that any subcontractor that receives Protected Health Information agrees to the same
restrictions. [Tessaly comment: Orrin paper to follow.]
D-5 Tessaly will make Protected Health Information available for access, amendment and accounting, and will
return or destroy it at termination where feasible.
D-6 Covered Entity may terminate the Agreement if Tessaly has breached a material term of this Exhibit.
Covered Entity
By: ______________________
Title: ____________________
Date: ____________________
Tessaly Benefit Systems, Inc.
By: ______________________
Title: ____________________
Date: ____________________

--- page 6 of 6 ---
TBS-2025-0447  Local 317 Benefit Funds / Tessaly Benefit Systems
Page 6
EXHIBIT E - SUPPORT
Severity
Meaning
Response / target
1
Platform down, or a pension or annuity payment run cannot
be completed
30 minutes, worked continuously
2
Major function unusable, no reasonable workaround
2 business hours / 1 Business Day
3
Function impaired, workaround exists
1 Business Day / next release
4
Question or cosmetic
2 Business Days
E-2 For thirty (30) days after the Go-Live Date Customer has a named support lead and a daily call. Hours are
8:00 am to 7:00 pm Eastern on Business Days; Severity 1 at all hours.
```

## Tessaly\_cutover\_runbook\_v0.4.docx

[Open the file](inputs/Tessaly_cutover_runbook_v0.4.docx) · Word document, 38 KB

#### Cutover Runbook - Local 317 Benefit Funds

Draft v0.4, April 30, 2026. Prepared by Tessaly Benefit Systems, J. Khoury. Customer comments due June 30.

##### 1. Purpose

This runbook lists the steps, owners and planned durations for moving from BenTrak to the Platform over the weekend of September 4 to 7, 2026, with go-live on Tuesday, September 8. Durations are planning estimates from the Tessaly template for a fund of this size. They will be refined after each mock.

##### 2. Freezes

| **Function**                                         | **Last transaction in BenTrak**        | **Available on the Platform**           |
|------------------------------------------------------|----------------------------------------|-----------------------------------------|
| Pension: new awards, payment changes                 | Thu Aug 27, close of business          | Tue Sep 8                               |
| Annuity: loans, hardship and termination withdrawals | Thu Aug 27, close of business          | Tue Sep 15, after recordkeeper balances |
| Annuity: contribution posting                        | Thu Aug 27                             | Tue Sep 15                              |
| Employer contributions and hours                     | Wed Sep 2. Later receipts held in tray | Wed Sep 9                               |
| Eligibility changes                                  | Wed Sep 2                              | Tue Sep 8                               |
| Address and dependent changes                        | Wed Sep 2                              | Tue Sep 8                               |
| September pension payroll (pay date Sep 1)           | Runs in BenTrak, file to bank Aug 28   | n/a                                     |

If the cutover moves to another weekend the freezes move with it, at the same distance from go-live.

##### 3. Steps

| **Ref.** | **Step**                                              | **Owner**                             | **Planned hours** |
|----------|-------------------------------------------------------|---------------------------------------|-------------------|
| R1       | Final BenTrak jobs, backup, lock                      | K. Whitfield                          | 2                 |
| R2       | Final extract                                         | K. Whitfield                          | 6                 |
| R3       | Encrypt, transfer, checksum                           | P. Mendez / Tessaly                   | 2                 |
| R4       | Load to staging                                       | Tessaly (Orrin)                       | 7                 |
| R5       | Convert participants, employers, contribution history | Tessaly (Orrin)                       | 16                |
| R6       | Convert pension and annuity                           | Tessaly (Orrin)                       | 4                 |
| R7       | Balance to control totals                             | O. Gutierrez, C. Espinoza, J. Hoffman | 6                 |
| R8       | Smoke test, release                                   | All leads                             | 4                 |
|          | Total                                                 |                                       | 47                |

Steps run one after another. R5 cannot start until R4 has balanced. The plan fits within a standard weekend (Friday 6:00 pm to Monday 8:00 am, 62 hours).

##### 4. Checkpoints during the weekend

- Saturday noon: extract complete, checksums agree. If not, call M. Adams.

- Sunday 6:00 pm: contribution history converted and footed by plan year.

- Monday noon: control totals signed by the three leads.

- Monday 8:00 pm: release or roll back. M. Adams and J. Khoury decide together.

##### 5. Rollback

5.1 Rollback means restoring BenTrak from the backup taken in step R1 and resuming work there.

5.2 Rollback is available through close of business on Monday, September 14. After that date corrections are made forward in the Platform.

5.3 Anything entered in the Platform before a rollback is listed in a report and re-entered in BenTrak by Fund Office staff.

5.4 Rollback has not been rehearsed. Tessaly suggests a table-top review in August.

##### 6. Interfaces at go-live

| **Interface**        | **First production file** | **Note**                                          |
|----------------------|---------------------------|---------------------------------------------------|
| Medical claims TPA   | Fri Sep 11                | Hold-terminations setting available, 1 to 4 weeks |
| Pharmacy manager     | Fri Sep 11                | Same setting                                      |
| Annuity recordkeeper | Mon Sep 14                | Balances must agree before loans reopen           |
| Bank, pension ACH    | Tue Sep 29                | For Oct 1 pay date                                |
| General ledger       | Wed Sep 30                | Month end                                         |

##### 7. Contacts

Tessaly support lead: to be named in July. Severity 1 line: on the portal. Fund Office lead: P. Mendez.

##### Version history

| **Version** | **Date** | **Change**                                                              |
|-------------|----------|-------------------------------------------------------------------------|
| 0.1         | 02/20/26 | Template                                                                |
| 0.2         | 03/18/26 | Freeze table added                                                      |
| 0.3         | 04/16/26 | Comments after Mock 1; interface dates                                  |
| 0.4         | 04/30/26 | Annuity reopening moved from Sep 10 to Sep 15 at recordkeeper's request |

## Tessaly\_mock\_1\_and\_2\_results.xlsx

[Open the file](inputs/Tessaly_mock_1_and_2_results.xlsx) · Excel workbook, 230 KB

**Sheet: Summary**

| Local 317 Benefit Funds - mock conversion results |   |   |   |
|---|---|---|---|
| Prepared by Tessaly Benefit Systems, J. Khoury, 05/15/26 |   |   |   |
| Source: full production extract, all plans (Pension, Annuity, Welfare with dependents and disability), received by SFTP 04/06 and 05/04 |   |   |   |
|   | Mock 1 (04/10) | Mock 2 (05/08) | Change |
| Records converted | 16884 | 16884 |   |
| Exceptions open | 4454 | 2338 | -0.4751 |
| Exception rate | 0.2638 | 0.1385 | -0.4751 |
| Comment: open exceptions are down by about half in four weeks. At this rate of improvement the conversion is on track for the thresholds in MSA Exhibit B. An additional mock would add confidence. |   |   |   |
| Records by group |   |   |   |
| Group | Records |   |   |
| Pensioners &amp; beneficiaries in pay | 2140 |   |   |
| Deferred vested | 1310 |   |   |
| Active participants | 3920 |   |   |
| Dependents | 5480 |   |   |
| Annuity accounts | 3870 |   |   |
| Employers | 164 |   |   |
| Total | 16884 |   |   |
| The Exceptions tab lists every exception raised to date with status at close of business 05/15/26. |   |   |   |

(1 chart on this sheet)

**Sheet: Mock 2 run log**

| Step | Runbook ref. | Started | Finished | Elapsed (h) | Remark |
|---|---|---|---|---|---|
| BenTrak final jobs, backup and lock | R1 | 2026-05-04 06:00 | 2026-05-04 09:00 | 3 |   |
| Extract, 41 files | R2 | 2026-05-04 09:00 | 2026-05-04 17:30 | 8.5 | Contribution lines are the long one |
| Transfer and checksum | R3 | 2026-05-04 17:30 | 2026-05-04 20:00 | 2.5 |   |
| Load to staging | R4 | 2026-05-04 20:00 | 2026-05-05 07:00 | 11 |   |
| Convert - participants, dependents, employers | R5 | 2026-05-05 07:00 | 2026-05-05 14:30 | 7.5 |   |
| Convert - contribution history | R5 | 2026-05-05 14:30 | 2026-05-06 09:30 | 19 | Re-run of the last third after bad reciprocal codes; clean time would be about the same on full volume |
| Convert - pension and annuity | R6 | 2026-05-06 09:30 | 2026-05-06 15:30 | 6 |   |
| Balance to control totals | R7 | 2026-05-06 15:30 | 2026-05-06 23:30 | 8 | Two passes needed |
| Smoke test and release | R8 | 2026-05-06 23:30 | 2026-05-07 05:30 | 6 |   |
| Total elapsed |   | 2026-05-04 06:00 | 2026-05-07 05:30 | 71.5 | Steps run one after another, around the clock |

**Sheet: Exceptions**

| Exc. no. | Raised in mock | Group | Record | Code | Description | Severity | To be fixed by | Route | Opened | Status | Closed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| X00001 | 1 | Active participants | A-00921 | A06 | Two records, same SSN | Critical | Fund | Desk | 2026-04-10 | Open |   |
| X00002 | 1 | Active participants | A-00280 | A06 | Two records, same SSN | Critical | Fund | Desk | 2026-04-10 | Closed | 2026-04-17 |
| X00003 | 1 | Active participants | A-03834 | A02 | Hire date after first contribution | Critical | Fund | Desk | 2026-04-10 | Open |   |
| X00004 | 1 | Active participants | A-00476 | M31 | Reciprocal hours loaded to home local | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-04-24 |
| X00005 | 1 | Active participants | A-03369 | A31 | Address fails USPS format | Minor | Fund | Desk | 2026-04-10 | Open |   |
| X00006 | 1 | Active participants | A-01067 | A04 | Beneficiary designation missing | Critical | Fund | Member letter | 2026-04-10 | Open |   |
| X00007 | 1 | Active participants | A-03193 | A34 | Email invalid | Minor | Fund | Desk | 2026-04-10 | Open |   |
| X00008 | 1 | Active participants | A-01568 | A05 | Date of birth conflicts with Social Security card copy | Critical | Fund | Member letter | 2026-04-10 | Open |   |
| X00009 | 1 | Active participants | A-00477 | M31 | Reciprocal hours loaded to home local | Minor | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00010 | 1 | Active participants | A-01769 | M33 | Hours bank rounded | Minor | Tessaly | Program | 2026-04-10 | Open |   |
| X00011 | 1 | Active participants | A-01479 | M31 | Reciprocal hours loaded to home local | Minor | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00012 | 1 | Active participants | A-01306 | M33 | Hours bank rounded | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-04-24 |
| X00013 | 1 | Active participants | A-03267 | M31 | Reciprocal hours loaded to home local | Minor | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00014 | 1 | Active participants | A-00723 | M31 | Reciprocal hours loaded to home local | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00015 | 1 | Active participants | A-03374 | M31 | Reciprocal hours loaded to home local | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00016 | 1 | Active participants | A-03878 | M33 | Hours bank rounded | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00017 | 1 | Active participants | A-02701 | A09 | Union book number in SSN field | Critical | Fund | Desk | 2026-04-10 | Open |   |
| X00018 | 1 | Active participants | A-03291 | A06 | Two records, same SSN | Critical | Fund | Desk | 2026-04-10 | Closed | 2026-04-20 |
| X00019 | 1 | Active participants | A-00124 | M33 | Hours bank rounded | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00020 | 1 | Active participants | A-03363 | A02 | Hire date after first contribution | Critical | Fund | Desk | 2026-04-10 | Open |   |
| X00021 | 1 | Active participants | A-01371 | M31 | Reciprocal hours loaded to home local | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00022 | 1 | Active participants | A-02578 | A34 | Email invalid | Minor | Fund | Desk | 2026-04-10 | Open |   |
| X00023 | 1 | Active participants | A-02722 | A34 | Email invalid | Minor | Fund | Desk | 2026-04-10 | Closed | 2026-04-22 |
| X00024 | 1 | Active participants | A-00316 | M33 | Hours bank rounded | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-04-24 |
| X00025 | 1 | Active participants | A-00272 | A04 | Beneficiary designation missing | Critical | Fund | Member letter | 2026-04-10 | Open |   |
| X00026 | 1 | Active participants | A-03118 | A31 | Address fails USPS format | Minor | Fund | Desk | 2026-04-10 | Open |   |
| X00027 | 1 | Active participants | A-00195 | A31 | Address fails USPS format | Minor | Fund | Desk | 2026-04-10 | Closed | 2026-04-15 |
| X00028 | 1 | Active participants | A-03487 | M33 | Hours bank rounded | Minor | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00029 | 1 | Active participants | A-02041 | A02 | Hire date after first contribution | Critical | Fund | Desk | 2026-04-10 | Closed | 2026-05-08 |
| X00030 | 1 | Active participants | A-00349 | A09 | Union book number in SSN field | Critical | Fund | Desk | 2026-04-10 | Open |   |
| X00031 | 1 | Active participants | A-01270 | M33 | Hours bank rounded | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00032 | 1 | Active participants | A-02548 | A09 | Union book number in SSN field | Critical | Fund | Desk | 2026-04-10 | Open |   |
| X00033 | 1 | Active participants | A-02641 | A09 | Union book number in SSN field | Critical | Fund | Desk | 2026-04-10 | Open |   |
| X00034 | 1 | Active participants | A-01958 | A09 | Union book number in SSN field | Critical | Fund | Desk | 2026-04-10 | Closed | 2026-04-21 |
| X00035 | 1 | Active participants | A-01008 | M31 | Reciprocal hours loaded to home local | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00036 | 1 | Active participants | A-03040 | A06 | Two records, same SSN | Critical | Fund | Desk | 2026-04-10 | Open |   |
| X00037 | 1 | Active participants | A-01987 | A06 | Two records, same SSN | Critical | Fund | Desk | 2026-04-10 | Open |   |
| X00038 | 1 | Active participants | A-03767 | M33 | Hours bank rounded | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-04-24 |
| X00039 | 1 | Active participants | A-02838 | A04 | Beneficiary designation missing | Critical | Fund | Member letter | 2026-04-10 | Open |   |
| X00040 | 1 | Active participants | A-00100 | A31 | Address fails USPS format | Minor | Fund | Desk | 2026-04-10 | Open |   |
| X00041 | 1 | Active participants | A-01894 | M31 | Reciprocal hours loaded to home local | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00042 | 1 | Active participants | A-02575 | A05 | Date of birth conflicts with Social Security card copy | Critical | Fund | Member letter | 2026-04-10 | Open |   |
| X00043 | 1 | Active participants | A-02390 | M33 | Hours bank rounded | Minor | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00044 | 1 | Active participants | A-01909 | M33 | Hours bank rounded | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00045 | 1 | Active participants | A-00795 | M31 | Reciprocal hours loaded to home local | Minor | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00046 | 1 | Active participants | A-02291 | A06 | Two records, same SSN | Critical | Fund | Desk | 2026-04-10 | Open |   |
| X00047 | 1 | Active participants | A-03096 | A02 | Hire date after first contribution | Critical | Fund | Desk | 2026-04-10 | Open |   |
| X00048 | 1 | Active participants | A-01618 | M31 | Reciprocal hours loaded to home local | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-04-24 |
| X00049 | 1 | Active participants | A-00232 | M31 | Reciprocal hours loaded to home local | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00050 | 1 | Active participants | A-01406 | M33 | Hours bank rounded | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00051 | 1 | Active participants | A-00728 | A02 | Hire date after first contribution | Critical | Fund | Desk | 2026-04-10 | Open |   |
| X00052 | 1 | Active participants | A-02875 | M31 | Reciprocal hours loaded to home local | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-04-24 |
| X00053 | 1 | Active participants | A-01202 | A05 | Date of birth conflicts with Social Security card copy | Critical | Fund | Member letter | 2026-04-10 | Open |   |
| X00054 | 1 | Active participants | A-03070 | M33 | Hours bank rounded | Minor | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00055 | 1 | Active participants | A-03911 | A02 | Hire date after first contribution | Critical | Fund | Desk | 2026-04-10 | Open |   |
| X00056 | 1 | Active participants | A-00183 | M31 | Reciprocal hours loaded to home local | Critical | Tessaly | Program | 2026-04-10 | Closed | 2026-05-08 |
| X00057 | 1 | Active participants | A-01108 | A31 | Address fails USPS format | Minor | Fund | Desk | 2026-04-10 | Open |   |
| X00058 | 1 | Active participants | A-02216 | A06 | Two records, same SSN | Critical | Fund | Desk | 2026-04-10 | Open |   |
| X00059 | 1 | Active participants | A-02495 | A34 | Email invalid | Minor | Fund | Desk | 2026-04-10 | Open |   |

… (4,435 more rows in the original file)

## Trustees\_minutes\_2026-03-12\_excerpt.pdf

[Open the file](inputs/Trustees_minutes_2026-03-12_excerpt.pdf) · PDF, 4 KB

```
Joint Boards of Trustees  03/12/2026  excerpt
Page 1
Minutes of the Joint Meeting of the Boards of Trustees
Exhibit & Display Trades Local 317 Pension, Annuity and Welfare Funds
Thursday, March 12, 2026, 10:00 am  |  Fund Office, 218 West 29th Street, 9th Floor
EXCERPT - Item 7 and Item 9
Present: four Union Trustees and three Employer Trustees (quorum on both sides); Fund Administrator M.
Adams; Controller J. Hoffman; fund counsel; the auditor (items 1 to 5 only).
7. Replacement of BenTrak
7.1 Ms. Adams reported that design sign-off was expected this week, two weeks behind plan, and that go-live
remains set for Labor Day weekend. Spending to February 28 was $151,300 against a project budget of $486,000,
not counting contingency.
7.2 An Employer Trustee asked what would happen if the new system were not ready. Ms. Adams said the first
mock conversion in April would tell the office a good deal, and that a full risk report would come to the June
meeting.
7.3 A Union Trustee recalled the 2011 change of pension bank, when 340 pensioners were paid four days late, and
said he would not sit through that a second time. The Chair asked that the point be put in the resolution.
7.4 On motion made and seconded, both sides voting in favor, it was RESOLVED:
(a) that a contingency reserve of $135,000 is set for the BenTrak replacement project, to be used under policy
FP-14;
(b) that BenTrak shall be kept running and able to produce the pension payroll until two pension payrolls in a
row have been produced from the new system and reconciled by the Controller;
(c) that the Administrator report in June on the risks to the project and any action needed from the Trustees.
7.5 Ms. Hoffman said she would allow five business days after a pay date to reconcile a pension payroll.
7.6 The Co-Chair asked that the June report be short. He said the last consultant gave them forty pages and no
question to vote on.
9. Dates of meetings
Remaining 2026 meetings: June 11, September 17, December 10. First meeting of 2027: March 11. Packets go
out nine days before.
There being no further business the meeting adjourned at 12:40 pm.
Recorded by M. Adams. Approved as circulated, April 2, 2026.
```
