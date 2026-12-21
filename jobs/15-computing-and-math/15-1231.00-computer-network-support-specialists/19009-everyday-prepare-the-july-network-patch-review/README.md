# Prepare the July network patch review

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › everyday assignment for O\*NET task 19009

> **O\*NET task:** Monitor industry Web sites or publications for information about patches, releases, viruses, or potential problem identification.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The security flaws in this assignment and the notices about them are invented. A real flaw with the same number is a different one.

| What was asked | Check a month of vendor security notices against a post-production company's equipment, then decide what to patch, when, and in what order. |
|:---|:---|
| Employer (invented) | Coenties Post, New York, NY |
| To hand over | Excel workbook with patch review, maintenance window plan and carry-forward list |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 6.5) |
| Left for a person after the AI | **6 minutes**, so 98.5% of a person's time is saved (three judges: 5 minutes, 6 minutes, 8 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Homer Banks <homer@coentiespost.com>  
> **To:** Amber Patterson <amber@coentiespost.com>  
> **Date:** Mon, 20 Jul 2026, 9:04 AM  
> **Subject:** Fwd: July patch review
>
> Hey Amber,
>
> Vikram's off from today, so July's patch review is yours. Everything he'd use is attached and his note's below.
>
> I'd like one Excel workbook, set up like his June one with the same three tabs: the review, the plan for Sunday's window, and what carries forward. Call it patch_review_2026-07.xlsx. Anything that can't wait for Sunday goes at the top of the Window tab, same spot he used in June, with the day and time you want to do it.
>
> Can I have it by noon tomorrow? I'll sign it off, then Rebecca uses the Window tab to warn the rooms, so please keep that one readable for her. Amanda files the whole thing for our next content security assessment.
>
> You and Tuan are on for Sunday.
>
> Thanks!  
> Homer
>
> ---------- Forwarded message ----------  
> **From:** Vikram Yang <vikram@coentiespost.com>  
> **To:** Homer Banks <homer@coentiespost.com>  
> **Date:** Mon, 20 Jul 2026, 8:31 AM  
> **Subject:** July patch review
>
> Hi Homer,
>
> Here's the lot for whoever picks up July. The review starts from 20 June, since mine stopped on the 19th.
>
> - feed_digest_2026-06-20_to_07-19.pdf: everything the feeds saved
> - kev_added_2026-06-20_to_07-19.csv: what CISA added to KEV
> - inventory_2026-07-17.xlsx: Friday's versions, nothing has changed since
> - patch_review_2026-06.xlsx: last month's, open items are on the last tab
> - patch_policy_v1.4.docx: priorities, window rules, usual times
> - room_bookings_2026-07-20_to_08-02.csv: from scheduling this morning
>
> Vikram

Files that came with it ([all of them as text](inputs-as-text.md)):

- [feed\_digest\_2026-06-20\_to\_07-19.pdf](inputs/feed_digest_2026-06-20_to_07-19.pdf) · PDF, 23 KB
- [inventory\_2026-07-17.xlsx](inputs/inventory_2026-07-17.xlsx) · Excel workbook, 14 KB
- [kev\_added\_2026-06-20\_to\_07-19.csv](inputs/kev_added_2026-06-20_to_07-19.csv) · CSV table, 3 KB
- [patch\_policy\_v1.4.docx](inputs/patch_policy_v1.4.docx) · Word document, 39 KB
- [patch\_review\_2026-06.xlsx](inputs/patch_review_2026-06.xlsx) · Excel workbook, 11 KB
- [room\_bookings\_2026-07-20\_to\_08-02.csv](inputs/room_bookings_2026-07-20_to_08-02.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [patch\_review\_2026-07.xlsx](output/patch_review_2026-07.xlsx) · Excel workbook, 21 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Homer,
>
> July's review is attached, in the same three tabs as June. One job can't wait for Sunday: the firewall needs an emergency upgrade on **Tuesday 21 July, 20:00 to 20:45**.
>
> **Firewall**
> - Attackers are breaking into firewalls like ours through the VPN, with no login needed. Our version is affected and our VPN faces the internet.
> - Tonight has a remote session until 22:00, and Wednesday and Thursday evenings have them too. Tuesday is the only evening that meets the policy's three-day limit.
>
> **Today, from noon (nothing has been changed yet)**
> - **VPN:** it goes off except for Edit 2's two booked sessions, tonight at 18:00 and tomorrow at 10:00. Nobody else can work remotely until the upgrade is done.
> - **Break-in check:** attacks began within a day of the 14 July fix, so I check whether anyone already got in. If anything looks wrong, or the log doesn't go back that far, the VPN stays off, those sessions don't run, and I ring you.
> - **Scam emails:** fake client review links are going round post houses. I block the four sites, and Rebecca needs to warn staff today. The wording is in job C on the Window tab.
>
> **Sunday 26 July**
> - The work runs 07:00 to 13:45, with 15 minutes spare. Mix A is booked at 11:00 with the client attending, and everything it needs is planned to be done by 10:00.
> - The whole house loses the network from 07:20 to about 08:20.
> - I added a "Who to warn" list for Rebecca at the bottom of the Window tab.
> - This month's Windows update can make the lounge stream stutter. We change a setting and test it on Sunday, before the agency's stream on Monday the 27th at 13:00.
>
> **Waiting until later**
> - Edit 3, Edit 4 and Color 2 are locked for delivery, so they go in on 30 August.
> - The NAS-02 system update is one day too new for Sunday, so it also goes in on 30 August.
> - Bonnie's laptop updates when she's back on the 27th.
>
> The break-in check, the site blocking and the stream test have no usual time in the policy, so those minutes are my estimates, marked *.
>
> **What I need from you**
> 1. Can you sign off by noon tomorrow? If Tuesday night slips, the next free evening is Friday, which is past the policy limit.
> 2. Can scheduling get me the internet addresses for tonight's and tomorrow's remote sessions, tonight's by 17:00? Without them, the VPN is open to any address during those hours.
> 3. Will you approve a second year of Windows 10 updates for the DCP machine? Cover ends on 13 October, and its software isn't cleared for Windows 11 yet. I have no price for it.
>
> The workbook is `output/patch_review_2026-07.xlsx`. Your approval is marked pending on the Review tab, so please fill that in before Amanda files it.
>
> Amber

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 6 minutes | 1 | 0 |
| Without it | 12 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every security item is handled correctly, and Sunday's schedule fits the rules and room bookings. The warning list skips Monday's notices, but they are spelled out at the top of the same page Rebecca will read.
- **Nothing** (the middle answer). Every item is covered, and the urgent firewall fix and Sunday's timetable follow the policy and bookings. Monday's warnings are missing from the bottom list but are spelled out at the top of the same tab.
- **10 minutes**. The review, priorities and Sunday timetable match the policy, bookings and equipment list. But Rebecca warns people from this tab, and its warning list leaves out Monday's urgent items, which appear only in the job rows above.
  - Add Monday 20 July to the "Who to warn" list: remote access off from noon, the evening Edit 2 session, getting clients' connection addresses, and the scam-link note to staff. (10 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Add Monday 20 July rows to the warning list for the noon remote-access cut-off, Edit 2's evening session, collecting clients' connection addresses and the scam-link note, matching the job rows.
- **12 minutes** (counts). Add Monday entries to the top of the warning list, using the job rows: remote access off from noon, Edit 2's evening session, getting clients' connection addresses, and the scam-link note.
- **12 minutes**. Add Monday 20 July rows to the "Who to warn" list covering the noon remote-access shutdown, the evening Edit 2 session, collecting clients' connection addresses, and the scam-link note to staff.

**Confirmed mistakes**

Mistakes that matter:

1. The "Who to warn" list omits everything on Monday 20 July: remote access going off at noon, the Monday evening Edit 2 session, collecting clients' connection addresses, and the scam-link note to staff. These appear only in the job rows higher up. *(missing)*

The verdict: The review is accurate and complete: it picks the right urgent firewall fix, the right versions and a Sunday schedule that fits around bookings. Its one real gap is the list of people to warn, which skips Monday's remote-access cut-off and staff scam notice.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It picks the only workable evening for the urgent firewall fix, limits remote access until then, and checks whether attackers already got in. | It puts the firewall fix on the only free evening, limits remote access until then, and checks whether attackers already got in. | It gets the urgent firewall fix right: correct evening, remote access limited until then, a break-in check first, and a workable way back. |
| What holds it back | The "Who to warn" list skips Monday's remote-access shutdown and scam-link notice, so Rebecca must dig them out of the technical job rows. | The "Who to warn" list leaves out everything happening Monday, so Rebecca must dig those warnings out of dense technical rows. | The "Who to warn" list skips Monday's remote-access shutdown, the Edit 2 evening session and the scam-link note, so Rebecca must dig them out of the job rows. |
| Why this grade | Every security notice is checked correctly against the company's equipment and rules, and Sunday's plan fits around the bookings. The warning list misses Monday's items, but they appear higher on the same tab. Most professionals would miss more. | Every alert is checked correctly against the company's equipment and rules, and Sunday's schedule protects the booked rooms. The warning list misses Monday's items, but they appear higher on the same tab. Most professionals would slip more. | Every feed item is checked against the equipment list and policy, and Sunday's plan fits around the bookings. Most professionals would slip on more of these details. Monday's missing warnings are a real but easily fixed gap. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The review and Sunday plan are sound and follow the company's policy. But the list Rebecca will warn people from gives Tuesday evening for the remote-access cut, which starts Monday noon, so remote staff would be cut off unwarned.
  - In the "Who to warn" list, add a Monday warning that remote access goes off from noon, except for Monday evening's and Tuesday's booked sessions. (5 minutes)
- **6 minutes** (counts). The review, priorities and Sunday schedule are sound and match the company's rules. But Rebecca warns staff from one list, and it gives the wrong day for remote access stopping, so people could be cut off without notice.
  - Correct the "Who to warn" list so remote staff are told on Monday that remote access stops at noon, except for Monday evening's and Tuesday's booked sessions. (6 minutes)
- **8 minutes**. The review, priorities and Sunday timetable hold up against the files. But Rebecca warns people from a list that puts the remote-access cut on Tuesday evening, when it starts Monday noon, so remote staff would be caught out.
  - Add a Monday noon remote-access warning to the "Who to warn" list, covering the cut-off and both booked remote sessions, and correct the Tuesday entry to match. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The "Who to warn" list times the remote-access (VPN) warning for Tuesday 20:00, but the plan cuts access from noon Monday. It also omits Monday evening's booked remote session. Remote staff need a Monday warning covering both sessions. *(missing)*

The verdict: The review sorts every security item correctly, and its firewall and Sunday plans fit the policy and room bookings. The one real fault is in the warning list: remote staff are not told their access goes off from noon Monday.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It catches the exploited firewall flaw, picks the only evening that fits policy, restricts remote access meanwhile, and checks for earlier break-ins. | It spots the one true emergency, picks the only workable evening, limits remote access until then, and checks whether attackers already got in. | It picks the only workable evening for the emergency firewall fix, limits remote access until then, and checks whether attackers already got in. |
| What holds it back | The warning list tells remote staff about Tuesday night only, though access is cut from Monday noon, and it omits Monday's booked session. | The "Who to warn" list gives remote staff a Tuesday evening warning, though access is cut from noon Monday, and omits Monday's booked session. | The "Who to warn" list tells remote staff about Tuesday evening, though their access stops at noon Monday, and omits Monday's booked session. |
| Why this grade | Versions, priorities, locks and timings I checked match the source files, and Sunday's schedule protects the booked client session. The mistimed remote-access warning matters, but the correct times appear higher on the same tab and in the message. | Every alert is matched correctly to the equipment, and Sunday's plan fits the rules and bookings. The mistimed remote-access warning matters, but the correct times appear in the same tab and the message. Most professionals would miss more. | Every security item is sorted correctly against the equipment list and policy, and Sunday's schedule works around the booked client. One staff warning is mistimed, but the correct times appear higher on the same tab and in the message. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Matched all 29 digest items and 11 KEV additions to Review lines 1 to 32: none missing, duplicates correctly merged, and June's four open items are on lines 33 to 36
- Checked CVEs, CVSS scores, KEV dates, fixed versions and KB/build numbers against the digest and KEV file: all agree
- Checked affected assets and installed versions against the inventory (14 hosts on old 7-Zip, After Effects hosts, Anyware hosts, 12 fixed Chrome hosts, 10 Windows room machines): all correct
- Applied the policy's priority rules to every Patch line: the single P1, the P2s and the P3s are all right
- Applied the 10-day rule and version locks: QuTS hero is 9 days old on 26 Jul and waits; EDIT-03, EDIT-04 and COLOR-02 go to 30 Aug; correct
- Checked the P1 slot against bookings: Mon, Wed and Thu evenings have remote sessions, so Tue 21 Jul 20:00 is the only evening inside three days
- Added up the Sunday plan against the policy's usual times: 17 jobs run end to end from 07:00 to 13:45 with no gaps or overlaps; the jobs Mix A depends on end at 10:00, before the 10:30 limit
- Checked window dates: 26 Jul, 30 Aug and 27 Sep 2026 are all last Sundays of the month
- Checked Carry forward against the Review tab: every deferred item is listed with a matching date
- Rendered all pages: no cut-off or overlapping text in the Window tab
- Compared the Who to warn list with jobs A to D: the VPN shutdown from Monday noon has no entry

Inspector 2:

- Line count: 29 feed items and 11 KEV rows reduce to 32 lines, plus 4 left open from June. Correct; no item is missing.
- CVE numbers, CVSS scores, KEV dates, fixed builds and KB numbers checked against the digest and the KEV file. All match.
- Affected assets and installed versions rebuilt from the inventory (7-Zip, After Effects, Premiere, HP Anyware, macOS, Windows, Chrome). All match.
- P1, P2 and P3, the 10-day rule, version locks and the quarterly window checked against policy v1.4. All applied correctly, including NAS-02 at 9 days.
- Firewall slot checked against the bookings. Tuesday 21 July is the first evening with no remote session and the only one within 3 days.
- Sunday timings re-added from the policy's usual times: 405 minutes, finishing at 13:45. The systems Mix A depends on are done by 10:00, before the 10:30 limit.
- Carry forward tab checked against the locks, the leave date and the held releases. Complete.
- Page images checked. No text is cut off or overlapping.
- Who to warn list compared with jobs A to D. The VPN shutdown on Monday is not given a warning of its own.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Only P1: firewalls FW-01/FW-02, FortiOS 7.4.11 to 7.4.13 (CVE-2026-38612, CVSS 9.6, in KEV since 16 Jul, SSL-VPN in use and internet-facing). Goes in Tue 21 Jul after 20:00, 45 min, because Mon, Wed and Thu evenings have remote sessions and the limit is 3 days. Not 7.6.3 or later, which drops SSL-VPN tunnel mode. Booked sessions (Mon 18:00-22:00, Tue 10:00-18:00) prevent switching SSL-VPN off fully before then, so limit source addresses. Check for rogue admins, VPN group changes and config downloads since 14 Jul. The same upgrade closes P3 flaw CVE-2026-38607.
   - The work **agrees**
2. Network and server patches for Sun 26 Jul: SW-CORE and SW-ACC-01 to 03 to IOS XE 17.12.7, SW-ACC-04 to 17.9.9 (the SNMP flaw hits all of them, the web UI flaw only SW-ACC-04, where HTTPS is on); UniFi Network Application 10.1.93 (CVSS 9.1 but internal, so P2); ESX-01/02 to ESXi80U3k (exploited but internal, so P2); NAS-01 to DSM 7.2.2 Update 8; HBS 3 26.2.0.1218 on NAS-02 from June; July cumulative KB5094128 on DC01, DC02, XFER01, BKP01, PRTG01 and KB5094121 on LIC01.
   - The work **agrees**
3. Workstation push on 26 Jul: KB5094135 on 16 Windows 11 machines, KB5094118 on DCP-01, macOS 15.7.8 on 7 Sequoia Macs, 26.6 on MBP-04; 7-Zip 26.02 on 12 machines; HP Anyware Windows agent 25.10.4 on 6; After Effects 25.6.6 on EDIT-01, EDIT-05, VFX-01, VFX-02 and 26.3 on VFX-03; Premiere 25.6.5 on EDIT-05 and EDIT-06 from June. Counts leave out the three locked machines and LAP-07. The July cumulative replaces the missed June one. QC-01 gets the NDI receive-mode workaround before Monday's stream.
   - The work **agrees**
4. P3 items that ride along because the box is already being worked on: iDRAC9 7.20.80.50 on ESX-01, ESX-02 and BKP01, and PRTG 26.2.122.1410 on PRTG01. The NETGEAR M4300 fix (12.0.19.28, CVSS 4.8) has no such job and waits for the quarterly window, Sun 27 Sep.
   - The work **agrees**
5. Held to the 30 Aug window: QuTS hero h5.2.9 on NAS-02 (released 17 Jul, so 9 days old on 26 Jul and short of the 10-day rule), and all OS and application updates on EDIT-03 and EDIT-04 (locked to 7 Aug) and COLOR-02 (locked to 14 Aug). LAP-07 is off until Mon 27 Jul and takes Chrome, Windows and 7-Zip updates when it comes online.
   - The work **agrees**
6. Nothing to install. N/A: CrushFTP, SonicWall SMA, Veeam (BKP01 is not domain-joined), UniFi U7 firmware (APs are U6), APC NMC2 (cards are NMC3), and KEV entries for Roundcube, D-Link, Zimbra and Citrix. Already fixed: Aspera 4.4.7, OpenSSH, and Chrome on all but LAP-07. Watch: NEXIS 2026.6, and Windows 10 ESU year one on DCP-01 ending 13 Oct 2026.
   - The work **agrees**
7. The four fake review-link domains in PBSX-26-11 are blocked at the DNS filter on 20 Jul, with a staff heads-up to Rebecca the same day.
   - The work **agrees**
8. The window jobs add up to 395 minutes from the policy times, so 07:00 to 13:35 against a 14:00 limit. Core and access switches, NAS-01, both domain controllers and MIX-A must be finished by 10:30, ahead of the 11:00 Mix A session (one workable order has them done by 10:00), and COLOR-01 by 14:30. DC02 goes before DC01, and ESXi hosts go one at a time.
   - The work **differs, and the work is right**: Adds a 10-minute stream test, marked as an estimate, so it ends 13:45. Still inside 14:00, with Mix A ready by 10:00.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
