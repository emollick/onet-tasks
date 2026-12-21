# Review November WAN performance and claim credits

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › everyday assignment for O\*NET task 18994

> **O\*NET task:** Evaluate local area network (LAN) or wide area network (WAN) performance data to ensure sufficient availability or speed, to identify network problems, or for disaster recovery purposes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a month of network data for a customs broker's four sites, explain two complaints, and write the carrier a letter claiming service credits. |
|:---|:---|
| Employer (invented) | Point Fermin Customs Brokers, Inc., El Segundo (Los Angeles area), CA |
| To hand over | Word performance review, Word credit request letter and supporting Excel workbook |
| Time a person needs from scratch | **11 hours** (three estimates: 9, 11, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Opal Silva <osilva@pointferminbrokers.com>  
> **To:** Wei Garrett <wgarrett@pointferminbrokers.com>  
> **Date:** Thursday, December 3, 2026, 8:47 AM  
> **Subject:** November WAN review + Arroyo credits
>
> Hey Wei,
>
> Can you do the November WAN review for our four sites? I'd like it for Monday's ops meeting. Cynthia and the office leads will be reading it, so keep it friendly to people who don't do networks.
>
> Three things please:
>
> 1. The review itself, in Word, two or three pages. How did each site's circuit do on uptime, latency, loss, jitter and speed, and did Arroyo hit what they promised us? What went down, and did the LTE backup actually pick up when it should have? Then what needs fixing and who does it.
>
> 2. A letter to Martha Hart at Arroyo asking for whatever service credits we're owed for November, also in Word. I'll sign it, so make it ready to go out. The SLA says what they want to see in it.
>
> 3. The Excel workbook with your numbers behind both, because Arroyo will ask.
>
> A couple of things I've been hearing. Marisol says everything at the Carson warehouse has been dragging since a week or so before Thanksgiving. Uploading the container photos takes forever. And Natalie says the phones in San Pedro have been choppy for most of the month. Have a look and tell me what you think is going on with each.
>
> Everything's in the folder:
>
> - ping_ELS, ping_SPD, ping_CAR and ping_ONT: five-minute pings from each edge router
> - speedtests_2026-11.csv: the three-a-day speed tests
> - edge_syslog_2026-11.log: logs from all four edge routers
> - arroyo_tickets_2026-11.xlsx: tickets and maintenance notices from the portal
> - arroyo_service_schedule_SLA.pdf: circuits, prices and the SLA
>
> Don't worry about making it fancy. Thanks!
>
> Opal
>
> Opal Silva  
> IT and Facilities Manager  
> Point Fermin Customs Brokers, Inc.  
> 2140 E. Maple Avenue, Suite 200, El Segundo, CA 90245

Files that came with it ([all of them as text](inputs-as-text.md)):

- [arroyo\_service\_schedule\_SLA.pdf](inputs/arroyo_service_schedule_SLA.pdf) · PDF, 6 KB
- [arroyo\_tickets\_2026-11.xlsx](inputs/arroyo_tickets_2026-11.xlsx) · Excel workbook, 7 KB
- [edge\_syslog\_2026-11.log](inputs/edge_syslog_2026-11.log) · log, 46 KB
- [ping\_CAR\_2026-11.csv](inputs/ping_CAR_2026-11.csv) · CSV table, 439 KB
- [ping\_ELS\_2026-11.csv](inputs/ping_ELS_2026-11.csv) · CSV table, 439 KB
- [ping\_ONT\_2026-11.csv](inputs/ping_ONT_2026-11.csv) · CSV table, 464 KB
- [ping\_SPD\_2026-11.csv](inputs/ping_SPD_2026-11.csv) · CSV table, 445 KB
- [speedtests\_2026-11.csv](inputs/speedtests_2026-11.csv) · CSV table, 24 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Arroyo\_Credit\_Request\_November\_2026.docx](output/Arroyo_Credit_Request_November_2026.docx) · Word document, 38 KB
- [November\_2026\_WAN\_Numbers.xlsx](output/November_2026_WAN_Numbers.xlsx) · Excel workbook, 2.0 MB
- [November\_2026\_WAN\_Review.docx](output/November_2026_WAN_Review.docx) · Word document, 124 KB

Arroyo\_Credit\_Request\_November\_2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Arroyo_Credit_Request_November_2026.docx, page 1" width="300"></a>

November\_2026\_WAN\_Review.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="November_2026_WAN_Review.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Opal,
>
> I've done the November review (three pages), the letter to Martha Hart (one page) and the workbook behind both. Arroyo missed its commitments at three of our four sites and owes us **\$429.40**.
>
> | Site | Uptime | Promised | Credit |
> |---|---|---|---|
> | El Segundo | 99.457% | 99.95% | \$287.50 |
> | San Pedro | 99.884%, plus too much data loss | 99.95% | \$117.00 |
> | Carson | 99.977% | 99.95% | None |
> | Ontario | 99.341% | 99.5% | \$24.90 |
>
> **San Pedro phones:** This looks like Arroyo's problem. They moved our circuit to a different router overnight on November 10. Since then it has lost about 0.7% of its data, seven times their limit, day and night. I found no ticket for it, so one should be opened now.
>
> **Carson slowness:** This is most likely on our side. When building power came back on November 17, the connection between our router and Arroyo's box came up at 100 Mbps instead of 1,000. That cut Carson's speed in half. I'd replace the cable first. If that doesn't fix it, the fault could be a port on either box, and Arroyo's port is theirs to repair.
>
> **LTE backup:** It worked every time it could, except in Ontario. The SIM there wasn't active all month, so Ontario had no internet for about 4½ hours on November 12 and 25 minutes on November 19. Until it's activated, Ontario has no backup.
>
> Before you send or present these:
> - **Letter:** It's dated Monday, December 7, so change the date if it goes out another day. Arroyo must have it by **December 30**.
> - **What I didn't claim:** I left out Arroyo's properly announced maintenance and Carson's power shutdown, because the contract excludes both. Slow speeds don't earn credits, so the letter only asks Arroyo to repair San Pedro's.
> - **If Arroyo disputes the times:** Using their own ticket times gives the same credits. That check is in the workbook, which is fine to send them.
> - **Fix list:** The names and dates in the review are my proposals, so adjust them as you like.
>
> Files are in output/:
> - November_2026_WAN_Review.docx
> - Arroyo_Credit_Request_November_2026.docx
> - November_2026_WAN_Numbers.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The uptime, data loss and \$429.40 credit match the raw records and the contract. The letter contains everything the contract asks for, and both staff complaints are explained sensibly. It only needs Opal's signature.
- **Nothing** (counts). The uptime, data loss and \$429.40 credit figures match the raw records and contract. Both complaints are sensibly explained, the review reads plainly, and the letter contains everything the contract asks for and only needs signing.
- **Nothing**. I recalculated the uptime and data-loss figures from the raw records, and they and the \$429.40 credit match the contract. The letter includes everything the contract requires, and the explanations for San Pedro and Carson fit the logs.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The review, letter and workbook agree with the source records and each other. The \$429.40 claim is correct, the letter is ready to sign, and the San Pedro and Carson problems are explained plainly with sensible fixes. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It applies the contract's counting rules exactly, reaches the right \$429.40 claim, and backs it with a letter ready to sign and a traceable workbook. | It applies the contract's outage rules exactly, reaches the right \$429.40 credit, and traces both staff complaints to well-evidenced causes. | It applies the contract's counting rules correctly, reaching a defensible \$429.40 claim in a letter that is ready to sign. |
| What holds it back | The review is dense with tables for non-technical readers, and the full workbook would run to over a thousand pages if printed. | The review is dense with tables and figures for non-network readers, and the last page is half empty. | The review is dense with tables and figures for office leads, and the fix list sits alone on the last page. |
| Why this grade | Outage minutes, credits and causes match the source records, including easily missed traps like the clock change and the maintenance overrun. Both staff complaints get a clear, evidence-based answer, and all three documents can be used as they are. | The credit claim is correct and includes everything the contract requires. The review explains both complaints in plain words with owners and dates, and the workbook's live formulas back every figure. Most professionals would miss some of this. | The credits are right, including the late maintenance and clock-change traps. Both staff complaints are traced to likely causes with honest caveats, the letter meets every contract requirement, and the workbook shows live calculations. Few professionals would be this careful. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The uptime, data loss and \$429.40 credit match the raw records and contract, and the letter contains everything required. The two loosely worded notes change no figure or decision, and the outage table already shows the maintenance reasons.
- **Nothing** (counts). Uptime, data loss and credits match the raw records and contract, and the letter contains everything Arroyo requires. Two loosely worded explanations in the review change no figure, claim or action, and the table itself shows the maintenance reasons.
- **Nothing**. The \$429.40 claim follows the contract, the letter contains everything Arroyo requires, and both site complaints are explained with evidence. The two loose sentences about counted minutes and backup timing change no figure, decision or action.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The note under the review's outage table says counted minutes are slightly shorter only because full five-minute checks count. For November 10 (226 minutes down, 50 counted) and November 18 (none counted), the real reason is that the contract excludes announced maintenance. *(reasoning or advice)*
2. The review says traffic moved to the LTE backup about three seconds after the router saw the circuit fail. On November 10 and 18 the router logged the line down 33 to 35 seconds before the switch; three seconds is only the final step. *(fact or figure)*

The verdict: The uptime figures, the \$429.40 credit claim and the San Pedro, Carson and Ontario diagnoses all match the records, and the letter is ready to sign. The only flaws are two loosely worded explanations in the review, which change no result.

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
| What it does best | Gets every credit right under the contract's fine print and delivers a letter that meets each claim requirement and is ready to sign. | It applies the contract's credit rules exactly, reaching a correct \$429.40 claim in a letter that is ready to sign and backed by live formulas. | The \$429.40 credit claim follows the contract's own counting rules, and both the letter and a live-formula workbook back it up. |
| What holds it back | The note under the outage table misexplains why planned maintenance minutes were not counted, which could briefly puzzle a careful reader. | Two explanatory notes in the review, on counted minutes and backup switchover time, oversimplify what the contract and router logs show. | A note under the outage table gives the wrong reason why November 10 and 18 count for so few minutes, which could puzzle readers. |
| Why this grade | The \$429.40 claim is correct, both staff complaints are traced to well-evidenced causes, and the review reads easily for non-technical people. The workbook backs every figure. The only slips are two harmless explanatory notes. | The credits are right, including the late maintenance and the clock-change hour. Both staff complaints are traced to likely causes with sensible fixes. The letter meets the contract's requirements, and the review reads easily. Its only slips are harmless. | The credits are right, the letter is ready to sign, and both site complaints are traced to likely causes with sensible fixes. The only slips are two small explanatory notes that change no figure or decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed availability from the four raw ping files using 43,260 minutes: ELS 99.457, SPD 99.884, CAR 99.977, ONT 99.341. All match.
- Recomputed latency, loss and jitter with outages and excluded time left out. All four sites match the workbook and review.
- Checked SLA bands, performance credit and cap: \$287.50 + \$117.00 + \$24.90 = \$429.40. Correct.
- Checked maintenance notices: 5 or more business days each, and only the window is excluded on Nov 10. Correct.
- Compared outage starts, ends, minutes and INC/MN references in the letter with the pings and tickets. All match.
- Checked the letter against SLA 5.1 and 5.2 (account, circuit IDs, month, availability, outages, loss average and dates). Complete, and the Dec 30 deadline is right.
- Checked LTE failover for every event against the syslog: 3-second switchovers, Ontario failures on Nov 12 and 19, SIM not provisioned on all 30 nights. Correct.
- Checked San Pedro before and after Nov 10: loss 0.02% to 0.70%, jitter 0.53 to 2.35 ms, speed 95/95 to 81/79, no day/night pattern, no port errors. Supported.
- Checked Carson: link at 100 Mbps from Nov 17 10:38, speed 191/191 to 94/93, weekday drops of about 2,650 to 3,820. Supported.
- Compared all 8,652 ping rows per site and all 360 speed tests in the workbook with the inputs. No differences, no formula errors, status formulas correct.
- Looked at the review and letter page images and the charts. Readable, nothing overlapping, three pages and one page as stated.

Inspector 2:

- Recomputed outage minutes and availability from all four ping files (43,260-minute month, SLA section 4 exclusions applied): ELS 235 min / 99.457%, SPD 50 / 99.884%, CAR 10 / 99.977%, ONT 285 / 99.341%. All match.
- Recomputed monthly latency, loss and jitter with outage and excluded time left out. All match; only San Pedro loss (0.491%) misses a performance target.
- Recomputed credits from the SLA bands: \$287.50 + \$117.00 + \$24.90 = \$429.40. Matches the letter, review, workbook and message.
- Checked maintenance notice periods (5, 6 and 7 business days) and the San Pedro overrun after 04:00. Exclusions are correct.
- Checked the letter against SLA 5.2: account, circuit IDs, month, availability, outage start, end, minutes and references, loss average and dates affected are all present and correct. The December 30 deadline is right.
- Compared every workbook ping row and speed-test row with the source CSVs: no differences. Status formulas, lookups, cross-check and reconciliation check all work, with no error cells.
- Checked San Pedro before and after Nov 10: loss 0.02% to 0.70%, jitter 0.5 to 2.3 ms, speed 95/95 to 81/79, loss flat by hour of day, no router port errors. The diagnosis is supported.
- Checked Carson: log shows wan1 back at 100 Mbps at 10:38 on Nov 17, speed 191/191 to 94/93, drops up from 14 or fewer to about 3,000 on working days. The diagnosis and its hedging are supported.
- Traced every LTE failover in the syslog: about 3 seconds where it worked, failed in Ontario on Nov 12 and 19, SIM not provisioned on all 30 nights. Matches.
- Checked weekdays, ticket numbers, names, addresses and prices against the inputs. All correct.
- Viewed all review and letter page images and key workbook pages: readable, charts match the data, review is three pages and letter is one.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SLA availability for November (8,652 five-minute intervals = 43,260 minutes, because daylight saving time ended Nov 1): El Segundo 99.457% (235 Outage min), San Pedro 99.884% (50 min), Carson 99.977% (10 min), Ontario 99.341% (285 min). El Segundo, San Pedro and Ontario miss their targets (99.95 / 99.95 / 99.5); Carson meets its target.
   - The work **agrees**
2. Countable outages from 100% loss intervals: El Segundo Nov 5 09:15-09:50 (35 min, INC-772518) and Nov 24 11:00-14:20 (200 min, INC-774238); San Pedro Nov 10 04:00-04:50 (50 min past the maintenance window, INC-772903 / MN-58140); Ontario Nov 12 13:35-18:00 (265 min, INC-773120) and Nov 19 08:05-08:25 (20 min, INC-773702); Carson Nov 28 03:40-03:50 (10 min, no ticket, no credit effect).
   - The work **agrees**
3. Excluded time: San Pedro Nov 10 01:10-04:00 (170 min) and El Segundo Nov 18 01:20-01:45 (25 min), both inside properly noticed maintenance windows; Carson Nov 17 about 07:05-10:40 (215 min, probe blank), customer power off for electrical panel work (INC-773566). The blank readings on Nov 15 02:30-02:40 are a probe update, not an outage.
   - The work **agrees**
4. Performance averages excluding Outage and excluded time (latency / loss / jitter): El Segundo 2.5 ms / 0.03% / 0.4 ms; San Pedro 6.8 ms / 0.49% / 1.8 ms; Carson 3.8 ms / 0.02% / 0.5 ms; Ontario 14.4 ms / 0.07% / 2.0 ms (not guaranteed). San Pedro loss misses the 0.10% target; every other fiber target is met.
   - The work **agrees**
5. Credits total \$429.40: El Segundo 25% of \$1,150 = \$287.50; San Pedro 10% availability + 10% packet loss = 20% of \$585 = \$117.00; Ontario 10% of \$249 = \$24.90; Carson \$0. The request must be made within 30 days of month end, by December 30, 2026.
   - The work **agrees**
6. Carson slowness: after the Nov 17 power-down the router's wan1 port came back at 100 Mbps full duplex instead of 1000. Speed tests fell from about 191 to about 94 Mbps both ways on a 200 Mbps circuit, and daily wan1 output drops rose from under 15 to thousands on workdays. The fix starts on the customer side: check or replace the patch cable and ports between router and NID, get the link back to 1000/full and retest. It is not a credit item, and Arroyo is needed only if the NID port proves to be at fault.
   - The work **agrees**
7. San Pedro choppy phones: loss rose from 0.02% to 0.70%, latency from 4.2 to 8.0 ms and jitter from 0.5 to 2.3 ms immediately after Arroyo moved the circuit to spd-agg2 on Nov 10 (MN-58140). It is present at all hours, the local port shows no errors or drops, and speed fell from 95 to about 81 Mbps (under 90% of ordered). This points to Arroyo's side, and a repair ticket is needed because none is open for it.
   - The work **agrees**
8. LTE backup moved traffic within about 40 seconds at El Segundo (Nov 5, 18, 24), San Pedro (Nov 10) and Carson (Nov 28). It failed both times at Ontario (Nov 12 and 19) because cellular0 has had no service all month with the SIM not provisioned, so Ontario had no connection for about 4.5 hours and then about 25 minutes. Fix: activate the SIM and run a failover test.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
