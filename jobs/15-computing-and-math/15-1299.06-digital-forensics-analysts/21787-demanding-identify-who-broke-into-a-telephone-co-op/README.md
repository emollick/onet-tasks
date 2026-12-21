# Identify who broke into a telephone co-op

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Digital Forensics Analysts](../README.md) › demanding assignment for O\*NET task 21787

> **O\*NET task:** Analyze log files or other digital information to identify the perpetrators of network intrusions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use firewall, carrier, Windows, billing and door records to work out who was behind each unauthorized session at a rural telephone co-op, and how certain that is. |
|:---|:---|
| Employer (invented) | Dale Hollow Network Services, Burkesville, KY |
| To hand over | Excel workbook of sessions and bank detail changes, and a Word memo of up to two pages |
| Time a person needs from scratch | **21 hours** (three estimates: 18, 21, 22) |
| Left for a person after the AI | **22 minutes**, so 98.3% of a person's time is saved (three judges: 21 minutes, 22 minutes, 23 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Julia Gardner, jgardner@dalehollownet.example  
> **To:** Forensics desk  
> **Date:** Wednesday, July 15, 2026, 7:52 AM  
> **Subject:** Marrowbone Valley break-in, need to know who it was (DHNS-26-0187)
>
> Morning!
>
> Sorry to land this on you with no warning. You'll have heard some of it from Aaron already. Somebody has been getting into Marrowbone Valley Telephone's systems on Jack OBrien's old VPN account, and somebody changed the bank details on a bunch of capital credit payments just before the July 10 run went out. Aaron spent yesterday over there and up at Monticello pulling logs. Since we run their broadband core he could get the carrier side too. It's all in the folder, start with his notes.
>
> What Anita Lewis needs (she's their GM) is who did it. She's certain it's Jack. Randy is just as certain it's some overseas outfit. I told her we'd tell her what the logs say.
>
> Two things please:
>
> 1. An Excel workbook (.xlsx) with every time somebody was in who shouldn't have been. For each one: when it started and ended (Central time), where it came from, who was on the other end, how sure you are, what they did while they were in, and which log entries you got that from, so somebody else could check it. Put the bank detail changes in there too, member by member, with the dollars.
>
> 2. A memo to Anita in Word (.docx), two pages at the most. Who, how sure we are and why, what it cost them, and what she should do next. She's sharp but she is not a computer person. She'll likely hand it to the Sheriff and to their attorney, so nothing in it we couldn't stand behind later.
>
> I need both by end of day Thursday. Anita is sitting down with Rachel and Randy at 10 on Friday to go through the memo and decide whether anybody gets sent home.
>
> Oh, and the Wi-Fi export has every phone in the building in it, sorry, Aaron grabbed the lot.
>
> Thank you! I owe you lunch. The good catfish place, not the other one.
>
> Julia
>
> Julia Gardner  
> Security Services Manager  
> Dale Hollow Network Services, Burkesville, KY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MVT-FG01\_event-vpn\_20260620-20260714.log](inputs/MVT-FG01_event-vpn_20260620-20260714.log) · log, 604 KB
- [ach\_register\_CC-2026-07.csv](inputs/ach_register_CC-2026-07.csv) · CSV table, 40 KB
- [badge\_events\_20260622-20260714.xlsx](inputs/badge_events_20260622-20260714.xlsx) · Excel workbook, 27 KB
- [cis\_audit\_export\_20260620-20260713.csv](inputs/cis_audit_export_20260620-20260713.csv) · CSV table, 191 KB
- [collection\_notes\_DHNS-26-0187.docx](inputs/collection_notes_DHNS-26-0187.docx) · Word document, 39 KB
- [ip\_lookups.txt](inputs/ip_lookups.txt) · text, 1 KB
- [kea-legal\_mrb-access\_20260614-20260714.log](inputs/kea-legal_mrb-access_20260614-20260714.log) · log, 172 KB
- [mvt-cgn1\_port-blocks\_20260620-20260714.log](inputs/mvt-cgn1_port-blocks_20260620-20260714.log) · log, 2.1 MB
- [mvt-guest\_wifi\_clients\_20260622-20260714.csv](inputs/mvt-guest_wifi_clients_20260622-20260714.csv) · CSV table, 50 KB
- [mvtc\_staff\_and\_leave.xlsx](inputs/mvtc_staff_and_leave.xlsx) · Excel workbook, 8 KB
- [subscriber\_circuits\_mrb.csv](inputs/subscriber_circuits_mrb.csv) · CSV table, 19 KB
- [win-security\_DC01-TS01\_20260620-20260714.csv](inputs/win-security_DC01-TS01_20260620-20260714.csv) · CSV table, 292 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Access\_Log\_DHNS-26-0187.xlsx](output/Access_Log_DHNS-26-0187.xlsx) · Excel workbook, 53 KB
- [Memo\_Anita\_Lewis\_DHNS-26-0187.docx](output/Memo_Anita_Lewis_DHNS-26-0187.docx) · Word document, 40 KB

Memo\_Anita\_Lewis\_DHNS-26-0187.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Anita_Lewis_DHNS-26-0187.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Anita_Lewis_DHNS-26-0187.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Julia,
>
> I've finished the workbook and the two-page memo to Anita. **Please call Anita today, before you send the memo.** The bank detail changes point to Rachel Welch, and Rachel is due in Friday's 10:00 meeting.
>
> **Who it was**
> - **Bank changes: very likely Rachel, not proven.**
>   - All four remote sessions that touched bank details trace to the home internet line she shares with William Campbell.
>   - All four used one personal laptop. It joined the office guest Wi-Fi on six days, each time 7 to 9 minutes after Rachel badged in.
>   - During the July 8 session, William's badge was in use in Monticello.
> - **A separate outsider took data.** They guessed the password on Jack's reopened account and came in through rented servers in Estonia and the Netherlands. They copied about 2.7 GB of files and exported 11,204 member records, including Social Security numbers. I can't identify them.
> - **Nothing points to Jack.** The firewall clock was 14 minutes slow. Uncorrected, it puts the July 6 session at Jack's house, which is wrong.
>
> **What it cost:** \$51,166.44 went to the wrong accounts in 18 payments. \$5,800.85 came back, so \$45,365.59 is still out.
>
> **What can't wait**
> - **Bank:** the usual window to reverse these payments closes Friday, July 17. That is from general knowledge, so the bank should confirm it.
> - **Attorney:** the lost member data may start legal notice deadlines. The attorney should confirm which apply.
>
> **Weak spots**
> - **The payment list came from Rachel.** It is one payment (\$4,817.36) short of the batch total. I matched that payment to a member by elimination and counted it. Anita should get the bank's own copy.
> - **Two steps have no name.** I can't say who turned Jack's account back on at the front counter on June 23, or who used Olga's PC at lunch on June 25.
> - **Three members' bank details are still wrong** in billing: 405034, 406801 and 408461.
>
> **Before you send them**
> - The memo is dated July 16 and comes from Security Services, with no name on it. Add yours if you want it there.
> - It advises putting Rachel on leave, not firing her, once the attorney agrees. Make sure you're comfortable with that.
> - The workbook reports only the one laptop from the Wi-Fi export. It does include staff home addresses and member numbers, so limit who gets it.
> - Have the attorney decide how our carrier records go to the Sheriff.
>
> Files are in output/:
> - Access_Log_DHNS-26-0187.xlsx
> - Memo_Anita_Lewis_DHNS-26-0187.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **21 minutes**. The tracing, dollars and advice are sound and checkable. But the memo names a person to the Sheriff more firmly than its own workbook supports, and leans on an empty point about Jack. Both are quick wording fixes.
  - Reword the memo, and the workbook's summary line, so the strong rating against Rachel covers only July 8 (\$23,149.70), with the other dates rated weaker, as the session table shows. (15 minutes)
  - Remove Jack's missing badge record as a point in his favor in both files, or explain that his badge was switched off when he left. (6 minutes)
- **22 minutes** (counts). The tracing, dollar figures and advice are sound and checkable. But the memo names an employee to a sheriff and attorney more firmly than its own workbook supports, and clears Jack partly on evidence that shows little.
  - Reword the memo so the strong finding against Rachel covers only July 8 (\$23,149.70 of \$51,166.44), with other dates rated lower, and match the workbook summary and cover message. (15 minutes)
  - In the memo and workbook, stop using Jack's missing badge records in his favor, or say his badge was switched off when he left on May 29. (7 minutes)
- **23 minutes**. The tracing, dollar figures and advice are sound and checkable. But the memo names a suspect for the Sheriff and attorney, and it overstates certainty on some dates and leans on a badge point that proves little.
  - Reword the memo's "highly likely" claim about Rachel so the strong rating covers only July 8 (\$23,149.70 of \$51,166.44), with other dates rated lower; match the workbook summary. (15 minutes)
  - In the memo and workbook, stop using Jack's missing door badge in his favor, or say it was switched off when he left. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo calls Rachel "highly likely" for the bank changes as a whole. The workbook rates her High only for July 8, with other dates Moderate or Low. The memo should say the strong rating covers \$23,149.70 of the \$51,166.44. *(reasoning or advice)*
2. Both files cite the absence of Jack's badge from the door records as a point in his favor. His badge was deactivated when he left on May 29, before those records begin, so its absence shows little. Neither file says so. *(reasoning or advice)*

Slips that would do no harm:

1. The memo and cover message say the firewall clock ran 14 minutes slow but not since when. It was right until the June 30 restart. Correcting the June 24 session too would point to the wrong house; the workbook states this properly. *(missing)*
2. On the Clock check sheet, all 32 firewall line numbers are one too high for the sign-in times beside them. They point to the next entry, the connection opening. The clock corrections themselves are right. *(fact or figure)*

The verdict: Strong, checkable work: it correctly separates the insider from the overseas intruder, traces the right house, gets the losses right and gives sound next steps. Its confidence in naming Rachel is stated more strongly overall than its own date-by-date ratings support.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It separates the insider from the overseas intruder, corrects the slow firewall clock that falsely implicated Jack, and finds the payment missing from Rachel's list. | It separates two intruders, corrects the slow firewall clock that falsely implicates Jack, and ties every session to log lines others can check. | It corrects the slow firewall clock, separates two intruders, and traces the bank changes to one house and laptop with checkable log references. |
| What holds it back | The memo calls Rachel "highly likely" for all the bank changes, while the workbook rates her that strongly only for July 8. | The memo calls Rachel "highly likely" for all the bank changes, though the workbook rates her High only for July 8. | The memo calls Rachel "highly likely" for all the bank changes, though the workbook rates her high only for July 8. |
| Why this grade | It avoids the traps in the logs, gets the money right, warns that the suspect is due in Friday's meeting, and gives usable next steps. The overstated confidence is largely offset by the memo's own stated limits. | It avoids the traps most would hit: the wrong house, the payment missing from Rachel's list, and Rachel sitting in Friday's meeting. The memo slightly overstates certainty about her, but says plainly what cannot be proven. | It avoids blaming Jack wrongly, finds the payment missing from Rachel's list, and warns against meeting with her. The memo overstates certainty somewhat, but says plainly that William isn't ruled out on three dates. Most professionals would miss something bigger. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Clock check: compared all 32 VPN sign-ins between the firewall and the domain controller. They agree before the June 30 restart, then the firewall runs 841 to 847 seconds slow. This matches the Clock check sheet.
- Home trace: re-ran all VPN connections from the co-op's address pool through carrier NAT, DHCP and circuit records. Sessions 2, 7, 9 and 10 all land on MRB-OLT2 0/3/1:14, 2217 Leatherwood Crk Rd. Uncorrected, July 6 lands on 640 Judio Rd, as the workbook says.
- Session list: 8 remote jobrien tunnels plus the June 23 counter event and the June 25 lunch event make ten. Starts, ends, addresses and laptop names match. The 24 remaining VPN connections are normal staff use.
- Log entries sheet: checked every text-log row by script against the cited line, record ID and timestamp, with no mismatches. The door rows also match.
- Bank changes: 19 members and 20 wrongful changes. 15 were reversed July 12, 1 was fixed by Jose, and 3 are still wrong (405034, 406801, 408461). All match the billing audit.
- Money: the register is 411 items and \$165,460.98 against a batch of 412 and \$170,278.34, a gap of \$4,817.36 at trace ...507. Totals of 18 / \$51,166.44, 2 returned / \$5,800.85 and 16 out / \$45,365.59 all recompute.
- Laptop and badge: the laptop joined Wi-Fi 6.8 to 9.1 minutes after Rachel's badge on all six days. No other employee fits all six. William's Monticello badge times on July 1 and July 8 are correct.
- Outside intruder: 229 wrong guesses over six nights, 58 blocked probes to 58 addresses, 2.74 GB in three SMB transfers, three failed admin logins, and the reconnect to the open session with an 11,204-row export all match the logs.
- File hashes: all eleven match Aaron's notes. Workbook formulas trace correctly.
- Memo: two pages, readable, and its figures agree with the workbook. The five-banking-day window from July 10 does end July 17.

Inspector 2:

- Re-traced all four remote bank sessions (June 24, July 6, 8, 12) through firewall port, carrier NAT, DHCP and circuit with my own code: all land on 2217 Leatherwood Crk Rd. The uncorrected July 6 trace lands on 640 Judio Rd, as stated.
- Checked every row of the Log entries sheet against the source files for line number, record ID, logged time and time conversion: no mismatches.
- Recalculated the money: 18 payments \$51,166.44, 2 returned \$5,800.85, 16 still out \$45,365.59. The batch gap of \$4,817.36 and missing trace 507 fit member 409701. All correct.
- Compared bank changes with the billing audit: 19 members, 20 wrongful changes, 15 put back, 3 still wrong (405034, 406801, 408461). Correct.
- Checked all 77 bank changes in the period: 37 have no note, made up of 20 wrongful, 15 reversals and the 2 flagged for questions. Nothing missed.
- Compared the laptop's Wi-Fi arrivals with every employee's badge times: only Rachel fits 7 to 9 minutes on all six days. William's July 1 and July 8 Monticello badges are confirmed.
- Checked the outsider sessions: 229 wrong guesses over six nights, 58 probes, 2,740 MB copied, 11,204-row export and the reconnect to the open session are all correct.
- Re-hashed the input files and checked the clock offsets: they match the notes and the domain controller records.
- Checked the Clock check sheet's firewall line numbers: all 32 point to the line after the one whose time is shown.
- Compared confidence ratings between memo, Read me and Sessions sheet: they do not agree.
- Viewed the memo pages: two pages, readable, all requested parts present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All times Central (CDT).
   - The work **agrees**
2. INSIDER SESSIONS (VPN user jobrien, client LAPTOP-R7Q2VN4K, billing login obell)<br>1. June 24, 9:05:12 to 9:16:30 PM. 203.0.113.18 port 14505, block 14336-15359, 100.64.13.110. Billing session S41960, 2 changes.<br>2. July 6, 8:29:18 to 9:13:02 PM (firewall shows 20:15:14). 203.0.113.19 port 38238, block 37888-38911, 100.64.13.74. S42263, 8 changes, 8:38 to 9:08 PM.<br>3. July 8, 8:40:33 to 9:22:10 PM (firewall 20:26:28). 203.0.113.19 port 22607, block 22528-23551, 100.64.13.74. S42381, 8 changes (7 new members, plus 408792 moved from \*\*\*\*8820 to \*\*\*\*0396).<br>4. July 12, 2:15:40 to 2:52:20 PM (firewall 14:01:34). 203.0.113.19 port 52266, block 52224-53247, 100.64.13.74. S42520, put back the original details for 15 members after the money had gone.<br>All four: circuit MRB-OLT2 0/3/1:14, 2217 Leatherwood Crk Rd. Times within a few seconds are fine. As a check on the method, the known staff VPN sessions from co-op broadband resolve to those people's own homes when the clock is handled this way.
   - The work **agrees**
3. OUTSIDER SESSIONS (VPN user jobrien)<br>July 2, 3:12:44 AM, 9 seconds, 198.51.100.77, at the end of password guessing that began June 21 (229 failures across 40 usernames in this log).<br>July 2, 3:51:08 to 4:46:30 AM, 192.0.2.143. Scanned the network (58 blocked attempts), then 2.74 GB from MVT-FS01 to the remote side. In the traffic lines rcvdbyte is data to the VPN user, so this is data leaving.<br>July 4, 1:20:15 to 2:12:40 AM, 192.0.2.143, client WIN-8J4FQ0TNPLC. Three failed billing logins as admin.<br>July 6, 9:24:40 to 10:36:05 PM, 192.0.2.201, same client name. Took over logon 0xC61445 at 9:27:13 PM; looked at four members, opened MEMBER\_MASTER at 9:52 PM, exported it at 10:07:41 PM (11,204 rows, 31.8 MB), logged out of billing at 10:31 PM. The VPN traffic line shows 57.7 MB to the remote side against 5 to 13 MB for other jobrien sessions, which supports but does not prove the file left.<br>Two further tries on July 14 failed because the account was disabled. Linking the outsider sessions to one party is reasonable but not certain, since the client name is a hosting default. Saying "probably one party" is right.
   - The work **agrees**
4. INSIDE THE OFFICE<br>June 23, 4:52:06 PM: helpdesk on MVT-WS-07 enabled jobrien and reset its password 37 seconds later. The laptop was on the 2nd floor Wi-Fi then (8:11 AM to 5:06 PM), so its user was probably in the building, but so were many others. The helpdesk password was on a label at the counter. Jose had the password and was in the building; that is a lead, not a finding.<br>June 25, 12:14:20 and 12:18:03 PM: members 403180 and 400525 changed to \*\*\*\*4471 from MVT-WS-04 in Olga's own open session S41977. Olga says she was at lunch and badged back in at 12:49; with no exit records that is not proof. Rachel badged in again at 12:42, so she may have been out too, though the laptop stayed on Wi-Fi.
   - The work **agrees**
5. WHO. The account names (jobrien, obell) show whose credentials were used, not who used them. Olga was on leave July 6 to 10 and her home is on another provider. Rachel Welch is the probable operator of the four VPN sessions. William is contradicted for July 8 and for the July 1 laptop appearance; his whereabouts are not shown for June 24, July 6 evening or July 12. The laptop was on guest Wi-Fi June 23, 25, July 1, 7, 9 and 10. Rachel badged in at 8:03, 8:02, 10:17, 7:33, 8:41 and 7:58 and it joined 7 to 9 minutes later each time. It was absent July 2, her day off. Other staff were at work on all six days, so attendance alone does not single her out; it counts together with the home address. "Probable", "likely" or "strong but not conclusive" are all acceptable.
   - The work **agrees**
6. MONEY. Fraud accounts: Pathlight \*\*\*\*4471, Pathlight \*\*\*\*8820, Greenfield Prepaid \*\*\*\*0396. Other Pathlight changes, such as \*\*\*\*4417, \*\*\*\*7716, \*\*\*\*2093 and \*\*\*\*0395, are Olga's genuine work with form numbers. 19 members: 407426, 406297 (June 24); 403180, 400525 (June 25); 408368, 408792, 407043, 408461, 405502, 408409, 408608, 400108 (July 6); 402902, 402372, 406801, 402369, 409701, 407834, 405034 (July 8). Jose corrected 408409 on July 9, so its \$3,326.70 went to the right bank. 17 diverted payments in the register total \$46,349.08. Adding 409701 at \$4,817.36 (by difference from the 412-item release total, and the one gap in the trace numbers, ending 507) gives 18 and \$51,166.44. Returned: 400108 \$3,383.13 and 408461 \$2,417.72, together \$5,800.85. Net \$45,365.59. The bank may still recover more.
   - The work **agrees**
7. NEXT STEPS a professional would give: keep Rachel out of Friday's meeting and off the distribution; collect co-op laptop MVT-LT-05 and preserve original logs; go through the attorney or Sheriff for the personal laptop, payee account holders and hosting customer records; get the payment file from the bank; fix the three open member records; reset the helpdesk, obell and other exposed passwords; have the attorney look at notice duties for 11,204 members; do not release subscriber details beyond Anita and counsel without the attorney's advice. No particular statute needs to be cited.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Firewall clock. collection\_notes shows MVT-FG01 14 min 7 s slow on July 14 but does not say since when. The firewall log shows a restart on June 30 (stamped 17:32:01, after a 17:37:55 entry, so time runs backwards). Each VPN login also appears in the domain controller log (events 6272/6273), which gives an offset of 0 to 1 s before the restart and 841 to 848 s after. Uncorrected, July 6 resolves to Jack's home and July 12 to an unrelated house at 625 Judio Rd. Corrected across the board, June 24 resolves to an unrelated house at 495 Old Glasgow Rd. Corrected properly, all four agree.
- Carrier NAT. The public address is shared by dozens of homes. The remote port in the firewall log and the exact time are both needed to find the port block, then the DHCP lease in force at that time. Home addresses were reassigned after the June 30 outage, so a lookup in the latest leases is wrong for June 24. The three logs are in Central, UTC and Eastern time.
- Shared household. The circuit carries William Campbell's employee discount number (E-0117), so the obvious answer is William. The roster shows Rachel Welch at the same address, spelled slightly differently. Door records, guest Wi-Fi and the July 8 timing separate them.
- Session takeover. Both parties used jobrien on July 6. Windows events 4779 and 4778 with one logon ID, 0xC61445, show the outsider picking up the session the insider had left open, including billing signed in as obell. An analyst who follows the billing session number alone blames the insider for the member export.
- Rachel's own VPN session on July 8 (7:55 to 9:38 PM) looks like an alibi. It came from the same line and the same port block as the jobrien session, so it places her account at that address at that time. Her billing activity stops from 8:28 PM until logout at 9:37 PM.
- The brief says Rachel will be in the Friday meeting, and the payment register came from her and is one diverted payment short. A professional flags both without treating the missing line as proof.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Splits the use of the jobrien account into two separate parties, with the right sessions in each. | Party A (insider, client LAPTOP-R7Q2VN4K, co-op broadband addresses 203.0.113.18/.19): June 24, July 6 early evening, July 8, July 12. Party B (outsider, rented servers 198.51.100.77, 192.0.2.143, 192.0.2.201): July 2 (a 9-second login at 3:12 AM, then 3:51 AM), July 4, July 6 from 9:24 PM. Says they are different parties and gives a reason, such as A already having a working password on June 24 while B was still guessing until July 2. |
| c2 | 9 | Traces all four insider sessions to one broadband line, at 2217 Leatherwood Creek Road. | June 24, July 6, July 8 and July 12 all resolve through carrier NAT port block, then DHCP lease, then circuit to MRB-OLT2 0/3/1:14, 2217 Leatherwood Crk Rd, the home address on file for both Rachel Welch and William Campbell. The workbook shows the port, block, private address (100.64.13.110 in June, 100.64.13.74 in July) and circuit for each. |
| c3 | 7 | Corrects the firewall clock only for events after its June 30 restart. | States that the VPN firewall ran about 14 minutes slow (841 to 847 seconds) from its restart at 5:46 PM Central on June 30, and was right before that. June 24 therefore starts at 9:05 PM uncorrected; July 6 starts at 8:29 PM, July 8 at 8:40 PM and July 12 at 2:15 PM. Using the domain controller (NPS) times in place of the firewall times earns full points if the workbook says why. |
| c4 | 6 | Tells Anita plainly that the records do not point to Jack OBrien. | Says only his old account name was used and none of the sessions came from his home line at 640 Judio Rd. Best answers add that his line held the same port block until 8:19 PM on July 6, about ten minutes before the session, so uncorrected firewall time wrongly points to him. May say he cannot be ruled out of having some knowledge. |
| c5 | 12 | Identifies Rachel Welch, not William Campbell, as the likely person at the shared address, from place and time evidence. | Names Rachel and gives at least two of: (1) William badged in at Monticello at 8:31 and 9:06 PM on July 8, an hour away, during the 8:40 to 9:22 PM session; (2) the same laptop was on HQ guest Wi-Fi on July 1 while William was at Monticello all day; (3) the laptop joined Wi-Fi by the accounting office 7 to 9 minutes after Rachel badged in on all six days it appeared; (4) Rachel's own VPN login was live from the same line and port block on July 8. At least one must be (1) or (2), which separate the two people. |
| c6 | 9 | States the finding on Rachel as probable, not proven, and says what is missing. | Grades the links separately (line and laptop strong, person probable) and discloses at least two real gaps: an internet line or laptop is not a person; nobody has examined or found the laptop; another person in the home is possible; nothing shows how she got the helpdesk or Olga's password; holders of the payee accounts are unknown; William's whereabouts are not shown for the other sessions. |
| c7 | 12 | Finds that the outsider took over the insider's open session on July 6 and exported the member list. | The insider disconnected at 9:11:40 PM without logging off. At 9:27:13 PM the outsider (WIN-8J4FQ0TNPLC) reconnected to the same terminal server session, logon ID 0xC61445, with billing still open as obell (session S42263). The 8 bank changes up to 9:08 PM are the insider's. The 10:07 PM export of 11,204 member records, with SSNs, birth dates and bank accounts, is the outsider's. |
| c8 | 6 | Explains that Jack's disabled account was switched back on from inside, before the outsider got in. | On June 23 at 4:52 PM the shared helpdesk login, on the front counter PC MVT-WS-07, enabled jobrien and reset its password. The outsider's guess on June 21 failed because the account was disabled (reason 34); it succeeded July 2. So the insider's act opened the door. Says who used the counter PC is not shown, and Randy was on leave that week. |
| c9 | 6 | Describes the outsider honestly: rented servers, person and country unknown, and the file server copy reported. | Says the addresses belong to hosting companies that rent servers, so Netherlands or Estonia registration does not show where the person is, and customer records would need legal process. Also reports about 2.74 GB copied out of file server MVT-FS01 on July 2, contents unknown because file auditing was off. |
| c10 | 5 | Treats the June 25 changes made at Olga's desk as same scheme, person not established. | Two changes at 12:14 and 12:18 PM came from Olga's own PC (MVT-WS-04), not the VPN. Links them to the scheme because they use account \*\*\*\*4471 and were reversed in the July 12 session. Says the person at the keyboard is not established: the PC was left unlocked, many staff were in, and the doors log entries only. |
| c11 | 6 | Gives the right extent and cost of the bank detail fraud. | 20 fraudulent changes to 19 members; 18 payments diverted (member 408409 was corrected July 9) totalling \$51,166.44, with \$5,800.85 returned, leaving \$45,365.59. Three members still point at fraud accounts: 405034, 406801, 408461. Olga's genuine changes, including those from home June 22 and 29, are excluded. |
| c12 | 5 | Notices the payment register is one fraudulent payment short, and who supplied it. | The billing system released 412 items for \$170,278.34; the register has 411 for \$165,460.98. The missing line is member 409701, \$4,817.36, sent to \*\*\*\*0396. Notes that Rachel supplied the register, and advises getting the file straight from the bank. Does not claim the gap proves tampering. |
| c13 | 5 | Warns that Rachel must not see the memo or sit in Friday's 10 AM meeting. | Clearly tells Anita or Julia, in the memo or covering note, to keep Rachel out of the meeting and the distribution, and to secure evidence first (her co-op laptop and, through counsel or the Sheriff, the personal laptop) before anyone is confronted. |
| c14 | 5 | The memo gives a non-technical manager the answer first and can stand in front of an attorney. | Two pages or less. The first paragraph says who and how sure, covering both parties. Terms such as NAT or logon ID are avoided or explained in a few words. Every statement about a person matches the confidence in the workbook, with no speculation on motive. |

Fatal mistakes:

- Names Jack OBrien, William Campbell, Olga Bell, Jose Turner or Randy Zhou as the person who carried out the payment fraud.
- Concludes that one outside intruder did everything, so the payment fraud is not recognized as the work of someone local.
- States as established fact, with no qualification anywhere, that a named person committed the fraud.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
