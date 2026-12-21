# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NRA-2026-041\_Audit\_Report\_DRAFT.docx

[Open the file](output/NRA-2026-041_Audit_Report_DRAFT.docx) · Word document, 390 KB

Boyer Ridge Farmers Cooperative  
Odebolt, Iowa

| **Report number** | NRA-2026-041                                                                                                        |
|-------------------|---------------------------------------------------------------------------------------------------------------------|
| **Status**        | **Draft for management response**                                                                                   |
| **Report date**   | November 20, 2026 (draft)                                                                                           |
| **Fieldwork**     | November 2 to 13, 2026                                                                                              |
| **Prepared for**  | Richard Hoffman, General Manager, and Mary Jenkins, Controller. The final goes to the audit committee of the board. |
| **Prepared by**   | Minh Hart; testing by Kwame Ellis and Ethan Simpson; reviewed by Judy Cook, CISA, Principal                         |

This report describes security weaknesses. Keep it in a safe place and share it only as the engagement letter allows.

#### 1. Executive summary

The board asked us two questions. Are the Cooperative's own computer safeguards in place and working? Could an outsider reach what matters most?

**Our conclusion is Unsatisfactory, the lowest of our three grades.** Some safeguards work well, but 15 of the 22 we tested did not. An outsider could reach almost everything. Using one password that an employee typed into our fake web page, we signed in from the internet and had full control of the office computers in under five hours. We stopped there and did no damage. We have 12 findings: 4 Critical, 6 High and 2 Moderate.

###### What matters most

- **The business could be stopped.** With that control, a criminal could lock the computers at all five locations and delete the backups. That could stop grain receiving, feed and billing for days.

- **Money could be sent to a thief.** We posed as a fertilizer supplier, and our false bank details were in the system that afternoon. No money moved. The largest supplier payment this fall was \$412,600, and prepay season is under way.

- **Patrons' tax numbers were exposed inside the company.** Any employee login could open a file on 2,314 patrons. It was closed on November 12. No record shows who opened it, so the Cooperative's attorney should say whether patrons must be told.

- **The feed mill's controls can be reached from any office without a password.** We only looked, so we did not prove that someone could run the mill this way. If they could, people or livestock could be hurt. The mill manager says the stop buttons on the floor work separately.

###### What is working

Employee email is well protected. Our scan from the internet found only the remote sign-in page. Staff turned away two of our three trick phone calls. Of last year's six findings, two are fixed, two are partly fixed, and two are not: former employees' logins and testing of backups.

###### What we ask the board to do

1.  **Have the four Critical findings fixed by January 2, 2027**, with written confirmation from the general manager. These need staff time more than money.

2.  **Put \$31,706 in the 2027 budget:** \$21,080 once, to replace 15 outdated computers, and \$10,626 a year for protection and monitoring. A few items have no price yet (Section 4).

3.  **Make the second sign-in step a rule for everyone**, including managers and vendors. Ask to see any written exception.

4.  **Ask for a progress report at every audit committee meeting** until the Critical and High findings are closed.

#### 2. Scope, approach and limits

We did this work under the engagement letter dated September 14, 2026. Fieldwork ran from November 2 to 13, 2026. We measured against the Cooperative's IT Security Policy (revised March 2025). We also refer to the CIS Critical Security Controls version 8.1, Implementation Group 1. We ran 22 tests and did not check every CIS safeguard.

###### What we covered

| **Work**        | **What we did**                                                                                                                                                               |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Outside testing | Scanned the Cooperative's internet addresses, 203.0.113.40 to .47. Tried two common passwords on each of 58 accounts at the VPN.                                              |
| Inside testing  | Tested from a laptop at Kiron and through the VPN. Both reached all five locations: Odebolt, Arthur, Kiron, Schaller and Early.                                               |
| Phishing        | One email to all 58 mailboxes on November 4.                                                                                                                                  |
| Phone calls     | Three calls under a pretext on November 5.                                                                                                                                    |
| Procedures      | Interviews with the controller, IT coordinator, general manager and feed mill manager. Review of logins, updates, backups, training, payments, vendors and incident response. |
| Follow-up       | The six findings in our 2025 report, NRA-2025-033.                                                                                                                            |

**Full counts and samples.** We checked every person who left in 12 months, every new login, every computer and every mailbox. Local administrator passwords were checked on 10 of 63 workstations. The backup log covers October 2026 only.

**Not included:** the patron portal (hosted by AgriLedger), card processing, building security, and systems owned by Loess Hills Technology.

###### Limits on what we can say

- At the feed mill we looked and sent no command. We did not prove that the screen can be controlled from a distance.

- We did not test the scale-ticket system itself. Our finding on that server comes from its Windows version and update records.

- We used one captured password. After reaching full control on BR-DC01 we read the stored password record of our own test account, to prove the access was real, and stopped. We created no accounts and changed no settings there. The test account and all our files have been removed.

- We opened the first screen of the patron tax file and made no copy.

- VPN logs go back 90 days, and file access is not logged. We cannot say if anyone else used these weaknesses before us.

- The controller knew the dates of the phishing and phone tests, as agreed in the engagement letter. Nobody else at the Cooperative was to know.

- Prices are the ones the IT coordinator gave us. We did not check them with the vendors.

- This is a picture of one point in time. We cannot promise that we found every weakness.

This report is for the Cooperative's board and management. It may also go to the Cooperative's insurer, lender and financial auditor. Anyone else needs our written agreement.

#### 3. Overall conclusion

**Unsatisfactory.** Under Appendix A this is the result when any Critical finding is open. Four are. Two of those were partly fixed during fieldwork (2026-02 and 2026-04), but the work is not finished. The result would be the same with any one of them.

**Are the safeguards in the policy in place and working?** Many are not. Of 22 tests, 7 had no exception and 15 did.

**Could an outsider, or an ordinary login, reach what matters most?** Yes. Figure 1 shows how. None of the steps needed rare skill. Ordinary safeguards that the policy already calls for would have stopped us or slowed us at each one.

(picture: Figure 1. Six steps from one captured password on November 4 to full control on November 10, with the safeguard for each step)

*Figure 1. From one password to full control. The time from VPN sign-in to full control was 4 hours 39 minutes.*

#### 4. Summary of findings

| **No.** | **Finding**                                                                                    | **Rating** | **Repeat** | **Status at end of fieldwork** | **Target** |
|---------|------------------------------------------------------------------------------------------------|------------|------------|--------------------------------|------------|
| 2026-01 | Remote access works with a password alone                                                      | Critical   | No         | Open                           | 30 days    |
| 2026-02 | Too many accounts have full control, and we cracked the password to one                        | Critical   | No         | Partly fixed                   | 30 days    |
| 2026-03 | A supplier's bank details were changed on the strength of a call and an email                  | Critical   | No         | Open                           | 30 days    |
| 2026-04 | Patrons' tax IDs were open to every network login                                              | Critical   | No         | Partly fixed                   | 30 days    |
| 2026-05 | The feed mill controls can be reached from every office with no password                       | High       | No         | Open                           | 90 days    |
| 2026-06 | Backups could not be counted on after an attack, and the feed server has none since October 13 | High       | Yes        | Open                           | 90 days    |
| 2026-07 | Fifteen computers run Windows versions that no longer get security fixes                       | High       | Yes        | Open                           | 90 days    |
| 2026-08 | Former employees' logins stay on                                                               | High       | Yes        | Partly fixed                   | 90 days    |
| 2026-09 | An attack alarm waited overnight, and the response plan is out of date                         | High       | No         | Open                           | 90 days    |
| 2026-10 | Loess Hills technicians share one login that has full control                                  | High       | No         | Open                           | 90 days    |
| 2026-11 | Field laptops and the feed server are behind on security updates                               | Moderate   | No         | Open                           | 180 days   |
| 2026-12 | Over a third of employees missed training, and five gave us their passwords                    | Moderate   | Yes        | Open                           | 180 days   |

"Repeat" means the same problem was in last year's report. Target days run from the date of the final report. With a final on December 3, 2026, 30 days is **January 2, 2027**, 90 days is **March 3, 2027**, and 180 days is **June 1, 2027**.

##### What should come first

This order follows the ratings, then the calendar: ACH runs twice a week, the 2026 tax forms are built in January, and the cyber insurance application is due January 15. Full steps are in Section 5.

| **What**                                                                                                            | **Finding**      | **Who leads**                | **Outside cost**                 |
|---------------------------------------------------------------------------------------------------------------------|------------------|------------------------------|----------------------------------|
| **Now**, before the final report                                                                                    |                  |                              |                                  |
| Confirm every supplier bank change by phone, with a second person's approval                                        | 2026-03          | Controller                   | None                             |
| Ask the attorney and insurer about the patron tax file                                                              | 2026-04          | General manager              | Attorney time                    |
| Copy the feed formulas off BR-FEED01, restart it on a Saturday after 2:00 p.m., get a good backup                   | 2026-06, 2026-11 | IT coordinator, mill manager | None quoted                      |
| Set a password on the mill screen, or turn off remote viewing, while the integrator is here the week of November 30 | 2026-05          | Mill manager                 | Ask integrator                   |
| Send attack alarms to a second person                                                                               | 2026-09          | IT coordinator               | None                             |
| **By January 2** (Critical)                                                                                         |                  |                              |                                  |
| Give each Loess Hills technician a login, then require the second sign-in step for everyone                         | 2026-10, 2026-01 | IT coordinator               | Logins free; a few security keys |
| Take full control away from service accounts and the everyday IT login                                              | 2026-02          | IT coordinator               | Ask AgriLedger                   |
| Turn on the second approver in AgriLedger                                                                           | 2026-03          | Controller                   | None known                       |
| Lock down the tax folder before the 2026 forms are built                                                            | 2026-04          | IT coordinator               | None                             |
| **By January 15** (insurance form, print server)                                                                    |                  |                              |                                  |
| Restore one full server as a test, by January 8                                                                     | 2026-06          | IT coordinator               | Not quoted                       |
| Decide what happens to BR-PRINT01, by January 12                                                                    | 2026-07          | IT coordinator               | Not quoted                       |
| **By March 3** (High)                                                                                               |                  |                              |                                  |
| Replace BR-SCALE01 and 14 Windows 10 PCs                                                                            | 2026-07          | IT coordinator               | **\$21,080**                     |
| Round-the-clock alarm watching; new response plan and a practice                                                    | 2026-09          | IT coordinator               | **\$7,668 a year**               |
| Backup copy that cannot be deleted                                                                                  | 2026-06          | IT coordinator               | **\$1,680 a year**               |
| Split the mill controls from the office network                                                                     | 2026-05          | Mill manager, IT coordinator | Not quoted                       |
| Leaver form and full access review                                                                                  | 2026-08          | Controller                   | None                             |
| **By June 1** (Moderate)                                                                                            |                  |                              |                                  |
| In-person training at four locations, before April                                                                  | 2026-12          | Location managers            | None quoted                      |
| Updates over the internet for field laptops                                                                         | 2026-11          | IT coordinator               | **\$1,278 a year**               |

Answer the insurance form as things stand on the day it is signed. It asks about the second sign-in step on all remote access and about restore tests. If the dates above are met, the honest answer to both can be "yes" by January 15. The mill integrator's connection from home counts as remote access, so it has to be found and closed or put behind the second step first (2026-05).

##### What will cost money in 2027

| **Item**                            | **Finding** | **How we figured it**                           | **Once**     | **Per year** |
|-------------------------------------|-------------|-------------------------------------------------|--------------|--------------|
| Replace 14 Windows 10 PCs           | 2026-07     | 14 x \$870, Windows 11 installed. October quote | \$12,180     |              |
| Replace BR-SCALE01 and its software | 2026-07     | June quote, server included                     | \$8,900      |              |
| Round-the-clock alarm watching      | 2026-09     | 71 devices x \$9 x 12 months                    |              | \$7,668      |
| Backup copy that cannot be deleted  | 2026-06     | About \$140 x 12 months                         |              | \$1,680      |
| Updates over the internet           | 2026-11     | 71 devices x \$1.50 x 12 months                 |              | \$1,278      |
| **Total**                           |             | **First-year total: \$31,706**                  | **\$21,080** | **\$10,626** |

The yearly figures are for a full 12 months and count all 71 computers and servers. They will be lower in 2027 if a service starts after January. The June quote for BR-SCALE01 is five months old and should be refreshed before December 15.

**Not priced yet. Get a number for each before the December 15 board meeting:**

- Moving printing off BR-PRINT01 (Windows support ends January 12, 2027).

- Loess Hills' time: about a day for the mill network split, plus the restore test and changes to the backup login.

- The integrator's and AgriLedger's support time, if they bill for it.

- Hardware sign-in keys for anyone who works where there is no phone signal.

- The attorney's advice on the patron tax file.

**If money is short,** do not cut BR-SCALE01 or the backup copy. Any old computer that stays needs an exception signed by the general manager with an end date, as policy 10.1 says.

#### 5. Detailed findings

Each finding stands alone. Device and account names match the workpapers. Figure 2 shows where things sit on the network. "By" dates assume the final report is issued December 3, 2026.

(picture: Figure 2. Boyer Ridge network as found in November 2026: firewall, core switch in Odebolt with no rules, and five locations)

*Figure 2. Network as found, November 2026. The mill screen and controller at Early share a switch with office computers.*

##### 2026-01 Remote access works with a password alone

[TABLE]

##### 2026-02 Too many accounts have full control, and we cracked the password to one

[TABLE]

##### 2026-03 A supplier's bank details were changed on the strength of a call and an email

[TABLE]

##### 2026-04 Patrons' tax IDs were open to every network login

[TABLE]

##### 2026-05 The feed mill controls can be reached from every office with no password

[TABLE]

##### 2026-06 Backups could not be counted on after an attack, and the feed server has none since October 13

[TABLE]

##### 2026-07 Fifteen computers run Windows versions that no longer get security fixes

[TABLE]

##### 2026-08 Former employees' logins stay on

[TABLE]

##### 2026-09 An attack alarm waited overnight, and the response plan is out of date

[TABLE]

##### 2026-10 Loess Hills technicians share one login that has full control

[TABLE]

##### 2026-11 Field laptops and the feed server are behind on security updates

[TABLE]

##### 2026-12 Over a third of employees missed training, and five gave us their passwords

[TABLE]

#### 6. Status of earlier findings

From report NRA-2025-033, December 5, 2025. Two are closed, two are partly corrected and two are not corrected.

| **No.** | **Finding**                                                   | **Status**           | **What we saw this year**                                                                                            |
|---------|---------------------------------------------------------------|----------------------|----------------------------------------------------------------------------------------------------------------------|
| 2025-01 | Email could be opened with a password alone (High)            | **Closed**           | MFA is on for 58 of 58 mailboxes. Finished March 12, 2026. Test T05.                                                 |
| 2025-02 | Logins of former employees left on; 4 of 9 tested (High)      | **Not corrected**    | 5 of 11 logins were late or never turned off. The promised email from payroll does not always happen. See 2026-08.   |
| 2025-03 | No test that backups can be restored (Moderate)               | **Not corrected**    | Two tests were promised for 2026. None was done. See 2026-06.                                                        |
| 2025-04 | Same local administrator password on every workstation (High) | **Closed**           | Windows LAPS has been in place since February 20, 2026. Passwords differed on all 10 workstations checked. Test T22. |
| 2025-05 | Three servers on unsupported Windows Server 2012 R2 (High)    | **Partly corrected** | Two were replaced, in February and June 2026. BR-SCALE01 is still running. See 2026-07.                              |
| 2025-06 | Yearly training not completed; 30 of 58, 52% (Moderate)       | **Partly corrected** | 37 of 58 finished by September 30, 2026 (64%). The goal was 90%. See 2026-12.                                        |

#### 7. What is working well

These seven tests had no exception:

- **New logins (T01).** All 8 new employees who got a login had a request signed by a department head.

- **Email sign-in (T05).** The second step is on for all 58 mailboxes, and older ways of signing in are blocked. This is why captured passwords did not open anyone's email.

- **Device list (T07).** All 71 computers and servers are on the inventory, the management tool and the protection software. The two mill control devices are not among the 71 (2026-05).

- **Endpoint protection (T10).** Installed and reporting on 71 of 71. It also raised the right alarm when we reached the main server.

- **Firewall review (T11).** All four quarterly reviews were on file. Our outside scan found only the VPN, as the rules say.

- **Phone tricks (T18).** IT refused to reset a password without a call back through the office. Schaller refused to let a fake technician install a tool and sent the caller to IT.

- **Local administrator passwords (T22).** Different on all 10 workstations checked, and changed every 30 days.

We also saw that the VPN software is current, guessing common passwords at the VPN got us nowhere, outsiders cannot easily send email that claims to be from the Cooperative's domain, and a common way to steal passwords inside the network (LLMNR and NBT-NS) is turned off. Staff and managers were open with us and began fixing things while we were still there.

#### Appendix A. Ratings

Likelihood times impact gives the rating.

| **Score** | **Likelihood**                                                                                                      | **Impact**                                                                                                                                         |
|-----------|---------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| 3         | We did it in full during testing, or it has happened in the last 12 months.                                         | Could stop business at more than one location for over a day, cost over \$100,000, expose personal data of more than 500 people, or hurt someone.  |
| 2         | The weakness is there, but something else would have to go wrong first, or we did not carry it all the way through. | Could stop one location or department for over a day, cost \$10,000 to \$100,000, or give someone access they should not have to business records. |
| 1         | Hard to do, or other safeguards mostly cover it.                                                                    | Inconvenience or small cost.                                                                                                                       |

| **Likelihood x impact** | **Rating** | **Fix within (from final report)** |
|-------------------------|------------|------------------------------------|
| 9                       | Critical   | 30 days                            |
| 6                       | High       | 90 days                            |
| 3 or 4                  | Moderate   | 180 days                           |
| 1 or 2                  | Low        | Before the next audit              |

| **Overall conclusion** | **When**                                                   |
|------------------------|------------------------------------------------------------|
| Satisfactory           | No Critical or High findings open at the end of fieldwork. |
| Needs improvement      | One or more High findings open, none Critical.             |
| Unsatisfactory         | Any Critical finding open.                                 |

#### Appendix B. Tests performed

Policy is the Boyer Ridge IT Security Policy, March 2025. CIS is version 8.1, Implementation Group 1 unless marked IG2. 7 tests had no exception and 15 did.

| **Test** | **Area**                                     | **Policy / CIS**                             | **Result**    | **Finding**      |
|----------|----------------------------------------------|----------------------------------------------|---------------|------------------|
| T01      | New access requests                          | 4.1 / 6.1                                    | No exception  | \-               |
| T02      | Separated employees                          | 4.2, 4.3 / 6.2, 5.3                          | **Exception** | 2026-08          |
| T03      | Twice-yearly access review                   | 3.5 / 5.1                                    | **Exception** | 2026-04, 2026-08 |
| T04      | Administrator and service accounts           | 3.3, 3.6 / 5.2, 5.4                          | **Exception** | 2026-02          |
| T05      | MFA on email                                 | 3.4 / 6.3 (IG2)                              | No exception  | \-               |
| T06      | MFA on remote access                         | 3.4 / 6.4                                    | **Exception** | 2026-01          |
| T07      | Device inventory                             | 5.1 / 1.1                                    | No exception  | \-               |
| T08      | Security updates within 30 days              | 5.2 / 7.3                                    | **Exception** | 2026-11          |
| T09      | Unsupported systems                          | 5.3 / 2.2                                    | **Exception** | 2026-07          |
| T10      | Endpoint protection                          | 5.4 / 10.1                                   | No exception  | \-               |
| T11      | Quarterly firewall rule review               | 5.5 / 4.2                                    | No exception  | \-               |
| T12      | Mill and grain control systems kept separate | 5.6 / 12.2 (IG2)                             | **Exception** | 2026-05          |
| T13      | Patron personal and tax data                 | 6.1 / 3.3                                    | **Exception** | 2026-04          |
| T14      | Backups                                      | 6.2, 6.3, 6.4 / 11.2, 11.3, 11.4, 11.5 (IG2) | **Exception** | 2026-06          |
| T15      | Yearly awareness training                    | 7.1 / 14.1, 14.2                             | **Exception** | 2026-12          |
| T16      | Phishing test                                | 7.3 / 14.2                                   | **Exception** | 2026-12, 2026-01 |
| T17      | Changes to supplier bank details             | 7.4 / none                                   | **Exception** | 2026-03          |
| T18      | Password reset and fake vendor calls         | 3.1 / 14.2                                   | No exception  | \-               |
| T19      | Incident response plan                       | 8.1, 8.2 / 17.1, 17.2, 17.3                  | **Exception** | 2026-09          |
| T20      | Security alerts looked at same business day  | 8.3 / 8.11 (IG2)                             | **Exception** | 2026-09          |
| T21      | Vendor accounts are per person               | 9.2 / 5.4                                    | **Exception** | 2026-10          |
| T22      | Local administrator passwords                | 3.1 / 5.2                                    | No exception  | \-               |

#### Appendix C. Evidence list

We hold these in our engagement file. Screenshots stay in our evidence vault because some show sensitive systems.

| **Reference**     | **What it is**                                                                         | **Used in**               |
|-------------------|----------------------------------------------------------------------------------------|---------------------------|
| Tests             | List of 22 tests and results                                                           | All                       |
| WP-1              | People who left, November 1, 2025 to October 31, 2026                                  | 2026-08                   |
| WP-2              | Domain administrators and service accounts                                             | 2026-02, 2026-10          |
| WP-3              | VPN accounts and MFA enrollment                                                        | 2026-01, 2026-08, 2026-10 |
| WP-4              | Devices, Windows versions, updates and endpoint protection                             | 2026-07, 2026-11          |
| WP-5              | Phishing test and training records                                                     | 2026-01, 2026-12          |
| WP-6              | Backup log, October 2026                                                               | 2026-06                   |
| WP-7              | Follow-up of 2025 findings                                                             | Section 6                 |
| Testing notes     | Technical testing, November 2 to 13, 2026                                              | All                       |
| Interview notes   | Controller, IT coordinator, general manager, feed mill manager; November 4 to 12, 2026 | All                       |
| Network drawing   | Network as found, November 12, 2026                                                    | 2026-05, Figure 2         |
| KE-01             | Outside scan                                                                           | Section 7                 |
| KE-02, KE-03      | Phishing test                                                                          | 2026-01, 2026-12          |
| KE-04, KE-05      | Supplier bank change test                                                              | 2026-03                   |
| KE-06             | Reach from the Kiron break room                                                        | 2026-05                   |
| KE-07             | VPN sign-in with no MFA prompt                                                         | 2026-01                   |
| KE-08             | Reach from the VPN                                                                     | 2026-01, 2026-05          |
| KE-09             | Patron tax file, blacked out                                                           | 2026-04                   |
| KE-10, KE-11      | Service account tickets; sign-in to BR-DC01                                            | 2026-02                   |
| KE-12             | Endpoint alert, November 10                                                            | 2026-09                   |
| KE-13             | Backup console, delete option live                                                     | 2026-06                   |
| KE-14, KE-15      | Mill operator screen; mill ports from the VPN                                          | 2026-05                   |
| KE-16             | Retest of the tax folder, November 13                                                  | 2026-04                   |
| BRFC policy       | IT Security Policy, revised March 2025                                                 | All                       |
| Engagement letter | Dated September 14, 2026, accepted September 17, 2026                                  | Section 2                 |
| NRA-2025-033      | Our 2025 report, December 5, 2025                                                      | Section 6                 |
