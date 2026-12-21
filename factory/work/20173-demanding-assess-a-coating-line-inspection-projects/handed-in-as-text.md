# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Coater\_3\_Calculations.xlsx

[Open the file](output/Coater_3_Calculations.xlsx) · Excel workbook, 586 KB

**Sheet: Results**

| Coater 3 web inspection: calculations behind the report |   |   |   |
|---|---|---|---|
| March 23, 2026. Internal: for checking by Logan and Liam. Contains other jobs and staff hours, so do not send outside. |   |   |   |
| Result | Value | Unit | What it means |
| Pick | Concept 1 |   | 4 × HX-16T, 22 µm, transmitted light, station N (120 to 130 mm past R22) |
| Line speed limit of the camera, Concept 1 | 132 | m/min | 90 needed |
| Line speed limit at the exposure set | 94.2857 | m/min | 90 needed, so 5% in hand |
| Line speed limit, Concept 3 | 65.52 | m/min | Fails R2 |
| Focus needed at station M, 90 m/min | 1.7 | ± mm | Only f/16 covers it |
| Light at station M at f/16 | 17.2812 | DN | 110 needed: M does not work |
| Focus needed 110 mm past R22, 90 m/min | 0.47 | ± mm | At 120 to 130 mm, where it would sit: ±0.51 to ±0.56 mm |
| Focus available at f/5.6 | 0.6653 | ± mm | Leaves 30% to spare at 120 mm and 20% at 130 mm |
| Light at N, f/5.6, 4-line, full drive, coated windows | 128.625 | DN | 110 needed. At 12.5 µs; dimmest part 118, so the lamp can fade 7% |
| Air to cool the light in a purged box at N | 2.0564 | m³/min | BCF's spare air is not known. N depends on this |
| Spare on the far side with the row off center for R6 | 1.792 | mm | Row 9.1 mm off center to keep a film edge in view |
| Gels 100 µm and larger caught at 18 DN | 0.8833 |   | 95 % needed |
| Gels 150 µm and larger caught at 18 DN | 1 |   | From 14 different gels |
| False flags at 18 DN | 287.5 | per roll | 10 allowed; from a very small sample |
| Liam: free hours by July 3 | 102 | h |   |
| Liam: hours needed before install, as written | 356 | h | July is out |
| Software overrun on past web jobs | 1.5 | × | Applied to Liam's hours |
| Shop acceptance, plan A | 2026-11-12 |   | With support and recipe work taken off Liam, and no new work given to him. Neither is agreed yet |
| Margin before the year-end shutdown, plan A | 26 | working days |   |
| Shop acceptance, plan B | 2026-12-16 |   | Nothing taken off Liam |
| Margin before the year-end shutdown, plan B | 2 | working days |   |
| Latest order for the remaining cameras | 2026-07-17 |   | Go / no-go review is June 18 |
| Acceptance on past form | 2027-02-05 |   | Quickest; slowest is on the next line |
|   | 2027-02-19 |   |   |
| Step one of acceptance, date to plan on | 2027-02-26 |   | If the June 18 review passes |
| Weeks left before Larkfield starts, after step one | 4.8571 | weeks | Revision B's August 28 date would have left 31 weeks to learn the system |
| Step two: latest first product at 90 | 2027-03-04 |   | To finish by April 1. Step two takes 4 weeks (my allowance) |
| Chance a true 99 % system passes the detection trial | 0.7529 |   | All four types. One type alone: see Detection |
| Where things are |   |   |   |
| Inputs |   |   | Every source figure and every assumption, with its source |
| Optics, Web height |   |   | Which concept, which station, which settings |
| Detection, Gels and returns, False flags, Position |   |   | Bench trial against R3 to R6 |
| Past jobs, Free hours, Daily, Schedule, July test |   |   | Dates |
| R1 to R12, Proof plan |   |   | Verdicts and pass marks |
| Data\_… |   |   | Source files as received |
| Please check first |   |   |   |
| Logan: depth-of-focus rule (one object pixel of blur), the light scaling, and the 12.5 µs exposure against speed in hand, all on Optics. |   |   |   |
| Logan: can the coating edge be the reference for R6? The row could then stay centered. |   |   |   |
| Logan: can you take half of Liam's recipe hours (task 80)? |   |   |   |
| Liam: the 1.5 overrun factor on your hours, and the order of tasks 80 and 90. Can you give up half your support calls to Marcus and take no new work before shop acceptance? |   |   |   |
| Dwight, Cheyenne, Tammy: the purge and trial allowances on Inputs. I set them; you have not seen them. |   |   |   |
| Dwight, Cheyenne: purge air, lamp heat and surface temperature in a closed box at N (Web height). N depends on it, and it is judged on June 18. Also the encoder on the shaft of R23. |   |   |   |
| Cheyenne: can we take the line trigger for the Coater 3 trial from BCF's drive? |   |   |   |
| Nobody yet: an edge marker and slitter reader for R6. No hours or dates are set for them. |   |   |   |

**Sheet: R1 to R12**

| Requirements one by one |   |   |   |   |
|---|---|---|---|---|
| Verdicts as in the report, with the sheet that backs each. |   |   |   |   |
| No. | Requirement | Verdict | Figures | Where |
| R1 | Full coated width with wander, no gaps | Yes | Row sees 1,412 mm; 1,390 needed. With the row off center for R6, 1.8 mm is spare on the far side | Optics |
| R2 | All speeds to 90 m/min | Yes; confirm at 90 | At the exposure set, good to 94 m/min (camera alone: 132). Concept 3 stops at 65.5. Web movement at 90 is a prediction: ±0.51 to ±0.56 mm at 120 to 130 mm past R22, against ±0.67 mm of focus | Optics, Web height |
| R3 | Voids, bubbles, gels ≥ 100 µm; scratches ≥ 50 µm | Yes, except small gels | Gels under 130 µm caught 53%; gels of 150 µm and larger 70 of 70. Smallest confirmed gel return 165 µm | Detection, Gels and returns |
| R4 | ≥ 95 % at 95 % confidence, each type | Not yet shown | Voids, bubbles, scratches: no misses, but at most 26 different defects of a type; at least 59 needed. Gels as written: 88% | Detection |
| R5 | ≤ 10 false flags per roll | Not yet shown | Bench: 5 flags at 18 DN, which is about 288 per roll. No false flag over 11 pixels | False flags |
| R6 | ±2 mm across, ±50 mm along | Yes, from a nearby mark | Across: row set 9.1 mm off center to keep a film edge in view. Along: film stretches about 2.5 m over a roll, so count from a mark within about 90 m. The marker and the slitter reader are not designed, not in the hours and have no owner | Position, Optics |
| R7 | Right type ≥ 80 % | Not yet shown | No naming data in the bench file. The naming software is written after August 26, so this is tested at shop acceptance and is open at the June review | Proof plan, Schedule |
| R8 | No new rollers, no web path change, no contact | Yes | Frame stands on the floor; light below the web, cameras above; encoder on the shaft end of R23 | Site survey |
| R9 | BCF-E-03 and area classification | Yes, with purged enclosures | Station N is 515 mm inside the Class I, Division 2 limit. Cameras and light have no hazardous-area approval, so purged boxes. Cooling the light in one is not yet shown: about 2 m³ of air a minute. Encoder on R23, outside the limit. Wiring inside it to suit the area. BCF-E-03 not yet seen | Web height, data sheets |
| R10 | Install July 6 to 10; accept by August 28 | No | Liam has 102 free hours by July 3 for 356 hours of work. Install December 21 to January 1; step one of acceptance by Feb 26, 2027 if the June review passes | July test, Schedule |
| R11 | Roll map to SQL Server | Yes | Table layout needed by the start of task 90, about Aug 26 | Schedule |
| R12 | Acceptance at 90 m/min on product | Not in 2026 | Line cannot run 90 until the new drives are in on January 1, 2027. Accept in two steps with the same pass marks (Proof plan); step two within 4 weeks of step one or of first product at 90, whichever is later | Spec, Proof plan |

**Sheet: Proof plan**

| What to prove before the rest is released |   |   |   |   |
|---|---|---|---|---|
| Pass marks. Tests 1 to 5 are for the June 18 go / no-go review. Test 6 waits for the software. |   |   |   |   |
|   | Question | How | Pass mark | When |
| 1 | Is the web still enough, and where? | 10-minute height runs at center and both edges, 110 and 130 mm past R22 and 110 and 130 mm ahead of R23, at 45, 60 and 75 m/min. 36 runs, about 6 hours: 2 hours at each speed | At 75 and by trend at 90, at the position chosen: within ±0.56 mm of mid-point. Focus reaches ±0.67, so about 0.1 mm is kept back for setting four cameras. Same mark for both spots. If ahead of R23 passes, build there: no purge needed | By Apr 17 |
| 2 | Enough light at the real setting? | Shop stand, f/5.6, 4-line, 12.5 µs, full drive, windows in place | At least 110 DN raw at the dimmest point | With 3 |
| 3 | R3 and R4 | New film from Melissa: 153 of each type, half of them close to the size limit, gels from 150 µm. Plus 30 gels of 100 to 150 µm for information. 80 µs at about 16 % drive, so the blur is at least that of 90 m/min (Optics). One run in focus, one at the edge of focus, 0.67 mm out | No more than 3 missed in 153 of each type, in each run. Each defect counted once. A true 99 % system passes one type 93% of the time and all four 75%. If one type misses by one or two, find the cause and retest on fresh film | By May 18 |
| 4 | R5 | Loan camera on a free-standing stand 120 to 130 mm ahead of R23, outside the Division 2 limit, normal production. Line trigger from the BCF drive signal, nothing bolted on. Minimum flag size set from 3. Save every flag image; BCF holds the rolls or cuts out flagged spots; Melissa and Logan judge … | About 12 rolls past one camera = 3 full rolls of area; no more than 20 false flags. A flag not tied to a real flaw in the film, of any size, counts as false. If test 1 fails ahead of R23, this can run only at N, under a BCF permit for unapproved equipment | By Jun 18 |
| 5 | R9 at N: can the light be cooled in a purged box? | Only if we build at N. Finished enclosure design with calculations: purge air, lamp heat, surface temperature, shutdown on loss of purge. Reviewed with BCF | Air needed (about 2 m³ a minute if air alone carries the heat) is within what BCF can spare, or another way of cooling is shown to work. Light and surface temperatures within their limits. BCF accepts it for the area. Equipment quoted to arrive before shop acceptance starts, Oct 26 | By Jun 18 |
| 6 | R7 | Name the defects in the saved images from test 3 that were not used to set up the software. The software is not written until after August 26 | At least 80 % right in each type | Shop acceptance, Nov 12 |
| Not provable before January: focus and light at 90 m/min on the new drives. That is the second acceptance step, within 4 weeks of step one or of BCF first running product at 90, whichever is later. |   |   |   |   |
| Not covered by any test yet: the reference marks for R6. Agree the marker, the slitter reader and the check with BCF by April 17. |   |   |   |   |
| Site acceptance: proposed pass marks, the same at both steps |   |   |   |   |
|   | Requirement | How | Pass mark | When |
|   | R3, R4 | Defect film, 153 new defects of each type | No more than 3 missed of each type. A type that misses by one or two: find the cause and retest on fresh film | Step one at the January speed; step two at 90 m/min |
|   | R5 | Normal production, full width. Flags judged with BCF as in test 4 | No more than 20 false flags over 3 full rolls | Step one at the January speed; step two at 90 m/min |
|   | R6 | Measured positions on the defect film | Within ±2 mm across. The ±50 mm along the roll is checked once the marks and the slitter reader are in place | Step one at the January speed; step two at 90 m/min |
|   | R7 | Names given to the defects on the defect film | At least 80 % right in each type | Step one at the January speed; step two at 90 m/min |
|   | R11 | Roll map written to BCF's database at the end of each roll | Every roll in the run | Step one at the January speed; step two at 90 m/min |
| To be agreed with BCF with the order. If the defect film cannot be run twice, step two needs a second set. |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Blue = figure taken from the source named. Orange fill = my assumption or allowance; please challenge these first. Everything else in the workbook is calculated from here or from the Data sheets. |   |   |   |   |
| Line and spec |   |   |   |   |
| Item | Value | Unit | Source | Note |
| Design line speed | 90 | m/min | BCF-URS-0417 rev B, R2 |   |
| Fastest today (drive limit) | 75 | m/min | BCF-URS-0417 rev B |   |
| Speed on coated product today | 60 | m/min | BCF-URS-0417 rev B |   |
| Coated width | 1380 | mm | BCF-URS-0417 rev B |   |
| Film width | 1420 | mm | BCF-URS-0417 rev B |   |
| Sideways wander, each way | 5 | mm | BCF-URS-0417 rev B |   |
| Roll length | 4500 | m | BCF-URS-0417 rev B |   |
| Film thickness | 50 | µm | BCF-URS-0417 rev B |   |
| Web tension | 180 | N | Site survey, note 2 |   |
| Smallest void, bubble, gel | 100 | µm | BCF-URS-0417 rev B, R3 |   |
| Narrowest scratch | 50 | µm | BCF-URS-0417 rev B, R3 |   |
| Shortest scratch | 5 | mm | BCF-URS-0417 rev B, R3 |   |
| Detection rate to show | 0.95 |   | BCF-URS-0417 rev B, R4 | At 95 % confidence, for each type |
| Confidence | 0.95 |   | BCF-URS-0417 rev B, R4 |   |
| False flags allowed per roll | 10 | per roll | BCF-URS-0417 rev B, R5 |   |
| Station geometry |   |   |   |   |
| Item | Value | Unit | Source | Note |
| R22 from dryer exit | 900 | mm | Site survey UFVS-C3-SK01 |   |
| Station N from dryer exit | 1010 | mm | Site survey UFVS-C3-SK01 |   |
| Station M from dryer exit | 2400 | mm | Site survey UFVS-C3-SK01 |   |
| Station R (on R23) from dryer exit | 3900 | mm | Site survey UFVS-C3-SK01 |   |
| Limit of Class I, Div 2, Group D | 1525 | mm | Site survey UFVS-C3-SK01, per BCF E-310 | Moves if the dryer exit moves |
| Clear height above web at N | 760 | mm | Site survey UFVS-C3-SK01 |   |
| Clear height below web at N and M | 210 | mm | Site survey UFVS-C3-SK01 |   |
| R22 and R23 diameter | 120 | mm | Site survey UFVS-C3-SK01 |   |
| Cameras, lenses, light |   |   |   |   |
| Item | Value | Unit | Source | Note |
| HX-16T pixels across | 16384 |   | Component data sheets |   |
| HX-16T pixel size | 5 | µm | Component data sheets |   |
| HX-16T maximum line rate | 100 | kHz | Component data sheets |   |
| HX-16T response, 1-line | 150 | DN per nJ/cm² | Component data sheets |   |
| HX-16T response, 2-line | 300 | DN per nJ/cm² | Component data sheets |   |
| HX-16T response, 4-line | 600 | DN per nJ/cm² | Component data sheets | Needs an encoder line trigger |
| HX-8S pixels across | 8192 |   | Component data sheets |   |
| HX-8S pixel size | 7 | µm | Component data sheets |   |
| HX-8S maximum line rate | 42 | kHz | Component data sheets |   |
| HX-8S response | 294 | DN per nJ/cm² | Component data sheets |   |
| Exposure must be shorter than line period by | 1.5 | µs | Component data sheets | Both cameras |
| Camera depth behind the sensor | 70 | mm | Component data sheets |   |
| LS 95 image circle | 90 | mm | Component data sheets |   |
| LS 80 image circle | 62 | mm | Component data sheets |   |
| LS 95 focal length | 95 | mm | Component data sheets |   |
| LS 80 focal length | 80 | mm | Component data sheets |   |
| Light housing width along the web | 85 | mm | Component data sheets |   |
| Light housing height | 120 | mm | Component data sheets |   |
| Light to film, least | 30 | mm | Component data sheets |   |
| Light to film, most | 90 | mm | Component data sheets |   |
| Light uniformity, each way | 0.08 |   | Component data sheets |   |
| Overlap between neighboring cameras | 10 | mm | Concept notes |   |
| Bench trial, March 3 (sets the light calibration) |   |   |   |   |
| Item | Value | Unit | Source | Note |
| Raw background | 168 | DN | Bench\_trial, Setup sheet |   |
| Exposure | 80 | µs | Bench\_trial, Setup sheet |   |
| Light drive | 0.4 |   | Bench\_trial, Setup sheet |   |
| Aperture | 4 | f/ | Bench\_trial, Setup sheet |   |
| Object pixel | 22 | µm | Bench\_trial, Setup sheet |   |

… (55 more rows in the original file)

**Sheet: Optics**

| Optics: what each concept can do |   |   |   |   |
|---|---|---|---|---|
| Light is scaled from the bench trial: same lamp, lens family and wavelength. Depth of focus = 2 × f-number × (1 + m) × allowed blur ÷ m². |   |   |   |   |
|   | Concept 1 | Concept 2 | Concept 3 | How |
| Cameras | 4 | 4 | 7 | Concept notes |
| Object pixel, µm | 22 | 44 | 26 | Concept notes |
| Pixels across one camera | 16384 | 8192 | 8192 |   |
| Sensor pixel, µm | 5 | 7 | 7 |   |
| Maximum line rate, kHz | 100 | 42 | 42 |   |
| Best response, DN per nJ/cm² | 600 | 294 | 294 | Concept 1 in 4-line mode |
| Lens focal length, mm | 95 | 80 | 80 |   |
| Lens image circle, mm | 90 | 62 | 62 |   |
| Magnification m | 0.2273 | 0.1591 | 0.2692 | Sensor pixel ÷ object pixel. LS 95 range 0.15 to 0.35, LS 80 0.10 to 0.35: all in range |
| Sensor length, mm | 81.92 | 57.344 | 57.344 |   |
| Lens covers the sensor? | Yes | Yes | Yes |   |
| R1: width |   |   |   |   |
| Width seen by one camera, mm | 360.448 | 360.448 | 212.992 |   |
| Width seen by the row, mm | 1411.79 | 1411.79 | 1430.94 | Less overlaps |
| Width needed, mm | 1390 | 1390 | 1390 | Coated width plus wander both ways |
| Spare, mm | 21.792 | 21.792 | 40.944 |   |
| R1 met? | Yes | Yes | Yes |   |
| Offset of the row that also keeps one film edge in view, mm | 9.104 | 9.104 | -0.472 | Centered, the row can lose both film edges. Offset it toward the edge the slitter measures from (R6) |
| Spare left on the far side after that offset, mm | 1.792 | 1.792 | 20.944 | Tight on Concept 1, so the mount needs sideways adjustment. If the coating edge can be the reference, the row stays centered with 11 mm spare each side |
| R2: speed |   |   |   |   |
| Line rate needed at design speed, kHz | 68.1818 | 34.0909 | 57.6923 | Square pixels |
| Camera's fastest line speed, m/min | 132 | 110.88 | 65.52 | From the line rate alone. The exposure set below brings Concept 1 down further: row 84 |
| R2 met? | Yes | Yes | No |   |
| Longest exposure at design speed, µs | 13.1667 | 27.8333 | too slow | Line period less 1.5 µs. Using all of it leaves no speed in hand |
| Travel during that exposure, µm | 19.75 | 41.75 | - | Bench trial: 80 µs at 15 m/min = 20 µm, so the blur from travel is the same |
| R3: smallest defects |   |   |   |   |
| Pixels across a 100 µm void, bubble or gel | 4.5455 | 2.2727 | 3.8462 |   |
| Pixels across a 50 µm scratch | 2.2727 | 1.1364 | 1.9231 |   |
| Share of the best pixel covered by a 50 µm scratch, worst alignment | 1 | 0.5682 | 0.9615 | Scratch straddles two pixels |
| Signal expected from a 50 µm scratch, DN | 21.82 | 12.3977 | 20.9808 | Bench mean for 50 µm scratches × share covered. Compare with the 18 DN threshold |
| Sees a 50 µm scratch? | Yes | No | Yes | Concept 3 looks just possible but was not tried |
| Fit |   |   |   |   |
| Film to lens plane, mm | 513 | 582.857 | 377.143 | Thin lens |
| Lens plane to sensor, mm | 116.591 | 92.7273 | 101.538 |   |
| Film to back of camera, mm | 699.591 | 745.584 | 548.681 | Agrees with Logan: 700, 746, 549 |
| Left under the duct at N, mm | 60.4091 | 14.4156 | 211.319 | Must hold the enclosure roof and cable bends |
| Aperture: depth of focus and light at design speed, full drive |   |   |   |   |
| Concept 3 is shown at its own top speed because it cannot reach 90 m/min. Light before enclosure windows. |   |   |   |   |
| Aperture | Concept 1 | Concept 2 | Concept 3 |   |
| Exposure used, µs | 13.1667 | 27.8333 | 22.3095 |   |
| Depth of focus at f/4, ± mm | 0.4752 | 1.2823 | 0.4903 |   |
| Depth of focus at f/5.6, ± mm | 0.6653 | 1.7952 | 0.6864 |   |
| Depth of focus at f/8, ± mm | 0.9504 | 2.5646 | 0.9806 |   |
| Depth of focus at f/11, ± mm | 1.3068 | 3.5263 | 1.3483 |   |
| Depth of focus at f/16, ± mm | 1.9008 | 5.1291 | 1.9611 |   |
| Raw background at f/4, DN | 276.5 | 321.091 | 214.638 | Must be 110 to 230. Above 230, turn the drive down |
| Raw background at f/5.6, DN | 141.071 | 163.822 | 109.509 | Must be 110 to 230. Above 230, turn the drive down |
| Raw background at f/8, DN | 69.125 | 80.2727 | 53.6595 | Must be 110 to 230. Above 230, turn the drive down |
| Raw background at f/11, DN | 36.562 | 42.4583 | 28.3819 | Must be 110 to 230. Above 230, turn the drive down |
| Raw background at f/16, DN | 17.2812 | 20.0682 | 13.4149 | Must be 110 to 230. Above 230, turn the drive down |
| Concept 1 line modes at design speed, full drive |   |   |   |   |
| Aperture | 1-line | 2-line | 4-line |   |
| f/4 | 69.125 | 138.25 | 276.5 | Enough light in 2-line mode, but ±0.47 mm depth leaves nothing over at N |
| f/5.6 | 35.2679 | 70.5357 | 141.071 | Only f/5.6 in 4-line mode gives both enough light and enough depth |
| f/8 | 17.2812 | 34.5625 | 69.125 | Too dark in every mode |
| Recommended setting: Concept 1, f/5.6, 4-line, full drive |   |   |   |   |
| Exposure, µs, locked at all speeds | 12.5 |   |   | Locked, so the light level and thresholds do not change with line speed. Set below row 28 to keep speed in hand |

… (22 more rows in the original file)

**Sheet: Web height**

| Web height against depth of focus |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Height at the web center line, mm, zero = web standing still. Trend to 90 m/min is a straight line through the 45, 60 and 75 m/min peaks. Nobody can measure 90 until the new drives are in. |   |   |   |   |   |   |   |   |
| Splice in run H03, seconds left out |   |   | 6.3 | 7 | Peak in that window is +2.38 mm, still far from the light and cameras. The slitter cuts splices out. |   |   |   |
| Run | Station | Speed, m/min | Lowest | Highest | Mid-point | ± from mid-point |   | Note |
| H01 | N | 45 | -0.23 | 0.23 | 0 | 0.23 |   |   |
| H02 | N | 60 | -0.24 | 0.38 | 0.07 | 0.31 |   |   |
| H03 | N | 75 | -0.25 | 0.53 | 0.14 | 0.39 |   | Splice left out |
| Trend | N | 90 | -0.26 | 0.68 | 0.21 | 0.47 |   | Predicted, not measured |
| H04 | M | 45 | -0.95 | 0.95 | 0 | 0.95 |   |   |
| H05 | M | 60 | -0.95 | 1.45 | 0.25 | 1.2 |   |   |
| H06 | M | 75 | -0.95 | 1.95 | 0.5 | 1.45 |   |   |
| Trend | M | 90 | -0.95 | 2.45 | 0.75 | 1.7 |   | Predicted, not measured |
| H07 | R | 45 | -0.025 | 0.025 | 0 | 0.025 |   |   |
| H08 | R | 60 | -0.025 | 0.025 | 0 | 0.025 |   |   |
| H09 | R | 75 | -0.02 | 0.04 | 0.01 | 0.03 |   |   |
| Trend | R | 90 | -0.0183 | 0.045 | 0.0133 | 0.0317 |   | Predicted, not measured |
| Does it stay in focus, and is there light? (90 m/min; Concept 3 at its top speed) |   |   |   |   |   |   |   |   |
| Concept | Station | Aperture | Depth, ± | Needed, ± | In focus? | Raw DN | Both met? |   |
| Concept 1 | N | f/4 | 0.4752 | 0.47 | Yes | 276.5 | Yes | Passes on paper with almost nothing to spare |
| Concept 1 | N | f/5.6 | 0.6653 | 0.47 | Yes | 141.071 | Yes | Recommended |
| Concept 1 | N | f/8 | 0.9504 | 0.47 | Yes | 69.125 | No |   |
| Concept 1 | N | f/11 | 1.3068 | 0.47 | Yes | 36.562 | No |   |
| Concept 1 | N | f/16 | 1.9008 | 0.47 | Yes | 17.2812 | No |   |
| Concept 1 | M | f/4 | 0.4752 | 1.7 | No | 276.5 | No |   |
| Concept 1 | M | f/5.6 | 0.6653 | 1.7 | No | 141.071 | No |   |
| Concept 1 | M | f/8 | 0.9504 | 1.7 | No | 69.125 | No |   |
| Concept 1 | M | f/11 | 1.3068 | 1.7 | No | 36.562 | No |   |
| Concept 1 | M | f/16 | 1.9008 | 1.7 | Yes | 17.2812 | No |   |
| Concept 2 | N | f/4 | 1.2823 | 0.47 | Yes | 321.091 | Yes |   |
| Concept 2 | N | f/5.6 | 1.7952 | 0.47 | Yes | 163.822 | Yes |   |
| Concept 2 | N | f/8 | 2.5646 | 0.47 | Yes | 80.2727 | No |   |
| Concept 2 | N | f/11 | 3.5263 | 0.47 | Yes | 42.4583 | No |   |
| Concept 2 | N | f/16 | 5.1291 | 0.47 | Yes | 20.0682 | No |   |
| Concept 2 | M | f/4 | 1.2823 | 1.7 | No | 321.091 | No |   |
| Concept 2 | M | f/5.6 | 1.7952 | 1.7 | Yes | 163.822 | Yes | Focus and light are fine; pixel is too coarse (Optics, R3) |
| Concept 2 | M | f/8 | 2.5646 | 1.7 | Yes | 80.2727 | No |   |
| Concept 2 | M | f/11 | 3.5263 | 1.7 | Yes | 42.4583 | No |   |
| Concept 2 | M | f/16 | 5.1291 | 1.7 | Yes | 20.0682 | No |   |
| Concept 3 | N | f/4 | 0.4903 | 0.47 | Yes | 214.638 | Yes | But the camera stops at 65 m/min |
| Concept 3 | N | f/5.6 | 0.6864 | 0.47 | Yes | 109.509 | No |   |
| Concept 3 | N | f/8 | 0.9806 | 0.47 | Yes | 53.6595 | No |   |
| Concept 3 | N | f/11 | 1.3483 | 0.47 | Yes | 28.3819 | No |   |
| Concept 3 | N | f/16 | 1.9611 | 0.47 | Yes | 13.4149 | No |   |
| Concept 3 | M | f/4 | 0.4903 | 1.7 | No | 214.638 | No |   |
| Concept 3 | M | f/5.6 | 0.6864 | 1.7 | No | 109.509 | No |   |
| Concept 3 | M | f/8 | 0.9806 | 1.7 | No | 53.6595 | No |   |
| Concept 3 | M | f/11 | 1.3483 | 1.7 | No | 28.3819 | No |   |
| Concept 3 | M | f/16 | 1.9611 | 1.7 | Yes | 13.4149 | No |   |
| Setting up at N |   |   |   |   |   |   |   |   |
| Depth available ÷ depth needed at 110 mm, where N was measured |   |   |   |   |   | 1.4155 |   |   |
| Highest the web could rise at N before it blurs, mm |   |   |   |   |   | 1.0706 | Against the predicted peak above, if focus is set at the mid-point |   |
| Bare light housing to R22 at 110 mm, mm |   |   |   |   |   | 7.5 |   |   |
| Purged light box to R22 at 110 mm, mm |   |   |   |   |   | -2.5 | Negative: the box touches the roller, so the system sits at 120 to 130 mm, not 110 |   |
| Nearest position with 5 mm clear of R22, mm past R22 |   |   |   |   |   | 117.5 |   |   |
| Farthest position that stays in focus, mm past R22 |   |   |   |   |   | 155.704 | Movement scaled in proportion to distance from R22 (cautious). Confirm by measurement |   |
| Depth available ÷ depth needed at 130 mm past R22 |   |   |   |   |   | 1.1977 | Same cautious scaling |   |
| Light to film distance that leaves 40 mm over the tray, mm |   |   |   |   |   | 50 | Must be 30 to 90. The light's fan needs air |   |
| Distance inside the Class I, Div 2 limit at N, mm |   |   |   |   |   | 515 | Camera and light data sheets show no hazardous-area approval |   |
| Same distance ahead of R23, mm from dryer exit |   |   |   |   |   | 3790 | Outside the limit, hoist beam 1,650 above, past the end of the cable tray as drawn. Not measured |   |
| Depth available ÷ depth needed at 120 mm past R22 |   |   |   |   |   | 1.2975 | Same cautious scaling. So 20 to 30 % to spare at 120 to 130 mm |   |

… (8 more rows in the original file)

**Sheet: Detection**

| Detection: bench trial against R3 and R4 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Only defects that count under R3. Lower limit = one-sided 95 % exact binomial. |   |   |   |   |   |   |   |   |   |
| Transmitted light, threshold 12 DN |   |   |   |   |   |   |   |   |   |
| Type | Caught | Looks | Rate | Lower 95 % | Lower limit ≥ 95 %, counting every look? | Different defects | Caught every time | Lower 95 %, each defect once |   |
| Void | 130 | 130 | 1 | 0.9772 | Yes | 26 | 26 | 0.8912 |   |
| Bubble | 100 | 100 | 1 | 0.9705 | Yes | 20 | 20 | 0.8609 |   |
| Scratch | 90 | 90 | 1 | 0.9673 | Yes | 18 | 18 | 0.8467 |   |
| Gel | 115 | 120 | 0.9583 | 0.9144 | No | 24 | 23 | 0.8171 |   |
| All pooled | 435 | 440 | 0.9886 | 0.9763 |   | 88 | 87 | 0.9472 |   |
| Transmitted light, threshold 18 DN |   |   |   |   |   |   |   |   |   |
| Type | Caught | Looks | Rate | Lower 95 % | Lower limit ≥ 95 %, counting every look? | Different defects | Caught every time | Lower 95 %, each defect once |   |
| Void | 130 | 130 | 1 | 0.9772 | Yes | 26 | 26 | 0.8912 |   |
| Bubble | 100 | 100 | 1 | 0.9705 | Yes | 20 | 20 | 0.8609 |   |
| Scratch | 90 | 90 | 1 | 0.9673 | Yes | 18 | 18 | 0.8467 |   |
| Gel | 106 | 120 | 0.8833 | 0.8236 | No | 24 | 20 | 0.6582 |   |
| All pooled | 426 | 440 | 0.9682 | 0.9507 |   | 88 | 84 | 0.899 | Logan's 426 of 440. R4 asks for each type, and five looks at one defect are not five defects. |
| Transmitted light, threshold 25 DN |   |   |   |   |   |   |   |   |   |
| Type | Caught | Looks | Rate | Lower 95 % | Lower limit ≥ 95 %, counting every look? | Different defects | Caught every time | Lower 95 %, each defect once |   |
| Void | 130 | 130 | 1 | 0.9772 | Yes | 26 | 26 | 0.8912 |   |
| Bubble | 100 | 100 | 1 | 0.9705 | Yes | 20 | 20 | 0.8609 |   |
| Scratch | 70 | 90 | 0.7778 | 0.6937 | No | 18 | 14 | 0.5611 |   |
| Gel | 50 | 120 | 0.4167 | 0.3407 | No | 24 | 10 | 0.2464 |   |
| All pooled | 350 | 440 | 0.7955 | 0.7612 |   | 88 | 70 | 0.7119 |   |
| Reflected light, threshold 12 DN |   |   |   |   |   |   |   |   |   |
| Type | Caught | Looks | Rate | Lower 95 % | Lower limit ≥ 95 %, counting every look? | Different defects | Caught every time | Lower 95 %, each defect once |   |
| Void | 64 | 130 | 0.4923 | 0.417 | No | 26 | 11 | 0.2584 |   |
| Bubble | 81 | 100 | 0.81 | 0.7338 | No | 20 | 15 | 0.5444 |   |
| Scratch | 85 | 90 | 0.9444 | 0.8867 | No | 18 | 17 | 0.7623 |   |
| Gel | 120 | 120 | 1 | 0.9753 | Yes | 24 | 24 | 0.8827 |   |
| All pooled | 350 | 440 | 0.7955 | 0.7612 |   | 88 | 67 | 0.6748 |   |
| Reflected light, threshold 18 DN |   |   |   |   |   |   |   |   |   |
| Type | Caught | Looks | Rate | Lower 95 % | Lower limit ≥ 95 %, counting every look? | Different defects | Caught every time | Lower 95 %, each defect once |   |
| Void | 55 | 130 | 0.4231 | 0.3499 | No | 26 | 11 | 0.2584 |   |
| Bubble | 75 | 100 | 0.75 | 0.6687 | No | 20 | 15 | 0.5444 |   |
| Scratch | 85 | 90 | 0.9444 | 0.8867 | No | 18 | 17 | 0.7623 |   |
| Gel | 120 | 120 | 1 | 0.9753 | Yes | 24 | 24 | 0.8827 |   |
| All pooled | 335 | 440 | 0.7614 | 0.7255 |   | 88 | 67 | 0.6748 |   |
| Reflected light, threshold 25 DN |   |   |   |   |   |   |   |   |   |
| Type | Caught | Looks | Rate | Lower 95 % | Lower limit ≥ 95 %, counting every look? | Different defects | Caught every time | Lower 95 %, each defect once |   |
| Void | 49 | 130 | 0.3769 | 0.3058 | No | 26 | 9 | 0.194 |   |
| Bubble | 65 | 100 | 0.65 | 0.5639 | No | 20 | 12 | 0.3936 |   |
| Scratch | 85 | 90 | 0.9444 | 0.8867 | No | 18 | 17 | 0.7623 |   |
| Gel | 116 | 120 | 0.9667 | 0.9253 | No | 24 | 22 | 0.7602 |   |
| All pooled | 315 | 440 | 0.7159 | 0.6784 |   | 88 | 60 | 0.5907 |   |
| How many different defects of each type are needed for R4 |   |   |   |   |   |   |   |   |   |
| Missed | Defects needed | Lower 95 % | One fewer | Enough? |   |   |   |   |   |
| 0 | 59 | 0.9505 | 0.9497 | Yes, smallest |   |   |   |   |   |
| 1 | 93 | 0.95 | 0.9495 | Yes, smallest |   |   |   |   |   |
| 2 | 124 | 0.9501 | 0.9497 | Yes, smallest |   |   |   |   |   |
| 3 | 153 | 0.9501 | 0.9498 | Yes, smallest |   |   |   |   |   |
| Chance of passing the shop trial, by true detection rate |   |   |   |   |   |   |   |   |   |
| True rate | One type: 100 defects, 1 missed allowed | One type: size and misses on Inputs (153 and 3) | All four types: 100 and 1 | All four types: 153 and 3 |   |   |   |   |   |
| 0.97 | 0.1946 | 0.3234 | 0.0014 | 0.0109 |   |   |   |   |   |
| 0.98 | 0.4033 | 0.6337 | 0.0264 | 0.1612 |   |   |   |   |   |
| 0.99 | 0.7358 | 0.9315 | 0.2931 | 0.7529 |   |   |   |   |   |
| 0.995 | 0.9102 | 0.9924 | 0.6863 | 0.9699 |   |   |   |   |   |
| Both sizes show 95 % at 95 % confidence (table above). The larger one is used because a good system is far more likely to pass it. A miss by one or two on one type calls for a look at the cause and a retest on fresh film. |   |   |   |   |   |   |   |   |   |

**Sheet: Gels and returns**

| Gels: what the bench sees and what customers sent back |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Transmitted light. The gel limit in R3 came from the release liner spec (rev A history). |   |   |   |   |   |   |   |
| Gel size, µm | From | Below | Different gels | Looks | Caught at threshold | Rate | Weakest signal, DN |
| 100 to 125 | 100 | 130 | 6 | 30 | 16 | 0.5333 | 10.1 |
| 130 to 145 | 130 | 150 | 4 | 20 | 20 | 1 | 20.9 |
| 150 and larger | 150 | 10000 | 14 | 70 | 70 | 1 | 21.2 |
| 100 and larger (R3 as written) | 100 | 10000 | 24 | 120 | 106 | 0.8833 | 10.1 |
| Lower 95 % limit, 150 µm and larger, each gel once |   |   |   |   |   |   | 0.8074 |
| Fourteen gels with no misses is encouraging, not proof. Line 11 assumes none was missed (true at 18 DN). |   |   |   |   |   |   |   |
| Returns log by type |   |   |   |   |   |   |   |
| Type | Returns | Lab-measured | Smallest confirmed, µm | Median size, µm | Meters credited | R3 limit, µm | Proposed limit, µm |
| Void | 20 | 19 | 105 | 165 | 14700 | 100 | 100 |
| Bubble | 7 | 7 | 125 | 175 | 4850 | 100 | 100 |
| Scratch | 7 | 7 | 55 | 75 | 5475 | 50 | 50 |
| Gel | 15 | 13 | 165 | 225 | 13475 | 100 | 150 |
| Total | 49 | 46 |   |   | 38500 |   |   |
| Median typed in from the same data. Left out of the sizes: R25-232, a gel of about 130 µm by customer estimate that could not be told from dust, and two returns never measured (R25-241, R26-256). |   |   |   |   |   |   |   |
| All confirmed gel returns are 165 µm or larger, so a 150 µm limit would have covered every one of them. |   |   |   |   |   |   |   |

**Sheet: False flags**

| False flags: bench trial against R5 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Transmitted light. Upper limit = one-sided 95 % Poisson. |   |   |   |   |   |   |
| Film looked at on the bench, m² | 108 |   |   |   |   |   |
| Coated area of one roll, m² | 6210 |   |   |   |   |   |
| Bench film as a share of one roll | 0.0174 |   |   |   |   |   |
| Most flags the bench could show and meet R5 | 0.1739 |   |   |   |   |   |
| Threshold, DN | Flags | Flags per roll | Upper 95 % per roll | Flags of 12 pixels or more | Gels caught (all in R3) |   |
| 12 | 46 | 2645 | 3381.91 | 0 | 0.9583 |   |
| 16 | 14 | 805 | 1258.47 | 0 | 0.9083 |   |
| 18 | 5 | 287.5 | 604.5 | 0 | 0.8833 | Needed to catch the defects, but about 29 times too many flags |
| 20 | 3 | 172.5 | 445.835 | 0 | 0.85 |   |
| 22 | 2 | 115 | 362.008 | 0 | 0.675 |   |
| 25 | 0 | 0 | 172.255 | 0 | 0.4167 | No flags seen, yet most gels are missed |
| A size test that might fix it |   |   |   |   |   |   |
| Largest false flag on the bench, pixels | 11 |   |   |   |   |   |
| Same as a round spot of, µm | 82.333 |   |   |   |   |   |
| Pixels in a round 100 µm defect | 16.2272 |   |   |   |   |   |
| Pixels in a 50 µm × 5 mm scratch | 516.529 |   |   |   |   |   |
| Every false flag was 11 pixels or smaller; a real 100 µm defect should cover about 16. A 12-pixel minimum would have removed all of them. The bench file has no pixel counts for the real defects, so this is a lead to test, not a result. |   |   |   |   |   |   |
| How much product shows R5 |   |   |   |   |   |   |
| Full-width rolls looked at | Most flags allowed | Upper 95 % per roll | Passes? | One more flag |   |   |
| 1 | 4 | 9.1535 | Yes | 10.513 |   |   |
| 3 | 20 | 9.6873 | Yes | 10.0801 |   |   |
| 5 | 38 | 9.9617 | Yes | 10.1879 |   |   |
| Rolls the trial camera must watch for 3 full rolls of area | 11.4857 | One camera sees 360 mm of the 1,380 mm width. BCF makes 12 to 14 rolls a day, so this is about one day of running. |   |   |   |   |
| A flag counts as false unless it is tied to a real flaw in the film, of any size. Lint, dust and spots where nothing can be found count as false, as in March. |   |   |   |   |   |   |

**Sheet: Position**

| R6: how far a position along the roll can be trusted |   |   |
|---|---|---|
| Web stress at 180 N, MPa | 2.5352 | Tension ÷ (width × thickness) |
| Stretch under tension | 0.0006 |   |
| Over a full roll, m | 2.5352 | The slitter runs at its own tension, so the two machines count different lengths |
| Film length over which that alone uses up 50 mm, m | 88.75 | Positions must be counted from a nearby mark, not from the start of the roll |
| Line step along the web, µm | 22 | Far finer than ±50 mm |
| Across the web: pixel, mm | 0.022 | ±2 mm is within reach if measured from the film edge or coating edge, not from the machine. To keep a film edge in view the row must sit off center: next line |
| Row offset for that, and spare left on the far side, mm | 9.1 / 1.8 | Optics, rows 22 and 23. Logan to check whether the coating edge can be used instead |
| The marks need a marker at the coater and a reader at the slitter. The film has 20 mm uncoated on each side to take them. Neither device is in the hours, the dates or the parts list, and no owner is agreed. |   |   |

**Sheet: Past jobs**

| Past jobs: actual against estimated hours |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Web jobs only are used for Coater 3. Single-part cells are shown for contrast. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job | Customer | Type | Optics est | Optics act | Mech est | Mech act | Elec est | Elec act | Software est | Software act | Assembly est | Assembly act | Installed | Accepted | Weeks to accept |
| 2217 | Flower City Laminates | Web, 2 cameras | 60 | 71 | 80 | 86 | 50 | 52 | 210 | 303 | 64 | 70 | 2023-01-23 | 2023-02-27 | 5 |
| 2318 | Cobbs Hill Nonwovens | Web, 4 cameras | 80 | 88 | 110 | 121 | 70 | 78 | 300 | 468 | 90 | 96 | 2024-01-08 | 2024-02-26 | 7 |
| 2426 | Flower City Laminates | Web, 3 cameras | 64 | 70 | 90 | 93 | 56 | 60 | 240 | 354 | 70 | 73 | 2025-03-17 | 2025-04-28 | 6 |
| 2209 | Avon Closures | Single-part cell | 40 | 42 | 90 | 88 | 60 | 66 | 120 | 131 | 70 | 74 | 2022-09-12 | 2022-09-30 | 2.5714 |
| 2305 | Ridgeway Dental Supply | Single-part cell | 30 | 28 | 60 | 63 | 44 | 40 | 95 | 99 | 48 | 50 | 2023-05-15 | 2023-05-26 | 1.5714 |
| 2402 | Avon Closures | Single-part cell | 24 | 25 | 50 | 48 | 40 | 43 | 90 | 94 | 44 | 41 | 2024-04-22 | 2024-05-03 | 1.5714 |
| 2411 | Letchworth Fasteners | Single-part cell | 36 | 40 | 84 | 95 | 52 | 50 | 140 | 158 | 66 | 72 | 2024-09-09 | 2024-10-04 | 3.5714 |
| 2503 | Ridgeway Dental Supply | Single-part cell | 28 | 30 | 66 | 70 | 46 | 49 | 110 | 121 | 52 | 55 | 2025-08-18 | 2025-09-05 | 2.5714 |
|   | Web jobs, actual ÷ estimate |   | Optics |   | Mech |   | Elec |   | Software |   | Assembly |   |   |   |   |
|   | All three together |   | 1.1225 |   | 1.0714 |   | 1.0795 |   | 1.5 |   | 1.067 |   |   |   |   |
|   | Software: lowest and highest job |   |   |   |   |   |   |   | 1.4429 |   | 1.56 |   |   |   |   |
|   | Single-part cells, software |   |   |   |   |   |   |   | 1.0865 |   |   |   |   |   |   |
|   | Weeks from install to acceptance |   | 5 | 6 | 7 |   |   |   |   |   |   |   |   |   |   |
| Job 2318: a contract programmer for ten weeks cost about six of Liam's weeks to bring him up to speed, so hiring in is not counted on here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Free hours**

| Free hours each week |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From Bonnie's workload file, March 16. Free = capacity less hours already promised. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Person | Job | Description | 2026-04-06 | 2026-04-13 | 2026-04-20 | 2026-04-27 | 2026-05-04 | 2026-05-11 | 2026-05-18 | 2026-05-25 | 2026-06-01 | 2026-06-08 | 2026-06-15 | 2026-06-22 | 2026-06-29 |
| Liam |   | Capacity | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 26 | 32 | 32 | 32 | 32 | 26 |
| Logan |   | Capacity | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 24 | 30 | 30 | 30 | 30 | 24 |
| Cheyenne |   | Capacity | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 24 | 30 | 30 | 30 | 30 | 0 |
| Dwight |   | Capacity | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 26 | 32 | 32 | 32 | 32 | 26 |
| Tammy |   | Capacity | 34 | 0 | 34 | 34 | 34 | 34 | 34 | 27 | 34 | 34 | 34 | 34 | 27 |
| Liam | SUP | Warranty and support calls | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Liam | 2531 | Batavia closures cell | 14 | 14 | 14 | 14 | 14 | 14 | 6 | 6 | 6 | 0 | 0 | 0 | 0 |
| Liam | 2604 | Geneva glass tubing gauge | 6 | 6 | 6 | 6 | 6 | 6 | 16 | 16 | 16 | 16 | 16 | 16 | 16 |
| Liam | 2607 | Syracuse tray reader | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Logan | SUP | Warranty and support calls | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Logan | 2604 | Geneva glass tubing gauge | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0 | 0 | 0 | 0 |
| Logan | 2607 | Syracuse tray reader | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 10 |
| Cheyenne | SUP | Warranty and support calls | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 0 |
| Cheyenne | 2531 | Batavia closures cell | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 0 | 0 | 0 | 0 | 0 |
| Cheyenne | 2609 | Henrietta connector rig | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 14 | 14 | 0 |
| Dwight | 2604 | Geneva glass tubing gauge | 12 | 12 | 12 | 12 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Dwight | 2609 | Henrietta connector rig | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| Dwight | SUP | Warranty and support calls | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Tammy | 2531 | Batavia closures cell | 12 | 0 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 0 | 0 | 0 | 0 |
| Tammy | 2604 | Geneva glass tubing gauge | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 10 | 10 | 10 |
| Tammy | SUP | Warranty and support calls | 4 | 0 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Free |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Liam |   | Free | 8 | 8 | 8 | 8 | 8 | 8 | 6 | 0 | 6 | 12 | 12 | 12 | 6 |
| Logan |   | Free | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 14 | 20 | 28 | 28 | 18 | 12 |
| Cheyenne |   | Free | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 10 | 27 | 13 | 13 | 13 | 0 |
| Dwight |   | Free | 18 | 18 | 18 | 18 | 24 | 24 | 20 | 14 | 20 | 20 | 20 | 20 | 14 |
| Tammy |   | Free | 18 | 0 | 18 | 18 | 18 | 18 | 18 | 11 | 18 | 20 | 20 | 20 | 13 |
| Liam |   | Free, with some support taken off him | 10 | 10 | 10 | 10 | 10 | 10 | 8 | 2 | 8 | 14 | 14 | 14 | 8 |
| Liam |   | Running total | 8 | 16 | 24 | 32 | 40 | 48 | 54 | 54 | 60 | 72 | 84 | 96 | 102 |

… (more columns in the original file)

… (8 more sheets in the original file: Schedule, July test, Daily, Data\_bench, Data\_defects, Data\_flags, Data\_height, Data\_returns)

## Coater\_3\_Feasibility\_Report.docx

[Open the file](output/Coater_3_Feasibility_Report.docx) · Word document, 322 KB

Feasibility report for Bonnie Jackson, from Marcus Guzman. Upper Falls Vision Systems, March 23, 2026. Answers Bay Coated Films (BCF) specification BCF-URS-0417, revision B.

#### The answer

**Yes, we can build this, and have it in use before Larkfield’s agreement starts on April 1, 2027, if the trials and the enclosure design described here pass in June. We cannot meet revision B exactly as written, and we cannot make this summer.** We plan to install in the year-end shutdown, December 21 to January 1, and to finish the first step of site acceptance by February 26, 2027. The second step, at 90 m/min, follows within four weeks of step one, or of BCF first running product at 90 if that is later.

**This takes away most of BCF’s time to learn the system.** Revision B allowed about seven months before Larkfield relies on it. This plan leaves under five weeks after step one, and possibly none at 90 m/min, because step two may end on April 1 itself. To win some back, BCF’s operators can work with provisional roll maps from January, while we commission. **If the new steel misses the year-end shutdown, April 1 is lost,** unless BCF can offer another early in 2027.

**Those dates rest on four things:** the review on June 18 passes, we can keep the light cool inside a purged box at station N, the purge equipment arrives in time, and we move some work within our own team. None is settled yet. Station N does not work without the second, so the June review covers it. The second and third fall away if we can build ahead of roller R23 instead (page 3). The dates do not cover the reference marks that R6 needs.

**Build Concept 1 at station N**, not at station M where it was first drawn: four 16K cameras over the web just after roller R22, with the light shining up through the film.

**Order it in two steps.** On April 6, release the design, the software and a set of trials, with one camera. On June 18, review the results together and release the rest only if they pass. The trials matter because the detection rate (R4) and false flags (R5) have not been shown yet. False flags are the biggest open question. Defect naming (R7) has not been shown either, and cannot be tested until November.

**Four changes to the spec are needed for this to hold:**

|         | **Revision B says**                             | **We propose**                                                                                                                                                                    | **Why**                                                                                                                       |
|---------|-------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| **R3**  | Gels of 100 µm and larger                       | Gels of **150 µm** and larger. Voids, bubbles and scratches stay as they are                                                                                                      | The smallest gels are too faint in this light. The smallest gel a customer has returned, as measured in BCF’s lab, was 165 µm |
| **R6**  | ±50 mm along the roll                           | ±50 mm **from the nearest reference mark**, with marks no more than 50 m apart, printed on the uncoated edge and read at the slitter                                              | Film stretches about 2.5 m over a full roll, so a count from the start of the roll will not match at the slitter              |
| **R10** | Install July 6 to 10, accept by August 28, 2026 | Install **December 21 to January 1**, first step of acceptance by **February 26, 2027**                                                                                           | Cameras take 14 weeks, and the software cannot be ready before the fall                                                       |
| **R12** | Accept at 90 m/min                              | **Two steps, same pass marks:** first at the speed BCF is running in January, then at 90, within four weeks of step one or of BCF first running product at 90, whichever is later | The line cannot run 90 until the new drives go in at year-end                                                                 |

#### Each requirement, one by one

Four are a yes, three are a yes with a condition, three are not yet shown, and two are a no as written.

| **No.** | **Requirement**                              | **Verdict**               | **What we found**                                                                                                                                                                                                                                                                                                                           |
|---------|----------------------------------------------|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R1      | Full coated width, no gaps                   | **Yes**                   | The four cameras see 1,412 mm. The coating plus its sideways wander needs 1,390 mm. R6 uses up most of the spare on one side.                                                                                                                                                                                                               |
| R2      | All speeds to 90 m/min                       | **Yes**, confirm at 90    | Good up to 94 m/min at the exposure we plan, so 4 m/min in hand. How much the web moves at 90 is a prediction from runs at 45, 60 and 75, and must be checked once the new drives are running.                                                                                                                                              |
| R3      | Smallest defects                             | **Yes, with a change**    | In our March 3 trial every countable void, bubble and scratch was caught on all five passes, and so was every gel of 130 µm or more. Gels of 100 to 125 µm were caught only about half the time.                                                                                                                                            |
| R4      | 95 % detection at 95 % confidence, each type | **Not yet shown**         | No misses for three types, but on only 18 to 26 different defects of each. Proof needs at least 59 of each type with none missed. Gels as revision B has them do not pass: 88 %.                                                                                                                                                            |
| R5      | 10 false flags per roll                      | **Not yet shown**         | The trial gave 5 false flags on less than 2 % of a roll’s area, a rate of about 290 per roll. All were smaller than a 100 µm defect should look, so a size test may remove them. We have not tried it.                                                                                                                                      |
| R6      | Position ±2 mm, ±50 mm                       | **Yes, with a change**    | Across the web, the row must sit about 9 mm off center to keep a film edge in view to measure from. Along it, we can hold ±50 mm from a nearby mark. Who supplies the marker and the slitter reader is not agreed, and neither is in our design or these dates.                                                                             |
| R7      | Right name 80 % of the time                  | **Not yet shown**         | The March trial did not test naming. The software that names defects is written in the fall, so this will still be open at the June review. We test it at shop acceptance in November.                                                                                                                                                      |
| R8      | No new rollers, nothing touching             | **Yes**                   | The frame stands on the floor. The cameras are above the web and the light below it.                                                                                                                                                                                                                                                        |
| R9      | Electrical standard and area class           | **Yes, with a condition** | Station N is inside the Class I, Division 2 area, and neither the cameras nor the light are approved for it. They must sit in enclosures purged with clean air. Keeping the light cool in one is not yet shown (test 5). Any wiring inside the area must suit it. The encoder goes on R23, outside the area. We have not yet seen BCF-E-03. |
| R10     | July install, August acceptance              | **No**                    | Year-end install. First step of acceptance by February 26, 2027, if the June review passes.                                                                                                                                                                                                                                                 |
| R11     | Roll map to BCF’s database                   | **Yes**                   | We need the table layout by August 14.                                                                                                                                                                                                                                                                                                      |
| R12     | Acceptance at 90 m/min                       | **No, not in 2026**       | Possible only after the new drives. Accept in two steps with the same pass marks: first at the speed BCF is running in January, then at 90.                                                                                                                                                                                                 |

#### What to build and where

**Concept 1 is the only one of the three that sees the smallest scratch at full speed.**

|                           | **Detail (one pixel)** | **Camera’s top speed** | **Verdict**                                                                                                               |
|---------------------------|------------------------|------------------------|---------------------------------------------------------------------------------------------------------------------------|
| **Concept 1**, 4 × HX-16T | 22 µm                  | 132 m/min              | **Build this.** It is also the only pixel size we have tried on this film. At the exposure we plan, its limit is 94 m/min |
| **Concept 2**, 4 × HX-8S  | 44 µm                  | 111 m/min              | Too coarse. A 50 µm scratch would give a signal of about 12, and we need 18 to flag it                                    |
| **Concept 3**, 7 × HX-8S  | 26 µm                  | 65 m/min               | Too slow. It would do today’s 60 m/min but not 75 or 90                                                                   |

**Station M does not work, although it is the easiest place to reach.** The web moves too much in the middle of the span (chart A). To keep it in focus at 90 m/min the lens must be closed down so far that the picture is about six times too dark. **Station R**, with reflected light, catches every gel but missed more than half of the voids, the defect customers return most. **At station N**, just past R22, the roller steadies the web. There is enough light, and enough focus, with about 20 to 30 % to spare at the 120 to 130 mm where the system would sit.

(picture: Side view of the line showing stations N, M and R, the hazardous area limit, the exhaust duct, cable tray and the possible better spot ahead of R23.)

Coater 3 from the dryer exit to R23, side view, to scale. From the February 24 survey; duct and tray ends are read off the drawing.

(picture: Two charts. A: web movement at stations N and M by line speed against the focus limit. B: gel signal against gel size with flag level and returned gel sizes.)

**A:** web movement either side of mid-point, from the February 24 survey; a splice is left out. The N bars were measured 110 mm past R22. At 120 to 130 mm we expect ±0.51 to ±0.56 at 90 m/min. **B:** each bar is one gel over five passes in transmitted light, red if it was ever missed. Signal is on the camera’s 0 to 255 scale.

##### How it has to be set up at N

- **Camera and lens:** aperture f/5.6, camera in 4-line mode. No other setting gives enough light and a safe margin of focus. Set focus 0.2 mm above the resting web, because the web lifts as it speeds up.

- **Exposure:** fixed at 12.5 µs at every speed. That works up to 94 m/min. Above it the cameras miss lines and leave gaps, so the new drives must not overshoot 90 by more than 4 m/min. A longer exposure leaves less speed in hand.

- **Encoder:** 4-line mode needs a pulse from the moving film for every line. Take it from the shaft of R23. R22 is inside the hazardous area and would need an approved encoder. R23 is outside, and the film wraps a quarter of the way round it, so it should slip less.

- **Light:** full power, about 50 mm below the film. We expect a brightness of 129 against a minimum of 110, using anti-reflection glass in both enclosure windows. Plain glass would use up the margin. Even so, the lamp can fade only about 7 % before its dimmest part falls below 110, so lamp output must be checked as part of service.

- **Distance from R22:** 120 to 130 mm past its center. At exactly 110 mm the purged box around the light would, by our estimate, touch the roller. At 130 mm about 20 % of the focus is still to spare. Above the cameras, 60 mm is left under the exhaust duct, so the enclosure has to be designed for this spot.

- **Sideways position:** set the camera row about 9 mm off center, toward the film edge the slitter measures from. A centered row can lose sight of both edges. This leaves under 2 mm spare on the far side, so the mount needs fine adjustment. If the coating edge is clear enough to measure from instead, the row can stay centered.

- **Purged boxes:** four checks come first in the enclosure design, which starts on April 21: how much purge air is needed, how the light’s heat gets out, how hot its surface gets, and what shuts down if the purge air is lost. The light draws 620 W and is cooled by a fan on its rear face, with only 40 mm between it and the cable tray, and the box wall has to fit in that. Cooling by air alone would take about 2 m³ a minute, a lot for a compressed-air line.

- **Flagging:** start at a signal of 18 and ignore anything under about 12 pixels. The trials will settle both numbers.

**There may be an even better spot: the same distance ahead of roller R23.** The web may well be just as steady there, and the spot is outside the hazardous area and clear of the duct, so it needs no purging. Nobody has measured it. We will do that in April, before the frame is designed, and build there if it passes the same test as N.

#### When it can be ready

**July is out for every concept.** Concept 1’s cameras take 14 weeks, so even an order on April 6 brings them on July 13. Concept 3’s cameras are in stock, but the software cannot be ready before the fall for any of the three. The people who write it are already committed to other orders this spring and summer.

**Nor would it help to put the steel up in July and add the cameras on maintenance Saturdays.** The frame would be cut before the trials show where it goes, it would miss shop acceptance, and the year-end dryer extension might force it to move. The software would still not be ready until late October.

**The year-end shutdown works.** Software is the longest job and is ready in the fall. Shop acceptance is planned to end on November 12, which leaves five weeks in hand before the shutdown if the software runs late. To keep those five weeks we have to move some work within our team, and that is still to be confirmed.

Design and software start in April and cannot wait for the June review. That work is part of step one and is spent even if the review says stop.

(picture: Timeline from April 2026 to April 2027 showing trials, software, frame, cameras, shop acceptance, time in hand, installation, and the two steps of site acceptance.)

Dates allow for work we have already promised and for how long our past web jobs took. Step two is drawn at the latest it can run and still finish by April 1. It moves with the date BCF first runs product at 90.

**Acceptance comes in two steps.** Our last three web jobs took five to seven weeks from installation to acceptance, which points to February 5 to 19. We plan on February 26 for step one. The four weeks for step two are our own allowance. To have both done by April 1, BCF needs to be running product at 90 by March 4. Until step two passes, the system is accepted only up to the speed shown in step one.

**If the software slips,** the frame, enclosures and light still go up in the shutdown, and the cameras follow on maintenance Saturdays. **If the steel slips,** there is no way round it: steel goes up only in a shutdown, and BCF has listed none after January 1.

#### What we should prove before the rest is released

Tests 1 to 5 finish before the June 18 review. If one fails, we stop and talk before BCF commits to the rest. Test 6 has to wait for the software, so BCF would release the rest with R7 still open.

| **Test**                                        | **How**                                                                                                                                                                                                                                                                                                             | **Pass mark**                                                                                                                                 | **By**      |
|-------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| **1. Web movement**                             | Height runs of 10 minutes at 45, 60 and 75 m/min, at the center and both edges, beside R22 and beside R23                                                                                                                                                                                                           | Within ±0.56 mm, measured at 75 and predicted at 90, for either spot. Focus reaches ±0.67, so 0.1 mm is kept for setting the cameras          | April 17    |
| **2. Light**                                    | Our shop, at full power and the 12.5 µs used on the line, with the enclosure glass in place                                                                                                                                                                                                                         | Brightness of 110 or more at the dimmest point                                                                                                | May 18      |
| **3. Detection** (R3, R4)                       | Our shop, 153 new defects of each type, half of them close to the size limit. Run once in focus and once 0.67 mm out, which is the edge of focus. Exposure is 80 µs at about 16 % light, so that our slower stand blurs the film at least as much as 90 m/min will                                                  | No more than 3 missed of each type in each run, each defect counted once                                                                      | May 18      |
| **4. False flags** (R5)                         | One camera on a free-standing stand just ahead of R23, outside the hazardous area, during normal production for about 12 rolls. The line-speed signal comes from BCF’s drive, so nothing is bolted on. BCF and we judge a saved image of every flag together, or the film itself where the image does not settle it | No more than 20 false flags over an area equal to 3 full rolls. A flag we cannot tie to a real flaw in the film, of any size, counts as false | June 18     |
| **5. Purge and cooling** (R9), if we build at N | Finished enclosure design with its calculations, reviewed with BCF: purge air, the light’s heat, surface temperature, and what shuts down if the air is lost                                                                                                                                                        | BCF can spare the air, or another way of cooling is shown to work. Temperatures within limits. Purge gear quoted to arrive by October 26      | June 18     |
| **6. Naming** (R7)                              | Saved images from test 3 that were not used to set up the software                                                                                                                                                                                                                                                  | 80 % right for each type                                                                                                                      | November 12 |

**A narrow miss on test 3 does not mean stop.** In a single run, a system that truly catches 99 % would pass each type about 93 % of the time, and all four about 75 % of the time. If one type misses by one or two, we find out why and retest it on fresh film.

**Site acceptance would use the same pass marks at both steps:** no more than 3 missed out of 153 of each defect type, no more than 20 false flags over 3 full rolls, the right name for 80 % of each type, position within ±2 mm across, and the roll map in BCF’s database. The same retest rule applies. The ±50 mm along the roll is checked once the marks and the slitter reader are in place.

**Test 4 depends on test 1.** If the web is not steady enough ahead of R23, test 4 would have to run at station N, inside the hazardous area. Our trial camera and light are not approved for that, so it could go ahead only under a permit from BCF. Without one, R5 would still be open on June 18 and we would not ask BCF to release the rest.

**One thing cannot be proved before January: focus and light at 90 m/min.** That is why acceptance has a second step. If BCF is not running product at 90 when step one passes, step one still stands.

**If BCF must have gels down to 100 µm,** the way to do it is a second row of cameras at R23 with reflected light, which caught every gel in the trial. That doubles the cameras and is not in this plan or these dates. One complaint in the returns log points this way: a gel of about 130 µm by the customer’s estimate, but it may have been dust.

#### What we need from Bay Coated Films

| **What**                                                                                                                                                                                                                                                                                         | **By**           |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| **Defect film: ask Melissa by March 27,** because she needs about three weeks. 153 measured defects of each type (gels from 150 µm), half of each close to the size limit, plus 30 gels of 100 to 150 µm to report on as well                                                                    | April 17         |
| **Web height runs: book by March 27.** A permit and access beside R22 and R23 for about 6 hours with the line running: 2 hours each at 45, 60 and 75 m/min, which together make as much film as 6 hours at 60                                                                                    | Week of April 6  |
| Agreement to the four spec changes and the site acceptance pass marks above, and an order for step one                                                                                                                                                                                           | April 6          |
| The dryer extension drawings, the hazardous-area drawing (E-310) as it will be afterwards, and BCF-E-03. **If the extension moves the dryer exit or R22, station N moves too**                                                                                                                   | April 17         |
| **Reference marks (R6):** who supplies the marker and the slitter reader, how the marks are made, where on the uncoated edge they go, which film edge the slitter measures from, and how positions are checked at site acceptance. The marker and reader are outside our present hours and dates | April 17         |
| **For test 5, how much compressed air BCF can spare** at column C7. Station N may need about 2 m³ a minute                                                                                                                                                                                       | April 17         |
| **For test 4, details of a line-speed signal** we can take from the drive, and a place for our stand ahead of R23. Also, how closely the new drives will hold 90 m/min                                                                                                                           | April 17         |
| **For test 4, about two weeks’ access** while you run. The slitter holds the 12 or so rolls, or cuts out the flagged spots, until Melissa and we have judged them                                                                                                                                | May 5 to June 12 |
| Table layout for the quality database                                                                                                                                                                                                                                                            | August 14        |
| Our access to the line in both weeks of the shutdown, agreed with the dryer contractor working in the same space, including fitting the encoder to R23. Also the date of the next shutdown after January 1                                                                                       | September 30     |
| Defect film for site acceptance: 153 new defects of each type, sized as for test 3, and a second set if the film cannot be run twice. Also the date the line will first run product at 90 m/min                                                                                                  | January 8        |

#### What these numbers rest on

- **Web movement** was recorded for 10 seconds per run, at the center line only. The figure for 90 m/min is a straight line through three speeds.

- **Light** is calculated from the March 3 trial, which ran at 15 m/min with other camera and lens settings. The setting we recommend has not been run yet. Test 2 does that.

- **The detection figures** come from 88 defects on one 60 m length of film, each looked at five times.

- **The work for the purged enclosures and the trials** is our estimate, not yet confirmed by those who will do it. We have no delivery time yet for purge equipment.

- **The remaining cameras** must be ordered by July 17, a month after the review. This assumes delivery is still 14 weeks then. The maker holds its terms only to April 30, so we will ask for an extension.
