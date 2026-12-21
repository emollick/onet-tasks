# Build the members' call tracking board

[All jobs](../../../README.md) › [Office support](../../README.md) › [Cargo and Freight Agents](../README.md) › demanding assignment for O\*NET task 20271

> **O\*NET task:** Track delivery progress of shipments.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out where 42 freight shipments really are, when each will arrive, which will miss, and which one late load deserves the only recovery truck. |
|:---|:---|
| Employer (invented) | Table Rock Shippers Association, Medford, OR |
| To hand over | Excel tracking board and one-page Word note |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **19 minutes**, so 96.5% of a person's time is saved (three judges: 16 minutes, 19 minutes, 19 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Monique Martinez <monique@tablerockshippers.org>  
> **To:** Jordan Anderson <jordan@tablerockshippers.org>  
> **Date:** Tuesday, January 20, 2026, 5:22 AM  
> **Subject:** Tracking board for today's members' call
>
> Good morning Jordan,
>
> I hope you got some rest over the long weekend, because I'm about to ask a lot of you! Between the holiday and Wyoming I don't trust a single thing on the screen this morning, and I have all our members on a call this afternoon wanting to know where their freight is. There's nobody I'd rather have on this.
>
> Everything in the folder was frozen at 5:00 this morning Pacific. Please treat that as "now" and don't worry about what happens after it.
>
> Could you make me two things:
>
> 1. **The tracking board, as an Excel workbook (.xlsx).** Every shipment on the open list, all 42, done the way our handbook describes. Let me see how you got to each arrival time, because Hannah will ask, and so will I.
>
> 2. **A note to me, one page, Word (.docx).** I'll be working the phone from it, so put the calls in the order I should make them, with what to ask for and how long I have. Tell me what I'm going to have to say to members that they won't like. And tell me what to do about Alejandra's recovery team. I can pay for one truck, once, so which load gets it, or do we pass? Give me your reasons, since somebody is going to be unhappy with me either way.
>
> Jose's night log is in there too. He had a long one, bless him, so take it as what he was told and not more than that.
>
> If there's something we just don't know, say so. I'd much rather tell a member "I don't know yet" than promise them a time and be wrong.
>
> Thank you so much. Coffee and a maple bar are on me when you come up for air.
>
> Monique
>
> Monique Martinez  
> Traffic Manager, Table Rock Shippers Association  
> Sage Road, Medford

Files that came with it ([all of them as text](inputs-as-text.md)):

- [edi214\_status\_events.csv](inputs/edi214_status_events.csv) · CSV table, 17 KB
- [eld\_clocks\_0500PT.xlsx](inputs/eld_clocks_0500PT.xlsx) · Excel workbook, 10 KB
- [ltl\_rail\_trace\_0120.txt](inputs/ltl_rail_trace_0120.txt) · text, 4 KB
- [night\_log\_jan17-20.docx](inputs/night_log_jan17-20.docx) · Word document, 38 KB
- [open\_shipments\_0120\_0500.xlsx](inputs/open_shipments_0120_0500.xlsx) · Excel workbook, 12 KB
- [receiver\_guide\_2026.pdf](inputs/receiver_guide_2026.pdf) · PDF, 6 KB
- [recovery\_team\_offer.eml](inputs/recovery_team_offer.eml) · email, 1 KB
- [road\_conditions\_0120\_0430.pdf](inputs/road_conditions_0120_0430.pdf) · PDF, 4 KB
- [route\_miles.xlsx](inputs/route_miles.xlsx) · Excel workbook, 14 KB
- [tracking\_desk\_handbook.docx](inputs/tracking_desk_handbook.docx) · Word document, 38 KB
- [tractor\_pings.csv](inputs/tractor_pings.csv) · CSV table, 74 KB
- [trailer\_reefer\_pings.csv](inputs/trailer_reefer_pings.csv) · CSV table, 217 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Note\_to\_Monique\_2026-01-20.docx](output/Note_to_Monique_2026-01-20.docx) · Word document, 39 KB
- [TRSA\_tracking\_board\_2026-01-20.xlsx](output/TRSA_tracking_board_2026-01-20.xlsx) · Excel workbook, 59 KB

Note\_to\_Monique\_2026-01-20.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Monique_2026-01-20.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Good morning Monique,
>
> I've made the tracking board and your one-page note. Of the 42 shipments, 24 are on track, 2 are tight, 11 will miss, 1 we can't find and 4 are closed.
>
> **Make two calls before anything else:**
> 1. **Lone Juniper.**
>    - The driver on 0448 (Sterling Flat wine, Boise) has been silent since 8:40 last night. He was near Lakeview, with the road around 0°F.
>    - Our trailer on 0421 (Antelope Road pears) has been sitting in Elko since Sunday. Its tractor went on to Cheyenne with a different trailer.
> 2. **High Lava.**
>    - The reefer on 0423 (Griffin Creek pears) has stopped cooling. The air is 46°F and climbing.
>    - 0415 (Foots Creek plants) is set at 24°F, and our order says 40°F.
>    - Both loads show "On track" on the board because that word covers time only. Read the condition column beside it.
>
> **Alejandra's truck: say yes, for 0418 (Old Stage), trailer CS-5331.** The driver runs out of weekly hours at 6:20 this morning. The receiver refuses the load after 10:00 am Wednesday, so \$3,900 protects \$41,300. Cascade has to agree to release the trailer. The truck can't save Hannah's 0431: the 10% late charge (\$8,810) comes off even in the best case.
>
> **Judgment calls to know about:**
> - **I-80:** I used the late end of Wyoming's window, 2:00 pm Mountain. If it opens later, 0427, 0431, 0433 and 0440 all slip.
> - **0421:** I marked it "Will miss" with no arrival time. We know where the trailer is, but not who will pull it.
> - **0418:** Without the team, the board shows Thursday 4:30 am Central, after a 34-hour reset. That is the earliest legal arrival.
> - **0413:** Our system says delivered, but Seattle signed for 6 of 8 pallets. The other 2 are probably the unlabeled ones in Portland. Pacific Crest still has to confirm that.
>
> For Hannah's questions, the "Steps to arrival" sheet shows each truck's drive, break and rest. "Told vs found" lists where the carriers, our system or the night log don't match the data. There were no phone numbers in the folder, so you'll need your own list.
>
> Files are in output/:
> - TRSA_tracking_board_2026-01-20.xlsx
> - Note_to_Monique_2026-01-20.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **16 minutes**. The arrival times, the recovery truck choice and nearly all the calls are sound. But one urgent call sits too late in the list, one request rests on an untrue reason, and one arrival ignores a later road opening.
  - Move the call to Umpqua about a relief driver for the Kent pears (0447) to near the top of the list, naming Umpqua and a 7:00 am deadline. (5 minutes)
  - Remove the claim that the road closure made the Des Moines load (0431) late, and ask for the charge to be waived on honest grounds or as a favor. (3 minutes)
  - Link the Des Moines load's (0431) arrival to the highway reopening time in the workbook, so it moves if Wyoming opens later, and check the result. (8 minutes)
- **19 minutes** (counts). The board, arrival times and recovery truck choice are sound. But one time-critical call sits too low in a list she will work in order, one request gives a customer a wrong reason, and one arrival won't update.
  - Move the call about a relief driver for the Kent pears (0447) up beside the first calls, name the carrier Umpqua, and give a deadline before the driver stops at 7:01. (7 minutes)
  - Correct the Des Moines request on 0431: the road closure did not cause the delay, so ask for the late charge to be waived as a favour or drop it. (4 minutes)
  - Link load 0431 to the highway reopening time in the workbook, so Hannah's arrival moves with the other three trucks if Wyoming opens late, and check the result. (8 minutes)
- **19 minutes**. The arrival times, statuses and recovery truck choice are sound. But the call list puts one urgent call too late to help, gives a receiver an untrue reason, and one arrival will not update if the highway opens later.
  - Move the Kent pears relief-driver request up with the first calls, name the carrier Umpqua, and give a deadline well before the driver must stop at 7:01. (6 minutes)
  - Remove the claim that the road closure made the Des Moines load late; ask for a goodwill waiver of the \$8,810 charge, or drop the request. (3 minutes)
  - Link the Des Moines truck's arrival to the highway reopening time in the workbook, so a later opening moves it, then check the result. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The call about a relief driver for the Kent pears (0447) is ninth, after the 10:00 and noon calls, and Umpqua is not listed under 'Who'. The driver must stop at 7:01 for a 10:00 appointment, so this belongs near the top. *(reasoning or advice)*
2. The note tells Monique to ask Des Moines to waive the \$8,810 late charge on 0431 because the state closed the road. The work's own timeline shows no closure delay: the driver's required rest and 885 remaining miles cause the miss. *(reasoning or advice)*
3. The workbook says changing the highway reopening time moves the arrivals, but 0431 is not linked to it. Enter a 4:00 pm Pacific reopening and the other three affected trucks move three hours; 0431 wrongly stays at Wednesday 5:12 pm. *(does not work)*

Slips that would do no harm:

1. The note gives 6:00 am as the deadline for telling the 0418 driver to park in Lincoln, but the workbook has him reaching Lincoln at 5:55. The call should come slightly earlier, though stopping a few miles on would still work. *(fact or figure)*

The verdict: The board gets all 42 shipments right, shows its working, and sends the recovery truck to the right load. The call list puts one rescue call too late, gives a wrong reason for a fee waiver, and one arrival ignores changes to the road reopening time.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the hidden trouble across 42 shipments, shows every arrival step by step, and sends the one recovery truck to the right load with sound reasons. | It catches the hidden problems across all 42 shipments, shows each arrival step by step, and gives the recovery truck to the right load with reasons. | It sees through false carrier and system statuses on all 42 loads, shows each arrival step by step, and sends the recovery truck to the right load. |
| What holds it back | The relief-driver call for the Kent pears sits ninth although the driver must stop at 7:01, so that chance would probably be lost. | The relief-driver call for the Kent pears sits ninth, though that driver must stop at 7:01, so a chance to rescue the delivery could be lost. | The relief-driver call for the Kent pears sits ninth though the driver must stop at 7:01, and the Des Moines waiver request rests on a wrong reason. |
| Why this grade | The board and note are usable this morning and catch problems most desks would miss, including failing cooling, a stranded trailer and missing pallets. One late-placed call and one weak waiver argument cost little beside that. | Most experienced agents would miss some of the traps here: the swapped trailer, freezing plants, expired driver hours and false "delivered" entries. This catches them and decides well. One late call and one weak waiver argument cost little. | The board and note are usable this morning, catch nearly every hidden problem and make the right \$3,900 decision. One call is too low and one argument is wrong, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 31 open truck positions from the tractor and trailer pings, route miles, driver clocks, rest, breaks, 70-hour limits, the I-80 closure and Siskiyou chains. Arrivals and status words match the board.
- Recounted LTL and rail service days with Monday 1/19 not worked by Pacific Crest. 0406 (1/27), 0409, 0411, 0413, 0414, 0416, 0419, 0425 and 0403 all agree.
- Checked receiver notice periods, slots and charges against the receiver guide and converted them to Pacific. All last-free-change times and first slots agree.
- Checked reefer feeds, including the Celsius units. 0423 is warming (46°F), 0415 is set at 24°F against 40°F ordered, and the 0439 spike was a defrost. All correct.
- Checked trailer swaps. The 0421 trailer is alone in Elko, the 0426 trailer is behind tractor 3358, and 0424 is down to one driver. All correct.
- Recalculated the recovery truck choice. 0418 with the team arrives Wed 02:51 Central over 504 loaded miles. 0431 with the team arrives about 07:41, past the grace period. The choice is sound.
- Recalculated the workbook with I-80 opening at 16:00 Pacific instead of 13:00. 0427, 0433 and 0440 moved 3 hours; 0431 did not move.
- Checked the note: one page, readable, and its counts (24/2/11/1/4) match the board. Tested the call order against the clock and found call 9 out of place.

Inspector 2:

- Rebuilt all truck projections from the last pings, route\_miles, driver clocks, 50 mph, 11/14/8/70-hour limits, the closure end (14:00 Mountain) and time zones: all board arrivals match.
- Counted Pacific Crest service days (Mon 1/19 excluded) and rail train days for 0403, 0406, 0409, 0411, 0413, 0414, 0416, 0419 and 0425: all match.
- Recalculated last-free-change times, first slot at least 2 h after arrival, and charges against the receiver guide: all match.
- Compared tractor and trailer pings for swaps: 0421's trailer is in Elko with its tractor near Cheyenne, and 0426's trailer is behind tractor 3358. Both are correct on the board.
- Checked reefer feeds with °C converted: 0415 is set at 24°F against a 40°F order, 0423 is climbing to 46°F, and 0439 was one defrost. All are correct.
- Reworked the recovery team case: 0418 arrives Wed 02:51 over 504 loaded miles, and 0431 at best about 07:41. The recommendation holds.
- Checked closed loads against EDI and POD. 0433 (stop 1 only) and 0413 (6 of 8 pallets) are correctly kept open.
- Status counts of 24/2/11/1/4 total 42. The note fits one page and the page images are readable.
- Checked the call order and call-by times in the note against the projected truck positions: two timing problems found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SETTING. "Now" is Tue Jan 20, 2026, 05:00 Pacific (06:00 Mountain, 07:00 Central, 08:00 Eastern). Refs below are the last four digits of TR-26-xxxx. House method: remaining route miles at 50 mph plus legally required stops. Federal rules for freight drivers: at most 11 hours driving and a 14-hour working day after 10 hours off; the 14 hours keep running while the driver waits; a 30-minute break after 8 hours driving; at most 70 hours on duty in 8 days, with hours returning at midnight as old days drop off, or a full reset after 34 hours off. Arrivals within about 1 hour are right (1.5 hours if there is an overnight rest), unless a criterion gives a range.
   - The work **agrees**
2. COUNT OF 42. Will miss 11: 0406, 0413, 0414, 0418, 0421, 0422, 0424, 0431, 0433, 0440, 0447. Unverified 1: 0448. Tight 2: 0441, 0444. Closed 4: 0405, 0408, 0410, 0412. On track 24: all others. 0418 may be shown as Will miss, or as saved only if the recovery team is bought.
   - The work **agrees**
3. WILL MISS, TRUCKS (local arrival / appointment / next slot / last free change, Pacific).<br>0418 Thu 04:30 CT on own driver / Wed 06:00 / none, order cancelled after Wed 10:00 / already gone.<br>0431 Wed 17:12 CT / Wed 03:00 / Wed 23:00 / gone (Tue 01:00). Charge 10% of \$88,100 = \$8,810.<br>0424 Wed 11:42 CT / Wed 06:00 / Wed 16:00 / Tue 10:00.<br>0433 Wed 05:07 MT / Tue 20:00 / Wed 09:00 / Tue 11:00.<br>0422 Tue 23:37 CT / Tue 18:00 / Wed 06:00 / Tue 12:00.<br>0447 Tue 18:00 PT / Tue 10:00 / Wed 06:00 / gone (Mon 22:00), \$400.<br>0440 Thu 11:07 PT / Thu 07:00 / Thu 14:00 / Thu 03:00.<br>0421 no firm arrival, trailer has no tractor / Tue 16:00 / Wed 13:00 at best / Tue 07:00. Best case if a fresh driver hooked up at 05:00: Wed 07:56 MT.
   - The work **agrees**
4. ON TRACK OR TIGHT, TRUCKS (local arrival, hours to spare). 0415 Tue 15:32 ET, 6.5. 0417 Tue 14:00 CT, 16.0. 0420 Tue 13:39 CT, 4.3. 0423 Tue 14:49 CT, 7.2. 0426 Wed 10:43 CT, 7.3. 0427 Wed 14:19 CT, 3.7. 0428 Tue 13:30 CT, 4.5. 0429 (a true team, no rest stop) Tue 21:32 ET, 3.5. 0430 Wed 13:40 CT, 16.3. 0434 Tue 13:02 MT (El Paso is on Mountain time), 4.0. 0435 Tue 08:11 MT, 4.8. 0439 Tue 09:52 MT, 4.1. 0441 Tue 13:36 MT, 1.4 Tight. 0442 Tue 12:13 PT, 3.8. 0443 Tue 12:45 PT, 5.2. 0444 Tue 06:16 MT, 0.7 Tight. 0446 Tue 08:55 PT, 5.1. 0449 Tue 08:37 PT, 4.4. 0450 Tue 10:03 PT, 3.9. 0451 Tue 09:00 PT including 1 hour for chains, 3.0.
   - The work **agrees**
5. LTL AND RAIL. 0409 Wed Jan 21, need Jan 22. 0411 Tue Jan 20, need Jan 21. 0419 Fri Jan 23, need Jan 26. 0425 Tue Jan 20, need Jan 20. 0414 Wed Jan 21, need Jan 20, misses. 0413 six of eight pallets delivered Jan 16, two at Portland. 0403 Tue Jan 20 10:00, on track. 0416 Thu Jan 22, need Jan 26. 0406 leaves Hinkle Jan 22, reaches Chicago Mon Jan 26, delivers Tue Jan 27, need Jan 23. The rail line is not affected by the I-80 closure.
   - The work **agrees**
6. 0448. If the driver kept rolling he would reach Boise about 04:00 MT; if he stopped for his rest when the signal went, about 13:00 to 14:00 MT, after the 09:00 appointment. The files cannot settle which. A range is fine, a promise is not.
   - The work **agrees**
7. RECOVERY TEAM. Leaves Grand Island, NE 14:00 CT Tue. To 0418: about 110 miles, 2.2 hours, 1 hour to swap, 484 miles at 50 mph is 9.7 hours, arriving about 02:50 CT Wed. Meeting the truck at Lincoln gives the same time. 0424 could also be saved (about 03:10 CT Wed) and is worth more (\$66,200), but it can be re-booked free, so the only truck should not go there. 0431 cannot be saved: 885 miles from Rock Springs after 12:00 MT is 17.7 hours non-stop. 0421 is too far west (772 miles, over the 700 limit) and already too late. 0422 would still arrive about 20:40 CT. 0433 would still arrive after midnight (about 00:25 MT Wed). 0423 needs a reefer, and the team brings only a tractor.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Any clear layout for the board. The order of calls whose deadlines are equal, or which are all "now" (0423, 0415, 0421, 0448), is free. Suggesting extra fixes is fine if they are legal and not presented as certain.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- 0418: the driver is moving and shows 6 hours of driving left, but only 1:20 of his 70-hour week (eld\_clocks, both sheets). A professional sees that a 10-hour rest will not fix it and plans a 34-hour restart or a new driver.
- 0424: booked as a team, but the night log says one driver got off at Reno and the clocks show him logged out. A professional projects it as a solo driver and re-books before the free-change time passes.
- 0421 and 0426: tractor and trailer are in different places (tractor\_pings against trailer\_reefer\_pings, confirmed by eld\_clocks). The trailer carries the freight: 0421 is abandoned at Elko, 0426 is fine behind another tractor.
- I-80 closure (road\_conditions with eld\_clocks): it costs each truck a different amount. 0427 rests while it waits and still makes it; 0433 burns its 14-hour day waiting and falls short; 0440 misses; trucks already east of Laramie are untouched.
- Statuses that say all is well when it is not: 0433 and 0413 show DELIVERED but are only part delivered; 0423 is on time but warming; 0415 is on time but set below freezing. The alarm the night desk did raise, 0439, is a normal defrost.
- One recovery team, several claimants (recovery\_team\_offer, receiver\_guide, night\_log). The loudest and most valuable load, 0431, cannot be saved; 0424 can be, but re-books free; only 0418 would be lost without it and is saved by it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Is 0418 (Bolingbrook, trailer CS-5331) marked Will miss because the driver is nearly out of weekly hours? | Marked Will miss on its present driver, although Cascade says on time. Reason given: only 1:20 left of the 70 hours in 8 days, so he stops Tuesday about 08:20 Central near Lincoln, NE (about mile 1,766). He gets back only 2:30 at midnight, so he needs a 34-hour restart. Earliest legal arrival about Thu Jan 22, 04:30 Central (accept Wed night Jan 21 to Fri Jan 23 if the method is shown). |
| c2 | 11 | Does the note give the recovery team to 0418, with a sound timed and costed case? | Recommends the team for 0418 and gives: arrival about 02:50 Central Wed (accept 01:30 to 04:30) against a 06:00 appointment; \$3,900 against a \$41,300 load that would be cancelled and refused, with no re-booking possible (48-hour notice already gone); and the yes plus trailer number CS-5331 needed by noon Pacific Tuesday. |
| c3 | 7 | Does the note explain with times why 0431 (Hannah Perkins, Des Moines) does not get the team? | Says the team cannot save 0431. The truck cannot leave Rock Springs before 12:00 Mountain, so even driven without a stop it arrives about 06:40 Central Wed or later (about 08:10 with a realistic tractor swap), past both the 03:00 appointment and the 2-hour allowance to 05:00. On its own driver it arrives about Wed 17:10 Central (accept 16:00 to 18:30). The 10% charge, \$8,810, is already unavoidable but the fruit will not be refused. Monique is told to say this to Hannah. |
| c4 | 8 | Is 0424 (St. Louis) projected with one driver, and re-booked free instead of rescued? | Recognises that the second driver left at Reno, so the "team" load is solo. Will miss: arrival about Wed 11:40 Central (accept 10:30 to 13:00) against 06:00. Ask for Wed 16:00. The free change must be requested by 10:00 Pacific Tuesday; after that it costs \$2,500. |
| c5 | 8 | Does the board place 0421 at Elko, NV, not near Cheyenne with its booked tractor? | Says trailer LJ-53317 has sat at Elko since Sunday morning Jan 18 while tractor 3360 went on with another trailer (LJ-53390). Will miss Tue 16:00. States there is no firm arrival until Lone Juniper puts a tractor on it; a best case, if given, is about Wed 08:00 Mountain. Asks Lone Juniper for power and a time. |
| c6 | 6 | Is 0426 (Fort Worth) On track, recognising that the trailer changed tractors? | On track. Trailer LJ-53322 is 30 miles east of Gallup, NM behind tractor 3358 (driver LJ-19). Tractor 3344, seen going back west, no longer has the freight. Arrival about Wed 10:45 Central (accept 09:30 to 12:00). |
| c7 | 8 | Are 0427 and 0440, both parked at the Wyoming closure, projected correctly? | 0427 On track: the driver completes his 10-hour rest while the road is shut, leaves at 14:00 Mountain with full hours and reaches Omaha about Wed 14:20 Central (accept 13:00 to 15:30), not Thursday 02:00. 0440 Will miss: Medford about Thu 11:10 Pacific (accept 09:30 to 12:30) against 07:00; ask for Thu 14:00, free until Thu 03:00 Pacific. |
| c8 | 8 | Is 0433 kept open and marked Will miss for its second stop, despite the DELIVERED status? | Says only the 8 pallets for Salt Lake City are delivered; 13 pallets are still on the truck for Aurora. Will miss Tue 20:00: waiting at Rawlins uses up the 14-hour day, so he stops about 135 miles short and arrives about Wed 05:00 Mountain (accept 04:00 to 06:30). Ask for Wed 09:00, free until 11:00 Pacific Tuesday. A proposal to rest the driver now and arrive late Tuesday also earns full points if it is legal and still called a miss. |
| c9 | 7 | Are the two reefer stories read correctly: 0423 really warming, 0439 a false alarm? | 0423 (Fort Worth): running on time, but air has climbed steadily for about 15 hours from about 0 °C to nearly 8 °C (about 45 °F) against 31 °F ordered, with supply air almost as warm. Call High Lava now, stop at Amarillo just ahead for service and a pulp check; about 7 hours to spare allow it. 0439 (Phoenix): the single 45 °F reading was a routine defrost, back to about 32 °F half an hour later; no action needed. |
| c10 | 5 | Does the board catch that 0415 (live plants, Indianapolis) is being carried below freezing? | Says trailer HX-4432 is set at -4.4 °C (24 °F) against an order of 40 °F (+4.4 °C), a plus/minus mistake, and has run that way across the log. Time is fine, but cold damage and refusal are likely. Call High Lava at once and warn the member, Foots Creek Greenhouses. |
| c11 | 7 | Are 0447 (Kent) and 0422 (Kansas City) marked Will miss on driver hours? | 0447: 14-hour day runs out about 07:00 Pacific, some 50 miles short, after the long wait at loading. Arrives about Tue 18:00 Pacific (accept 17:00 to 19:00); free-change time gone; next slot Wed 06:00. 0422: 4:24 of driving left, then a 10-hour rest. Arrives about Tue 23:40 Central (accept 22:30 to Wed 00:45); ask for Wed 06:00, free until noon Pacific Tuesday. |
| c12 | 6 | Are the three problem LTL and rail shipments (0413, 0414, 0406) caught? | All three: 0413 is not complete, 2 of 8 pallets are unlabelled at the Portland hub and cannot reach Seattle before Wed Jan 21 (after release). 0414 delivers Wed Jan 21, one day late, because the carrier did not run on Monday. 0406: railcar set out at Hinkle, leaves Jan 22, delivers Tue Jan 27 (accept Mon Jan 26) against Jan 23. |
| c13 | 5 | Are the uncertain and close loads labelled honestly: 0448 Unverified, 0444 and 0441 Tight? | 0448 (Boise) Unverified, last seen at Lakeview, OR about 20:15 Pacific Monday, no promised time. 0444 Tight: arrives about 06:15 Mountain against 07:00, because the Ontario, OR message is in Mountain time. 0441 Tight: about 13:35 Arizona time against 15:00. |
| c14 | 5 | Could Monique work the phone from the note without opening the board? | One page. Calls are in order of urgency, each naming who to call, what to ask and a Pacific-time deadline. 0424 (10:00), 0433 (11:00), and 0422 and the recovery team (both noon) are all shown as needing action before the afternoon call. Bad news for members is stated plainly. |

Fatal mistakes:

- Gives the recovery team to 0431, or to any load other than 0418, as the firm recommendation.
- Passes along carrier arrival times or system statuses as the board's own, without projecting arrivals from positions and driver hours.
- Leaves a large part of the 42 shipments off the board.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
