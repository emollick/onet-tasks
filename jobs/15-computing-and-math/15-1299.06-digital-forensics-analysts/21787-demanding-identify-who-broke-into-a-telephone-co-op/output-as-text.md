# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Access\_Log\_DHNS-26-0187.xlsx

[Open the file](output/Access_Log_DHNS-26-0187.xlsx) · Excel workbook, 53 KB

**Sheet: Read me**

| Marrowbone Valley Telephone: unauthorized access log |   |   |   |
|---|---|---|---|
| Case DHNS-26-0187. Covers June 20 to July 14, 2026. All times Central (CDT) unless a column says otherwise. Contains personnel and member account information; keep it to people who need it. |   |   |   |
| What this shows |   |   |   |
| Ten times somebody was in who should not have been. They sort into two separate stories. |   |   |   |
| 1. The bank detail changes (sessions 1, 2, 3, 7, 9, 10). Jack OBrien's disabled account was switched back on at the front counter on June 23. The four remote sessions all came over the home internet line shared by Rachel Welch and William Campbell, on one personal laptop that comes to the office … |   |   |   |
| 2. The overseas intruder (sessions 4, 5, 6, 8). An outsider using rented servers in Estonia and the Netherlands, which does not show where the person is. Guessed the password on the reopened account on July 2, copied about 2.74 GB from the file server, and on July 6 exported the full member list. … |   |   |   |
| No session came from Jack OBrien's home line, his badge was not used, and nothing else in these logs ties him to any of it. |   |   |   |
| The money (July 10 capital credit run) |   |   |   |
| Item | Payments | Dollars | Note |
| Sent to the wrong accounts | 18 | 51166.4 | Includes member 409701, worked out from a gap in the register. See Bank changes, note A. |
| Sent back by the receiving bank July 13 | 2 | 5800.85 | Confirm with the co-op's bank that the credit has posted. |
| Still out | 16 | 45365.6 | Counts every payment not shown as returned in the register we were given. |
| Stopped before the run (member 408409) | 1 | 3326.7 | Changed July 6, corrected by Jose Turner July 9 after the member called. Paid to the right account. Not a loss. |
| How sure we are: what the words mean |   |   |   |
| Confirmed | Recorded directly by at least one system we checked the clock on, and nothing contradicts it. |   |   |
| High | Several independent records agree and we found no reasonable explanation that fits better. |   |   |
| Moderate | The best explanation, but a specific alternative has not been ruled out. The alternative is named in the row. |   |   |
| Low | The records fit more than one person about equally well. Do not act on a name. |   |   |
| Not identified | The records do not say. |   |   |
| Limits on what these records can prove |   |   |   |
| • They show accounts, computers and places. They do not show whose hands were on a keyboard. Nobody has been interviewed about these findings, and no PC or laptop has been imaged. |   |   |   |
| • The payment register came by email from Rachel Welch, with the bank status already added. It is one payment and \$4,817.36 short of the batch total billing recorded. Get the list directly from the bank before relying on any status in it. |   |   |   |
| • The firewall clock was about 14 minutes slow from the June 30 restart onward. Every firewall time here has been corrected (see Clock check). Anyone repeating this work without the correction will get wrong homes, including Jack OBrien's for July 6. |   |   |   |
| • Billing audit numbers skip single values throughout (566 times in 2,415 entries, spread over every day and every user). It looks like normal system behavior, but ask the billing vendor to confirm nothing was removed. |   |   |   |
| • Coverage starts June 20 (VPN, Windows, carrier) or June 22 (billing, doors, Wi-Fi). We cannot speak to anything earlier, including the weeks after Jack left on May 29. The only sign from then is that his account was still off on June 21. |   |   |   |
| • The guest Wi-Fi export covers every device in the building. Only the one laptop in question is reported here. |   |   |   |
| Sheets |   |   |   |
| Sessions | The ten sessions, one row each. |   |   |
| Bank changes | Member by member, with dollars. |   |   |
| Log entries | Every entry each session rests on, with file name and line number. |   |   |
| Traced home | How each of the four remote sessions was followed to one house. |   |   |
| Who | Why the evidence points to one person, and what else was considered. |   |   |
| Clock check | The firewall clock correction, for every VPN connection. |   |   |
| Looked at, not counted | Normal staff connections, failed password guessing, and changes that need a question asked. |   |   |
| Sources | Files, hashes and time zones. |   |   |

**Sheet: Sessions**

| Every time somebody was in who should not have been |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Central time. VPN start is the domain controller's approval; VPN end is the firewall disconnect with the clock corrected. Good to within about 2 seconds. Red = bank detail scheme. Yellow = overseas intruder. |   |   |   |   |   |   |   |   |   |   |   |
| No. | Start (Central) | End (Central) | Length (h:mm:ss) | Where it came from | Account and computer | Who was on the other end | How sure | What they did | Why, and what could be wrong | Dollars sent wrong as a result | Key log entries (full list on Log entries) |
| 1 | 2026-06-23 16:51 | 2026-06-23 16:53 | 0:02:03 | Inside the Marrowbone office | Front counter PC, MVT-WS-07 (10.20.4.37), signed in as "helpdesk" | Not identified. Someone in the building who knew the helpdesk password. | Where: Confirmed<br>Part of the bank scheme: High<br>Who: Low | Turned Jack OBrien's disabled account back on and set a new password. Signed off two minutes later. | Place and time are on the domain controller. Nothing shows who was at the counter. The helpdesk password was on a label in the binder at that counter, so it could have been any of many people. Randy was on vacation with no badge activity. This is what made every later remote session possible, and … | 0 | Windows log records 8841919 to 8841930 |
| 2 | 2026-06-24 21:05 | 2026-06-24 21:16 | 0:11:19 | 2217 Leatherwood Creek Rd, Burkesville: home internet line of Rachel Welch and William Campbell (both list this address) | VPN as "jobrien", then billing as "obell". Laptop LAPTOP-R7Q2VN4K, not a co-op machine | Evidence points to Rachel Welch. William Campbell not ruled out for this date. | Where: Confirmed<br>Laptop: High<br>Who: Moderate | Opened the billing system with Olga Bell's login and moved 2 members' bank details to Pathlight \*\*\*\*4471. | Traced through the carrier logs to that line. Same laptop as sessions 7, 9 and 10, and that laptop comes to the office when Rachel does (see Who). No badge record places William elsewhere that night. | 5139.58 | Windows log 8842270; firewall lines 212 and 215; carrier NAT lines 3422 and 3432; DHCP line 88; billing audit 5520717 to 5520722 |
| 3 | 2026-06-25 12:13 | 2026-06-25 12:18 | 0:04:12 | Inside the Marrowbone office, 1st floor billing | Olga Bell's PC, MVT-WS-04 (10.20.4.34), in her own open billing session | Not identified. Someone at Olga's unlocked desk while she was at lunch. | Same scheme: High<br>Who: Low | Moved 2 more members' bank details to Pathlight \*\*\*\*4471. Times shown are the first and last entries; the actual time at the desk may be longer. | Olga says she left about 11:45; her badge shows her back in at 12:49:31. Both changes went to \*\*\*\*4471, the same account used the night before. Nothing shows who sat down. Rachel's own PC has entries at 11:56 and 12:21 and none between, which neither places her at Olga's desk nor rules her out. | 6309.73 | Billing audit 5520819, 5520820, 5520823, 5520825; door sheet rows 157 and 180 |
| 4 | 2026-07-02 03:12 | 2026-07-02 03:12 | 0:00:10 | Estonia (EE): Norrvik Hosting, rented server, 198.51.100.77 | VPN as "jobrien" | Not identified. Outside intruder. | Where: Confirmed to the hosting company<br>Who: Not identified | Guessed the password, connected for 9 seconds, disconnected. No internal system was opened. | This address and its neighbor had been guessing passwords on six nights. The last wrong guess was 03:11:18; "jobrien" worked at 03:12:43. A rented server shows where the traffic came out, not where the person is. | 0 | Windows log 8844405; firewall lines 727 and 728 |
| 5 | 2026-07-02 03:51 | 2026-07-02 04:46 | 0:55:23 | Netherlands (NL): Kestrel Virtual Servers, rented server, 192.0.2.143 | VPN as "jobrien" | Not identified. Outside intruder, very likely the same operation as session 4. | Where: Confirmed to the hosting company<br>Same operation as 4: High<br>Who: Not identified | Probed 58 internal addresses (all blocked), then copied about 2.74 GB from the file server MVT-FS01 in three transfers. File auditing is off, so which files cannot be known from these logs. | Used the freshly guessed password 38 minutes after it was found, with no wrong tries. No link to anyone at the co-op was found. | 0 | Windows log 8844410; firewall lines 730 and 798; firewall lines 731 to 789 (probes), 792, 795, 797 (file copies) |
| 6 | 2026-07-04 01:20 | 2026-07-04 02:12 | 0:52:26 | Netherlands (NL): Kestrel Virtual Servers, 192.0.2.143 | VPN as "jobrien". Computer WIN-8J4FQ0TNPLC | Not identified. Same outside intruder as session 5. | Where: Confirmed to the hosting company<br>Same as 5: High<br>Who: Not identified | Signed in to the terminal server. Tried the billing "admin" login three times and failed each time. Did not get into billing. | Same rented address as session 5. | 0 | Windows log 8844704; firewall lines 874 and 882; billing audit 5521943, 5521945, 5521946 |
| 7 | 2026-07-06 20:29 | 2026-07-06 21:13 | 0:43:45 | 2217 Leatherwood Creek Rd, Burkesville: home internet line of Rachel Welch and William Campbell (both list this address) | VPN as "jobrien", then billing as "obell". Laptop LAPTOP-R7Q2VN4K | Evidence points to Rachel Welch. William Campbell not ruled out for this date. | Where: Confirmed<br>Laptop: High<br>Who: Moderate | Moved 8 members' bank details: 3 to Pathlight \*\*\*\*4471, 4 to Pathlight \*\*\*\*8820, 1 to Greenfield \*\*\*\*0396. Disconnected without signing off, leaving billing open under Olga's login. | Traced through the carrier logs to that line, using the corrected firewall time. Read with the firewall's uncorrected time this session wrongly lands on Jack OBrien's home line (see Traced home). Olga was on vacation. | 16567.4 | Windows log 8845023; firewall lines 995 and 1006; carrier NAT lines 11941 and 11968; DHCP line 321; billing audit 5522135 to 5522163 |
| 8 | 2026-07-06 21:24 | 2026-07-06 22:36 | 1:11:26 | Netherlands (NL): Kestrel Virtual Servers, 192.0.2.201 | VPN as "jobrien". Computer WIN-8J4FQ0TNPLC | Not identified. Same outside intruder as session 6. | Where: Confirmed to the hosting company<br>Same as 6: High<br>Who: Not identified | Landed in the billing screen session 7 left open. Looked at 4 members, then exported the full member list: 11,204 records with name, address, phone, date of birth, SSN and bank account (31.8 MB). 61.4 MB went out over the connection, so the file was probably taken. Changed no bank details. | Same computer name as session 6, same hosting company. Session 7 had closed the laptop connection without signing off, and Windows hands a left-open session to the next sign-in on the same account. That explains how the outsider reached billing without knowing Olga's password. It arrived 12 minutes … | 0 | Windows log 8845024; firewall lines 1008 and 1019; billing audit 5522164 to 5522172 |
| 9 | 2026-07-08 20:40 | 2026-07-08 21:22 | 0:41:38 | 2217 Leatherwood Creek Rd, Burkesville: home internet line of Rachel Welch and William Campbell (both list this address) | VPN as "jobrien", then billing as "obell". Laptop LAPTOP-R7Q2VN4K | Evidence points to Rachel Welch. William Campbell's badge puts him in Monticello. | Where: Confirmed<br>Laptop: High<br>Who: High | Made 8 bank detail changes: 7 new members, and one member from session 7 moved to a different account. | Traced to that line. William's badge was used at the Monticello office at 20:31 and 21:06 (and 19:36, 22:14), about an hour's drive away. Rachel's own co-op laptop was signed in from the same home line from 19:55 to 21:38. Short of certain because a badge is not a person and another visitor to the … | 23149.7 | Windows log 8845615; firewall lines 1076 and 1087; carrier NAT lines 13454 and 13513; DHCP line 321; billing audit 5522499 to 5522520 |
| 10 | 2026-07-12 14:15 | 2026-07-12 14:52 | 0:36:41 | 2217 Leatherwood Creek Rd, Burkesville: home internet line of Rachel Welch and William Campbell (both list this address) | VPN as "jobrien", then billing as "obell". Laptop LAPTOP-R7Q2VN4K | Evidence points to Rachel Welch. William Campbell not ruled out for this date. | Where: Confirmed<br>Laptop: High<br>Who: Moderate | Two days after the money went out, put 15 members' bank details back to the originals, which hid the changes from anyone looking at the current records. Moved no new money. Left 3 members still pointing at the wrong accounts. | Traced through the carrier logs to that line. Same laptop as sessions 2, 7 and 9. A Sunday, so no badge records either way. | 0 | Windows log 8846231; firewall lines 1238 and 1245; carrier NAT lines 16158 and 16184; DHCP line 321; billing audit 5522844 to 5522882 |
|   |   |   |   |   |   |   |   |   | Total | 51166.4 | Should equal the total on Bank changes |
| Not counted above: on July 14 at 02:37:19 and 02:38:03 the overseas intruder (192.0.2.201) tried "jobrien" again and was refused, because Randy had turned the account off at 4:20 PM on July 13 (Windows log 8846572, 8846575). |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Bank changes**

| Bank detail changes, member by member |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 19 members, 20 wrongful changes, all made under Olga Bell's billing login with no form number. Every one went to one of three accounts. Red = bank details on file are still wrong as of July 13. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Member no. | Account type | Original bank and account | Changed to | Changed on (Central) | Session | Billing audit ID | Changed again | Session that set where the money went | July 10 payment went to | Sent to wrong account | Register status | Paid to right account | ACH trace no. | Register line | Put back on (Central) |
| 407426 | Inactive | First Farmers Bk Burkesville \*\*\*\*5284 | Pathlight Online Bank \*\*\*\*4471 | 2026-06-24 21:10 | 2 | 5520719 |   | 2 | Pathlight Online Bank \*\*\*\*4471 | 4006.25 | SETTLED |   | 008300412000407 | 308 | 2026-07-12 14:21 |
| 406297 | Estate | First Farmers Bk Burkesville \*\*\*\*3377 | Pathlight Online Bank \*\*\*\*4471 | 2026-06-24 21:12 | 2 | 5520721 |   | 2 | Pathlight Online Bank \*\*\*\*4471 | 1133.33 | SETTLED |   | 008300412000372 | 273 | 2026-07-12 14:23 |
| 403180 | Inactive | Wolf River CU \*\*\*\*5666 | Pathlight Online Bank \*\*\*\*4471 | 2026-06-25 12:14 | 3 | 5520820 |   | 3 | Pathlight Online Bank \*\*\*\*4471 | 2889.8 | SETTLED |   | 008300412000231 | 132 | 2026-07-12 14:25 |
| 400525 | Estate | First Farmers Bk Burkesville \*\*\*\*4570 | Pathlight Online Bank \*\*\*\*4471 | 2026-06-25 12:18 | 3 | 5520825 |   | 3 | Pathlight Online Bank \*\*\*\*4471 | 3419.93 | SETTLED |   | 008300412000117 | 18 | 2026-07-12 14:27 |
| 408368 | Estate | First Farmers Bk Burkesville \*\*\*\*1264 | Pathlight Online Bank \*\*\*\*8820 | 2026-07-06 20:38 | 7 | 5522138 |   | 7 | Pathlight Online Bank \*\*\*\*8820 | 3201.34 | SETTLED |   | 008300412000442 | 343 | 2026-07-12 14:29 |
| 408792 | Estate | First Farmers Bk Burkesville \*\*\*\*0704 | Pathlight Online Bank \*\*\*\*8820 | 2026-07-06 20:42 | 7 | 5522144 | Greenfield Prepaid Debit \*\*\*\*0396 on Jul 8, 21:15:21 (session 9, audit 5522518) | 9 | Greenfield Prepaid Debit \*\*\*\*0396 | 4166.26 | SETTLED |   | 008300412000469 | 370 | 2026-07-12 14:30 |
| 407043 | Inactive | Wolf River CU \*\*\*\*5316 | Pathlight Online Bank \*\*\*\*4471 | 2026-07-06 20:46 | 7 | 5522148 |   | 7 | Pathlight Online Bank \*\*\*\*4471 | 4162.59 | SETTLED |   | 008300412000395 | 296 | 2026-07-12 14:32 |
| 408461 | Inactive | Dale Hollow Community Bk \*\*\*\*3007 | Pathlight Online Bank \*\*\*\*8820 | 2026-07-06 20:49 | 7 | 5522151 |   | 7 | Pathlight Online Bank \*\*\*\*8820 | 2417.72 | RETURNED (R17) July 13 |   | 008300412000448 | 349 |   |
| 405502 | Estate | First Farmers Bk Burkesville \*\*\*\*6417 | Pathlight Online Bank \*\*\*\*4471 | 2026-07-06 20:54 | 7 | 5522155 |   | 7 | Pathlight Online Bank \*\*\*\*4471 | 1298.75 | SETTLED |   | 008300412000333 | 234 | 2026-07-12 14:33 |
| 408409 | Estate | Peoples Bk of Albany \*\*\*\*3791 | Greenfield Prepaid Debit \*\*\*\*0396 | 2026-07-06 20:58 | 7 | 5522157 |   |   | Peoples Bk of Albany \*\*\*\*3791 |   | SETTLED | 3326.7 | 008300412000444 | 345 | 2026-07-09 10:22 |
| 408608 | Estate | First Farmers Bk Burkesville \*\*\*\*8143 | Pathlight Online Bank \*\*\*\*4471 | 2026-07-06 21:03 | 7 | 5522160 |   | 7 | Pathlight Online Bank \*\*\*\*4471 | 2103.9 | SETTLED |   | 008300412000459 | 360 | 2026-07-12 14:35 |
| 400108 | Estate | Peoples Bk of Albany \*\*\*\*8273 | Pathlight Online Bank \*\*\*\*8820 | 2026-07-06 21:08 | 7 | 5522163 |   | 7 | Pathlight Online Bank \*\*\*\*8820 | 3383.13 | RETURNED (R17) July 13 |   | 008300412000101 | 2 | 2026-07-12 14:37 |
| 402902 | Estate | Peoples Bk of Albany \*\*\*\*1790 | Pathlight Online Bank \*\*\*\*8820 | 2026-07-08 20:47 | 9 | 5522502 |   | 9 | Pathlight Online Bank \*\*\*\*8820 | 3650.28 | SETTLED |   | 008300412000221 | 122 | 2026-07-12 14:38 |
| 402372 | Estate | Wolf River CU \*\*\*\*4110 | Pathlight Online Bank \*\*\*\*4471 | 2026-07-08 20:51 | 9 | 5522504 |   | 9 | Pathlight Online Bank \*\*\*\*4471 | 2289.92 | SETTLED |   | 008300412000201 | 102 | 2026-07-12 14:40 |
| 406801 | Estate | Peoples Bk of Albany \*\*\*\*2180 | Pathlight Online Bank \*\*\*\*8820 | 2026-07-08 20:54 | 9 | 5522507 |   | 9 | Pathlight Online Bank \*\*\*\*8820 | 815.63 | SETTLED |   | 008300412000384 | 285 |   |
| 402369 | Estate | First Farmers Bk Burkesville \*\*\*\*1792 | Pathlight Online Bank \*\*\*\*4471 | 2026-07-08 20:59 | 9 | 5522509 |   | 9 | Pathlight Online Bank \*\*\*\*4471 | 2176.07 | SETTLED |   | 008300412000200 | 101 | 2026-07-12 14:42 |
| 409701 | Not shown | First Farmers Bk Burkesville \*\*\*\*2729 | Greenfield Prepaid Debit \*\*\*\*0396 | 2026-07-08 21:03 | 9 | 5522511 |   | 9 | Greenfield Prepaid Debit \*\*\*\*0396 (note A) | 4817.36 | Not in register |   | 008300412000507 (missing) |   | 2026-07-12 14:44 |
| 407834 | Estate | Peoples Bk of Albany \*\*\*\*1639 | Pathlight Online Bank \*\*\*\*8820 | 2026-07-08 21:07 | 9 | 5522513 |   | 9 | Pathlight Online Bank \*\*\*\*8820 | 3576.52 | SETTLED |   | 008300412000423 | 324 | 2026-07-12 14:45 |
| 405034 | Estate | Peoples Bk of Albany \*\*\*\*4421 | Greenfield Prepaid Debit \*\*\*\*0396 | 2026-07-08 21:11 | 9 | 5522516 |   | 9 | Greenfield Prepaid Debit \*\*\*\*0396 | 1657.66 | SETTLED |   | 008300412000314 | 215 |   |
| Total |   |   |   |   |   |   |   |   |   | 51166.4 |   | 3326.7 |   |   |   |
| Note A. One payment is missing from the register we were given (member 409701) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch total billing recorded on release, July 10 09:05:27 (audit 5522705): 412 payments |   |   |   |   |   |   |   |   |   | 170278 |   |   |   |   |   |
| Total of the register emailed to us: 411 payments |   |   |   |   |   |   |   |   |   | 165461 |   |   |   |   |   |
| Missing payment = batch total less register total |   |   |   |   |   |   |   |   |   | 4817.36 |   |   |   |   |   |
| The register is in member number order and its trace numbers run without a break except for one, 008300412000507, between members 409699 and 409765. Member 409701 falls exactly there, and its bank details were pointing at Greenfield \*\*\*\*0396 when the batch was built. So we treat the missing … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| By receiving account |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Account |   |   | Payments | Dollars sent | Returned | Still out |   |   |   |   |   |   |   |   |   |
| Pathlight Online Bank \*\*\*\*4471 |   |   | 9 | 23480.5 | 0 | 23480.5 |   |   |   |   |   |   |   |   |   |
| Pathlight Online Bank \*\*\*\*8820 |   |   | 6 | 17044.6 | 5800.85 | 11243.8 |   |   |   |   |   |   |   |   |   |
| Greenfield Prepaid Debit \*\*\*\*0396 |   |   | 3 | 10641.3 | 0 | 10641.3 |   |   |   |   |   |   |   |   |   |
| Total |   |   | 18 | 51166.4 | 5800.85 | 45365.6 |   |   |   |   |   |   |   |   |   |
| No other payment in the register went to any of these three accounts. Other members bank with Pathlight too; those have their own account numbers and are not in question. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Log entries**

| Log entries behind each session |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Line = line number in the file as collected (row number for the Excel files). "Time as logged" is untouched; "Central time" is converted and, for the firewall, corrected. |   |   |   |   |   |   |   |
| Session | File | Line | Record or audit ID | Time as logged | Logged in | Central time | What the entry shows |
| 1 | win-security\_DC01-TS01\_20260620-20260714.csv | 308 | 8841919 | 2026-06-23T21:51:18.687Z | UTC | 2026-06-23 16:51 | MVT-DC01 event 4768: helpdesk authenticated from 10.20.4.37 (front counter PC) |
| 1 | win-security\_DC01-TS01\_20260620-20260714.csv | 309 | 8841920 | 2026-06-23T21:51:26.653Z | UTC | 2026-06-23 16:51 | MVT-DC01 event 4624: helpdesk logged on from MVT-WS-07, logon ID 0x4C81D2A |
| 1 | win-security\_DC01-TS01\_20260620-20260714.csv | 310 | 8841921 | 2026-06-23T21:52:06.520Z | UTC | 2026-06-23 16:52 | MVT-DC01 event 4722: helpdesk enabled account jobrien (same logon ID) |
| 1 | win-security\_DC01-TS01\_20260620-20260714.csv | 311 | 8841922 | 2026-06-23T21:52:07.495Z | UTC | 2026-06-23 16:52 | MVT-DC01 event 4738: jobrien changed to Account Enabled |
| 1 | win-security\_DC01-TS01\_20260620-20260714.csv | 312 | 8841927 | 2026-06-23T21:52:43.105Z | UTC | 2026-06-23 16:52 | MVT-DC01 event 4724: helpdesk reset the jobrien password |
| 1 | win-security\_DC01-TS01\_20260620-20260714.csv | 313 | 8841930 | 2026-06-23T21:53:21.432Z | UTC | 2026-06-23 16:53 | MVT-DC01 event 4634: helpdesk logged off |
| 2 | kea-legal\_mrb-access\_20260614-20260714.log | 88 |   | 2026-06-14 03:24:11 | Eastern | 2026-06-14 02:24 | 100.64.13.110 assigned to router 48:22:54:0a:49:75 on circuit MRB-OLT2 0/3/1:14; no later change before the session |
| 2 | mvt-cgn1\_port-blocks\_20260620-20260714.log | 3422 |   | 2026-06-25 01:58:40 | UTC | 2026-06-24 20:58 | 203.0.113.18 ports 14336-15359 assigned to inside address 100.64.13.110 |
| 2 | MVT-FG01\_event-vpn\_20260620-20260714.log | 211 |   | 2026-06-24 21:05:11 | Central, clock right | 2026-06-24 21:05 | VPN sign-in success, jobrien, from 203.0.113.18 |
| 2 | win-security\_DC01-TS01\_20260620-20260714.csv | 463 | 8842270 | 2026-06-25T02:05:11.808Z | UTC | 2026-06-24 21:05 | MVT-DC01 event 6272: access granted, jobrien, from 203.0.113.18. Used as the start time |
| 2 | MVT-FG01\_event-vpn\_20260620-20260714.log | 212 |   | 2026-06-24 21:05:12 | Central, clock right | 2026-06-24 21:05 | Tunnel up from 203.0.113.18 port 14505, given inside address 10.40.9.10, tunnel 1184386 |
| 2 | win-security\_DC01-TS01\_20260620-20260714.csv | 464 | 1190589 | 2026-06-25T02:06:39.698Z | UTC | 2026-06-24 21:06 | MVT-TS01 event 4624: jobrien signed on, type 3, computer LAPTOP-R7Q2VN4K, logon ID 0x5FFDADA |
| 2 | win-security\_DC01-TS01\_20260620-20260714.csv | 465 | 1190594 | 2026-06-25T02:06:40.899Z | UTC | 2026-06-24 21:06 | MVT-TS01 event 4624: jobrien signed on, type 10, logon ID 0x55CE0E6 |
| 2 | cis\_audit\_export\_20260620-20260713.csv | 488 | 5520717 | 2026-06-24 21:08:02 | Central | 2026-06-24 21:08 | obell from 10.20.4.20. Billing login (OK) |
| 2 | cis\_audit\_export\_20260620-20260713.csv | 489 | 5520718 | 2026-06-24 21:09:41 | Central | 2026-06-24 21:09 | obell from 10.20.4.20. Viewed member 407426 |
| 2 | cis\_audit\_export\_20260620-20260713.csv | 490 | 5520719 | 2026-06-24 21:10:11 | Central | 2026-06-24 21:10 | obell from 10.20.4.20. Bank change, member 407426: First Farmers Bk Burkesville \*\*\*\*5284 to Pathlight Online Bank \*\*\*\*4471 |
| 2 | cis\_audit\_export\_20260620-20260713.csv | 491 | 5520720 | 2026-06-24 21:12:19 | Central | 2026-06-24 21:12 | obell from 10.20.4.20. Viewed member 406297 |
| 2 | cis\_audit\_export\_20260620-20260713.csv | 492 | 5520721 | 2026-06-24 21:12:47 | Central | 2026-06-24 21:12 | obell from 10.20.4.20. Bank change, member 406297: First Farmers Bk Burkesville \*\*\*\*3377 to Pathlight Online Bank \*\*\*\*4471 |
| 2 | cis\_audit\_export\_20260620-20260713.csv | 493 | 5520722 | 2026-06-24 21:14:50 | Central | 2026-06-24 21:14 | obell from 10.20.4.20. Billing logout |
| 2 | MVT-FG01\_event-vpn\_20260620-20260714.log | 214 |   | 2026-06-24 21:15:30 | Central, clock right | 2026-06-24 21:15 | RDP to MVT-TS01 (10.20.4.20), 533 s, 6.5 MB out to the user |
| 2 | win-security\_DC01-TS01\_20260620-20260714.csv | 466 | 1190599 | 2026-06-25T02:15:30.024Z | UTC | 2026-06-24 21:15 | MVT-TS01 event 4647: jobrien signed off, logon ID 0x55CE0E6 |
| 2 | win-security\_DC01-TS01\_20260620-20260714.csv | 467 | 1190600 | 2026-06-25T02:15:32.651Z | UTC | 2026-06-24 21:15 | MVT-TS01 event 4634: jobrien session ended, logon ID 0x55CE0E6 |
| 2 | MVT-FG01\_event-vpn\_20260620-20260714.log | 215 |   | 2026-06-24 21:16:30 | Central, clock right | 2026-06-24 21:16 | Tunnel down after 678 s, 7.0 MB out to the user. Used as the end time |
| 2 | mvt-cgn1\_port-blocks\_20260620-20260714.log | 3432 |   | 2026-06-25 02:17:35 | UTC | 2026-06-24 21:17 | Same ports released by 100.64.13.110, after the session ended |
| 2 | subscriber\_circuits\_mrb.csv | 198 | MRB-OLT2 0/3/1:14 |   |   |   | Circuit MRB-OLT2 0/3/1:14: 2217 Leatherwood Crk Rd, Burkesville. Employee plan, E-0117 (William Campbell) |
| 3 | badge\_events\_20260622-20260714.xlsx | 157 | B-2019 | 2026-06-25 07:46:03 | Central | 2026-06-25 07:46 | E-0121 HQ-SIDE: Olga Bell badged in, morning |
| 3 | cis\_audit\_export\_20260620-20260713.csv | 568 | 5520812 | 2026-06-25 11:54:38 | Central | 2026-06-25 11:54 | obell from 10.20.4.34. Address change, member 406157. Last entry before the gap. Olga recalls leaving about 11:45, so ask her if this was hers. Not counted as wrongful. |
| 3 | cis\_audit\_export\_20260620-20260713.csv | 574 | 5520819 | 2026-06-25 12:13:51 | Central | 2026-06-25 12:13 | obell from 10.20.4.34. Viewed member 403180 |
| 3 | cis\_audit\_export\_20260620-20260713.csv | 575 | 5520820 | 2026-06-25 12:14:20 | Central | 2026-06-25 12:14 | obell from 10.20.4.34. Bank change, member 403180: Wolf River CU \*\*\*\*5666 to Pathlight Online Bank \*\*\*\*4471 |
| 3 | cis\_audit\_export\_20260620-20260713.csv | 577 | 5520823 | 2026-06-25 12:17:20 | Central | 2026-06-25 12:17 | obell from 10.20.4.34. Viewed member 400525 |
| 3 | cis\_audit\_export\_20260620-20260713.csv | 579 | 5520825 | 2026-06-25 12:18:03 | Central | 2026-06-25 12:18 | obell from 10.20.4.34. Bank change, member 400525: First Farmers Bk Burkesville \*\*\*\*4570 to Pathlight Online Bank \*\*\*\*4471 |
| 3 | badge\_events\_20260622-20260714.xlsx | 180 | B-2019 | 2026-06-25 12:49:31 | Central | 2026-06-25 12:49 | E-0121 HQ-SIDE: Olga Bell badged back in after lunch |
| 4 | win-security\_DC01-TS01\_20260620-20260714.csv | 1397 | 8844404 | 2026-07-02T08:11:18.151Z | UTC | 2026-07-02 03:11 | MVT-DC01 event 6273: last wrong guess, user "hr", from 198.51.100.77 |
| 4 | MVT-FG01\_event-vpn\_20260620-20260714.log | 726 |   | 2026-07-02 02:58:41 | Central, 14 min 2 s slow | 2026-07-02 03:12 | VPN sign-in success, jobrien, from 198.51.100.77 |
| 4 | win-security\_DC01-TS01\_20260620-20260714.csv | 1398 | 8844405 | 2026-07-02T08:12:43.752Z | UTC | 2026-07-02 03:12 | MVT-DC01 event 6272: access granted, jobrien, from 198.51.100.77. Used as the start time |
| 4 | MVT-FG01\_event-vpn\_20260620-20260714.log | 727 |   | 2026-07-02 02:58:42 | Central, 14 min 2 s slow | 2026-07-02 03:12 | Tunnel up from 198.51.100.77 port 4500, given inside address 10.40.9.10, tunnel 1184565 |
| 4 | MVT-FG01\_event-vpn\_20260620-20260714.log | 728 |   | 2026-07-02 02:58:51 | Central, 14 min 2 s slow | 2026-07-02 03:12 | Tunnel down after 9 s, 0.0 MB out to the user. Used as the end time |
| 5 | MVT-FG01\_event-vpn\_20260620-20260714.log | 729 |   | 2026-07-02 03:37:05 | Central, 14 min 2 s slow | 2026-07-02 03:51 | VPN sign-in success, jobrien, from 192.0.2.143 |
| 5 | win-security\_DC01-TS01\_20260620-20260714.csv | 1399 | 8844410 | 2026-07-02T08:51:07.084Z | UTC | 2026-07-02 03:51 | MVT-DC01 event 6272: access granted, jobrien, from 192.0.2.143. Used as the start time |
| 5 | MVT-FG01\_event-vpn\_20260620-20260714.log | 730 |   | 2026-07-02 03:37:06 | Central, 14 min 2 s slow | 2026-07-02 03:51 | Tunnel up from 192.0.2.143 port 4500, given inside address 10.40.9.10, tunnel 1184590 |
| 5 | MVT-FG01\_event-vpn\_20260620-20260714.log | 731 |   | 2026-07-02 03:38:41 | Central, 14 min 2 s slow | 2026-07-02 03:52 | First of 58 blocked probes to 58 inside addresses (lines 731 to 789, except 755) |
| 5 | MVT-FG01\_event-vpn\_20260620-20260714.log | 789 |   | 2026-07-02 03:43:14 | Central, 14 min 2 s slow | 2026-07-02 03:57 | Last blocked probe |
| 5 | MVT-FG01\_event-vpn\_20260620-20260714.log | 792 |   | 2026-07-02 04:04:53 | Central, 14 min 2 s slow | 2026-07-02 04:18 | SMB to MVT-FS01 (10.20.4.15), 945 s, 1,142.0 MB out to the user |
| 5 | MVT-FG01\_event-vpn\_20260620-20260714.log | 795 |   | 2026-07-02 04:18:18 | Central, 14 min 2 s slow | 2026-07-02 04:32 | SMB to MVT-FS01 (10.20.4.15), 758 s, 987.0 MB out to the user |
| 5 | MVT-FG01\_event-vpn\_20260620-20260714.log | 797 |   | 2026-07-02 04:30:46 | Central, 14 min 2 s slow | 2026-07-02 04:44 | SMB to MVT-FS01 (10.20.4.15), 703 s, 611.0 MB out to the user |
| 5 | MVT-FG01\_event-vpn\_20260620-20260714.log | 798 |   | 2026-07-02 04:32:28 | Central, 14 min 2 s slow | 2026-07-02 04:46 | Tunnel down after 3,322 s, 2,743.1 MB out to the user. Used as the end time |
| 6 | MVT-FG01\_event-vpn\_20260620-20260714.log | 873 |   | 2026-07-04 01:06:12 | Central, 14 min 2 s slow | 2026-07-04 01:20 | VPN sign-in success, jobrien, from 192.0.2.143 |
| 6 | win-security\_DC01-TS01\_20260620-20260714.csv | 1530 | 8844704 | 2026-07-04T06:20:14.769Z | UTC | 2026-07-04 01:20 | MVT-DC01 event 6272: access granted, jobrien, from 192.0.2.143. Used as the start time |
| 6 | MVT-FG01\_event-vpn\_20260620-20260714.log | 874 |   | 2026-07-04 01:06:13 | Central, 14 min 2 s slow | 2026-07-04 01:20 | Tunnel up from 192.0.2.143 port 4500, given inside address 10.40.9.10, tunnel 1184600 |
| 6 | win-security\_DC01-TS01\_20260620-20260714.csv | 1531 | 1190713 | 2026-07-04T06:27:29.549Z | UTC | 2026-07-04 01:27 | MVT-TS01 event 4624: jobrien signed on, type 3, computer WIN-8J4FQ0TNPLC, logon ID 0x96E37FF |
| 6 | win-security\_DC01-TS01\_20260620-20260714.csv | 1532 | 1190714 | 2026-07-04T06:27:30.825Z | UTC | 2026-07-04 01:27 | MVT-TS01 event 4624: jobrien signed on, type 10, logon ID 0x5D60B74 |
| 6 | cis\_audit\_export\_20260620-20260713.csv | 1498 | 5521943 | 2026-07-04 01:31:14 | Central | 2026-07-04 01:31 | admin from 10.20.4.20. Billing login (FAILED - bad password) |
| 6 | cis\_audit\_export\_20260620-20260713.csv | 1499 | 5521945 | 2026-07-04 01:31:52 | Central | 2026-07-04 01:31 | admin from 10.20.4.20. Billing login (FAILED - bad password) |
| 6 | cis\_audit\_export\_20260620-20260713.csv | 1500 | 5521946 | 2026-07-04 01:33:20 | Central | 2026-07-04 01:33 | admin from 10.20.4.20. Billing login (FAILED - bad password) |
| 6 | MVT-FG01\_event-vpn\_20260620-20260714.log | 880 |   | 2026-07-04 01:55:12 | Central, 14 min 2 s slow | 2026-07-04 02:09 | RDP to MVT-TS01 (10.20.4.20), 2507 s, 12.9 MB out to the user |
| 6 | win-security\_DC01-TS01\_20260620-20260714.csv | 1533 | 1190719 | 2026-07-04T07:09:14.484Z | UTC | 2026-07-04 02:09 | MVT-TS01 event 4647: jobrien signed off, logon ID 0x5D60B74 |
| 6 | win-security\_DC01-TS01\_20260620-20260714.csv | 1534 | 1190721 | 2026-07-04T07:09:16.434Z | UTC | 2026-07-04 02:09 | MVT-TS01 event 4634: jobrien session ended, logon ID 0x5D60B74 |

… (132 more rows in the original file)

**Sheet: Traced home**

| Following the four remote sessions to one house |   |   |   |   |
|---|---|---|---|---|
| The co-op's home internet customers share two public addresses. The port number and the exact time together identify one customer line. |   |   |   |   |
| Step | Session 2 | Session 7 | Session 9 | Session 10 |
| 1. Start (domain controller, Central) | 2026-06-24 21:05 | 2026-07-06 20:29 | 2026-07-08 20:40 | 2026-07-12 14:15 |
| 2. Public address and port (firewall) | 203.0.113.18 port 14505<br>line 212 | 203.0.113.19 port 38238<br>line 995 | 203.0.113.19 port 22607<br>line 1076 | 203.0.113.19 port 52266<br>line 1238 |
| 3. Same moment in UTC, for the carrier log | 2026-06-25 02:05 | 2026-07-07 01:29 | 2026-07-09 01:40 | 2026-07-12 19:15 |
| 4. Who held that port (carrier NAT) | 100.64.13.110<br>ports 14336-15359<br>line 3422 | 100.64.13.74<br>ports 37888-38911<br>line 11941 | 100.64.13.74<br>ports 22528-23551<br>line 13454 | 100.64.13.74<br>ports 52224-53247<br>line 16158 |
| 5. Held from (Central) | 2026-06-24 20:58 | 2026-07-06 20:23 | 2026-07-08 19:51 | 2026-07-12 14:10 |
| 6. Held until (Central) | 2026-06-24 21:17 | 2026-07-06 21:16 | 2026-07-08 21:44 | 2026-07-12 14:57 |
| 7. Session ended (Central, corrected) | 2026-06-24 21:16 | 2026-07-06 21:13 | 2026-07-08 21:22 | 2026-07-12 14:52 |
| 8. Router on that inside address (DHCP) | 48:22:54:0a:49:75<br>assigned 2026-06-14 02:24:11 Central<br>line 88 | 48:22:54:0a:49:75<br>assigned 2026-06-30 17:54:23 Central<br>line 321 | 48:22:54:0a:49:75<br>assigned 2026-06-30 17:54:23 Central<br>line 321 | 48:22:54:0a:49:75<br>assigned 2026-06-30 17:54:23 Central<br>line 321 |
| 9. Circuit | MRB-OLT2 0/3/1:14 | MRB-OLT2 0/3/1:14 | MRB-OLT2 0/3/1:14 | MRB-OLT2 0/3/1:14 |
| 10. Service address | 2217 Leatherwood Crk Rd, Burkesville | 2217 Leatherwood Crk Rd, Burkesville | 2217 Leatherwood Crk Rd, Burkesville | 2217 Leatherwood Crk Rd, Burkesville |
| 11. Laptop (terminal server) | LAPTOP-R7Q2VN4K | LAPTOP-R7Q2VN4K | LAPTOP-R7Q2VN4K | LAPTOP-R7Q2VN4K |
| If the firewall clock were NOT corrected | Same result. Clock was right before June 30 | WRONG: 640 Judio Rd, Jack OBrien's address on file (carrier line 11897) | Same result (ports held since 19:51:02) | WRONG: an unrelated member's line |
| The house. Circuit MRB-OLT2 0/3/1:14 is on an employee plan credited to E-0117, William Campbell. The staff list gives 2217 Leatherwood Creek Rd as the home address of both Rachel Welch (E-0112) and William Campbell (E-0117). |   |   |   |   |
| Cross-check. Both of them also work from home over the VPN on their own accounts and co-op laptops, and those connections trace to this same circuit. So the method finds the right house when we know the answer. |   |   |   |   |
| July 6 and Jack OBrien. His line did hold that port earlier in the evening, but gave it up at 20:19:40. The session was approved at 20:29:17 by the domain controller, whose clock was right. By then the port belonged to the Welch/Campbell line (from 20:23:31). |   |   |   |   |
| The inside address changed on June 30 (100.64.13.110 to 100.64.13.74) because the whole area re-registered that evening, about when the firewall and servers restarted. The router and circuit stayed the same. |   |   |   |   |

**Sheet: Who**

| Who was on the laptop |   |   |   |   |   |
|---|---|---|---|---|---|
| The computer name LAPTOP-R7Q2VN4K appears in all four remote sessions. It is not a co-op machine. It also joined the guest Wi-Fi at the office. |   |   |   |   |   |
| 1. The laptop comes to the office when Rachel Welch does |   |   |   |   |   |
| Date | Rachel badged in (door row) | Laptop joined guest Wi-Fi | Laptop left Wi-Fi | Minutes after Rachel | William Campbell that day |
| 2026-06-23 | 08:03:17 (row 72) | 08:11:52 (line 42) | 17:06:20 (line 68) | 8.6 | At the warehouse door 07:10 |
| 2026-06-25 | 08:02:44 (row 166) | 08:09:30 (line 126) | 16:58:47 (line 163) | 6.8 | At the warehouse door 06:54 |
| 2026-07-01 | 10:17:26 (row 361) | 10:24:38 (line 289) | 17:31:15 (line 302) | 7.2 | At Monticello all day: badges 07:48, 08:02, 12:51, 15:20, 18:06. Rachel came in late, at 10:17, and was the only person to badge in at HQ between 08:15 and noon. The laptop appeared 7 minutes later. |
| 2026-07-07 | 07:33:50 (row 482) | 07:41:06 (line 379) | 16:49:02 (line 418) | 7.3 | At the warehouse door 06:52 |
| 2026-07-09 | 08:41:09 (row 590) | 08:50:13 (line 474) | 17:12:33 (line 497) | 9.1 | At the warehouse door 07:03 |
| 2026-07-10 | 07:58:20 (row 627) | 08:05:41 (line 499) | 12:20:08 (line 523) | 7.3 | At the warehouse door 07:11 |
| Six days out of six, 7 to 9 minutes after her badge, always on the access point that covers accounting and the board room (2F-EAST). No other employee's arrivals match. It was never seen on a day she was away. It was not seen on the other 9 days she badged in, so it does not come in every day. |   |   |   |   |   |
| 2. July 8: William Campbell was somewhere else |   |   |   |   |   |
| Time (Central) | What | Where |   |   | Source |
| 19:36 and 19:39 | William's badge | Monticello central office |   |   | Door rows 557, 558 |
| 19:55 to 21:38 | Rachel's own VPN session on her co-op laptop | Welch/Campbell home line |   |   | Windows log 8845614 and 1190794 |
| 20:31 | William's badge | Monticello central office |   |   | Door row 560 |
| 20:40 to 21:22 | Session 9 on LAPTOP-R7Q2VN4K | Welch/Campbell home line |   |   | See Log entries |
| 21:06 | William's badge | Monticello equipment room |   |   | Door row 561 |
| 22:14 | William's badge | Monticello central office |   |   | Door row 563 |
| Monticello is about 45 road miles from Burkesville; the door controller notes say to allow an hour each way. |   |   |   |   |   |
| 3. Each person considered |   |   |   |   |   |
| Person | What the records show |   |   |   |   |
| Rachel Welch | Points to her: the home line, the laptop that comes in with her, and being online from that house during session 9. She also built and released the July 10 batch, which is her job and proves nothing by itself. Not shown: her hands on the keyboard, ownership of the laptop, or any link to the three … |   |   |   |   |
| William Campbell | Same home line. His badge puts him in Monticello during session 9, and again on July 1 while the laptop was at the Marrowbone office. Nothing else points to him. Not ruled out for sessions 2, 7 and 10 on location alone. |   |   |   |   |
| Someone else in or visiting the house | Cannot be excluded from logs. It would have to be someone with access to a laptop that arrives at the office with Rachel. |   |   |   |   |
| Jack OBrien | None of the ten sessions came from his home line. No badge of his appears in the door log. His account was off until someone inside the office turned it on and changed the password. He may still know the helpdesk password, so the records do not by themselves rule him out of session 1, but nothing … |   |   |   |   |
| The overseas intruder | Real, and responsible for sessions 4, 5, 6 and 8. Did not know the billing passwords (three failed tries on July 4) and changed no bank details. Could not have used the account before June 23, when it was turned on from inside. |   |   |   |   |
| Olga Bell | Her billing login was used throughout, but her own remote work came from a home cable line in Albany, where she lives, on her co-op laptop. On vacation July 6 to 10. Her password was on a card in her desk drawer and her PC is left unlocked. |   |   |   |   |
| Jose Turner | Own sessions trace to his own home and laptop. His one helpdesk use in the log (June 26, e0143, from his own PC) matches what he said. He reversed one wrongful change. |   |   |   |   |
| Randy Zhou | Own sessions trace to his own home and laptop. No badge activity the week of June 22. Turned the account off July 13. |   |   |   |   |
| 4. What would settle it |   |   |   |   |   |
| The names on Pathlight \*\*\*\*4471, Pathlight \*\*\*\*8820 and Greenfield \*\*\*\*0396 (the Sheriff can get these with legal process), and a forensic examination of LAPTOP-R7Q2VN4K, Wi-Fi address a4:6b:b6:3e:91:0c. |   |   |   |   |   |

**Sheet: Clock check**

| Firewall clock correction |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each VPN sign-in is recorded twice: by the firewall, and by the domain controller, whose clock matched Aaron's reference on July 14. The gap is the firewall's error. |   |   |   |   |   |   |
| Before the June 30 restart the two agree. From the firewall restart (line 569, June 30) it runs 14:00 slow, drifting to 14:07 by July 14, when Aaron measured 14:07 against his laptop. The correction used is the one measured at each session's own sign-in. |   |   |   |   |   |   |
| Firewall line | User | Firewall time | Domain controller time | Firewall slow by (s) | Windows record | Note |
| 115 | obell | 2026-06-22 18:05 | 2026-06-22 18:05 | 1 | 8841658 |   |
| 122 | wcampbell | 2026-06-22 18:47 | 2026-06-22 18:47 | 0 | 8841659 |   |
| 171 | jturner | 2026-06-23 19:20 | 2026-06-23 19:20 | 0 | 8841934 |   |
| 212 | jobrien | 2026-06-24 21:05 | 2026-06-24 21:05 | 0 | 8842270 | Unauthorized session 2 |
| 243 | alewis | 2026-06-25 20:11 | 2026-06-25 20:11 | 0 | 8842559 |   |
| 283 | rwelch | 2026-06-26 19:41 | 2026-06-26 19:41 | 0 | 8842922 |   |
| 388 | rzhou | 2026-06-28 13:10 | 2026-06-28 13:10 | 1 | 8843018 |   |
| 484 | obell | 2026-06-29 18:32 | 2026-06-29 18:32 | 0 | 8843472 |   |
| 497 | rwelch | 2026-06-29 20:14 | 2026-06-29 20:14 | 0 | 8843474 |   |
| 574 | rzhou | 2026-06-30 18:51 | 2026-06-30 19:05 | 841 | 8843866 |   |
| 668 | jturner | 2026-07-01 18:08 | 2026-07-01 18:22 | 841 | 8844336 |   |
| 684 | wcampbell | 2026-07-01 21:19 | 2026-07-01 21:33 | 842 | 8844337 |   |
| 727 | jobrien | 2026-07-02 02:58 | 2026-07-02 03:12 | 842 | 8844405 | Unauthorized session 4 |
| 730 | jobrien | 2026-07-02 03:37 | 2026-07-02 03:51 | 842 | 8844410 | Unauthorized session 5 |
| 820 | rzhou | 2026-07-02 21:00 | 2026-07-02 21:14 | 842 | 8844703 |   |
| 874 | jobrien | 2026-07-04 01:06 | 2026-07-04 01:20 | 842 | 8844704 | Unauthorized session 6 |
| 920 | rzhou | 2026-07-05 09:48 | 2026-07-05 10:02 | 843 | 8844709 |   |
| 941 | alewis | 2026-07-05 14:48 | 2026-07-05 15:02 | 844 | 8844712 |   |
| 987 | jturner | 2026-07-06 19:23 | 2026-07-06 19:38 | 844 | 8845022 |   |
| 995 | jobrien | 2026-07-06 20:15 | 2026-07-06 20:29 | 844 | 8845023 | Unauthorized session 7 |
| 1008 | jobrien | 2026-07-06 21:10 | 2026-07-06 21:24 | 844 | 8845024 | Unauthorized session 8 |
| 1037 | wcampbell | 2026-07-07 18:58 | 2026-07-07 19:12 | 844 | 8845331 |   |
| 1069 | rwelch | 2026-07-08 19:41 | 2026-07-08 19:55 | 846 | 8845614 |   |
| 1076 | jobrien | 2026-07-08 20:26 | 2026-07-08 20:40 | 845 | 8845615 | Unauthorized session 9 |
| 1093 | rzhou | 2026-07-08 21:35 | 2026-07-08 21:49 | 845 | 8845618 |   |
| 1132 | jturner | 2026-07-09 18:41 | 2026-07-09 18:55 | 845 | 8845868 |   |
| 1143 | rwelch | 2026-07-09 19:53 | 2026-07-09 20:07 | 845 | 8845871 |   |
| 1193 | rzhou | 2026-07-11 09:06 | 2026-07-11 09:20 | 847 | 8846230 |   |
| 1238 | jobrien | 2026-07-12 14:01 | 2026-07-12 14:15 | 846 | 8846231 | Unauthorized session 10 |
| 1249 | alewis | 2026-07-12 16:16 | 2026-07-12 16:30 | 846 | 8846234 |   |
| 1289 | rzhou | 2026-07-13 17:48 | 2026-07-13 18:02 | 847 | 8846570 |   |
| 1294 | wcampbell | 2026-07-13 18:16 | 2026-07-13 18:30 | 847 | 8846571 |   |
| Second check: the terminal server's sign-off and disconnect times match the corrected firewall times to within about 2 seconds in every session. |   |   |   |   |   |   |

**Sheet: Looked at, not counted**

| Looked at, not counted |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Listed so nobody has to wonder whether they were missed. |   |   |   |   |   |   |
| 1. Normal staff VPN connections (24) |   |   |   |   |   |   |
| Start (Central) | User | End (Central) | From | Traces to | Laptop | Why not counted |
| 2026-06-22 18:05 | obell | 2026-06-22 18:52 | 198.51.100.212 | Home cable line in Albany, her home town | MVT-LT-09 | Own account, own line, own co-op laptop |
| 2026-06-22 18:47 | wcampbell | 2026-06-22 19:20 | 203.0.113.19 | Own home line | MVT-LT-12 | Own account, own line, own co-op laptop |
| 2026-06-23 19:20 | jturner | 2026-06-23 20:11 | 203.0.113.18 | Own home line | MVT-LT-06 | Own account, own line, own co-op laptop |
| 2026-06-25 20:11 | alewis | 2026-06-25 20:49 | 203.0.113.19 | Own home line | MVT-LT-01 | Own account, own line, own co-op laptop |
| 2026-06-26 19:41 | rwelch | 2026-06-26 20:58 | 203.0.113.18 | Own home line | MVT-LT-05 | Own account, own line, own co-op laptop |
| 2026-06-28 13:10 | rzhou | 2026-06-28 15:02 | 203.0.113.19 | Own home line | MVT-LT-10 | Own account, own line, own co-op laptop |
| 2026-06-29 18:32 | obell | 2026-06-29 19:47 | 198.51.100.212 | Home cable line in Albany, her home town | MVT-LT-09 | Own account, own line, own co-op laptop |
| 2026-06-29 20:14 | rwelch | 2026-06-29 21:02 | 203.0.113.19 | Own home line | MVT-LT-05 | Own account, own line, own co-op laptop |
| 2026-06-30 19:05 | rzhou | 2026-06-30 22:51 | 203.0.113.19 | Own home line | MVT-LT-10 | Own account, own line, own co-op laptop |
| 2026-07-01 18:22 | jturner | 2026-07-01 19:33 | 203.0.113.18 | Own home line | MVT-LT-06 | Own account, own line, own co-op laptop |
| 2026-07-01 21:33 | wcampbell | 2026-07-01 22:08 | 203.0.113.19 | Own home line | MVT-LT-12 | Own account, own line, own co-op laptop |
| 2026-07-02 21:14 | rzhou | 2026-07-02 22:30 | 203.0.113.19 | Own home line | MVT-LT-10 | Own account, own line, own co-op laptop |
| 2026-07-05 10:02 | rzhou | 2026-07-05 11:40 | 203.0.113.18 | Own home line | MVT-LT-10 | Own account, own line, own co-op laptop |
| 2026-07-05 15:02 | alewis | 2026-07-05 15:58 | 203.0.113.18 | Own home line | MVT-LT-01 | Own account, own line, own co-op laptop |
| 2026-07-06 19:38 | jturner | 2026-07-06 20:47 | 203.0.113.18 | Own home line | MVT-LT-06 | Own account, own line, own co-op laptop |
| 2026-07-07 19:12 | wcampbell | 2026-07-07 19:51 | 203.0.113.18 | Own home line | MVT-LT-12 | Own account, own line, own co-op laptop |
| 2026-07-08 19:55 | rwelch | 2026-07-08 21:38 | 203.0.113.19 | Own home line | MVT-LT-05 | Own account, own line, own co-op laptop. Same time as session 9 |
| 2026-07-08 21:49 | rzhou | 2026-07-08 22:40 | 203.0.113.19 | Own home line | MVT-LT-10 | Own account, own line, own co-op laptop |
| 2026-07-09 18:55 | jturner | 2026-07-09 19:40 | 203.0.113.18 | Own home line | MVT-LT-06 | Own account, own line, own co-op laptop |
| 2026-07-09 20:07 | rwelch | 2026-07-09 21:11 | 203.0.113.18 | Own home line | MVT-LT-05 | Own account, own line, own co-op laptop |
| 2026-07-11 09:20 | rzhou | 2026-07-11 11:05 | 203.0.113.19 | Own home line | MVT-LT-10 | Own account, own line, own co-op laptop |
| 2026-07-12 16:30 | alewis | 2026-07-12 17:21 | 203.0.113.18 | Own home line | MVT-LT-01 | Own account, own line, own co-op laptop |
| 2026-07-13 18:02 | rzhou | 2026-07-13 23:12 | 203.0.113.19 | Own home line | MVT-LT-10 | Own account, own line, own co-op laptop |
| 2026-07-13 18:30 | wcampbell | 2026-07-13 18:58 | 203.0.113.19 | Own home line | MVT-LT-12 | Own account, own line, own co-op laptop |
| 2. Password guessing from 198.51.100.77 and .81 (Estonia). Knocking, not in |   |   |   |   |   |   |
| Night | Wrong guesses | First (Central) | Last (Central) | Result |   |   |
| 2026-06-21 | 40 | 2026-06-21 02:07 | 2026-06-21 02:47 | Nothing opened |   |   |
| 2026-06-28 | 40 | 2026-06-28 02:12 | 2026-06-28 02:53 | Nothing opened |   |   |
| 2026-06-29 | 40 | 2026-06-29 02:09 | 2026-06-29 02:46 | Nothing opened |   |   |
| 2026-06-30 | 40 | 2026-06-30 02:14 | 2026-06-30 02:53 | Nothing opened |   |   |
| 2026-07-01 | 40 | 2026-07-01 02:09 | 2026-07-01 02:51 | Nothing opened |   |   |
| 2026-07-02 | 29 | 2026-07-02 02:42 | 2026-07-02 03:11 | Guessed jobrien at 03:12:43 (session 4) |   |   |
| Total | 229 |   |   |   |   |   |
| On June 21 "jobrien" was refused because the account was disabled. From June 28 it was refused only for a wrong password, because it had been turned back on. No other account was guessed. The log also holds 689 connection errors from random internet addresses that never reached a sign-in, and three … |   |   |   |   |   |   |
| 3. Bank changes worth one question each |   |   |   |   |   |   |
| When (Central) | User | Member | Audit ID | Changed to | Note in billing | Why it is not counted, and what to ask |
| 2026-07-01 14:39 | obell | 403555 | 5521720 | First Farmers Bk Burkesville \*\*\*\*7290 | None | No form number, but made at Olga's desk on a day she was in, to an account used by nobody else. Ask Olga for the paperwork. |
| 2026-07-13 11:47 | jturner | 404854 | 5522968 | Peoples Bk of Albany \*\*\*\*0939 | None | No form number. Made by Jose from his own PC, after the run. Ask Jose for the paperwork. |
| 2026-07-09 10:22 | jturner | 408409 | 5522561 | Peoples Bk of Albany \*\*\*\*3791 | mbr called re confirmation letter, form DD-26-0431 | Jose's correction of a wrongful change, to the original account. The form number he entered was already used on June 30 for member 407645; probably a typing slip. Ask Jose. |
| All other bank changes in the period carry a form number or "per phone" note and go to accounts that do not repeat. |   |   |   |   |   |   |

**Sheet: Sources**

| Files relied on |   |   |   |   |
|---|---|---|---|---|
| All eleven files that Aaron Petrov hashed on July 14 were re-hashed before use and match his notes. Working copies only; nothing was altered. |   |   |   |   |
| File | Lines or rows | SHA-256 | Match to notes | Clock and use |
| MVT-FG01\_event-vpn\_20260620-20260714.log | 1348 | 8f6968aa2a0da5da9687a384b2e856b12cb74a64617287c804e04caddbef80b6 | Yes | Central, device clock. About 14 min slow from June 30 |
| mvt-cgn1\_port-blocks\_20260620-20260714.log | 17433 | 2b830cf4d2dc60cd92d8a49ff0c9a9cfd07821fed67846b9e75c52232385c38b | Yes | UTC, correct. Central = minus 5 hours |
| kea-legal\_mrb-access\_20260614-20260714.log | 554 | 1db53bd576578773986e15ce1bd69a0685ec60b4ec312ea23965c63e3b92d765 | Yes | Eastern, correct. Central = minus 1 hour. Renewals were stripped at collection |
| win-security\_DC01-TS01\_20260620-20260714.csv | 2452 | 04321b59b691fda67c1b32ddd0ea139c417938c0b63b99f188e48ea6eb676062 | Yes | UTC, correct to 1 second |
| cis\_audit\_export\_20260620-20260713.csv | 2415 | cf5fa5a4355b7af534ab28761a6a92991f3b0d5043302ccbb8947bf07e62b0c2 | Yes | Central, correct to 1 second |
| badge\_events\_20260622-20260714.xlsx | 725 | 2c4ae20fc942da08856516ac36b2981ebfba58d99b9ba2a15253ab155c15c574 | Yes | Central for both sites, correct to 1 second |
| mvt-guest\_wifi\_clients\_20260622-20260714.csv | 589 | 2f1ef6d32fb090e739fc8e088ec151254573dea55020b49cd5ad424e1a6ca2d9 | Yes | Central, correct |
| subscriber\_circuits\_mrb.csv | 232 | 38872184dff2d90eb928fc1b32646ca557c2d2e929e25dc4e80d3c635873b19c | Yes | Circuit to address. No customer names pulled |
| ach\_register\_CC-2026-07.csv | 411 | eaf5570f0fdf180ba3905274a758037b550b484a450b42804621f5ba60c29d55 | Yes | Emailed by Rachel Welch. Not independently verified |
| mvtc\_staff\_and\_leave.xlsx | 31 | 0f725947c350631ab6dcd625bfe78912d055175d465da4f4f14a76e1baeab876 | Yes | Anita Lewis, July 14 |
| ip\_lookups.txt | 38 | 46399a444b531142af7358c6a0449721418d448c0f6467987982a0d9015764eb | Yes | Registry lookups by Aaron Petrov |
| collection\_notes\_DHNS-26-0187.docx |   | d2f78fe6e207fb8b7bae6b4e379d62b0e597c5d765dcc78fa1c8d9196fd8d282 | No hash in notes | Aaron Petrov's notes. No hash was recorded for this file; the one shown is as received |

## Memo\_Anita\_Lewis\_DHNS-26-0187.docx

[Open the file](output/Memo_Anita_Lewis_DHNS-26-0187.docx) · Word document, 40 KB

**Memo: who got into Marrowbone Valley’s systems**

**To:** Anita Lewis, General Manager, Marrowbone Valley Telephone Cooperative  
**From:** Dale Hollow Network Services, Security Services  
**Date:** July 16, 2026 **Case:** DHNS-26-0187 **Confidential: for you and the co-op’s attorney**

| **Before Friday’s meeting:** please do not share this memo with Rachel Welch or William Campbell, and please do not hold the 10:00 meeting with Rachel in it. The reason is below. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

##### The short answer

Two different parties got in. Nothing in the records points to Jack OBrien.

**The bank detail changes point to Rachel Welch.** We think it is highly likely. It is not proven, and she has not been asked for her side. The remote break-ins that changed the bank details came from the home internet line she shares with William Campbell, on a personal laptop that comes to your office when she does.

**A separate outside intruder, using rented servers overseas, took data.** We cannot identify them. They guessed the password on Jack’s old account after someone inside your office had turned it back on. They copied files and your full member list. They changed no bank details.

##### Why the evidence points to Rachel

- **The house.** Four sessions on Jack’s account handled the bank details: June 24, July 6, July 8 and July 12. Our own network records trace all four to the internet line at the address both Rachel and William list as home.

- **The laptop.** All four used the same computer, which is not a co-op machine. It joined your guest Wi-Fi on six days, each time 7 to 9 minutes after Rachel badged in, near accounting. No one else’s arrivals match. On one of those days, July 1, William’s badge was in use in Monticello.

- **July 8.** While that laptop was changing bank details from the house (8:40 to 9:22 PM), William’s badge was in use at the Monticello office, about an hour away. Rachel’s own co-op laptop was signed in from the house at the same time.

- **July 12.** Two days after the money went out, the same laptop put 15 members’ bank details back to the originals.

**What we cannot show.** Logs show machines and places, not hands on a keyboard. We cannot rule out someone else using that laptop in that house, or William on the three other dates. Two steps happened inside your office, and we cannot say who did them: turning Jack’s account back on from the front counter PC (June 23, 4:52 PM), and two bank changes at Olga Bell’s unlocked desk while she was at lunch (June 25).

##### Why not Jack, and what Randy got right

None of the break-ins came from Jack’s home line, and his badge does not appear in the door records. His account was off until someone in the building turned it on and gave it a new password. He may still know the helpdesk password, so the logs alone cannot clear him of that one step, but he would have had to be at your front counter to do it. One caution for whoever checks our work: the firewall’s clock was running 14 minutes slow. Without correcting for that, the July 6 session appears to come from Jack’s house. It did not.

Randy is right that outsiders were in. After guessing passwords on six nights they got in on July 2 through rented servers in Estonia and the Netherlands, which does not tell us where the person is. They copied about 2.7 GB from your file server; we cannot tell which files. On July 6 they landed in a billing screen the earlier session had left open and exported **11,204 member records with names, Social Security numbers, dates of birth and bank accounts**. Treat that list as stolen. We found no sign the two parties were working together, but cannot rule it out.

##### What it cost

| **July 10 capital credit payments**     | **Payments** | **Dollars**     |
|-----------------------------------------|--------------|-----------------|
| Sent to the wrong accounts              | 18           | \$51,166.44     |
| Sent back by the receiving bank July 13 | 2            | \$5,800.85      |
| **Still out**                           | **16**       | **\$45,365.59** |

The payment list we were given came from Rachel. It is one payment short of the batch total in billing: \$4,817.36, which fits a member whose bank details had been changed. We count it above. Your bank can confirm it, and which payments have really settled. None of this includes the cost of the member data loss.

##### What to do next

1.  **Today: call the co-op’s bank yourself.** Ask them to recall the 16 payments and to send their own copy of the July 10 file straight to you. The usual window to reverse this kind of payment is five banking days, which would end Friday, July 17. The bank will know what still applies.

2.  **Today: call your attorney.** Losing Social Security numbers usually means a legal duty to notify members, and phone companies can also owe notice to federal agencies, some of it within seven business days. Your attorney should confirm what applies and when. Tell your insurer too.

3.  **By Friday: our advice is to send Rachel home, on leave and not fired.** Have your attorney agree to the wording first. Collect her co-op laptop, keys and badge, and cut off her access at the same moment. Do not question her or ask for the personal laptop; leave both to the Sheriff.

4.  **Do not act against anyone else on this evidence,** including William, Olga and Jack. Because William shares the home, keep him out of it until the Sheriff has been in touch.

5.  **Give the Sheriff this memo and the workbook, through your attorney.** The fastest proof is the names on the three receiving accounts: Pathlight ending 4471 and 8820, and Greenfield ending 0396. The personal laptop is next.

6.  **Keep the evidence.** Nobody should wipe, reset or replace the front counter PC, Olga’s or Rachel’s PC, Rachel’s co-op laptop, or the servers until we have copied them. Save any camera footage from June 23 and 25.

7.  **Close the doors.** Have Randy change every password, starting with helpdesk and billing, turn the VPN off until it asks for a second proof of identity, and remove the password label and Olga’s index card after photographing them. Hold all payment runs until two people check every bank change since June 22. Three members’ records are **still wrong**: 405034, 406801 and 408461.

8.  **Make the members whole.** The 18 members have not had their money. Your attorney can advise on timing.

The workbook that goes with this memo lists each break-in, each member’s bank change and the log entries behind them.
