# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## fernandez\_change\_plan.xlsx

[Open the file](output/fernandez_change_plan.xlsx) · Excel workbook, 44 KB

**Sheet: Start here**

| Billy Fernandez leaver work: change plan |   |
|---|---|
| REQ0091842 and TS-214. Last day 31 March 2026. Day 30 is Thursday 30 April 2026, 23:59. Built from the exports of 10 April 2026. |   |
| Where it stands |   |
| Vault items | 57: leave 35, change 19, finish 1 (TC-013, 3 routers), remove 1 (TC-014, 1 router), already done 1 (TC-052). |
| Ways in still open in Billy's name or set up for him | 21. All close Monday 13 April. One more (zone01) was closed 31 March. |
| Finished by 30 April | 20 of the 22 items that need action, counting TC-052. The last of these is TC-042, Wed 29 April, 00:45. |
| Need a signed extension | TC-029 (2 radios on Canaan Mountain, to 11 May) and TC-051 (19 DC plant controllers, to 1 May). Last item of all: Tue 12 May. |
| What cannot slip |   |
| Mon 13 April | Carrier form BV-12 goes out. Tuesday is the last day that still makes 29 April. |
| Mon 13 April | Backup job moves to svc-netbak before Billy's router login is turned off. Otherwise 24 routers stop being backed up. |
| Mon 13 April, 12:00 | Forms 1 to 6 to Rebecca Robinson (sheet Change forms). |
| Fri 24 April | Billy's old company mobile is cancelled. The Tidewater code must be on another phone by then. |
| Thu 30 April, 23:59 | Both extensions signed. After that they are too late. |
| Sheets |   |
| Vault items | All 57: change or leave, and why. |
| Named access | Every way in, whether it works today, what closes it, what comes first. |
| Schedule | 33 steps, Mon 13 April to Tue 12 May. |
| Run order | Unit by unit, with times. |
| Change forms | 14 forms with due dates, for Rebecca. |
| Extensions | Two requests ready for Folake Hunt to sign. |
| Readings and findings | Where I had to choose, and what I found on the way. |
| Rule for everyone using this plan |   |
| No password, key or PIN is written in these files. Use the vault ID. New values come from the vault generator, at least 16 characters or the longest the unit takes. Keep it that way in forms and tickets. |   |

**Sheet: Vault items**

| All 57 vault items |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Known to Billy = working value shown to him, set by him, or readable outside the vault (TS-214 4.2). Opening a session through the vault does not count (4.3). |   |   |   |   |   |   |   |   |   |   |   |
| Vault ID | System | Account or secret | Decision | Why | TS-214 | Working value set | Last shown to Billy | Readable in router archive | When | Who | Units to do |
| TC-001 | WAN core routers | netadm (local) | Change | Shown to Billy 18 Nov 2025, after the 16 Sep 2025 change. Still the working value. | 4.1, 4.2 | 2025-09-16 | 2025-11-18 | No | Wed 15 Apr | K. Nelson | 4 |
| TC-002 | WAN aggregation routers | netadm (local) | Leave | Never shown to Billy since it was set. On the routers it is stored only as a one-way hash, so the archive does not give it away. His SSH key opened this account on nbr-agg-r1 and wfd-agg-r1 without the password; the key is removed 13 Apr (see Named access). | 4.4 | 2025-09-17 |   | No |   |   |   |
| TC-003 | WAN access routers and voice gateways | netadm (local) | Change | Never shown in the vault, but hay, lit and put store it in a form that can be turned back into the password. Billy could read the configuration archive. All 12 units share the value. | 4.1, 4.2 | 2025-09-18 |   | Yes: hay, lit, put | Wed 15 Apr | K. Nelson | 12 |
| TC-004 | WAN core routers | enable secret | Leave | Shown to Billy 20 May 2025, but changed 12 Nov 2025 and not shown since. On the routers it is stored only as a one-way hash, so the archive does not give it away. | 4.4 | 2025-11-12 | 2025-05-20 | No |   |   |   |
| TC-005 | WAN aggregation routers | enable secret | Leave | Never shown to Billy. On the routers it is stored only as a one-way hash, so the archive does not give it away. | 4.4 | 2025-11-12 |   | No |   |   |   |
| TC-006 | WAN access routers and voice gateways | enable secret | Leave | Never shown to Billy. On the routers it is stored only as a one-way hash, so the archive does not give it away. | 4.4 | 2025-11-13 |   | No |   |   |   |
| TC-007 | TACACS+ servers | Device key, group CORE | Change | Never shown in the vault, but stored in readable form in every core router configuration. Billy could read the archive. | 4.1, 4.2 | 2025-03-11 |   | Yes: 4 routers | Thu 16 Apr | K. Nelson | 4 |
| TC-008 | TACACS+ servers | Device key, group AGG | Change | As TC-007: readable in all 8 aggregation configurations. | 4.1, 4.2 | 2025-03-12 |   | Yes: 8 routers | Thu 16 Apr | K. Nelson | 8 |
| TC-009 | TACACS+ servers | Device key, group ACCESS | Change | As TC-007: readable in all 11 access and voice gateway configurations. Not on hay-acc-r1. col-acc-r1 has this key mistyped today; the change puts it right. | 4.1, 4.2 | 2025-10-22 |   | Yes: 11 routers | Thu 16 Apr | K. Nelson | 11 |
| TC-010 | TACACS+ servers | tacadmin (web console) | Change | Shown to Billy 3 Feb 2026, after the 14 Oct 2025 change. It can create router logins. | 4.1, 4.2 | 2025-10-14 | 2026-02-03 | No | Mon 13 Apr | K. Nelson | 2 |
| TC-011 | TACACS+ servers | root (operating system) | Leave | Never shown to Billy and not readable outside the vault. He only opened sessions through the vault, which does not count (4.3). | 4.4 | 2025-08-19 |   | No |   |   |   |
| TC-012 | All WAN routers | nmspoll (SNMPv3, login and privacy secrets) | Change | Shown to Billy 5 Aug 2025 and 13 Jan 2026. The NMS has one profile, so all 24 routers and nms01 go the same night. | 4.1, 4.2 | 2025-07-22 | 2026-01-13 | No | Wed 15 Apr | K. Nelson | 24 |
| TC-013 | All WAN routers | Read-only community (SNMPv2c) | Finish change | The 8 Apr change reached 21 of 24 routers. enf-agg-r1, soa-acc-r1 and wpk-acc-r1 still carry the old value, which Billy was shown 27 Aug 2025. The new value stays; he left before it was set. | 4.1, 4.2 | 2026-04-08 | 2025-08-27 | Yes (old value) | Wed 15 Apr | K. Nelson | 3 |
| TC-014 | All WAN routers | Read-write community (SNMPv2c) | Remove | Vault says retired 19 Aug 2025 with 0 units, but it is still live on put-acc-r1, read-write and with no access list. Shown to Billy 18 Mar 2025. Take it off. No new value. | 4.1, 4.2 | 2025-01-06 | 2025-03-18 | Yes: put-acc-r1 | Wed 15 Apr | K. Nelson | 1 |
| TC-015 | WAN routers | Routing protocol keys (OSPF, BGP) | Leave | Shown to Billy 2 Apr 2025, but routing keys are outside TS-214 (2.3). They follow the three-year key plan. | 2.3 | 2025-01-06 | 2025-04-02 | Yes (out of scope) |   |   |   |
| TC-016 | WAN routers | Time service key (NTP) | Leave | Time service keys are outside TS-214 (2.3). They follow the three-year key plan. | 2.3 | 2025-01-06 |   | Yes (out of scope) |   |   |   |
| TC-017 | Image and file server | svc-cfgbak (file transfer) | Change | Never shown in the vault, but readable in the configuration of 9 routers (4 core; nbr, brs, mnc, enf, mer). 9 routers plus file01. | 4.1, 4.2 | 2025-05-14 |   | Yes: 9 routers | Wed 15 Apr | K. Nelson | 10 |
| TC-018 | Network management system | nmsadmin | Leave | Shown to Billy 20 Feb 2026, but changed 12 Mar 2026 and not shown since. | 4.4 | 2026-03-12 | 2026-02-20 | No |   |   |   |
| TC-019 | Network management system | nmsdb (database) | Change | Billy typed this value himself on 17 Jun 2025. Not changed since. | 4.1, 4.2 | 2025-06-17 |   | No | Thu 23 Apr | K. Nelson | 1 |
| TC-020 | Network management system | root (operating system) | Leave | Shown to Billy 15 Jul 2025, but changed 9 Sep 2025 and not shown since. | 4.4 | 2025-09-09 | 2025-07-15 | No |   |   |   |
| TC-021 | Log server | logadmin | Leave | Billy set an earlier value on 25 Mar 2025. Changed 8 Oct 2025 and not shown to him since. | 4.4 | 2025-10-08 |   | No |   |   |   |
| TC-022 | Jump hosts | jumpadm (local) | Leave | Never shown to Billy and not readable outside the vault. He only opened sessions through the vault, which does not count (4.3). | 4.4 | 2025-12-09 |   | No |   |   |   |
| TC-023 | Capacity poller | svc-poller | Leave | Never shown to Billy and not readable outside the vault. He only opened sessions through the vault, which does not count (4.3). | 4.4 | 2025-08-12 |   | No |   |   |   |
| TC-024 | Cellular gateways | admin | Change | Shown to Billy 11 Sep, 18 Dec 2025 and 26 Mar 2026. Public addresses and a path into the management network, so it is the first night job. | 4.1, 4.2 | 2025-08-12 | 2026-03-26 | No | Tue 14 Apr | V. Reid | 12 |
| TC-025 | Wireless carrier portal (Tidewater Wireless) | frpg-telecom | Change | Shown to Billy 11 Dec 2025, after the 2 Dec change. The login code still goes to his old company mobile, which is cancelled 24 Apr. Move the number in the same visit. | 4.1, 4.2 | 2025-12-02 | 2025-12-11 | No | Mon 13 Apr | V. Reid | 1 |
| TC-026 | NovaLink microwave radios | admin | Change | Shown to Billy 23 Sep 2025, after the 10 Jun 2025 change. | 4.1, 4.2 | 2025-06-10 | 2025-09-23 | No | Wed 15 Apr | V. Reid | 22 |
| TC-027 | NovaLink element manager | emsadmin | Change | Vault date of 11 Feb 2026 is wrong: that change timed out and ems01 still runs the 20 Aug 2025 value, which Billy was shown 9 Dec 2025. Log in with the previous version (3 of 4), not the current one. | 4.1, 4.2 | 2025-08-20 | 2025-12-09 | No | Wed 15 Apr | V. Reid | 1 |
| TC-028 | NovaLink element manager | svc-ems | Leave | Never shown to Billy and not readable outside the vault. He only opened sessions through the vault, which does not count (4.3). | 4.4 | 2025-08-20 |   | No |   |   |   |
| TC-029 | Harrier microwave radios (older) | craft | Change | Shown to Billy 12 Jun 2025. Never changed since go-live. 4 radios inside the 30 days. The 2 on Canaan Mountain need an extension: no road access until 11 May. | 4.1, 4.2 | 2025-01-06 | 2025-06-12 | No | Fri 17 and Mon 27 Apr; Canaan Mon 11 May | V. Reid | 6 |
| TC-030 | Optical nodes | root-adm | Leave | Shown to Billy 28 Oct 2025, checked in 30 Oct; the vault changed it on all 8 nodes two minutes later. | 4.4 | 2025-10-30 | 2025-10-28 | No |   |   |   |
| TC-031 | Optical nodes | oper | Leave | Never shown to Billy and not readable outside the vault. He only opened sessions through the vault, which does not count (4.3). | 4.4 | 2025-09-23 |   | No |   |   |   |
| TC-032 | Optical element manager | dwdmadmin | Leave | Never shown to Billy and not readable outside the vault. | 4.4 | 2025-09-24 |   | No |   |   |   |
| TC-033 | Land mobile radio zone core | zoneadmin | Change | Shown to Billy 22 Jan 2026 and never checked back in, so the change on check-in did not happen. | 4.1, 4.2 | 2025-11-04 | 2026-01-22 | No | Wed 22 Apr | J. Bryant | 1 |
| TC-034 | Land mobile radio repeater sites | service | Leave | Shown to Billy 16 Dec 2025, checked in 17 Dec; the vault changed it at all 18 sites two minutes later. | 4.4 | 2025-12-17 | 2025-12-16 | No |   |   |   |
| TC-035 | Dispatch console positions | dispadmin | Leave | Never shown to Billy and not readable outside the vault. | 4.4 | 2025-07-08 |   | No |   |   |   |
| TC-036 | Radio logging recorder | recadmin | Leave | Billy asked to see it on 7 Oct 2025 and the owner refused. Never shown to him. | 4.4 | 2025-06-24 |   | No |   |   |   |
| TC-037 | Radio programming software | Template file password | Leave | Never shown to Billy and not readable outside the vault. | 4.4 | 2025-01-06 |   | No |   |   |   |
| TC-038 | Radio alarm concentrator | alarmadm | Leave | Never shown to Billy and not readable outside the vault. He only opened sessions through the vault, which does not count (4.3). | 4.4 | 2025-07-09 |   | No |   |   |   |
| TC-039 | Telephone system (PBX) | sysadmin | Leave | Never shown to Billy and not readable outside the vault. He only opened sessions through the vault, which does not count (4.3). | 4.4 | 2025-10-15 |   | No |   |   |   |
| TC-040 | Telephone system (PBX) | maint | Leave | Never shown to Billy and not readable outside the vault. He only opened sessions through the vault, which does not count (4.3). | 4.4 | 2025-10-15 |   | No |   |   |   |
| TC-041 | Session border controllers | admin | Leave | Shown to Billy 4 Mar 2026, checked in 5 Mar; the vault changed it on both units two minutes later. | 4.4 | 2026-03-05 | 2026-03-04 | No |   |   |   |
| TC-042 | Carrier phone trunk (Quinnipiac Carrier Services) | frpg8605550100 (SIP registration) | Change | Never shown in the vault, but readable in both voice gateway configurations. The carrier must change its side on the same call and needs 10 business days' notice. 2 gateways plus the carrier. | 4.1, 4.2 | 2025-02-18 |   | Yes: 2 gateways | Wed 29 Apr 00:00 (window of Tue 28 Apr) | J. Herrera | 3 |
| TC-043 | Voicemail | vmadmin | Leave | Shown to Billy 14 Aug 2025, but changed 20 Nov 2025 and not shown since. | 4.4 | 2025-11-20 | 2025-08-14 | No |   |   |   |
| TC-044 | Audio conference bridge | bridge admin PIN | Change | Shown to Billy 4 Mar 2026, after the 1 Oct 2025 change. Can be dialled from any phone. | 4.1, 4.2 | 2025-10-01 | 2026-03-04 | No | Mon 13 Apr | J. Herrera | 1 |
| TC-045 | Call recording | cradmin | Leave | Never shown to Billy and not readable outside the vault. | 4.4 | 2025-07-16 |   | No |   |   |   |
| TC-046 | Toll-free carrier portal | frpg-tf | Leave | Never shown to Billy and not readable outside the vault. | 4.4 | 2026-01-14 |   | No |   |   |   |
| TC-047 | Contact center reporting | svc-ccrep | Leave | Never shown to Billy and not readable outside the vault. He only opened sessions through the vault, which does not count (4.3). | 4.4 | 2025-07-16 |   | No |   |   |   |
| TC-048 | Fax servers | faxadmin | Leave | Never shown to Billy and not readable outside the vault. | 4.4 | 2025-09-03 |   | No |   |   |   |
| TC-049 | Emergency notification dialer | dialadm | Leave | Never shown to Billy and not readable outside the vault. He only opened sessions through the vault, which does not count (4.3). | 4.4 | 2025-11-05 |   | No |   |   |   |
| TC-050 | Site alarm units | admin | Change | Shown to Billy 30 Jul 2025, after the 15 Apr 2025 change. Operates generator start, gates and tower lights. | 4.1, 4.2 | 2025-04-15 | 2025-07-30 | No | Tue 28 Apr | V. Reid | 30 |
| TC-051 | DC power plant controllers | tech | Change | Shown to Billy 21 Oct 2025, after the 17 Apr 2025 change. Needs an extension for 19 units: Vikram's nights before 30 Apr are full. Chosen to wait because it only reads values and silences alarms. | 4.1, 4.2 | 2025-04-17 | 2025-10-21 | No | 3 units Wed 15 Apr; 19 units Thu 30 Apr | V. Reid | 22 |
| TC-052 | Console servers | conadmin | Done | Shown to Billy 7 Jan 2026. Changed 8 Apr 01:20; log and export agree on all 6 units. Nothing left to do. | 4.1, 4.2 | 2026-04-08 | 2026-01-07 | No | Night of Tue 7 Apr | V. Reid | 0 |
| TC-053 | Satellite clocks | admin | Leave | Never shown to Billy and not readable outside the vault. He only opened sessions through the vault, which does not count (4.3). | 4.4 | 2025-05-20 |   | No |   |   |   |
| TC-054 | Channel banks, line protection circuits | config | Leave | Never shown to Billy. Owned by Protection Engineering. | 4.4 | 2025-03-04 |   | No |   |   |   |
| TC-055 | Field laptops | ladmin (local) | Leave | Shown to Billy 3 Jun 2025, but changed 21 Oct 2025 and not shown since. | 4.4 | 2025-10-21 | 2025-06-03 | No |   |   |   |
| TC-056 | Spectrum and path test sets | unlock code | Leave | Never shown to Billy and not readable outside the vault. | 4.4 | 2025-01-06 |   | No |   |   |   |
| TC-057 | Radio vendor support login | nlmw-support | Leave | Never shown to Billy. The vendor login is switched off. | 4.4 | 2025-12-03 |   | No |   |   |   |

**Sheet: Named access**

| Ways in that are in Billy's name or were set up for him |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 21 open on 10 April 2026, 1 already closed. All 21 close on Monday 13 April under TS-214 3.3 (no window, no form). |   |   |   |   |   |   |   |   |   |
| No. | Kind | Where | Login or role | Works today? | Detail | What closes it | What has to happen first | Used since 31 March? | Schedule step |
| 1 | Router login servers | tac01, tac02 | bfernandez, router level 15 | Yes | Full control of 20 routers. Last used 10 Apr 02:14 by the nightly backup. | Turn off on both servers. Keep the record. | Backup job must run as svc-netbak first (TS-214 3.4). | Yes: see note below | 7 |
| 2 | Router, local login | hay-acc-r1 | bfernandez, level 15 | Yes | No TACACS+ on this router. Turning off tac01 does not close it. The backup also uses it. | Remove the login. | Add svc-netbak here, then move the backup. | Backup job (from the archive; local logins are not in the tac01 log) | 8 |
| 3 | Router, local login | mer-agg-r1 | bfernandez, level 15 | Yes | SSH lines use local logins only (list MAINT). The backup also uses it. | Remove the login. | Add svc-netbak here, then move the backup. | Backup job (from the archive; local logins are not in the tac01 log) | 8 |
| 4 | Router, local login | sim-acc-r1 | bfernandez, level 15 | Yes | Checks local logins before TACACS+. The backup also uses it. | Remove the login. | Add svc-netbak here, then move the backup. | Backup job (from the archive; local logins are not in the tac01 log) | 8 |
| 5 | Router, local login | col-acc-r1 | bfernandez, level 15 | Yes | TACACS+ key on this router is mistyped, so it falls back to local logins. The backup also uses it. | Remove the login. | Add svc-netbak here, then move the backup. | Backup job (from the archive; local logins are not in the tac01 log) | 8 |
| 6 | Router, local login | put-acc-r1 | bfernandez, level 15 | Only if TACACS+ is down | Used when neither tac01 nor tac02 answers. | Remove the login. | Save a copy of the configuration. | None found | 8 |
| 7 | Router, local login | brs-agg-r1 | bfernandez, level 15 | Only if TACACS+ is down | Used when neither tac01 nor tac02 answers. | Remove the login. | Save a copy of the configuration. | None found | 8 |
| 8 | Router, local login | tor-agg-r1 | bfernandez, level 15 | Only if TACACS+ is down | Used when neither tac01 nor tac02 answers. | Remove the login. | Save a copy of the configuration. | None found | 8 |
| 9 | Router, local login | hfd-core-r2 | bfernandez, level 15 | Only if TACACS+ is down | Used when neither tac01 nor tac02 answers. | Remove the login. | Save a copy of the configuration. | None found | 8 |
| 10 | Router, SSH key | nbr-agg-r1 | Key "bfernandez@FRPG-LT-0417" under netadm | Yes, if a copy of the key exists | Opens the shared netadm account with no password. The laptop was wiped 2 Apr; a copy could be elsewhere. | Remove the key line only. Leave netadm. | Save a copy of the configuration. | None found | 8 |
| 11 | Router, SSH key | wfd-agg-r1 | Key "bfernandez@FRPG-LT-0417" under netadm | Yes, if a copy of the key exists | Opens the shared netadm account with no password. The laptop was wiped 2 Apr; a copy could be elsewhere. | Remove the key line only. Leave netadm. | Save a copy of the configuration. | None found | 8 |
| 12 | Network management | nms01 | bfernandez, Administrator | Yes | Own password on the NMS. | Turn off. | Nothing. | None. Last used 31 Mar | 9 |
| 13 | Network management | nms01 | labtest, Administrator (owner E20417) | Yes | "Temp for trap testing". Set up by Billy, not in his name. | Turn off. | Nothing. Last used 19 Mar. | None | 9 |
| 14 | Network management | nms01 | tok-outagemap, API token (owner E20417) | Yes | Read alarms. In use every 5 min by the outage map. No expiry. | Turn off the token. | New token under a service account, loaded on map01 and seen working. Electric Operations uses this map in storms. | Yes, by map01 | 11 |
| 15 | Radio element manager | ems01 | bfernand, Administrator | Yes | Full control of 22 NovaLink radios. Name cut to 8 characters. | Turn off. | Nothing. | None. Last used 27 Mar | 15 |
| 16 | Optical element manager | oem01 | E20417, Administrator | Yes | Listed by employee number only. | Turn off. | Nothing. | None. Last used 12 Mar | 9 |
| 17 | Session border controller | sbc01 | bfernandez, read and packet capture | Yes | Can record call traffic. | Turn off. | Nothing. | None. Last used 4 Mar | 13 |
| 18 | Session border controller | sbc02 | bfernandez, read and packet capture | Yes | As sbc01. | Turn off. | Nothing. | None. Last used 4 Mar | 13 |
| 19 | Telephone system | pbx01 | Extension 45217 and voicemail | Yes | Also rings Billy's own phone, 860-555-0188. Member of hunt group 4500, network after-hours, so after-hours calls reach him. | Stop the ring to 0188, leave the group, turn off phone and voicemail. | Save the settings. 4500 is left with Katherine only: name a second person. | Yes: 7 Apr 06:12, from 0188 | 12 |
| 20 | Carrier | Quinnipiac Carrier Services | Primary authorized contact, account 4471-0093-FRPG | Yes | He can order changes to the company trunk by form or email. | Remove him on form BV-12. | Jeanette Herrera signs; she is the only other contact. | Not known | 2 |
| 21 | Wireless carrier | Tidewater Wireless portal (TC-025) | Login code sent to 860-555-0147 | Yes, with the phone | His old company mobile, handed in 31 Mar. Line is cancelled Fri 24 Apr. | Move the code to another phone. | Have the old mobile in hand. Do it before 24 Apr. | Not known | 3 |
| 22 | Land mobile radio | zone01 | fernandezb, read only | No | Turned off 31 Mar by Julie Bryant. | Closed. Nothing to do. |   | None |   |
| Use after 31 March: the nightly backup logged in as bfernandez on 20 routers every night from 1 to 10 April, and goes on until step 6. There were also sessions on two routers on 6 April that were not the backup. These and the extension are reported to Information Security in step 1. Keep tac01, … |   |   |   |   |   |   |   |   |   |
| How he could reach these: his Windows account, VPN and jump host sign-in were turned off 31 March. The way in from outside is a cellular gateway (TC-024), which has a public address and a password he was shown on 26 March. That is why the gateways are the first night job. |   |   |   |   |   |   |   |   |   |
| Already closed by others: Windows account, VPN, mailbox, badge, key set 14, laptop, vault groups. |   |   |   |   |   |   |   |   |   |

**Sheet: Schedule**

| Schedule, Monday 13 April to Tuesday 12 May 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A window is named for the night it starts, so finish times after midnight fall on the next date. The exception is step 30, shown on its real date. On Monday several people work at the same time; each person's steps are in time order. Commands are in router\_commands.txt, unit order in Run order. … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Date | Start | Finish | Minutes | Who | Window or day | Job | Units | Before you start | How we check it | How we back out | If it is missed | Change form |
| 1 | 2026-04-13 | 08:30 | 08:40 | 10 est | F. Hunt | Day | Report use of Billy's account and extension after 31 March to Luz Lynch, ext. 45900 (TS-214 6.1). | 1 call | Memo to F. Hunt has the facts. | Luz confirms she has it and says which logs to hold. | None needed. | Must be today. | No |
| 2 | 2026-04-13 | 09:00 | 09:20 | 20 est | J. Herrera | Day, any time | Carrier (Quinnipiac): send form BV-12 for TC-042 and ask for the change on Wed 29 Apr, 00:00. On the same form remove Billy as authorized contact and add the second contact. By separate email today ask them to stop taking orders from Billy and to accept registrations only from 198.51.100.130 and … | 1 form, 1 email | Second contact named by F. Hunt. If not named yet, send the form without one. | Carrier confirms receipt and the 29 Apr slot in writing. Next day: both gateways still registered, one call in, one call out. | Ask the carrier to lift the address limit. | Tue 14 Apr is the last day that still gives 29 Apr. | No |
| 3 | 2026-04-13 | 09:00 | 09:10 | 10 | V. Reid | Day, any time | Tidewater portal: change TC-025 and move the login code from 860-555-0147 to a phone we keep. | 1 login | Billy's old company mobile in hand. Kayla had it. | Log out, log in with the new password; the code arrives on the new phone. | Put the old number back while the old mobile still works. | Any day before Fri 24 Apr, when the line is cancelled. After that the code goes nowhere. | No |
| 4 | 2026-04-13 | 09:00 | 09:10 | 10 est | K. Nelson | Day | Copy the 02:10 archive to a held folder on nms01. This is the saved copy needed before router logins are removed (3.2). | 24 files | None. | 24 files in the folder, dated 13 Apr. | None needed. | Do not start step 8 without it. | No |
| 5 | 2026-04-13 | 09:10 | 09:40 | 30 est | K. Nelson | Day, 3.3 | Open a vault record for svc-netbak (it has none), generate a new password, set it on tac01 and tac02. Add the same login on four routers: hay, mer, sim, col. router\_commands.txt step 1A. | 4 routers | Step 4 done. | An SSH session as svc-netbak reaches # on each of the four. | Remove the login again. Leave Billy's logins until fixed. | Must be done before step 6. | No |
| 6 | 2026-04-13 | 09:40 | 10:00 | 10 + 10 est | K. Nelson | Day, any time | Move the nightly backup on nms01 from Billy's login to svc-netbak. Run the job by hand. | 1 file | Step 5 done. | 24 of 24 saved. tac01 shows svc-netbak for 20 routers; hay, mer, sim and col each have a new file. | Put the old login back in the file, only while Billy's account is still on. | Everything in Billy's name on the routers waits for this. | No |
| 7 | 2026-04-13 | 10:00 | 10:05 | 5 est | K. Nelson | Day, 3.3 | Turn off bfernandez on tac01 and tac02. Do not delete it; keep the record and the logs. | 2 servers | Step 6 saved 24 of 24. | Both servers show Disabled. No bfernandez PASS after this. | Do not turn it back on. Fix the backup under svc-netbak. | Same day. | No |
| 8 | 2026-04-13 | 10:05 | 10:55 | 50 est | K. Nelson | Day, 3.3 | Remove Billy's local login on 8 routers and his SSH key on 2. hay, mer, sim, col first: these work today and step 7 does not close them. router\_commands.txt step 1B. | 10 routers | Steps 4, 6 and 7 done. | No bfernandez in the username list; no key on nbr and wfd; netadm still there. | Log in as netadm. Lines are in the held copy. | Same day. | No |
| 9 | 2026-04-13 | 10:55 | 11:05 | 10 est | K. Nelson | Day, 3.3 | Turn off bfernandez and labtest on nms01, and E20417 on oem01. | 3 accounts | None. | All three show Disabled. | Turn back on labtest only, under a new owner, if a test needs it. | Same day. | No |
| 10 | 2026-04-13 | 11:05 | 11:20 | 15 | K. Nelson | Day, any time | Change TC-010, tacadmin. | tac01, tac02 | Step 7 done. | Console login on both servers with the new value; old value refused. | Put the previous vault value back. | Wed 15 Apr. | No |
| 11 | 2026-04-13 | 13:00 | 13:20 | 10 + 10 est | K. Nelson | Day, any time | Outage map: make a new token on nms01 under a service account, store it in the vault, load it on map01. Then turn off tok-outagemap. | 1 token | Tell Electric Operations. Do not do it in a storm. | Two map updates (10 min) with the new token, then two more after the old one is off. | Load the old token again. It stays valid until turned off. | Any fair-weather day this week. | No |
| 12 | 2026-04-13 | 09:20 | 09:35 | 15 est | J. Herrera | Day, 3.3 | Extension 45217: save a copy of the settings, stop the ring to 860-555-0188 (Billy's own phone), take it out of hunt group 4500, turn off phone and voicemail login. | 1 extension | Keep the voicemail and call records for Information Security. Second person for 4500 named by F. Hunt; do not wait for it. | Call 45217: it does not ring 0188. Call 4500: 45218 rings. | Add the group member again from the saved copy. Never 0188. | Same day. | No |
| 13 | 2026-04-13 | 09:35 | 09:45 | 10 est | J. Herrera | Day, 3.3 | Turn off bfernandez on sbc01 and sbc02. | 2 units | None. | Both show Disabled. | None needed. | Same day. | No |
| 14 | 2026-04-13 | 09:45 | 09:55 | 10 | J. Herrera | Day, any time | Change TC-044, conference bridge admin PIN. 12 digits. | 1 PIN | None. | New PIN opens the bridge, old PIN does not. | Put the previous PIN back. | Tue 14 Apr. | No |
| 15 | 2026-04-13 | 09:10 | 09:15 | 5 est | V. Reid | Day, 3.3 | Turn off bfernand on ems01. | 1 account | None. | Shows Disabled. | None needed. | Same day. | No |
| 16 | 2026-04-14 | 08:00 | 08:05 | 5 est | K. Nelson | Day | Check the first unattended backup under svc-netbak. | 1 log | Before training. | 24 saved at 02:10. No bfernandez on tac01. | Run by hand as svc-netbak. |   | No |
| 17 | 2026-04-14 | 23:00 | 04:00 | 300 | V. Reid | Window: Site equipment | TC-024, cellular gateways, one at a time. wlm first. | 12 units, 25 min each | Tell the NOC. No router or fiber work tonight, as these are the second way in. Password no longer than 32. | Unit back on the air (about 8 min). New password works on the LAN side and on the public address; old one refused. | Put the previous value back on that unit. Do not start the next until it is up. | The night has no slack. Units left over go first on Wed 15 Apr, and step 21 moves to 30 Apr. | Form 1 |
| 18 | 2026-04-15 | 23:00 | 03:40 | 280 | K. Nelson | Window: WAN, Servers | Router visit: TC-001, 003, 012, 013, 014, 017. router\_commands.txt Job 2. Routers 1 to 12, then nms01 (15 min) and file01 (20 min), then routers 13 to 24. | 24 routers at 10 min, plus nms01, file01, and 5 min extra at can-acc-r1 | Tell the NOC and Electric Operations: routers go grey on the NMS and may raise alarms on the outage map. Steps 5 to 8 done. | 24 of 24 green on the NMS. poll01 reads enf, soa, wpk. Test file to file01. | Router: previous vault values. Night: decide by 02:45; previous TC-012 back on nms01 and routers done. | Thu 23 Apr (Katherine has one free window that week). | Form 2 |
| 19 | 2026-04-15 | 23:00 | 23:30 | 30 | V. Reid | Window: Radio links | TC-027, element manager emsadmin, before the radios. | ems01 | Log in with the PREVIOUS vault version. The current one was never taken by the host. | New value works; vault log shows 1 of 1 confirmed this time. | Put the previous value back. | Thu 30 Apr, with an extension. | Form 3 |
| 20 | 2026-04-15 | 23:30 | 03:10 | 220 | V. Reid | Window: Radio links | TC-026, NovaLink radios, from the element manager. Far end of each link first. | 22 radios, 10 min each | Step 19 done. Password no longer than 16. | Element manager talks to the radio with the new value; link still up. | Previous value back on that radio before going on. | Tue 28 Apr; then TC-050 needs an extension. | Form 3 |
| 21 | 2026-04-15 | 03:10 | 03:55 | 45 | V. Reid | Window: Site equipment | TC-051, first 3 DC plant controllers: Hartford, Middletown, Waterbury. | 3 units, 15 min each | Only start if it is before 03:15. New vault record for the new value; TC-051 keeps the old one. 10 characters. | Controller back after restart, readings on the NMS, new value works. | Previous value back on that unit. | Move to Thu 30 Apr and Tue 5 May, inside the extension. | Form 4 |
| 22 | 2026-04-16 | 23:00 | 01:12 | 132 | K. Nelson | Window: WAN, Servers | TC-009, TACACS+ key, ACCESS group. router\_commands.txt Job 3. Also removes the stand-by svc-netbak login on col. | 11 routers, 12 min each | Step 18 done: the way back in is netadm. Tell the NOC their logins will fail in turn. Not hay-acc-r1. | netadm session on each router after its change. knelson PASS on tac01 after the server change. | Previous key on the servers and on the routers already changed. About 3 min a router. | Thu 23 Apr, whole group. | Form 5 |
| 23 | 2026-04-16 | 01:12 | 02:00 | 48 | K. Nelson | Window: WAN, Servers | TC-007, TACACS+ key, CORE group. | 4 routers, 12 min each | ACCESS group finished. | As above. | As above. | Thu 23 Apr, whole group. | Form 5 |
| 24 | 2026-04-16 | 02:00 | 03:36 | 96 | K. Nelson | Window: WAN, Servers | TC-008, TACACS+ key, AGG group. | 8 routers, 12 min each | CORE group finished. Do not start after 02:15. | As above. Then run the backup by hand for any AGG router the 02:10 job missed. | As above. | Thu 23 Apr, whole group. | Form 5 |
| 25 | 2026-04-17 | 08:00 | 16:00 | 480 (2 half days) | V. Reid | Daytime site visit | TC-029, Harrier radios: Haystack Mountain, then Talcott Mountain. Craft cable. | hay-ha-can, tal-ha-can | New vault record for the new value; TC-029 keeps the old one. 8 letters and digits. | New value works at the radio and by Telnet from jump01; old one refused. Link up. | Previous value back before leaving the site. | Mon 27 Apr takes these two; the other two then need an extension. | Form 6 |
| 26 | 2026-04-22 | 23:00 | 00:30 | 90 | J. Bryant | Window: Land mobile radio | TC-033, zone core zoneadmin. Includes the failover test. | zone01 | Tell dispatch. Password no longer than 24. | New value works on both sides of the failover; test call on two talkgroups. | Previous value back. Decide by 00:15. | No open land mobile radio night before Tue 5 May. Needs an extension signed by 30 Apr. | Form 7 |
| 27 | 2026-04-23 | 23:00 | 23:45 | 45 | K. Nelson | Window: Servers | TC-019, NMS database account. | nms01 | Tell the NOC and Electric Operations: the NMS is down while it restarts. | NMS up, 24 routers green, map updating, tok-capacity still reading. | Previous value back in the database and the NMS, restart. 20 min. | Tue 28 Apr. | Form 8 |
| 28 | 2026-04-27 | 08:00 | 16:00 | 480 (2 half days) | V. Reid | Daytime site visit | TC-029, Harrier radios: Soapstone Mountain, then West Peak. | soa-ha-wpk, wpk-ha-soa | Send the form before Vikram's leave on 20 Apr. | As step 25. | As step 25. | Vikram is free any weekday from 4 May. Needs an extension. | Form 9 |
| 29 | 2026-04-28 | 23:00 | 04:00 | 300 | V. Reid | Window: Site equipment | TC-050, site alarm units, from Hartford. can-rtu-1 last. | 30 units, 10 min each | Tell the NOC: about 3 min without alarms per site. 12 characters. Vikram is then off until 14:00 on 29 Apr. | Unit reports; new value works; no output has moved. | Previous value back on that unit. | Thu 30 Apr, with an extension signed by then. TC-051 moves to Tue 5 May. | Form 10 |
| 30 | 2026-04-29 | 00:00 | 00:45 | 45 | J. Herrera | Window of Tue 28 Apr: Voice | TC-042, carrier trunk. router\_commands.txt Job 4. Carrier engineer on the call. | hfd-vgw-r1, hfd-vgw-r2, carrier side | Slot confirmed by the carrier. Jeanette is then off until 14:00 on 29 Apr. | Both gateways registered. One call in and one out through each. | Carrier and both gateways go back to the old value. Decide by 00:30. | Fri 1 May, 00:00, with an extension signed by 30 Apr. | Form 11 |
| 31 | 2026-04-30 | 23:00 | 03:45 | 285 | V. Reid | Window: Site equipment | TC-051, remaining DC plant controllers, from Hartford. can-dcp-1 last. | 19 units, 15 min each | Extension signed. Same new value as step 21. | As step 21. Then close TC-051 in the vault. | Previous value back on that unit. | Tue 5 May. | Form 12 |
| 32 | 2026-05-11 | 09:00 | 13:00 | 240 (half day) | V. Reid | Daytime site visit | TC-029, last two Harrier radios, Canaan Mountain. | can-ha-hay, can-ha-tal | Extension signed. Road open and gate key (key set 14). Same new value as step 25. | New value works at the radio; old one refused. Link up. Telnet is tested in step 33, after the block comes off. Then close TC-029 in the vault. | Previous value back before leaving the site. | Any weekday to Mon 18 May, the latest date TS-214 7.4 allows. | Form 13 |
| 33 | 2026-05-12 | 23:00 | 23:10 | 10 est | K. Nelson | Window: WAN | Take the Telnet block off can-acc-r1. router\_commands.txt Job 5. Last item. | 1 router | Step 32 done. | Both radios answer Telnet from jump01 with the new value only. | Type the block back in. | Wed 13 May. | Form 14 |

**Sheet: Run order**

| Run order, unit by unit |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| For night windows and site visits. Times are planned start and finish; go in this order even if you run early or late. |   |   |   |   |   |   |   |   |   |   |   |
| Step | Date of window | Order | Start | Finish | Minutes | Who | Unit | Site | Address | Vault item | Note |
| 17 | 2026-04-14 | 1 | 23:00 | 23:25 | 25 | V. Reid | wlm-cgw-1 | Willimantic | 10.20.41.38 (LAN side); 203.0.113.25 (public) | TC-024 |   |
| 17 | 2026-04-14 | 2 | 23:25 | 23:50 | 25 | V. Reid | tor-cgw-1 | Torrington | 10.20.41.42 (LAN side); 203.0.113.26 (public) | TC-024 |   |
| 17 | 2026-04-14 | 3 | 23:50 | 00:15 | 25 | V. Reid | enf-cgw-1 | Enfield | 10.20.41.30 (LAN side); 203.0.113.23 (public) | TC-024 |   |
| 17 | 2026-04-14 | 4 | 00:15 | 00:40 | 25 | V. Reid | mnc-cgw-1 | Manchester | 10.20.41.26 (LAN side); 203.0.113.22 (public) | TC-024 |   |
| 17 | 2026-04-14 | 5 | 00:40 | 01:05 | 25 | V. Reid | mer-cgw-1 | Meriden | 10.20.41.34 (LAN side); 203.0.113.24 (public) | TC-024 |   |
| 17 | 2026-04-14 | 6 | 01:05 | 01:30 | 25 | V. Reid | put-cgw-1 | Putnam | 10.20.41.126 (LAN side); 203.0.113.28 (public) | TC-024 |   |
| 17 | 2026-04-14 | 7 | 01:30 | 01:55 | 25 | V. Reid | wfd-cgw-1 | Wethersfield | 10.20.41.46 (LAN side); 203.0.113.27 (public) | TC-024 |   |
| 17 | 2026-04-14 | 8 | 01:55 | 02:20 | 25 | V. Reid | nbr-cgw-1 | New Britain | 10.20.41.18 (LAN side); 203.0.113.20 (public) | TC-024 |   |
| 17 | 2026-04-14 | 9 | 02:20 | 02:45 | 25 | V. Reid | brs-cgw-1 | Bristol | 10.20.41.22 (LAN side); 203.0.113.21 (public) | TC-024 |   |
| 17 | 2026-04-14 | 10 | 02:45 | 03:10 | 25 | V. Reid | wby-cgw-1 | Waterbury | 10.20.41.90 (LAN side); 203.0.113.19 (public) | TC-024 |   |
| 17 | 2026-04-14 | 11 | 03:10 | 03:35 | 25 | V. Reid | mid-cgw-1 | Middletown Operations Center | 10.20.41.86 (LAN side); 203.0.113.18 (public) | TC-024 |   |
| 17 | 2026-04-14 | 12 | 03:35 | 04:00 | 25 | V. Reid | hfd-cgw-1 | Hartford HQ | 10.20.41.82 (LAN side); 203.0.113.17 (public) | TC-024 |   |
| 18 | 2026-04-15 | 1 | 23:00 | 23:10 | 10 | K. Nelson | nbr-agg-r1 | New Britain | 10.20.0.11 | TC-012, TC-017 |   |
| 18 | 2026-04-15 | 2 | 23:10 | 23:20 | 10 | K. Nelson | brs-agg-r1 | Bristol | 10.20.0.12 | TC-012, TC-017 |   |
| 18 | 2026-04-15 | 3 | 23:20 | 23:30 | 10 | K. Nelson | mnc-agg-r1 | Manchester | 10.20.0.13 | TC-012, TC-017 |   |
| 18 | 2026-04-15 | 4 | 23:30 | 23:40 | 10 | K. Nelson | enf-agg-r1 | Enfield | 10.20.0.14 | TC-012, TC-013, TC-017 |   |
| 18 | 2026-04-15 | 5 | 23:40 | 23:50 | 10 | K. Nelson | mer-agg-r1 | Meriden | 10.20.0.15 | TC-012, TC-017 |   |
| 18 | 2026-04-15 | 6 | 23:50 | 00:00 | 10 | K. Nelson | wlm-agg-r1 | Willimantic | 10.20.0.16 | TC-012 |   |
| 18 | 2026-04-15 | 7 | 00:00 | 00:10 | 10 | K. Nelson | tor-agg-r1 | Torrington | 10.20.0.17 | TC-012 |   |
| 18 | 2026-04-15 | 8 | 00:10 | 00:20 | 10 | K. Nelson | wfd-agg-r1 | Wethersfield | 10.20.0.18 | TC-012 |   |
| 18 | 2026-04-15 | 9 | 00:20 | 00:30 | 10 | K. Nelson | hfd-core-r2 | Hartford HQ | 10.20.0.2 | TC-001, TC-012, TC-017 |   |
| 18 | 2026-04-15 | 10 | 00:30 | 00:40 | 10 | K. Nelson | wby-core-r1 | Waterbury | 10.20.0.4 | TC-001, TC-012, TC-017 |   |
| 18 | 2026-04-15 | 11 | 00:40 | 00:50 | 10 | K. Nelson | mid-core-r1 | Middletown Operations Center | 10.20.0.3 | TC-001, TC-012, TC-017 |   |
| 18 | 2026-04-15 | 12 | 00:50 | 01:00 | 10 | K. Nelson | hfd-core-r1 | Hartford HQ | 10.20.0.1 | TC-001, TC-012, TC-017 |   |
| 18 | 2026-04-15 | 13 | 01:00 | 01:15 | 15 | K. Nelson | nms01 | Hartford HQ | 10.20.8.40 | TC-012 | nmspoll profile |
| 18 | 2026-04-15 | 14 | 01:15 | 01:35 | 20 | K. Nelson | file01 | Hartford HQ | 10.20.8.41 | TC-017 |   |
| 18 | 2026-04-15 | 15 | 01:35 | 01:45 | 10 | K. Nelson | glb-acc-r1 | Glastonbury | 10.20.0.36 | TC-003, TC-012 |   |
| 18 | 2026-04-15 | 16 | 01:45 | 01:55 | 10 | K. Nelson | sim-acc-r1 | Simsbury | 10.20.0.37 | TC-003, TC-012 |   |
| 18 | 2026-04-15 | 17 | 01:55 | 02:05 | 10 | K. Nelson | col-acc-r1 | Colchester | 10.20.0.38 | TC-003, TC-012 |   |
| 18 | 2026-04-15 | 18 | 02:05 | 02:15 | 10 | K. Nelson | tal-acc-r1 | Talcott Mountain | 10.20.0.31 | TC-003, TC-012 |   |
| 18 | 2026-04-15 | 19 | 02:15 | 02:25 | 10 | K. Nelson | hay-acc-r1 | Haystack Mountain | 10.20.0.32 | TC-003, TC-012 |   |
| 18 | 2026-04-15 | 20 | 02:25 | 02:35 | 10 | K. Nelson | soa-acc-r1 | Soapstone Mountain | 10.20.0.34 | TC-003, TC-012, TC-013 |   |
| 18 | 2026-04-15 | 21 | 02:35 | 02:45 | 10 | K. Nelson | wpk-acc-r1 | West Peak | 10.20.0.35 | TC-003, TC-012, TC-013 |   |
| 18 | 2026-04-15 | 22 | 02:45 | 02:55 | 10 | K. Nelson | put-acc-r1 | Putnam | 10.20.0.39 | TC-003, TC-012, TC-014 |   |
| 18 | 2026-04-15 | 23 | 02:55 | 03:05 | 10 | K. Nelson | lit-acc-r1 | Litchfield | 10.20.0.40 | TC-003, TC-012 |   |
| 18 | 2026-04-15 | 24 | 03:05 | 03:15 | 10 | K. Nelson | hfd-vgw-r2 | Hartford HQ | 10.20.0.52 | TC-003, TC-012 |   |
| 18 | 2026-04-15 | 25 | 03:15 | 03:25 | 10 | K. Nelson | hfd-vgw-r1 | Hartford HQ | 10.20.0.51 | TC-003, TC-012 |   |
| 18 | 2026-04-15 | 26 | 03:25 | 03:40 | 15 | K. Nelson | can-acc-r1 | Canaan Mountain | 10.20.0.33 | TC-003, TC-012 | 10 min visit plus 5 min Telnet block |
| 19 | 2026-04-15 | 1 | 23:00 | 23:30 | 30 | V. Reid | ems01 | Hartford HQ | 10.20.8.42 | TC-027 | Previous vault version to log in |
| 20 | 2026-04-15 | 1 | 23:30 | 23:40 | 10 | V. Reid | win-nl-tor | Winsted | 10.20.50.32 | TC-026 | far end |
| 20 | 2026-04-15 | 2 | 23:40 | 23:50 | 10 | V. Reid | tor-nl-win | Torrington | 10.20.50.31 | TC-026 | near end |
| 20 | 2026-04-15 | 3 | 23:50 | 00:00 | 10 | V. Reid | lit-nl-tor | Litchfield | 10.20.50.18 | TC-026 | far end |
| 20 | 2026-04-15 | 4 | 00:00 | 00:10 | 10 | V. Reid | tor-nl-lit | Torrington | 10.20.50.17 | TC-026 | near end |
| 20 | 2026-04-15 | 5 | 00:10 | 00:20 | 10 | V. Reid | tor-nl-tal | Torrington | 10.20.50.16 | TC-026 | far end |
| 20 | 2026-04-15 | 6 | 00:20 | 00:30 | 10 | V. Reid | tal-nl-tor | Talcott Mountain | 10.20.50.15 | TC-026 | near end |
| 20 | 2026-04-15 | 7 | 00:30 | 00:40 | 10 | V. Reid | sim-nl-tal | Simsbury | 10.20.50.14 | TC-026 | far end |
| 20 | 2026-04-15 | 8 | 00:40 | 00:50 | 10 | V. Reid | tal-nl-sim | Talcott Mountain | 10.20.50.13 | TC-026 | near end |
| 20 | 2026-04-15 | 9 | 00:50 | 01:00 | 10 | V. Reid | tal-nl-hfd | Talcott Mountain | 10.20.50.12 | TC-026 | far end |
| 20 | 2026-04-15 | 10 | 01:00 | 01:10 | 10 | V. Reid | hfd-nl-tal | Hartford HQ | 10.20.50.11 | TC-026 | near end |
| 20 | 2026-04-15 | 11 | 01:10 | 01:20 | 10 | V. Reid | crm-nl-mer | Cromwell | 10.20.50.20 | TC-026 | far end |
| 20 | 2026-04-15 | 12 | 01:20 | 01:30 | 10 | V. Reid | mer-nl-crm | Meriden | 10.20.50.19 | TC-026 | near end |
| 20 | 2026-04-15 | 13 | 01:30 | 01:40 | 10 | V. Reid | sth-nl-wpk | Southington | 10.20.50.22 | TC-026 | far end |
| 20 | 2026-04-15 | 14 | 01:40 | 01:50 | 10 | V. Reid | wpk-nl-sth | West Peak | 10.20.50.21 | TC-026 | near end |
| 20 | 2026-04-15 | 15 | 01:50 | 02:00 | 10 | V. Reid | ver-nl-mnc | Vernon | 10.20.50.24 | TC-026 | far end |
| 20 | 2026-04-15 | 16 | 02:00 | 02:10 | 10 | V. Reid | mnc-nl-ver | Manchester | 10.20.50.23 | TC-026 | near end |
| 20 | 2026-04-15 | 17 | 02:10 | 02:20 | 10 | V. Reid | cov-nl-wlm | Coventry | 10.20.50.26 | TC-026 | far end |
| 20 | 2026-04-15 | 18 | 02:20 | 02:30 | 10 | V. Reid | wlm-nl-cov | Willimantic | 10.20.50.25 | TC-026 | near end |

… (90 more rows in the original file)

**Sheet: Change forms**

| Change forms for Rebecca Robinson |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Forms are due by 12:00 on the Monday of the week. Forms 1 to 6 are due Monday 13 April, 12:00. Forms 9 and 13 are for Monday site visits, so they go in the Friday before. Checks and back-out are in the Schedule step. |   |   |   |   |   |   |   |   |
| Form | Send by | When | Window type | Who | Minutes | What | Effect on service | Schedule step |
| 1 | 2026-04-13 | Tue 14 Apr, 23:00 to 04:00 | Site equipment | V. Reid | 300 | 12 cellular gateways: new admin password (TC-024) | Each unit off the air about 8 min. Second way in to 12 sites. | 17 |
| 2 | 2026-04-13 | Wed 15 Apr, 23:00 to 03:40 | WAN, Servers | K. Nelson | 280 | 24 routers, nms01, file01: logins and monitoring secrets (TC-001, 003, 012, 013, 014, 017). Telnet block on can-acc-r1 | No traffic loss. Routers go grey on the NMS; alarms possible on the outage map. | 18 |
| 3 | 2026-04-13 | Wed 15 Apr, 23:00 to 03:10 | Radio links | V. Reid | 250 | ems01 and 22 NovaLink radios: admin passwords (TC-027, 026) | None expected. | 19, 20 |
| 4 | 2026-04-13 | Wed 15 Apr, 03:10 to 03:55 | Site equipment | V. Reid | 45 | 3 DC plant controllers (TC-051) | Controller restarts; plant keeps running. | 21 |
| 5 | 2026-04-13 | Thu 16 Apr, 23:00 to 03:36 | WAN, Servers | K. Nelson | 276 | tac01, tac02 and 23 routers: TACACS+ keys (TC-009, 007, 008) | No traffic loss. Router logins fail group by group. Voice is closed this night: the two voice gateways get a login key only, call handling is not touched. I have booked it as WAN. | 22 to 24 |
| 6 | 2026-04-13 | Fri 17 Apr, 08:00 to 16:00 | Daytime site visit | V. Reid | 480 | 2 Harrier radios, Haystack and Talcott (TC-029) | None expected. Work at the radio. | 25 |
| 7 | 2026-04-20 | Wed 22 Apr, 23:00 to 00:30 | Land mobile radio | J. Bryant | 90 | Zone core zoneadmin with failover test (TC-033) | Short voice radio interruption possible at failover. | 26 |
| 8 | 2026-04-20 | Thu 23 Apr, 23:00 to 23:45 | Servers | K. Nelson | 45 | nms01 database account (TC-019) | NMS and outage map down while it restarts. | 27 |
| 9 | 2026-04-17 | Mon 27 Apr, 08:00 to 16:00 | Daytime site visit | V. Reid | 480 | 2 Harrier radios, Soapstone and West Peak (TC-029) | None expected. Deadline is noon that same day, so send it before Vikram's leave. | 28 |
| 10 | 2026-04-27 | Tue 28 Apr, 23:00 to 04:00 | Site equipment | V. Reid | 300 | 30 site alarm units (TC-050) | About 3 min without alarms per site. | 29 |
| 11 | 2026-04-27 | Tue 28 Apr window: Wed 29 Apr, 00:00 to 00:45 | Voice | J. Herrera | 45 | Carrier trunk password, hfd-vgw-r1 and r2, with carrier (TC-042) | New calls in and out may fail for a few minutes. | 30 |
| 12 | 2026-04-27 | Thu 30 Apr, 23:00 to 03:45 | Site equipment | V. Reid | 285 | 19 DC plant controllers (TC-051) | Controller restarts; plant keeps running. | 31 |
| 13 | 2026-05-08 | Mon 11 May, 09:00 to 13:00 | Daytime site visit | V. Reid | 240 | 2 Harrier radios, Canaan Mountain (TC-029) | None expected. | 32 |
| 14 | 2026-05-11 | Tue 12 May, 23:00 to 23:10 | WAN | K. Nelson | 10 | Telnet block off can-acc-r1 | None. | 33 |

**Sheet: Extensions**

| Extension requests under TS-214 section 7 |   |
|---|---|
| For signature by Folake Hunt, Manager, Telecommunications Operations. Both must be signed before Thursday 30 April 2026, 23:59. Please aim for Friday 17 April. |   |
| Request 1: TC-029, Harrier radios, Canaan Mountain |   |
| Secret | TC-029, craft password. Leaver: Billy Fernandez, last day 31 March 2026. |
| Units still on the old secret | 2 of 6: can-ha-hay and can-ha-tal. The other 4 are changed on 17 and 27 April. |
| Reason (7.3) | Site access. The password can only be changed at the radio. The town has the road posted and the gate is locked through Friday 8 May 2026. Storm or outage trips only. |
| Lower the risk meanwhile (7.2) | Telnet to both radios is blocked at can-acc-r1 from Wed 15 April. Billy's logins are off from 13 April. Gateways, the way in from outside, have a new password from Tue 14 April. His keys are with Vikram Reid. |
| Finish date | Monday 11 May 2026, the first day Vikram can be there. |
| Latest date allowed (7.4) | Monday 18 May 2026, 10 calendar days after the road reopens. |
| Who does it | Vikram Reid |
| Approved until (date) |   |
| Signed, F. Hunt / date |   |
| Request 2: TC-051, DC power plant controllers |   |
| Secret | TC-051, tech password. Leaver: Billy Fernandez, last day 31 March 2026. |
| Units still on the old secret | 19 of 22. The first 3 are changed on Wed 15 April. If that part of the night is lost, 22. |
| Reason (7.3) | No qualified person free in any open window before day 30. Vikram Reid is the only person signed off. He has three open nights before 30 April (14, 15 and 28), all filled with TC-024, 026, 027 and 050. The site work needs 1,180 minutes; he has 900. |
| Why this one waits | It only reads values and silences alarms. Settings need a key switch on the unit. The other four can take down links, open gates or let someone in from the internet. |
| Lower the risk meanwhile (7.2) | Billy's logins are off from 13 April and the gateways are changed on 14 April, so he has no route to the controllers. The NOC calls Vikram on any DC plant alarm silenced by someone unknown. |
| Finish date | Window of Thursday 30 April 2026, finished by 03:45 on Friday 1 May. Please approve to Wednesday 6 May to cover one spare night (Tue 5 May). |
| Latest date allowed (7.4) | Sunday 10 May 2026, 10 calendar days after his next open night. |
| Who does it | Vikram Reid |
| Approved until (date) |   |
| Signed, F. Hunt / date |   |

**Sheet: Readings and findings**

| Where I had to choose, and what I found |   |   |
|---|---|---|
| Best reading where the papers were unclear, and facts that differ from what the records say. |   |   |
| Kind | What | Who should confirm or act |
| My reading | A secret counts as known to Billy if the working value was shown to him, typed by him, or stored in readable form in the nightly configuration archive, which TEL-WAN members could read (TS-214 4.2). One-way hashes in the archive are not counted as readable. | F. Hunt, if she reads 4.2 differently |
| My reading | Day 30 is Thu 30 April, 23:59. The window named Thu 30 April runs almost entirely on 1 May, so the last night that counts is Tue 28 April. |   |
| My reading | Adding svc-netbak to four routers on Monday is treated as part of turning off Billy's logins (3.3, 3.4), so no window. If Rebecca disagrees it moves to Wed 15 April, and steps 6 to 8 wait until then. | R. Robinson |
| My reading | TACACS+ keys on the two voice gateways are booked as WAN work on Thu 16 April although Voice is closed. Calls do not use the key. If that is refused, the whole ACCESS group moves to Thu 23 April, before TC-019. | R. Robinson |
| My reading | The windows file shows nights only. I have assumed Katherine, Vikram and Jeanette have an hour or two on Monday by day. | All three |
| My reading | Minutes marked "est" are mine. All others come from the secret change notes. |   |
| My reading | nmspoll is assumed to use SHA and AES-128. Routers do not show this in the saved configuration. Katherine checks it on the first router with "show snmp user". | K. Nelson |
| My reading | TC-033 is on Wed 22 April, not Tue 21 April, because a zone core failover should not run during the Talcott ring cutover. The cost is no second night inside the 30 days. Julie can move it to the 21st if she prefers the spare. | J. Bryant |
| My reading | Where units change on different dates (TC-029, TC-051), the new value gets its own vault record and the old record stays until the last unit is done (5.3: one value per record). | V. Reid |
| My reading | The carrier starts counting the day after it receives the form. Sent Mon 13 April, day 10 is Mon 27 April and the first change morning is Wed 29 April. Sent Tue 14 April, still Wed 29 April. Sent Wed 15 April, it becomes Fri 1 May, past the limit. | J. Herrera |
| Found | TC-013 was reported as changed. It is not on enf-agg-r1, soa-acc-r1 or wpk-acc-r1. The poller uses one value for all routers, so it should have had no data from these three since 8 April. | K. Nelson |
| Found | The new TC-013 value is one character under the 16-character minimum in 5.2. Billy does not know it, so 4.4 says leave it. Put it right at its next change. | K. Nelson |
| Found | TC-027: the vault says changed 11 February 2026. ems01 never took it. Vikram has been logging in with the previous version. | V. Reid |
| Found | TC-014: the vault says retired with no units. It is still on put-acc-r1 with write access and no access list. | K. Nelson |
| Found | Four user numbers that log in to routers (e16204, e23317, e29981, e31544) are not in the tac01 account export. The export may be incomplete. Check on tac01 that no other account belongs to E20417. | K. Nelson, with step 7 |
| Found | Vikram and Jeanette work the night before the storm drill, which starts 07:00 on 29 April. The booking rules keep them off until 14:00. | F. Hunt |
| Found | Vikram is the only person signed off for gateways, microwave and site equipment. His nights on 14, 15 and 28 April are full. Any lost night means another extension. | F. Hunt |
| Found | can-acc-r1, can-rtu-1 and can-dcp-1 are changed remotely while nobody can drive to Canaan. They are last in their runs, and the router has a timed reload as a safety net. | K. Nelson, V. Reid |
| For later | After this work the TACACS+ keys, svc-cfgbak and the trunk password will again be readable in the archive, by TEL-WAN and the NOC. The next leaver brings the same list unless storage or archive access changes. | F. Hunt, K. Nelson |
| For later | hay (no TACACS+), mer (local list on SSH) and sim (local first) ignore tac01 when someone is turned off. Worth a separate change. Not needed under TS-214, so not in this plan. | K. Nelson |
| For later | Vikram has asked for level 15 for storm nights. That needs its own decision. | F. Hunt, K. Nelson |

## memo\_hunt.docx

[Open the file](output/memo_hunt.docx) · Word document, 38 KB

**Memo**

**To:** Folake Hunt, Manager, Telecommunications Operations  
**From:** Telecom access administration, for Kayla Reyes  
**Date:** Monday, April 13, 2026  
**Subject:** Billy Fernandez: access still open, and what I need from you today

Billy left on March 31. IT closed its side that evening, but our side is still open. As of Friday, 21 ways in remained in his name or set up for him, including a full-control login to the routers. The cellular gateways can be reached from the internet, and he was shown their password on March 26. His own logins close today. The gateway password changes tomorrow night.

Of 57 shared passwords and keys, 35 can stay and 22 need action. One is done. Nineteen more will be finished by April 29, inside the TS-214 limit of April 30. **Two need an extension from you.**

#### Call Luz Lynch this morning (ext. 45900)

Billy's accounts were used after he left. TS-214 says that goes to her the day it is found, whoever it was.

- **April 6, during the Willimantic fiber cut.** His login was used with full control on mid-core-r1 (21:43) and wlm-agg-r1 (21:58), from the Willimantic gateway. Vikram's own login came from the same address ten minutes earlier, and his email says he was working there. The log cannot show whether he typed it or someone came in from outside. I have not asked him; I suggest Luz does.

- **Every night.** Our router backup still logs in as Billy. It moves to its own account today, before his is turned off.

- **His desk extension** rings his personal cell, including after-hours network calls. Last activity was April 7. It stops today.

#### What I need from you

| **Decision or signature**                                                                                                                                                                           | **By**       |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| **Name a second carrier contact.** Billy is the main contact for our phone trunk; Jeanette is the only other. I suggest you. The form goes today. After Tuesday the trunk password misses April 30. | Today        |
| **Name a second person for after-hours group 4500.** Without Billy only Katherine is on it.                                                                                                         | Today        |
| **Sign the extension for two radios on Canaan Mountain (TC-029), to May 11.** The road is closed through May 8. Remote login to them will be blocked from Wednesday night.                          | Fri April 17 |
| **Sign the extension for 19 DC power controllers (TC-051), to May 6.** Vikram's nights are full. This is the least harmful item: it reads values and silences alarms. Planned finish is May 1.      | Fri April 17 |
| **Excuse Vikram and Jeanette from the storm drill until 14:00 on April 29.** Both work the night before, and the booking rules require the rest.                                                    | Fri April 17 |

The forms are on the Extensions sheet of fernandez_change_plan.xlsx. Unsigned after 23:59 on April 30, neither counts.

#### Also worth knowing

- **Vikram is the single point of failure.** Only he is signed off for gateways, microwave and site equipment, and he is away April 20 to 24. If he loses April 14, 15 or 28, I will need another extension from you.

- **One reported change is not finished.** The monitoring password changed on April 7 (TC-013) missed three routers: Enfield, Soapstone and West Peak. They are done Wednesday.

- **The outage map will show false alarms** Wednesday night and go down for up to 45 minutes on Thursday, April 23. We will warn the NOC and Electric Operations.

## router\_commands.txt

[Open the file](output/router_commands.txt) · text, 45 KB

```
ROUTER COMMANDS - FERNANDEZ LEAVER WORK (REQ0091842, TS-214)
For Katherine Nelson. Job 4 is typed by Jeanette Herrera.
Written for each router as its configuration stood in the 02:10 archive on
10 April 2026. If a router has been changed since, stop and compare first.

JOBS
  Job 1   Mon 13 April, daytime      Billy's own logins off, backup login moved
          Step 1A  4 routers         add the backup login
          Step 1B  10 routers        remove Billy's login or SSH key
  Job 2   Wed 15 April, 23:00        Router visit, all 24 routers
  Job 3   Thu 16 April, 23:00        TACACS+ keys, 23 routers (not hay-acc-r1)
  Job 4   Wed 29 April, 00:00-00:45  Carrier trunk password, 2 voice gateways
          (the window named Tue 28 April; J. Herrera types, carrier on the line)
  Job 5   Tue 12 May, 23:00          can-acc-r1 only, take off the Telnet block

HOW TO READ THIS FILE
  - Lines starting with ! are notes. The router ignores them.
  - Anything in << >> is a value from the vault. Put the value in by hand.
    NEVER paste a line that still has << >> in it: the router would accept the
    text as the new password.
        <<TC-003>>       new netadm password, access routers and voice gateways
        <<TC-001>>       new netadm password, core routers
        <<TC-012 LOGIN>>, <<TC-012 PRIVACY>>   the two nmspoll secrets
        <<TC-013>>       read-only community now in the vault (set 8 April)
        <<OLD TC-013>>   the community before that. Copy it from the router screen
        <<OLD TC-014>>   the retired read-write community. Copy it from the screen
        <<TC-017>>       new svc-cfgbak password
        <<TC-007>> <<TC-008>> <<TC-009>>   new TACACS+ keys: core, agg, access
        <<TC-042>>       new carrier trunk password
        <<SVC-NETBAK>>   backup login password (new vault record, see plan)
  - New values: 20 characters from the vault generator, no ? and no space.
    (A ? typed at the router opens help and spoils the value. TC-042: up to 32.)
  - Keep your first session open until the check has passed. Type
    "write memory" only then. Until it is saved, the old values are still in
    startup-config.
  - "no username" may ask "Do you want to continue? [no/yes]". Answer yes.

FOUR ROUTERS DO NOT LOG IN THE WAY THE REST DO
  hay-acc-r1   no TACACS+ at all. Local logins only.
  mer-agg-r1   SSH lines use the local list MAINT. Local logins only.
  sim-acc-r1   checks local logins first, then TACACS+.
  col-acc-r1   its TACACS+ key does not match the other access routers (two
               digits are swapped), so it falls back to local logins. Log in as
               netadm there until Job 3 has put the key right.
  On these four, turning Billy off on tac01 and tac02 does NOT lock him out.

==============================================================================
JOB 1   MONDAY 13 APRIL, DAYTIME. No window needed (TS-214 3.3)
==============================================================================
Order for the day (plan steps 4 to 8):
  1. Copy last night's archive to a held folder on nms01. This is the saved copy
     TS-214 3.2 asks for before a router login is removed.
  2. Step 1A below.
  3. nms01: change the backup job to log in as svc-netbak. Run it by hand.
     All 24 routers must save. hay, mer, sim and col must have a new file too.
  4. tac01 and tac02: turn off bfernandez.
  5. Step 1B below.
Do not start 4 or 5 until 3 has saved 24 of 24.

STEP 1A   ADD THE BACKUP LOGIN - hay, mer, sim, col
The backup reaches these four on Billy's LOCAL login. svc-netbak was tested on
the other 20 on 24 March and on none of these. Same password as on tac01.

------------------------------------------------------------------------------
1A-1  hay-acc-r1   10.20.0.32   Haystack Mountain   (IOS 12.4)
------------------------------------------------------------------------------
Log in as: knelson (local login)
configure terminal
 username svc-netbak privilege 15 secret <<SVC-NETBAK>>
end
show running-config | include ^username
! expect: vreid, bfernandez, netadm, knelson, svc-netbak
! check: a second SSH session as svc-netbak reaches the # prompt
write memory

------------------------------------------------------------------------------
1A-2  mer-agg-r1   10.20.0.15   Meriden   (IOS 16.12)
------------------------------------------------------------------------------
Log in as: knelson (local login)
configure terminal
 username svc-netbak privilege 15 algorithm-type scrypt secret <<SVC-NETBAK>>
end
show running-config | include ^username
! expect: knelson, netadm, bfernandez, svc-netbak
! check: a second SSH session as svc-netbak reaches the # prompt
write memory

------------------------------------------------------------------------------
1A-3  sim-acc-r1   10.20.0.37   Simsbury   (IOS 15.1)
------------------------------------------------------------------------------
Log in as: knelson (local login)
configure terminal
 username svc-netbak privilege 15 secret <<SVC-NETBAK>>
end
show running-config | include ^username
! expect: knelson, bfernandez, netadm, svc-netbak
! check: a second SSH session as svc-netbak reaches the # prompt
write memory

------------------------------------------------------------------------------
1A-4  col-acc-r1   10.20.0.38   Colchester   (IOS 15.7)
------------------------------------------------------------------------------
Log in as: netadm (present TC-003 from the vault)
configure terminal
 username svc-netbak privilege 15 algorithm-type scrypt secret <<SVC-NETBAK>>
end
show running-config | include ^username
! expect: netadm, bfernandez, svc-netbak
! check: a second SSH session as svc-netbak reaches the # prompt
write memory

Back out 1A: configure terminal / no username svc-netbak / end / write memory.
             Put the old login file back on nms01. Leave Billy's logins in place
             until it is fixed, and say so to the leaver-work owner the same day.

STEP 1B   REMOVE BILLY'S LOCAL LOGINS (8) AND HIS SSH KEY (2)

------------------------------------------------------------------------------
1B-1  hay-acc-r1   10.20.0.32   Haystack Mountain   (IOS 12.4)
------------------------------------------------------------------------------
Log in as: knelson (local login)
! This login works today, even with Billy turned off on tac01 and tac02.
configure terminal
 no username bfernandez
end
show running-config | include ^username
! expect: vreid, netadm, knelson, svc-netbak.  No bfernandez.
write memory

------------------------------------------------------------------------------
1B-2  mer-agg-r1   10.20.0.15   Meriden   (IOS 16.12)
------------------------------------------------------------------------------
Log in as: knelson (local login)
! This login works today, even with Billy turned off on tac01 and tac02.
configure terminal
 no username bfernandez
end
show running-config | include ^username
! expect: knelson, netadm, svc-netbak.  No bfernandez.
write memory

------------------------------------------------------------------------------
1B-3  sim-acc-r1   10.20.0.37   Simsbury   (IOS 15.1)
------------------------------------------------------------------------------
Log in as: knelson (local login)
! This login works today, even with Billy turned off on tac01 and tac02.
configure terminal
 no username bfernandez
end
show running-config | include ^username
! expect: knelson, netadm, svc-netbak.  No bfernandez.
write memory

------------------------------------------------------------------------------
1B-4  col-acc-r1   10.20.0.38   Colchester   (IOS 15.7)
------------------------------------------------------------------------------
Log in as: netadm
! This login works today, even with Billy turned off on tac01 and tac02.
configure terminal
 no username bfernandez
end
show running-config | include ^username
! expect: netadm, svc-netbak.  No bfernandez.
write memory

------------------------------------------------------------------------------
1B-5  put-acc-r1   10.20.0.39   Putnam   (IOS 15.1)
------------------------------------------------------------------------------
Log in as: knelson
configure terminal
 no username bfernandez
end
show running-config | include ^username
! expect: netadm.  No bfernandez.
write memory

------------------------------------------------------------------------------
1B-6  brs-agg-r1   10.20.0.12   Bristol   (IOS 15.7)
------------------------------------------------------------------------------
Log in as: knelson
configure terminal
 no username bfernandez
end
show running-config | include ^username
! expect: netadm.  No bfernandez.
write memory

------------------------------------------------------------------------------
1B-7  tor-agg-r1   10.20.0.17   Torrington   (IOS 15.7)
------------------------------------------------------------------------------
Log in as: knelson
configure terminal
 no username bfernandez
end
show running-config | include ^username
! expect: netadm.  No bfernandez.
write memory

------------------------------------------------------------------------------
1B-8  hfd-core-r2   10.20.0.2   Hartford HQ   (IOS 17.9)
------------------------------------------------------------------------------
Log in as: knelson
configure terminal
 no username bfernandez
end
show running-config | include ^username
! expect: netadm.  No bfernandez.
write memory

------------------------------------------------------------------------------
1B-9  nbr-agg-r1   10.20.0.11   New Britain   (IOS 16.12)
------------------------------------------------------------------------------
Log in as: knelson
! Billy's laptop key sits under netadm. It opens netadm with no password.
! Remove the KEY only. Do not type "no username netadm" here.
configure terminal
 ip ssh pubkey-chain
  username netadm
   no key-hash ssh-rsa 32B27B60ACA7E862DB151F2C315FAEAB
end
show running-config | include ^username|key-hash
! expect: "username netadm privilege 15 secret 9 ..." still there, no key-hash line
write memory

------------------------------------------------------------------------------
1B-10  wfd-agg-r1   10.20.0.18   Wethersfield   (IOS 16.12)
------------------------------------------------------------------------------
Log in as: knelson
! Billy's laptop key sits under netadm. It opens netadm with no password.
! Remove the KEY only. Do not type "no username netadm" here.
configure terminal
 ip ssh pubkey-chain
  username netadm
   no key-hash ssh-rsa 32B27B60ACA7E862DB151F2C315FAEAB
end
show running-config | include ^username|key-hash
! expect: "username netadm privilege 15 secret 9 ..." still there, no key-hash line
write memory

hfd-core-r1 also has an SSH key. It is Katherine's own (FRPG-LT-0388). Leave it.

Back out 1B: do not put Billy back. If a router cannot be reached afterwards,
             log in as netadm. The removed lines are in the held archive copy.

==============================================================================
JOB 2   WEDNESDAY 15 APRIL, 23:00 TO ABOUT 03:40. Window: WAN, Servers
==============================================================================
Items: TC-001, 003, 012, 013 (last 3 routers), 014 (last router), 017.
10 minutes a router. Type in the order shown.
Before 23:00: tell the NOC and Electric Operations that routers will go grey on
the NMS and on the outage map until both ends match.

  23:00  2-1  to 2-12   aggregation, then core
  01:00  nms01          change the nmspoll profile to the new TC-012 (15 min).
                        Routers 2-1 to 2-12 go green. The rest go grey.
  01:15  file01         change svc-cfgbak to the new TC-017 (20 min)
  01:35  2-13 to 2-24   access and voice gateways. Each goes green when done.
                        can-acc-r1 last (15 min with the Telnet block).

nmspoll does not show in "show running-config". Use "show snmp user nmspoll".
The commands assume it uses SHA and AES-128. Look at the first "show snmp user"
on every router: if it says MD5, DES, 3DES, AES-192 or AES-256, use those words
in place of "sha" and "aes 128". The NMS has one profile, so all should agree.

netadm cannot be tested over SSH on most routers while TACACS+ is answering.
hay, sim and col can be tested tonight. The others are tested in Job 3.
The aggregation routers keep their netadm password (TC-002 is not changed).

------------------------------------------------------------------------------
2-1  nbr-agg-r1   10.20.0.11   New Britain   (IOS 16.12)
------------------------------------------------------------------------------
Items: TC-012, TC-017     Log in as: knelson
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
 ip ftp password <<TC-017>>
end
show snmp user nmspoll
write memory

------------------------------------------------------------------------------
2-2  brs-agg-r1   10.20.0.12   Bristol   (IOS 15.7)
------------------------------------------------------------------------------
Items: TC-012, TC-017     Log in as: knelson
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
 ip ftp password <<TC-017>>
end
show snmp user nmspoll
write memory

------------------------------------------------------------------------------
2-3  mnc-agg-r1   10.20.0.13   Manchester   (IOS 16.12)
------------------------------------------------------------------------------
Items: TC-012, TC-017     Log in as: knelson
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
 ip ftp password <<TC-017>>
end
show snmp user nmspoll
write memory

------------------------------------------------------------------------------
2-4  enf-agg-r1   10.20.0.14   Enfield   (IOS 16.12)
------------------------------------------------------------------------------
Items: TC-012, TC-013, TC-017     Log in as: knelson
show snmp user nmspoll
show running-config | include snmp-server community
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
! This router was missed on 7/8 April and still has the old community.
 snmp-server community <<TC-013>> RO 20
 no snmp-server community <<OLD TC-013>>
 ip ftp password <<TC-017>>
end
show snmp user nmspoll
show running-config | include community
! expect: one community line, ending RO 20, and it is the new one
write memory

------------------------------------------------------------------------------
2-5  mer-agg-r1   10.20.0.15   Meriden   (IOS 16.12)
------------------------------------------------------------------------------
Items: TC-012, TC-017     Log in as: knelson (local login)
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
 ip ftp password <<TC-017>>
end
show snmp user nmspoll
write memory

------------------------------------------------------------------------------
2-6  wlm-agg-r1   10.20.0.16   Willimantic   (IOS 16.12)
------------------------------------------------------------------------------
Items: TC-012     Log in as: knelson
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
end
show snmp user nmspoll
write memory

------------------------------------------------------------------------------
2-7  tor-agg-r1   10.20.0.17   Torrington   (IOS 15.7)
------------------------------------------------------------------------------
Items: TC-012     Log in as: knelson
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
end
show snmp user nmspoll
write memory

------------------------------------------------------------------------------
2-8  wfd-agg-r1   10.20.0.18   Wethersfield   (IOS 16.12)
------------------------------------------------------------------------------
Items: TC-012     Log in as: knelson
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
end
show snmp user nmspoll
write memory

------------------------------------------------------------------------------
2-9  hfd-core-r2   10.20.0.2   Hartford HQ   (IOS 17.9)
------------------------------------------------------------------------------
Items: TC-001, TC-012, TC-017     Log in as: knelson
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
 ip ftp password <<TC-017>>
 username netadm privilege 15 algorithm-type scrypt secret <<TC-001>>
end
show snmp user nmspoll
show running-config | include ^username
! check: a second SSH session as knelson reaches #
write memory

------------------------------------------------------------------------------
2-10  wby-core-r1   10.20.0.4   Waterbury   (IOS 17.9)
------------------------------------------------------------------------------
Items: TC-001, TC-012, TC-017     Log in as: knelson
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
 ip ftp password <<TC-017>>
 username netadm privilege 15 algorithm-type scrypt secret <<TC-001>>
end
show snmp user nmspoll
show running-config | include ^username
! check: a second SSH session as knelson reaches #
write memory

------------------------------------------------------------------------------
2-11  mid-core-r1   10.20.0.3   Middletown Operations Center   (IOS 17.9)
------------------------------------------------------------------------------
Items: TC-001, TC-012, TC-017     Log in as: knelson
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
 ip ftp password <<TC-017>>
 username netadm privilege 15 algorithm-type scrypt secret <<TC-001>>
end
show snmp user nmspoll
show running-config | include ^username
! check: a second SSH session as knelson reaches #
write memory

------------------------------------------------------------------------------
2-12  hfd-core-r1   10.20.0.1   Hartford HQ   (IOS 17.9)
------------------------------------------------------------------------------
Items: TC-001, TC-012, TC-017     Log in as: knelson
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
 ip ftp password <<TC-017>>
 username netadm privilege 15 algorithm-type scrypt secret <<TC-001>>
end
show snmp user nmspoll
show running-config | include ^username
! check: a second SSH session as knelson reaches #
write memory

>>> STOP. nms01 (15 min) and file01 (20 min) now, then go on. <<<

------------------------------------------------------------------------------
2-13  glb-acc-r1   10.20.0.36   Glastonbury   (IOS 15.7)
------------------------------------------------------------------------------
Items: TC-003, TC-012     Log in as: knelson
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
 username netadm privilege 15 algorithm-type scrypt secret <<TC-003>>
end
show snmp user nmspoll
show running-config | include ^username
! check: a second SSH session as knelson reaches #
write memory

------------------------------------------------------------------------------
2-14  sim-acc-r1   10.20.0.37   Simsbury   (IOS 15.1)
------------------------------------------------------------------------------
Items: TC-003, TC-012     Log in as: knelson (local login)
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
 username netadm privilege 15 secret <<TC-003>>
end
show snmp user nmspoll
show running-config | include ^username
! expect: the netadm line says "secret". It must not say "password 7"
! check: a second SSH session as netadm, new password, reaches #
write memory

------------------------------------------------------------------------------
2-15  col-acc-r1   10.20.0.38   Colchester   (IOS 15.7)
------------------------------------------------------------------------------
Items: TC-003, TC-012     Log in as: netadm (present TC-003)
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
 username netadm privilege 15 algorithm-type scrypt secret <<TC-003>>
end
show snmp user nmspoll
show running-config | include ^username
! check: a second SSH session as netadm, new password, reaches #
write memory

------------------------------------------------------------------------------
2-16  tal-acc-r1   10.20.0.31   Talcott Mountain   (IOS 15.7)
------------------------------------------------------------------------------
Items: TC-003, TC-012     Log in as: knelson
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
 username netadm privilege 15 algorithm-type scrypt secret <<TC-003>>
end
show snmp user nmspoll
show running-config | include ^username
! check: a second SSH session as knelson reaches #
write memory

------------------------------------------------------------------------------
2-17  hay-acc-r1   10.20.0.32   Haystack Mountain   (IOS 12.4)
------------------------------------------------------------------------------
Items: TC-003, TC-012     Log in as: knelson (local login)
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
! netadm is stored as "password" here. The router will not take a "secret"
! beside it, so the old line goes first.
 no username netadm
 username netadm privilege 15 secret <<TC-003>>
end
show snmp user nmspoll
show running-config | include ^username
! expect: the netadm line says "secret". It must not say "password 7"
! check: a second SSH session as netadm, new password, reaches #
write memory

------------------------------------------------------------------------------
2-18  soa-acc-r1   10.20.0.34   Soapstone Mountain   (IOS 15.7)
------------------------------------------------------------------------------
Items: TC-003, TC-012, TC-013     Log in as: knelson
show snmp user nmspoll
show running-config | include snmp-server community
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
! This router was missed on 7/8 April and still has the old community.
 snmp-server community <<TC-013>> RO 20
 no snmp-server community <<OLD TC-013>>
 username netadm privilege 15 algorithm-type scrypt secret <<TC-003>>
end
show snmp user nmspoll
show running-config | include ^username|community
! expect: one community line, ending RO 20, and it is the new one
! check: a second SSH session as knelson reaches #
write memory

------------------------------------------------------------------------------
2-19  wpk-acc-r1   10.20.0.35   West Peak   (IOS 15.7)
------------------------------------------------------------------------------
Items: TC-003, TC-012, TC-013     Log in as: knelson
show snmp user nmspoll
show running-config | include snmp-server community
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
! This router was missed on 7/8 April and still has the old community.
 snmp-server community <<TC-013>> RO 20
 no snmp-server community <<OLD TC-013>>
 username netadm privilege 15 algorithm-type scrypt secret <<TC-003>>
end
show snmp user nmspoll
show running-config | include ^username|community
! expect: one community line, ending RO 20, and it is the new one
! check: a second SSH session as knelson reaches #
write memory

------------------------------------------------------------------------------
2-20  put-acc-r1   10.20.0.39   Putnam   (IOS 15.1)
------------------------------------------------------------------------------
Items: TC-003, TC-012, TC-014     Log in as: knelson
show snmp user nmspoll
show running-config | include snmp-server community
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
! Retired in August 2025 but never taken off here, and it has no access list.
 no snmp-server community <<OLD TC-014>>
! netadm is stored as "password" here. The router will not take a "secret"
! beside it, so the old line goes first.
 no username netadm
 username netadm privilege 15 secret <<TC-003>>
end
show snmp user nmspoll
show running-config | include ^username|community
! expect: one community line, ending RO 20. No line ending RW
! expect: the netadm line says "secret". It must not say "password 7"
! check: a second SSH session as knelson reaches #
write memory

------------------------------------------------------------------------------
2-21  lit-acc-r1   10.20.0.40   Litchfield   (IOS 12.4)
------------------------------------------------------------------------------
Items: TC-003, TC-012     Log in as: knelson
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
! netadm is stored as "password" here. The router will not take a "secret"
! beside it, so the old line goes first.
 no username netadm
 username netadm privilege 15 secret <<TC-003>>
end
show snmp user nmspoll
show running-config | include ^username
! expect: the netadm line says "secret". It must not say "password 7"
! check: a second SSH session as knelson reaches #
write memory

------------------------------------------------------------------------------
2-22  hfd-vgw-r2   10.20.0.52   Hartford HQ   (IOS 16.12)
------------------------------------------------------------------------------
Items: TC-003, TC-012     Log in as: knelson
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
 username netadm privilege 15 algorithm-type scrypt secret <<TC-003>>
end
show snmp user nmspoll
show running-config | include ^username
! check: a second SSH session as knelson reaches #
write memory

------------------------------------------------------------------------------
2-23  hfd-vgw-r1   10.20.0.51   Hartford HQ   (IOS 16.12)
------------------------------------------------------------------------------
Items: TC-003, TC-012     Log in as: knelson
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
 username netadm privilege 15 algorithm-type scrypt secret <<TC-003>>
end
show snmp user nmspoll
show running-config | include ^username
! check: a second SSH session as knelson reaches #
write memory

------------------------------------------------------------------------------
2-24  can-acc-r1   10.20.0.33   Canaan Mountain   (IOS 15.7)
------------------------------------------------------------------------------
Items: TC-003, TC-012     Log in as: knelson
! No road access before 11 May and no second way in. The timer brings the old
! configuration back if you lose the router. Answer "no" if asked to save,
! then Enter to confirm.
reload in 30
show snmp user nmspoll
configure terminal
 no snmp-server user nmspoll NMSRO v3
 snmp-server user nmspoll NMSRO v3 auth sha <<TC-012 LOGIN>> priv aes 128 <<TC-012 PRIVACY>>
 username netadm privilege 15 algorithm-type scrypt secret <<TC-003>>
! Telnet to the two Harrier radios is blocked until their password is changed
! on 11 May (extension for TC-029). Everything else passes.
 ip access-list extended HARRIER-NO-TELNET
  deny tcp any host 10.20.74.15 eq telnet
  deny tcp any host 10.20.74.16 eq telnet
  permit ip any any
  exit
 interface GigabitEthernet0/2
  ip access-group HARRIER-NO-TELNET out
end
show snmp user nmspoll
show running-config | include ^username
! check: a second SSH session as knelson reaches #, and the Harrier radios
!        refuse Telnet from jump01
reload cancel
write memory

Check for the night: 24 of 24 routers green on the NMS. poll01 is reading enf,
                     soa and wpk again. A test file goes to file01 from hfd-core-r1
                     and from nbr-agg-r1 with svc-cfgbak.
Back out, one router: not saved yet: type the same lines with the previous vault
                     values. Do not put back the read-write community on put-acc-r1.
Back out, the night: last time to decide is 02:45. Put the previous TC-012 on nms01
                     and on every router already done. TC-001, 003, 013 and 017 do
                     not depend on it and can stay.

==============================================================================
JOB 3   THURSDAY 16 APRIL, 23:00 TO ABOUT 03:36. Window: WAN, Servers
==============================================================================
Items: TC-009, then TC-007, then TC-008. 12 minutes a router.
hay-acc-r1 is not on TACACS+. Do not touch it tonight.

  23:00  3-1  to 3-11   ACCESS group, TC-009
  01:12  3-12 to 3-15   CORE group, TC-007
  02:00  3-16 to 3-23   AGG group, TC-008
The 02:10 backup will miss any AGG router already changed. Run it by hand for
those once the AGG group is finished.

FOR EACH GROUP
  a. Do the routers one by one, as below. The moment a router has the new key it
     stops talking to tac01 and tac02, and only local logins work on it.
  b. So the check on each router is a second session as netadm. That proves the way
     back in, and it is also the first real test of the netadm password from Job 2.
     Give it up to 20 seconds while the router tries both servers.
  c. When every router in the group is done, change the group key on tac01 and
     tac02.
  d. Log in again to each router as knelson. tac01 must log a PASS for each one.
     On mer and sim the login is local, so look on tac01 for the accounting record
     from that router instead.
  e. Finish the group the same night. The server cannot hold two keys.
The NOC's read-only logins fail on a changed router until step c. Tell them.

>>> GROUP ACCESS: new key <<TC-009>> <<<

------------------------------------------------------------------------------
3-1  glb-acc-r1   10.20.0.36   Glastonbury   (IOS 15.7)
------------------------------------------------------------------------------
Item: TC-009     Log in as: knelson
configure terminal
 tacacs server TAC-HFD
  key <<TC-009>>
  exit
 tacacs server TAC-MID
  key <<TC-009>>
end
! check: a second SSH session as netadm (new TC-003) reaches #
write memory

------------------------------------------------------------------------------
3-2  sim-acc-r1   10.20.0.37   Simsbury   (IOS 15.1)
------------------------------------------------------------------------------
Item: TC-009     Log in as: knelson (local login)
configure terminal
 tacacs-server host 10.20.8.21 timeout 5 key <<TC-009>>
 tacacs-server host 10.20.12.21 timeout 5 key <<TC-009>>
end
! check: a second SSH session as netadm (new TC-003) reaches #
write memory

------------------------------------------------------------------------------
3-3  col-acc-r1   10.20.0.38   Colchester   (IOS 15.7)
------------------------------------------------------------------------------
Item: TC-009     Log in as: netadm (new TC-003)
! Its present key is wrong. This puts it right.
configure terminal
 tacacs server TAC-HFD
  key <<TC-009>>
  exit
 tacacs server TAC-MID
  key <<TC-009>>
end
! check: a second SSH session as netadm (new TC-003) reaches #
write memory

------------------------------------------------------------------------------
3-4  tal-acc-r1   10.20.0.31   Talcott Mountain   (IOS 15.7)
------------------------------------------------------------------------------
Item: TC-009     Log in as: knelson
configure terminal
 tacacs server TAC-HFD
  key <<TC-009>>
  exit
 tacacs server TAC-MID
  key <<TC-009>>
end
! check: a second SSH session as netadm (new TC-003) reaches #
write memory

------------------------------------------------------------------------------
3-5  soa-acc-r1   10.20.0.34   Soapstone Mountain   (IOS 15.7)
------------------------------------------------------------------------------
Item: TC-009     Log in as: knelson
configure terminal
 tacacs server TAC-HFD
  key <<TC-009>>
  exit
 tacacs server TAC-MID
  key <<TC-009>>
end
! check: a second SSH session as netadm (new TC-003) reaches #
write memory

------------------------------------------------------------------------------
3-6  wpk-acc-r1   10.20.0.35   West Peak   (IOS 15.7)
------------------------------------------------------------------------------
Item: TC-009     Log in as: knelson
configure terminal
 tacacs server TAC-HFD
  key <<TC-009>>
  exit
 tacacs server TAC-MID
  key <<TC-009>>
end
! check: a second SSH session as netadm (new TC-003) reaches #
write memory

------------------------------------------------------------------------------
3-7  put-acc-r1   10.20.0.39   Putnam   (IOS 15.1)
------------------------------------------------------------------------------
Item: TC-009     Log in as: knelson
configure terminal
 tacacs-server host 10.20.8.21 timeout 5 key <<TC-009>>
 tacacs-server host 10.20.12.21 timeout 5 key <<TC-009>>
end
! check: a second SSH session as netadm (new TC-003) reaches #
write memory

------------------------------------------------------------------------------
3-8  lit-acc-r1   10.20.0.40   Litchfield   (IOS 12.4)
------------------------------------------------------------------------------
Item: TC-009     Log in as: knelson
configure terminal
 tacacs-server host 10.20.8.21 timeout 5 key <<TC-009>>
 tacacs-server host 10.20.12.21 timeout 5 key <<TC-009>>
end
! check: a second SSH session as netadm (new TC-003) reaches #
write memory

------------------------------------------------------------------------------
3-9  hfd-vgw-r2   10.20.0.52   Hartford HQ   (IOS 16.12)
------------------------------------------------------------------------------
Item: TC-009     Log in as: knelson
configure terminal
 tacacs server TAC-HFD
  key <<TC-009>>
  exit
 tacacs server TAC-MID
  key <<TC-009>>
end
! check: a second SSH session as netadm (new TC-003) reaches #
write memory

------------------------------------------------------------------------------
3-10  hfd-vgw-r1   10.20.0.51   Hartford HQ   (IOS 16.12)
------------------------------------------------------------------------------
Item: TC-009     Log in as: knelson
configure terminal
 tacacs server TAC-HFD
  key <<TC-009>>
  exit
 tacacs server TAC-MID
  key <<TC-009>>
end
! check: a second SSH session as netadm (new TC-003) reaches #
write memory

------------------------------------------------------------------------------
3-11  can-acc-r1   10.20.0.33   Canaan Mountain   (IOS 15.7)
------------------------------------------------------------------------------
Item: TC-009     Log in as: knelson
! Answer "no" if asked to save, then Enter to confirm.
reload in 30
configure terminal
 tacacs server TAC-HFD
  key <<TC-009>>
  exit
 tacacs server TAC-MID
  key <<TC-009>>
end
! check: a second SSH session as netadm (new TC-003) reaches #
reload cancel
write memory

>>> ACCESS: now set the new TC-009 on tac01 and tac02, then step d for all 11 routers. <<<

! After step d, on col-acc-r1 only. It now uses TACACS+, so the stand-by backup
! login added in Job 1 is not needed there. First run the backup by hand for col and
! see svc-netbak PASS for col-acc-r1 on tac01. Keep it on hay, mer and sim.
configure terminal
 no username svc-netbak
end
show running-config | include ^username
! expect: netadm only
write memory

>>> GROUP CORE: new key <<TC-007>> <<<

------------------------------------------------------------------------------
3-12  hfd-core-r2   10.20.0.2   Hartford HQ   (IOS 17.9)
------------------------------------------------------------------------------
Item: TC-007     Log in as: knelson
configure terminal
 tacacs server TAC-HFD
  key <<TC-007>>
  exit
 tacacs server TAC-MID
  key <<TC-007>>
end
! check: a second SSH session as netadm (new TC-001) reaches #
write memory

------------------------------------------------------------------------------
3-13  wby-core-r1   10.20.0.4   Waterbury   (IOS 17.9)
------------------------------------------------------------------------------
Item: TC-007     Log in as: knelson
configure terminal
 tacacs server TAC-HFD
  key <<TC-007>>
  exit
 tacacs server TAC-MID
  key <<TC-007>>
end
! check: a second SSH session as netadm (new TC-001) reaches #
write memory

------------------------------------------------------------------------------
3-14  mid-core-r1   10.20.0.3   Middletown Operations Center   (IOS 17.9)
------------------------------------------------------------------------------
Item: TC-007     Log in as: knelson
configure terminal
 tacacs server TAC-HFD
  key <<TC-007>>
  exit
 tacacs server TAC-MID
  key <<TC-007>>
end
! check: a second SSH session as netadm (new TC-001) reaches #
write memory

------------------------------------------------------------------------------
3-15  hfd-core-r1   10.20.0.1   Hartford HQ   (IOS 17.9)
------------------------------------------------------------------------------
Item: TC-007     Log in as: knelson
configure terminal
 tacacs server TAC-HFD
  key <<TC-007>>
  exit
 tacacs server TAC-MID
  key <<TC-007>>
end
! check: a second SSH session as netadm (new TC-001) reaches #
write memory

>>> CORE: now set the new TC-007 on tac01 and tac02, then step d for all 4 routers. <<<

>>> GROUP AGG: new key <<TC-008>> <<<

------------------------------------------------------------------------------
3-16  nbr-agg-r1   10.20.0.11   New Britain   (IOS 16.12)
------------------------------------------------------------------------------
Item: TC-008     Log in as: knelson
configure terminal
 tacacs server TAC-HFD
  key <<TC-008>>
  exit
 tacacs server TAC-MID
  key <<TC-008>>
end
! check: a second SSH session as netadm (TC-002, unchanged) reaches #
write memory

------------------------------------------------------------------------------
3-17  brs-agg-r1   10.20.0.12   Bristol   (IOS 15.7)
------------------------------------------------------------------------------
Item: TC-008     Log in as: knelson
configure terminal
 tacacs server TAC-HFD
  key <<TC-008>>
  exit
 tacacs server TAC-MID
  key <<TC-008>>
end
! check: a second SSH session as netadm (TC-002, unchanged) reaches #
write memory

------------------------------------------------------------------------------
3-18  mnc-agg-r1   10.20.0.13   Manchester   (IOS 16.12)
------------------------------------------------------------------------------
Item: TC-008     Log in as: knelson
configure terminal
 tacacs server TAC-HFD
  key <<TC-008>>
  exit
 tacacs server TAC-MID
  key <<TC-008>>
end
! check: a second SSH session as netadm (TC-002, unchanged) reaches #
write memory


… (the rest is in the original file)
```
