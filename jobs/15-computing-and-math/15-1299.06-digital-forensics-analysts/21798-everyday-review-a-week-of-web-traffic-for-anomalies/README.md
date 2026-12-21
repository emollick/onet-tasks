# Review a week of web traffic for anomalies

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Digital Forensics Analysts](../README.md) › everyday assignment for O\*NET task 21798

> **O\*NET task:** Perform web service network traffic analysis or waveform analysis to detect anomalies, such as unusual events or trends.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare a week of requests to a port terminal's truck appointment service with its four-week baseline, then log and classify every anomaly in the weekly review workbook. |
|:---|:---|
| Employer (invented) | Point Fermin Marine Terminals, San Pedro, Los Angeles, CA |
| To hand over | Excel workbook (weekly traffic review with summary, hourly, flags, anomalies and open items tabs) |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Monday 23 March
>
> Mary,
>
> I'm off from this afternoon until the 6th (sister's wedding on Maui, finally!), so TruckGate is yours. Sorry, I really meant to get this week's done before I went.
>
> What I need from you is the weekly web traffic review for W12, Mon 16 to Sun 22 March. One Excel workbook, Web_Traffic_Review_2026-W12.xlsx, with the same five tabs as the W11 one I did last Monday. It goes to Barbara, who takes it into her Tuesday ops meeting, so it should be something she can open and talk from.
>
> Everything's in the folder:
>
> - the request log for the week (gzipped CSV, biggish) and the hourly roll-up for W08 to W11
> - my W11 review, for the layout and the level of detail
> - NS-014, the procedure. Triggers, dispositions and severities are all in there
> - the reference workbook: carrier accounts, known sources, change calendar
> - an IP lookup for every address in this week's log
>
> I only had a quick scroll through the log. It's a busier week than usual, the total is well up on W11, and I haven't worked out why. I'm sure it's more than one thing.
>
> Oh, and Paul Ferguson says the gate kiosks were throwing errors early Friday, right around gate opening. He'd like to know when it really started and stopped and which parts of TruckGate were hit, so please make sure that entry is exact.
>
> Two items are still open from W11, Redondo's polling and the slots response time. Both need a line for this week.
>
> For follow-ups, put a name against each: Graciela for platform and database, Hannah for anything that means talking to a carrier, Barbara for anything suspicious, Paul for the gate side.
>
> Thank you!! There are macadamia nuts in it for you.
>
> Keoni

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NS-014\_Weekly\_Web\_Traffic\_Review.docx](inputs/NS-014_Weekly_Web_Traffic_Review.docx) · Word document, 39 KB
- [TruckGate\_Reference.xlsx](inputs/TruckGate_Reference.xlsx) · Excel workbook, 16 KB
- [Web\_Traffic\_Review\_2026-W11.xlsx](inputs/Web_Traffic_Review_2026-W11.xlsx) · Excel workbook, 38 KB
- [ip\_lookup\_2026-W12.csv](inputs/ip_lookup_2026-W12.csv) · CSV table, 20 KB
- [truckgate\_hourly\_2026-W08\_to\_W11.csv](inputs/truckgate_hourly_2026-W08_to_W11.csv) · CSV table, 342 KB
- [truckgate\_http\_2026-W12.csv.gz](inputs/truckgate_http_2026-W12.csv.gz) · GZ file, 1.3 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Web\_Traffic\_Review\_2026-W12.xlsx](output/Web_Traffic_Review_2026-W12.xlsx) · Excel workbook, 46 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Keoni,
>
> The W12 review is ready for Barbara, with the same five tabs as W11. **She should see it today, not tomorrow.** Two items are High and one is likely to happen again at 15:00. I haven't contacted anyone.
>
> **For Barbara today**
> - **Westmont (High):** someone used their API key from an outside server from Tue 21:48 to Wed 04:12. They looked up 4,619 container numbers and got 450 records. The key needs cancelling.
> - **Password guessing, Thu 13:07 to 13:52 (High):** it got into Sepulveda, Miraflores and Yellowtail. Sepulveda's appointment and gate history since 1 January was taken. All three passwords need resetting.
> - **Jacaranda (Medium):** a script fires at exactly 15:00 and took 49% of that hour's bookings Wed to Fri. Many were cancelled the same evening. I logged it as Suspicious because it looks deliberate, but that is a judgment.
> - **Raw log:** the Westmont records age out on Fri 27 March, so a copy needs saving before then.
>
> **For Paul**
> - **Times:** errors ran from 06:41:26 to 07:04:27 on Friday, 23 minutes. TruckGate was already slow from about 06:29.
> - **Parts hit:** logins, slots, appointments, containers and reports. The vessel schedule kept working.
> - **Limits:** kiosks aren't marked in the log, so these times are for TruckGate as a whole. The log doesn't show the cause. Graciela should look before Wednesday's database patch.
>
> **Why the week was busy**
> - There were 81,011 requests, up 36% on W11.
> - Over half of the extra is Orozco's software, which has polled every 30 seconds instead of every 30 minutes since an upgrade on Wednesday. It was still going on Sunday night, so Hannah needs to call them.
> - The rest is mostly the Westmont lookups, the planned vulnerability scan, the password guessing and the Jacaranda script.
>
> **Your two open items**
> - **Redondo:** held at 15 minutes all week, so I closed it.
> - **Slots response time:** up a fourth week, from 307 to 325 ms, so it goes to Graciela. The slots replies also get bigger each week, which may be the cause.
>
> I added one small table to the Summary showing where the extra requests came from. The reviewer line reads "Mary, covering for Keoni Kelley"; please add the surname if you want it there.
>
> Enjoy the wedding!
>
> The workbook is `output/Web_Traffic_Review_2026-W12.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The outage times, break-ins, causes of the busy week and alert list match the raw log when rechecked. The one confirmed slip, a mislabelled set of reply sizes, changes no conclusion or action.
- **Nothing** (counts). The outage times, stolen key, password guessing and polling findings match the log, and each follow-up has a named owner. The slightly wrong reply sizes in one supporting note change no conclusion or action.
- **Nothing**. The break-ins, Friday outage times and busy-week causes match the raw log, and each has an owner and next step. The one confirmed slip slightly misstates some average sizes and changes no conclusion or action.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The slots trend entry says its average reply sizes cover weekday daytime hours, but they cover all hours. The daytime figures are 14.4, 15.6, 17.0, 18.6 and 20.3 KB, not 14.3 rising to 19.8. Replies still grow every week. *(fact or figure)*

The verdict: A reliable review: it explains the busy week, catches both account break-ins, and times Friday's outage exactly, with clear owners and next steps. The only error found is a mislabelled set of average reply sizes, which changes no conclusion.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds and separates every cause of the busy week, with exact times, evidence, and urgent actions tied to named people and deadlines. | It finds every real cause of the busy week, times each from the log itself, and turns them into urgent, named actions. | It finds every real cause behind the busy week, times each from the raw records, and gives named owners dated, practical actions. |
| What holds it back | Some entries on the Anomalies tab are dense, and one supporting set of slots reply sizes is labeled with the wrong hours. | The Anomalies tab packs long, dense text into narrow cells, so it is slow to read in a meeting. | The Anomalies tab packs dense paragraphs into narrow cells, so it is slow to read, and one reply-size note misstates its hours. |
| Why this grade | It catches the stolen key, the password break-ins and the booking script, times Friday's outage to the second, and explains the traffic rise. Barbara can talk straight from the summary. The only confirmed slip is harmless. | The outage times, stolen-key use, password break-ins and booking script all match the log. It explains the extra traffic, closes or carries forward old items, and flags evidence about to expire. Only a trivial labelling slip was found. | It catches two account break-ins, the booking script and the exact Friday outage times, and shows what drove the extra traffic. Barbara can talk straight from the summary. Only one harmless slip was found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the main counts, times and alert triggers from the raw log and they match. Every cause, the exact Friday outage times, both older items and named owners are there, in last week's layout.
- **Nothing** (counts). I recomputed the main counts, times and alerts from the raw log and they match, including the exact Friday outage times. Every incident has a cause or assessment, an owner and a next step, in last week's layout.
- **Nothing**. The workbook follows last week's layout. The main figures I rechecked against the raw log match, including Friday's exact failure times. Both open items are covered, every follow-up has an owner, and Barbara can talk from the summary.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The review correctly finds the stolen key, the password guessing, the exact Friday outage times, the booking script and why traffic rose. Its figures match the log when recalculated, each follow-up has a named owner, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It separates every cause of the busy week, with exact times and counts that match the raw log when recomputed. | It separates and proves every cause of the busy week, with exact outage times and urgent, named actions for the two break-ins. | It separates every cause of the busy week, backs each with exact log evidence, and tells Barbara what must be done today. |
| What holds it back | Some Anomalies cells are packed with dense text, which makes that tab slow to talk from in a meeting. | The Anomalies tab packs long, dense text into narrow cells, which is hard to talk from in a meeting. | The Anomalies tab packs long, dense text into narrow cells, which makes it harder to talk from in a meeting. |
| Why this grade | It finds both break-ins, times Friday's outage to the second and explains the extra traffic. It follows the procedure, names owners and flags urgent deadlines. The figures I rechecked against the log were right; most professionals would miss something. | The stolen key, outage and booking-script figures I checked match the raw log. It follows the house procedure, explains the traffic rise, answers Paul exactly, and flags expiring evidence and same-day actions many analysts would miss. | The figures I rechecked against the raw log matched, including the exact Friday outage times. It catches the stolen key, three breached accounts and the booking script, clears the harmless events, and names owners and deadlines. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 168 hours x 7 endpoints (requests and 4-week median baselines, 16 Feb excluded) from the raw log and roll-up: no mismatches with the Hourly tab
- Recomputed daily totals, 4xx, 5xx, GB out, distinct IPs, weekly requests and weekly p95 for W08 to W12: all match the Summary
- Ran every NS-014 trigger (V1, V2, E1, E2, B1, L1, C1, C2, C3, T1) independently: every trip is on the Flags tab with correct figures, and none is missing
- W12-01 Westmont: 4,619 lookups, 450 found, 7 logins, times, number ranges and source address all confirmed
- W12-02 password guessing: 1,313 refused, 3 accepted, 29 addresses by network, and the data read from SPLI, MRFD and YLLL all confirmed
- W12-03 outage: first 5xx 06:41:26, last 07:04:27, 446 of 478 failed, split by endpoint and status, 34 bookings, 169 addresses and slowdown from 06:29 all confirmed
- W12-04 Jacaranda: 696 posts, 211 booked, 485 refused, 49% share, 129 cancellations and other carriers' refusals all confirmed
- W12-05 Orozco: 13,307 polls at 30 s since Wed 09:12:14, the version change and the eight other HaulBoard carriers all confirmed
- W12-06, W12-07 and W12-08 checked against the change calendar, known sources and account notes: counts, times and references all match
- Carry-overs: Redondo held at 15 minutes all week; slots p95 307 to 325 ms, reply sizes growing, and 324.4 ms without the outage hour all confirmed
- Extra-requests table, the 36% rise on W11, severities, dispositions, owners and the 10-day raw log expiry dates checked: consistent with the procedure and the brief
- Rendered the workbook: five tabs in the W11 layout, both charts point to the right ranges, and no text is cut off

Inspector 2:

- Recounted all 81,011 log records in Pacific time. All 168 hours x 7 endpoints, and their baselines (16 Feb left out), match the Hourly tab with no differences.
- Recalculated the daily totals, 4xx, 5xx, GB out, distinct IPs, weekly requests and weekly p95. All match the Summary; slots p95 is 325.0 ms.
- Ran every NS-014 trigger (V1, V2, E1, E2, B1, L1, C1, C2, C3, T1) independently. The trips match the Flags tab, with none missing and none extra.
- W12-01 Westmont: 4,619 lookups (450 found, 4,169 not), 7 logins, and the IP, network, times and container ranges all confirmed.
- W12-02 password guessing: 1,313 refused and 3 accepted logins from 29 hosting addresses. The SPLI, YLLL and MRFD activity and times are confirmed.
- W12-03 Friday outage: first 5xx 06:41:26 and last 07:04:27. 446 of 478 requests failed, and the endpoint split, the 504 to 502/503 change and 169 clients are confirmed. Vessels had no errors.
- W12-04 Jacaranda: 696 POSTs (211 booked, 485 refused), 49% of 434 bookings, 129 cancellations, and the refusals to other carriers confirmed.
- W12-05 Orozco: 13,307 requests at 30 s gaps from 09:12:14 Wed, at the change from version 3.8.2 to 4.0.0. The eight other HaulBoard carriers are all still on 3.8.2.
- W12-06, W12-07 and W12-08: Arroyo pull, vulnerability scan and Union Bluff developer checked against the change calendar, known sources and account notes. Counts, times and Expected disposition are right.
- W11-02 and W11-03: Redondo held at 900 s gaps all week. The slots rise, the reply-size growth and the 324.4 ms figure without the outage hour are confirmed.
- The extra-requests table adds up to 22,278.5 above baseline, and the formulas and shares are right.
- Looked for accounts with unusual request or booking volumes that were not reported. Only ORZT, WSTH and JCRT stand out, and all three are covered.
- Severities, dispositions, owners and the 10-day raw log expiry dates agree with NS-014 and the brief.
- Viewed the rendered Summary, Flags, Anomalies and Open items pages, one Hourly page, and both charts. All five tabs are present, the text is readable and not cut off, and the charts match the data.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Week totals: 81,011 requests against a baseline of about 58,733 (+38%) and 59,681 in W11; 9,220 4xx, 446 5xx, 1.94 GB out. Most of the excess is ORZT polling (about 13,300), container enumeration (about 4,600), the monthly scan (about 1,700) and the login burst (about 1,300).
   - The work **agrees**
2. Container enumeration, Suspicious, High: API account WSTH used from 203.0.113.77 (hosting, NL), outside its registered 198.18.219.40/29, user agent Go-http-client/1.1, Tue 17 Mar 21:48:09 to Wed 18 Mar 04:12:39 local. 4,619 sequential container lookups about every 5 seconds (2,671 TGHU, 1,948 TEMU); 4,169 returned 404 and 450 returned container records. Trips V1, E1, C1, C3 while the account's normal traffic continued.
   - The work **agrees**
3. Distributed login attempts, Suspicious, High: Thu 19 Mar 13:07:20 to 13:52:01, 1,316 POSTs to /v2/auth/token from 29 hosting addresses (41 to 49 each) sharing one Chrome/103 user agent; 1,313 were 401 and 3 succeeded: SPLI 13:20:41, YLLL 13:32:58, MRFD 13:43:55. SPLI then pulled 14 appointment lists and 2 report exports (7.3 MB); MRFD looked up 9 containers; YLLL did nothing further.
   - The work **agrees**
4. Unplanned outage, Operational, Medium: first 5xx Fri 20 Mar 06:41:26, last 07:04:27 (23 minutes), 446 failures (95 x 504, 286 x 502, 65 x 503). Auth, slots, appointments, containers and reports each failed 91 percent or more of requests in the window; vessels and the health check stayed clean. Response times climb from about 06:28. Nothing in the change calendar covers it.
   - The work **agrees**
5. Slot grabbing by JCRT, Suspicious, Medium: at the 15:00 release on Wed 18, Thu 19 and Fri 20 Mar, 212, 246 and 238 booking POSTs in about 40 to 45 seconds from its own registered addresses with a new user agent axios/1.6.8. 211 bookings won against a normal 15 a week, 129 DELETEs the same evenings, and other carriers' 409 rate up. Trips C1 and E1.
   - The work **agrees**
6. ORZT polling, Client misconfiguration, Low: /v2/vessels/schedule every 30 seconds instead of every 30 minutes from Wed 18 Mar 09:12:14, still running at week end, 13,307 requests. Starts with the change from HaulBoard-Connector 3.8.2 to 4.0.0, which suggests minutes read as seconds. V1 trips for 110 consecutive hours, plus C1 and C2.
   - The work **agrees**
7. Expected items: ARRF report export Sat 21 Mar 10:04:20 to 13:09:45, 63 files, 1.16 GB, CHG-0318 (B1); monthly scan from 10.40.12.30 Sun 22 Mar 02:12:05 to 03:26:57, 1,739 requests, CHG-0320 (V1, E1, L1); UNND Postman testing from a Torrance home address, 23 requests, noted on the account (C3).
   - The work **agrees**
8. Open items: W11-02 RDND held at 15 minutes all week (679 polls), so close. W11-03 slots weekly p95 rose a fourth week: 234.0, 250.5, 279.0, 307.0, 325.0 ms for W08 to W12 (+39%), request count nearly flat while average slots response grew from about 14.3 KB to 20.3 KB; stays open and goes to Graciela Lawson (T1).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
