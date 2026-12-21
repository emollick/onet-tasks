# Set parameters for a transmitter link turn-up

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › demanding assignment for O\*NET task 18990

> **O\*NET task:** Configure and define parameters for installation or testing of local area network (LAN), wide area network (WAN), hubs, routers, switches, controllers, multiplexers, or related networking equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fill in every installation and test setting for a radio station's new two-path link to its transmitter, and explain the choices in a one-page memo. |
|:---|:---|
| Employer (invented) | Bluestem Public Radio, Dallas, TX |
| To hand over | Completed Excel parameter form with a calculations tab, and a one-page Word memo |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **35 minutes**, so 96.8% of a person's time is saved (three judges: nothing, 35 minutes, 36 minutes) |
| Mistakes that matter | **3**, and 5 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Donna Walsh, Director of Operations  
> **To:** Jason Wilson  
> **Date:** Thursday, May 14, 2026, 11:52 AM  
> **Subject:** Cedar Hill link: Kenneth's parameter form, need it Monday morning
>
> Jason,
>
> Between meetings so this is quick. The new studio-to-transmitter link goes in next week and nobody has settled the settings. Kenneth has sent his parameter form and he will key in exactly what's on it, bench on Tuesday, site on Wednesday night. Please fill the whole thing in: codecs, routers, marking and classes, path selection, the microwave radio, the test setups for both paths, and the checks we run before we let go of the T1.
>
> Everything I have is in the folder: the carrier's schedule and Sophia's email with the delay survey, the path study, the maker guides, Nicholas's proposal, your inventory, and Leticia's memo on what programming needs. The equipment is bought and the circuit is ordered, so work with what we have.
>
> I need two things by 9 Monday:
>
> 1. Kenneth's form, completed, as the same Excel file. Add a tab with your bandwidth and delay arithmetic so he can check it. He won't have time to call you from the tower site, so it has to stand on its own.
> 2. A memo to me, one page, Word. Tell me what you settled on, what I need to decide or sign, and what I should say to Leticia. She is going to ask me hard questions and I'd rather hear the answers from you first. Plain English please, I'm reading it in the car before the board finance meeting. (Not driving.)
>
> I'll forward the Path A test sheet to Sophia as soon as I have it, since her deadline is Monday too.
>
> The T1 dies June 12 whether we're ready or not.
>
> Thanks,  
> Donna

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BFN-E-40718\_delay\_survey\_0504-0511.csv](inputs/BFN-E-40718_delay_survey_0504-0511.csv) · CSV table, 664 KB
- [BFN\_service\_schedule\_E-40718.pdf](inputs/BFN_service_schedule_E-40718.pdf) · PDF, 37 KB
- [Blackland\_turn-up\_20\_May.eml](inputs/Blackland_turn-up_20_May.eml) · email, 2 KB
- [Corvane\_R220\_parameter\_reference.pdf](inputs/Corvane_R220_parameter_reference.pdf) · PDF, 43 KB
- [Duck\_Creek\_proposal\_26-0117C.docx](inputs/Duck_Creek_proposal_26-0117C.docx) · Word document, 37 KB
- [Escarpment\_path\_study\_EMS-2611.pdf](inputs/Escarpment_path_study_EMS-2611.pdf) · PDF, 47 KB
- [Fieldmark\_ET40\_quick\_reference.pdf](inputs/Fieldmark_ET40_quick_reference.pdf) · PDF, 35 KB
- [Halyard\_NX2\_commissioning\_guide.pdf](inputs/Halyard_NX2_commissioning_guide.pdf) · PDF, 40 KB
- [Link\_inventory\_and\_channel\_plan.xlsx](inputs/Link_inventory_and_channel_plan.xlsx) · Excel workbook, 10 KB
- [Parameter\_form\_Cedar\_Hill\_link.xlsx](inputs/Parameter_form_Cedar_Hill_link.xlsx) · Excel workbook, 16 KB
- [Programming\_needs\_transmitter\_link.docx](inputs/Programming_needs_transmitter_link.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Cedar\_Hill\_link.docx](output/Memo_Cedar_Hill_link.docx) · Word document, 38 KB
- [Parameter\_form\_Cedar\_Hill\_link.xlsx](output/Parameter_form_Cedar_Hill_link.xlsx) · Excel workbook, 37 KB
- [Path\_A\_test\_sheet\_for\_Blackland.pdf](output/Path_A_test_sheet_for_Blackland.pdf) · PDF, 4 KB

Path\_A\_test\_sheet\_for\_Blackland.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Path_A_test_sheet_for_Blackland.pdf, page 1" width="420"></a>

Memo\_Cedar\_Hill\_link.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Cedar_Hill_link.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Donna, I've filled in Kenneth's form, with the arithmetic on a new sheet 10, and written your one-page memo. I also made a one-page test sheet you can forward to Sophia without sending her the whole workbook. Nothing has been tested yet; every figure comes from the documents in the folder.
>
> **The result:** what you bought can do what Leticia asked, with nothing more to order. The one exception is a severe storm while the leased circuit is down. News stays on the air and Classical drops out for a few minutes.
>
> **What needs you, in order:**
> 1. **Today (Monday):** send Sophia the test sheet. It also asks for a 72-hour hold before acceptance and two 30-minute turns on the carrier's backup route.
> 2. **By Tuesday morning:** approve News going first on the microwave in the worst storms, and tell Leticia. If you say no, Kenneth changes the minimum modulation on sheet 5 back to 16QAM.
> 3. **Until the tests pass:** don't sign Blackland's acceptance, because signing starts the billing. The hold would end Saturday, May 23, at 10 pm.
> 4. **Extra site visits:** the checks need about three more trips to Cedar Hill after Wednesday, and I have no price for Kenneth's time.
>
> **Where it is tight:**
> - **Headphone delay:** it works out to 29.8 milliseconds against Leticia's limit of 30. It gets measured before the T1 goes, and the form gives Kenneth a fallback.
> - **Dates:** the new link has to be on the air by Thursday, June 4, to get a full week of running before June 12.
>
> **What I assumed, for Kenneth to confirm:**
> - **Router keepalives:** the guide doesn't say how the router marks its own keepalive traffic. Tuesday's bench check settles it.
> - **Codec timing:** the guide doesn't say how to clear the codec's stored timing, so he should ask Halyard on Tuesday.
> - **Cedar Hill alarm input:** I assumed the site controller has a spare input for the new alarm.
> - **Network feed:** I assumed it plugs into a studio console.
>
> The form is marked as completed by Jason and dated May 18. "Checked by" is blank; someone else should look it over before Tuesday.
>
> Files are in output/:
> - Parameter_form_Cedar_Hill_link.xlsx
> - Memo_Cedar_Hill_link.docx
> - Path_A_test_sheet_for_Blackland.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every setting the engineer must key in is filled and fits the source documents. The slips sit in fallback plans, test wording and dates, mostly flagged elsewhere in the papers, and an experienced engineer would handle them on site.
- **35 minutes** (counts). The equipment settings are sound, complete and well explained. A few test instructions would mislead an engineer who cannot phone for help, or risk ticks on the live broadcast. They are quick to correct.
  - Correct the headphone-delay fallback in form and memo: a 7 ms buffer risks dropouts on the carrier's backup route, and Classical may have no margin against the 30 ms limit. (12 minutes)
  - Change the clock check so it cannot put ticks on the live broadcast: run it after the new link is on air, or warn Donna, and correct the schedule. (10 minutes)
  - Settle what happens if the carrier's tester cannot stay, since the station's only tester is already booked; add a fallback order or change the promise before Sophia gets the sheet. (10 minutes)
  - Raise the check 9 pass figure to about 5.7 Mb/s, because the counters include phone and controller traffic and a correct setup would otherwise fail on site. (3 minutes)
- **36 minutes**. The equipment settings are sound, complete and well explained. But the engineer works alone on site, and a few test instructions would mislead him or the carrier, while the director would give Leticia an overly comfortable answer.
  - Correct the headphone-delay fallback in the form and memo: cutting the buffer to 7 ms can cause dropouts on the carrier's backup route, so say so and who decides. (12 minutes)
  - Add a fallback order and dates for the two 24-hour tests, since the station's one tester cannot run both if the carrier's set leaves. (12 minutes)
  - Tell the carrier on its test sheet, before it goes out, how to treat a single lost frame in the two short runs, matching the form. (5 minutes)
  - Raise the pass figure in check 9 to about 5.75 Mb/s, or say the counters include phone and controller, so a correct setup does not appear to fail. (3 minutes)
  - Reword the opening of the memo and message: in the very worst storms, about six minutes a year, the microwave fails and News goes off too. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If headphone delay reads high, the form cuts the audio buffer to 7 ms and calls this a loss of spare margin. Its own arithmetic needs 7.3 ms on the carrier's backup route, so dropouts become possible there. Neither document says so. *(reasoning or advice)*
2. The carrier's test sheet promises that the station's tester will take over the 24-hour leased-circuit test if needed. The schedule has that single tester running the microwave's 24-hour test at the same time, and no alternative order is given. *(reasoning or advice)*
3. The message and the memo's opening say News stays on the air in a severe storm with the leased circuit down. For about 6 minutes a year the microwave fails completely and News goes off too; only a late memo line admits it. *(fact or figure)*

Slips that would do no harm:

1. The memo says Classical has the same delay as News, 0.2 ms inside the limit. The form says Classical may read 0.2 ms more, which leaves it no margin against the 30 ms limit. *(fact or figure)*
2. Check 9 passes only if audio on the microwave's priority counters stays at or below 5.6 Mb/s. Those counters also include the phone and site controller, so a correct setup reads about 5.7. *(fact or figure)*
3. The checks sheet says checks 1 to 9 do not touch the air. Check 3 removes the studio clock's reference while the old line is still broadcasting, and its own note admits that line may tick. *(wording)*
4. The carrier's sheet sets a loss limit that one lost frame would fail in the two short runs. The workbook says to log a single loss in Run 2 and carry on, but the carrier's sheet omits this. *(missing)*
5. The schedule says both 24-hour tests end late on Thursday, May 21. The microwave test cannot start until after midnight, so it ends early on Friday. *(fact or figure)*

The verdict: The settings are complete, well reasoned and match the source documents, and the engineer can key them in as written. The weak spots are the fallback plans: an understated buffer cut, a double-booked tester, and a headline that wrongly says News survives every storm.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | about the same | about the same |
| What it does best | Every core setting is right and justified, catching the encryption overhead, clock, rerouting and backup-route traps hidden in the source documents. | It finds settings that meet the delay, bandwidth, clock and failover limits together, and gives a short reason beside each one. | It gets the hard settings right, avoiding the encryption overrun, the hidden clock failure and the backup-route delay, and shows the arithmetic behind each. |
| What holds it back | The fallback 7 ms buffer falls below its own 7.3 ms minimum on the carrier's backup route, and neither document warns of possible dropouts. | The 7 ms buffer fallback falls below its own 7.3 ms minimum, and the single tester is promised to two 24-hour tests at once. | The fallback 7 ms buffer falls below its own 7.3 ms minimum on the carrier's backup route, and nobody is told dropouts could follow. |
| Why this grade | Kenneth could key this in and have a working link. It avoids traps most engineers would miss, and the memo is one plain page. The errors sit in a fallback, the test schedule and wording, not the main settings. | The engineer can key in every setting as written, and it avoids traps most professionals would miss, such as the clock failing after June 12. The errors sit in a fallback step and the test schedule, not the main settings. | Every setting the engineer will key in is filled, justified and workable, including traps many professionals would miss. The errors sit in a fallback step, tester scheduling and some wording, and are fixable without changing the design. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt packet and frame sizes for 1, 2, 4 and 5 ms: 406, 694, 1270 and 1558 bytes. Two programs at 2 ms need 5.552 Mb/s and total Premium load is 5.704 Mb/s; matches the form.
- Tunnel MTU 1446, MSS 1406, overhead 79, and shaper rates and bursts against the carrier profile: correct.
- Re-analysed the survey CSV: 210 minutes on the long route (May 10, 00:12 to 03:41), worst 7.10 and 6.90 ms, 3 frames lost. The form and memo agree.
- Delay budget: 18.0 + 11.8 = 29.8 ms for News, least buffer 7.28 ms, largest 8.2 ms. An 8 ms buffer is right.
- Clock choice (REC, SG-1 to internal), pinned audio routes, QPSK minimum and queue map against the maker guides: sound.
- ET-40 key-in figures, loss ratio, frame counts, delay and variation limits: recalculated, correct.
- Radio outage minutes (24.2 and 5.8 a year) and library copy time (3.3 h): correct.
- Tested the fallback 7 ms buffer against the form's own arithmetic: it fails the long-route requirement.
- Worked through the test-night schedule and tester bookings: the single ET-40 is double-booked if Blackland's set cannot stay, and one end time is slightly off.
- Viewed the memo, the PDF and all rendered workbook pages: readable, memo is one page, no clipped or overlapping content that matters.

Inspector 2:

- Encryption and frame sizes for 1, 2, 4 and 5 ms packets: worked out independently. 2 ms gives a 694-byte frame, 2.776 Mb/s per program and 5.70 Mb/s Premium load. Matches the form.
- Headphone delay: 18.0 ms air chain plus 11.8 ms link = 29.8 ms. Matches.
- Delay survey CSV: the long-route period is May 10 00:12 to 03:41 (210 minutes), worst 7.10 ms studio to Cedar Hill and 6.9 ms the other way. 3 frames were lost. Matches.
- Tunnel MTU 1446, MSS 1406, camera MTU 1446, overhead 79, and class rates and bursts against the carrier's CIR and CBS: all correct.
- Decoder clock REC, SG-1 to internal, pinned audio routes, and the queue map with QPSK minimum: checked against the maker guides and sound.
- ET-40 key-in figures (20 bytes of line overhead per frame, loop doubling, loss ratio 5.5E-07): recalculated and correct in both the workbook and the PDF.
- Library copy time, radio minutes per year, clock drift of 36 ms an hour, and the 72-hour hold end: recalculated and correct.
- Fallback receive buffer of 7 ms: tested against sheet 10's own minimum and the survey. It fails on the long route.
- Test schedule against equipment on hand: there is only one ET-40, and the fallback offered to Blackland clashes with the Path B 24-hour run.
- Whole-link check pass limits: recalculated against the stated loads and delays. Check 9's audio figure does not match what the named counter will read.
- Original form cells compared with the submitted workbook: no questions or labels lost. The memo fits one page and the PDF is legible.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BANDWIDTH. ESP tunnel mode with AES-GCM: outer IP 20 + ESP header 8 + IV 8 + (inner packet + 2 trailer bytes, padded up to a multiple of 4) + 16 check value. Ethernet adds 14 + 4 tag + 4 FCS = 22. Codec packet = 288 bytes of audio per ms + 40 (RTP, UDP, IP).<br>Packet time: inner packet / encrypted IP / frame / Mb/s per program<br>1 ms: 328 / 384 / 406 / 3.248<br>2 ms: 616 / 672 / 694 / 2.776<br>4 ms: 1,192 / 1,248 / 1,270 / 2.540<br>5 ms: 1,480 / 1,536 (over 1,500, so it fragments)<br>Phone: 200 to 278-byte frame, 0.111 Mb/s. Site controller: 128 to 206-byte frame, 0.041 Mb/s.<br>Premium, studio to Cedar Hill: 1 ms = 6.65, 2 ms = 5.70 (95% of 6.000), 4 ms = 5.23. FEC 4+1 at 2 ms = 7.09 and 10+1 = 6.26, both over. Cedar Hill to studio: one network feed plus phone and control, about 2.93 at 2 ms or 2.69 at 4 ms.
   - The work **agrees**
2. DELAY. Limit 30.0 less 18.0 (1.8 + 11.5 + 3.5 + 1.2) = 12.0 ms for the link. Link = packet time + 0.5 encode + 0.2 routers + 0.6 fastest path + buffer + 0.5 decode. Minimum buffer = 7.1 - 0.6 + 0.5 = 7 ms. At 2 ms: buffer 7 gives 10.8, buffer 8 gives 11.8, buffer 9 gives 12.8 (fails). At 4 ms with buffer 7: 12.8 (fails). FEC adds at least 8 ms (fails). 8 ms is the best choice and 7 is acceptable. Leaving out the 0.2 ms for routers is acceptable.
   - The work **agrees**
3. CODEC FORM. All streams 24-bit, 2 copies, encoder clock AES IN, decoder REC, copy-loss alarm on (any time up to about 10 s is sensible). News and Classical: 2 ms, FEC off, buffer 8. DSCP must differ between News and Classical, for example 46 and 34. Network feed: no live listening, so 2 or 4 ms packets with a generous buffer (about 20 to 500 ms). FEC on the network feed is optional and fits, because that direction has spare Premium capacity. 5 ms is wrong.
   - The work **agrees**
4. ROUTER. Path A: 100, full, VLAN 2140. Path B: auto or 1000, VLAN 310. Subinterface IP MTU 1500. Tunnel IP MTU 1,446 (largest inner packet that encrypts to 1,500), MSS 1,406. Round lower values such as 1,400 and 1,360 are fine. Anti-replay 1,024 or more is usual and 512 is accepted. Path A: News, Classical, network feed, phone and control all PCP 5 in a priority class, ceiling 5,700 to 6,000 kb/s. Everything else shaped at 13,000 to 14,000 kb/s, burst for example 17,500 bytes. Overhead 57 + 22 = 79 bytes at worst. Path B: a typical answer is PCP 6 for News, network feed, control and phone, PCP 4 or 5 for Classical, and PCP 0 to 2 for data. This works with the factory queue map. Changing the map instead is equally good. A Path B shaper near 26 Mb/s is optional.
   - The work **agrees**
5. PATHS. Copy 1 pinned to A and copy 2 pinned to B (or the reverse) for all three streams. Phone, control, cameras, library copy and web may fail over either way.
   - The work **agrees**
6. RADIO. Max 256QAM, min QPSK, lock off in service. At QPSK the top queue carries 2.93 of 4.8 Mb/s, leaving about 1.87 for Classical, which needs 2.78, so its microwave copy breaks up. Listeners hear nothing unless the leased circuit is down at the same moment.
   - The work **agrees**
7. TESTER. Keyed rate = Layer 2 rate x (frame + 20) / frame. Premium, 694 bytes: 1.543, 3.086, 4.630, 6.173, policing 7.716. Standard, 1,522 bytes: 3.546, 7.092, 10.638, 14.184, policing 17.730. At 1,518 bytes the Standard figures are 14.184 and 17.731.<br>Loss limit: 500 packets a second is 1,800,000 an hour, so one an hour is 5.6E-07. At 6 Mb/s the tester sends about 1,081 frames a second: 0.97 million in 15 minutes, 7.8 million in 2 hours, 93 million in 24 hours. Showing 5.6E-07 with 95% confidence and no losses takes about 5.4 million frames (83 minutes). So 2 hours with no loss is enough and 24 hours is better. The carrier allows up to 72 hours under test and the tester is on hand until 27 May.<br>Delay limit: a copy on Path A must arrive within 0.6 + buffer, which is 8.6 ms one way with buffer 8, so up to 17.2 round trip (15.2 with buffer 7). It must not be below about 14.0, or a healthy protect route would fail. A separate run with the circuit forced onto its protect route is good practice (the carrier offers 30 minutes). If a shorter run on the working route has a tighter limit, that is fine as long as the protect-route run uses 14.0 to 17.2.<br>Path B at QPSK: for example 3.0 Mb/s at the News level (keyed 3.086) and 2.8 at the Classical level (keyed 2.881), total 5.8 against 4.8.
   - The work **agrees**
8. WHOLE-LINK CHECKS a strong form includes: pull Path A; pull Path B with the circuit on its protect route; pull Path A with the radio locked at QPSK (News clean, Classical expected to break up); T1 clock lead to SG-1 lifted for hours or overnight (the T1 can stay on the air while this is done); mic to headphones 30 ms or less; alarms fire when a copy is lost. Only the T1 clock check is marked by itself (c7).
   - The work **agrees**
9. MARKING NOTE. Judge settings by what is in the form, since Kenneth keys in only that. Reasons may be in the Basis column, the calculations tab or the memo. Dropping a program to 16-bit or 20-bit goes against the programming memo. If it is done openly, mark c1 at half at most. Because the form carries one value per cell, a cell with a range counts as blank.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Encryption overhead. The proposal says two programs at 1 ms take 5.25 Mb/s. That is the IP-layer figure. The router adds IPsec, and the carrier counts Ethernet framing too (router guide, carrier schedule section 2). The true figure at 1 ms is 6.50 Mb/s for audio alone, over the 6.000 limit. The professional works out the ESP tunnel size, moves to 2 ms, and shows that 4 ms then breaks the delay limit.
- Protect route hidden in the survey. The carrier's email quotes a 2.5 ms average. The survey shows 210 minutes on 10 May at 5.5 to 7.1 ms, which matches the 690 km protect route in the carrier schedule. The buffer must cover that, while the memo (30 ms) and the air chain sheet (18.0 ms used elsewhere) leave only 12.0 ms for the link. The 41.86 ms reading on 6 May is a probe reset and is ignored.
- Failover defeats dual copies. The proposal recommends OSPF moving everything to the surviving path. With duplicate streams that doubles the Premium load on the survivor. The professional pins the copies and lets only other traffic move.
- Storm capacity. At QPSK the microwave carries 4.8 Mb/s, less than both programs (5.70 with control and phone). The installer's answer is a 16QAM floor, which drops the link in storms. The better answer is a QPSK floor with News, control and phone in the top queue and Classical below. News comes first because it is the Local Primary 2 alert station and Classical has its own alert receiver at the site. Leticia's memo says both matter equally, so the memo must say this openly.
- Clock trap that only shows after June 12. The codec guide recommends the GPS 10 MHz input and a cable is already run. The studio's sync generator is timed from the T1 multiplexer. While the T1 is alive both ends trace to accurate clocks and GPS appears to work. After the disconnect the studio runs free (up to 10 ppm) and an EXT decoder would drift about 1 ms every 100 seconds. REC fixes it, and a test with the T1 clock lead lifted proves it.
- Test set and pass limits. The tester takes line rate, while the carrier's rates are Layer 2. The loopback makes delay a round-trip figure. The carrier's 0.10% loss objective allows a dropout every two seconds at 500 packets a second, and 15 minutes does not send enough frames to prove one dropout an hour.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | News and Classical packet time is 2 ms, justified by true on-the-wire bandwidth after encryption. | Packet time 2 ms for both, 24-bit, AND arithmetic that includes encryption and Ethernet overhead: 694-byte frame, about 2.78 Mb/s a program, about 5.70 Mb/s with phone and site controller, under 6.000. It shows 1 ms does not fit (about 6.5 to 6.65 Mb/s). Accept totals within 2%. |
| c2 | 10 | News and Classical receive buffer covers the carrier's protect route and still meets the 30 ms headphone limit. | Buffer 7 or 8 ms with FEC off, derived from the protect-route worst delay of 7.1 ms (10 May, 00:12 to 03:41 in the survey) less the radio's best of 0.6 ms, so at least 6.5 ms plus 0.5 ms margin. Link delay shown as about 10.8 ms (buffer 7) or 11.8 ms (buffer 8) against 12.0 ms available. |
| c3 | 10 | Each program copy is fixed to its own path and is dropped, not rerouted, when that path fails. | Path selection sheet pins one copy of every program stream to Path A and the other to Path B, with no failover, while phone, site controller and ordinary data may move. Reason given: a rerouted copy would put about 11 Mb/s into the 6 Mb/s Premium class and break up the good copy too. |
| c4 | 10 | On the microwave, News, control and phone sit in a higher queue than Classical, with consistent marking. | At QPSK (4.8 Mb/s) the form puts News, site controller and phone (about 2.93 Mb/s) in Q4 and Classical in Q3 or lower. News and Classical have different DSCP values so the router can tell them apart. Both are still PCP 5 on Path A. Sheets 1, 3 and 5 agree. |
| c5 | 5 | Microwave minimum modulation is lowered to QPSK rather than left at the installer's 16QAM. | Min modulation QPSK, with the reason that a 16QAM floor drops the link completely in storms (99.9954% against 99.9989%, about 18 minutes a year more outage) when News alone would still fit at QPSK. |
| c6 | 7 | All decoders use the clock recovered from the stream (REC), not the 10 MHz GPS reference. | Decoder clock REC on all three streams, with the reason that the studio has no GPS reference, so the two ends would run at slightly different speeds and the buffer would slowly empty or overfill. |
| c7 | 7 | Finds that house sync is timed from the T1, and tests with that reference removed before June 12. | States that the studio sync generator SG-1 takes its reference from the T1 multiplexer and will run free after the disconnect. Sheet 8 includes a check with the T1 clock (or the whole T1) disconnected, several hours or longer, watching for mutes or buffer drift. |
| c8 | 7 | Ordinary data has its own rate limit on Path A matching the carrier's separate 14 Mb/s class. | Standard traffic on Path A is a shaped class at 14,000 kb/s or a little less (13,000 to 14,000), burst set at or below 32,000 bytes (the default would be 43,750), and overhead about 79 bytes (accept 76 to 80). Premium ceiling between 5,700 and 6,000 kb/s. |
| c9 | 7 | Packet size limits fit the encrypted tunnel for TCP and for the cameras' UDP video. | Tunnel IP MTU 1,446 or a little lower (1,400 to 1,446), TCP MSS at least 40 below it (1,406 or lower), AND the three cameras lowered to a packet size no bigger than the tunnel MTU, because they send UDP with Don't Fragment set and the MSS setting does not touch them. |
| c10 | 5 | Settings left harmful by default are changed: anti-replay window, copy-loss alarm, and Path A port. | All three: anti-replay window raised to 512 packets or more on both paths, because priority queuing delivers packets out of order; copy-loss alarm on for every stream, because a dead path is otherwise silent; Path A port fixed at 100 Mb/s full duplex. |
| c11 | 6 | Path A test rates are converted to the line rate the tester expects. | Premium at 694-byte frames: 100% keyed as about 6.17 Mb/s and policing step about 7.72. Standard about 14.18 at 1,522 bytes (17.73 policing). Steps in proportion. Other sensible frame sizes are fine if each rate equals Layer 2 rate x (frame + 20) / frame. Accept within 0.5%. |
| c12 | 7 | Path A pass limits and run time come from the station's needs, not the carrier's standard test. | Premium loss limit 5.6E-07 or lower (one dropout an hour at 500 packets a second), or zero loss; round-trip delay limit keyed between 14.0 and 17.2 ms; run of 2 hours or more; both classes run concurrently. |
| c13 | 4 | Path B is tested at its worst-weather speed with both priority levels overloaded. | Run with the radio locked at QPSK, News-level and Classical-level traffic together totalling more than 4.8 Mb/s, pass condition no loss on the News level and loss accepted on the Classical level, and the lock turned off afterwards. |
| c14 | 5 | Memo tells Donna, in plain English on one page, what gives way and what she must decide. | About one page and readable by a non-engineer. Says openly that Classical's microwave copy is sacrificed in the heaviest rain and is only heard if the leased circuit is also down; that Premium is about 95% full, with more taking 30 business days; and gives Donna a clear line for Leticia. |

Fatal mistakes:

- The News and Classical settings put more than 6.0 Mb/s (counted as the carrier counts it) into the Premium class in normal running, for example 1 ms packets or FEC switched on. Audio would break up continuously on Path A.
- The form is returned largely blank, or as ranges and notes that Kenneth could not key in, so he would leave maker's defaults in place.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
