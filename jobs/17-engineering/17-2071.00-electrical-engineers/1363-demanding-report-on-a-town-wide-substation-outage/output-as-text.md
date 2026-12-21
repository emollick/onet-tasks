# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## West\_Bench\_March\_14\_Outage\_Report.docx

[Open the file](output/West_Bench_March_14_Outage_Report.docx) · Word document, 1.2 MB

Summary for Ingrid Payne, City Manager, and the City Council meeting of April 28, 2026

**The transformer that feeds the town is sound and can stay in service. But the protection that shuts it down when something fails was switched off at 2:49 a.m. on March 15 to get the lights back on, and the latest records we have show it still off. It should be switched back on today.** That takes a few minutes and no outage.

##### What happened

At 11:12 p.m. on Saturday, March 14, in high wind and wet snow, a fault occurred on the Feeder 3 power line, probably along Canal Road. The equipment shut the line off and tried it twice more, as designed. On the last try, a 40-year-old surge protector on the town’s main transformer failed to ground. The transformer’s protection saw it and shut the substation down in about a tenth of a second. That was the right response, and it kept the damage to one small part.

When the crew turned the transformer back on at 2:21 a.m., the protection shut it down again. This time it was wrong: it mistook the normal start-up surge for a fault. Two settings need to change to prevent that.

| **Who lost power**              | **Customers** | **Back on (March 15)** | **Time out**          |
|---------------------------------|---------------|------------------------|-----------------------|
| **Feeder 1**                    | 940           | 3:10 a.m.              | 3 h 58 min            |
| **Feeder 2**                    | 1,105         | 3:14 a.m.              | 4 h 2 min             |
| **Feeder 4**                    | 755           | 3:19 a.m.              | 4 h 7 min             |
| **Feeder 3 (the faulted line)** | 612           | 7:02 a.m.              | 7 h 50 min            |
| **Whole town**                  | 3,412         |                        | 4 h 43 min on average |

The oil laboratory’s “consider removing unit from service” warning does not apply to the transformer itself. It came from the tap changer, a separate oil compartment where small sparks are part of normal work. The main tank oil is normal and has not changed since October.

##### What needs to happen

1.  **Today, April 23: switch the transformer protection back on.** Until then, a repeat of the March 14 failure would have to be cleared by Sevier Plateau’s equipment, which could black out Mill Race and Joseph Siding as well as our town.

2.  **This week: search Canal Road at poles P3-28 to P3-33.** The fault is probably there, a few hundred yards past the stretch already walked.

3.  **April 28: load two corrected settings.** The larger set of changes proposed in March would not have stopped the 2:21 a.m. trip and should not be loaded.

4.  **By mid-May: replace the old surge protectors at the transformer,** during a short planned outage.

**What council should know about cost:** nothing in the evidence calls for a new transformer. The surge protectors, the planned outage and the follow-up testing have not been priced yet.

#### Engineering report

Prepared for Malia Ortiz, Superintendent, Clover Bench City Power, by Granary Row Power Engineering, Salt Lake City. April 23, 2026. Copies: Ingrid Payne; Folake Kim, P.E., Sevier Plateau Transmission Cooperative (file D-26-031).

Engineer’s review, signature and seal: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

[TABLE]

##### Answers in brief

| **Question**                     | **Answer**                                                                                                                                                                                                                                       | **Section** |
|----------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| **1. What happened, in order?**  | An A-phase fault on Feeder 3 at 23:12:04 MDT. On the third shot, at 23:12:20.04, the X3 arrester location on T1’s low side failed to ground. T1 tripped 0.02 s later. Feeders 1, 2 and 4 were out 3 h 58 min to 4 h 7 min; Feeder 3, 7 h 50 min. | 1           |
| **2. Was each relay right?**     | Feeder 3: right, all three times. T1 first trip: **right**, a real fault inside its zone. T1 second trip: **wrong**, energizing inrush. A third T1 operation at 02:58 was also wrong, but TS-1 was open and nothing tripped.                     | 2           |
| **3. Is T1 fit for service?**    | Yes, with TS-1 closed. The main tank oil and the electrical tests are unchanged. The lab’s Status 3 belongs to the tap changer and is not evidence against T1.                                                                                   | 3           |
| **4. Load the memo’s settings?** | No. Keep the pickup and slopes as they are. Change IHBL from Y to N and PCT2 from 20 to 15, and fix the clock.                                                                                                                                   | 4           |
| **5. Where on Feeder 3?**        | About 1.70 miles out, not 1.38. Search P3-28 to P3-33 and start at P3-30.                                                                                                                                                                        | 5           |
| **6. What now, and who?**        | Nine actions with names and dates.                                                                                                                                                                                                               | 6           |

#### 1. What happened, on one clock

All times below are Mountain Daylight Time from the GPS clock in bay 2 (UTC minus 6 hours). Sevier Plateau’s satellite-clock record confirms that clock: it and the Feeder 3 relay both put the third-shot pickup at 23:12:19.894.

**The T1 relay was 1 hour and 15.63 seconds slow, not just 1 hour.** Its 46 kV overcurrent element (51H) picked up on the same three surges Sevier Plateau recorded, and on both later energizations. All five matches give the same offset within 0.01 s. With it applied, the first T1 trip falls on the third shot of the Feeder 3 fault. Adding only an hour puts the trip at 23:12:04.42, when the Feeder 3 breaker was open and no fault current was flowing.

(picture: Timeline showing overcurrent pickups from the Sevier Plateau, Feeder 3 and T1 relays aligned on three shots, with the T1 differential trip on the third)

**Figure 1.** Three independent relays on one clock. Bars are overcurrent pickups; black markers are Feeder 3 trips. The T1 relay’s own log holds both earlier shots, and it did not trip on either.

| **MDT**         | **Event**                                                                                                                             | **Source**                    |
|-----------------|---------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|
| **23:12:04.12** | Feeder 3 A-phase-to-ground fault, about 2,300 A. Trip on 50G at .130; 52-F3 open at .182.                                             | F3 relay, Sevier rec. 1       |
| **23:12:04.75** | 52-F3 recloses into the fault. Trip at .765; open at .817.                                                                            | F3 relay, Sevier rec. 2       |
| **23:12:19.89** | 52-F3 recloses the second time. Fault still there. Relay now on its slower ground curve, as set.                                      | F3 relay, Sevier rec. 3       |
| **23:12:20.04** | **X3 (C phase) on T1’s 12.47 kV side fails to ground.** C-phase bus voltage collapses from 7.1 kV to 0.15 kV.                         | T1 event 10042, F3 event 0219 |
| **23:12:20.05** | T1 differential elements 2 and 3 trip 86T. Feeder 3 trips on 51G within the same few milliseconds; 52-F3 opens at .107 and locks out. | T1 and F3 relays              |
| **23:12:20.13** | 52-M opens. **The whole town is out.**                                                                                                | T1 relay                      |
| **23:12:20.16** | 52-H opens and clears the X3 fault, about 0.12 s after it began.                                                                      | T1 relay, Sevier rec. 3       |
| **02:14:18**    | 86T reset after T1 tests.                                                                                                             | T1 relay, log                 |
| **02:21:36.22** | 52-H closed with 52-M open. T1 differential elements 1 and 2 trip at .23; 52-H open again by .33.                                     | T1 event 10043, Sevier rec. 4 |
| **02:49**       | TS-1 opened, all three poles.                                                                                                         | Log (watch time)              |
| **02:58:09.50** | 52-H closed. Differential element 2 operates at .51 but cannot trip. T1 stays energized.                                              | T1 relay log, Sevier rec. 5   |
| **03:06:12.9**  | 52-M closed, bus live. F1, F2 and F4 follow at 03:10, 03:14 and 03:19.                                                                | T1 and F3 relays, log         |
| **07:02:18.4**  | 52-F3 closed and holds. All customers on.                                                                                             | F3 relay, log                 |

| **Feeder** | **Customers** | **Out (MDT)** | **Restored** | **Duration**    | **Customer-hours** |
|------------|---------------|---------------|--------------|-----------------|--------------------|
| **1**      | 940           | 23:12:20.13   | 03:10        | 3 h 58 min      | 3,720              |
| **2**      | 1,105         | 23:12:20.13   | 03:14        | 4 h 2 min       | 4,450              |
| **4**      | 755           | 23:12:20.13   | 03:19        | 4 h 7 min       | 3,100              |
| **3**      | 612           | 23:12:20.11\* | 07:02:18     | 7 h 50 min      | 4,790              |
| **Total**  | 3,412         |               |              | 283 min average | 16,070             |

\* Feeder 3 also lost power for 0.6 s and then 15 s during the two reclose attempts. F1, F2 and F4 restoration times are watch times, good to about a minute. Without the X3 failure, only Feeder 3’s 612 customers would have lost service.

#### 2. Did each relay do the right thing?

| **Time**            | **Relay and element**       | **Result**                | **Verdict and cause**                                                                                       |
|---------------------|-----------------------------|---------------------------|-------------------------------------------------------------------------------------------------------------|
| **23:12:04.130**    | Feeder 3, 50G, shot 1       | Tripped 52-F3             | **Correct.** A-phase ground fault on Feeder 3                                                               |
| **23:12:04.765**    | Feeder 3, 50G, shot 2       | Tripped 52-F3             | **Correct.** Same fault                                                                                     |
| **23:12:20.053**    | Feeder 3, 51G, shot 3       | Tripped, locked out       | **Correct.** Same fault; 0.16 s against 0.15 s from the set curve                                           |
| **23:12:20.05**     | T1 87R, elements 2 and 3    | 86T tripped 52-H and 52-M | **Correct.** C-phase ground fault inside the zone, at X3                                                    |
| **02:21:36.23**     | T1 87R, elements 1 and 2    | 86T tripped 52-H          | **Misoperation** (unneeded trip). Magnetizing inrush; harmonic blocking set too weakly for this transformer |
| **02:58:09.51**     | T1 87R, element 2           | None; TS-1 open           | **Incorrect, no trip.** Inrush again                                                                        |
| **All five surges** | T1 51H                      | Picked up and reset       | **Correct.** Never timed out                                                                                |
| **Not operated**    | T1 87U and 63; Feeder 3 51P |                           | **Correct.** Below pickup, and no fault in the tank                                                         |

##### The first T1 trip: a real fault at X3

The T1 differential protects everything between its two sets of CTs: the 46 kV bushings, the transformer, and the 12.47 kV bushings, arresters and leads up to the bus side of 52-M. Six separate pieces of evidence put a C-phase ground fault inside that zone, outside the tank.

1.  **Current went in and did not come out.** C-phase current to the bus fell to zero while B and C on the 46 kV side jumped from 88 and 446 A to about 870 and 940 A (Figure 2). B and C together on the 46 kV side is what a C-phase ground fault looks like through this delta-wye bank.

2.  **It carried on after the town was disconnected.** For the last 0.03 s, with 52-M open and zero current on the low side, the 46 kV side still fed 833 A on B and C. Only a fault between 52-H and 52-M can do that. It equals about 5,300 A at 12.47 kV.

3.  **A second relay saw it.** The Feeder 3 relay, on the bus PTs, recorded C-phase voltage collapsing to 0.15 kV at the same instant.

4.  **A third relay saw it.** Sevier Plateau recorded 886 A on B and 952 A on C for this shot, against 88 and 490 A on the two before.

5.  **It left marks.** Alexander found the X3 arrester’s ground lead off and its lower end black, and Christine wiped soot off the X3 skirt and the steel below it. These arresters have a disconnector that blows the ground lead off when the arrester fails. Wind did not do this.

6.  **It was heard and seen.** The neighbor on 400 W reported a bang and a blue-white flash inside the fence as the power went out.

The bus was at ordinary voltage when X3 failed: 7.1 kV to ground on C phase, against a 9 kV arrester rating. That points to an arrester worn out by age and moisture, not a surge it could not handle. The relay records are too coarse to rule out a very fast surge. Whether the arrester failed internally or the X3 bushing flashed over beside it can only be settled by inspecting both. The relay’s action was right either way.

(picture: Four stacked plots of currents, bus voltages and differential operate current during the third shot, with the X3 failure marked)

**Figure 2.** The third shot. Panels 1, 2 and 4 are from the T1 relay (event 10042), panel 3 from the Feeder 3 relay (event 0219).

##### Where our reading differs from the March 24 memo

Mr. Weber was right that the T1 clock was an hour out, that a low-side CT distorted, and that the second trip was inrush. The records do not support the rest.

| **Memo**                                              | **What the records show**                                                                                                                                                                                                                                                         |
|-------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **The trip was on the first shot**                    | It was on the third shot. The T1 relay’s own log has the first two shots 15.9 and 15.3 s earlier, and it held through both.                                                                                                                                                       |
| **Low-side CT saturation made false operate current** | The A-phase CT does pinch for two cycles (Figure 3a). It raised operate current to 0.19 x TAP at most, 57% of the trip level or less, and it was over 0.1 s before the trip. It affects elements 1 and 3. The relay tripped on 2 and 3.                                           |
| **ICW2 went to zero because a lead let go**           | The bus voltage on that phase went to zero too, on separate instruments. An open lead would show about 0.3 x TAP of operate current, not 3.3, and could not raise the 46 kV current that Sevier Plateau also saw. The CT reads correctly today: 319 A on C against 323 and 308 A. |

(picture: Left: overlay of Feeder 3 and T1 low side currents. Right: operate versus restraint current with present and proposed characteristics)

**Figure 3.** (a) The same A-phase fault current seen by two separate CTs. (b) The third shot plotted against the trip characteristic. The Feeder 3 fault stays well below the line; the X3 fault sits at five to seven times the trip level.

##### The second T1 trip: inrush

When 52-H closed at 02:21:36 with 52-M open, the 46 kV current was one-sided pulses with flat gaps between them, decaying each cycle. That is magnetizing inrush. The three phases summed to zero, so there was no ground fault on the 46 kV side, and the low side carried nothing.

The relay tells inrush from a fault by its second harmonic. T1’s step-lap core produces little. Element 2 fell to 10% and element 1 to 13%, both under the 20% setting, so both tripped. Element 3 stayed above 22% and held, but with IHBL = Y each element can only block itself.

A DC winding resistance test had been done less than an hour earlier. That can leave the core magnetized and make inrush worse. The log does not mention demagnetizing afterwards, so this is a possible contributor, not a finding.

(picture: Inrush currents and the second harmonic percentage of each differential element against 20 and 15 percent settings)

**Figure 4.** Second trip, event 10043. Two elements sit below 20%, and both start below 15% as well. Element 3 stays above both lines throughout.

#### 3. Is the transformer fit to stay in service?

**Yes, provided TS-1 is closed.** The danger today is not the condition of T1. It is that T1 has had no differential or 46 kV overcurrent trip since March 15.

| **Protection**                       | **Trips**          | **Status in the latest record**                                                 |
|--------------------------------------|--------------------|---------------------------------------------------------------------------------|
| **87T differential**                 | 86T: 52-H and 52-M | **Out of service** (TS-1 A open)                                                |
| **51H, 46 kV overcurrent**           | 86T: 52-H and 52-M | **Out of service** (TS-1 B open)                                                |
| **63 sudden pressure**               | 86T: 52-H and 52-M | In service. Sees faults in the tank only                                        |
| **51M / 51MG main relay**            | 52-M only          | In service. Sees the bus and feeders, not T1                                    |
| **Fountain Tap 51 (Sevier Plateau)** | Their line         | In service. About 1.9 s at the third-shot current; longer for an X3 fault alone |

If another low-side arrester failed the same way today, nothing at West Bench would clear it. Fountain Tap would have to, after about 1.9 seconds or more instead of 0.12, and Mill Race and Joseph Siding would go out with us.

##### Condition of T1

| **Check**                           | **Result**                                                           | **Reading**                                                                                                     |
|-------------------------------------|----------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| **Main tank gas, 10/13, 3/16, 4/6** | Acetylene below 0.5 ppm all three times; every gas Status 1 and flat | No arcing or overheating in the tank, including the sample taken the day after                                  |
| **Main tank oil quality**           | Moisture 9 to 10 ppm; dielectric 33 to 34 kV                         | Unchanged                                                                                                       |
| **Insulation resistance**           | 14.2 / 9.8 / 21 GΩ; October 13.6 / 10.1 / 20                         | Same within normal test scatter                                                                                 |
| **Turns ratio, 4 taps**             | Worst error 0.18%                                                    | No shorted turns                                                                                                |
| **Low-side winding resistance**     | 8.41 / 8.44 / 8.43 mΩ                                                | Unchanged since October                                                                                         |
| **Sudden pressure, oil level, N2**  | Not operated; normal                                                 | No internal event                                                                                               |
| **Duty on March 14**                | About 5,300 A for 0.12 s at X3                                       | Below the 6,900 A maximum implied by 8% impedance, and far short of the 2 s a standard transformer is built for |

Not yet tested: winding movement (sweep frequency response), insulation power factor, and the X3 bushing itself. Nothing so far points to a problem. They belong in the arrester outage (action 5), not in an emergency one.

##### The oil report

The main tank and the tap changer are separate oil volumes. The lab’s system applied a table written for main tanks (IEEE C57.104) to both, and then gave the whole unit the worse result. This tap changer breaks current under oil, so it makes acetylene every time it moves. The guide written for tap changers is IEEE C57.139.

- **It was already there.** Tap changer acetylene was 1,085 ppm in October, five months before the outage. It has risen 5% and then 2.5% since, over about 4,500 operations. The lab’s own repeat tests agree only to 3%.

- **The pattern is normal wear.** Ethylene to acetylene is 0.26 in all three samples. Overheating contacts would push ethylene up.

- **It is not leaking across.** Main tank acetylene is still below 0.5 ppm.

The tap changer does need its planned service. It is making about 26 operations a day and will reach the 150,000 contact interval around August 22, 2026. No seven-day resample is needed; sample both tanks again in July and ask the lab to report the tap changer separately.

#### 4. What should go into the T1 relay?

**Do not load the memo’s settings. Keep the April 28 visit and load these instead.**

| **Setting**      | **Now**  | **Memo**  | **Load April 28** | **Why**                                         |
|------------------|----------|-----------|-------------------|-------------------------------------------------|
| **O87P**         | 0.30     | 0.50      | **0.30**          | No false operate current to ride through        |
| **SLP1 / SLP2**  | 25 / 50  | 40 / 80   | **25 / 50**       | Held three shots on March 14 with margin        |
| **PCT2**         | 20       | 15        | **15**            | Adds margin once blocking is shared             |
| **IHBL**         | Y        | Y         | **N**             | One element that sees inrush holds all three    |
| **U87P / HRSTR** | 10.0 / N | 10.0 / -  | **10.0 / N**      | No change                                       |
| **51H1TD**       | 3.00     | \-        | **3.00 for now**  | Too slow; see below                             |
| **IRIG / DST**   | N / N    | Fix clock | **Y / Y**         | Same GPS source and format as the feeder relays |

We replayed both event files through the relay’s published equations. With the present settings, the replay picks the same elements as the relay did, within about 1 ms, so we trust it for comparing others.

| **Settings**    | **X3 fault (must trip)** | **02:21 inrush (must hold)**                      | **Fault during inrush, 72 simulated cases** |
|-----------------|--------------------------|---------------------------------------------------|---------------------------------------------|
| **Now**         | Trips, elements 2 and 3  | **Trips** on 1 and 2                              | Trips in 70                                 |
| **Memo**        | Trips, no faster         | **Still trips** on 1 and 2, at the same moment    | Trips in 68                                 |
| **Recommended** | Trips, same speed        | **Holds.** Element 3 stays above 22%, against 15% | Trips in 20                                 |

**Why not the memo’s values.** Lowering the harmonic setting to 15% is a step the right way, but element 2 was at 10%. Raising the pickup and slopes cures a problem the relay did not have. It would lift the smallest in-zone ground fault the relay can see from about 480 to 800 A at light load (12.47 kV amps).

**What the recommended change costs.** With shared blocking, a fault that is already there when T1 is energized can be held off by inrush in the healthy phases. The last column shows this is common, not rare. We recommend the change anyway, because the alternative is a relay that has operated on two of its three recorded energizations, and was switched off because of it. Two things must cover the gap:

- **A rule:** after any 86T trip, inspect and test T1 and everything in the zone, arresters included, before re-energizing. Energize with 52-M open.

- **A faster 51H.** At the March 14 current, 51H as set would take about 2.6 s, longer than Fountain Tap’s 1.9 s. A time dial near 1.8 would give about 1.6 s and still ride through inrush. Do not load it yet. It must first be checked against our 51M settings and Folake’s curve (action 6).

**One check comes first.** The 02:58 event (10044) is still in the relay and was not downloaded. Only element 2 operated, with large current on all phases, so elements 1 and 3 must have been held by harmonics above 20%. The recommended settings should therefore have held it. The file will prove it or not, so it must be replayed before April 28.

**Until the new settings are in:** if T1 has to be re-energized, expect that the differential may trip on inrush. Do not open TS-1 to get around it. Call the engineer, confirm the event is inrush, and load the two settings then.

#### 5. Where to look on Feeder 3

**About 1.70 miles from the substation: start at pole P3-30 and cover P3-28 to P3-33.** Alexander’s two patrols covered P3-15 to P3-26, which is what the relay’s 1.38 miles called for. The relay was misled, and the patrols stopped about 460 feet short of P3-28.

The relay assumes Feeder 3 is the same wire all the way. It is not. It starts as underground cable and heavy conductor, with low impedance per mile, and ends as small wire with high impedance. Near the substation the relay therefore reads short. We recalculated the distance from the recorded voltage and current using Christine’s section data. Shots 1 and 3 both give 1.70 miles, with a 95% range of 1.59 to 1.83.

(picture: Chart converting relay distance to true distance and a map of poles P3-15 to P3-36 showing the searched and recommended areas)

**Figure 5.** Top: what this relay prints against true distance, for a fault like this one. Bottom: poles walked and poles to search.

| **Order** | **Poles**       | **Miles**    | **What to look for**                                                                                                                           |
|-----------|-----------------|--------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| **1**     | P3-29 to P3-31  | 1.66 to 1.74 | Cottonwoods, last trimmed 2021. Broken or burnt limbs, nicked or pitted A-phase conductor. The Canal Rd caller saw a flash “toward the trees”. |
| **2**     | P3-32           | 1.79         | A-phase pin insulator, 1986 porcelain. Cracks, tracking, burn marks at the pin. Change it whatever you find.                                   |
| **3**     | P3-28 and P3-33 | 1.61, 1.84   | Siphon crossing and the next span. Loose ties, slack spans, clearance to neutral.                                                              |

Use a bucket truck and look from above. A cracked insulator or a wet limb can flash over in a storm, then hold when it dries, which fits a line that held at 07:02. If nothing turns up, go on to P3-27 and P3-34 to P3-36.

**The taps are cleared.** Tap 3-2 also leaves at P3-25 on A phase, and the impedance alone would fit a spot 0.2 mile down it. But about 2,300 A for a total of 0.35 s would have blown its 40T fuse, and all the tap fuses were found good.

**For next time:** a relay reading of 1.0 means about 1.35 miles, 1.5 means 1.80, 2.0 means 2.23 and 2.5 means 2.67 (low-resistance ground faults). The July 2025 B-phase readings of 3.05 convert to roughly 3.1 to 3.3 miles. That is near the osprey platform at P3-61, if the cause was never found.

#### 6. What to do, in what order, and who

| **\#** | **Action**                                                                                                                                                                                                 | **Who**                                   | **By**         |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------|----------------|
| **1**  | Close TS-1 poles A and B using the steps on page 2. Phone Folake Kim: tell her it was open and when it was closed.                                                                                         | Christine; Malia makes the call           | **Thu Apr 23** |
| **2**  | Download event 10044 from the T1 relay before newer events push it out. Download settings and events from the F1, F2, F4 and 51M relays.                                                                   | Christine                                 | Fri Apr 24     |
| **3**  | Search Feeder 3, P3-28 to P3-33, by bucket truck. Replace the P3-32 A-phase insulator.                                                                                                                     | Alexander                                 | Fri Apr 24     |
| **4**  | Send William this report now so he brings the right settings. Replay 10044; if it holds, load PCT2 = 15, IHBL = N and the clock settings only. Test and restore as in Appendix B.                          | Malia; engineer; William Weber            | **Tue Apr 28** |
| **5**  | Planned T1 outage. Replace X1, X2 and X3 arresters together. Examine the X3 bushing. Run frequency response, power factor and bushing tests; demagnetize. Re-energize with TS-1 closed and save the event. | Christine, Alexander; test contractor     | Fri May 15     |
| **6**  | Coordination study for 51H, 51M, the feeders and Fountain Tap. Issue a new 51H time dial.                                                                                                                  | Engineer, with Folake Kim’s curve         | Fri May 29     |
| **7**  | Replace the three 46 kV arresters, the same 1986 type. They sit on the line side of 52-H, so a failure there is Fountain Tap’s to clear. Fold into action 5 if parts arrive in time.                       | Christine; Folake Kim to agree the outage | Sep 30         |
| **8**  | Tap changer contact service before 150,000 operations. Sample both tanks in July.                                                                                                                          | Christine                                 | Jul 31         |
| **9**  | Adopt three rules: any open trip switch is tagged, logged and closed or reviewed within 24 hours; no re-energizing after 86T until the zone is inspected; demagnetize after DC tests.                      | Malia                                     | Fri May 15     |

**Arresters.** The X3 unit on order is ten weeks out. Do not wait for it with C phase bare through storm season. Fit 10 kV-rated metal-oxide arresters, the rating already used at riser P3-01, from line stock if needed, and put in station-class units later. A 10 kV rating covers the bus at full tap changer boost (7.9 kV to ground). Check the maker’s data before buying. Keep the failed X3 arrester, its lead and its disconnector, dry and labeled. It is the best evidence left.

#### 7. Reply to Sevier Plateau, file D-26-031

**1. Cause of each trip of the 46 kV breaker.**

- 23:12:20 MDT March 14 (05:12:20 UTC March 15): C-phase ground fault at the X3 low-side arrester, inside the T1 differential zone, during a Feeder 3 fault.

- 02:21:36 MDT March 15 (08:21:36 UTC): T1 differential on magnetizing inrush. No fault.

**2. Classification.** The first is a correct operation. The second is a misoperation: an unnecessary trip caused by settings. A third differential operation at 02:58:09 (08:58:09 UTC) was also on inrush but tripped nothing, because the trip switch was open.

**We do not think either belongs in the PRC-004 submittal.** That standard covers protection of Bulk Electric System elements, which in general means 100 kV and up. T1 is a 46 to 12.47 kV transformer on a radial tap. If Sevier Plateau has had this tap included by exception, please tell us and we will revisit it.

**3. What is changing, and when.** The trip switch closes April 23. Harmonic blocking changes April 28. The 12.47 kV arresters are replaced by May 15. The 51H study is done by May 29, because 51H today is slower than Fountain Tap. The 46 kV arresters are replaced by September 30.

| **Sevier record** | **UTC**      | **Our record (MDT)** | **What it was**  | **Sevier A / B / C, A** | **T1 relay A / B / C, A**   |
|-------------------|--------------|----------------------|------------------|-------------------------|-----------------------------|
| **1**             | 05:12:04.125 | 23:12:04.125         | Feeder 3, shot 1 | 431 / 88 / 489          | Not saved                   |
| **2**             | 05:12:04.760 | 23:12:04.760         | Feeder 3, shot 2 | 432 / 88 / 490          | Not saved                   |
| **3**             | 05:12:19.894 | 23:12:19.901         | Shot 3, then X3  | 422 / 886 / 952         | 421 / 889 / 955             |
| **4**             | 08:21:36.222 | 02:21:36.217         | Inrush           | 651 / 1,096 / 579       | 655 / 1,103 / 582           |
| **5**             | 08:58:09.511 | 02:58:09.514         | Inrush           | 598 / 1,012 / 566       | Event 10044, not downloaded |

**What we ask of Sevier Plateau:** the Fountain Tap 51 curve and time dial, how the 46 kV system is grounded (for arrester selection), and an outage window for action 7.

#### 8. What the records cannot settle

| **Open question**                                                                                          | **What would settle it**                                                                                                 |
|------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| Is TS-1 still open today? The last record is April 8.                                                      | Look at it. Action 1.                                                                                                    |
| Did the X3 arrester fail inside, or did the bushing flash over?                                            | Open and examine the failed arrester; clean, inspect and test the X3 bushing. Action 5.                                  |
| Would the new settings have held the 02:58 energization?                                                   | Event 10044. Action 2.                                                                                                   |
| What physically faulted on Feeder 3?                                                                       | The bucket-truck search. Action 3. The relay gives a place, not a cause.                                                 |
| Did the March 14 fault move T1’s windings?                                                                 | Frequency response test. There may be no earlier trace to compare with; phase-to-phase comparison still helps. Action 5. |
| Did the DC resistance test worsen the inrush?                                                              | Cannot be proved now. Demagnetize after DC tests and compare the next energization.                                      |
| What faults did the T1 relay see on November 30 and January 18? The Feeder 3 relay has no matching events. | F1, F2 and F4 relay downloads. Action 2. The T1 differential held through all of them.                                   |
| Is there a 51H time dial that fits both our relays and Fountain Tap?                                       | 51M settings and the Fountain Tap curve. Action 6.                                                                       |

#### Appendix A. Methods and checks

- **T1 clock offset.** T1 relay 51H pickups against Sevier Plateau pickups: 15.634, 15.634, 15.627, 15.639 and 15.631 s, plus one hour. Matching the A-phase waveforms in events 10042 and 0219 gives 15.637 s. On April 8 the relay was about 19 s slow, which fits a steady drift of 0.1 s a day since October 14.

- **Differential replay.** One-cycle Fourier filter on the 16-sample-per-cycle records, the relay’s printed compensation and tap equations, and a 5 ms pickup delay chosen to match the relay. The relay logged elements 1 and 2 at +1.0 and 0.0 ms on event 10043; the replay gives the same. TAP1 = 4.18 and TAP2 = 3.86 check against 20 MVA.

- **Fault during inrush.** The recorded 833 A, B-C pattern was added to event 10043 on each phase pair, at 24 points on the wave. This ignores the effect of the fault on the inrush itself, so read the counts as a comparison, not a prediction.

- **In-zone current.** 833 A x 46 / 7.2 = 5,300 A on the 12.47 kV side. Largest through-fault: 7,200 V / 1.037 Ω = 6,900 A.

- **Fault location.** A-phase loop equation with 3I0 as reference, solved section by section. Shot 1 gives 1.70 miles, shot 3 gives 1.70, each with about 0.46 Ω of fault resistance. The relay’s own method (simple reactance, uniform line) returns 1.38 from the same data, so its data are good and only its line model is wrong. The range comes from 3 to 10% errors in line constants and 1% in measurements.

- **Overcurrent times.** U3 and U4 were taken as the standard U.S. very inverse and extremely inverse curves. The Feeder 3 third-shot time supports that for U4.

- **Standards** are cited from general knowledge. Check them against current editions before quoting them elsewhere. Clock times in the log are watch times, and the relays confirm them to the minute wherever both exist.

#### Appendix B. Relay work on April 28

For William Weber, with Christine present. Allow the time in good weather with T1 carrying normal load.

1.  Proceed only if the engineer has confirmed in writing that event 10044 holds with the new settings.

2.  Save as-found settings and all events. Open TS-1 A and B, tag them and log the time.


… (the rest is in the original file)
