# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TR-3\_photonic\_selection.xlsx

[Open the file](output/TR-3_photonic_selection.xlsx) · Excel workbook, 346 KB

**Sheet: Selection**

| TR-3: photonic approach by feature |   |   |   |   |   |
|---|---|---|---|---|---|
| For section 4 of feature list rev C. Numbers are linked to the calc sheets. Costs are per head at quantity 250. |   |   |   |   |   |
| Feature | What we use | Wavelength | Part numbers | The number that shows it meets | Passed over, and why |
| F1<br>Surface state | Four lasers fired in turn at the road, one receiver. Reported 5 times a second. Each return is read as a ratio to the 1064 nm line. Water and ice absorb differently at 1450 and 1550 nm. Snow stands out by its own ratios, so a white edge line no longer looks like snow. | 1064 nm (reference), 1310, 1450 and 1550 nm | Lasers: LX1064-T56, LX1310-T56, LX1450-T56, LX1550-T56<br>Collimators: AC-9-NIR x 4<br>Receiver: RL-25-NIR lens, LP950-12 filter, IG17-2000 detector<br>Window: SA-25-AR sapphire | Water and ice at least 4.9σ apart from 0.10 to 1.0 mm. Needs 3σ.<br>A 0.10 mm film is 16σ from a dry road.<br>Snow at least 7.0σ from any clear film, dry road or lane paint.<br>Class 1 sums 0.72 and 0.25. Each needs to be below 1.<br>Window loses 1 % in the grit test. Limit 8 %. | • TR-2 pair, 1310 and 1550 nm: 0σ. Every water film looks the same as an ice film about a third as thick. That is the WET-for-ICE fault in the field log.<br>• 1490 in place of 1450 nm: \$28.80 cheaper, but only 2.7σ.<br>• 1625 in place of 1550 nm: works, \$41.40 dearer. 1650 nm: 18 weeks.<br>• MEMS … |
| F2<br>Water film thickness | Same lasers and receiver as F1, no extra parts. 1450 and 1550 nm measure thin films. 1310 against 1064 nm measures thick ones, where the other two have gone dark. | 1310 / 1064 nm for thick films. 1450 and 1550 nm for thin ones | As F1 | Error (1σ) 0.016 mm or less up to 0.5 mm. Limit 0.05.<br>0.136 mm or less up to 3.0 mm. Limit 0.15.<br>Condition: the true 1310 nm laser wavelength is stored for each head. Without that, ±5 nm adds about 0.2 mm at 3.0 mm. | • 980 in place of 1064 nm: \$28.70 cheaper, but error is 0.18 mm at 3.0 mm. It also takes the Class 1 sum to 0.96.<br>• TR-2 pair: 1550 nm is absorbed almost completely past 1 mm, which is why TR-2 read 1.0 mm in a 2.5 mm puddle.<br>• Three lasers: no set of three meets F1 and F2. |
| F3<br>Road temperature | Heat radiation from the road, read by a narrow 5° thermopile through a germanium window. | 8 to 14 µm | Sensor: TP-05F<br>Window: GE-20-DLC germanium | Spot 210 mm long at the 1800 mm mount. Limit 250.<br>Error ±0.72 °C combined, ±0.96 °C if both parts add, under a clear sky, road -10 to +5 °C. Limit ±1.0.<br>±0.88 °C combined on dry road, clear or cloudy, with the firmware sky setting at -21 °C.<br>Response 0.25 s. Limit 0.5.<br>Window loses 2 % … | • TR-2 sensor, 10°: \$15.60 cheaper, but spot is 421 mm.<br>• Industrial pyrometer: ±1.0 °C before any other error, rated to -20 °C.<br>• 3 to 5 µm pyrometer: only good above +30 °C.<br>• Small thermal camera: ±3 °C.<br>• Zinc selenide and HDPE windows: lose 24 % and 31 % to grit. Sapphire blocks … |
| F4<br>Head height | Pulsed laser ranging module, sharing window P3 with the camera. | 905 nm | Module: PL905-10<br>Window: BF-4530-HC (shared with F6) | ±15 mm. Limit ±20.<br>Reaches 3 m in full sun on a 3 % target. Longest path is 2.08 m, and new asphalt is about 5 %.<br>Class 1 on its own certificate.<br>Window loses 6 % to grit. | • 940 nm chip sensor, \$5.40: 0.8 m in full sun.<br>• Ultrasonic, \$22.50: loses its echo on loose snow, as Cutler Pass found, and ±1 % is 21 mm at full height.<br>• 655 nm triangulation: 40 klux limit and Class 2.<br>• 1550 nm ranging: needs a 10 % target, asphalt is darker. \$410. |
| F5<br>Visibility | Forward scatter head on the mast. It measures light scattered at 42° by fog or snow in open air. | 850 nm | FS42-850 | ±12 % over 10 to 2,000 m. Limit ±20 % over 20 to 1,000 m.<br>240 mm and 1.1 kg. Mast takes 300 mm and 1.5 kg.<br>The data sheet does not give a separate figure for snow, so this needs a snow check. | • Backscatter, \$95: ±50 % in snow.<br>• Transmissometer, \$120: path is too short. Its ±0.5 % drift becomes ±279 % at 1,000 m. |
| F6<br>Night picture | Infrared strobe bar, timed with the camera shutter. | 940 nm | Lamp: BAR-940-IP69<br>Window: BF-4530-HC (shared with F4) | 1.48 W/m² on the road from data sheet figures. Needs 0.69 at 940 nm, where the camera is less sensitive.<br>No red glow at 940 nm.<br>To be checked at the 1800 mm mount, where the beam spreads and one bar may fall short. | • 850 nm bar, \$3 cheaper and brighter to the camera: glows dull red. A driver reported the trial lamp on 11 Feb.<br>• White bar, \$12 cheaper: plainly visible. |
| F7<br>Dirty window warning | A small LED and photodiode at the rim of window P1. They look across the glass, not at the road. | 850 nm | SBK-850 | Alarm set at 11 % loss. With ±4 % error it always comes on by 15 % and never before 7 %.<br>Reading does not involve the road. | • Capacitive ring, \$8.70: senses water only, not salt haze or pits.<br>• Watching the F1 signal level: changes with the road surface, which F7 rules out. |
| F8<br>Residual salt | Not light. Keep the SC-10 spray conductivity puck behind the wheel, as a \$420 accessory. The TR-3 head does not measure salt. | None | SC-10 (our own, outside the head) | SC-10 was within 3 g/m² of the wipe test both times in the field log (9 against 10, 22 against 19). Limit ±5.<br>Not shown above 22 g/m². | • Raman probe: must sit 7.5 mm from the road, Class 3B, 300 mW, \$3,900, 20 weeks. Chloride has no Raman line of its own.<br>• Refractometer: prism has to be wet by the liquid, so it touches the road water. Rated from 0 °C. |

**Sheet: Parts list**

| TR-3 head: photonic parts for one head |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qty 250 prices. Part, price, power and lead come live from the Quotes sheet by item number. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Vendor part no. | Description | Feature | Qty | Mounts at | Electrical port or driver channel | Unit price, \$ | Cost, \$ | Power, W | Lead, weeks | Rated, °C | Sees, °C | Temp OK? |
| E-02 | LX1064-T56 | Laser diode 1064 nm, FP, TO-56, 20 mW cw | F1 F2 | 1 | P1 block | Emitter channel 1 (reference) | 38.5 | 38.5 | 0.12 | 10 | -40 to 75 | 45 ±2 (block) | Yes |
| E-03 | LX1310-T56 | Laser diode 1310 nm, FP, TO-56, 10 mW cw | F1 F2 | 1 | P1 block | Emitter channel 2 | 8.4 | 8.4 | 0.12 | 4 | -40 to 85 | 45 ±2 (block) | Yes |
| E-04 | LX1450-T56 | Laser diode 1450 nm, FP, TO-56, 15 mW cw | F1 F2 | 1 | P1 block | Emitter channel 3 | 46 | 46 | 0.12 | 12 | -40 to 75 | 45 ±2 (block) | Yes |
| E-06 | LX1550-T56 | Laser diode 1550 nm, FP, TO-56, 10 mW cw | F1 F2 | 1 | P1 block | Emitter channel 4 | 12.6 | 12.6 | 0.12 | 4 | -40 to 85 | 45 ±2 (block) | Yes |
| O-01 | AC-9-NIR | Molded asphere collimator, 9 mm, AR 1000-1650 nm | F1 F2 | 4 | P1 block | None, optic | 6.4 | 25.6 | 0 | 5 | -40 to 85 | 45 ±2 (block) | Yes |
| O-02 | RL-25-NIR | Receiver lens, 25 mm f/1, AR 1000-1650 nm | F1 F2 | 1 | P1 block | None, optic | 19 | 19 | 0 | 5 | -40 to 85 | 45 ±2 (block) | Yes |
| O-03 | LP950-12 | Long-pass filter, 950 nm cut-on, 12.5 mm, OD4 to 930 nm | F1 F2 | 1 | P1 block | None, optic | 13 | 13 | 0 | 6 | -50 to 100 | 45 ±2 (block) | Yes |
| D-01 | IG17-2000 | InGaAs photodiode, 2 mm, TO-5, 900-1700 nm | F1 F2 | 1 | P1 block | Lock-in receiver | 34 | 34 | 0.05 | 6 | -40 to 85 | 45 ±2 (block) | Yes |
| W-03 | SA-25-AR | Sapphire window, 25 x 2 mm, inner face AR 1000-1650 nm | F1 F2 | 1 | P1 window | None, optic | 46 | 46 | 0 | 8 | -50 to 200 | -40 to 55 | Yes |
| F-01 | SBK-850 | Side-lit backscatter pair: 850 nm LED and Si photodiode, fits behind a 25 mm window rim | F7 | 1 | P1 window rim | Own small circuit, 4 kHz | 4.6 | 4.6 | 0.05 | 5 | -40 to 85 | -40 to 55 | Yes |
| T-02 | TP-05F | Thermopile module 8-14 µm, 5° full field of view, I2C | F3 | 1 | P2 | I2C | 29.5 | 29.5 | 0.03 | 6 | -40 to 85 | -40 to 55 | Yes |
| W-05 | GE-20-DLC | Germanium window, 20 x 2 mm, DLC outside, AR inside | F3 | 1 | P2 window | None, optic | 58 | 58 | 0 | 10 | -50 to 90 | -40 to 55 | Yes |
| H-02 | PL905-10 | Pulsed laser ranging module 905 nm | F4 | 1 | P3, beside camera | UART | 64 | 64 | 1.1 | 8 | -40 to 70 | -40 to 55 | Yes |
| W-08 | BF-4530-HC | Borosilicate window, 45 x 30 x 3 mm, hard coat outside | F4 F6 | 1 | P3 window | None, optic | 14 | 14 | 0 | 5 | -50 to 150 | -40 to 55 | Yes |
| L-02 | BAR-940-IP69 | LED bar 940 nm, 60 x 45°, IP69K | F6 | 1 | Lamp bar bracket | Lamp strobe output | 41 | 41 | 0.35 | 5 | -40 to 60 | -40 to 55 | Yes |
| V-01 | FS42-850 | Forward-scatter head, 850 nm LED, 42°, heated hoods | F5 | 1 | Mast | RS-485 | 186 | 186 | 1.6 | 12 | -40 to 60 | -40 to 55 | Yes |
| Total, one head |   |   |   |   |   |   |   | 640.2 | 3.66 | 12 |   |   |   |
| Limit (G4, G5, G8) |   |   |   |   |   |   |   | 700 | 5 | 16 |   |   |   |
| Left |   |   |   |   |   |   |   | 59.8 | 1.34 | 4 |   |   |   |
| Total if a second L-02 is needed |   |   |   |   |   |   |   | 681.2 | 4.01 | 12 |   |   |   |
| Not counted, as G4 and G5 say: camera, boards, housing, cables, block heater, SC-10. Yellow cells can be changed. Power is the average from the quotes sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Board connections, for the board changes |   |   |   |   |   |   |   |   |   |   |   |   |   |
| On the board |   | Used by |   |   | Feature | Change from TR-2, and notes |   |   |   |   |   |   |   |
| Emitter channel 1 |   | E-02  LX1064-T56, 1064 nm |   |   | F1 F2 | New laser. Reference line, read by every other channel |   |   |   |   |   |   |   |
| Emitter channel 2 |   | E-03  LX1310-T56, 1310 nm |   |   | F1 F2 | Same part as TR-2. No longer the reference |   |   |   |   |   |   |   |
| Emitter channel 3 |   | E-04  LX1450-T56, 1450 nm |   |   | F1 F2 | New laser |   |   |   |   |   |   |   |
| Emitter channel 4 |   | E-06  LX1550-T56, 1550 nm |   |   | F1 F2 | Same part as TR-2 |   |   |   |   |   |   |   |
| Lock-in receiver |   | D-01  IG17-2000 |   |   | F1 F2 | Same part as TR-2. 10 kHz, four equal slots. Hold the reading during the 2 ms lamp strobe |   |   |   |   |   |   |   |
| I2C |   | T-02  TP-05F |   |   | F3 | Replaces T-01 on the same bus. 5° part |   |   |   |   |   |   |   |
| UART |   | H-02  PL905-10 |   |   | F4 | New |   |   |   |   |   |   |   |
| RS-485 |   | V-01  FS42-850 |   |   | F5 | New. Cable to the mast |   |   |   |   |   |   |   |
| Lamp strobe output |   | L-02  BAR-940-IP69 |   |   | F6 | New. One strobe every 2 s, 2 ms, with the camera |   |   |   |   |   |   |   |
| F7 circuit |   | F-01  SBK-850 |   |   | F7 | New small circuit, 4 kHz, so it stays off the 10 kHz lock-in |   |   |   |   |   |   |   |
| Nothing left over |   | SC-10 |   |   | F8 | All ports are now used. Check which port SC-10 uses today; see Open points |   |   |   |   |   |   |   |
| Channel order is my choice. Any order works electrically. TR-2 channel numbers were not in the folder, so keep 1310 and 1550 where they are if that saves board work. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Limits that apply to everything |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Limit |   |   |   | Result |   |   | Met? |   |   |   |   |   |
| G1 | Class 1, sum below 1 in each band |   |   |   | Retina band 0.72, above 1400 nm 0.25 |   |   | Yes |   |   |   |   |   |
| G2 | Rated for the temperature each part sees |   |   |   | 16 of 16 lines |   |   | Yes |   |   |   |   |   |
| G3 | No moving optics |   |   |   | None in any part chosen |   |   | Yes |   |   |   |   |   |
| G4 | Cost no more than \$700 |   |   |   | \$640.20 |   |   | Yes |   |   |   |   |   |
| G5 | Average power no more than 5 W |   |   |   | 3.66 W |   |   | Yes |   |   |   |   |   |
| G6 | Carried-over driver board |   |   |   | 4 of 4 emitter channels, one of each port |   |   | Yes |   |   |   |   |   |
| G7 | Window grit loss no more than 8 % |   |   |   | P1 1 %, P2 2 %, P3 6 % |   |   | Yes |   |   |   |   |   |
| G8 | Lead no more than 16 weeks |   |   |   | Longest 12 weeks |   |   | Yes |   |   |   |   |   |
| G9 | Cheaper one wins where both meet |   |   |   | Every cheaper line fails a number; see Quotes, column S |   |   | Yes |   |   |   |   |   |

**Sheet: Open points**

| Open points |   |   |   |
|---|---|---|---|
| Assumptions behind the selection and what would settle each one. |   |   |   |
| Who | Point | What to do | When |
| Igor | F2 meets 3.0 mm only if each 1310 nm laser is calibrated. The ±5 nm tolerance alone shifts the reading by about 0.2 mm at 3.0 mm. | Add a water-cell check or a stored laser wavelength to the production test, at block temperature. | Before pilot test |
| Igor | TN-014 fitted m = 2.3 only up to 2 mm. The 2 to 3 mm range was added in rev C. | One bench run with 2.5 and 3.0 mm of water. | Before pilot test |
| Igor | The 3 % ratio error relies on the stored pavement correction, which was made for 1310 nm as reference. Raw spread across the five surfaces is 6 to 11 % against 1064 nm. Without correction F1 still passes, F2 does not. | Redo the correction with 1064 nm as reference, lane paint included. | Before pilot test |
| Teresa | F3 error depends on the sky. A fixed -35 °C sky setting is right on a clear night but reads up to 1.1 °C warm on dry road under cloud, before sensor error. | Use a fixed sky setting near -21 °C: at most 0.9 °C combined in either case. Better, let F1 pick the emissivity (dry 0.95, wet and ice 0.97, snow 0.98). | Firmware |
| Teresa | Lamp light at the highest mount. The 55 % figure has no distance. My estimate for 1800 mm is about 0.55 W/m² with one bar against 0.69 needed. | Measure at 2.08 m. If short, add a second L-02 on the same strobe line. Cost and power are on the Parts list, and both limits still hold. Samir would need room on the bracket. | Pilot, before the 250 order |
| Peter | V-01 is quoted at ±12 % with no separate figure for snow. V-03, from the same vendor, is ±50 % in snow. | Run the shelf sample in blowing snow, or get the vendor to state a snow figure. | Before 2 Nov if possible |
| Samir | V-01 has an 850 nm LED, the same color that drew the red light complaint. | Mount it so the LED hood faces away from following traffic, and look at it from behind at night. | Mast bracket |
| Samir | H-02 and the camera share P3. The two H-02 apertures span 35 mm, so they must lie along the 45 mm side. That leaves about 19 mm of window height for the camera lens, less the frame. | Check against the camera lens diameter. | Before 2 Nov |
| Samir | P1 now carries all four emitters the sketch allows. A 25 mm lens with 9 mm collimators on both sides is 43 mm across, behind a 22 mm clear opening. | Check that all four beams clear the window edge and meet on the same patch of road. | Before 2 Nov |
| Teresa | SC-10: the folder does not say how it connects. TR-3 uses every port on the board. | If SC-10 needs RS-485 it can share that bus with V-01 at another address. If it needs UART or I2C, that needs a decision. | Before board changes |
| Monique | Belcourt has a minimum lot of 50 on coated parts. The pilot needs 12 each of SA-25-AR and GE-20-DLC. | Order 50 of each and carry 38 into production. At the qty 25 price that is \$6,400 for both. | 2 Nov order |
| Monique | The quotes for the parts chosen run out between 15 Dec 2026 (Belcourt) and 31 Mar 2027. The \$700 limit has to hold for the later order of 250. | Ask for the qty 250 prices to be held, Belcourt first. | Before 15 Dec |
| Peter | F7 sees films that scatter. A clear liquid film, such as wet magnesium chloride (23 Nov), will not trip it. | Tell customers to wipe the window if readings look wrong after liquid deicer. Try it on a pilot head. | Pilot |

**Sheet: F1-F2 chosen**

| F1 and F2: the four lines we chose, step by step |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Method from TN-014 sections 1 to 3. Type other wavelengths in the yellow cells to try a different set. Reference line goes first. |   |   |   |   |   |   |   |   |   |   |   |   |
| Film factor m | 2.3 | TN-014 s.1 | Dry ratio err. | 0.03 | Recv. floor | 0.01 | Floor seen through reference? (1 yes, 0 no) |   |   |   | 1 |   |
|   | Reference | Line 2 | Line 3 | Line 4 |   | Result |   |   |   | Value | Limit | Met? |
| Wavelength, nm | 1064 | 1310 | 1450 | 1550 |   | F1: smallest water/ice separation, σ |   |   |   | 4.924 | 3 | Yes |
| Water absorption, 1/mm | 0.0128 | 0.141 | 2.64 | 1.2 |   | F1: smallest snow/film separation, σ |   |   |   | 6.9725 | 3 | Yes |
| Ice absorption, 1/mm | 0.0214 | 0.127 | 1.86 | 3.37 |   | F2: largest error to 0.5 mm, mm |   |   |   | 0.016 | 0.05 | Yes |
| m x (line - reference), water, 1/mm |   | 0.2949 | 6.0426 | 2.7306 |   | F2: largest error 0.5 to 3.0 mm, mm |   |   |   | 0.1356 | 0.15 | Yes |
| m x (line - reference), ice, 1/mm |   | 0.2429 | 4.2288 | 7.7018 |   | G1: Class 1 sum, retina band |   |   |   | 0.7212 | 1 | Yes |
|   |   |   |   |   |   | G1: Class 1 sum, above 1400 nm |   |   |   | 0.25 | 1 | Yes |
|   |   |   |   |   |   | F1: 0.10 mm water or ice against dry road, σ |   |   |   | 16.2364 | 3 | Yes |
| Why TR-2 cannot do it |   |   |   |   |   |   |   |   |   |   |   |   |
| With one ratio (1550/1310) every water film has an ice twin this many times thinner: |   |   |   |   |   |   |   |   |   | 3.0623 |   |   |
| So the separation is 0 for any thickness. This matches the WET-for-ICE reports of 19 Nov, 3 Dec, 9 Jan and 12 Feb in the field log. |   |   |   |   |   |   |   |   |   |   |   |   |
| The TR-2 error column also explains the 14 Jan entry (2.5 mm of water read as 1.0): 1550 nm has nothing left to measure past about 1 mm. |   |   |   |   |   |   |   |   |   |   |   |   |
| Floor: the 1 % is of the dry return in that channel. Dividing by the reference return makes it slightly larger as the film thickens, so L4 = 1 is the stricter reading. L4 = 0 gives the plain one. |   |   |   |   |   |   |   |   |   |   |   |   |
| TN-014 fitted m from 0.1 to 2 mm. The error between 2 and 3 mm is therefore an extrapolation. |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Water film |   |   | Ice film |   |   | Separation, σ |   | Water thickness error, 1σ, mm |   |   |   |
| Thickness d, mm | Ratio line 2 | Ratio line 3 | Ratio line 4 | Ratio line 2 | Ratio line 3 | Ratio line 4 | Water, closest ice | Ice, closest water | TR-3, this set | Limit | TR-2 pair 1310/1550 |   |
| 0.05 | 0.9854 | 0.7392 | 0.8724 | 0.9879 | 0.8094 | 0.6804 |   |   | 0.0049 | 0.05 | 0.0132 |   |
| 0.1 | 0.9709 | 0.5465 | 0.7611 | 0.976 | 0.6552 | 0.4629 | 12.3869 | 16.3497 | 0.0052 | 0.05 | 0.0135 |   |
| 0.15 | 0.9567 | 0.404 | 0.6639 | 0.9642 | 0.5303 | 0.315 | 17.2565 | 21.3933 | 0.0057 | 0.05 | 0.0138 |   |
| 0.2 | 0.9427 | 0.2986 | 0.5792 | 0.9526 | 0.4292 | 0.2143 | 20.5597 | 23.1852 | 0.0064 | 0.05 | 0.0142 |   |
| 0.25 | 0.9289 | 0.2208 | 0.5053 | 0.9411 | 0.3474 | 0.1458 | 22.3682 | 22.726 | 0.0074 | 0.05 | 0.0148 |   |
| 0.3 | 0.9153 | 0.1632 | 0.4408 | 0.9297 | 0.2812 | 0.0992 | 23.014 | 21.0878 | 0.0088 | 0.05 | 0.0155 |   |
| 0.35 | 0.9019 | 0.1206 | 0.3845 | 0.9185 | 0.2276 | 0.0675 | 22.8311 | 18.9407 | 0.0103 | 0.05 | 0.0164 |   |
| 0.4 | 0.8887 | 0.0892 | 0.3355 | 0.9074 | 0.1842 | 0.0459 | 22.0734 | 16.6838 | 0.0121 | 0.05 | 0.0175 |   |
| 0.45 | 0.8757 | 0.0659 | 0.2927 | 0.8965 | 0.1491 | 0.0312 | 20.9242 | 14.5496 | 0.014 | 0.05 | 0.0188 |   |
| 0.5 | 0.8629 | 0.0487 | 0.2553 | 0.8856 | 0.1207 | 0.0213 | 19.5208 | 12.6579 | 0.016 | 0.05 | 0.0204 |   |
| 0.55 | 0.8503 | 0.036 | 0.2227 | 0.875 | 0.0977 | 0.0145 | 17.9714 | 11.0515 | 0.0181 | 0.15 | 0.0224 |   |
| 0.6 | 0.8379 | 0.0266 | 0.1943 | 0.8644 | 0.0791 | 0.0098 | 16.3623 | 9.726 | 0.0205 | 0.15 | 0.0248 |   |
| 0.65 | 0.8256 | 0.0197 | 0.1695 | 0.854 | 0.064 | 0.0067 | 14.761 | 8.6511 | 0.0231 | 0.15 | 0.0276 |   |
| 0.7 | 0.8135 | 0.0146 | 0.1479 | 0.8437 | 0.0518 | 0.0046 | 13.2168 | 7.7842 | 0.0261 | 0.15 | 0.0309 |   |
| 0.75 | 0.8016 | 0.0108 | 0.129 | 0.8335 | 0.0419 | 0.0031 | 11.7629 | 7.083 | 0.0294 | 0.15 | 0.0348 |   |
| 0.8 | 0.7899 | 0.008 | 0.1125 | 0.8234 | 0.0339 | 0.0021 | 10.4188 | 6.5079 | 0.033 | 0.15 | 0.0393 |   |
| 0.85 | 0.7783 | 0.0059 | 0.0982 | 0.8135 | 0.0275 | 0.0014 | 9.1932 | 6.027 | 0.0372 | 0.15 | 0.0446 |   |
| 0.9 | 0.7669 | 0.0043 | 0.0856 | 0.8036 | 0.0222 | 0.001 | 8.0877 | 5.6147 | 0.0417 | 0.15 | 0.0507 |   |
| 0.95 | 0.7557 | 0.0032 | 0.0747 | 0.7939 | 0.018 | 0.0007 | 7.0984 | 5.2516 | 0.0467 | 0.15 | 0.0578 |   |
| 1 | 0.7446 | 0.0024 | 0.0652 | 0.7844 | 0.0146 | 0.0005 | 6.2189 | 4.924 | 0.052 | 0.15 | 0.066 |   |
| 1.05 | 0.7337 | 0.0018 | 0.0569 | 0.7749 | 0.0118 | 0.0003 |   |   | 0.0577 | 0.15 | 0.0755 |   |
| 1.1 | 0.723 | 0.0013 | 0.0496 | 0.7655 | 0.0095 | 0.0002 |   |   | 0.0635 | 0.15 | 0.0864 |   |
| 1.15 | 0.7124 | 0.001 | 0.0433 | 0.7563 | 0.0077 | 0.0001 |   |   | 0.0695 | 0.15 | 0.0989 |   |
| 1.2 | 0.702 | 0.0007 | 0.0378 | 0.7472 | 0.0063 | 0.0001 |   |   | 0.0754 | 0.15 | 0.1133 |   |
| 1.25 | 0.6917 | 0.0005 | 0.0329 | 0.7382 | 0.0051 | 0.0001 |   |   | 0.0812 | 0.15 | 0.1299 |   |
| 1.3 | 0.6816 | 0.0004 | 0.0287 | 0.7292 | 0.0041 | 0 |   |   | 0.0866 | 0.15 | 0.149 |   |
| 1.35 | 0.6716 | 0.0003 | 0.0251 | 0.7204 | 0.0033 | 0 |   |   | 0.0915 | 0.15 | 0.1709 |   |
| 1.4 | 0.6618 | 0.0002 | 0.0219 | 0.7117 | 0.0027 | 0 |   |   | 0.096 | 0.15 | 0.196 |   |
| 1.45 | 0.6521 | 0.0002 | 0.0191 | 0.7032 | 0.0022 | 0 |   |   | 0.1 | 0.15 | 0.2249 |   |
| 1.5 | 0.6426 | 0.0001 | 0.0166 | 0.6947 | 0.0018 | 0 |   |   | 0.1034 | 0.15 | 0.2581 |   |
| 1.55 | 0.6332 | 0.0001 | 0.0145 | 0.6863 | 0.0014 | 0 |   |   | 0.1063 | 0.15 | 0.2963 |   |
| 1.6 | 0.6239 | 0.0001 | 0.0127 | 0.678 | 0.0012 | 0 |   |   | 0.1088 | 0.15 | 0.34 |   |
| 1.65 | 0.6148 | 0 | 0.011 | 0.6698 | 0.0009 | 0 |   |   | 0.111 | 0.15 | 0.3903 |   |
| 1.7 | 0.6058 | 0 | 0.0096 | 0.6617 | 0.0008 | 0 |   |   | 0.1128 | 0.15 | 0.448 |   |
| 1.75 | 0.5969 | 0 | 0.0084 | 0.6537 | 0.0006 | 0 |   |   | 0.1143 | 0.15 | 0.5142 |   |
| 1.8 | 0.5882 | 0 | 0.0073 | 0.6459 | 0.0005 | 0 |   |   | 0.1156 | 0.15 | 0.5903 |   |
| 1.85 | 0.5796 | 0 | 0.0064 | 0.6381 | 0.0004 | 0 |   |   | 0.1168 | 0.15 | 0.6776 |   |
| 1.9 | 0.5711 | 0 | 0.0056 | 0.6304 | 0.0003 | 0 |   |   | 0.1178 | 0.15 | 0.7778 |   |
| 1.95 | 0.5627 | 0 | 0.0049 | 0.6227 | 0.0003 | 0 |   |   | 0.1188 | 0.15 | 0.8929 |   |
| 2 | 0.5545 | 0 | 0.0042 | 0.6152 | 0.0002 | 0 |   |   | 0.1196 | 0.15 | 1.025 |   |
| 2.05 | 0.5464 | 0 | 0.0037 | 0.6078 | 0.0002 | 0 |   |   | 0.1204 | 0.15 | 1.1766 |   |

… (19 more rows in the original file)

(2 charts on this sheet)

**Sheet: F1-F2 checks**

| F1 and F2: snow, laser tolerance and pavement correction |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Uses the four lines set on the F1-F2 chosen sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Snow, dry road and lane paint |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ratio to the reference line, from measured dry reflectance (Surfaces sheet). Spread is before the stored pavement correction. TN-014 uses 3 % after correction. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line / reference | New asphalt | Aged asphalt | Chip seal | Concrete | White paint | Fresh snow | Packed snow | Dirty snow | Spread, 5 surfaces |   |   |   |   |   |   |
| 1310 / 1064 | 1.1145 | 1.0827 | 1.0892 | 1.0167 | 0.9617 | 0.6052 | 0.4806 | 0.5372 | 0.0593 |   |   |   |   |   |   |
| 1450 / 1064 | 1.1538 | 1.1208 | 1.1156 | 0.962 | 0.9131 | 0.086 | 0.0587 | 0.0997 | 0.1024 |   |   |   |   |   |   |
| 1550 / 1064 | 1.1843 | 1.1567 | 1.1382 | 1.0028 | 0.9124 | 0.0537 | 0.0408 | 0.0736 | 0.1079 |   |   |   |   |   |   |
| Distance from snow to the closest clear film, dry road included, σ |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Smallest of all |   | 6.9725 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Snow | Surface under film | Smallest | Water film | Ice film | Dry surface |   |   |   |   |   |   |   |   |   |   |
| Fresh snow | New asphalt | 9.6339 | 9.6339 | 9.8708 | 154.121 |   |   |   |   |   |   |   |   |   |   |
| Fresh snow | Aged asphalt | 9.5602 | 9.5602 | 9.8694 | 149.762 |   |   |   |   |   |   |   |   |   |   |
| Fresh snow | Chip seal | 9.584 | 9.584 | 9.8698 | 148.149 |   |   |   |   |   |   |   |   |   |   |
| Fresh snow | Concrete | 9.3598 | 9.3598 | 9.8635 | 127.942 |   |   |   |   |   |   |   |   |   |   |
| Fresh snow | White paint | 9.0577 | 9.0577 | 9.8486 | 117.885 |   |   |   |   |   |   |   |   |   |   |
| Packed snow | New asphalt | 7.0305 | 7.0305 | 7.0585 | 160.688 |   |   |   |   |   |   |   |   |   |   |
| Packed snow | Aged asphalt | 7.0226 | 7.0226 | 7.0585 | 156.166 |   |   |   |   |   |   |   |   |   |   |
| Packed snow | Chip seal | 7.0252 | 7.0252 | 7.0584 | 154.606 |   |   |   |   |   |   |   |   |   |   |
| Packed snow | Concrete | 7.0025 | 7.0025 | 7.0584 | 134.038 |   |   |   |   |   |   |   |   |   |   |
| Packed snow | White paint | 6.9725 | 6.9725 | 7.0581 | 123.764 |   |   |   |   |   |   |   |   |   |   |
| Dirty snow | New asphalt | 11.8727 | 11.8727 | 11.9571 | 151.283 |   |   |   |   |   |   |   |   |   |   |
| Dirty snow | Aged asphalt | 11.8477 | 11.8477 | 11.9569 | 146.906 |   |   |   |   |   |   |   |   |   |   |
| Dirty snow | Chip seal | 11.8557 | 11.8557 | 11.9569 | 145.345 |   |   |   |   |   |   |   |   |   |   |
| Dirty snow | Concrete | 11.7804 | 11.7804 | 11.9563 | 125.283 |   |   |   |   |   |   |   |   |   |   |
| Dirty snow | White paint | 11.6702 | 11.6702 | 11.9546 | 115.245 |   |   |   |   |   |   |   |   |   |   |
| What laser wavelength tolerance does |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Data sheet limits: 1064 ±4, 1310 ±5, 1450 ±3, 1550 ±5 nm. Film curves taken at the shifted wavelengths. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Reference, nm | Line 2, nm | Line 3, nm | Line 4, nm | Reading shift at 3.0 mm if firmware assumes nominal, mm | Water, closest ice, σ | Ice, closest water, σ |   |   | α ref water | α ref ice | k2 water | k3 water | k4 water | k2 ice |
| Nominal | 1064 | 1310 | 1450 | 1550 | 0 | 6.2189 | 4.924 |   |   | 0.0128 | 0.0214 | 0.2949 | 6.0426 | 2.7306 | 0.2429 |
| 1310 low | 1064 | 1305 | 1450 | 1550 | -0.1872 | 6.2284 | 4.4398 |   |   | 0.0128 | 0.0214 | 0.2765 | 6.0426 | 2.7306 | 0.2452 |
| 1310 high | 1064 | 1315 | 1450 | 1550 | 0.2106 | 6.216 | 5.4331 |   |   | 0.0128 | 0.0214 | 0.3156 | 6.0426 | 2.7306 | 0.2417 |
| Worst for F1 | 1068 | 1305 | 1453 | 1545 | -0.1895 | 5.3747 | 3.936 |   |   | 0.0129 | 0.021 | 0.2762 | 6.0883 | 2.8798 | 0.2461 |
| Opposite corner | 1060 | 1315 | 1447 | 1555 | 0.2036 | 7.1041 | 6.0451 |   |   | 0.0131 | 0.0222 | 0.3149 | 5.9384 | 2.5919 | 0.2399 |
| Block 2 °C colder | 1063 | 1309 | 1449 | 1549 | -0.048 | 6.0909 | 4.8279 |   |   | 0.0129 | 0.0217 | 0.2901 | 6.0079 | 2.7534 | 0.2422 |
| Block 2 °C hotter | 1065 | 1311 | 1451 | 1551 | 0.048 | 6.353 | 5.0657 |   |   | 0.0127 | 0.0213 | 0.2996 | 6.0657 | 2.7077 | 0.242 |
| σ columns check films of 0.1, 0.3, 0.6, 0.8 and 1.0 mm. Block rows assume 0.5 nm/°C drift, typical of FP lasers. The quotes do not give a drift figure. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F1 holds at every corner. F2 does not: the real wavelength of each 1310 nm laser (or a water-cell gain) has to be stored per head. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If the pavement correction did nothing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Raw spread from J7:J9 used in place of the 3 %. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Smallest water/ice separation, σ | 3.5462 | F1 still passes |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Water error at 3.0 mm, mm | 0.2203 | F2 would miss 0.15 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Film, mm | Water, closest ice | Ice, closest water |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.1 | 3.9557 | 5.4188 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.15 | 5.6649 | 7.5803 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.2 | 6.9161 | 8.7049 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.25 | 7.7143 | 9.1729 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.3 | 8.1845 | 9.328 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.35 | 8.4435 | 9.2994 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.4 | 8.5659 | 9.126 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.45 | 8.5936 | 8.8142 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.5 | 8.5491 | 8.37 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.55 | 8.4431 | 7.8133 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.6 | 8.2805 | 7.1832 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.65 | 8.0624 | 6.5309 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.7 | 7.7892 | 5.9042 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.75 | 7.4618 | 5.3368 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.8 | 7.0836 | 4.8451 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.85 | 6.6608 | 4.43 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.9 | 6.2028 | 4.0834 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (2 more rows and more columns in the original file)

**Sheet: F1-F2 all sets**

| F1 and F2: every set of two, three or four lines from the quoted lasers |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 91 sets from the seven lasers inside 16 weeks (1650 nm is 18 weeks). Sorted by cost. Reference is the line water absorbs least, as TN-014 asks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cheapest set that meets everything: |   |   |   |   |   | 1064 / 1310 / 1450 / 1550 |   |   |   |   |   |   |   |   |   |
| Sets that meet everything: |   |   |   |   |   | 2 |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   | Working columns |   |   |
| Set | Ref, nm | Line 2 | Line 3 | Line 4 | Lasers + collimators, \$ | Class 1 sum, retina | Water, closest ice, σ | Ice, closest water, σ | F2 error to 0.5 mm | F2 error 0.5 to 3.0 mm | What fails | Meets all? | α ref water | α ref ice | k2 water |
| 980 / 1310 | 980 | 1310 |   |   | 31 | 0.9604 | 0.0005 | 0.0002 | 0.1458 | 0.181 | F1 F2 | no | 0.0449 | 0.0165 | 0.221 |
| 1310 / 1550 | 1310 | 1550 |   |   | 33.8 | 0.0801 | 0.0064 | 0.0001 | 0.0204 | 16.1933 | F1 F2 | no | 0.141 | 0.127 | 2.4357 |
| 980 / 1550 | 980 | 1550 |   |   | 35.2 | 0.8803 | 0.0001 | 0.0003 | 0.0187 | 14.8461 | F1 F2 | no | 0.0449 | 0.0165 | 2.6567 |
| 1310 / 1490 | 1310 | 1490 |   |   | 38.4 | 0.0801 | 0.001 | 0 | 0.0288 | 14734.1 | F1 F2 | no | 0.141 | 0.127 | 4.9427 |
| 980 / 1490 | 980 | 1490 |   |   | 39.8 | 0.8803 | 0.0002 | 0 | 0.0276 | 14103.4 | F1 F2 | no | 0.0449 | 0.0165 | 5.1637 |
| 1550 / 1490 | 1550 | 1490 |   |   | 42.6 | 0 | 0.0004 | 0 | 0.0568 | 29049.1 | F1 F2 | no | 1.2 | 3.37 | 2.507 |
| 980 / 1310 / 1550 | 980 | 1310 | 1550 |   | 50 | 0.9604 | 0.4398 | 1.1947 | 0.0186 | 0.181 | F1 F2 | no | 0.0449 | 0.0165 | 0.221 |
| 980 / 1310 / 1490 | 980 | 1310 | 1490 |   | 54.6 | 0.9604 | 0.3846 | 0.248 | 0.0271 | 0.181 | F1 F2 | no | 0.0449 | 0.0165 | 0.221 |
| 1310 / 1490 / 1550 | 1310 | 1490 | 1550 |   | 57.4 | 0.0801 | 1.7839 | 0.0027 | 0.0167 | 16.1933 | F1 F2 | no | 0.141 | 0.127 | 4.9427 |
| 980 / 1490 / 1550 | 980 | 1490 | 1550 |   | 58.8 | 0.8803 | 1.6962 | 0.0027 | 0.0155 | 14.846 | F1 F2 | no | 0.0449 | 0.0165 | 5.1637 |
| 1064 / 1310 | 1064 | 1310 |   |   | 59.7 | 0.7212 | 0.0008 | 0.0007 | 0.1093 | 0.1357 | F1 F2 | no | 0.0128 | 0.0214 | 0.2949 |
| 1064 / 980 | 1064 | 980 |   |   | 61.1 | 1.5213 | 0.2341 | 0.0356 | 0.4306 | 0.4463 | F1 F2 Class 1 | no | 0.0128 | 0.0214 | 0.0738 |
| 1064 / 1550 | 1064 | 1550 |   |   | 63.9 | 0.641 | 0.0089 | 0.0001 | 0.0182 | 14.4446 | F1 F2 | no | 0.0128 | 0.0214 | 2.7306 |
| 1310 / 1450 | 1310 | 1450 |   |   | 67.2 | 0.0801 | 0.0001 | 0.0016 | 0.0366 | 141780 | F1 F2 | no | 0.141 | 0.127 | 5.7477 |
| 1064 / 1490 | 1064 | 1490 |   |   | 68.5 | 0.641 | 0.0025 | 0 | 0.0272 | 13904.6 | F1 F2 | no | 0.0128 | 0.0214 | 5.2376 |
| 980 / 1450 | 980 | 1450 |   |   | 68.6 | 0.8803 | 0.0022 | 0.0028 | 0.0352 | 136529 | F1 F2 | no | 0.0449 | 0.0165 | 5.9687 |
| 1550 / 1450 | 1550 | 1450 |   |   | 71.4 | 0 | 6.0984 | 1.3428 | 0.0635 | 246047 | F1 F2 | no | 1.2 | 3.37 | 3.312 |
| 980 / 1310 / 1490 / 1550 | 980 | 1310 | 1490 | 1550 | 73.6 | 0.9604 | 2.7331 | 2.7939 | 0.0154 | 0.181 | F1 F2 | no | 0.0449 | 0.0165 | 0.221 |
| 1310 / 1625 | 1310 | 1625 |   |   | 75.2 | 0.0801 | 0.0035 | 0.0014 | 0.0309 | 0.7944 | F1 F2 | no | 0.141 | 0.127 | 1.1925 |
| 1064 / 980 / 1310 | 1064 | 980 | 1310 |   | 75.9 | 1.6014 | 0.2774 | 0.2204 | 0.1059 | 0.1298 | F1 F2 Class 1 | no | 0.0128 | 0.0214 | 0.0738 |
| 1490 / 1450 | 1490 | 1450 |   |   | 76 | 0 | 0.2852 | 1.3832 | 0.2613 | 1,012,307.38 | F1 F2 | no | 2.29 | 4.58 | 0.805 |
| 980 / 1625 | 980 | 1625 |   |   | 76.6 | 0.8803 | 0.0032 | 0.0006 | 0.026 | 0.6702 | F1 F2 | no | 0.0449 | 0.0165 | 1.4136 |
| 1064 / 1310 / 1550 | 1064 | 1310 | 1550 |   | 78.7 | 0.7212 | 0.6729 | 1.7912 | 0.018 | 0.1356 | F1 | no | 0.0128 | 0.0214 | 0.2949 |
| 1625 / 1550 | 1625 | 1550 |   |   | 79.4 | 0 | 0.0019 | 0 | 0.0401 | 31.7274 | F1 F2 | no | 0.6595 | 2.055 | 1.2431 |
| 1064 / 980 / 1550 | 1064 | 980 | 1550 |   | 80.1 | 1.5213 | 0.2783 | 0.6862 | 0.0182 | 0.4461 | F1 F2 Class 1 | no | 0.0128 | 0.0214 | 0.0738 |
| 1064 / 1310 / 1490 | 1064 | 1310 | 1490 |   | 83.3 | 0.7212 | 0.5164 | 1.0699 | 0.0264 | 0.1357 | F1 | no | 0.0128 | 0.0214 | 0.2949 |
| 980 / 1310 / 1450 | 980 | 1310 | 1450 |   | 83.4 | 0.9604 | 0.4321 | 0.3457 | 0.0343 | 0.181 | F1 F2 | no | 0.0449 | 0.0165 | 0.221 |
| 1625 / 1490 | 1625 | 1490 |   |   | 84 | 0 | 0.0003 | 0 | 0.038 | 19419.5 | F1 F2 | no | 0.6595 | 2.055 | 3.7502 |
| 1064 / 980 / 1490 | 1064 | 980 | 1490 |   | 84.7 | 1.5213 | 0.2524 | 0.499 | 0.0271 | 0.4463 | F1 F2 Class 1 | no | 0.0128 | 0.0214 | 0.0738 |
| 1310 / 1450 / 1550 | 1310 | 1450 | 1550 |   | 86.2 | 0.0801 | 6.2159 | 1.3858 | 0.0178 | 16.1933 | F1 F2 | no | 0.141 | 0.127 | 5.7477 |
| 1064 / 1490 / 1550 | 1064 | 1490 | 1550 |   | 87.5 | 0.641 | 1.6458 | 0.0026 | 0.0151 | 14.4446 | F1 F2 | no | 0.0128 | 0.0214 | 5.2376 |
| 980 / 1450 / 1550 | 980 | 1450 | 1550 |   | 87.6 | 0.8803 | 6.2156 | 1.3858 | 0.0165 | 14.8461 | F1 F2 | no | 0.0449 | 0.0165 | 5.9687 |
| 1310 / 1450 / 1490 | 1310 | 1450 | 1490 |   | 90.8 | 0.0801 | 0.5158 | 1.2628 | 0.0226 | 14655.2 | F1 F2 | no | 0.141 | 0.127 | 5.7477 |
| 980 / 1310 / 1625 | 980 | 1310 | 1625 |   | 91.4 | 0.9604 | 0.4602 | 1.4561 | 0.0256 | 0.1747 | F1 F2 | no | 0.0449 | 0.0165 | 0.221 |
| 980 / 1450 / 1490 | 980 | 1450 | 1490 |   | 92.2 | 0.8803 | 0.5158 | 1.2642 | 0.0217 | 14028.7 | F1 F2 | no | 0.0449 | 0.0165 | 5.9687 |
| 1310 / 1550 / 1625 | 1310 | 1550 | 1625 |   | 94.2 | 0.0801 | 0.7117 | 0.0344 | 0.017 | 0.7934 | F1 F2 | no | 0.141 | 0.127 | 2.4357 |
| 1064 / 980 / 1310 / 1550 | 1064 | 980 | 1310 | 1550 | 94.9 | 1.6014 | 0.7168 | 1.9162 | 0.018 | 0.1298 | F1 Class 1 | no | 0.0128 | 0.0214 | 0.0738 |
| 1550 / 1450 / 1490 | 1550 | 1450 | 1490 |   | 95 | 0 | 8.4247 | 1.3435 | 0.0423 | 28848.7 | F1 F2 | no | 1.2 | 3.37 | 3.312 |
| 980 / 1550 / 1625 | 980 | 1550 | 1625 |   | 95.6 | 0.8803 | 0.5658 | 0.0291 | 0.0152 | 0.6695 | F1 F2 | no | 0.0449 | 0.0165 | 2.6567 |
| 1064 / 1450 | 1064 | 1450 |   |   | 97.3 | 0.641 | 0.0011 | 0.0014 | 0.0348 | 134861 | F1 F2 | no | 0.0128 | 0.0214 | 6.0426 |
| 1310 / 1490 / 1625 | 1310 | 1490 | 1625 |   | 98.8 | 0.0801 | 2.6133 | 0.0031 | 0.0211 | 0.7944 | F1 F2 | no | 0.141 | 0.127 | 4.9427 |
| 1064 / 980 / 1310 / 1490 | 1064 | 980 | 1310 | 1490 | 99.5 | 1.6014 | 0.6064 | 1.1849 | 0.0263 | 0.1298 | F1 Class 1 | no | 0.0128 | 0.0214 | 0.0738 |
| 980 / 1490 / 1625 | 980 | 1490 | 1625 |   | 100.2 | 0.8803 | 2.4362 | 0.0047 | 0.0189 | 0.6702 | F1 F2 | no | 0.0449 | 0.0165 | 5.1637 |
| 1064 / 1310 / 1490 / 1550 | 1064 | 1310 | 1490 | 1550 | 102.3 | 0.7212 | 2.7418 | 4.7422 | 0.015 | 0.1356 | F1 | no | 0.0128 | 0.0214 | 0.2949 |
| 980 / 1310 / 1450 / 1550 | 980 | 1310 | 1450 | 1550 | 102.4 | 0.9604 | 6.3385 | 3.11 | 0.0164 | 0.181 | F2 | no | 0.0449 | 0.0165 | 0.221 |
| 1625 / 1490 / 1550 | 1625 | 1490 | 1550 |   | 103 | 0 | 1.2906 | 0.0026 | 0.0276 | 31.7274 | F1 F2 | no | 0.6595 | 2.055 | 3.7502 |
| 1064 / 980 / 1490 / 1550 | 1064 | 980 | 1490 | 1550 | 103.7 | 1.5213 | 2.6909 | 2.8614 | 0.0151 | 0.4461 | F1 F2 Class 1 | no | 0.0128 | 0.0214 | 0.0738 |
| 1064 / 1625 | 1064 | 1625 |   |   | 105.3 | 0.641 | 0.0006 | 0.0003 | 0.0248 | 0.6369 | F1 F2 | no | 0.0128 | 0.0214 | 1.4874 |
| 980 / 1310 / 1450 / 1490 | 980 | 1310 | 1450 | 1490 | 107 | 0.9604 | 1.5358 | 1.3079 | 0.0215 | 0.181 | F1 F2 | no | 0.0449 | 0.0165 | 0.221 |
| 1310 / 1450 / 1490 / 1550 | 1310 | 1450 | 1490 | 1550 | 109.8 | 0.0801 | 6.2373 | 1.3858 | 0.0152 | 16.1933 | F1 F2 | no | 0.141 | 0.127 | 5.7477 |
| 980 / 1310 / 1550 / 1625 | 980 | 1310 | 1550 | 1625 | 110.4 | 0.9604 | 0.7089 | 1.9693 | 0.0151 | 0.1747 | F1 F2 | no | 0.0449 | 0.0165 | 0.221 |
| 980 / 1450 / 1490 / 1550 | 980 | 1450 | 1490 | 1550 | 111.2 | 0.8803 | 6.2369 | 1.3858 | 0.0142 | 14.846 | F1 F2 | no | 0.0449 | 0.0165 | 5.9687 |
| 1064 / 1310 / 1450 | 1064 | 1310 | 1450 |   | 112.1 | 0.7212 | 0.1904 | 0.1153 | 0.0332 | 0.1357 | F1 | no | 0.0128 | 0.0214 | 0.2949 |
| 1625 / 1450 | 1625 | 1450 |   |   | 112.8 | 0 | 16.4063 | 0.5009 | 0.0462 | 178898 | F1 F2 | no | 0.6595 | 2.055 | 4.5552 |

… (47 more rows and more columns in the original file)

**Sheet: F3 temperature**

| F3: road temperature, 8 to 14 µm thermopile through a germanium window |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spot size (full field of view, slant path at 30°) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part | Full field, ° | Mount height, mm | Spot across, mm | Spot along road, mm | Longest, mm | Limit, mm | Met? |   | Tilt, ° | 30 |   |   |   |   |   |
| T-02, 5° | 5 | 1800 | 181.495 | 209.706 | 209.706 | 250 | Yes |   |   |   |   |   |   |   |   |
| T-02, 5° | 5 | 1000 | 100.831 | 116.503 | 116.503 | 250 | Yes |   |   |   |   |   |   |   |   |
| T-01, 10° (TR-2) | 10 | 1800 | 363.683 | 421.02 | 421.02 | 250 | NO |   |   |   |   |   |   |   |   |
| T-01 at Harrow Park mount | 10 | 1750 | 353.581 | 409.325 | 409.325 | 250 | NO |   |   |   |   |   |   |   |   |
| T-01 at Tolland mount | 10 | 1050 | 212.149 | 245.595 | 245.595 | 250 | Yes |   |   |   |   |   |   |   |   |
| T-03, 15:1 |   | 1800 | 138.564 | 160 | 160 | 250 | spot yes, ±1.0 °C no |   |   |   |   |   |   |   |   |
| The field log fits: the 10° part read 1.9 °C warm at the 1.75 m mount and was good at 1.05 m. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Temperature error, sky as in TN-014 section 6 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fixed emissivity setting | 0.965 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Emissivity allowance, ± | 0.02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clear night sky, °C | -35 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sensor accuracy T-02, ± °C | 0.3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Half step for the slope, °C | 0.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Road temperature, °C | Radiance road | Radiance sky | Slope per °C | Road minus sky, in °C | Emissivity error, ± °C | Both combined (RSS), °C | Both at worst (added), °C | Limit, °C | Met? |   |   |   |   |   |   |
| -10 | 0.2446 | 0.1436 | 0.0048 | 21.2515 | 0.4404 | 0.5329 | 0.7404 | 1 | Yes |   |   |   |   |   |   |
| -5 | 0.2691 | 0.1436 | 0.005 | 24.8518 | 0.5151 | 0.5961 | 0.8151 | 1 | Yes |   |   |   |   |   |   |
| 0 | 0.2951 | 0.1436 | 0.0054 | 28.3068 | 0.5867 | 0.6589 | 0.8867 | 1 | Yes |   |   |   |   |   |   |
| 5 | 0.3226 | 0.1436 | 0.0057 | 31.6377 | 0.6557 | 0.7211 | 0.9557 | 1 | Yes |   |   |   |   |   |   |
| Largest |   |   |   |   |   | 0.7211 | 0.9557 |   |   |   |   |   |   |   |   |
| The sky is not always clear: what the fixed sky setting does |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dry asphalt or concrete (0.95). Firmware takes out the sky it assumes. Clear = -35 °C sky. Cloudy = sky as warm as the road. Sensor error not included. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sky setting tried here, °C | -35 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Recommended fixed sky setting, °C | -21 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| True emissivity | 0.95 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Road temperature, °C | Set to -35: clear | Set to -35: cloudy | Set to B30: clear | Set to B30: cloudy | B30, worst with sensor (RSS) |   |   |   |   |   |   |   |   |   |   |
| -10 | -0.3303 | 0.7708 | -0.729 | 0.3721 | 0.7883 |   |   |   |   |   |   |   |   |   |   |
| -5 | -0.3863 | 0.9014 | -0.7615 | 0.5262 | 0.8185 |   |   |   |   |   |   |   |   |   |   |
| 0 | -0.44 | 1.0267 | -0.794 | 0.6727 | 0.8488 |   |   |   |   |   |   |   |   |   |   |
| 5 | -0.4918 | 1.1475 | -0.8266 | 0.8127 | 0.8794 |   |   |   |   |   |   |   |   |   |   |
| Check: 2 Apr log entry, road °C | -3.6 | -1.3385 | no sky correction; log shows -0.8 |   |   |   |   |   |   |   |   |   |   |   |   |
| Planck radiance 8 to 14 µm, relative units (trapezoid rule) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Temperature, °C | -35 | -10.5 | -10 | -9.5 | -5.5 | -5 | -4.5 | -0.5 | 0 | 0.5 | 4.5 | 5 | 5.5 | -21 | -4.1 |
| Band sum | 0.1436 | 0.2422 | 0.2446 | 0.247 | 0.2666 | 0.2691 | 0.2716 | 0.2924 | 0.2951 | 0.2978 | 0.3198 | 0.3226 | 0.3254 | 0.1958 | 0.2736 |
| Wavelength, µm |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 | 0.016 | 0.0324 | 0.0329 | 0.0333 | 0.0369 | 0.0373 | 0.0378 | 0.0417 | 0.0422 | 0.0427 | 0.047 | 0.0475 | 0.0481 | 0.0244 | 0.0382 |
| 8.25 | 0.0173 | 0.0342 | 0.0347 | 0.0351 | 0.0388 | 0.0393 | 0.0397 | 0.0437 | 0.0442 | 0.0447 | 0.0491 | 0.0496 | 0.0502 | 0.026 | 0.0401 |
| 8.5 | 0.0185 | 0.0359 | 0.0363 | 0.0368 | 0.0405 | 0.0409 | 0.0414 | 0.0455 | 0.046 | 0.0465 | 0.0508 | 0.0514 | 0.052 | 0.0274 | 0.0418 |
| 8.75 | 0.0196 | 0.0373 | 0.0378 | 0.0382 | 0.042 | 0.0424 | 0.0429 | 0.047 | 0.0475 | 0.048 | 0.0524 | 0.0529 | 0.0535 | 0.0287 | 0.0433 |
| 9 | 0.0206 | 0.0386 | 0.039 | 0.0395 | 0.0432 | 0.0437 | 0.0442 | 0.0483 | 0.0488 | 0.0493 | 0.0537 | 0.0542 | 0.0548 | 0.0299 | 0.0446 |
| 9.25 | 0.0215 | 0.0397 | 0.0401 | 0.0406 | 0.0443 | 0.0448 | 0.0453 | 0.0493 | 0.0499 | 0.0504 | 0.0547 | 0.0552 | 0.0558 | 0.031 | 0.0457 |
| 9.5 | 0.0224 | 0.0406 | 0.041 | 0.0415 | 0.0452 | 0.0457 | 0.0462 | 0.0502 | 0.0507 | 0.0512 | 0.0555 | 0.056 | 0.0566 | 0.0319 | 0.0466 |
| 9.75 | 0.0232 | 0.0414 | 0.0418 | 0.0422 | 0.0459 | 0.0464 | 0.0469 | 0.0509 | 0.0514 | 0.0519 | 0.0561 | 0.0566 | 0.0572 | 0.0327 | 0.0473 |
| 10 | 0.0238 | 0.042 | 0.0424 | 0.0428 | 0.0465 | 0.047 | 0.0474 | 0.0513 | 0.0518 | 0.0523 | 0.0565 | 0.057 | 0.0576 | 0.0334 | 0.0478 |
| 10.25 | 0.0244 | 0.0424 | 0.0428 | 0.0433 | 0.0469 | 0.0473 | 0.0478 | 0.0516 | 0.0521 | 0.0526 | 0.0567 | 0.0572 | 0.0577 | 0.0339 | 0.0482 |
| 10.5 | 0.0249 | 0.0427 | 0.0432 | 0.0436 | 0.0471 | 0.0476 | 0.048 | 0.0518 | 0.0523 | 0.0528 | 0.0567 | 0.0572 | 0.0578 | 0.0343 | 0.0484 |
| 10.75 | 0.0253 | 0.0429 | 0.0433 | 0.0438 | 0.0472 | 0.0477 | 0.0481 | 0.0518 | 0.0523 | 0.0527 | 0.0566 | 0.0571 | 0.0576 | 0.0347 | 0.0485 |
| 11 | 0.0257 | 0.043 | 0.0434 | 0.0438 | 0.0472 | 0.0476 | 0.0481 | 0.0517 | 0.0521 | 0.0526 | 0.0564 | 0.0569 | 0.0573 | 0.0349 | 0.0484 |
| 11.25 | 0.0259 | 0.0429 | 0.0433 | 0.0437 | 0.0471 | 0.0475 | 0.0479 | 0.0514 | 0.0519 | 0.0523 | 0.056 | 0.0565 | 0.0569 | 0.035 | 0.0483 |
| 11.5 | 0.0261 | 0.0428 | 0.0432 | 0.0436 | 0.0468 | 0.0472 | 0.0477 | 0.0511 | 0.0515 | 0.0519 | 0.0555 | 0.056 | 0.0564 | 0.035 | 0.048 |
| 11.75 | 0.0263 | 0.0426 | 0.043 | 0.0433 | 0.0465 | 0.0469 | 0.0473 | 0.0506 | 0.051 | 0.0515 | 0.0549 | 0.0554 | 0.0558 | 0.035 | 0.0476 |
| 12 | 0.0263 | 0.0423 | 0.0426 | 0.043 | 0.0461 | 0.0465 | 0.0469 | 0.0501 | 0.0505 | 0.0509 | 0.0543 | 0.0547 | 0.0551 | 0.0349 | 0.0472 |
| 12.25 | 0.0263 | 0.0419 | 0.0423 | 0.0426 | 0.0456 | 0.046 | 0.0464 | 0.0495 | 0.0499 | 0.0503 | 0.0535 | 0.0539 | 0.0544 | 0.0347 | 0.0467 |
| 12.5 | 0.0263 | 0.0415 | 0.0418 | 0.0422 | 0.0451 | 0.0454 | 0.0458 | 0.0488 | 0.0492 | 0.0496 | 0.0527 | 0.0531 | 0.0535 | 0.0345 | 0.0461 |
| 12.75 | 0.0262 | 0.041 | 0.0413 | 0.0417 | 0.0444 | 0.0448 | 0.0452 | 0.0481 | 0.0485 | 0.0488 | 0.0519 | 0.0523 | 0.0526 | 0.0342 | 0.0454 |
| 13 | 0.0261 | 0.0404 | 0.0408 | 0.0411 | 0.0438 | 0.0441 | 0.0445 | 0.0473 | 0.0477 | 0.048 | 0.051 | 0.0513 | 0.0517 | 0.0338 | 0.0448 |
| 13.25 | 0.0259 | 0.0399 | 0.0402 | 0.0405 | 0.0431 | 0.0434 | 0.0438 | 0.0465 | 0.0468 | 0.0472 | 0.05 | 0.0504 | 0.0507 | 0.0335 | 0.044 |
| 13.5 | 0.0257 | 0.0392 | 0.0395 | 0.0399 | 0.0424 | 0.0427 | 0.043 | 0.0457 | 0.046 | 0.0463 | 0.0491 | 0.0494 | 0.0498 | 0.033 | 0.0433 |

… (2 more rows and more columns in the original file)

**Sheet: F4 height**

| F4: head height, 905 nm pulsed ranging module H-02 through the borosilicate window |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Highest mount, mm | 1800 |   |   |   |   |   |
| Lowest mount, mm (squat already included) | 1000 |   |   |   |   |   |
| Tilt, ° | 30 |   |   |   |   |   |
| Longest line of sight, mm | 2078.46 |   |   |   |   |   |
| Shortest line of sight, mm | 1154.7 |   |   |   |   |   |
| Part | Range in full sun, mm | At target reflectance | Accuracy at longest path, mm | Limit, mm | Coldest rated, °C | Verdict |
| H-02, 905 nm pulsed | 3000 | 0.03 | 15 | 20 | -40 | Meets |
| H-01, 940 nm VCSEL | 800 | 0.1 | 20 | 20 | -30 | Too short in sun, too warm a rating |
| H-03, 655 nm triangulation | 40 klux max |   | 2 | 20 | -10 | No full sun, Class 2 |
| H-04, 1550 nm pulsed | n/a | 0.1 | 20 | 20 | -40 | Needs 10 % target, road is darker; \$410 |
| H-05, ultrasonic | not affected |   | 20.7846 | 20 | -30 | Over 20 mm, loses echo on loose snow |
| How dark can the road get before H-02 drops out at the highest mount, full sun |   |   |   |   |   |   |
| New asphalt, dry, 904 nm (bench) | 0.0519 |   |   |   |   |   |
| Window, one pass | 0.9 |   |   |   |   |   |
| Window wear allowed for (grit test) | 0.06 |   |   |   |   |   |
| Two passes, worn window | 0.7157 |   |   |   |   |   |
| Darkest road H-02 still sees | 0.0201 |   |   |   |   |   |
| Margin on dry new asphalt, times | 2.5796 |   |   |   |   |   |
| Assumes the needed reflectance scales with range squared. Wet asphalt was not measured on the bench. It can lose about half its dry value here and still range. |   |   |   |   |   |   |
| Asphalt at 1310 to 1550 nm is 6 to 7 % when new (Surfaces), under the 10 % H-04 asks for. Fresh snow at 1550 nm is 4 %. |   |   |   |   |   |   |
| Width across both H-02 apertures, mm | 35 | fits the 45 mm side of P3, not the 30 mm side |   |   |   |   |

**Sheet: F5 visibility**

| F5: visibility, 850 nm forward scatter head V-01 on the mast |   |   |   |   |   |
|---|---|---|---|---|---|
| Transmissometer V-02 path, m | 0.6 |   |   |   |   |
| V-02 stability, ± | 0.005 |   |   |   |   |
| Contrast constant, -ln(0.05) | 2.9957 |   |   |   |   |
| Optical range MOR, m | V-02 transmission | V-02 error in MOR | Limit | V-02 meets? |   |
| 20 | 0.914 | 0.0609 | 0.2 | Yes |   |
| 50 | 0.9647 | 0.1442 | 0.2 | Yes |   |
| 100 | 0.9822 | 0.2832 | 0.2 | NO |   |
| 200 | 0.9911 | 0.5614 | 0.2 | NO |   |
| 500 | 0.9964 | 1.3959 | 0.2 | NO |   |
| 1000 | 0.9982 | 2.7867 | 0.2 | NO |   |
| Part | Range, m | Error in fog | Error in snow | Limit | Meets? |
| V-01 forward scatter | 10 to 2,000 | ±12 % | ±12 %, snow not stated apart | ±20 % | Yes, on the data sheet |
| V-03 backscatter | 10 to 1,000 | ±15 % | ±50 % | ±20 % | No |
| V-02 transmissometer | see above |   |   | ±20 % | No, past about 70 m |
| Mast fit | V-01 | Limit, TR3-M-004 | Met? |   |   |
| Fork length, mm | 240 | 300 | Yes |   |   |
| Mass, kg | 1.1 | 1.5 | Yes |   |   |

**Sheet: F6 night picture**

| F6: night picture, 940 nm strobe bar L-02 with the chosen camera |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Picture width, m | 1.2 |   |   |   |   |   |   |
| Picture height, m | 0.9 |   |   |   |   |   |   |
| Picture area, m² | 1.08 |   |   |   |   |   |   |
| Needed on road at 850 nm, W/m² (Teresa) | 0.4 |   |   |   |   |   |   |
| Share of light landing in picture (data sheet) | 0.55 |   |   |   |   |   |   |
| Lamp | Light out, W | Camera QE, % | On the road, W/m² | Needed, QE only, W/m² | Needed, QE and photon energy, W/m² | Margin (QE only), times | Visible to driver behind? |
| L-02, 940 nm | 2.9 | 21 | 1.4769 | 0.6857 | 0.6201 | 2.1537 | No. Past the red end of vision |
| L-01, 850 nm | 3.4 | 36 | 1.7315 | 0.4 | 0.4 | 4.3287 | Yes. Dull red, reported 11 Feb |
| QE only is the stricter of the two and is used for the margin. White bar L-03 is 620 lm of visible light and is out on that alone. |   |   |   |   |   |   |   |
| Doubt: does 55 % still land in the picture from the highest mount? |   |   |   |   |   |   |   |
| The quote does not give the distance for the 55 %. A 60 x 45° beam (half-power angles, bell-shaped) spreads past a 1.2 x 0.9 m patch as the mount goes up. |   |   |   |   |   |   |   |
| Line of sight, mm | Beam half width, m | Beam half height, m | Share in picture, my estimate | One bar, W/m² | Two bars, W/m² | One bar / needed (QE only) | Two bars / needed (QE only) |
| 1154.7 | 0.6667 | 0.4783 | 0.5203 | 1.397 | 2.794 | 2.0373 | 4.0746 |
| 1500 | 0.866 | 0.6213 | 0.3548 | 0.9528 | 1.9056 | 1.3895 | 2.779 |
| 2078.46 | 1.2 | 0.8609 | 0.205 | 0.5504 | 1.1008 | 0.8027 | 1.6053 |
| One bar meets the number on the data sheet. From 1800 mm it may fall short. Measure it on a pilot head. A second L-02 on the same strobe line fixes it; see the Parts list for its cost and power. |   |   |   |   |   |   |   |

**Sheet: F7 window**

| F7 dirty window warning, and G7 window life |   |   |   |   |
|---|---|---|---|---|
| Required: flag by this loss | 0.15 |   |   |   |
| F-01 error, ± | 0.04 |   |   |   |
| Alarm setting | 0.11 |   |   |   |
| True loss when alarm comes on, earliest | 0.07 |   |   |   |
| True loss when alarm comes on, latest | 0.15 |   |   |   |
| P1 sapphire loss after grit test | 0.01 |   |   |   |
| Worn but clean window stays quiet? | Yes |   |   |   |
| Window life (TN-014 section 5), limit 8 % |   |   |   |   |
| Window | Grit loss | Fits port | Passes band of | Life met? |
| W-01 B270, TR-2 | 0.19 | P1 | Near infrared | NO |
| W-03 sapphire, bare outside | 0.01 | P1 | Near infrared. CHOSEN | Yes |
| W-02 fused silica AR | 0.11 | P1 | Near infrared | NO |
| W-05 germanium DLC | 0.02 | P2 | 8 to 14 µm. CHOSEN | Yes |
| W-06 zinc selenide | 0.24 | P2 | 8 to 14 µm | NO |
| W-07 HDPE | 0.31 | P2 | 8 to 14 µm | NO |
| W-04 sapphire 20 mm | 0.01 | P2 | None past 6 µm | Yes |
| W-08 borosilicate, hard coat | 0.06 | P3 | 905 and 940 nm. CHOSEN | Yes |
| F-01 light is 850 nm at 4 kHz. Filter O-03 blocks it (OD4 to 930 nm) and the receiver locks to 10 kHz, so it stays out of F1 and F2. |   |   |   |   |
| F-01 looks at the glass, not the road. It sees films that scatter: dirt, salt haze, pits. A clear liquid film on the glass will not trip it. |   |   |   |   |

**Sheet: F8 salt**

| F8: why not light |   |   |   |   |
|---|---|---|---|---|
| Raman probe C-01 | Value | What we have | Fits? |   |
| Working distance, mm | 7.5 | 1154.7 | NO |   |
| Unit price, \$ | 3900 | 700 | NO |   |
| Lead, weeks | 20 | 16 | NO |   |
| Average power, W | 9 | 5 | NO |   |
| Road covered in one 1 s reading at 60 km/h, m | 16.6667 |   |   |   |
| It is also Class 3B with 300 mW (G1), and chloride is a single ion with no Raman line of its own. Refractometer C-02 needs its prism wet by the liquid. |   |   |   |   |
| What SC-10 does today (field log) |   |   |   |   |
| Date | SC-10, g/m² | Wipe test, g/m² | Difference | Limit ±5 met? |
| 5 Feb 2026 | 9 | 10 | -1 | Yes |
| 4 Mar 2026 | 22 | 19 | 3 | Yes |
| Two points only, none above 22 g/m². The 4 Mar reading was taken after the puck was cleaned. |   |   |   |   |

… (5 more sheets in the original file: Laser class, Quotes, Absorption, Surfaces, Film grid)
