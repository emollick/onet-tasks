# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Patrol\_2\_5\_7\_Troubleshooting\_Sheets.docx

[Open the file](output/Patrol_2_5_7_Troubleshooting_Sheets.docx) · Word document, 280 KB

For the hangar, Monday, March 16, 2026, 7:00. Worked from the squawk sheets through 3/12, Kavita’s email, the EDM downloads and the 3/13 fleet sheet. Nobody has had a wrench on these yet, so every cause below is a call to be proved by the checks.

[TABLE]

##### What’s wrong, at a glance

**All ten must be fixed before that airplane flies.** The last column is what can hurt somebody in the hangar.

[TABLE]

Already closed, nothing more to do: 2-141, 2-142, 5-118, 5-124, 7-093. (The DG job that closed 2-142 is the suspect in 2B.)

##### To order Monday morning

| **Item**                                      | **For** | **Where and when**                                                               | **Notes**                                                                                                                                                    |
|-----------------------------------------------|---------|----------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Muffler, 182 (exchange)**                   | P2      | Denver, 3 to 5 working days. Ordered Monday, that is about Thu 3/19 to Mon 3/23. | Order first thing. Shroud comes off at 7:00 to confirm. Ask if they supply the clamps and gaskets that go with it; our shelf list shows only flange gaskets. |
| **Alternator, 28 V 60 A**                     | P7      | Parts house. **Order by noon**, comes on Tuesday’s truck.                        | Do 7D checks 1 to 3 before noon if possible. P7 is down until Wednesday anyway, so a Tuesday order costs nothing.                                            |
| **Valve guide ream and wobble kit, Lycoming** | P7      | Ours. At Panhandle Aero, due back Wed 3/18.                                      | Not a purchase. Call and ask if they can send it sooner.                                                                                                     |

**Order only if the checks turn it up** (none of these is on the shelf): \#4 exhaust valve, guide or pushrod (7A); brake master cylinder or shimmy damper, if scored (7B, 7C); alternate static valve (2B); left mag repair or carb heat airbox parts (5A, 5B, 5C). Either of those last two takes Patrol 5 out of Tuesday.

##### How I’d start Monday

1.  **7:00, one person on Patrol 5.** Make the left mag safe first (5A), then \#3 plug (5B). It gets every spare hand until it’s done.

2.  **7:00, the other on Patrol 2.** Pull the muffler shroud (2A check 1) so the muffler order is confirmed.

3.  **Then Patrol 7, still cold.** Do the \#4 valve check (7A check 1). Keep the heater unplugged and don’t start it before that. Warm it up and the evidence goes away, which is how it got past us on 3/5.

4.  **Then both on Patrol 5.** One can do the carb heat (5C) while the other finishes the mag, as long as nobody moves the prop. One ground run proves all three.

5.  **Before noon,** the alternator bench checks on Patrol 7 (7D).

##### Before you touch them

| **Patrol 5** | **TREAT THE PROP AS LIVE WITH THE KEY OFF.** Hang a tag on it now: “MAG HOT, DO NOT TURN PROP.” Chock it, key out, and keep everyone out of the prop arc until 5A is fixed and checked.                                                                     |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Patrol 2** | **CARBON MONOXIDE.** No engine runs in the hangar. No cabin heat until the exhaust is fixed. If it has to run, do it outside with the CO alarm in the cabin.                                                                                                |
| **Patrol 7** | Pull the plug leads before turning the prop by hand. Disconnect the battery before touching the alternator. **Let all the air out of the nose strut before taking the torque links apart.** Don’t start it until the \#4 valve is checked and cleared (7A). |

**About the numbers.** “Last good” numbers are from the fleet sheet. A few limits aren’t in anything we have in the folder and are marked † (plug resistance, static leak rate, alternator ripple, Lycoming bulletins). They are common shop values; check them against the manual before you sign anything off.

#### Patrol 5, N6238N, Cessna 182R

| **MAG HOT. DO NOT TURN THE PROP.** The left mag is very likely live with the key OFF. |
|---------------------------------------------------------------------------------------|

**Run-up on 3/12, from the EDM**

(picture)

##### 5A. Left mag won’t shut off (hot mag)

| **Squawks**        | 5-123 (“Right mag is perfect, zero drop!”), 5-125 and Kavita’s email                                                                                                                                                                                                                                                                                              |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Likely cause**   | Left mag P-lead open at the new terminal crimped on 2/18.                                                                                                                                                                                                                                                                                                         |
| **Why**            | Zero drop isn’t a perfect right mag. The R position works by grounding the left mag. If nothing changes on R, the left mag is still firing. Last good drop on R was 85, all six EGTs up 50 to 60; now the needle and the EGTs don’t move. It was good right after the crimp on 2/18, so it has let go since. Shutting down on the mixture wouldn’t have shown it. |
| **Could also be**  | P-lead wire broken further up, or the ignition switch not grounding L. Less likely: a fault inside the mag.                                                                                                                                                                                                                                                       |
| **Before flight?** | **YES.** The left mag can’t be shut off, and the right mag hasn’t had a real test since this started.                                                                                                                                                                                                                                                             |
| **Can hurt you**   | Any turn of the prop can fire a cylinder. Taking the P-lead off for the check also leaves that mag hot. Pull the left mag leads off all six plugs before you start.                                                                                                                                                                                               |
| **Parts**          | P-lead terminal kit (3 on shelf). Ignition switch (1) if it’s the switch. **Nothing to order.**                                                                                                                                                                                                                                                                   |

|     | **Do this**                                                                                                       | **If the cause is right, you see**                                                             | **If not**                                                                               |
|-----|-------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| ☐ 1 | Key OFF. Look at the left mag P-lead terminal and tug the crimp.                                                  | Wire loose in the crimp, broken strands, or terminal not making contact.                       | Looks good: still do check 2. A crimp can look fine and be open.                         |
| ☐ 2 | P-lead off at the mag. Ohmmeter from the wire end to engine ground. Try each key position and wiggle the wire.    | Open in OFF and R, or it comes and goes. Good is near 0 ohms in OFF and R, open in L and BOTH. | Good in every position: the terminal isn’t contacting the mag, or the mag is bad inside. |
| ☐ 3 | If open: ohm the wire from the switch L terminal to the mag end.                                                  | Wire open. New terminal, or repair the wire.                                                   | Wire good: switch isn’t grounding L. Fit the one on the shelf.                           |
| ☐ 4 | Repeat check 2 after the repair. Then do 5B checks 1 to 3 before running.                                         | Near 0 in OFF and R. Open in L and BOTH.                                                       | Don’t run it. Go back to check 2.                                                        |
| ☐ 5 | Leads back on, prop area clear. Ground run: at low idle, key OFF for a second, then BOTH. Then mag check at 1700. | Starts to quit on OFF. On R: drop about 85 (150 max).                                          | Keeps running on OFF: still hot. Stop it with the mixture and re-tag the prop.           |

If you run it before \#3 is fixed, \#3 EGT will stay flat on R while the other five rise. That’s 5B, not a bad repair.

##### 5B. \#3 cylinder dead on the left mag

| **Squawks**        | 5-121, 5-123, 5-125 (same problem, three write-ups)                                                                                                                                                                                                                                                                                                                     |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Likely cause**   | \#3 lower spark plug, or the left mag lead to it.                                                                                                                                                                                                                                                                                                                       |
| **Why**            | On L, \#3 EGT drops from about 1,190 to about 300. The other five rise normally, so the left mag itself is making spark. Left mag fires the lower plugs on the right side, which is \#3 lower. In cruise \#3 is running on one plug: EGT 1,441 (was 1,394) and CHT 328 (was 339). Leaning helped on 3/6 but did nothing on 3/10 or 3/12, so it’s past a little fouling. |
| **Could also be**  | Left mag distributor block at the \#3 tower. Both the mag and its leads were disturbed on 2/17 and 2/18.                                                                                                                                                                                                                                                                |
| **Before flight?** | **YES.** Drop is 180; limit is 150. \#3 is flying on one plug; if that one quits, so does the cylinder.                                                                                                                                                                                                                                                                 |
| **Parts**          | 182 plugs (12 on shelf), ignition leads (2). **Nothing to order** unless it’s the mag.                                                                                                                                                                                                                                                                                  |

|     | **Do this**                                                                                                                           | **If the cause is right, you see**                                 | **If not**                                                                         |
|-----|---------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------|------------------------------------------------------------------------------------|
| ☐ 1 | With 5A done, pull the \#3 lower plug. Look at it and ohm it.                                                                         | Cracked, fouled, oily, or over about 5,000 ohms†. Fit a new one.   | Plug looks good: keep going, don’t just clean it.                                  |
| ☐ 2 | Check the \#3 lower lead end to end: spring, contact, chafing, heat damage, nut tight at the mag. Use the lead tester if we have one. | Burned, broken or arcing lead. Replace it.                         | Lead good: go to 3.                                                                |
| ☐ 3 | If neither shows a fault, swap the \#3 lower plug with \#5 lower (same mag).                                                          | On the run, cold cylinder on L moves to \#5: bad plug.             | Stays on \#3: lead, or the mag tower. Tower means mag off and **no Tuesday trip.** |
| ☐ 4 | Run-up, key on L at 1700.                                                                                                             | Drop about 90 (150 max), within 50 of R. All six EGTs up 50 to 60. | Still low on \#3: back to check 3.                                                 |

##### 5C. Carb heat partly on with the knob pushed in

| **Squawks**        | 5-119, 5-120, 5-122, 5-125 and Kavita’s email. Closed twice: cable lubed 2/26, “gauge OK” 3/3.                                                                                                                                                                                                                                                                                                                                                                      |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Likely cause**   | Carb heat valve not closing all the way. Most likely the cable housing has slipped in its clamp at the airbox, so the knob reaches the panel before the valve reaches its stop.                                                                                                                                                                                                                                                                                     |
| **Why**            | The gauge is telling the truth; it agreed with the EDM. Heat off in cruise the carb runs 66°F with 29°F outside. It should be about 12 below outside air (14 at 26). It showed up 3/2, right after the cable was worked on 2/26. Hot thin air explains the rest: 3 or 4 knots slow, lazy climb, 13.3 GPH (was 12.2), and a carb heat drop of only about 15 to 20 RPM (was 75). With heat full on it still gets to 105°F, so the valve opens. It just doesn’t close. |
| **Could also be**  | Cable kinked or broken inside. Valve plate, shaft or seal worn or broken in the airbox.                                                                                                                                                                                                                                                                                                                                                                             |
| **Before flight?** | **YES.** Down on power now. If the cable lets go the rest of the way, you may not have carb heat when you need it. A broken valve plate could go into the carb.                                                                                                                                                                                                                                                                                                     |
| **Parts**          | Cable (1 on shelf), clamps (bin). **Nothing to order** unless the airbox valve is broken.                                                                                                                                                                                                                                                                                                                                                                           |

|     | **Do this**                                                                   | **If the cause is right, you see**                                                           | **If not**                                                                      |
|-----|-------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| ☐ 1 | Cowl off. One person works the knob, one watches the arm at the airbox.       | Knob all the way in, arm short of the cold stop. Housing may slide in its clamp.             | Arm hits the stop: valve is loose on its shaft. Go to 3.                        |
| ☐ 2 | Check the housing clamps at the airbox and firewall, and the cable for kinks. | Loose or missing clamp, shiny rub marks.                                                     | Clamps tight: suspect the cable inside.                                         |
| ☐ 3 | Cable off the arm. Move the valve by hand. Look inside with a light.          | Closes snug on the cold stop. It’s the cable: re-rig or replace it.                          | Won’t seat, or a piece is loose or missing: airbox repair. **No Tuesday trip.** |
| ☐ 4 | Re-rig. Check both ends of travel.                                            | Valve hits both stops, knob still has a little cushion off the panel.                        | Adjust again.                                                                   |
| ☐ 5 | Ground run, heat off, then carb heat at 1700.                                 | Carb temp within a few degrees of outside air (P2 shows 26 at 24°F). Heat drop about 75 RPM. | Still warm: valve isn’t sealing. Back to 3.                                     |

##### Patrol 5 release table: hit all of these Monday or tell Floyd no

|                                                 | **Good**            | **3/12**           | **Monday** |
|-------------------------------------------------|---------------------|--------------------|------------|
| Key OFF at idle                                 | Starts to quit      | Not done 3/12      |            |
| Drop on R at 1700 (150 max)                     | 85                  | 0                  |            |
| Drop on L at 1700 (150 max, within 50 of R)     | 90                  | 180                |            |
| EGTs on each mag                                | All six up 50 to 60 | \#3 dies on L      |            |
| Carb heat drop at 1700                          | 75                  | 15 to 20           |            |
| Check flight, 22 in / 2300: carb temp, heat off | About 12 below OAT  | 37 above OAT       |            |
| Check flight: fuel flow                         | 12.2                | 13.3               |            |
| Check flight: \#3 EGT / CHT                     | 1394 / 339          | 1441 / 328         |            |
| Hours left to next 100-hr                       | Enough for the trip | Not on fleet sheet |            |

#### Patrol 2, N4871N, Cessna 182Q

| **CARBON MONOXIDE. No cabin heat. No engine runs inside the hangar.** |
|-----------------------------------------------------------------------|

2B and 2C can be found and fixed while the muffler is away. Their final run-ups wait until it’s back on.

##### 2A. Exhaust getting into the cabin heat

| **Squawks**        | 2-144 (hot stove smell, headache) and 2-147 (CO alarm, 70 ppm). Same problem. Closed once on 3/4.                                                                                                                                                                                                                                                                          |
|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Likely cause**   | Muffler cracked or burned through under the heater shroud.                                                                                                                                                                                                                                                                                                                 |
| **Why**            | Frank ran the test for us: heat on, 70 ppm. Heat off and window open, 0. Window shut, heat off, still 0. Heat on again, 45. So it comes in through the heat, not through a door or the firewall. Muffler has 1,873 hours. On 2/10 it was looked at in place, and on 3/4 we looked at hose and ducts. Neither write-up says the shroud came off, and that’s where it hides. |
| **Could also be**  | Leak at an exhaust joint feeding the heater’s fresh air inlet, including the \#2 flange gasket fitted 1/22.                                                                                                                                                                                                                                                                |
| **Before flight?** | **YES.** Heat off is not a fix: a cracked muffler also puts hot gas under the cowl.                                                                                                                                                                                                                                                                                        |
| **Can hurt you**   | You can’t see or smell CO. Headache, dizzy or sleepy near this airplane running: get out in the air and say so.                                                                                                                                                                                                                                                            |
| **Parts**          | **ORDER: muffler, 182 exchange.** None on shelf. Flange gaskets (6) and 2 in. SCAT hose (11 ft) are.                                                                                                                                                                                                                                                                       |

|     | **Do this**                                                                                                       | **If the cause is right, you see**                                        | **If not**                                                                     |
|-----|-------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| ☐ 1 | Engine cold. Shroud off the muffler. Look all over with a light and mirror, mostly welds, seams and ends.         | Crack, hole, thin spot, or gray/white streaks and soot inside the shroud. | Nothing to see: go to 2. Don’t call it good by eye.                            |
| ☐ 2 | Shop vac on BLOW into the tailpipe, low pressure. Soapy water on the muffler, risers, joints and all six flanges. | Bubbles on the muffler where the shroud was.                              | Bubbles at a flange or joint: fix that and retest. No bubbles at all: go to 3. |
| ☐ 3 | Look inside the muffler for broken baffles. Check heat valve, SCAT hose and firewall openings for soot.           | Soot in the heat hose. Replace any hose that’s sooted or burned.          | Everything clean and tight: stop and tell Silvia before it flies.              |
| ☐ 4 | Muffler on. Repeat check 2. Then run outside, heat full on, CO alarm in the cabin. Repeat on the check flight.    | No bubbles. Alarm stays at 0 with heat on.                                | Any reading: shut the heat off, shut down, back to 2.                          |

##### 2B. Static line open behind the panel

| **Squawks**        | 2-145 and the second half of 2-147                                                                                                                                                                                                      |
|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Likely cause**   | Static line loose, cracked or off a fitting behind the panel, disturbed when the top row was pulled forward for the DG on 2/24.                                                                                                         |
| **Why**            | Opening the window drops cabin pressure. Altimeter up 70 ft, airspeed up 4 or 5, VSI bumps, GPS steady: all three static instruments are reading cabin air. System passed its check on 1/28. The DG went in 2/24. First squawk was 3/5. |
| **Could also be**  | Alternate static valve not closed or not sealing. A leaking instrument case.                                                                                                                                                            |
| **Before flight?** | **YES.** Altitude and airspeed are wrong, at 1,000 ft AGL. It also feeds the transponder’s altitude.                                                                                                                                    |
| **Parts**          | Line, fittings and sleeves (bin). **Order only if bad:** alternate static valve (0 on shelf).                                                                                                                                           |

|     | **Do this**                                                                                     | **If the cause is right, you see**                     | **If not**                                                                                    |
|-----|-------------------------------------------------------------------------------------------------|--------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| ☐ 1 | Check the alternate static knob is fully in.                                                    | It’s in, so the leak is somewhere else.                | It was out or won’t seat: that may be all of it. Still do check 2.                            |
| ☐ 2 | Static test set on the static port, other openings sealed. Pull 1,000 ft up, hold one minute.   | Won’t hold. Loses far more than 100 ft† in the minute. | Holds: recheck with the alternate valve worked and the panel moved.                           |
| ☐ 3 | Open the panel where the DG went in. Check every line at the altimeter, airspeed, VSI and tees. | A line off, loose, kinked or cracked near the DG.      | Lines good: cap off the alternate valve, then each instrument, one at a time, until it holds. |
| ☐ 4 | Fix it and repeat check 2.                                                                      | 100 ft or less lost in one minute†.                    | Keep isolating.                                                                               |

**Don’t blow or suck on the lines; it ruins the instruments.** Opening the static system means it needs a static leak test on record before IFR (14 CFR 91.411†). If we don’t have a test set here, call Platte Avionics Monday.

**\#2 runs hot only when the throttle is closed down (3/11 EDM)**

(picture)

##### 2C. Intake leak at \#2 cylinder

| **Squawks**        | 2-143 and 2-146. Same problem. Plugs cleaned and idle richened 3/2; back by 3/9.                                                                                                                                                                                                                                      |
|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Likely cause**   | \#2 intake hose or its clamps. The old hose was reused when the \#2 cylinder was changed on 1/22.                                                                                                                                                                                                                     |
| **Why**            | Idle MAP is 13.0 (was 11.0), so air is getting in past the throttle. Only \#2 is lean: 1,158 at idle (was 1,002). The more vacuum, the worse it gets. At 22 in. \#2 is back with the others, which is why it smooths out. Mag check is fine: about 90 a side, all six EGTs up. Richening the idle just covered it up. |
| **Could also be**  | \#2 intake flange gasket (new 1/22), or a cracked or bent intake pipe.                                                                                                                                                                                                                                                |
| **Before flight?** | **YES.** It stumbles at 14 in., which is where you are coming down to land.                                                                                                                                                                                                                                           |
| **Parts**          | Intake hoses (6), clamps (12), flange gaskets (4). **Nothing to order.**                                                                                                                                                                                                                                              |

|     | **Do this**                                                                                                                     | **If the cause is right, you see**                | **If not**                                                                    |
|-----|---------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------|-------------------------------------------------------------------------------|
| ☐ 1 | Engine off. Feel the \#2 hose and clamps. Look for cracks, a hard hose, a crooked seat, fuel stain.                             | Loose clamp, or split or hardened hose at \#2.    | Looks good: go to 2.                                                          |
| ☐ 2 | Shop vac on BLOW at the carb inlet, throttle open, low pressure. Soapy water at \#2 hose, pipe and flange, then the other five. | Bubbles at the \#2 hose.                          | Bubbles at the flange: new gasket. Nothing: pull the \#2 pipe and inspect it. |
| ☐ 3 | New \#2 hose and both clamps. Repeat check 2.                                                                                   | No bubbles.                                       | Flange or pipe.                                                               |
| ☐ 4 | Muffler back on. Warm engine, 1000 RPM.                                                                                         | MAP 11.0, steady RPM, \#2 EGT in with the others. | MAP still high: check the other intake joints.                                |
| ☐ 5 | **Undo the 3/2 fix:** put the idle mixture back 1/4 turn lean, then check the rise at cutoff.                                   | About 25 RPM rise at cutoff.                      | Adjust from there.                                                            |

#### Patrol 7, N5296K, Cessna 172P

| **LEAVE IT COLD. Heater unplugged and no start until the \#4 valve is checked and cleared.** |
|----------------------------------------------------------------------------------------------|

**First start of the day, from the EDM: \#4 isn’t firing, and it’s getting worse**

(picture)

##### 7A. \#4 exhaust valve sticking when cold

| **Squawks**        | 7-094, 7-095, 7-100. Same problem. “Fixed” twice: plugs cleaned 2/27, eight new plugs 3/5.                                                                                                                                                                                                                                               |
|--------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Likely cause**   | \#4 exhaust valve hanging in its guide until the head warms up (“morning sickness”).                                                                                                                                                                                                                                                     |
| **Why**            | At first start \#4 EGT sits near 210 while the others pass 900. Then it comes in and is normal all day. With the key on BOTH, one bad plug, lead or mag can’t kill a cylinder, and new plugs changed nothing. 1,644 hours SMOH. The 3/5 check was done warm, and any run-up on 2/27 would have warmed it too, so neither could catch it. |
| **Could also be**  | \#4 intake valve sticking, collapsed lifter or bent pushrod. Primer leaking into \#4.                                                                                                                                                                                                                                                    |
| **Before flight?** | **YES.** A valve that sticks can bend a pushrod or break. On this engine that’s one cylinder in four.                                                                                                                                                                                                                                    |
| **Can hurt you**   | You’ll be turning the prop by hand. Key off, all plug leads off, top plugs out, chocks in.                                                                                                                                                                                                                                               |
| **Parts**          | **CHASE: ream and wobble kit**, back Wed 3/18. Rocker cover gaskets (4) and pushrod tube seals (8) on shelf. **Order only if damaged:** exhaust valve, guide, pushrod.                                                                                                                                                                   |

|     | **Do this**                                                                                                 | **If the cause is right, you see**                                         | **If not**                                                                                |
|-----|-------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| ☐ 1 | **Cold engine.** \#4 rocker cover off. Turn the prop by hand and watch the exhaust valve. Compare with \#2. | Valve slow to close or hangs open. Rocker loose, spring not fully back up. | Moves freely: do 2 cold. If the hangar was warm, roll it out, let it get cold, try again. |
| ☐ 2 | Still cold: turn \#4 to the top of compression and put low air in. One person holds the prop.               | Air hissing out the exhaust.                                               | Air out the intake: intake valve. Holds: check lifter, pushrod and primer.                |
| ☐ 3 | Pull the \#4 pushrods and roll them on a flat plate. Look for oil at the tube seals. Borescope the valve.   | Maybe a bent exhaust pushrod. Deposits on the stem.                        | Straight and clean: guide still needs measuring.                                          |
| ☐ 4 | When the kit is back, wobble check all four exhaust guides (Lycoming SB 388C†).                             | \#4 tight, below limits.                                                   | In limits: look at the intake valve and lifter.                                           |
| ☐ 5 | Ream \#4 and clean the stem (SI 1425A†). Do any other tight ones.                                           | Valve drops freely. Wobble in limits.                                      | Worn, scored or bent: cylinder comes off.                                                 |
| ☐ 6 | **Prove it with a first start on a cold morning,** watching the EDM.                                        | \#4 comes up with the others in the first few seconds.                     | A smooth warm run proves nothing.                                                         |

##### 7B. Right brake master cylinder leaking inside


… (the rest is in the original file)
