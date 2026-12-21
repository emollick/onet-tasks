# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## R2-07\_emergency\_card\_MB-417.pdf

[Open the file](output/R2-07_emergency_card_MB-417.pdf) · PDF, 42 KB

```
R-2   MB-417   IF IT GOES WRONG
NOT SURE? HIT R-2 STOP
You don’t need to ask. Control room, top of stairs, door D1.
86 °C
R-2 STOP  (seed peak to 87 is OK)
90 °C
or agitator
off 10 min
SHORT-STOP
Lift guard. Hold red button 3 SECONDS.
Pot not emptying? Red handle HV-208.
Agitator off? Open HV-212 to mark first.
Radio Line 3: out by D2, south gate.
95 °C
fire, foam or
vapor in room,
LEL 20%, or
disc blows
EVERYBODY OUT
D1  to the flagpole.
Wind toward front lot: D2, south gate.
NEVER D3. Don’t go back for valves.
Pull station. Call 911.
COOLING
LOST
R-2 STOP. Then blue handles, in order:
216 SHUT   215 OPEN   214 OPEN
No feed on city water.
AGITATOR
OFF
Both feeds off. Start the clock.
Under 10 min: reset at HMI-2.
10 min: DON’T restart. Short-stop.
76 °C
too cold
PE OFF. Leave the initiator ON.
Back to 82 °C, hold 20 min, then half rate.
Never the steam bypass.
FEED OFF
60 MIN
Don’t restart. Call 617-555-0142
SOP-R2-07 Rev 0. Post at HMI-2 and top of R-2 platform stairs.
```

## SOP-R2-07\_Rev0\_MB-417\_in\_R-2.docx

[Open the file](output/SOP-R2-07_Rev0_MB-417_in_R-2.docx) · Word document, 176 KB

#### SOP-R2-07: MB-417 reaction stage in R-2 (1,000 gal)

| **Document**             | SOP-R2-07           | **Revision**      | 0                                          |
|--------------------------|---------------------|-------------------|--------------------------------------------|
| **Effective**            |                     | **Review due**    | 2 years after effective date               |
| **Owner**                | Process Engineering | **Trained roles** | Board operator, floor operator, shift lead |
| **Approved, Operations** |                     | **Approved, EHS** |                                            |

| **You do not need permission.** Anyone may stop the feed, hit R-2 STOP or fire the short-stop, at any time, without asking. Nobody gets in trouble for stopping a batch. Act first, then radio the board and the shift lead. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### 1. Purpose

How to run the MB-417 reaction in R-2 without hurting anyone, from heat-up to a cooled batch, and exactly what to do when something goes wrong.

#### 2. Scope

Starts with the kettle charged and the pre-emulsion (PE) made under SOP-R2-04. Ends with the batch at 60 °C, ready for the chase under SOP-R2-05. Does not cover cleaning or vessel entry (SOP-GEN-11) or lockout (SOP-GEN-06). MB-417 recipe on BS-417-R2 only.

#### 3. Who does what

| **Role**                     | **Job**                                                                                                                                                                       |
|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Board operator**           | Stays at HMI-2 from seed to end of cook-out. Runs feeds, watches temperature, keeps the feed log, the clock and the list of names on Line 3. Makes the radio and phone calls. |
| **Floor operator**           | Drops the initiator shot, walks the bay, works the field valves. Carries a rated radio on ch. 3.                                                                              |
| **Shift lead**               | Signs the hold points and the handover. Can be anywhere in the plant on ch. 3. Takes the head count.                                                                          |
| **On-call process engineer** | Answers **617-555-0142**. Decides any restart past a limit in Section 5.                                                                                                      |
| **Line 3 crew**              | Can run during the reaction. Leave by D2 when the board tells them.                                                                                                           |

Two people on R-2, one board and one floor, for the whole reaction. If you can’t put two on it, don’t start the seed.

**Yellow line:** from the initiator shot to the end of cook-out only the two R-2 operators go inside it. Shift lead or maintenance only if the board okays it by radio.

#### 4. Hazards and PPE

PE contains butyl acrylate, methyl methacrylate and methacrylic acid: flammable vapor, skin sensitizers, strong smell. Anyone already sensitized stays off this job. Ammonium persulfate (APS, the initiator) is an oxidizer and can set off asthma, sometimes hours later. Keep it away from PE and from the DEHA short-stop. Nitrogen can suffocate near the R-2 vent, an open manway or the sparge line. Hot latex sticks and burns: cool it under the shower, don’t peel it.

**The big one is unreacted monomer.** The batch is safe because the PE reacts nearly as fast as it goes in. Cold batch, no initiator or no mixing, and it piles up, then goes all at once. That is what happened in R-1 in July.

| **Task (full list on HS-417 Rev 3)**      | **Eyes and face**            | **Hands**                                 | **Body**                                            | **Breathing**            |
|-------------------------------------------|------------------------------|-------------------------------------------|-----------------------------------------------------|--------------------------|
| **In the bay, any time**                  | Safety glasses, side shields | None needed                               | FR shirt and pants, static-dissipative safety shoes | None                     |
| **Load V-213, drop the APS shot**         | Goggles and face shield      | Nitrile, 8 mil                            | Apron                                               | None                     |
| **Strainer change or any open PE line**   | Goggles and face shield      | Butyl, 14 mil. Nitrile lasts only minutes | Chemical apron and sleeves                          | Half mask, organic vapor |
| **PE leak under 5 gal and LEL under 10%** | Goggles and face shield      | Butyl, 14 mil                             | Chemical apron, boots                               | Half mask, organic vapor |

No hot work in the bay from PE make-up until the batch is under 60 °C. LP forklift stays in the drum aisle. Phones and non-rated radios stay outside the yellow line. Bond every metal PE container to the skid lug before opening it. No plastic pails for PE.

#### 5. Safe limits

[TABLE]

**If cooling quits and the feed stays on, how long have we got?** From 82 °C to 90 °C: about **10 min** at the start of full-rate feed, 12 min at 1 h, 15 min at 2 h, 20 min at the end. If it was already at 84 °C, as little as 7 min. Don’t spend it. Feed off first, then sort out the cooling. With the feed off the batch still climbs, by up to about 6 °C.

#### 6. Before you start

- Two R-2 operators named in the log for each shift the reaction runs into.

- Batch sheet BS-417-R2 issued and PE lot written in. Kettle charged.

- PE in T-204: 1,980 kg, under 30 °C, and it will still be under 24 h old when the feed ends.

- Initiator: 30 kg shot made up, used within 4 h. 124.5 kg cofeed in T-206, used within 12 h.

- **Short-stop pot V-208: 20 kg on the sight glass, 60 psig, label in date. Under 15 kg or under 50 psig, no start.** Red handle HV-208 shut.

- No interlock bypassed. A bypass needs a form signed by Operations and the on-call engineer, and none is given with PE in the line.

- Batch sensors TT-201A and TT-201B within 2 °C of each other.

- Chiller CH-1 supplying 15 °C, jacket loop pump P-211 at about 45 gpm. Steam bypass HV-211B chained and locked.

- City water on, and no city shutoff posted for today. Blue handles: HV-216 open, HV-215 shut, HV-214 shut.

- Nitrogen bottle pack on. Sparge valve HV-212 shut.

- Exhaust fan EF-2 running. LEL detectors reading under 10%.

- Clean strainer basket, bonded can and PPE laid out at the PE skid.

- Showers and eyewashes SS-1 and SS-2 checked this shift. D1 and D2 clear.

- Radios checked on ch. 3. On-call engineer answers the phone. Card R2-07 up at HMI-2 and at the top of the stairs.

**HOLD POINT 1. Shift lead signs the log before heat-up.**

#### 7. Procedure

**Heat-up and seed (about 2 h)**

1.  **Floor:** Nitrogen sweep on at 10 scfm (FI-203) for at least 30 min before any PE goes in. Then 2 scfm until the end of cook-out.

2.  **Board:** Agitator AG-202 to 45 rpm. Heat the kettle to 78 °C, jacket inlet no hotter than 85 °C. About 75 min.

3.  **Floor:** Load the 30 kg APS shot into V-213 with HV-213 shut.

4.  **Board:** Radio Line 3: “R-2 reaction is starting.” Get an answer back. Write down who is on the line. Everyone but the two R-2 operators out of the yellow line.

5.  **Floor:** HV-204 and HV-205 open. **Board:** Jacket loop to manual, 78 °C. Start P-205 in SEED mode. It stops itself at 99 kg, about 12 min. If it doesn’t, stop it by hand. If more than 110 kg went in, don’t add the APS shot. Call 617-555-0142.

6.  **Board:** Cold seed pulls the batch down. Wait until it reads 77 to 79 °C with the loop back at 78 °C, then tell the floor to drop the shot.

7.  **Floor:** Open HV-213, drain all 30 kg (about 5 min), shut HV-213. Radio “shot in”. **Board:** write the time. One shot only, ever.

8.  **Board:** Leave the loop in manual at 78 °C and watch for the seed to go. When the batch passes 81 °C, set TIC-201 to auto, 82 °C. It peaks at 84 to 87 °C, so the 86 °C alarm can come in here. That is normal in this step only. At 90 °C, short-stop it like any other time.

**HOLD POINT 2. No PE feed until the shift lead has signed that the seed has gone:** batch went from 78 to at least 81 °C with the jacket inlet no hotter than 78 °C, it looks blue-white, and it has settled back to 82 ± 2 °C. Should happen within 15 min of the shot. If not, Row L.

**Feed (4 h)**

9.  **Board:** Agitator to 60 rpm. Start the initiator cofeed at 0.498 kg/min. Once FIC-206 shows flow, start PE at **4.00 kg/min** for 20 min (80 kg).

10. **Board:** Raise PE to **8.19 kg/min** for 220 min (1,801 kg). That is the top. If you’re behind, stay behind.

11. **Board:** Agitator to 75 rpm when PE including seed reaches 1,000 kg, about 2 h in.

12. **Board:** Fill in the feed log every 20 min: PE, initiator, TT-201A, TT-201B, jacket inlet. Compare with the target columns.

13. **Floor:** Walk the bay every 20 min. Check lines, P-205 seal, strainer ST-205, sight glass, V-208 pressure. Radio the board when you go in and when you come out.

14. **Both crews:** Shift handover, face to face at HMI-2, with the feed steady. See the box below.

[TABLE]

**Rinse, cook-out and cool (about 2 h)**

15. **Board:** When PE is all in (1,980 kg with the seed), push the 30 kg DI water rinse through P-205, about 10 min. The initiator finishes at about 250 min.

16. **Board:** Close XV-205 and stop P-205. **Floor:** Shut HV-204 and HV-205.

17. **Board:** Agitator to 60 rpm. TIC-201 auto, 84 °C. Hold 84 ± 1 °C for 60 min.

18. **Board:** Radio Line 3: “R-2 reaction is over.” Nitrogen sweep off. Yellow line rule ends.

19. **Board:** Cool to 60 °C, about 50 min. Hand over to SOP-R2-05.

#### 8. If something goes wrong

**8.1 Three ways to stop, two ways to restart**

| **Stop**     | **How**                                                                                                                                                                                                 | **Use it for**                                                               |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| **PE OFF**   | At HMI-2: stop P-205, close XV-205. **Initiator stays on.** TIC-201 stays in auto.                                                                                                                      | Cold batch only                                                              |
| **BOTH OFF** | At HMI-2: stop P-205 and P-206, close XV-205 and XV-206. TIC-201 stays in auto 82 °C.                                                                                                                   | Strainer, initiator, agitator, sensor or sweep trouble                       |
| **R-2 STOP** | Mushroom button: A in the control room, B at the top of the stairs, C by door D1. Both feeds off, steam shut, full cooling. Agitator and jacket pump keep running. **It does not fire the short-stop.** | Too hot, cooling lost, leak, pressure, power, air. **Or if you’re not sure** |

After any interlock trip, stop P-205 and P-206 yourself. The trips shut the valves, not the pumps. **Start a clock every time a feed stops** and write the time down. Keep the agitator running.

[TABLE]

**Initiator check.** If the initiator ran while the PE was off, T-206 will run dry before the PE is all in. Work it out from the feed log:  
Minutes of initiator left = (124.5 − initiator fed) ÷ 0.498. Minutes of PE left = (1,881 − PE fed) ÷ 8.19, plus 10 for the slow restart.  
If the PE needs more than 10 min longer than the initiator will last, call 617-555-0142 now, while there is time to make more. Don’t turn the initiator down to stretch it. If T-206 runs dry, PE is off within 10 min (Row F).

**8.2 What you see and what to do**

[TABLE]

**8.3 Short-stop**

**It goes in when:** batch at 90 °C, for any reason. Agitator off 10 min. Pressure won’t come down (Row I). Or any time you think it should. Once it’s in, the batch is scrap. That’s fine.

| **1** | **Lift the guard and hold the red button 3 seconds.** HS-208A on the control room console, HS-208B at the top of the stairs.                                         |
|-------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **2** | Pot empties in under 60 s. Watch V-208 pressure fall (the low-pressure alarm will come in). **Not moving in 15 s: open red handle HV-208,** top of the stairs.       |
| **3** | Agitator on: leave it on. Agitator off: sparge HV-212 open to the marked stop.                                                                                       |
| **4** | R-2 STOP if it isn’t already in. Cooling lost: blue handles (Row E).                                                                                                 |
| **5** | Radio Line 3, drum staging and visitors: “Leave by D2, south gate.” (Section 9)                                                                                      |
| **6** | Call 617-555-0142.                                                                                                                                                   |
| **7** | Agitator was off: sparge at least 5 min, then, if it will run, reset it and start at 20 rpm.                                                                         |
| **8** | Cool to 40 °C, agitator on. Tag the reactor. **No more APS, no PE, no restart.** Product Development decides where it goes. Same for any batch that went over 90 °C. |

Can’t get it in before 95 °C: leave anyway.

#### 9. Emergency

| **When**                                                                                             | **Who leaves**                                                                                     | **Door** | **Where to**        |
|------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|----------|---------------------|
| Batch hits **90 °C**, or the **short-stop goes in**                                                  | Line 3, drum staging, visitors. R-2 operators may stay to finish the short-stop and cooling valves | **D2**   | South gate          |
| Batch hits **95 °C**, or RD-209 blows, or **LEL 20%**, or **fire**, or **foam or vapor in the room** | **Everybody, operators included.** No going back for valves                                        | **D1**   | Flagpole, front lot |
| Same, but windsock shows **wind toward the front lot**                                               | Everybody                                                                                          | **D2**   | South gate          |

**Never D3.** It opens into the north alley, where the catch tank vents. Windsock is over the south yard. You can see it from the D1 lobby and from D2.

(picture: R-2 bay plan showing exits D1 and D2, door D3 not to be used, stop buttons, short-stop and muster points)

- **Going out, whole bay:** if you’re at the console, hit R-2 STOP and hold the short-stop 3 s on the way. Pull station at D1 or D2. Radio “everybody out”. Board takes the Line 3 names.

- **Call 911** from outside: “Mother Brook Polymer, Readville, acrylic monomer,” and give the wind direction.

- **Head count:** shift lead at the flagpole. The senior person at the south gate radios their count to the shift lead.

- **Going back in:** after a D2 clear-out, when the shift lead says so: short-stop is in, batch is falling and LEL is under 10%. After everybody out, only when the Fire Department and EHS say so.

**Phone list**

| **Call**                                                               | **Number**                |
|------------------------------------------------------------------------|---------------------------|
| Fire, ambulance, release outside the building                          | 911                       |
| On-call process engineer                                               | 617-555-0142              |
| Ruth Luna, operations manager                                          | 617-555-0118              |
| Guadalupe Bowman, EHS (makes any call to the sewer authority or state) | 617-555-0126              |
| Mark Hunt, maintenance, day or night                                   | 617-555-0133              |
| Jason Dixon, shift lead, first shift                                   | 617-555-0151, radio ch. 3 |
| Delia Holmes, shift lead, second shift                                 | 617-555-0152, radio ch. 3 |

#### 10. Records

File the batch sheet, feed log, signed hold points, signed handover and the times of every feed stop, trip and restart with the batch packet. Keep 7 years. Any short-stop, any batch over 90 °C or any evacuation also gets a near-miss report.

#### 11. Revision history

| **Rev** | **Date** | **Change**                                          | **By**              |
|---------|----------|-----------------------------------------------------|---------------------|
| 0       |          | First issue. Answers NM-2026-014 actions 3, 4 and 5 | Process Engineering |

#### Where the numbers come from

For checking before sign-off. BHRC = calorimetry report 26-0417. TL = tag list TL-R2 Rev 4. BS = batch sheet BS-417-R2 Rev A. WO = walkdown WO-2608-033. **Judgment** = not measured or stated anywhere; Process Engineering’s call, please check it. Rule used throughout: no single failure takes the batch above 95 °C (BHRC 2).

| **Number**                                                 | **Why**                                                                                                                                                                                                                                                              | **Source**                                           |
|------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------|
| **PE off at 76 °C**                                        | Feeding at 76 °C leaves up to 11.5% of the monomer unreacted, worth 10.6 °C. Added to 82 °C, not to 76: 92.6 °C. At 73 °C it’s 82 + 14.7 = 96.7 °C, over 95, and past the 15% the rupture disc is sized for.                                                         | BHRC 3; TL RD-209, I-202                             |
| **79 °C, 10 min**                                          | Feeding at 79 °C gives 82 + 7.8 = 89.8 °C, so it’s tolerable for a while. July fell about 0.2 °C/min, so 79 to 76 is about 15 min.                                                                                                                                   | BHRC 3; TL; NM-2026-014. 10 min: **judgment**        |
| **Slow restart: 88 °C jacket, 20 min at 82 °C, half rate** | Run 13: back to 82 °C in 25 min, peak 84.9 °C. After 20 min steady, under 2% unreacted. No peak on restart at half rate.                                                                                                                                             | BHRC 3. 20 min at half rate, then full: **judgment** |
| **Feed off 60 min**                                        | Both feeds off then restarted at recipe rate. 60 min: 82 + 6.9 = 88.9 °C. 120 min: 82 + 14.3 = 96.3 °C, over the limit. Nothing tested in between, so we stop at 60.                                                                                                 | BHRC 5                                               |
| **PE no faster than 8.19 kg/min**                          | Report only holds for a 240 min feed or longer. At 8.6 the feed takes 229 min. Heat at 8.19 is 61 kW (8.19 × 1,500/1,980 × 590 ÷ 60). Jacket takes 1.3 × 52 = 68 kW at 1,100 L, so it’s at 90% early on. A 180 min feed makes about 78 kW and leaves 8.5% unreacted. | BHRC 2, 3, 8; BS; TL                                 |
| **10 min to 90 °C with cooling lost**                      | 61 kW into the batch with no heat taken out. 20 min into feed: 1,159 kg at 3.8 kJ/kg·°C = 0.83 °C/min. 1 h: 0.66. 2 h: 0.53. End: 3,070 kg at 3.1 = 0.38. Time = 8 °C ÷ rate. Ignores the cold PE, which would buy a little time.                                    | BHRC 2; BS; TL                                       |
| **Agitator 10 min**                                        | Feed stopped with it: off 10 min jumps 4 °C, off 20 min jumps 9 °C with heavy foam. With the feed left on, 9 °C after only 5 min. Lab says don’t restart after 10 min.                                                                                               | BHRC 6. 1 min of feed with no mixing: **judgment**   |
| **Cook-out agitator exception**                            | Under 1% unreacted 30 min after PE stops, worth less than 1 °C.                                                                                                                                                                                                      | BHRC Fig. 1. Rule: **judgment**                      |
| **Short-stop at 90 °C, before 92 °C**                      | At 90 °C with cooling gone, normal unreacted monomer takes it to 95.5 °C with both feeds off. Lab says going in no later than 92 °C. Batch over 90 °C is scrap anyway.                                                                                               | BHRC 7; WO (Yang)                                    |
| **15 kg in V-208**                                         | Works at 0.10% DEHA on 1,500 kg monomer = 1.5 kg DEHA = 15 kg of 10% solution. At 0.05% (7.5 kg) the batch took off again after 25 min. Full pot, 20 kg, is 0.13%.                                                                                                   | BHRC 7; TL                                           |
| **Sparge 5 min before mixing**                             | With sparge only, stopped in 4 min.                                                                                                                                                                                                                                  | BHRC 7. 5 min: **judgment**                          |
| **Initiator lost 10 min**                                  | 7.0% unreacted at 10 min, 9.5% at 20, 13.0% at 30. No interlock.                                                                                                                                                                                                     | BHRC 5; TL FAL-206                                   |
| **Seed: 81 °C in 15 min, loop held at 78 °C**              | Every good seed rose 3 °C within 15 min. BS step 6 has TIC-201 in auto 82 °C during the seed. That could warm the batch 4 °C on steam and look like a seed that has gone. So the loop stays at 78 °C until 81 °C.                                                    | BHRC 4. Change from BS: **judgment**                 |
| **Seed: phone at 30 min; 110 kg most**                     | Slowest seed in the lab took 27 min. 110 kg of PE is worth 11.8 °C, so 78 °C stays under 90 °C.                                                                                                                                                                      | BHRC 4, 2. **Judgment**                              |
| **Who leaves at 90, 95 °C, LEL 20%**                       | As set by EHS on 11 Aug. Foam starts at 96 °C.                                                                                                                                                                                                                       | WO (Bowman); BHRC 2; PID-R2-01                       |
| **Initiator check**                                        | Cofeed is 250 min of solution for 240 min of PE. A 45 min cold hold plus the half-rate step leaves it about 45 min short.                                                                                                                                            | BS; BHRC 5                                           |
| **Other timers in 8.2**                                    | Row G (2 min), Rows I, M and N (5 min), Row O, the 8 min in Row J, handover rules, and the re-entry rules in Section 9. No test data behind these.                                                                                                                   | **Judgment**; trip points from TL                    |
