# Turn apartment coax readings into repair sheet

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 11656 of [Telecommunications Equipment Installers and Repairers, Except Line Installers](../../../jobs/49-repair/49-2022.00-telecommunications-equipment-installers-and/README.md)

> **O\*NET task:** Analyze test readings, computer printouts, and trouble reports to determine equipment repair needs and required repair methods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/49-repair/49-2022.00-telecommunications-equipment-installers-and/11656-everyday-turn-apartment-coax-readings-into-repair/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Work out from trouble tickets, a modem poll and meter readings what is broken at a three-building apartment complex, and write Thursday's repair sheet, ticket list and parts list. |
|:---|:---|
| Employer (invented) | Fallen Timbers Broadband, Toledo, OH |
| To hand over | Excel workbook with repairs, tickets and pull list tabs |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

- [SCL\_repair\_sheet\_2026-04-23.xlsx](output/SCL_repair_sheet_2026-04-23.xlsx) · Excel workbook, 24 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Denise, the Swan Creek repair sheet for Thursday is done: one workbook with the Repairs, Tickets and Pull list tabs.
>
> **It all fits.** There are 12 repairs, and the planned finish is 3:55 PM. The outage jobs run between 9:00 and 12:25, inside the property's 9 to 3 window. The times are job code minutes only, so the 35 minutes left have to cover walking between buildings and waiting at doors.
>
> **If the day runs long, leave the A-204 Wi-Fi job for later.** It's one customer, and the wired speed is on plan. The job most likely to run over is the Building B amp. If the power supply doesn't fix it and the whole amp has to be swapped, drop A-204 and the rest still finishes by about 4:20.
>
> **What's behind the 22 tickets:**
> - **Building B, 8 tickets:** the amp power supply is failing. B-104 also has a corroded splitter, and B-302 has a cut cable in the wall.
> - **Building A 3rd floor, 4 tickets:** the riser is damaged 46 ft up from the MDF.
> - **Building C, 4 tickets:** noise is coming from one unused bedroom jack in C-103. It also leaks at 48 uV/m against a limit of 20, so it goes first.
> - **The other 6:** each is its own single-unit problem.
> - **Nobody called about these:** C-103, and C-305, which has a bad wall plate.
>
> **Needed from you:**
> 1. **Send Margaret her list today if you can.** It's under the repair table on the first tab: 8 units to enter, plus the three outages to post. C-103 matters most, because that resident was out when Luis was there.
> 2. **If they can't get into C-103, do you want it disconnected at the closet?** That stops the leak and the noise, but it cuts off a customer who hasn't complained. The sheet tells the guys to call you first.
> 3. **Do you want to bring up the B-302 cable with the property?** The break is in the wall where their maintenance hung cabinets on 4/10, the day service went out. That's a strong match, but nobody has opened the wall.
>
> **Assumptions:**
> - I added 45 minutes to set the Building B amp levels after the power supply swap.
> - The "should read" levels are worked out from the as-built and the level card.
> - Donna's list includes a few spares marked to come back, including her only complete MB-36 amp.
>
> The Repairs tab prints on 11x17.
>
> Files are in /work/output:
> - SCL_repair_sheet_2026-04-23.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The faults, repair order, times, tickets and parts all match the source files. The unlisted closet is only for a backup plan, and the crew confirms closet keys at check-in. The misquoted reading changes nothing.
- **Nothing** (counts). Every fault is correctly found, all 22 tickets are covered, the schedule respects access and outage hours, and the parts are right. The missing closet matters only for a backup plan, and the crew confirms closet keys at check-in.
- **Nothing**. Every ticket is covered, the faults match the meter readings, and the day's plan and parts hold up. One backup closet goes unlisted, but the crew confirms closet keys at check-in. The small misquoted reading changes nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The list of equipment closets to have open leaves out Building C's first-floor closet. The sheet's own backup plan for the signal leak, if nobody answers at C-103, is carried out in that closet, so it should be listed. *(missing)*
2. For apartment A-204, the signal at the gateway is given as +1.2 to +2.4. The meter log's lowest reading is +1.0, so the range should start there. Both are well within limits and the diagnosis stands. *(fact or figure)*

The verdict: A dependable repair sheet: it traces all 22 tickets to the right 12 repairs, fits them into the day and pulls the right parts. Only two small slips: one equipment closet missing from the access list and one signal reading slightly misquoted.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | better | better |
| What it does best | It traces 22 tickets to 12 correct repairs, adds the one nobody reported, and fits them into a workable two-person day with backup plans. | It turns 22 tickets into 12 correctly diagnosed repairs, in a timed two-man schedule that respects outage hours, access notes and the leak-first rule. | It traces all 22 tickets to 12 correct repairs, each backed by readings, with a timed two-man schedule that respects outage windows and access notes. |
| What holds it back | The repair rows are dense with small text, and the closet list omits Building C's first-floor closet needed for the leak backup plan. | The repair rows are dense with readings, and the list of closets to open misses Building C's first-floor closet. | The repairs tab is dense with small text, and the list of closets to have open misses Building C's first-floor one. |
| Why this grade | Every fault is correctly diagnosed from the readings, the schedule respects outage hours and customer access, and the parts match the jobs. The two slips are harmless. Most experienced people would miss something bigger. | Every fault is traced to the right cause, including two nobody reported and two units with double faults. The day's plan works, parts are right, and the customer and leasing lists are ready to use. Only trivial slips. | Every fault is correctly identified, including a unit nobody reported and two with double faults. The schedule, parts and callback notes are ready to use, and the only slips are minor. Most experienced people would miss something here. |

<details>
<summary>1 report that did not hold when checked</summary>

- The after-repair check for A-208 is set at the wall plate inside the unit, but the unit is marked 'No' for entry, is left off Margaret's list, and Natalie is told 'no visit needed'. A-208 should be on the entry/notice list (access after 9), or the sheet should give a pass check that can be done from the IDF.
  - Dropped: H11 and L11 give a no-entry pass check: transmit falls from 51 to 41–42. That tests the low-frequency loss; the wall plate reading is an optional extra.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All 22 open tickets matched to the CSV on unit, date, service, customer wording and access note: all match, and none are missing or extra
- Each ticket-to-repair link checked against the meter log and poll (A 3rd floor riser, B amp, C noise, two-fault units B-104 and B-302): correct
- Readings on the Repairs tab traced to the meter log, Other readings, TDR and spectrum screens, and poll: all correct except one low-end figure on A-204
- Poll reviewed for bad units with no ticket: C-305, the C-103 leak, and A-302/A-303/A-305 are all covered
- 'Should read when fixed' levels recalculated from print amp output, 3-way, RG-11, tap, RG-6 and 2-way losses: all within about 1 dB
- Job codes, minutes and crew sizes checked against the stock workbook: correct
- Schedule checked for overlaps, the 9 to 3 outage window, access notes and repair dependencies: no conflicts; finishes 3:55 PM
- Booked minutes recalculated: Jerry 435, Patrick 440, matching the sheet
- 'Still finishes by 4:20' if the whole amp is swapped and #12 dropped: rebuilt the schedule and it holds
- Pull list part numbers, descriptions, units, bins, on-hand counts and left-after figures checked against stock: all match, quantities cover the jobs, riser-rated cable chosen
- Unit entry list checked against the repair rows: 8 units agree with the YES marks, but A-208 is handled inconsistently
- MDF/IDF access list checked against the repair rows: C IDF 1 is missing though the #1 fallback needs it
- Page images reviewed: readable, nothing cut off that changes the meaning

Inspector 2:

- Ticket export against the Tickets tab: all 22 open tickets are there. Unit, opened date and customer wording match, and each repair mapping is supported by the readings.
- Diagnosed every fault myself from the meter log, TDR and spectrum screens, modem poll and as-built. I got the same 12 repairs, including the uncalled C-103 leakage and C-305 wall plate.
- Checked the quoted readings against the meter log and poll. All matched except the low end of the A-204 gateway range.
- Recalculated the 'should read' levels from the print levels, cable footage and passive losses. All were within rounding or the stated 2 dB.
- Recalculated the schedule and minutes: Jerry 435, Patrick 440, finish 3:55 PM. No tech is double booked, and job codes, crew sizes and minutes match the job code list.
- Checked the 9 to 3 outage window and ticket access notes (A-203 before noon, A-105 morning, B-302 after 10, A-204 dog call, A-301 call first). All are respected.
- Worked through the whole-amp overrun case with #12 dropped. It finishes at 4:20 as claimed.
- Pull list against stock: part numbers, descriptions, on-hand counts and bins all match. Quantities cover the jobs, and riser-rated cable is specified.
- Checked the Margaret list against the unit-entry marks: 8 units on both. The list of closets to open omits C IDF 1, which the #1 fallback uses.
- Looked at all five page images. Nothing was cut off or unreadable.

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
