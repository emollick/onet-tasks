# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Longfellow\_press\_report\_2026-12-12.docx

[Open the file](output/Longfellow_press_report_2026-12-12.docx) · Word document, 521 KB

To Nadia Bell, Longfellow Linen. From Abebe Henderson, Minnehaha Laundry Machinery Co. December 12, 2026. This page is for reading to the owners.

The press squeezes the water out of each load after washing, so the dryers have less to do. For a month it has been stopping with alarms, running hot and banging. Shoreham Fluid Power believes its pump is worn out, and has quoted \$39,635 plus tax for a new one.

**Please do not sign that quote. The pump is sound, and a new one would not cure the press.** Two smaller things are wrong.

The first is that the press is misreading its own pressure. On November 10 a pressure sensor broke, and a spare from the shelf went in. It looks the same and plugs in the same, but it is made for a wider range, and the press was never told. Since then the screen has shown one-eighth less than the real pressure. So the press strains for a number it cannot reach, at a real pressure above the maker’s limit. That is where the alarms, the squeal and the heat come from.

The second is a small valve that lets the pressure go at the end of each squeeze. It is sticking. That is the bang. It started in October, most likely from dirty oil: an oil filter that was due in September was never changed. Minnehaha found it due, had none on the truck, and mailed one. It is still on the shelf.

The wetter linen is a third matter, and it is not a fault in the press. Since September the city water has dropped from about 65 degrees to about 40, and cold water does not squeeze out of cloth as well.

**The press can run until Sunday the 20th, if the sensor setting is corrected on Monday.** That takes minutes and costs nothing. By Tuesday night the “pressure not reached” alarms should be gone. If they are not, I have it wrong, and there is still a day left before the quote runs out.

On Sunday the 20th the valve, the sensor and the filter are replaced, the oil is cleaned, and the press is checked against a calibrated gauge. Those parts are not priced yet, but none of them is a pump.

One thing will get a little worse. The extra pressure has been hiding some of the wetness. Once it is corrected, each load will need about a minute and a half more in the dryer, and the dryers could run until about nine instead of eight. Warmer rinse water is the cure for that, and it is the next thing to look into.

#### 1. What is wrong, what isn’t, and how sure I am

The percentages are my judgment, not a calculation. The last column is what would change my mind. The arithmetic is in the workbook, on the sheets named in brackets.

| **Finding**                                                                                           | **How sure** | **What would prove me wrong**                                                              |
|-------------------------------------------------------------------------------------------------------|--------------|--------------------------------------------------------------------------------------------|
| **The sensor fitted November 10 does not match the press setting, so the panel reads 12.5% low**      | 98%          | The sensor label says 0 to 350 bar, or setting P-041 is not 350. Sven reads both on Monday |
| **The alarms, squeal and hot shutdowns come from oil blowing over the relief valve at about 283 bar** | 97%          | Alarms go on after P-041 is corrected                                                      |
| **Decompression valve V5 sticks. One fault causes both the bang and the repeated reloading**          | 95%          | Hold tests still leak with a new V5                                                        |
| **V5 sticks because of dirt, from the overdue filter**                                                | 80%          | V5 comes out clean, with a worn seat                                                       |
| **The linen is wetter because the rinse water is colder**                                             | 95%          | Moisture does not fall when the rinse water is warmer                                      |
| **The pump is sound**                                                                                 | 95%          | More than 5.4 L/min leakage at a true 250 bar on the 20th                                  |
| **The copper in the oil comes from the oil cooler, not the pump**                                     | 65%          | Bright metal in the pump’s case drain oil                                                  |

##### The pressure reading \[True pressure\]

The press expects a sensor that covers 0 to 350 bar (setting P-041). The one from the crib, KTX-41-400-A2, covers 0 to 400. For the same pressure it sends a smaller signal, and the panel shows 350/400 of the truth. At zero both read zero, which is why it passed the ram-up check, Sven’s and Shoreham’s alike.

That one ratio explains the whole of November 10. The press stuck at 232 because 232 on the panel is a true 265, exactly where the pump is set to stop. Turning the pump screw in 3/4 turn raised that setting to about 299, which is above the relief valve at 280. Now the relief valve is what stops the press, at a true 282 or so, or 247 on the panel. It needs 248 to be satisfied.

(picture: Two line charts of pressure over time, panel readings on the left and true pressure on the right)

*Figure 1. The same three squeezes as the panel showed them and as they really were. From the trends saved on the press.*

Four other readings say the same without using the sensor’s part number:

- **Motor power.** It is measured in the starter, not by the sensor. In September the motor took 0.189 kW per bar on the panel. It now takes 0.216, or 1.14 times as much. 400/350 is 1.14.

- **The panel gauge G1.** Shoreham found it reading higher than the panel under load and quoted to replace it. In September it matched our test gauge. G1 has been right all along.

- **Oil at first contact**, before the pump does anything: 9.9 bar in September, 8.7 now. The same ratio again.

- **Heat.** Oil dropping from 282 bar to nothing warms by about 17 °C. On Tuesday Sven measured the relief valve 18 °C hotter than the tank. In September they were equal.

It fails hot because the relief valve gives way slightly earlier in thin oil. Below 40 °C none of the 211 towel and sheet loads failed; above 55 °C, 588 of 591 did. That looks just like a worn pump, so Shoreham’s reading of it was a fair one. While the press sits at the limit, the motor draws about 57 kW against a 45 kW rating, and all of it becomes heat in the oil \[Relief and heat\].

**2,189 loads have been pressed above the maker’s 270 bar limit** since November 10. The membrane has been at about 45 bar, against 43 allowed in continuous use. The records show no sign of damage, but nobody has reported checking the membrane since, and this is the reason the setting cannot wait until the 20th.

##### The sticking valve \[Hold tests, Sticking valve\]

Sven’s tests on December 6 settle this one. In 5 of 8 runs the pressure fell 45 to 64 true bar in a minute; 10 is allowed. Each time, the pipe leaving V5 went hot, and in the three tight runs it did not. It leaked with the motor off, so it is not the pump. It leaked with the ram-up port open and nothing running out, so it is not the ram seals. The prefill valve stayed cold throughout.

The log ties the bang to the reloading. When a load lets go slowly, V5 has not closed clean, and the next load leaks. The switch is almost perfect, which is why the operators saw no pattern by linen type: the cause was always the load before.

(picture: Bar chart of reloading share by previous release time, and line chart of two hold tests)

*Figure 2. Left: 180 bar loads since October 19, sorted by the load before them. Right: Sven’s runs 1 and 2.*

The leak itself is under half a liter a minute, and the pump delivers over 90. So V5 is not why the press misses its pressure. It is a separate fault that began three weeks earlier.

##### The filter \[Filter and oil\]

The filter was at its 1,000 hours on September 14 and is near 1,950 now. Until October 12 its light came on only with cold oil at 5 am. From then on it came on warm, meaning the filter was plugged and oil was bypassing it. One week later V5 began to stick. The lab’s December count is four steps dirtier than September, or roughly sixteen times the particles.

(picture: Three daily bar charts: warm filter light, slow release messages, pressure not reached alarms)

*Figure 3. The order things happened. The filter plugged first, then the valve stuck, then the sensor was changed.*

##### The wetter linen \[Moisture\]

For every program, each 1 °C colder in the last rinse leaves about a quarter point more moisture. The rinse has gone from about 26 °C to 13.5 °C. Polycotton shows it best: it has never had an alarm, and it got wetter too. The leaking valve makes no difference to moisture that I can measure, because the pump keeps topping the pressure up.

The heat reclaim is working. It lifts the water by the same 9.5 °C as in September. It just starts from colder city water.

##### What is not wrong

| **Part**                      | **Why I rule it out**                                                                                                                                                                                                                                                     |
|-------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Main pump**                 | Shoreham’s 5.5 L/min is a good reading, but it was taken at a true 282 bar, not 247. The maker allows 6.1 there. Scaled for pressure, it matches September’s 4.7 at 250. Ram speed shows the pump delivering 93 L/min hot on December 8, against 96 in September \[Pump\] |
| **Ram and piston seals**      | Runs 5 and 6: leaking, with nothing from the open port. Rod and floor dry                                                                                                                                                                                                 |
| **Relief valve RV1**          | It is doing its job, and that has protected the press. It has worked hard for a month, so it gets tested on the 20th                                                                                                                                                      |
| **Oil cooler**                | Water valve wide open, 4 °C in and 31 °C out. It is carrying heat away; there is too much heat. Water in the oil is low, so it is not leaking                                                                                                                             |
| **Coil Y5, valve PV1**        | Right voltage and resistance, no change when swapped. PV1 neck steady at 41 °C                                                                                                                                                                                            |
| **Panel gauge G1**            | See above. Keep it; do not let anyone throw it out this week                                                                                                                                                                                                              |
| **Hotel towels, overloading** | Nordhaven loads weigh the same 50 kg as the rest. The alarms began with the sensor, one day after the first hotel loads                                                                                                                                                   |

##### What I do not know

Nobody has put a test gauge on the press since September, so the true pressures are worked out, not measured. The relief valve may have suffered. And the copper, up from 9 to 46 ppm, is unproven. Tin and lead barely moved, which points away from bronze pump parts and toward the cooler’s copper tubes in hot, more acid oil. The tests on the 20th cover the gauge, the relief valve and the pump; the copper needs another oil sample.

#### 2. The Shoreham quote: do not sign

The quote adds up, and its work is honest. It answers the wrong question. A new pump, set to the maker’s 265 bar, would stop at 232 on the panel and alarm on every towel and sheet load, just as the press did on the morning of November 10. V5 would still bang.

- **Before Wednesday:** Monday’s correction is the test. Towel and sheet loads have been failing 63% of the time, so a few dozen clean loads will settle it.

- **If the alarms stop**, decline the quote. A short note is enough.

- **If they do not stop**, and G1 agrees with the panel, call me on Tuesday. Ask Shoreham to hold the price for a week; do not sign on the day. The pump cannot be returned.

- **One thing in their report to ignore now:** “the compensator can go in another 1/4 turn.” It is already set past the relief valve. More would only add strain.

- **The oil (\$4,480 of the quote):** I would clean it, not replace it, for now. Viscosity and water are in limits. The acid number has risen to 0.68, so sample again in January and decide then.

#### 3. Running until Sunday the 20th

**Yes, with the setting corrected. No, as it stands today.** Until the setting is changed, towel and sheet loads are over the maker’s limit every time. Do steps 1 to 4 before the first load on Monday if this reaches you in time, and by the noon break at the latest. Times are wall clock; the press clock runs an hour ahead.

##### Sven, Monday December 14

1.  **Read two things and write them down.** The label on the sensor should say 0 to 400 bar. Setting P-041 (service level) should say 350. If either is different, stop and call me.

2.  **On one towel or sheet load, read the panel and G1 together** at the end of the squeeze. I expect about 247 on the panel and about 282 on G1.

3.  **Change P-041 from 350 to 400.** Change nothing else.

4.  **Check the next towel load.** Panel and G1 should both show about 248. The squeeze should end by itself in 9 to 12 seconds, with no alarm. If the two differ by more than 10 bar, hold all towel and sheet loads and call me.

5.  **At the noon break, turn the pump screw back out 3/4 turn** (counter-clockwise) and lock it. Main switch locked, ram on its props, pressure released at V5, zero on G1 and M1 first. The next towel load should still reach 248. If not, turn it in 1/8 turn and try again, once. Then call.

6.  **After the last load, fit the filter element from the shelf.** The box should say 40-2318. Lock the main switch, set the ram on its props, and release the pressure by hand at V5. **See zero on G1 and at M1 before you open anything: V5 is the valve that sticks.** Bag the old element and keep it.

7.  **While it is locked out, look at the membrane** for cracks and bulges.

8.  **Order the parts** in section 4.

**If P-041 will not open for you,** lower the program pressures at supervisor level instead: programs 1 and 2 to 218, programs 3 and 4 to 157, program 5 to 105. The squeeze will then stop at about 216 on the panel with G1 near 248, and that is right: go by G1, and ignore the panel limits below. Do one or the other, never both. Put the programs back to 250, 180 and 120 on the 20th, when the sensor is changed.

##### Operators, from Monday’s change until the 20th

| **What you see**                                    | **What to do**                                                                                                     |
|-----------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| **“Pressing pressure not reached” (E-214)**         | Should no longer happen. **Do not just acknowledge and carry on.** Two in a row: stop towels and sheets, call Sven |
| **Panel over 255, or G1 over 260**                  | Stop pressing. Call Sven                                                                                           |
| **Oil over 52 °C**                                  | Tell Sven. It should stay at 50 or below                                                                           |
| **Oil over 60 °C (warning)**                        | Stop feeding. Let the pump idle until the oil is below 50. Call Sven                                               |
| **Filter light at start-up**                        | Normal while the oil is cold. Half an hour most days, about an hour on Mondays                                     |
| **Filter light with warm oil**                      | Do not reset it. Tell Sven. If no new element has come, finish the day                                             |
| **Bang when the ram lets go**                       | Still expected until the 20th, but stand clear. Make a tally mark. Stop if you see oil anywhere                    |
| **Pump loading over and over**                      | Still expected on about one load in three. Keep going                                                              |
| **Pump screw, relief valve seal, sensor, programs** | Nobody touches them after Monday, whoever asks                                                                     |

Three times a day, about 8, noon and 5, write down the panel, G1 and oil temperature. There is a log sheet ready to print in the workbook \[Log to Dec 20\].

#### 4. Sunday, December 20, 6 am to 4 pm

Two people: Sven and one Minnehaha technician with test gauge TG-03. **Delivery, prices and the technician are not confirmed yet.** Order on Monday. A blank record for the day’s readings, with September’s beside them, is in the workbook \[Sunday Dec 20 record\].

| **Part**                                                          | **Order no.** | **Qty** | **Note**                                                                                           |
|-------------------------------------------------------------------|---------------|---------|----------------------------------------------------------------------------------------------------|
| **Decompression valve V5, with coil and orifice**                 | 40-2256       | 1       | The one that matters. If it is late, take the old one out, clean it and run the same tests         |
| **Filter element**                                                | 40-2318       | 3       | One for the 20th, one for January, one for the shelf                                               |
| **Sensor, 0 to 350 bar**                                          | KTX-41-350-A2 | 2       | One to fit, one for the crib. If late, keep the 400 sensor with P-041 at 400; that is also correct |
| **Relief valve cartridge RV1**                                    | 40-2230       | 1       | Fit only if the test fails                                                                         |
| **Filter cart for 700 L, hydraulic oil ISO VG 46 for topping up** |               |         | Cart runs on the tank while the other work goes on                                                 |

##### Order of work

| **Time**  | **Work**                                                                                                                                                                  | **Go on when**                                     |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------|
| **6:00**  | Test gauge on M1, test block in. Before touching anything, read gauge, panel and G1 at 100, 180 and 250 bar. Start the filter cart                                        | Readings written down                              |
| **6:45**  | Lock out, ram on props, release pressure at V5                                                                                                                            | **M1 reads zero**                                  |
| **7:15**  | V5 out. Photograph and bag it before wiping it. New V5 in. New 350 sensor in. New filter element, old one cut open. Membrane and hoses looked over                        | All closed up                                      |
| **9:15**  | Power on. **Set P-041 back to 350 in the same job as the sensor.** Check for leaks at low pressure, then up to 250. Set the press clock back one hour                     | Panel within 2 bar of the test gauge at all points |
| **10:15** | Warm the oil to 45 to 50 °C, cycling on the test block                                                                                                                    | 45 °C                                              |
| **11:30** | Relief valve: turn the pump screw up just long enough to find where it opens, as in September. Then bring the screw back to 265 with the pump stalled. Lock and seal both | 280 and 265                                        |
| **12:15** | Pump leakage at the case drain, 250 bar, oil 50 °C. Catch some for a filter patch                                                                                         | 5.4 L/min or less                                  |
| **12:30** | Ten hold tests at 200 bar, with the ram up and down between them. Time every release                                                                                      | All ten tight                                      |
| **13:45** | Ten real loads kept back from Saturday: five towels, five polycotton                                                                                                      | As below                                           |
| **14:45** | Spare time: relief cartridge if needed, and retest                                                                                                                        | Done by 16:00                                      |

The order matters. The gauge comes first, because it is the only chance to see the press as it was. The sensor comes before the pump screw, because the screw was set wrong by trusting the sensor. The hold tests come last, on the finished machine.

##### What will show whether I was right

| **Reading**                       | **If I am right**                                                                                                    | **If I am wrong**                                                                                             |
|-----------------------------------|----------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| **Gauge against panel, 6 am**     | Agree within about 3 bar, after Monday’s change                                                                      | A gap: the sensor itself is faulty. Replacing it is still the cure                                            |
| **Old V5 and cut-open filter**    | Dirt or varnish on the seat, a loaded filter                                                                         | Clean valve with a scored seat: wear, not dirt. Replacing it still cures it                                   |
| **Ten hold tests**                | Each drops 10 bar or less; September was 3.6. With the old valve, ten clean runs in a row would be a 1-in-100 chance | Any leak: feel the pipes as Sven did. Hot at the prefill neck means PV1; oil from the ram-up port means seals |
| **Pressure release from 250 bar** | 2.3 seconds, every time, no bang                                                                                     | Slow: orifice or pipe after V5 is blocked                                                                     |
| **Pump leakage at a true 250**    | 4.7 to 5.0 L/min                                                                                                     | Over 5.4: the pump is at its limit. Then price one, without a Wednesday deadline                              |
| **Relief valve**                  | Opens at 275 to 285                                                                                                  | Lower: a month of blowing has worn it. Fit the cartridge                                                      |
| **Towel loads**                   | About 10 s to pressure, 3 or 4 top-ups, no alarm                                                                     | Over 12 s: back to pump and relief valve                                                                      |
| **The week after**                | Oil 50 °C or below, about 0.38 kWh a load on the power meter (0.52 since November 10), no E-214 or E-219             | Anything else: call me                                                                                        |

#### 5. What Nicole should expect

**The repair will not shorten her evenings. Expect about 1½ minutes more per load, starting the day the setting is changed,** not after the 20th. Dryer time follows moisture almost exactly: one point is one minute.

(picture: Scatter of moisture against rinse temperature for towels and polycotton before and after November 10)

*Figure 4. Each dot is a load. The arrow is the step Nicole will see when the pressure is corrected, at today’s rinse temperature.*

| **Moisture left, %**               | **Late September, 26 °C rinse** | **Now, 13.5 °C rinse** | **Once corrected, 13.5 °C rinse** |
|------------------------------------|---------------------------------|------------------------|-----------------------------------|
| **Towels**                         | 52.8                            | 54.2                   | 56.0                              |
| **Flat cotton**                    | 48.8                            | 50.2                   | 52.0                              |
| **Polycotton**                     | 38.3                            | 40.4                   | 41.5                              |
| **Gowns, blankets**                | 43.3                            | 45.5                   | 46.4                              |
| **Microfiber**                     | 31.3                            | 33.7                   | 34.2                              |
| **Average dryer minutes per load** | 22.5                            | 25.2                   | 26.6                              |

- **Her day.** On 160 loads that is close to 4 more dryer hours in total, or about an hour later on four dryers. With only three running it is nearer an hour and a quarter. If some loads skip the dryers or a dryer has spare room, less.

- **Why it is up since September.** Colder water added about 3.2 minutes a load, and more towels, mostly the hotel’s, added 0.9. The excess pressure took back 1.4.

- **The cure is warmer rinse water.** Six degrees more in the last rinse, to about 19 °C, cancels the change. Back at September’s 26 °C it would save about 3 minutes a load, over 8 dryer hours a day. Ask your washer supplier what it takes to heat the reclaim tank. I cannot cost it, because the files do not give the liters of rinse water per load. Stay under 28 °C until Brandtner confirms a limit; the log has nothing warmer.

- **If nothing is done**, it eases by itself as the city water warms in spring. Any further drop this winter adds a quarter minute per degree.

- **One option after the 20th.** Polycotton and gowns have in fact been pressed at about 205 bar, not 180. If Brandtner agrees it is safe for the fabric, setting them there on purpose gives back about a third of a minute on the average load. Not before the 20th; it would blur the test.

#### 6. Our part in this, and what I assumed

- **The filter was partly ours.** Our September inspection found it due and left it in. We mailed one and did not follow up. We should have.

- **We also stand to earn from this repair**, and Shoreham is a competitor. That is why the first test is one you can see for yourselves on Monday, free.

- **Nobody did anything careless on November 10.** The spare was in the crib with the same plug and thread, and the panel gave Sven a believable number. I do not know who supplied that spare. If it was us, that is ours too. Once the 350 is fitted, do not put the 400 back in the crib.

- **I worked from the records.** I assumed P-041 is still at the maker’s 350, and that “400” in the part number is the range. Step 1 on Monday checks both.

- **Filter hours** for September 14 to 27 are estimated, because the log starts on the 28th.

- **The dryer forecast** uses the load mix since November 30 and a 13.5 °C rinse.

## Longfellow\_press\_workbook\_2026-12-12.xlsx

[Open the file](output/Longfellow_press_workbook_2026-12-12.xlsx) · Excel workbook, 1.5 MB

**Sheet: Start here**

| Longfellow Linen, Brandtner PMX 40 no. PMX40-0417: the numbers behind the report |   |   |
|---|---|---|
| Blue = typed in from a source file. Black = formula, click it to see how it is made. Yellow = a result used in the report. |   |   |
| Sheet | Question it answers | Result (live) |
| Inputs | Every fixed number and its source |   |
| True pressure | What was the real pressure when the panel said 247? | 282 bar |
| Pump | Is the pump leaking past the maker's limit? | No: 5.5 measured, limit 6.1 L/min |
| Relief and heat | Why does it fail hot? | 0% fail below 40 C, 99% above 55 C |
| Hold tests | Which part lets the pressure down? | 5 of 8 runs leak, all through V5 |
| Sticking valve | Are the bang and the reloading the same fault? | After a slow release 99.8% of next loads reload; after a normal one 0.1% |
| Daily | Day by day counts, meter, temperatures |   |
| Moisture | Why is the linen wetter? | 0.25 points wetter per 1 C colder rinse (towels) |
| Dryers | What happens to dryer time when the pressure is corrected? | +1.4 min per load, 3.8 dryer hours a day |
| Filter and oil | What started it | Filter at about 1,942 h of 1,000 |
| Log to Dec 20 | Blank log for the operators |   |
| Sunday Dec 20 record | Blank test record with what to expect |   |
| Cycle log | All 9,159 loads, with seven worked columns on the right |   |
| Trend data | Pressing strokes from the saved trends, used for motor power and ram speed |   |
| The press clock has run one hour ahead of the wall clock since November 1. The cycle log and messages are in press clock; the shift book, Sven's tests and the power meter are in wall clock. |   |   |
| "True" pressure before 11/10 is the panel figure: it matched Minnehaha's test gauge on 9/14. |   |   |
| "Since 11/10" starts at the first load on the new sensor (cycle 53762). |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Every fixed number used on the other sheets, with where it came from. |   |   |   |
| Item | Value | Unit | Source |
| Panel range set in the press, P-041 | 350 | bar | Manual 7.2. Not read off the press itself: read it Monday before changing it |
| Range of sensor fitted 11/10, KTX-41-400-A2 | 400 | bar | Shift book 11/10 (SD). 400 read from the part number: check the label |
| Compensator (PC) setting, September | 265 | bar | Minnehaha inspection 9/14; manual 7.3 |
| Compensator change per turn | 45 | bar/turn | Manual 7.3 |
| Turned in on 11/10 | 0.75 | turn | Shift book 11/10 (SD) |
| Relief valve (RV1) starts to open | 280 | bar | Minnehaha inspection 9/14; manual 7.3 |
| Maximum permitted hydraulic pressure | 270 | bar | Manual 2 |
| Membrane pressure at 250 bar | 40 | bar | Manual 2 |
| Membrane maximum, continuous | 43 | bar | Manual 2 |
| Pump size | 56 | cm3/rev | Manual 2 |
| Motor speed | 1770 | rpm | Manual 2 |
| Motor rating | 45 | kW | Manual 2 |
| Cylinder bore | 400 | mm | Manual 2 |
| First load on the new sensor (cycle no.) | 53762 |   | Cycle log: first load after the 10:14 to 10:36 press-clock signal-loss messages |
| First load after the screw was turned in (cycle no.) | 53786 |   | Cycle log: first load that went past 232 |
| Oil density x specific heat | 1.65 | MJ/m3 K | Handbook value for mineral oil, not measured here |
| Normal pressure release time, 250 bar loads | 2.34 | s | Cycle log average 9/28 to 10/17 |
| Normal pressure release time, 180 bar loads | 1.96 | s | Cycle log average 9/28 to 10/17 |
| Normal pressure release time, 120 bar loads | 1.56 | s | Cycle log average 9/28 to 10/17 |
| Rinse temperature to forecast for | 13.5 | C | Average of 12/7 to 12/9, cycle log |
| Rinse temperature, last week of September | 26.4 | C | Cycle log average 9/28 to 10/3 |
| Loads on a full weekday | 160 | loads | Daily readings |

**Sheet: True pressure**

| What the pressure really is |   |   |   |   |
|---|---|---|---|---|
| The panel still thinks the sensor is a 350 bar one. A 400 bar sensor puts out less current for the same pressure, so the panel reads low. |   |   |   |   |
| Panel reading turned into true pressure (since 11/10) |   |   |   |   |
| Step | Panel, bar | True, bar |   |   |
| True pressure for each 1 bar on the panel | 1 | 1.1429 |   | 400 / 350 |
| Stall before the screw was turned in (shift book: "stops at 232") | 232 | 265.143 |   | Matches the 265 compensator setting. The pump was fine, it was stopping where it is set to stop |
| Where the press stops today, warm (Shoreham, 12/2) | 247 | 282.286 |   | Above the 270 limit. Relief valve starts to open at 280 |
| Highest reading logged since 11/10 | 248.5 | 284 |   |   |
| Polycotton and gown program, set 180 | 180 | 205.714 |   | These loads have also been pressed harder than intended |
| Microfibre program, set 120 | 120 | 137.143 |   |   |
| Panel reading needed to give a true 250 | 218.75 | 250 |   | Fallback setting for programs 1 and 2 if P-041 cannot be changed |
| Panel reading needed to give a true 180 | 157.5 | 180 |   | Fallback for programs 3 and 4 |
| Panel reading needed to give a true 120 | 105 | 120 |   | Fallback for program 5 |
| Compensator setting after 3/4 turn in |   | 298.75 |   | Higher than the relief valve, so the relief valve is now what stops the press |
| Membrane pressure at the 12/2 reading (limit 43) |   | 45.1657 |   | Over the continuous limit |
| Loads pressed above 270 bar since 11/10 |   | 2189 |   | From the cycle log |
| Loads pressed above 270 bar before 11/10 |   | 0 |   |   |
| Independent checks that do not use the sensor label |   |   |   |   |
| Check | September | Now | Ratio | What it should be |
| Motor kW per bar on the panel, pressing stroke (TR-01 and TR-05) | 0.189 | 0.2164 | 1.1449 | 1.143 if the panel reads low by 350/400; 1.000 if the panel is right. Motor power is measured in the starter, not by PT1 |
| Same, the 12/8 trend (TR-07) | 0.189 | 0.2159 | 1.142 | 1.143 |
| Same, polycotton (TR-02 and TR-08) | 0.1891 | 0.216 | 1.1421 | 1.143 |
| Panel reading at first contact, before pumping (TR-01 and TR-05), bar | 9.9 | 8.7 | 1.1379 | 1.143. Same head of oil, read lower |
| Compensator setting / panel reading at the stall | 265 | 232 | 1.1422 | 1.143 |
| Panel gauge G1 against the panel | same at 250 | G1 higher under load, same at zero |   | Shoreham 12/2. G1 matched the test gauge in September, so G1 is the one to believe. No G1 figure was written down |
| Oil heating across the relief valve at that pressure, C |   | 17.1082 |   | Pressure drop / (density x specific heat). Sven measured valve body 78 and tank 60 on 12/8 |
| measured on 12/8, C |   | 18 |   |   |

**Sheet: Pump**

| Is the pump worn out? |   |   |   |   |
|---|---|---|---|---|
| Two separate checks: the leakage Shoreham measured, and how much oil the pump delivers, worked out from how fast the ram moves. |   |   |   |   |
| Maker's leakage limit (manual 8.2) |   |   |   |   |
| Pressure at pump, bar | Limit, L/min |   |   |   |
| 100 | 2.2 |   |   |   |
| 150 | 3.2 |   |   |   |
| 200 | 4.3 |   |   |   |
| 250 | 5.4 |   |   |   |
| 280 | 6.1 |   |   |   |
| 300 | 6.5 |   |   |   |
| Shoreham's reading, 12/2 |   |   |   |   |
| Item | Shoreham used | True |   | Note |
| Pressure at the pump, bar | 247 | 282.286 |   |   |
| Leakage measured, L/min | 5.5 | 5.5 |   | Oil 51 C |
| Maker's limit at that pressure, L/min | 5.334 | 6.1457 |   | Straight line between the two nearest table values |
| Result | over | inside |   | Their reading was good. It was compared against the limit for the wrong pressure |
| Margin left, % |   | 0.1051 |   |   |
| September leakage at 250 bar, L/min |   | 4.7 |   | Minnehaha 9/14, oil 50 C |
| September leakage scaled up to today's pressure, L/min |   | 5.307 |   | Leakage rises about in step with pressure. The small rest is hotter, slightly thinner oil. No sign of new wear |
| Oil delivered, from ram speed |   |   |   |   |
| Ram area, m2 | 0.1257 |   |   |   |
| Pump at 100 %, L/min | 99.12 |   |   |   |
| Pressure rise against the solid test block, true bar/s (TR-09) | 213.465 |   |   |   |
| Delivery = ram area x ram speed / (1 - pressure rise rate / pressure rise rate on the solid block). The last part accounts for oil used to squeeze up the pressure. |   |   |   |   |
| Trend, true pressure window | Ram speed, mm/s | Pressure rise, true bar/s | Delivery, L/min | Note |
| TR-01, 200 to 250 bar | 10.479 | 37.0105 | 95.5819 | September, oil 46 C |
| TR-06, 200 to 250 bar | 10.4121 | 39.3658 | 96.2562 | 12/3, cold oil 33 C |
| TR-05, 200 to 250 bar | 10.2462 | 36.1319 | 92.9948 | 11/19, oil 58 C |
| TR-07, 200 to 250 bar | 10.2176 | 36.5689 | 92.9646 | 12/8, oil 61 C, the worst day |
| Loss since September, hot, L/min |   |   | 2.6173 | Out of 99. A pump that could not make pressure would be far below this |
| What the small leak in V5 amounts to |   |   |   |   |
| Pressure lost in test run 2, true bar/min | 54.8571 |   |   |   |
| Oil needed per true bar, mL (pump delivery / rise rate) | 7.4627 |   |   |   |
| Leak through V5, L/min | 0.4094 |   |   | Far too small to stop the pump reaching pressure. So there are two separate faults |

**Sheet: Relief and heat**

| Why it fails hot, and where the heat comes from |   |   |   |   |   |
|---|---|---|---|---|---|
| The relief valve opens a little earlier as the oil thins, so the panel can only just reach 248 when the oil is cool. |   |   |   |   |   |
| Loads on 250 bar programs since the screw was turned in (cycle log) |   |   |   |   |   |
| Oil temperature, C | From | To | Loads | "Not reached" (E-214) | Share failing |
| 20 to 40 | 20 | 40 | 211 | 0 | 0 |
| 40 to 44 | 40 | 44 | 132 | 11 | 0.0833 |
| 44 to 48 | 44 | 48 | 461 | 159 | 0.3449 |
| 48 to 50 | 48 | 50 | 269 | 165 | 0.6134 |
| 50 to 55 | 50 | 55 | 525 | 457 | 0.8705 |
| 55 to 67 | 55 | 67 | 591 | 588 | 0.9949 |
| All |   |   | 2189 | 1380 | 0.6304 |
| 250 bar loads before 11/10 |   |   | 2775 | 0 | 0 |
| 180 and 120 bar loads, all dates |   |   | 4184 | 0 | 0 |
| Is it the hotel towels? (terry, since the screw was turned in) |   |   |   |   |   |
| Customer | Loads | Dry kg, average | Share failing | Oil C, average |   |
| Nordhaven hotel (NLH) | 742 | 50.0518 | 0.6402 | 50.3489 | Same weight. The small difference goes with the hotter oil in the hours they run |
| All other terry | 548 | 50.0031 | 0.5566 | 48.5783 |   |
| Power and heat |   |   |   |   |   |
| Motor power stuck at the limit, 11/10 before the screw, kW | 6.3 |   |   |   | Trend TR-03: compensator holding, almost no heat |
| Motor power stuck at the limit, now, kW | 57.3 |   |   |   | Trend TR-05 and TR-07: full flow over the relief valve. Motor is rated 45 kW |
| as a share of motor rating | 1.2733 |   |   |   |   |
| Electricity per load before 11/10, kWh | 0.3783 |   |   |   |   |
| Electricity per load after 11/10, kWh | 0.5203 |   |   |   |   |
| Extra electricity for each failed load, kWh | 0.357 |   |   |   | Slope of kWh per load against failed share, by day. Nearly all of it ends up as heat in the oil |

**Sheet: Hold tests**

| Sven's tests of December 6, sorted by what each one rules out |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Panel numbers as written. True pressures use 400/350. Manual 8.1 permits 10 bar in 60 s. |   |   |   |   |   |   |   |   |   |   |   |
| Run | Time | Setup | Start, panel | 60 s, panel | Drop, panel | Drop, true bar | Pass 10 bar? | T2 pipe at V5, C | PV1 neck, C | T1 pipe, C | V5 pipe hot? |
| 1 | 10:12 | as is | 198 | 195 | 3 | 3.4286 | holds | 44 | 41 | 48 | no |
| 2 | 10:19 | as is | 198 | 150 | 48 | 54.8571 | LEAKS | 54 | 41 | 48 | hot |
| 3 | 10:25 | as is | 198 | 156 | 42 | 48 | LEAKS | 57 | 41 | 48 | hot |
| 4 | 10:38 | ram-up hose off, open | 198 | 195 | 3 | 3.4286 | holds | 47 | 41 | 48 | no |
| 5 | 10:44 | ram-up hose off, open | 198 | 142 | 56 | 64 | LEAKS | 57 | 41 | 48 | hot |
| 6 | 10:50 | ram-up hose off, open | 198 | 159 | 39 | 44.5714 | LEAKS | 58 | 41 | 48 | hot |
| 7 | 11:02 | motor off once up | 198 | 148 | 50 | 57.1429 | LEAKS | 58 | 41 | 47 | hot |
| 8 | 11:08 | motor off once up | 198 | 194 | 4 | 4.5714 | holds | 48 | 41 | 46 | no |
|   |   | Leaking runs |   |   |   |   | 5 of 8 |   |   |   |   |
|   |   | Starting pressure, true bar |   |   |   | 226.286 |   |   |   |   |   |
| What each result says |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Part |   | Suspect because |   |   | Finding |   |   |   |   |
|   |   | Piston seal in the cylinder |   | Sven's guess |   |   | Cleared. Runs 5 and 6 leaked with the ram-up port open and nothing came out of it |   |   |   |   |
|   |   | Pump, directional valve |   | Shoreham |   |   | Cleared as the cause of the drop. Run 7 leaked with the motor off; the T1 return pipe never warmed up |   |   |   |   |
|   |   | Prefill valve PV1 |   | manual list |   |   | Cleared. Its neck stayed at 41 C in every run |   |   |   |   |
|   |   | Check valve CV1 |   | manual list |   |   | Unlikely. A leak there would have to pass the closed directional valve into T1, and T1 stayed level |   |   |   |   |
|   |   | Coil Y5 |   | manual list |   |   | Cleared. 24.1 V on, 0 V off, 21 ohm; swapping plugs changed nothing |   |   |   |   |
|   |   | Decompression valve V5 |   | manual list |   |   | Found. Its outlet pipe ran 54 to 58 C on all 5 leaking runs, 44 to 48 C on all 3 tight ones |   |   |   |   |

**Sheet: Sticking valve**

| The bang and the reloading are one valve |   |   |   |   |   |
|---|---|---|---|---|---|
| If V5 lets go slowly on one load (bang), it has not closed clean, and the next load leaks and reloads. |   |   |   |   |   |
| 180 bar loads since 10/19, sorted by how slowly the load BEFORE them let go |   |   |   |   |   |
| Load before let go slower than normal by | From, s | To, s | Loads | Reloaded 4+ times | Share |
| up to 0.2 s (normal) | -2 | 0.2 | 1690 | 1 | 0.0006 |
| 0.2 to 0.6 s | 0.2 | 0.6 | 307 | 87 | 0.2834 |
| 0.6 s or more | 0.6 | 9 | 483 | 482 | 0.9979 |
| 180 bar loads before 10/19 |   |   | 1114 | 0 | 0 |
| By week |   |   |   |   |   |
| Week starting | 180 bar loads | Reloading | Share reloading | "Release time exceeded" (E-219) per working day | Filter light on warm (E-226), times |
| 2026-09-28 | 322 | 0 | 0 | 0 | 0 |
| 2026-10-05 | 388 | 0 | 0 | 0 | 0 |
| 2026-10-12 | 404 | 0 | 0 | 0 | 4 |
| 2026-10-19 | 431 | 58 | 0.1346 | 3.5 | 14 |
| 2026-10-26 | 343 | 50 | 0.1458 | 2.3333 | 18 |
| 2026-11-02 | 391 | 70 | 0.179 | 2.6667 | 15 |
| 2026-11-09 | 291 | 67 | 0.2302 | 9.8333 | 17 |
| 2026-11-16 | 299 | 80 | 0.2676 | 13.5 | 11 |
| 2026-11-23 | 237 | 65 | 0.2743 | 12.4 | 16 |
| 2026-11-30 | 314 | 125 | 0.3981 | 18 | 18 |
| 2026-12-07 | 174 | 55 | 0.3161 | 19.3333 | 13 |
| How many tight tests in a row prove the repair |   |   |   |   |   |
| Chance one load leaks with the old valve (last two weeks) | 0.3689 |   |   |   |   |
| Tests in a row on 12/20 | 10 |   |   |   |   |
| Chance of 10 tight runs if nothing had been fixed | 0.01 |   |   |   |   |

**Sheet: Daily**

| Day by day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts are live from the Cycle log sheet. Message counts, meter kWh and the plant readings are typed in from the source files. Dates are the same on both clocks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Loads | 250 bar loads | E-214 not reached | Oil C, max | Oil C, average | E-219 release time | Filter light warm | Oil stop (E-232) | Meter kWh | kWh per load | Failed share | City water C | Reclaim tank C | Rinse C, average | Moisture %, average |
| 2026-09-28 | 165 | 96 | 0 | 50.3 | 45.9188 | 0 | 0 | 0 | 61.11 | 0.3704 | 0 | 18.3 | 27 | 27.5079 | 45.3291 |
| 2026-09-29 | 158 | 93 | 0 | 49.9 | 46.8139 | 0 | 0 | 0 | 60.22 | 0.3811 | 0 | 17 | 26.8 | 26.5937 | 45.4759 |
| 2026-09-30 | 163 | 115 | 0 | 49.8 | 46.7043 | 0 | 0 | 0 | 62.27 | 0.382 | 0 | 16.9 | 26.5 | 26.2399 | 46.9117 |
| 2026-10-01 | 161 | 105 | 0 | 50 | 46.9702 | 0 | 0 | 0 | 61.47 | 0.3818 | 0 | 17 | 26.9 | 26.4429 | 44.8801 |
| 2026-10-02 | 165 | 57 | 0 | 49.4 | 46.5552 | 0 | 0 | 0 | 61.04 | 0.3699 | 0 | 16.7 | 26.1 | 26.0733 | 42.9358 |
| 2026-10-03 | 85 | 27 | 0 | 48.7 | 44.4365 | 0 | 0 | 0 | 32.72 | 0.3849 | 0 | 16.5 | 26.5 | 25.6165 | 44.2329 |
| 2026-10-05 | 162 | 91 | 0 | 49.6 | 45.3228 | 0 | 0 | 0 | 61.9 | 0.3821 | 0 | 17 | 26.5 | 26.2401 | 45.8957 |
| 2026-10-06 | 161 | 56 | 0 | 49.1 | 46.3615 | 0 | 0 | 0 | 59.05 | 0.3668 | 0 | 16 | 25.9 | 25.5447 | 42.3398 |
| 2026-10-07 | 164 | 87 | 0 | 49.5 | 46.4012 | 0 | 0 | 0 | 60.74 | 0.3704 | 0 | 16.2 | 25.8 | 25.5518 | 44.5067 |
| 2026-10-08 | 161 | 96 | 0 | 49.4 | 46.3075 | 0 | 0 | 0 | 61.29 | 0.3807 | 0 | 16.1 | 25.4 | 25.4857 | 46.6466 |
| 2026-10-09 | 163 | 56 | 0 | 48.8 | 46.0411 | 0 | 0 | 0 | 60.53 | 0.3713 | 0 | 15.4 | 25.1 | 24.8325 | 43.2393 |
| 2026-10-10 | 76 | 27 | 0 | 48.4 | 43.8921 | 0 | 0 | 0 | 31.95 | 0.4204 | 0 | 15.8 | 25.1 | 24.7947 | 42.6118 |
| 2026-10-12 | 158 | 69 | 0 | 48.7 | 44.6481 | 0 | 1 | 0 | 59.94 | 0.3794 | 0 | 15.2 | 25 | 24.4544 | 45.281 |
| 2026-10-13 | 160 | 93 | 0 | 47.8 | 45.5019 | 0 | 1 | 0 | 60.28 | 0.3767 | 0 | 14.2 | 23.3 | 23.3744 | 45.1769 |
| 2026-10-14 | 161 | 94 | 0 | 48.4 | 45.7702 | 0 | 0 | 0 | 61.68 | 0.3831 | 0 | 14.6 | 24.1 | 23.8553 | 47.2547 |
| 2026-10-15 | 162 | 62 | 0 | 48 | 45.5772 | 0 | 1 | 0 | 60.04 | 0.3706 | 0 | 14.2 | 23.8 | 23.3963 | 43.1068 |
| 2026-10-16 | 165 | 77 | 0 | 48 | 45.5224 | 0 | 0 | 0 | 61.58 | 0.3732 | 0 | 13.9 | 23 | 23.1879 | 45.5945 |
| 2026-10-17 | 82 | 33 | 0 | 47.5 | 43.7171 | 0 | 1 | 0 | 33.06 | 0.4032 | 0 | 13.5 | 22.7 | 22.8073 | 45.8305 |
| 2026-10-19 | 166 | 100 | 0 | 47.6 | 44.2735 | 5 | 0 | 0 | 61.81 | 0.3723 | 0 | 13.2 | 22.7 | 22.4952 | 46.9301 |
| 2026-10-20 | 156 | 72 | 0 | 47.4 | 45.1647 | 5 | 2 | 0 | 60.44 | 0.3874 | 0 | 12.6 | 22.2 | 21.9147 | 46.7538 |
| 2026-10-21 | 160 | 79 | 0 | 47.5 | 45.1806 | 2 | 2 | 0 | 60.27 | 0.3767 | 0 | 12.8 | 22.7 | 21.9969 | 45.64 |
| 2026-10-22 | 160 | 91 | 0 | 47.4 | 45.0925 | 6 | 3 | 0 | 61.13 | 0.3821 | 0 | 11.8 | 21.9 | 21.3756 | 45.7987 |
| 2026-10-23 | 163 | 63 | 0 | 47.6 | 45.2202 | 3 | 4 | 0 | 60.2 | 0.3693 | 0 | 12.3 | 22 | 21.6883 | 44.8577 |
| 2026-10-24 | 83 | 12 | 0 | 47.4 | 43.506 | 0 | 3 | 0 | 31.29 | 0.377 | 0 | 12.6 | 22.7 | 21.6313 | 42.0458 |
| 2026-10-26 | 165 | 96 | 0 | 47.3 | 43.9927 | 2 | 1 | 0 | 62.39 | 0.3781 | 0 | 11.4 | 20.8 | 20.8067 | 47.8352 |
| 2026-10-27 | 161 | 91 | 0 | 47.4 | 45.0516 | 5 | 3 | 0 | 61.38 | 0.3812 | 0 | 11.4 | 20.7 | 20.6609 | 47.4888 |
| 2026-10-28 | 167 | 66 | 0 | 47.5 | 45.0832 | 0 | 3 | 0 | 59.97 | 0.3591 | 0 | 11.5 | 21 | 20.8653 | 44.1216 |
| 2026-10-29 | 158 | 82 | 0 | 47.3 | 45.5215 | 2 | 7 | 0 | 59.71 | 0.3779 | 0 | 11.8 | 21.5 | 21.2297 | 45.3209 |
| 2026-10-30 | 158 | 98 | 0 | 47.4 | 45.0386 | 2 | 3 | 0 | 61.11 | 0.3868 | 0 | 11.3 | 20.8 | 20.7215 | 47.0468 |
| 2026-10-31 | 82 | 44 | 0 | 47.3 | 43.4293 | 3 | 1 | 0 | 32.9 | 0.4012 | 0 | 12.2 | 22.1 | 21.3659 | 45.7134 |
| 2026-11-02 | 166 | 98 | 0 | 47.2 | 44.0018 | 1 | 3 | 0 | 61.69 | 0.3716 | 0 | 11 | 21 | 20.2687 | 47.7819 |
| 2026-11-03 | 156 | 44 | 0 | 47.3 | 44.9423 | 1 | 2 | 0 | 58.73 | 0.3765 | 0 | 11.4 | 21.2 | 20.7199 | 43.6647 |
| 2026-11-04 | 166 | 79 | 0 | 47.3 | 45.0765 | 1 | 6 | 0 | 61.26 | 0.369 | 0 | 11.6 | 21.1 | 20.9139 | 45.6904 |
| 2026-11-05 | 159 | 87 | 0 | 47.6 | 45.2881 | 4 | 1 | 0 | 61.91 | 0.3894 | 0 | 11.7 | 21.1 | 20.8057 | 47.5277 |
| 2026-11-06 | 160 | 62 | 0 | 47.3 | 44.9606 | 5 | 0 | 0 | 59.9 | 0.3744 | 0 | 10.9 | 20.7 | 20.305 | 44.0763 |
| 2026-11-07 | 82 | 47 | 0 | 47.1 | 43.3378 | 4 | 3 | 0 | 32.5 | 0.3963 | 0 | 10.7 | 20.1 | 19.7841 | 47.3085 |
| 2026-11-09 | 163 | 99 | 0 | 46.9 | 43.7908 | 8 | 2 | 0 | 62.37 | 0.3826 | 0 | 9.7 | 19.2 | 18.9196 | 48.6466 |
| 2026-11-10 | 143 | 65 | 26 | 49.3 | 45.1126 | 8 | 2 | 0 | 61.44 | 0.4297 | 0.1818 | 8.9 | 18.1 | 18.2951 | 46.6406 |
| 2026-11-11 | 160 | 112 | 78 | 65.4 | 51.8431 | 16 | 3 | 0 | 85 | 0.5312 | 0.4875 | 8.8 | 18.7 | 18.115 | 46.5956 |
| 2026-11-12 | 159 | 96 | 57 | 59.8 | 49.7931 | 8 | 4 | 0 | 80.02 | 0.5033 | 0.3585 | 8.8 | 18.4 | 18.1138 | 47.5453 |
| 2026-11-13 | 164 | 96 | 57 | 59.2 | 49.0043 | 13 | 5 | 0 | 80.61 | 0.4915 | 0.3476 | 7.9 | 16.9 | 17.3701 | 46.9512 |
| 2026-11-14 | 84 | 64 | 39 | 57.3 | 49.2476 | 6 | 1 | 0 | 45.43 | 0.5408 | 0.4643 | 7.6 | 17.5 | 16.9524 | 48.6095 |
| 2026-11-16 | 158 | 94 | 55 | 60.5 | 47.4772 | 13 | 2 | 0 | 79.49 | 0.5031 | 0.3481 | 8.1 | 17.2 | 17.4861 | 47.4639 |
| 2026-11-17 | 158 | 81 | 66 | 61.2 | 52.3506 | 18 | 1 | 0 | 83.06 | 0.5257 | 0.4177 | 8 | 17.3 | 17.3272 | 45.931 |
| 2026-11-18 | 159 | 66 | 18 | 51.4 | 45.5937 | 14 | 2 | 0 | 67.89 | 0.427 | 0.1132 | 7.2 | 16.8 | 16.6151 | 45.573 |
| 2026-11-19 | 154 | 137 | 103 | 63.3 | 52.974 | 18 | 2 | 0 | 93.12 | 0.6047 | 0.6688 | 7.7 | 17.3 | 17.0344 | 50.7682 |
| 2026-11-20 | 158 | 120 | 91 | 65.8 | 52.2905 | 11 | 3 | 1 | 92.4 | 0.5848 | 0.5759 | 7.1 | 16.6 | 16.4494 | 48.8696 |
| 2026-11-21 | 79 | 35 | 20 | 53.2 | 46.3861 | 7 | 1 | 0 | 39.39 | 0.4986 | 0.2532 | 6.8 | 15.9 | 15.7772 | 45.2241 |
| 2026-11-23 | 158 | 97 | 69 | 59.3 | 48.6392 | 11 | 3 | 0 | 83.38 | 0.5277 | 0.4367 | 6.3 | 15.7 | 15.6949 | 48.0411 |
| 2026-11-24 | 161 | 99 | 59 | 57.7 | 49.464 | 10 | 2 | 0 | 81.69 | 0.5074 | 0.3665 | 5.8 | 15.4 | 15.1304 | 47.9528 |
| 2026-11-25 | 161 | 116 | 74 | 57.7 | 50.4186 | 17 | 6 | 0 | 85.78 | 0.5328 | 0.4596 | 5.5 | 15.4 | 14.8211 | 49.346 |
| 2026-11-27 | 161 | 103 | 70 | 61.1 | 49.1547 | 20 | 2 | 0 | 84.54 | 0.5251 | 0.4348 | 5 | 14.6 | 14.2888 | 47.4814 |
| 2026-11-28 | 83 | 49 | 10 | 49.9 | 44.8458 | 4 | 3 | 0 | 37.29 | 0.4493 | 0.1205 | 5.2 | 15.2 | 14.2759 | 47.9904 |
| 2026-11-30 | 163 | 71 | 27 | 53.6 | 45.2294 | 13 | 3 | 0 | 70.49 | 0.4325 | 0.1656 | 5.2 | 14.4 | 14.5374 | 46.0865 |
| 2026-12-01 | 161 | 106 | 54 | 62.3 | 48.128 | 18 | 3 | 0 | 81.22 | 0.5045 | 0.3354 | 5.8 | 15.2 | 15.0236 | 49.0516 |
| 2026-12-02 | 164 | 85 | 61 | 63.2 | 50.2091 | 18 | 4 | 0 | 82.79 | 0.5048 | 0.372 | 5.3 | 14.6 | 14.6976 | 45.7341 |
| 2026-12-03 | 160 | 94 | 60 | 61 | 49.1194 | 21 | 3 | 0 | 84.87 | 0.5304 | 0.375 | 4.6 | 14.1 | 14.095 | 47.3094 |

… (5 more rows and more columns in the original file)

**Sheet: Moisture**

| Why the linen comes out wetter |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One straight line per program: moisture against rinse temperature, with one step for the extra pressure since 11/10. All from the cycle log. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Program | Loads before | Rinse C before | Moisture before | Loads since | Rinse C since | Moisture since | Points per 1 C of rinse | Step since 11/10 at the same rinse temperature | Late Sept rinse, as it was | Now, forecast rinse | Once pressure is corrected, same rinse | Change when corrected | Reclaim tank back at late-Sept warmth, correct pressure |
| Terry | 1352 | 23.053 | 53.617 | 1290 | 15.5491 | 53.7396 | -0.2488 | -1.7448 | 52.7841 | 54.2495 | 55.9943 | 1.7448 | 52.7841 |
| Flat cotton | 1423 | 22.9277 | 49.6454 | 910 | 15.571 | 49.6576 | -0.2525 | -1.8457 | 48.7685 | 50.1806 | 52.0263 | 1.8457 | 48.7685 |
| Polycotton | 1544 | 22.9801 | 39.128 | 818 | 15.5053 | 39.923 | -0.2471 | -1.0518 | 38.2831 | 40.4184 | 41.4702 | 1.0518 | 38.2831 |
| Gown/blanket | 815 | 22.6866 | 44.2042 | 417 | 15.8719 | 44.8815 | -0.2425 | -0.9755 | 43.3035 | 45.4568 | 46.4323 | 0.9755 | 43.3035 |
| Microfibre | 416 | 23.3613 | 31.9738 | 174 | 15.631 | 33.204 | -0.2293 | -0.542 | 31.2772 | 33.6926 | 34.2345 | 0.542 | 31.2772 |
| Plain check without any line fitting: loads with rinse between 17.5 and 19.5 C, before and after 11/10 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Program | Loads before | Moisture before | Loads since | Moisture since | Difference |   |   |   |   |   |   |   |   |
| Terry | 77 | 54.5987 | 256 | 53.1 | -1.4987 |   |   |   |   |   |   |   |   |
| Flat cotton | 71 | 50.6831 | 146 | 49.0712 | -1.6119 |   |   |   |   |   |   |   |   |
| Polycotton | 56 | 40.1732 | 131 | 39.2962 | -0.877 |   |   |   |   |   |   |   |   |
| Gown/blanket | 48 | 45.1146 | 89 | 44.1674 | -0.9472 |   |   |   |   |   |   |   |   |
| Microfibre | 6 | 32.5 | 50 | 32.764 | 0.264 |   |   |   |   |   |   |   |   |
| The "before" loads averaged about half a degree warmer rinse, so the true step is a little larger than shown. Microfibre has only 6 loads before, so its line means little. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Does the leaking valve make linen wetter? (180 bar loads since 10/19, at the same rinse temperature) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Program | Tight loads | Rinse C | Moisture | Reloading loads | Rinse C | Moisture | Difference at same rinse |   |   |   |   |   |   |
| Polycotton, since 11/10 | 569 | 15.5803 | 39.9388 | 249 | 15.3337 | 39.8867 | -0.113 |   |   |   |   |   |   |
| Gown/blanket, since 11/10 | 300 | 16.015 | 44.843 | 117 | 15.5051 | 44.9803 | 0.0137 |   |   |   |   |   |   |
| Next to nothing. The press tops the pressure back up, so the linen does not notice the leak. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Is the heat reclaim failing? |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reclaim minus city | first 6 days | 9.5667 | last 6 days | 9.4333 |   |   |   |   |   |   |   |   |   |
| Same lift both times. The reclaim works; it starts from colder city water. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Dryers**

| What Nicole should expect |   |   |   |   |
|---|---|---|---|---|
| Dryer minutes follow moisture almost exactly, day by day. |   |   |   |   |
| Dryer minutes for each 1 point of moisture | 0.9869 |   |   | 62 days, plant readings against cycle log |
| Starting value | -21.9671 |   |   |   |
| How well it fits (1 = perfect) | 0.9842 |   |   |   |
| Load mix |   |   |   |   |
| Program | Share 9/28 to 10/3 | Share since 11/30 | Moisture change when corrected, points | Note |
| Terry | 0.2765 | 0.3267 | 1.7448 |   |
| Flat cotton | 0.2731 | 0.264 | 1.8457 |   |
| Polycotton | 0.252 | 0.2463 | 1.0518 |   |
| Gown/blanket | 0.107 | 0.1136 | 0.9755 |   |
| Microfibre | 0.0914 | 0.0494 | 0.542 |   |
| Average minutes per load |   |   |   |   |
| Case | Moisture, % | Dryer min per load | Change from now |   |
| Late September: September mix, warm rinse, correct pressure | 45.053 | 22.4976 | -2.6659 |   |
| same but with today's mix (more towels, mostly the hotel) | 46.0128 | 23.4448 | -1.7187 |   |
| Now: today's mix, 13.5 C rinse, pressure too high | 47.7542 | 25.1635 | 0 |   |
| After the pressure is corrected: same mix and rinse | 49.2081 | 26.5984 | 1.4349 | From the afternoon the setting is changed |
| What it means for the day |   |   |   |   |
| Extra dryer hours a day on a full weekday | 3.8265 |   |   |   |
| spread over 4 dryers, minutes later | 57.3979 |   |   |   |
| spread over 3 dryers, minutes later | 76.5306 |   |   |   |
| Assumes every load goes through a dryer and the dryers have no spare room. If some do not, the delay is shorter. |   |   |   |   |
| Where the rise since September came from, minutes per load |   |   |   |   |
| More towels in the mix | 0.9472 |   |   |   |
| Colder rinse water | 3.1536 |   |   |   |
| Too much pressure since 11/10 (hides some of it) | -1.4349 |   |   |   |
| Total | 2.6659 |   |   |   |
| Warming the rinse water |   |   |   |   |
| Points per 1 C of rinse, today's mix | -0.2477 |   |   |   |
| Degrees of warmer rinse that cancel the change | 5.8697 |   |   |   |
| Rinse temperature needed, C | 19.3697 |   |   |   |
| Minutes saved per load if the rinse were back at 26.4 C | 3.1536 |   |   |   |
| Dryer hours a day saved at 26.4 C | 8.4096 |   |   |   |
| The cost of warming the water is not worked out: the litres of fresh rinse water per load are not in the files. |   |   |   |   |

**Sheet: Filter and oil**

| The filter nobody changed, and what the oil says |   |   |   |   |
|---|---|---|---|---|
| Filter hours when inspected 9/14 |   | 1000 |   | Minnehaha 9/14: "1,000 h reached. Not changed" |
| Press hours 9/28 to 12/9 (first to last load each day) |   | 789 |   | Cycle log |
| Press hours 9/14 to 9/27, estimated |   | 152.71 |   | 12 working days at the same average |
| Filter hours by 12/9 |   | 1941.71 |   | About twice its rated 1,000 h. Element arrived 10/2 and is on the shelf |
| Order in which things happened |   |   |   |   |
| Event | Date |   |   | Source |
| Filter found due, not changed | 9/14 |   |   | Minnehaha inspection |
| New element arrives, put on the bench | 10/2 |   |   | Shift book |
| Filter light comes on with warm oil for the first time | 10/12 |   |   | Message log, 48 C. Up to then only at cold start, going out at about 33 C |
| First "release time exceeded", first reloading | 10/19 |   |   | Message log and cycle log |
| First bang written down | 10/20 |   |   | Shift book |
| Sensor breaks, 400 bar spare fitted | 11/10 |   |   | Shift book. 9:14 wall clock = 10:14 press clock |
| Pump screw turned in 3/4 turn | 11/10 |   |   | Shift book |
| First oil temperature warning | 11/11 |   |   | Message log |
| Stopped on hot oil | 11/20 and 12/4 |   |   | Message log |
| Oil lab results (Prairie) |   |   |   |   |
| Test | 3/18 | 9/14 | 12/2 | What I make of it |
| Particle count ISO 4406 | 18/16/13 | 19/17/14 | 23/21/17 | Maker wants 18/16/13 or better. Each step of 1 is about twice the dirt; this is 4 steps up since September |
| Copper, ppm | 7 | 9 | 46 | See below |
| Tin, ppm | 0 | 0 | 1 | Bronze pump parts carry tin or lead. Neither moved to speak of |
| Lead, ppm | 1 | 1 | 1 |   |
| Iron, ppm | 6 | 7 | 10 | Slight |
| Acid number, mg KOH/g | 0.35 | 0.41 | 0.68 | Oil has been cooked. Still usable, recheck |
| Viscosity at 40 C, cSt | 46.2 | 45.9 | 44.3 | In limits |
| Water, ppm | 110 | 130 | 180 | In limits. The cooler is not leaking |
| Zinc, ppm | 412 | 405 | 372 | Additive, slightly used |
| Silicon, ppm | 6 | 7 | 15 | Dirt |
| Copper: the oil cooler has a copper tube bundle (manual 2), and hot, more acid oil dissolves copper. That fits copper going up alone. It is a likely reading, not a proven one: check the case drain oil for metal on 12/20 and look at copper again in the January sample. |   |   |   |   |

**Sheet: Log to Dec 20**

| Running log, Monday December 14 to Saturday December 19 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Fill in three times a day (about 8 am, noon, 5 pm wall clock), on a towel or sheet load, at the end of the squeeze. |   |   |   |   |   |   |   |   |   |   |
| Date | Time | Panel at end of squeeze, bar | G1 gauge at the same moment, bar | Difference, bar | Oil C | "Not reached" since last entry | Bangs since last entry | "Release time" messages | Filter light on, oil warm? Y/N | Remarks / initials |
| Expect |   | 248 to 249 | same | 5 or less | 50 or less | 0 | still some | still some | N | From the log before 11/10 |
| Stop, call |   | over 255 | over 260 | over 10 | 60 | 2 in a row | any oil leak |   |   | Over 52 C oil: tell Sven |
| 2026-12-14 | 8 am |   |   |   |   |   |   |   |   |   |
| 2026-12-14 | noon |   |   |   |   |   |   |   |   |   |
| 2026-12-14 | 5 pm |   |   |   |   |   |   |   |   |   |
| 2026-12-15 | 8 am |   |   |   |   |   |   |   |   |   |
| 2026-12-15 | noon |   |   |   |   |   |   |   |   |   |
| 2026-12-15 | 5 pm |   |   |   |   |   |   |   |   |   |
| 2026-12-16 | 8 am |   |   |   |   |   |   |   |   |   |
| 2026-12-16 | noon |   |   |   |   |   |   |   |   |   |
| 2026-12-16 | 5 pm |   |   |   |   |   |   |   |   |   |
| 2026-12-17 | 8 am |   |   |   |   |   |   |   |   |   |
| 2026-12-17 | noon |   |   |   |   |   |   |   |   |   |
| 2026-12-17 | 5 pm |   |   |   |   |   |   |   |   |   |
| 2026-12-18 | 8 am |   |   |   |   |   |   |   |   |   |
| 2026-12-18 | noon |   |   |   |   |   |   |   |   |   |
| 2026-12-18 | 5 pm |   |   |   |   |   |   |   |   |   |
| 2026-12-19 | 8 am |   |   |   |   |   |   |   |   |   |
| 2026-12-19 | noon |   |   |   |   |   |   |   |   |   |

… (3 more sheets in the original file: Sunday Dec 20 record, Cycle log, Trend data)
