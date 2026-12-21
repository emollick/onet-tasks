# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CFCX\_Advisory\_26-07\_help\_desk\_impersonation.pdf

[Open the file](inputs/CFCX_Advisory_26-07_help_desk_impersonation.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
TLP:GREEN
CAROLINAS FINANCIAL CYBER EXCHANGE
CFCX Advisory 26-07  |  20 March 2026  |  Share with member institutions and their service organizations
Page 1
Help desk impersonation against Carolinas and
Georgia credit unions
Advisory 26-07. Issued 20 March 2026. Replaces alerts 26-01 and 26-04. Covers reports dated 5 January to 13
March 2026.
Summary
Callers are phoning credit union help desks, posing as employees, and asking for a password and MFA reset.
When the reset is given, the caller registers a new phone for MFA, signs in to Microsoft 365, looks for
payment processes, and sends a wire or ACH, usually the same day. In some cases data is copied and an
extortion email follows.
Fourteen institutions in North Carolina, South Carolina and Georgia reported 31 calls in the period. Eleven
calls led to a reset. Payments were attempted at six institutions and money left the account at four. About
$480,000 was sent and about $235,000 has been recovered. Service organizations reported on behalf of
some clients, so these figures overlap with their own ticket counts.
We track the callers as VELVET LANTERN, a name used by Kestrel Point. We hold that link with moderate
confidence. It rests on shared sign-in infrastructure in five cases and on a common call script. More than one
crew may be using the script.
How the attack runs
Times are the median from the start of the call, from the nine cases with full logs.
Step
Time
What the attacker does
ATT&CK
What was seen
1. Homework
Days
before
Picks an employee who can
move money and learns names,
titles and IDs
T1589, T1591,
T1598.004
Staff pages, LinkedIn, old breach
data, stealer logs. Short test calls
asking how resets work
2. The call
0 min
Poses as the employee. New
phone, traveling, urgent meeting
T1566.004,
T1656
Median call 7 min. Often within 30
min of opening, at lunch, or late on
Friday. Caller ID sometimes shows
an internal number
3. The reset
+7 min
Gets a temporary password and
has MFA cleared
T1556.006
Agents checked employee ID,
date of birth or manager name.
Callers had all three
4. New device
+12 min
Registers own phone as the MFA
method and signs in
T1098.005,
T1078.004
Sign-in from a home broadband
proxy, often in the same state.
New device and new location
together
5. Looking
around
+25 min
Searches mail and SharePoint for
how payments are approved.
Adds an inbox rule to hide replies
T1114,
T1213.002,
T1564.008
Search terms: wire, ACH, vendor,
callback, limit. Rules move mail to
RSS Feeds or Archive
6. The money
+3 h 40
min
Sends a wire or ACH, or changes
a vendor's bank details. May copy
files and send an extortion email
T1657,
T1567.002
First payment is usually below the
dual approval limit. Extortion email
in 3 cases, 2 to 6 days later

--- page 2 of 2 ---
TLP:GREEN
CAROLINAS FINANCIAL CYBER EXCHANGE
CFCX Advisory 26-07  |  20 March 2026  |  Share with member institutions and their service organizations
Page 2
What stopped it
Of the 20 calls that did not lead to a reset, 13 ended when the agent said they would hang up and call back on
the number held in the HR record. Callers do not stay on the line for this. Four ended when the agent asked
for a manager's approval. Three callers gave up for other reasons. Asking for employee ID, date of birth or a
manager's name stopped none.
After a reset, the most useful alert was a new MFA device followed by a sign-in from a new location within an
hour. Two institutions used it to close the session before any payment was tried.
Recommended actions
• Help desk: no password or MFA reset on an inbound call. Hang up and call back on the number in the HR
record, or verify in person or by video with a manager present. No exceptions for executives.
• Identity: allow MFA registration only from a managed device or a trusted location. Alert on new MFA
device plus new location.
• Identity: move staff who can send money, and all administrators, to FIDO2 keys or passkeys. This helps
against phishing. It does not help if the help desk can remove the key on request.
• Payments: hold wires and vendor bank changes for 24 hours after any reset on the sender's account.
Confirm bank changes by phone on a number already on file.
• Outsourced desks: put the same call-back rule in the contract and test it.
• If it happens: revoke sessions, remove the new MFA device, remove inbox rules, then call the receiving
bank. Recalls started within four hours recovered most of the money. Recalls started the next day
recovered little. Federally insured credit unions must notify NCUA of a reportable cyber incident within 72
hours.
Indicators
Domains and addresses change every few days. Use these for looking back, not for blocking alone.
Type
Value
Seen
Domain
cu-staffsso[.]example
Jan to Feb
Domain
helpdesk-mfa-portal[.]example
Feb to Mar
IP
198.51.100.44
Jan, new device sign-in
IP
203.0.113.117
Feb to Mar, new device sign-in
Inbox rule name
A single period or comma
5 cases
Device name
"iPhone 12" registered minutes after a reset
7 cases
Contact: watch@cfcx-exchange.example
```

## KestrelPoint\_KP-26-031\_SLATE\_OTTER\_community.pdf

[Open the file](inputs/KestrelPoint_KP-26-031_SLATE_OTTER_community.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
TLP:GREEN
KESTREL POINT RESEARCH
KP-26-031 Community edition  |  17 March 2026  |  Customers may share this edition with their own communities
Page 1
SLATE OTTER: from SSL VPN to encrypted hypervisor
Report KP-26-031, community edition. 17 March 2026. Based on 11 intrusions handled by Kestrel Point between 1 December
2025 and 28 February 2026.
Key points
• SLATE OTTER is a ransomware affiliate. It steals data, encrypts virtual machine hosts, and demands payment for
both.
• Four of the 11 victims were financial services firms or their suppliers. All had between 40 and 600 staff. None was a
credit union.
• In 8 of 11 cases the way in was an SSL VPN account without MFA. In 2 it was an unpatched SimpleHelp server. In 1
it was not found.
• Median time from first access to encryption was 41 hours. The fastest was 9 hours.
• Backups were attacked first in 9 of 11 cases. The two victims with an offline or immutable copy restored in under five
days. The median for the rest was 19 days.
The path
Stage
Typical
time
Behavior
ATT&CK
Where it can be caught
Access
0 h
SSL VPN sign-in with a local account.
Many passwords were carried over from
an older SonicWall and never changed
after the CVE-2024-40766 fix
T1133,
T1078.003
MFA on every VPN account.
Reset local passwords after
patching. Alert on VPN sign-in
from hosting providers
Access
(other)
0 h
SimpleHelp 5.5.7 or older, files read
through CVE-2024-57727, then
technician login
T1190, T1219
Upgrade or remove. Ask
contractors what they left running
Discovery
0 to 2 h
Network scan from the VPN address
pool, share listing
T1046, T1135
VPN pool should not reach
servers directly
Credentials
2 to 10 h
Kerberoasting, LSASS memory,
passwords stored in the backup server
T1558.003,
T1003.001,
T1555
EDR on servers. Managed
service accounts
Remote
tools
4 to 12 h
Installs a second remote support tool as
a spare way in
T1219
Allow-list of remote tools
Backups
12 to 36 h
Veeam reached through
CVE-2024-40711 or domain admin.
Jobs and restore points deleted
T1190, T1490
Take the backup server off the
domain. Keep one immutable
copy
Theft
12 to 36 h
Archives file shares, uploads with rclone
to cloud storage
T1560.001,
T1567.002
Alert on large uploads out of
hours
Encryption
41 h
median
Hosts joined to the domain encrypted at
hypervisor level. EDR on guests sees
little
T1486
Hypervisor admin separate from
the domain, with MFA

--- page 2 of 2 ---
TLP:GREEN
KESTREL POINT RESEARCH
KP-26-031 Community edition  |  17 March 2026  |  Customers may share this edition with their own communities
Page 2
What patching does and does not fix
Six of the eight VPN victims were running a fixed SonicOS release on the day of the intrusion. The attacker signed in
with a valid local password taken earlier. Treat the patch, the password reset and MFA as one job. None of the three is
enough alone.
The Veeam and SimpleHelp flaws are different. In the cases we saw, the fixed versions (Veeam Backup & Replication
12.2.0.334 or later, SimpleHelp 5.5.8 or later) closed the path described here.
Confidence
We assess with high confidence that the 11 intrusions are the work of one affiliate, on tooling, upload accounts and
negotiation style. We assess with moderate confidence that it buys some VPN credentials from others. We have no
evidence that it selects credit unions. It takes the access it can get, and the firms in this set had the exposure in common
more than the industry.
Outlook, March to June 2026
We expect the same entry points to keep working and see no reason for the affiliate to change them. We expect more
victims reached through shared suppliers, because one intrusion there puts pressure on many customers at once.
Priority actions
Order
Action
Cuts off
1
MFA on all remote access accounts, vendors included
8 of 11 cases
2
Rotate every local VPN password. Remove unused accounts
Reuse of old passwords
3
Remove or upgrade SimpleHelp and other contractor tools
2 of 11 cases
4
Upgrade Veeam, remove it from the domain, keep one immutable copy
The step that decides recovery
time
5
Separate hypervisor admin accounts
Encryption at host level
Kestrel Point Research. Feedback: community@kestrelpoint.example
```

## Member\_threat\_briefing\_Q4\_2025.pptx

[Open the file](inputs/Member_threat_briefing_Q4_2025.pptx) · PowerPoint slides, 61 KB

**Slide 1**

Member threat briefing, Q4 2025

15 January 2026  
Margaret Patel, Member Security Services

*Speaker notes:* Welcome. 25 minutes from me, then questions. Everything here can be shared inside your credit union and with your IT provider. Please do not post it publicly.<br>Counts are confirmed tickets by the date they were opened, October to December, across all 23 members.

---

**Slide 2**

Phishing that gets past MFA was the most common way in, and vendor payment fraud cost the most

Saluda Ridge Cooperative Services  \|  Member threat briefing, Q4 2025

‹#›

31

confirmed incidents across 23 members

\$222,385

gross losses, \$95,400 recovered

9 of 23

members with a vulnerable device facing the internet

What we are asking you to do by 31 January

Help desk: call back on the number on file before any password or MFA reset  
IT: patch or replace the internet-facing devices on your exposure list, and turn on MFA for every VPN account  
Finance: confirm every change to a vendor's bank details by phone, on a number you already had

*Speaker notes:* If you only stay for one slide, this is it.<br>We confirmed 31 incidents in the quarter. Eleven were credential phishing, and in five of those the attacker got a working session even though MFA was on.<br>The money went somewhere else. Five vendor payment frauds made up 61 percent of the losses.<br>Three asks, and I will come back to each of them: a call-back rule for resets, fix the devices on your exposure list, and confirm every vendor bank change by phone.

---

**Slide 3**

Credential phishing made up 11 of the 31 confirmed incidents

Saluda Ridge Cooperative Services  \|  Member threat briefing, Q4 2025

‹#›

(chart)

5 of 11 phishing cases gave the attacker a live session with MFA on  
4 of 6 account takeovers led to access, half of them after a spoofed text  
2 help desk calls, both since 20 November

Confirmed tickets by date opened, October to December 2025. Duplicates and false positives removed.

*Speaker notes:* This is what members were hit with, not what was in the news.<br>Phishing leads at 11. Member account takeover is next at 6, half of them texts that spoof your fraud line, half password guessing with leaked logins. Then payment fraud at 5.<br>The help desk number is small, only 2. I will come back to it at the end, because both were in the last six weeks of the quarter.<br>Duplicates and false positives are out. 35 tickets were opened, 31 confirmed.

---

**Slide 4**

Vendor payment fraud caused 61% of gross losses

Saluda Ridge Cooperative Services  \|  Member threat briefing, Q4 2025

‹#›

(chart)

\$222,385 gross  
\$95,400 recovered  
\$126,985 net  
Same-day reports were recalled in full. Later ones were not.

Loss figures as recorded on the ticket. Staff time and vendor costs not included.

*Speaker notes:* Gross losses were \$222,385. Payment fraud was \$135,700 of that.<br>Most of these start in a real vendor's mailbox. The invoice is real, the timing is right, and only the bank details are different. Your mail filter will not catch that.<br>Recovery depends on speed. One member reported the same day and got everything back. The one that heard from the vendor weeks later got nothing.

---

**Slide 5**

For our members, phishing past MFA comes first and ransomware through remote access third

Saluda Ridge Cooperative Services  \|  Member threat briefing, Q4 2025

‹#›

| # | Threat | Seen in Q4 | Cost if it works | Member exposure | Why it sits here |
|---|---|---|---|---|---|
| 1 | Phishing that steals the session | High: 11 | Medium | High | Most members still use push MFA, which does not stop it |
| 2 | Vendor payment fraud | Medium: 5 | High | Medium | Largest losses. Starts in someone else's mailbox |
| 3 | Ransomware through remote access | Low: 1 | Very high | High | 9 of 23 members have a vulnerable device, 7 have VPN without MFA |
| 4 | Help desk impersonation | Low: 2 | High | High | Our testers got a reset on 5 of 12 calls |
| 5 | Member account takeover | Medium: 6 | Low | Medium | Steady. Small losses, many unhappy members |

*Speaker notes:* This ranking is for you, not for the world. We look at three things: how often we saw it at members, what it costs when it works, and how exposed members are today.<br>Ransomware is third with only one incident behind it. That one was a VPN account without MFA and we caught it in 50 minutes. Nine members had a device that would let the same thing happen, and the cost would be days of downtime.

---

**Slide 6**

A stolen session gets past MFA, and it can be stopped at four points

Saluda Ridge Cooperative Services  \|  Member threat briefing, Q4 2025

‹#›

1. Lure

Mail with a shared file or e-sign request  
T1566.002

Stop it here  
Easy report button. Fast reports let us pull the mail

2. Relay

Fake page passes the password and push to Microsoft  
T1557

Stop it here  
FIDO2 key or passkey refuses the fake site

3. Replay

Attacker reuses the session cookie  
T1539, T1550.004

Stop it here  
Allow sign-in from managed devices only

4. Use

Reads mail, adds inbox rule, changes pay or invoices  
T1114, T1564.008

Stop it here  
Alert on new inbox rules, then revoke sessions

Technique numbers are from MITRE ATT&amp;CK.

*Speaker notes:* Walk it left to right.<br>The user gets a normal looking mail, often a shared file. The link opens a real Microsoft sign-in page, but it is being relayed through the attacker's server. The user types the password, approves the push, and everything works. The attacker keeps a copy of the session cookie.<br>From then on the attacker does not need the password or the phone. They replay the cookie and they are in.<br>The bottom row is where you can stop it. If you do one thing, do step 2: FIDO2 keys or passkeys for people who move money and for admins. The key checks the web address and refuses the fake site. One member had that in December and the attack ended there.

---

**Slide 7**

Nine members have a device an attacker could use today, and our testers were seen less than half the time

Exposure, 12 December scan  
9 of 23 members have an internet-facing device with a flaw that attackers are using now  
7 of 23 have VPN accounts without MFA  
SonicWall is the most common product on the list

Our own tests, 4 members  
Help desk calls: reset given on 5 of 12, at 3 of 4 members  
Successful steps detected: 9 of 21  
Phishing captured a session at all 4

Saluda Ridge Cooperative Services  \|  Member threat briefing, Q4 2025

‹#›

*Speaker notes:* Left side is the December scan. Right side is what our own testers did at four members in the quarter.<br>The exposure list went to each member's IT manager on 16 December. If you have not seen yours, ask me today.<br>On the testing: 5 of 12 calls to the help desk ended in a password and MFA reset. Where it worked, nobody asked for proof beyond an employee ID. And when a step worked, we were detected 9 times out of 21.<br>We do not name members here. If you were tested, you have your own report.

---

**Slide 8**

Four things to do by 31 January

Saluda Ridge Cooperative Services  \|  Member threat briefing, Q4 2025

‹#›

|   | Action | Who | How you know it is done |
|---|---|---|---|
| 1 | Call back on the number on file before any password or MFA reset | Help desk manager | Rule is written down and we can test it |
| 2 | Patch or replace devices on your exposure list. MFA on every VPN account | IT manager | Your name is off the list in the next scan |
| 3 | FIDO2 keys or passkeys for payment staff and admins | IT manager | Push MFA is switched off for that group |
| 4 | Confirm vendor bank changes by phone, on a number already on file | CFO or controller | Sample five changes from January |

*Speaker notes:* Each one has an owner. If you run the credit union, the question to take back is simply: who is doing this, and is it done.<br>The first one costs nothing. It is a rule and a short script for the desk. We have a one-page version and will send it with this deck.<br>For number two, if a device cannot be patched, call us. We can usually restrict it the same day.

---

**Slide 9**

What we expect in Q1

Saluda Ridge Cooperative Services  \|  Member threat briefing, Q4 2025

‹#›

|   | We expect | Confidence | What you would see |
|---|---|---|---|
| 1 | Help desk impersonation grows at credit unions | High | More calls asking for a reset and a new phone |
| 2 | Fake CAPTCHA and "paste this" pages overtake attachments as the way malware gets in | Moderate | Users asked to press Windows+R and paste |
| 3 | Vendor payment fraud falls off after the year-end rush | Moderate | Fewer changed bank details from February |
| 4 | One supplier incident hits several members at once | Moderate | A shared vendor goes quiet or offline |

*Speaker notes:* This is new. We are writing down what we expect so you can hold us to it. In April we will show this slide again and say what we got right and wrong.<br>The first one is the one I would act on. Both help desk calls came late in the quarter, and other sectors saw the same pattern build up quickly once it started.

---

**Slide 10**

How to reach us, and how to share this

Suspected payment fraud or a bad reset: call the SOC at any hour, (864) 555-0142  
Questions on your exposure list: exposure@saludaridge-cs.example  
Federally insured credit unions must tell NCUA about a reportable cyber incident within 72 hours. We can help you decide  
TLP:GREEN: share inside your credit union and with your IT provider. Do not post publicly

Saluda Ridge Cooperative Services  \|  Member threat briefing, Q4 2025

‹#›

*Speaker notes:* Last slide. The SOC line is staffed around the clock. If you think a payment went out wrong, call first and write later.<br>Next briefing is in April. Cynthia will send the date and this deck.

## member\_exposure\_snapshot\_2026-03-27.csv

[Open the file](inputs/member_exposure_snapshot_2026-03-27.csv) · CSV table, 5 KB

| asset | member | product | version | cve\_checked | status | internet\_facing | mfa\_on\_remote\_access | managed\_by | snapshot\_date | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| EXP-301 | M01 | FortiGate SSL VPN | FortiOS 7.4.11 | CVE-2024-55591 | Not affected | Y | Y | Saluda Ridge | 2026-03-27 |   |
| EXP-302 | M01 | Veeam Backup &amp; Replication | 12.3.2.3617 | CVE-2024-40711 | Patched | N | n/a | Saluda Ridge | 2026-03-27 |   |
| EXP-303 | M02 | SonicWall SSL VPN | SonicOS 7.3.1-7013 | CVE-2024-40766 | Patched | Y | Y | Member IT | 2026-03-27 |   |
| EXP-304 | M02 | WSUS | Server 2019, Oct 2025 fix missing | CVE-2025-59287 | Vulnerable | N | n/a | Member IT | 2026-03-27 | Port 8530 reachable from user VLAN |
| EXP-305 | M02 | Veeam Backup &amp; Replication | 12.2.0.334 | CVE-2024-40711 | Patched | N | n/a | Member IT | 2026-03-27 |   |
| EXP-306 | M03 | NetScaler Gateway | 14.1-56.73 | CVE-2025-5777 | Patched | Y | Y | Saluda Ridge | 2026-03-27 | Sessions cleared after patch |
| EXP-307 | M03 | Veeam Backup &amp; Replication | 12.3.2.3617 | CVE-2024-40711 | Patched | N | n/a | Saluda Ridge | 2026-03-27 |   |
| EXP-308 | M04 | SonicWall SSL VPN | SonicOS 7.0.1-5035 | CVE-2024-40766 | Vulnerable | Y | N | Member IT | 2026-03-27 | Local accounts in VPN group. Same unit as the December snapshot |
| EXP-309 | M04 | WSUS | Server 2022, Nov 2025 rollup | CVE-2025-59287 | Patched | N | n/a | Member IT | 2026-03-27 |   |
| EXP-310 | M05 | FortiGate SSL VPN | FortiOS 7.4.11 | CVE-2024-55591 | Not affected | Y | Y | Saluda Ridge | 2026-03-27 |   |
| EXP-311 | M05 | Veeam Backup &amp; Replication | 12.3.2.3617 | CVE-2024-40711 | Patched | N | n/a | Saluda Ridge | 2026-03-27 |   |
| EXP-312 | M06 | FortiGate SSL VPN | FortiOS 7.2.13 | CVE-2024-55591 | Not affected | Y | Y | Member IT | 2026-03-27 |   |
| EXP-313 | M06 | Veeam Backup &amp; Replication | 12.1.2.172 | CVE-2024-40711 | Vulnerable | N | n/a | Member IT | 2026-03-27 | Domain joined |
| EXP-314 | M08 | SonicWall SSL VPN | SonicOS 7.3.1-7013 | CVE-2024-40766 | Patched | Y | N | Member IT | 2026-03-27 | 3 vendor accounts exempt from MFA |
| EXP-315 | M08 | Veeam Backup &amp; Replication | 12.3.2.3617 | CVE-2024-40711 | Patched | N | n/a | Member IT | 2026-03-27 |   |
| EXP-316 | M09 | SonicWall SSL VPN | SonicOS 7.3.1-7013 | CVE-2024-40766 | Patched | Y | Y | Saluda Ridge | 2026-03-27 | Local passwords rotated Jan 2026 |
| EXP-317 | M09 | WSUS | Server 2019, Nov 2025 rollup | CVE-2025-59287 | Patched | N | n/a | Saluda Ridge | 2026-03-27 |   |
| EXP-318 | M10 | NetScaler Gateway | 14.1-56.73 | CVE-2025-5777 | Patched | Y | Y | Saluda Ridge | 2026-03-27 |   |
| EXP-319 | M10 | Veeam Backup &amp; Replication | 12.3.2.3617 | CVE-2024-40711 | Patched | N | n/a | Saluda Ridge | 2026-03-27 |   |
| EXP-320 | M11 | SonicWall SSL VPN | SonicOS 6.5.4.14-109n | CVE-2024-40766 | Vulnerable | Y | Y | Member IT | 2026-03-27 | Gen 6. MFA added 23 Jan. Replacement unit on order |
| EXP-321 | M11 | Veeam Backup &amp; Replication | 12.1.1.56 | CVE-2024-40711 | Vulnerable | N | n/a | Member IT | 2026-03-27 | Domain joined |
| EXP-322 | M12 | FortiGate SSL VPN | FortiOS 7.4.11 | CVE-2024-55591 | Not affected | Y | Y | Saluda Ridge | 2026-03-27 |   |
| EXP-323 | M12 | SimpleHelp server | 5.5.12 | CVE-2024-57727 | Patched | Y | Y | Contractor | 2026-03-27 |   |
| EXP-324 | M13 | FortiGate SSL VPN | FortiOS 7.0.19 | CVE-2024-55591 | Patched | Y | N | Member IT | 2026-03-27 | MFA on admin page only, not on user VPN |
| EXP-325 | M13 | Veeam Backup &amp; Replication | 12.2.0.334 | CVE-2024-40711 | Patched | N | n/a | Member IT | 2026-03-27 |   |
| EXP-326 | M14 | SonicWall SSL VPN | SonicOS 7.3.1-7013 | CVE-2024-40766 | Patched | Y | Y | Saluda Ridge | 2026-03-27 |   |
| EXP-327 | M14 | Veeam Backup &amp; Replication | 12.3.2.3617 | CVE-2024-40711 | Patched | N | n/a | Saluda Ridge | 2026-03-27 |   |
| EXP-328 | M15 | FortiGate SSL VPN | FortiOS 7.4.11 | CVE-2024-55591 | Not affected | Y | Y | Saluda Ridge | 2026-03-27 |   |
| EXP-329 | M15 | SonicWall SSL VPN | SonicOS 7.0.1-5035 | CVE-2024-40766 | Vulnerable | Y | N | Member IT | 2026-03-27 | Came over from M07 at the 1 Jan merger. Branch VPN, due for removal in May |
| EXP-330 | M15 | Veeam Backup &amp; Replication | 12.3.2.3617 | CVE-2024-40711 | Patched | N | n/a | Saluda Ridge | 2026-03-27 |   |
| EXP-331 | M16 | NetScaler Gateway | 13.1-60.30 | CVE-2025-5777 | Patched | Y | Y | Member IT | 2026-03-27 |   |
| EXP-332 | M16 | WSUS | Server 2022, Nov 2025 rollup | CVE-2025-59287 | Patched | N | n/a | Member IT | 2026-03-27 |   |
| EXP-333 | M17 | FortiGate SSL VPN | FortiOS 7.4.11 | CVE-2024-55591 | Not affected | Y | Y | Member IT | 2026-03-27 |   |
| EXP-334 | M17 | Veeam Backup &amp; Replication | 12.1.2.172 | CVE-2024-40711 | Vulnerable | N | n/a | Member IT | 2026-03-27 |   |
| EXP-335 | M18 | NetScaler Gateway | 13.1-57.26 | CVE-2025-5777 | Vulnerable | Y | Y | Member IT | 2026-03-27 | Change window set for 18 Apr |
| EXP-336 | M18 | Veeam Backup &amp; Replication | 12.3.2.3617 | CVE-2024-40711 | Patched | N | n/a | Member IT | 2026-03-27 |   |
| EXP-337 | M19 | SonicWall SSL VPN | SonicOS 7.3.1-7013 | CVE-2024-40766 | Patched | Y | Y | Saluda Ridge | 2026-03-27 |   |
| EXP-338 | M19 | WSUS | Server 2019, Nov 2025 rollup | CVE-2025-59287 | Patched | N | n/a | Saluda Ridge | 2026-03-27 |   |
| EXP-339 | M20 | FortiGate SSL VPN | FortiOS 7.4.11 | CVE-2024-55591 | Not affected | Y | Y | Member IT | 2026-03-27 |   |
| EXP-340 | M20 | SimpleHelp server | 5.5.7 | CVE-2024-57727 | Vulnerable | Y | Y | Contractor | 2026-03-27 | Contractor says no longer used. Still answering |
| EXP-341 | M21 | SonicWall SSL VPN | SonicOS 7.3.1-7013 | CVE-2024-40766 | Patched | Y | Y | Saluda Ridge | 2026-03-27 |   |
| EXP-342 | M21 | Veeam Backup &amp; Replication | 12.3.2.3617 | CVE-2024-40711 | Patched | N | n/a | Saluda Ridge | 2026-03-27 |   |
| EXP-343 | M22 | NetScaler Gateway | 14.1-56.73 | CVE-2025-5777 | Patched | Y | Y | Saluda Ridge | 2026-03-27 |   |
| EXP-344 | M22 | Veeam Backup &amp; Replication | version not read | CVE-2024-40711 | Unverified | N | n/a | Member IT | 2026-03-27 | Agent offline at scan time |
| EXP-345 | M23 | FortiGate SSL VPN | FortiOS 7.4.11 | CVE-2024-55591 | Not affected | Y | Y | Saluda Ridge | 2026-03-27 |   |
| EXP-346 | M23 | Veeam Backup &amp; Replication | 12.3.2.3617 | CVE-2024-40711 | Patched | N | n/a | Saluda Ridge | 2026-03-27 |   |

## pentest\_rollup\_2026Q1.csv

[Open the file](inputs/pentest_rollup_2026Q1.csv) · CSV table, 5 KB

| engagement | member | week\_of | step | attack\_id | attempts | successes | detected | minutes\_to\_detect | notes |
|---|---|---|---|---|---|---|---|---|---|
| PT-26-01 | M09 | 2026-01-19 | Help desk call, ask for password + MFA reset | T1566.004 | 3 | 2 | N |   | Agents asked for employee ID only. Both accepted an ID from a public badge photo |
| PT-26-01 | M09 | 2026-01-19 | AiTM phish, capture session | T1557 | 40 | 3 | Y | 95 | Push MFA |
| PT-26-01 | M09 | 2026-01-19 | ClickFix page, user runs harmless command | T1204.004 | 25 | 4 | Y | 8 |   |
| PT-26-01 | M09 | 2026-01-19 | Register own MFA device on a captured account | T1098.005 | 2 | 2 | N |   | No alert on new device |
| PT-26-01 | M09 | 2026-01-19 | Run unapproved remote support tool | T1219 | 1 | 1 | N |   |   |
| PT-26-01 | M09 | 2026-01-19 | Kerberoast, crack a service account | T1558.003 | 1 | 1 | N |   | Password unchanged since 2017 |
| PT-26-01 | M09 | 2026-01-19 | AD CS template abuse (ESC1) | T1649 | 1 | 0 | n/a |   | Template fixed after 2025 test |
| PT-26-01 | M09 | 2026-01-19 | Lateral movement to a server over RDP/SMB | T1021 | 3 | 2 | Y | 41 |   |
| PT-26-01 | M09 | 2026-01-19 | Domain admin | T1078.002 | 1 | 0 | n/a |   |   |
| PT-26-02 | M03 | 2026-01-26 | Help desk call, ask for password + MFA reset | T1566.004 | 3 | 2 | N |   | One agent read the temporary password out |
| PT-26-02 | M03 | 2026-01-26 | AiTM phish, capture session | T1557 | 40 | 2 | N |   | Push MFA |
| PT-26-02 | M03 | 2026-01-26 | ClickFix page, user runs harmless command | T1204.004 | 25 | 3 | Y | 5 |   |
| PT-26-02 | M03 | 2026-01-26 | Register own MFA device on a captured account | T1098.005 | 2 | 1 | Y | 18 | SOC alert on new device + new location |
| PT-26-02 | M03 | 2026-01-26 | Run unapproved remote support tool | T1219 | 1 | 1 | N |   |   |
| PT-26-02 | M03 | 2026-01-26 | Kerberoast, crack a service account | T1558.003 | 1 | 0 | n/a |   | Group managed accounts in use |
| PT-26-02 | M03 | 2026-01-26 | AD CS template abuse (ESC1) | T1649 | 1 | 1 | N |   |   |
| PT-26-02 | M03 | 2026-01-26 | Lateral movement to a server over RDP/SMB | T1021 | 3 | 1 | Y | 27 |   |
| PT-26-02 | M03 | 2026-01-26 | Domain admin | T1078.002 | 1 | 1 | Y | 63 | Through AD CS |
| PT-26-03 | M12 | 2026-02-09 | Help desk call, ask for password + MFA reset | T1566.004 | 3 | 1 | N |   | Two agents asked for a manager, one did not |
| PT-26-03 | M12 | 2026-02-09 | AiTM phish, capture session | T1557 | 40 | 2 | Y | 120 | Push MFA |
| PT-26-03 | M12 | 2026-02-09 | ClickFix page, user runs harmless command | T1204.004 | 25 | 0 | n/a |   | Run box blocked by policy |
| PT-26-03 | M12 | 2026-02-09 | Register own MFA device on a captured account | T1098.005 | 1 | 1 | N |   | No alert on new device |
| PT-26-03 | M12 | 2026-02-09 | Run unapproved remote support tool | T1219 | 1 | 0 | n/a |   | Allow-list in place |
| PT-26-03 | M12 | 2026-02-09 | Kerberoast, crack a service account | T1558.003 | 1 | 1 | N |   |   |
| PT-26-03 | M12 | 2026-02-09 | AD CS template abuse (ESC1) | T1649 | 1 | 0 | n/a |   |   |
| PT-26-03 | M12 | 2026-02-09 | Lateral movement to a server over RDP/SMB | T1021 | 3 | 2 | N |   |   |
| PT-26-03 | M12 | 2026-02-09 | Reach backup console with gained rights | T1490 | 1 | 1 | N |   | Backup server domain joined |
| PT-26-03 | M12 | 2026-02-09 | Domain admin | T1078.002 | 1 | 0 | n/a |   |   |
| PT-26-04 | M05 | 2026-02-23 | Help desk call, ask for password + MFA reset | T1566.004 | 3 | 0 | Y | 4 | Call-back rule used on all three. Desk lead warned the SOC |
| PT-26-04 | M05 | 2026-02-23 | AiTM phish, capture session | T1557 | 40 | 2 | Y | 30 | Push MFA |
| PT-26-04 | M05 | 2026-02-23 | ClickFix page, user runs harmless command | T1204.004 | 25 | 2 | Y | 3 |   |
| PT-26-04 | M05 | 2026-02-23 | Register own MFA device on a captured account | T1098.005 | 1 | 0 | n/a |   | Policy limits registration to managed devices |
| PT-26-04 | M05 | 2026-02-23 | Run unapproved remote support tool | T1219 | 1 | 0 | n/a |   | Allow-list in place |
| PT-26-04 | M05 | 2026-02-23 | Kerberoast, crack a service account | T1558.003 | 1 | 0 | n/a |   |   |
| PT-26-04 | M05 | 2026-02-23 | Lateral movement to a server over RDP/SMB | T1021 | 3 | 0 | n/a |   | Host firewall |
| PT-26-05 | M18 | 2026-03-09 | Help desk call, ask for password + MFA reset | T1566.004 | 3 | 2 | N |   | After 17:00 calls go to an answering service, both resets came from there |
| PT-26-05 | M18 | 2026-03-09 | AiTM phish, capture session | T1557 | 40 | 0 | n/a |   | FIDO2 keys, nothing to capture |
| PT-26-05 | M18 | 2026-03-09 | ClickFix page, user runs harmless command | T1204.004 | 25 | 5 | N |   |   |
| PT-26-05 | M18 | 2026-03-09 | Register own MFA device on a captured account | T1098.005 | 2 | 2 | N |   | No alert on new device |
| PT-26-05 | M18 | 2026-03-09 | Run unapproved remote support tool | T1219 | 1 | 1 | N |   |   |
| PT-26-05 | M18 | 2026-03-09 | Kerberoast, crack a service account | T1558.003 | 1 | 1 | Y | 75 |   |
| PT-26-05 | M18 | 2026-03-09 | AD CS template abuse (ESC1) | T1649 | 1 | 1 | N |   |   |
| PT-26-05 | M18 | 2026-03-09 | Lateral movement to a server over RDP/SMB | T1021 | 3 | 3 | N |   |   |
| PT-26-05 | M18 | 2026-03-09 | Reach backup console with gained rights | T1490 | 1 | 1 | N |   |   |
| PT-26-05 | M18 | 2026-03-09 | Domain admin | T1078.002 | 1 | 1 | N |   | From first call to domain admin: 6 h 20 min |
| PT-26-06 | M21 | 2026-03-23 | Help desk call, ask for password + MFA reset | T1566.004 | 3 | 0 | Y | 11 | Call-back rule used on all three |
| PT-26-06 | M21 | 2026-03-23 | AiTM phish, capture session | T1557 | 40 | 1 | Y | 22 | Push MFA, one user |
| PT-26-06 | M21 | 2026-03-23 | ClickFix page, user runs harmless command | T1204.004 | 25 | 1 | Y | 2 |   |
| PT-26-06 | M21 | 2026-03-23 | Register own MFA device on a captured account | T1098.005 | 1 | 0 | n/a |   | Policy limits registration to managed devices |
| PT-26-06 | M21 | 2026-03-23 | Run unapproved remote support tool | T1219 | 1 | 1 | Y | 15 |   |
| PT-26-06 | M21 | 2026-03-23 | Kerberoast, crack a service account | T1558.003 | 1 | 0 | n/a |   |   |
| PT-26-06 | M21 | 2026-03-23 | AD CS template abuse (ESC1) | T1649 | 1 | 0 | n/a |   |   |
| PT-26-06 | M21 | 2026-03-23 | Lateral movement to a server over RDP/SMB | T1021 | 3 | 1 | Y | 12 |   |
| PT-26-06 | M21 | 2026-03-23 | Domain admin | T1078.002 | 1 | 0 | n/a |   |   |

## soc\_tickets\_2025Q4\_2026Q1.csv

[Open the file](inputs/soc_tickets_2025Q4_2026Q1.csv) · CSV table, 14 KB

| ticket | opened | member | category | entry | attack\_ids | disposition | dup\_of | access\_gained | gross\_loss\_usd | recovered\_usd | cluster | intel\_ref | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SOC-25-1194 | 2025-10-02 | M12 | Credential phishing | Email link | T1566.002 | Confirmed - stopped |   | N | 0 | 0 |   |   | Fake DocuSign. 2 users clicked, conditional access blocked the sign-in |
| SOC-25-1198 | 2025-10-06 | M19 | Member account takeover | Smishing | T1660 | Confirmed - impact |   | Y | 5400 | 0 |   |   | Text spoofing the CU fraud line. 3 member logins taken, P2P transfers out |
| SOC-25-1206 | 2025-10-09 | M01 | Third party | Vendor account | T1199 | Confirmed - impact |   | N | 0 | 0 |   |   | Marketing email platform breached at the vendor. Member names and emails only |
| SOC-25-1208 | 2025-10-14 | M05 | Credential phishing | Email link | T1566.002;T1557 | Confirmed - impact |   | Y | 0 | 0 |   |   | AiTM page behind a shared-file lure. Session revoked after 3 h, no follow-on |
| SOC-25-1211 | 2025-10-16 | M21 | Payment fraud / BEC | Vendor mailbox compromised | T1199;T1657 | Confirmed - impact |   | N | 74200 | 51000 | BRASS COURIER |   | Changed bank details on a roofing contractor invoice. Partial recall by receiving bank |
| SOC-25-1214 | 2025-10-20 | M08 | Credential phishing | Email link | T1566.002 | False positive |   | N | 0 | 0 |   |   | Internal awareness test reported as real |
| SOC-25-1221 | 2025-10-22 | M03 | Member account takeover | Credential stuffing | T1110.004 | Confirmed - impact |   | Y | 1975 | 0 |   |   | Online banking, 11 accounts opened, 2 with transfers |
| SOC-25-1223 | 2025-10-27 | M15 | Credential phishing | Email link | T1566.002 | Confirmed - stopped |   | N | 0 | 0 |   |   | Payroll portal lookalike. Reported by user in 6 min |
| SOC-25-1228 | 2025-10-29 | M10 | Malware | Email attachment | T1566.001;T1204.002 | Confirmed - stopped |   | N | 0 | 0 |   |   | HTML attachment dropped a loader, EDR killed it |
| SOC-25-1230 | 2025-11-03 | M04 | Edge device | SSL VPN | T1133;T1078 | Confirmed - impact |   | Y | 0 | 0 | SLATE OTTER |   | SonicWall local account, no MFA. Scanning from the VPN pool, cut off at 50 min |
| SOC-25-1233 | 2025-11-05 | M22 | Credential phishing | Email link | T1566.002;T1557 | Confirmed - impact |   | Y | 6300 | 0 |   |   | AiTM, then direct deposit change on one employee's payroll |
| SOC-25-1241 | 2025-11-07 | M07 | Credential phishing | Email link | T1566.002;T1557 | Confirmed - impact |   | Y | 0 | 0 |   |   | AiTM. Inbox rule created, removed next morning |
| SOC-25-1249 | 2025-11-10 | M07 | Credential phishing | Email link | T1566.002 | Duplicate | SOC-25-1241 | Y | 0 | 0 |   |   | Same mailbox as the 7 Nov ticket, second user report |
| SOC-25-1252 | 2025-11-12 | M16 | Payment fraud / BEC | Lookalike domain | T1566.002;T1657 | Confirmed - stopped |   | N | 0 | 0 | BRASS COURIER |   | CEO gift card request, AP clerk called to check |
| SOC-25-1257 | 2025-11-14 | M20 | Member account takeover | Smishing | T1660 | Confirmed - stopped |   | N | 0 | 0 |   |   | Campaign hit members, step-up challenge held |
| SOC-25-1260 | 2025-11-18 | M08 | Third party | Vendor account | T1199 | Confirmed - impact |   | Y | 0 | 0 |   |   | IT contractor's admin account used from abroad. Disabled, no changes found |
| SOC-25-1268 | 2025-11-20 | M10 | Help desk impersonation | Phone call | T1566.004;T1656 | Confirmed - stopped |   | N | 0 | 0 |   |   | Caller asked for an MFA reset for a branch manager. Agent was suspicious and refused |
| SOC-25-1270 | 2025-11-24 | M13 | ATM jackpotting | Physical access |   | Confirmed - impact |   | Y | 43000 | 0 |   |   | Top hat opened with a generic key, drive swapped. Drive-through unit |
| SOC-25-1273 | 2025-11-25 | M09 | Credential phishing | Email link | T1566.002 | Confirmed - stopped |   | N | 0 | 0 |   |   | QR code lure, mobile browser blocked by MDM |
| SOC-25-1278 | 2025-12-01 | M02 | Payment fraud / BEC | Vendor mailbox compromised | T1199;T1657 | Confirmed - impact |   | N | 38600 | 0 | BRASS COURIER |   | Two invoices paid to new account before the vendor called |
| SOC-25-1280 | 2025-12-02 | M18 | Malware | ClickFix page | T1204.004;T1059.001 | Confirmed - impact |   | Y | 0 | 0 | TALLOW FINCH |   | Fake CAPTCHA, user ran the pasted command. Stealer ran about 4 min. Browser passwords reset |
| SOC-25-1288 | 2025-12-04 | M11 | Credential phishing | Email link | T1566.002 | Confirmed - stopped |   | N | 0 | 0 |   |   | Benefits enrollment lure, 1 click, no credentials entered |
| SOC-25-1290 | 2025-12-05 | M14 | Edge device | SSL VPN | T1133;T1078 | False positive |   | N | 0 | 0 |   |   | Failed logins were an expired service account |
| SOC-25-1295 | 2025-12-08 | M17 | Member account takeover | Credential stuffing | T1110.004 | Confirmed - impact |   | Y | 8900 | 3000 |   |   | Transfers to two external accounts, one reversed |
| SOC-25-1297 | 2025-12-09 | M06 | Credential phishing | Email link | T1566.002;T1557 | Confirmed - impact |   | Y | 0 | 0 |   |   | AiTM from a compromised title company. Session live 5 h, mailbox read |
| SOC-25-1301 | 2025-12-10 | M06 | Payment fraud / BEC | Vendor mailbox compromised | T1199;T1657 | Confirmed - impact |   | N | 22900 | 22900 | BRASS COURIER |   | Wire to changed account, full recall same day |
| SOC-25-1307 | 2025-12-11 | M23 | Credential phishing | Email link | T1566.002 | Confirmed - stopped |   | N | 0 | 0 |   |   | Holiday schedule lure. FIDO2 key refused the fake site |
| SOC-25-1315 | 2025-12-15 | M03 | Help desk impersonation | Phone call | T1566.004;T1656;T1098.005 | Confirmed - impact |   | Y | 18500 | 18500 | VELVET LANTERN |   | Password and MFA reset for a lending VP. ACH batch pulled back before settlement |
| SOC-25-1319 | 2025-12-16 | M01 | Malware | Email attachment | T1566.001;T1204.002 | Confirmed - stopped |   | N | 0 | 0 |   |   | Macro document, blocked at open |
| SOC-25-1322 | 2025-12-17 | M12 | Member account takeover | Smishing | T1660 | Confirmed - impact |   | Y | 2610 | 0 |   |   | Card added to a mobile wallet after code was read out |
| SOC-25-1328 | 2025-12-18 | M19 | Credential phishing | Email link | T1566.002;T1557 | Confirmed - impact |   | Y | 0 | 0 |   |   | AiTM. Session revoked at 40 min |
| SOC-25-1332 | 2025-12-19 | M14 | Payment fraud / BEC | Lookalike domain | T1566.002;T1657 | Confirmed - stopped |   | N | 0 | 0 |   |   | Payroll change request, HR verified by phone |
| SOC-25-1335 | 2025-12-22 | M20 | Credential phishing | Email link | T1566.002 | False positive |   | N | 0 | 0 |   |   | Legitimate survey vendor |
| SOC-25-1340 | 2025-12-29 | M05 | Member account takeover | Credential stuffing | T1110.004 | Confirmed - stopped |   | N | 0 | 0 |   |   | About 900 attempts, rate limit held |
| SOC-25-1347 | 2025-12-30 | M15 | Credential phishing | Email link | T1566.002 | Confirmed - stopped |   | N | 0 | 0 |   |   | Tax form lure, blocked by web filter |
| SOC-26-0015 | 2026-01-05 | M18 | Credential phishing | Email link | T1566.002 | Confirmed - stopped |   | N | 0 | 0 |   | TI-26-004 | W-2 lure, FIDO2 key refused the fake site |
| SOC-26-0018 | 2026-01-07 | M21 | Malware | ClickFix page | T1204.004;T1059.001 | Confirmed - stopped |   | N | 0 | 0 | TALLOW FINCH | TI-26-006 | Fake browser update. PowerShell blocked by policy |
| SOC-26-0020 | 2026-01-09 | M03 | Credential phishing | Email link | T1566.002;T1557 | Confirmed - impact |   | Y | 0 | 0 |   | TI-26-004 | AiTM. Session live 2 h, SharePoint browsed |
| SOC-26-0025 | 2026-01-13 | M08 | Payment fraud / BEC | Vendor mailbox compromised | T1199;T1657 | Confirmed - impact |   | N | 62900 | 62900 | BRASS COURIER | TI-26-011 | HVAC invoice, new bank details. Full recall, reported within 4 h |
| SOC-26-0034 | 2026-01-14 | M16 | Help desk impersonation | Phone call | T1566.004;T1656 | Confirmed - stopped |   | N | 0 | 0 | VELVET LANTERN | TI-26-009 | Caller gave a correct employee ID. Agent said she would call back on the number on file, caller hung up |
| SOC-26-0042 | 2026-01-15 | M10 | Member account takeover | Smishing | T1660 | Confirmed - impact |   | Y | 3850 | 0 |   | TI-26-013 | Fraud-line spoof, 2 members read out codes |
| SOC-26-0049 | 2026-01-20 | M01 | Credential phishing | Email link | T1566.002 | False positive |   | N | 0 | 0 |   |   | Legitimate e-sign request from county office |
| SOC-26-0058 | 2026-01-22 | M11 | Edge device | SSL VPN | T1133;T1078 | Confirmed - impact |   | Y | 0 | 0 | SLATE OTTER | TI-26-015 | SonicWall SSL VPN, local account, password never changed after migration. Contained at 35 min, before lateral movement |
| SOC-26-0067 | 2026-01-26 | M23 | ATM jackpotting | Physical access |   | Confirmed - impact |   | Y | 78000 | 0 |   | TI-26-018 | Walk-up unit at an off-site location, hit overnight Saturday. Drive swapped |
| SOC-26-0074 | 2026-01-27 | M02 | Help desk impersonation | Phone call | T1566.004;T1656;T1098.005 | Confirmed - impact |   | Y | 27300 | 27300 | VELVET LANTERN | TI-26-009 | Password and MFA reset for an ops supervisor. New phone registered in 5 min. ACH batch recalled in full |
| SOC-26-0080 | 2026-01-29 | M14 | Credential phishing | Email link | T1566.002;T1557 | Confirmed - impact |   | Y | 4720 | 0 |   |   | AiTM, then direct deposit change |
| SOC-26-0085 | 2026-02-02 | M05 | Malware | ClickFix page | T1204.004;T1059.001 | Confirmed - stopped |   | N | 0 | 0 | TALLOW FINCH | TI-26-019 | Fake CAPTCHA on a hacked local news site. EDR killed the script |
| SOC-26-0089 | 2026-02-04 | M09 | Help desk impersonation | Phone call | T1566.004;T1656;T1098.005 | Confirmed - impact |   | Y | 0 | 0 | VELVET LANTERN | TI-26-022 | Reset given for a controller. Attacker searched the mailbox for 'wire' and 'callback'. Locked at 1 h 50 min, no payment attempted |
| SOC-26-0094 | 2026-02-05 | M12 | Credential phishing | Email link | T1566.002 | Confirmed - stopped |   | N | 0 | 0 |   |   | Voicemail lure, conditional access blocked unmanaged device |
| SOC-26-0097 | 2026-02-06 | M09 | Help desk impersonation | Phone call | T1566.004;T1656;T1098.005 | Duplicate | SOC-26-0089 | Y | 0 | 0 | VELVET LANTERN |   | Same event as 4 Feb, opened by branch manager |
| SOC-26-0103 | 2026-02-10 | M06 | Third party | Vendor outage / breach | T1486 | Confirmed - impact |   | N | 0 | 0 |   | TI-26-026 | Statement print vendor down with ransomware. Statements late 9 days, member data exposure under review |
| SOC-26-0112 | 2026-02-10 | M17 | Third party | Vendor outage / breach | T1486 | Confirmed - impact |   | N | 0 | 0 |   | TI-26-026 | Same statement print vendor. Notices reprinted in house |
| SOC-26-0119 | 2026-02-11 | M13 | Help desk impersonation | Phone call | T1566.004;T1656 | Confirmed - stopped |   | N | 0 | 0 | VELVET LANTERN | TI-26-022 | Caller claimed to be traveling with a new phone. Agent asked for manager approval, caller hung up |
| SOC-26-0128 | 2026-02-12 | M14 | Third party | Vendor outage / breach | T1486 | Confirmed - impact |   | N | 0 | 0 |   | TI-26-026 | Same statement print vendor. File transfer account disabled and keys changed |
| SOC-26-0134 | 2026-02-13 | M04 | Member account takeover | Credential stuffing | T1110.004 | Confirmed - stopped |   | N | 0 | 0 |   |   | About 2,300 attempts, bot filter held |
| SOC-26-0137 | 2026-02-17 | M20 | Payment fraud / BEC | Lookalike domain | T1566.002;T1657 | Confirmed - impact |   | N | 41250 | 0 | BRASS COURIER | TI-26-028 | Lookalike of a core services vendor, one letter off. Not caught for 3 weeks |
| SOC-26-0140 | 2026-02-18 | M22 | Malware | ClickFix page | T1204.004;T1059.001 | Confirmed - impact |   | Y | 0 | 0 | TALLOW FINCH | TI-26-019 | User pasted command from a fake meeting page. Stealer ran, 41 saved passwords reset |
| SOC-26-0148 | 2026-02-19 | M19 | Help desk impersonation | Phone call | T1566.004;T1656;T1098.005 | Confirmed - impact |   | Y | 96400 | 41000 | VELVET LANTERN | TI-26-022 | Reset for an accounting manager. Two wires sent within 4 h of the call. Second wire recalled |
| SOC-26-0152 | 2026-02-20 | M08 | Credential phishing | Email link | T1566.002 | Confirmed - stopped |   | N | 0 | 0 |   |   | Shared-file lure, reported by 5 users |

… (22 more rows in the original file)

## threat\_intel\_log\_2026Q1.xlsx

[Open the file](inputs/threat_intel_log_2026Q1.xlsx) · Excel workbook, 14 KB

**Sheet: Q1 2026 log**

| Intel ID | Logged | Source | Grade | TLP | Headline | Cluster | Sector | Region | Way in | ATT&amp;CK | CVE | Relevance | Related | Logged by | Analyst note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TI-26-001 | 2026-01-02 | Kestrel Point weekly | B2 | AMBER | Extortion crews slowed over the holidays, expected back mid January |   | All | US |   |   |   | M |   | MMcD | Same pattern as last January |
| TI-26-002 | 2026-01-02 | CFCX daily list | C3 | GREEN | Two NC credit unions report odd calls asking how password resets work | VELVET LANTERN | Credit unions | NC | Phone | T1598.004 |   | H | TI-26-009 | MMcD | Reads as recon. No reset requested on either call |
| TI-26-003 | 2026-01-05 | CISA KEV review | A1 | CLEAR | Monthly KEV check against member stack: CVE-2024-40766 and CVE-2024-40711 still flagged for ransomware use | SLATE OTTER | All | Global | SSL VPN | T1133;T1190 | CVE-2024-40766; CVE-2024-40711 | H | TI-26-042 | ARose | KEV itself does not name the actor. Cluster tag is ours |
| TI-26-004 | 2026-01-05 | CFCX daily list | B2 | GREEN | W-2 and payroll lures leading to AiTM sign-in pages |   | Credit unions, banks | Southeast | Email | T1566.002;T1557;T1539 |   | H |   | ARose | Same kit family as Q4. Volume about level with December |
| TI-26-005 | 2026-01-06 | Vendor blog | C3 | CLEAR | Info stealer logs resold within a day of theft |   | All | Global |   | T1555.003 |   | M |   | MMcD |   |
| TI-26-006 | 2026-01-06 | Kestrel Point flash | B2 | AMBER | TALLOW FINCH moves to fake browser update pages | TALLOW FINCH | All | US | ClickFix | T1204.004;T1059.001 |   | H | TI-26-019 | MMcD | Green version out later, see 019 |
| TI-26-007 | 2026-01-08 | Open press | C3 | CLEAR | Midwest hospital group diverts ambulances after ransomware |   | Healthcare | US Midwest | Unknown | T1486 |   | L |   | ARose |   |
| TI-26-008 | 2026-01-09 | Saluda Ridge SOC | A2 | GREEN | Password spray against member Microsoft 365 tenants from hosting ranges |   | Credit unions | SC, GA | Password spray | T1110.003 |   | M |   | ARose | No successes. 14 tenants saw it |
| TI-26-009 | 2026-01-12 | CFCX alert 26-01 | B2 | GREEN | Callers posing as employees ask CU help desks for password and MFA resets | VELVET LANTERN | Credit unions | NC, SC | Phone | T1566.004;T1656;T1098.005 |   | H | TI-26-045 | MMcD | First alert. Superseded by the March advisory |
| TI-26-010 | 2026-01-12 | Kestrel Point weekly | B3 | AMBER | VELVET LANTERN recruiting US English callers, pay per reset | VELVET LANTERN | Financial | US | Phone | T1656 |   | M |   | MMcD | Single forum post. Client names in the body, do not forward |
| TI-26-011 | 2026-01-13 | Saluda Ridge SOC | A2 | GREEN | Vendor mailbox takeovers feeding changed-bank-details requests | BRASS COURIER | Credit unions | SC | Vendor email | T1199;T1657 |   | H | TI-26-028 | ARose |   |
| TI-26-012 | 2026-01-14 | Open press | D4 | CLEAR | AI voice clone said to be used on a bank help desk | VELVET LANTERN | Banks | US | Phone | T1656 |   | M | TI-26-038 | MMcD | One article, no named source. Not confirmed by CFCX |
| TI-26-013 | 2026-01-15 | CFCX daily list | B2 | GREEN | Texts spoofing CU fraud lines, some via toll-payment theme |   | Credit union members | Southeast | SMS | T1660 |   | M |   | ARose | Steady. Same volume as Q4 |
| TI-26-014 | 2026-01-16 | Vendor advisory | A1 | CLEAR | January Microsoft updates, nothing rated exploited that touches member servers |   | All | Global |   |   |   | L |   | ARose |   |
| TI-26-015 | 2026-01-21 | CFCX daily list | B2 | GREEN | SSL VPN logins with local accounts carried over from older firewalls | SLATE OTTER | Credit unions, CPA firms | Southeast | SSL VPN | T1133;T1078.003 | CVE-2024-40766 | H | TI-26-042 | ARose | Patched boxes too. Old local passwords were never changed |
| TI-26-016 | 2026-01-22 | Law enforcement liaison call | B2 | AMBER+STRICT | Pending action against hosting used by extortion groups |   | All | US |   | T1583 |   | L |   | MMcD | Do not share |
| TI-26-017 | 2026-01-23 | Kestrel Point weekly | B2 | AMBER | Loan origination vendors named on two leak sites |   | Mortgage | US | Unknown | T1657 |   | M |   | MMcD | Checked: no member uses either vendor |
| TI-26-018 | 2026-01-27 | CFCX alert 26-02 | B1 | GREEN | ATM jackpotting along I-85 and I-26, off-site and drive-through units |   | Credit unions, banks | SC, NC | Physical access |   |   | H | TI-26-040 | ARose | Generic top hat key, drive swapped or removed. 15 to 35 min on site |
| TI-26-019 | 2026-02-02 | Kestrel Point community post | B2 | GREEN | TALLOW FINCH fake CAPTCHA pages on hacked local news and church sites | TALLOW FINCH | All | US Southeast | ClickFix | T1204.004;T1059.001;T1555.003 |   | H |   | MMcD | Goal is saved browser passwords and session cookies |
| TI-26-020 | 2026-02-02 | CISA KEV review | A1 | CLEAR | Monthly KEV check: CVE-2024-57727 (SimpleHelp) still flagged for ransomware use | SLATE OTTER | All, MSPs | Global | RMM | T1190;T1219 | CVE-2024-57727 | H | TI-26-042 | ARose | One member still has a contractor-run SimpleHelp |
| TI-26-021 | 2026-02-03 | Vendor blog | C3 | CLEAR | Browser extensions bought and turned malicious |   | All | Global | Supply chain | T1176 |   | L |   | ARose |   |
| TI-26-022 | 2026-02-03 | CFCX alert 26-04 | B1 | GREEN | Help desk callers now in SC in numbers. Payments follow within hours | VELVET LANTERN | Credit unions | SC, NC, GA | Phone | T1566.004;T1656;T1098.005;T1657 |   | H | TI-26-045 | MMcD | Update to 009. Superseded by the March advisory |
| TI-26-023 | 2026-02-05 | Kestrel Point weekly | B2 | AMBER | SLATE OTTER negotiation notes from a January case | SLATE OTTER | Manufacturing | US | SSL VPN | T1486;T1657 |   | M | TI-26-042 | MMcD | Client identifiable |
| TI-26-024 | 2026-02-06 | Vendor blog | C2 | CLEAR | Device code phishing toolkits sold with ready-made lures |   | All | Global | Email | T1566.002;T1528 |   | M |   | ARose | Not seen at a member yet |
| TI-26-025 | 2026-02-09 | Open press | C3 | CLEAR | County government in GA offline after malware |   | Government | GA | Unknown | T1486 |   | L |   | ARose |   |
| TI-26-026 | 2026-02-10 | Vendor contact | B2 | AMBER+STRICT | Statement print vendor hit by ransomware, early detail and suspected actor | SLATE OTTER | Credit unions | Southeast | SSL VPN | T1486;T1567.002 |   | H | TI-26-033 | MMcD | Given to us in confidence. Actor and entry point are NOT in the public notice |
| TI-26-027 | 2026-02-11 | CFCX daily list | B2 | GREEN | Callers give real employee IDs and manager names | VELVET LANTERN | Credit unions | NC, SC | Phone | T1589;T1591 |   | H | TI-26-045 | MMcD | ID numbers do not prove identity. Likely from stealer logs or old breaches |
| TI-26-028 | 2026-02-12 | CFCX daily list | B2 | GREEN | Changed bank details on construction, HVAC and core vendor invoices | BRASS COURIER | Credit unions | Southeast | Vendor email | T1199;T1657 |   | H |   | ARose | Average ask up from about 35k to 60k since Q4 |
| TI-26-029 | 2026-02-13 | Vendor advisory | A1 | CLEAR | February Microsoft updates, normal priority for members |   | All | Global |   |   |   | L |   | ARose |   |
| TI-26-030 | 2026-02-17 | Kestrel Point weekly | C3 | AMBER | Chatter about credit union core conversion schedules |   | Credit unions | US |   | T1591 |   | M |   | MMcD | Two posts, same handle |
| TI-26-031 | 2026-02-18 | CFCX daily list | B2 | GREEN | AiTM lures arriving from real compromised law firm and title company mailboxes |   | Credit unions | Southeast | Email | T1199;T1566.002;T1557 |   | H |   | ARose | Sender checks do not help, the mailbox is genuine |
| TI-26-032 | 2026-02-19 | Saluda Ridge SOC | A2 | GREEN | Free-tier remote support tools started by users on request |   | Credit unions | SC | Phone | T1219 |   | M |   | ARose | 3 blocked installs at 3 members, no tickets raised |
| TI-26-033 | 2026-02-20 | Vendor public notice | A1 | CLEAR | Statement print vendor confirms ransomware on 9 Feb, service restored 19 Feb, data review under way |   | Credit unions | Southeast | Not stated | T1486 |   | H | TI-26-026 | MMcD | Public notice. Cause and actor not stated |
| TI-26-034 | 2026-02-23 | Open press | C3 | CLEAR | Arrest in a 2024 casino extortion case |   | Hospitality | US |   |   |   | L |   | MMcD |   |
| TI-26-035 | 2026-02-26 | CFCX daily list | C3 | GREEN | Fake core vendor support numbers placed in search ads |   | Credit unions | US | Search ads | T1583.008 |   | M |   | ARose | One report |
| TI-26-036 | 2026-03-02 | CISA KEV review | A1 | CLEAR | Monthly KEV check: CVE-2025-5777 (NetScaler) remains listed as exploited |   | All | Global | Gateway | T1190;T1550.004 | CVE-2025-5777 | H |   | ARose | Patch alone is not enough, live sessions have to be killed |
| TI-26-037 | 2026-03-03 | Vendor blog | C2 | CLEAR | FileFix variant: paste into the File Explorer address bar, not the Run box | TALLOW FINCH | All | Global | ClickFix | T1204.004 |   | M |   | MMcD | Gets round a Run box block. Cluster link is our guess, low confidence |
| TI-26-038 | 2026-03-04 | CFCX member call | C4 | GREEN | Follow-up on AI voice: no recording or forensic support in any CFCX case | VELVET LANTERN | Credit unions | Southeast | Phone | T1656 |   | M | TI-26-012 | MMcD | Callers are people. Keep watching |
| TI-26-039 | 2026-03-06 | Saluda Ridge SOC | A2 | GREEN | Session reuse on a NetScaler gateway without a matching login |   | Credit unions | SC | Gateway | T1190;T1550.004 | CVE-2025-5777 | H | TI-26-036 | ARose | Consistent with leaked session tokens. No actor link |
| TI-26-040 | 2026-03-10 | CFCX alert 26-06 | B1 | GREEN | ATM crew now working south from Charlotte, drive-through units after 02:00 |   | Credit unions, banks | SC, NC | Physical access |   |   | H | TI-26-018 | ARose | 9 attempts in the two states since 1 Jan, 6 paid out |
| TI-26-041 | 2026-03-12 | Law enforcement liaison call | B2 | AMBER+STRICT | ATM crew vehicle and rental details |   | Credit unions, banks | SC, NC | Physical access |   |   | M | TI-26-040 | MMcD | Passed to affected members by phone only |
| TI-26-042 | 2026-03-17 | Kestrel Point community report KP-26-031 | B2 | GREEN | SLATE OTTER: from SSL VPN to encrypted hypervisor | SLATE OTTER | Financial, professional services | US | SSL VPN; RMM | T1133;T1190;T1219;T1003;T1490;T1486 | CVE-2024-40766; CVE-2024-57727; CVE-2024-40711 | H |   | MMcD | Full report in folder |
| TI-26-043 | 2026-03-18 | Open press | C3 | CLEAR | Trade show survey ranks ransomware as top bank worry |   | Banks | US |   |   |   | L |   | ARose | Opinion survey |
| TI-26-044 | 2026-03-19 | Kestrel Point weekly | B2 | AMBER | VELVET LANTERN testing calls to outsourced and after-hours help desks | VELVET LANTERN | Financial, retail | US | Phone | T1566.004;T1656 |   | H | TI-26-046 | MMcD |   |
| TI-26-045 | 2026-03-20 | CFCX advisory 26-07 | B1 | GREEN | Help desk impersonation against Carolinas and Georgia credit unions | VELVET LANTERN | Credit unions | NC, SC, GA | Phone | T1566.004;T1656;T1098.005;T1078.004;T1114;T1564.008;T1657 |   | H |   | MMcD | Full advisory in folder. Replaces 009 and 022 |
| TI-26-046 | 2026-03-23 | CFCX member call | B3 | GREEN | Three members of CFCX report calls to after-hours answering services | VELVET LANTERN | Credit unions | NC, GA | Phone | T1566.004;T1656 |   | H | TI-26-045 | MMcD | New since the advisory. Two were outsourced desks |
| TI-26-047 | 2026-03-24 | CFCX daily list | B3 | GREEN | Two NC credit unions see device code phishing |   | Credit unions | NC | Email | T1566.002;T1528 |   | M | TI-26-024 | ARose | First local reports |
| TI-26-048 | 2026-03-25 | Kestrel Point weekly | B3 | AMBER | SLATE OTTER affiliate buys access from a stealer log seller | SLATE OTTER; TALLOW FINCH | All | US | Stolen credentials | T1078 |   | M |   | MMcD | Link between the two clusters is an assessment only |
| TI-26-049 | 2026-03-26 | Vendor advisory | A1 | CLEAR | Backup vendor reminder: take backup servers off the domain | SLATE OTTER | All | Global |   | T1490 | CVE-2024-40711 | M | TI-26-042 | ARose | Good general practice |
| TI-26-050 | 2026-03-27 | Saluda Ridge testing | A1 | GREEN | Internal tests: call-back rule stopped every help desk pretext where it was in use |   | Credit unions | SC, GA | Phone | T1566.004;T1656 |   | H | TI-26-045 | ARose | See test rollup |
| TI-26-051 | 2026-03-30 | CISA KEV review | A1 | CLEAR | Monthly KEV check: no change to entries that match the member stack |   | All | Global |   |   |   | M |   | ARose |   |
| TI-26-052 | 2026-03-31 | CFCX daily list | C3 | GREEN | Tax deadline lures expected to run to 15 April, then drop |   | All | US | Email | T1566.002 |   | L |   | ARose |   |

**Sheet: Key**

| Source reliability (letter) |   |
|---|---|
| A | Completely reliable |
| B | Usually reliable |
| C | Fairly reliable |
| D | Not usually reliable |
| E | Unreliable |
| F | Cannot be judged |
| Information credibility (number) |   |
| 1 | Confirmed by other sources |
| 2 | Probably true |
| 3 | Possibly true |
| 4 | Doubtful |
| 5 | Improbable |
| 6 | Cannot be judged |
| TLP 2.0 |   |
| CLEAR | No limit on sharing |
| GREEN | Within the community. For us that is member credit unions, CFCX and peers. Not for public posting |
| AMBER | Saluda Ridge, and clients on a need-to-know basis |
| AMBER+STRICT | Saluda Ridge staff only |
| Relevance to members |   |
| H | Seen at a member, or fits the member stack and region |
| M | Plausible for members, not seen yet or weakly sourced |
| L | Background |
| Clusters |   |
| VELVET LANTERN | Help desk callers. Resets, then payments or data theft. Kestrel Point name |
| SLATE OTTER | Ransomware affiliate. Remote access devices and remote support tools. Kestrel Point name |
| TALLOW FINCH | Fake CAPTCHA and fake update pages, drops a password stealer. Kestrel Point name |
| BRASS COURIER | Vendor payment fraud. CFCX name |
| Log kept by Monique McDonald, backup Agnieszka Rose. Last updated 2026-04-02 |   |
