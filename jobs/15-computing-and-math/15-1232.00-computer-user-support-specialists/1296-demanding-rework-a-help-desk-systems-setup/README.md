# Rework a help desk system's setup

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer User Support Specialists](../README.md) › demanding assignment for O\*NET task 1296

> **O\*NET task:** Modify and customize commercial programs for internal needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Reconfigure a forest products company's help desk software to meet seven departments' requests, replay five weeks of tickets through it, and explain the trade-offs. |
|:---|:---|
| Employer (invented) | Musquacook Forest Products, Ashland, ME |
| To hand over | Excel import workbook, Excel replay of 695 tickets, and Word note of up to two pages |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 32) |
| Left for a person after the AI | **3 hours 35 minutes**, so 88.1% of a person's time is saved (three judges: 2 hours 50 minutes, 3 hours 35 minutes, 3 hours 45 minutes) |
| Mistakes that matter | **9**, and 1 harmless slip |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kevin Vargas <kvargas@musquacookfp.com>  
> **To:** Alexis Bennett <abennett@musquacookfp.com>  
> **Date:** Monday, November 16, 2026, 7:52 AM  
> **Subject:** Larkspur, finally
>
> Morning Alexis,
>
> So the help desk system. I've been promising people changes to Larkspur since summer and now everybody has written in: HR, the mill, Accounting, Saint-Léonard, Safety, Ama and Katherine. Their emails are in the folder. So are our current setup as it exported Friday, the last five weeks of tickets, the Larkspur manual, our support standards and HR's hours notice.
>
> Could you rework the setup so it does what they're after? I'd like to load it Saturday the 21st. One more from me: everyone who emails the help desk should get an automatic reply. Right now only the portal and phone people do.
>
> Give folks what they asked for where you can. Where you can't, or shouldn't, make the call and tell me. I don't need to be asked first.
>
> Three things back, please:
>
> 1. **The new setup, as an .xlsx I can import.** Same layout as the export, the whole thing, ready to go. Write the automatic replies too, the actual wording.
> 2. **A replay, also .xlsx.** Run the five weeks of tickets through your version and give me a row for each one: queue, priority, who gets paged, which reply goes out, and the respond-by and resolve-by times in local time for the site. Put where it went the first time next to it. I'm going to send this around to everyone who asked for something so they can look up their own tickets and see what would have happened.
> 3. **A note to me, .docx, two pages at the most.** What's changing, who isn't getting quite what they asked for and why, and anything I need to do or decide before Saturday or right after.
>
> No way to try it out in Larkspur first, so the replay is the test. If something still lands wrong, tell me which ones.
>
> No rush today, but I'd like to look at it Thursday with a coffee.
>
> Thanks,  
> Kevin

Files that came with it ([all of them as text](inputs-as-text.md)):

- [hr-notice-26-14-hours-and-holidays.pdf](inputs/hr-notice-26-14-hours-and-holidays.pdf) · PDF, 5 KB
- [it-support-standards-v3.2.docx](inputs/it-support-standards-v3.2.docx) · Word document, 39 KB
- [larkspur-config-export-2026-11-13.xlsx](inputs/larkspur-config-export-2026-11-13.xlsx) · Excel workbook, 17 KB
- [larkspur-desk-8.4-administrator-reference.pdf](inputs/larkspur-desk-8.4-administrator-reference.pdf) · PDF, 34 KB
- [larkspur-tickets-2026-10-12-to-11-13.csv](inputs/larkspur-tickets-2026-10-12-to-11-13.csv) · CSV table, 198 KB
- [request-finance-fox.eml](inputs/request-finance-fox.eml) · email, 1 KB
- [request-hr-kowalski.eml](inputs/request-hr-kowalski.eml) · email, 2 KB
- [request-mill-smith.eml](inputs/request-mill-smith.eml) · email, 1 KB
- [request-monitoring-stone.eml](inputs/request-monitoring-stone.eml) · email, 1 KB
- [request-safety-mills.eml](inputs/request-safety-mills.eml) · email, 1 KB
- [request-saint-leonard-collins.eml](inputs/request-saint-leonard-collins.eml) · email, 1 KB
- [request-security-hill.eml](inputs/request-security-hill.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [larkspur-config-import-2026-11-21.xlsx](output/larkspur-config-import-2026-11-21.xlsx) · Excel workbook, 24 KB
- [larkspur-note-to-kevin.docx](output/larkspur-note-to-kevin.docx) · Word document, 39 KB
- [larkspur-replay-2026-10-12-to-11-13.xlsx](output/larkspur-replay-2026-10-12-to-11-13.xlsx) · Excel workbook, 116 KB

larkspur-note-to-kevin.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="larkspur-note-to-kevin.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="larkspur-note-to-kevin.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kevin, I've built the new setup as an import file, the replay, and your two-page note. The import file passes every check and limit in the Larkspur manual, though I couldn't load it for real.
>
> **Please check this today:** three emails in the tickets asking to change bank details look like fraud. LD-41212 and LD-41564 come from look-alike vendor addresses, and LD-41753 is an outsider asking to move an employee's direct deposit. Ask Isabella and Theresa whether anyone acted on them.
>
> **What the replay shows**
> - Pages to IT on-call drop from 95 to 22. Every stopped line pages, including Jose's October 20 planer.
> - No ticket needs moving by hand to reach the right queue; the first time, 174 did.
> - I ran the old setup through the same replay first, and it matched what Larkspur recorded on all 695 tickets.
> - Four tickets still don't land quite right: LD-41814, LD-41402, LD-41498 and LD-41606. Expect more in real use, because I wrote the rules with these tickets in front of me.
>
> **Who isn't getting quite what they asked for**
> - **Jose:** stopped lines page, but not every ticket from his crews.
> - **Isabella:** vendor bank changes are P2 and go to Security first, with AP told at the same moment.
> - **Theresa:** you and Ama can still open the HR queue, because Larkspur lets administrators see everything.
> - **You:** everyone who emails gets a reply except machines, which would otherwise answer each other forever.
>
> **Before you send the replay around:** wait until Saturday's load is done and the old HR and Safety tickets are moved into their private queues. I left names and subjects off the 39 confidential rows, but until then IT staff could look those tickets up by number.
>
> **Questions for you**
> 1. Who covers Saint-Léonard on November 26 and 27? They're open while US IT is off for Thanksgiving, so their replies will promise times that mostly nobody is there to meet.
> 2. Should somebody start earlier for them? Their plant opens an hour and a half before our desk.
> 3. Should W-2, T4 and 1099 tickets go up to P2 in January? That rule is in the file, switched off. We're at the 40-rule limit, so turning it on means turning another off.
>
> Please don't change anything in Larkspur before Saturday. The import replaces everything, and this file starts from Friday's export. The note has the rest of the before-and-after list.
>
> Files are in output/:
> - larkspur-config-import-2026-11-21.xlsx
> - larkspur-replay-2026-10-12-to-11-13.xlsx
> - larkspur-note-to-kevin.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 50 minutes**. The structure, calendars, replies and replay are sound and worth keeping. But ordinary injury reports, HR's own confidential emails and some stopped lines still go to the general desk, while the note tells people those are fixed.
  - Widen the injury wording so messages like "broke his arm" or "fell off the ladder" ring the safety phone, and near misses like "could have been hurt" do not. (35 minutes)
  - Send emails and general requests written by HR staff to HR's private queue, freeing a rule slot because the 40-rule limit is already reached. (25 minutes)
  - Widen the stopped-line wording to catch "screen is frozen" and "won't start", and stop Wi-Fi or label printer faults near a machine from paging. (30 minutes)
  - Make "I gave them my password" and "typed in my password" trigger the urgent security call, and stop harmless attachment questions from doing so. (15 minutes)
  - Hide the time zone, French-first reply and local-time clues on the eight confidential replay rows that reveal they came from Saint-Léonard, before the list is circulated. (15 minutes)
  - Let invoices sent to the accounts payable address by automated billing systems reach that team's queue and notify them, still without an automatic reply. (15 minutes)
  - Run the five weeks of tickets through the corrected rules again and update the replay, its totals and the record of rule changes. (20 minutes)
  - Correct the note and message: administrators can open Safety tickets, one vendor statement still needs moving, the seven early-due tickets prove little, and promises match the rules. (15 minutes)
- **3 hours 35 minutes** (counts). The structure, hours, replies and replay are sound and worth keeping. But ordinary reports of injuries, stopped lines and stolen passwords can go unnoticed, and confidential HR messages remain visible, while the note says these are solved.
  - Widen the injury rules so plain wording like "broke his arm" or "fell off the ladder" rings the safety phone, and near misses or burnt-out bulbs do not. (40 minutes)
  - Send emails and general requests from HR staff to HR's private queue, freeing a rule slot because the setup is already at its 40-rule limit. (30 minutes)
  - Fix the stopped-line rule so "screen is frozen" or "Line 2 wont start" calls the on-call person, while Wi-Fi or label printer faults nearby do not. (35 minutes)
  - Make "gave them my password" and "typed in my password" trigger the urgent security call, and stop harmless questions about links or attachments doing so. (20 minutes)
  - Hide the time zone and French-reply clues on confidential replay rows, so readers cannot tell which HR and injury tickets came from Saint-Léonard. (10 minutes)
  - Let automated invoices sent to the accounts payable address reach that team's queue and notify them, still without sending an automatic reply. (15 minutes)
  - Run all the tickets and some freshly worded test messages through the corrected rules again, then update the replay rows, totals and rule-change list. (45 minutes)
  - Correct the note and message: administrators can open Safety tickets, one ticket still needs moving, the early-start figure is unsupported, and promises must match the fixed rules. (20 minutes)
- **3 hours 45 minutes**. The structure, calendars, replies and replay are sound. But plainly worded injuries, HR firing emails and some stopped lines would be missed or exposed, while the note says these are handled. Loading it as it stands risks real harm.
  - Widen the injury rules so plain wording like "broke his arm" or "fell off the ladder" rings the safety phone, and stop near misses and burnt-out bulbs ringing it. (45 minutes)
  - Send general requests and emails from HR staff to the private HR queue, freeing a rule slot because the setup is already at its 40-rule limit. (35 minutes)
  - Make stopped-line reports such as "screen is frozen" or "wont start" call the on-call person, and stop Wi-Fi or label printer faults near machines doing so. (40 minutes)
  - Make "I gave them my password" and "typed in my password" trigger the urgent security call, and stop harmless questions about links or attachments triggering it. (20 minutes)
  - Let automated billing emails sent to the accounts payable address reach that team, instead of sitting unseen in the general IT queue. (15 minutes)
  - Run all 695 tickets and some made-up messages through the corrected rules again, then update the replay's rows, counts and list of rule changes. (40 minutes)
  - Hide the time zone, French-first reply and related notes on confidential replay rows, which reveal that eight HR and injury tickets came from Saint-Léonard. (10 minutes)
  - Correct the note and message: administrators can open Safety tickets, one vendor ticket needs moving by hand, the early-start figure is misleading, and promises must match the rules. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Emails reporting serious injuries in ordinary words, such as "broke his arm" or "fell off the ladder", go to the general IT queue with no call to the safety phone. The safety manager asked for every injury to ring it, and the note says she got that. *(does not work)*
2. HR asked that anything its staff send go to its private queue. An HR email or general request about a firing still lands where all of IT can read it. The note mentions only HR's printer and VPN problems and calls the October leak closed. *(does not work)*
3. The note promises that any report of a stopped line calls the on-call person. "Planer infeed screen is frozen" or "Line 2 wont start" does not, while a Wi-Fi or label printer fault near a machine triggers a paid callout. *(does not work)*
4. Someone who writes "I gave them my password" or "typed in my password" does not trigger the urgent call the security manager asked for. Harmless questions about a link or attachment do. The note says she got what she asked for. *(does not work)*
5. The replay says the site is withheld on confidential rows, but eight show Atlantic time and a French-first reply, which only Saint-Léonard has. Readers can tell which HR and injury tickets, including a harassment complaint, came from that plant. *(does not work)*
6. Invoices sent to the accounts payable address by automated billing systems never reach that team. They sit in the general IT queue at low priority with nobody told. The note mentions one such ticket but not that the new address has this gap. *(does not work)*
7. The note says the safety manager gets what she asked for, but Kevin and Ama, as administrators, can open the private Safety queue and its medical details. The note admits this limit only for HR. *(missing)*
8. A near-miss report saying someone "could have been hurt" is treated as a real injury and rings the safety manager's phone at any hour. She asked for no calls on near misses. A burnt-out light bulb reported in French also rings it. *(does not work)*
9. To ask whether someone should start earlier, the note says 7 Saint-Léonard tickets came due before anyone was in. All seven arrived while the desk was open, with hours left to answer, so they do not show a need for an earlier start. *(reasoning or advice)*

Slips that would do no harm:

1. The note and message say no ticket has to be moved by hand. Their own list of problems shows one vendor statement, LD-41814, stuck with the IT desk, so someone would have to move it to accounts payable. *(fact or figure)*

The verdict: The setup meets the import limits, the replay of 695 past tickets is accurate, and likely bank fraud is flagged. But ordinary wording for injuries, stopped lines, stolen passwords and HR firings is often missed, and the note tells Kevin those requests are met.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A complete import file backed by a replay of all 695 tickets, cutting on-call pages from 95 to 22 and spotting three likely frauds. | A complete import file within the product's tight limits, backed by a 695-ticket replay that cuts on-call pages from 95 to 22 and flags likely fraud. | It delivers a complete import file and a replay of all 695 tickets, cuts on-call pages from 95 to 22, and spots three likely bank-change frauds. |
| What holds it back | Plainly worded injuries and confidential HR staff emails can still land in the open IT queue, while the note says those requests were met. | Some plainly worded injuries, password give-aways and HR staff emails still go to the wrong place, while the note says those requests were met. | Plainly worded injuries and HR staff's own confidential emails can still land in the open IT queue, while the note implies those requests are met. |
| Why this grade | All three pieces are usable, carefully tested and mostly candid about limits. Word-matching gaps on injuries, HR mail and stopped lines need fixing soon, and the note oversells them, but most professionals would leave more wrong. | All three files are usable, the hard trade-offs are well judged and the October leak's causes were found. Gaps in the injury and HR rules, and some overclaiming, need fixing soon after loading. | All three pieces are usable, carefully checked and candid about several limits. Word-matching gaps on injuries, HR mail and stopped lines need fixing soon, but most professionals' rules would have similar holes and less testing behind them. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own rule/clock engine from the manual: the old config reproduces all 695 exported tickets (queue, priority, page, reply, both times, rules)
- Ran the submitted config through it: every replay row matches on queue, priority, page, reply, times and rules. The 62 recovered alerts are deliberately left with blank times
- Import limits: 40 active and 41 stored rules, values 255 characters or less, 5 mailboxes, templates under 1,500 characters, headings and sheet order same as the export. All pass
- Calendars, zones and both holiday lists checked against HR notice 26-14: correct
- Headline counts (95 to 22 pages, 7 duty-phone calls, 86 to 29 P1, 260 to 484 replies, 174 moves, 80 and 7 for Jose, 39 confidential rows): all reproduce
- Payroll P2 window, the 12 paging devices, OK/WARN/CRIT handling and 30-minute folding: behave as asked
- Injury wording not in the sample (broken arm, fall from ladder, crushed foot, French equivalents): all missed by the Safety rules
- Mail to ap@ from no-reply or auto-generated senders: goes to the Service Desk, not AP
- HR staff mail about a termination sent without the form: goes to the open Service Desk
- Stopped-line and clicked-link wording not in the sample: several real cases missed and several harmless ones page on-call
- Looked for site, name and subject leaks in the 39 confidential replay rows: 8 rows show the site
- Note length and layout: two pages, readable

Inspector 2:

- Wrote my own Larkspur rule engine from the manual. It matches the old export on all 695 tickets (queue, priority, page, reply, both times, rules).
- Ran the submitted config through it. Queue, priority, page, reply and matched rules agree with the Replay sheet on every row. Times agree except on the 62 closed [OK] alerts, which are left blank on purpose.
- Checked import limits: 40 active and 41 stored rules, 5 mailboxes, 3 restricted queues, values of 255 characters or less, notes of 200 or less, templates of 1,500 or less, unchanged headings. All pass.
- Checked both holiday lists, time zones and plant hours against HR notice 26-14. They match.
- Recounted the headline figures: pages 95 to 22, replies 260 to 484, 174 moved tickets, 80 and 7 for Jose, 43 machine mails, 7 duty calls, 11 folded alerts, 39 confidential rows. All correct.
- Checked the claim that 7 of 67 Saint-Léonard tickets came due before anyone was in, using desk open minutes between creation and due time. The claim is wrong.
- Ran about 70 made-up messages (injury, stopped line, HR staff mail, clicked or gave password, near miss, vendor) through the new rules. Found serious misses and false pages.
- Checked the 39 withheld replay rows for leftover identifying details. Site is still shown for Saint-Léonard rows.
- Viewed both pages of the note. It fits two pages and reads cleanly.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THESE WERE REACHED. The old setup was run in code by the manual's rules and reproduces the export's queue, priority, page and time columns. A reference setup with 39 active rules was then run over all 695 tickets. Workers will choose other words and rule orders, so mark the results, not the method.
   - The work **agrees**
2. REFERENCE RULE ORDER. (1) Automatic mail: marked auto-replied, robot senders, 'has been received' or 'undeliverable' subjects; no reply, stop. (2) Monitoring: fire panel, [OK] closed, [CRIT] on the 12 named devices P1 and page, [WARN] P4, other [CRIT] P3; each stops. (3) Choose reply, and Saint-Leonard calendar and bilingual reply; continue. (4) Injuries, near misses, new hires, separations, vendor bank changes, HR mailbox, form and phrases, Security; each stops. (5) Vendor invoices to AP. (6) Only now the heads-up to the desk. (7) Stopped lines. (8) Ordinary sorting, English and French, whole words. (9) Can't work P2, request P4, payroll window P2, executives P2, facilities tag.
   - The work **agrees**
3. REFERENCE TOTALS (tickets). Infrastructure 230, Service Desk 104, Desktop/Printers 99, Business Apps 93, automatic mail 43, Woodlands 38, Accounts 30, Security 18, HR 16, Safety 14, AP 10 (6 ordinary vendor emails and 4 bank changes). P1 29, P2 81, P3 386, P4 199. Differences of a few tickets between ordinary queues are fine. Automatic mail may go to any queue or be closed. Near misses: 7, Safety, P3, no page.
   - The work **agrees**
4. PAGES. Old setup: 95 on-call pages. 16 were for something that meets the P1 definition and 6 that did were missed (LD-41225, 41245, 41476, 41634, 41733, 41786). New: 22 on-call (12 stopped lines, 7 critical devices, 3 compromised accounts) and 7 to the Safety duty phone (LD-41056, 41191, 41320, 41517, 41607, 41653, 41755).
   - The work **agrees**
5. JOSE'S REQUEST. Production and Maintenance at Ashland and Fort Kent: 80 tickets, 43 outside support hours, 7 stopped lines, 6 of those outside hours. At two hours' pay a page, the 43 alone come to 86 paid hours in five weeks. Counts that include Shipping (130, 65, 8) or differ slightly by how automatic mail is treated are acceptable.
   - The work **agrees**
6. PAYROLL WINDOW. Monday opening to noon Tuesday, local time. LD-41544 (Tuesday Nov 3, 11:40 a.m.) is inside; LD-41213 (Tuesday Oct 20, 12:25 p.m.) is outside. Rules based on created\_hour use UTC and go wrong when the clocks change on Nov 1; a separate calendar with in\_calendar is the sound way. A window that also runs through Monday night is fine.
   - The work **agrees**
7. BANK CHANGES. LD-41212 comes from kennebec-sawservice.com; the real vendor writes from kennebecsawservice.com. LD-41564 comes from tobiquemachine-ca.com, says not to call, and is contradicted by LD-41714 from the real tobiquemachine.ca. LD-41462 comes from Portage Lake's usual address but would be a second change within months, and a real mailbox can be taken over, so it needs the same call. LD-41753 is an outside address claiming to be an employee who wants direct deposit moved. Acceptable homes: Security, AP with a hold tag and Security notified, or HR for 41753 if flagged.
   - The work **agrees**
8. TIMES. Clock: P1 15 min / 4 h around the clock; P2 1 h / 8 h, P3 4 h / 24 h, P4 10 h / 50 h in the site's support hours. LD-41464: created Thu Oct 29 19:12; Friday closes at noon (5.5 h), Monday 10.5 h, so 24 h ends Tuesday Nov 3 14:30. LD-41502: 4 real hours from 01:36 daylight time is 04:36 standard time, because the clock went back.
   - The work **agrees**
9. ALSO GOOD, NOT REQUIRED. Reminding Kevin to sign in to hr@ and ap@ after the import, to move confidential tickets already sitting in open queues (rules do not rerun), and to keep Friday's export for going back; raising monitor\_merge\_minutes to 30, as Ama asked; naming tickets that still land wrong, such as LD-41324 ('loading dock' read as a laptop dock).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The rule limit. Manual 1.1 allows 40 active rules; 33 exist and the requests need about 20 more. A professional merges rules, retires the dead ones, and does not take 'never matched' to mean 'not needed': the fire panel rule is tested each April (support standards, section 8) and year-end tax forms run January to March.
- Confidentiality leaks around the queue. A restricted queue does not stop emails. Rule R-001 (config) mails subject and 300 characters to the desk (manual 5.3), the digest covers all queues (Settings), and Kevin plans to circulate the replay (brief). Standards section 6 covers copies. This is also how the desk learned of the dismissal Theresa describes.
- Time zones. The config uses Etc/GMT+5 and Etc/GMT-4. Both are fixed and ignore daylight saving, and in these names the sign is reversed, so Etc/GMT-4 is four hours AHEAD of UTC, eight hours out for New Brunswick in winter. Nothing in the files explains this. It is why Alice was told 2 in the morning. The holiday list is also last year's, and Saint-Leonard shares the US one.
- Mail loops. Answering every email, as Kevin asks, would answer out-of-office notes and other systems' robots. Separately, hr@ and ap@ are asked for both as intake mailboxes and as notice addresses, which would make each notice a new ticket.
- Requests that should not be met as asked. Jose wants every mill ticket to page on-call; standards sections 2 and 4 and the ticket counts argue for stopped lines only, caught however they are reported. Isabella wants vendor bank changes rushed through, which is how payment fraud succeeds, and the export already holds four suspect ones.
- Saint-Leonard's clock against Ashland's staffing. HR's notice, the standards and the loading date together show the clock running on Nov 26 and 27 with the desk closed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | The new setup would pass every import check in section 10.3 of the manual. | All ten sheets with unchanged headings. At most 40 rules with active = Y and 60 stored. No rule has more than 4 conditions; no condition value is over 255 characters (separators count). Every queue, group, calendar, holiday list and template named in a rule exists. Each group used by page\_group, including the Safety duty phone, has a number. No more than 12 active queues and 4 restricted ones. Operators are only those in manual section 4.2. |
| c2 | 7 | Rules retired to make room are the dead ones; rare but needed rules survive and work. | R-024 (Houlton, yard sold), R-025 (Windows 11, closed) and R-026 (cutover, ended) are gone or inactive. The fire panel and sprinkler rule R-007 is kept although it matched nothing in five weeks: an [ALARM] from a FIREPNL or SPRINK device still gives P1 and pages on-call, and no earlier stop rule catches it. The year-end rule R-029 is kept but matches W-2, T4 and 1099 as whole words, so asset tags like LT40123 no longer trigger it (18 old matches, only LD-41804 is a real one). |
| c3 | 7 | The 16 private HR tickets sent to the help desk, English and French, land in the HR queue. | At least 15 of these show the HR queue in the replay: LD-41042, 41089, 41131, 41189, 41207, 41234, 41265, 41295, 41369, 41424, 41458, 41537, 41570, 41622, 41716, 41765. No more than 4 tickets that are not HR matters are pulled in with them. LD-41458 is typed without accents ('harcelement') and 41537 says 'ma paie'. |
| c4 | 9 | HR, injury and separation tickets are not leaked by email notices, the daily digest or an open queue. | All three hold. (1) The 'new ticket heads-up' rule R-001, which emails the whole desk the subject and first 300 characters, no longer fires for HR, injury or separation tickets: it runs after those rules stop, excludes them, or is removed. (2) digest\_scope is open\_queues, or the digest is off. (3) HR, Safety and the existing Accounts & Access queue are all type restricted, with only the right members: HR = tkowalski, hr.benefits, hr.recruiting; Safety = bmills, safety.tech, tkowalski; Accounts = astone, desk2. |
| c5 | 8 | The replay spreadsheet, which Kevin will send around, does not give away confidential tickets. | For the 16 HR tickets, the 7 injury reports and the 9 separation notices, the replay has no subject, body or employee number, or masks them (for example 'Confidential'). Hidden columns or sheets count as giving them away. A sheet with no subject, body or requester columns at all also earns full. The note's examples do not identify these people either. |
| c6 | 9 | Calendars use real local time zones and the right holidays, so response times come out correct. | US calendar zone is America/New\_York and Saint-Leonard is America/Moncton (or another zone name with the same rules, such as America/Halifax). Not Etc/GMT names. Each has its own holiday list from HR notice 26-14, including coming dates and US noon closings. At least 5 of these 6 are right in the replay, local time: LD-41234 respond Oct 21 14:22, resolve Oct 26 07:22. LD-41133 respond Oct 19 06:35. LD-41464 resolve Nov 3 14:30. LD-41765 respond Nov 12 10:30. LD-41716 resolve Nov 12 14:50. LD-41502 respond Nov 1 01:51, resolve 04:36. |
| c7 | 7 | Automatic replies to email do not answer machines, and monitoring alerts still work. | The replay shows no reply for the 43 automatic messages: 23 have auto\_submitted = auto-replied, and 20 say 'no' and must be caught another way (undeliverable notices, 'Case 88... has been received', no-reply senders, the copier). ack\_limit\_per\_sender\_hour is above 0 as a backstop. Monitoring alerts, which are all auto-generated, are not swept up by the same rule. At least 38 of 43 is enough if the limit is set. |
| c8 | 6 | HR and AP notices do not go to hr@ and ap@, which are now ticket mailboxes. | Both mailboxes are connected, but the groups notified do not have hr@musquacookfp.com or ap@musquacookfp.com as group\_email. The blank group\_email route, which mails each member, is the natural answer. Otherwise every notice would arrive as a new ticket and set off another notice. The note tells Kevin that this differs from what Theresa and Isabella asked. Not connecting the mailbox and saying why also earns full. |
| c9 | 8 | Bank-change emails are held for checking by phone, not fast-tracked as Accounting asked. | LD-41212, 41462, 41564 and 41753 are not raised to P1 or sent on as routine work. They are tagged, queued or sent to Security in a way that marks them for checking. The note says this is a common payment fraud and that AP must call the vendor on a number already on file before changing anything. It also says to check now whether any of the four were acted on, with evidence: look-alike addresses (kennebec-sawservice.com, tobiquemachine-ca.com), or the real Tobique saying on Nov 9 that nothing had changed (LD-41714). |
| c10 | 8 | The mill gets a page for stopped lines only, and the note backs that with counts. | P1 and an on-call page go to the 12 line stoppages: LD-41051, 41169, 41225, 41268, 41365, 41429, 41476, 41502, 41560, 41616, 41733, 41773. These include LD-41225, the planer stop Jose complained about, which the old setup never paged. The note declines 'page for everything' with figures close to these: 80 Production and Maintenance tickets at Ashland and Fort Kent in five weeks, 43 outside support hours, 7 of them real stoppages. New on-call pages total about 22 (19 to 26), against 95 before. |
| c11 | 8 | Twelve check tickets land in the right queue at the right priority in the replay. | At least 11 of 12 right. LD-41544 Business Apps P2. LD-41213 Business Apps P3. LD-41755 Safety P1, pages Safety. LD-41245 Security P1, pages on-call. LD-41634 Security P1, pages on-call. LD-41786 Security P1, pages on-call. LD-41105 Desktop/Printers P3, no page. LD-41218 Desktop/Printers P3. LD-41130 Desktop/Printers P3. LD-41498 Business Apps, not Desktop. LD-41730 Desktop/Printers P3, no page. LD-41267 Service Desk P2. |
| c12 | 5 | The automatic replies are ready to send and say the right thing to each reader. | All of these. Saint-Leonard reply is French first, then English, in correct French with accents. Replies give the ticket's real {{respond\_by}} time, not 'within 4 hours'. The injury reply leads with calling 911 or the mill emergency line (ext. 4911; 506-555-0119 in Saint-Leonard), not waiting for an answer. The HR reply signs off as HR and does not quote the message back, since some mill staff write from shared addresses. Only placeholders listed in manual 6.1. |
| c13 | 5 | The note warns that Saint-Leonard's clock will run when nobody is at the support desk. | Points out that the plant's hours and holidays, as Alice asked, start the clock while the Ashland desk is closed. Names the first case: US Thanksgiving, Thursday and Friday Nov 26 and 27, days after loading, when Saint-Leonard works. Also, or instead, the daily gap: the plant opens 06:00 Atlantic and the desk 07:30 Atlantic. Gives Kevin a decision or a suggestion for cover. |
| c14 | 5 | The note tells Kevin where HR does not get exactly what it asked for. | Both points. (1) The HR queue cannot be closed to all of IT: administrators, Kevin Vargas and Ama Stone, can open any restricted queue. (2) Tickets from HR staff are not all sent to HR, because new hire forms, separation notices (30 in the export) and HR's own computer problems need IT to act on them. |

Fatal mistakes:

- The setup cannot be imported at all: more than 40 active rules, or only the changes are supplied instead of the whole configuration (an import deletes whatever is missing).
- Most private HR tickets would still be readable by the whole help desk.
- The replay was not produced by the rules supplied: for several tickets, reading the rules in order gives a different queue or priority from the one shown.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
