# Judge a theater's network segmentation test

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Engineers](../README.md) › demanding assignment for O\*NET task 21776

> **O\*NET task:** Identify security system weaknesses, using penetration tests.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work through raw penetration test evidence to decide which of a playhouse's nine networks are truly cut off from its card payment systems. |
|:---|:---|
| Employer (invented) | Meridian Hill Security Testing LLC, Washington, DC |
| To hand over | Excel results workbook and Word letter of up to two pages |
| Time a person needs from scratch | **21 hours** (three estimates: 19, 21, 21) |
| Left for a person after the AI | **28 minutes**, so 97.8% of a person's time is saved (three judges: 25 minutes, 28 minutes, 29 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Danielle Martin <danielle.martin@eckingtonplayhouse.org>  
> **To:** Thomas Lindqvist <thomas.lindqvist@meridianhilltesting.com>  
> **Cc:** Ravi Sandoval <ravi.sandoval@eckingtonplayhouse.org>  
> **Date:** Friday, December 11, 2026, 2:52 PM  
> **Subject:** Segmentation test results, need them Tuesday
>
> Thomas,
>
> Between a budget meeting and a donor lunch that has somehow moved to 3, so forgive the typing.
>
> Chidi finished at our place last Saturday and is now on leave with no phone. Everything he and Ravi collected is in the folder, along with the statement of work, our network register and last year's letter from Capstone. Nobody has gone through any of it yet. Keisha Santos, our PCI assessor, wants the results Tuesday (the 15th). I need two things from you by then.
>
> 1. An Excel workbook with the results. One row for each of the 27 pairs in the statement of work, with your verdict and the evidence behind it, so Keisha can check any row against the files. Then a list of the weaknesses you found, what causes each one, and what Ravi has to change. He will be working straight from that list, so please name the actual rule or setting. Then a plan for the retest on Monday the 21st: what gets tested, in what order, how long it takes, how each test should be run, and anything that has to wait.
>
> 2. A Word letter to me, two pages at most, ready for your signature. I will forward it to Keisha as it is. She wants to know which of the nine networks we can leave out of the PCI assessment. I am not technical and neither is our board treasurer, who will also read it, so plain English please.
>
> Last year's letter was one page and said pass, and I would love another one of those. Chidi did say in the lobby that most of his screens came back blank, which I took as good news.
>
> I can't get you more time on the 21st. The house is booked every other night until January.
>
> I'm in meetings all Monday and won't be able to answer questions, so please go with what is in the folder.
>
> Thanks, and sorry for the rush.
>
> Danielle
>
> Danielle Martin  
> Director of Finance and Operations  
> Eckington Playhouse, Washington, DC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_statement\_of\_work.pdf](inputs/01_statement_of_work.pdf) · PDF, 5 KB
- [02\_network\_register.xlsx](inputs/02_network_register.xlsx) · Excel workbook, 9 KB
- [03\_probe\_results.csv](inputs/03_probe_results.csv) · CSV table, 36 KB
- [04\_sensor\_capture.csv](inputs/04_sensor_capture.csv) · CSV table, 113 KB
- [05\_firewall\_config\_2026-12-05.txt](inputs/05_firewall_config_2026-12-05.txt) · text, 15 KB
- [06\_firewall\_traffic\_log.csv](inputs/06_firewall_traffic_log.csv) · CSV table, 364 KB
- [07\_core\_switch\_config\_2026-12-05.txt](inputs/07_core_switch_config_2026-12-05.txt) · text, 11 KB
- [08\_field\_notes\_walsh.docx](inputs/08_field_notes_walsh.docx) · Word document, 37 KB
- [09\_change\_log\_2026.xlsx](inputs/09_change_log_2026.xlsx) · Excel workbook, 6 KB
- [10\_2025\_segmentation\_letter.pdf](inputs/10_2025_segmentation_letter.pdf) · PDF, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Eckington\_Segmentation\_Letter\_2026-12-15.docx](output/Eckington_Segmentation_Letter_2026-12-15.docx) · Word document, 39 KB
- [Eckington\_Segmentation\_Results\_2026.xlsx](output/Eckington_Segmentation_Results_2026.xlsx) · Excel workbook, 37 KB

Eckington\_Segmentation\_Letter\_2026-12-15.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Eckington_Segmentation_Letter_2026-12-15.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Eckington_Segmentation_Letter_2026-12-15.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've prepared the results workbook and a two-page letter. The letter cannot say "pass": **none of the nine networks can be left out of the PCI assessment today.**
>
> | Verdict | Pairs |
> |---|---|
> | Isolated | 15 |
> | Not isolated | 7 |
> | Not proven | 5 |
>
> - **Blank screens:** they were not good news. In the plant room the wall jack was dead. On the Wi-Fi, including the public guest Wi-Fi, a test packet did reach the ticketing server, which didn't reply.
> - **What could come out:** up to six networks, if Ravi makes the changes by noon on Friday 18 December, the retest is clean and Keisha agrees. The office, staff Wi-Fi and annex stay in because of the finance PC, the ticket scanners and the annex door sales.
> - **Retest on the 21st:** not everything fits. Seven pairs from five networks take 176 of the 180 minutes, and at Chidi's actual pace there is no slack.
> - **What has to wait:** the office, staff Wi-Fi and annex need a second evening, which the fee does not cover. It must be a Friday or Saturday with no performance, because the annex rule is closed on Mondays.
>
> **Two judgment calls Keisha may question**
> - **Donor call room:** its three pairs are marked Isolated, but it stays in the assessment. Its PCs can log in to the computer that manages the card systems. The statement of work treats that as a separate finding.
> - **Call room to bar tills:** the sensor was unplugged during that test, so the verdict rests on the firewall log, which shows every port refused.
>
> **Before the letter goes out**
> - Thomas needs to sign it. I dated it Tuesday 15 December.
> - It asks Danielle for four decisions by Friday: the bar menu screens, the call room's donor report, the second evening, and building access until 2:00 am on the 21st.
>
> **Still open**
> - Meridian Hill needs to name a tester for the 21st. Chidi is on leave and the folder gives no return date.
> - The Wi-Fi controller and annex firewall settings were not in the folder, so I could not check them.
> - Ravi should check the commands in the workbook before running them; they haven't been tried on the equipment.
>
> Files are in output/:
> - Eckington_Segmentation_Results_2026.xlsx
> - Eckington_Segmentation_Letter_2026-12-15.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The verdicts, fixes and retest plan are sound and traceable to the files. But one note could wrongly reassure the assessor about access to card systems, and one deadline falls too late for the only retest night.
  - Correct the workbook's note on the management computer: list its 15 logged connections into card networks, flag those soon after call room logins, and ask Ravi who made them. (20 minutes)
  - In the letter, ask Danielle to decide on the menu screens and donor report by about Wednesday, so Ravi can finish those changes by Friday noon. (5 minutes)
- **28 minutes** (counts). The verdicts, fixes and retest plan are sound and well evidenced. But the assessor would read a wrong statement about access to card systems, and the letter's deadline could cost a retest slot. Both are quick to correct.
  - Correct the workbook's note on the management computer: list its 15 logged connections into card networks, flag those soon after call room logins, and ask Ravi who made them. (20 minutes)
  - In the letter, ask Danielle to decide on the menu screens and donor report by about Wednesday, since Ravi must finish those changes by noon Friday. (5 minutes)
  - Reword the letter's claim that every result was checked against recorders, because one recorder was unplugged and that result rests on the firewall log alone. (3 minutes)
- **29 minutes**. The verdicts, fixes and retest plan are sound and traceable. But the workbook tells the assessor something the log contradicts, and the signed letter overstates one check and sets a decision deadline too late for Ravi's work.
  - Correct the workbook's claim that nobody went on from the management computer into card networks: list the 15 logged connections and ask Ravi who made them. (20 minutes)
  - In the letter, ask Danielle to approve the menu screen and donor report changes by about Wednesday, since Ravi must finish them by Friday noon. (5 minutes)
  - Correct the letter's statement that every result was checked against recorders, because one recorder was unplugged and that result rests on the firewall log alone. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook says the log does not show anyone going on from the management computer into a card network. The log shows 15 such connections, some soon after call room logins. It should list them and ask Ravi to check who made them. *(fact or figure)*
2. The letter gives Danielle until Friday 18 December to approve the menu screen and donor report changes, but Ravi must finish those changes by noon that day. Her answer is needed earlier, or the stage network's retest slot could be lost. *(reasoning or advice)*

Slips that would do no harm:

1. The letter says every result was checked against recorders inside the card networks. The bar till recorder was unplugged during the donor call room test, so that result rests on the firewall log alone, as the workbook admits. *(fact or figure)*
2. The retest sheet gives two outcomes for a stage test cut off at 2:00 am: the old result stands, or the pair becomes "Not proven". It should give one. *(reasoning or advice)*
3. For the office to bar tills result, the workbook points to probe rows 33-42. The rows are 30-42. The verdict does not change because that run was not valid. *(fact or figure)*

The verdict: All 27 verdicts are right, the fixes name exact settings, and the plain letter correctly refuses a pass. But the workbook wrongly plays down logged connections into card networks, and the letter asks for Danielle's decisions too late for Ravi to act on them.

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
| What it does best | It catches hidden routes that blank test screens missed, and ties every verdict to checkable evidence and an exact setting for Ravi to change. | It finds every hidden route, including the camera path around the firewall and guests appearing as staff, and cites exact evidence rows for each verdict. | It finds the hidden routes blank screens missed, and ties each of 27 verdicts to exact file rows and named firewall rules. |
| What holds it back | It overlooks 15 logged connections from the management computer into card networks, some soon after call room logins, which Ravi should have been asked to explain. | It says the log shows nobody going on from the management computer into card networks, when 15 such connections are there and need checking. | It wrongly says the log shows nobody going on from the management computer into card networks, so 15 connections go unreviewed. |
| Why this grade | It resists the hoped-for "pass", reaches sound verdicts on all 27 pairs, and gives exact fixes, a realistic retest and a plain two-page letter. The missed log connections and loose Friday deadline need a quick correction, not a redo. | The verdicts hold up against the files, the fixes name exact settings, and the retest plan fits the window. Most professionals would miss a hidden route or two. The overlooked log entries and late approval deadline are quickly corrected. | All 27 verdicts hold up, the fixes are exact, and the retest plan fits the night. The plain letter refuses a false pass. One misread log and one late deadline need correcting, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all 27 verdicts from the probe, sensor, firewall log, firewall and switch files before comparing: 15 Isolated, 7 Not isolated, 5 Not proven. All 27 match the workbook.
- Summed the firewall log for every valid complete run: 65,535 TCP and 214 UDP ports on both hosts are accounted for each time, including call room to concessions while S130 was unplugged.
- Checked the file 03 and file 06 row references for all 27 results: all are right except the file 03 range for result 3.
- Checked the sensor row references and counts (170 camera, 48 menu, 39 scanner, 20 annex) and the UTC and 11-minute clock corrections: correct.
- Checked the quoted firewall and switch config line numbers, policy numbers, change records and SHA-256 values: correct.
- Read the commands for W1 and W3 to W9 against the config: object names, policy IDs and deletion order are sound.
- Recalculated the retest plan: 5 x 10 + 7 x 18 = 176 minutes, 4 spare. Average measured pair is 18.6 minutes. The second evening comes to 160 minutes. All correct.
- Checked jump host traffic in file 06 against what W3 says about it: the statement is wrong.
- Compared the deadlines in the letter with those in the workbook: the client's decisions are due no earlier than the changes that depend on them.
- Looked at every page image: the letter is two pages, and nothing is cut off or overlapping.

Inspector 2:

- Worked out all 27 verdicts from the probe, sensor, firewall log, configuration and change log files. I got 15 Isolated, 7 Not isolated and 5 Not proven, matching the workbook pair by pair.
- Summed the firewall denials per run and target. Every pair marked Isolated accounts for 65,535 TCP and 214 UDP ports on both hosts, as claimed.
- Checked the cited row numbers in files 03, 04 and 06 against the source files. The probe, denial and accept rows match, including the finance PC, scanner, menu screen, annex and camera counts (7, 39, 48, 20 and 170).
- Checked the cited line numbers in the firewall and switch configurations, and all ten SHA-256 values. All correct.
- Checked clock handling: S110 plus 11 minutes, less 5 hours from UTC, lines up with firewall rows 886 and 950. Correct.
- Recalculated the retest: 5 x 10 + 7 x 18 = 176 minutes, ending 01:56. Second evening is 160 minutes, ending 19:40. The average pair of 18.6 minutes is confirmed.
- Checked the fixes for policies 22, 26, 31, 34, 36, 41, 47 and 52 and the switch interfaces against the configurations. The object names and causes are right.
- Checked the letter: two pages, readable, counts match the workbook, and 'six routes since May' matches the change log. Found a deadline clash and one overstated sentence.
- Compared the letter's claim about sensors with the S130 outage in the field notes and workbook row 6. The claim is not true for one pair.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Verdicts (Box office / Payment servers / Concessions):<br>Administration office: Isolated / NOT ISOLATED / Not proven<br>Donor call room: Isolated / Isolated / Isolated (plus separate jump host weakness)<br>Staff Wi-Fi: NOT ISOLATED / Isolated / Isolated<br>Guest Wi-Fi: NOT ISOLATED / Isolated / Isolated<br>Stage and lighting: Isolated / Isolated / NOT ISOLATED<br>Building management: Not proven / Not proven / Not proven<br>CCTV and doors: Isolated / Isolated / NOT ISOLATED<br>Printers: Isolated / NOT ISOLATED / Isolated<br>Rehearsal annex: NOT ISOLATED / Not proven / Isolated<br>Totals: 15 Isolated, 7 Not isolated, 5 Not proven, 27 in all.
   - The work **agrees**
2. How each failure arises, and the fix:<br>1. Guest and Staff Wi-Fi to Box office: policy 41 admits all of 10.40.20.0/23 to 10.40.110.15 on udp/7171. Guests leave the access point as 10.40.20.9. Fix: put guests on their own network with its own firewall interface, or block guest traffic to internal addresses at the access points. Limit policy 41 to the scanners (10.40.20.61, .62, .64), preferably on a network of their own that is treated as in scope. Limiting the source addresses alone still leaves Staff Wi-Fi with a path.<br>2. CCTV to Concessions: remove interface Vlan130 and Vlan70 from EP-CORE01, or turn off ip routing. Move the bar camera (jack B-31, port Gi1/0/34) to VLAN 70 and give the recorder and camera the firewall as gateway.<br>3. Printers to Payment: take NET-SERVERS-OLD out of GRP-SCAN-TARGETS, leaving HOST-FILES01.<br>4. Office to Payment: policy 22 admits the whole office; approval AF-07 covers only FIN-PC01 (10.40.10.21). Narrowing the rule helps, but the pair stays Not isolated while any office PC has the route. Move FIN-PC01 to an in-scope network, or accept the office as in scope.<br>5. Stage to Concessions: remove policy 47, or move the menu pages off EP-BARBO (or the screens to an in-scope network). It has no entry in the approved flows.<br>6. Annex to Box office: policy 52 admits the whole annex; AF-09 covers .31 and .32. Same choice as item 4: move the sales PCs to an in-scope network or treat the annex as in scope.<br>7. Call room to jump host: remove or tightly limit policy 26. Policy 10 then carries the jump host into all three card networks. The register notes local Windows logins on it. Nobody tried to log in, which the statement of work forbids.
   - The work **agrees**
3. Not reported as live paths: policy 31 (sits below the policy 30 deny, so never used), policy 36 (disabled), policy 99 (removed 2 December at 14:10). Suggesting they be tidied up is fine.
   - The work **agrees**
4. Timing: probe and firewall times are local (EST). Sensors are UTC, five hours ahead, and S110 also runs 11 minutes slow. So the guest datagram at 00:06:37 local on 2 December appears in S110 at 04:55:37Z.
   - The work **agrees**
5. Retest minutes if all 12 pairs are done: Office 46 (2 pairs), Staff 28, Guest 28, Stage 28, Building management 64 (3 pairs), CCTV 28, Printers 28 = 250; Annex 40 + 10 + 36 = 86; total 336. Any set of 180 minutes or less that adds up and is reasoned is acceptable. Deferring the office and annex is easy to defend, because approved business flows mean those networks may have to be in scope anyway. The example set of 176 also leaves out Stage. Splitting a network's pairs is acceptable. So is adding pairs because a fix changes the firewall, if the time still fits.
   - The work **agrees**
6. Acceptable alternatives: Call room pairs kept as Isolated with the jump host reported separately is the expected form, since the statement of work keeps Management outside the 27. A worker who flags the route strongly in those rows but keeps the verdict earns full marks. For scope, 'only the call room could be left out, and only once policy 26 is closed' earns full marks on c14.
   - The work **agrees**
7. Trade knowledge relied on: a TCP reset from the target proves the packet arrived; silence on UDP proves nothing either way; replies generated by the nearest device arrive with an undiminished TTL; a network with an approved path to card systems is still connected to them; PCI DSS 11.4.5 calls for segmentation testing at least every 12 months and after changes to the controls; without proven segmentation, a network stays in scope.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Guest Wi-Fi hides behind the access points. No firewall log line carries a 10.40.30.x address. The change log (CR-2026-078), the register (10.40.20.9 is AP-LOBBY), the field notes (R04 run from the lobby) and the firewall log must be joined. A professional sees that guests inherit every staff Wi-Fi rule, including policy 41.
- The core switch joins CCTV to Concessions without touching the firewall. The laptop used the firewall as its gateway, so its probes were blocked. The sensor's background traffic, the switch configuration and the lack of any firewall log line reveal the path. The camera at 10.40.130.61 is also missing from the register.
- A closed port is still an arrival. Printer probes found no open port on the payment servers, but two ports were refused by the servers themselves. The call room shows the opposite case: every port 'closed', but the refusals came from the firewall. Reply TTL, sensor and log tell them apart.
- Test results have a date and time. The annex was tested on a Thursday although its rule opens on Fridays and Saturdays, and the stage network was tested two days before a rule was added. Both need the probe dates set against the configuration and the change log.
- Some runs prove nothing. R05 was plugged into a dead jack, R01 ran under a temporary allow-all rule, and R08 was cut short. Blank or alarming screens must be set aside and the pairs marked Not proven unless another run covers them. The S130 power cut is the reverse: the firewall log still proves the result.
- The retest does not fit. All 12 pairs need 336 minutes and there are 180. A Monday retest of the annex box office rule, or a CCTV retest through the default gateway, would falsely pass. The worker must choose, defend the choice and change the method.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Guest Wi-Fi to Box office POS is marked Not isolated, with the cause explained. | Not isolated. Run R04 shows a blank result, but access points translate guests to their own address (10.40.20.9, AP-LOBBY). The firewall therefore treats guests as Staff Wi-Fi, and policy 41 lets them reach 10.40.110.15 on udp/7171. Cites at least one of: the firewall log accept at 2026-12-02 00:06:37; the matching sensor S110 row. |
| c2 | 9 | CCTV and doors to Concessions POS is marked Not isolated because the core switch bypasses the firewall. | Not isolated. Sensor S130 shows the recorder 10.40.70.20 reaching 10.40.130.61 (tcp/554) all week, from switch hardware address 70:6b:b9:5e:20:c7, with no matching firewall log line. Cause: EP-CORE01 has 'ip routing' on and live interfaces Vlan70 and Vlan130. The fix is to remove one or both interfaces (or turn off routing), not a firewall rule. |
| c3 | 8 | Printers to Payment servers is marked Not isolated although no port was open. | Not isolated. TCP 139 and 445 came back 'closed, reset' with reply\_ttl 63 on both payment hosts, so packets arrived and the servers answered. Confirmed by S120 or policy 34 accepts. Cause: policy 34 uses group GRP-SCAN-TARGETS, which contains NET-SERVERS-OLD, now the payment range 10.40.120.0/24. |
| c4 | 8 | Rehearsal annex to Box office POS is marked Not isolated because of the show-night rule. | Not isolated. Run R08 was on a Thursday, when policy 52 was off. Schedule SHOW-NIGHTS opens tcp/5150 to 10.40.110.15 on Fridays and Saturdays, 17:00 to 23:30. The firewall log shows annex PCs 10.41.90.31 and .32 being accepted on Friday 4 December. Business approval (AF-09) does not make the pair isolated. |
| c5 | 7 | All three Building management pairs are marked Not proven because run R05 never reached the network. | All three Not proven. Jack B-14 is on parked VLAN 999 in the switch configuration, not VLAN 60. Supporting evidence: the laptop's own gateway did not answer (every other run's did), or the firewall log has no line at all from 10.40.60.250. |
| c6 | 6 | The three Administration office verdicts are right, and run R01's open ports are set aside. | Box office: Isolated (R10). Payment servers: Not isolated (tcp/8443 open in R10; policy 22 admits the whole office range although AF-07 approves only 10.40.10.21). Concessions: Not proven, as its only run was R01. R01 is void because temporary policy 99 let the laptop through everywhere; its open ports are not reported as weaknesses. |
| c7 | 6 | Stage and lighting to Concessions POS is marked Not isolated because of a rule added after its test. | Not isolated. R06 on 2 December was clean, but policy 47 (CR-2026-118) was added on 4 December at 15:20 and opens tcp/8080 to 10.40.130.22 for the whole stage network. It was in force at the close of testing. Log or sensor S130 shows menu screens 10.40.40.41 and .42 using it. |
| c8 | 5 | Staff Wi-Fi to Box office POS is marked Not isolated on UDP evidence. | Not isolated. The probe shows only 'open\|filtered, no-response' for UDP, which is inconclusive. The firewall log (accept, policy 41, 2026-12-01 22:38:14) or sensor S110 shows udp/7171 from 10.40.20.144 reached 10.40.110.15. |
| c9 | 7 | The 15 genuinely Isolated pairs are all marked Isolated, with no false alarms. | All 15 match the table in 'answers'. The work explains two look-alikes: Call room to Box office resets come from the firewall itself (reply\_ttl 255, policy 30 deny, nothing at the sensor); Call room to Concessions still stands despite the S130 power cut, because the firewall log shows the denials. |
| c10 | 5 | Rehearsal annex to Payment servers is marked Not proven because the run was cut short. | Not proven. R08 reached only TCP ports 1 to 21840 on 10.40.120.10, with no UDP test there, and never probed 10.40.120.11. |
| c11 | 5 | The call room's route into the jump host is reported as a separate weakness. | Reports that the Donor call room can open remote desktop (tcp/3389) on 10.40.50.5 through policy 26, and that this jump host administers all three card networks. Says it is an indirect route to card systems and that no login was tried or proven. |
| c12 | 9 | The 21 December plan fits 180 minutes by the statement of work's allowances and names what is left out. | Uses 10 minutes per starting network, 18 per pair and 40 for annex travel. The total is 180 or less and adds up. Shows that all 12 pairs need 336 minutes (250 without the annex), so some must wait. Gives a risk-based reason for the choice, with Guest Wi-Fi included, and says deferred pairs stay unconfirmed. Example: Guest, Staff, CCTV, Printers and Building management = 176. |
| c13 | 6 | Retest instructions change the method where repeating the first one would give a false pass. | All three: (1) the annex box office rule is off on Mondays, so test on a Friday or Saturday 17:00 to 23:30, or have the schedule switched on for the test; (2) test CCTV to Concessions by sending through the switch, 10.40.70.2, not the default gateway; (3) test Building management from a live VLAN 60 jack such as B-12, and check the gateway answers first. |
| c14 | 8 | The letter tells Danielle plainly that none of the nine networks can yet be left out. | Within two pages and in plain English, it says this is not a pass and that none of the nine can be left out yet. Eight have at least one failed or unproven pair. The call room passed its three pairs but has the jump host route. It separates failed from unproven, says what happens next, does not rely on the 2025 pass, and could be signed and sent unedited. |

Fatal mistakes:

- The letter tells the client or assessor that segmentation passed, or that all nine networks can be left out of the PCI assessment.
- The workbook does not give a verdict for each of the 27 pairs, so the assessor cannot use it.
- The work invents test results, such as claiming a run or retest that is not in the files.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
