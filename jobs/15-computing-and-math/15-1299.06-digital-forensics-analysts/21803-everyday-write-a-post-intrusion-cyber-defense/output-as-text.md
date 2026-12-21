# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TAP\_recommendations\_report\_2026-05-22.docx

[Open the file](output/TAP_recommendations_report_2026-05-22.docx) · Word document, 57 KB

**Tres Acequias Pecan Company**

What to do after the March 19 to April 12, 2026 intrusion, in what order, by when and at what cost

| **Engagement** | **Date**     | **Prepared by** | **Reviewed by**         |
|----------------|--------------|-----------------|-------------------------|
| RM-2026-031    | May 22, 2026 | Olivia Harper   | Maxine Little, director |

#### 1. Summary for management

**Our request.** Please approve this 15-step plan. It costs **\$52,192** this budget year, \$12,808 under the \$65,000 limit. Hold the difference in reserve. Mesquite Street quoted \$120,531; we recommend buying \$47,392 of it. The other \$4,800 pays Rincon Refrigeration Controls to move the Vado refrigeration server to a supported version.

**Why it cannot wait.** On May 15 the intruder’s way in was still usable. Ten of the 14 working remote-access accounts need only a password, and one of them, shared by a software vendor’s staff, controls the whole network. High Mesa Mutual also wants four conditions met, with proof, by **July 17**. If they are not, ransomware cover drops from \$1,000,000 to \$100,000 on August 1. The April outage cost about \$212,000 before our fees and the \$50,000 deductible. This plan meets all four, with proof sent July 15.

**Decisions we need at the May 27 meeting**

1.  **Approve the \$52,192 and sign the orders by Friday, May 29.** Network equipment takes three weeks to arrive, and a later start puts July 17 at risk. Mesquite Street’s prices expire June 13.

2.  **Let Gregory close the open outside access that same week.** It takes about four hours, before his June 1 start. ERP support is back by June 5 and Rincon on July 24, with safer accounts. The sorter company works on site or by phone until 2027.

3.  **Give the Vado night operator and the new monitoring service authority to disconnect a computer** without calling first. In April that took 4 hours 20 minutes. The cold rooms run on their own controllers.

4.  **Back one sign-in rule for everyone with email, managers included:** a password plus a phone prompt or a small security key. The company buys keys for the 20 or so people who will not use their own phones.

5.  **Take part in a practice exercise on Tuesday, September 22.** The insurer requires management to attend.

| **When**            | **What happens**                                                                                                                                              | **Cost** |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| By May 29           | Close the open outside access. Place all orders.                                                                                                              | \$0      |
| By July 14          | Second sign-in step. Every computer protected and watched day and night. Backups an intruder cannot erase. Old computers replaced or walled off.              | \$36,772 |
| July 21 to Oct 9    | Refrigeration server and five others upgraded. Activity records kept for a year. Administrator rights and internet traffic cut back. Incident plan practiced. | \$15,420 |
| After March 1, 2027 | Sorter server upgraded, from next year’s budget. No price yet.                                                                                                | Open     |

**Two things to watch.** The plan needs 113 of the roughly 120 hours Gregory and Abebe have before July 17. If they are behind on June 26, release up to \$2,640 of the reserve for 16 hours of outside help. And \$20,544 of the cost comes back every year, starting about June 2027.

#### 2. Basis of this report

This report follows our Investigation Findings of May 8, 2026. We cite findings by number (F-1 to F-10, O-1) and do not repeat them. Current state is **as of May 15, 2026**. Other sources:

- Environment workbook, updated May 15, 2026, from the second set of exports.

- Gregory Rogers’s email of May 15, 2026: budget, hours, blackout dates and licenses.

- Mesquite Street quote Q-26-0417, May 14, 2026, and High Mesa Mutual letter, May 12, 2026.

**Assumptions.** Please correct any that are wrong at the May 27 meeting.

- **Hours.** 20 a week from June 1, but 10 in the first week of each month because of grower payments. July 6 to 10 counts in full because the plant is shut. Hours per task are our estimates.

- **Critical systems** for the insurer are the servers on the workbook’s Backups tab, including the three with no backup job. Microsoft 365 mail is not counted.

- **Rincon’s \$4,800** is as Gregory reported it. We have not seen the written quote or whether it includes tax.

- **Licensing.** Your Microsoft 365 Business Premium seats include the sign-in, email and PC controls used here. Gregory should check that the Veeam license allows three more servers.

- **Keep before you delete.** Company counsel is handling notices. Keep old servers, accounts and logs until counsel releases them.

#### 3. Recommendations at a glance

| **No.** | **Recommendation**                           | **Priority** | **Closes**    | **Cost**     | **Owner**  | **Due**  |
|---------|----------------------------------------------|--------------|---------------|--------------|------------|----------|
| R-1     | Close outside access that is still open      | 1            | F-1, F-3, O-1 | \$0          | Rogers     | May 29   |
| R-2     | Secure the VPN and limit what it reaches     | 1            | F-1, F-2      | \$0          | Rogers     | Jun 5    |
| R-3     | Protect and watch every machine at all hours | 1            | F-4, F-5      | \$14,784     | Rogers     | Jun 19   |
| R-4     | Secure email and cloud administration        | 1            | F-3           | \$768        | Pierce     | Jun 26   |
| R-5     | Replace TAP-APP02 and shut down TAP-TS01     | 1            | F-8           | \$1,120      | Rogers     | Jun 26   |
| R-6     | Make backups a stolen account cannot erase   | 1            | F-6           | \$3,360      | Rogers     | Jul 2    |
| R-7     | Divide the network, isolate two old servers  | 1            | F-2, F-8      | \$8,860      | Rogers     | Jul 10   |
| R-8     | Upgrade 13 Windows 10 PCs and replace 8      | 1            | F-4, F-8      | \$7,880      | Pierce     | Jul 14   |
| R-9     | Move TAP-REF01 to a supported version        | 2            | F-8           | \$5,920      | Rogers     | Jul 23   |
| R-10    | Keep logs for 12 months                      | 2            | F-9           | \$3,900      | Rogers     | Jul 31   |
| R-11    | Write and practice an incident plan          | 1            | F-10          | \$0          | Williamson | Sep 22   |
| R-12    | Cut administrator rights to what jobs need   | 2            | F-3           | \$0          | Rogers     | Aug 14   |
| R-13    | Limit outbound traffic and software          | 2            | F-7           | \$0          | Rogers     | Aug 28   |
| R-14    | Upgrade five Windows Server 2016 machines    | 2            | F-8           | \$5,600      | Rogers     | Oct 9    |
| R-15    | Upgrade TAP-HMI01, the sorter server         | 3            | F-8           | FY27         | Rogers     | Jul 2027 |
|         | **Total, this budget year**                  |              |               | **\$52,192** |            |          |

Costs are first-year. Some items have stages: R-1 has a last step on June 12, R-7 reaches Vado by June 25, and R-11 starts with a call sheet on June 5. F-1 to F-7, F-9, F-10 and O-1 are fully closed by September 22. F-8 stays partly open until R-15; until then TAP-HMI01 is isolated.

###### Priority levels

- Priority 1: a route used in the incident is still open, or an outside deadline applies. Start at once.

- Priority 2: reduces the chance or cost of a repeat. Finish in the current budget.

- Priority 3: worth doing, can wait for the next budget.

#### 4. Recommendations in detail

##### R-1. Close outside access that is still open

[TABLE]

##### R-2. Secure the VPN and limit what it reaches

[TABLE]

##### R-3. Protect and watch every machine at all hours

[TABLE]

##### R-4. Secure email and cloud administration

[TABLE]

##### R-5. Replace TAP-APP02 and shut down TAP-TS01

[TABLE]

##### R-6. Make backups a stolen account cannot erase

[TABLE]

##### R-7. Divide the network, isolate two old servers

[TABLE]

**Traffic to allow for the isolated servers. Block and log everything else.**

| **Server** | **Allow**                                                                                                                                                     | **Do not allow**                                                                                                                                 |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| TAP-HMI01  | The sorter. TAP-SQL01 (database port only). Backup traffic with TAP-BKP01. Outbound to Microsoft’s Defender addresses, with name lookup through the firewall. | Office and plant PCs, VPN, all other internet. No vendor remote access until R-15.                                                               |
| TAP-REF01  | Room controllers. The new TAP-APP02 (dashboard port only). Backup traffic with TAP-BKP01. Outbound to Microsoft’s Defender addresses.                         | Office and dock PCs, VPN, all other internet. No Rincon remote access until R-9 is done. Operators use the server’s own screen or the dashboard. |

##### R-8. Upgrade 13 Windows 10 PCs and replace 8

[TABLE]

##### R-9. Move TAP-REF01 to a supported version

[TABLE]

##### R-10. Keep logs for 12 months

[TABLE]

##### R-11. Write and practice an incident plan

[TABLE]

##### R-12. Cut administrator rights to what jobs need

[TABLE]

##### R-13. Limit outbound traffic and software

[TABLE]

##### R-14. Upgrade five Windows Server 2016 machines

[TABLE]

##### R-15. Upgrade TAP-HMI01, the sorter server

[TABLE]

#### 5. Schedule

**Place every order by Friday, May 29**

| **Order or booking**                                | **Lead time**    | **Arrives or starts**                 |
|-----------------------------------------------------|------------------|---------------------------------------|
| Monitoring, log add-on and onboarding               | 10 business days | June 12                               |
| Defender and Windows Server licenses, cloud storage | 2 business days  | June 2                                |
| 24 security keys                                    | 1 week           | June 5                                |
| 8 desktops                                          | 2 weeks          | June 12                               |
| 2 switches                                          | 3 weeks          | June 19. **This sets the Vado date.** |
| Network engineer                                    | 1 week’s notice  | Weeks of June 15, June 22 and July 6  |
| Rincon Refrigeration Controls                       | First open visit | July 21 to 23                         |

**Work by week, with staff hours**

| **Dates**     | **Work**                                                                                                                          | **Hours / available** |
|---------------|-----------------------------------------------------------------------------------------------------------------------------------|-----------------------|
| May 28–29     | R-1 steps 1 to 4. Orders signed.                                                                                                  | 4 / extra             |
| Jun 1–5       | R-2 VPN sign-in (8). R-11 call sheet (2). Grower payment week.                                                                    | 10 / 10               |
| Jun 8–12      | R-3 onboarding (8). R-1 step 5 (3). R-5 TAP-TS01 off (2). R-6 server and first cloud copy (7).                                    | 20 / 20               |
| Jun 15–19     | R-5 TAP-APP02 (16). R-3 finish (2). R-4 copiers and report-only (2). Switches arrive. Notice to David.                            | 20 / 20               |
| Jun 22–26     | R-7 Vado cutover, Jun 23–25 (4). R-4 enrollment and enforcement (14). R-6 new jobs (2). **Progress check Jun 26.**                | 20 / 20               |
| Jun 29–Jul 2  | R-6 restore test (7). R-7 plant preparation (3). Grower payment week from Jul 1.                                                  | 10 / 10               |
| Jul 6–10      | **Plant shut.** R-7 plant cutover (9). R-8 Las Cruces PCs (11).                                                                   | 20 / 20               |
| Jul 13–17     | R-8 Vado and Hatch PCs (9). Insurer file (4), **sent Jul 15, due Jul 17.**                                                        | 13 / 20               |
| Jul 20–31     | R-9 with Rincon, Jul 21–23 (4). R-10 logs (10). R-11 plan (5).                                                                    | 19 / 40               |
| Aug 3–28      | R-12 (15), R-13 (12). Vendor answers for R-14 and R-15 by Aug 14. FY27 figures to Lori by Aug 28 (2).                             | 29 / 70               |
| Sep 1–Oct 9   | R-14, one or two servers a week from Sep 8 (22). R-11 exercise, Sep 22 (5).                                                       | 27 / 100              |
| Oct 12–16     | Spare week. Last chance for changes.                                                                                              | 0 / 20                |
| Oct 19–Mar 1  | **Blackout:** no changes to servers, network or plant machines. Security patches, monitoring, backups and restore tests continue. | None                  |
| From Mar 2027 | R-15 sorter server.                                                                                                               | 8                     |

**What depends on what.** The VPN limits (R-2) come before any vendor returns. The Vado and plant cutovers need the switches. TAP-REF01 and TAP-HMI01 must be isolated, protected and backed up before the insurer file goes out. June 1 to July 17 uses 113 of 120 hours, so a week’s illness would break it. If work is behind on June 26, hire 16 engineer hours at \$165 for R-8.

#### 6. Cost

**This budget year, through September 30, 2026**

| **Item** | **What to buy**                 | **Quoted** | **Buy** | **Unit** | **Cost**     | **For**    | **Why this quantity**     |
|----------|---------------------------------|------------|---------|----------|--------------|------------|---------------------------|
| 1        | Defender server license, yearly | 9          | 8       | \$36     | \$288        | R-3        | 16 needed, 8 owned        |
| 2        | 24-hour monitoring, yearly      | 115        | 114     | \$114    | \$12,996     | R-3        | 16 servers, 98 PCs        |
| 3        | Monitoring onboarding           | 1          | 1       | \$1,500  | \$1,500      | R-3        | Needed once               |
| 4        | Log add-on, yearly              | 1          | 1       | \$3,900  | \$3,900      | R-10       | 4.0 of 5 GB a day         |
| 7        | Locked cloud backup, yearly     | 1          | 1       | \$3,360  | \$3,360      | R-6        | 4.0 TB to protect         |
| 8        | Managed switch                  | 2          | 2       | \$2,450  | \$4,900      | R-7        | Plant floor and Vado      |
| 9        | Network engineer, hours         | 24         | 24      | \$165    | \$3,960      | R-7        | Design and two cutovers   |
| 10       | Windows Server license          | 9          | 7       | \$1,120  | \$7,840      | R-5, 9, 14 | 2 for 2012 R2, 5 for 2016 |
| 11       | Desktop                         | 21         | 8       | \$985    | \$7,880      | R-8        | 8 cannot run Windows 11   |
| 12       | Security key                    | 24         | 24      | \$32     | \$768        | R-4        | 20 staff, 4 admin         |
|          | **Mesquite Street**             |            |         |          | **\$47,392** |            |                           |
|          | Rincon, move TAP-REF01          |            | 1       | \$4,800  | \$4,800      | R-9        | License is in item 10     |
|          | **Total**                       |            |         |          | **\$52,192** |            |                           |
|          | Approved limit                  |            |         |          | \$65,000     |            |                           |
|          | **Reserve**                     |            |         |          | **\$12,808** |            |                           |

Items 5, 6, 13, 14 and 15 are not recommended now (section 7). The reserve is for outside help if the schedule slips, a sorter vendor visit in the shutdown week, a serial adapter, or extra Veeam licenses. Before ordering item 10, ask Mesquite Street if one license can cover two virtual machines on TAP-HV01. Microsoft’s Standard edition often allows it, and it could save up to \$2,240.

**Next budget year, FY27 (October 1, 2026 to September 30, 2027)**

| **Item**                                                          | **When**            | **Amount**       |
|-------------------------------------------------------------------|---------------------|------------------|
| Defender server licenses, the 8 bought now                        | About June 2027     | \$288            |
| 24-hour monitoring, 114 machines                                  | About June 2027     | \$12,996         |
| Log add-on                                                        | About June 2027     | \$3,900          |
| Locked cloud backup                                               | About June 2027     | \$3,360          |
| **Renewals, every year**                                          |                     | **\$20,544**     |
| Windows Server license for TAP-HMI01 (R-15), at this year’s price | After March 1, 2027 | \$1,120          |
| Sorter vendor’s upgrade of TAP-HMI01 (R-15)                       | After March 1, 2027 | Price due Aug 14 |
| **Known FY27 total, before the sorter vendor’s price**            |                     | **\$21,664**     |
| Optional: penetration test (section 7)                            | After March 1, 2027 | \$14,500         |

Mesquite Street holds renewal prices for the second year only. Your 110 Microsoft 365 seats, the first 8 Defender server licenses and the FortiGate support continue as today and are not included. Lori needs these figures by September 1; Gregory will confirm them by August 28.

#### 7. Considered and not recommended now

| **Option**                                                                        | **Why not now**                                                                                                                                                            | **Look again**                                     |
|-----------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------|
| Item 5. Stand-alone log analysis, \$18,600 a year                                 | You would have to run it, and nobody has the time. The log add-on keeps the same logs for 12 months for \$3,900, with analysts watching.                                   | Spring 2027, before renewal                        |
| Item 6. Hardened backup server, \$7,900                                           | The cloud copy cannot be erased and the USB disk is offline, which meets the insurer’s condition. This would be a third safe copy in the same building.                    | If the July restore test is too slow for the plant |
| Item 13. Email gateway, \$5,544 a year                                            | Your Microsoft 365 seats include email filtering, turned on in R-4. Email was not a known route in this intrusion.                                                         | Spring 2027, using the monitoring reports          |
| Item 14. New firewall, \$11,400                                                   | Yours is supported until March 2028 and does everything in this plan. Check Fortinet’s release notes before moving past version 7.4: newer releases drop this type of VPN. | Summer 2027, to replace it before the next harvest |
| Item 15. Penetration test, \$14,500                                               | It would find what we already know. It is worth more once the fixes are in.                                                                                                | After March 1, 2027                                |
| Items 10 and 11. The other 2 server licenses (\$2,240) and 13 desktops (\$12,805) | TAP-TS01 is being shut down, and TAP-HMI01 cannot be upgraded yet. The 13 PCs run Windows 11 as they are.                                                                  | TAP-HMI01 in FY27                                  |
| Paid extended updates for old Windows                                             | For Server 2012 R2 these end in October 2026, before the sorter vendor is ready. Isolation meets the condition.                                                            | No                                                 |
| Microsoft 365 backup                                                              | Mail and files there are not backed up today. No price was quoted, and it was not part of this loss.                                                                       | Get a price for the FY27 budget                    |

#### 8. Outside requirements

High Mesa Mutual, letter of May 12, 2026. Send conditions 1 to 4 as one file on **Wednesday, July 15**. Gregory assembles it and Kenneth sends it.

| **Condition and due date**                                                                          | **On May 15**                                                                   | **How the plan meets it**                                                                                                   | **Evidence to send**                                                                          |
|-----------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| **1. MFA** on remote access, email, cloud administrators and backup console. **Jul 17**             | VPN 4 of 14. Email 37 of 110. Cloud administrators 2 of 4. Backup console none. | **R-1, R-2, R-4, R-6.** All four complete by July 2.                                                                        | VPN and Conditional Access settings. Account list with MFA status. Backup console screenshot. |
| **2. Endpoint detection** on 100% of servers and 95% of workstations, watched 24 hours. **Jul 17**  | 12 of 17 servers. 86 of 98 workstations (88%). Nobody watching.                 | **R-3, R-5, R-8.** 16 of 16 and 98 of 98. The service can isolate machines itself.                                          | Defender coverage report. Signed monitoring agreement.                                        |
| **3. Locked or offline backup** of all critical systems, and a restore test. **Jul 17**             | USB disk offline, but three servers have no backup. No test on record.          | **R-6.** Locked cloud copy of every critical server, out of reach of domain accounts. Test by July 2.                       | Veeam job and lock settings. Signed restore record.                                           |
| **4. No unsupported system** reachable from the internet, remote access or workstations. **Jul 17** | Three servers on 2012 R2 and 21 Windows 10 PCs, all reachable.                  | **R-5, R-7, R-8.** TAP-APP02 and Windows 10 gone. TAP-REF01 and TAP-HMI01 isolated. R-9 then upgrades TAP-REF01 on July 23. | Inventory with support status. Firewall policy. Network diagram. Update after July 23.        |
| **5. Incident plan and exercise** with management. **Oct 30**                                       | Nothing written.                                                                | **R-11.** Plan July 31, exercise September 22.                                                                              | Plan. Sign-in sheet and notes, by October 9.                                                  |

**Ask Roger Graham by June 12 to confirm in writing:** (a) an isolated server may still exchange backup traffic and reach Microsoft’s Defender service; and (b) “critical systems” means the servers listed in our workbook, not Microsoft 365 mail. A different answer on (b) would need a Microsoft 365 backup, paid from the reserve.

#### 9. Published guidance used

- NIST SP 800-61 Rev. 3, Incident Response Recommendations and Considerations for Cybersecurity Risk Management (R-11).

- NIST SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security (R-7, R-9, R-15).

- CISA, NSA, FBI and MS-ISAC, \#StopRansomware Guide (R-2, R-3, R-6, R-12, R-13).

- Microsoft Lifecycle Policy, entries for Windows Server 2012 R2 and 2016, Windows 10, and Windows 11 version 24H2 (R-8, R-14).
