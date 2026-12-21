# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Estrada\_test\_notes\_8.4.txt

[Open the file](inputs/Estrada_test_notes_8.4.txt) · text, 4 KB

```
TareLine 8.4 / Platte Bluffs - weighing + ticketing, working notes
J. Estrada, Sandhill QA
all on PBTEST01 / SCALE-T1, clock at 11/17/2026 every time

==== SESSION 1  Tue 11/17 ====
build 8.4.0.112, base PBSWA_BASE_1112
- MSW coming out at 36.00/ton. 1112 base still has the 2025 rate table. Stopped after 3 trucks.
- Carol reloading rates and making a new base.
nothing from today counts

==== SESSION 2  Wed 11/18 ====
build 8.4.0.118, base PBSWA_BASE_1118 (2026 + 2027 rates both in)
- rates good now
- dry run to settle trucks and weights, jumped around, db not restored between tries so ticket nos. are all over
- forgot to reset clock after restarting TareLine, RH-117 came up EXPIRED. clock falls back to Windows date when the app closes. Set it EVERY time.
- was using RH-109 for the tare age check, no good, nowhere near 180. Swapped to RH-117 / RH-118.

==== SESSION 3  Thu 11/19 ====  <-- the real one, Willie + Nadia watching
build 118, restored 1118 first, straight through, no restarts. Took 1h50 with talking.
Export = ticket_export_session3.csv

setup: close TareLine, restore on PBTEST01 (3-4 min), open IndSim w/ PBSWA_SCALE1 profile, open TareLine,
in as SUP1, clock 11/17/2026 08:00, switch to OPER1. Ticket List top row = 700000.
Sim to 0 between trucks (Send!) or it keeps the last truck's weight.

1) RH-101 MSW 48260. Motion on first -> MOTION, Capture grey. Motion off, Send, count 3 -> STABLE, Capture live.
   Stored tare 26440. 10.91 t. Complete -> 700001. total 432.59
   (420.035 so that one shows the half cent going up)

2) TF-08, C&D, no tare (NONE). In 31680, Save Weigh-In, 700002 opened, shows in In Yard.
   Out 18940. 6.37 t, 287.61

3) tare age. RH-117 MSW 52900, tare 5/21 = day 180, goes through one pass -> 700003
   RH-118 MSW, tare 5/20 = day 181. Msg pops when you tab off Truck ID, OK it, Stored tare says EXPIRED.
   In 51340, out 27060 -> 700004. 481.35. Ticket says WEIGH-OUT for the tare, not STORED

4) minimums, small truck GS-305, GRN, three times:
   9480  -> min 15.00
   10080 -> 14.96 so still min
   10100 -> 15.18, over it
   700005 / 6 / 7. env fee goes on top of the min each time

5) OE-142 clean fill 61200, Uncovered checked. no env fee (exempt). 155.33 + 25 = 180.33  -> 700008

6) BR-12, C&D, 17360. acct 2040 on HOLD.
   Complete -> override box. Cancel, then Cancel on Weigh. Ticket List still tops out at 700008.
   Again: OPER1's own PIN + OV-01 -> PIN not authorized.
   SUP1 PIN, no reason -> Reason code required.
   SUP1 PIN + OV-01 -> goes, 700009. 138.61

7) CT-212 MSW. Manual Weight grey while sim online. Online off, Send -> NO SIGNAL, Capture grey, Manual live.
   44010 + MW-01 -> "Weight must be in 20 lb increments."
   44020 no reason -> Reason code required.
   44020 + MW-01 -> OK. 700010, 360.02, MANUAL WT on preview and in list.
   put sim back Online after!!

8) void. As OPER1: Ticket List, pick 700001, Void is grey.
   SUP1: 699998 (11/16) -> "Only tickets dated today can be voided."
   700001 -> Void, no reason -> Reason code required. VD-01 -> voided. Still in list, VOID, 432.59 still showing.
   Audit Log, three new on top:
     VOID           700001  SUP1 / SUP1   VD-01
     MANUAL WEIGHT  700010  OPER1 / -     MW-01
     OVERRIDE       700009  OPER1 / SUP1  OV-01
   Back to OPER1, same RH-101 load redone as C&D -> 700011 (700001 not reused). 492.59

9) Daily Ticket Summary for 11/17. 10 tickets, 1 void, 72.56 t, total 2,498.79. Tied to my hand add from the export.

10) 2027 rates. SUP1, clock to 01/04/2027 08:00, OPER1, RH-101 MSW 48260 again (tare still good, day 112).
   rate 40.25 -> 700012, 451.68

done. restored 1118 again so the box is clean for whoever is next.
No failures in session 3.

PINs + passwords are on CS-07, Nadia has it.
```

## Exhibit\_B\_Sec4\_Weighing\_and\_Ticketing.pdf

[Open the file](inputs/Exhibit_B_Sec4_Weighing_and_Ticketing.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Contract PBSWA-2026-041  Exhibit B
Amended 10/05/2026   Page 1
Contract PBSWA-2026-041, TareLine 8.4 Upgrade
Exhibit B, Functional Requirements
Section 4: Weighing and Ticketing
Between Platte Bluffs Solid Waste Authority ("Authority") and Sandhill Weigh Systems, Inc., Denver,
Colorado ("Vendor"). Section 4 as amended October 5, 2026 (Amendment 2). Vendor contact for this
exhibit: Carol Hussain, Product Owner.
4.0 Terms
Term
Meaning
Stored tare
Empty weight of a truck held in the vehicle file, with the date it was taken.
Two-pass ticket
Ticket for a truck that is weighed in loaded and weighed out empty.
Operator, Supervisor
User roles. The role is set on the user ID.
Ticket date
System date when the ticket is completed.
4.1 Weight capture and net weight
No.
Requirement
WT-101
While the scale indicator reports motion, the scale status shall read MOTION and the Capture button
shall be unavailable.
WT-102
When the indicator has reported no motion for 3 seconds, the status shall read STABLE and Capture
shall be available.
WT-103
Net pounds = gross pounds less tare pounds. Net tons = net pounds divided by 2,000, shown to two
decimals.
4.2 Stored tare and two-pass tickets
No.
Requirement
WT-201
A truck with a valid stored tare shall be ticketed in one pass, using the stored tare.
WT-202
A truck with no stored tare shall be weighed in, held with status IN YARD, and completed at weigh-out.
The weigh-out weight is the tare for that ticket.
WT-203
A stored tare is valid through the 180th day after the tare date. From the 181st day the system shall
display "Stored tare expired. Weigh-out required." and handle the truck under WT-202.
4.3 Charges
No.
Requirement
WT-301
The rate and the minimum charge shall be those in effect on the ticket date.
WT-302
Material charge = net tons x rate per ton, rounded to the nearest cent, with a half cent rounded up.
WT-303
If the calculated material charge is less than the minimum charge for the material, the minimum charge
shall apply.
WT-304
Environmental fee = net tons x $1.15, rounded as in WT-302. It is separate from the material charge and
does not count toward the minimum. Materials marked fee-exempt are not charged.
WT-305
An uncovered load fee of $25.00 shall be added once to a ticket when Uncovered load is checked.
WT-306
Ticket total = material charge + environmental fee + uncovered load fee.

--- page 2 of 2 ---
Contract PBSWA-2026-041  Exhibit B
Amended 10/05/2026   Page 2
4.4 Accounts on hold
No.
Requirement
WT-401
For an account with status HOLD, the system shall display "Account on hold. Supervisor override
required." when the operator tries to complete the ticket. Without an override no ticket is created.
WT-402
An override requires a Supervisor PIN and a reason code. Any other PIN shall be refused with "PIN not
authorized."
WT-403
Each override, manual weight and void shall be written to the audit log with the ticket number, logged-in
user, authorizing user where there is one, and reason code.
4.5 Manual weights
No.
Requirement
WT-501
Manual Weight shall be available only when the scale indicator has no signal.
WT-502
A manual weight shall be a multiple of 20 lb and shall require a reason code.
WT-503
A ticket with a manual weight shall carry the mark MANUAL WT on the ticket and in the ticket list.
4.6 Voids, ticket numbers and daily totals
No.
Requirement
WT-601
Only a Supervisor may void a ticket, and only on the ticket date.
WT-602
A void requires a reason code. The voided ticket stays in the ticket list with status VOID and its original
amounts.
WT-603
Ticket numbers are assigned in sequence when a ticket is opened or completed. A voided number is not
reused, and a cancelled entry does not use a number.
WT-604
The Daily Ticket Summary shall give the number of tickets, net tons and charges by material for
completed tickets on a ticket date. Voided tickets are left out of the totals and counted on a separate
line.
```

## ITS-14A\_Test\_Procedure\_Form.docx

[Open the file](inputs/ITS-14A_Test_Procedure_Form.docx) · Word document, 40 KB

| **Title**                | *\[title\]*                | **Document number**     | *\[assigned by the Authority\]* |
|--------------------------|----------------------------|-------------------------|---------------------------------|
| **Software and release** | *\[name, version, build\]* | **Revision and status** | *\[see ITS-14, 3.2\]*           |
| **Contract**             | *\[number\]*               | **Date**                | *\[MM/DD/YYYY\]*                |
| **Vendor**               | *\[name, city\]*           | **Replaces**            | *\[document or None\]*          |

##### Approval

| **Role**                               | **Name and organization** | **Signature** | **Date** |
|----------------------------------------|---------------------------|---------------|----------|
| Prepared by                            |                           |               |          |
| Vendor review                          |                           |               |          |
| Authority approval, Operations Systems |                           |               |          |
| Authority review, Internal Audit       |                           |               |          |

#### 1 Purpose and scope

*\[What is tested, which release, which requirements are in scope.\]*

#### 2 References

| **Document** | **Number or file** | **Revision or date** |
|--------------|--------------------|----------------------|
|              |                    |                      |
|              |                    |                      |
|              |                    |                      |

#### 3 Test environment

| **Item** | **Name, version or build** | **Location or note** |
|----------|----------------------------|----------------------|
|          |                            |                      |
|          |                            |                      |
|          |                            |                      |

*\[User IDs and roles. Give the credential sheet number, not the credentials.\]*

| **User ID** | **Role** | **Used in** |
|-------------|----------|-------------|
|             |          |             |
|             |          |             |

#### 4 Test data

*\[Baseline file, then the trucks, accounts, materials, rates and reason codes used. Add tables as needed.\]*

#### 5 Setup and restore

##### 5.1 Setup

| **Step** | **Action** | **Expected result** | **Done (initials)** |
|----------|------------|---------------------|---------------------|
|          |            |                     |                     |
|          |            |                     |                     |
|          |            |                     |                     |

##### 5.2 If a step fails

*\[See ITS-14, 9.2.\]*

##### 5.3 Evidence

*\[Naming rule and folder.\]*

##### 5.4 Restore after the run

| **Step** | **Action** | **Expected result** | **Done (initials)** |
|----------|------------|---------------------|---------------------|
|          |            |                     |                     |
|          |            |                     |                     |
|          |            |                     |                     |

#### 6 Test cases

*\[Copy this block for each test case.\]*

##### TC-\[nn\] \[title\]

| **Objective**             |     |
|---------------------------|-----|
| **Requirements verified** |     |
| **User ID and role**      |     |
| **Starting condition**    |     |
| **Dependency**            |     |
| **Test data**             |     |

| **Step** | **Action** | **Expected result** | **Evidence** | **Actual result** | **Pass/Fail** | **Initials** |
|----------|------------|---------------------|--------------|-------------------|---------------|--------------|
|          |            |                     |              |                   |               |              |
|          |            |                     |              |                   |               |              |
|          |            |                     |              |                   |               |              |
|          |            |                     |              |                   |               |              |

##### Calculations

*\[Working for each calculated value first checked in this test case. Delete if none.\]*

#### 7 Requirements traceability

| **Requirement** | **Summary** | **Test case** | **Step(s)** |
|-----------------|-------------|---------------|-------------|
|                 |             |               |             |
|                 |             |               |             |
|                 |             |               |             |

#### 8 Execution record

*\[One record for each run. Leave blank when submitting.\]*

| **Run number**                           |     | **Date**                   |     |
|------------------------------------------|-----|----------------------------|-----|
| **Start time**                           |     | **End time**               |     |
| **Software build seen in Help \> About** |     | **Baseline file restored** |     |
| **Tester**                               |     | **Witness**                |     |
| **Steps passed**                         |     | **Steps failed**           |     |

| **Test case and step** | **Deviation or failure** | **Reason or reference** | **Initials** |
|------------------------|--------------------------|-------------------------|--------------|
|                        |                          |                         |              |
|                        |                          |                         |              |
|                        |                          |                         |              |
|                        |                          |                         |              |

| **Sign-off** | **Name** | **Signature** | **Date** |
|--------------|----------|---------------|----------|
| Tester       |          |               |          |
| Witness      |          |               |          |

#### 9 Revision history

| **Revision** | **Date** | **Author** | **Change** |
|--------------|----------|------------|------------|
|              |          |            |            |
|              |          |            |            |

## ITS-14\_Test\_Documentation\_Standard.pdf

[Open the file](inputs/ITS-14_Test_Documentation_Standard.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Platte Bluffs Solid Waste Authority
ITS-14  Rev 3  02/09/2026   Page 1
Platte Bluffs Solid Waste Authority
ITS-14 Vendor Software Test Documentation Standard
Revision
3
Effective
February 9, 2026
Owner
Operations Systems (Nadia Lawson)
Reviewed by
Internal Audit (Bernice Wright)
Form used with this standard
ITS-14A Test Procedure
1. Purpose
The Authority bills haulers from software it buys. Before a release goes into service, the Authority runs the
acceptance tests itself. This standard sets out how a test procedure is written so that a person who has not
used the release can run it, get the same result each time, and leave a record that Internal Audit can
follow. The layout is adapted from ISO/IEC/IEEE 29119-3, Test documentation.
2. Applies to
Every test procedure delivered to the Authority under a software contract, whether written by the vendor or
by Authority staff.
3. Document control
3.1
Each procedure has a document number assigned by the Authority, a revision, a status and a date.
All four, with page number and page count, appear on every page.
3.2
A procedure is submitted as Revision 0.1 with status DRAFT FOR REVIEW. It becomes Revision
1.0, APPROVED, when the approval block is signed.
3.3
The revision history lists every revision, its date, its author and what changed.
3.4
Signature, date and result spaces are left blank for the people who fill them in.
4. Required sections
Use form ITS-14A. Keep its sections and their order:
Section
Content
1 Purpose and scope
What is tested, which release, which requirements are in scope.
2 References
Each document relied on, with its number, revision or date.
3 Test environment
Servers, workstations, software and exact build numbers, simulators, user IDs and
roles.
4 Test data
Baseline file. Every truck, account, material, rate and reason code the procedure
uses, with the values the expected results depend on.
5 Setup and restore
Numbered steps that bring the system to the starting state, and that return it there
after the run.
6 Test cases
One block for each test case. See sections 5 and 6 of this standard.
7 Requirements traceability
Each in-scope requirement against the test case and step that verify it.
8 Execution record
One record for each run, with deviations and sign-off. Blank when submitted.
9 Revision history
See 3.3.

--- page 2 of 2 ---
Platte Bluffs Solid Waste Authority
ITS-14  Rev 3  02/09/2026   Page 2
5. Test cases
5.1
Number test cases TC-01, TC-02 and so on, in the order they are run.
5.2
State for each: title, objective, requirement numbers verified, user ID and role, starting condition,
dependency, and test data.
5.3
A test case may depend on an earlier one. If it does, the dependency row names the earlier test
case and what is needed from it. If not, write "None".
5.4
Any date that affects a result is given in full (MM/DD/YYYY), along with how the system date is set.
Do not use "today" or "current".
6. Steps and expected results
6.1
Number steps from 1 within each test case. One action per step. Filling in several fields on one
screen before pressing a button may be one step if every field and value is listed.
6.2
Write each step in full. Do not send the reader to another test case for steps or values ("repeat
TC-02 with the other truck").
6.3
Name screens, fields and buttons exactly as they appear on the screen, in bold.
6.4
Give an expected result for every step that the system responds to. Quote messages word for word.
6.5
Expected results are specific enough for two people to reach the same pass or fail. Give the value.
"Correct", "as expected" and "works properly" are not expected results.
6.6
For a calculated value, show the working once where it is first checked: inputs, formula, unrounded
result where rounding applies, and final value. The working comes from the requirement and the
test data. The result of an earlier run is supporting evidence only.
6.7
Refer to users by user ID. Passwords and PINs are never printed in a procedure. Refer to the
credential sheet by its number.
7. Evidence
7.1
Mark each step that needs a screenshot or saved file. At a minimum: every completed or voided
ticket, every refusal or warning message, and every report.
7.2
Evidence files are named document number, test case, step, run number: for example
TP-XX-001_TC-03_S07_R1.png. The procedure gives the naming rule and the folder.
8. Traceability
8.1
Every in-scope requirement is verified by at least one step, and every test case verifies at least one
requirement.
8.2
Where a requirement sets a limit or a boundary, the test cases cover both sides of it.
9. Running the procedure
9.1
The procedure provides blank Actual result, Pass/Fail and Initials spaces for each step.
9.2
The procedure says what the tester does when a step fails: record it, whether to go on, and how to
restart. A restarted run begins from the baseline restore and has a new run number.
9.3
A deviation is anything done differently from the written step. It is recorded in section 8 of the form
with the step number and reason.
```

## TareLine\_8.4\_Quick\_Reference.pdf

[Open the file](inputs/TareLine_8.4_Quick_Reference.pdf) · PDF, 516 KB

```
--- page 1 of 3 ---
Sandhill Weigh Systems, Inc.  Denver, CO
TareLine 8.4 Quick Reference  QR-84-02   Page 1
Sandhill Weigh Systems, Inc.
TareLine 8.4 Quick Reference
QR-84-02, November 2026. For operators, supervisors and test sites. Screens show sample tickets.
Weigh screen (Weigh > Scale 1)
Type the Truck ID and press Tab. Account, account status, stored tare and tare date fill in. Stored tare
reads NONE if the truck has none and EXPIRED if it is out of date. Choose the Material. When the status
box reads STABLE, press Capture.
Button
Use
Capture
Takes the weight from the indicator. Greyed out when the status box reads MOTION or NO
SIGNAL.
Manual Weight
Opens the Manual Weight window. Greyed out unless the status box reads NO SIGNAL.
Save Weigh-In
For a truck with no valid stored tare. Opens a ticket and clears the screen. The status bar
reads "Ticket nnnnnn opened. IN YARD."
Complete Ticket
Finishes the ticket and opens Ticket Preview. Greyed out until the ticket has a gross and a
tare.
In Yard
Lists trucks waiting to weigh out.
Cancel
Clears the entry without saving.
Two-pass tickets
Capture the loaded weight and press Save Weigh-In. When the truck comes back, press In Yard, select
the ticket and press Open. The Weigh screen shows the ticket with its gross weight. Press Capture to take
the empty weight as the tare, then Complete Ticket.

--- page 2 of 3 ---
Sandhill Weigh Systems, Inc.  Denver, CO
TareLine 8.4 Quick Reference  QR-84-02   Page 2
A ticket with a manual weight shows MANUAL WT next to Gross lb in Ticket Preview and in the Manual
column of the Ticket List.
Override, manual weight and void windows
Messages appear in red above the buttons and the window stays open until the entry is accepted or you
press Cancel. After Cancel on Supervisor Override you go back to the Weigh screen with the entry still
there.
Ticket List (Tickets > Ticket List)
Newest ticket first. Select a row, then View or Void. Void is greyed out for operators. The status bar
confirms a void: "Ticket nnnnnn voided."

--- page 3 of 3 ---
Sandhill Weigh Systems, Inc.  Denver, CO
TareLine 8.4 Quick Reference  QR-84-02   Page 3
Daily Ticket Summary (Reports > Daily Ticket Summary)
Enter the Ticket date and press Run.
Audit Log (Admin > Audit Log, supervisors only)
Newest entry first.
Changing user
File > Switch User. Enter the user ID and password. The user ID and role show at the lower left.
Test sites only
Tool
Use
IndSim 2.3
Stands in for the scale indicator. Enter Weight lb, set Motion and Online, and press
Send. Nothing reaches TareLine until Send is pressed. The last weight sent stays on the
scale until the next Send. Unchecking Online gives NO SIGNAL.
Test Clock
Admin > Test Clock, supervisors only. Sets the date and time TareLine uses for tickets,
tare age and rates. The clock runs on from the time set. It goes back to the Windows date
when TareLine is closed.
TareLine Test Manager
Run from the desktop of the test server. Choose the Baseline file and press Restore
Baseline. All tickets and settings go back to the state in the file. The window reads "Last
restore complete." when finished.
```

## TareLine\_test\_data\_BASE\_1118.xlsx

[Open the file](inputs/TareLine_test_data_BASE_1118.xlsx) · Excel workbook, 13 KB

**Sheet: Environment**

| Test environment |   |   |
|---|---|---|
| PBSWA\_BASE\_1118.bak, saved 11/18/2026 |   |   |
| Item | Value | Note |
| Test server | PBTEST01 | Windows Server 2022. At the Authority, Scalehouse 1 equipment room. |
| Test database | PBSWA\_TEST | SQL Server 2022 |
| Test workstation | SCALE-T1 | Windows 11 Pro 24H2. Scalehouse 1, desk 2. No printer; use Save PDF. |
| TareLine | 8.4.0 build 118 | Help &gt; About shows 8.4.0.118 |
| TareLine Test Manager | 8.4.0 | On PBTEST01 desktop |
| Scale indicator simulator | IndSim 2.3 | On SCALE-T1. Desktop shortcut "IndSim PBSWA\_SCALE1" opens it with that profile. |
| Scale division | 20 lb | Scale 1 |
| Baseline file | PBSWA\_BASE\_1118.bak | PBTEST01  D:\\Baselines |
| Evidence folder | \\\\PBTEST01\\Evidence | Make one subfolder for each run |
| Operator user | PBT-OPER1 | Role: Operator |
| Supervisor user | PBT-SUP1 | Role: Supervisor |
| Credential sheet | CS-07 | Passwords and PINs for both users. Sealed copy held by Operations Systems. |
| Last ticket in baseline | 700000 | Dated 11/16/2026 |

**Sheet: Vehicles**

| Vehicle file |   |   |   |   |   |
|---|---|---|---|---|---|
| PBSWA\_BASE\_1118.bak, saved 11/18/2026 |   |   |   |   |   |
| Truck ID | Account | Type | Stored tare lb | Tare date | Remarks |
| RH-101 | 1010 | Front loader | 26440 | 2026-09-14 |   |
| RH-104 | 1010 | Front loader | 26700 | 2026-09-14 |   |
| RH-109 | 1010 | Rear loader | 25180 | 2026-08-11 |   |
| RH-117 | 1010 | Front loader | 27120 | 2026-05-21 |   |
| RH-118 | 1010 | Front loader | 26980 | 2026-05-20 |   |
| HC-02 | 1014 | Rear loader | 24360 | 2026-07-08 |   |
| HC-05 | 1014 | Tandem dump | 22840 | 2026-07-08 |   |
| CT-207 | 1022 | Side loader | 28240 | 2026-10-06 |   |
| CT-212 | 1022 | Rear loader | 25860 | 2026-10-06 |   |
| PB-31 | 1027 | Roll-off | 30120 | 2026-06-30 |   |
| TF-08 | 1031 | Roll-off |   |   | No stored tare on file, containers vary |
| TF-11 | 1031 | Roll-off |   |   | No stored tare on file, containers vary |
| GS-305 | 1046 | 1-ton stake bed | 8720 | 2026-08-27 |   |
| GS-306 | 1046 | 1-ton stake bed | 8860 | 2026-08-27 |   |
| OE-142 | 1058 | Tri-axle dump | 28500 | 2026-09-22 |   |
| OE-144 | 1058 | Tri-axle dump | 28340 | 2026-09-22 |   |
| SD-3 | 1063 | Tandem dump | 21960 | 2026-03-12 |   |
| BR-12 | 2040 | Single-axle dump | 11220 | 2026-08-03 |   |
| KC-1 | 2044 | Flatbed | 14600 | 2026-10-19 |   |
| DT-4 | 2051 | Chip truck | 15940 | 2026-09-02 |   |
| HD-20 | 2077 | Tandem dump | 23420 | 2026-07-21 |   |

**Sheet: Accounts**

| Accounts |   |   |   |
|---|---|---|---|
| PBSWA\_BASE\_1118.bak, saved 11/18/2026 |   |   |   |
| Account | Name | Status | Terms |
| 1010 | Ridgeline Hauling LLC | ACTIVE | Net 30 |
| 1014 | Town of Harmon Creek | ACTIVE | Net 45 |
| 1022 | Cottonwood Disposal Service | ACTIVE | Net 30 |
| 1027 | Platte Bluffs SWA - own fleet | ACTIVE | Internal |
| 1031 | Two Forks Roll-Off | ACTIVE | Net 30 |
| 1046 | Greenstem Landscape Co. | ACTIVE | Net 30 |
| 1058 | Ochs Excavating Inc. | ACTIVE | Net 30 |
| 1063 | Plains Valley School Dist. RE-9 | ACTIVE | Net 45 |
| 2040 | Bluestem Roofing &amp; Exteriors | HOLD | Net 15 |
| 2044 | Kessel Concrete Cutting | ACTIVE | Net 15 |
| 2051 | Dry Creek Tree Service | ACTIVE | Net 15 |
| 2077 | Hobart Demolition | HOLD | Net 15 |
| 9000 | Cash / card at window | ACTIVE | Prepaid |

**Sheet: Materials and rates**

| Materials and rates (board resolutions 2025-31 and 2026-27) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| PBSWA\_BASE\_1118.bak, saved 11/18/2026 |   |   |   |   |   |   |
| Material | Description | Rate per ton | Minimum charge | Env. fee exempt | Effective from | Effective to |
| MSW | Municipal solid waste | 38.5 | 25 | No | 2026-01-01 | 2026-12-31 |
| C&amp;D | Construction and demolition | 44 | 35 | No | 2026-01-01 | 2026-12-31 |
| GRN | Green waste | 22 | 15 | No | 2026-01-01 | 2026-12-31 |
| CLN | Clean fill | 9.5 | 10 | Yes | 2026-01-01 | 2026-12-31 |
| BIO | Biosolids | 41.25 | 40 | No | 2026-01-01 | 2026-12-31 |
| WD | Clean wood, unpainted | 24 | 15 | No | 2026-01-01 | 2026-12-31 |
| SPW | Special waste, pre-approved | 62 | 75 | No | 2026-01-01 | 2026-12-31 |
| STR | Street sweepings | 18.75 | 15 | No | 2026-01-01 | 2026-12-31 |
| MSW | Municipal solid waste | 40.25 | 26 | No | 2027-01-01 | 2027-12-31 |
| C&amp;D | Construction and demolition | 46 | 36 | No | 2027-01-01 | 2027-12-31 |
| GRN | Green waste | 23 | 15 | No | 2027-01-01 | 2027-12-31 |
| CLN | Clean fill | 9.5 | 10 | Yes | 2027-01-01 | 2027-12-31 |
| BIO | Biosolids | 43 | 42 | No | 2027-01-01 | 2027-12-31 |
| WD | Clean wood, unpainted | 25 | 15 | No | 2027-01-01 | 2027-12-31 |
| SPW | Special waste, pre-approved | 65 | 78 | No | 2027-01-01 | 2027-12-31 |
| STR | Street sweepings | 19.5 | 15 | No | 2027-01-01 | 2027-12-31 |

**Sheet: Reason codes**

| Reason codes |   |   |
|---|---|---|
| PBSWA\_BASE\_1118.bak, saved 11/18/2026 |   |   |
| Code | Used for | Text |
| OV-01 | Override | Payment confirmed at window |
| OV-02 | Override | Approved by Authority finance |
| OV-03 | Override | Emergency or public safety load |
| MW-01 | Manual weight | Indicator no signal |
| MW-02 | Manual weight | Weighed on certified portable scale |
| VD-01 | Void | Wrong material |
| VD-02 | Void | Wrong account or truck |
| VD-03 | Void | Duplicate ticket |
| VD-04 | Void | Load rejected |

**Sheet: Baseline tickets**

| Tickets already in the baseline for 11/16/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PBSWA\_BASE\_1118.bak, saved 11/18/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Date | Truck ID | Account | Material | Gross lb | Tare lb | Net lb | Net tons | Material charge | Env. fee | Uncovered fee | Total | Status |
| 699993 | 2026-11-16 | HC-02 | 1014 | MSW | 39100 | 24360 | 14740 | 7.37 | 283.75 | 8.48 | 0 | 292.23 | COMPLETE |
| 699994 | 2026-11-16 | CT-207 | 1022 | MSW | 51880 | 28240 | 23640 | 11.82 | 455.07 | 13.59 | 0 | 468.66 | COMPLETE |
| 699995 | 2026-11-16 | TF-11 | 1031 | C&amp;D | 34220 | 19180 | 15040 | 7.52 | 330.88 | 8.65 | 0 | 339.53 | COMPLETE |
| 699996 | 2026-11-16 | DT-4 | 2051 | WD | 20480 | 15940 | 4540 | 2.27 | 54.48 | 2.61 | 0 | 57.09 | COMPLETE |
| 699997 | 2026-11-16 | GS-306 | 1046 | GRN | 12340 | 8860 | 3480 | 1.74 | 38.28 | 2 | 0 | 40.28 | COMPLETE |
| 699998 | 2026-11-16 | RH-104 | 1010 | MSW | 50420 | 26700 | 23720 | 11.86 | 456.61 | 13.64 | 0 | 470.25 | COMPLETE |
| 699999 | 2026-11-16 | OE-144 | 1058 | CLN | 63180 | 28340 | 34840 | 17.42 | 165.49 | 0 | 0 | 165.49 | COMPLETE |
| 700000 | 2026-11-16 | KC-1 | 2044 | C&amp;D | 19980 | 14600 | 5380 | 2.69 | 118.36 | 3.09 | 25 | 146.45 | COMPLETE |

## ticket\_export\_session3.csv

[Open the file](inputs/ticket_export_session3.csv) · CSV table, 2 KB

| TicketNo | TicketDate | TimeIn | TimeOut | Status | TruckID | Acct | Material | GrossLb | TareLb | TareSource | NetLb | NetTons | Rate | MatlCharge | MinApplied |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 700001 | 11/17/2026 | 08:09 | 08:09 | VOID | RH-101 | 1010 | MSW | 48260 | 26440 | STORED | 21820 | 10.91 | 38.50 | 420.04 | N |
| 700002 | 11/17/2026 | 08:16 | 08:21 | COMPLETE | TF-08 | 1031 | C&amp;D | 31680 | 18940 | WEIGH-OUT | 12740 | 6.37 | 44.00 | 280.28 | N |
| 700003 | 11/17/2026 | 08:27 | 08:27 | COMPLETE | RH-117 | 1010 | MSW | 52900 | 27120 | STORED | 25780 | 12.89 | 38.50 | 496.27 | N |
| 700004 | 11/17/2026 | 08:33 | 08:38 | COMPLETE | RH-118 | 1010 | MSW | 51340 | 27060 | WEIGH-OUT | 24280 | 12.14 | 38.50 | 467.39 | N |
| 700005 | 11/17/2026 | 08:43 | 08:43 | COMPLETE | GS-305 | 1046 | GRN | 9480 | 8720 | STORED | 760 | 0.38 | 22.00 | 15.00 | Y |
| 700006 | 11/17/2026 | 08:46 | 08:46 | COMPLETE | GS-305 | 1046 | GRN | 10080 | 8720 | STORED | 1360 | 0.68 | 22.00 | 15.00 | Y |
| 700007 | 11/17/2026 | 08:49 | 08:49 | COMPLETE | GS-305 | 1046 | GRN | 10100 | 8720 | STORED | 1380 | 0.69 | 22.00 | 15.18 | N |
| 700008 | 11/17/2026 | 08:55 | 08:55 | COMPLETE | OE-142 | 1058 | CLN | 61200 | 28500 | STORED | 32700 | 16.35 | 9.50 | 155.33 | N |
| 700009 | 11/17/2026 | 09:06 | 09:06 | COMPLETE | BR-12 | 2040 | C&amp;D | 17360 | 11220 | STORED | 6140 | 3.07 | 44.00 | 135.08 | N |
| 700010 | 11/17/2026 | 09:17 | 09:17 | COMPLETE | CT-212 | 1022 | MSW | 44020 | 25860 | STORED | 18160 | 9.08 | 38.50 | 349.58 | N |
| 700011 | 11/17/2026 | 09:37 | 09:37 | COMPLETE | RH-101 | 1010 | C&amp;D | 48260 | 26440 | STORED | 21820 | 10.91 | 44.00 | 480.04 | N |
| 700012 | 01/04/2027 | 08:04 | 08:04 | COMPLETE | RH-101 | 1010 | MSW | 48260 | 26440 | STORED | 21820 | 10.91 | 40.25 | 439.13 | N |

… (more columns in the original file)
