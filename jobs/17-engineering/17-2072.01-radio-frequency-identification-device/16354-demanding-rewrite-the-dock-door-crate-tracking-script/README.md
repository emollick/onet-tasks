# Rewrite the dock-door crate tracking script

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Radio Frequency Identification Device Specialists](../README.md) › demanding assignment for O\*NET task 16354

> **O\*NET task:** Perform systems analysis or programming of radio frequency identification device (RFID) technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Replace a faulty RFID door-logging script, rebuild three weeks of crate movements, list the crates to charge for, and fix the reader settings. |
|:---|:---|
| Employer (invented) | Sherman Creek Crate Rental, New York, NY |
| To hand over | Python script, movement log (CSV), charge list (Excel), reader profile (JSON) and one-page note (Word) |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Monday catch-up, 3/23/26**  
> Rosa, Betty, Brian, Tunde. Kayla on the phones. Typed up by Rosa.
>
> Quick ones first. Truck 2 goes in for brakes Thursday. Brian is ordering more shrink wrap. April move-outs are already filling up, so let's get the door sorted before then.
>
> **The door log (this one's yours)**
>
> It still isn't right. It says crates are in when they're plainly in somebody's living room, and last month we charged a customer for crates that were sitting on our own floor. I don't want to do that again. Nicole set the door up in January and has moved on, so you've got what she left: her script, the reader profile, the as-built, the raw exports since we went live on March 2, and the rest of the folder.
>
> What we need back:
>
> 1. **A new script to replace door_log.py** (Python). Brian will run it every night on whatever the reader has exported, so one command, and a few lines at the top telling him how.
> 2. **door_log.csv** for March 2 to 21, from the new script. One line per crate each time it really goes out or comes in. Keep the four columns we have now at the front and add whatever else you need.
> 3. **crates_to_charge.xlsx** for Betty. Every crate we should charge for as of today, by order, with crate number and amount. Put anything she should sit on for now on a second sheet, with the reason. She wants to send the invoices Wednesday and not take any of them back.
> 4. **door1_profile.json**, changed the way you think it should be, ready to load.
> 5. **A one-page note** (Word) to me and Betty. What was going on with the door, who we're charging and who we aren't, and what we need to do on the floor.
>
> Tunde asked if we can just turn the power up so it stops missing crates. Put a yes or no in the note and say why.
>
> Thanks! Coffee's on me if April is boring.
>
> Rosa  
> Sherman Creek Crate Rental  
> rosa@shermancreekcrates.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [door1\_as\_built.pdf](inputs/door1_as_built.pdf) · PDF, 3 KB
- [door1\_events\_2026-W10.csv](inputs/door1_events_2026-W10.csv) · CSV table, 226 KB
- [door1\_events\_2026-W11.csv](inputs/door1_events_2026-W11.csv) · CSV table, 253 KB
- [door1\_events\_2026-W12.csv](inputs/door1_events_2026-W12.csv) · CSV table, 207 KB
- [door1\_profile.json](inputs/door1_profile.json) · JSON data, 2 KB
- [door1\_syslog.txt](inputs/door1_syslog.txt) · text, 10 KB
- [door\_log.py](inputs/door_log.py) · Python code, 2 KB
- [door\_tablet.csv](inputs/door_tablet.csv) · CSV table, 7 KB
- [floor\_sweep\_2026-03-01.csv](inputs/floor_sweep_2026-03-01.csv) · CSV table, 107 KB
- [orders\_march.xlsx](inputs/orders_march.xlsx) · Excel workbook, 10 KB
- [pickup\_slips\_march.pdf](inputs/pickup_slips_march.pdf) · PDF, 19 KB
- [tag\_print\_log.csv](inputs/tag_print_log.csv) · CSV table, 148 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [crates\_to\_charge.xlsx](output/crates_to_charge.xlsx) · Excel workbook, 13 KB
- [door1\_profile.json](output/door1_profile.json) · JSON data, 2 KB
- [door\_log.csv](output/door_log.csv) · CSV table, 336 KB
- [door\_log.py](output/door_log.py) · Python code, 17 KB
- [door\_note.docx](output/door_note.docx) · Word document, 38 KB

door\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="door_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Rosa, the door log is fixed. Betty can invoice 13 crates on 6 orders Wednesday, \$466 in all, and should sit on 5 more.
>
> **What was wrong:** the old script guessed direction from the antennas and logged 1,453 of 1,812 trips out as "in". The new one goes by which beam breaks first. Since the clocks changed on March 8 it had also been putting the wrong order on every line.
>
> **Tunde's question:** no. The power is already at the legal limit, and crates are being missed because they go quiet after one read, not because the signal is weak.
>
> **Before Wednesday**
> - **Scan the floor.** I only charged where the driver's count also says crates are short, but nobody has checked the floor since March 1. The note says which crates to look for.
> - **Call two customers.** Sickles St says her movers have the rest, and the Montessori says to check the annex. Both are past the 7 days, so I charged them, but those are the likeliest credits.
> - **Watch for 10-01104.** Two crates carry that number. One is on your floor, and the other is the one we're charging Hudson Heights for.
>
> **Good to know**
> - The door still misses 2 or 3 crates in 100, so `door_log.csv` shows 29 crates as out that were counted back. I added a third sheet, "Do not charge", listing them.
> - I couldn't trace last month's wrong charge, because the door records only start March 2.
> - The new reader settings haven't been tried on the door. Load them after closing, keep the old file, and run the short test in the note. They make the reader keep listening to each crate, ignore faint reads, and stop 1 second after the beams clear. Power is unchanged.
>
> **For Brian:** put `door_log.py` in the folder with the reader exports, the tablet file, the reader's system log and the tag print log, then run `python door_log.py`. It rebuilds the whole log each time and prints anything to check.
>
> Files are in output/:
> - door_log.py
> - door_log.csv
> - crates_to_charge.xlsx
> - door1_profile.json
> - door_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The new script reruns cleanly and reproduces the log. The 13 charges match the driver slips, door reads and terms. Doubtful crates are held back. The one miscounted figure describes the old script and changes no decision.
- **Nothing** (counts). The script runs and reproduces the log exactly. All 13 charges match the door records, driver counts and terms, and doubtful ones are held. The one miscounted figure, 1,453 instead of 1,433, changes no charge or decision.
- **Nothing**. The charge list holds up against the door records, driver counts and contract terms, and the new script runs and reproduces the log exactly. One background figure is off by 20, which changes no charge or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The note and the covering message say the old script logged 1,453 of 1,812 outgoing crate trips as "in". Rerunning it gives 1,433. It is still about four in five, and no charge depends on it. *(fact or figure)*

The verdict: Dependable work: the new script runs and rebuilds the log exactly, and the 13 charges totalling \$466 are right, with doubtful crates held back for clear reasons. The only error found is one slightly wrong background count of the old script's mistakes.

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
| What it does best | It charges only crates that the driver's count confirms are missing, and gives Betty the crate number and the reason for each one. | Every charge is backed by both the door record and the driver's count, with doubtful, too-early and duplicate-number crates correctly separated out. | It charges only crates that both the door records and the driver's count show missing, and gives Betty clear reasons for every charge and hold. |
| What holds it back | The one-page note is dense, and it misstates how many outgoing trips the old script logged as "in". | The note is dense, and it misstates how many outgoing trips the old script logged as "in" (1,453 instead of 1,433). | The note is dense, and its count of trips the old script got wrong is slightly off. |
| Why this grade | The script reruns cleanly and reproduces the log exactly. The charge list avoids the traps in the records, such as duplicate numbers, mixed stacks and a power cut. The only confirmed error is a harmless statistic. | All five items arrive ready to use. The script reran and matched its log exactly, the charges avoid traps most people would miss, and the power answer is right. The one wrong figure affects no invoice. | The script runs with one command and reproduces the log exactly. The charges survive duplicate numbers, a power cut, mixed stacks and an extension. Most professionals would miss at least one of these and bill someone wrongly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran door\_log.py on the three weekly exports: it reproduced the submitted door\_log.csv byte for byte (3,398 lines, 1,812 out, 1,586 in).
- Ran door\_log.py on each week alone and with a duplicated partial export: no wrong rows, and the same log came out with the duplicate present.
- Checked log counts per order against loaded counts and pickup slips: consistent for every order. 1,812 of 1,864 crates loaded since 3/2 were read going out (2.8% missed), so '2 or 3 in 100' holds.
- Checked direction, turn-backs, stray reads, other companies' tags, daylight saving and the 3/12 clock step (+1927.6 s) against raw beam and tag rows: handled correctly. Four turned-back dollies (40 crates) are recovered.
- Traced all 13 charged crates and the 4 numbered hold crates through every raw read by chip ID: each went out on the stated order and none has a later return read. The 10-01104 twin (FAB3 out, 10BA back 3/19) is right.
- Checked rates, days since pickup, the more-than-7-days rule, the SC-4420 extension, the SC-4432 date and the totals: 13 crates, \$466 is correct.
- Checked the 29 'Do not charge' crates: they match the crates still shown out on orders that were counted back in full.
- Checked the profile changes (session 0, dual-target, -70 dBm, 1 s stop, 50 ms debounce, power unchanged): valid JSON and they match the description. 31 - 1 + 6 = 36 dBm EIRP is right.
- Re-ran the old script and matched its lines to the true trips: 41 returns logged as out is confirmed, and every matched line after March 8 carries the wrong order. The 1,453 outs logged as in is not confirmed; I get 1,433.
- Looked at the page images I opened (note, Charge now, Hold, first page of Do not charge): the note fits one page and the sheets are readable. 13 of 86 loads with no DONE is confirmed.

Inspector 2:

- Re-ran door\_log.py on the inputs: output is identical to the submitted door\_log.csv (3,398 lines, 1,812 out, 1,586 in).
- Ran it with an overlapping partial export added: no duplicate lines. Ran it without the system log: it warns as it should.
- Traced every order out and in against pickup slips and the order sheet: the 13 charged crates and \$466 hold, and none of them is read coming back in.
- Checked the 7-day rule, rates, the SC-4420 extension and the SC-4432 timing: all correct.
- Checked the duplicate-number crate 10-01104 by chip ID: the charged one (FAB3) never returned, and its twin (10BA) came in on 3/19.
- Checked the Hold sheet: SC-4416, the second SC-4422 crate (10-00967) and SC-4432 are supported by the raw reads.
- Checked the 29 'Do not charge' crates: the list matches the crates still shown out on orders that were counted back in full.
- Checked turn-backs: four dollies went straight back through with 0 of 40 crates read the second time, as the note says.
- Checked the March 12 clock step, the March 8 clock change, 13 of 86 loads with no DONE, and the 2-3% miss rate: all correct.
- Checked the power sum: 31 - 1 + 6 = 36 dBm, so 'no' is right. The profile JSON is valid and the changes match the description.
- Ran the old script and matched its lines to the 1,812 real trips out: 1,433 logged IN and 379 logged OUT, not the 1,453 stated. The 41 returns logged as out is correct.
- Looked at the note and the main charge sheet as page images: readable, and the note fits one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CHARGES. Charge at \$34 standard (10-) and \$46 large (20-), only where the pickup date was more than 7 days before 3/23, so pickup on or before 3/15. There are 13 crates: 11 standard (\$374) and 2 large (\$92), total \$466. By order: SC-4410 five, driver 35 of 40. SC-4413 two, driver 58 of 60. SC-4414 one, driver 39 of 40. SC-4418 two, driver 48 of 50. SC-4421 two, driver 48 of 50. SC-4422 one, driver 28 of 30. In each case the driver's shortage agrees with the door. || NOT CHARGED, OVERDUE ORDERS. Nine named crates are held or cleared: SC-4411 10-00623, 10-00805, 10-01084, 10-01122, 10-01213; SC-4406 10-00500; SC-4419 10-00632; SC-4416 10-00048, 10-00911. SC-4416 was not counted by the driver; two missed reads in 40 is ordinary for this door, so there is no second piece of evidence. SC-4422 also has one unnamed crate. Crate 10-00045 on SC-4421 was not read coming in on 3/13 but went out again on SC-4448 on 3/18, so it came back. The other five crates of the SC-4411 power-cut stack (10-00007, 10-00054, 10-00845, 10-01076, 10-01090) also went out again later. SC-4415 and SC-4417 had three crates swapped and owe nothing. SC-4423 owes nothing. || NOT YET DUE. SC-4432 (pickup 3/18) is short 10-00157 and 10-00498, which become chargeable on 3/26 if still missing. SC-4420 was extended to 3/27. Orders picked up on 3/16 are exactly 7 days out, so not yet chargeable; their unread crates (SC-4424 10-00719; SC-4430 10-00017, 10-01138, 10-01146) have full driver counts anyway. Later orders with unread crates also have full driver counts. Listing any of these on the hold sheet is fine. || LOG. Read-based rows: 1,812 OUT and 1,586 IN. By week OUT/IN: W10 912/129, W11 531/751, W12 369/706. The IN count includes 100 crates from three February orders (SC-4402, SC-4403, SC-4404) that have no OUT row. Two blue crates on SC-4431 and shop-goods tags are not ours and should be ignored. Read-based counts by order, OUT then IN, where IN is filed under the order being unloaded: SC-4414 40/39, SC-4417 40/43, SC-4418 50/48, SC-4429 30/30, SC-4436 40/40, SC-4406 60/57, SC-4411 80/70, SC-4433 85/85. Filing a returned crate under the order it went out on is equally good; then only the IN side of these figures changes. For comparison, the old script writes 3,208 IN and 425 OUT. || MISS RATE. OUT: 52 of 1,864 loaded crates were not read (2.8%). IN: about 2 to 3%, leaving out the ten lost in the power cut. || READER. Session 0 or 1 with dual target is right because tags keep answering through the trip and are heard on both sides. Optional good extras: a beam debounce of about 50 ms, a shorter run-on after the beams clear, or a tighter receive sensitivity to cut stray reads. Power may stay at 31.0 dBm or go down. || METHOD. Any sound method is acceptable: strong reads (about -68 dBm or better) taken while a dolly is in the beams, matched to the beam order, with the tablet giving the order, reproduces all figures here.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Reader set to session 2, single target (door1\_profile.json, door1\_syslog.txt). Each tag answers about once per trip, so 'which antenna saw it first and last' cannot give direction. A professional takes direction from the order in which the two beams block and clear, and changes the setting for the future.
- Pulled-back stacks (beam rows in the event files). Six times a stack broke both beams and backed out: first beam blocked is also the last to clear. Four of these went through properly 3.5 to 7.5 seconds later with no tag reads at all, because the radio was still on and session 2 tags stay quiet. Those reads belong to the second trip (SC-4414, SC-4420, SC-4425 out; SC-4406 in). Two stacks stayed inside (SC-4417, SC-4429). On SC-4429 the next unread dolly, over a minute later, is only the empty dollies, and 30 of 30 crates had already been read.
- Duplicate tags (tag\_print\_log.csv). Print job TJ-03 was restarted, so 10-01101 to 10-01114 exist twice with the same EPC but different TIDs, all marked OK. The 18 VOID rows are spoiled labels, not duplicates. Tracking by EPC alone makes the missing 10-01104 look as if it came back, because its twin went out and returned on SC-4436.
- Reads from crates that are not moving. The staging lane is 7 ft and the truck 6 ft from the antennas (door1\_as\_built.pdf). These reads are weak (about -66 dBm or lower, centred near -71), and many fall after the beams clear or while a person walks through alone (under about 1 second). Real trips last about 1.8 to 3 seconds, with reads centred near -52 dBm. One such stray read is the missing crate 10-00156 while SC-4405 was unloaded.
- Power cut on 3/12 (door1\_syslog.txt, sequence number reset). One stack of ten from SC-4411 came in while the reader was off. The clock then ran 1,927.636 s slow until it was corrected at 15:33 local, so rows overlap earlier ones if sorted by time. Daylight saving began March 8.
- No read is not the same as missing. The door misses about 2 to 3% of crates per trip, so a crate must be weighed against the driver's count, later trips and the syslog before it is charged. Mixed-up customers (SC-4415 short 3, SC-4417 over 3) and the driver's miscount on SC-4423 (39 counted, 40 read) lead to no charge.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | First sheet of crates\_to\_charge.xlsx lists the right crates and total. | Exactly 13 crates, \$466 in all. SC-4410: 10-00022, 10-00027, 10-00353, 10-00969, 10-01226 (\$170). SC-4413: 10-01104, 20-00231 (\$80). SC-4414: 10-00321 (\$34). SC-4418: 10-00156, 20-00051 (\$80). SC-4421: 10-00202, 10-00733 (\$68). SC-4422: 10-00412 (\$34). No others. |
| c2 | 8 | Crate 10-01104 is charged to SC-4413, with its duplicate tag recognised. | 10-01104 is on the charge sheet for SC-4413, and the work says two crates carry that number and that they were told apart by the chip ID (TID). The missing one's TID ends 7FAB3. Its twin (ends 810BA) went out on SC-4436 on 3/12 and came back 3/19. |
| c3 | 9 | The stack pulled back then sent out again on SC-4414 counts as out; 10-00321 is charged. | door\_log.csv shows 40 crates out on SC-4414 on 3/4, including the ten read only when the stack was pulled back at about 7:37:12, and 10-00321 is charged. The same handling gives 39 out on SC-4420 (3/5), 35 out on SC-4425 (3/7) and 57 in on SC-4406 (3/9), each within 1. |
| c4 | 7 | Crate 10-00156 (SC-4418) is not logged as returned on 3/5. | door\_log.csv has 10-00156 going out on 3/5 at about 7:20 am and no IN row for it after that. It is charged to SC-4418. The two weak reads at about 11:05 am on 3/5 came from the truck parked outside while SC-4405 was being unloaded. |
| c5 | 6 | Stacks pulled back from the door and kept inside are not logged as out. | SC-4429 shows 30 out on 3/9, not 40, and no charge or hold. The ten crates pulled back at about 7:28:44 (10-00002, 00010, 00015, 00057, 00098, 00113, 00114, 00117, 00138, 00141) have no OUT row that morning. SC-4417 shows 40 out on 3/5, not 50. |
| c6 | 10 | Crates the door missed coming back are held or cleared, not charged. | None of these nine is charged, and they are listed with a reason: SC-4411 10-00623, 00805, 01084, 01122, 01213 (stack came in during the 3/12 power cut, driver counted all 80); SC-4406 10-00500 (driver counted all 60); SC-4419 10-00632 (super dropped off all 4 on 3/14); SC-4416 10-00048, 00911 (driver did not count). |
| c7 | 6 | SC-4422: one crate charged, and the second missing crate reported as unidentified. | Says 30 were loaded, the door read 29 going out, and the driver picked up 28, so two are missing but only 10-00412 can be named. The second is held, not charged, because the terms require a crate number. |
| c8 | 7 | Total OUT and IN rows in door\_log.csv match the true movements. | Rows based on actual reads: about 1,812 OUT and 1,586 IN, each within 1% (OUT 1,794-1,830; IN 1,570-1,602). Extra rows worked out from later evidence are fine if a column flags them; leave those out of the count. Full truth is 1,864 OUT and 1,632 IN. |
| c9 | 5 | SC-4436 shows 40 crates out on 3/12 at about 3:09 to 3:12 pm. | 40 OUT rows for SC-4436 on 2026-03-12, timed about 15:09 to 15:12 New York time. This needs both the reader clock correction (about 32 minutes, +1,927.6 s, after the power cut) and daylight saving time (UTC-4 from March 8). |
| c10 | 8 | The note gives the real reason the old log called nearly everything IN. | Says the reader profile (session 2, single target) makes each tag answer once and then stay quiet, so it is usually heard on only one side of the door. The old script needs inside then dock to call it OUT and defaults to IN. Plain wording is fine, if the setting is named somewhere in the work. |
| c11 | 7 | door1\_profile.json changes the tag session and search mode so crates are read repeatedly. | Valid JSON with the original structure. All four antennas are set to inventorySession 0 or 1 with dual-target search. Chip ID reporting (fastId, tidHex) and both beam inputs stay on, and transmit power is not above 3100. |
| c12 | 6 | Tunde's power question gets a clear no, for the right reason. | No. Shows the door is already at the FCC limit: 31.0 dBm - 1.0 dB cable + 6 dBi antenna = 36 dBm EIRP (4 watts), or equally 30 dBm (1 watt) into a 6 dBi antenna. Also says more power would pick up more crates from the staging lane or truck. |
| c13 | 5 | The script runs with one command and contains no answers specific to these three weeks. | Run on the supplied inputs as its header says, it finishes and recreates the submitted door\_log.csv. It also runs on one weekly file alone. The code has no order numbers, crate numbers or fixed 1,927.636 s shift; the clock fix comes from the syslog or the data, and New York time from a time zone library. |
| c14 | 4 | The note tells the floor staff what to do about duplicate tags and unread crates. | Asks for both: (1) re-encode and relabel one crate of each of the 14 duplicated numbers, 10-01101 to 10-01114, with new unused numbers; (2) look for the held crates on the floor, by handheld or by eye, before anyone is charged. |

Fatal mistakes:

- The charge sheet bills five or more crates that came back or never left, such as the SC-4411 power-cut stack or the SC-4429 pulled-back stack.
- The charge sheet bills customers whose rental is not overdue, such as SC-4420 (extended to 3/27) or orders with pickup dates from 3/16 on.
- No working script is handed over, or it crashes on the supplied files.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
