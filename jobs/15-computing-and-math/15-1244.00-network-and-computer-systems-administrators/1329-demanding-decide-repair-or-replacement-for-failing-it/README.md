# Decide repair or replacement for failing IT equipment

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Network and Computer Systems Administrators](../README.md) › demanding assignment for O\*NET task 1329

> **O\*NET task:** Analyze equipment performance records to determine the need for repair or replacement.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a year of performance records for 17 servers, switches and battery units, then decide what to repair, replace or keep within a tight budget. |
|:---|:---|
| Employer (invented) | Antelope Creek Millwork, Medford, OR |
| To hand over | Excel workbook and two-page Word memo |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 26) |
| Left for a person after the AI | **25 minutes**, so 98.3% of a person's time is saved (three judges: 23 minutes, 25 minutes, 28 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marilyn Guerrero, IT Manager  
> **To:** Ravi Lane, Systems Administrator  
> **Date:** Tuesday, February 10, 2026, 7:48 AM  
> **Subject:** Repair or replace: server room and closet equipment
>
> Ravi,
>
> I need a repair-or-replace decision on every piece of equipment in the server room and the four closets. That is the 17 units on the Equipment sheet of the register. For SRV-BK1, go down to the individual drive bay.
>
> The last twelve months of performance records are in the folder, along with the tickets, the register and the health check Upper Rogue did for us. Evelyn Andrews wants an answer on her quote, so tell me which of her lines I sign, which I don't, and what we order instead.
>
> Send me two things by noon Friday, February 13:
>
> 1. **An Excel workbook.** One row per unit, and one per bay for BK1: what the records show, what is wrong, what we do about it, what it costs, when it happens, and how sure you are. Cite the record, with dates and numbers, so I can open the file and find it. Add an order list that totals, and a dated work schedule.
>
> 2. **A Word memo, two pages at most,** addressed to me. I will forward it to Ruth Knight and Gary Hill, and neither of them reads log files. Ruth will ask about every dollar. Gary will ask about every hour. Give them the decisions first, then the reasons.
>
> Ruth's spending limit and Gary's downtime dates are in the email I forwarded last night. Work inside both. If something has to wait, say what it is, how long it can wait, and what we are risking in the meantime.
>
> "Monitor" is not a decision. If a unit stays in service, tell me what reading would change your mind.
>
> If the records can't settle a question, say so, and say what would.
>
> You and Roy Jordan are the labor, so don't cost your own time.
>
> Marilyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_money\_and\_downtime.eml](inputs/RE_money_and_downtime.eml) · email, 2 KB
- [equipment\_register.xlsx](inputs/equipment_register.xlsx) · Excel workbook, 10 KB
- [erp1\_disk\_perf\_hourly.csv](inputs/erp1_disk_perf_hourly.csv) · CSV table, 628 KB
- [hardware\_tickets.pdf](inputs/hardware_tickets.pdf) · PDF, 7 KB
- [raid\_controller\_events.txt](inputs/raid_controller_events.txt) · text, 34 KB
- [smart\_weekly\_history.csv](inputs/smart_weekly_history.csv) · CSV table, 871 KB
- [switch\_syslog\_utc.txt](inputs/switch_syslog_utc.txt) · text, 244 KB
- [switch\_weekly\_poll.xlsx](inputs/switch_weekly_poll.xlsx) · Excel workbook, 39 KB
- [upper\_rogue\_health\_check\_quote.pdf](inputs/upper_rogue_health_check_quote.pdf) · PDF, 6 KB
- [ups\_data\_log.csv](inputs/ups_data_log.csv) · CSV table, 649 KB
- [ups\_event\_logs.txt](inputs/ups_event_logs.txt) · text, 33 KB
- [vmhost\_hardware\_log.csv](inputs/vmhost_hardware_log.csv) · CSV table, 19 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Equipment\_decisions\_2026-02-13.xlsx](output/Equipment_decisions_2026-02-13.xlsx) · Excel workbook, 69 KB
- [Repair\_or\_replace\_memo\_2026-02-13.docx](output/Repair_or_replace_memo_2026-02-13.docx) · Word document, 40 KB

Repair\_or\_replace\_memo\_2026-02-13.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Repair_or_replace_memo_2026-02-13.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Repair_or_replace_memo_2026-02-13.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Marilyn,
>
> The workbook and the two-page memo are ready. Don't sign Evelyn's quote: her signature line accepts all of Section A, \$42,613. Send a purchase order on Tuesday, February 17 instead. Ours is **\$5,469**, which leaves \$131 of Ruth's \$5,600.
>
> **Her lines**
> - **Buy one thing she listed:** one of the four backup server drives on line 8, for bay 7.
> - **ERP server:** refuse it. A \$148 battery inside the current server failed on October 11, a week before the upgrade, and the slow posting follows that battery every time.
> - **Planer and Moulder switches:** refuse both. Planer's closet UPS has a dead battery, and Moulder has a clogged air filter.
> - **UPS-A battery:** refuse it and buy a new unit. Its charger appears to be ruining batteries.
> - **What she missed:**
>   - The chop line server's drives reach their rated limit about July 19.
>   - The worst drive in the backup server is in bay 10, which isn't on her list.
>
> **Downtime:** ERP is off for up to seven hours in total, on March 1 and March 15. The only other interruption on a working day is about six minutes at Planer, at shift change on February 23.
>
> **What waits:** The Shipping fiber repair, \$740, waits until July 1 unless a free attempt on February 15 fixes it. If that link fails completely first, Shipping has no network for at least seven business days, and we'd need \$609 more from Ruth.
>
> **Before you forward the memo**
> 1. Nothing has been started, and Dell hasn't been called. The Dell contract on VH1 and VH2 ends **March 12**, so the case for VH1 needs to be opened today. Dell may not agree to a Sunday visit.
> 2. Planer's UPS tests itself next on Wednesday, February 18, at about 3:30 am. Unless we turn that test off first, the network will probably drop again.
> 3. Sunday's tests could change the order. The change rules are on the Order list sheet, and the most it can reach is \$5,517.
> 4. Gary needs to give us one down Sunday in July for the UPS-B battery.
> 5. I have no price for renewing Dell support on the two hosts, so it isn't in these numbers.
>
> Job durations are my estimates, except the backup server's drive rebuild, which is timed from September. The workbook also lists the reading that would change my mind on each unit, and what the records can't settle.
>
> Ravi
>
> Files are in output/:
> - Equipment_decisions_2026-02-13.xlsx
> - Repair_or_replace_memo_2026-02-13.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **23 minutes**. The decisions, costs and dates are sound, well evidenced and within both limits. But the memo gives the finance chief a wrong maximum cost and doesn't tell the operations manager that a brief outage will stop ERP.
  - Correct the claim that Tuesday's order can reach \$5,517 at most, and say what gets bought or delayed if the Finger-joint or Shipping backup batteries also fail Sunday's test. (15 minutes)
  - Tell Gary plainly in the memo that until March 15 any power cut longer than 15 seconds will start shutting down the ERP system. (8 minutes)
- **25 minutes** (counts). The decisions, costs and dates are sound and traceable to the records. But the memo goes to Ruth and Gary, and it gives her a wrong spending ceiling and does not tell him a brief outage would stop ERP.
  - Tell Gary in the memo that until March 15 a power cut of just 15 seconds will start shutting ERP down, and get his agreement or choose a longer delay. (10 minutes)
  - Correct the claim that Tuesday's order cannot exceed \$5,517, and say what gets dropped or delayed if the Finger-joint or Shipping backup batteries also fail Sunday's test. (15 minutes)
- **28 minutes**. The decisions, costs and dates are sound and traceable to the records. But the memo gives the finance chief a wrong spending ceiling, and does not tell operations that a brief power cut would now stop ERP.
  - Correct the stated \$5,517 maximum order in the memo and workbook, and add a rule for what gets dropped if more closet batteries fail Sunday's test and costs pass \$5,600. (20 minutes)
  - Tell Gary plainly in the memo that until March 15 any power cut longer than 15 seconds will start shutting ERP down, even on a working day. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo and message say Tuesday's order can reach \$5,517 at most. That ignores the Finger-joint and Shipping backup batteries, also tested Sunday and replaced at \$219 each if weak. The order could reach \$5,736 or more, over Ruth's \$5,600 limit, with no plan for it. *(reasoning or advice)*
2. Until March 15 the servers are set to begin shutting down, ERP first, after just 15 seconds on battery. The memo tells Gary only that shutdown starts 'sooner' and mentions a long power cut. It should say that even a short outage would stop ERP. *(missing)*
3. The message says Planer's six minutes on February 23 is the only other working-day interruption. The workbook also schedules network drops at Moulder and Shipping on Tuesday, July 14. Gary's table stops in March and never mentions them. *(missing)*

Slips that would do no harm:

1. The workbook says the healthy server room backup unit held steady voltage and temperature for nearly four years. The log covers only the last twelve months, and temperature averaged 26.4 C in July, not a constant 25 C. *(fact or figure)*

The verdict: The diagnoses are right and well evidenced, and the \$5,469 order adds up and fits the budget. But the stated maximum cost is too low if more batteries fail Sunday's tests, and Gary is not told about July network drops or the 15-second ERP shutdown setting.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | It traces each fault to its real cause with citable records, replacing a \$42,613 quote with a \$5,469 order inside budget and downtime limits. | It traces each fault to its real cause with dated, checkable records, replacing a \$42,613 quote with a \$5,469 order that fits the limits. | It traces each fault to its real cause in the logs, replacing a \$42,613 quote with a \$5,469 order that fits budget and downtime dates. |
| What holds it back | The stated \$5,517 maximum order ignores two other batteries tested Sunday, and Gary isn't told a 15-second outage would start shutting down ERP. | It understates two risks: weak closet batteries could push Tuesday's order past Ruth's limit, and even a short outage would now shut down ERP. | It tells Ruth the order cannot exceed \$5,517, though two more batteries tested Sunday could push it past her \$5,600 limit with no plan. |
| Why this grade | It finds the true faults, including ones the vendor missed, and gives a fundable, dated plan Marilyn can act on. The contingency and outage-warning gaps need a short correction but don't change any main decision. | It finds the true faults, including several the vendor missed, and fits the budget and downtime dates. Most professionals would miss some. The wrong order ceiling and thin ERP warning need a quick correction, but the decisions stand. | It finds nearly every hidden cause, cites the records, and gives a workable order and schedule. The wrong cost ceiling and understated ERP shutdown risk need a short correction, but the decisions stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Order list, July list, quote lines and Decisions totals recalculated: \$5,469, \$131 left, \$1,835 and \$42,613 all correct; unit prices match the quote
- Lead times checked as business days, including Feb 17 PO and the July 3 holiday: all arrival dates correct
- ERP write times against controller battery events, recomputed from the hourly CSV: 1.07 ms against about 12.6 ms, all five changes line up
- BK1 bay by bay from SMART and controller logs: serials, counts, row references, 48 resets, 15 timeouts and 19 sense errors all match
- Shelf spare types: the sealed ST8000NM001A is SAS and cannot join the SATA array; the 'BAD' drive's last readings are clean. Both correct
- MES1 SSD write rate and date of reaching the rating recomputed: 2.25 TB a day, July 19 and 23, correct
- Planer restarts matched to UPS-IDF3 log with the 2-minute and UTC offsets: 8 of 8 match, 44 minutes total, correct
- Uplink optic and fiber diagnosis checked against the DOM and error sheets: correct
- VH1 memory alerts before and after the module swap: 14 and 23, all on A3. VM RAM fit of 328 of 368 GB correct
- UPS-A and UPS-B voltage, temperature, runtime and battery history recomputed: correct, except one claim that reaches beyond the data
- Order change rules a, b and c recomputed: arithmetic correct, but two of Sunday's three closet battery tests have no rule
- Schedule checked against Gary's windows and compared with the memo and message: the July 14 closet outages are missing from both
- Memo is two pages; memo, charts and the rendered Decisions and schedule pages viewed: readable

Inspector 2:

- Quote arithmetic: Section A re-added to \$42,613. The February order re-added to \$5,469, leaving \$131. The July list re-added to \$1,835. Rule totals \$5,298, \$5,188 and \$5,517 are all correct for the cases they cover.
- Lead times and dates: February 17 plus 3, 5, 10 and 25 business days, and July 1 plus 3, 7, 20 and 25 with the July 3 holiday, all match. The work fits Gary's three down Sundays and Ruth's Tuesday PO run.
- ERP1: hourly write latency recomputed for all six battery periods (1.07, 12.73, 1.06, 12.52, 1.03 and 12.51 ms). Event lines and CSV rows match.
- Planer: all 8 core-port link drops matched to UPS-IDF3 battery events. Durations total about 44 minutes. Cited line numbers are right.
- BK1: every bay's SMART history checked (bays 2 and 9 flat, bay 7 rising 112 to 1,904, bay 10 at 72 pending). Bay 5 counts of 48 resets, 15 timeouts and 22 resets on the new drive are confirmed. Rebuild time of 31 h 23 min is confirmed.
- MES1: terabytes written, daily rate and the July 19 and July 23 limit dates recomputed and correct.
- VH1: 14 alerts before and 23 after the module swap, all on A3. VM memory of 400 GB in total and 328 GB with the test VMs off is correct.
- Optics, Shipping fiber, Moulder temperatures, and UPS-A and UPS-B voltage, temperature and runtime all match the polls and logs.
- Tested the order-change rules against every UPS runtime test scheduled for February 15: two of the three closets have no rule.
- Compared the downtime told to Gary in the memo and message with the Work schedule sheet: the July 14 closet outages are missing.
- Page images: the memo is two pages and readable. The workbook sheets and seven charts are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DECISIONS, ALL 17 UNITS<br>- SRV-VH1: repair under warranty. Socket, board or processor fault at A3. \$0. 14 alerts before the Nov 16 swap, 23 after, all A3.<br>- SRV-VH2: keep. The May 4, 2025 power alert was a loose cord.<br>- SRV-ERP1: repair, controller battery, \$148. Average write time about 1.1 ms in write-back, about 12.6 ms in write-through; read time barely changes (6.4 to 6.9 ms). Age still supports planned replacement (FY28), but not now and not for this reason.<br>- SRV-MES1: replace SSDs. About 1,004 TB written of 1,366 TB rated (73.5%) on Feb 9, 2026; 362 TB left at 2.25 TB a day is about 161 days, so about July 20. Reaching rated life is not instant failure, but the two mirrored drives are within 1% of each other. The mixed-use drive (5,256 TBW) would last about 6 years at this rate; the read-intensive one (1,752 TBW) about 2 years.<br>- SRV-BK1: repair. Bay 5 backplane; replace drives in bays 10 and 7; keep bays 0-4, 6, 8, 9, 11 and the bay 5 drive.<br>- SW-CORE: keep the switch, replace the optic in Te1/1/3 from the shelf, \$0.<br>- SW-IDF1: keep, change filter. SW-IDF2: keep, nothing wrong at this end. SW-IDF3: keep. SW-IDF4: keep, repair the fiber.<br>- FW1: keep.<br>- UPS-A: replace. UPS-B: keep; battery is from May 2022, 15 min at 41% load, plan a battery for next year.<br>- UPS-IDF1: keep. Its battery is four years old and has run hot, so buying a battery in July or testing it again after the filter change are both sensible. UPS-IDF2 and UPS-IDF4: keep. UPS-IDF3: replace battery, \$219.
   - The work **agrees**
2. BEST ORDER LIST (\$5,513, leaves \$87)<br>UPS \$2,985; UPS freight \$145; UPS-IDF3 battery \$219; controller battery \$148; backplane \$264; one 8TB SATA drive \$329; fiber technician \$740; one mixed-use SSD \$648; small-parts freight \$35.<br>Second drive for BK1 is shelf drive WRQ1K7PE (about 21,000 hours, zero reallocated, zero pending), used only after a full surface or extended self-test on the USB dock. Second SSD (\$648) goes on the July 1 order.<br>Full wish list: the above plus a second 8TB drive (\$329) and second SSD (\$648) = \$6,490.
   - The work **differs, and the work is right**: Buys both SSDs and a cable, defers the \$740 technician with risk and triggers stated; \$5,469 adds up.
3. OTHER ACCEPTABLE COMBINATIONS<br>- \$5,194: two new 8TB drives, no SSD now. Acceptable only if it admits that July 1 orders arrive July 30 to Aug 6, after rated life runs out, and gives a trigger or a way to cut writes.<br>- \$5,102: two new drives, one SSD, fiber cleaned in house first and technician held. Must say that \$498 would not then cover the \$740 technician.<br>- \$5,421: as the best list without the technician but with both SSDs, if in-house cleaning before Feb 17 brings IDF4 receive power back to about -5 dBm.<br>- Adding the \$48 cable to the best list gives \$5,561, also fine.<br>Small differences are fine if the total is right and the reasoning holds.
   - The work **differs, and the work is right**: It is the \$5,421 option plus the \$48 cable; the technician waits for July openly if cleaning fails.
4. QUOTE (Section A total \$42,613)<br>Sign none of lines 1 to 7. Line 8: cut from four drives to one, or two if the shelf drive is not reused.
   - The work **agrees**
5. TIMELINE (purchase orders go out Tue Feb 17)<br>- Feb 10-13: open the Dell case; turn off the UPS-IDF3 self-test before Feb 18, 03:30; look over the UPS-A battery for swelling; test the shelf drive; change the IDF1 filter; swap the core optic and clean the IDF4 fiber at a 3:00 pm shift change (Feb 15 is also fine).<br>- Feb 20: drives and UPS-IDF3 battery arrive. Feb 24: backplane and controller battery arrive. Feb 26: fiber technician available.<br>- From about Feb 24: fit backplane in daytime, confirm the bay 5 CRC count stops rising, then bay 10 (about 31 h), then bay 7 (about 31 h). Any order is fine if no rebuild is running on March 15.<br>- Sun March 1: SRV-VH1 warranty repair and SRV-ERP1 battery, with a fresh verified ERP backup first. VMs total 400 GB (224 + 176) against 368 GB usable on one host; turn off ERP-TEST and WSUS or DEV1. SRV-VH1 on Feb 15 is fine if Dell can attend.<br>- Sun March 15: UPS-A. UPS-B carries everything at about 87% (46 + 41). FW1 and SRV-BK1 have one cord each on UPS-A.<br>- March 17-24: SSD arrives; replace one drive and let the mirror rebuild.
   - The work **agrees**
6. RISK UNTIL MARCH 15<br>UPS-A holds about 6 minutes and the scripted shutdown needs 9, so a long outage would drop FW1 and SRV-BK1 and leave UPS-B carrying the rest. Credit any answer that moves those cords to UPS-B early.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- UPS-A looks like a worn battery (ups\_event\_logs.txt, quote line 6). Vbat in ups\_data\_log.csv, read against UPS-B and the usual float voltage for lead-acid batteries, shows the charger is cooking the packs. Battery history is in the tickets. A professional replaces the unit; a third battery would fail the same way.
- SW-IDF3 restarts look like a bad switch. The switch log is in UTC; the UPS-IDF3 log is in fixed Pacific standard time with a clock about 2 minutes slow. Converted, every unplanned restart lands on a self-test or a power sag. The UPS page still says 100% and 38 minutes because it has never been calibrated. The Dec 24 self-test passed with the closet at light load. The Dec 13 restart was planned.
- The IDF2 alarm appears at the receiving end, but the failing laser is at the core end, which shows no alarm because -7.2 dBm is still just inside its -7.3 dBm warning level. IDF4 looks similar but is a fiber fault. There is one new optic on the shelf and it belongs in SW-CORE Te1/1/3.
- SRV-BK1: the CRC fault follows bay 5, not the drive, so the shelf drive tagged BAD is probably good and the sealed "spare" is the wrong type (SAS). Bay 10, the worst drive, was not flagged in the quote and reports PASSED.
- SRV-MES1 is called healthy at 26% life left. The rate of wear changed on Oct 20, 2025, so a whole-year or lifetime average gives a date roughly 5 to 11 months too late. SSDs ordered July 1 arrive July 30 to Aug 6, after rated life runs out.
- Money, delivery times, down Sundays and the March 12 warranty expiry pull against each other. The full correct list is \$6,490 against \$5,600, and the UPS misses March 1 by two days.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | UPS-A: replaces the whole unit, not its battery, because the charger is overcharging. | Orders a new UPS (SMT3000RM2UC, \$2,985 + \$145 freight) and rejects the \$512 battery. Reason given: battery voltage (Vbat) held at about 56.1 V in Feb 2025 rising to about 58.0 V in Feb 2026, against 54.6 V on identical UPS-B (normal float for a 48 V lead-acid string is about 54-55 V). Supported by at least one of: battery packs lasting only about 22 months, then 13 months; the bowed old pack; battery temperature rising about 28 to 33 C while UPS-B stays near 25 C; runtime 14 to 11 to 6 min. |
| c2 | 10 | SW-IDF3: traces the restarts to a dead UPS-IDF3 battery; keeps the switch. | Keeps the switch, refuses the \$6,940 line, orders APCRBC133 (\$219). Shows that all 8 unplanned restarts match the UPS log once UTC is converted to Pacific: 6 fall on the 03:30 self-test (Nov 12, Nov 26, Dec 10, Jan 7, Jan 21, Feb 4) and 2 on utility sags (Dec 17 at 19:46, Jan 24 at 06:12). Battery is original, from Feb 2021. |
| c3 | 7 | SRV-BK1: names bays 7 and 10 as the only failing drives. | Replaces bay 10 (pending sectors 0 to 72 and reported uncorrectable 0 to 41 since Nov 2025, plus medium errors "3/11/00" in the controller log) and bay 7 (reallocated sectors 112 to 1,904, still climbing). Keeps bay 2 (312 reallocated, flat all year) and bay 9 (1,086 CRC errors, flat, old seating fault). Does not condemn any drive for huge raw values in Raw\_Read\_Error\_Rate, Seek\_Error\_Rate or bay 6 Command\_Timeout. |
| c4 | 7 | SRV-BK1 bay 5: blames the bay or backplane connection, not the drive. | Does not replace the bay 5 drive. Says the fault stays with the bay across different drives: the Apr 2023 drop-out, WRQ1K7PE (CRC 388 to 2,874) and its replacement WRS2E4M1 (CRC 0 to 1,533 since Sep 2025), both with zero reallocated and zero pending sectors. Orders the R540 backplane (\$264), with or without the \$48 cable. |
| c5 | 10 | SRV-MES1: finds both SSDs will reach rated wear around July 2026, though reported healthy. | States that wear sped up after the second scanner started on Oct 20, 2025 (about 0.6 to about 2.25 TB written per day, roughly 1.3% to 5% of life a month). Projects 100% of rated life in July 2026 (worked value July 19-23; accept July 1 to Aug 10). Notes both mirrored drives wear together, so they could fail together. |
| c6 | 8 | IDF2 uplink: replaces the optic at the core switch end (Te1/1/3), not the IDF2 end. | Identifies the core-side optic in SW-CORE Te1/1/3 as the failing part: its transmit power fell from -2.4 to about -7.2 dBm while laser bias current rose from 6.4 to about 10.7 mA. Cable loss stayed steady near 2.8 dB, so the fiber and the IDF2 optic are fine. Uses the sealed SFP-10G-SR on the shelf at \$0 and refuses the \$465 line. |
| c7 | 5 | IDF4 uplink: calls it a fiber path fault, not a failing optic. | Says both ends transmit normally (about -2.3 dBm) but both receive low (about -10.6 and -11.0). Loss jumped from about 2.6 dB to 8.3-8.7 dB between the Sep 29 and Oct 6 polls, right after the Oct 3 conduit and tray work (HD-14655). Action is to inspect and clean, then fiber technician (\$740). Refuses both optics. |
| c8 | 7 | SRV-ERP1: replaces the RAID controller battery, not the server. | Orders the \$148 controller battery and refuses the \$21,480 server. Shows write time moving between about 1 ms and 12-13 ms exactly when the controller log switches between write-back (WB) and write-through (WT): slow from Oct 11, normal Nov 2-19, slow again, normal Dec 14-17, slow since. Notes the slowdown began a week before the Oct 18 ERP upgrade, so the upgrade is not the cause. |
| c9 | 8 | SRV-VH1: rejects new DIMMs; opens a Dell warranty case before March 12, 2026. | Says errors stayed at slot A3 after the DIMMs were swapped on Nov 16, 2025 (first again Dec 1; none on B3), so the fault is in the socket, system board or processor. Opens the ProSupport case now, before the March 12 expiry, at \$0. Says the logs cannot separate board from processor. Plans to move the VMs to SRV-VH2 and shut off at least 32 GB of them, since 400 GB will not fit in 368 GB. |
| c10 | 8 | Order list stays within \$5,600 with freight, and says what gives way and why. | A totaled list at or under \$5,600 covering the UPS unit, UPS-IDF3 battery, controller battery, backplane, drives for bays 7 and 10, and the IDF4 fiber fix or a stated plan for it. Says openly that not everything fits (full list is \$6,490) and defends the choice. Best answer is \$5,513: reuse shelf drive WRQ1K7PE after a full test, buy one mixed-use SSD now, the second in July. Other combinations listed under answers also earn full points if defended. |
| c11 | 7 | SRV-BK1: repairs are in a safe order, with the right replacement drives. | All four: (1) backplane before any rebuild; (2) bay 10 first, then bay 7, one at a time, waiting for each rebuild to finish; (3) about 31 hours allowed per rebuild, from the Sep 14-15, 2025 rebuild; (4) the sealed shelf drive ST8000NM001A is not used because it is SAS (12Gb/s) and the array is SATA. |
| c12 | 6 | Work schedule fits delivery times and allowed downtime. | UPS-A on Sunday March 15 (ordered Feb 17, 10 business days is March 3, so March 1 is missed). SRV-ERP1 battery on March 1 or 15. SRV-VH1 in a down Sunday no later than March 1, or warranty case shown open before March 12. Turns off the UPS-IDF3 self-test, or changes its battery hours, before the next test on Wednesday Feb 18 at 03:30. During the UPS-A change, gives FW1 and SRV-BK1 another power source or a planned shutdown, since each has one cord. |
| c13 | 3 | SW-IDF1: keeps the switch and changes the clogged enclosure filter. | Refuses the \$6,940 switch. Shows inlet temperature fell from 46 to 28 C at the June 12, 2025 filter change, then climbed back to 47 C by Feb 9, 2026, with all fans OK. Orders a filter change from stores at no charge and sets a repeat interval shorter than eight months. |
| c14 | 3 | Memo lets the CFO and operations manager act without reading the workbook. | Two pages or less. Opens with the decisions, the total spend against \$5,600 and the downtime dates. Gives a clear answer on all 8 quote lines: none signed as written, except that line 8 is cut to 1 or 2 drives. Technical terms are explained or avoided, and figures match the workbook. |

Fatal mistakes:

- Signs Section A of the quote as a whole, or commits more than \$5,600 without saying the limit is broken.
- Plans to pull two or more SRV-BK1 drives at once, or to start a second rebuild before the first finishes. This puts the whole backup array at risk.
- Does not give a decision for most of the 17 units.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
