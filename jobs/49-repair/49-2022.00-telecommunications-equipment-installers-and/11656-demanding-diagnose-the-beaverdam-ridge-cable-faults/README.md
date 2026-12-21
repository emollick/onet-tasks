# Diagnose the Beaverdam Ridge cable faults

[All jobs](../../../README.md) › [Repair](../../README.md) › [Telecommunications Equipment Installers and Repairers, Except Line Installers](../README.md) › demanding assignment for O\*NET task 11656

> **O\*NET task:** Analyze test readings, computer printouts, and trouble reports to determine equipment repair needs and required repair methods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what is broken in a retirement campus cable network from five weeks of readings and tickets, then plan and write up the repairs. |
|:---|:---|
| Employer (invented) | Craggy View Cable & Data, Inc., Asheville, NC |
| To hand over | Excel workbook and Word document (one-page memo, work orders, notices) |
| Time a person needs from scratch | **22 hours** (three estimates: 16, 22, 25) |
| Left for a person after the AI | **5 minutes**, so 99.6% of a person's time is saved (three judges: 3 minutes, 5 minutes, 21 minutes) |
| Mistakes that matter | **3**, and 5 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joyce Meyer, Operations Manager <jmeyer@craggyviewcable.com>  
> **To:** Thuy Garza  
> **Date:** Wednesday, January 14, 2026, 2:10 PM  
> **Subject:** Beaverdam Ridge: what is broken and what we do about it
>
> Thuy,
>
> Beaverdam Ridge has 68 open tickets and five weeks of site visits have not closed them. I want one person to go through all of it and tell me what is wrong. That is you. I need it by 9:00 AM tomorrow, Thursday.
>
> Everything we have is in the folder: tickets and unit list, modem polls, offline log, pre-equalization, headend SNR, power supply log, amp readings, site log, as-builts, stock and shop times, and the outage rules from their agreement.
>
> Send me two files.
>
> **1. An Excel workbook.**
> - Every fault: the exact location, the readings that prove it, the repair, the parts, and the units affected.
> - Every open ticket, tied to its cause.
> - Every unit that will still need its own visit once the plant repairs are done.
> - The crew plan.
>
> **2. A Word document.**
> - A memo to me, one page. What is wrong, what we do, what waits and what that risks.
> - A work order for each repair on the crew plan. Randy and Jeffrey work from these without calling you, so give them the part, the steps, and the readings that prove the job is done.
> - The notices Frank Stallworth needs from us, ready to send.
>
> For the crew plan, you have Randy and Jeffrey together for two shifts:
> - Friday, January 16, 8:00 AM to 4:30 PM, with a half-hour lunch.
> - Tuesday, January 20, on site 1:00 to 4:00 AM.
>
> After that they are in Brevard, and the next day I can give you is Thursday, January 29. There is no overtime and no second crew. The forecast has lows of 9 to 14 from Friday night through Wednesday, with a chance of ice on Sunday.
>
> Four purchase requests are waiting for my signature. Give me a yes, a no or a change on each, with the reason.
>
> Be specific. I do not want to read "check and monitor." If you are not certain of something, say so and tell me what reading would settle it.
>
> Joyce Meyer  
> Craggy View Cable & Data, Inc.  
> Asheville, NC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BDR\_amp\_readings\_Jan2026.xlsx](inputs/BDR_amp_readings_Jan2026.xlsx) · Excel workbook, 9 KB
- [BDR\_as-built\_rev\_G.pdf](inputs/BDR_as-built_rev_G.pdf) · PDF, 13 KB
- [BDR\_site\_log.docx](inputs/BDR_site_log.docx) · Word document, 38 KB
- [BDR\_tickets\_and\_units.xlsx](inputs/BDR_tickets_and_units.xlsx) · Excel workbook, 19 KB
- [Exhibit\_C\_outage\_rules.pdf](inputs/Exhibit_C_outage_rules.pdf) · PDF, 3 KB
- [PS-1\_event\_log.txt](inputs/PS-1_event_log.txt) · text, 20 KB
- [ccap\_cm\_offline\_log.csv](inputs/ccap_cm_offline_log.csv) · CSV table, 79 KB
- [ccap\_modem\_poll\_20251215-20260113.csv](inputs/ccap_modem_poll_20251215-20260113.csv) · CSV table, 1.6 MB
- [headend\_hourly\_snr\_and\_temp.csv](inputs/headend_hourly_snr_and_temp.csv) · CSV table, 42 KB
- [preeq\_us3\_30p6MHz\_two\_snapshots.csv](inputs/preeq_us3_30p6MHz_two_snapshots.csv) · CSV table, 65 KB
- [shop\_stock\_times\_requests.xlsx](inputs/shop_stock_times_requests.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BDR\_Fault\_Workbook\_2026-01-15.xlsx](output/BDR_Fault_Workbook_2026-01-15.xlsx) · Excel workbook, 68 KB
- [BDR\_Memo\_WorkOrders\_Notices\_2026-01-15.docx](output/BDR_Memo_WorkOrders_Notices_2026-01-15.docx) · Word document, 54 KB

BDR\_Memo\_WorkOrders\_Notices\_2026-01-15.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BDR_Memo_WorkOrders_Notices_2026-01-15.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BDR_Memo_WorkOrders_Notices_2026-01-15.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Joyce,
>
> The workbook and the Word document are ready. **Notice 1 must reach Frank Stallworth before 12:00 noon today**, or Friday's outages are not allowed under the agreement. Send Notice 2 with it. Its deadline is 4:30 PM Friday, because Monday is a holiday there.
>
> **What is wrong**
> - Seven plant faults account for 52 of the 68 open tickets. Randy and Jeffrey can repair all seven on Friday and Tuesday.
> - Six units have faults of their own, which account for 10 tickets. One is done Friday if time allows. The other five wait until January 29.
> - The last six tickets are not network faults.
> - Two of the plant faults are amp pads we changed and left wrong: A2 on December 17 and B1 on January 9.
>
> **Purchase requests:** no to all four, \$4,273. If the shop's spare battery fails its test today, change PR-1189 to yes.
>
> **The main risk:** until Tuesday, the Health Center phones will drop in any power failure, including the nurse stations and pendant bases. Friday's new battery does not prevent that, and ice is possible Sunday. Notice 3 warns Frank. It also tells him that our own power supply self-test caused two of the 3 AM outages, so read it before it goes.
>
> **What I am not certain of:** that unit L-14 is the source of the evening noise. The evidence is strong, but nobody has measured it at the tap. The return signal reading from 5 to 10 PM Friday through Monday settles it. If it fails, the A2 pad stays as it is and those callers wait.
>
> **What I need from you**
> 1. What is Randy's mobile number? It was not in the folder, and it is marked in yellow on all three notices.
> 2. Can James Patterson watch the headend Friday, through the weekend evenings, and early Tuesday and Wednesday? I assumed yes. Several repairs can only be proved from there.
> 3. Who starts the generator if the power fails before Tuesday? It is the only way to bring the Health Center phones back during an outage.
> 4. Can the shop test battery BT-1200 today, and can the office phone L-14 and HA-206 to confirm Friday's visits?
>
> Thuy
>
> Files are in /work/output:
> - BDR_Fault_Workbook_2026-01-15.xlsx
> - BDR_Memo_WorkOrders_Notices_2026-01-15.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 minutes**. The faults, evidence, schedule, work orders and purchase answers hold up against the records. The remaining slips would not change what the crew or manager does. Only the contact number is missing from the notices.
  - Type Randy Chapman's mobile number into the yellow blank on all three notices before sending them; the agreement requires a contact for the night of the work. (3 minutes)
- **5 minutes** (counts). The causes, repairs, schedule and purchase answers hold up against the readings and outage rules. Remaining slips would not change what anyone does. Only the contact number, openly flagged as missing, stops the notices going out.
  - Get Randy's mobile number and type it into the yellow blank on all three notices, because the agreement requires a contact for the night of the work. (5 minutes)
- **21 minutes**. The faults, repairs, crew timing and purchase answers are sound and well evidenced. Only a missing phone number, one wrong deadline and two backup instructions that would leave a technician stuck need fixing first.
  - Get Randy's mobile number and put it in the yellow blank on all three notices, because the agreement requires a contact for the night of the work. (4 minutes)
  - Correct the Notice 2 deadline in the message and workbook: it must arrive by noon Friday, not 4:30 PM, because it also covers the Laurel Loop outage. (3 minutes)
  - In the battery work order, say how the proving test gets run on Wednesday if the power supply will not accept a new test date. (6 minutes)
  - Rewrite the backup step for home L-21, since it sends a weak TV to a splitter output already in use; give a layout and parts that work. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Joyce is told Notice 2 can arrive as late as 4:30 PM Friday. That suits only the Health Center. The same notice covers the Laurel Loop outage, which the agreement says must be notified by 12:00 noon Friday. *(fact or figure)*
2. The memo justifies making a Health Center resident wait by saying Friday's battery protects all 182 modems in an ice storm. Until Tuesday's repair it protects only 144; the 38 in the Health Center still drop, as the memo says elsewhere. *(reasoning or advice)*
3. The L-21 work order's fallback moves a weak TV to the first splitter's output, but both outputs are already in use. It needs another splitter or layout, which is not given, so the technician would be stuck. *(does not work)*

Slips that would do no harm:

1. If the power supply refuses a new test date, the crew is told to switch the self-test off, then later to set that same date. No other way is given to run the test that proves the repair. *(does not work)*
2. The ticket list closes L-14's complaint about two broken TV channels on a campus return-noise reading. It should require clean channels and a good signal-quality reading at 741 MHz, as the work order does. *(reasoning or advice)*
3. Two work orders say to slide heat-shrink sleeves on before the cable is cut. A sleeve cannot go onto an unbroken cable; it belongs after the cut and before the new connectors. *(does not work)*
4. The memo says all channels are breaking up in 75 homes because of the B1 amplifier setting. Signal quality fell in all 75, but the all-channel breakup is on the 35 Rhododendron Way homes. *(fact or figure)*
5. The ticket list says R-08's signal quality fell 2 dB on January 9 with the rest of the street. Its good channels fell about 5 to 7 dB, like the neighbors', which is what the caller noticed. *(fact or figure)*

The verdict: Strong work: it finds all seven network faults, ties all 68 tickets to the right cause, and gives a workable crew plan. It misstates one notice deadline, overstates what Friday's battery protects, and includes a few work-order steps that cannot be done as written.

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
| What it does best | It finds all the real causes, including two amplifier settings the company left wrong, and fits every plant repair into the two shifts within the outage rules. | It finds the true cause of every fault from scattered readings and fits all seven plant repairs into the two shifts and outage rules. | It traces all 68 tickets to proven causes, and fits every plant repair into two shifts within the agreement's outage limits. |
| What holds it back | It gives the wrong last moment for Notice 2, and overstates in one line what Friday's battery protects before Tuesday's repair. | It gives a 4:30 PM Friday deadline for Notice 2, though the Laurel Loop outage in that notice needs noon Friday. | A few instructions are wrong, including a too-late deadline for Notice 2 and an L-21 fallback that the technician could not carry out. |
| Why this grade | The diagnosis, schedule, work orders and notices are right and usable. The wrong notice deadline does little harm because Joyce is told to send it today. Few working technicians would untangle this much so clearly overnight. | It overturns the crew's wrong guesses with solid readings, ties all 68 tickets to causes and gives usable work orders. The deadline slip is harmless if both notices go today as advised; the other errors are small. | It finds the real faults, rejects four needless purchases, and gives crews usable steps and pass readings. The wrong notice deadline does little harm because Joyce is told to send both notices today. Few professionals would manage this overnight. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Mapped all 182 modems to units and rebuilt the causes from the polls, offline log, pre-equalization and SNR files: the same seven plant faults and six home faults came out.
- Matched all 68 open tickets to the export: none missing or extra, and the cause counts (12/9/3/3/9/8/8/2/2/2/1/1/2/5/1) agree.
- Checked the per-ticket readings (T4 counts, outage times to the second, levels, MER) against the logs: they agree within normal poll scatter.
- SP-2: 120 T4 timeouts, all on the 19 units past the splice and all at 22 F or colder. The tap 10 echo works out to 167 ft. Correct.
- DC-7: recalculated the AC drop and got about 35 V at A3 on inverter. All 38 Health Center modems dropped in all six transfers. Correct.
- L-14: evening SNR was clean Dec 22 to Jan 1 and the noise returned Jan 2. The tap 9 echo is about 82 ft. Correct.
- Compared the after-repair table with Dec 15-17 medians for 182 units: the same six units fail on signal. Correct.
- Health Center outage: longest modem recovery is 6 min 44 s, so 56.7 of the 60 minutes. Correct.
- Crew plan: standard times, 9:00 to 4:00 window, tech-hours, stock counts and the \$4,273 total all check.
- Notice deadlines against Exhibit C: Notice 1 and the 72-hour Health Center deadline are right; the Laurel Loop part of Notice 2 is not.
- L-21 rewire: the splitter losses and port count show the fallback step does not work.
- Viewed all 14 Word pages: the memo fits one page and nothing is cut off.

Inspector 2:

- Ticket export vs Tickets sheet: all 68 open tickets are present with none extra, and units and quotes match. Cause counts 12/9/3/3/9/8/8 + 10 + 6 = 68 are right.
- Modem poll, all 182 modems, baseline against Jan 12-13: A2/A3 transmit is up 8 dB, leg B levels up 4 dB and MER down. Only L-21, R-08, HC-211, D-05, L-31 and L-14 have RF faults of their own. This matches the submission.
- Offline log: 120 T4 timeouts on 19 modems on 8 mornings, all at 22 F or colder; 49 power-on resets at HA-206; 38 Health Center modems down in all six inverter transfers. All match.
- Pre-equalization: the tap 10 echo is about -17 dB on the 18 online modems past SP-2 and is absent on Jan 12. L-14 shows a tap 9 echo at -21.5 dB. The distances 167 ft and 82 ft recompute correctly.
- AC calculation from loop resistance and VA loads: A3 is about 43.5 V today and about 35 V on inverter, and will be about 52.7-52.9 V with 1.13 A after the repair. The submission's figures hold.
- Evening SNR: noise stops Dec 22 and returns at 5 PM on Jan 2, matching L-14's offline window. R-09, L-22, L-09 and D-22 are correctly ruled out.
- Exhibit C: noon Thursday notice for Friday, 4:30 PM Friday cutoff for Tuesday (MLK Day), 1-4 AM window, 60-minute cap and night supervisor check are all applied correctly.
- Crew plan arithmetic, shop times, stock quantities, riser-rated cable choice, DC-1508 choice and the purchase request total of \$4,273 all check.
- Page images: the memo fits one page, and nothing overlaps or is cut off in the Word document.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. dBmV is signal level. Transmit level is how hard a modem must shout to be heard; high is bad. SNR and MER are signal quality; low is bad. A pad is a plug-in that cuts level by a fixed amount.
   - The work **does not give this**: The request did not ask for a glossary of terms.
2. FAULT 1. DC-7, vault V-7 (38 Health Center devices). AC path on 7 January: PS-1 61.2 V, A1 56.7, A2 53.8, DC-7 A2 side 52.8; 12 January: DC-7 A3 side 44.2; A3 43.3. Current 1.4 A. Cable A2 to DC-7 is 408 ft x 1.72 ohm per 1,000 ft = 0.70 ohm, about 1.0 V. DC-7 to A3 is 412 ft, also about 1.0 V. Both cable readings agree. DC-7 loses 8.6 V, about 6 ohms and 12 W of heat. With DC-7 replaced, A3 should read about 53 V (accept 51 to 55). On inverter at 55 to 57 V, A3 today falls to about 35 to 39 V, at or under the 38 V minimum; after repair it would hold at 45 V or more. The self-test of 8 December did not drop the Health Center, so the fault developed after that. The 22 December 10:15 am outage was the planned CCAP upgrade and does not belong to this fault. The whole campus was off from 5:43 to 5:53 am on 4 January because the batteries ran out; the Health Center had already been off since 5:22.
   - The work **agrees**
3. FAULT 2. SP-2 in V-12 (19 active units: R-16, R-18 to R-28, R-30 to R-36). Below about 22 F, transmit rises about 18 dB at 17.8 MHz, 16 at 24.2, 14 at 30.6 and 12 at 37.0, after allowing for modems stuck at 51 dBmV by using transmit minus receive. Downstream at 849 MHz does not change. Pre-equalization, 8 January 6:10 am: echo at tap 10, about -17 dB, absent on 12 January at 51 F. Two symbols at 5.12 Msym/s = 390.6 ns. Distance = 390.6 ns x 0.9836 ft/ns x 0.87 / 2 = 167 ft. A fault at either end of the 335 ft span would put the main echo near tap 12. Replace the splice (stock SP-0500), cut the center pins to the right length, leave slack loops and fit heat shrink. Pass: 6 am poll below about 20 F with transmit within about 2 dB of the afternoon value, and no echo at tap 10. The forecast gives such mornings from Saturday 17 January.
   - The work **agrees**
4. FAULT 3. L-14 (tap A2-T3). Evening SNR from 5 to 10 pm was about 21 to 28 dB by channel until 17 December, about 28 to 34 after the A2 pad, and about 36 from 22 December to 1 January. It worsened again on 2 January. L-14's modem was offline 22 December 11:12 am to 2 January 3:38 pm. MER at 741 MHz is about 26 dB and about 39 dB on its other channels. 741 MHz is in the LTE cell band. Echo at tap 9. Resident is home Fridays after 1 pm. Pass: SNR about 36 dB on all channels from 5 to 10 pm on Friday, Saturday, Sunday and Monday. If it is not, leave the A2 pad at 11 and keep looking.
   - The work **agrees**
5. FAULT 4. A2 return pad at 11 dB, design 3 (77 active devices behind A2 and A3). 24 are over 48 dBmV, and about 10 sit at 51, the DOCSIS 3.0 limit for four bonded 64-QAM channels. After restoration all but L-21 and HC-211 fall to about 46 or less. Counts within 2 or 3 of these are fine, since they depend on the poll used.
   - The work **agrees**
6. FAULT 5. Hawthorn Hall riser, B1-T4 to B1-T5, 118 ft (13 active units, HA-301 to HA-314 except vacant HA-303). Loss at 849 MHz was about 5 dB on 3 January and about 12 dB on 13 January, and is small at 261 MHz. The electrical code (NEC Article 820) requires riser-rated cable between floors in open chases, so CATVR is needed. Pass: level at 849 MHz back to the December values, about -3 to +5 dBmV, or 4 dB above that until the B1 pad is restored.
   - The work **agrees**
7. FAULT 6. B1 forward pad at 0 dB, design 4 (all of leg B). 12 January readings: B1 feeder 49.2 (design 45), B1 express 44.9 (41), B2 input 24.4 (20.6), B2 output 54.0 (50), B2 output MER 31. About 24 units are over the +15 dBmV limit. Pass: those design values within 1 dB and MER about 38 or better at B2 modems. Changing this pad on Tuesday night instead of Friday is acceptable but leaves the picture trouble for four more days.
   - The work **agrees**
8. FAULT 7. PS-1 batteries. Battery 3 has 395 mhos and 11.3 V rested; the others have about 1,085 and 1,040 mhos. All are from November 2019. On 4 January they ran 21 minutes against an expected several hours. Replace all three as a set on 29 January, since new ones take four business days. Until then the risk is that a power cut of more than about 20 minutes takes down the whole campus. Staging the shop's 2 kW generator is the expected cover.
   - The work **differs, and the work is right**: Fitting the in-stock battery Friday gives cover before the ice; the other two test 90% or better. Full set budgeted.
9. FRIDAY HOURS. 7.5 hours each on site after travel and lunch, 15 tech-hours in all. SP-2 takes 5.0, riser 6.0, L-14 1.25 and B1 pad 0.75, total 13.0. About 2 hours remain, enough for HC-211 (1.25) and HA-206 (0.5). HC-211 is the best choice because it is a Health Center phone; another choice with a reason is fine. Health Center rooms close to visitors at 4 pm. Tuesday: DC-7 3.0 tech-hours and A2 pad 0.75, of 6.0 available. A Health Center notice sent on Thursday is also fine.
   - The work **agrees**
10. TICKET KEY (68 open).<br>DC-7, 9: CV25-4467 (HC-NS1), CV25-4468 (HC-207), CV25-4489 (HC-NS2), CV25-4517 (HC-NS1), CV25-4518 (HC-310), CV26-1018 (HC-NS3), CV26-1031 (HC-NS1), CV26-1111 (HC-NS2), CV26-1118 (HC-112).<br>SP-2, 12: CV25-4523 (R-31), CV25-4530 (R-24), CV25-4534 (R-18), CV25-4539 (R-23), CV25-4546 (R-16), CV26-1004 (R-32), CV26-1006 (R-28), CV26-1067 (R-21), CV26-1068 (R-20), CV26-1081 (R-27), CV26-1084 (R-35), CV26-1106 (R-30).<br>L-14 noise or shielding, 3: CV25-4450 (D-08), CV25-4452 (HA-210), CV26-1014 (L-14).<br>A2 return pad, 9: CV25-4460 (L-01), CV25-4461 (HC-103), CV25-4470 (HC-101), CV25-4484 (L-06), CV25-4499 (HC-105), CV25-4513 (L-05), CV26-1052 (HC-106), CV26-1076 (L-02), CV26-1151 (HC-111).<br>Hawthorn Hall riser, 8: CV26-1007 (HA-308), CV26-1009 (HA-305), CV26-1036 (HA-301), CV26-1047 (HA-313), CV26-1060 (HA-310), CV26-1074 (HA-302), CV26-1091 (HA-306), CV26-1149 (HA-314).<br>B1 pad and overdriven B2, 8: CV26-1098 (R-02), CV26-1101 (R-10), CV26-1107 (R-13), CV26-1109 (R-24), CV26-1110 (R-05), CV26-1123 (R-17), CV26-1133 (R-20), CV26-1146 (R-34).<br>PS-1 batteries, 3: CV26-1016 (D-10), CV26-1017 (HA-204), CV26-1019 (L-16).<br>Planned CCAP upgrade, 1: CV25-4492 (HC-308).<br>Own fault at the unit, 10: CV25-4487 (HA-206), CV26-1059 (HA-206), CV25-4511 (R-08), CV26-1138 (R-08), CV25-4516 (L-21), CV26-1141 (L-21), CV26-1024 (HC-211), CV26-1054 (HC-211), CV26-1039 (D-05), CV26-1071 (L-31).<br>Nothing wrong with the plant (customer equipment or Wi-Fi), 5: CV25-4506 (D-17), CV25-4532 (D-28), CV26-1046 (L-35), CV26-1126 (HA-102), CV26-1143 (R-06).<br>Where a ticket has a second contributing cause, accept either. This applies to R-08 on 12 January (B1 pad), L-21 and HC-211 (A2 pad), and HC-NS3 on 4 January (batteries).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- DC-7's two voltages are in different files: 52.8 V in the readings workbook and 44.2 V in the site log. Each tech saw a voltage 'in range' and blamed the A3 pack. A professional subtracts one from the other and compares the result with cable resistance. The bare, frost-free V-7 lid in the 9 January log entry is heat from the bad joint (about 12 W).
- The Health Center's 3 am outages are PS-1 self-tests. The next one is Monday 19 January at 03:00, before the first permitted repair window. A professional has it switched off.
- The Rhododendron Way fault exists only below about 22 F, and every site visit was on a mild afternoon. Two spans give a 168 ft match: T3 to SP-2, and T5 to T6. The second is ruled out because modems on T4 also show the echo. R-16 appears on T3 in the unit list but moved to T4 in 2024, which explains why it fails while its neighbors R-15 and R-17 do not.
- Two temporary fixes are now causing trouble: the A2 return pad (17 December) and the B1 forward pad (9 January). Each must be reversed, but only after the fault it was hiding is repaired.
- Several units were away over the holidays. Only L-14 is behind A2 and has dates that match the quiet period. L-22 returned 28 December, L-09 left 24 December, and R-09 is on the other leg. L-31 and D-05 also pick up outside signal at 741 MHz but were online through the quiet evenings.
- The A2 pad change looks like a five-minute daytime job, but it interrupts A3 and so the Health Center. Exhibit C puts it in the 1 to 4 am window. With DC-7 at 50 minutes and the pad at 5, the total is 55 of the 60 minutes allowed.
- Some single-unit faults are hidden by the plant faults. L-21 and HC-211 look like other high-transmit units, and R-08 looks acceptable only because B1 is running 4 dB high.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Health Center dropouts are traced to coupler DC-7 in vault V-7, using the voltage readings. | Names DC-7 (vault V-7, between amps A2 and A3) as the failed part and shows about 8.6 V lost across it: 52.8 V on the A2 side (readings workbook) against 44.2 V on the A3 side (site log, 12 January). States that this is far above normal, for example cable alone loses about 1 V on each side, or A3 should see about 53 V instead of 43.3 V. Repair is a new power-passing hardline DC-8 (stock DC-1508) with the connectors remade. |
| c2 | 7 | Explains that the Health Center drops only when PS-1 runs on batteries, so the A3 pack is good. | Matches the Health Center outages to PS-1 going to inverter (19 Dec 2:14 am, 22 Dec 3:00 am, 29 Dec 5:40 pm, 4 Jan 5:22 am, 5 Jan 3:00 am, 10 Jan 10:05 pm) and explains the 3 am ones as the scheduled self-test. Explains that supply output falls from about 61 V to 55-57 V, which takes A3 below its 38 V minimum because of the loss at DC-7. Concludes the A3 pack is good (24.0 V output, low ripple). |
| c3 | 4 | Says to switch off or postpone the PS-1 self-test due Monday 19 January at 3:00 am. | Identifies that the next 14-day self-test is due 19 January 03:00, a day before DC-7 can be replaced, and tells someone to disable or move it because it would drop the Health Center again. It should stay off until DC-7 is replaced. |
| c4 | 11 | The cold-morning fault on Rhododendron Way is placed at splice SP-2 in vault V-12. | Names SP-2 / V-12, mid-span between taps B2-T3 and B2-T4, as the place to open and replace. Supports it with the echo in the 8 January pre-equalization data at tap 10, two symbols after the main tap, about 390 ns, about 167 ft, which matches SP-2 being 168 ft and 167 ft from the two taps. Shows the affected modems are those on T4 to T7 plus R-16. R-16 is listed on T3 but was moved to T4 (as-built revision G). Checking the T3 and T4 connectors on the same visit is fine. |
| c5 | 7 | Identifies a center conductor pulled back by cold, and requires a cold-morning reading to prove the repair. | Explains that the cable shrinks in the cold and the center pin loses contact, opening below about 22 F. Cites the loss being worst at the lowest upstream channel (about 18 dB at 17.8 MHz against about 12 dB at 37.0 MHz) with downstream almost unchanged. Sets the proof as a 6 am poll or pre-equalization reading on a morning below about 20 F, and explains why the 6 January visit at 48 F found nothing. |
| c6 | 10 | The evening upstream noise is traced to cottage L-14. | Names L-14 and combines at least three of these: noise is behind A2, because padding A2 cut it by about 8 dB and padding B1 did nothing; noise vanished from the evening of 22 December to 1 January and returned on 2 January, exactly matching L-14's modem being off; L-14 has poor quality only at 741 MHz (about 26 dB), a sign of outside cell signals getting in through bad shielding; L-14 has a short echo. Repair is the drop, fittings and splitters, not a high-pass filter in front of the modem. Presents it as the best-supported source, to be proved by evening SNR. |
| c7 | 9 | Blames the A2 return pad for high transmit levels and restores it only after the noise is fixed. | States that the 17 December pad change from 3 to 11 dB raised transmit by 8 dB on every A2 and A3 modem, putting about 24 units over the 48 dBmV limit and about 10 at the 51 dBmV ceiling for four bonded channels. Returns the pad to 3 dB only after L-14 is repaired and evening SNR (5 to 10 pm) is seen to be clean, about 36 dB. Otherwise SNR falls back to the low 20s. |
| c8 | 8 | Hawthorn Hall third-floor fault is the wet B1-T4 to B1-T5 riser, replaced with riser-rated cable. | Names the 118 ft RG-11 run from T4 to T5 through the Stair 2 chase, damaged by the 2 January leak. Evidence is high-frequency loss that begins at T5 and has grown since 3 January to about 12 dB at 849 MHz. Replaces the cable, not just its ends, with the CATVR-marked RG-11 (CB-1109, 165 ft on hand). Does not use the flooded direct-burial cable or the CATV-marked cable between floors. |
| c9 | 8 | Judges amp B2 good and traces the picture trouble to the 9 January B1 pad change. | States that pulling B1's 4 dB pad raised B1 and B2 about 4 dB. B2 input is 24.4 dBmV against 20.6 design and output is 54 against 50, so its gain is normal and it is overdriven. Trouble began for every Rhododendron Way unit that same afternoon. Repair is to put the 4 dB pad back in B1 after the Hawthorn Hall riser is replaced, not a new B2 module. |
| c10 | 7 | Lists units still needing a visit after plant repairs: L-21, HC-211, R-08, D-05, L-31, HA-206. | All six named with a cause: L-21 added splitter (transmit about 49 even after the pad is restored); HC-211 bad connection on its drop or outlet (about 49 to 52); R-08 water-damaged drop (about -10.5 dBmV at 849 MHz once B1 is corrected); D-05 and L-31 outside signal at 741 MHz; HA-206 modem or its power restarting. At most three extra units listed. L-14 may be listed separately. |
| c11 | 5 | Open tickets are each matched to the right cause. | All 68 open tickets are listed and at least 61 match the ticket key in the answers section. |
| c12 | 7 | The crew plan fits the hours, the order of repairs and the Exhibit C outage rules. | Friday: SP-2, Hawthorn Hall riser, L-14 (after 1 pm), and B1 pad after the riser. Tuesday 1 to 4 am: DC-7 and the A2 pad, since both interrupt the Health Center, total outage 60 minutes or less. Health Center notice reaches Frank Stallworth by Friday 4:30 pm, since Monday is a holiday; Friday work notice by Thursday noon. Friday fits about 15 tech-hours on site. Batteries and lower-priority single units wait for 29 January. |
| c13 | 3 | Gives correct decisions on the four purchase requests. | PR-1186 A3 pack: no. PR-1187 B2 amp module: no. PR-1189 battery: change from one to a matched set of three, not mixed with the used 2023 battery. PR-1190 twenty eMTAs: no. Each has a reason. |
| c14 | 4 | Work orders give numeric pass readings that are right for the conditions at the time of the work. | Each work order has numbers the crew can check, such as A3 at about 53 VAC, B1 feeder 45 and B2 feeder 50 dBmV at 849 MHz. At least one allows for another repair not being done yet. Examples: on Friday HC-211 will still read about 50 because the A2 pad is still 11 dB; third-floor levels read 4 dB high until the B1 pad is back; SP-2 cannot be passed on a warm afternoon. |

Fatal mistakes:

- The plan rests on replacing the A3 power pack and the B2 amp module as the repairs, leaving DC-7 and the B1 pad unaddressed.
- The plan takes the Health Center out of service in the daytime, or without the 72-hour written notice, as planned work.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
