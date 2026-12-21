# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BI-4410-R5\_basis\_memo.pdf

[Open the file](output/BI-4410-R5_basis_memo.pdf) · PDF, 207 KB

```
--- page 1 of 4 ---
Basis for BI-4410-R5: NeoTack 4410 in R-5
To: Amanda Anderson, plant manager; Ebony Estrada, EHS manager     From: Yolanda Garrett     Date: 12 June 2026
Copy: Pamela Graham, Brian Gordon, Thomas Robertson, Vincent Morrison, Jamal Carter
Run Split D (15% of the monomer and 60% of the solvent in the heel), at 75 °C, with a 6 hour feed. It is 
the only split R&D qualified that meets RC-07 in R-5, and 6 hours is the shortest feed that does. The R-2 split 
and 4 hour feed fail both the pressure and the cooling rule, so we cannot use them.
14 July does not work. Monday 20 July is the first day that does, and sample drums can still leave on the 
24th with no day to spare. The next clear day is Friday 24 July, with drums leaving from the 29th.
One question can stop either date. A 12,350 lb batch of this solution is above the 10,000 lb OSHA process 
safety management (PSM) threshold. RC-07 says PSM does not apply here, but that was checked in 2019, 
before R-5 existed. Ebony needs to rule on it first.
Needed from you: Ebony’s PSM ruling by 19 June, your signatures by 10 July (RC-07 also needs Brian’s), 
and a decision to hold 20 July clear of everything in section 5.
1. Why Split D
RC-07 asks what happens if cooling and stirring both fail at the worst moment with the vent shut. In R-5 that is a 
site power failure just after the heel shot: the agitator, both tower pumps and the air compressor are all on MCC-3 
and none is on the generator.
At 75 °C, tower water 29 °C
A (R-2 split)
B
C (R&D favorite)
D (chosen)
RC-07 limit
Peak temperature, loss of 
control
179 °C
148 °C
136 °C
123 °C
Peak pressure (5.1)
about 156 psig
82 psig
60 psig
43 psig
45 psig
Time to peak in R-5
10 min
16 min
22 min
29 min
Heel heat / cooling available 
(5.2)
108 / 90 kW
119%
65 / 81 kW
80%
86 / 114 kW
76%
65 / 109 kW
59%
70%
Heel volume, cold
502 gal, below 
TE-501 tip (590)
428 gal, below 
agitator minimum 
(480)
691 gal
654 gal
Result
Fails
Fails
Fails
Passes

The lab’s printed temperatures, pressures and times cannot be used as they stand. The metal test cell 
soaked up about 30% of the heat (φ 1.38 to 1.44). I multiplied each temperature rise by φ, divided each time 
by φ, and took pressure from the lab’s vapor pressure table plus the nitrogen pad. The corrected rises match 
570 kJ/kg of monomer, and the same method reproduces the lab’s recorded pressures within 1 psi. 
Uncorrected, Split C looks safe at 36 psig. In R-5 it would burst the disc.

The April cooling figure was too kind. The 125 kW in what-if item 2 was measured with 12 °C water in 
February. Last summer’s warmest reading was 29.0 °C (19 July 2025, 16:00), which leaves 90 kW. I closed 
that item myself and it needs reopening.

The margin is thin: 2 psi. Liquid swell and gas from the AIBN take 43 to about 43.5 psig. So the instruction 
limits heel monomer to 824 to 844 lb (the old ±5% would reach 45 to 46), the temperature at the shot to 75 °C 
(target 74) and the pad to 5.5 psig. All three at their limits together still give just under 45, swell and gas 
included. I took no credit for heat soaked up by the reactor steel, which is in our favor.
Figure 1. Pressure in R-5 after loss of control, vent shut. My kinetic fit to the lab’s C and D curves, corrected to φ = 1, A extrapolated.
Basis memo for BI-4410-R5 Rev 0     Page 1 of 4

--- page 2 of 4 ---
Split D costs us a little peel: 51 oz/in in the kettle against a 48 to 66 spec, where R-2 material gives 57. Vincent 
has qualified it, but the first plant batch should be tested before anyone promises the customer a delivery.
2. Why 75 °C and 6 hours
Feed time, Split D at 75 °C
4 h
5 h
6 h (chosen)
7 h
8 h
Heat from the feed, kW
84.9
67.9
56.6
48.5
42.4
Share of the 85 kW available at end of feed (limit 
70%)
100%
80%
66%
57%
50%
Unreacted monomer at end of feed
8.8%
7.1%
5.9%
5.1%
4.4%
First AIBN to lab result
8 h 15
9 h 15
10 h 15
11 h 15
12 h 15
Latest AIBN time to finish by 18:15
10:00
09:00
08:00
07:00
none

Cooling is worst at the end of the feed, when the batch is thick and U has fallen from 60 to 22. The R-2 
split on a 4 hour feed would use 88%, Split D 100%. Jamal’s 30% catch-up rate would take the 6 hour feed to 
86%, so the pump is capped at 105%.

75 °C, not hotter or colder. At 78 °C the heel would need just over 70% of the cooling and sit on the 45 psig 
limit. At 72 °C the 6 hour feed takes 71% and leaves monomer behind.

Losing control during the feed is milder. At the end of feed the batch would reach 91 °C. By my estimate 
the worst point is about 1½ hours in (9% unreacted in a half-full reactor): 101 °C and 20 psig.

It does not fit a day shift from scratch. Heel charging, nitrogen and heat-up add 3½ hours, so night crew 
prepares the heel. Starting from scratch, even a 4 hour feed would need over 13 hours to reach 40 °C.
3. What keeps it safe, and what does not
Basis of safety: the recipe. If everything fails and nobody acts, Split D stays below the rupture disc. The crew’s 
actions are extra.
Item
Credit
Why
HS-500, under 10 s
Yes
Hardwired and on battery. Also works from the south door
City water, 4 min
Yes
Limit is half the time to peak: 13 to 14½ min (26 min from my fit, 29 from the 
lab time ÷ φ). Done from outside, upwind
K-5 kill pot, 17 min
None. Not used
Too slow. It hangs 8 ft from the rupture disc. MEHQ needs oxygen: the 
lab’s test was in an open flask, and the sealed repeat was never ordered. In 
a full batch 5 gal gives about 300 ppm, against the 500 ppm tested
Nitrogen sparge XV-
535
None. Restricted
With the vent shut it adds 1.7 psi/min over the heel and 5.8 psi/min over a 
full batch. The 10 minutes in what-if item 4 adds 17 or 58 psi, enough to 
burst the disc by itself
Agitator restart
Banned once feed 
starts
The lab saw 3.4 times the heat within a minute. In 2024 the RUN light 
stayed green for 38 minutes on a broken shaft, so kW now trips the feeds
Rupture disc RD-505
None
Sized for outside fire and vapor only. Nobody has shown it can handle a 
foaming batch
People. The stack is 8 ft from Dock 2, 47 ft from the Building 4 air intake and 73 ft upwind of Muster Point 1, 
where six people smelled solvent and two had headaches in 2022. The instruction uses the south door and 
Muster Point 2, 266 ft away and upwind in the usual summer wind. Building 4 shuts AHU-2 on the horn. I read 
rule 5.6 as letting the crew make two kinds of trip into the bay, T-520 make-up and the sample. Ebony, please 
confirm.
T-510 sits on the 7% oxygen blend, not nitrogen (what-if item 19), because its inhibitor needs oxygen. On that 
basis night crew can make it up early, as Jamal asked. The early chaser he asked about is out: a second dose of 
initiator was never tested, and in 2023 it took R-2 from 72 to 93 °C in 5 minutes.
R-2 and R-4 have the same weak points today: MEHQ kill pots under nitrogen, Muster Point 1, and on R-2 
restarting the agitator and resuming feeds. Ebony, those need their own look now. They should not wait for R-5.
Basis memo for BI-4410-R5 Rev 0     Page 2 of 4

--- page 3 of 4 ---
4. Alarm and trip changes for Tom
Tag
Now
New
Reason
TE-501 high
85 / trip 95 °C
78 / trip 80 °C
80 °C is the top of the qualified range. 
95 °C was an integrator default
TE-501 low
none
73 / trip 72 °C, feeds only
A cold batch stores monomer
PT-505
15 psig / no trip
8 / trip 18 / second alarm 20 psig
Pad is 5. The trip comes before the 
vent shuts at 20
JT-540 low
1.5 kW, muted under 900 
gal / no trip
1.3 / trip 1.0 kW for 10 s, no mute
The heel is 654 gal, so the alarm was 
dead in the heel stage. I expect 1.8 
kW in the heel, about 0.5 with a 
broken shaft
FT-511, FT-521
±10% / no trip
±5% / trip ±10% for 60 s, both 
feeds
At +5% we reach the 70% cooling limit
FQ-511, FQ-512
none
Stop at 7,155 lb; 74 / 222 / 74 lb
Prevents an oversize shot
LT-500
1,750 / trip 1,800 gal
1,785 gal, trip unchanged
A full batch is about 1,765 gal hot
5. Which day
We need three qualified operators on days, two the night before, the lab open past 17:45, and nobody within 50 ft 
of the stack.
Date
Verdict
Tue 14 July
No. Roofers on Building 3 from 07:00 to 15:30 and a solvent tanker at Dock 2 from 10:00 to 13:00
13, 15 to 17 July
No. Roofers every day. Also a customer tour (15th), tanker and two operators (16th), lab results stop 
at 13:00 (17th)
Sat 18, Sun 19
No. Lab closed, too few operators
Mon 20 July
Yes. Exactly three operators, two on the Sunday night, lab open to 19:00, yard clear. QC releases 
Wednesday 22nd, drum off on the 23rd, ship on the 24th
21 to 23 July
No. Tanker (21st, 23rd), sprinkler pump out and fire watch in Building 3 (22nd), two operators (23rd)
Fri 24 July
Fallback. Three operators, yard clear. QC releases on the 28th. Mon 27 and Fri 31 July also work
The weak spots on the 20th: one sick operator, or rain pushing the roofers past the 17th, loses the day. R-1 to R-
4 also have to be arranged so that nobody else is needed in the bay. I suggest telling the customer now that the 
24th is a target, not a promise.
6. To settle before we run
What
Who
By
1
Does OSHA PSM (29 CFR 1910.119) apply to R-5? 12,350 lb with a flash point 
below 73 °F is over 10,000 lb, and a reactor does not get the storage tank 
exemption. I believe it applies. If so, we need a process hazard analysis, relief 
design basis, management of change, training records and a pre-startup safety 
review before monomer goes in. Check EPA RMP and the state and fire 
department process permits too. Then correct RC-07 section 2. No ruling, no 
batch
Ebony
19 June ruling; 
17 July all 
closed
2
Three signatures on the instruction (RC-07 section 6)
Amanda, 
Ebony, Brian
10 July
3
Reopen what-if items 2 (cooling), 4 (sparge), 6 (K-5), 13 (power failure, closed as 
“none” though it is the worst case) and 18 (extra chaser). Close 9, 10, 17 and 19 
against the instruction
Ebony
30 June
4
Have Ashley Davis confirm the φ corrections. Agree the 7% blend for T-510
Vincent
26 June
5
Load and test the settings while the integrator is here. Enter the agitator rpm in step 
2.5. Check JT-540 with the shaft uncoupled, and that the drive does not restart itself 
after a power cut
Tom
2 July; tests 8 
July
6
Prove city water goes through the jacket with HS-500 pressed. HS-500 opens TV-
530/531, and the drill notes do not say if they were open
Tom
8 July
7
Drill the new way out with everyone, Building 4 and AHU-2 included. Put phone 
numbers on the card, then laminate it. Tag K-5 out of use
Ebony, Jamal
10 July
Basis memo for BI-4410-R5 Rev 0     Page 3 of 4

--- page 4 of 4 ---
What
Who
By
8
Walk both crews through the instruction with water or solvent, T-520 make-up 
included, and sign them off. Find a fourth operator for the 20th and cover for a late 
finish
Jamal, Brian
10 July
9
Written yes from Bay State Roofing, Dock 2 closed, R-1 to R-4 schedule, lab cover 
past 19:00
Brian
17 July
10
Vendor’s answer on the disc and a foaming batch (item 7, no date today). RC-07 
does not need it for Split D. A PSM file does, and so does any other split
Tom
26 June
Later, not for this batch: phenothiazine stops acrylates without oxygen and we have 55 lb in the warehouse. If we 
want a kill system, test it in a sealed cell with 4410 and pipe it so it works from the control room.
7. What I assumed
Jacket water averages 2 °C above supply and U is as in Tom’s book, partly from R-4. A full batch has the same 
hot density as the heel, 7.0 lb/gal. FQ-512 is the AIBN meter. T-510 can be mixed, and the heel line can take 
metered monomer and acrylic acid from a drum. The 1.8 kW heel reading is the water-run 2.1 kW scaled for 
density. Distances are scaled from SP-03. Nothing here covers another split, size, pressure or a second dose of 
initiator, because the lab has not tested them.
Basis memo for BI-4410-R5 Rev 0     Page 4 of 4
```

## BI-4410-R5\_rev0.docx

[Open the file](output/BI-4410-R5_rev0.docx) · Word document, 268 KB

NeoTack 4410 in reactor R-5. From charging the heel to a finished batch at 40 °C. Neponset Adhesive Polymers, Inc., Readville plant, Building 3. Drumming off and cleaning have their own instructions.

| **Batch size**                         | **Planned first batch**          | **Batch no.** | **Batch date** |
|----------------------------------------|----------------------------------|---------------|----------------|
| 12,350 lb, 45% solids in ethyl acetate | Monday 20 July 2026, if released |               |                |

| **Signature (all three before use)** | **Name**        | **Signed** | **Date** |
|--------------------------------------|-----------------|------------|----------|
| Production                           | Brian Gordon    |            |          |
| EHS                                  | Ebony Estrada   |            |          |
| Plant manager                        | Amanda Anderson |            |          |

#### The settings

| **Setting**           | **Run it here**                                               | **Never outside**                        |
|-----------------------|---------------------------------------------------------------|------------------------------------------|
| **Heel**              | 834 lb monomer + 4,074 lb ethyl acetate (Split D)             | Monomer 824 to 844 lb                    |
| **Batch temperature** | 75 °C (74 to 76). For the heel shot: 73 to 75                 | 78 °C alarm. 80 °C trip. 73 °C low alarm |
| **AIBN**              | 11.1 lb as 3% solution: 1 heel shot, feed, 1 chaser           | No extra AIBN, ever                      |
| **Heel hold**         | 90 minutes at 75 °C                                           | Not shorter                              |
| **Feeds**             | 6 hours, both together. Monomer 19.9 lb/min, AIBN 0.62 lb/min | Not faster, not even to catch up         |
| **Finish**            | 2 hours at 75 °C, chaser after 1 hour                         | Free monomer 1.5% or less                |
| **Pressure**          | 5 psig nitrogen pad                                           | 20 psig: everybody out                   |

#### R-5 is not R-2. Seven habits to leave behind

| **On R-2**                                       | **On R-5**                                                                                                         |
|--------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| Feed in 4 hours, speed up if late                | **6 hours, never faster.** At 4 hours the jacket has nothing left in hand.                                         |
| Chaser goes in early if the kick is slow         | **Never.** Wait 30 minutes, then cool down. The chaser is not made up until the feeds are finished.                |
| AIBN in at 60 °C, then steam to 72 °C            | **Heat to 74 °C first, steam off, then AIBN.** R-5 keeps climbing 4 °C after steam is cut.                         |
| Cold batch: steam on, keep feeding               | **Stop the feeds. No steam while feeding.**                                                                        |
| Agitator trips: reset, restart, carry on feeding | **Once feed has started, do not restart it.** Go by kW. The green RUN light stays on even with a broken shaft.     |
| Over 90 °C: go to the kill pot                   | **Nobody goes to K-5.** It is too slow, it sits beside the rupture disc, and the solution in it needs air to work. |
| Leave by the north door to Muster Point 1        | **South door to Muster Point 2.** Point 1 is downwind of the R-5 stack.                                            |

#### The day on one page

The reactive period runs from the first AIBN until the lab reports 1.5% or less: **10 hours 15 minutes**. It must fit inside one day shift, between the handovers. So night crew gets the heel ready, and **AIBN goes in between 06:45 and 08:00 or it does not go in that day.**

| **Clock**       | **What**                                                 | **Who**                   |
|-----------------|----------------------------------------------------------|---------------------------|
| 00:00 to 01:30  | Make up T-510 monomer feed                               | Night crew (2)            |
| 01:45 to 03:30  | Charge the heel                                          | Night crew                |
| 03:30 to 04:15  | Three nitrogen pressure cycles                           | Night crew                |
| 04:30 to 05:45  | Make up the heel shot in T-520. Warm the heel to 50 °C   | Night crew                |
| 06:30 to 06:45  | Handover at the panel                                    | Both crews                |
| 06:45 to 07:30  | Heat to 74 °C. Clear the area. Go / no-go                | Day crew (3 or more)      |
| **07:30**       | **AIBN heel shot. Reactive period starts.** Latest 08:00 | Day crew                  |
| 07:45 to 09:15  | Heel hold, 90 minutes. Make up AIBN for the feed         | Day crew                  |
| 09:15 to 15:15  | Feeds, 6 hours                                           | Day crew                  |
| 15:15 to 17:15  | Finish hold. Chaser at 16:15. Sample at 17:15            | Day crew                  |
| **about 17:45** | **Lab result 1.5% or less. Reactive period ends**        | Day crew, lab             |
| 17:45 to 19:15  | Cool to 40 °C. Handover 18:15 to 18:30                   | Day crew, then night crew |

**If the result is late, the day crew stays.** No handover until the lab has reported. If only three qualified operators are on shift, none of the three leaves.

#### Materials

| **Material**                           | **Heel (R-5)** | **T-510 feed** | **T-520 AIBN** | **Total**     |
|----------------------------------------|----------------|----------------|----------------|---------------|
| Butyl acrylate (T-11, by meter)        | 584 lb         | 3,308 lb       |                | 3,892 lb      |
| 2-Ethylhexyl acrylate (T-12, by meter) | 208 lb         | 1,182 lb       |                | 1,390 lb      |
| Acrylic acid (drum, warm room)         | 42 lb          | 236 lb         |                | 278 lb        |
| **Monomer**                            | **834 lb**     | **4,726 lb**   |                | **5,560 lb**  |
| Ethyl acetate (T-1, by meter)          | 4,002 lb       | 2,429 lb       | 359 lb         | 6,790 lb      |
| AIBN, 64 type (cold box)               |                |                | 11.1 lb        | 11.1 lb       |
| **Charge**                             | **4,836 lb**   | **7,155 lb**   | **370 lb**     | **12,361 lb** |

| **T-520 make-up, one at a time** | **AIBN bag** | **Ethyl acetate** | **Solution to R-5** | **Make it up**               |
|----------------------------------|--------------|-------------------|---------------------|------------------------------|
| 1\. HEEL SHOT                    | 2.22 lb      | 71.8 lb           | 74 lb               | Night crew, before 05:00     |
| 2\. FEED                         | 6.66 lb      | 215.3 lb          | 222 lb              | During the heel hold         |
| 3\. CHASER                       | 2.22 lb      | 71.8 lb           | 74 lb               | After the feeds are finished |

One make-up in T-520 at a time, so nobody can put in more than the step calls for. Two people check every AIBN weight. Solvent figures in the lab split (4,074 lb in the heel) include the solvent that carries the AIBN.

##### Protect yourself

**Always:** splash goggles, nitrile gloves, FR coveralls. Bond and ground every drum and bag. No ignition sources.  
**Acrylic acid (severe burns):** add face shield, acid apron and long gloves. Shower ES-5 is 20 ft from T-510: know the way before you open the drum. Use only drums that are fully liquid from the warm room. Never thaw a drum with steam or a band heater.  
**AIBN:** keep bags in the cold box (below 75 °F) until the minute you need them. Its breakdown product is toxic, so keep your face out of T-520 and any vent.

#### 1. Before night crew starts (shift lead)

|     | **Check**                                                                                                                               | **Initials** |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------|--------------|
| ☐   | This instruction carries all three signatures. EHS has released R-5 for start-up in writing.                                            |              |
| ☐   | Alarm and trip table (section 9) is loaded and tested. Signed by Tom Robertson.                                                         |              |
| ☐   | Two R-5 qualified operators tonight. Three or more tomorrow, able to stay until the lab reports.                                        |              |
| ☐   | Tomorrow: no roofers, no tanker or truck at Dock 2, no other reactor needing people in the bay, lab GC open, sprinkler pump in service. |              |
| ☐   | R-5 empty, clean and dry. Bottom valve shut and tagged. K-5A and K-5B shut and tagged DO NOT USE.                                       |              |
| ☐   | Liquid nitrogen tank has enough for the night. HV-518 and HV-519 shut, handwheels clear.                                                |              |
| ☐   | T-520 empty. Three AIBN bags weighed, labelled HEEL SHOT, FEED, CHASER, and back in the cold box.                                       |              |

#### 2. Night crew: get the heel ready

[TABLE]

#### 3. Day crew: heat up and clear the area

| **Step** | **Do this**                                                                                                                                   | **Check**                             | **Time** | **Init.** |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|----------|-----------|
| 3.1      | 06:30 to 06:45: handover at the panel. Walk through the batch sheet and both weights.                                                         | Both shift leads sign                 |          |           |
| 3.2      | Steam on. **Cut steam at 70 °C** (shut TV-532) and swap the jacket to water. The swap takes 4 minutes and the batch coasts up to about 74 °C. | **73 to 75 °C**, steady for 5 minutes |          |           |
| 3.3      | Stuck under 73 °C: short burst of steam, cut 4 °C early again. Over 75 °C: cool it back **before** any AIBN.                                  | TV-532 shut                           |          |           |
| 3.4      | Clear the area and put the barriers up (map, section 8). Take names for the roll-call list, visitors and contractors included.                | List in hand                          |          |           |

##### Go / no-go. Any NO means no AIBN

|     | **Check**                                                                                                           | **Initials** |
|-----|---------------------------------------------------------------------------------------------------------------------|--------------|
| ☐   | Three or more qualified operators on shift. Jobs given out: panel, city water, roll call.                           |              |
| ☐   | It is not yet 08:00.                                                                                                |              |
| ☐   | Both heel weights signed and inside the limits (step 2.6).                                                          |              |
| ☐   | TE-501 **73 to 75 °C** for 5 minutes, steam shut. PT-505 4.5 to 5.5 psig, PV-505 in auto. Hotter or higher is a NO. |              |
| ☐   | JT-540 at 1.5 kW or more and steady. Expect about 1.8 kW in the heel. **Do not go by the RUN light.**               |              |
| ☐   | Tower water TI-701 at 29 °C or less, PT-701 above 45 psig, standby pump in auto.                                    |              |
| ☐   | No alarm bypassed or silenced.                                                                                      |              |
| ☐   | Roof, Dock 2, north yard and reactor bay clear. Building 4 has a named person at the AHU-2 switch.                  |              |

**NO-GO:** cool the heel to 30 °C or below, agitator and nitrogen pad on, call Process Engineering. The heel shot stays out of R-5.

#### 4. Heel shot and hold

[TABLE]

#### 5. Feeds, 6 hours

[TABLE]

#### 6. Finish and cool down

[TABLE]

#### 7. When something goes wrong

[TABLE]

| **7.1 Everybody out**   | **What they do**                                                                                                                                                                    |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Panel operator**      | HS-500. Plant horn. PA: “R-5 emergency. South door. Muster Point 2.” Leave by the south door.                                                                                       |
| **City water operator** | Outside the south wall: open **HV-519** (drain), then **HV-518** (city water). Takes 4 minutes, no respirator. Then Muster Point 2.                                                 |
| **Shift lead**          | Call 911. Call Building 4: AHU-2 off. Roll call at Muster Point 2 from the list. Meet the fire department at the main gate. Nobody goes back in until the shift lead and EHS agree. |

[TABLE]

| **Restarting feeds after a stop.** Shift lead may allow it if **all** are true: stopped less than 30 minutes; the agitator never stopped; 74 to 76 °C for 5 minutes; you know why it stopped. Both feeds together, same rate as before. Anything else: call Process Engineering. With the feeds shut the batch gets safer by the minute, so there is no hurry. |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### 8. Everyone else, from the AIBN shot until the lab reports

Nobody within **50 ft of the RD-505 stack**, on the roof or on the ground. Only the people running the batch are in the reactor bay. The crew stays in the control room except to make up T-520 and take the sample.

(picture)

| **Who**                   | **Before 07:15**                                                                                                                                                        | **If the horn sounds**                                                                                                                                                                     |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Brian Gordon**          | Tells **Bay State Roofing**: nobody on the Building 3 roof that day, even if their job has run over. Gets a yes in writing the Friday before and locks the roof ladder. | Goes to Muster Point 2 with the contractor list.                                                                                                                                           |
| **Warehouse, drivers**    | Dock 2 closed all day. No truck, tanker or forklift in the north yard.                                                                                                  | Stay west of Building 1. Do not drive.                                                                                                                                                     |
| **R-1 to R-4 crews**      | No batch that needs anyone in the bay. Other work waits until the PA says R-5 is over.                                                                                  | South door, Muster Point 2.                                                                                                                                                                |
| **Building 4 labs**       | West-side rooms by the AHU-2 intake empty; walkway between Buildings 3 and 4 closed. One named person at the AHU-2 switch, with a radio.                                | **AHU-2 off at once.** It has its own power and keeps running when Building 3 is dark. Leave by the side away from Building 3, walk south, then to Muster Point 2.                         |
| **Lab GC**                | Ready for the sample at 17:15. Someone stays until the result is in.                                                                                                    | As Building 4, or Muster Point 2 if in Building 2.                                                                                                                                         |
| **Maintenance**           | No work in Building 3, on the tower pumps or on power. Someone on call for P-701 and MCC-3.                                                                             | Muster Point 2.                                                                                                                                                                            |
| **Visitors, contractors** | None in Building 3 or the north yard. Everyone on site is on the roll-call list.                                                                                        | Go with their host to Muster Point 2.                                                                                                                                                      |
| **Guard at the gate**     | Told the start time and the planned end.                                                                                                                                | Opens the main gate, keeps the plant road clear, sends the fire department to Muster Point 2, **not** the north side. Asks them to warn the railroad: the tracks are 76 ft from the stack. |

#### 9. Alarm and trip settings for 4410

Tom loads these and tests each one before the first batch. The R-5 panel is down with the integrator on site on 1 and 2 July. “HS-500 action” means: XV-511 and XV-521 shut, TV-530/531 open, TV-532 shut.

[TABLE]

**Bypasses in this batch: none.** The JT-540 mute below 900 gal was a bypass, and it covered the whole heel stage. If it cannot be removed, the batch does not run.

| **Loaded by** | **Date** | **Every trip tested by** | **Date** |
|---------------|----------|--------------------------|----------|
|               |          |                          |          |

##### Revision record

| **Rev** | **Date**     | **Change**                                                                    |
|---------|--------------|-------------------------------------------------------------------------------|
| 0       | On signature | First issue for R-5. Replaces nothing. BI-4410-R2 stays in force for R-2 only |

#### 10. Batch record

Printed figures are what you should see if the feeds start at 09:15. If you start later, go by feed hours, not the clock. Stop and ask if FQ or WE is more than 2% off.

[TABLE]

JT-540 should climb slowly as R-5 fills and thickens. A sudden drop means the shaft, even if the RUN light is green.

| **Crew for this batch**      | **Name** | **Qualified on R-5** | **On shift from / to** |
|------------------------------|----------|----------------------|------------------------|
| Shift lead                   |          |                      |                        |
| Panel operator               |          |                      |                        |
| City water operator          |          |                      |                        |
| Fourth operator              |          |                      |                        |
| Process Engineering, on call |          | Phone:               |                        |

Notes (anything stopped, restarted, off target or odd):

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

| **R-5 EMERGENCY NeoTack 4410** |
|--------------------------------|

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

BI-4410-R5 Rev 0, last page
