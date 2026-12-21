# Review eight network and phone change requests

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Telecommunications Engineering Specialists](../README.md) › everyday assignment for O\*NET task 16063

> **O\*NET task:** Review and evaluate requests from engineers, managers, and technicians for system modifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review eight change requests for a three-site health center's network and phones, decide each one, and specify the approved build and schedule. |
|:---|:---|
| Employer (invented) | Tiber Health Network Cooperative, Washington, DC |
| To hand over | Completed change review form (Word document) |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 15) |
| Left for a person after the AI | **11 minutes**, so 98.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 9 minutes, 11 minutes, 11 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lorraine Foster, Director of Operations, Eckington Family Health Center  
> **To:** Mei Reyes, Tiber Health Network Cooperative  
> **Date:** Thursday, October 15, 2026  
> **Subject:** Our change requests for the 24th (eight of them, sorry!)
>
> Hi Mei,
>
> Happy Thursday! Everybody here heard we had the October 24 change window and, well, now there are eight requests. They're all in the one PDF, CR-118 to CR-125. They come from my managers, Dmitri, our two technicians, and one from me about the phone lines. I'm paying for 46 and I really don't think we need them!
>
> Could you go through them and tell us which ones are a yes, which are a no, and which are a yes but done differently? If it's different, please spell out exactly what we're getting, because Jordan and Matthew will be working from it on the night. And if something can't happen on the 24th, tell me when it can.
>
> Melissa said you'd use your usual change review form, so just that, filled in for all eight, as a Word file. One document is perfect. I'll be passing pages around to the people who asked, so a plain reason for each one would be a big help. Winona will want to know about her phones first, I promise you.
>
> Melissa also said your network records for us, the phone traffic file, the Wi-Fi exports, the Deanwood router settings and your review standard are all in the folder with the blank form.
>
> Could I have it by Tuesday the 20th? Matthew has to book the lift, and Ann's x-ray vendor keeps emailing me (me! why me?).
>
> Oh, and Yasmin's evening clinic really does start November 3. The flyers are printed.
>
> Thank you so much,  
> Lorraine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ENG-014-F\_change\_review\_form.docx](inputs/ENG-014-F_change_review_form.docx) · Word document, 38 KB
- [ENG-014\_change\_review\_standard\_rev6.pdf](inputs/ENG-014_change_review_standard_rev6.pdf) · PDF, 6 KB
- [dea-rtr1\_qos\_2026-10-12.txt](inputs/dea-rtr1_qos_2026-10-12.txt) · text, 2 KB
- [eck\_ap\_neighbors\_5ghz.csv](inputs/eck_ap_neighbors_5ghz.csv) · CSV table, 4 KB
- [eck\_ap\_radios\_5ghz.csv](inputs/eck_ap_radios_5ghz.csv) · CSV table, 1 KB
- [eckington\_change\_requests\_118-125.pdf](inputs/eckington_change_requests_118-125.pdf) · PDF, 14 KB
- [eckington\_network\_record.xlsx](inputs/eckington_network_record.xlsx) · Excel workbook, 43 KB
- [sip\_trunk\_hourly\_2026-09-14\_to\_10-09.csv](inputs/sip_trunk_hourly_2026-09-14_to_10-09.csv) · CSV table, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ENG-014-F\_Eckington\_CR-118\_to\_CR-125.docx](output/ENG-014-F_Eckington_CR-118_to_CR-125.docx) · Word document, 51 KB

ENG-014-F\_Eckington\_CR-118\_to\_CR-125.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ENG-014-F_Eckington_CR-118_to_CR-125.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ENG-014-F_Eckington_CR-118_to_CR-125.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Lorraine,
>
> All eight reviews are done on our usual form, in one Word file. Each request has its own page with a plain reason, so you can hand them round. One is a yes, six are a yes but done differently, and one is a no.
>
> | Request | Answer | What you're getting | When |
> |---|---|---|---|
> | CR-118 Winona's phones | Yes, differently | All 12 desks, with the 8841 phone. Twelve 8851s would overload the third-floor switch and its battery backup. | 10/24, live 11/2 |
> | CR-119 Cameras | Yes, differently | All four, moved to a switch that can power them. **Matthew can book the lift.** | 10/24, lift work 6:30 to 8:30 pm |
> | CR-120 Faster Wi-Fi | No | Wi-Fi isn't the likely cause of the freezing. CR-123 fixes the overloaded link that probably is. | We look again 11/2 |
> | CR-121 Deanwood video | Yes, differently | Video gets its own lane. In the voice queue it would break up phone calls. | 10/24 |
> | CR-122 Ann's imaging rooms | Yes, differently | Same setup, new addresses. The vendor's are already used by the Deanwood phones. | 10/24, vendor 11/9 |
> | CR-123 Second-floor link | Yes, differently | A second 1 gig link. The old fiber is too long for Jordan's 10 gig parts. | 10/24 |
> | CR-124 Your phone lines | Yes, differently | **39 lines, not 23.** You already reach 30 at once, and Winona's team adds about 80 calls an hour. | 11/4 |
> | CR-125 Yasmin's evenings | Yes | As asked. | 11/3 |
>
> **What I need from your side**
> - **You, by noon Wednesday 10/21:** tell me if you don't want 39 lines. Otherwise we order them that day.
> - **Winona, by Friday 10/23:**
>   - Try one of her headsets on an 8841.
>   - Send us the Brightwood and Deanwood appointment numbers, and confirm the answering service will redirect them on 11/2. If they have to move between carriers, 11/2 could slip.
>   - Tell us what callers should hear when the line is closed.
> - **Matthew, by noon Friday 10/23:** confirm the cameras have arrived. If they haven't, that job moves to 11/14.
> - **Ann, by Monday 11/2:** send the vendor the address table on her page, along with her own contact details so they stop emailing you.
> - **Yasmin, Monday 11/2 after closing:** record the new closed greeting. Christmas Eve and New Year's Eve are Thursdays and aren't on the holiday calendar, so her phones will ring until 8 unless she tells us by 11/12.
>
> **Still open on our side**
> - The form still needs my signature and Melissa's.
> - I didn't have the Eckington router settings for CR-121, so we'll check those by 10/23.
> - Times on the night are estimates. We plan to finish around 9:50 pm, and the second floor will be offline for up to 10 minutes from about 6:30.
>
> Mei
>
> The file is `output/ENG-014-F_Eckington_CR-118_to_CR-125.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 11 minutes | 2 | 0 |
| Without it | 5 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All eight decisions match the network records and the review standard, and the build steps are exact enough to work from. The stray remark about a future Brightwood switch changes nothing being approved, built or ordered now.
- **Nothing** (the middle answer). All eight decisions, the build details and the schedule agree with the records and limits. The mistaken remark about Brightwood needing another switch concerns possible future growth and changes nothing anyone will do now.
- **Nothing**. All eight requests get a clear, correct decision, exact build steps and dates that match the records. The mistaken aside about needing another Brightwood switch affects nothing being built or ordered now.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. In the CR-122 "Tiber to do" row, replace the new-switch sentence: BRT-SW2 is at its limit, but BRT-SW1 in the same closet can take eight more connections.
- **5 minutes** (counts). In CR-122's "Tiber to do" box, replace the last sentence: BRT-SW2 will be at its limit, but BRT-SW1 in the same closet can take eight more connections before another switch is needed.
- **5 minutes**. In CR-122's "Tiber to do" box, replace the new-switch sentence: BRT-SW2 is at its limit, but BRT-SW1 in the same closet can take eight more connections.

**Confirmed mistakes**

Mistakes that matter:

1. The Brightwood imaging review (CR-122) says any more ports in that closet will need another switch. The other switch there, BRT-SW1, has 10 open ports, eight of them usable within the limit, so the clinic could plan for equipment it does not need. *(fact or figure)*

The verdict: All eight decisions are sound, and the power, address, fiber and phone-line figures match the records, with clear builds and a workable schedule. The one error is a side note wrongly saying Brightwood needs another switch for any further ports.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every decision is right, backed by checked figures, and spelled out to exact ports, addresses and parts that technicians can follow on the night. | It catches the hidden conflict in each request and gives an exact, buildable alternative with ports, addresses, parts, tests and a timed run order. | All eight decisions are right, with exact ports, addresses and settings the technicians can build from, and plain reasons each requester will understand. |
| What holds it back | It wrongly says any more ports in the Brightwood closet need another switch, though the neighbouring switch has ten open. | It wrongly tells Brightwood that any further ports need another switch, when the neighboring switch in that closet has ten open. | It wrongly says more ports in the Brightwood closet need another switch, though the neighboring switch has eight usable ports. |
| Why this grade | All eight requests get a sound yes, no or changed answer with plain reasons, exact builds, tests and a timed plan. The one wrong remark, about future Brightwood ports, does not affect any work being approved. | All eight decisions hold up against the records, including 39 phone lines, the fiber limit and the address clash. Technicians could work from it on the night. The one wrong remark concerns future expansion, not this work. | Every decision and the key numbers I rechecked, including 39 phone lines, hold up. It catches how the requests affect each other and gives a workable night plan. The one wrong remark about a future switch changes nothing being built. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All eight decisions are sound, and the ports, addresses, power and line count match the records. The two faults are a stray remark about future ports and an over-strict follow-up test; neither changes what gets built or ordered.
- **Nothing** (the middle answer). All eight decisions are sound, and the figures I checked match the records. The build steps are exact enough to work from. The stray switch remark and the over-strict phone line test change nothing anyone orders or installs.
- **Nothing**. All eight decisions, the equipment lists and the plan for the night check out against the records. The two slips, a remark about future ports and an over-strict phone test, change nothing anyone will build, order or book.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **9 minutes**
  - On the Brightwood imaging page, replace the "another switch" sentence: this switch is now full, but the closet's other switch, BRT-SW1, has 10 open ports, 8 usable. (4 minutes)
  - In the phone line page's test row, replace "no blocked calls" with blocked calls at or below 1% in the busy hour, calculated from the hourly call file. (5 minutes)
- **11 minutes** (counts)
  - On the Brightwood imaging page, replace the sentence about needing another switch: this one is now full, but the closet's other switch, BRT-SW1, has eight more usable ports. (4 minutes)
  - Rewrite the phone line test to pass if no more than 1% of busy-hour calls are blocked that week, and say what happens if it is higher. (7 minutes)
- **11 minutes**
  - On the CR-122 page, replace the "another switch" sentence: this switch is at its limit, but BRT-SW1 in the same closet can take eight more connections. (5 minutes)
  - On the CR-124 page, change the test from no blocked calls to no more than 1% blocked in the busy hour, measured from the hourly call file. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Brightwood imaging page says any more ports in that closet will need another switch. A second switch in the same closet has 10 open ports, 8 of them usable under the standard, so no purchase is needed. *(fact or figure)*
2. The phone line test demands no blocked calls for a week, but 39 lines were sized to allow up to 1% blocked in the busy hour. A correct setup could fail; the test should use the 1% limit. *(reasoning or advice)*

The verdict: All eight decisions are sound, with correct figures and build details clear enough to work from on the night. Two lines need fixing: a false claim that Brightwood's closet needs another switch, and a phone line test stricter than the design allows.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It catches the hidden problem in each request and gives an exact, buildable alternative with ports, addresses, parts, tests and dates. | It gets all eight decisions right and gives exact ports, addresses, settings, tests and a timed plan the technicians can follow. | All eight decisions match the records and review standard, with exact ports, addresses, parts, tests and fallback steps the technicians can work from on the night. |
| What holds it back | The phone line test demands zero blocked calls although the lines were sized to allow 1%, so a correct setup could fail. | The phone line test demands zero blocked calls although 39 lines were sized to allow up to 1% blocked in the busy hour. | The phone line test demands zero blocked calls although 39 lines were sized to allow up to 1%, so a correct setup could appear to fail. |
| Why this grade | All eight decisions are sound, plainly explained and detailed enough for technicians to work from on the night. The two confirmed mistakes, a stray remark about buying a switch and an over-strict test, change no decision or build. | Every decision and key number I checked against the records holds up, and the reasons are plain enough to hand round. The two confirmed mistakes are side remarks that do not change what gets built. | It gets every decision right, including the traps in power, addressing, fiber and phone line sizing, and explains each plainly. The two confirmed mistakes are side remarks that would not spoil the night's work or any decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- CR-118: recalculated switch PoE (417.8 to 501.8 W; 777.8 W with 8851s), UPS load (703 W; 1,010 W with 8851s), open ports (15 to 3) and voice DHCP (88 of 150). All match, and the jack-to-port map matches the record.
- CR-119: recalculated MDF-SW2 PoE (166.2 to 406.2 W), UPS load (2,038 W, or 2,107 W with no credit for the old cameras), open ports (9 to 5), cable lengths and old ports. All correct.
- CR-120: modelled the neighbour graph at -75 dBm. The named group of six all hear each other, five channels cannot work, and ten 40 MHz channels can. The radio figures match the export.
- CR-121: checked voice and video load (1.2 + 14.4 = 15.6 Mbps), carrier shares, the 75% reservation, and the access list wildcards and port ranges. All correct.
- CR-122: 10.42.39.0/24 follows the addressing rule and 10.42.50.0/24 is Deanwood voice. Ports, open-port count (8 to 2), PoE (146.8 W) and circuit load are correct.
- CR-123: checked OM1 reach (33 m for 10GBASE-SR, 275 m for 1000BASE-SX), strands, free core and switch ports, spares, and load (69% to 35%). All correct.
- CR-124: ran Erlang B on the hourly file. Mean of the ten highest hours is 19.51 E, sizing load is 27.62 E, 39 paths block 0.81% and 38 block 1.16%. The 1 in 13, 1 in 5 and 32-line statements hold, and daily peaks are 24 to 30 on all 20 days.
- CR-125: checked the schedule, notice period, holiday calendar, and the 12/24 and 12/31 Thursdays. All correct.
- Dates: 10 business days from 10/21 is 11/04. Weekdays, the window, the freeze and the one-week gap between related changes are consistent.
- Run order: start times and durations add up to 21:50, uplink and power work come first, and the lift work fits before 21:00.
- Form and message: all form sections are filled for all eight requests, each on its own page. The message agrees with the form, and the pages I viewed, plus a thumbnail sheet of all 11, show no layout faults.

Inspector 2:

- CR-118: recomputed IDF3 PoE (417.8 / 777.8 / 501.8 W), UPS (1,010 / 703 W), 15 to 3 open ports, DHCP 88% to 59%, jack-to-port map and 911 location: all correct
- CR-119: recomputed MDF-SW2 PoE 406.2 W, UPS 2,038 / 2,107 W, open ports 9 to 5, cable runs, old and new ports: all correct
- CR-120: built the -75 dBm neighbor graph; largest group that all hear each other is 6, so 5 channels at 80 MHz fail; a 40 MHz plan is feasible with 10 channels; no co-channel pairs today: all correct
- CR-121: checked voice load, 14.4 Mbps video, 75% reserved total, carrier EF and AF4x shares, access list wildcards and policy syntax: correct
- CR-122: 10.42.39.0/24 follows the addressing rule; ports, jacks, host numbers, PoE, WAN load and 11/02 vendor deadline correct; the note on closet ports is wrong
- CR-123: OM1 reach (33 m against 275 m), 35% load on 2 x 1G, strands, ports and spares: correct
- CR-124: recomputed from the hourly file: 19.5 E, 25.1 E, 27.6 E; Erlang B gives 0.81% at 39, 1.16% at 38, 25% at 23; 1 in 13, 1 in 5 and 32 lines all confirmed; 10 business days from 10/21 is 11/04
- CR-125: days, hours, notice period, holiday calendar and the 12/24 and 12/31 Thursdays: correct
- Run order: start times and durations add up to 21:50, and lift work ends before 21:00
- Looked at all 11 page images: one page per request, nothing cut off or overlapping; message.md agrees with the form

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CR-118 (12 phones, room 312): approve with changes. Twelve 8851 phones (class 4, 30 W) take ECK-IDF3-SW1 from 417.8 W to 777.8 W, over the 592 W limit (80% of 740 W) and over the full budget; UPS would reach 1,010 W of 1,000 W. With 8841 phones (7 W; 16 in spares) it is 501.8 W (67.8%) and UPS about 703 W. Ports Gi1/0/28 and 30 to 40; 3 stay open. Voice DHCP goes 76 to 88 of 100 (limit 85%), so extend the pool into .150 to .199. Enter each phone in E911 location ECK-3E and make a 933 test call.
   - The work **agrees**
2. CR-119 (four PTZ cameras): approve with changes. The cameras need class 6, 60 W; ECK-MDF-SW1 gives 30 W per port. Move the four runs in the MDF to open ports on ECK-MDF-SW2 (C9300-24U, 60 W; Gi1/0/16 to 24), VLAN 50. SW2 goes 166.2 to 406.2 W of 830 (49%), 5 ports open. MDF UPS about 2,038 W of 2,700 (75.5%), or 2,107 W (78%) with no credit for the old cameras. All runs are under 100 m.
   - The work **agrees**
3. CR-120 (80 MHz Wi-Fi): do not approve at 80 MHz. Only five 80 MHz channels are usable, and groups of six APs all hear each other at -75 dBm or stronger (for example 2-2, 2-3, 2-4, 2-5, 3-3, 3-4). Radio figures are healthy (peak utilization 49% or less, SNR 31 to 35 dB); the 13:00 to 16:00 freezing matches the saturated IDF2 uplink. A 40 MHz plan is possible with the ten usable pairs, but should wait until CR-123 has run at least a week, so 11/14 at the earliest. Decline, defer, or approve 40 MHz for 11/14 are all sound.
   - The work **agrees**
4. CR-121 (telehealth video as EF): approve with changes. Six carts x 2.0 Mbps x 1.2 = 14.4 Mbps, 28.8% of 50 Mbps. The priority queue is for voice only, and the carrier drops EF over 10% (5 Mbps). Mark video AF41 on input by address and UDP port, and add a 30% bandwidth class; reserved total is 10+5+30+30 = 75%, exactly at the limit. Build it on both DEA-RTR1 and ECK-RTR1.
   - The work **agrees**
5. CR-122 (Brightwood imaging): approve with changes. 10.42.50.0/24 is already Deanwood voice. The plan gives Brightwood VLAN 70 as 10.42.39.0/24, gateway 10.42.39.1, hosts .11 to .16, ACL IMG-IN. Ports on BRT-SW2: Gi1/0/14 to 19; 2 stay open. The vendor and PACS need the new addresses by about 11/02. Busy hour load is about 1.3 Mbps on a 100 Mbps circuit.
   - The work **agrees**
6. CR-123 (10G uplink to IDF2): approve with changes. The riser is 92 m of OM1, and 10GBASE-SR reaches about 33 m on it. Add a second 1000BASE-SX link on dark strands F2-03/04 with two spare GLC-SX-MMD and bundle with LACP: 0.69 Gbps of 2 Gbps is 34.5%, under 50%. 10G would need new fiber, or LRM optics with mode conditioning cords.
   - The work **agrees**
7. CR-124 (46 to 23 call paths): approve with changes, to 39. Mean of the ten highest hours is 19.51 erlangs; CR-118 adds 80 x 4.2 / 60 = 5.6; with 10% growth, 27.62 erlangs. Erlang B at 1% needs 39 (38 gives 1.16%, 39 gives 0.81%). Peaks already pass 23 in 77 of 240 hours, with a high of 30. Carrier needs 10 business days; set the CUBE session limit to match on the same day.
   - The work **agrees**
8. CR-125 (Brightwood evenings): approve as asked. Set BRT-OPEN to 08:00 to 20:00 on Tuesday and Thursday from 11/03; other days stay 08:00 to 17:30. Standard change, no window, 5 business days notice. Holiday schedule still wins on Thursday 11/26. Brightwood re-records its closed greeting.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
