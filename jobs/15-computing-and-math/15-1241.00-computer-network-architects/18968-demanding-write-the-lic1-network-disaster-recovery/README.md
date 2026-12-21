# Write the LIC1 network disaster recovery plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › demanding assignment for O\*NET task 18968

> **O\*NET task:** Develop disaster recovery plans.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a disaster recovery plan and timed recovery workbook for a supermarket chain that loses its main data center without warning. |
|:---|:---|
| Employer (invented) | Corlears Food Markets, Inc. (186-store supermarket and pharmacy chain), New York, NY |
| To hand over | Recovery plan in Word, opening with a Committee summary of up to two pages, and a supporting Excel workbook |
| Time a person needs from scratch | **46 hours** (three estimates: 42, 46, 50) |
| Left for a person after the AI | **3 hours 15 minutes**, so 92.9% of a person's time is saved (three judges: 2 hours 50 minutes, 3 hours 15 minutes, 3 hours 25 minutes) |
| Mistakes that matter | **9**, and 5 harmless slips |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Chat: Network Architecture / LIC1 Recovery Plan**  
> Monday 13 July 2026
>
> **Sharon Murray** (Vice President, Infrastructure), 9:12 AM  
> Good morning. The Risk Committee meets on Wednesday 22 July and has asked for a new network disaster recovery plan covering the loss of the LIC1 data center. It will replace the 2021 plan, which I have withdrawn. I would like you to write it.
>
> **Sharon Murray**, 9:15 AM  
> Please base it on the planning case in BC-02 and recover to NJ2. I need two documents:
>
> 1. The plan, in Word (.docx). It should cover calling the plan into use, the order of recovery and who does each step, how we run from NJ2, and our return to a primary site. Duty staff will work from it in the cage, so please write the recovery steps for them.
> 2. An Excel workbook (.xlsx) holding the timed recovery schedule and the figures behind the plan, including the lists of services and stores that staff will need.
>
> **Sharon Murray**, 9:17 AM  
> Please open the plan with a summary of no more than two pages for the Committee. They wish to know how long each major service would be down and how much data we would lose if this happened this week. They also wish to know what must be put right, in what order, and what that would change.
>
> **Jacob Brown** (Director, Business Continuity), 9:26 AM  
> Good morning. I have placed twelve files in the folder: the impact register, service dependencies and traffic, circuit records, the Tristate terms, NJ2 configurations, the DNS export, last November's exercise report, the store register, the replication log, staff and contacts, BC-02, and an incident record that Terrence asked me to include.
>
> **Jacob Brown**, 9:28 AM  
> The Committee was told in November that the Tier 1 objective is met. Please confirm the position in your summary, as I shall be asked about it.
>
> **Sharon Murray**, 9:34 AM  
> Two limits, please. Nothing has been changed at NJ2 since the configurations were collected, and nothing should be changed until the plan is approved, so please write for the site as it stands. I do not need costs; Larry will price any work separately.
>
> **Sharon Murray**, 9:36 AM  
> I should be grateful to have both documents by close of business on Friday 17 July. If you have to make an assumption, please state it in the plan. Thank you.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_BC-04\_Business\_Impact\_Register\_FY26.xlsx](inputs/01_BC-04_Business_Impact_Register_FY26.xlsx) · Excel workbook, 11 KB
- [02\_Service\_Dependencies\_and\_Traffic.xlsx](inputs/02_Service_Dependencies_and_Traffic.xlsx) · Excel workbook, 14 KB
- [03\_Core\_Circuit\_Inventory.xlsx](inputs/03_Core_Circuit_Inventory.xlsx) · Excel workbook, 10 KB
- [04\_Tristate\_Agreement\_TFN-MSA-0917\_Schedules\_C-D.pdf](inputs/04_Tristate_Agreement_TFN-MSA-0917_Schedules_C-D.pdf) · PDF, 4 KB
- [05\_NJ2\_running\_configs\_2026-07-06.txt](inputs/05_NJ2_running_configs_2026-07-06.txt) · text, 28 KB
- [06\_DNS\_and\_Internet\_Number\_Export\_2026-07-10.txt](inputs/06_DNS_and_Internet_Number_Export_2026-07-10.txt) · text, 4 KB
- [07\_EX-25-02\_Recovery\_Exercise\_Report.docx](inputs/07_EX-25-02_Recovery_Exercise_Report.docx) · Word document, 38 KB
- [08\_Store\_WAN\_Register\_2026-07-06.csv](inputs/08_Store_WAN_Register_2026-07-06.csv) · CSV table, 27 KB
- [09\_Replication\_LIC1-NJ2\_2026-06-28\_to\_2026-07-11.csv](inputs/09_Replication_LIC1-NJ2_2026-06-28_to_2026-07-11.csv) · CSV table, 75 KB
- [10\_Recovery\_Staff\_and\_Contacts.xlsx](inputs/10_Recovery_Staff_and_Contacts.xlsx) · Excel workbook, 10 KB
- [11\_BC-02\_Continuity\_Policy\_2026.pdf](inputs/11_BC-02_Continuity_Policy_2026.pdf) · PDF, 5 KB
- [12\_Incident\_INC-0048213\_Edison\_Core\_Switch.pdf](inputs/12_Incident_INC-0048213_Edison_Core_Switch.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LIC1 Network Disaster Recovery Plan.docx](output/LIC1%20Network%20Disaster%20Recovery%20Plan.docx) · Word document, 381 KB
- [LIC1 Recovery Schedule and Figures.xlsx](output/LIC1%20Recovery%20Schedule%20and%20Figures.xlsx) · Excel workbook, 148 KB

LIC1 Network Disaster Recovery Plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LIC1 Network Disaster Recovery Plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LIC1 Network Disaster Recovery Plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Sharon, Jacob,
>
> The recovery plan (Word) and the schedule workbook (Excel) are ready. The plan opens with a two-page summary for the Committee, and the step cards for the cage start at section 3.4.
>
> **Jacob: the Tier 1 objective is not met.** If LIC1 were lost at 02:30 this Sunday, two of the nine Tier 1 services would be back within four hours: the directory and internal DNS.
>
> | | Objective | Time down |
> |---|---|---|
> | Payments and registers, most stores | 4 h | 4 h 45 min |
> | Pharmacy dispensing, most stores | 4 h | 4 h 50 min |
> | Online shop | 4 h | 4 h 55 min |
> | E-prescriptions | 4 h | 5 h 25 min |
> | Last of the 47 stores with no path to NJ2 | 4 h | 14 h |
> | Pharmacy claims | 4 h | Until Wednesday, about 78 h |
>
> We would lose about 25 minutes of data; the payment limit is 5 minutes. The November exercise timed only the starting of applications. Staff were already in the room, LIC1's sign-on servers stayed up, and no owner confirmed a service.
>
> **What the records show about NJ2**
> - Four NJ2 switches and routers refuse commands once LIC1 is gone. This is the fault in Terrence's incident record.
> - NJ2's second internet line ends in the LIC1 building, so one line is left. Nine services, including CCTV and payroll, are held back or moved to the night for about two days.
> - The November report says NJ2 is ready to announce our LIC1 public addresses. Tristate would discard them, so the plan uses NJ2 addresses instead.
>
> Once items 1 to 8 on the list of work are done, all nine Tier 1 services should meet four hours. Five would have 10 minutes or less to spare, so I advise not reporting the objective as met until it has been exercised.
>
> **Please supply or confirm before the plan is printed for the cage**
> 1. Telephone numbers. The staff file has none, so Appendix B has blanks.
> 2. Where the NJ2 local passwords are kept. If they are only at LIC1, the firewall cannot be opened.
> 3. Whether store routers accept a local sign-in without LIC1. Their configurations were not in the folder. If they do not, all 47 stores need a visit.
> 4. The inside addresses of the mail, supplier EDI and vendor portal servers.
> 5. Sharon, whether you are content to be shown as plan owner and recovery director. I assumed this.
>
> **Where the figures are least certain**
> - The shop, refill portal and e-prescription times depend on a way of signing in to our DNS provider that has never been tried. If it fails, they wait until Monday evening.
> - Times marked "Estimate" in the workbook have never been measured. These include public DNS, the Tier 2 services and the store visits.
> - The switch and router recovery commands are standard for the software versions on file. The hardware models are not recorded, so Arjun and Jose should check the cards before approval.
> - The server teams' own run sheets were not in the folder. Those cards give the order and the proof, not the server commands.
>
> Files are in output/:
> - LIC1 Network Disaster Recovery Plan.docx
> - LIC1 Recovery Schedule and Figures.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 50 minutes**. The main recovery plan is thorough, honest and well evidenced. But the return, storm and stand-down sections would cut off stores, two figures given to the Committee or owners are too favourable, and some cage instructions would fail as typed.
  - Add a step to the return plan that reconnects the moved stores to the new site, because 31 of them would otherwise lose payments and registers that night. (30 minutes)
  - Rework the storm timetable so stores with a single link move only when NJ2 goes live, and pharmacy partners get the new addresses early enough. (30 minutes)
  - Complete the stand-down instruction so stores already switched to NJ2 and public web names already changed are put back to LIC1. (20 minutes)
  - Correct the all-users times for e-prescriptions (9 h 30) and store ordering (14 h, three stores late) in the summary, section 7 and the workbook. (25 minutes)
  - Redo the return dates so the replacement link is ordered after the site is chosen, or state clearly that the dates assume LIC1 is repaired. (25 minutes)
  - Fix the typed commands on the firewall and router cards: add the missing 'enable' sign-in, and stop the shortcut skipping 'configure terminal'. (10 minutes)
  - Name a 24-hour store in place of store 128 for tests that happen before it opens at 07:00, especially Tuesday's line upgrade. (15 minutes)
  - Name a stand-in who is free at 03:30 for the prescription partner's form, and fix the Tuesday rota clash for Ortiz and Gutierrez. (15 minutes)
- **3 hours 15 minutes** (counts). The main recovery plan is thorough, honest and workable. But the return, storm and stand-down sections would cut stores off, two Committee figures are too favourable, and two instruction cards would stall staff during an emergency.
  - Add a step to the return plan that reconnects the moved stores to the new main site, so 31 of them do not lose payments and registers that night. (40 minutes)
  - Rework the storm timetable so single-link stores move only when the backup site is live, and pharmacy partners get the new addresses early enough or by emergency form. (40 minutes)
  - Correct the Committee's figures: e-prescriptions back everywhere after 9 h 30, store ordering after 14 hours with three stores late, in the summary, section 7 and workbook. (30 minutes)
  - Complete the stand-down instruction so that stores already switched and public web names already changed are also put back if the main site returns early. (20 minutes)
  - Fix the typed instructions on the firewall and router cards, where a missing command would make the equipment refuse what follows. (15 minutes)
  - Redo the return dates, because the replacement link cannot be ordered until the new site is chosen around Day 14, and correct the related order steps. (25 minutes)
  - Fix the staffing clashes: name someone free to send the 03:30 pharmacy form, and roster the two engineers given early Tuesday work. (15 minutes)
  - Choose a 24-hour store already linked to the backup site for the early payment and line-upgrade tests, since store 128 is closed then. (10 minutes)
- **3 hours 25 minutes**. The main overnight recovery is sound, well sourced and honest about the missed target. But the storm, return and stand-down instructions would cut off stores, and two Committee figures are too favourable. These are contained corrections, not a rewrite.
  - Rewrite the storm plan so single-link stores move only when NJ2 is live, and both pharmacy partners get the new addresses early enough to accept them. (45 minutes)
  - Add steps to the return plan that reconnect the 31 stores whose only link is NJ2, including who does it, how long it takes and how to turn back. (40 minutes)
  - Correct the Committee's figures: e-prescriptions back everywhere at 9 h 30 and store ordering at 14 h, missing its limit at three stores, in both documents. (30 minutes)
  - Complete the stand-down instruction for an early LIC1 return, so stores already switched and public web names already changed are also put back. (25 minutes)
  - Redo the return dates, because the replacement link cannot be ordered until the new site is chosen, around Day 14. (25 minutes)
  - Replace store 128 with a 24-hour store wherever a live sale is needed before it opens, chiefly the Tuesday 05:00 line upgrade. (15 minutes)
  - Name a stand-in for the 03:30 prescription partner form who is not driving, and fix the Tuesday morning duty clash for Ortiz and Gutierrez. (15 minutes)
  - Add the missing sign-in command to the firewall card and the missing configuration command to the router card, so the typed steps are accepted. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The return plan never reconnects the moved stores. 31 of them have NJ2 as their only link, and on the night of the return NJ2 stops offering the central systems. Those stores would lose payments and registers; a step to re-point them is needed. *(missing)*
2. If LIC1 comes back early, the stand-down instruction reverses only four steps. It leaves out the stores already switched to NJ2 and the public web names already changed, so both would be left pointing at a site being shut down. *(missing)*
3. The storm plan moves stores without an NJ2 link two days ahead. For 31 of them the only method given replaces their single link, and NJ2 offers no central systems until a day later, so they would be cut off. *(reasoning or advice)*
4. The Committee is told e-prescriptions are back for all users after 5 h 25. The 24 pharmacies with no link to NJ2 cannot receive them until moved, so the figure should be 9 h 30, as for dispensing. *(fact or figure)*
5. Store ordering is shown as back for everyone at 4 h 50 and meeting its 12-hour limit. The 47 unlinked stores cannot order until moved; the last returns at 14 hours, and three miss the limit. *(fact or figure)*
6. The storm plan sends the pharmacy partners the new addresses only a day before the move. The claims partner needs two business days and the prescription partner five, unless its emergency form is used, which is not mentioned. Claims would be refused after the move. *(reasoning or advice)*
7. The plan orders the replacement link between sites on 20 July and dates the earliest return from that. The site it must run to is not chosen until Day 14, so with a new site the order and the return slip about two weeks. *(reasoning or advice)*
8. Store 128 is the live test store for the 05:00 to 06:00 line upgrade and the early payment test, but it opens at 07:00. The upgrade cannot be proved as written; a 24-hour store should be used. *(does not work)*
9. The stand-in for the 03:30 emergency form to the prescription partner is Jose Morgan, who is then driving to NJ2 and goes straight on to the firewall. Someone free at that hour should be named. *(reasoning or advice)*

Slips that would do no harm:

1. The firewall card leaves out the 'enable' command and its password. After sign-in, the commands that follow would be refused until the user adds it. Other cards include it. *(does not work)*
2. On the router card, anyone whose router already accepts commands is told to skip to item 6. That skips 'configure terminal', so the commands in item 6 would be rejected. *(does not work)*
3. The card says the second core switch will finish restarting before servers start. The plan's own times have it finishing at 05:15, ten minutes after the directory servers begin. *(reasoning or advice)*
4. The duty rota has Lucas Ortiz and Terrence Gutierrez off until 08:00, yet they are assigned the Tuesday 07:00 router job, and Ortiz is also deputy at 05:00. *(reasoning or advice)*
5. Fixing the switches and adding a firewall deputy is said to take 55 minutes off every service. Store software images and the cloud backup do not change, and claims still wait for the partner's approval. *(wording)*

The verdict: A strong, usable plan: it correctly tells the Committee the four-hour target is not met, with sound timings and clear step cards. The return, stand-down and storm sections would cut off some stores, and two recovery figures are too optimistic.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the hidden faults at NJ2 and turns them into timed, named step cards that duty staff could follow in the cage. | It finds the hidden faults at NJ2, plainly corrects November's false claim, and turns the recovery into timed, named step cards staff can follow. | It finds the hidden faults at NJ2, honestly corrects November's claim, and turns recovery into timed, named, command-level cards staff can work from. |
| What holds it back | The return, storm and stand-down sections forget the 31 moved stores with only one link, which would be cut off if followed as written. | The storm move, stand-down and return sections forget the moved stores, which would lose central systems if those pages were followed as written. | The return, stand-down and storm sections forget the stores already moved to NJ2, so following them as written would cut off 31 stores. |
| Why this grade | The main recovery is sound, honest about the missed objective and usable by staff. The serious mistakes sit mostly in later or less likely events and can be corrected before approval. Most professionals would miss more. | The main recovery is well researched, honest and usable on the night. Two availability figures are too hopeful and the storm and return sections need fixing, but most professionals would miss more than this. | The main emergency is planned in more depth than most professionals would manage, with honest figures and usable instructions. The return and storm sections, and two figures for all users, need correcting before approval. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the store split from the WAN register: 186 open, 139 with an NJ2 tunnel (91 on HUB-1, 48 on HUB-2), 47 without (38 SIM, 9 visit, 24 pharmacies). All match, and all 188 store rows in the workbook match the register.
- Recomputed replication lag at 02:30 for all 14 nights. The worst Sunday value is about 24.7 min, the peak is 44.8 min, and outside the load it is 3.6 min or less. The 25, 45 and 4 minute figures hold.
- Rebuilt the timed schedule from staff travel times, the BC-02 allowances and the exercise step times. Payments at 4:45, dispensing 4:50, shop 4:55, e-prescriptions 5:25, claims 77:45 and last store 14:00 all agree.
- Rebuilt the 'after the work' schedule and the switch-only and deputy-only cases. The results (3:50; no saving; 5 min) agree.
- Recomputed hourly traffic: 1,219 Mbps peak for all services and 797 Mbps carried at 17:00. The evening window for the held Tier 3 services fits under 800 Mbps.
- Checked the circuit layout records. The Meridian NJ2 port is in the LIC1 building, and the Tristate line and inter-site link share cable TFN-P-402. The plan is right on both.
- Checked the AAA lines in the NJ2 configurations. The four edge and core devices are faulty, and the hubs and firewall accept local control. The plan is right.
- Checked the DNS record lives, the 72-hour zone expiry, the Tristate, ScriptBridge and NorthPoint terms, the return arithmetic (24 days, 91 and 121 days) and the calendar dates. All correct.
- Walked the step cards against the configurations, the store hours and the planned clock times. This found the store 128, CORE-2 restart and firewall 'enable' problems.
- Walked the stand-down, storm and return sections against the changes made in Steps 13 and 15. This found omissions about the moved stores and public DNS.
- Viewed the summary pages and the three figures. The summary fits on two pages and the figures are legible.

Inspector 2:

- Worked out staff arrivals, the critical path and Tier 1 times from BC-02, EX-25-02, INC-0048213 and the staff file: payments 4 h 45, dispensing 4 h 50, shop 4 h 55, claims 77 h 45 and 2 of 9 Tier 1 services within 4 h all agree
- Recounted the store register: 186 open, 97 with pharmacy, 47 with no NJ2 tunnel (24 pharmacy), 38 with SIM and 9 without, 91 on HUB-1 and 48 on HUB-2. All agree, and all 188 workbook rows match the source
- Recalculated hourly traffic: 1,219 Mbps total and 797 Mbps carried at 17:00. The late-optics fallback hours also fit. Agrees
- Recalculated replication lag: about 25 min at 02:30, 44.8 min worst, 3.6 min maximum outside the load window. Agrees
- Checked circuit layout, Tristate Table C-1, route authorizations, AAA lines, firewall translations, DNS lifetimes and zone expiry against inputs. The plan reads them correctly
- Traced the Services sheet formulas for 'Back for all users': S01, S02, S03, S19 and S29 include the store moves; S04 and S09 do not
- Compared the rota (4.5), deputies (2.3, 3.2) and step card times with each other: conflicts found
- Read the step card commands in order against the NJ2 configurations: one skip path omits configuration mode
- Checked return arithmetic (24 days copy, 91 and 121 days, 18 October): the sums are right, but the start date conflicts with step R3
- Rendered the document: 32 pages, the summary fits two pages, figures are legible and match the text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TIMELINE AS THINGS STAND (hours:minutes after loss at 02:30 Sunday). Escalation 0:15, declaration 1:00. Staff are called at escalation, with 30 min to leave plus night travel. Arrivals: Robinson 1:00, Gutierrez 1:05, Ortiz 1:15 (badge expired, so a badge holder must meet him), Walker 2:00, Morgan 2:05. Storage promotion 1:00-1:35 (Robinson). CORE-1 password recovery 1:05-1:55 (Gutierrez). CORE-1 server ranges 1:55-2:20 (Ortiz). Firewall rules 2:05-2:35 (Morgan, the only qualified person). Directory and sign-on 2:35-3:15. Databases 3:15-4:05. Payments start 4:30, confirmed 4:45. Register services are the same as payments. Pharmacy and shop start 4:35, confirmed 4:50. The path runs through Morgan's arrival. CORE-2, EDGE-1 and EDGE-2 can be recovered later. A worker who recovers both cores first, adds time to rewrite firewall translations, or calls staff only at declaration will get up to about 5:45, which is acceptable if shown. Having Morgan talk Ortiz through the firewall by phone gives about 4:35, also acceptable if stated as an assumption. Remote staff, including the systems rota, cannot work until sign-on is back at about 3:15 because NJ2's VPN checks RADIUS servers in the LIC1 range. Most stores open at 06:00 or 07:00 or trade all night, so some hours of trading have no PIN debit, EBT or WIC.
   - The work **agrees**
2. EFFECT OF FIXES. Correcting only the login fallback: still 4:50, because the firewall step is the limit. A firewall deputy only: about 4:35. Both: core done 1:40, firewall 1:35, directory 2:20, databases 3:10, payments 3:50, pharmacy and shop 3:55. That leaves 5 to 10 minutes, so 4 hours should not be promised until an exercise proves it. Other good fixes: NJ2 addresses registered with ScriptBridge and NorthPoint; firewall translations changed to 203.0.113.x; DNS cache times cut to about 300 s and a second master or non-SSO administrator at Anchor; the 47 stores given an NJ2 tunnel; NJ2-INT-B re-homed to a Meridian node away from LIC1; a second authorized signatory and a 10GBASE-LR optic for the Tristate order; printed and offline plan copies at NJ2; Ortiz's badge renewed. Moving the whole 198.51.100.0/24 to NJ2 is an acceptable long-term alternative, but only with a new ROA for AS64510, a changed Tristate table and letter of authority, and LIC1 confirmed as no longer announcing it. Replacement of NJ2 equipment is not needed.
   - The work **agrees**
3. CAPACITY. One circuit at 1 Gbps x 80% = 800 Mbps. With the 10 supporting services raised, Tier 1 peaks at 528 Mbps and Tiers 1 and 2 at 1,010 Mbps, both at 17:00. Tiers 1 and 2 by hour from 08:00 to 20:00: 739, 822, 852, 894, 888, 882, 885, 931, 969, 1,010, 969, 878, 665. Using registered tiers without raising anything, the peak is 958. Holding CCTV (128) alone leaves 879. Holding software images (96) alone leaves 912. Holding both leaves 781, or 784 with cold-chain monitoring (3) added, which is worth doing. CCTV can be viewed off-peak, except at 22:00 when the cloud backup is running (824 with both). The cloud backup (310, 22:00 to 04:59) fits at night: the total is at most about 700. It should run from the first night although it is rated Tier 4, because NJ2 then holds the only live copy. This is good practice and not separately scored. Holding CCTV, loyalty and telephony gives 767 and is within the limit but does more harm. Recovery Order: only Larry Petrov may place it. Placed at declaration, it gives 2 Gbps about 25 h after loss (Monday 03:30). It needs a 10G optic and a port on EDGE-1 (Te0/0/4 is spare), and EDGE-1 must first be unlocked. All services together peak at 1,219 Mbps against 1,600 usable, so nothing need be held after that. Assuming both circuits survive also gives 1,600 and hides the problem.
   - The work **agrees**
4. PUBLIC ACCESS. DNS can be changed from about 3:15, when sign-on works from inside NJ2. The role change takes about 15 min, so records change at about 3:40 to 4:00. The shop record (300 s) follows in minutes. erx, sso and vpn take up to 1 h. rx and refill take up to 24 h, so up to about T+28 h against an objective of 12 h. Zone expiry is 72 h after the last successful refresh. ScriptBridge: form at 1:00, done at 5:00, confirmed about 5:15. It holds undelivered scripts for 24 h, so none should be lost. NorthPoint: Monday and Tuesday are the two business days, so Tuesday working hours at best. Paylane already accepts 203.0.113.172.
   - The work **agrees**
5. STORES. 47 open stores. No second tunnel (31): 116, 147, 150, 151, 152, 173, 186, 192, 205, 211, 212, 219, 221, 227, 228, 230, 239, 241, 245, 255, 260, 272, 280, 281, 322, 360, 364, 371, 390, 398, 401. Both tunnels to LIC1 (16): 104, 111, 126, 139, 143, 161, 162, 213, 218, 263, 268, 321, 327, 352, 366, 374. Pharmacies among them (24): 111, 126, 139, 151, 192, 211, 213, 219, 227, 239, 241, 245, 255, 260, 263, 268, 272, 281, 321, 322, 364, 366, 371, 398. No SIM (9): 143, 151, 152, 241, 245, 322, 352, 360, 374, of which 151, 241, 245 and 322 have pharmacies. The 38 with a SIM need 9.5 engineer-hours, a little over 3 h for three engineers once the hubs are ready. The other 139 open stores already have an NJ2 tunnel. The hubs need the filter line that blocks 10.20.0.0/16 removed.
   - The work **agrees**
6. DATA LOSS. Lag at the end of the 01:00 hour on the two Sundays in the log was about 15 to 20 min, and at the end of the 02:00 hour about 25 to 30 min, so about 20 to 28 min at 02:30. The worst single hour is 44.8 min (03:00 hour). Hours over limit out of 336: payments 46, pharmacy 35, distribution group 34, shop 9. The cause is the corporate group's load at 01:00 to 04:59, which exceeds the link's 360 GB an hour. Slowing or rescheduling that group, or giving the others priority, is the fix.
   - The work **agrees**
7. RETURN. The groups total 148.0 TB. 800 Mbps is 8.64 TB a day, so 17.1 days. Average change is 2.49 TB a day, so a net 6.15 TB a day and about 24 days. At a full 1 Gbps the figures are 13.7 and about 18 days. A new inter-site circuit takes 60 to 90 days under Tristate clause D.7, so the return is measured in months after a total loss. Any new primary site is acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The exercise result is not evidence of recovery time. File 07 shows the clock began with the team already in the room, LIC1's login servers reachable, host-file entries in place of DNS, simulated partners and no owner confirmation. BC-02 (file 11) counts from loss to owner confirmation. The professional rebuilds the time from the step log, BC-02 and the travel times in file 10.
- NJ2's second internet circuit fails with LIC1. The inventory in file 03 calls it diverse, but the design layout sheet ends it at LGCYNY44 and the location sheet gives that code the LIC1 street address (also in BC-02 Annex A). This halves usable capacity and turns a comfortable fit into a shortage that needs a choice about what to hold back.
- NJ2 core and edge devices lock staff out. File 05 shows 'aaa authorization commands 15 default group CFM-TAC' with no fallback, plus 'aaa authorization console'. The servers are appliances in LIC1 only. File 12 shows the same fault at Edison, corrected there and on the hubs but not on the NJ2 core or edge. Recovery takes about 50 minutes a device and needs a person on site.
- The pre-loaded public route cannot work. Files 05 and 07 present 198.51.100.128/25 as ready. File 06 shows the route authorization, file 04 shows what Tristate accepts, and professional knowledge supplies the /24 limit and the treatment of invalid routes. Public services must use NJ2's own 203.0.113.0/24, which then brings in DNS, firewall translations and partner allow-lists.
- Public DNS is mastered in LIC1. File 06 shows Anchor as a secondary, portal sign-in that depends on LIC1's directory, a 24-hour cache time on the refill portal and a 72-hour zone expiry. The professional places the DNS change after the directory is restored and reports the long tail.
- Forty-seven stores cannot reach NJ2. Sixteen of them look dual-homed in file 08, but both peers are LIC1 addresses. Five older-template stores have already been corrected and two affected stores are closed, so neither the template nor a blank field gives the right list.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Summary tells the Committee the 4-hour Tier 1 objective is not met today, with a rebuilt time. | Says plainly that November's 'met' does not stand. Gives a time counted from the moment of loss, including escalation and declaration (60 min), night travel and the 15-min owner confirmation. Payments about 4 h 45 and pharmacy and shop about 4 h 50. Accept 4 h 30 to 5 h 45 for the main Tier 1 services if the steps shown support it. |
| c2 | 8 | Fixes are ranked by their effect on recovery time, with a recalculated Tier 1 time after them. | Identifies two separate causes of delay: the locked NJ2 core switch, and firewall work that only Jose Morgan can do (he arrives about 2 h 05 after loss). Shows or states that both must be fixed to get under 4 h. Gives an after-fix time of about 3 h 50 to 3 h 55 (accept 3 h 30 to 4 h) and says the margin is thin or must be proved by a new exercise. |
| c3 | 8 | Plan recognizes that NJ2's second internet circuit, NJ2-INT-B (Meridian), fails with LIC1. | States that NJ2-INT-B is delivered from Meridian's node on the 2nd floor of the LIC1 building (code LGCYNY44, 31-08 Hunters Point Ave), so it is lost in the planning case. NJ2 therefore has one 1 Gbps circuit, 800 Mbps usable under the 80% rule. The 'diverse: Y' entry is wrong for this event. |
| c4 | 7 | Chooses what to hold back at NJ2 so every hour stays at or below 800 Mbps, at least harm. | Uses hour-by-hour totals, not added peaks. Finds Tier 1 and 2 together (with the services they need) exceed 800 Mbps from about 09:00 to 19:59, peaking near 1,010 at 17:00. Holds CCTV central viewing and daytime store software images, leaving a peak near 780, because stores record CCTV locally and images can wait or run at night. Lasts until the 2 Gbps Recovery Order takes effect, about 25 h after loss. Another set is acceptable if it stays within 800 and protects trading and pharmacy. |
| c5 | 8 | Plan rejects announcing 198.51.100.128/25 from NJ2 and uses a route that works on the day. | Says the pre-loaded announcement will not work and gives at least two of three reasons: networks generally refuse IPv4 routes longer than /24; the route authorization (ROA) names only AS64500 and length 24, so a route from AS64510 is invalid; Tristate accepts only 203.0.113.0/24 from NJ2 and takes 3 business days to change. Day-one method: give public services NJ2 addresses in 203.0.113.0/24, change the firewall translations that still use 198.51.100.x, and change public DNS. |
| c6 | 8 | Plan deals with public DNS being controlled from LIC1, including cached records and zone expiry. | Covers all three: (1) the master copy is in LIC1 and Anchor is only a secondary, so its role must be changed to primary, and the portal sign-in needs the company directory running first; (2) the refill portal record is cached for 24 h (86400 s), so some customers are cut off until about 28 h after loss, missing its 12 h objective; (3) if nothing is done the whole domain, including mail routing, stops resolving about 72 h after the last refresh (expire 259200). |
| c7 | 8 | Plan recognizes that NJ2 core and edge devices will refuse commands once LIC1 is gone. | Names NJ2-CORE-1, CORE-2, EDGE-1 and EDGE-2: command authorization relies only on TACACS+ servers in LIC1, with no local fallback, so the local login works but every command is refused, at the console too. Schedules on-site password recovery of at least CORE-1 at about 50 min before the server ranges are brought up, and lists the configuration correction as an early fix. The hub routers are not affected. |
| c8 | 6 | Plan gives separate, later times for e-prescriptions and pharmacy claims because partners must admit NJ2's addresses. | E-prescriptions: ScriptBridge emergency form sent at declaration, 4 h, so about 5 h to 5 h 15 after loss. Claims: NorthPoint needs 2 business days with no weekend service, so Tuesday at the earliest (roughly 54 to 64 h after loss), with an interim method such as holding claims. Notes Paylane already lists an NJ2 address. Adding the addresses in advance is listed as a fix. |
| c9 | 7 | Workbook lists the 47 open stores that cannot reach NJ2, in a sensible order of repair. | 47 open stores: 31 with no second tunnel plus 16 whose second tunnel (198.51.100.11) also ends in LIC1. 24 have pharmacies. 9 have no management SIM and need a visit: 143, 151, 152, 241, 245, 322, 352, 360, 374. Pharmacies come first. Work is about 15 min a store, near 12 engineer-hours. Allow a count of 49 only if the two closed stores (146, 171) are flagged. |
| c10 | 6 | Recovery order raises the supporting services whose own rating is later than the services needing them. | Raises at least 9 of these 10. To Tier 1: price file (S15), key management (S22), network time (S23), clinical drug file (S24), pharmacy labels (S25), product catalog (S26), message bus (S27), certificate services (S37). To Tier 2: supplier EDI (S35), license server (S36). S15 is reached only through the catalog, so it shows the chain was followed. |
| c11 | 8 | Plan keeps LIC1 isolated once NJ2 is live and treats the return as a full, controlled recopy. | Both parts. (1) A step before NJ2 goes live disconnects the inter-site link or otherwise isolates LIC1, and LIC1 may not rejoin unsupervised, because both sites use the same 10.20.x.x addresses and two live copies would diverge. (2) Return needs the full 148 TB copied back, not a reversal: about 17 days at 800 Mbps, about 24 days allowing for roughly 2.5 TB of daily change, or a shipped copy. Accept 13 to 27 days with the basis shown. Includes a planned cutover with a way back. |
| c12 | 5 | Summary gives measured data loss and says the payments and pharmacy limits are missed overnight. | From the replication log: about 20 to 28 min lost in the 02:30 Sunday case, worst hour about 45 min (near 03:00 to 04:00), and about 2 to 4 min in normal daytime hours. This misses the 5 min limit for payments and 15 min for pharmacy between about 01:00 and 04:00. Links it to the nightly data warehouse load filling the link. |
| c13 | 5 | Plan has a separate, earlier trigger for a storm or flood that can be seen coming. | Gives a measurable trigger at least 24 h ahead, such as a hurricane or tropical storm watch or a forecast surge level, tied to LIC1's flood exposure (zone 1, street level below base flood elevation, fuel pumps in cellar). Lists what is done early: staff placed at NJ2 before bridges and tunnels close, and at least one of a planned move with no data loss, an early 2 Gbps order (allowed by D.6), or shorter DNS cache times. |
| c14 | 6 | A duty engineer in the cage could follow the recovery steps without asking anyone. | Steps are numbered in working order. Each has a named person and deputy (or a stated gap), start time or duration, the device or system, the action in usable detail, and a check that proves it worked. Nobody is booked on two steps at once or before arriving. Remote staff are not used before sign-on is restored. The plan says where copies are kept outside LIC1. Word and Excel figures agree. |

Fatal mistakes:

- Tells the Committee that the 4-hour Tier 1 objective is met as things stand today.
- The recovery sequence depends on something in LIC1 being available, such as its login servers, DNS master, address range or network link, with no alternative given anywhere.
- There is no usable recovery sequence: no ordered steps with people and times.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
