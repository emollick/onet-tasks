# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG-2025-118\_change\_record.pdf

[Open the file](inputs/CHG-2025-118_change_record.pdf) · PDF, 3 KB

```
CHG-2025-118   Printed 06/17/2026 13:05
Page 1
Change record CHG-2025-118
Prairie Gauge Systems, LLC - Service Desk
Title
Temporary password sign-in for xfer_ops on PGS-SFTP01
Type
Standard exception (SEC-STD-04, File transfer)
Requested by
Keisha Fowler, Integrations Developer, 11/17/2025 10:22
Approved by
Roger Lee, IT Operations Manager, 11/17/2025 15:40
Implemented by
Frank Choi, Systems Administrator, 11/18/2025 08:15
Status
Closed 11/20/2025, "Implemented"
Reason
Two years of carrier files are moving from the old FTP host to PGS-SFTP01. The copy tool from the migration vendor can
only sign in with a user name and password. It will use the xfer_ops account because that account can already write to
every carrier folder.
What changes
sshd_config on PGS-SFTP01: add PasswordAuthentication yes for user xfer_ops only. All other accounts stay key-only.
Firewall policy 7 (WAN-to-SFTP) already allows port 22 from any address because carriers connect from changing
addresses. No firewall change.
Standard that applies
SEC-STD-04 section 3.2: sign-in to file transfer servers is by SSH key only. Section 3.5: an exception needs an approver,
an end date and a removal step. Section 3.6: a password used under an exception is random and at least 20 characters.
Exception end date
12/31/2025
Steps
#
Step
Owner
Done
1
Set password on xfer_ops, store in vault
K. Fowler
11/18/2025
2
Add Match rule, reload sshd
F. Choi
11/18/2025
3
Vendor test sign-in from 192.0.2.61
K. Fowler
11/19/2025
4
Remove Match rule and password after the migration, no later than
12/31/2025
not assigned
Notes
11/17/2025 15:40 R. Lee: Approved through year end.
11/20/2025 09:05 R. Lee: Vendor is connected and copying. Closing as implemented.
```

## INC-2026-014\_incident\_record.pdf

[Open the file](inputs/INC-2026-014_incident_record.pdf) · PDF, 10 KB

```
--- page 1 of 3 ---
INC-2026-014   Printed 06/24/2026 13:31
Page 1
Incident record INC-2026-014
Prairie Gauge Systems, LLC - Service Desk - Restricted to incident team
Title
xfer_ops signed in from outside address, PGS-SFTP01
Opened
06/17/2026 08:34 by Samantha Pruitt, Customer Support Lead
Lead
Frank Choi, Systems Administrator
Confirmed
06/17/2026 10:50 by Raul Wells, Director of Technology
Severity
SEV-3 at intake. Final severity to be set in the report
Status
Investigation closed 06/24/2026. Report pending
System
PGS-SFTP01, carrier file pickup server. Nine carriers collect run ticket, roster and settlement files from it
Work log (all times Central)
Time
By
Entry
06/17/2026
08:34
Samantha
Pruitt
Opened. Nowata Tank Truck asked whether their 06/16 ticket file had posted. It had.
On the transfer activity page I also see xfer_ops reading Nowata's ticket files at about
01:49 this morning from an address I don't know. That account only ever puts files out
there. I have never seen it pick any up.
06/17/2026
08:52
Frank Choi
Picked up. Set to SEV-3 for now, suspected only.
06/17/2026
09:05
Frank Choi
xfer_ops is the account for our nightly job. The job runs on PGS-INT02 (10.20.5.14),
signs in with a key at 01:10 and writes the day's files. It never reads. The 01:48 sign-in
was from 192.0.2.156 with a password. There are earlier ones, including one from
198.51.100.23. Nobody here uses either address.
06/17/2026
09:26
Frank Choi
xfer_ops locked and expired. No session was open at the time.
06/17/2026
09:41
Frank Choi
Firewall policy 3 (INC-014-block) added, denies 198.51.100.23, 198.51.100.77 and
192.0.2.156 to everything.
06/17/2026
10:15
Frank Choi
Saved the config, then took out the password rule for xfer_ops and reloaded sshd.
The rule was from CHG-2025-118. The server is key-only for every account again.
06/17/2026
10:50
Raul Wells
Frank walked me through the log. Outside party signed in as xfer_ops and read
carrier files. This is a confirmed incident as of now. Janice and Susan told by phone.
06/17/2026
11:55
Frank Choi
New key pair made for the nightly job, old key removed, account unlocked with no
password set. Test write and delete from PGS-INT02 worked. No nightly run was
missed, so no carrier went without files.
06/17/2026
13:20
Frank Choi
Evidence exported to the restricted INC-2026-014 share. See evidence list.
06/17/2026
14:10
Frank Choi
Looked back in Graylog, which keeps 12 months. Since the rule went in on
11/18/2025, the only password sign-ins on this server before this month were 14 by
xfer_ops from the migration vendor (192.0.2.61), 11/19/2025 to 12/12/2025. After that
there are no password sign-ins and no failed passwords for xfer_ops until the
guessing starts on 06/11/2026. From there on it is all in EV-01.

--- page 2 of 3 ---
INC-2026-014   Printed 06/24/2026 13:31
Page 2
Time
By
Entry
06/17/2026
15:30
Frank Choi
Host check on PGS-SFTP01. xfer_ops has no shell and is held to /data, forwarding is
off. AIDE shows no file changes outside /data except mine today. No new accounts,
keys, cron entries or processes. No connection attempts from the DMZ server to the
inside network in the firewall log since 06/01. PGS-INT02 checked too: no outside
connections, job key file not read by anything but the job. Web portal logs have
nothing from the three addresses.
06/18/2026
09:20
Frank Choi
Talked to Keisha and Roger about CHG-2025-118. Migration finished 12/12/2025.
Keisha took it that IT would pull the rule as part of the change. Roger said the change
was closed on 11/20/2025, so it dropped off the open list and nobody was reminded
on 12/31.
06/18/2026
10:05
Frank Choi
The xfer_ops password was 12 characters: company name, year and a symbol. Not
used on any other account (checked the vault and AD). Vault log shows only Keisha
and me opening the entry, last time 12/02/2025. No sign of it in mail or tickets.
06/18/2026
11:30
Samantha
Pruitt
The carrier connection guide on our public support page shows xfer_ops as the
sample user name in the screenshot on page 4. It has been up since March. Taken
down 11:15, new version with a made-up name posted 11:30.
06/18/2026
13:45
Frank Choi
Address lookups: 198.51.100.23 and .77 belong to the same virtual server host in
Amsterdam. 192.0.2.156 is a different virtual server host in Dallas. Abuse reports sent
to both. Only auto-replies so far. Nothing that says who it is.
06/18/2026
15:00
Janice
Vandenberg
Preliminary notice emailed to all nine carriers, inside the 72 hours in the contracts.
06/19/2026
08:45
Samantha
Pruitt
Frank asked about Redbud Crude signing in from a new address (198.51.100.163)
since 06/12. Cheryl Wright at Redbud confirmed they moved offices that day. Same
key as before. Theirs, not related.
06/22/2026
10:00
Frank Choi
EV-03 added. It lists all the pickup files that were there, for all nine carriers, not only
the ones read. I have not totaled the files or the drivers. Match it to the reads in
EV-01. Also compared a hash of every file on the server against the source copy on
PGS-INT02. All match.
06/23/2026
14:00
Raul Wells
Closing meeting: me, Frank, Roger, Keisha, Samantha, Janice. Actions below.
06/24/2026
09:10
Frank Choi
No more attempts from the three addresses since the morning of 06/17. No carrier
has reported misuse. I have not seen the data posted anywhere, but I only have a
basic search for that. Investigation closed. Final report is still to do.
Actions from closing meeting, 06/23/2026
#
Action
Owner
Status
1
Remove password sign-in from PGS-SFTP01
F. Choi
Done 06/17/2026
2
Replace xfer_ops key and limit it to sign-ins from PGS-INT02
F. Choi
Done 06/23/2026
3
Replace connection guide on support page
S. Pruitt
Done 06/18/2026
4
Graylog alert for any password sign-in on the server, and for xfer_ops
from any address but PGS-INT02
F. Choi
Due 06/30/2026
5
Add a fail2ban rule with a 24-hour window for slow guessing
F. Choi
Due 06/30/2026
6
Letters to carriers
J. Vandenberg
Due 07/01/2026
7
Change form: an exception cannot close until its removal step is signed
off
R. Lee
Due 07/10/2026

--- page 3 of 3 ---
INC-2026-014   Printed 06/24/2026 13:31
Page 3
#
Action
Owner
Status
8
Check every exception since 01/01/2025 for others past their end date
R. Lee
Due 07/17/2026
9
Change xfer_ops so it can write pickup files but not read them back
K. Fowler
Due 07/31/2026
10
Ask carriers whether rosters need the full license number, and drop it
where they do not
S. Pruitt
Due 08/14/2026
Evidence list
No.
File, contents and SHA-256
EV-01
pgs-sftp01_auth_2026-06-10_2026-06-17_UTC.log
Sign-in and SFTP log from PGS-SFTP01, 06/10 00:00 to 06/17 17:00, server time (UTC)
89931efc2b0aa476af7940224b76afa9fdb631707c39ea540f9570655d5094c0
EV-02
fgt_traffic_3-sources_2026-06-10_2026-06-17_CDT.csv
PGS-FW01 traffic log, all destinations, filtered to the three outside addresses. Firewall time is Central. Time is
when the connection closed. rcvdbyte is bytes sent back to the outside address
41157252cfc3ce5ca7567e2579e1cdc35464108054e0f50e257b2487f9c5cea4
EV-03
sftp_outbound_inventory_and_roster_extract.xlsx
Every pickup file that was on the server at any time from 06/14 to 06/17, rebuilt from nightly backups, with roster
rows. Added 06/22
5cec36cb881d879fd85db11cdf3f62ac2d8eab8dd3e34b265b0f6a4da3238749
EV-04
pgs-sftp01_config_before_change_2026-06-17.txt
Server settings before any change
5aba6b4a976c545389596762226a5db52ff1bf3851e425fc9b811928407120a8
EV-05
CHG-2025-118_change_record.pdf
Change record
8999d789082b3f561ae344600391f8559208288b279c43b09cecd9355b387891
Evidence exported by F. Choi. Originals are read-only on the INC-2026-014 share. Access: F. Choi, N. Spencer, R. Wells.
```

## RE\_INC-2026-014\_numbers\_for\_carrier\_letters.eml

[Open the file](inputs/RE_INC-2026-014_numbers_for_carrier_letters.eml) · email, 2 KB

```
From: Janice Vandenberg <jvandenberg@prairiegaugesystems.com>
To: Ngozi Spencer <nspencer@prairiegaugesystems.com>
Cc: Raul Wells <rwells@prairiegaugesystems.com>
Date: Wed, 24 Jun 2026 15:12:08 -0500
Subject: RE: INC-2026-014 numbers for carrier letters

Ngozi,

Raul says you are writing the final report. I will take the numbers for the
carrier letters straight from it, so please have these in there:

1. Which carriers had files taken and which did not. All nine got my
   preliminary notice on 6/18, so I owe each of them an answer either way.

2. For each carrier with files taken: how many different files, what kind,
   and the dates they were taken.

3. Drivers whose license number was in the files taken. I need different
   people, not rows, since the same driver is in the roster every week.
   By carrier and by state that issued the license. If someone drives for two
   carriers, count them under both, then give me one overall total with each
   person counted once, also by state.

4. Drivers who were in those files with no license number in any of them, by
   carrier. Name and phone only, but the carriers will ask.

5. Whether the files were encrypted.

6. Whether anything was changed or deleted.

Outside counsel is handling the question of state notice laws from those
counts. The report does not need to take a position on that. Please leave out
driver names and license numbers, masked or not.

Thanks,
Janice

Janice Vandenberg
Contracts and Compliance Manager
Prairie Gauge Systems, LLC | Tulsa, OK

> From: Raul Wells
> Sent: Wednesday, June 24, 2026 1:40 PM
> To: Janice Vandenberg
> Cc: Ngozi Spencer
>
> Frank closed out the investigation this morning. Ngozi is back and will
> write it up. Tell her what you need in it for the letters.
```

## SEC-F-07\_incident\_investigation\_report\_template.docx

[Open the file](inputs/SEC-F-07_incident_investigation_report_template.docx) · Word document, 39 KB

| **Incident no.**                |               |
|---------------------------------|---------------|
| **Title**                       |               |
| **Severity (see scale at end)** |               |
| **Report date**                 |               |
| **Prepared by**                 |               |
| **Distribution**                |               |
| **Status**                      | Draft / Final |

#### 1. Summary

One page or less. A reader who stops here should know what happened, when, what was taken or affected, how it happened and where things stand.

#### 2. What happened

Plain account of the incident in order, followed by the timeline table. State times in Central time, 24-hour clock.

| **Date and time (Central)** | **Event** | **Source** |
|-----------------------------|-----------|------------|
|                             |           |            |
|                             |           |            |

#### 3. Impact

##### 3.1 Systems and accounts

Include what was checked and found not affected.

##### 3.2 Customers and data

Customers affected, files, kinds of data, people. Give counts and say how they were made.

##### 3.3 Service and data integrity

#### 4. Cause

How access was gained, the root cause, and what allowed it to happen or go unnoticed. Refer to roles, not names. Say what is shown by evidence and what is judgment.

#### 5. Response

Detection, containment, recovery and notices given.

#### 6. Corrective actions

| **No.** | **Action** | **Owner** | **Due or done** |
|---------|------------|-----------|-----------------|
|         |            |           |                 |
|         |            |           |                 |

Actions agreed at the closing meeting. Anything the author adds is marked "proposed".

#### 7. Limits and open questions

What the evidence cannot show.

#### Appendix A. Files accessed

One line per file. Include size and when it was taken.

#### Appendix B. Indicators

Outside addresses, accounts, dates seen.

#### Appendix C. Evidence

| **No.** | **Item** | **SHA-256** |
|---------|----------|-------------|
|         |          |             |

#### Severity scale

| **Level** | **Meaning**                                                                                                                             |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------|
| SEV-1     | Personal information of 500 or more people exposed, or customer data altered or destroyed, or the hosted service down more than 4 hours |
| SEV-2     | Confirmed unauthorized access to customer data or a production system, below the SEV-1 marks                                            |
| SEV-3     | Suspected or attempted access, not confirmed                                                                                            |
| SEV-4     | Policy or housekeeping matter, no access                                                                                                |

Delete guidance text and this scale before issuing.

## fgt\_traffic\_3-sources\_2026-06-10\_2026-06-17\_CDT.csv

[Open the file](inputs/fgt_traffic_3-sources_2026-06-10_2026-06-17_CDT.csv) · CSV table, 106 KB

| date | time | tz | devname | srcip | srcport | srcintf | dstip | dstport | policyid | policyname | action | service | duration | sentbyte | rcvdbyte |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-11 | 08:58:02 | -0500 | PGS-FW01 | 198.51.100.23 | 40936 | wan1 | 203.0.113.17 | 22 | 0 | implicit-deny | deny | SSH | 0 | 0 | 0 |
| 2026-06-11 | 08:58:04 | -0500 | PGS-FW01 | 198.51.100.23 | 43596 | wan1 | 203.0.113.17 | 3389 | 0 | implicit-deny | deny | RDP | 0 | 0 | 0 |
| 2026-06-11 | 08:58:05 | -0500 | PGS-FW01 | 198.51.100.23 | 50352 | wan1 | 203.0.113.17 | 5985 | 0 | implicit-deny | deny | tcp/5985 | 0 | 0 | 0 |
| 2026-06-11 | 08:58:06 | -0500 | PGS-FW01 | 198.51.100.23 | 33425 | wan1 | 203.0.113.17 | 8443 | 0 | implicit-deny | deny | tcp/8443 | 0 | 0 | 0 |
| 2026-06-11 | 08:58:08 | -0500 | PGS-FW01 | 198.51.100.23 | 33552 | wan1 | 203.0.113.18 | 3389 | 0 | implicit-deny | deny | RDP | 0 | 0 | 0 |
| 2026-06-11 | 08:58:09 | -0500 | PGS-FW01 | 198.51.100.23 | 43275 | wan1 | 203.0.113.18 | 5985 | 0 | implicit-deny | deny | tcp/5985 | 0 | 0 | 0 |
| 2026-06-11 | 08:58:10 | -0500 | PGS-FW01 | 198.51.100.23 | 43467 | wan1 | 203.0.113.18 | 8443 | 0 | implicit-deny | deny | tcp/8443 | 0 | 0 | 0 |
| 2026-06-11 | 08:58:12 | -0500 | PGS-FW01 | 198.51.100.23 | 48439 | wan1 | 203.0.113.19 | 22 | 0 | implicit-deny | deny | SSH | 0 | 0 | 0 |
| 2026-06-11 | 08:58:12 | -0500 | PGS-FW01 | 198.51.100.23 | 47891 | wan1 | 203.0.113.19 | 3389 | 0 | implicit-deny | deny | RDP | 0 | 0 | 0 |
| 2026-06-11 | 08:58:14 | -0500 | PGS-FW01 | 198.51.100.23 | 57280 | wan1 | 203.0.113.19 | 5985 | 0 | implicit-deny | deny | tcp/5985 | 0 | 0 | 0 |
| 2026-06-11 | 08:58:15 | -0500 | PGS-FW01 | 198.51.100.23 | 56077 | wan1 | 203.0.113.19 | 8443 | 0 | implicit-deny | deny | tcp/8443 | 0 | 0 | 0 |
| 2026-06-11 | 08:58:17 | -0500 | PGS-FW01 | 198.51.100.23 | 45476 | wan1 | 203.0.113.20 | 22 | 0 | implicit-deny | deny | SSH | 0 | 0 | 0 |
| 2026-06-11 | 08:58:18 | -0500 | PGS-FW01 | 198.51.100.23 | 34398 | wan1 | 203.0.113.20 | 3389 | 0 | implicit-deny | deny | RDP | 0 | 0 | 0 |
| 2026-06-11 | 08:58:19 | -0500 | PGS-FW01 | 198.51.100.23 | 37651 | wan1 | 203.0.113.20 | 5985 | 0 | implicit-deny | deny | tcp/5985 | 0 | 0 | 0 |
| 2026-06-11 | 08:58:19 | -0500 | PGS-FW01 | 198.51.100.23 | 41055 | wan1 | 203.0.113.20 | 8443 | 0 | implicit-deny | deny | tcp/8443 | 0 | 0 | 0 |
| 2026-06-11 | 08:58:21 | -0500 | PGS-FW01 | 198.51.100.23 | 54743 | wan1 | 203.0.113.21 | 22 | 0 | implicit-deny | deny | SSH | 0 | 0 | 0 |
| 2026-06-11 | 08:58:23 | -0500 | PGS-FW01 | 198.51.100.23 | 34850 | wan1 | 203.0.113.21 | 3389 | 0 | implicit-deny | deny | RDP | 0 | 0 | 0 |
| 2026-06-11 | 08:58:23 | -0500 | PGS-FW01 | 198.51.100.23 | 55487 | wan1 | 203.0.113.21 | 5985 | 0 | implicit-deny | deny | tcp/5985 | 0 | 0 | 0 |
| 2026-06-11 | 08:58:24 | -0500 | PGS-FW01 | 198.51.100.23 | 44789 | wan1 | 203.0.113.21 | 8443 | 0 | implicit-deny | deny | tcp/8443 | 0 | 0 | 0 |
| 2026-06-11 | 09:12:10 | -0500 | PGS-FW01 | 198.51.100.23 | 41723 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 1 | 2285 | 2339 |
| 2026-06-11 | 09:23:00 | -0500 | PGS-FW01 | 198.51.100.23 | 60562 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 1 | 1921 | 2599 |
| 2026-06-11 | 09:32:50 | -0500 | PGS-FW01 | 198.51.100.23 | 36652 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 1 | 2008 | 2389 |
| 2026-06-11 | 09:43:19 | -0500 | PGS-FW01 | 198.51.100.23 | 40623 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 1 | 2123 | 2506 |
| 2026-06-11 | 09:50:49 | -0500 | PGS-FW01 | 198.51.100.23 | 41288 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 1 | 2185 | 2670 |
| 2026-06-11 | 09:59:51 | -0500 | PGS-FW01 | 198.51.100.23 | 54070 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 1 | 2254 | 2460 |
| 2026-06-11 | 10:03:40 | -0500 | PGS-FW01 | 198.51.100.77 | 50632 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 1 | 2040 | 2581 |
| 2026-06-11 | 10:08:21 | -0500 | PGS-FW01 | 198.51.100.23 | 52167 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 3 | 2728 | 2781 |
| 2026-06-11 | 10:11:15 | -0500 | PGS-FW01 | 198.51.100.77 | 49652 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 1 | 2175 | 2574 |
| 2026-06-11 | 10:18:40 | -0500 | PGS-FW01 | 198.51.100.23 | 39995 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 3 | 2502 | 3060 |
| 2026-06-11 | 10:19:36 | -0500 | PGS-FW01 | 198.51.100.77 | 56458 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 1 | 1995 | 2407 |
| 2026-06-11 | 10:25:31 | -0500 | PGS-FW01 | 198.51.100.23 | 56360 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2881 | 2858 |
| 2026-06-11 | 10:27:56 | -0500 | PGS-FW01 | 198.51.100.77 | 45987 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2560 | 3006 |
| 2026-06-11 | 10:35:52 | -0500 | PGS-FW01 | 198.51.100.77 | 39508 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2837 | 2815 |
| 2026-06-11 | 10:36:45 | -0500 | PGS-FW01 | 198.51.100.23 | 38765 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2829 | 2821 |
| 2026-06-11 | 10:44:21 | -0500 | PGS-FW01 | 198.51.100.23 | 44901 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2896 | 3060 |
| 2026-06-11 | 10:46:25 | -0500 | PGS-FW01 | 198.51.100.77 | 37608 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 3 | 2782 | 3100 |
| 2026-06-11 | 10:53:22 | -0500 | PGS-FW01 | 198.51.100.23 | 57525 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 3 | 2771 | 3061 |
| 2026-06-11 | 10:54:14 | -0500 | PGS-FW01 | 198.51.100.77 | 43093 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2808 | 3097 |
| 2026-06-11 | 11:01:16 | -0500 | PGS-FW01 | 198.51.100.77 | 35230 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2782 | 3033 |
| 2026-06-11 | 11:01:17 | -0500 | PGS-FW01 | 198.51.100.23 | 36856 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 3 | 2815 | 2791 |
| 2026-06-11 | 11:10:31 | -0500 | PGS-FW01 | 198.51.100.23 | 47651 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 3 | 2865 | 3013 |
| 2026-06-11 | 11:11:58 | -0500 | PGS-FW01 | 198.51.100.77 | 52094 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2865 | 3005 |
| 2026-06-11 | 11:20:17 | -0500 | PGS-FW01 | 198.51.100.23 | 44497 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2813 | 2972 |
| 2026-06-11 | 11:22:36 | -0500 | PGS-FW01 | 198.51.100.77 | 37846 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2568 | 2898 |
| 2026-06-11 | 11:30:23 | -0500 | PGS-FW01 | 198.51.100.77 | 32846 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2756 | 3020 |
| 2026-06-11 | 11:31:55 | -0500 | PGS-FW01 | 198.51.100.23 | 43882 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 3 | 2797 | 2816 |
| 2026-06-11 | 11:40:09 | -0500 | PGS-FW01 | 198.51.100.77 | 47596 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2674 | 2906 |
| 2026-06-11 | 11:40:19 | -0500 | PGS-FW01 | 198.51.100.23 | 40791 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2886 | 2994 |
| 2026-06-11 | 11:47:01 | -0500 | PGS-FW01 | 198.51.100.77 | 41313 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 3 | 2678 | 2765 |
| 2026-06-11 | 11:48:33 | -0500 | PGS-FW01 | 198.51.100.23 | 59236 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2848 | 3100 |
| 2026-06-11 | 11:53:52 | -0500 | PGS-FW01 | 198.51.100.77 | 58934 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2849 | 2844 |
| 2026-06-11 | 11:55:50 | -0500 | PGS-FW01 | 198.51.100.23 | 54168 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2658 | 2733 |
| 2026-06-11 | 12:03:41 | -0500 | PGS-FW01 | 198.51.100.77 | 46597 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2695 | 2807 |
| 2026-06-11 | 12:03:56 | -0500 | PGS-FW01 | 198.51.100.23 | 36659 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 3 | 2715 | 2738 |
| 2026-06-11 | 12:12:20 | -0500 | PGS-FW01 | 198.51.100.23 | 43376 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2889 | 2922 |
| 2026-06-11 | 12:14:28 | -0500 | PGS-FW01 | 198.51.100.77 | 59084 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 3 | 2567 | 2842 |
| 2026-06-11 | 12:21:35 | -0500 | PGS-FW01 | 198.51.100.23 | 37566 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 3 | 2893 | 2929 |
| 2026-06-11 | 12:23:13 | -0500 | PGS-FW01 | 198.51.100.77 | 43238 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 3 | 2557 | 2962 |
| 2026-06-11 | 12:31:01 | -0500 | PGS-FW01 | 198.51.100.77 | 36173 | wan1 | 203.0.113.18 | 22 | 7 | WAN-to-SFTP | close | SSH | 4 | 2717 | 2873 |

… (827 more rows and more columns in the original file)

## pgs-sftp01\_auth\_2026-06-10\_2026-06-17\_UTC.log

[Open the file](inputs/pgs-sftp01_auth_2026-06-10_2026-06-17_UTC.log) · log, 1.5 MB

```
2026-06-10T00:04:11.047635+00:00 pgs-sftp01 sshd[118205]: Connection closed by 10.20.5.9 port 53323
2026-06-10T00:14:15.457437+00:00 pgs-sftp01 sshd[118207]: Invalid user git from 198.51.100.239 port 46283
2026-06-10T00:14:15.678248+00:00 pgs-sftp01 sshd[118207]: Connection closed by invalid user git 198.51.100.239 port 46283 [preauth]
2026-06-10T00:16:14.598377+00:00 pgs-sftp01 sshd[118213]: Accepted publickey for ft_rbct from 192.0.2.44 port 34129 ssh2: ED25519 SHA256:pOAW05F3MmVLbi43WY5ahyR6DwvXydYaadLSxz6cWFf
2026-06-10T00:16:14.602377+00:00 pgs-sftp01 sshd[118213]: pam_unix(sshd:session): session opened for user ft_rbct(uid=1017) by ft_rbct(uid=0)
2026-06-10T00:16:14.808377+00:00 pgs-sftp01 internal-sftp[118216]: session opened for local user ft_rbct from [192.0.2.44]
2026-06-10T00:16:15.500945+00:00 pgs-sftp01 internal-sftp[118216]: opendir "/roster"
2026-06-10T00:16:15.540638+00:00 pgs-sftp01 internal-sftp[118216]: closedir "/roster"
2026-06-10T00:16:15.839185+00:00 pgs-sftp01 internal-sftp[118216]: opendir "/settlement"
2026-06-10T00:16:15.870243+00:00 pgs-sftp01 internal-sftp[118216]: closedir "/settlement"
2026-06-10T00:16:16.294478+00:00 pgs-sftp01 internal-sftp[118216]: opendir "/tickets"
2026-06-10T00:16:16.371330+00:00 pgs-sftp01 internal-sftp[118216]: closedir "/tickets"
2026-06-10T00:16:16.960348+00:00 pgs-sftp01 internal-sftp[118216]: session closed for local user ft_rbct from [192.0.2.44]
2026-06-10T00:16:16.966348+00:00 pgs-sftp01 sshd[118213]: Received disconnect from 192.0.2.44 port 34129:11: disconnected by user
2026-06-10T00:16:16.967348+00:00 pgs-sftp01 sshd[118213]: Disconnected from user ft_rbct 192.0.2.44 port 34129
2026-06-10T00:16:16.969348+00:00 pgs-sftp01 sshd[118213]: pam_unix(sshd:session): session closed for user ft_rbct
2026-06-10T00:16:42.410520+00:00 pgs-sftp01 sshd[118220]: Invalid user guest from 198.51.100.52 port 56970
2026-06-10T00:16:42.637876+00:00 pgs-sftp01 sshd[118220]: Connection closed by invalid user guest 198.51.100.52 port 56970 [preauth]
2026-06-10T00:19:15.146679+00:00 pgs-sftp01 sshd[118225]: Accepted publickey for ft_cima from 203.0.113.71 port 55329 ssh2: ED25519 SHA256:M6maASDbFqMcABb7lInM5lWhCPTQKlwTZ3ZJ47BTvXT
2026-06-10T00:19:15.150679+00:00 pgs-sftp01 sshd[118225]: pam_unix(sshd:session): session opened for user ft_cima(uid=1012) by ft_cima(uid=0)
2026-06-10T00:19:15.356679+00:00 pgs-sftp01 internal-sftp[118228]: session opened for local user ft_cima from [203.0.113.71]
2026-06-10T00:19:15.704666+00:00 pgs-sftp01 internal-sftp[118228]: opendir "/roster"
2026-06-10T00:19:15.766998+00:00 pgs-sftp01 internal-sftp[118228]: closedir "/roster"
2026-06-10T00:19:16.299463+00:00 pgs-sftp01 internal-sftp[118228]: opendir "/tickets"
2026-06-10T00:19:16.325576+00:00 pgs-sftp01 internal-sftp[118228]: closedir "/tickets"
2026-06-10T00:19:17.125569+00:00 pgs-sftp01 internal-sftp[118228]: session closed for local user ft_cima from [203.0.113.71]
2026-06-10T00:19:17.131569+00:00 pgs-sftp01 sshd[118225]: Received disconnect from 203.0.113.71 port 55329:11: disconnected by user
2026-06-10T00:19:17.132569+00:00 pgs-sftp01 sshd[118225]: Disconnected from user ft_cima 203.0.113.71 port 55329
2026-06-10T00:19:17.134569+00:00 pgs-sftp01 sshd[118225]: pam_unix(sshd:session): session closed for user ft_cima
2026-06-10T00:33:25.163614+00:00 pgs-sftp01 sshd[118229]: Invalid user git from 192.0.2.240 port 58997
2026-06-10T00:33:25.380347+00:00 pgs-sftp01 sshd[118229]: Connection closed by invalid user git 192.0.2.240 port 58997 [preauth]
2026-06-10T00:34:01.778726+00:00 pgs-sftp01 sshd[118233]: Accepted publickey for ft_flnt from 192.0.2.38 port 45790 ssh2: ED25519 SHA256:+97paqx3eIICepQz0tIPy1zevwMH/DSJsm/9Kn3Rsxm
2026-06-10T00:34:01.782726+00:00 pgs-sftp01 sshd[118233]: pam_unix(sshd:session): session opened for user ft_flnt(uid=1013) by ft_flnt(uid=0)
2026-06-10T00:34:01.988726+00:00 pgs-sftp01 internal-sftp[118236]: session opened for local user ft_flnt from [192.0.2.38]
2026-06-10T00:34:02.359042+00:00 pgs-sftp01 internal-sftp[118236]: opendir "/roster"
2026-06-10T00:34:02.413213+00:00 pgs-sftp01 internal-sftp[118236]: closedir "/roster"
2026-06-10T00:34:02.896772+00:00 pgs-sftp01 internal-sftp[118236]: opendir "/settlement"
2026-06-10T00:34:02.935648+00:00 pgs-sftp01 internal-sftp[118236]: closedir "/settlement"
2026-06-10T00:34:03.420427+00:00 pgs-sftp01 internal-sftp[118236]: opendir "/tickets"
2026-06-10T00:34:03.495743+00:00 pgs-sftp01 internal-sftp[118236]: closedir "/tickets"
2026-06-10T00:34:04.509542+00:00 pgs-sftp01 internal-sftp[118236]: session closed for local user ft_flnt from [192.0.2.38]
2026-06-10T00:34:04.515542+00:00 pgs-sftp01 sshd[118233]: Received disconnect from 192.0.2.38 port 45790:11: disconnected by user
2026-06-10T00:34:04.516542+00:00 pgs-sftp01 sshd[118233]: Disconnected from user ft_flnt 192.0.2.38 port 45790
2026-06-10T00:34:04.518542+00:00 pgs-sftp01 sshd[118233]: pam_unix(sshd:session): session closed for user ft_flnt
2026-06-10T00:34:11.298461+00:00 pgs-sftp01 sshd[118238]: Connection closed by 10.20.5.9 port 40044
2026-06-10T01:04:11.041083+00:00 pgs-sftp01 sshd[118242]: Connection closed by 10.20.5.9 port 47195
2026-06-10T01:09:13.937901+00:00 pgs-sftp01 sshd[118244]: Connection closed by authenticating user root 192.0.2.240 port 38618 [preauth]
2026-06-10T01:16:05.834008+00:00 pgs-sftp01 sshd[118247]: Accepted publickey for ft_rbct from 192.0.2.44 port 41704 ssh2: ED25519 SHA256:pOAW05F3MmVLbi43WY5ahyR6DwvXydYaadLSxz6cWFf
2026-06-10T01:16:05.838008+00:00 pgs-sftp01 sshd[118247]: pam_unix(sshd:session): session opened for user ft_rbct(uid=1017) by ft_rbct(uid=0)
2026-06-10T01:16:06.044008+00:00 pgs-sftp01 internal-sftp[118252]: session opened for local user ft_rbct from [192.0.2.44]
2026-06-10T01:16:06.363138+00:00 pgs-sftp01 internal-sftp[118252]: opendir "/roster"
2026-06-10T01:16:06.399648+00:00 pgs-sftp01 internal-sftp[118252]: closedir "/roster"
2026-06-10T01:16:06.628204+00:00 pgs-sftp01 internal-sftp[118252]: opendir "/settlement"
2026-06-10T01:16:06.648724+00:00 pgs-sftp01 internal-sftp[118252]: closedir "/settlement"
2026-06-10T01:16:07.197361+00:00 pgs-sftp01 internal-sftp[118252]: opendir "/tickets"
2026-06-10T01:16:07.252756+00:00 pgs-sftp01 internal-sftp[118252]: closedir "/tickets"
2026-06-10T01:16:08.320928+00:00 pgs-sftp01 internal-sftp[118252]: session closed for local user ft_rbct from [192.0.2.44]
2026-06-10T01:16:08.326928+00:00 pgs-sftp01 sshd[118247]: Received disconnect from 192.0.2.44 port 41704:11: disconnected by user
2026-06-10T01:16:08.327928+00:00 pgs-sftp01 sshd[118247]: Disconnected from user ft_rbct 192.0.2.44 port 41704
2026-06-10T01:16:08.329928+00:00 pgs-sftp01 sshd[118247]: pam_unix(sshd:session): session closed for user ft_rbct
2026-06-10T01:19:13.453048+00:00 pgs-sftp01 sshd[118257]: Accepted publickey for ft_cima from 203.0.113.71 port 37820 ssh2: ED25519 SHA256:M6maASDbFqMcABb7lInM5lWhCPTQKlwTZ3ZJ47BTvXT
2026-06-10T01:19:13.457048+00:00 pgs-sftp01 sshd[118257]: pam_unix(sshd:session): session opened for user ft_cima(uid=1012) by ft_cima(uid=0)
2026-06-10T01:19:13.663048+00:00 pgs-sftp01 internal-sftp[118263]: session opened for local user ft_cima from [203.0.113.71]
2026-06-10T01:19:14.108776+00:00 pgs-sftp01 internal-sftp[118263]: opendir "/roster"
2026-06-10T01:19:14.164296+00:00 pgs-sftp01 internal-sftp[118263]: closedir "/roster"
2026-06-10T01:19:14.317950+00:00 pgs-sftp01 internal-sftp[118263]: opendir "/tickets"
2026-06-10T01:19:14.350291+00:00 pgs-sftp01 internal-sftp[118263]: closedir "/tickets"
2026-06-10T01:19:15.089657+00:00 pgs-sftp01 internal-sftp[118263]: session closed for local user ft_cima from [203.0.113.71]
2026-06-10T01:19:15.095657+00:00 pgs-sftp01 sshd[118257]: Received disconnect from 203.0.113.71 port 37820:11: disconnected by user
2026-06-10T01:19:15.096657+00:00 pgs-sftp01 sshd[118257]: Disconnected from user ft_cima 203.0.113.71 port 37820
2026-06-10T01:19:15.098657+00:00 pgs-sftp01 sshd[118257]: pam_unix(sshd:session): session closed for user ft_cima
2026-06-10T01:34:11.393370+00:00 pgs-sftp01 sshd[118266]: Connection closed by 10.20.5.9 port 59113
2026-06-10T01:34:20.514152+00:00 pgs-sftp01 sshd[118272]: Accepted publickey for ft_flnt from 192.0.2.38 port 34619 ssh2: ED25519 SHA256:+97paqx3eIICepQz0tIPy1zevwMH/DSJsm/9Kn3Rsxm
2026-06-10T01:34:20.518152+00:00 pgs-sftp01 sshd[118272]: pam_unix(sshd:session): session opened for user ft_flnt(uid=1013) by ft_flnt(uid=0)
2026-06-10T01:34:20.724152+00:00 pgs-sftp01 internal-sftp[118273]: session opened for local user ft_flnt from [192.0.2.38]
2026-06-10T01:34:21.234356+00:00 pgs-sftp01 internal-sftp[118273]: opendir "/roster"
2026-06-10T01:34:21.285677+00:00 pgs-sftp01 internal-sftp[118273]: closedir "/roster"
2026-06-10T01:34:21.682762+00:00 pgs-sftp01 internal-sftp[118273]: opendir "/settlement"
2026-06-10T01:34:21.716284+00:00 pgs-sftp01 internal-sftp[118273]: closedir "/settlement"
2026-06-10T01:34:22.096371+00:00 pgs-sftp01 internal-sftp[118273]: opendir "/tickets"
2026-06-10T01:34:22.144428+00:00 pgs-sftp01 internal-sftp[118273]: closedir "/tickets"
2026-06-10T01:34:23.164453+00:00 pgs-sftp01 internal-sftp[118273]: session closed for local user ft_flnt from [192.0.2.38]
2026-06-10T01:34:23.170453+00:00 pgs-sftp01 sshd[118272]: Received disconnect from 192.0.2.38 port 34619:11: disconnected by user
2026-06-10T01:34:23.171453+00:00 pgs-sftp01 sshd[118272]: Disconnected from user ft_flnt 192.0.2.38 port 34619
2026-06-10T01:34:23.173453+00:00 pgs-sftp01 sshd[118272]: pam_unix(sshd:session): session closed for user ft_flnt
2026-06-10T01:45:24.597539+00:00 pgs-sftp01 sshd[118274]: Invalid user nagios from 192.0.2.130 port 41660
2026-06-10T01:45:24.890932+00:00 pgs-sftp01 sshd[118274]: Connection closed by invalid user nagios 192.0.2.130 port 41660 [preauth]
2026-06-10T02:04:11.392025+00:00 pgs-sftp01 sshd[118275]: Connection closed by 10.20.5.9 port 49065
2026-06-10T02:16:10.322486+00:00 pgs-sftp01 sshd[118276]: Accepted publickey for ft_rbct from 192.0.2.44 port 55828 ssh2: ED25519 SHA256:pOAW05F3MmVLbi43WY5ahyR6DwvXydYaadLSxz6cWFf
2026-06-10T02:16:10.326486+00:00 pgs-sftp01 sshd[118276]: pam_unix(sshd:session): session opened for user ft_rbct(uid=1017) by ft_rbct(uid=0)
2026-06-10T02:16:10.532486+00:00 pgs-sftp01 internal-sftp[118279]: session opened for local user ft_rbct from [192.0.2.44]
2026-06-10T02:16:11.212176+00:00 pgs-sftp01 internal-sftp[118279]: opendir "/roster"
2026-06-10T02:16:11.234679+00:00 pgs-sftp01 internal-sftp[118279]: closedir "/roster"
2026-06-10T02:16:11.757212+00:00 pgs-sftp01 internal-sftp[118279]: opendir "/settlement"
2026-06-10T02:16:11.813233+00:00 pgs-sftp01 internal-sftp[118279]: closedir "/settlement"
2026-06-10T02:16:12.052768+00:00 pgs-sftp01 internal-sftp[118279]: opendir "/tickets"
2026-06-10T02:16:12.085740+00:00 pgs-sftp01 internal-sftp[118279]: closedir "/tickets"
2026-06-10T02:16:12.781374+00:00 pgs-sftp01 internal-sftp[118279]: session closed for local user ft_rbct from [192.0.2.44]
2026-06-10T02:16:12.787374+00:00 pgs-sftp01 sshd[118276]: Received disconnect from 192.0.2.44 port 55828:11: disconnected by user
2026-06-10T02:16:12.788374+00:00 pgs-sftp01 sshd[118276]: Disconnected from user ft_rbct 192.0.2.44 port 55828
2026-06-10T02:16:12.790374+00:00 pgs-sftp01 sshd[118276]: pam_unix(sshd:session): session closed for user ft_rbct
2026-06-10T02:19:08.001668+00:00 pgs-sftp01 sshd[118285]: Accepted publickey for ft_cima from 203.0.113.71 port 43639 ssh2: ED25519 SHA256:M6maASDbFqMcABb7lInM5lWhCPTQKlwTZ3ZJ47BTvXT
2026-06-10T02:19:08.005668+00:00 pgs-sftp01 sshd[118285]: pam_unix(sshd:session): session opened for user ft_cima(uid=1012) by ft_cima(uid=0)
2026-06-10T02:19:08.211668+00:00 pgs-sftp01 internal-sftp[118287]: session opened for local user ft_cima from [203.0.113.71]
2026-06-10T02:19:08.872170+00:00 pgs-sftp01 internal-sftp[118287]: opendir "/roster"
2026-06-10T02:19:08.905258+00:00 pgs-sftp01 internal-sftp[118287]: closedir "/roster"

… (the rest is in the original file)
```

## pgs-sftp01\_config\_before\_change\_2026-06-17.txt

[Open the file](inputs/pgs-sftp01_config_before_change_2026-06-17.txt) · text, 3 KB

```
# PGS-SFTP01  10.40.0.11 (DMZ, VLAN 40)  public 203.0.113.18  Ubuntu 24.04 LTS
# Saved 2026-06-17 10:09 CDT by fchoi before the INC-2026-014 changes

===== /etc/ssh/sshd_config =====
Port 22
Protocol 2
HostKey /etc/ssh/ssh_host_ed25519_key
SyslogFacility AUTH
LogLevel INFO
LoginGraceTime 30
MaxAuthTries 3
PermitRootLogin no
PubkeyAuthentication yes
PasswordAuthentication no
KbdInteractiveAuthentication no
UsePAM yes
AuthorizedKeysFile /etc/ssh/keys/%u
AllowTcpForwarding no
AllowAgentForwarding no
AllowStreamLocalForwarding no
PermitTunnel no
X11Forwarding no
Subsystem sftp internal-sftp -f AUTH -l INFO

Match Group sftp_carriers
    ChrootDirectory %h
    ForceCommand internal-sftp -f AUTH -l INFO

Match User xfer_ops
    ChrootDirectory /data
    ForceCommand internal-sftp -f AUTH -l INFO
    # CHG-2025-118 temp for migration, take out after 12/31/2025
    PasswordAuthentication yes

===== /etc/fail2ban/jail.local =====
[DEFAULT]
ignoreip = 127.0.0.1/8 10.20.5.0/24
bantime  = 1h
findtime = 10m
maxretry = 5

[sshd]
enabled = true
port    = 22
backend = systemd

===== fail2ban-client status sshd =====
Status for the jail: sshd
|- Filter
|  |- Currently failed: 1
|  `- Journal matches:  _SYSTEMD_UNIT=ssh.service + _COMM=sshd
`- Actions
   |- Currently banned: 0
   |- Total banned:     0
   `- Banned IP list:

===== getent passwd (file transfer accounts) =====
xfer_ops:x:1004:1004:PGS nightly transfer job:/data:/usr/sbin/nologin
ft_blkj:x:1011:1010::/data/outbound/BLKJ:/usr/sbin/nologin
ft_cima:x:1012:1010::/data/outbound/CIMA:/usr/sbin/nologin
ft_flnt:x:1013:1010::/data/outbound/FLNT:/usr/sbin/nologin
ft_glsm:x:1014:1010::/data/outbound/GLSM:/usr/sbin/nologin
ft_nowt:x:1015:1010::/data/outbound/NOWT:/usr/sbin/nologin
ft_osag:x:1016:1010::/data/outbound/OSAG:/usr/sbin/nologin
ft_rbct:x:1017:1010::/data/outbound/RBCT:/usr/sbin/nologin
ft_sltf:x:1018:1010::/data/outbound/SLTF:/usr/sbin/nologin
ft_wsht:x:1019:1010::/data/outbound/WSHT:/usr/sbin/nologin

===== ls -l /data =====
drwx------  5 root       root       4096 Dec 12  2025 archive    # 24 months of past carrier files
drwxr-x---  9 svc_ingest svc_ingest 4096 Jun 17 08:02 inbound    # uploads received through the portal
drwxr-xr-x 11 root       root       4096 Nov 18  2025 outbound   # carrier pickups

===== ls -l /data/outbound/FLNT (same on every carrier folder) =====
drwxr-xr-x  2 xfer_ops   sftp_carriers 4096 Jun 15 01:20 roster
drwxr-xr-x  2 xfer_ops   sftp_carriers 4096 Jun  5 01:30 settlement
drwxr-xr-x  2 xfer_ops   sftp_carriers 4096 Jun 17 01:10 tickets

===== crontab -l (root) =====
30 5 * * * /usr/local/sbin/purge_outbound.sh 14    # delete pickups older than 14 days (05:30 UTC = 00:30 CDT)

===== timedatectl =====
               Local time: Wed 2026-06-17 15:09:52 UTC
                Time zone: Etc/UTC (UTC, +0000)
System clock synchronized: yes
              NTP service: active
```

## sftp\_outbound\_inventory\_and\_roster\_extract.xlsx

[Open the file](inputs/sftp_outbound_inventory_and_roster_extract.xlsx) · Excel workbook, 55 KB

**Sheet: Carriers**

| Code | Carrier | City | Modules | SFTP account | Address on file |
|---|---|---|---|---|---|
| BLKJ | Blackjack Oil Transport, LLC | Drumright, OK | roster, settlement, tickets | ft\_blkj | 192.0.2.21 |
| CIMA | Cimarron Valley Hauling, Inc. | Cushing, OK | roster, tickets | ft\_cima | 203.0.113.71 |
| FLNT | Flint Hills Crude Haulers, LLC | El Dorado, KS | roster, settlement, tickets | ft\_flnt | 192.0.2.38 |
| GLSM | Glass Mountain Transport, LLC | Fairview, OK | settlement, tickets | ft\_glsm | 198.51.100.188 |
| NOWT | Nowata Tank Truck Service | Nowata, OK | tickets | ft\_nowt | 203.0.113.90 |
| OSAG | Osage Plains Trucking, LLC | Pawhuska, OK | tickets | ft\_osag | 198.51.100.201 |
| RBCT | Redbud Crude Transport, LLC | Seminole, OK | roster, settlement, tickets | ft\_rbct | 192.0.2.44 (198.51.100.163 from 06/12/2026, see ticket) |
| SLTF | Salt Fork Gathering Co. | Tonkawa, OK | roster, tickets | ft\_sltf | 203.0.113.104 |
| WSHT | Washita River Carriers, Inc. | Chickasha, OK | settlement, tickets | ft\_wsht | 198.51.100.214 |

**Sheet: Inventory**

| Path | Carrier | Type | Records | Size (bytes) | Written (CDT) | Removed by 14-day purge (CDT) |
|---|---|---|---|---|---|---|
| /outbound/BLKJ/roster/drivers\_BLKJ\_20260601.csv | BLKJ | roster | 67 | 8137 | 2026-06-01 01:20 | 2026-06-16 00:30 |
| /outbound/BLKJ/roster/drivers\_BLKJ\_20260608.csv | BLKJ | roster | 66 | 7919 | 2026-06-08 01:20 | on server 06/22 |
| /outbound/BLKJ/roster/drivers\_BLKJ\_20260615.csv | BLKJ | roster | 67 | 8099 | 2026-06-15 01:20 | on server 06/22 |
| /outbound/BLKJ/settlement/SETTLE\_BLKJ\_202605.csv | BLKJ | settlement | 2930 | 419183 | 2026-06-05 01:30 | 2026-06-20 00:30 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260529.csv | BLKJ | tickets | 96 | 19783 | 2026-05-30 01:10 | 2026-06-14 00:30 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260530.csv | BLKJ | tickets | 86 | 17191 | 2026-05-31 01:10 | 2026-06-15 00:30 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260531.csv | BLKJ | tickets | 91 | 18726 | 2026-06-01 01:10 | 2026-06-16 00:30 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260601.csv | BLKJ | tickets | 125 | 25347 | 2026-06-02 01:10 | 2026-06-17 00:30 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260602.csv | BLKJ | tickets | 141 | 28976 | 2026-06-03 01:10 | 2026-06-18 00:30 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260603.csv | BLKJ | tickets | 105 | 21554 | 2026-06-04 01:10 | 2026-06-19 00:30 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260604.csv | BLKJ | tickets | 133 | 27364 | 2026-06-05 01:10 | 2026-06-20 00:30 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260605.csv | BLKJ | tickets | 133 | 26658 | 2026-06-06 01:10 | 2026-06-21 00:30 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260606.csv | BLKJ | tickets | 76 | 15589 | 2026-06-07 01:10 | on server 06/22 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260607.csv | BLKJ | tickets | 89 | 17708 | 2026-06-08 01:10 | on server 06/22 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260608.csv | BLKJ | tickets | 113 | 22953 | 2026-06-09 01:10 | on server 06/22 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260609.csv | BLKJ | tickets | 124 | 25254 | 2026-06-10 01:10 | on server 06/22 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260610.csv | BLKJ | tickets | 124 | 24933 | 2026-06-11 01:10 | on server 06/22 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260611.csv | BLKJ | tickets | 90 | 18190 | 2026-06-12 01:10 | on server 06/22 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260612.csv | BLKJ | tickets | 114 | 22681 | 2026-06-13 01:10 | on server 06/22 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260613.csv | BLKJ | tickets | 78 | 16136 | 2026-06-14 01:10 | on server 06/22 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260614.csv | BLKJ | tickets | 92 | 18820 | 2026-06-15 01:10 | on server 06/22 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260615.csv | BLKJ | tickets | 97 | 19342 | 2026-06-16 01:10 | on server 06/22 |
| /outbound/BLKJ/tickets/RT\_BLKJ\_20260616.csv | BLKJ | tickets | 107 | 21941 | 2026-06-17 01:10 | on server 06/22 |
| /outbound/CIMA/roster/drivers\_CIMA\_20260601.csv | CIMA | roster | 98 | 11793 | 2026-06-01 01:20 | 2026-06-16 00:30 |
| /outbound/CIMA/roster/drivers\_CIMA\_20260608.csv | CIMA | roster | 100 | 12013 | 2026-06-08 01:20 | on server 06/22 |
| /outbound/CIMA/roster/drivers\_CIMA\_20260615.csv | CIMA | roster | 102 | 12232 | 2026-06-15 01:20 | on server 06/22 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260529.csv | CIMA | tickets | 184 | 36945 | 2026-05-30 01:10 | 2026-06-14 00:30 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260530.csv | CIMA | tickets | 88 | 17843 | 2026-05-31 01:10 | 2026-06-15 00:30 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260531.csv | CIMA | tickets | 93 | 19217 | 2026-06-01 01:10 | 2026-06-16 00:30 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260601.csv | CIMA | tickets | 229 | 46490 | 2026-06-02 01:10 | 2026-06-17 00:30 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260602.csv | CIMA | tickets | 213 | 42671 | 2026-06-03 01:10 | 2026-06-18 00:30 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260603.csv | CIMA | tickets | 184 | 37116 | 2026-06-04 01:10 | 2026-06-19 00:30 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260604.csv | CIMA | tickets | 147 | 29467 | 2026-06-05 01:10 | 2026-06-20 00:30 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260605.csv | CIMA | tickets | 160 | 31600 | 2026-06-06 01:10 | 2026-06-21 00:30 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260606.csv | CIMA | tickets | 138 | 27775 | 2026-06-07 01:10 | on server 06/22 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260607.csv | CIMA | tickets | 111 | 22844 | 2026-06-08 01:10 | on server 06/22 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260608.csv | CIMA | tickets | 178 | 35895 | 2026-06-09 01:10 | on server 06/22 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260609.csv | CIMA | tickets | 146 | 29876 | 2026-06-10 01:10 | on server 06/22 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260610.csv | CIMA | tickets | 157 | 31694 | 2026-06-11 01:10 | on server 06/22 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260611.csv | CIMA | tickets | 218 | 44160 | 2026-06-12 01:10 | on server 06/22 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260612.csv | CIMA | tickets | 194 | 39229 | 2026-06-13 01:10 | on server 06/22 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260613.csv | CIMA | tickets | 94 | 19146 | 2026-06-14 01:10 | on server 06/22 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260614.csv | CIMA | tickets | 129 | 25865 | 2026-06-15 01:10 | on server 06/22 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260615.csv | CIMA | tickets | 170 | 34353 | 2026-06-16 01:10 | on server 06/22 |
| /outbound/CIMA/tickets/RT\_CIMA\_20260616.csv | CIMA | tickets | 228 | 46584 | 2026-06-17 01:10 | on server 06/22 |
| /outbound/FLNT/roster/drivers\_FLNT\_20260601.csv | FLNT | roster | 73 | 8782 | 2026-06-01 01:20 | 2026-06-16 00:30 |
| /outbound/FLNT/roster/drivers\_FLNT\_20260608.csv | FLNT | roster | 75 | 9023 | 2026-06-08 01:20 | on server 06/22 |
| /outbound/FLNT/roster/drivers\_FLNT\_20260615.csv | FLNT | roster | 76 | 9115 | 2026-06-15 01:20 | on server 06/22 |
| /outbound/FLNT/settlement/SETTLE\_FLNT\_202605.csv | FLNT | settlement | 2154 | 308208 | 2026-06-05 01:30 | 2026-06-20 00:30 |
| /outbound/FLNT/tickets/RT\_FLNT\_20260529.csv | FLNT | tickets | 102 | 20335 | 2026-05-30 01:10 | 2026-06-14 00:30 |
| /outbound/FLNT/tickets/RT\_FLNT\_20260530.csv | FLNT | tickets | 84 | 17077 | 2026-05-31 01:10 | 2026-06-15 00:30 |
| /outbound/FLNT/tickets/RT\_FLNT\_20260531.csv | FLNT | tickets | 69 | 13861 | 2026-06-01 01:10 | 2026-06-16 00:30 |
| /outbound/FLNT/tickets/RT\_FLNT\_20260601.csv | FLNT | tickets | 123 | 24359 | 2026-06-02 01:10 | 2026-06-17 00:30 |
| /outbound/FLNT/tickets/RT\_FLNT\_20260602.csv | FLNT | tickets | 110 | 22284 | 2026-06-03 01:10 | 2026-06-18 00:30 |
| /outbound/FLNT/tickets/RT\_FLNT\_20260603.csv | FLNT | tickets | 165 | 33329 | 2026-06-04 01:10 | 2026-06-19 00:30 |
| /outbound/FLNT/tickets/RT\_FLNT\_20260604.csv | FLNT | tickets | 159 | 32231 | 2026-06-05 01:10 | 2026-06-20 00:30 |
| /outbound/FLNT/tickets/RT\_FLNT\_20260605.csv | FLNT | tickets | 147 | 29803 | 2026-06-06 01:10 | 2026-06-21 00:30 |
| /outbound/FLNT/tickets/RT\_FLNT\_20260606.csv | FLNT | tickets | 89 | 17896 | 2026-06-07 01:10 | on server 06/22 |
| /outbound/FLNT/tickets/RT\_FLNT\_20260607.csv | FLNT | tickets | 71 | 14613 | 2026-06-08 01:10 | on server 06/22 |

… (132 more rows in the original file)

**Sheet: Roster rows**

| Roster file | Carrier | Carrier driver no. | CDL class | License state | License no. (masked) | License key |
|---|---|---|---|---|---|---|
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0287 | A | OK | \*\*\*\*\*5638 | 5344e99ce781 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0291 | A | OK | \*\*\*\*\*1745 | fefa1eabf1f2 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0292 | A | OK | \*\*\*\*\*8547 | 78060a0d88ec |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0295 | A | OK | \*\*\*\*\*7682 | c10aaca455cb |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0297 | A | OK | \*\*\*\*\*3293 | 9ec299eb8561 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0301 | A | TX | \*\*\*\*\*7029 | d2046e929c0d |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0302 | A | OK | \*\*\*\*\*0148 | 97a81ba6fc21 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0304 | A | OK | \*\*\*\*\*9924 | a604ad1bb3ec |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0306 | A | KS | \*\*\*\*\*0323 | 1b38b9d67384 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0309 | A | TX | \*\*\*\*\*5736 | c1b896be2dcc |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0310 | A | OK | \*\*\*\*\*3879 | ab1c624ad08a |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0311 | A | OK | \*\*\*\*\*1892 | bfe954b014bc |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0313 | A | OK | \*\*\*\*\*3251 | 4000d14426aa |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0317 | A | KS | \*\*\*\*\*1542 | ccbc4190de05 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0318 | A | TX | \*\*\*\*\*7410 | 08edfa7c49c5 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0319 | A | OK | \*\*\*\*\*2715 | a7b52a4999e6 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0321 | A | TX | \*\*\*\*\*2229 | 15e01b299ea7 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0324 | A | OK | \*\*\*\*\*4003 | 8f3f2971b75b |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0328 | A | TX | \*\*\*\*\*6527 | cdd4cae1c191 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0329 | A | OK | \*\*\*\*\*0194 | 2166417b4299 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0330 | A | AR | \*\*\*\*\*0606 | 20541b15e94a |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0333 | A | KS | \*\*\*\*\*1577 | b408df395cd7 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0334 | A | OK | \*\*\*\*\*8912 | 32f1aef203cd |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0336 | B | OK | \*\*\*\*\*6838 | 72af1597f449 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0339 | A | OK | \*\*\*\*\*9844 | 7d0686d0b248 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0342 | A | NM | \*\*\*\*\*8685 | 4b3b78de7919 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0346 | A | OK | \*\*\*\*\*6903 | c8248fef5823 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0348 | A | OK | \*\*\*\*\*1647 | 6a07ce58c616 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0350 | B | TX | \*\*\*\*\*6234 | 59564d9bdaa3 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0351 | A | KS | \*\*\*\*\*4714 | 9c2825f5c2a3 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0353 | A | KS | \*\*\*\*\*6665 | 8df6e4684d8e |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0357 | A | OK | \*\*\*\*\*4050 | 6a5e1cc875d7 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0361 | A | OK | \*\*\*\*\*5977 | 140896f0e8f0 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0365 | A | MO | \*\*\*\*\*3369 | d0b9ed8ed0e4 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0367 | A | OK | \*\*\*\*\*0627 | eba0c21db85b |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0369 | A | OK | \*\*\*\*\*7535 | e079f3f4c08e |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0370 | A | OK | \*\*\*\*\*8664 | 117e49ceaf98 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0374 | A | OK | \*\*\*\*\*7135 | dfe3673c1264 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0376 | A | OK | \*\*\*\*\*0688 | 50a25027fb31 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0379 | A | AR | \*\*\*\*\*6744 | f8ef4372678c |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0382 | A | KS | \*\*\*\*\*1785 | 23a4dacadc2e |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0386 | A | TX | \*\*\*\*\*5883 | e18486a612de |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0389 | A | KS | \*\*\*\*\*4865 | 067b4d82e589 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0391 | B | TX | \*\*\*\*\*2556 | ef783a50d375 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0392 | B | KS | \*\*\*\*\*2064 | 4c43d6cd0e4d |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0394 | A | OK | \*\*\*\*\*6826 | 03c0756e88a5 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0397 | A | OK | \*\*\*\*\*9925 | 6d2b2dffd220 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0400 | A | OK | \*\*\*\*\*2177 | 4ee22e588151 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0404 | A | OK | \*\*\*\*\*1920 | 08464e48ffee |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0405 | B | OK | \*\*\*\*\*0820 | f467ab836fb0 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0406 | A | OK | \*\*\*\*\*4136 | 68d7191f691f |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0409 | A | OK | \*\*\*\*\*3189 | 119ee3b7818a |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0411 | A | OK | \*\*\*\*\*0682 | b461921009a2 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0415 | A | KS | \*\*\*\*\*6157 | a834d8b8a83a |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0416 | A | AR | \*\*\*\*\*1529 | dd14513af740 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0417 | A | OK | \*\*\*\*\*4322 | e51c864ef8fd |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0419 | A | OK | \*\*\*\*\*3573 | 36dc2abd2248 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0423 | A | OK | \*\*\*\*\*8207 | 16f59a040130 |
| drivers\_BLKJ\_20260601.csv | BLKJ | BLKJ-0426 | A | OK | \*\*\*\*\*7377 | eff769287a3d |

… (1,013 more rows in the original file)

**Sheet: Fields**

| Type | Field | Note |
|---|---|---|
| roster | carrier\_driver\_no | Carrier's own number for the driver |
| roster | last\_name, first\_name |   |
| roster | cdl\_number | Full number, plain text. Blank where the carrier has not entered it |
| roster | cdl\_state |   |
| roster | cdl\_class |   |
| roster | med\_card\_exp | Date only |
| roster | mobile\_phone |   |
| roster | (not in file) | No SSN, date of birth, home address or bank details |
| tickets | ticket\_no, ticket\_date, lease\_no, lease\_name, tank\_no | One line per run ticket |
| tickets | open\_gauge, close\_gauge, obs\_gravity, obs\_temp, bsw\_pct, net\_bbl |   |
| tickets | truck\_no, carrier\_driver\_no | Driver number only, no name |
| settlement | lease\_no, lease\_name, purchaser, net\_bbl, price\_per\_bbl, net\_amount | Month of May 2026, one line per lease and day. Commercial terms; no bank details |
| all | format | Comma-separated text, not encrypted or password protected |
| extract | License key | Salted hash of state + license number, made for this extract. Same key = same license. Names and full numbers left out on purpose |
