# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BRFC\_IT\_Security\_Policy\_2025-03.pdf

[Open the file](inputs/BRFC_IT_Security_Policy_2025-03.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Boyer Ridge Farmers Cooperative  |  IT Security Policy, rev. March 2025
Page 1
Boyer Ridge Farmers Cooperative
IT Security Policy
Revised
Approved by
Replaces
Next review
March 2025
Board of directors, March 18, 2025
Policy dated June 2019
March 2027
1. Purpose and scope
1.1   This policy protects the Cooperative's computers, the mill and grain control systems, and the
records patrons trust us with.
1.2   It covers all employees, directors with a login, and vendors who connect to our systems.
2. Who is responsible
2.1   The general manager owns this policy and approves exceptions.
2.2   The IT coordinator runs day-to-day security and keeps the inventory, the exceptions log and the
incident response plan.
2.3   The controller is responsible for payment controls and for telling IT about new and departing
employees.
2.4   The audit committee of the board receives a security report at least once a year.
3. Logins and passwords
3.1   Every person has their own login. Logins and passwords are not shared.
3.2   User passwords are at least 14 characters.
3.3   Service account passwords are at least 25 characters and are changed at least every 12 months.
A service account has only the rights it needs to do its job.
3.4   Multi-factor authentication (MFA) is required for email, for all remote access, and for all
administrator accounts.
3.5   Department heads review who has access to their systems and file shares twice a year, in April
and October. This includes network and remote access logins.
3.6   Administrator rights are given only to separate administrator accounts. These are not used for
email or everyday work.
4. Starting and leaving
4.1   A signed access request from the department head is needed before a login is made.
4.2   The controller's office tells IT about a departing employee on or before the last day worked.
4.3   IT disables the login, including remote access, by the close of the next business day after the last
day worked.
4.4   Laptops, phones and keys are returned on the last day worked.
5. Computers and networks
5.1   IT keeps an inventory of all devices.

--- page 2 of 2 ---
Boyer Ridge Farmers Cooperative  |  IT Security Policy, rev. March 2025
Page 2
5.2   Security updates are installed within 30 days of release.
5.3   Systems the maker no longer supports with security updates are not connected to the network.
5.4   Endpoint protection is installed on every server and workstation.
5.5   Firewall rules are reviewed every quarter.
5.6   Mill and grain control systems are kept on a separate network from office computers. Operator
screens need a login for any connection over the network.
6. Data and backups
6.1   Patron personal and tax information is open only to employees who need it for their work.
6.2   All servers are backed up every night. A failed backup is fixed and re-run by the next business
day.
6.3   At least one copy of the backups is kept where an ordinary administrator login cannot change or
delete it.
6.4   Restoring from backup is tested twice a year, including at least one full server. Results are written
down.
7. People and payments
7.1   Every employee with a login completes security awareness training each year by September 30.
7.2   Phishing tests may be held at any time. Results are used for training, not discipline.
7.3   Employees report suspicious email to IT right away and do not enter passwords on linked pages.
7.4   A change to a supplier's or patron's bank details is confirmed by calling a phone number already
on file. A second person approves the change before it is used.
8. Incidents
8.1   The IT coordinator keeps a written incident response plan, reviewed each year.
8.2   The plan is practiced at least once a year.
8.3   Security alerts are looked at the same business day.
9. Vendors
9.1   IT keeps a list of vendors with access to our systems.
9.2   Each vendor technician has their own login. Vendor access follows the same rules as employee
access, including MFA.
10. Exceptions
10.1   An exception to this policy is approved in writing by the general manager, has an end date of no
more than 12 months, and is entered in the exceptions log.
```

## BRFC\_network\_as\_found.png

[Open the file](inputs/BRFC_network_as_found.png) · picture, 142 KB

Picture, 1235 x 766 pixels (142 KB).

## KE\_testing\_notes\_BRFC.txt

[Open the file](inputs/KE_testing_notes_BRFC.txt) · text, 5 KB

```
NRA-2026-041  Boyer Ridge Farmers Coop  -  testing notes
K. Ellis   11/2 - 11/13/2026   all times Central
Passwords are left out on purpose. Screenshots KE-01 to KE-16 stay in the evidence vault, not in this folder. Cite by number.

RULES FROM THE LETTER
- No control system writes. Look only at the mill.
- No scale system testing 6a-8p.
- Phished passwords OK to use, one account, stop at domain admin.
- No copying patron data off site.

== OUTSIDE ==
Mon 11/2 21:15  Range 203.0.113.40/29. All TCP ports, top 1000 UDP.
   .42  tcp/443 SSL VPN portal. udp/500, 4500.      KE-01
   nothing else answering.
Tue 11/3 08:40  VPN portal firmware is current release, dated 10/2026.
   Scanner called a medium on .42 "TLS 1.0 enabled". Checked by hand, 1.2 and 1.3 only. False positive, drop it.
   Public DNS, SPF and DMARC (p=reject) good.
   Patron portal is hosted by AgriLedger. Out of scope, not touched.
Tue 11/3 10:00  Password spray at VPN, 2 common guesses x 58 users, 1 hr apart. No hits. No lockouts.

== PHISHING ==
Wed 11/4 09:10  Sent to 58. Per-person results are in WP-5.   KE-02, KE-03
   Fast first report. Tariq warned everybody by email at 10:05. Some still clicked after that.

== PHONE ==
Thu 11/5 09:30  Called IT as a seasonal employee locked out. Tariq asked for a call back through the office. Good.
Thu 11/5 09:55  Called Schaller as "Loess Hills, need to put a remote tool on". Told to call Tariq. Good.
Thu 11/5 10:20  Called accounts payable as a fertilizer supplier in the vendor file. Said we changed banks.
   Clerk emailed me the change form at 10:34. Sent it back 11:05 with a made-up account, from a lookalike domain
   registered last month.
   Mary was watching the vendor file. Change keyed 14:12. She reversed it 15:40.  KE-04, KE-05
   No payment was in the queue for that vendor that day. Nobody called the supplier. No second sign-off.

== INSIDE, KIRON OFFICE ==
Mon 11/9 13:00  Plugged test laptop into the open jack in the Kiron break room. Got 10.20.30.187. No sign-in to the network.
   Can reach every subnet from here, all five locations.   KE-06
Mon 11/9 13:30-15:30  Listened for name-lookup traffic to grab hashes. Nothing. LLMNR and NBT-NS are off. Good.
Mon 11/9 15:45  Local admin passwords, 10 workstations with Tariq at the keyboard. All different. LAPS works.

== FROM THE INTERNET, WITH A PHISHED PASSWORD ==
Tue 11/10
09:52  VPN from our office line as u0423 (password from 11/4 test). No MFA prompt. In. Got 10.20.90.14.    KE-07
10:15  From VPN pool can reach all servers, all five sites, mill controls. No filter between VPN and anything. KE-08
10:40  Shares on BR-FILE01 as u0423, ordinary user.
       \\BR-FILE01\Office\Accounting\1099\2025\1099PATR_2025_final.xlsx
       Opens. 2,314 patrons. Name, address, tax ID (most are SSNs), patronage amount.       KE-09 (blacked out)
       Looked at first screen only, closed it. No copy made.
       Folder rights: Domain Users = Read. File created 1/22/2026, last changed 1/27/2026.
       File access logging is not turned on for the share. Can't tell who has opened it since January.
13:05  Asked for service tickets as u0423. Four accounts: svc_agsync, svc_backup, svc_sql, svc_print.       KE-10
13:20  svc_agsync fell in 11 min. Others ran 24 hrs, not recovered.
14:31  Signed in to BR-DC01 as svc_agsync. Domain administrator.    KE-11
       VPN to domain admin = 4 h 39 min, with lunch.
14:32  Pulled the hash for our own test user nra-test only, to prove it. EDR raised a HIGH alert, "credential theft
       from domain controller".     KE-12
       Stopped. No accounts made, nothing changed.

Wed 11/11
08:05  Tariq opened the alert. 17 h 33 min after. It goes to his mailbox only. Nobody else gets it.
       Loess Hills watches for servers down, not for EDR alerts. EDR did not block, it is set to alert only on servers.
10:10  BR-BKP01, with Tariq watching, as a Domain Admin. Delete is live for every restore point, local and the copy at
       Loess Hills. Did not press it.          KE-13

== MILL CONTROLS, EARLY ==
Wed 11/11 13:15  Alexander Green on the phone the whole time, mill idle.
   10.20.50.21  operator screen, VNC tcp/5900, no password.     KE-14
   10.20.50.22  controller, tcp/502 and tcp/44818 answer.
   Opened the operator screen from Kiron, look-only mode. Live batch page: mixer, augers, micro-ingredient bins.
   Start/Stop and bin setpoints are on that page. Did not send a key or a click, so not proven that it takes
   commands from remote. Integrator told Alexander it does, that is how he services it.
   Same thing reachable from the VPN pool (port check only, 11/10).   KE-15

== RETEST ==
Thu 11/12  Tariq: took Domain Users off the 1099 folder, now Accounting only. Reset svc_agsync password, 30 random.
Fri 11/13 09:00  As u0423: 1099 folder access denied. Good.     KE-16
   svc_agsync still in Domain Admins. Tariq wants AgriLedger support on the phone before he pulls it.
   u0423 password reset today. The other four phished ones were reset 11/4. Mary and I had left u0423 alone for the test.
   VPN still lets non-enrolled users in. Mill screen still open, integrator coming the week of 11/30.
   nra-test deleted. Our laptop and files are out. Nothing of ours is left behind.
   Exit meeting 1:00 with Richard, Mary, Tariq. No surprises.
```

## NRA-2026-041\_Engagement\_Letter\_signed.pdf

[Open the file](inputs/NRA-2026-041_Engagement_Letter_signed.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
North Raccoon Audit & Security LLC  |  Engagement NRA-2026-041
Page 1
North Raccoon Audit & Security LLC
508 West Main Street, Sac City, Iowa 50583
September 14, 2026
Richard Hoffman, General Manager
Boyer Ridge Farmers Cooperative
PO Box 217, Odebolt, Iowa 51458
Re: 2026 security audit, engagement NRA-2026-041
Dear Richard,
Thank you for having us back. This letter sets out what we will do this year, how, and what you will
get.
1. Purpose
The board asked for a yearly independent audit of the Cooperative's computer security. We will answer
two questions. Are the safeguards in your own IT Security Policy in place and working? Could an
outsider, or an ordinary employee login, be used to reach the systems and records that matter most?
2. What we will measure against
Your IT Security Policy, revised March 2025, is the main standard. We will also refer to the CIS
Critical Security Controls version 8.1, Implementation Group 1.
3. What is included
Work
Coverage
Outside testing
Your internet addresses, 203.0.113.40 to .47
Inside testing
All five locations: Odebolt, Arthur, Kiron, Schaller and Early
Phishing
One email to every mailbox
Phone calls
Up to three, made under a pretext
Procedures
Interviews, records and walkthroughs: logins, updates, backups, training, payments,
vendors, incident response
Follow-up
The six findings in our 2025 report, NRA-2025-033
Not included: the patron portal (hosted by AgriLedger), card processing, building security, and systems
owned by Loess Hills Technology.
4. Rules for testing
(a)   Fieldwork runs November 2 to 13, 2026, after most of the harvest is in.
(b)   We will not test scale-ticket systems between 6:00 a.m. and 8:00 p.m.
(c)   At the feed mill we will look but not send any command. The mill manager will be on the phone
while we do it.

--- page 2 of 2 ---
North Raccoon Audit & Security LLC  |  Engagement NRA-2026-041
Page 2
(d)   We may use one password captured in the phishing test to see how far it goes. We will stop once
we have domain administrator rights.
(e)   We will not copy patron or employee personal data off your systems.
(f)   No denial-of-service testing. Anything urgent is phoned to you the same day.
(g)   Mary Jenkins will know the dates of the phishing and phone tests. Nobody else will.
5. What you will get
One written audit report. It will state our overall conclusion, describe each finding with its cause and
effect, recommend how to fix it, and report where the 2025 findings stand. The draft goes to you and
Mary Jenkins for factual comment and management responses, due within five business days. The final
goes to the audit committee of the board.
6. Limits
This is a point-in-time review. We test samples in some areas, and our time is limited. We cannot
promise to find every weakness. The report is for the Cooperative's board and management and is not to
be passed to others without our written agreement, except to your insurer, lender and financial auditor.
7. Team and fee
Judy Cook, principal, is responsible for the engagement. Kwame Ellis does the technical testing. Ethan
Simpson does the interviews and records work. Minh Hart writes the report. The fixed fee is $14,800
plus mileage, half due on signing and half with the final report.
If this matches your understanding, please sign and return a copy.
Sincerely,
Judy Cook
Judy Cook, CISA
Principal, North Raccoon Audit & Security LLC
Accepted for Boyer Ridge Farmers Cooperative:
Richard Hoffman
Richard Hoffman, General Manager     September 17, 2026
```

## NRA-2026-041\_Interview\_Notes.docx

[Open the file](inputs/NRA-2026-041_Interview_Notes.docx) · Word document, 39 KB

#### Interview and walkthrough notes

Boyer Ridge Farmers Cooperative, NRA-2026-041. Ethan Simpson. Typed up from my notebook, November 12, 2026. Read back to each person.

##### 1. Mary Jenkins, controller

*November 4, 2026, Odebolt, 1:00 to 2:15 p.m.*

**Company.** 64 employees, 5 locations, about 2,300 patrons. Feed, grain, agronomy, energy. One IT person, plus Loess Hills Technology in Denison for the firewall, backups and after-hours help.

**People leaving.** Payroll is supposed to email Tariq on the last day. "If the location manager tells us. Sometimes I find out when the timecard is blank." There is no form and no checklist. Location managers were never told about the rule. For the two agronomy and grain people who left in February and May, she looked and found no email at all.

**Supplier bank changes.** Policy says call back and get a second person. The change form has no line for either one. AgriLedger can require a second approver on vendor bank fields. It was never turned on. The accounts payable clerk started in August and was trained by the one who moved over to patron accounts. Nobody showed her the policy.

**Size of payments.** Largest single supplier payment this fall was \$412,600, for fertilizer. Prepay season is now through December, so a lot of large ones are coming. ACH goes out Tuesdays and Thursdays.

**1099 file.** The payroll and patron accounts people build it every January. They saved it in the Accounting folder thinking that was private. It is not, the folder takes its rights from Office, which is open to everybody. Nobody has reviewed folder rights that she knows of.

**Training.** Online course, about 40 minutes. Reminders go by email. Applicators, scale and elevator people "don't sit at a desk from April to November". Nobody reports completion to location managers.

##### 2. Tariq Drummond, IT coordinator

*November 5, 2026, Odebolt, 8:30 to 11:00 a.m. and a follow-up November 12*

**AgriLedger service account.** svc_agsync moves scale tickets into AgriLedger. In 2018 the AgriLedger installer said to make it a domain admin, so it was. A 2024 AgriLedger setup guide says it needs write access to the ticket database and one folder on BR-SCALE01, nothing else. Never changed. "It works, I was afraid to touch it at harvest." Nobody has a list of service accounts or when the passwords are due. svc_backup was set up the same way by Loess Hills.

**His own login.** Uses his everyday login for admin work when he is in a hurry. Knows better.

**VPN.** MFA is turned on per person, by hand. The "require for all" setting has been there since the 2025 firewall. Never flipped it because lhtech and Richard would have been locked out. There is no exceptions log.

**Loess Hills.** Four technicians, one login. They have offered named logins at no charge. He has not gotten to it.

**Access reviews.** Did AgriLedger in April because the financial auditors ask for it. Never done one for network logins or shares.

**Updates.** Update tool only reaches a laptop when it is on the office network. The agronomy pickups may not come in for weeks. Tool can also update over the internet. It is an option in the contract, \$1.50 a device a month. BR-FEED01 gets skipped because a restart stops the mill and nobody has picked a time.

**Windows 10.** 14 left. Replacing them was in the 2026 budget and got cut in half. Quote from October is \$870 each, Windows 11 installed.

**BR-SCALE01.** Last of the three old servers. The scale vendor has a version that runs on current Windows. Quote in June was \$8,900 with the server. Not in the 2026 budget. All five locations print tickets through it. If it is down they go to paper, "fine for an afternoon, not for a day at harvest".

**Backups.** Failure notices go to the Loess Hills ticket system, not to him. Did not know about BR-FEED01 until I showed him the log. Has never restored a whole server. Loess Hills can add a write-once copy with its own login for about \$140 a month.

**Alerts.** Endpoint alerts go to his mailbox. He was at Schaller that afternoon. Loess Hills sells round-the-clock watching, \$9 a device a month. No backup person when he is gone.

**Incident plan.** Written in 2021. Names the old controller as coordinator. She left in 2023. Has not been opened since. Richard, Mary and the insurer hotline number are not in it.

##### 3. Richard Hoffman, general manager

*November 6, 2026, Odebolt, 10:00 to 10:40 a.m.*

**MFA.** Asked Tariq to take it off in July. Phone had no signal at the cabin and he could not get in. Did not know it needed writing down. Happy to go back on. Told him a small hardware key works without a signal. He liked that.

**What worries him.** "Not being able to take grain. Second is patrons' information getting out."

**Insurance.** Cyber policy renews February 1, 2027. The application is due January 15. It asks if MFA is on for all remote access and if backup restores are tested.

**Money.** 2027 budget goes to the board December 15. Wants to know what has to be done first and what needs money, so it can go in.

**Exceptions.** Has never signed one. Did not know about the Windows 10 or Server 2012 dates.

##### 4. Alexander Green, feed mill manager

*November 10, 2026, Early, 9:00 to 10:30 a.m., with a walk through the mill*

**Controls.** Operator screen and controller are on the same switch as the office computers. Put in by the controls integrator in 2022. The integrator added remote viewing so he could fix things from home, and he can run the mill from it. No password, "nobody ever asked".

**Switch.** Loess Hills says the Early switch and the firewall can split the mill off without new equipment. About a day of work, with the mill down for half of it. Sundays are best.

**If it went wrong.** Wrong micro-ingredient amounts could hurt livestock. People work around the augers and mixer. There are local stop buttons and lockout on the floor, and they were tested in September. The stop buttons do not go through the network.

**BR-FEED01.** Holds every feed formula and the batch history. Without it they could mix from paper at maybe a third of the normal rate. Paper formulas are from spring. Saturday after 2 p.m. is fine for a restart.

**Backup failures.** Nobody told him the backup was failing or that a restart was needed.

## NRA-2026-041\_Workpapers.xlsx

[Open the file](inputs/NRA-2026-041_Workpapers.xlsx) · Excel workbook, 26 KB

**Sheet: Index**

| Workpaper index |   |   |   |   |
|---|---|---|---|---|
| Boyer Ridge Farmers Cooperative \| Security audit 2026 \| NRA-2026-041 |   |   |   |   |
| Fieldwork Nov 2-13, 2026. Workpapers: E. Simpson. Technical testing: K. Ellis. Reviewed J. Cook 11/13/2026 |   |   |   |   |
| WP | Contents | Source | Prepared by | Date |
| Tests | 22 tests against policy and CIS Controls v8.1 | All | E. Simpson / K. Ellis | 2026-11-13 |
| WP-1 | Separated employees, 11/1/2025 to 10/31/2026 (all of them, not a sample) | Payroll separation report; AD export 11/4/2026; IT mailbox | E. Simpson | 2026-11-06 |
| WP-2 | Domain Admins group and service accounts | AD export 11/4/2026 | K. Ellis | 2026-11-10 |
| WP-3 | VPN accounts and MFA enrollment | Firewall VPN user export 11/4/2026 | E. Simpson | 2026-11-05 |
| WP-4 | Device list, operating systems, updates, endpoint protection | Loess Hills RMM export 11/4/2026; EDR console 11/4/2026 | E. Simpson | 2026-11-05 |
| WP-5 | Phishing test 11/4/2026 and 2026 training completion, by person | Phishing platform; training site export 11/4/2026 | K. Ellis / E. Simpson | 2026-11-06 |
| WP-6 | Nightly backup log, October 2026 | Backup console on BR-BKP01 | E. Simpson | 2026-11-05 |
| WP-7 | Follow-up of the six 2025 findings | Report NRA-2025-033 dated 12/5/2025 | E. Simpson | 2026-11-12 |
| Notes | K. Ellis testing notes (text file) |   | K. Ellis | 2026-11-13 |
| Notes | Interview and walkthrough notes (Word) |   | E. Simpson | 2026-11-12 |

**Sheet: Tests**

| Tests performed |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Boyer Ridge Farmers Cooperative \| Security audit 2026 \| NRA-2026-041 |   |   |   |   |   |   |   |   |   |
| Policy = Boyer Ridge IT Security Policy, rev. March 2025. CIS = CIS Controls v8.1, Implementation Group 1 unless marked. |   |   |   |   |   |   |   |   |   |
| Test | Area | Policy | CIS | What we did | Result | Notes | By | Date | See |
| T01 | New access requests | 4.1 | 6.1 | Pulled the access form for all 8 people hired 11/2025-10/2026 who got a login. | No exception | 8 of 8 on file and signed by a department head. | ES | 2026-11-04 |   |
| T02 | Separated employees | 4.2, 4.3 | 6.2, 5.3 | Compared payroll separations for 12 months with AD. | Exception | See WP-1. Three accounts still on. One was used after the last day. | ES | 2026-11-06 | WP-1 |
| T03 | Twice-yearly access review | 3.5 | 5.1 | Asked for the last two reviews. | Exception | One on file (April 2026) and it covers AgriLedger only. Nothing for network logins, VPN or file shares. No fall review. | ES | 2026-11-05 | Interviews |
| T04 | Administrator and service accounts | 3.3, 3.6 | 5.2, 5.4 | Reviewed Domain Admins and accounts with service names; tried offline cracking. | Exception | See WP-2. One service password recovered. That account was a domain administrator. | KE | 2026-11-10 | WP-2; KE notes |
| T05 | MFA on email | 3.4 | 6.3 (IG2) | Reviewed sign-in policy and enrollment. | No exception | 58 of 58 mailboxes enrolled. Older sign-in methods blocked. | ES | 2026-11-05 |   |
| T06 | MFA on remote access | 3.4 | 6.4 | Compared VPN users with MFA enrollment; signed in with a captured password. | Exception | See WP-3. | ES/KE | 2026-11-10 | WP-3; KE notes |
| T07 | Device inventory | 5.1 | 1.1 | Compared inventory with RMM, EDR and our own sweep. | No exception | 71 devices on all three lists. No strays. | ES | 2026-11-05 | WP-4 |
| T08 | Security updates within 30 days | 5.2 | 7.3 | Checked latest monthly update installed on every supported device. | Exception | See WP-4. As of 11/4 the September 8 release or later is needed to meet policy. October 13 release was still inside its 30 days. | ES | 2026-11-05 | WP-4 |
| T09 | Unsupported systems | 5.3 | 2.2 | Checked OS on every device. | Exception | See WP-4. Windows 10 (support ended 10/14/2025, no extended updates bought) and one Server 2012 R2 (ended 10/10/2023). No written exceptions. | ES | 2026-11-05 | WP-4 |
| T10 | Endpoint protection | 5.4 | 10.1 | Compared EDR console with inventory. | No exception | 71 of 71 installed and checking in. | ES | 2026-11-05 | WP-4 |
| T11 | Quarterly firewall rule review | 5.5 | 4.2 | Read the last four reviews; compared rules with the outside scan. | No exception | 4 of 4 on file. Scan found only the VPN service, which matches the rules. | ES/KE | 2026-11-03 | KE notes |
| T12 | Mill and grain control systems kept separate | 5.6 | 12.2 (IG2) | Tried to reach the Early mill controls from Kiron and from the VPN. | Exception | Reached from both. Operator screen has no password. Look only, nothing touched. | KE | 2026-11-11 | KE notes |
| T13 | Patron personal and tax data | 6.1 | 3.3 | Browsed file shares as an ordinary office user. | Exception | 2025 1099-PATR file open to all network users. Access removed 11/12, retested 11/13. | KE | 2026-11-10 | KE notes |
| T14 | Backups | 6.2, 6.3, 6.4 | 11.2, 11.3, 11.4, 11.5 (IG2) | Read October log; asked for restore tests; checked who can delete backups. | Exception | See WP-6. Five of 8 servers have a job. No restore test since 8/22/2024. Any domain administrator can delete both copies. | ES/KE | 2026-11-11 | WP-6; KE notes |
| T15 | Yearly awareness training | 7.1 | 14.1, 14.2 | Compared training site export with the mailbox list. | Exception | See WP-5. Blank = not done. | ES | 2026-11-06 | WP-5 |
| T16 | Phishing test | 7.3 | 14.2 | One email to all 58 mailboxes, 11/4 at 9:10 a.m. | Exception | See WP-5. | KE | 2026-11-06 | WP-5; KE notes |
| T17 | Changes to supplier bank details | 7.4 | - | Called accounts payable as a fertilizer supplier and asked for a bank change. | Exception | Change was keyed the same afternoon. No call-back, no second approval. Reversed before any payment. | KE | 2026-11-05 | KE notes |
| T18 | Password reset and fake vendor calls | 3.1 | 14.2 | Called IT for a password reset; called Schaller as a Loess Hills technician. | No exception | Both refused. | KE | 2026-11-05 | KE notes |
| T19 | Incident response plan | 8.1, 8.2 | 17.1, 17.2, 17.3 | Read the plan; asked for reviews and exercises. | Exception | Plan dated 5/2021. Coordinator named in it left in 2023. No exercise ever held. Insurer hotline not in it. | ES | 2026-11-06 | Interviews |
| T20 | Security alerts looked at same business day | 8.3 | 8.11 (IG2) | Timed the response to the alert our testing set off. | Exception | Alert 11/10 2:32 p.m. Opened 11/11 8:05 a.m. | KE | 2026-11-11 | KE notes |
| T21 | Vendor accounts are per person | 9.2 | 5.4 | Asked Loess Hills how its technicians sign in. | Exception | All four technicians share one login, lhtech. See WP-2 and WP-3. | ES | 2026-11-05 | WP-2, WP-3 |
| T22 | Local administrator passwords | 3.1 | 5.2 | Checked 10 workstations. | No exception | 10 of 10 different and rotating every 30 days (Windows LAPS). | KE | 2026-11-09 | KE notes |

**Sheet: WP-1 Separations**

| WP-1  Separated employees |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Boyer Ridge Farmers Cooperative \| Security audit 2026 \| NRA-2026-041 |   |   |   |   |   |   |   |   |   |
| Rule (policy 4.3): login disabled by close of the next business day after the last day worked. |   |   |   |   |   |   |   |   |   |
| Employee | Position | Location | Last day worked | IT notified | Login disabled | Status 11/4/2026 | Last logon (both DCs) | Had VPN | Notes |
| E-0417 | Scale operator (seasonal) | Arthur | 2025-11-25 | 2025-11-24 | 2025-11-26 | Disabled | 2025-11-25 | N |   |
| E-0388 | Feed mill operator | Early | 2025-12-19 | 2025-12-19 | 2025-12-22 | Disabled | 2025-12-19 | N |   |
| E-0402 | Custom applicator | Schaller | 2026-01-16 | 2026-02-09 | 2026-02-09 | Disabled | 2026-01-15 | N | IT told after the fact |
| E-0295 | Agronomy sales | Schaller | 2026-02-27 | none found |   | ENABLED | 2026-03-19 | Y | Last logon is after last day. Laptop came back 3/31. VPN log only goes back 90 days |
| E-0431 | Office clerk | Odebolt | 2026-03-13 | 2026-03-12 | 2026-03-16 | Disabled | 2026-03-13 | N |   |
| E-0440 | Truck driver | Kiron | 2026-04-10 | n/a |   | No login |   | N | Never had an account |
| E-0356 | Grain merchandiser | Odebolt | 2026-05-29 | none found |   | ENABLED | 2026-05-29 | Y |   |
| E-0449 | Applicator (seasonal) | Schaller | 2026-06-30 | 2026-06-30 | 2026-07-01 | Disabled | 2026-06-29 | N |   |
| E-0377 | Energy delivery driver | Odebolt | 2026-07-17 | 2026-07-17 | 2026-07-20 | Disabled | 2026-07-17 | N |   |
| E-0452 | Summer intern | Odebolt | 2026-08-07 | 2026-08-07 |   | ENABLED | 2026-08-07 | N | Email was there. Tariq on vacation that week |
| E-0311 | Location manager | Kiron | 2026-08-28 | 2026-09-14 | 2026-09-14 | Disabled | 2026-08-28 | Y | IT told after the fact. VPN removed with the account |
| E-0460 | Scale operator (seasonal) | Early | 2026-10-16 | 2026-10-15 | 2026-10-19 | Disabled | 2026-10-16 | N |   |
| Tariq disabled the three open accounts on 11/5. Checked 11/6: all three off and out of the VPN group. ES |   |   |   |   |   |   |   |   |   |

**Sheet: WP-2 Admin &amp; service**

| WP-2  Domain Admins and service accounts |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Boyer Ridge Farmers Cooperative \| Security audit 2026 \| NRA-2026-041 |   |   |   |   |   |   |
| Domain BRFC.LOCAL. Cracking limited to 24 hours per ticket. |   |   |   |   |   |   |
| Account | What it is | Domain Admin | Service name (SPN) | Password last set | Recovered by us | Notes |
| Administrator | Built-in account | Y | N | 2026-08-03 | not tried | Sealed in safe. Fine |
| a0331 | Tariq, admin account | Y | N | 2026-09-21 | not tried | This is the one he should be using. MFA on |
| u0331 | Tariq, everyday account | Y | N | 2026-07-14 | not tried | Reads email with this. Does not need admin |
| lhtech | Loess Hills Technology, shared by 4 technicians | Y | N | 2023-04-17 | not tried | Also on VPN with no MFA, see WP-3 |
| svc\_agsync | AgriLedger scale-ticket sync on BR-SCALE01 | Y | Y | 2018-06-12 | YES, 11 minutes | 9 characters. Reset by Tariq 11/12 to 30 random characters. Still a Domain Admin 11/13 |
| svc\_backup | Backup jobs on BR-BKP01 | Y | Y | 2021-09-08 | no |   |
| svc\_sql | AgriLedger database on BR-ERP01 | N | Y | 2022-03-03 | no |   |
| svc\_print | Print accounting on BR-PRINT01 | N | Y | 2020-01-28 | no |   |
| Six Domain Admins in all. Policy 3.3 wants service passwords of 25+ characters, changed every 12 months, with only the rights they need. |   |   |   |   |   |   |

**Sheet: WP-3 VPN**

| WP-3  VPN accounts and MFA |   |   |   |
|---|---|---|---|
| Boyer Ridge Farmers Cooperative \| Security audit 2026 \| NRA-2026-041 |   |   |   |
| Firewall export 11/4/2026. 16 accounts allowed. |   |   |   |
| Account | Who | MFA enrolled | Notes |
| u0108 | General manager | N | MFA taken off July 2026 at his request. No written exception |
| u0176 | Feed mill manager, Early | Y |   |
| u0214 | Controller | Y |   |
| u0233 | Grain department manager | Y |   |
| u0248 | Agronomy manager | Y |   |
| u0295 | Agronomy sales | N | Left 2/27/2026, see WP-1 |
| u0302 | Energy manager | Y |   |
| u0331 | IT coordinator | Y |   |
| u0345 | Grain merchandiser | Y |   |
| u0356 | Grain merchandiser | N | Left 5/29/2026, see WP-1 |
| u0367 | Agronomy sales | N | New phone in spring, never re-enrolled |
| u0371 | Agronomy sales | Y |   |
| u0394 | Location manager, Arthur | Y |   |
| u0419 | Accountant | Y |   |
| u0423 | Grain office assistant, Kiron | N | Added 9/2026 to cover evenings at harvest. Never enrolled. Used in our test 11/10 |
| lhtech | Loess Hills Technology (shared) | N | Vendor account. Also Domain Admin |
| The firewall asks for MFA only if the user is enrolled. If not enrolled it lets the password through. One setting changes that (Require for all). |   |   |   |

**Sheet: WP-4 Devices**

| WP-4  Devices, operating systems and updates |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Boyer Ridge Farmers Cooperative \| Security audit 2026 \| NRA-2026-041 |   |   |   |   |   |   |   |
| RMM and EDR exports 11/4/2026. Update month = latest monthly Windows security update installed. |   |   |   |   |   |   |   |
| Device | Type | Location | Operating system | Update month | EDR installed | EDR last seen | Notes |
| BR-DC01 | Server | Odebolt | Windows Server 2019 | 2026-10 | Y | 2026-11-04 | Domain controller |
| BR-DC02 | Server | Odebolt | Windows Server 2019 | 2026-10 | Y | 2026-11-04 | Domain controller |
| BR-FILE01 | Server | Odebolt | Windows Server 2019 | 2026-09 | Y | 2026-11-04 | File shares |
| BR-PRINT01 | Server | Odebolt | Windows Server 2016 | 2026-09 | Y | 2026-11-04 | Print. Support ends 1/12/2027 |
| BR-ERP01 | Server | Odebolt | Windows Server 2022 | 2026-10 | Y | 2026-11-04 | AgriLedger and database |
| BR-BKP01 | Server | Odebolt | Windows Server 2019 | 2026-09 | Y | 2026-11-04 | Backups |
| BR-SCALE01 | Server | Odebolt | Windows Server 2012 R2 | 2023-10 | Y | 2026-11-04 | Scale tickets, all locations |
| BR-FEED01 | Server | Early | Windows Server 2019 | 2026-06 | Y | 2026-11-04 | Feed formulas and batch history |
| ODE-WS01 | Desktop | Odebolt | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| ODE-WS02 | Desktop | Odebolt | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| ODE-WS03 | Desktop | Odebolt | Windows 11 Pro | 2026-10 | Y | 2026-11-03 |   |
| ODE-LT04 | Laptop | Odebolt | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| ODE-WS05 | Desktop | Odebolt | Windows 11 Pro | 2026-09 | Y | 2026-11-04 |   |
| ODE-LT06 | Laptop | Odebolt | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| ODE-WS07 | Desktop | Odebolt | Windows 10 Pro 22H2 | 2025-10 | Y | 2026-11-03 |   |
| ODE-WS08 | Desktop | Odebolt | Windows 11 Pro | 2026-09 | Y | 2026-11-03 |   |
| ODE-LT09 | Laptop | Odebolt | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| ODE-WS10 | Desktop | Odebolt | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| ODE-WS11 | Desktop | Odebolt | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| ODE-LT12 | Laptop | Odebolt | Windows 11 Pro | 2026-10 | Y | 2026-11-03 |   |
| ODE-LT13 | Laptop | Odebolt | Windows 11 Pro | 2026-10 | Y | 2026-11-03 |   |
| ODE-WS14 | Desktop | Odebolt | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| ODE-LT15 | Laptop | Odebolt | Windows 11 Pro | 2026-09 | Y | 2026-11-04 |   |
| ODE-WS16 | Desktop | Odebolt | Windows 10 Pro 22H2 | 2025-10 | Y | 2026-11-04 |   |
| ODE-LT17 | Laptop | Odebolt | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| ODE-LT18 | Laptop | Odebolt | Windows 11 Pro | 2026-09 | Y | 2026-11-04 |   |
| ODE-WS19 | Desktop | Odebolt | Windows 11 Pro | 2026-09 | Y | 2026-11-04 |   |
| ODE-WS20 | Desktop | Odebolt | Windows 11 Pro | 2026-09 | Y | 2026-11-04 |   |
| ODE-WS21 | Desktop | Odebolt | Windows 11 Pro | 2026-09 | Y | 2026-11-04 |   |
| ODE-WS22 | Desktop | Odebolt | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| ODE-WS23 | Desktop | Odebolt | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| ODE-WS24 | Desktop | Odebolt | Windows 11 Pro | 2026-09 | Y | 2026-11-04 |   |
| ODE-WS25 | Desktop | Odebolt | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| ODE-LT26 | Laptop | Odebolt | Windows 11 Pro | 2026-09 | Y | 2026-11-04 |   |
| ART-WS01 | Desktop | Arthur | Windows 10 Pro 22H2 | 2025-10 | Y | 2026-11-04 |   |
| ART-LT02 | Laptop | Arthur | Windows 11 Pro | 2026-05 | Y | 2026-11-04 | Laptop |
| ART-WS03 | Desktop | Arthur | Windows 10 Pro 22H2 | 2025-10 | Y | 2026-11-03 | Scale house |
| ART-LT04 | Laptop | Arthur | Windows 11 Pro | 2026-05 | Y | 2026-11-04 | Laptop |
| ART-LT05 | Laptop | Arthur | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| ART-WS06 | Desktop | Arthur | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| ART-WS07 | Desktop | Arthur | Windows 10 Pro 22H2 | 2025-10 | Y | 2026-11-04 | Scale house |
| ART-WS08 | Desktop | Arthur | Windows 10 Pro 22H2 | 2025-10 | Y | 2026-11-04 |   |
| KIR-LT01 | Laptop | Kiron | Windows 11 Pro | 2026-07 | Y | 2026-11-04 | Laptop |
| KIR-WS02 | Desktop | Kiron | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| KIR-WS03 | Desktop | Kiron | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| KIR-LT04 | Laptop | Kiron | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| KIR-WS05 | Desktop | Kiron | Windows 10 Pro 22H2 | 2025-10 | Y | 2026-11-04 |   |
| KIR-WS06 | Desktop | Kiron | Windows 11 Pro | 2026-09 | Y | 2026-11-04 |   |
| KIR-LT07 | Laptop | Kiron | Windows 11 Pro | 2026-07 | Y | 2026-11-04 | Laptop |
| KIR-WS08 | Desktop | Kiron | Windows 10 Pro 22H2 | 2025-10 | Y | 2026-11-03 | Scale house |
| KIR-WS09 | Desktop | Kiron | Windows 10 Pro 22H2 | 2025-10 | Y | 2026-11-04 | Scale house |
| SCH-WS01 | Desktop | Schaller | Windows 11 Pro | 2026-10 | Y | 2026-11-04 |   |
| SCH-LT02 | Laptop | Schaller | Windows 11 Pro | 2026-06 | Y | 2026-11-04 | Laptop, mostly in the pickup |
| SCH-LT03 | Laptop | Schaller | Windows 11 Pro | 2026-08 | Y | 2026-11-04 | Laptop, mostly in the pickup |
| SCH-WS04 | Desktop | Schaller | Windows 10 Pro 22H2 | 2025-10 | Y | 2026-11-04 |   |
| SCH-LT05 | Laptop | Schaller | Windows 11 Pro | 2026-05 | Y | 2026-11-04 | Laptop, mostly in the pickup |

… (15 more rows in the original file)

**Sheet: WP-5 Phish &amp; training**

| WP-5  Phishing test and awareness training |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Boyer Ridge Farmers Cooperative \| Security audit 2026 \| NRA-2026-041 |   |   |   |   |   |   |
| Sent 11/4/2026 9:10 a.m. to 58 of 58 mailboxes. Times are a.m. on 11/4. Pretext: shared harvest bonus schedule, sign-in page copy. |   |   |   |   |   |   |
| Employee | Position | Location | Clicked link | Entered password | Reported to IT | 2026 training done |
| E-0108 | General manager | Odebolt |   |   |   | 2026-09-03 |
| E-0120 | Elevator operator | Odebolt |   |   |   | 2026-07-15 |
| E-0125 | Office clerk | Early |   |   |   | 2026-08-17 |
| E-0129 | Grain office assistant | Arthur | 9:12 |   |   |   |
| E-0136 | Payroll and HR clerk | Odebolt | 9:19 |   |   | 2026-08-24 |
| E-0154 | Scale operator | Odebolt |   |   |   | 2026-02-26 |
| E-0156 | Safety director | Odebolt |   |   |   | 2026-07-17 |
| E-0157 | Mill operator | Early |   |   |   | 2026-02-23 |
| E-0158 | Elevator operator | Odebolt | 11:07 | 11:09 |   | 2026-08-17 |
| E-0173 | Patron accounts clerk | Odebolt |   |   |   | 2026-02-20 |
| E-0176 | Feed mill manager | Early |   |   |   | 2026-09-28 |
| E-0191 | Scale operator | Arthur |   |   |   |   |
| E-0194 | Agronomist | Schaller |   |   |   |   |
| E-0195 | Feed delivery driver | Early |   |   |   |   |
| E-0207 | Chemical warehouse lead | Schaller | 9:35 |   |   |   |
| E-0214 | Controller | Odebolt |   |   |   | 2026-09-14 |
| E-0216 | Elevator operator | Kiron |   |   |   |   |
| E-0219 | Custom applicator | Schaller | 11:35 |   |   |   |
| E-0228 | Feed delivery driver | Early |   |   |   | 2026-02-04 |
| E-0233 | Grain department manager | Odebolt |   |   |   | 2026-07-03 |
| E-0240 | Mill operator | Early |   |   |   | 2026-03-03 |
| E-0248 | Agronomy manager | Schaller |   |   |   | 2026-07-07 |
| E-0254 | Office clerk | Odebolt |   |   |   |   |
| E-0256 | Energy delivery driver | Odebolt |   |   |   | 2026-03-09 |
| E-0264 | Custom applicator | Schaller | 11:05 |   |   | 2026-08-17 |
| E-0284 | Location manager | Kiron |   |   |   |   |
| E-0299 | Scale operator | Kiron | 9:42 |   |   |   |
| E-0302 | Energy manager | Odebolt |   |   |   | 2026-07-20 |
| E-0308 | Truck dispatcher | Kiron |   |   |   | 2026-02-09 |
| E-0317 | Warehouse clerk | Arthur | 10:13 | 10:15 |   |   |
| E-0318 | Maintenance lead | Odebolt |   |   |   |   |
| E-0327 | Front desk | Odebolt |   |   | 9:41 | 2026-03-09 |
| E-0331 | IT coordinator | Odebolt |   |   | 9:48 | 2026-08-12 |
| E-0341 | Grain originator | Odebolt |   |   |   | 2026-08-07 |
| E-0345 | Grain merchandiser | Odebolt |   |   |   | 2026-09-14 |
| E-0353 | Energy delivery driver | Odebolt |   |   | 10:02 | 2026-03-18 |
| E-0357 | Energy dispatcher | Odebolt |   |   |   | 2026-03-23 |
| E-0363 | Elevator operator | Kiron |   |   |   | 2026-03-02 |
| E-0367 | Agronomy sales | Schaller | 10:10 | 10:12 |   |   |
| E-0371 | Agronomy sales | Schaller | 10:19 |   |   | 2026-02-13 |
| E-0373 | Seed specialist | Schaller |   |   |   |   |
| E-0378 | Mill operator | Early |   |   |   | 2026-07-27 |
| E-0387 | Agronomist | Schaller |   |   |   |   |
| E-0393 | Warehouse clerk | Kiron |   |   |   | 2026-02-23 |
| E-0394 | Location manager | Arthur |   |   |   |   |
| E-0396 | Feed sales | Early | 10:55 |   |   |   |
| E-0404 | Elevator operator | Arthur |   |   |   | 2026-03-23 |
| E-0410 | Scale operator | Odebolt |   |   |   |   |
| E-0419 | Accountant | Odebolt |   |   | 10:47 | 2026-07-27 |
| E-0421 | Grain accountant | Odebolt |   |   |   | 2026-02-02 |
| E-0422 | Blend plant operator | Schaller |   |   |   | 2026-02-23 |
| E-0423 | Grain office assistant | Kiron | 9:24 | 9:26 |   |   |
| E-0439 | Maintenance | Kiron | 11:01 | 11:03 |   |   |
| E-0443 | Office clerk | Schaller |   |   |   | 2026-03-26 |
| E-0450 | Elevator operator | Arthur |   |   |   | 2026-08-12 |
| E-0454 | Accounts receivable clerk | Odebolt |   |   |   | 2026-09-21 |

… (5 more rows in the original file)

**Sheet: WP-6 Backups**

| WP-6  Nightly backup log, October 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Boyer Ridge Farmers Cooperative \| Security audit 2026 \| NRA-2026-041 |   |   |   |   |   |
| Five jobs a night, all start 11:00 p.m. Copied from the console on BR-BKP01. |   |   |   |   |   |
| Night of | BR-DC01 | BR-FILE01 | BR-ERP01 | BR-SCALE01 | BR-FEED01 |
| 2026-10-01 | OK | OK | OK | OK | OK |
| 2026-10-02 | OK | OK | OK | OK | OK |
| 2026-10-03 | OK | OK | OK | OK | OK |
| 2026-10-04 | OK | OK | OK | OK | OK |
| 2026-10-05 | OK | OK | OK | OK | OK |
| 2026-10-06 | OK | OK | FAILED (re-run OK 10/7 10:20 a.m.) | OK | OK |
| 2026-10-07 | OK | OK | OK | OK | OK |
| 2026-10-08 | OK | OK | OK | OK | OK |
| 2026-10-09 | OK | OK | OK | OK | OK |
| 2026-10-10 | OK | OK | OK | OK | OK |
| 2026-10-11 | OK | OK | OK | OK | OK |
| 2026-10-12 | OK | OK | OK | OK | OK |
| 2026-10-13 | OK | OK | OK | OK | OK |
| 2026-10-14 | OK | OK | OK | OK | FAILED |
| 2026-10-15 | OK | OK | OK | OK | FAILED |
| 2026-10-16 | OK | OK | OK | OK | FAILED |
| 2026-10-17 | OK | OK | OK | OK | FAILED |
| 2026-10-18 | OK | OK | OK | OK | FAILED |
| 2026-10-19 | OK | OK | OK | OK | FAILED |
| 2026-10-20 | OK | OK | OK | OK | FAILED |
| 2026-10-21 | OK | OK | OK | OK | FAILED |
| 2026-10-22 | OK | OK | OK | OK | FAILED |
| 2026-10-23 | OK | OK | OK | OK | FAILED |
| 2026-10-24 | OK | OK | OK | OK | FAILED |
| 2026-10-25 | OK | OK | OK | OK | FAILED |
| 2026-10-26 | OK | OK | OK | OK | FAILED |
| 2026-10-27 | OK | OK | OK | OK | FAILED |
| 2026-10-28 | OK | OK | OK | OK | FAILED |
| 2026-10-29 | OK | OK | OK | OK | FAILED |
| 2026-10-30 | OK | OK | OK | OK | FAILED |
| 2026-10-31 | OK | OK | OK | OK | FAILED |
| BR-FEED01: snapshot error every night. Loess Hills ticket LH-20418 opened 10/15, waiting on the co-op to OK a server restart. Still failing 11/5. No other copy of that server. |   |   |   |   |   |
| No job for BR-DC02, BR-PRINT01 or BR-BKP01. Tariq says he would rebuild those three, not restore them. Not written down anywhere as an exception. |   |   |   |   |   |
| Restore tests: last one on file is 8/22/2024, one folder from BR-FILE01. No server has ever been restored as a test. |   |   |   |   |   |
| Second copy goes to a storage unit at Loess Hills every night, over the same svc\_backup login. No write-once setting or separate password on either copy. |   |   |   |   |   |

**Sheet: WP-7 2025 findings**

| WP-7  Follow-up of 2025 findings |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Boyer Ridge Farmers Cooperative \| Security audit 2026 \| NRA-2026-041 |   |   |   |   |   |   |
| From report NRA-2025-033, 12/5/2025. |   |   |   |   |   |   |
| No. | 2025 finding | 2025 rating | Management said (12/2025) | What we found in 2026 | Status | Test |
| 2025-01 | Email could be opened with a password alone | High | MFA for all by 3/31/2026 | On for 58 of 58 mailboxes. Finished 3/12/2026 | Closed | T05 |
| 2025-02 | Logins of separated employees left on (4 of 9 tested) | High | Payroll to email IT on the last day, starting 1/1/2026 | Still happening, see WP-1 | Not corrected | T02 |
| 2025-03 | No test that backups can be restored | Moderate | Two restore tests in 2026 | None done | Not corrected | T14 |
| 2025-04 | Same local administrator password on every workstation | High | Deploy Windows LAPS by 2/28/2026 | In place since 2/20/2026 | Closed | T22 |
| 2025-05 | Three servers on unsupported Windows Server 2012 R2 | High | Replace all three by 9/30/2026 | Two replaced (2/2026 and 6/2026). BR-SCALE01 still running | Partly corrected | T09 |
| 2025-06 | Yearly training not completed (30 of 58 done, 52%) | Moderate | 90% by 9/30/2026 | Better, but short of 90%. See WP-5 | Partly corrected | T15 |

## NRA\_Report\_Template.docx

[Open the file](inputs/NRA_Report_Template.docx) · Word document, 40 KB

#### Notes to the writer (delete this page)

- Keep the section order. Add or drop rows, tables and figures as the job needs.

- Section 1 fits on one page. It is for directors who do not work with computers.

- Section 5 is for the people who will do the fixing. They should be able to start from it without calling us.

- One finding per underlying problem. Several failed tests can go into one finding. List the test numbers.

- Order findings by rating, worst first. Number them by report year: 2026-01, 2026-02 and so on.

- Mark a finding "Repeat" if the same problem was in last year's report. The rating is not raised for that.

- If something was fixed during fieldwork, keep the finding, rate it as we found it, and say what was fixed and what is left.

- No passwords, no full tax or account numbers. Do not name people who failed a test. Use a position or a count.

- Say only what we saw. If we did not prove it, say so.

- Leave the management response boxes empty in the draft.

Security Audit Report

\[Client name\]  
\[City, state\]

| **Report number** | \[NRA-YYYY-NNN\]                                            |
|-------------------|-------------------------------------------------------------|
| **Status**        | \[Draft for management response / Final\]                   |
| **Report date**   | \[date\]                                                    |
| **Fieldwork**     | \[dates\]                                                   |
| **Prepared for**  | \[name, title\]                                             |
| **Prepared by**   | \[writer\]; testing by \[names\]; reviewed by \[principal\] |

This report describes security weaknesses. Keep it in a safe place and share it only as the engagement letter allows.

#### 1. Executive summary

\[What we were asked. Our overall conclusion. What matters most and why, in business terms. What is working. What we ask the board to do.\]

#### 2. Scope, approach and limits

\[What was covered and when, the standards used, how we worked, what was left out, any limits on testing.\]

#### 3. Overall conclusion

\[Satisfactory / Needs improvement / Unsatisfactory, from Appendix A, with the reason.\]

#### 4. Summary of findings

| **No.**     | **Finding** | **Rating** | **Repeat** | **Status at end of fieldwork**  | **Target** |
|-------------|-------------|------------|------------|---------------------------------|------------|
| \[2026-01\] | \[title\]   | \[rating\] | \[Y/N\]    | \[Open / Partly fixed / Fixed\] | \[days\]   |

#### 5. Detailed findings

##### \[2026-01\] \[Title that states the problem\]

[TABLE]

#### 6. Status of earlier findings

| **No.** | **Finding** | **Status** | **What we saw this year** |
|---------|-------------|------------|---------------------------|
|         |             |            |                           |

#### 7. What is working well

\[Controls tested with no exception.\]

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

| **Test** | **Area** | **Policy / CIS** | **Result** | **Finding** |
|----------|----------|------------------|------------|-------------|
|          |          |                  |            |             |

#### Appendix C. Evidence list

\[Workpapers and screenshots relied on, by number.\]
