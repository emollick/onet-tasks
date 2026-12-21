# Turn apartment coax readings into repair sheet

[All jobs](../../../README.md) › [Repair](../../README.md) › [Telecommunications Equipment Installers and Repairers, Except Line Installers](../README.md) › everyday assignment for O\*NET task 11656

> **O\*NET task:** Analyze test readings, computer printouts, and trouble reports to determine equipment repair needs and required repair methods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out from trouble tickets, a modem poll and meter readings what is broken at a three-building apartment complex, and write Thursday's repair sheet, ticket list and parts list. |
|:---|:---|
| Employer (invented) | Fallen Timbers Broadband, Toledo, OH |
| To hand over | Excel workbook with repairs, tickets and pull list tabs |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Field ops huddle, Tues 4/21/26**  
> Denise Friedman, Luis Martinez, Marisol Hawkins, Jerry Dominguez, Patrick Singh, you
>
> **Swan Creek Landing (SCL)**
>
> Tickets keep piling up over there. 22 open as of this morning. Luis spent Thursday and Friday on site with the meter, and Marisol polled all the modems yesterday. Everybody has a theory, nobody has put it together yet.
>
> Jerry and Patrick have all day Thursday 4/23 to fix it, 8 to 4:30 with a half hour lunch.
>
> **ACTION (you): turn all that into a repair sheet for Thursday.** Excel, one workbook, to me by end of day today. Three tabs:
>
> 1. **Repairs.** One line per repair, not per ticket, in the order the guys should do them. Where it is, what's wrong, the readings that say so, what to do about it, job code, who and how long, and what levels they should see when it's fixed. If the poll or Luis's log shows something bad that nobody called about, it goes on here too. Mark the units they need to get into, I'll get that list to Margaret Kennedy at the leasing office so she can post notices.
> 2. **Tickets.** Every open ticket and which repair(s) clear it, so Natalie can make the callbacks.
> 3. **Pull list.** Part numbers and quantities, for Donna at the warehouse.
>
> Couple of things from the property: anything that takes down a floor or a building has to happen between 9 and 3. Ticket access notes still apply.
>
> Also tell me up top on the first tab if it all fits in the day. If it doesn't, what would you leave for later?
>
> Files are in the SCL folder: tickets, modem poll, Luis's meter log and screens, the as-built, the level card, and Donna's stock list with the job codes.
>
> Thanks! Denise  
> dfriedman@fallentimbersbroadband.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Field\_level\_card\_rev7.pdf](inputs/Field_level_card_rev7.pdf) · PDF, 3 KB
- [SCL\_coax\_as-built.pdf](inputs/SCL_coax_as-built.pdf) · PDF, 7 KB
- [SCL\_meter\_log\_Apr16-17.xlsx](inputs/SCL_meter_log_Apr16-17.xlsx) · Excel workbook, 12 KB
- [SCL\_meter\_screens\_Apr16-17.pdf](inputs/SCL_meter_screens_Apr16-17.pdf) · PDF, 61 KB
- [SCL\_modem\_poll\_2026-04-20.txt](inputs/SCL_modem_poll_2026-04-20.txt) · text, 9 KB
- [SCL\_tickets\_2026-04-21.csv](inputs/SCL_tickets_2026-04-21.csv) · CSV table, 3 KB
- [Stock\_and\_job\_codes.xlsx](inputs/Stock_and_job_codes.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SCL\_repair\_sheet\_2026-04-23.xlsx](output/SCL_repair_sheet_2026-04-23.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Denise,
>
> The SCL repair sheet for Thursday is done. It's one workbook with your three tabs. The 22 tickets come down to 12 repairs.
>
> **Does it fit?** Yes, but it's tight. The repairs, check-in and closeouts take 875 of the 960 tech-minutes we have, and I have them finishing at 4:10. If the day slips, I'd leave these for later, in this order:
> 1. **A-204 Wi-Fi (40 min):** the cable and speed there are fine. Ticket 42006 would stay open.
> 2. **C-305 wall plate (20 min):** it's online and nobody called it in.
>
> **What's behind most of the tickets**
> - **Building B:** the amp power supply is failing. That's behind all 8 tickets there, though B-104 and B-302 each have a second problem of their own.
> - **A, 3rd floor:** the riser cable is damaged 46 ft up. That covers 4 tickets.
> - **Building C uploads:** an old bedroom cable in C-103 is letting noise in for the whole building. It's also leaking at more than twice our limit, so it goes first.
>
> **For Margaret, ideally today so notices go up Wednesday**
> - **Units to enter:** A-105, A-203, A-204, B-104, B-302, C-103, C-304 and C-305. C-103 and C-305 have no ticket, so those residents aren't expecting us.
> - **Outages (internet, TV and phone):**
>   - Building B, all floors: 9:00 to 10:30
>   - Building C, floor 2: 9:00 to 9:45
>   - Building A, floor 3: 10:35 to 12:05
>
> **For Natalie and Marisol**
> - **Natalie:** please call C-207 on Wednesday. They work from home and will be down 9:00 to 9:45. A-301's ticket says call first, so call them before the 10:35 outage.
> - **Marisol:** the guys will need modem repolls between about 3:00 and 4:10. I assumed she's available.
>
> **For Donna:** everything on the pull list is in stock. I added a few spares, listed in their own column.
>
> **My calls**
> - I added 45 minutes to balance the B amp after the power supply swap, because the swap code doesn't include it.
> - The level card has no limit for Wi-Fi signal or adapter voltage, so I used -67 dBm and 11.4 volts.
> - I split the work between Jerry and Patrick to hit the access times. They can trade.
>
> The Repairs tab is set up to print on 11x17.
>
> The file is `output/SCL_repair_sheet_2026-04-23.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 22 tickets trace to the right faults, and unreported problems are included. The readings, job times, access limits, outage windows and part numbers match the source files. The crew, leasing office, callbacks and warehouse can use it as is.
- **Nothing** (counts). All 22 tickets are matched to 12 sensible repairs, backed by the meter readings. The day's schedule respects outage hours and residents' access times, and the parts are right and in stock. It can go out as it is.
- **Nothing**. Every open ticket is matched to a repair, the causes follow the meter readings, and unreported faults are included. The schedule respects outage hours and residents' access notes, and the parts are right and in stock.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook correctly turns 22 tickets into 12 repairs, backs each with the right readings, and fits them into the day within the outage and access limits. The ticket and parts tabs match the source files, and no real mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | about the same |
| What it does best | It finds all twelve real faults behind 22 tickets and schedules them around outage hours, access notes and two technicians' time, with correct supporting readings. | It traces 22 tickets to 12 correct root-cause repairs and schedules them around access limits, outage windows and the two-man crew. | It traces 22 tickets to 12 correct repairs, including stacked faults, and schedules them within every access and outage limit. |
| What holds it back | The Repairs tab is dense, with small packed text in many columns, so technicians must hunt a little in the field. | The Repairs tab is dense, with small packed cells of readings, and the day leaves little slack for walking or overruns. | The Repairs tab packs dense strings of readings into small cells, so technicians must work to read it on site. |
| Why this grade | Every fault is correctly diagnosed, including two nobody reported. The day's schedule works, the parts are right and in stock, and callbacks are ready to use. Most experienced people would miss something here. | Every fault is correctly diagnosed from the readings, including two nobody reported. The schedule works, the parts are right and in stock, and the callback notes are usable. Most experienced people would miss something here. | Every fault is correctly diagnosed from the readings, including one nobody reported. The day plan fits and respects access rules, parts are right and in stock, and callbacks are ready. Most professionals would miss something here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 22 tickets trace to sensible repairs backed by the meter readings. Job codes, times, access notes, outage windows and parts match the source files, and the plan fits the day. Denise can send it out as it is.
- **Nothing** (counts). All 22 tickets trace to the right repairs, backed by the meter readings. Uncalled faults are included, access times and outage hours are respected, the day adds up, and parts match stock. The crew can work from it.
- **Nothing**. All 22 tickets trace to the right causes. Readings, job codes, times, access limits and parts agree with the source files. The day's schedule adds up, so the crew, leasing office and warehouse can act on it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook correctly traces 22 tickets to 12 repairs, including two problems nobody reported. The schedule respects access and outage times, and the target levels and parts list check out against the files. No real mistakes were found; it is ready to use.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | about the same | better |
| What it does best | It correctly reduces 22 tickets to 12 root-cause repairs, each backed by Luis's readings and scheduled around every access and outage limit. | It correctly traces 22 tickets to 12 repairs, each backed by meter readings, in a schedule that respects every access and outage window. | It correctly traces 22 tickets to 12 repairs, backs each with the right readings, and schedules them around every access and outage limit. |
| What holds it back | The Repairs tab is dense, with small text and packed cells that technicians will find slow to read on site. | The Repairs tab is dense, with small packed text, and the day leaves little slack for overruns or walking between buildings. | The Repairs tab is dense, with small text and long cells that technicians must read closely on site. |
| Why this grade | Every fault is traced to its real cause, including two nobody reported. The day's schedule works, the parts are right and in stock, and the callback and entry lists are ready to use. Few professionals would be this thorough. | Every root cause matches the readings, including two faults nobody reported. The schedule works, parts are right and in stock, and callbacks and notices are ready to use. Few working technicians would be this thorough in a day. | Every fault is correctly diagnosed, including one nobody reported. The day's plan adds up, parts are right and in stock, and the manager can send it out as is. Most professionals would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out the faults myself from the poll, meter log, TDR and spectrum screens, as-built and level card. I got the same 12 repairs, including the two with no ticket (C-103 and C-305).
- Compared all 22 open tickets with the CSV for number, date, unit, customer text and access note. All match, the three closed tickets are left out, and each ticket points to the right repair or repairs.
- Recalculated the levels to see when fixed (amp output less 3-way, RG-11, tap, RG-6 and 2-way) for B-302, B-104, A-208, the A 3rd floor, C-206, C-304 and C-305. All agree within about 0.3 dB.
- Tested the claim that the loss math matches every healthy modem in the poll within half a dB. It holds: the worst healthy modem in A floors 1-2 and C is 0.29 dB off.
- Checked the quoted readings and limits against the meter log, other readings, poll and level card. No wrong figures found.
- Checked job codes, crew sizes and minutes against the job code list: 755 for repairs + 60 check-in + 60 closeout = 875 of 960 tech-minutes. Correct.
- Traced both men's schedules. There are no overlaps, every outage falls between 9 and 3, and the access notes are met (A-105 morning, A-203 before noon, A-208 after 9, B-302 after 10, A-204 dog call by 2:55).
- Checked the latest outage start times of 1:30, 2:15 and 1:30. Correct.
- Checked the pull list part numbers, stock counts, bins, quantities per repair and formulas. Correct, with riser-rated cable, the 23 dB tap, the power supply module only, and putty for two sleeves.
- Checked the units to enter and the outage list against the repairs and the message. They are consistent, and fixing A-208 and C-206 from the IDF is workable.
- Looked at all four page images. Nothing is cut off or unreadable, and the Repairs tab is set for 11x17 landscape as stated.

Inspector 2:

- Diagnosed all faults from tickets, poll, meter log, TDR and spectrum screens before opening the work: got the same 12 repairs, including C-305 and C-103, which have no ticket
- Recalculated tech-minutes from the job codes: 755 + 60 + 60 = 875 of 960, 85 left; formulas and cached values agree
- Walked both techs' timelines: no overlaps, lunch included, all outages fall between 9 and 3, and the latest-start times are right
- Checked ticket access notes (A-105 mornings, A-203 before noon, B-302 after 10, A-204 dog call by 2:55): all met
- Recomputed the 'when fixed' levels for #4, #6, #7, #8, #9, #10 and #11 from the level card and as-built footages: match within about 0.1 dB
- Tested the claim that the level math matches every healthy modem within half a dB, by script over the poll: largest difference is 0.3 dB
- Compared quoted readings, limits and counts (21 online modems each in B and C, 7 on A floor 3, SNR ranges, 34 flaps) with the poll and log: all correct
- Matched all 22 open tickets to the CSV by script (unit, report, opened time, access), then checked which repair clears each: all correct
- Matched pull list part numbers, descriptions, units, bins and on-hand counts to the stock list, and checked quantities against the repairs: correct, riser-rated cable used, all in stock
- Compared message.md with the workbook (units to enter, outage times, finish time, drop order): consistent
- Looked at all four page images: readable, nothing cut off; Repairs is set to 11x17 landscape as stated

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The 22 open tickets come down to 12 work lines: 11 coax or equipment repairs plus one Wi-Fi job (A-204). Two lines have no ticket of their own: C-103 (noise and leakage source) and C-305 (bad wall plate barrel).
   - The work **agrees**
2. Bldg B, whole building: amp power supply failing. Input is on print but output is about 9 dB low at every frequency; B+ 18.6 VDC against 24.0, ripple 610 mVpp against 20 max, hum 6.8 % out and 0.6 % in, MER about 40 in and 30.5 out. Replace AMP-MB36-PS (MDU-50), then balance to 36.0 / 44.0 dBmV out and 18 dB return gain (MDU-52). Clears 41982, 41991, 41983, 41985, 41988, 42007; also needed for 41990 and 41996.
   - The work **agrees**
3. Bldg A leg 3 riser: IDF 3 tap input is 26.4 at 111 MHz and 18.2 at 855, expected about 29.5 and 34.6, so extra loss grows from 3 to 16 dB with frequency; TDR shows damage at 46 ft of 70. Replace the whole RG-11 CMR riser, no splice, and firestop the sleeves (MDU-44). Clears 41958, 41963, 41971, 42010.
   - The work **agrees**
4. Bldg C upstream: noise at MDF -11 dBmV (limit -30), US SNR 21 to 24 on every online modem. Traced leg 1, port 3, C-103, bedroom 2 leg (open push-on RG-59), leakage 48 uV/m against 20. Disconnect that leg and cap the 2-way port with 75 ohm (PRM-16). The level card puts this first. Clears 41974, 41986, 41999, 42013.
   - The work **agrees**
5. Single-unit faults: A-105 customer 8-way, remove (41980); A-208 bad F connector at tap end, low-frequency loss, TDR 103 of 104 ft (41995); A-203 gateway adapter sagging to 9.4 V, RF good (42004); C-206 dead tap port 6, about 19 dB below ports 5, 7 and 8, replace 23 dB 8-port tap (41993); C-304 customer TV amp, +15 dBmV at gateway and 27 dB return loss, remove (42001); C-305 wall plate barrel about 11 dB loss, no ticket; A-204 Wi-Fi only, wired 512/21 Mbps, move gateway or add extender (42006).
   - The work **agrees**
6. Two Bldg B units need a second repair after the amp. B-104: 2-way splitter loses about 17 dB instead of 4, so fixing the amp alone leaves the gateway near -10 to -11 dBmV; replace SPL-2 (41990). B-302: home run open at 71 ft of 112, under cabinets hung 4/10; pull a new RG-6 CMR run, no splice (41996).
   - The work **agrees**
7. It fits. Person-minutes from the job codes: setup 60, riser 180, home run 240, amp and balance 90, tap 45, C-103 20, A-105 25, A-208 20, A-203 25, A-204 40, B-104 25, C-304 25, C-305 20, closeout 60; total 875 against 960 available (2 techs x 8 h), 85 to spare. Amp, riser and tap (outages) fit between 9 and 3; A-203 before noon, B-302 after 10, A-204 with a 30 minute call ahead.
   - The work **agrees**
8. Core pull list: about 80 ft CBL-1111R, 2 CON-11C, FS-PUT, 1 AMP-MB36-PS, 1 TAP-8-23, 1 box CBL-0611R (about 120 ft used), at least 3 CON-06C, 2 WPL-1F (or 1 plus a CON-F81), 1 SPL-2, 1 CON-T75, 1 GWY-31-PA, 1 WFX-6 if used, jumpers for A-105, B-104 and C-304. All in stock; cable must be the CMR part numbers, not the flooded ones. Gateways should read roughly 0 to +4 dBmV, transmit 41 to 42, after repair.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/11656-turn-apartment-coax-readings-into-repair/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/11656-diagnose-phone-troubles-and-plan-saturday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
