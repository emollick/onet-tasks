# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## REQ0091842\_leaver\_ticket.pdf

[Open the file](inputs/REQ0091842_leaver_ticket.pdf) · PDF, 3 KB

```
REQ0091842, printed 10 April 2026
Page 1
IT Service Desk
REQ0091842   Leaver: Billy Fernandez
Employee
Billy Fernandez, E20417
Position
Senior Network Engineer, Telecommunications Operations
Location
Hartford HQ, 4th floor
Reason
Resigned, notice given 9 March 2026
Last day
Tuesday 31 March 2026
Reports to
Folake Hunt
Opened
10 March 2026 09:12 by HR Operations
Closed
31 March 2026 17:40 by L. Lynch, Information Security
Tasks
Task
Group
Done
Note
Disable Windows / Active Directory
account
Information Security
31 Mar 17:02
Vault, VPN and jump host sign-in
all use this account
Disable VPN profile and phone app
token
Information Security
31 Mar 17:03
Close mailbox, forward to manager
60 days
Messaging
31 Mar 17:15
Forward to F. Hunt until 30 May
Collect badge 08812
Physical Security
31 Mar 16:30
Collect site key set 14
Telecom Operations
31 Mar 15:10
Returned to V. Reid
Collect laptop FRPG-LT-0417
Desktop Support
31 Mar 16:20
Wiped 2 April
Collect company mobile
860-555-0147
Desktop Support
31 Mar 16:20
Handed to K. Reyes. Line is to
be cancelled Friday 24 April
Systems with their own logins
Telecom Operations
Passed on
Telecom vault items and
equipment logins are handled by
Telecom Operations under
TS-214
Work notes
31 Mar 17:38, L. Lynch: All Information Security tasks finished. Disabled account keeps its group list for
audit. Closing.
1 Apr 08:05, K. Reyes: Telecom side picked up. 30-day clock under TS-214 runs from 31 March.
```

## TS-214\_telecom\_access\_standard\_rev6.pdf

[Open the file](inputs/TS-214_telecom_access_standard_rev6.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
TS-214 rev 6
Page 1
Farmington River Power & Gas Company
TS-214 Access to Telecommunications Systems
Revision
6, effective 1 November 2025 (replaces revision 5, 2 May 2023)
Owner
Folake Hunt, Manager, Telecommunications Operations
Applies to
Employees, contractors and vendors who use company telecommunications systems
1. Scope
1.1   This standard covers the private wide area network, microwave and optical transport, land mobile
radio, telephone systems, site equipment, and the servers that manage them.
1.2   Systems listed in the NERC CIP asset register follow the CIP access program and have their own
vault. No item in the telecommunications vault is on that register.
2. Terms
2.1   Named access is any login, token, key, phone service or vendor contact role that is in one
person's name or was set up for one person.
2.2   A shared secret is a password, PIN, key or community string, used by more than one person or
by a system, that lets its holder log in to, read, manage or place calls through a
telecommunications system. The keys that routers share with the TACACS+ login servers are
shared secrets.
2.3   Routing protocol keys and time service keys are not covered here. They are changed on the
three-year key plan.
2.4   The last day is the last working day in the HR record.
3. Named access when a person leaves
3.1   All named access is turned off by the end of the last day. Named access found later is turned off
on the day it is found.
3.2   Turn the account off and leave the record in place where the system allows it. Where it does not,
save a copy of the settings first and then remove it.
3.3   Turning off named access is a pre-approved change. It needs no maintenance window.
3.4   No scheduled job, feed or system link may run on a named account. If one is found, move it to a
service account before the named account is turned off.
4. Shared secrets when a person leaves
4.1   Every shared secret the person knew is changed, everywhere it is used, within 30 calendar days
of the last day. Day 1 is the day after the last day. Day 30 ends at 23:59.
4.2   A person is taken to know a shared secret if the value still in use was shown to them, was set by
them, or could have been read by them anywhere it is kept outside the vault.

--- page 2 of 2 ---
TS-214 rev 6
Page 2
4.3   Opening a session through the vault does not count as knowing the secret. Nor does being a
member of a vault group.
4.4   Secrets the person did not know stay as they are. Each change carries some risk of an outage or
a lockout, and Operations will not accept changes without a reason under 4.2.
5. Handling secrets
5.1   The vault is the only place a current or new secret is written down. Secrets are not put in
documents, spreadsheets, scripts, tickets or email. Refer to them by vault ID.
5.2   New values come from the vault generator: at least 16 characters, or the longest the equipment
accepts if that is shorter.
5.3   Each vault record holds one value.
6. Use after the last day
6.1   Any use of a person's named access after the last day is reported to Information Security (Luz
Lynch, ext. 45900) on the day it is found, whoever is thought to have used it.
6.2   The account record and the logs are kept as they are until Information Security releases them.
Turning the account off is allowed and expected.
6.3   Nobody may use another person's named account.
7. Extensions
7.1   If a shared secret cannot be changed in 30 days, the Manager, Telecommunications Operations,
may sign an extension for that secret. It must be signed before day 30 ends.
7.2   The request gives the reason, the number of units still on the old secret, what will be done to lower
the risk in the meantime, and the finish date.
7.3   Reasons that can be accepted are site access, safety, a company-wide freeze, or no qualified
person free in any open window before day 30.
7.4   The finish date is no later than 10 calendar days after the reason ends.
8. Records
8.1   The change plan, the extension forms and the closing checklist are kept for three years with the
HR leaver record.
Revision
Date
Change
6
1 Nov 2025
Added 3.4, 4.3 and 7.3. Vault log becomes the record of who was shown a
secret.
5
2 May 2023
30-day limit replaces 90-day limit.
4
14 Sep 2020
Phone services added.
```

## account\_export\_2026-04-10.csv

[Open the file](inputs/account_export_2026-04-10.csv) · CSV table, 22 KB

| device | account | owner\_employee\_id | display\_name | role | status | last\_login | last\_login\_from | password\_last\_changed | comment |
|---|---|---|---|---|---|---|---|---|---|
| tac01 | tacadmin |   | shared, TC-010 | Console administrator | Enabled | 2026-03-25 00:42 | 10.20.8.30 | 2025-10-14 |   |
| tac01 | root |   | shared, TC-011 | Operating system | Enabled | 2026-03-28 06:15 | 10.20.12.30 | 2025-08-19 |   |
| tac01 | knelson | E18862 | Nelson, Katherine | Router level 15 | Enabled | 2026-03-12 11:44 | 10.20.8.30 | 2026-01-19 |   |
| tac01 | kreyes | E22109 | Reyes, Kayla | Router level 1; console account editor | Enabled | 2026-03-14 13:48 | 10.20.8.30 | 2026-02-12 |   |
| tac01 | vreid | E19934 | Reid, Vikram | Router level 1 | Enabled | 2026-03-12 22:21 | 10.20.12.30 | 2025-08-07 |   |
| tac01 | jherrera | E21078 | Herrera, Jeanette | Router level 1; voice gateways level 15 | Enabled | 2026-03-11 23:57 | 10.20.8.30 | 2025-11-28 |   |
| tac01 | bfernandez | E20417 | Fernandez, Billy | Router level 15 | Enabled | 2026-04-10 02:14 | 10.20.8.40 | 2025-11-04 |   |
| tac01 | e31187 | E31187 |   | Router level 1 | Enabled | 2026-03-29 07:45 | 10.20.8.30 | 2025-08-21 |   |
| tac01 | e28840 | E28840 |   | Router level 1 | Enabled | 2026-03-14 10:04 | 10.20.12.30 | 2025-11-23 |   |
| tac01 | e33052 | E33052 |   | Router level 1 | Enabled | 2026-03-12 23:33 | 10.20.12.30 | 2025-06-22 |   |
| tac01 | e30716 | E30716 |   | Router level 1 | Enabled | 2026-03-20 10:50 | 10.20.12.30 | 2026-03-07 |   |
| tac01 | svc-netbak |   | service, nightly router backup | Router level 15 | Enabled | 2026-03-24 10:41 | 10.20.8.40 | 2026-02-17 | Replaces login used by backup job. Tested, not switched over. KN |
| tac01 | e34103 | E34103 |   | Router level 1 | Enabled | 2026-03-13 02:34 | 10.20.12.30 | 2026-02-13 |   |
| tac01 | e27998 | E27998 |   | Router level 1 | Enabled | 2026-03-12 13:09 | 10.20.8.30 | 2025-05-13 |   |
| tac01 | e33240 | E33240 |   | Router level 1 | Enabled | 2026-03-16 08:27 | 10.20.8.30 | 2025-11-20 |   |
| tac01 | e19726 | E19726 |   | Router level 1 | Enabled | 2026-04-03 21:34 | 10.20.8.30 | 2026-02-06 |   |
| tac01 | e25108 | E25108 |   | Router level 1 | Enabled | 2026-04-04 18:57 | 10.20.12.30 | 2025-07-21 |   |
| tac01 | e18376 | E18376 |   | Router level 1 | Enabled | 2026-04-05 18:15 | 10.20.12.30 | 2026-03-13 |   |
| tac01 | e21156 | E21156 |   | Router level 1 | Enabled | 2026-03-27 05:45 | 10.20.8.30 | 2026-01-25 |   |
| tac01 | e17057 | E17057 |   | Router level 1 | Enabled | 2026-04-04 23:26 | 10.20.8.30 | 2026-03-02 |   |
| tac01 | e21748 | E21748 |   | Router level 1 | Enabled | 2026-04-01 21:13 | 10.20.12.30 | 2026-01-17 |   |
| nms01 | nmsadmin |   | shared, TC-018 | Administrator | Enabled | 2026-03-29 18:02 | 10.20.8.30 | 2026-03-12 |   |
| nms01 | nmsdb |   | shared, TC-019 | Database owner | Enabled | 2026-04-10 06:55 | 127.0.0.1 | 2025-06-17 |   |
| nms01 | root |   | shared, TC-020 | Operating system | Enabled | 2026-03-31 11:33 | 10.20.12.30 | 2025-09-09 |   |
| nms01 | knelson | E18862 | Nelson, Katherine | Administrator | Enabled | 2026-03-30 21:59 | 10.20.8.30 | 2025-09-20 |   |
| nms01 | kreyes | E22109 | Reyes, Kayla | Account editor | Enabled | 2026-03-21 14:20 | 10.20.8.30 | 2025-08-22 |   |
| nms01 | vreid | E19934 | Reid, Vikram | Operator | Enabled | 2026-03-14 00:24 | 10.20.12.30 | 2025-09-20 |   |
| nms01 | jbryant | E17650 | Bryant, Julie | Viewer | Enabled | 2026-04-03 04:39 | 10.20.8.30 | 2025-10-12 |   |
| nms01 | jherrera | E21078 | Herrera, Jeanette | Viewer | Enabled | 2026-03-30 17:14 | 10.20.8.30 | 2026-02-25 |   |
| nms01 | bfernandez | E20417 | Fernandez, Billy | Administrator | Enabled | 2026-03-31 11:52 | 10.20.8.30 | 2025-11-04 |   |
| nms01 | labtest | E20417 | Lab test user | Administrator | Enabled | 2026-03-19 15:07 | 10.20.8.30 | 2024-11-13 | temp for trap testing |
| nms01 | tok-outagemap | E20417 | API token | Read alarms | Enabled | 2026-04-10 07:00 | 10.20.8.44 | 2025-03-06 | Outage map feed, every 5 min. No expiry |
| nms01 | tok-capacity | E18862 | API token | Read interfaces | Enabled | 2026-04-10 06:45 | 10.20.8.43 | 2025-08-12 | Expires 2026-08-12 |
| nms01 | e31187 | E31187 |   | Operator | Enabled | 2026-04-02 14:10 | 10.20.8.30 | 2025-07-13 |   |
| nms01 | e28840 | E28840 |   | Operator | Enabled | 2026-03-25 20:36 | 10.20.8.30 | 2025-12-26 |   |
| nms01 | e33052 | E33052 |   | Operator | Enabled | 2026-03-29 11:36 | 10.20.8.30 | 2026-03-28 |   |
| nms01 | e30716 | E30716 |   | Operator | Enabled | 2026-03-13 19:46 | 10.20.12.30 | 2026-02-07 |   |
| nms01 | e25280 | E25280 |   | Viewer | Enabled | 2026-03-26 05:29 | 10.20.12.30 | 2025-12-30 |   |
| nms01 | e34002 | E34002 |   | Viewer | Enabled | 2026-03-13 10:06 | 10.20.8.30 | 2025-09-05 |   |
| nms01 | e30535 | E30535 |   | Viewer | Enabled | 2026-03-13 05:59 | 10.20.8.30 | 2025-09-25 |   |
| nms01 | e33938 | E33938 |   | Viewer | Disabled | 2026-03-30 13:45 | 10.20.8.30 | 2025-11-03 |   |
| nms01 | e26370 | E26370 |   | Viewer | Enabled | 2026-03-31 07:17 | 10.20.8.30 | 2025-07-15 |   |
| nms01 | e18836 | E18836 |   | Viewer | Enabled | 2026-03-20 05:20 | 10.20.8.30 | 2025-06-25 |   |
| nms01 | e23113 | E23113 |   | Viewer | Enabled | 2026-04-01 21:19 | 10.20.8.30 | 2025-07-14 |   |
| nms01 | e29718 | E29718 |   | Viewer | Enabled | 2026-03-22 22:28 | 10.20.8.30 | 2025-11-26 |   |
| nms01 | e33029 | E33029 |   | Viewer | Enabled | 2026-03-29 04:36 | 10.20.8.30 | 2025-10-31 |   |
| nms01 | e22561 | E22561 |   | Viewer | Enabled | 2026-03-18 07:28 | 10.20.8.30 | 2025-08-16 |   |
| nms01 | e22645 | E22645 |   | Viewer | Enabled | 2026-04-06 02:28 | 10.20.8.30 | 2025-09-01 |   |
| nms01 | e24238 | E24238 |   | Viewer | Enabled | 2026-03-29 08:36 | 10.20.12.30 | 2025-10-26 |   |
| nms01 | e34982 | E34982 |   | Viewer | Enabled | 2026-03-16 00:04 | 10.20.12.30 | 2026-01-08 |   |
| nms01 | e16769 | E16769 |   | Viewer | Enabled | 2026-04-04 17:52 | 10.20.8.30 | 2025-11-09 |   |
| nms01 | e28073 | E28073 |   | Viewer | Enabled | 2026-04-01 04:57 | 10.20.12.30 | 2025-11-11 |   |
| nms01 | e17039 | E17039 |   | Viewer | Enabled | 2026-03-19 19:01 | 10.20.8.30 | 2025-07-12 |   |
| nms01 | e18602 | E18602 |   | Viewer | Enabled | 2026-03-12 16:25 | 10.20.8.30 | 2025-04-20 |   |
| nms01 | e33572 | E33572 |   | Viewer | Enabled | 2026-03-14 21:49 | 10.20.8.30 | 2026-02-28 |   |
| nms01 | e15835 | E15835 |   | Viewer | Enabled | 2026-03-19 18:08 | 10.20.12.30 | 2025-10-29 |   |
| nms01 | e19867 | E19867 |   | Viewer | Enabled | 2026-03-26 02:26 | 10.20.12.30 | 2025-10-23 |   |
| nms01 | e30536 | E30536 |   | Viewer | Enabled | 2026-04-01 12:06 | 10.20.8.30 | 2025-12-21 |   |
| nms01 | e30854 | E30854 |   | Viewer | Enabled | 2026-03-16 20:24 | 10.20.8.30 | 2025-10-12 |   |

… (178 more rows in the original file)

## change\_windows\_apr-may\_2026.xlsx

[Open the file](inputs/change_windows_apr-may_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Windows**

| Telecom maintenance windows, 13 April to 15 May 2026. Kept by Rebecca Robinson, change coordinator. Issued 9 April 2026. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| A window runs 23:00 to 04:00 and is named for the night it starts. |   |   |   |   |   |   |   |   |
| Night | Date | WAN | Radio links | Land mobile radio | Voice | Site equipment | Servers | Note |
| Tue | 2026-04-14 | Open | Open | Closed | Open | Open | Open | Console upgrade soak, land mobile radio closed all week |
| Wed | 2026-04-15 | Open | Open | Closed | Open | Open | Open |   |
| Thu | 2026-04-16 | Open | Open | Closed | Closed | Open | Open | Contact center billing run |
| Tue | 2026-04-21 | Closed | Closed | Open | Open | Open | Open | Talcott Mountain ring cutover. K. Nelson on it |
| Wed | 2026-04-22 | Open | Open | Open | Open | Open | Open |   |
| Thu | 2026-04-23 | Open | Open | Closed | Open | Open | Open |   |
| Tue | 2026-04-28 | Closed | Open | Closed | Open | Open | Open | WAN and land mobile radio closed ahead of drill |
| Wed | 2026-04-29 | Closed | Closed | Closed | Closed | Closed | Closed | Statewide storm drill, 29 April 07:00 to 30 April 12:00 |
| Thu | 2026-04-30 | Open | Open | Closed | Open | Open | Open |   |
| Tue | 2026-05-05 | Open | Open | Open | Open | Open | Open |   |
| Wed | 2026-05-06 | Open | Open | Open | Open | Open | Open |   |
| Thu | 2026-05-07 | Open | Open | Open | Closed | Open | Open | Contact center billing run |
| Tue | 2026-05-12 | Open | Open | Open | Open | Open | Open |   |
| Wed | 2026-05-13 | Open | Open | Open | Open | Open | Open |   |
| Thu | 2026-05-14 | Open | Open | Open | Open | Open | Open |   |

**Sheet: People**

| Who can work which night. Yes = free for a window. Days are for site visits. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Night | Date | K. Nelson | V. Reid | J. Bryant | J. Herrera | Note |
| Tue | 2026-04-14 | No | Yes | No | Yes | Nelson on day training |
| Wed | 2026-04-15 | Yes | Yes | No | Yes |   |
| Thu | 2026-04-16 | Yes | Yes | No | Yes |   |
| Tue | 2026-04-21 | Cutover | Leave | Yes | Yes | Reid on leave 20 to 24 April |
| Wed | 2026-04-22 | Yes | Leave | Yes | No |   |
| Thu | 2026-04-23 | Yes | Leave | Yes | Yes |   |
| Tue | 2026-04-28 | Yes | Yes | No | Yes |   |
| Wed | 2026-04-29 | Drill | Drill | Drill | Drill |   |
| Thu | 2026-04-30 | Yes | Yes | Yes | Yes |   |
| Tue | 2026-05-05 | Yes | Yes | Yes | Yes |   |
| Wed | 2026-05-06 | Yes | Yes | Yes | No |   |
| Thu | 2026-05-07 | Yes | No | Yes | Yes |   |
| Tue | 2026-05-12 | Yes | Yes | No | Yes |   |
| Wed | 2026-05-13 | Yes | Yes | Yes | Yes |   |
| Thu | 2026-05-14 | No | Yes | Yes | Yes |   |
| Reid, daytime site visits: free Fri 17 April and Mon 27 April. Other weekdays in April are booked (cutover staging, drill set-up). From 4 May, free any weekday. |   |   |   |   |   |   |

**Sheet: Rules**

- Booking rules
- Change forms for a week are due by 12:00 on the Monday of that week.
- Nobody works more than two windows in a week (Sunday to Saturday).
- After a window, no work before 14:00 that day.
- One person does one job at a time. Different people can work the same night.
- No extra windows in April. System Operations has turned down all weekend and Monday requests until the storm drill is over.
- Every job needs a back-out step that can be finished inside the window.
- Work marked "any time" in the secret change notes needs no window and no form.

## email\_carrier\_trunk\_password.eml

[Open the file](inputs/email_carrier_trunk_password.eml) · email, 2 KB

```
From: Jeanette Herrera <jeanette.herrera@frpg-ct.com>
To: Kayla Reyes <kayla.reyes@frpg-ct.com>
Date: Thu, 02 Apr 2026 10:07:13 -0400
Subject: FW: Changing the registration password on your SIP trunk

Kayla, here is what the carrier told me last time I asked. Keep it with your
vault papers. I can send them a form any day I am in.

Jeanette

----- Forwarded message -----
From: Business Voice Provisioning <provisioning@quinnipiaccarrier.net>
To: Jeanette Herrera <jeanette.herrera@frpg-ct.com>
Date: Thu, 19 Mar 2026 14:51:02 -0400
Subject: Changing the registration password on your SIP trunk

Hello Jeanette,

Account 4471-0093-FRPG, trunk 860-555-0100, 600 call paths.

To change the registration password:

  - We need 10 business days' notice on form BV-12. We start counting on the
    first business day after we receive it. The change can be booked for
    the first change morning after the tenth day, or any later one.
  - An engineer joins your call and changes our side while you change yours.
    Engineers do this only on Wednesday and Friday mornings, from
    midnight to 4:00 a.m.
  - The form has to come from an authorized contact. We have two on file:
    Billy Fernandez (primary) and Jeanette Herrera. Contacts can be added or
    removed on the same form.

At present the trunk accepts a registration from any address that has the
right user name and password. We can restrict it to the addresses of your own
gateways. There is no charge and it takes one business day from an authorized
contact's email.

Business Voice Provisioning
Quinnipiac Carrier Services
```

## email\_reid\_site\_access.eml

[Open the file](inputs/email_reid_site_access.eml) · email, 1 KB

```
From: Vikram Reid <vikram.reid@frpg-ct.com>
To: Kayla Reyes <kayla.reyes@frpg-ct.com>
Date: Wed, 08 Apr 2026 15:22:41 -0400
Subject: Harrier radios and site access

Kayla,

Site access for the older radios, since you asked.

Haystack, Talcott, Soapstone and West Peak are all fine to drive to.
Canaan Mountain is not. The town has the road posted for mud season and
the gate is locked through Friday, May 8. Nothing over 6,000 lb goes up and
the walk in is five miles with the craft kit. Storm or outage only, and then
it is a helicopter. First day I can be there is Monday, May 11. Both radios up
there are the old kind.

I have the key set Billy turned in. Canaan gate key and shelter key are on
it.

Not related, but you will see it on the NOC sheet: Willimantic lost fiber
Monday night. I drove out, plugged in at the cell gateway and worked across
to Middletown from there to get the tunnel bounced. My login only reads on
those boxes so it took longer than it should have. Back up just after 22:00.
I would like to talk to Katherine about level 15 for storm nights.

I am away the week of the 20th with the kids. Back on the 27th.

Vikram
```

## router\_configs\_2026-04-10.txt

[Open the file](inputs/router_configs_2026-04-10.txt) · text, 102 KB

```
########################################################################
# Configuration archive export - nms01 (10.20.8.40)  /archive/current/
# Export run 2026-04-10 07:15 EDT by kreyes.  Devices: 24.
# Each block is the saved "show running-config" collected by the nightly
# backup job at 02:10 on 2026-04-10.
########################################################################


=================== hfd-core-r1   10.20.0.1   Hartford HQ ===================
hfd-core-r1#show running-config
Building configuration...

Current configuration : 5081 bytes
!
! Last configuration change at 01:06:01 EDT Wed Apr 8 2026 by knelson
!
version 17.9
service nagle
service tcp-keepalives-in
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname hfd-core-r1
!
boot-start-marker
boot-end-marker
!
logging buffered 64000 informational
enable secret 9 $9$aRloC4ODuJ7W8f$vnRJL37pF7PXtkzYjvXBzF83pd33jbVOMs75iTVJADP
!
aaa new-model
!
aaa authentication login default group tacacs+ local
aaa authentication enable default group tacacs+ enable
aaa authorization exec default group tacacs+ local if-authenticated
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
!
aaa session-id common
clock timezone EST -5 0
clock summer-time EDT recurring
!
no ip source-route
no ip bootp server
no ip domain lookup
ip domain name net.frpg-ct.com
ip cef
!
username knelson privilege 15 secret 9 $9$kzAfsiLHxNr5KN$uv7.OHKODxi475p63yMKvI1W/MlFJX.oohSHq2MeyHA
username netadm privilege 15 secret 9 $9$knA7YJ9C.imhQO$mFX25IXyD3jm.ijssIId51cIc8/0VC4WtOBXwD6VBVS
!
ip ftp source-interface Loopback0
ip ftp username svc-cfgbak
ip ftp password 7 06241A7047420C001B35000208032F147D786B
ip ssh time-out 60
ip ssh version 2
ip ssh pubkey-chain
  username knelson
   key-hash ssh-rsa 0DD1060E19DAB1A39752B8444357A607 knelson@FRPG-LT-0388
!
interface Loopback0
 description Hartford HQ management
 ip address 10.20.0.1 255.255.255.255
!
interface GigabitEthernet0/0/0
 description hfd-mid OC path A ckt FRPG-T3594
 ip address 10.21.0.1 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf message-digest-key 1 md5 7 080E5F5E0F5426471C053E553C
 ip ospf network point-to-point
 ip ospf cost 50
 load-interval 30
!
interface GigabitEthernet0/0/1
 description hfd-wby DWDM wave 3 ckt FRPG-T2854
 ip address 10.21.0.5 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf message-digest-key 1 md5 7 1236160714462F542425167925
 ip ospf network point-to-point
 ip ospf cost 100
 load-interval 30
!
interface GigabitEthernet0/0/2
 description ring east ckt FRPG-T2993
 ip address 10.21.0.9 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf message-digest-key 1 md5 7 09635D191F4834420502367B3D
 ip ospf network point-to-point
 ip ospf cost 50
 load-interval 30
!
interface GigabitEthernet0/0/3
 description ring west ckt FRPG-T2812
 ip address 10.21.0.13 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf message-digest-key 1 md5 7 06291C314A032A490B19205A1A
 ip ospf network point-to-point
 ip ospf cost 20
 load-interval 30
!
interface GigabitEthernet0/0/4
 description server LAN
 ip address 10.20.8.2 255.255.255.0
 no ip redirects
 no ip proxy-arp
 load-interval 30
!
router ospf 100
 router-id 10.20.0.1
 auto-cost reference-bandwidth 10000
 area 0 authentication message-digest
 passive-interface default
 no passive-interface GigabitEthernet0/0/0
 no passive-interface GigabitEthernet0/0/1
 no passive-interface GigabitEthernet0/0/2
 no passive-interface GigabitEthernet0/0/3
 network 10.20.0.0 0.0.255.255 area 0
 network 10.21.0.0 0.0.255.255 area 0
!
router bgp 64620
 bgp router-id 10.20.0.1
 bgp log-neighbor-changes
 neighbor 10.20.0.2 remote-as 64620
 neighbor 10.20.0.2 password 7 020F267C3B4B09335C49444F5747
 neighbor 10.20.0.2 update-source Loopback0
 neighbor 10.20.0.3 remote-as 64620
 neighbor 10.20.0.3 password 7 08286E6939540305020C4152787B
 neighbor 10.20.0.3 update-source Loopback0
 neighbor 10.20.0.4 remote-as 64620
 neighbor 10.20.0.4 password 7 1210273022460A163A2C697E6165
 neighbor 10.20.0.4 update-source Loopback0
!
no ip http server
no ip http secure-server
ip tacacs source-interface Loopback0
!
logging source-interface Loopback0
logging host 10.20.8.45
access-list 20 remark NMS and pollers
access-list 20 permit 10.20.8.40
access-list 20 permit 10.20.8.43
access-list 20 deny   any log
access-list 22 remark management logins
access-list 22 permit 10.20.0.0 0.0.255.255
access-list 22 deny   any log
!
snmp-server group NMSRO v3 priv access 20
snmp-server community Zk7wPq4-ro-6dH2 RO 20
snmp-server trap-source Loopback0
snmp-server location Hartford HQ, CT
snmp-server contact FRPG Network Operations Center 860-555-0100
snmp-server enable traps snmp linkdown linkup coldstart
snmp-server enable traps config
snmp-server host 10.20.8.40 version 3 priv nmspoll 
!
tacacs server TAC-HFD
 address ipv4 10.20.8.21
 key 7 097B46580D003813004127253921656660734A
 timeout 5
tacacs server TAC-MID
 address ipv4 10.20.12.21
 key 7 1079014811123D0A07490924362D7E6077425E
 timeout 5
!
banner login ^C
Farmington River Power & Gas - private system. Authorized users only.
Activity is logged and reviewed.
^C
!
line con 0
 exec-timeout 10 0
 logging synchronous
line aux 0
 no exec
 transport input none
line vty 0 15
 access-class 22 in
 exec-timeout 10 0
 transport input ssh
!
ntp authentication-key 1 md5 10401D094811001B0B55 7
ntp authenticate
ntp trusted-key 1
ntp source Loopback0
ntp server 10.20.8.11 key 1
ntp server 10.20.12.11 key 1 prefer
!
end


=================== hfd-core-r2   10.20.0.2   Hartford HQ ===================
hfd-core-r2#show running-config
Building configuration...

Current configuration : 4972 bytes
!
! Last configuration change at 03:03:04 EDT Wed Apr 8 2026 by knelson
!
version 17.9
service nagle
service tcp-keepalives-in
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname hfd-core-r2
!
boot-start-marker
boot-end-marker
!
logging buffered 64000 informational
enable secret 9 $9$pZbu59lttY3mZM$UGIPVzVvyj/QUcL5LKETYbAB5PBWDDiK6IBaRWVEIwc
!
aaa new-model
!
aaa authentication login default group tacacs+ local
aaa authentication enable default group tacacs+ enable
aaa authorization exec default group tacacs+ local if-authenticated
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
!
aaa session-id common
clock timezone EST -5 0
clock summer-time EDT recurring
!
no ip source-route
no ip bootp server
no ip domain lookup
ip domain name net.frpg-ct.com
ip cef
!
username netadm privilege 15 secret 9 $9$/br8xpCU6DHqbu$WCBv.MGfv5kRB/KTb5N7LTX4rMaOxBny9EX9Ii34WZh
username bfernandez privilege 15 secret 9 $9$.i40I/TwSEgviU$i2XBN1wVJTQqwuQwULEUv9qVQcdzadwOUzXyLSJmFLC
!
ip ftp source-interface Loopback0
ip ftp username svc-cfgbak
ip ftp password 7 096E5B581209120B152E16232F232D0C6C724B
ip ssh time-out 60
ip ssh version 2
!
interface Loopback0
 description Hartford HQ management
 ip address 10.20.0.2 255.255.255.255
!
interface GigabitEthernet0/0/0
 description hfd-mid OC path A ckt FRPG-T2225
 ip address 10.21.1.1 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf message-digest-key 1 md5 7 0524151F27016D59170B25431D
 ip ospf network point-to-point
 ip ospf cost 100
 load-interval 30
!
interface GigabitEthernet0/0/1
 description hfd-wby DWDM wave 3 ckt FRPG-T3721
 ip address 10.21.1.5 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf message-digest-key 1 md5 7 0720325C48443A55191C395D12
 ip ospf network point-to-point
 ip ospf cost 20
 load-interval 30
!
interface GigabitEthernet0/0/2
 description ring east ckt FRPG-T1888
 ip address 10.21.1.9 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf message-digest-key 1 md5 7 1438011B0A49097B2A26016434
 ip ospf network point-to-point
 ip ospf cost 10
 load-interval 30
!
interface GigabitEthernet0/0/3
 description ring west ckt FRPG-T4151
 ip address 10.21.1.13 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf message-digest-key 1 md5 7 0720325C48443A55191C395D12
 ip ospf network point-to-point
 ip ospf cost 100
 load-interval 30
!
interface GigabitEthernet0/0/4
 description server LAN
 ip address 10.20.8.3 255.255.255.0
 no ip redirects
 no ip proxy-arp
 load-interval 30
!
router ospf 100
 router-id 10.20.0.2
 auto-cost reference-bandwidth 10000
 area 0 authentication message-digest
 passive-interface default
 no passive-interface GigabitEthernet0/0/0
 no passive-interface GigabitEthernet0/0/1
 no passive-interface GigabitEthernet0/0/2
 no passive-interface GigabitEthernet0/0/3
 network 10.20.0.0 0.0.255.255 area 0
 network 10.21.0.0 0.0.255.255 area 0
!
router bgp 64620
 bgp router-id 10.20.0.2
 bgp log-neighbor-changes
 neighbor 10.20.0.1 remote-as 64620
 neighbor 10.20.0.1 password 7 030D792C3642275E5E0E54534542
 neighbor 10.20.0.1 update-source Loopback0
 neighbor 10.20.0.3 remote-as 64620
 neighbor 10.20.0.3 password 7 10472B3E355A14191C03677D7678
 neighbor 10.20.0.3 update-source Loopback0
 neighbor 10.20.0.4 remote-as 64620
 neighbor 10.20.0.4 password 7 030D792C3642275E5E0E54534542
 neighbor 10.20.0.4 update-source Loopback0
!
no ip http server
no ip http secure-server
ip tacacs source-interface Loopback0
!
logging source-interface Loopback0
logging host 10.20.8.45
access-list 20 remark NMS and pollers
access-list 20 permit 10.20.8.40
access-list 20 permit 10.20.8.43
access-list 20 deny   any log
access-list 22 remark management logins
access-list 22 permit 10.20.0.0 0.0.255.255
access-list 22 deny   any log
!
snmp-server group NMSRO v3 priv access 20
snmp-server community Zk7wPq4-ro-6dH2 RO 20
snmp-server trap-source Loopback0
snmp-server location Hartford HQ, CT
snmp-server contact FRPG Network Operations Center 860-555-0100
snmp-server enable traps snmp linkdown linkup coldstart
snmp-server enable traps config
snmp-server host 10.20.8.40 version 3 priv nmspoll 
!
tacacs server TAC-HFD
 address ipv4 10.20.8.21
 key 7 13321F431F092B2B20690B3C27275E52435258
 timeout 5
tacacs server TAC-MID
 address ipv4 10.20.12.21
 key 7 02310C0A1F03202047032A1617125F5E595573
 timeout 5
!
banner login ^C
Farmington River Power & Gas - private system. Authorized users only.
Activity is logged and reviewed.
^C
!
line con 0
 exec-timeout 10 0
 logging synchronous
line aux 0
 no exec
 transport input none
line vty 0 15
 access-class 22 in
 exec-timeout 10 0
 transport input ssh
!
ntp authentication-key 1 md5 151C1F1C492C39342F62 7
ntp authenticate
ntp trusted-key 1
ntp source Loopback0
ntp server 10.20.8.11 key 1
ntp server 10.20.12.11 key 1 prefer
!
end


=================== mid-core-r1   10.20.0.3   Middletown Operations Center ===================
mid-core-r1#show running-config
Building configuration...

Current configuration : 4902 bytes
!
! Last configuration change at 01:17:36 EDT Wed Apr 8 2026 by knelson
!
version 17.9
service nagle
service tcp-keepalives-in
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname mid-core-r1
!
boot-start-marker
boot-end-marker
!
logging buffered 64000 informational
enable secret 9 $9$F9vy5JcY3SYUb5$mVyas8BM2J2rJ2dSq1/72RWObtWuZOajtR5JIk/m/Hm
!
aaa new-model
!
aaa authentication login default group tacacs+ local
aaa authentication enable default group tacacs+ enable
aaa authorization exec default group tacacs+ local if-authenticated
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
!
aaa session-id common
clock timezone EST -5 0
clock summer-time EDT recurring
!
no ip source-route
no ip bootp server
no ip domain lookup
ip domain name net.frpg-ct.com
ip cef
!
username netadm privilege 15 secret 9 $9$a/bBf7mZkprVAR$kpX5AXZ.5yRxHv2BnJbtdg4ZUjoudf5Fy5EHXY39uHV
!
ip ftp source-interface Loopback0
ip ftp username svc-cfgbak
ip ftp password 7 15301E5D0F262E3D3611272B1700133C580601
ip ssh time-out 60
ip ssh version 2
!
interface Loopback0
 description Middletown Operations Center management
 ip address 10.20.0.3 255.255.255.255
!
interface GigabitEthernet0/0/0
 description hfd-mid OC path A ckt FRPG-T3162
 ip address 10.21.2.1 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf message-digest-key 1 md5 7 09635D191F4834420502367B3D
 ip ospf network point-to-point
 ip ospf cost 100
 load-interval 30
!
interface GigabitEthernet0/0/1
 description hfd-wby DWDM wave 3 ckt FRPG-T2120
 ip address 10.21.2.5 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf message-digest-key 1 md5 7 153D181C02670874263D077305
 ip ospf network point-to-point
 ip ospf cost 50
 load-interval 30
!
interface GigabitEthernet0/0/2
 description ring east ckt FRPG-T2809
 ip address 10.21.2.9 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf message-digest-key 1 md5 7 1236160714462F542425167925
 ip ospf network point-to-point
 ip ospf cost 10
 load-interval 30
!
interface GigabitEthernet0/0/3
 description ring west ckt FRPG-T2472
 ip address 10.21.2.13 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf message-digest-key 1 md5 7 132A04020D41277A252A1A6223
 ip ospf network point-to-point
 ip ospf cost 10
 load-interval 30
!
interface GigabitEthernet0/0/4
 description server LAN
 ip address 10.20.11.2 255.255.255.0
 no ip redirects
 no ip proxy-arp
 load-interval 30
!
router ospf 100
 router-id 10.20.0.3
 auto-cost reference-bandwidth 10000
 area 0 authentication message-digest
 passive-interface default
 no passive-interface GigabitEthernet0/0/0
 no passive-interface GigabitEthernet0/0/1
 no passive-interface GigabitEthernet0/0/2
 no passive-interface GigabitEthernet0/0/3
 network 10.20.0.0 0.0.255.255 area 0
 network 10.21.0.0 0.0.255.255 area 0
!
router bgp 64620
 bgp router-id 10.20.0.3
 bgp log-neighbor-changes
 neighbor 10.20.0.1 remote-as 64620
 neighbor 10.20.0.1 password 7 045229213F6C4A5C191E4841405B
 neighbor 10.20.0.1 update-source Loopback0
 neighbor 10.20.0.2 remote-as 64620
 neighbor 10.20.0.2 password 7 030D792C3642275E5E0E54534542
 neighbor 10.20.0.2 update-source Loopback0
 neighbor 10.20.0.4 remote-as 64620
 neighbor 10.20.0.4 password 7 09456C2E294811001B0B497C7974
 neighbor 10.20.0.4 update-source Loopback0
!
no ip http server
no ip http secure-server
ip tacacs source-interface Loopback0
!
logging source-interface Loopback0
logging host 10.20.8.45
access-list 20 remark NMS and pollers
access-list 20 permit 10.20.8.40
access-list 20 permit 10.20.8.43
access-list 20 deny   any log
access-list 22 remark management logins
access-list 22 permit 10.20.0.0 0.0.255.255
access-list 22 deny   any log
!
snmp-server group NMSRO v3 priv access 20
snmp-server community Zk7wPq4-ro-6dH2 RO 20
snmp-server trap-source Loopback0
snmp-server location Middletown Operations Center, CT
snmp-server contact FRPG Network Operations Center 860-555-0100
snmp-server enable traps snmp linkdown linkup coldstart
snmp-server enable traps config
snmp-server host 10.20.8.40 version 3 priv nmspoll 
!
tacacs server TAC-HFD
 address ipv4 10.20.8.21
 key 7 113E11540317240D0F67082B3A36787746564F
 timeout 5
tacacs server TAC-MID
 address ipv4 10.20.12.21
 key 7 06310770584B26180E5A31041E01677E71796A
 timeout 5
!
banner login ^C
Farmington River Power & Gas - private system. Authorized users only.
Activity is logged and reviewed.
^C
!
line con 0
 exec-timeout 10 0
 logging synchronous
line aux 0
 no exec
 transport input none
line vty 0 15
 access-class 22 in
 exec-timeout 10 0
 transport input ssh
!
ntp authentication-key 1 md5 1419061B4102383B2379 7
ntp authenticate
ntp trusted-key 1
ntp source Loopback0
ntp server 10.20.8.11 key 1
ntp server 10.20.12.11 key 1 prefer
!
end


=================== wby-core-r1   10.20.0.4   Waterbury ===================
wby-core-r1#show running-config
Building configuration...

Current configuration : 4864 bytes
!
! Last configuration change at 02:38:55 EDT Wed Apr 8 2026 by knelson
!
version 17.9
service nagle
service tcp-keepalives-in
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname wby-core-r1
!
boot-start-marker
boot-end-marker
!
logging buffered 64000 informational
enable secret 9 $9$QYmGZhCrhBKnkC$oHvZASirgzyIVPehV5Rr0XyUaOlwVQTFi/QJgg052A/
!
aaa new-model
!
aaa authentication login default group tacacs+ local
aaa authentication enable default group tacacs+ enable
aaa authorization exec default group tacacs+ local if-authenticated
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
!
aaa session-id common
clock timezone EST -5 0
clock summer-time EDT recurring
!
no ip source-route
no ip bootp server
no ip domain lookup
ip domain name net.frpg-ct.com
ip cef
!
username netadm privilege 15 secret 9 $9$wgzZB2.KuBHjYl$j5zw1ZehJ28JGlvXYF5YJjtFSW81d4VD6KpLyLdk.Ga
!
ip ftp source-interface Loopback0
ip ftp username svc-cfgbak
ip ftp password 7 132702430000013335063A3A312516384F5359
ip ssh time-out 60
ip ssh version 2
!
interface Loopback0
 description Waterbury management
 ip address 10.20.0.4 255.255.255.255
!
interface GigabitEthernet0/0/0
 description hfd-mid OC path A ckt FRPG-T2438
 ip address 10.21.3.1 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf message-digest-key 1 md5 7 11260A15115F285C0A2419753E
 ip ospf network point-to-point
 ip ospf cost 50
 load-interval 30
!
interface GigabitEthernet0/0/1
 description hfd-wby DWDM wave 3 ckt FRPG-T3008
 ip address 10.21.3.5 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf message-digest-key 1 md5 7 0524151F27016D59170B25431D
 ip ospf network point-to-point
 ip ospf cost 100
 load-interval 30
!
interface GigabitEthernet0/0/2
 description ring east ckt FRPG-T4192
 ip address 10.21.3.9 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf message-digest-key 1 md5 7 06291C314A032A490B19205A1A
 ip ospf network point-to-point
 ip ospf cost 10
 load-interval 30
!
interface GigabitEthernet0/0/3
 description ring west ckt FRPG-T1281
 ip address 10.21.3.13 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf message-digest-key 1 md5 7 132A04020D41277A252A1A6223
 ip ospf network point-to-point
 ip ospf cost 50
 load-interval 30
!
interface GigabitEthernet0/0/4
 description server LAN
 ip address 10.20.12.2 255.255.255.0
 no ip redirects
 no ip proxy-arp
 load-interval 30
!
router ospf 100
 router-id 10.20.0.4
 auto-cost reference-bandwidth 10000
 area 0 authentication message-digest
 passive-interface default
 no passive-interface GigabitEthernet0/0/0
 no passive-interface GigabitEthernet0/0/1
 no passive-interface GigabitEthernet0/0/2
 no passive-interface GigabitEthernet0/0/3
 network 10.20.0.0 0.0.255.255 area 0
 network 10.21.0.0 0.0.255.255 area 0
!
router bgp 64620
 bgp router-id 10.20.0.4
 bgp log-neighbor-changes
 neighbor 10.20.0.1 remote-as 64620
 neighbor 10.20.0.1 password 7 151B292B34672D36383478744157
 neighbor 10.20.0.1 update-source Loopback0
 neighbor 10.20.0.2 remote-as 64620
 neighbor 10.20.0.2 password 7 045229213F6C4A5C191E4841405B
 neighbor 10.20.0.2 update-source Loopback0
 neighbor 10.20.0.3 remote-as 64620
 neighbor 10.20.0.3 password 7 030D792C3642275E5E0E54534542
 neighbor 10.20.0.3 update-source Loopback0
!
no ip http server
no ip http secure-server
ip tacacs source-interface Loopback0
!
logging source-interface Loopback0
logging host 10.20.8.45
access-list 20 remark NMS and pollers
access-list 20 permit 10.20.8.40
access-list 20 permit 10.20.8.43
access-list 20 deny   any log
access-list 22 remark management logins
access-list 22 permit 10.20.0.0 0.0.255.255
access-list 22 deny   any log
!
snmp-server group NMSRO v3 priv access 20
snmp-server community Zk7wPq4-ro-6dH2 RO 20
snmp-server trap-source Loopback0

… (the rest is in the original file)
```

## secret\_change\_notes.docx

[Open the file](inputs/secret_change_notes.docx) · Word document, 38 KB

#### Secret change notes

Telecommunications Operations. Kept by Katherine Nelson. Last updated 27 March 2026.

How long each change takes, who is signed off to do it, and what else it touches. Times are for one person and include the login, the change, a test login and the vault update. Two people cannot share one job.

| **Vault ID**     | **What**                          | **Done by**    | **When**             | **Time**                            | **Longest** | **How it is done and what else it touches**                                                                                                                                                                                    |
|------------------|-----------------------------------|----------------|----------------------|-------------------------------------|-------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| TC-001, 002, 003 | Router netadm                     | Nelson         | Window               | 10 min a router                     | 63          | Router visit. One visit covers any number of account, enable, community, SNMPv3 and file transfer lines on that router.                                                                                                        |
| TC-004, 005, 006 | Router enable secret              | Nelson         | Window               | Same visit                          | 63          | As above.                                                                                                                                                                                                                      |
| TC-007, 008, 009 | TACACS+ device keys               | Nelson         | Window               | 12 min a router                     | 63          | Separate job from the router visit. The server holds one key for each group and cannot hold an old and a new one together. Start and finish a group in the same night.                                                         |
| TC-010           | tacadmin                          | Nelson         | Any time             | 15 min                              | 32          | Both servers. Nothing else uses it.                                                                                                                                                                                            |
| TC-012           | nmspoll                           | Nelson         | Window               | Router visit, plus 15 min on nms01  | 32          | NMS has one nmspoll profile for all 24 routers. Routers that do not match the profile go grey on the map and raise alarms.                                                                                                     |
| TC-013, 014      | SNMPv2c communities               | Nelson         | Window               | Same visit                          | 32          | Poller keeps one read-only value for all routers.                                                                                                                                                                              |
| TC-017           | svc-cfgbak                        | Nelson         | Window               | Router visit, plus 20 min on file01 | 32          | Nine routers keep this login. Change file01 the same night.                                                                                                                                                                    |
| TC-018           | nmsadmin                          | Nelson         | Any time             | 10 min                              | 64          |                                                                                                                                                                                                                                |
| TC-019           | nmsdb                             | Nelson         | Window               | 45 min                              | 64          | NMS is down while it restarts. Tell the NOC.                                                                                                                                                                                   |
| TC-024           | Cellular gateways                 | Reid           | Window               | 25 min a unit                       | 32          | Unit restarts and is off the air about 8 minutes. The other way in to the 12 hub sites when fibre or routers are down.                                                                                                         |
| TC-025           | Wireless carrier portal           | Reid or Nelson | Any time             | 10 min                              | 20          | Sends a text code at each login. The phone number for the code is changed on the same page.                                                                                                                                    |
| TC-026           | NovaLink radios                   | Reid           | Window               | 10 min a radio                      | 16          | From the element manager, far end of each link first.                                                                                                                                                                          |
| TC-027           | NovaLink element manager emsadmin | Reid           | Window               | 30 min                              | 32          | Do it before the radios.                                                                                                                                                                                                       |
| TC-029           | Harrier radios                    | Reid           | Daytime              | Half a day a site                   | 8           | Letters and digits only. Can only be changed at the radio with a craft cable. Two sites a day at most. The two ends of a link do not have to match. The login itself also works by Telnet from the telecom management network. |
| TC-030, 031      | Optical nodes                     | Nelson         | Window               | 15 min a node                       | 20          |                                                                                                                                                                                                                                |
| TC-033           | Zone core zoneadmin               | Bryant         | Window               | 90 min                              | 24          | Failover test of the zone core is part of the job.                                                                                                                                                                             |
| TC-034           | Repeater sites                    | Bryant         | Window               | 15 min a site                       | 16          |                                                                                                                                                                                                                                |
| TC-039, 040, 041 | PBX and border controllers        | Herrera        | Window               | 20 min a unit                       | 32          |                                                                                                                                                                                                                                |
| TC-042           | Carrier phone trunk               | Herrera        | Window, with carrier | 45 min                              | 32          | Both voice gateways and the carrier change together. Counts as a voice change. See the carrier's message for notice.                                                                                                           |
| TC-044           | Conference bridge admin PIN       | Herrera        | Any time             | 10 min                              | 12 digits   |                                                                                                                                                                                                                                |
| TC-050           | Site alarm units                  | Reid           | Window               | 10 min a unit                       | 12          | From Hartford. No alarms from the site for about 3 minutes.                                                                                                                                                                    |
| TC-051           | DC power plant controllers        | Reid           | Window               | 15 min a unit                       | 10          | From Hartford or at the unit. The controller restarts; the plant keeps running.                                                                                                                                                |
| TC-052           | Console servers                   | Reid           | Window               | 15 min a unit                       | 32          |                                                                                                                                                                                                                                |

#### Other things to know

- Microwave radios, gateways and site equipment: Vikram is the only person signed off. The second transport technician job has been open since January.

- Nightly router backup: nms01 logs in to all 24 routers at 02:10 and saves each configuration to the archive. The login is set in one file on nms01. Changing it takes 10 minutes and can be done any time. Members of TEL-WAN and the NOC can read the archive.

- Outage map: map01 reads NMS alarms with a token. Electric Operations uses that map in storms. A new token takes 10 minutes to make and load, any time.

- The NMS account editor can turn off accounts and tokens on the NMS. On TACACS+, the element managers and the border controllers it takes an administrator.

- Routers keep no "disabled" state for a local login. It is there or it is not.

- Old routers: hay-acc-r1, lit-acc-r1, put-acc-r1 and sim-acc-r1 are due for replacement in the 2027 budget.

## tacacs\_logins\_2026-03-23\_to\_04-10.csv

[Open the file](inputs/tacacs_logins_2026-03-23_to_04-10.csv) · CSV table, 124 KB

| time\_local | server | router | router\_address | user | from\_address | result | level |
|---|---|---|---|---|---|---|---|
| 2026-03-23 00:04:25 | tac01 | glb-acc-r1 | 10.20.0.36 | e23317 | 10.20.12.30 | PASS | 1 |
| 2026-03-23 00:31:43 | tac01 | brs-agg-r1 | 10.20.0.12 | e31187 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 01:00:50 | tac01 | lit-acc-r1 | 10.20.0.40 | e28840 | 10.20.12.30 | PASS | 1 |
| 2026-03-23 01:01:12 | tac01 | tor-agg-r1 | 10.20.0.17 | e31544 | 10.20.12.30 | PASS | 1 |
| 2026-03-23 01:44:21 | tac01 | glb-acc-r1 | 10.20.0.36 | e30716 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 02:10:02 | tac01 | hfd-core-r1 | 10.20.0.1 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:10:10 | tac01 | hfd-core-r2 | 10.20.0.2 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:10:21 | tac01 | mid-core-r1 | 10.20.0.3 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:10:29 | tac01 | wby-core-r1 | 10.20.0.4 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:10:38 | tac02 | nbr-agg-r1 | 10.20.0.11 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:10:51 | tac01 | brs-agg-r1 | 10.20.0.12 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:11:07 | tac02 | mnc-agg-r1 | 10.20.0.13 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:11:14 | tac01 | enf-agg-r1 | 10.20.0.14 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:11:27 | tac01 | wlm-agg-r1 | 10.20.0.16 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:11:34 | tac01 | tor-agg-r1 | 10.20.0.17 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:11:45 | tac01 | wfd-agg-r1 | 10.20.0.18 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:11:56 | tac01 | tal-acc-r1 | 10.20.0.31 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:12:06 | tac01 | can-acc-r1 | 10.20.0.33 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:12:14 | tac01 | soa-acc-r1 | 10.20.0.34 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:12:30 | tac01 | wpk-acc-r1 | 10.20.0.35 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:12:45 | tac01 | glb-acc-r1 | 10.20.0.36 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:12:54 | tac01 | put-acc-r1 | 10.20.0.39 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:13:10 | tac01 | lit-acc-r1 | 10.20.0.40 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:13:23 | tac01 | hfd-vgw-r1 | 10.20.0.51 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:13:35 | tac01 | hfd-vgw-r2 | 10.20.0.52 | bfernandez | 10.20.8.40 | PASS | 15 |
| 2026-03-23 02:16:14 | tac01 | soa-acc-r1 | 10.20.0.34 | e29981 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 02:23:59 | tac01 | hfd-vgw-r1 | 10.20.0.51 | e33052 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 03:03:53 | tac01 | wlm-agg-r1 | 10.20.0.16 | e31187 | 10.20.12.30 | PASS | 1 |
| 2026-03-23 03:04:19 | tac01 | wby-core-r1 | 10.20.0.4 | e31544 | 10.20.12.30 | PASS | 1 |
| 2026-03-23 03:10:41 | tac01 | can-acc-r1 | 10.20.0.33 | e29981 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 04:26:03 | tac01 | hfd-vgw-r2 | 10.20.0.52 | e31187 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 04:40:16 | tac01 | tor-agg-r1 | 10.20.0.17 | e31187 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 04:41:55 | tac01 | hfd-vgw-r2 | 10.20.0.52 | e30716 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 05:06:00 | tac01 | wpk-acc-r1 | 10.20.0.35 | e28840 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 05:30:26 | tac01 | nbr-agg-r1 | 10.20.0.11 | e16204 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 06:00:51 | tac01 | can-acc-r1 | 10.20.0.33 | e29981 | 10.20.12.30 | PASS | 1 |
| 2026-03-23 06:11:41 | tac01 | wfd-agg-r1 | 10.20.0.18 | e33052 | 10.20.12.30 | PASS | 1 |
| 2026-03-23 07:16:48 | tac01 | wpk-acc-r1 | 10.20.0.35 | e30716 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 07:31:57 | tac01 | tal-acc-r1 | 10.20.0.31 | e31544 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 07:35:15 | tac01 | put-acc-r1 | 10.20.0.39 | e30716 | 10.20.8.30 | FAIL |   |
| 2026-03-23 07:50:06 | tac01 | wpk-acc-r1 | 10.20.0.35 | e30716 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 08:14:50 | tac01 | can-acc-r1 | 10.20.0.33 | e30716 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 08:27:32 | tac01 | enf-agg-r1 | 10.20.0.14 | e33052 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 08:47:47 | tac01 | put-acc-r1 | 10.20.0.39 | bfernandez | 10.20.8.30 | PASS | 15 |
| 2026-03-23 08:57:15 | tac01 | mid-core-r1 | 10.20.0.3 | e30716 | 10.20.12.30 | PASS | 1 |
| 2026-03-23 08:59:08 | tac01 | tor-agg-r1 | 10.20.0.17 | vreid | 10.20.8.30 | FAIL |   |
| 2026-03-23 08:59:30 | tac01 | tor-agg-r1 | 10.20.0.17 | vreid | 10.20.8.30 | PASS | 1 |
| 2026-03-23 09:38:52 | tac01 | hfd-vgw-r2 | 10.20.0.52 | jherrera | 10.20.8.30 | PASS | 15 |
| 2026-03-23 09:40:23 | tac01 | hfd-core-r2 | 10.20.0.2 | knelson | 10.20.12.30 | PASS | 15 |
| 2026-03-23 09:42:46 | tac01 | hfd-core-r2 | 10.20.0.2 | e30716 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 09:54:52 | tac01 | soa-acc-r1 | 10.20.0.34 | e30716 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 10:15:23 | tac01 | mid-core-r1 | 10.20.0.3 | e16204 | 10.20.12.30 | PASS | 1 |
| 2026-03-23 10:46:48 | tac02 | wlm-agg-r1 | 10.20.0.16 | bfernandez | 10.20.12.30 | PASS | 15 |
| 2026-03-23 10:53:25 | tac01 | wfd-agg-r1 | 10.20.0.18 | e31187 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 11:00:29 | tac01 | glb-acc-r1 | 10.20.0.36 | knelson | 10.20.8.30 | PASS | 15 |
| 2026-03-23 11:08:43 | tac01 | hfd-vgw-r1 | 10.20.0.51 | e31187 | 10.20.12.30 | PASS | 1 |
| 2026-03-23 11:41:47 | tac01 | wfd-agg-r1 | 10.20.0.18 | bfernandez | 10.20.8.30 | PASS | 15 |
| 2026-03-23 12:17:21 | tac01 | mnc-agg-r1 | 10.20.0.13 | e16204 | 10.20.8.30 | PASS | 1 |
| 2026-03-23 12:41:15 | tac01 | wlm-agg-r1 | 10.20.0.16 | e31187 | 10.20.12.30 | PASS | 1 |

… (1,615 more rows in the original file)

## vault\_activity\_2025-01\_to\_2026-04-10.csv

[Open the file](inputs/vault_activity_2025-01_to_2026-04-10.csv) · CSV table, 221 KB

| event\_no | time\_local | user | action | vault\_id | vault\_name | from\_address | result | detail |
|---|---|---|---|---|---|---|---|---|
| 600118 | 2025-01-06 08:00:25 | kreyes | CHANGE\_MANUAL | TC-001 | WAN core routers / netadm (local) | 10.64.18.22 | OK | Go-live reset |
| 600120 | 2025-01-06 08:08:48 | kreyes | CHANGE\_MANUAL | TC-002 | WAN aggregation routers / netadm (local) | 10.64.18.22 | OK | Go-live reset |
| 600122 | 2025-01-06 08:16:46 | kreyes | CHANGE\_MANUAL | TC-003 | WAN access routers and voice gateways / netadm (local) | 10.64.18.22 | OK | Go-live reset |
| 600124 | 2025-01-06 08:24:43 | kreyes | CHANGE\_MANUAL | TC-004 | WAN core routers / enable secret | 10.64.18.22 | OK | Go-live reset |
| 600128 | 2025-01-06 08:32:26 | kreyes | CHANGE\_MANUAL | TC-005 | WAN aggregation routers / enable secret | 10.64.18.22 | OK | Go-live reset |
| 600131 | 2025-01-06 08:40:37 | kreyes | CHANGE\_MANUAL | TC-006 | WAN access routers and voice gateways / enable secret | 10.64.18.22 | OK | Go-live reset |
| 600134 | 2025-01-06 08:48:57 | kreyes | CHANGE\_MANUAL | TC-007 | TACACS+ servers / Device key, group CORE | 10.64.18.22 | OK | Go-live reset |
| 600135 | 2025-01-06 09:00:52 | kreyes | CHANGE\_MANUAL | TC-008 | TACACS+ servers / Device key, group AGG | 10.64.18.22 | OK | Go-live reset |
| 600138 | 2025-01-06 09:08:43 | kreyes | CHANGE\_MANUAL | TC-009 | TACACS+ servers / Device key, group ACCESS | 10.64.18.22 | OK | Go-live reset |
| 600142 | 2025-01-06 09:16:29 | kreyes | CHANGE\_MANUAL | TC-010 | TACACS+ servers / tacadmin (web console) | 10.64.18.22 | OK | Go-live reset |
| 600146 | 2025-01-06 09:24:43 | kreyes | CHANGE\_MANUAL | TC-011 | TACACS+ servers / root (operating system) | 10.64.18.22 | OK | Go-live reset |
| 600148 | 2025-01-06 09:32:30 | kreyes | CHANGE\_MANUAL | TC-012 | All WAN routers / nmspoll (SNMPv3, login and privacy secrets) | 10.64.18.22 | OK | Go-live reset |
| 600150 | 2025-01-06 09:40:05 | kreyes | CHANGE\_MANUAL | TC-013 | All WAN routers / Read-only community (SNMPv2c) | 10.64.18.22 | OK | Go-live reset |
| 600152 | 2025-01-06 09:48:22 | kreyes | CHANGE\_MANUAL | TC-014 | All WAN routers / Read-write community (SNMPv2c) | 10.64.18.22 | OK | Go-live reset |
| 600154 | 2025-01-06 10:00:47 | kreyes | CHANGE\_MANUAL | TC-015 | WAN routers / Routing protocol keys (OSPF, BGP) | 10.64.18.22 | OK | Go-live reset |
| 600156 | 2025-01-06 10:08:32 | kreyes | CHANGE\_MANUAL | TC-016 | WAN routers / Time service key (NTP) | 10.64.18.22 | OK | Go-live reset |
| 600159 | 2025-01-06 10:16:42 | kreyes | CHANGE\_MANUAL | TC-017 | Image and file server / svc-cfgbak (file transfer) | 10.64.18.22 | OK | Go-live reset |
| 600162 | 2025-01-06 10:24:07 | kreyes | CHANGE\_MANUAL | TC-018 | Network management system / nmsadmin | 10.64.18.22 | OK | Go-live reset |
| 600163 | 2025-01-06 10:32:40 | kreyes | CHANGE\_MANUAL | TC-019 | Network management system / nmsdb (database) | 10.64.18.22 | OK | Go-live reset |
| 600166 | 2025-01-06 10:40:19 | kreyes | CHANGE\_MANUAL | TC-020 | Network management system / root (operating system) | 10.64.18.22 | OK | Go-live reset |
| 600169 | 2025-01-06 10:48:25 | kreyes | CHANGE\_MANUAL | TC-021 | Log server / logadmin | 10.64.18.22 | OK | Go-live reset |
| 600173 | 2025-01-06 11:00:40 | kreyes | CHANGE\_MANUAL | TC-022 | Jump hosts / jumpadm (local) | 10.64.18.22 | OK | Go-live reset |
| 600177 | 2025-01-06 11:08:16 | kreyes | CHANGE\_MANUAL | TC-023 | Capacity poller / svc-poller | 10.64.18.22 | OK | Go-live reset |
| 600180 | 2025-01-06 11:16:52 | kreyes | CHANGE\_MANUAL | TC-024 | Cellular gateways / admin | 10.64.18.22 | OK | Go-live reset |
| 600183 | 2025-01-06 11:24:09 | kreyes | CHANGE\_MANUAL | TC-025 | Wireless carrier portal (Tidewater Wireless) / frpg-telecom | 10.64.18.22 | OK | Go-live reset |
| 600185 | 2025-01-06 11:32:56 | kreyes | CHANGE\_MANUAL | TC-026 | NovaLink microwave radios / admin | 10.64.18.22 | OK | Go-live reset |
| 600189 | 2025-01-06 11:40:07 | kreyes | CHANGE\_MANUAL | TC-027 | NovaLink element manager / emsadmin | 10.64.18.22 | OK | Go-live reset |
| 600192 | 2025-01-06 11:48:18 | kreyes | CHANGE\_MANUAL | TC-028 | NovaLink element manager / svc-ems | 10.64.18.22 | OK | Go-live reset |
| 600196 | 2025-01-06 12:00:53 | kreyes | CHANGE\_MANUAL | TC-029 | Harrier microwave radios (older) / craft | 10.64.18.22 | OK | Go-live reset |
| 600197 | 2025-01-06 12:08:25 | kreyes | CHANGE\_MANUAL | TC-030 | Optical nodes / root-adm | 10.64.18.22 | OK | Go-live reset |
| 600198 | 2025-01-06 12:16:34 | kreyes | CHANGE\_MANUAL | TC-031 | Optical nodes / oper | 10.64.18.22 | OK | Go-live reset |
| 600202 | 2025-01-06 12:24:56 | kreyes | CHANGE\_MANUAL | TC-032 | Optical element manager / dwdmadmin | 10.64.18.22 | OK | Go-live reset |
| 600203 | 2025-01-06 12:32:23 | kreyes | CHANGE\_MANUAL | TC-033 | Land mobile radio zone core / zoneadmin | 10.64.18.22 | OK | Go-live reset |
| 600206 | 2025-01-06 12:40:19 | kreyes | CHANGE\_MANUAL | TC-034 | Land mobile radio repeater sites / service | 10.64.18.22 | OK | Go-live reset |
| 600207 | 2025-01-06 12:48:13 | kreyes | CHANGE\_MANUAL | TC-035 | Dispatch console positions / dispadmin | 10.64.18.22 | OK | Go-live reset |
| 600210 | 2025-01-06 13:00:45 | kreyes | CHANGE\_MANUAL | TC-036 | Radio logging recorder / recadmin | 10.64.18.22 | OK | Go-live reset |
| 600211 | 2025-01-06 13:08:28 | kreyes | CHANGE\_MANUAL | TC-037 | Radio programming software / Template file password | 10.64.18.22 | OK | Go-live reset |
| 600214 | 2025-01-06 13:16:48 | kreyes | CHANGE\_MANUAL | TC-038 | Radio alarm concentrator / alarmadm | 10.64.18.22 | OK | Go-live reset |
| 600218 | 2025-01-06 13:24:28 | kreyes | CHANGE\_MANUAL | TC-039 | Telephone system (PBX) / sysadmin | 10.64.18.22 | OK | Go-live reset |
| 600222 | 2025-01-06 13:32:16 | kreyes | CHANGE\_MANUAL | TC-040 | Telephone system (PBX) / maint | 10.64.18.22 | OK | Go-live reset |
| 600224 | 2025-01-06 13:40:18 | kreyes | CHANGE\_MANUAL | TC-041 | Session border controllers / admin | 10.64.18.22 | OK | Go-live reset |
| 600225 | 2025-01-06 13:48:27 | kreyes | CHANGE\_MANUAL | TC-042 | Carrier phone trunk (Quinnipiac Carrier Services) / frpg8605550100 (SIP registration) | 10.64.18.22 | OK | Go-live reset |
| 600228 | 2025-01-06 14:00:26 | kreyes | CHANGE\_MANUAL | TC-043 | Voicemail / vmadmin | 10.64.18.22 | OK | Go-live reset |
| 600231 | 2025-01-06 14:08:12 | kreyes | CHANGE\_MANUAL | TC-044 | Audio conference bridge / bridge admin PIN | 10.64.18.22 | OK | Go-live reset |
| 600233 | 2025-01-06 14:16:44 | kreyes | CHANGE\_MANUAL | TC-045 | Call recording / cradmin | 10.64.18.22 | OK | Go-live reset |
| 600235 | 2025-01-06 14:24:12 | kreyes | CHANGE\_MANUAL | TC-046 | Toll-free carrier portal / frpg-tf | 10.64.18.22 | OK | Go-live reset |
| 600239 | 2025-01-06 14:32:42 | kreyes | CHANGE\_MANUAL | TC-047 | Contact center reporting / svc-ccrep | 10.64.18.22 | OK | Go-live reset |
| 600241 | 2025-01-06 14:40:40 | kreyes | CHANGE\_MANUAL | TC-048 | Fax servers / faxadmin | 10.64.18.22 | OK | Go-live reset |
| 600244 | 2025-01-06 14:48:26 | kreyes | CHANGE\_MANUAL | TC-049 | Emergency notification dialer / dialadm | 10.64.18.22 | OK | Go-live reset |
| 600247 | 2025-01-06 15:00:55 | kreyes | CHANGE\_MANUAL | TC-050 | Site alarm units / admin | 10.64.18.22 | OK | Go-live reset |
| 600249 | 2025-01-06 15:08:42 | kreyes | CHANGE\_MANUAL | TC-051 | DC power plant controllers / tech | 10.64.18.22 | OK | Go-live reset |
| 600252 | 2025-01-06 15:16:00 | kreyes | CHANGE\_MANUAL | TC-052 | Console servers / conadmin | 10.64.18.22 | OK | Go-live reset |
| 600256 | 2025-01-06 15:24:59 | kreyes | CHANGE\_MANUAL | TC-053 | Satellite clocks / admin | 10.64.18.22 | OK | Go-live reset |
| 600257 | 2025-01-06 15:32:47 | kreyes | CHANGE\_MANUAL | TC-054 | Channel banks, line protection circuits / config | 10.64.18.22 | OK | Go-live reset |
| 600261 | 2025-01-06 15:40:26 | kreyes | CHANGE\_MANUAL | TC-055 | Field laptops / ladmin (local) | 10.64.18.22 | OK | Go-live reset |
| 600263 | 2025-01-06 15:48:06 | kreyes | CHANGE\_MANUAL | TC-056 | Spectrum and path test sets / unlock code | 10.64.18.22 | OK | Go-live reset |
| 600267 | 2025-01-06 16:00:51 | kreyes | CHANGE\_MANUAL | TC-057 | Radio vendor support login / nlmw-support | 10.64.18.22 | OK | Go-live reset |
| 600271 | 2025-01-07 08:07:21 | e30716 | SESSION\_LAUNCH | TC-034 | Land mobile radio repeater sites / service | 10.64.22.15 | OK | INC2412065 |
| 600275 | 2025-01-07 10:04:34 | jherrera | REVEAL | TC-042 | Carrier phone trunk (Quinnipiac Carrier Services) / frpg8605550100 (SIP registration) | 10.64.18.35 | OK | INC2535605 |

… (1,863 more rows in the original file)

## vault\_inventory\_2026-04-10.xlsx

[Open the file](inputs/vault_inventory_2026-04-10.xlsx) · Excel workbook, 18 KB

**Sheet: Shared secrets**

| Vault ID | System | Account or secret | Kind | Units | Reachable from | What it can do | Vault group | Owner | Last changed (vault) | Check-in rule | Status | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TC-001 | WAN core routers | netadm (local) | Password | 4 | Telecom management network | Full control | TEL-WAN | K. Nelson | 2025-09-16 | None | Active |   |
| TC-002 | WAN aggregation routers | netadm (local) | Password | 8 | Telecom management network | Full control | TEL-WAN | K. Nelson | 2025-09-17 | None | Active |   |
| TC-003 | WAN access routers and voice gateways | netadm (local) | Password | 12 | Telecom management network | Full control | TEL-WAN | K. Nelson | 2025-09-18 | None | Active | 10 access routers, 2 voice gateways |
| TC-004 | WAN core routers | enable secret | Password | 4 | Telecom management network | Full control after login | TEL-WAN | K. Nelson | 2025-11-12 | None | Active |   |
| TC-005 | WAN aggregation routers | enable secret | Password | 8 | Telecom management network | Full control after login | TEL-WAN | K. Nelson | 2025-11-12 | None | Active |   |
| TC-006 | WAN access routers and voice gateways | enable secret | Password | 12 | Telecom management network | Full control after login | TEL-WAN | K. Nelson | 2025-11-13 | None | Active |   |
| TC-007 | TACACS+ servers | Device key, group CORE | Key | 4 | Telecom management network | Router to login server trust | TEL-WAN | K. Nelson | 2025-03-11 | None | Active | One key per device group |
| TC-008 | TACACS+ servers | Device key, group AGG | Key | 8 | Telecom management network | Router to login server trust | TEL-WAN | K. Nelson | 2025-03-12 | None | Active |   |
| TC-009 | TACACS+ servers | Device key, group ACCESS | Key | 11 | Telecom management network | Router to login server trust | TEL-WAN | K. Nelson | 2025-10-22 | None | Active | hay-acc-r1 is not on TACACS+ |
| TC-010 | TACACS+ servers | tacadmin (web console) | Password | 2 | Corporate network | Create and change any router login | TEL-SERVERS | K. Nelson | 2025-10-14 | None | Active |   |
| TC-011 | TACACS+ servers | root (operating system) | Password | 2 | Telecom management network | Full control | TEL-SERVERS | K. Nelson | 2025-08-19 | None | Active |   |
| TC-012 | All WAN routers | nmspoll (SNMPv3, login and privacy secrets) | SNMPv3 user | 24 | Telecom management network | Read all router data | TEL-WAN | K. Nelson | 2025-07-22 | None | Active |   |
| TC-013 | All WAN routers | Read-only community (SNMPv2c) | Community string | 24 | Telecom management network | Read all router data | TEL-WAN | K. Nelson | 2026-04-08 | None | Active | Used by capacity poller 10.20.8.43 |
| TC-014 | All WAN routers | Read-write community (SNMPv2c) | Community string | 0 | Telecom management network | Change router settings | TEL-WAN | K. Nelson | 2025-01-06 | None | Retired 2025-08-19 | Replaced by nmspoll |
| TC-015 | WAN routers | Routing protocol keys (OSPF, BGP) | Key | 24 | Telecom management network | Routing only, no login | TEL-WAN | K. Nelson | 2025-01-06 | None | Active | Changed on the 3-year key plan, next 2027 |
| TC-016 | WAN routers | Time service key (NTP) | Key | 24 | Telecom management network | Clock only, no login | TEL-WAN | K. Nelson | 2025-01-06 | None | Active | Changed on the 3-year key plan, next 2027 |
| TC-017 | Image and file server | svc-cfgbak (file transfer) | Service account | 1 | Corporate network | Read and write router images and saved files | TEL-SERVERS | K. Nelson | 2025-05-14 | None | Active | 10.20.8.41 |
| TC-018 | Network management system | nmsadmin | Password | 1 | Corporate network | Full control | TEL-SERVERS | K. Nelson | 2026-03-12 | None | Active |   |
| TC-019 | Network management system | nmsdb (database) | Service account | 1 | Corporate network | Read and write all NMS data | TEL-SERVERS | K. Nelson | 2025-06-17 | None | Active | 10.20.8.40 |
| TC-020 | Network management system | root (operating system) | Password | 1 | Telecom management network | Full control | TEL-SERVERS | K. Nelson | 2025-09-09 | None | Active |   |
| TC-021 | Log server | logadmin | Password | 1 | Corporate network | Read and delete logs | TEL-SERVERS | K. Nelson | 2025-10-08 | None | Active |   |
| TC-022 | Jump hosts | jumpadm (local) | Password | 2 | Corporate network | Full control of jump host | TEL-SERVERS | K. Nelson | 2025-12-09 | Change on check-in | Active |   |
| TC-023 | Capacity poller | svc-poller | Service account | 1 | Telecom management network | Runs polling jobs | TEL-SERVERS | K. Nelson | 2025-08-12 | None | Active |   |
| TC-024 | Cellular gateways | admin | Password | 12 | Internet | Full control; opens path into the telecom management network | TEL-SITE | V. Reid | 2025-08-12 | None | Active | Public addresses. Second way in to 12 sites |
| TC-025 | Wireless carrier portal (Tidewater Wireless) | frpg-telecom | Web login | 1 | Internet | Change, suspend or re-route gateway SIMs | TEL-SITE | V. Reid | 2025-12-02 | None | Active | Second factor: text to 860-555-0147 |
| TC-026 | NovaLink microwave radios | admin | Password | 22 | Telecom management network | Full control; can take a link down | TEL-SITE | V. Reid | 2025-06-10 | None | Active |   |
| TC-027 | NovaLink element manager | emsadmin | Password | 1 | Corporate network | Full control of 22 radios | TEL-SITE | V. Reid | 2026-02-11 | None | Active | 10.20.8.42 |
| TC-028 | NovaLink element manager | svc-ems | Service account | 1 | Telecom management network | Runs polling jobs | TEL-SITE | V. Reid | 2025-08-20 | None | Active |   |
| TC-029 | Harrier microwave radios (older) | craft | Password | 6 | Local port or telecom management network | Full control; can take a link down | TEL-SITE | V. Reid | 2025-01-06 | None | Active | 6 units at 5 mountain sites |
| TC-030 | Optical nodes | root-adm | Password | 8 | Telecom management network | Full control | TEL-WAN | K. Nelson | 2025-10-30 | Change on check-in | Active |   |
| TC-031 | Optical nodes | oper | Password | 8 | Telecom management network | Read; silence alarms | TEL-WAN | K. Nelson | 2025-09-23 | None | Active |   |
| TC-032 | Optical element manager | dwdmadmin | Password | 1 | Corporate network | Full control of 8 nodes | TEL-SERVERS | K. Nelson | 2025-09-24 | None | Active | 10.20.8.46 |
| TC-033 | Land mobile radio zone core | zoneadmin | Password | 1 | Telecom management network | Full control of voice radio system | TEL-LMR | J. Bryant | 2025-11-04 | Change on check-in | Active |   |
| TC-034 | Land mobile radio repeater sites | service | Password | 18 | Telecom management network | Full control of one site | TEL-LMR | J. Bryant | 2025-12-17 | Change on check-in | Active |   |
| TC-035 | Dispatch console positions | dispadmin | Password | 14 | Telecom management network | Full control of one position | TEL-LMR | J. Bryant | 2025-07-08 | None | Active |   |
| TC-036 | Radio logging recorder | recadmin | Password | 1 | Corporate network | Play and delete recordings | TEL-LMR | J. Bryant | 2025-06-24 | None | Active | Reveal needs owner approval |
| TC-037 | Radio programming software | Template file password | Password | 1 | Not networked | Open radio template files | TEL-LMR | J. Bryant | 2025-01-06 | None | Active |   |
| TC-038 | Radio alarm concentrator | alarmadm | Password | 1 | Telecom management network | Full control | TEL-LMR | J. Bryant | 2025-07-09 | None | Active |   |
| TC-039 | Telephone system (PBX) | sysadmin | Password | 2 | Corporate network | Full control | TEL-VOICE | J. Herrera | 2025-10-15 | None | Active |   |
| TC-040 | Telephone system (PBX) | maint | Password | 2 | Corporate network | Restart, run diagnostics | TEL-VOICE | J. Herrera | 2025-10-15 | None | Active |   |
| TC-041 | Session border controllers | admin | Password | 2 | Corporate network | Full control | TEL-VOICE | J. Herrera | 2026-03-05 | Change on check-in | Active |   |
| TC-042 | Carrier phone trunk (Quinnipiac Carrier Services) | frpg8605550100 (SIP registration) | Trunk login | 1 | Internet | Place and receive calls on the company trunk | TEL-VOICE | J. Herrera | 2025-02-18 | None | Active | 600 call paths. Used by hfd-vgw-r1 and r2 |
| TC-043 | Voicemail | vmadmin | Password | 1 | Corporate network | Full control | TEL-VOICE | J. Herrera | 2025-11-20 | None | Active |   |
| TC-044 | Audio conference bridge | bridge admin PIN | PIN | 1 | Public telephone network | Open any conference; dial out from bridge | TEL-VOICE | J. Herrera | 2025-10-01 | None | Active |   |
| TC-045 | Call recording | cradmin | Password | 1 | Corporate network | Play and delete recordings | TEL-VOICE | J. Herrera | 2025-07-16 | None | Active |   |
| TC-046 | Toll-free carrier portal | frpg-tf | Web login | 1 | Internet | Re-route toll-free numbers | TEL-VOICE | J. Herrera | 2026-01-14 | None | Active | Second factor: app on J. Herrera phone |
| TC-047 | Contact center reporting | svc-ccrep | Service account | 1 | Corporate network | Read call statistics | TEL-VOICE | J. Herrera | 2025-07-16 | None | Active |   |
| TC-048 | Fax servers | faxadmin | Password | 2 | Corporate network | Full control | TEL-VOICE | J. Herrera | 2025-09-03 | None | Active |   |
| TC-049 | Emergency notification dialer | dialadm | Password | 1 | Corporate network | Start a mass call-out | TEL-VOICE | J. Herrera | 2025-11-05 | None | Active |   |
| TC-050 | Site alarm units | admin | Password | 30 | Corporate network | Operate outputs: generator start, gate, tower light | TEL-SITE | V. Reid | 2025-04-15 | None | Active |   |
| TC-051 | DC power plant controllers | tech | Password | 22 | Local port or telecom management network | Read values; silence alarms. Settings need a key switch on the unit | TEL-SITE | V. Reid | 2025-04-17 | None | Active |   |
| TC-052 | Console servers | conadmin | Password | 6 | Telecom management network | Full control | TEL-SITE | V. Reid | 2026-04-08 | None | Active |   |
| TC-053 | Satellite clocks | admin | Password | 4 | Telecom management network | Full control | TEL-SITE | V. Reid | 2025-05-20 | None | Active |   |
| TC-054 | Channel banks, line protection circuits | config | Password | 16 | Local port | Full control | TEL-SITE | Protection Engineering | 2025-03-04 | None | Active |   |
| TC-055 | Field laptops | ladmin (local) | Password | 19 | Not networked | Full control of laptop | TEL-SITE | V. Reid | 2025-10-21 | None | Active |   |
| TC-056 | Spectrum and path test sets | unlock code | PIN | 5 | Not networked | Unlock test set | TEL-SITE | V. Reid | 2025-01-06 | None | Active |   |
| TC-057 | Radio vendor support login | nlmw-support | Vendor login | 1 | Corporate network | Vendor view of element manager; off unless requested | TEL-SITE | V. Reid | 2025-12-03 | None | Active |   |

**Sheet: Devices**

| Device | Type | Site | Address | Vault IDs |
|---|---|---|---|---|
| hfd-core-r1 | WAN router | Hartford HQ | 10.20.0.1 | TC-001, 004, 007, 012, 013 |
| hfd-core-r2 | WAN router | Hartford HQ | 10.20.0.2 | TC-001, 004, 007, 012, 013 |
| mid-core-r1 | WAN router | Middletown Operations Center | 10.20.0.3 | TC-001, 004, 007, 012, 013 |
| wby-core-r1 | WAN router | Waterbury | 10.20.0.4 | TC-001, 004, 007, 012, 013 |
| nbr-agg-r1 | WAN router | New Britain | 10.20.0.11 | TC-002, 005, 008, 012, 013 |
| brs-agg-r1 | WAN router | Bristol | 10.20.0.12 | TC-002, 005, 008, 012, 013 |
| mnc-agg-r1 | WAN router | Manchester | 10.20.0.13 | TC-002, 005, 008, 012, 013 |
| enf-agg-r1 | WAN router | Enfield | 10.20.0.14 | TC-002, 005, 008, 012, 013 |
| mer-agg-r1 | WAN router | Meriden | 10.20.0.15 | TC-002, 005, 008, 012, 013 |
| wlm-agg-r1 | WAN router | Willimantic | 10.20.0.16 | TC-002, 005, 008, 012, 013 |
| tor-agg-r1 | WAN router | Torrington | 10.20.0.17 | TC-002, 005, 008, 012, 013 |
| wfd-agg-r1 | WAN router | Wethersfield | 10.20.0.18 | TC-002, 005, 008, 012, 013 |
| tal-acc-r1 | WAN router | Talcott Mountain | 10.20.0.31 | TC-003, 006, 009, 012, 013 |
| hay-acc-r1 | WAN router | Haystack Mountain | 10.20.0.32 | TC-003, 006, 012, 013 |
| can-acc-r1 | WAN router | Canaan Mountain | 10.20.0.33 | TC-003, 006, 009, 012, 013 |
| soa-acc-r1 | WAN router | Soapstone Mountain | 10.20.0.34 | TC-003, 006, 009, 012, 013 |
| wpk-acc-r1 | WAN router | West Peak | 10.20.0.35 | TC-003, 006, 009, 012, 013 |
| glb-acc-r1 | WAN router | Glastonbury | 10.20.0.36 | TC-003, 006, 009, 012, 013 |
| sim-acc-r1 | WAN router | Simsbury | 10.20.0.37 | TC-003, 006, 009, 012, 013 |
| col-acc-r1 | WAN router | Colchester | 10.20.0.38 | TC-003, 006, 009, 012, 013 |
| put-acc-r1 | WAN router | Putnam | 10.20.0.39 | TC-003, 006, 009, 012, 013 |
| lit-acc-r1 | WAN router | Litchfield | 10.20.0.40 | TC-003, 006, 009, 012, 013 |
| hfd-vgw-r1 | WAN router | Hartford HQ | 10.20.0.51 | TC-003, 006, 009, 012, 013 |
| hfd-vgw-r2 | WAN router | Hartford HQ | 10.20.0.52 | TC-003, 006, 009, 012, 013 |
| hfd-cgw-1 | Cellular gateway | Hartford HQ | 10.20.41.82 (LAN side); 203.0.113.17 (public) | TC-024 |
| mid-cgw-1 | Cellular gateway | Middletown Operations Center | 10.20.41.86 (LAN side); 203.0.113.18 (public) | TC-024 |
| wby-cgw-1 | Cellular gateway | Waterbury | 10.20.41.90 (LAN side); 203.0.113.19 (public) | TC-024 |
| nbr-cgw-1 | Cellular gateway | New Britain | 10.20.41.18 (LAN side); 203.0.113.20 (public) | TC-024 |
| brs-cgw-1 | Cellular gateway | Bristol | 10.20.41.22 (LAN side); 203.0.113.21 (public) | TC-024 |
| mnc-cgw-1 | Cellular gateway | Manchester | 10.20.41.26 (LAN side); 203.0.113.22 (public) | TC-024 |
| enf-cgw-1 | Cellular gateway | Enfield | 10.20.41.30 (LAN side); 203.0.113.23 (public) | TC-024 |
| mer-cgw-1 | Cellular gateway | Meriden | 10.20.41.34 (LAN side); 203.0.113.24 (public) | TC-024 |
| wlm-cgw-1 | Cellular gateway | Willimantic | 10.20.41.38 (LAN side); 203.0.113.25 (public) | TC-024 |
| tor-cgw-1 | Cellular gateway | Torrington | 10.20.41.42 (LAN side); 203.0.113.26 (public) | TC-024 |
| wfd-cgw-1 | Cellular gateway | Wethersfield | 10.20.41.46 (LAN side); 203.0.113.27 (public) | TC-024 |
| put-cgw-1 | Cellular gateway | Putnam | 10.20.41.126 (LAN side); 203.0.113.28 (public) | TC-024 |
| hfd-nl-tal | NovaLink radio | Hartford HQ | 10.20.50.11 | TC-026 |
| tal-nl-hfd | NovaLink radio | Talcott Mountain | 10.20.50.12 | TC-026 |
| tal-nl-sim | NovaLink radio | Talcott Mountain | 10.20.50.13 | TC-026 |
| sim-nl-tal | NovaLink radio | Simsbury | 10.20.50.14 | TC-026 |
| tal-nl-tor | NovaLink radio | Talcott Mountain | 10.20.50.15 | TC-026 |
| tor-nl-tal | NovaLink radio | Torrington | 10.20.50.16 | TC-026 |
| tor-nl-lit | NovaLink radio | Torrington | 10.20.50.17 | TC-026 |
| lit-nl-tor | NovaLink radio | Litchfield | 10.20.50.18 | TC-026 |
| mer-nl-crm | NovaLink radio | Meriden | 10.20.50.19 | TC-026 |
| crm-nl-mer | NovaLink radio | Cromwell | 10.20.50.20 | TC-026 |
| wpk-nl-sth | NovaLink radio | West Peak | 10.20.50.21 | TC-026 |
| sth-nl-wpk | NovaLink radio | Southington | 10.20.50.22 | TC-026 |
| mnc-nl-ver | NovaLink radio | Manchester | 10.20.50.23 | TC-026 |
| ver-nl-mnc | NovaLink radio | Vernon | 10.20.50.24 | TC-026 |
| wlm-nl-cov | NovaLink radio | Willimantic | 10.20.50.25 | TC-026 |
| cov-nl-wlm | NovaLink radio | Coventry | 10.20.50.26 | TC-026 |
| col-nl-heb | NovaLink radio | Colchester | 10.20.50.27 | TC-026 |
| heb-nl-col | NovaLink radio | Hebron | 10.20.50.28 | TC-026 |
| enf-nl-wlk | NovaLink radio | Enfield | 10.20.50.29 | TC-026 |
| wlk-nl-enf | NovaLink radio | Windsor Locks | 10.20.50.30 | TC-026 |
| tor-nl-win | NovaLink radio | Torrington | 10.20.50.31 | TC-026 |
| win-nl-tor | NovaLink radio | Winsted | 10.20.50.32 | TC-026 |
| can-ha-hay | Harrier radio | Canaan Mountain | 10.20.74.15 | TC-029 |

… (93 more rows in the original file)

**Sheet: Vault groups**

| Group | Members on 31 March 2026 | Members on 10 April 2026 |
|---|---|---|
| TEL-WAN | knelson, kreyes, bfernandez | knelson, kreyes |
| TEL-SITE | vreid, kreyes, bfernandez | vreid, kreyes |
| TEL-VOICE | jherrera, kreyes, bfernandez | jherrera, kreyes |
| TEL-LMR | jbryant, kreyes, bfernandez | jbryant, kreyes |
| TEL-SERVERS | knelson, kreyes, bfernandez | knelson, kreyes |

**Sheet: Log actions**

| Action in the log | What it means |
|---|---|
| SESSION\_LAUNCH | Vault opened a session and filled in the password itself. The user was not shown it. |
| REVEAL | Password or key was shown on the user's screen. |
| REVEAL\_PREVIOUS | An earlier stored version was shown. The vault keeps the last five versions. |
| CHECK\_IN | User handed a revealed secret back. If the check-in rule is "Change on check-in", the vault changes it straight away. |
| CHANGE\_AUTO | Vault made a new value and sent it to the hosts. |
| CHANGE\_MANUAL | User typed in a new value. |
| RETIRE | Record closed. The vault does not touch the hosts. |
