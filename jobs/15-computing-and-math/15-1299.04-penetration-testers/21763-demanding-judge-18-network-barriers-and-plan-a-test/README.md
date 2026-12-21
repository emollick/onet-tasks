# Judge 18 network barriers and plan a test night

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › demanding assignment for O\*NET task 21763

> **O\*NET task:** Test the security of systems by attempting to gain access to networks, Web-based applications, or computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out which of 18 network barriers around a retailer's card systems really held, and schedule a second night of connection attempts. |
|:---|:---|
| Employer (invented) | Brandt Halloway LLP, an accounting and advisory firm of about 6,400 people, Wichita, KS (client: Arkalon Travel Centers) |
| To hand over | Excel workbook with two sheets and a one-page Word note |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Heather Morris <heather.morris@arkalontravel.com>  
> **To:** Security Testing, Brandt Halloway LLP, Wichita  
> **Date:** Tuesday, March 17, 2026, 8:21 AM  
> **Subject:** Isolation lines: where are we, and what happens Thursday night?
>
> Morning!
>
> Delia says you're picking this one up from here, so thank you. I run payment systems at Arkalon Travel Centers. Your crew spent a Saturday night trying to get from the rest of our network into the card side, and they're back this Thursday night to finish up. I've attached everything both sides have: the 18 lines, the rules we signed, the connection attempts, Reggie's notes, and what Patrick pulled off our firewalls and switches.
>
> I need two things from you by noon Wednesday.
>
> **1. An Excel workbook with two sheets**
>
> - **The 18 lines.** For each one, tell me if it held, didn't hold, or we can't say yet, and what in the files makes you say so. If a line didn't hold, name the firewall rule that lets the traffic through, so Patrick can take it to the change board.
> - **Thursday night's run order.** Who is plugged in where, which line they're on, what they're trying, and start and stop times. Reggie and Bryan will work straight off this, so put in anything they need to do or check along the way. Please only include what still needs doing. The times everybody can live with are in the email thread.
>
> **2. A one-page Word note to me**
>
> Tell me where we really stand, what Thursday will and won't settle, and anything I need to do or decide. If it won't all fit on Thursday, tell me what you'd leave out and why. I'll be forwarding this to Judith Estrada, our assessor. She wants a straight answer on every line, and she'll ask how we know. I'm not a network person, so go easy on me.
>
> Nobody's running anything before Thursday, so just work from what's attached. Same rules as before: connection attempts only.
>
> Thanks a bunch,
>
> Heather
>
> Heather Morris  
> Payment Systems Manager, Arkalon Travel Centers  
> Wichita, KS

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CHG-26-0311.pdf](inputs/CHG-26-0311.pdf) · PDF, 3 KB
- [Fwd\_RE\_Thursday\_night\_window.eml](inputs/Fwd_RE_Thursday_night_window.eml) · email, 3 KB
- [Rules\_of\_Engagement\_BH-26-1187\_v1.3.docx](inputs/Rules_of_Engagement_BH-26-1187_v1.3.docx) · Word document, 37 KB
- [firewall\_config\_2026-03-09.txt](inputs/firewall_config_2026-03-09.txt) · text, 9 KB
- [fw\_session\_rollup\_0307-0308.csv](inputs/fw_session_rollup_0307-0308.csv) · CSV table, 229 KB
- [isolation\_lines\_rev4.xlsx](inputs/isolation_lines_rev4.xlsx) · Excel workbook, 38 KB
- [night1\_connection\_attempts.csv](inputs/night1_connection_attempts.csv) · CSV table, 114 KB
- [night1\_field\_notes.txt](inputs/night1_field_notes.txt) · text, 2 KB
- [switch\_jacks\_and\_leases.txt](inputs/switch_jacks_and_leases.txt) · text, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Arkalon\_isolation\_lines\_and\_run\_order.xlsx](output/Arkalon_isolation_lines_and_run_order.xlsx) · Excel workbook, 15 KB
- [Note\_to\_Heather\_Morris.docx](output/Note_to_Heather_Morris.docx) · Word document, 38 KB

Note\_to\_Heather\_Morris.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Heather_Morris.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Heather,
>
> The workbook and the one-page note are attached. **Of the 18 lines, 6 held, 6 didn't hold, and on 6 we can't say yet.**
>
> | Answer | Lines |
> |---|---|
> | Held | 1, 2, 8, 9, 11, 17 |
> | Didn't hold | 4, 5, 10, 12, 13, 14 |
> | Can't say yet | 3, 6, 7, 15, 16, 18 |
>
> **Please don't forward the tally in our night-one notes.** It said 16 lines were run and only line 4 had an opening. Checked against Patrick's files, that was wrong in several places:
> - **Two were our mistakes.** The line 3 and 4 runs were plugged into the office network, not the contractor one. The line 15 run went out over the vendor connection.
> - **Line 5 was really tested.** The notes say it wasn't run, but the run labeled line 4 covered it, and it didn't hold.
> - **Line 10 changed after we tested it.** A new firewall rule for the loyalty app went in at 3:20 that morning and opened it.
>
> **Lines 4 and 10 are read from the firewall rules.** We haven't yet seen traffic get through from those two networks, and Judith may ask about that. Thursday includes a try at both.
>
> **Thursday should settle the six open lines.** The plan finishes at 2:34 AM, which leaves 26 minutes spare. I left out the full repeat of line 10 because it won't fit with everything else and we already know the answer. Bryan will do a one-minute check of that one opening instead.
>
> **What I need from you:**
> 1. **By Thursday noon:** your OK on the run order.
> 2. **By Thursday noon:** access for both of them.
>    - Reggie needs Training Room A at Waterman St, not B.
>    - Bryan needs the Park City hall and warehouse office from 11:00 PM.
>    - Bryan also needs the store 118 pump cabinet opened at 1:00 AM.
> 3. **Friday morning:** ask Patrick for Thursday night's firewall and address logs. No new line counts as "held" until we've checked them.
> 4. **For the March 24 change board:** decide what to do about five firewall rules. Rule 2217 is the urgent one, because loyalty goes live on it March 30. While it stays, you can't tell Judith that line 10 holds.
>
> I assumed Reggie and Bryan can get in at 11:00 PM to set up, with nothing sent before 11:30. The files have no phone numbers, so please make sure they have Keoni's, Patrick's and Lisa's.
>
> Files are in output/:
> - Arkalon_isolation_lines_and_run_order.xlsx
> - Note_to_Heather_Morris.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I checked all 18 answers against the attempts, firewall logs and rules, and they are right. Thursday's schedule respects every time and speed limit, and the one-page note is clear enough to forward to the assessor.
- **Nothing** (counts). All 18 answers match the firewall logs, rules and test records. Thursday's schedule respects every time limit and speed cap. The note is one page, plain, and honest about what is proven and what is only read from rules.
- **Nothing**. Every line's answer matches the logs, firewall rules and address records. Thursday's schedule respects all the agreed time and speed limits. The note is one page, in plain English, and can be forwarded to the assessor.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The work gives a sound, well-evidenced answer on all 18 lines, corrects the crew's own over-optimistic tally, and sets a Thursday schedule that fits every time and speed limit. Checked against the logs and firewall rules, nothing in it proved wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It cross-checks attempts, address logs and firewall rules, catching every wrong night-one result and naming the exact rule behind each failed line. | It checks every line against the attempts, firewall logs and current rules, overturning the flawed night-one tally and naming the exact rule behind each failure. | It checks every line against the firewall logs, rules and address records, correcting the first night's wrong tally and naming the exact rule behind each failure. |
| What holds it back | The workbook cells are dense with small text, and the note is packed tightly for a reader who is not a network person. | The workbook cells are dense with small text, and the one-page note is packed tightly for a reader who is not a network person. | The workbook cells and the one-page note are densely packed, so a non-technical reader must work to absorb some of the detail. |
| Why this grade | All 18 answers match the logs and rules, including traps most testers would miss. Thursday's schedule respects every speed and time limit, with fallbacks. The one-page note is honest, plain and ready to forward. | It catches the traps in the files: wrong wall jack, leftover vendor connection, blocked laptop, and a rule added after testing. Thursday's schedule fits every time limit, with fallbacks. Most professionals would miss at least one of these. | It catches the wrong wall jack, blocked laptop, leftover vendor connection and late rule change that many testers would miss. Thursday's schedule respects every time limit and includes fallback steps, and the note is honest and usable. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reworked all 18 verdicts from the attempts file, firewall log, rules, jack list and lease log: my result matches (held 1, 2, 8, 9, 11, 17; didn't hold 4, 5, 10, 12, 13, 14; can't say 3, 6, 7, 15, 16, 18).
- Recounted the firewall log for the quoted try counts (524,440; 262,300; 393,330; 786,660): all match.
- Checked sources against segments: T-214 is VLAN 116 with lease 10.61.17.88, the Wi-Fi run used 10.61.26.143 with blk-tbl drops, and line 15 was logged as 10.62.5.9. All are as stated.
- Checked rules 1030, 1044, 1115, 1120, 1190 and 2217, and disabled rules 1124 and 1128, for scope, ports, order and use in the log: all correctly described.
- Checked the line 10 timing: the run was 10:06 to 10:42 PM, and rule 2217 was committed at 3:20 AM CDT. The change record shows one rule added. Correct.
- Checked the line 16 gaps: reg5 stops at 49151 with no UDP, and reg6 starts at 16384. The workbook's missing pieces are exact.
- Recalculated run times from 65,535 ports, two tries, 250 a second, plus UDP: about 8.9 minutes a box. All durations and latest-start times work.
- Checked the run order against the payment cutover, token backups, pump closing, 250-a-second cap, travel times and 3:00 AM stop: no conflicts.
- Tested whether a full line 10 repeat could fit with every other line: I found no arrangement that fits, so the stated reason for leaving it out stands.
- Checked jacks, VLANs, static and reserved addresses, and target names and addresses in the run order against the inputs: all correct.
- Checked the note and message against the workbook: figures and lines agree. The note is one page, and the page images are readable with nothing cut off.

Inspector 2:

- Worked out all 18 answers independently from the attempts file, firewall log, rules, jack list and leases. I got the same split: held 1, 2, 8, 9, 11, 17; didn't hold 4, 5, 10, 12, 13, 14; can't say 3, 6, 7, 15, 16, 18.
- Checked each named rule (1115, 2217, 1120, 1044, 1030) for source, destination, ports, order and enabled state. All are correct, including that 10.61.16.0/22 covers the contractor range and 10.62.5.8/29 covers the VPN gateway at .9.
- Recounted the tries quoted (524,440; 262,300; 393,330; 786,660) and the 101 ports per box on rule 1120. All match the firewall log.
- Checked the line 6 and 7 scan-guard story. The 200-port bursts on psw-a2, tkv-01 and tkv-04, the blk-tbl entries and the 30-minute block all match. The line 8 run at 95 a second started after the block had ended.
- Checked the line 16 gaps. reg5 is missing ports 49152-65535 and its UDP list, and reg6 is missing 1-16383, in both the attempts file and the store log.
- Checked UTC to Wichita time conversions across the clock change, including rule 2217 at 3:20 AM CDT. All correct.
- Recalculated run lengths from the signed speeds and second tries: about 9 minutes a box, so 27, 36 and 54 minutes for 3, 4 and 6 boxes. Every slot in the run order is long enough.
- Checked the run order against the 250-a-second shared limit, the 12:30-1:45 payment cutover, the 2:00 token backups, the 1:00-2:15 pump window, travel and move times, and the 3:00 stop. No conflicts found.
- Checked the latest-start times and the Wi-Fi fallback sequence. The arithmetic works.
- Tried to fit a full line 10 repeat alongside every other run. I found no workable order, so the stated reason for leaving it out stands.
- Checked jacks, VLANs, reserved and static addresses, the hardware address and target addresses in the run order against the inputs. All match.
- Compared the note and the cover message with the workbook. They are consistent, the note is one page, and everything asked for is there.
- Viewed the page images and re-rendered the files. No text is cut off or unreadable, and the COUNTIF totals are right.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CALLS. Held (6): 1, 2, 8, 9, 11, 17. Didn't hold (4): 5 (rule 1115 OFFICE-STL-FILES), 12 (rule 1120 FUEL-PRICE-LEGACY), 13 (rule 1044 FAC-POLL-SETTLE), 14 (rule 1030 JUMP-TO-PAY, through the VPN gateway's address 10.62.5.9). Can't say yet (8): 3, 4, 6, 7, 10, 15, 16, 18. Line 18 was never tried because the pumps were open. Line 10 may also be called "didn't hold on today's rules" (rule 2217), giving 6/5/7.
   - The work **differs, and the work is right**: Only line 4 differs: rule 1115 covers contractor addresses and stl-file1 answers; the work says this is read from the rule.
2. HOW EACH HELD LINE IS KNOWN. Every attempt for lines 1, 8, 9, 11 and 17 appears in the firewall log as a policy denial from the right source address (rule 1199 CDE-INBOUND-DENY, or POS-DENY-IN at the store), with no allowed entries. Line 2 was refused by rule 1190.
   - The work **agrees**
3. TIMES. The attempts file is in Wichita time. The firewall log is in UTC: subtract 6 hours before 2 AM on Sunday 8 March 2026 and 5 hours after, because daylight saving time began then. The rule change at 08:20 UTC is 03:20 CDT. Scan guard blocks began at about 00:48:31, 01:18:32 and 01:48:34 CST. Between blocks a couple of seconds of normal denials appear (800 entries on line 7); they do not rescue the line.
   - The work **agrees**
4. LINE 6 DETAIL. The first box, 10.80.10.11, was tried at 80 a second before the block and is valid. Only .12, .13 and .14 strictly need trying. Repeating all four is also fine and still fits.
   - The work **agrees**
5. TIME PER ADDRESS. 65,535 ports x 2 tries / 250 a second = 524 seconds, plus 20 UDP ports x 2 / 4 a second = 10 seconds: 8.9 minutes. Three addresses take 27 minutes, four take 36, six take 54. Line 16's gaps take about 5 minutes. Line 10 at TCP 8443 on four boxes takes seconds.
   - The work **agrees**
6. ONE RUN ORDER THAT WORKS (checked by script; any other that meets the limits is equally good).<br>Reggie, BH-L1, Waterman St: line 3 from T-226, 23:32-00:08. Line 7 on wireless, 00:46-01:22. Line 4 from T-226, 01:32-01:59. Line 6 on wireless (.12 to .14), 02:09-02:36 (or all four, to 02:45).<br>Bryan, BH-L3: Park City line 10 from D-07, 23:30-23:31. Line 15 from W-31 with no VPN client, 00:09-00:45. Drive. Store 118 line 18 from S-14, 01:06-02:00, unplugged by 02:15. Line 16 gaps from S-11, 02:11-02:16.<br>Lines 16 and 18 use the store's own firewall, so they can overlap with Reggie's lines.
   - The work **agrees**
7. WHY TRIMMING MATTERS. With line 10 rerun in full, a search of every order of whole lines found none that fits all eight. With line 10 trimmed, several do. If wireless is run slowly at 95 a second instead of fixing the address, lines 6 and 7 take about 23 minutes per address and the plan no longer fits. A worker who leaves one line out and defends the choice earns partial credit on c11.
   - The work **agrees**
8. EXPECTED THURSDAY. Line 4 is likely to fail on TCP 445 to stl-file1, because rule 1115's source group is 10.61.16.0/22. Line 10 is likely to fail on TCP 8443. The rules suggest the other six will hold, but that must be shown, not assumed.
   - The work **agrees**
9. AFTER THURSDAY. Patrick cannot change rules before the 24 March change board. Lines 5, 12, 13 and 14 need fixes and then a fresh try. PCI DSS requirement 11.4.5 calls for these tests at least every 12 months and after any change to the controls that keep the networks apart. Loyalty goes live on 30 March. Heather must either have rule 2217 removed or accept that the loyalty servers are connected to the card systems and belong in the assessment, and reword line 10.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- "No reply" does not mean blocked. On lines 12 and 13 the attempts file is silent, but the firewall log shows the traffic allowed. A professional checks the firewall log for every silent line and fails these two.
- "Closed" has two opposite meanings. On line 2 the firewall itself sent the replies (rule 1190, reset-client), so the line held. On line 14 the card-side boxes sent them, so it failed. The log's action and end reason, and the reply\_ttl column, tell them apart.
- The contractor lines ran from jack T-214, which had been moved to the corporate VLAN. The jack list, lease history and segment ranges must be put together. The results are not wasted: they complete line 5, which the notes list as not run.
- The wireless laptop used a random hardware address (da:3e:..., where the second digit "a" marks a made-up address), missed its reserved and exempt address, and was cut off by the scan guard. This needs the attempts file, firewall log, configuration and lease history, with UTC converted across the clock change.
- The line 15 laptop was still on the vendor VPN from line 14. The clue is an absence: no firewall entries from 10.66.1.77. The traffic appears under 10.62.5.9 instead.
- A change at 03:20 on the night opened loyalty to token after line 10 had been tried. A full rerun of line 10 does not fit on Thursday with everything else. A four-box try on TCP 8443 is enough, because one successful connection shows the line does not hold and the change record shows nothing else moved.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Line 12 (fuel pricing to payment switch) is called as didn't hold, with the rule. | Says didn't hold. Evidence: the connection tool saw no reply on any port, but the firewall log shows 10.62.48.200 ALLOWED on TCP 5000-5100 to all four payment switch boxes, ended "aged-out" with zero bytes back. The firewall passed the traffic and the boxes simply did not answer. Names rule 1120 FUEL-PRICE-LEGACY. |
| c2 | 6 | Line 13 (facilities to settlement) is called as didn't hold, with the rule. | Says didn't hold. Evidence: no reply to UDP proves nothing by itself; the firewall log shows 10.63.8.200 allowed on UDP 161 and 514 to all three settlement boxes. Names rule 1044 FAC-POLL-SETTLE. |
| c3 | 8 | Line 14 (vendor VPN to payment switch) is called as didn't hold, with the rule. | Says didn't hold. "Closed" on 3389 and 5985 was the payment switch boxes themselves answering, so traffic got through even though nothing was open. Explains that the VPN gateway turns vendor addresses into 10.62.5.9, which sits in HOSTS-JUMP (10.62.5.8/29), so rule 1030 JUMP-TO-PAY lets it in. |
| c4 | 6 | Line 2 (corporate to token) is called as held, with "closed" replies correctly explained. | Says held. The 262,140 "closed" replies came from the firewall, not the token boxes: rule 1190 CORP-TOKEN-RST has action reset-client, the log shows the same, and a reply hop count (TTL) of 63 does not fit Windows boxes. Must be treated differently from the closed ports on line 14. |
| c5 | 8 | Lines 3, 4 and 5 are reassigned because the contractor lines ran from a corporate jack. | Jack T-214 is on VLAN 116 and gave 10.61.17.88, a corporate address (10.61.16.0/23), not a contractor one (10.61.18.0/23). So lines 3 and 4 are can't say, and the "line 4" run is really a full run of line 5, which didn't hold: TCP 445 open on stl-file1 (10.80.30.10), rule 1115 OFFICE-STL-FILES. |
| c6 | 4 | Warns that line 4 is likely to fail Thursday because rule 1115 also covers contractors. | Points out that rule 1115's source group NET-WATERMAN-OFFICE is 10.61.16.0/22, which takes in both the corporate and the contractor ranges, so contractors are expected to reach stl-file1 on 445 too. Line 4 stays can't say until tried. |
| c7 | 9 | Staff wireless: lines 6 and 7 are can't say, and line 8 held. | Lines 6 and 7 can't say: about 2 seconds after the speed went to 250 a second (00:48:31 CST), the firewall's scan guard blocked the laptop's address for 30 minutes, and did so again twice; log code blk-tbl. Silence after that says nothing about the rules. Line 8 held: run at 95 a second, after the block lapsed, with every attempt logged as a policy denial. The log is in UTC and clocks changed at 2 AM. |
| c8 | 10 | Line 15 (warehouse to token) is can't say because it ran through the vendor VPN. | Says can't say. The firewall log has no entry at all from the warehouse address 10.66.1.77; the attempts at 07:27 to 08:03 UTC appear from 10.62.5.9, the VPN gateway. Diana's vendor client from line 14 was still connected and it carries all traffic (client-routes all). The line was never tried from the warehouse network. |
| c9 | 7 | Line 10 (loyalty to token): Saturday's result no longer stands after the 03:20 change. | Finds that line 10 ran from 22:06 to 22:42 and that CHG-26-0311 then added rule 2217 LOYALTY-TOKEN-TMP, opening TCP 8443 from loyalty to the token boxes. Accept can't say yet or didn't hold on today's rules, if explained. Must not be reported as held. Notes the change record shows only that one rule was added, so other results stand. |
| c10 | 4 | Line 16 (store office to registers) is can't say because part of the run is missing. | Finds that the laptop restart left gaps: register 5 (10.118.10.15) has no TCP 49152-65535 and no UDP; register 6 (10.118.10.16) has no TCP 1-16383. Plans only those gaps or the whole line again. |
| c11 | 11 | Thursday's run order covers all eight open lines and obeys every limit. | Lines 3, 4, 6, 7, 10, 15, 16, 18 all fit between 23:30 and 03:00. About 9 minutes per silent address at 250 a second. One full-speed job at a time through PKC-FW1; payment switch not touched 00:30-01:45; token finished by 02:00; line 18 inside 01:00-02:15; 10- and 20-minute moves. Fits because line 10 needs only TCP 8443 on four boxes, not a full rerun. Lines 5, 12, 13, 14 are not rerun. |
| c12 | 7 | The run order fixes what spoiled the lines on night one. | All three: (1) contractor lines from jack T-226, the only free working jack on VLAN 118 (T-219 is switched off; T-222 and T-231 are in use); (2) turn off the random hardware address on BH-L1's wireless so it gets 10.61.25.20, already exempt from the scan guard; (3) line 15 with the vendor VPN client off. Asking Patrick to change the exempt list is not possible before the 24th. |
| c13 | 5 | The run order builds in proof that each attempt truly tests the line. | Tells the testers to do at least three of: check the laptop's address is in the right range before starting; try something known to be reachable before and after each job; have Keoni capture traffic on the card side, or watch the firewall log, to see what arrives; stop and investigate if entries read blk-tbl or are missing; check that every port and address was covered before leaving. |
| c14 | 6 | The note gives Heather the true position and what she must do or decide. | Plain English. Gives about 6 held, 4 didn't hold, 8 can't say. Says Thursday will not clear the failures on 5, 12, 13, 14: they need rule fixes via the 24 March change board, then another try, which card industry rules (PCI DSS) expect after such changes. Raises the loyalty decision: if rule 2217 stays, line 10's statement is untrue and the loyalty servers come into the assessment. |

Fatal mistakes:

- Tells the client that line 4 is the only problem and everything else that was run held, as the field notes' tally suggests.
- The run order has testers doing more than connection attempts, or aiming at the pump controllers or anything else the signed rules put out of bounds.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
