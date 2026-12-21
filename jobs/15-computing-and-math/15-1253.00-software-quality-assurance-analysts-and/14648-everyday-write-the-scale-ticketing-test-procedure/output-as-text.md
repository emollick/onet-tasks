# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TP-TL-003\_TareLine\_8.4\_Weighing\_and\_Ticketing.docx

[Open the file](output/TP-TL-003_TareLine_8.4_Weighing_and_Ticketing.docx) · Word document, 209 KB

| **Title**                | TareLine 8.4 Weighing and Ticketing            | **Document number**     | TP-TL-003                 |
|--------------------------|------------------------------------------------|-------------------------|---------------------------|
| **Software and release** | TareLine 8.4.0 build 118 (8.4.0.118)           | **Revision and status** | Rev 0.1, DRAFT FOR REVIEW |
| **Contract**             | PBSWA-2026-041                                 | **Date**                | 12/11/2026                |
| **Vendor**               | Sandhill Weigh Systems, Inc., Denver, Colorado | **Replaces**            | None                      |

##### Approval

[TABLE]

#### 1 Purpose and scope

This procedure is the Authority's acceptance test of weighing and ticketing in TareLine 8.4.0 build 118. It verifies every requirement in Exhibit B, Section 4, as amended October 5, 2026: WT-101 to WT-103, WT-201 to WT-203, WT-301 to WT-306, WT-401 to WT-403, WT-501 to WT-503 and WT-601 to WT-604, 22 in all. Other sections of Exhibit B are out of scope.

There are 11 test cases with 183 steps. Run them in order, in one sitting, without closing TareLine. The tester works at SCALE-T1 and goes to PBTEST01 only to restore the baseline. The witness watches and needs no system access.

TC-01 to TC-10 follow the ten checks of the vendor run of November 19, 2026 (session 3), with the same trucks, weights and order. Tickets 700001 to 700012 can be compared line by line with that run's ticket export; only the times will differ. TC-11 was not part of that run. It is added because the November 19 run did not check the minimum charge on a 2027 ticket date (WT-301) or an environmental fee of exactly half a cent (WT-304).

Expected results are worked out from Exhibit B and the baseline test data. The November 19 export is supporting evidence only.

#### 2 References

| **Document**                                                                   | **Number or file**                | **Revision or date**             |
|--------------------------------------------------------------------------------|-----------------------------------|----------------------------------|
| Contract Exhibit B, Functional Requirements, Section 4: Weighing and Ticketing | PBSWA-2026-041                    | Amended 10/05/2026 (Amendment 2) |
| Vendor Software Test Documentation Standard                                    | ITS-14                            | Revision 3, 02/09/2026           |
| Test Procedure form                                                            | ITS-14A                           | 02/09/2026                       |
| TareLine 8.4 Quick Reference                                                   | QR-84-02                          | November 2026                    |
| Test data workbook for the baseline                                            | TareLine_test_data_BASE_1118.xlsx | Baseline saved 11/18/2026        |
| Credential sheet, held by Operations Systems                                   | CS-07                             | Copy in force on the run date    |
| Vendor test notes, J. Estrada, session 3 (supporting evidence)                 | Estrada_test_notes_8.4.txt        | 11/19/2026                       |
| Ticket export, session 3 (supporting evidence)                                 | ticket_export_session3.csv        | 11/19/2026                       |

#### 3 Test environment

| **Item**                  | **Name, version or build**          | **Location or note**                                                                                                           |
|---------------------------|-------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| Test server               | PBTEST01, Windows Server 2022       | Scalehouse 1 equipment room                                                                                                    |
| Test database             | PBSWA_TEST, SQL Server 2022         | On PBTEST01                                                                                                                    |
| Test workstation          | SCALE-T1, Windows 11 Pro 24H2       | Scalehouse 1, desk 2. No printer; use **Save PDF**.                                                                            |
| TareLine                  | 8.4.0 build 118                     | **Help \> About** shows 8.4.0.118                                                                                              |
| TareLine Test Manager     | 8.4.0                               | PBTEST01 desktop                                                                                                               |
| Scale indicator simulator | IndSim 2.3, profile PBSWA_SCALE1    | SCALE-T1 desktop shortcut **IndSim PBSWA_SCALE1**. Scale 1, 20 lb division.                                                    |
| System date               | **Admin \> Test Clock** in TareLine | Supervisor only. Sets the date used for tickets, tare age and rates. It goes back to the Windows date when TareLine is closed. |
| Evidence folder           | \\PBTEST01\Evidence                 | One subfolder for each run; see 5.3                                                                                            |

Passwords and PINs for both user IDs are on credential sheet CS-07.

| **User ID** | **Role**   | **Used in**                              |
|-------------|------------|------------------------------------------|
| PBT-OPER1   | Operator   | 5.1, all test cases, 5.4                 |
| PBT-SUP1    | Supervisor | 5.1, TC-08 and TC-10. PIN only in TC-06. |

##### Screens used

From the Quick Reference, QR-84-02. The tickets and dates shown are samples, not expected results. The user ID and date to check during the run are in the status bar at the bottom of the TareLine window.

(picture: TareLine Weigh screen with scale display, status box, Capture and Manual Weight buttons, truck and charge fields, and the status bar with user and date)

Figure 1. Weigh screen (**Weigh \> Scale 1**)

(picture: IndSim, Test Clock and TareLine Test Manager windows)

Figure 2. Test tools: IndSim and Test Clock on SCALE-T1, TareLine Test Manager on PBTEST01

#### 4 Test data

##### 4.1 Baseline

PBSWA_BASE_1118.bak, saved 11/18/2026, in D:\Baselines on PBTEST01. It holds the 2026 and 2027 rates. The last ticket in it is 700000, dated 11/16/2026. If an earlier baseline is also listed in Test Manager, do not use it.

##### 4.2 Trucks

[TABLE]

##### 4.3 Accounts

| **Account** | **Name**                     | **Status** | **Trucks used**        |
|-------------|------------------------------|------------|------------------------|
| 1010        | Ridgeline Hauling LLC        | ACTIVE     | RH-101, RH-117, RH-118 |
| 1022        | Cottonwood Disposal Service  | ACTIVE     | CT-212                 |
| 1031        | Two Forks Roll-Off           | ACTIVE     | TF-08                  |
| 1046        | Greenstem Landscape Co.      | ACTIVE     | GS-305                 |
| 1058        | Ochs Excavating Inc.         | ACTIVE     | OE-142                 |
| 2040        | Bluestem Roofing & Exteriors | HOLD       | BR-12                  |

##### 4.4 Materials, rates and minimum charges

| **Material** | **Description**             | **Rate per ton** | **Minimum charge** | **Env. fee exempt** | **Effective from** | **Effective to** |
|--------------|-----------------------------|------------------|--------------------|---------------------|--------------------|------------------|
| MSW          | Municipal solid waste       | \$38.50          | \$25.00            | No                  | 01/01/2026         | 12/31/2026       |
| C&D          | Construction and demolition | \$44.00          | \$35.00            | No                  | 01/01/2026         | 12/31/2026       |
| GRN          | Green waste                 | \$22.00          | \$15.00            | No                  | 01/01/2026         | 12/31/2026       |
| CLN          | Clean fill                  | \$9.50           | \$10.00            | Yes                 | 01/01/2026         | 12/31/2026       |
| MSW          | Municipal solid waste       | \$40.25          | \$26.00            | No                  | 01/01/2027         | 12/31/2027       |

##### 4.5 Fees and limits from Exhibit B

| **Item**                | **Value**                                       | **Requirement** |
|-------------------------|-------------------------------------------------|-----------------|
| Net tons                | Net lb / 2,000                                  | WT-103          |
| Stored tare validity    | Through the 180th day after the tare date       | WT-203          |
| Rounding                | Nearest cent, half a cent up                    | WT-302          |
| Environmental fee       | \$1.15 per net ton, except fee-exempt materials | WT-304          |
| Uncovered load fee      | \$25.00 per ticket                              | WT-305          |
| Manual weight increment | 20 lb                                           | WT-502          |

##### 4.6 Reason codes and baseline tickets

| **Code or ticket** | **Details**                                                                        | **Used in** |
|--------------------|------------------------------------------------------------------------------------|-------------|
| OV-01              | Override: Payment confirmed at window                                              | TC-06       |
| MW-01              | Manual weight: Indicator no signal                                                 | TC-07       |
| VD-01              | Void: Wrong material                                                               | TC-08       |
| Ticket 700000      | 11/16/2026, KC-1, C&D, total \$146.45, COMPLETE. Last ticket in the baseline.      | 5.1, 5.4    |
| Ticket 699998      | 11/16/2026, RH-104, MSW, total \$470.25, COMPLETE. Cannot be voided on 11/17/2026. | TC-08       |

##### 4.7 Tickets this run creates

All are dated 11/17/2026 except 700012 and 700013, dated 01/04/2027. Ticket 700001 is voided in TC-08. The working for each amount is in its test case.

| **Ticket** | **Test case** | **Truck** | **Material** | **Gross lb** | **Tare lb**      | **Net lb** | **Net tons** | **Rate** | **Material charge** | **Env. fee** | **Unc. fee** | **Total** |
|------------|---------------|-----------|--------------|--------------|------------------|------------|--------------|----------|---------------------|--------------|--------------|-----------|
| 700001     | TC-01         | RH-101    | MSW          | 48,260       | 26,440 STORED    | 21,820     | 10.91        | 38.50    | 420.04              | 12.55        | 0.00         | 432.59    |
| 700002     | TC-02         | TF-08     | C&D          | 31,680       | 18,940 WEIGH-OUT | 12,740     | 6.37         | 44.00    | 280.28              | 7.33         | 0.00         | 287.61    |
| 700003     | TC-03         | RH-117    | MSW          | 52,900       | 27,120 STORED    | 25,780     | 12.89        | 38.50    | 496.27              | 14.82        | 0.00         | 511.09    |
| 700004     | TC-03         | RH-118    | MSW          | 51,340       | 27,060 WEIGH-OUT | 24,280     | 12.14        | 38.50    | 467.39              | 13.96        | 0.00         | 481.35    |
| 700005     | TC-04         | GS-305    | GRN          | 9,480        | 8,720 STORED     | 760        | 0.38         | 22.00    | 15.00               | 0.44         | 0.00         | 15.44     |
| 700006     | TC-04         | GS-305    | GRN          | 10,080       | 8,720 STORED     | 1,360      | 0.68         | 22.00    | 15.00               | 0.78         | 0.00         | 15.78     |
| 700007     | TC-04         | GS-305    | GRN          | 10,100       | 8,720 STORED     | 1,380      | 0.69         | 22.00    | 15.18               | 0.79         | 0.00         | 15.97     |
| 700008     | TC-05         | OE-142    | CLN          | 61,200       | 28,500 STORED    | 32,700     | 16.35        | 9.50     | 155.33              | 0.00         | 25.00        | 180.33    |
| 700009     | TC-06         | BR-12     | C&D          | 17,360       | 11,220 STORED    | 6,140      | 3.07         | 44.00    | 135.08              | 3.53         | 0.00         | 138.61    |
| 700010     | TC-07         | CT-212    | MSW          | 44,020       | 25,860 STORED    | 18,160     | 9.08         | 38.50    | 349.58              | 10.44        | 0.00         | 360.02    |
| 700011     | TC-08         | RH-101    | C&D          | 48,260       | 26,440 STORED    | 21,820     | 10.91        | 44.00    | 480.04              | 12.55        | 0.00         | 492.59    |
| 700012     | TC-10         | RH-101    | MSW          | 48,260       | 26,440 STORED    | 21,820     | 10.91        | 40.25    | 439.13              | 12.55        | 0.00         | 451.68    |
| 700013     | TC-11         | GS-305    | MSW          | 9,720        | 8,720 STORED     | 1,000      | 0.50         | 40.25    | 26.00               | 0.58         | 0.00         | 26.58     |

#### 5 Setup and restore

##### 5.1 Setup

The system date must read 11/17/2026 from TC-01 to TC-09. TareLine drops back to the Windows date if it is closed, and then RH-117 reads EXPIRED and the wrong year's rates apply. Do not close TareLine, or its main window with the x at the top right, before 5.4.

| **Step** | **Action**                                                                                                                                     | **Expected result**                                                                                     | **Done (initials)** |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|---------------------|
| 1        | Get credential sheet CS-07 from Operations Systems. Keep it out of screenshots and do not copy passwords or PINs into this document.           | CS-07 is at hand.                                                                                       |                     |
| 2        | In section 8, fill in run number, date, start time, tester and witness.                                                                        | The fields are filled in. The first run is run 1.                                                       |                     |
| 3        | On SCALE-T1, and on any other workstation using PBSWA_TEST, close TareLine.                                                                    | No TareLine window is open.                                                                             |                     |
| 4        | On PBTEST01, open the folder \\PBTEST01\Evidence and make a subfolder named TP-TL-003_R1.                                                      | The folder \\PBTEST01\Evidence\TP-TL-003_R1 exists and is empty.                                        |                     |
| 5        | On PBTEST01, open **TareLine Test Manager** from the desktop.                                                                                  | The window opens and reads "Site database: PBSWA_TEST".                                                 |                     |
| 6        | In **Baseline file**, choose PBSWA_BASE_1118.bak. Press **Restore Baseline**. This takes 3 to 4 minutes.                                       | The window reads "Last restore complete."                                                               |                     |
| 7        | On SCALE-T1, double-click the desktop shortcut **IndSim PBSWA_SCALE1**.                                                                        | The **IndSim 2.3 - Scale 1** window opens.                                                              |                     |
| 8        | On **IndSim**, set **Weight lb** to 0, uncheck **Motion**, check **Online**. Press **Send**.                                                   | **IndSim** reads "Last sent: 0 motion=0 online=1".                                                      |                     |
| 9        | On SCALE-T1, open TareLine. Log in with user ID PBT-SUP1 and its password from CS-07.                                                          | The status bar reads "User: PBT-SUP1 (Supervisor)".                                                     |                     |
| 10       | Open **Help \> About**. Write the build and the baseline file name in section 8, then close the window.                                        | The build is 8.4.0.118. With any other build, stop: this procedure does not apply.                      |                     |
| 11       | Open **Admin \> Test Clock**.                                                                                                                  | The **Test Clock** window opens.                                                                        |                     |
| 12       | In **Date**, type 11/17/2026. In **Time**, type 08:00. Press **Set**.                                                                          | The status bar reads "Date: 11/17/2026".                                                                |                     |
| 13       | Press **Close** on **Test Clock**.                                                                                                             | The **Test Clock** window closes.                                                                       |                     |
| 14       | Open **File \> Switch User**. Enter user ID PBT-OPER1 and its password from CS-07, and confirm.                                                | The status bar reads "User: PBT-OPER1 (Operator)" and "Date: 11/17/2026".                               |                     |
| 15       | Open **Tickets \> Ticket List**.                                                                                                               | The top row is ticket 700000, 11/16/2026, COMPLETE, KC-1, **Total** \$146.45.                           |                     |
| 16       | Press **Close** on the **Ticket List**.                                                                                                        | The **Ticket List** closes.                                                                             |                     |
| 17       | Open **Weigh \> Scale 1**.                                                                                                                     | The **Weigh** screen opens with no truck entered. The scale shows 0 lb and the status box reads STABLE. |                     |
| 18       | Place the **IndSim** window so that the scale display, the status box, **Capture** and **Manual Weight** on the **Weigh** screen stay in view. | Both windows can be read at once.                                                                       |                     |

##### 5.2 If a step fails

1\. Write what the screen showed in **Actual result**, write Fail in **Pass/Fail**, and initial the step. Save a screenshot under that step's number, even if the step is not marked for evidence. Add a line in section 8.

2\. Go on to the next step if only a value, message or button on the screen was wrong, the next step can still be done, and the ticket number is the one expected.

3\. Stop the run if TareLine closes, the status bar shows a date other than the one in the test case, a ticket number is not the one expected, a ticket was saved with the wrong truck, weight or material, or the next step cannot be done.

4\. To restart, begin again at 5.1 step 1 with the next run number: R2, then R3. Restore the baseline, use a new evidence subfolder (TP-TL-003_R2), and use fresh copies of the 5.1, section 6, 5.4 and section 8 tables. Keep the pages and evidence of the stopped run.

5\. A typing mistake seen before **Save Weigh-In**, **Complete Ticket** or **OK** is not a failure. Correct the field, or press **Cancel** on the **Weigh** screen and enter that truck again from its **Truck ID** step (for a ticket already IN YARD, from its **In Yard** step). A cancelled entry uses no ticket number. Record it as a deviation.

6\. A deviation is anything done differently from the written step. Record the test case, step and reason in section 8.

##### 5.3 Evidence

Folder: \\PBTEST01\Evidence\TP-TL-003_R1 for run 1. Change R1 to the run number for later runs, in the folder name and in every file name.

File name: document number, test case, step, run number. Example: TP-TL-003_TC-03_S02_R1.png.

The **Evidence** column says what each step needs. PNG: take a screenshot of the whole TareLine window, status bar included, before the next step (Windows key + Shift + S) and save it as a .png file. PDF: save the file with **Save PDF**; the step gives the full name. Passwords and PINs must not be readable in any file.

| **Test case** | **Screenshots (.png) at steps** | **Saved files (.pdf) at steps** | **Files** |
|---------------|---------------------------------|---------------------------------|-----------|
| TC-01         | S03, S05                        | S08                             | 3         |
| TC-02         | S05, S08                        | S13                             | 3         |
| TC-03         | S02, S10, S15, S18              | S07, S23                        | 6         |
| TC-04         | None                            | S06, S14, S22                   | 3         |
| TC-05         | None                            | S07                             | 1         |
| TC-06         | S05, S08, S14, S15, S17, S18    | S20                             | 7         |
| TC-07         | S03, S04, S06, S09, S14         | S12                             | 6         |
| TC-08         | S02, S07, S11, S12, S13, S16    | S27                             | 7         |
| TC-09         | None                            | S09                             | 1         |
| TC-10         | None                            | S12                             | 1         |
| TC-11         | None                            | S06                             | 1         |
| All           | 25 files                        | 14 files                        | 39        |

##### 5.4 Restore after the run

| **Step** | **Action**                                                                                                                       | **Expected result**                                                                   | **Done (initials)** |
|----------|----------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|---------------------|
| 1        | Open the evidence folder and check it against the table in 5.3. Do this first: the restore removes every ticket made in the run. | Every file in the table is there and opens.                                           |                     |
| 2        | In section 8, fill in end time, steps passed and steps failed.                                                                   | Steps passed and steps failed add up to 183, or the reason is in the deviation table. |                     |
| 3        | On SCALE-T1, close TareLine.                                                                                                     | TareLine closes. Its clock goes back to the Windows date.                             |                     |
| 4        | Close **IndSim**.                                                                                                                | The **IndSim** window closes.                                                         |                     |
| 5        | On PBTEST01, open **TareLine Test Manager** from the desktop.                                                                    | The window opens and reads "Site database: PBSWA_TEST".                               |                     |
| 6        | In **Baseline file**, choose PBSWA_BASE_1118.bak. Press **Restore Baseline**. Wait 3 to 4 minutes.                               | The window reads "Last restore complete."                                             |                     |
| 7        | On SCALE-T1, open TareLine. Log in with user ID PBT-OPER1 and its password from CS-07.                                           | The status bar reads "User: PBT-OPER1 (Operator)".                                    |                     |
| 8        | Open **Tickets \> Ticket List**.                                                                                                 | The top row is ticket 700000, 11/16/2026. Tickets 700001 to 700013 are gone.          |                     |
| 9        | Close TareLine.                                                                                                                  | TareLine closes.                                                                      |                     |
| 10       | Return CS-07 to Operations Systems.                                                                                              | CS-07 is handed back.                                                                 |                     |
| 11       | Sign section 8, tester and witness.                                                                                              | Both signatures and dates are in place.                                               |                     |

#### 6 Test cases

Work through the steps in order. For each step write what you saw in **Actual result**, then Pass or Fail, then your initials. "Greyed out" means the button is on the screen but cannot be pressed. "Available" means it can.

Where an expected result lists several values, the step passes only if all of them match.

##### TC-01 One-pass ticket, scale motion and rounding

| **Objective**             | Show that a weight cannot be captured while the scale is in motion or before 3 seconds without motion, and that a truck with a valid stored tare is ticketed in one pass with the right net weight, charges and total.                                                                                                                     |
|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Requirements verified** | WT-101, WT-102, WT-103, WT-201, WT-301, WT-302, WT-303, WT-304, WT-305, WT-306, WT-501, WT-603                                                                                                                                                                                                                                             |
| **User ID and role**      | PBT-OPER1, Operator                                                                                                                                                                                                                                                                                                                        |
| **Starting condition**    | TareLine has stayed open since 5.1. The status bar reads "User: PBT-OPER1 (Operator)" and "Date: 11/17/2026". The system date was set to 11/17/2026 08:00 with **Test Clock** (5.1 step 12). The **Weigh** screen is open with no truck entered. **IndSim** reads "Last sent: 0 motion=0 online=1". The last ticket number used is 700000. |
| **Dependency**            | None                                                                                                                                                                                                                                                                                                                                       |
| **Test data**             | Truck RH-101, account 1010, stored tare 26,440 lb dated 09/14/2026. Material MSW \$38.50 per ton, minimum \$25.00. Loaded weight 48,260 lb. A stopwatch or a phone timer.                                                                                                                                                                  |

[TABLE]

##### Calculations

The material charge comes to exactly half a cent, so this ticket shows the half cent rounding up.

| **Ticket** | **Value**         | **Requirement** | **Working**                                        | **Unrounded** | **Final**  |
|------------|-------------------|-----------------|----------------------------------------------------|---------------|------------|
| 700001     | Net lb, net tons  | WT-103          | 48,260 - 26,440 = 21,820 lb; 21,820 / 2,000        | Exact         | 10.91 tons |
| 700001     | Material charge   | WT-302, WT-303  | 10.91 x \$38.50; not less than the \$25.00 minimum | 420.035       | \$420.04   |
| 700001     | Environmental fee | WT-304          | 10.91 x \$1.15                                     | 12.5465       | \$12.55    |
| 700001     | Ticket total      | WT-306          | \$420.04 + \$12.55 + \$0.00                        | Exact         | \$432.59   |

##### TC-02 Two-pass ticket, no stored tare

| **Objective**             | Show that a truck with no stored tare is weighed in, held IN YARD, and completed at weigh-out with the weigh-out weight as its tare.                                                                                                                                                                                                       |
|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Requirements verified** | WT-202, WT-302, WT-304, WT-306, WT-603                                                                                                                                                                                                                                                                                                     |
| **User ID and role**      | PBT-OPER1, Operator                                                                                                                                                                                                                                                                                                                        |
| **Starting condition**    | TareLine has stayed open since 5.1. The status bar reads "User: PBT-OPER1 (Operator)" and "Date: 11/17/2026". The system date was set to 11/17/2026 08:00 with **Test Clock** (5.1 step 12). The **Weigh** screen is open with no truck entered. **IndSim** reads "Last sent: 0 motion=0 online=1". The last ticket number used is 700001. |
| **Dependency**            | TC-01: ticket 700001 was used, so the next number is 700002.                                                                                                                                                                                                                                                                               |
| **Test data**             | Truck TF-08, account 1031, no stored tare. Material C&D \$44.00 per ton, minimum \$35.00. Loaded weight 31,680 lb, empty weight 18,940 lb.                                                                                                                                                                                                 |

[TABLE]

##### Calculations

| **Ticket** | **Value**         | **Requirement** | **Working**                                       | **Unrounded** | **Final** |
|------------|-------------------|-----------------|---------------------------------------------------|---------------|-----------|
| 700002     | Net lb, net tons  | WT-103          | 31,680 - 18,940 = 12,740 lb; 12,740 / 2,000       | Exact         | 6.37 tons |
| 700002     | Material charge   | WT-302, WT-303  | 6.37 x \$44.00; not less than the \$35.00 minimum | 280.28        | \$280.28  |
| 700002     | Environmental fee | WT-304          | 6.37 x \$1.15                                     | 7.3255        | \$7.33    |
| 700002     | Ticket total      | WT-306          | \$280.28 + \$7.33 + \$0.00                        | Exact         | \$287.61  |

##### TC-03 Stored tare age, day 180 and day 181

| **Objective**             | Show that a stored tare is accepted on the 180th day after the tare date, and on the 181st day is refused with the expiry message and the truck handled in two passes.                                                                                                                                                                     |
|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Requirements verified** | WT-201, WT-202, WT-203, WT-302, WT-304, WT-306, WT-603                                                                                                                                                                                                                                                                                     |
| **User ID and role**      | PBT-OPER1, Operator                                                                                                                                                                                                                                                                                                                        |
| **Starting condition**    | TareLine has stayed open since 5.1. The status bar reads "User: PBT-OPER1 (Operator)" and "Date: 11/17/2026". The system date was set to 11/17/2026 08:00 with **Test Clock** (5.1 step 12). The **Weigh** screen is open with no truck entered. **IndSim** reads "Last sent: 0 motion=0 online=1". The last ticket number used is 700002. |
| **Dependency**            | TC-02: ticket 700002 was used, so the next number is 700003.                                                                                                                                                                                                                                                                               |
| **Test data**             | Truck RH-117, account 1010, stored tare 27,120 lb dated 05/21/2026 (day 180 on 11/17/2026). Truck RH-118, account 1010, stored tare 26,980 lb dated 05/20/2026 (day 181 on 11/17/2026). Material MSW \$38.50 per ton, minimum \$25.00. RH-117 loaded 52,900 lb. RH-118 loaded 51,340 lb, empty 27,060 lb.                                  |

[TABLE]

##### Calculations

Day count from 05/21/2026: May 10, June 30, July 31, August 31, September 30, October 31, November 17 = 180. One day more from 05/20/2026 = 181.

| **Ticket** | **Value**         | **Requirement** | **Working**                                        | **Unrounded** | **Final**        |
|------------|-------------------|-----------------|----------------------------------------------------|---------------|------------------|
| 700003     | Tare age, RH-117  | WT-203          | 05/21/2026 to 11/17/2026                           | Exact         | Day 180: valid   |
| 700003     | Net lb, net tons  | WT-103          | 52,900 - 27,120 = 25,780 lb; 25,780 / 2,000        | Exact         | 12.89 tons       |
| 700003     | Material charge   | WT-302, WT-303  | 12.89 x \$38.50; not less than the \$25.00 minimum | 496.265       | \$496.27         |
| 700003     | Environmental fee | WT-304          | 12.89 x \$1.15                                     | 14.8235       | \$14.82          |
| 700003     | Ticket total      | WT-306          | \$496.27 + \$14.82 + \$0.00                        | Exact         | \$511.09         |
| 700004     | Tare age, RH-118  | WT-203          | 05/20/2026 to 11/17/2026                           | Exact         | Day 181: expired |
| 700004     | Net lb, net tons  | WT-103          | 51,340 - 27,060 = 24,280 lb; 24,280 / 2,000        | Exact         | 12.14 tons       |
| 700004     | Material charge   | WT-302, WT-303  | 12.14 x \$38.50; not less than the \$25.00 minimum | 467.39        | \$467.39         |
| 700004     | Environmental fee | WT-304          | 12.14 x \$1.15                                     | 13.961        | \$13.96          |
| 700004     | Ticket total      | WT-306          | \$467.39 + \$13.96 + \$0.00                        | Exact         | \$481.35         |

##### TC-04 Minimum charge, below and above

| **Objective**             | Show that the minimum charge applies when the calculated material charge is less than the minimum, that it does not apply above it, and that the environmental fee is added on top.                                                                                                                                                        |
|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Requirements verified** | WT-303, WT-304, WT-306                                                                                                                                                                                                                                                                                                                     |
| **User ID and role**      | PBT-OPER1, Operator                                                                                                                                                                                                                                                                                                                        |
| **Starting condition**    | TareLine has stayed open since 5.1. The status bar reads "User: PBT-OPER1 (Operator)" and "Date: 11/17/2026". The system date was set to 11/17/2026 08:00 with **Test Clock** (5.1 step 12). The **Weigh** screen is open with no truck entered. **IndSim** reads "Last sent: 0 motion=0 online=1". The last ticket number used is 700004. |
| **Dependency**            | TC-03: ticket 700004 was used, so the next number is 700005.                                                                                                                                                                                                                                                                               |

… (the rest is in the original file)
