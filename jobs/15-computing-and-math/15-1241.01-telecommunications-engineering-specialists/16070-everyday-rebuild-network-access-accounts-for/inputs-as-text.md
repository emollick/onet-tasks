# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WF-OT-07A\_Change\_Request\_2026-014.pdf

[Open the file](inputs/WF-OT-07A_Change_Request_2026-014.pdf) · PDF, 4 KB

```
WF-OT-07A    Request 2026-014
Page 1
Access Change Request 2026-014
Form WF-OT-07A. Walnut Fork Regional Water District, OT Communications. Raised June 15, 2026.
Change window: Tuesday, June 30, 2026, 18:00 to 22:00. In the window: Leticia Santiago (Blacklick), Gloria Yang (District).
No.
Action
Person or account
Organization
Role
Sites
Contract or
assignment
Reason
1
Close
Benjamin Stephens,
c-bstephens
Corrigan Controls
Ends June 30, 2026
Contract not renewed
2
Close
Marvin Simmons,
c-msimmons
Corrigan Controls
Ends June 30, 2026
Contract not renewed
3
Close
svc-corrigan
Corrigan Controls
Ends June 30, 2026
Poller is being switched
off with the contract
4
Close
Douglas Carr, dcarr
District
Last day June 30,
2026
Retirement
5
Open
Yuki Gilbert, project
engineer
Pataskala Controls
& Automation
SCADA integrator
WTP, BPS-1, BPS-2, BPS-3,
TNK-1, TNK-2, TNK-3, RWI
July 1, 2026 to June
30, 2028
New SCADA integration
contract
6
Open
Kayla Hanson, controls
technician
Pataskala Controls
& Automation
SCADA integrator
BPS-1, BPS-2, BPS-3, RWI
July 1 to December 18,
2026
Pump panel
replacements
7
Change
Albert Begay, abegay
District
Field technician
(was Read only)
BPS-1, BPS-2, BPS-3,
TNK-1, TNK-2, TNK-3
Takes over field work
from D. Carr. Nothing at
OPS, WTP or RWI; plant
maintenance covers
those
8
Change
and
renew
Leticia Santiago,
c-lsantiago
Blacklick
Network
administrator (was
Field technician)
All
Maintenance
agreement to June 30,
2029
Second administrator on
the on-call rota
9
Renew
Justin Armstrong,
c-jarmstrong
Blacklick
Network
administrator
All
Maintenance
agreement to June 30,
2029
Annual renewal
No other person's access changes. Renewals and new accounts run from July 1, 2026 and are loaded in the window the evening before. Passwords set in the
window are dated June 30, 2026.
Requested and approved:
Gloria Yang, OT Communications Manager
June 15, 2026
/s/ Gloria Yang
```

## WF-OT-07B\_Access\_Register\_rev11.xlsx

[Open the file](inputs/WF-OT-07B_Access_Register_rev11.xlsx) · Excel workbook, 12 KB

**Sheet: Accounts**

| Walnut Fork Regional Water District |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WF-OT-07B  OT Network Access Register    Rev 11    2026-03-24 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reg. no. | Username | Person or purpose | Organization | Role | TACACS+ group | Sites | Radio role | First issued | Last day of access | Password set | Status | Closed on | Last request | Remarks |
| A-001 | c-jarmstrong | Justin Armstrong | Blacklick Microwave &amp; Network Services | Network administrator | netadmin | All | System Administrator | 2024-01-16 | 2026-06-30 | 2025-07-01 | Open |   | 2025-011 | Renewed 2025-07-01 |
| A-002 | integrator1 | Shared login, Corrigan | Corrigan Controls | SCADA integrator | integrator | All |   | 2024-01-16 |   | 2024-01-16 | Closed | 2024-03-29 | 2024-004 | Shared. Replaced by A-007, A-008 |
| A-003 | fieldtech2 | Shared login, van tablet | Walnut Fork RWD | Field technician | fieldtech | All | Read Only | 2024-01-16 |   | 2024-01-16 | Closed | 2024-03-29 | 2024-004 | Shared. Replaced by A-006 |
| A-004 | gyang | Gloria Yang | Walnut Fork RWD | Read only | readonly | All | Read Only | 2024-01-16 |   | 2026-01-20 | Open |   | 2026-002 |   |
| A-005 | svc-oxid | Config backup, wf-nms1 | Walnut Fork RWD | Service | backup | All |   | 2024-01-16 |   | 2025-03-11 | Open |   | 2025-004 | Routers and switches only. Owner J. Armstrong |
| A-006 | dcarr | Douglas Carr | Walnut Fork RWD | Field technician | fieldtech | BPS-1, BPS-2, TNK-1, TNK-2 | Read Only | 2024-03-29 |   | 2026-03-24 | Open |   | 2026-006 |   |
| A-007 | c-bstephens | Benjamin Stephens | Corrigan Controls | SCADA integrator | integrator | WTP, BPS-1, BPS-2, BPS-3, TNK-1, TNK-2, TNK-3, RWI |   | 2024-03-29 | 2026-06-30 | 2025-07-01 | Open |   | 2025-011 | Radio Read Only at TNK-1 and TNK-2 for path realignment, Oct 2024, request 2024-013 |
| A-008 | c-msimmons | Marvin Simmons | Corrigan Controls | SCADA integrator | integrator | WTP, BPS-1, BPS-2, BPS-3, TNK-1, TNK-2, TNK-3, RWI |   | 2024-03-29 | 2026-06-30 | 2025-07-01 | Open |   | 2025-011 |   |
| A-009 | corrigan | Shared local login on switches | Corrigan Controls | SCADA integrator | (local) | WTP, BPS-2, TNK-3, RWI |   | 2024-04-15 |   | 2024-04-15 | Closed | 2024-12-20 | 2024-017 | Commissioning only |
| A-010 | svc-corrigan | Port status poller, SCADA gateway | Corrigan Controls | Service | readonly | WTP, BPS-1, BPS-2, BPS-3, TNK-1, TNK-2, TNK-3, RWI |   | 2024-07-01 | 2026-06-30 | 2025-07-01 | Open |   | 2025-011 | Owner B. Stephens |
| A-011 | c-lsantiago | Leticia Santiago | Blacklick Microwave &amp; Network Services | Field technician | fieldtech | All | Read Only | 2024-09-09 | 2026-06-30 | 2025-07-01 | Open |   | 2025-011 | Renewed 2025-07-01 |
| A-012 | abegay | Albert Begay | Walnut Fork RWD | Read only | readonly | All | Read Only | 2025-06-17 |   | 2025-06-17 | Open |   | 2025-009 |   |

**Sheet: Break-glass**

| Walnut Fork Regional Water District |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Local account wfadmin, one password per site    Rev 11    2026-03-24 |   |   |   |   |   |   |
| Site code | Site | Envelope | Password set | Set because | Routers and switches | Radios |
| 10 | OPS | BG-10-05 | 2025-11-18 | Annual | 3 | 1 |
| 20 | WTP | BG-20-04 | 2025-08-05 | Annual | 3 | 0 |
| 31 | BPS-1 | BG-31-04 | 2025-08-06 | Annual | 2 | 1 |
| 32 | BPS-2 | BG-32-04 | 2026-01-22 | Annual | 2 | 1 |
| 33 | BPS-3 | BG-33-03 | 2025-06-24 | Annual | 2 | 1 |
| 41 | TNK-1 | BG-41-05 | 2025-08-06 | Annual | 2 | 3 |
| 42 | TNK-2 | BG-42-04 | 2025-09-16 | Annual | 2 | 4 |
| 43 | TNK-3 | BG-43-03 | 2025-10-02 | Annual | 2 | 1 |
| 50 | RWI | BG-50-03 | 2025-10-02 | Annual | 2 | 0 |

**Sheet: Devices**

| Walnut Fork Regional Water District |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Devices on the OT network    Rev 11    2026-03-24 |   |   |   |   |   |   |   |
| Device | Site | Site name | Type | Model | Management address | Link to | Login |
| OPS-RTR-1 | OPS | Operations Center, Etna | Router | Cisco C8200L-1N-4T | 10.61.10.1 |   | TACACS+, local fallback |
| OPS-SW-1 | OPS | Operations Center, Etna | Switch | Cisco C9300-24T | 10.61.10.11 |   | TACACS+, local fallback |
| OPS-SW-2 | OPS | Operations Center, Etna | Switch | Cisco C9300-24T | 10.61.10.12 |   | TACACS+, local fallback |
| OPS-PTP-1 | OPS | Operations Center, Etna | Radio | Cambium PTP 670 | 10.61.10.21 | TNK-1 | Local only |
| WTP-RTR-1 | WTP | Walnut Fork Water Treatment Plant | Router | Cisco C8200L-1N-4T | 10.61.20.1 |   | TACACS+, local fallback |
| WTP-SW-1 | WTP | Walnut Fork Water Treatment Plant | Switch | Cisco C9300-24T | 10.61.20.11 |   | TACACS+, local fallback |
| WTP-SW-2 | WTP | Walnut Fork Water Treatment Plant | Switch | Cisco C9300-24T | 10.61.20.12 |   | TACACS+, local fallback |
| BPS-1-RTR-1 | BPS-1 | Refugee Road Booster Station | Router | Cisco IR1101-K9 | 10.61.31.1 |   | TACACS+, local fallback |
| BPS-1-SW-1 | BPS-1 | Refugee Road Booster Station | Switch | Cisco IE-3300-8T2S | 10.61.31.11 |   | TACACS+, local fallback |
| BPS-1-PTP-1 | BPS-1 | Refugee Road Booster Station | Radio | Cambium PTP 670 | 10.61.31.21 | TNK-1 | Local only |
| BPS-2-RTR-1 | BPS-2 | Palmer Road Booster Station | Router | Cisco IR1101-K9 | 10.61.32.1 |   | TACACS+, local fallback |
| BPS-2-SW-1 | BPS-2 | Palmer Road Booster Station | Switch | Cisco IE-3300-8T2S | 10.61.32.11 |   | TACACS+, local fallback |
| BPS-2-PTP-1 | BPS-2 | Palmer Road Booster Station | Radio | Cambium PTP 670 | 10.61.32.21 | TNK-2 | Local only |
| BPS-3-RTR-1 | BPS-3 | Mink Street Booster Station | Router | Cisco IR1101-K9 | 10.61.33.1 |   | TACACS+, local fallback |
| BPS-3-SW-1 | BPS-3 | Mink Street Booster Station | Switch | Cisco IE-3300-8T2S | 10.61.33.11 |   | TACACS+, local fallback |
| BPS-3-PTP-1 | BPS-3 | Mink Street Booster Station | Radio | Cambium PTP 670 | 10.61.33.21 | TNK-2 | Local only |
| TNK-1-RTR-1 | TNK-1 | Havens Corners Elevated Tank | Router | Cisco IR1101-K9 | 10.61.41.1 |   | TACACS+, local fallback |
| TNK-1-SW-1 | TNK-1 | Havens Corners Elevated Tank | Switch | Cisco IE-3300-8T2S | 10.61.41.11 |   | TACACS+, local fallback |
| TNK-1-PTP-1 | TNK-1 | Havens Corners Elevated Tank | Radio | Cambium PTP 670 | 10.61.41.21 | OPS | Local only |
| TNK-1-PTP-2 | TNK-1 | Havens Corners Elevated Tank | Radio | Cambium PTP 670 | 10.61.41.22 | BPS-1 | Local only |
| TNK-1-PTP-3 | TNK-1 | Havens Corners Elevated Tank | Radio | Cambium PTP 670 | 10.61.41.23 | TNK-2 | Local only |
| TNK-2-RTR-1 | TNK-2 | Summit Station Elevated Tank | Router | Cisco IR1101-K9 | 10.61.42.1 |   | TACACS+, local fallback |
| TNK-2-SW-1 | TNK-2 | Summit Station Elevated Tank | Switch | Cisco IE-3300-8T2S | 10.61.42.11 |   | TACACS+, local fallback |
| TNK-2-PTP-1 | TNK-2 | Summit Station Elevated Tank | Radio | Cambium PTP 670 | 10.61.42.21 | TNK-1 | Local only |
| TNK-2-PTP-2 | TNK-2 | Summit Station Elevated Tank | Radio | Cambium PTP 670 | 10.61.42.22 | BPS-2 | Local only |
| TNK-2-PTP-3 | TNK-2 | Summit Station Elevated Tank | Radio | Cambium PTP 670 | 10.61.42.23 | BPS-3 | Local only |
| TNK-2-PTP-4 | TNK-2 | Summit Station Elevated Tank | Radio | Cambium PTP 670 | 10.61.42.24 | TNK-3 | Local only |
| TNK-3-RTR-1 | TNK-3 | Watkins Road Elevated Tank | Router | Cisco IR1101-K9 | 10.61.43.1 |   | TACACS+, local fallback |
| TNK-3-SW-1 | TNK-3 | Watkins Road Elevated Tank | Switch | Cisco IE-3300-8T2S | 10.61.43.11 |   | TACACS+, local fallback |
| TNK-3-PTP-1 | TNK-3 | Watkins Road Elevated Tank | Radio | Cambium PTP 670 | 10.61.43.21 | TNK-2 | Local only |
| RWI-RTR-1 | RWI | Raw Water Intake | Router | Cisco IR1101-K9 | 10.61.50.1 |   | TACACS+, local fallback |
| RWI-SW-1 | RWI | Raw Water Intake | Switch | Cisco IE-3300-8T2S | 10.61.50.11 |   | TACACS+, local fallback |

**Sheet: Revisions**

| Walnut Fork Regional Water District |   |   |   |   |
|---|---|---|---|---|
| Register revisions |   |   |   |   |
| Rev | Date | Request | Change | Issued by |
| 1 | 2024-01-16 | 2024-001 | First issue | G. Yang |
| 2 | 2024-03-29 | 2024-004 | Shared logins closed, named accounts opened | G. Yang |
| 3 | 2024-04-15 | 2024-006 | A-009 opened | G. Yang |
| 4 | 2024-07-01 | 2024-009 | A-010 opened | G. Yang |
| 5 | 2024-09-09 | 2024-012 | A-011 opened | G. Yang |
| 6 | 2024-12-20 | 2024-017 | A-009 closed | G. Yang |
| 7 | 2025-03-11 | 2025-004 | svc-oxid password | G. Yang |
| 8 | 2025-06-17 | 2025-009 | A-012 opened | G. Yang |
| 9 | 2025-07-01 | 2025-011 | Annual renewals | G. Yang |
| 10 | 2026-01-22 | 2026-002 | gyang password. Break-glass sheet brought up to date from the vault log | G. Yang |
| 11 | 2026-03-24 | 2026-006 | dcarr password | G. Yang |

## WF-OT-07\_Network\_Access\_Standard\_rev4.pdf

[Open the file](inputs/WF-OT-07_Network_Access_Standard_rev4.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
WF-OT-07 rev 4    Walnut Fork Regional Water District
Page 1
OT Network Access Standard
WF-OT-07, rev 4, issued January 5, 2026. Owner: Gloria Yang, OT Communications Manager. Replaces rev 3.
1. Scope
Every login on the District's OT network: routers and switches (Cisco IOS XE, TACACS+ with local fallback) and
microwave radios (Cambium PTP 670, local accounts only). Blacklick Microwave & Network Services maintains the
TACACS+ server and the accounts for the District.
2. Roles
Role
TACACS+
group
Routers and switches
Radio account
May take a
break-glass
envelope
Network administrator
netadmin
All sites, all commands
System Administrator, all
radios
Yes
Field technician
fieldtech
Routers and switches at
assigned sites
Read Only, radios at
assigned sites
Yes
SCADA integrator
integrator
Switches only, at assigned
sites
None
Only with a District
escort
Read only
readonly
All sites, show commands
Read Only, all radios
No
Service
per request
Per request
None
No
An access change request sets a person's role and sites. When either changes, accounts the new role or site list
does not cover are taken off at the same time.
3. Usernames
First initial and surname, lower case. Anyone who is not a District employee has the prefix c-, for example
c-jarmstrong. Service accounts have the prefix svc-. One person, one username, the same on every system. No
shared logins.
4. Term of access
District employees: no end date. Everyone else: the contract end date or 12 months from issue or renewal,
whichever comes first. The register shows the last day of access. In tac_plus.conf the expires date is the following
day, because the server refuses the login from the start of the date given.
5. Passwords
5.1 A password is set when an account is opened, when a contractor's account is renewed, and when a password
will be more than 365 days old on the day of a change window. Service account passwords run 24 months. A
change of role alone does not call for a new password.
5.2 Passwords are 16 to 24 characters from a random generator, with at least two each of upper case, lower case,
digits and symbols. Symbols are limited to - _ + = . @ so that they survive a console paste. Leave out I, l, 1, O and
0.
5.3 A person with a radio account has two passwords: one for TACACS+ and one for the radios, the same on every
radio that person can reach. They are set together, on the same day. No password is used for a second person, site
or system.
5.4 The TACACS+ file holds SHA-512 crypt strings ($6$) only. There is no self-service change; the password
issued is the working password until the next one is set.

--- page 2 of 2 ---
WF-OT-07 rev 4    Walnut Fork Regional Water District
Page 2
6. Break-glass account
6.1 Each router, switch and radio has one local account, wfadmin: privilege 15 on IOS XE, Security Officer on the
radios. One password per site covers every device at that site. It is kept in a sealed envelope in the Operations
Center vault, with a copy in the site cabinet.
6.2 The password for a site is changed at a change window when either of these is true:
   (a) someone who has had the envelope out since the password was last set is leaving, or is moving to a role that
may not take it;
   (b) the password will be more than 365 days old on the day of the window.
6.3 Otherwise the password stays. A returned envelope is resealed with the same password.
6.4 Envelopes are numbered BG-(site code)-(sequence). A new password takes the next number for that site.
7. Local accounts
7.1 On routers and switches wfadmin is the only local account. On radios the local accounts are wfadmin and the
named people section 2 allows.
7.2 Any other local account found on a device is removed at the next change window. This includes accounts the
register shows as closed.
7.3 Radio accounts are managed on the radio's web interface. Only a Security Officer can add, change or delete
them, so that work is done as wfadmin.
8. Register (WF-OT-07B)
Each account keeps its register number for life. Closed accounts stay in the register with the closing date. New
accounts take the next number. Every change window produces one new revision, dated the day of the window,
that records the request number and what changed. Passwords never appear in the register.
9. Credential sheets
One page per person and one page per envelope. A person's page shows name, username, register number, role,
sites, last day of access, the password or passwords, and a line to sign for receipt. An envelope page shows site,
envelope number, account, devices covered, the password, the date set, and lines for the two people who seal it.
```

## breakglass\_vault\_log.csv

[Open the file](inputs/breakglass_vault_log.csv) · CSV table, 4 KB

| date | time | site | envelope | event | person | escort | remark |
|---|---|---|---|---|---|---|---|
| 2024-06-25 | 10:15 | BPS-3 | BG-33-02 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2024-07-16 | 07:50 | BPS-3 | BG-33-02 | OUT | Douglas Carr |   | Router replaced after lightning |
| 2024-07-16 | 15:20 | BPS-3 | BG-33-02 | RETURNED | Douglas Carr |   | Resealed, same password |
| 2024-08-07 | 09:30 | WTP | BG-20-03 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2024-08-07 | 13:10 | BPS-1 | BG-31-03 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2024-08-08 | 09:05 | TNK-1 | BG-41-04 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2024-09-18 | 09:40 | TNK-2 | BG-42-03 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2024-10-03 | 10:20 | TNK-3 | BG-43-02 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2024-10-03 | 14:00 | RWI | BG-50-02 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2024-10-22 | 08:10 | TNK-1 | BG-41-04 | OUT | Benjamin Stephens | Douglas Carr | Path realignment TNK-1/TNK-2 |
| 2024-10-22 | 16:45 | TNK-1 | BG-41-04 | RETURNED | Benjamin Stephens |   | Resealed, same password |
| 2024-10-23 | 08:05 | TNK-2 | BG-42-03 | OUT | Benjamin Stephens | Douglas Carr | Path realignment TNK-1/TNK-2 |
| 2024-10-23 | 15:30 | TNK-2 | BG-42-03 | RETURNED | Benjamin Stephens |   | Resealed, same password |
| 2024-11-20 | 08:50 | OPS | BG-10-04 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2024-12-11 | 13:00 | OPS | BG-10-04 | OUT | Justin Armstrong |   | TACACS server patching |
| 2024-12-11 | 14:40 | OPS | BG-10-04 | RETURNED | Justin Armstrong |   | Resealed, same password |
| 2025-01-23 | 11:00 | BPS-2 | BG-32-03 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2025-02-19 | 09:25 | BPS-1 | BG-31-03 | OUT | Douglas Carr |   | Switch lost uplink, TACACS unreachable |
| 2025-02-19 | 11:10 | BPS-1 | BG-31-03 | RETURNED | Douglas Carr |   | Resealed, same password |
| 2025-03-12 | 08:30 | RWI | BG-50-02 | OUT | Marvin Simmons | Douglas Carr | PLC port move |
| 2025-03-12 | 12:15 | RWI | BG-50-02 | RETURNED | Marvin Simmons |   | Resealed, same password |
| 2025-04-09 | 10:00 | WTP | BG-20-03 | OUT | Justin Armstrong |   | Core switch IOS XE upgrade |
| 2025-04-09 | 16:10 | WTP | BG-20-03 | RETURNED | Justin Armstrong |   | Resealed, same password |
| 2025-05-14 | 07:45 | TNK-3 | BG-43-02 | OUT | Leticia Santiago |   | Radio locked out, reset |
| 2025-05-14 | 10:30 | TNK-3 | BG-43-02 | RETURNED | Leticia Santiago |   | Resealed, same password |
| 2025-06-24 | 09:45 | BPS-3 | BG-33-03 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2025-08-05 | 10:05 | WTP | BG-20-04 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2025-08-06 | 09:20 | BPS-1 | BG-31-04 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2025-08-06 | 13:45 | TNK-1 | BG-41-05 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2025-08-20 | 08:15 | BPS-3 | BG-33-03 | OUT | Leticia Santiago |   | Radio firmware |
| 2025-08-20 | 11:50 | BPS-3 | BG-33-03 | RETURNED | Leticia Santiago |   | Resealed, same password |
| 2025-08-21 | 08:10 | TNK-1 | BG-41-05 | OUT | Leticia Santiago |   | Radio firmware, three units |
| 2025-08-21 | 15:55 | TNK-1 | BG-41-05 | RETURNED | Leticia Santiago |   | Resealed, same password |
| 2025-09-16 | 09:50 | TNK-2 | BG-42-04 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2025-10-02 | 09:15 | TNK-3 | BG-43-03 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2025-10-02 | 13:30 | RWI | BG-50-03 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2025-10-14 | 08:40 | WTP | BG-20-04 | OUT | Benjamin Stephens | Douglas Carr | Filter PLC cutover, TACACS path down |
| 2025-10-14 | 15:05 | WTP | BG-20-04 | RETURNED | Benjamin Stephens |   | Resealed, same password |
| 2025-11-05 | 09:10 | BPS-2 | BG-32-03 | OUT | Benjamin Stephens | Douglas Carr | VFD panel switch port fault |
| 2025-11-05 | 13:20 | BPS-2 | BG-32-03 | RETURNED | Benjamin Stephens |   | Resealed, same password |
| 2025-11-18 | 08:40 | OPS | BG-10-05 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2025-12-09 | 07:55 | TNK-3 | BG-43-03 | OUT | Leticia Santiago |   | Router unreachable after power loss |
| 2025-12-09 | 09:40 | TNK-3 | BG-43-03 | RETURNED | Leticia Santiago |   | Resealed, same password |
| 2026-01-22 | 10:30 | BPS-2 | BG-32-04 | NEW PASSWORD | Gloria Yang |   | Annual |
| 2026-02-03 | 13:05 | OPS | BG-10-05 | OUT | Justin Armstrong |   | TACACS server move to new host |
| 2026-02-03 | 16:30 | OPS | BG-10-05 | RETURNED | Justin Armstrong |   | Resealed, same password |
| 2026-02-12 | 08:20 | BPS-2 | BG-32-04 | OUT | Leticia Santiago |   | Cellular modem swap |
| 2026-02-12 | 10:10 | BPS-2 | BG-32-04 | RETURNED | Leticia Santiago |   | Resealed, same password |
| 2026-02-24 | 09:00 | RWI | BG-50-03 | OUT | Justin Armstrong |   | Switch IOS XE upgrade |
| 2026-02-24 | 11:35 | RWI | BG-50-03 | RETURNED | Justin Armstrong |   | Resealed, same password |
| 2026-03-03 | 06:50 | BPS-1 | BG-31-04 | OUT | Douglas Carr |   | No TACACS after power loss |
| 2026-03-03 | 08:25 | BPS-1 | BG-31-04 | RETURNED | Douglas Carr |   | Resealed, same password |
| 2026-04-22 | 08:30 | TNK-1 | BG-41-05 | OUT | Marvin Simmons | Douglas Carr | Level transmitter moved to new switch port |
| 2026-04-22 | 14:15 | TNK-1 | BG-41-05 | RETURNED | Marvin Simmons |   | Resealed, same password |
| 2026-05-19 | 15:40 | TNK-2 | BG-42-04 | OUT | Douglas Carr |   | Storm damage, radio reset |
| 2026-05-20 | 09:05 | TNK-2 | BG-42-04 | RETURNED | Douglas Carr |   | Resealed, same password |

## cisco\_local\_users\_2026-06-12.txt

[Open the file](inputs/cisco_local_users_2026-06-12.txt) · text, 10 KB

```
# wf-nms1 ad hoc collect, 2026-06-12
# show running-config | include ^username|^aaa
# 20 devices polled, 20 answered

===== OPS-RTR-1  10.61.10.1  Cisco C8200L-1N-4T  07:14:06 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$lAY/IsrsiY.TNH$DeIYO4gwIGyThpimkJYJoKhwPZ4cZN4eUlE/gMCsgA6

===== OPS-SW-1  10.61.10.11  Cisco C9300-24T  07:14:14 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$puwhvVpXUUbz2s$1hJcJyInYThOJwEGfkde2x5/tTAbdHymc/u.Z27HOgg

===== OPS-SW-2  10.61.10.12  Cisco C9300-24T  07:14:20 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$fvJzEV9t.KSsDp$LwkCs2wyLT8lp7x5hc4.kceCU3fFkhhNQX.KSgvACoo

===== WTP-RTR-1  10.61.20.1  Cisco C8200L-1N-4T  07:14:27 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$kaspXXhRFn8Vtm$2ri4D6UigrKuK46nHRDE/Qop3DM6r5bekLKHw1NQhT2

===== WTP-SW-1  10.61.20.11  Cisco C9300-24T  07:14:33 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$fK2nzpY9o27MI4$bUoCjD1dfa9hDtm3Pvje3CtPDXxMeLUYKqyhEJmeJNQ
username corrigan privilege 15 secret 5 $1$8quo3rqk$awWLdv2C91xENOeaEnt1i.

===== WTP-SW-2  10.61.20.12  Cisco C9300-24T  07:14:37 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$vXD7Vu139a21EG$JqkrizjKGWrfcceYIm24kX6qpbOFodHHcscHT7FD.Ao
username corrigan privilege 15 secret 5 $1$CsLgIVFw$vy8C9n4bdlbRV8XTni.sI1

===== BPS-1-RTR-1  10.61.31.1  Cisco IR1101-K9  07:14:40 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$mA4JeF6BX/7oca$bSRS0GigmXjZCTPOlETAAzTmM60nzHHa9D3cYj5H2kg
username fieldtech2 privilege 15 secret 5 $1$BSiZ1HAs$vAg3OcoCq8ALnq18vWDna1

===== BPS-1-SW-1  10.61.31.11  Cisco IE-3300-8T2S  07:14:43 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$2yaOlhCH8ME0B4$ktwVv24TE09bCz8R6NroGn5EOgF88K8i3ICo1SeqgTA

===== BPS-2-RTR-1  10.61.32.1  Cisco IR1101-K9  07:14:46 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$rbBHmwx80nxgwa$c55pgD9JGIpWgqZkQMlTO8SHAipnHZpAWyxwYo8MCKc

===== BPS-2-SW-1  10.61.32.11  Cisco IE-3300-8T2S  07:14:49 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$kRn47RuuQBYITs$5Msg8j/lnIOw17nJx.dzS8ooSqPpqube9aLzj1tAkAI
username corrigan privilege 15 secret 5 $1$ap8a6sIo$ayLVqcuVjQUgmlYjkbYnr.

===== BPS-3-RTR-1  10.61.33.1  Cisco IR1101-K9  07:14:53 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$q00acyAPV7uc.f$9XmmuXtxCRPpbe8btGy3SDLHQtxcK5Yefhuel7rnlFE

===== BPS-3-SW-1  10.61.33.11  Cisco IE-3300-8T2S  07:14:57 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$qPXPKR8khxJ29E$PinB7odL7CA8Gzsg6gS7rSercaEhxhib8LDLo9AmJFM
username fieldtech2 privilege 15 secret 5 $1$flrUBd9z$MQT47X2kNYEq6cNePCGSV0

===== TNK-1-RTR-1  10.61.41.1  Cisco IR1101-K9  07:15:03 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$yZz1sclxqORwmC$kGERxFpoqxhtWuuD0WA3Wsm2j4hhX7VTBnjSbbAjs2I

===== TNK-1-SW-1  10.61.41.11  Cisco IE-3300-8T2S  07:15:11 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$YTTeEdoz0z8GBs$5ItCLrBFHmgkObrlJhTpfoK2Gb0oq0FnenWEv8.Kv3o

===== TNK-2-RTR-1  10.61.42.1  Cisco IR1101-K9  07:15:17 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$eZ5vRRaRUeY/LG$/6yxFL0/VP1JzqnbP0xaDI5dYHdUrnpQnxItFN.eoUk
username dcarr privilege 15 secret 9 $9$MCap8JQS7Vwlxe$Y9Ik3GgyAAfyfwVJoxLLDj9RZN7an.AwPVUCxobqCyU

===== TNK-2-SW-1  10.61.42.11  Cisco IE-3300-8T2S  07:15:21 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$sRHSRWoQAVRfrH$Hcdf7pNBII7sLW2.LxgYpDO562tIwaFdyvQrsuYCb9c

===== TNK-3-RTR-1  10.61.43.1  Cisco IR1101-K9  07:15:27 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$.mzdyG6l8wzOsg$QN7S2iZPKvRygXJJTfljBEeM7pNIzTyfnRhSmAX0J8w

===== TNK-3-SW-1  10.61.43.11  Cisco IE-3300-8T2S  07:15:32 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$eIl/Cwoub3mi5.$kUgCEv7e2x5nUndifA.FRqzUwVTtypj4mTd5zA.Js8A
username corrigan privilege 15 secret 5 $1$leRD10M.$IvB00Xn.2AD1JyRKArLYq/

===== RWI-RTR-1  10.61.50.1  Cisco IR1101-K9  07:15:40 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$QUNX5spAYlRQiG$DJ340BGzUrp7Yi76o2ZrpYf3GphUDiV9QOaLtsKW.Vs

===== RWI-SW-1  10.61.50.11  Cisco IE-3300-8T2S  07:15:44 =====
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization config-commands
aaa authorization exec default group tacacs+ local
aaa authorization commands 15 default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default start-stop group tacacs+
username wfadmin privilege 15 secret 9 $9$hfXU576XBZD.Ss$5iTX5nR9JrktLV/dod8pkqIYohyo9aUzVUN5XuaKhlU
username corrigan privilege 15 secret 5 $1$WWOikeVO$hM51ndCzC445XNhv8H21o/
```

## radio\_users\_2026-06-12.csv

[Open the file](inputs/radio_users_2026-06-12.csv) · CSV table, 4 KB

| device | mgmt\_ip | link\_to | slot | user\_name | role | enabled |
|---|---|---|---|---|---|---|
| OPS-PTP-1 | 10.61.10.21 | TNK-1 | 1 | wfadmin | Security Officer | Yes |
| OPS-PTP-1 | 10.61.10.21 | TNK-1 | 2 | c-jarmstrong | System Administrator | Yes |
| OPS-PTP-1 | 10.61.10.21 | TNK-1 | 3 | c-lsantiago | Read Only | Yes |
| OPS-PTP-1 | 10.61.10.21 | TNK-1 | 4 | gyang | Read Only | Yes |
| OPS-PTP-1 | 10.61.10.21 | TNK-1 | 5 | abegay | Read Only | Yes |
| BPS-1-PTP-1 | 10.61.31.21 | TNK-1 | 1 | wfadmin | Security Officer | Yes |
| BPS-1-PTP-1 | 10.61.31.21 | TNK-1 | 2 | c-jarmstrong | System Administrator | Yes |
| BPS-1-PTP-1 | 10.61.31.21 | TNK-1 | 3 | c-lsantiago | Read Only | Yes |
| BPS-1-PTP-1 | 10.61.31.21 | TNK-1 | 4 | gyang | Read Only | Yes |
| BPS-1-PTP-1 | 10.61.31.21 | TNK-1 | 5 | abegay | Read Only | Yes |
| BPS-1-PTP-1 | 10.61.31.21 | TNK-1 | 6 | dcarr | Read Only | Yes |
| BPS-2-PTP-1 | 10.61.32.21 | TNK-2 | 1 | wfadmin | Security Officer | Yes |
| BPS-2-PTP-1 | 10.61.32.21 | TNK-2 | 2 | c-jarmstrong | System Administrator | Yes |
| BPS-2-PTP-1 | 10.61.32.21 | TNK-2 | 3 | c-lsantiago | Read Only | Yes |
| BPS-2-PTP-1 | 10.61.32.21 | TNK-2 | 4 | gyang | Read Only | Yes |
| BPS-2-PTP-1 | 10.61.32.21 | TNK-2 | 5 | abegay | Read Only | Yes |
| BPS-2-PTP-1 | 10.61.32.21 | TNK-2 | 6 | dcarr | Read Only | Yes |
| BPS-3-PTP-1 | 10.61.33.21 | TNK-2 | 1 | wfadmin | Security Officer | Yes |
| BPS-3-PTP-1 | 10.61.33.21 | TNK-2 | 2 | c-jarmstrong | System Administrator | Yes |
| BPS-3-PTP-1 | 10.61.33.21 | TNK-2 | 3 | c-lsantiago | Read Only | Yes |
| BPS-3-PTP-1 | 10.61.33.21 | TNK-2 | 4 | gyang | Read Only | Yes |
| BPS-3-PTP-1 | 10.61.33.21 | TNK-2 | 5 | abegay | Read Only | Yes |
| BPS-3-PTP-1 | 10.61.33.21 | TNK-2 | 6 | fieldtech2 | Read Only | Yes |
| TNK-1-PTP-1 | 10.61.41.21 | OPS | 1 | wfadmin | Security Officer | Yes |
| TNK-1-PTP-1 | 10.61.41.21 | OPS | 2 | c-jarmstrong | System Administrator | Yes |
| TNK-1-PTP-1 | 10.61.41.21 | OPS | 3 | c-lsantiago | Read Only | Yes |
| TNK-1-PTP-1 | 10.61.41.21 | OPS | 4 | gyang | Read Only | Yes |
| TNK-1-PTP-1 | 10.61.41.21 | OPS | 5 | abegay | Read Only | Yes |
| TNK-1-PTP-1 | 10.61.41.21 | OPS | 6 | dcarr | Read Only | Yes |
| TNK-1-PTP-1 | 10.61.41.21 | OPS | 7 | c-bstephens | Read Only | Yes |
| TNK-1-PTP-2 | 10.61.41.22 | BPS-1 | 1 | wfadmin | Security Officer | Yes |
| TNK-1-PTP-2 | 10.61.41.22 | BPS-1 | 2 | c-jarmstrong | System Administrator | Yes |
| TNK-1-PTP-2 | 10.61.41.22 | BPS-1 | 3 | c-lsantiago | Read Only | Yes |
| TNK-1-PTP-2 | 10.61.41.22 | BPS-1 | 4 | gyang | Read Only | Yes |
| TNK-1-PTP-2 | 10.61.41.22 | BPS-1 | 5 | abegay | Read Only | Yes |
| TNK-1-PTP-2 | 10.61.41.22 | BPS-1 | 6 | dcarr | Read Only | Yes |
| TNK-1-PTP-2 | 10.61.41.22 | BPS-1 | 7 | c-bstephens | Read Only | Yes |
| TNK-1-PTP-3 | 10.61.41.23 | TNK-2 | 1 | wfadmin | Security Officer | Yes |
| TNK-1-PTP-3 | 10.61.41.23 | TNK-2 | 2 | c-jarmstrong | System Administrator | Yes |
| TNK-1-PTP-3 | 10.61.41.23 | TNK-2 | 3 | c-lsantiago | Read Only | Yes |
| TNK-1-PTP-3 | 10.61.41.23 | TNK-2 | 4 | gyang | Read Only | Yes |
| TNK-1-PTP-3 | 10.61.41.23 | TNK-2 | 5 | abegay | Read Only | Yes |
| TNK-1-PTP-3 | 10.61.41.23 | TNK-2 | 6 | dcarr | Read Only | Yes |
| TNK-1-PTP-3 | 10.61.41.23 | TNK-2 | 7 | c-bstephens | Read Only | Yes |
| TNK-2-PTP-1 | 10.61.42.21 | TNK-1 | 1 | wfadmin | Security Officer | Yes |
| TNK-2-PTP-1 | 10.61.42.21 | TNK-1 | 2 | c-jarmstrong | System Administrator | Yes |
| TNK-2-PTP-1 | 10.61.42.21 | TNK-1 | 3 | c-lsantiago | Read Only | Yes |
| TNK-2-PTP-1 | 10.61.42.21 | TNK-1 | 4 | gyang | Read Only | Yes |
| TNK-2-PTP-1 | 10.61.42.21 | TNK-1 | 5 | abegay | Read Only | Yes |
| TNK-2-PTP-1 | 10.61.42.21 | TNK-1 | 6 | dcarr | Read Only | Yes |
| TNK-2-PTP-1 | 10.61.42.21 | TNK-1 | 7 | c-bstephens | Read Only | Yes |
| TNK-2-PTP-2 | 10.61.42.22 | BPS-2 | 1 | wfadmin | Security Officer | Yes |
| TNK-2-PTP-2 | 10.61.42.22 | BPS-2 | 2 | c-jarmstrong | System Administrator | Yes |
| TNK-2-PTP-2 | 10.61.42.22 | BPS-2 | 3 | c-lsantiago | Read Only | Yes |
| TNK-2-PTP-2 | 10.61.42.22 | BPS-2 | 4 | gyang | Read Only | Yes |
| TNK-2-PTP-2 | 10.61.42.22 | BPS-2 | 5 | abegay | Read Only | Yes |
| TNK-2-PTP-2 | 10.61.42.22 | BPS-2 | 6 | dcarr | Read Only | Yes |
| TNK-2-PTP-3 | 10.61.42.23 | BPS-3 | 1 | wfadmin | Security Officer | Yes |
| TNK-2-PTP-3 | 10.61.42.23 | BPS-3 | 2 | c-jarmstrong | System Administrator | Yes |

… (16 more rows in the original file)

## tac\_plus.conf

[Open the file](inputs/tac_plus.conf) · CONF file, 6 KB

```
# /etc/tac_plus/tac_plus.conf        wf-aaa1 (10.61.10.5)
# Walnut Fork Regional Water District - OT network
# Maintained by Blacklick Microwave & Network Services for the District
# tac_plus F4.0.4.28
#
# 2024-01-16  JA   first build, roles per WF-OT-07
# 2024-07-01  JA   svc-corrigan added (request 2024-009)
# 2025-07-01  JA   annual renewals (request 2025-011)
# 2026-01-20  JA   gyang password (request 2026-002)
# 2026-02-03  JA   moved to new host, no account changes
#
# Check before loading:   tac_plus -P -C /etc/tac_plus/tac_plus.conf
# Load:                   systemctl reload tac_plus
#
# "login = des" is handed to the system crypt(), so $6$ (SHA-512) strings work here.
# No $enab15$ entry: exec lands on the role's privilege level, enable is not used.

accounting file = /var/log/tac_plus/tac_plus.acct

key = "nR7v-Tq2W_xE94mB.kd8"

# OPS core has its own key
host = 10.61.10.1 {
    key = "Hy3+pLw8.Zt6_Vc5QaMn"
}

# ---------------------------------------------------------------
# Site ACLs. Matched against the device's source address (the management
# address in the register). 10.61.<site code>.1 router, .11-.19 switches.
# Field technicians: whole site. Integrators: switches only.
# ---------------------------------------------------------------

acl = carr_sites {
    permit = ^10\.61\.(31|32|41|42)\.
}

acl = corrigan_switches {
    permit = ^10\.61\.(20|31|32|33|41|42|43|50)\.1[1-9]$
}

# ---------------------------------------------------------------
# Groups (WF-OT-07 section 2)
# ---------------------------------------------------------------

group = netadmin {
    default service = permit
    service = exec {
        priv-lvl = 15
        idletime = 15
    }
}

group = fieldtech {
    service = exec {
        priv-lvl = 15
        idletime = 15
    }
    cmd = show { permit .* }
    cmd = ping { permit .* }
    cmd = traceroute { permit .* }
    cmd = clear { permit ^counters }
    cmd = configure { permit ^terminal }
    cmd = interface { permit .* }
    cmd = description { permit .* }
    cmd = shutdown { permit .* }
    cmd = no { permit ^shutdown permit ^description }
    cmd = write { permit ^memory }
    cmd = end { permit .* }
    cmd = exit { permit .* }
}

group = integrator {
    service = exec {
        priv-lvl = 15
        idletime = 10
    }
    cmd = show {
        deny ^running-config
        deny ^startup-config
        deny ^tech-support
        permit .*
    }
    cmd = ping { permit .* }
    cmd = configure { permit ^terminal }
    cmd = interface { permit "^GigabitEthernet *1/(0/)?([3-9]|1[0-9]|2[0-4])( |$)" }
    cmd = description { permit .* }
    cmd = switchport { permit "^access vlan (110|120|130)( |$)" }
    cmd = shutdown { permit .* }
    cmd = no { permit ^shutdown permit ^description }
    cmd = write { permit ^memory }
    cmd = end { permit .* }
    cmd = exit { permit .* }
}

group = readonly {
    service = exec {
        priv-lvl = 15
        idletime = 10
    }
    cmd = show {
        deny ^running-config
        deny ^startup-config
        deny ^tech-support
        permit .*
    }
    cmd = ping { permit .* }
    cmd = traceroute { permit .* }
    cmd = exit { permit .* }
}

group = backup {
    service = exec {
        priv-lvl = 15
        idletime = 5
    }
    cmd = show {
        permit ^running-config
        permit ^version
        permit ^inventory
        permit ^vlan
    }
    cmd = terminal { permit ^length permit ^width }
    cmd = exit { permit .* }
}

# ---------------------------------------------------------------
# Walnut Fork staff
# ---------------------------------------------------------------

user = gyang {
    name = "Gloria Yang"
    member = readonly
    login = des "$6$bFAbVjtUO4yhTmHD$/gQ7jUL7sJsr6oxbwtq12CAm7r../8zQzEdip1SyFcJnoVVHUm5g9TNCtJ5a504uIj2X0y0vZlc7hJ.4YoJUH/"
}

user = abegay {
    name = "Albert Begay"
    member = readonly
    login = des "$6$YDhzD62lzcxZJbh.$5pkilj6i1lJFshlFBydbbPWl4ZU6dfAkRKuyh5OCi5oLR0T3WyfFDQVzCq1FskgDRgnzdxKQmA9RGD1/FbUD4/"
}

user = dcarr {
    name = "Douglas Carr"
    member = fieldtech
    acl = carr_sites
    login = des "$6$r31mzNwQYqKvh99z$y65.Eu7q8lDkea9bLr5lysrZqVQc9p4Ak2nsdV28Wy5JKNMpBnXUTKEwnlHS/iL3bU9rNXGnJpIZrc8Nop30G1"
}

# ---------------------------------------------------------------
# Blacklick
# ---------------------------------------------------------------

user = c-jarmstrong {
    name = "Justin Armstrong"
    member = netadmin
    expires = "Jul 01 2026"
    login = des "$6$J174rs1c.FRCi8qi$ZbsNztsQGI3avvY4qGJsjWttDS7uBjXjBfYt/UFBeojD7HSoyk2SQamD/RRdt4SMTPfvttnRIbDIF8Slv461s/"
}

user = c-lsantiago {
    name = "Leticia Santiago"
    member = fieldtech
    expires = "Jul 01 2026"
    login = des "$6$IjH1IL56SR5SbwXd$76Nrg9ITyQRve7cHHb6mGfaLMBZ/SoWvGQtyHlRntD5.wxNTUK9wOrIhBN1Lu7qviyY7BV4m78fdCThBU2TBB."
}

# ---------------------------------------------------------------
# Corrigan Controls
# ---------------------------------------------------------------

user = c-bstephens {
    name = "Benjamin Stephens"
    member = integrator
    acl = corrigan_switches
    expires = "Jul 01 2026"
    login = des "$6$t7yTpgzfUFSnkJ8R$XyBMpphBg9kmOJdb1amPdxXGMc0Kez8fMg.2Hwn2mCRH4wdx/IkC./LN12fZYhYdY.y4nyHYmXJUoE41CbDC//"
}

user = c-msimmons {
    name = "Marvin Simmons"
    member = integrator
    acl = corrigan_switches
    expires = "Jul 01 2026"
    login = des "$6$ux.PX5t1T9BLOzAJ$lIPLcTONMfpWDkrb8J02PppTI3PgbwTaj3scywIfer.osuZCBdqLeZ72kk3vf1nL.oQWui6kSIVrjkEhv2kbf1"
}

# user = integrator1 {
#    member = integrator
#    login = des "xx"
# }
# shared login, closed 2024-03-29, do not bring back  JA

# ---------------------------------------------------------------
# Service accounts
# ---------------------------------------------------------------

# nightly config backup from wf-nms1
user = svc-oxid {
    name = "Config backup"
    member = backup
    login = des "$6$GA4Xud3dLPvcfBlt$EuN54Y2kG1XBIMmZMGu1i6ye5c9oMx9qHUZy6fojD/KYLWqXydaTQTv0OtqCH6lCzsvhroInk1ybkdTHHDmUv0"
}

# Corrigan port status poller, SCADA gateway
user = svc-corrigan {
    name = "Corrigan port status poller"
    member = readonly
    acl = corrigan_switches
    expires = "Jul 01 2026"
    login = des "$6$.1BEfDp5tVLTd6MK$iDMGgxciyrBVvr.i9rp0pI37pIy3Rt3MySR55ShoJmQL3bpOJutuWrm1npxp4Ns/u0hfFffA1TR7lXvIY6ZaN0"
}
```
