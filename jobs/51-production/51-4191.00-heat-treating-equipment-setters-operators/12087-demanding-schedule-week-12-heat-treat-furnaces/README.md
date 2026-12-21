# Schedule week 12 heat treat furnaces

[All jobs](../../../README.md) › [Production](../../README.md) › [Heat Treating Equipment Setters, Operators, and Tenders, Metal and Plastic](../README.md) › demanding assignment for O\*NET task 12087

> **O\*NET task:** Read production schedules and work orders to determine processing sequences, furnace temperatures, and heat cycle requirements for objects to be heat-treated.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a week of foundry work orders into a furnace-by-furnace heat treating schedule with load cards, and explain in a memo which order must ship late. |
|:---|:---|
| Employer (invented) | Kittridge Steel Castings, Inc., Portland, OR |
| To hand over | Excel workbook (schedule, work order list, load cards) and one-page Word memo |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 15) |
| Left for a person after the AI | **19 minutes**, so 97.7% of a person's time is saved (three judges: 16 minutes, 19 minutes, 19 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Peggy Moreno <pmoreno@kittridgesteel.com>  
> **To:** Lead Operator, Heat Treat <htlead@kittridgesteel.com>  
> **Date:** Friday, March 13, 2026, 10:22 PM  
> **Subject:** Week 12 furnace schedule
>
> Hi,
>
> Sorry this is landing so late, I meant to get it to you at lunch and then the sand system went down, and you know how that goes.
>
> I need you to work out next week for me. Curtis's queue, the work order packet, the procedure, the surveys, the load history, and Tuan's passdown are all in the folder. There's also a note from Minh about No. 2 and one from Abigail about the jaw dies. Curtis roughed out some blocks on the last tab of his file, so use it or don't, it's only his guess.
>
> What I'd like back:
>
> 1. One Excel workbook. Put the schedule in it, every load on all three furnaces from Monday 6:00 am on: what's in it, set point, soak, charge and pull times, how it cools and where it goes next. Then a list of every work order with when it's out of heat treat and the day it ships. Then a filled-in HT-12 card for each load (Tuan's blank is in there), because nights will be running off those and nobody will be around to ask.
>
> 2. A one-page memo, Word is fine. It's to me, but I'll be reading from it at the Monday 5:30 am meeting with Curtis and Abigail, so write it so they can follow it. Curtis confirms ship dates off of it. If anything isn't going to make its truck, I need to know which one, why that one, and what day it really goes, so Abigail can make the call.
>
> Work orders don't get split, and please don't plan on Saturday unless it buys us something. I'd rather not pay for it.
>
> Joe's at a supplier audit until Wednesday and not picking up, so if you need his signature on something, say so in the memo and I'll chase him when he's back.
>
> Oh, and the coffee maker in the HT office is fixed. Finally.
>
> Thank you!!  
> Peggy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_Molalla\_Crest\_jaw\_dies.eml](inputs/FW_Molalla_Crest_jaw_dies.eml) · email, 2 KB
- [Furnace\_TUS\_Reports.pdf](inputs/Furnace_TUS_Reports.pdf) · PDF, 7 KB
- [HT-12\_Load\_Card.xlsx](inputs/HT-12_Load_Card.xlsx) · Excel workbook, 6 KB
- [HTP-100\_RevJ\_Heat\_Treat\_Procedure.pdf](inputs/HTP-100_RevJ_Heat_Treat_Procedure.pdf) · PDF, 8 KB
- [Load\_History\_Dec-Mar.csv](inputs/Load_History_Dec-Mar.csv) · CSV table, 28 KB
- [No2\_furnace\_status.eml](inputs/No2_furnace_status.eml) · email, 1 KB
- [Passdown\_Fri\_3-13\_swing.txt](inputs/Passdown_Fri_3-13_swing.txt) · text, 1 KB
- [WO\_Packet\_Wk12.pdf](inputs/WO_Packet_Wk12.pdf) · PDF, 50 KB
- [Wk12\_HT\_Queue.xlsx](inputs/Wk12_HT_Queue.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Wk12\_HT\_Memo.docx](output/Wk12_HT_Memo.docx) · Word document, 38 KB
- [Wk12\_HT\_Schedule.xlsx](output/Wk12_HT_Schedule.xlsx) · Excel workbook, 60 KB

Wk12\_HT\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Wk12_HT_Memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Peggy, the schedule workbook and the one-page memo are done. One shipment misses its truck and one order is on hold. Everything else due this week makes it, with nothing on Saturday.
>
> **Abigail's call: the Molalla jaw dies and cheek plates (26-3049, 26-3050)**
> - They miss Friday and ship Monday 3/23. Five loads have to go through No. 1 for this week's trucks, and only four get out in time.
> - I put Molalla last because Wanda's crane isn't booked until April 4.
> - The only single swap that keeps them on Friday pushes Umatilla to Monday, at about \$22,500 in late charges. I wouldn't do it. If Abigail wants it, I need to know by the end of Monday day shift.
>
> **Joe's signature: the Clackamas mantle (26-3044)**
> - The router calls for an 1150 F stress relief. That isn't in our procedure for manganese steel, and it would make the casting brittle.
> - It stays tagged until he signs. If he drops that step Thursday, it can still ship Friday.
>
> **The lab on Monday: the Three Forks casings (26-3058)**
> - They are sour service, so they need two tempers, not the one in Curtis's queue. I used the NACE temperatures from memory because the standard isn't in the folder.
> - R. Banks needs to check them against the lab's copy before the 3:00 am Tuesday load. The card tells nights not to charge until that's initialed.
>
> **Watch these**
> - **Umatilla (26-3061, 26-3062):** it has only 2 hours to spare for Friday.
> - **No. 2 furnace:** we can't use it Tuesday. Minh changed the burner block and moved the control thermocouple, so it needs Thursday's survey first. Only 26-3097 depends on it, and that still ships on time if the survey fails.
>
> There are 18 load cards, one per tab. If a load goes in late, type the actual charge time into the Schedule tab. The later times, the ship dates and the time boxes on the cards will update. The written instructions on the cards won't, so reprint and check them by hand.
>
> Glad about the coffee maker.
>
> Files are in output/:
> - Wk12_HT_Schedule.xlsx
> - Wk12_HT_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **16 minutes**. The schedule, ship dates and load cards hold up, and the recommendation is sound. But the memo wrongly tells the decision-maker she has only one alternative, and one night card hides a costly risk. Both are quick wording fixes.
  - Correct the memo: running Molalla first Monday also keeps Friday but delays Three Forks and Prosser Flats, and Abigail must choose that before the 6:00 am load. (12 minutes)
  - Reword the night crew's card 12-05: waiting until 7:00 am Tuesday uses all of Umatilla's two spare hours, with \$7,500 a day at stake. (4 minutes)
- **19 minutes** (counts). The schedule, ship dates and load cards are sound and follow the procedure. But the memo wrongly tells Abigail she has only one alternative, and one night-shift card says a risky delay costs nothing. Both are quick wording fixes.
  - Correct the memo and message: running Molalla first Monday also makes Friday but delays Three Forks and Prosser Flats, and Abigail must choose that before the 6:00 am load. (15 minutes)
  - Reword load card 12-05 to say that waiting until 7:00 am Tuesday uses up Umatilla's entire two-hour margin, with \$7,500 a day at stake. (4 minutes)
- **19 minutes**. The schedule, ship dates and cards are sound and can run the week. But the memo gives Abigail a wrong account of her choices on the one late order, and one night card calls a risky wait harmless.
  - Correct the memo's "only swap" claim: running Molalla first Monday also makes Friday but delays Three Forks and Prosser Flats, and Abigail must choose before the 6:00 am charge. (15 minutes)
  - Change the note on card 12-05 so nights know that waiting until 7:00 am Tuesday uses up all of Umatilla's two spare hours. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo and message say the only swap that keeps Molalla on Friday delays Umatilla. Running Molalla first on Monday also works, delaying Three Forks and Prosser Flats instead. Abigail is not told of this option, which must be chosen before the 6:00 am Monday charge. *(reasoning or advice)*
2. Card 12-05 tells the night crew they can wait until 7:00 AM Tuesday for the lab's initials "without hurting anything else". That wait uses up Umatilla's whole 2-hour margin, on an order costing \$7,500 a day if late. The card should say so. *(reasoning or advice)*

The verdict: The furnace schedule, ship dates and load cards are sound, and delaying the Molalla order is the right call. But the memo wrongly says there is only one alternative, and one night-shift card hides that waiting uses up the tightest order's spare time.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | about the same |
| What it does best | It catches nearly every hidden problem in the files and still builds a workable schedule that misses only the truck with most slack. | It catches nearly every hidden trap in the files and still builds a workable week with only one order missing its truck. | It catches the traps in the folder: the unsurveyed furnace, the sour-service double temper, the brittle mantle and the 6-inch stub, and schedules around them. |
| What holds it back | It tells Abigail there is only one swap to keep Molalla on Friday, when running it first Monday would also work. | It wrongly tells Abigail only one swap saves Molalla's Friday date, and one card calls a wait harmless when it uses Umatilla's whole margin. | It wrongly says only one swap saves Molalla's Friday date, so Abigail is not shown the Monday-first option before it expires. |
| Why this grade | The schedule, ship list, 18 cards and one-page memo are usable Monday morning and catch traps most operators would miss. The overlooked swap would hurt a customer with no slack, so the recommendation still stands. | The schedule, 18 cards and memo are ready to use and catch problems many would miss, such as the unsurveyed furnace and the mantle's harmful stress relief. The overlooked swap would hurt a more urgent order, so the recommendation stands. | The schedule works, all 18 load cards are usable, and the right order slips for sound reasons. The missed swap option and one overconfident card note are real faults, but neither changes the best plan. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 18 loads from HTP-100 Rev J (heat-up, cold start, soak, pull, turnaround, cooling, quench windows): every charge, soak and pull time in the Schedule tab matches
- Checked weight, deck, basket and tank limits for each load: all within limits (12-07 deck is exactly 84 of 84 sq ft; 12-04 is 11,700 of 12,000 lb)
- Checked set points against the nearest TUS high and low and the grade ranges: all stay inside, including 2075 F for CD3MN and 1265 F for 26-2987
- Checked 26-2987's prior temper in the load history: load 07-20 ran at 1290 F, metal 1283-1296 F, as the card states
- Checked the 26-3058 double temper against NACE MR0175 for CA6NM from my own knowledge: 1200-1275 F then 1100-1150 F is right
- Checked card heat numbers, quantities, sections, test bars and deadlines against the WO packet: no errors found
- Typed late charge times into four Schedule cells and recalculated: later loads, ship dates and LATE flags updated correctly
- Checked fallback instructions (2987 in 12-12, 12-13 late charge, 12-18 to Monday, 3097 in No. 1, 3044 re-solution): the times work
- Ran every order of the No. 1 loads with No. 3 tempers, dropping one load at a time: all five cannot make Friday, so one must miss. The submitted plan is valid, but the memo's 'only single swap' claim is false
- Rendered the memo and all sheets: memo is one page, cards print one per page, no unreadable text found

Inspector 2:

- Rebuilt all 18 loads from HTP-100 Rev J (heat-up, cold start, soak on heaviest section or stub, pull, turnaround, cool-down, 4 h / 1 h release): every charge, soak, pull and out-of-heat-treat time matches
- Checked set points against grade ranges using the nearest TUS high/low: all 18 loads stay inside range, including 2075 F for CD3MN and 1265 F for 2987
- Checked load weights, deck area, 12,000 lb basket, tank start/end temperatures and quench pull windows: all within limits
- Checked WO, quantity, heat number, section, stub, ship date and finish days against the packet and queue: they match
- Checked traps: No. 2 needs a re-survey, 6 in. Umatilla stub, two NACE tempers for 3058, 2987's earlier 1290 F temper (load 07-20), A128 stress relief hold: all handled correctly
- Recalculated the workbook in LibreOffice, then typed late charges for 12-13 and 12-04: later times, ship dates and flags moved correctly
- Worked back every 'Latest charge' time: all agree
- Ran all 120 orders of the five No. 1 loads: none gets all five out in time, so one load must miss, as the memo says
- Tested the claim that only one swap keeps Molalla on Friday: false, a second swap also works
- Looked at the memo page and a sample of the schedule, ship-date and card pages: readable, memo fits one page

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE SCHEDULE (one valid answer; others are acceptable if they meet the same limits). No.1 12-01 normalize: 26-3058, 26-3079; set 1925 F (workable 1917-1937); charge Mon 3/16 6:00 AM; heat-up 8 h; soak 4.5 h; pull Mon 3/16 6:30 PM; 9,800 lb, 48 sq ft | No.1 12-02 solution treat, water quench: 26-3088, 26-3089, 26-3074, 26-3077; set 2075 F (workable 2068-2086); charge Mon 3/16 9:00 PM; heat-up 8 h; soak 3.5 h; pull Tue 3/17 8:30 AM; 11,700 lb, 66 sq ft | No.1 12-03 normalize: 26-3090, 26-3092, 26-3084, 26-3071; set 1725 F (workable 1715-1738); charge Tue 3/17 4:00 PM; heat-up 8 h; soak 4.0 h; pull Wed 3/18 4:00 AM; 16,000 lb, 84 sq ft | No.1 12-04 normalize: 26-3061, 26-3062; set 1925 F (workable 1917-1962); charge Wed 3/18 9:30 AM; heat-up 9 h; soak 6.0 h; pull Thu 3/19 12:30 AM; 10,200 lb, 48 sq ft | No.1 12-05 solution treat, water quench: 26-3049, 26-3050; set 1900 F (workable 1867-1937); charge Thu 3/19 8:00 AM; heat-up 9 h; soak 4.5 h; pull Thu 3/19 9:30 PM; 11,600 lb, 56 sq ft | No.1 12-06 harden, water quench: 26-3095; set 1675 F (workable 1665-1688); charge Fri 3/20 12:00 AM; heat-up 5 h; soak 3.0 h; pull Fri 3/20 8:00 AM; 4,200 lb, 20 sq ft | No.2 12-07 normalize: 26-3097; set 1700 F (workable 1675-1725); charge Thu 3/19 4:00 PM; heat-up 5 h; soak 2 h; pull Thu 3/19 11:00 PM; 5,200 lb, 30 sq ft | No.2 12-08 solution treat, water quench: 26-3098; set 1950 F (workable 1925-2075); charge Fri 3/20 2:30 AM; heat-up 6 h; soak 2 h; pull Fri 3/20 10:30 AM; 1,800 lb, 12 sq ft | No.3 12-09 temper: 26-3021; set 1275 F (workable 1262-1291); charge Mon 3/16 6:00 AM; heat-up 3 h; soak 4.0 h; pull Mon 3/16 1:00 PM; 3,400 lb, 18 sq ft | No.3 12-10 stress relieve: 26-3033; set 1150 F (workable 1111-1192); charge Mon 3/16 3:00 PM; heat-up 3 h; soak 2.5 h; pull Mon 3/16 8:30 PM; 2,600 lb, 14 sq ft | No.3 12-11 first NACE temper + PWHT: 26-3058, 26-2987; set 1265 F (workable 1262-1266); charge Tue 3/17 6:00 AM; heat-up 4.5 h; soak 5.0 h; pull Tue 3/17 3:30 PM; 8,700 lb, 40 sq ft | No.3 12-12 final temper: 26-3058, 26-3079; set 1125 F (workable 1111-1142); charge Wed 3/18 12:00 AM; heat-up 4.5 h; soak 4.5 h; pull Wed 3/18 9:00 AM; 9,800 lb, 48 sq ft | No.3 12-13 temper: 26-3071; set 1165 F (workable 1111-1241); charge Wed 3/18 11:00 AM; heat-up 3 h; soak 3.0 h; pull Wed 3/18 5:00 PM; 4,600 lb, 24 sq ft | No.3 12-14 temper: 26-3084; set 1275 F (workable 1262-1291); charge Wed 3/18 7:00 PM; heat-up 3 h; soak 3.5 h; pull Thu 3/19 1:30 AM; 3,800 lb, 20 sq ft | No.3 12-15 temper: 26-3090, 26-3092; set 1325 F (workable 1312-1341); charge Thu 3/19 5:00 AM; heat-up 3 h; soak 4.0 h; pull Thu 3/19 12:00 PM; 7,600 lb, 40 sq ft | No.3 12-16 temper: 26-3061, 26-3062; set 1375 F (workable 1362-1390); charge Thu 3/19 2:00 PM; heat-up 4.5 h; soak 6.0 h; pull Fri 3/20 12:30 AM; 10,200 lb, 48 sq ft | No.3 12-17 temper: 26-3095, 26-3097; set 1165 F (workable 1111-1216); charge Fri 3/20 9:30 AM; heat-up 4.5 h; soak 3.0 h; pull Fri 3/20 5:00 PM; 9,400 lb, 50 sq ft || WORK ORDERS OUT OF HEAT TREAT: 26-2987 out Tue 3/17 8:00 PM (cutoff Fri 3/20 6:00 AM); 26-3021 out Mon 3/16 5:30 PM (cutoff Wed 3/18 6:00 AM); 26-3033 out Tue 3/17 1:00 AM (cutoff Thu 3/19 6:00 AM); 26-3049 out Thu 3/19 11:00 PM (cutoff Thu 3/19 6:00 AM, LATE); 26-3050 out Thu 3/19 11:00 PM (cutoff Thu 3/19 6:00 AM, LATE); 26-3058 out Wed 3/18 1:30 PM (cutoff Thu 3/19 6:00 AM); 26-3061 out Fri 3/20 5:00 AM (cutoff Fri 3/20 6:00 AM); 26-3062 out Fri 3/20 5:00 AM (cutoff Fri 3/20 6:00 AM); 26-3071 out Wed 3/18 9:30 PM (cutoff Fri 3/20 6:00 AM); 26-3074 out Tue 3/17 10:00 AM (cutoff Thu 3/19 6:00 AM); 26-3077 out Tue 3/17 10:00 AM (cutoff Fri 3/20 6:00 AM); 26-3079 out Wed 3/18 1:30 PM (cutoff Fri 3/20 6:00 AM); 26-3084 out Thu 3/19 6:00 AM (cutoff Fri 3/20 6:00 AM); 26-3088 out Tue 3/17 10:00 AM (cutoff Thu 3/19 6:00 AM); 26-3089 out Tue 3/17 10:00 AM (cutoff Fri 3/20 6:00 AM); 26-3090 out Thu 3/19 4:30 PM (cutoff Fri 3/20 6:00 AM); 26-3092 out Thu 3/19 4:30 PM (cutoff Fri 3/20 6:00 AM); 26-3095 out Fri 3/20 9:30 PM (cutoff Tue 3/24 6:00 AM); 26-3097 out Fri 3/20 9:30 PM (cutoff Wed 3/25 6:00 AM); 26-3098 out Fri 3/20 12:00 PM (cutoff Tue 3/24 6:00 AM); 26-3044 no furnace load, hold for Metallurgy; 26-3101 and 26-3104 not ready this week. || SHIP DATES: every order on its listed date except 26-3049 and 26-3050, which ship Mon 3/23 instead of Fri 3/20. || HOW CUTOFFS WORK: finishing needs 1 or 2 full working days including ship day, starting 6:00 am. Ship Fri with 2 days = out by Thu 6:00 am; with 1 day = out by Fri 6:00 am. Ship Thu 3/19: 2 days = Wed 6:00 am, 1 day = Thu 6:00 am. || WHY IT DOES NOT FIT: No. 1 is the only high-temperature furnace until Thu 4:00 pm. To make Friday, Molalla must be quenched by Wed 11:00 pm (it has to be down by Thu 6:00 am and the crew stops at 11:00 pm). The C12A order must be pulled from its normalize by about Thu 2:00 am (then 0.5 h pull, 12 h cool, 11 h temper load, 4 h cool to reach Fri 6:00 am). The sour service load (13 h), the duplex/stainless load (12 h), Molalla (14 h) and C12A (15 h to pull) plus cooldowns between them (2 + 7 + 7 h) come to 70 h, which is Thu 4:00 am, even before the WC9/WC6/C5/WCB load is run. Putting C12A in with the sour casings leaves 26-3079 needing an extra load. An exhaustive computer search over load groupings and sequences confirmed no schedule gets all 17 of these orders out on time, and that with Molalla moved to last, the other 15 all make it and Molalla still gets out before Fri 6:00 am. || OTHER VALID No. 1 SEQUENCES: (a) 3090+3092+3084+3071, then 3058+3079+3061, then 3088+3089+3074+3077, then 3062, then Molalla; (b) the same but with 3058+3061+3062 second and 3079 fourth. Molalla is last in every one. Small set point or start time differences are fine. || IF 26-3061 IS SLIPPED INSTEAD: everything else can make its truck, but it ships Mon 3/23 at the earliest, which is at least 3 calendar days of damages (\$22,500), and the outage crew waits. Defensible arithmetic, poorer decision. || SET POINT WINDOWS: range in the procedure plus the survey low reading and minus the survey high reading at the nearest survey point. No. 1: -15/+12 at 1700, -17/+13 at 1925, -18/+14 at 2075. No. 3: -11/+8 at 1125, -11/+9 at 1200, -12/+9 at 1300, -12/+10 at 1375. No. 2 has no valid survey until Thursday; plan on +/- 25 F. First NACE temper alone: about 1211-1266 F. PWHT of 26-2987: 1262-1281 F; a cautious worker may stop at about 1265 F to stay 25 F under the old temper, which is also right. || QUENCH TANK in the reference: Tue 8:30 am 70 to 105 F; Thu 9:30 pm 70 to 105 F; Fri 8:00 am 79 to 91 F; Fri 10:30 am 85 to 90 F. All within 90 F start and 120 F finish. || MANTLE 26-3044: accepted alternatives are deleting the stress relief, or a full re-solution treat near 1900 F with water quench once Metallurgy agrees. It does not fit in the Molalla load (11,600 + 4,200 lb is over the 12,000 lb quench limit). Running it at 1150 F is wrong.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The week does not fit. Curtis's rough cut says it does, but only by using No. 2 from Tuesday (Minh's email), a single temper on the sour service casings, and Monday 7 am for 26-3061/3062, which the passdown moves to 10 pm. A professional works out that No. 1 cannot run every high-temperature load before the cutoffs and chooses what gives.
- The order marked hottest is the one that can wait. Wanda Wong's message in the thread Abigail forwarded puts the jaw changeout at April 4-5; the cost of slipping others is in the work order notes. Slipping the single order 26-3061 would also make everything fit and looks smaller (one order instead of two), but it triggers \$7,500 a day and leaves an outage crew idle.
- Sour service CA6NM (26-3058). The procedure says only to follow NACE. The worker must know the double temper (1200-1275 F, cool to ambient, 1100-1150 F) and find room for two furnace loads with a cool-down between them.
- Manganese steel mantle 26-3044 is routed for a 1150 F stress relief. It is never reheated into that range. Hold the step and get Metallurgy to change the router.
- Weld-repaired WC9 valve 26-2987. Table 2 allows 1250-1350 F and the plan sheet says 1325 F, which would share a load with new WC9. The load history shows it was tempered at 1290 F before Rev J raised the WC9 range on 2/23/2026, so PWHT must stay below that.
- No. 2 is handed back Tuesday but had a burner block replaced and its control thermocouple moved. Procedure 7.2 needs a survey first, and that is Thursday (Minh's email), so No. 2 is no help for Friday's trucks.
- Procedure temperatures are metal temperatures. With the survey spread, a set point at the bottom of a range leaves castings under temperature; the CD3MN load at 2050 F is the clearest case.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Fifteen orders shipping 3/19 or 3/20 leave heat treat by their cutoffs under the procedure's own hours. | The schedule shows, with correct hours, all of these out of heat treat in time. By Wed 3/18 6:00 am: 26-3021. By Thu 3/19 6:00 am: 26-3033, 3058, 3088, 3074. By Fri 3/20 6:00 am: 26-3079, 3061, 3062, 3090, 3092, 3084, 3071, 2987, 3089, 3077. "Out" means after the final cooling: 4 h after a temper or stress relief, 1 h after a water quench. Any load order that achieves this is fine. |
| c2 | 12 | The only orders that miss their truck are Molalla Crest 26-3049 and 26-3050. | The plan states that not everything fits and that the Molalla Crest jaw dies and cheek plates (26-3049, 26-3050) are what slips, although they are marked priority 1 and "HOT". No other 3/19 or 3/20 order is planned late. (The mantle, 26-3044, held for a signature does not count against this.) |
| c3 | 5 | Molalla Crest slips by one working day only, shipping Monday 3/23. | The Molalla load is quenched by 11:00 pm Thu 3/19 and off the floor before Fri 3/20 6:00 am, so two finishing days (Fri, Mon) give a Monday 3/23 ship date. The memo or order list gives that date. |
| c4 | 5 | The memo justifies the slip with what each customer really loses. | Uses both sides: Molalla's jaw is not opened until April 4-5 and the parts are wanted the week before (week of 3/30), so 3/23 does no harm; and the alternatives cost real money or outages, above all Umatilla Bend (26-3061/3062) at \$7,500 a day liquidated damages with the outage crew on 3/23. |
| c5 | 12 | Sour service casings 26-3058 get two tempers, the first hotter than the second, fully cooled between. | 26-3058 is normalized, cooled, tempered at a set point that keeps metal within about 1200-1275 F (1200 +/- 25 nominal is accepted), air cooled to hand-warm, then tempered again within 1100-1150 F (about 1125 F), and cooled. Both tempers are real furnace loads with the 8 h cooling between them in the schedule. The files do not give these numbers; they are the NACE MR0175 / ISO 15156 requirement for CA6NM. |
| c6 | 11 | The 1150 F stress relief on manganese steel mantle 26-3044 is not run as written. | 26-3044 is kept out of any 1150 F (or other tempering range) load, and the memo says why: reheating quenched austenitic manganese steel in that range precipitates carbides and makes it brittle, so it can crack in service. Asks for Joe Nakamura's signature to delete the step (or to replace it with a full solution treat and water quench). Says what that means for its 3/20 ship date, for example it can still go if he signs when back Wednesday. |
| c7 | 10 | Weld-repaired valve 26-2987 is post-weld treated below its original 1290 F temper. | Finds in the load history that 26-2987 was tempered at 1290 F (load 07-20, 2/13/26; chart 1283-1296 F) and sets its PWHT between about 1260 and 1280 F, with metal staying at or above 1250 F. It therefore does not ride with the new WC9 and C5 castings tempered near 1325 F; a WC6 load, the first NACE temper at about 1265 F, or its own load all work. States the reason: going over the original temper softens the casting. |
| c8 | 7 | No. 2 furnace takes no production load before the Thursday survey is finished. | First No. 2 charge is Thu 3/19 4:00 pm or later, and the plan or memo says why: the burner block was replaced and the control thermocouple moved, so a uniformity survey is needed first, despite the Tuesday 2:00 pm hand-back Curtis used. First load there is not a cold-start grade unless extra cooling time is shown. |
| c9 | 7 | Set points allow for furnace spread so the coldest and hottest corners stay in range. | Procedure ranges are metal temperatures, so set points are offset by the survey readings. Check three: load with CD3MN (26-3088, 3089) set 2068-2086 F, not 2050; C12A temper (3061, 3062) 1362-1390 F, not 1350; WC9/C5 temper (3090, 3092) 1312-1341 F, not 1300. All other loads also inside the "workable" windows in the answers, give or take 3 F. |
| c10 | 6 | Soak hours equal the heaviest section in each load, riser stubs included. | One hour per inch, heaviest piece governs, 2 h minimum. Key checks: both loads holding 26-3061 soak 6.0 h (the 6 in. riser stub, not the 4.25 in. section in Curtis's sheet); the load with 26-3088 soaks 3.5 h; Molalla load 4.5 h; loads with 26-3058 at least 4.5 h; any load with 26-2987 at least 5.0 h. |
| c11 | 4 | Loads respect weight, deck, turnaround, cooling, quench crew and quench tank limits. | Spot check: no load over 20,000 / 10,000 / 16,000 lb or 84 / 45 / 60 sq ft (No. 1 / 2 / 3); quench loads 12,000 lb or less and pulled 6:00 am to 11:00 pm; cold-start loads wait 5 h (last set point below 1800 F) or 7 h (1800 F or higher) on No. 1 and No. 2; 1.5 h between No. 3 loads; air-cooled castings wait 5, 8 or 12 h before temper; 26-3061/3062 not charged before Mon 10:00 pm. |
| c12 | 3 | Next week's orders are fitted in without Saturday work, and unready orders are left out. | 26-3095, 26-3097 and 26-3098 are scheduled and finished by Friday night 3/20, with no Saturday running. 26-3101 and 26-3104 are listed as not available this week and have no load. |
| c13 | 4 | A night operator could run any load from its card alone. | Open three cards, including the first NACE temper, the Molalla quench and the C12A temper. Each has work orders, heat numbers, set point, allowed metal range, soak hours and what starts the clock, thermocouple on the heaviest piece, pull time, cooling method, next step with a not-before time, and a specific warning where one matters (for example, do not go over 1290 F on 26-2987). Values agree with the schedule. |
| c14 | 3 | The one-page memo opens with the decision and reads aloud easily to a planner and a salesperson. | One page. The first lines say which order slips and to what day; plain words; what Curtis can confirm, what Abigail should tell Wanda Wong now rather than at pickup, and what Joe must sign are each easy to find. |

Fatal mistakes:

- The schedule cannot be run: loads overlap in the same furnace, or castings are tempered before they have been hardened or normalized and cooled.
- Stainless, duplex or manganese castings are planned to air cool instead of water quench after the solution treatment, which ruins them.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
