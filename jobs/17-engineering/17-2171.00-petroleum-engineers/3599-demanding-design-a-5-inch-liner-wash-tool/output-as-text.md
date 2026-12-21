# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Letter\_to\_Mr\_Kim\_HT-23\_WT-5.docx

[Open the file](output/Letter_to_Mr_Kim_HT-23_WT-5.docx) · Word document, 38 KB

**Figueroa Liner Service, Inc.**

Wilmington, Los Angeles, California

August 13, 2026

Mr. Kevin Kim, Petroleum Engineer  
Terminal Basin Energy LLC

**Harbor Terrace 23: WT-5 liner wash tool for August 31**

Dear Mr. Kim:

We are building a new 5 in. wash tool, the WT-5, for Harbor Terrace 23. It keeps your rate of 2.5 bbl/min per foot and meets your other requirements, except that the cup spacing is 15 in. instead of the 24 in. you preferred. We also need your agreement on the six points below, most of which change your program. **Please reply by Wednesday, August 19.**

**The tool.** Two fluorocarbon cups, 15 in. lip to lip, rated 1,550 psi in the 15 lb/ft liner. 2-3/8 EUE box up, 1.56 in. bore to the bottom sub, 3.874 in. largest OD. The steel is limited to 22 HRC because the well is sour. A plug in the bottom sub opens by pump pressure, without rotation, so that the tool does not swab. The plug stays in the tool. If the tool must be fished, a 3-7/8 in. overshot with a 3-1/16 in. grapple passes your liner and is for rent in Long Beach.

**How it is run.** Spot the xylene and acid as you planned. Wash each setting for two minutes at 3.1 bbl/min. After the top slots, pull both cups into the 18 lb/ft blank joints at about 3,375 ft, pressure up to open the plug, and pull out at no more than 90 ft/min in the liner. Keep the hook load under 57,000 lb, and do not rotate the string or tag the fill at 3,893 ft.

**What we ask you to change or agree to:**

1.  **Cup spacing 15 in., rate 3.1 bbl/min.** At 24 in. the pump would need about 1,300 psi. A relief valve set above that could put 2,340 psi across the cups and pass your 0.70 psi/ft limit at the top slots.

2.  **Relief valve at 475 psi, plus or minus 25, not 2,000.** Proved at full rate before we start. At 2,000 psi, with the cups on blank pipe, the cups would see about 2,720 psi and the top slots 1.12 psi/ft.

3.  **Pump on bypass for every pick-up.** Your program picks up under pressure. The 36 in. of blank pipe at each coupling is longer than the cup spacing and would dead-end the pump. We will also skip those blanks.

4.  **Two days of washing.** We estimate 15 hours in all, against your 12-hour pumping day. Run in and soak on August 31, acid and wash on September 1, finish and pull on September 2. The brine volume stays within your 2,500 bbl.

5.  **Relief valve raised for one step, to open the plug.** About 900 psi if the annulus is at its static level. Please have the fluid level shot first. A higher level needs more pressure, and we will give your pump operator the figure.

6.  **Hydrogen sulfide.** The acid will release it from the iron sulfide in the liner, which is 31 percent of your solids sample. Please confirm gas monitoring and a hydrogen sulfide plan for the site, and send us the data sheet for the acid inhibitor. Strong amine types attack our cups.

We will pressure test the tool, and open the plug once, in our shop before it goes to location. Please call me with any questions.

Respectfully,

Donna Moreno  
Figueroa Liner Service, Inc.

## WT-5\_design\_calculations\_RevA.xlsx

[Open the file](output/WT-5_design_calculations_RevA.xlsx) · Excel workbook, 52 KB

**Sheet: Summary**

| WT-5 liner wash tool: design summary and checks |   |   |   |   |   |
|---|---|---|---|---|---|
| For Harbor Terrace 23, Terminal Basin Energy LLC. Goes with drawings WT5-100 to WT5-106, Rev A. Every figure below is a live link to the sheets behind. To reuse for the next 5 in. well: change the blue cells on "Inputs" and "Well data", then read this page. Text in notes does not change with the … |   |   |   |   |   |
| Result | Value | Unit |   |   |   |
| Cup spacing, lip to lip | 15 | in. |   |   |   |
| Wash rate | 3.125 | bbl/min |   |   |   |
| Rated differential, 5 in. 15 lb/ft liner | 1550 | psi |   |   |   |
| Rated overpull at the tool | 57000 | lb |   |   |   |
| Relief valve setting, all fluids, plus or minus 25 | 475 | psi |   |   |   |
| Pump pressure at full rate, 500 psi across the slots | 395.18 | psi |   |   |   |
| Plug shear range | 1,311 to 1,545 | psi |   |   |   |
| Relief setting while the plug is opened, annulus at static level | 900 | psi |   |   |   |
| Overall length | 43.25 | in. |   |   |   |
| Total wash time | 15.0583 | h |   |   |   |
| Check | Actual | Limit | Margin | Pass? | Source |
| Largest rigid OD, in. | 3.874 | 3.8745 | 0.0005 | PASS | DS-03 section 1 |
| Cup passes the proven ring size, in. | 3.9 | 3.937 | 0.037 | PASS | Bulletin WC-12, ticket 48817 |
| Highest differential while washing, psi | 1286.93 | 1550 | 263.067 | PASS | DS-03 section 2 |
| Yield factor, overpull alone | 1.9904 | 1.5 | 0.4904 | PASS | DS-03 section 3 |
| Yield factor, overpull with end load | 1.4095 | 1.25 | 0.1595 | PASS | DS-03 section 3 |
| Velocity in the bore, ft/s | 21.9749 | 40 | 18.0251 | PASS | DS-03 section 4 |
| Velocity in the wash ports, ft/s | 28.2921 | 40 | 11.7079 | PASS | DS-03 section 4 |
| Lowest plug shear above highest washing differential, psi | 1311.49 | 1286.93 | 24.5612 | PASS | DS-03 section 5 |
| Highest plug shear not above rated differential, psi | 1544.51 | 1550 | 5.4891 | PASS | DS-03 section 5 |
| Opening with seal friction, against cup rating in blank joints, psi | 1593.4 | 2016.2 | 422.797 | PASS | DS-03 section 5, bulletin WC-12 |
| Cup core end load, lb | 53215.3 | 60000 | 6784.66 | PASS | Bulletin WC-12, note 3 |
| Mandrel length against bar on the rack, in. | 31 | 35.88 | 4.88 | PASS | Shop stock |
| Wash rate against pump, bbl/min | 3.125 | 5.5 | 2.375 | PASS | Program section 5 |
| Cup spacing not less than 12 in. | 15 | 12 | 3 | PASS | Program 3.2 (24 in. was preferred) |
| Slot pressure, dead-ended, acid, top slots, psi/ft | 0.636 | 0.7 | 0.064 | PASS | Program section 5 |
| Pump pressure not above 85 percent of relief, psi | 395.18 | 403.75 | 8.5699 | PASS | Program 3.3; 85 percent is our margin |
| Relief setting plus tolerance, psi | 500 | 524.561 | 24.5612 | PASS | Slot pressure, cup rating and plug shear together |
| Clear bore to the top of the bottom sub, in. | 1.562 | 1.5 | 0.062 | PASS | Program 3.5 |
| Straight fishing neck, in. | 10 | 8 | 2 | PASS | Program 3.8, R. Alexander 2026-08-10 |
| 3-7/8 in. overshot passes the proven ring size, in. | 3.875 | 3.937 | 0.062 | PASS | Program 3.8 |
| Nose stays above the fill, ft MD | 3884.05 | 3893 | 8.945 | PASS | Ticket 48817 |
| All checks |   |   |   | PASS |   |
| Also met, not by calculation: 2-3/8 EUE box up (3.4); the plug opens by pump pressure only, with no rotation (3.6); the plug, its ring and the screw tips stay in the bottom sub (3.7). |   |   |   |   |   |
| Assumptions to confirm on the first job: tubing roughness, seal friction of the plug (settled by the shop function test), and 15 s per move. Engineer of record: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_   Date: \_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue figures on yellow are the only cells to change for another well or another size. Everything else in the workbook is a formula. Well depths, survey and tally are on the "Well data" sheet. |   |   |   |
| Liner and gauge run |   |   |   |
| Liner ID in the slotted joints | 4.408 | in. | Liner tally, 5 in. 15 lb/ft K-55 |
| Liner ID in the blank joints at the top | 4.276 | in. | Liner tally, items 1 to 4, 18 lb/ft N-80. The wellbore record shows 15 lb/ft throughout; the tally governs. |
| Largest gauge ring proven through the liner | 3.937 | in. | Slickline ticket 48817, runs 3 and 4. The 4.062 ring stopped at 3,583 ft and does not count. |
| Clearance below proven ring, on diameter | 0.0625 | in. | DS-03 section 1 |
| Fill tag | 3893 | ft MD | Slickline ticket 48817 |
| Well |   |   |   |
| Static fluid level | 1612 | ft MD | Wellbore record, echometer 2026-07-22 |
| Wellbore fluid gradient | 0.442 | psi/ft | Wellbore record |
| Bottomhole temperature | 134 | °F | Wellbore record |
| Hydrogen sulfide in gas | 640 | ppmv | Laboratory report 26-0718 |
| Limit on pressure at the slots | 0.7 | psi/ft TVD | Wash program section 5 |
| Job |   |   |   |
| Wash rate per foot of cup spacing | 2.5 | bbl/min/ft | Wash program 3.1, firm |
| Cup spacing, lip to lip (DESIGN CHOICE) | 15 | in. | Chosen on the "Spacing study" sheet |
| Pressure drop across the slots when a setting first takes fluid | 500 | psi | Wash program 3.3 |
| Time per setting | 2 | min | Wash program section 4 |
| Relief valve: pressure held while it passes the full wash rate (DESIGN CHOICE) | 475 | psi | Set below the limits on "Flow and pressure". One setting for all three fluids. |
| Tolerance on the relief setting, either way | 25 | psi | Assumed. Prove the valve on the job at the full wash rate. |
| Relief valve setting in the program | 2000 | psi | Wash program section 5, as for the 7 in. jobs |
| Highest working share of the relief setting | 0.85 | - | Assumed, so that the valve stays shut in normal washing |
| Xylene density | 7.2 | lb/gal | Wash program section 2 |
| Acid density | 9 | lb/gal | Wash program section 2 |
| Brine density | 8.6 | lb/gal | Wash program section 2 |
| Brine viscosity | 0.75 | cP | Assumed, KCl brine at about 100 °F average in the tubing |
| Work string: 2-3/8 in. 4.7 lb/ft J-55 EUE 8rd |   |   |   |
| Tubing OD | 2.375 | in. | API 5CT |
| Tubing ID | 1.995 | in. | API 5CT |
| Weight | 4.7 | lb/ft | Wellbore record |
| Minimum yield | 55000 | psi | J-55 |
| Pipe wall roughness | 0.0018 | in. | Assumed, used tubing (0.00065 in. would be new pipe) |
| Wash cup: WC-5-15-V (bulletin WC-12) |   |   |   |
| Cup bore | 2.25 | in. | Table 1 |
| Core OD | 2.875 | in. | Table 1 |
| Cup length H | 3.25 | in. | Table 1 |
| Smallest ID the cup will pass | 3.9 | in. | Table 1 |
| Compound factor, fluorocarbon (V) | 0.85 | - | Table 3. N = 1.00, H = 1.00, U = 1.15 |
| Core end load limit | 60000 | lb | Installation note 3, 5 in. sizes |
| Tool dimensions at the worst end of tolerance (drawings WT5-101 to 106) |   |   |   |
| Gauge ring OD, largest | 3.874 | in. | WT5-103 |
| Gauge ring OD, smallest | 3.869 | in. | WT5-103 |
| Gauge ring width | 1.5 | in. | WT5-103 |
| Sub OD, smallest | 3.05 | in. | WT5-101, WT5-105. Largest 3.060 |
| Sub OD, largest | 3.06 | in. | WT5-101, WT5-105 |
| Tool bore, nominal | 1.562 | in. | 1-9/16 drill |
| Tool bore, largest | 1.577 | in. | +.015 on the drill |
| Mandrel OD, smallest | 2.245 | in. | WT5-102 |
| Thread size, Stub Acme | 2.25 | in. | WT5-102 |
| Threads per inch | 8 | - | Shop can cut 6 or 8 |
| Thread engagement | 2 | in. | 2.25 box less lead-in and relief |
| Pin length beyond the stack, each end | 3.25 | in. | WT5-102, same as WT-7 |
| Wash ports, number | 6 | - | WT5-102 |
| Wash port diameter | 0.562 | in. | WT5-102 |
| Wash ports on any one plane | 3 | - | Two planes, 1.50 apart, staggered 60° |
| EUE box recess, taken as full length | 2.656 | in. | 2-3/8 EUE coupling recess, API 5B. Conservative. |
| Thread relief in the box, largest | 2.305 | in. | WT5-101, WT5-105 |
| Seal bore in subs, largest | 2.098 | in. | WT5-101, WT5-105 |
| Fishing neck length, constant OD | 10 | in. | WT5-101 |

… (20 more rows in the original file)

**Sheet: Well data**

| Well data: survey, tally and depths |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Survey (gyro 1994-11-09) |   |   |   | Slotted joints (tally as run 1994-11-17) |   |   |   |   |   |   |
| MD (ft) | Inc (deg) | TVD (ft) | DLS (°/100 ft) | Item | Description | Length (ft) | Top MD (ft) | Bottom MD (ft) | Extra blind at top (ft) | Slotted length (ft) |
| 0 | 0 | 0 | 0 | 5 | Slotted, 15 lb/ft | 40.92 | 3396.76 | 3437.68 | 0 | 37.92 |
| 100 | 0.4 | 100 | 0.4 | 6 | Slotted, 15 lb/ft | 40.35 | 3437.68 | 3478.03 | 0 | 37.35 |
| 200 | 0.3 | 200 | 0.1 | 7 | Slotted, 15 lb/ft | 41.07 | 3478.03 | 3519.1 | 0 | 38.07 |
| 300 | 0.2 | 300 | 0.16 | 8 | Slotted, 15 lb/ft | 39.88 | 3519.1 | 3558.98 | 0 | 36.88 |
| 400 | 0.4 | 400 | 0.23 | 9 | Slotted, 15 lb/ft | 40.61 | 3558.98 | 3599.59 | 0 | 37.61 |
| 500 | 0.3 | 500 | 0.12 | 10 | Slotted, 15 lb/ft | 40.74 | 3599.59 | 3640.33 | 0 | 37.74 |
| 600 | 0.3 | 600 | 0.08 | 11 | Slotted, 15 lb/ft | 41.13 | 3640.33 | 3681.46 | 0 | 38.13 |
| 700 | 0.4 | 700 | 0.15 | 12 | Slotted, 15 lb/ft | 40.02 | 3681.46 | 3721.48 | 0 | 37.02 |
| 800 | 0.5 | 800 | 0.15 | 13 | Slotted, 15 lb/ft | 40.55 | 3721.48 | 3762.03 | 1.5 | 36.05 |
| 900 | 2.7 | 899.9 | 2.21 | 14 | Slotted, 15 lb/ft | 40.83 | 3762.03 | 3802.86 | 0 | 37.83 |
| 1000 | 5.7 | 999.7 | 3.75 | 15 | Slotted, 15 lb/ft | 40.96 | 3802.86 | 3843.82 | 0 | 37.96 |
| 1100 | 8.8 | 1098.9 | 3.1 | 16 | Slotted, 15 lb/ft | 40.11 | 3843.82 | 3883.93 | 0 | 37.11 |
| 1200 | 12 | 1197.2 | 3.2 |   | Total | 487.17 |   |   |   | 449.67 |
| 1300 | 14.6 | 1294.5 | 2.6 |   |   |   |   |   |   |   |
| 1400 | 18 | 1390.5 | 3.4 |   | Depths used in the calculations |   |   |   |   |   |
| 1500 | 20.8 | 1484.8 | 2.8 |   | Blank at each end of a slotted joint | 1.5 | ft (tally: 18 in.) |   |   |   |
| 1600 | 23.9 | 1577.3 | 3.1 |   | Top slot | 3398.26 | ft MD |   |   |   |
| 1700 | 27.2 | 1667.5 | 3.3 |   | Lowest slot | 3882.43 | ft MD |   |   |   |
| 1800 | 30 | 1755.3 | 2.83 |   | Equalizing depth (both cups in 18 lb/ft blank) | 3375 | ft MD, chosen, tally item 4 |   |   |   |
| 1900 | 32.9 | 1840.6 | 2.91 |   | TVD, top slot | 2968.61 | ft |   |   |   |
| 2000 | 36 | 1923 | 3.1 |   | TVD, lowest slot | 3328.35 | ft |   |   |   |
| 2100 | 38.8 | 2002.5 | 2.8 |   | TVD, equalizing depth | 2951.3 | ft |   |   |   |
| 2200 | 42.2 | 2078.5 | 3.44 |   | TVD, static fluid level | 1588.12 | ft |   |   |   |
| 2300 | 42.1 | 2152.6 | 0.61 |   |   |   |   |   |   |   |
| 2400 | 41.9 | 2226.9 | 0.63 |   | Joint 13 has three blind slot rows at its top (tally remark), taken as 18 in. of extra blank. Slotted length = joint length less 18 in. at each end. |   |   |   |   |   |
| 2500 | 42.1 | 2301.3 | 1.09 |   |   |   |   |   |   |   |
| 2600 | 42 | 2375.5 | 0.61 |   |   |   |   |   |   |   |
| 2700 | 42 | 2449.8 | 0 |   |   |   |   |   |   |   |
| 2800 | 42 | 2524.1 | 0 |   |   |   |   |   |   |   |
| 2900 | 42.2 | 2598.3 | 0.45 |   |   |   |   |   |   |   |
| 3000 | 42 | 2672.5 | 0.21 |   |   |   |   |   |   |   |
| 3100 | 42 | 2746.9 | 0.27 |   |   |   |   |   |   |   |
| 3200 | 41.9 | 2821.2 | 0.35 |   |   |   |   |   |   |   |
| 3300 | 42.1 | 2895.5 | 0.51 |   |   |   |   |   |   |   |
| 3400 | 41.8 | 2969.9 | 0.73 |   |   |   |   |   |   |   |
| 3500 | 42.1 | 3044.3 | 0.5 |   |   |   |   |   |   |   |
| 3600 | 41.9 | 3118.6 | 0.7 |   |   |   |   |   |   |   |
| 3700 | 42.2 | 3192.9 | 0.36 |   |   |   |   |   |   |   |
| 3800 | 42 | 3267.1 | 0.39 |   |   |   |   |   |   |   |
| 3900 | 42 | 3341.4 | 0.67 |   |   |   |   |   |   |   |
| 3906 | 42 | 3345.8 | 0 |   |   |   |   |   |   |   |

**Sheet: Clearance and cups**

| Clearance, cup rating and fishing neck |   |   |   |   |   |
|---|---|---|---|---|---|
| Largest rigid diameter |   |   |   |   |   |
| Maximum rigid OD allowed | 3.8745 | in. | Proven ring less 1/16 in. (DS-03 section 1) |   |   |
| Gauge ring OD, largest | 3.874 | in. | Drawing limit 3.874/3.869 |   |   |
| Margin to maximum | 0.0005 | in. | Must not be negative |   |   |
| Cup margin through the proven ring size | 0.037 | in. | Cup passes 3.90 in.; tight spot is at 3,583 ft |   |   |
| Rigid length between outer ring faces | 24.5 | in. | Compare 24 in. gauge ring, 1/16 in. larger |   |   |
| Rise of the liner wall over that length at 0.75°/100 ft | 0.0008 | in. | Highest dogleg in the liner is 0.73. Bend is not a limit. |   |   |
| Rated differential across one cup |   |   |   |   |   |
| Bulletin WC-12 Table 2 is a straight line, 3,000 psi at 0.125 in. radial clearance to 1,000 psi at 0.375 in. Formula: 3000 - 8000 x (clearance - 0.125), multiplied by the compound factor. Valid only between those two clearances. Smallest ring OD is used. |   |   |   |   |   |
| Radial clearance, slotted joints (15 lb/ft) | 0.2695 | in. |   |   |   |
| Cup rating, slotted joints | 1567.4 | psi | Compound V |   |   |
| Radial clearance, blank joints (18 lb/ft) | 0.2035 | in. |   |   |   |
| Cup rating, blank joints | 2016.2 | psi | Used only while the plug is opened |   |   |
| RATED DIFFERENTIAL OF THE TOOL | 1550 | psi | Rounded down. Marked on WT5-100 for 5 in. 15 lb/ft liner. |   |   |
| Cup stack on the mandrel |   |   |   |   |   |
| Mandrel under cup bore, least | 0.003 | in. | Bulletin: .003 to .005 under nominal bore |   |   |
| Mandrel under cup bore, most | 0.005 | in. | Mandrel 2.247/2.245 |   |   |
| Mandrel length needed | 31 | in. | Stack plus two pins |   |   |
| Longest mandrel the rack will give | 35.88 | in. | 2-1/2 in. L-80 type, one bar. Mill reorder is 5 weeks. |   |   |
| Overall tool length | 43.25 | in. |   |   |   |
| Nose depth with the lower lip 6 in. below the lowest slot | 3884.05 | ft MD |   |   |   |
| Room above the fill | 8.945 | ft | Do not tag fill: the plug pocket must stay clear |   |   |
| Fishing neck |   |   |   |   |   |
| Neck OD, largest | 3.06 | in. | Catch: 3-1/16 in. spiral grapple, takes 3.063 down to 3.031 |   |   |
| Neck OD, smallest | 3.05 | in. |   |   |   |
| Overshot OD | 3.875 | in. | 3-7/8 slim hole, Long Beach Fishing &amp; Rental. Smaller than the proven 3.937. |   |   |
| Overshot margin in the proven ring size | 0.062 | in. | The 4-1/8 and 4-5/16 overshots would not pass the spot at 3,583 ft |   |   |
| Straight neck | 10 | in. | 8 in. asked for. First larger diameter is the gauge ring. |   |   |
| O-ring fit |   |   |   |   |   |
| Seal | Bore | Groove dia. | Squeeze | Stretch | Note |
| AS568-225, mandrel nose in subs | 2.0965 | 1.8715 | 0.1906 | 0.0067 | Nose 2.090/2.087. Ring OD in groove 2.147, clears the box thread minor 2.175 |
| AS568-214, equalizing plug | 1.251 | 1.0285 | 0.1996 | 0.0452 | Plug 1.245/1.243. Ring does not cross the screw holes or side ports at assembly |
| Mean of drawing limits. Good practice: squeeze 15 to 30 percent, stretch not more than 5 percent. |   |   |   |   |   |

**Sheet: Flow and pressure**

| Flow and pressure at the chosen spacing |   |   |   |
|---|---|---|---|
| Rate and velocity |   |   |   |
| Wash rate | 3.125 | bbl/min | 2.5 bbl/min per foot, kept |
| Wash rate | 0.2924 | ft³/s |   |
| Velocity, tool bore | 21.9749 | ft/s | Limit 40 |
| Total wash port area | 1.4884 | in² |   |
| Velocity, wash ports | 28.2921 | ft/s | Limit 40 |
| Rate at which the ports reach the limit | 4.4182 | bbl/min | For later wells |
| Tubing friction at the lowest slots (brine) |   |   |   |
| Velocity in the tubing | 13.4711 | ft/s |   |
| Reynolds number | 285880 | - |   |
| Darcy friction factor | 0.0204 | - | Swamee-Jain |
| Friction, full string | 599.588 | psi | Darcy-Weisbach |
| Loss through bore and ports | 13.3649 | psi | 1.5 velocity heads each, assumed |
| Same friction by Hazen-Williams, C = 120 | 716.929 | psi | Cross-check, pessimistic |
| Pressures at the tool, lowest and top slots |   |   |   |
| Item | Lowest slot | Top slot | Formula |
| Pressure outside the tool (annulus and formation) | 769.178 | 610.173 | Static level. Lowest case, so the highest differential. |
| Brine column, psi | 1486.95 | 1326.24 | Full tubing from KB |
| Acid column, psi | 1556.11 | 1387.92 | Full tubing of acid |
| Xylene column, psi | 1244.89 | 1110.34 | Lightest fluid, never governs |
| Limit on slot pressure, psi | 2329.84 | 2078.02 | 0.70 psi/ft of TVD |
| Pump pressure at full rate, setting just taking fluid | 395.18 | 322.117 | Outside pressure + 500 + friction - brine column |
| Pump pressure at full rate, slots open | -104.82 | -177.883 | Negative means the tubing is on vacuum at surface |
| Share of the relief setting | 0.832 | 0.6781 | Not more than 85 percent |
| Slot drop still available under the relief valve if friction is as high as Hazen-Williams | 462.478 | 550.175 | psi. Compare 500 asked for. In that case a fully plugged setting lifts the valve until the slots start to open. |
| Dead-ended: both cups on blank pipe, or slots fully plugged |   |   |   |
| Every collar in the slotted section has 18 in. of blank pipe on each side, 36 in. in all. Any spacing under 36 in. fits inside it, so the pump dead-ends at each of the 11 collars (run 18: 600 to 1,900 psi). The relief valve alone then sets the pressure at the tool. |   |   |   |
| Cup differential at the relief setting, brine | 1217.77 | 1216.06 | Relief + tolerance + column - outside pressure |
| Cup differential at the relief setting, acid | 1286.93 | 1277.75 | Highest the tool can see |
| Slot pressure at the relief setting, acid | 2056.11 | 1887.92 | Relief + tolerance + column. Must not pass the limit above |
| Slot pressure gradient at the relief setting, acid | 0.6178 | 0.636 | psi/ft. Limit 0.70 |
| Highest differential the tool can see while washing | 1286.93 | psi |   |
| Highest relief setting that meets each limit |   |   |   |
| Slot pressure limit, acid | 690.103 | psi | Top slots govern |
| Slot pressure limit, brine | 751.788 | psi |   |
| Cup rating, acid | 763.067 | psi |   |
| Lowest shear of the plug, acid | 524.561 | psi | Governs |
| Highest relief setting allowed | 524.561 | psi | Chosen setting plus its tolerance must not pass this |
| If the program's relief setting were left as it is |   |   |   |
| Cup differential, brine, lowest slots | 2717.77 | psi | Against the rated differential above |
| Slot pressure gradient, brine, top slots | 1.1205 | psi/ft | Limit 0.70. Offset HT-21 fracture opened at 0.78. |

**Sheet: Spacing study**

| Spacing study: why 15 in. and not 24 in. |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row repeats the pressure calculation at another cup spacing, with the rate held at 2.5 bbl/min per foot. A spacing is accepted when the pump pressure at full rate is not more than 85 percent of the chosen relief setting, the mandrel can be cut from the bar on the rack, and the velocity is … |   |   |   |   |   |   |   |   |   |   |   |   |
| Spacing (in.) | Rate (bbl/min) | Tubing velocity (ft/s) | Friction (psi) | Pump at 500 psi slot drop (psi) | Share of relief setting | Relief needed at 85% (psi) | Cup differential at that relief, acid (psi) | Slot gradient at that relief, acid (psi/ft) | Port velocity (ft/s) | Mandrel length (in.) | Settings | Accept? |
| 12 | 2.5 | 10.7769 | 388.412 | 179.193 | 0.3772 | 210.815 | 997.748 | 0.5385 | 22.6337 | 28 | 456 | Yes |
| 13 | 2.7083 | 11.675 | 453.768 | 246.034 | 0.518 | 289.452 | 1076.38 | 0.565 | 24.5198 | 29 | 423 | Yes |
| 14 | 2.9167 | 12.573 | 524.161 | 318.03 | 0.6695 | 374.154 | 1161.09 | 0.5936 | 26.4059 | 30 | 391 | Yes |
| 15 | 3.125 | 13.4711 | 599.588 | 395.18 | 0.832 | 464.918 | 1251.85 | 0.6241 | 28.2921 | 31 | 366 | Yes |
| 16 | 3.3333 | 14.3692 | 680.048 | 477.481 | 1.0052 | 561.743 | 1348.68 | 0.6568 | 30.1782 | 32 | 344 | No |
| 17 | 3.5417 | 15.2672 | 765.538 | 564.932 | 1.1893 | 664.626 | 1451.56 | 0.6914 | 32.0644 | 33 | 323 | No |
| 18 | 3.75 | 16.1653 | 856.058 | 657.531 | 1.3843 | 773.566 | 1560.5 | 0.7281 | 33.9505 | 34 | 307 | No |
| 20 | 4.1667 | 17.9615 | 1052.18 | 858.17 | 1.8067 | 1009.61 | 1796.55 | 0.8076 | 37.7228 | 36 | 275 | No |
| 22 | 4.5833 | 19.7576 | 1268.41 | 1079.39 | 2.2724 | 1269.87 | 2056.8 | 0.8953 | 41.4951 | 38 | 251 | No |
| 24 | 5 | 21.5538 | 1504.74 | 1321.18 | 2.7814 | 1554.33 | 2341.27 | 0.9911 | 45.2673 | 40 | 230 | No |
| Reading the table |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. At 24 in. the pump needs about 1,300 psi. The relief valve would have to sit near 1,550 psi. Dead-ended on blank pipe, that puts about 2,340 psi across cups rated 1,550 psi and 0.99 psi/ft on the top slots, against a limit of 0.70. The 40 in. mandrel also cannot be cut from the sour-service bar … |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. At 18 in. the relief valve would have to sit near 775 psi. That breaks the 0.70 psi/ft limit at the top slots with acid in the string, and the cup differential passes the cup rating, so no shear screw could part between the two. |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. 15 in. is the largest whole inch that works with one relief setting for acid and brine. 16 in. would need a second, higher setting for the brine (about 565 psi) to save about 6 percent of the settings. It was not taken: one setting is safer in the field, and it leaves room if the tubing is … |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Strength**

| Strength: overpull, end load and make-up |   |   |   |   |   |
|---|---|---|---|---|---|
| Loads |   |   |   |   |   |
| Pipe body area, 2-3/8 in. 4.7 lb/ft | 1.3042 | in² |   |   |   |
| Pipe body yield | 71732.8 | lb | J-55 minimum |   |   |
| RATED OVERPULL, applied at the tool | 57386.2 | lb | 80 percent of pipe body yield (DS-03) |   |   |
| Pressure end load at rated differential | 23654 | lb | Full liner bore area, conservative |   |   |
| Combined load | 81040.2 | lb |   |   |   |
| Stub Acme 2.250-8, class 2G: limits (ASME B1.8 formulas) |   |   |   |   |   |
| Allowance on pitch diameter | 0.012 | in. | External thread only |   |   |
| Pitch diameter tolerance | 0.0196 | in. | Class 2G |   |   |
| Pin pitch diameter, max / min | 2.201 / 2.181 | in. |   |   |   |
| Pin root diameter, max | 2.163 | in. |   |   |   |
| Pin root diameter, min | 2.1434 | in. | Used for the section |   |   |
| Box pitch diameter, min / max | 2.213 / 2.232 | in. |   |   |   |
| Box root diameter, max | 2.2821 | in. | Used for the section |   |   |
| Box crest (minor) diameter, min / max | 2.175 / 2.181 | in. |   |   |   |
| Yield factors at every section in the load path |   |   |   |   |   |
| Section | Net area (in²) | Yield load (lb) | Factor, overpull | Factor, combined | Section used |
| Top sub, EUE box | 1.7657 | 141256 | 2.4615 | 1.743 | 3.050 OD less 2.656 recess |
| Top sub, fishing neck | 5.3529 | 428235 | 7.4623 | 5.2842 | 3.050 x 1.577 |
| Top sub, thread box | 3.1333 | 250666 | 4.3681 | 3.0931 | 3.050 OD less thread relief or root |
| Mandrel, thread root (last engaged thread) | 1.655 | 132400 | 2.3072 | 1.6338 | Least pin root x 1.577 |
| Mandrel, plain body | 2.0052 | 160416 | 2.7954 | 1.9795 | 2.245 x 1.577 |
| Mandrel, at one plane of wash ports | 1.4278 | 114223 | 1.9904 | 1.4095 | Body less 3 ports and their .06 edge radii |
| Bottom sub, thread box | 3.1333 | 250666 | 4.3681 | 3.0931 | 3.050 OD less thread relief or root |
| Bottom sub, side ports | 3.8276 | 306204 | 5.3358 | 3.7784 | Pressure end load only in service |
| Lowest factor, overpull alone | 1.9904 | - | Not less than 1.50 |   |   |
| Lowest factor, overpull with end load | 1.4095 | - | Not less than 1.25 |   |   |
| All six ports on one plane, as on WT-7: factor, overpull alone | 1.2113 | - | Fails 1.50. This is why the ports are on two planes. |   |   |
| Thread shear area, pin | 6.7337 | in² | Half the engaged length |   |   |
| Thread shear factor, combined load | 3.8355 | - |   |   |   |
| Make-up of the two mandrel threads |   |   |   |   |   |
| Make-up torque, highest | 500 | ft-lb | Range on WT5-100: 450 to 500. Do not use the WT-7 figure of 1,800. |   |   |
| Stack preload at 500 ft-lb, friction 0.06 | 35724.3 | lb | Screw-thread torque formula, thread plus face |   |   |
| Stack preload at 500 ft-lb, friction 0.08 (normal dope) | 27610.8 | lb | Screw-thread torque formula, thread plus face |   |   |
| Stack preload at 500 ft-lb, friction 0.10 | 22500.6 | lb | Screw-thread torque formula, thread plus face |   |   |
| Load on the cup core: highest preload plus rated pressure | 53215.3 | lb | Limit 60,000 lb (bulletin WC-12) |   |   |
| Preload left against the wash end load, normal dope | 7971.39 | lb | Positive: the stack stays shut while washing |   |   |
| Sleeve net area at the windows | 1.0296 | in² | 2.875 x 2.310, six .75 windows |   |   |
| Sleeve factor at highest preload | 1.8733 | - | A519 1026, 65 ksi |   |   |
| Hook load in this well |   |   |   |   |   |
| String weight at the lowest slots, in brine | 13586.2 | lb | Weight along the hole, no drag |   |   |
| Highest hook load | 57386.2 | lb | 80 percent of J-55 yield at the top joint |   |   |
| Pull then left at the tool | 43800.1 | lb | Less drag. The top joint reaches its limit before the tool does. |   |   |

**Sheet: Equalizing plug**

| Equalizing plug: shear range and opening pressure |   |   |   |   |   |
|---|---|---|---|---|---|
| The plug sits in the bottom sub below the lower cup. Pressure inside the tool pushes it down against three brass screws. When they part, it drops into a closed pocket and uncovers four side ports. Fluid above the lower cup can then pass through the wash ports, down the bore and out below the cup. … |   |   |   |   |   |
| Shear range, full batch scatter both ways |   |   |   |   |   |
| Seal area, smallest bore | 1.2272 | in² |   |   |   |
| Seal area, largest bore | 1.2311 | in² |   |   |   |
| Nominal shear differential | 1430.1 | psi |   |   |   |
| Lowest shear differential | 1311.49 | psi | Minus 8 percent, largest bore, no seal friction |   |   |
| Highest shear differential | 1544.51 | psi | Plus 8 percent, smallest bore |   |   |
| Highest differential while washing | 1286.93 | psi | Relief valve at its setting, acid in the string |   |   |
| Margin: lowest shear over washing | 24.5612 | psi | Must be positive. Seal friction adds to it. |   |   |
| Margin: rated differential over highest shear | 5.4891 | psi | Must be positive |   |   |
| Highest opening differential with seal friction | 1593.4 | psi | Seal friction could carry the plug slightly over the 15 lb/ft rating |   |   |
| Cup rating where the plug is opened | 2016.2 | psi | 18 lb/ft blank joints. This is why the plug is opened there. |   |   |
| Other screw choices looked at (nominal psi) |   |   |   |   |   |
| Screw and number | Seal bore (in.) | Nominal | Lowest | Highest | Fits between washing and rating? |
| 1/4-20, 2 screws | 1.25 | 953.402 | 877.13 | 1029.67 | No |
| 1/4-20, 3 screws | 1.25 | 1430.1 | 1315.69 | 1544.51 | Yes |
| 5/16-18, 2 screws | 1.25 | 1613.45 | 1484.37 | 1742.53 | No |
| 1/4-20, 3 screws | 1.375 | 1181.9 | 1087.35 | 1276.46 | No |
| 1/4-20, 4 screws | 1.375 | 1575.87 | 1449.8 | 1701.94 | No |
| 5/16-18, 2 screws | 1.375 | 1333.43 | 1226.75 | 1440.1 | No |
| 1/4-20, 4 screws | 1.5 | 1324.17 | 1218.24 | 1430.1 | No |
| 5/16-18, 2 screws | 1.5 | 1120.45 | 1030.81 | 1210.09 | No |
| Surface pressure to open the plug, tool at the equalizing depth, brine in the string |   |   |   |   |   |
| Shoot the annulus level first. The level may have come up during the wash, and then more surface pressure is needed. Never pass the last column. |   |   |   |   |   |
| Annulus fluid level (ft MD) | Outside pressure (psi) | Plug opens from (psi) | Plug open by (psi) | Set relief for this step (psi) | Highest surface pressure, cups in blank joints (psi) |
| 1612 | 602.524 | 595.514 | 877.423 | 900 | 1284.02 |
| 1200 | 775.312 | 768.302 | 1050.21 | 1100 | 1456.81 |
| 800 | 950.875 | 943.865 | 1225.77 | 1250 | 1632.37 |
| 400 | 1127.67 | 1120.66 | 1402.57 | 1450 | 1809.17 |
| 0 | 1304.47 | 1297.46 | 1579.37 | 1600 | 1985.97 |
| Is the opening large enough to stop swabbing? |   |   |   |   |   |
| Side port area | 1.2272 | in² |   |   |   |
| Seal bore area | 1.2272 | in² | Smallest passage |   |   |
| Pulling speed in the liner | 90 | ft/min | Highest allowed |   |   |
| Flow through the tool | 0.1496 | ft³/s | All fluid above the lower cup |   |   |
| Velocity in the smallest passage | 17.5528 | ft/s |   |   |   |
| Pressure drop across the tool while pulling | 6.4172 | psi | 3 velocity heads in all, assumed |   |   |
| Share of the column above the tool | 0.0107 | - | Small, so the well is not lifted |   |   |

**Sheet: Wash time**

| Settings, wash time and brine |   |   |   |
|---|---|---|---|
| Per joint |   |   |   |
| Tally item | Slotted length (ft) | Settings |   |
| 5 | 37.92 | 31 |   |
| 6 | 37.35 | 30 |   |
| 7 | 38.07 | 31 |   |
| 8 | 36.88 | 30 |   |
| 9 | 37.61 | 31 |   |
| 10 | 37.74 | 31 |   |
| 11 | 38.13 | 31 |   |
| 12 | 37.02 | 30 |   |
| 13 | 36.05 | 29 |   |
| 14 | 37.83 | 31 |   |
| 15 | 37.96 | 31 |   |
| 16 | 37.11 | 30 |   |
| Settings, all joints | 366 | - | Blank pipe at collars skipped |
| Time |   |   |   |
| Pumping time on the slots | 12.2 | h | Two minutes per setting |
| Bypass, pick up and re-set, each | 15 | s | Assumed |
| Tubing connections to break | 16 | - | 31 ft joints |
| Time per connection | 5 | min | Assumed |
| Total wash time | 15.0583 | h |   |
| Pumping hours allowed per day | 12 | h | 07:00 to 19:00 |
| Pumping days for the wash | 2 | - | Run in and soak on August 31, acid and wash on September 1, finish and equalize on September 2 |
| Total wash time at 24 in., for comparison | 9.9583 | h | Would fit one day, but the pressure does not allow it |
| Brine |   |   |   |
| Brine pumped on the slots | 2287.5 | bbl | Program allows about 2,500 bbl. Volume per foot does not change with spacing. |

**Sheet: Materials**

| Materials, compounds and bar use |   |   |   |   |   |
|---|---|---|---|---|---|
| Is the well sour? |   |   |   |   |   |
| Pressure at the lowest slots, absolute | 783.878 | psia | Static |   |   |
| Hydrogen sulfide partial pressure | 0.5017 | psia | 640 ppmv in the gas |   |   |
| Sour service threshold (NACE MR0175) | 0.05 | psia |   |   |   |
| Result | SOUR |   | Steel 22 HRC maximum. The acid also makes hydrogen sulfide from the iron sulfide in the solids (31 percent by weight). |   |   |
| The WT-7 mandrel that broke on run 24 was 4140 at 28-32 HRC, after two days in this service. A flat break with no stretch at a thread root is what sulfide stress cracking looks like. The same bar would fail the same way, so no 28-32 HRC bar and no 17-4 H900 is used in the WT-5. |   |   |   |   |   |
| Choice and reason |   |   |   |   |   |
| Part | Material | Yield / hardness | Rack | Xylene, acid, H2S | Reason |
| Top sub, mandrel, gauge rings, bottom sub | 4140, L-80 type, quenched and double tempered | 80 ksi min / 18-22 HRC | A3, heats M22816 and M22790 | Suitable with inhibited acid | Meets 22 HRC. Yield factors hold at 80 ksi. |
| Spacer sleeve | A519 1026 DOM, stress relieved | 65 ksi min / 92 HRB | B3, heat T3306 | Suitable | Not in the pull path. Saves L-80 bar. Certificate must show stress relief at 1,100 °F or more; if not, cut the sleeve from the 22 in. left of the 3-1/4 in. L-80 bar. |
| Equalizing plug | 316 stainless, annealed | 30 ksi min / 85 HRB | B1, heat S7590 | Suitable | Must not rust fast in its bore. Lightly loaded. |
| Set and lock screws | 316 stainless | - | Stock | Suitable | Black alloy set screws are 45-53 HRC and would crack. |
| Shear screws | Brass, batch SS-31 | 585 lb ± 8% | Stock, 24 | Limited | Only tested batches we hold are brass. Screws sit below the plug seal, behind lock screws and grease, out of the acid. New screws every run. |
| Wash cups | Fluorocarbon, WC-5-15-V | Factor 0.85 | Buy, 6 working days | Good | See below. |
| O-rings 225 and 214 | Fluorocarbon 75A | 75A | Stock, 14 and 20 | Good | Same reason as the cups. |
| Cup compound |   |   |   |   |   |
| Compound | Factor | Delivery | Price each | Xylene | Decision |
| N, nitrile | 1 | Stock | 94 | Swells badly | No. Runs 22 and 24: soft and oversize after the xylene soak. 131 °F is far below its 250 °F limit, so heat was not the cause. |
| U, polyurethane | 1.15 | Stock | 118 | Swells; acid attacks it | No. Better wear, but it would fail in the overnight soak and in hot acid. |
| H, hydrogenated nitrile | 1 | 10 working days | 236 | Swells | No. Better heat and H2S life only. Arrives about August 27, too late to test. |
| V, fluorocarbon | 0.85 | 6 working days | 412 | Good | Yes. Ordered August 13, due about August 21. Acid inhibitor must not be a strong amine type; ask Mr. Kim for its data sheet. |
| Bar needed for one tool (.12 per saw cut, .06 per faced end) |   |   |   |   |   |
| Bar | Rack length (in.) | Parts | Length used (in.) | Left over (in.) | Remark |
| 2-1/2 in. L-80 type | 36 | Mandrel | 31.24 | 4.76 | The only bar of this size. No second chance on the mandrel until the mill delivers (5 weeks). |
| 3-1/4 in. L-80 type | 42 | Top sub, bottom sub | 19.23 | 22.77 | Leaves enough for one more top and bottom sub. |
| 4 in. L-80 type | 24 | 2 gauge rings | 3.48 | 20.52 | Leaves enough for spare rings. |
| 3 x 2-1/4 in. 1026 tube | 60 | Spacer sleeve | 15.24 | 44.76 |   |
| 1-1/2 in. 316 round | 30 | Equalizing plug, 1 + 1 spare | 3.48 | 26.52 |   |

## WT-5\_drawings\_RevA.dxf

[Open the file](output/WT-5_drawings_RevA.dxf) · CAD drawing (DXF), 583 KB

```
Drawing with 1,070 objects on the layers 0, Defpoints, OUTLINE, THIN, HIDDEN, CENTER, HATCH, DIM, TEXT, BORDER, RUBBER
Text in the drawing:
FIGUEROA LINER SERVICE, INC.
WILMINGTON, LOS ANGELES, CALIFORNIA
TITLE
WT-5 LINER WASH TOOL, ASSEMBLY
MATERIAL
SEE PARTS LIST
DRAWING NO.
WT5-100
REV
A
SHEET
1 OF 7
DRAWN                        2026-08-13
ENGR APPR                        DATE
SCALE  1:3
SIZE B
REV
A
CHANGE
FIRST ISSUE. DEVELOPED FROM WT-7 REV C
DATE
2026-08-13
UNLESS NOTED: DIMENSIONS IN INCHES
.XX  ± .015     .XXX  ± .005
ANGLES ± 1°
MACHINED FINISH 125 µin Ra
BREAK SHARP EDGES .015 MAX
INSIDE CORNERS R .06 MIN
THIRD ANGLE PROJECTION
NOTES
1. FOR 5 IN. 15 LB/FT LINER (4.408 ID). PASSES 18 LB/FT BLANKS (4.276 ID). 2-3/8 EUE 8RD BOX UP.
2. RATED DIFFERENTIAL ACROSS CUPS 1,550 PSI IN 5 IN. 15 LB/FT PIPE. RATED OVERPULL AT TOOL 57,000 LB.
3. WASH RATE 3.1 BBL/MIN (2.5 PER FT OF SPACING). RELIEF VALVE 475 ± 25 PSI WHILE WASHING.
4. LARGEST RIGID OD 3.874. RUN ONLY WHERE A 3.937 GAUGE RING HAS PASSED.
5. CUPS FACE EACH OTHER, LIPS ON THE SPACER SLEEVE. CHECK BEFORE MAKE-UP.
6. GAUGE RINGS: SQUARE FACE TO THE CUP, CHAMFER AWAY FROM THE CUP.
7. SOUR SERVICE. 4140 PARTS 22 HRC MAX. NO 28-32 HRC BAR, NO BLACK ALLOY SCREWS, NO WELDING.
8. ITEMS 9 AND 10 ARE NEW FOR EVERY RUN.
9. MAKE UP TO 450-500 FT-LB, NOT THE WT-7 TORQUE. PROCEDURE AND TESTS: SHEET 2.
10. FISHING: 3-7/8 SLIM HOLE OVERSHOT, 3-1/16 SPIRAL GRAPPLE, ON THE 3.060 TOP SUB.
ITEM
PART NO.
QTY
DESCRIPTION
MATERIAL
SOURCE
1
WT5-101
1
TOP SUB
4140 L-80 TYPE, 18-22 HRC
MAKE 1
2
WT5-102
1
MANDREL
4140 L-80 TYPE, 18-22 HRC
MAKE 1
3
WT5-103
2
GAUGE RING, 3.874 OD
4140 L-80 TYPE, 18-22 HRC
MAKE 2
4
WC-5-15-V
2
WASH CUP, 4.530 OD, 2.250 BORE
FLUOROCARBON 80A ON STEEL CORE, CORE 22 HRC MAX
BUY 4 (2 SPARE)
5
WT5-104
1
SPACER SLEEVE, 15.00 LONG
A519 1026 DOM, STRESS RELIEVED, 92 HRB
MAKE 1
6
WT5-105
1
BOTTOM SUB
4140 L-80 TYPE, 18-22 HRC
MAKE 1
7
WT5-106
1
EQUALIZING PLUG
316 STAINLESS, ANNEALED
MAKE 2 (1 SPARE)
8
AS568-225
2
O-RING, MANDREL NOSE
FLUOROCARBON 75A
STOCK
9
AS568-214
1
O-RING, PLUG
FLUOROCARBON 75A
STOCK
10
1/4-20 x 1/2
3
SHEAR SCREW, GROOVED
BRASS, BATCH SS-31 ONLY, 585 LB ± 8%
STOCK
11
1/4-20 x 1/4
4
SET SCREW, CUP PT (1 SLEEVE, 3 LOCK)
316 STAINLESS
STOCK
PUMP END (UP)
BOTTOM (DOWN)
1
8
3
4
11
5
2
4
3
8
9
10
11
6
7
4 SIDE PORTS, OPEN
AFTER PLUG SHEARS
FIGUEROA LINER SERVICE, INC.
WILMINGTON, LOS ANGELES, CALIFORNIA
TITLE
WT-5 EQUALIZING PLUG, MAKE-UP AND TEST
MATERIAL
SEE PARTS LIST, SHEET 1
DRAWING NO.
WT5-100
REV
A
SHEET
2 OF 7
DRAWN                        2026-08-13
ENGR APPR                        DATE
SCALE  1:1.5
SIZE B
REV
A
CHANGE
FIRST ISSUE. DEVELOPED FROM WT-7 REV C
DATE
2026-08-13
UNLESS NOTED: DIMENSIONS IN INCHES
.XX  ± .015     .XXX  ± .005
ANGLES ± 1°
MACHINED FINISH 125 µin Ra
BREAK SHARP EDGES .015 MAX
INSIDE CORNERS R .06 MIN
THIRD ANGLE PROJECTION
AS RUN: PLUG HELD BY 3 SHEAR SCREWS
8
11
10
9
7
PACK POCKET WITH GREASE
AFTER SHEAR: SIDE PORTS OPEN, PLUG HELD IN POCKET
FLOW OUT BELOW LOWER CUP, 4 PORTS
SCREW TIPS STAY
IN PLUG GROOVE
VENT Ø.375
MAKE-UP
1. CHECK EVERY 4140 PART WITH THE ROCKWELL TESTER. REJECT OVER 22 HRC. WRITE DOWN PART, HEAT NO. AND READING.
2. PLUG: PACK POCKET WITH GREASE. GREASE BORE AND ITEM 9. PUSH PLUG IN FROM THE THREAD END UNTIL ITS TOP IS 3.70 FROM THE SUB FACE.
3. SHEAR SCREWS: THE SCREW GROOVE MUST SIT ON THE Ø1.250 BORE LINE. MEASURE EACH SCREW: A = GROOVE CENTER TO OUTER END.
    RUN THE SCREW IN UNTIL ITS OUTER END IS (.90 - A) BELOW THE SUB OD, ± .02. HOLD IT THERE AND LOCK WITH ITEM 11. CHECK DEPTH AGAIN.
    TIP MUST CLEAR THE BOTTOM OF THE PLUG GROOVE. DRESS THE TIP IF IT DOES NOT. FILL THE REST OF EACH HOLE WITH GREASE.
4. FIT ITEM 8 BOTH ENDS OF MANDREL. DOPE THREADS, API MODIFIED. RUN BOTTOM SUB ON BY HAND UNTIL THE NOSE BOTTOMS, BACK OFF ONE TURN (.12).
5. STACK FROM THE TOP END: RING (CHAMFER DOWN), CUP (LIP UP), SLEEVE (SET SCREW END UP), CUP (LIP DOWN), RING (CHAMFER UP).
    OIL MANDREL AND CUP BORES. THREAD MUST PASS THE CUPS WITHOUT FORCE.
6. TURN SLEEVE UNTIL THE SET SCREW HOLE IS OVER THE MANDREL SPOT. SET ITEM 11 SNUG, BELOW FLUSH, AND STAKE. ALL 6 PORTS MUST SHOW IN THE WINDOWS.
7. MAKE UP TOP SUB TO 450-500 FT-LB. GRIP TOP SUB ONLY ON THE LAST 1.50 AT THE THREAD END, BOTTOM SUB ONLY ON THE FIRST 3.00. NO TONGS ELSEWHERE.
8. .003 FEELER MUST NOT ENTER AT EITHER SUB FACE. OVERALL 43.25 ± .10.  1.500 DIA x 48 DRIFT ROD MUST DROP 37.8 FROM THE TOP FACE.
9. MAKING UP TUBING: HOLD BACK-UP ON THE TOP SUB. DO NOT PASS TUBING TORQUE THROUGH THE TOOL. DO NOT ROTATE THE STRING IN THE WELL.
TESTS, IN THE 5 IN. 15 LB TEST JOINT, WATER
A. PROOF: LEAVE OUT ITEM 10. FIT 3 ITEM 11 SCREWS WITH .12 OF EACH IN THE PLUG GROOVE, LOCKED BY 3 MORE BEHIND. 1,550 PSI, 10 MIN, NO LEAK.
B. OPENING: FIT 3 NEW ITEM 10. RAISE PRESSURE SLOWLY UNTIL THE PLUG OPENS. RECORD THE PRESSURE. ACCEPT 1,310 TO 1,595 PSI. STOP AT 1,595.
    OUTSIDE THAT RANGE: DO NOT SHIP. CHECK GROOVE POSITION, THEN REPEAT. PLUG MUST BE ON THE POCKET FLOOR AND ALL 4 PORTS CLEAR.
C. REDRESS: NEW ITEMS 9 AND 10, FRESH GREASE. LEAK TEST 500 PSI, 10 MIN. DO NOT GO HIGHER, OR THE SCREWS FOR THE WELL ARE USED UP.
D. CUPS AFTER TEST AND AFTER EACH RUN: REPLACE IF A LIP IS TORN, OR OD IS UNDER 4.47 OR OVER 4.59.
OPENING THE PLUG IN THE WELL
1. BOTH CUPS IN THE 18 LB/FT BLANK JOINTS (HT-23: TOOL AT 3,375 FT). NEVER ACROSS SLOTS OR IN 15 LB/FT PIPE.
2. SHOOT THE ANNULUS LEVEL. WITH BRINE IN THE STRING THE PLUG OPENS AT SURFACE PRESSURE:
        LEVEL 1,612 FT: 595 TO 880 PSI.  800 FT: 945 TO 1,230 PSI.  AT SURFACE: 1,295 TO 1,580 PSI.
3. RAISE THE RELIEF VALVE JUST ABOVE THE HIGHER FIGURE (900 PSI AT STATIC LEVEL). PUMP SLOWLY.
    PRESSURE DROPS SHARPLY WHEN THE PLUG OPENS. STOP THE PUMP. CONFIRM LOW PRESSURE AT 1 BBL/MIN.
4. PULL NOT FASTER THAN 90 FT/MIN IN THE LINER.
FIGUEROA LINER SERVICE, INC.
WILMINGTON, LOS ANGELES, CALIFORNIA
TITLE
TOP SUB
MATERIAL
4140, L-80 TYPE, Q AND DOUBLE TEMPERED, 18-22 HRC, 80 KSI MIN YIELD
DRAWING NO.
WT5-101
REV
A
SHEET
3 OF 7
DRAWN                        2026-08-13
ENGR APPR                        DATE
SCALE  1:1.1
SIZE B
REV
A
CHANGE
FIRST ISSUE. DEVELOPED FROM WT-7 REV C
DATE
2026-08-13
UNLESS NOTED: DIMENSIONS IN INCHES
.XX  ± .015     .XXX  ± .005
ANGLES ± 1°
MACHINED FINISH 125 µin Ra
BREAK SHARP EDGES .015 MAX
INSIDE CORNERS R .06 MIN
THIRD ANGLE PROJECTION
NOTES
1. GAUGE EUE THREAD TO API 5B. COAT THREADS BEFORE STORAGE.
2. WHOLE OD IS THE FISHING NECK. ONE DIAMETER, NO STEP, GROOVE OR UNDERCUT.
3. STAMP PART NO., REV AND HEAT NO. WITH ROUND-NOSE STAMPS ON THE LAST 1.50 AT THE THREAD
    END ONLY. NO STAMPING OR TONG MARKS ON THE TOP 8.50.
4. SEAL BORE TO RUN TRUE TO THREAD WITHIN .005 TIR.
5. SEAL BORE AND LEAD-IN FREE OF BURRS. THE O-RING PASSES OVER THEM.
6. SOUR SERVICE: FINISHED PART 22 HRC MAX. NO WELDING, NO COLD STRAIGHTENING.
7. CUT FROM 3-1/4 BAR, RACK A3, HEAT M22816. NOT FROM THE 28-32 HRC BAR ON RACK A1.
2-3/8 EUE 8RD BOX
API 5B
30° TAPER,
NO STEP
Ø1.562 +.015/-.000 THRU
1-9/16 DRILL
Ø2.095/2.098 SEAL BORE
32 µin Ra
LEAD-IN 20° x .04 DEEP,
32 µin Ra
THREAD RELIEF
Ø2.295/2.305 x .19 WIDE, R .06
2.250-8 STUB ACME-2G BOX
LEAD-IN 30° x .06
THREAD LIMITS, 2.250-8 STUB ACME-2G
FORM
29°, .125 PITCH, INTERNAL
MAJOR Ø
2.262 MIN, 2.282 MAX
PITCH Ø
2.213 / 2.232
MINOR Ø
2.175 / 2.181
FIGUEROA LINER SERVICE, INC.
WILMINGTON, LOS ANGELES, CALIFORNIA
TITLE
MANDREL
MATERIAL
4140, L-80 TYPE, Q AND DOUBLE TEMPERED, 18-22 HRC, 80 KSI MIN YIELD
DRAWING NO.
WT5-102
REV
A
SHEET
4 OF 7
DRAWN                        2026-08-13
ENGR APPR                        DATE
SCALE  1:2.25
SIZE B
REV
A
CHANGE
FIRST ISSUE. DEVELOPED FROM WT-7 REV C
DATE
2026-08-13
UNLESS NOTED: DIMENSIONS IN INCHES
.XX  ± .015     .XXX  ± .005
ANGLES ± 1°
MACHINED FINISH 125 µin Ra
BREAK SHARP EDGES .015 MAX
INSIDE CORNERS R .06 MIN
THIRD ANGLE PROJECTION
NOTES
1. ONE BAR ON THE RACK (2-1/2 x 36, RACK A3, HEAT M22816). MILL REORDER IS 5 WEEKS. DRILL THE BORE FIRST,
    THEN TURN THE OD TRUE TO THE BORE. WALL VARIATION .030 MAX.
2. Ø2.247/2.245 TO BE STRAIGHT WITHIN .010 OVER FULL LENGTH. NO COLD STRAIGHTENING.
3. THREAD MAJOR Ø 2.247/2.244 TO PASS THE CUP BORE (2.250 MIN). THREAD RUNS OUT UNDER THE GAUGE RING.
    RUN OUT GRADUALLY. NO UNDERCUT AND NO TOOL MARK AT THE LAST THREAD: THIS IS WHERE THE WT-7 BROKE.
4. DO NOT PUT ALL 6 PORTS ON ONE PLANE. 3 ON A, 3 ON B, TURNED 60°.
5. SPOT IS IN LINE WITH ONE PORT OF PLANE A AND ON THE SIDE OF PLANE A.
6. STAMP PART NO., REV AND HEAT NO. ON UPPER END FACE.
7. SOUR SERVICE: FINISHED PART 22 HRC MAX. NO WELDING.
2.250-8 STUB ACME-2G PIN
BOTH ENDS
SPOT Ø.25 x .06 DEEP, 1 PLACE
FOR ITEM 11 SET SCREW
6X Ø.562 THRU ONE WALL, 3 ON A, 3 ON B
EDGES R .06 OUTSIDE, .03 INSIDE
Ø2.247/2.245, 32 µin Ra
BETWEEN THREADS
A
B
SECTION A-A
SECTION B-B
PORTS 120° APART ON EACH PLANE
GROOVE Ø1.873/1.870, AS568-225
32 µin Ra, CORNERS R .015 MAX
Ø2.090/2.087, 32 µin Ra
.05 x 30°
DETAIL, NOSE AND O-RING GROOVE, BOTH ENDS
ENLARGED 3.2X, NOT FULL SIZE IN THE DXF
THREAD LIMITS, 2.250-8 STUB ACME-2G
FORM
29°, .125 PITCH, EXTERNAL
MAJOR Ø
2.247 / 2.244 (PASSES CUP BORE)
PITCH Ø
2.200 / 2.181
MINOR Ø
2.163 / 2.143
FIGUEROA LINER SERVICE, INC.
WILMINGTON, LOS ANGELES, CALIFORNIA
TITLE
GAUGE RING AND EQUALIZING PLUG
MATERIAL
SEE EACH PART
DRAWING NO.
WT5-103/106
REV
A
SHEET
5 OF 7
DRAWN                        2026-08-13
ENGR APPR                        DATE
SCALE  1.5:1
SIZE B
REV
A
CHANGE
FIRST ISSUE. DEVELOPED FROM WT-7 REV C
DATE
2026-08-13
UNLESS NOTED: DIMENSIONS IN INCHES
.XX  ± .015     .XXX  ± .005
ANGLES ± 1°
MACHINED FINISH 125 µin Ra
BREAK SHARP EDGES .015 MAX
INSIDE CORNERS R .06 MIN
THIRD ANGLE PROJECTION
NOTES
1. GAUGE RING: 4140 L-80 TYPE, Q AND DOUBLE TEMPERED, 18-22 HRC,
    80 KSI MIN YIELD. 4 IN. BAR, RACK A3, HEAT M22790.
2. RING OD IS THE BACK-UP DIAMETER FOR THE CUP AND THE LARGEST RIGID OD
    OF THE TOOL. 3.874 IS NOT TO BE EXCEEDED.
3. CUP SIDE OF RING: SQUARE, EDGE BREAK .010 MAX. NO CHAMFER.
4. STAMP PART NO. AND REV ON RING OD BEHIND THE CHAMFER. NO RAISED METAL.
5. SOUR SERVICE: RING 22 HRC MAX. NO WELDING.
6. PLUG: 316 STAINLESS, ANNEALED, 30 KSI MIN YIELD, 85 HRB (95 MAX).
    1-1/2 BAR, RACK B1, HEAT S7590. MAKE 2 (1 SPARE).
7. PLUG SHEAR GROOVE: KEEP BOTH OUTER CORNERS SHARP. DEBURR ONLY.
8. PLUG MUST SLIDE THROUGH THE WT5-105 BORE BY HAND, WITHOUT O-RING.
    O-RING END GOES UP, TOWARD THE THREAD.
WT5-103  GAUGE RING   (2 REQD)
WT5-106  EQUALIZING PLUG
.25 x 45°
THIS END ONLY
CUP SIDE,
SQUARE FACE
GROOVE Ø1.030/1.027, AS568-214
32 µin Ra, CORNERS R .015 MAX
SHEAR GROOVE Ø.680/.670
OUTER CORNERS SHARP
.05 x 45°
.05 x 30°
FIGUEROA LINER SERVICE, INC.
WILMINGTON, LOS ANGELES, CALIFORNIA
TITLE
SPACER SLEEVE
MATERIAL
A519 1026 DOM TUBE, STRESS RELIEVED, 65 KSI MIN YIELD, 92 HRB (22 HRC MAX)
DRAWING NO.
WT5-104
REV
A
SHEET
6 OF 7
DRAWN                        2026-08-13
ENGR APPR                        DATE
SCALE  1:1.45
SIZE B
REV
A
CHANGE
FIRST ISSUE. DEVELOPED FROM WT-7 REV C
DATE
2026-08-13
UNLESS NOTED: DIMENSIONS IN INCHES
.XX  ± .015     .XXX  ± .005
ANGLES ± 1°
MACHINED FINISH 125 µin Ra
BREAK SHARP EDGES .015 MAX
INSIDE CORNERS R .06 MIN
THIRD ANGLE PROJECTION
NOTES
1. SLEEVE LENGTH SETS THE CUP SPACING AND SO THE PUMP RATE. DO NOT CHANGE IT.
2. END FACES SQUARE TO BORE WITHIN .005. SLEEVE BEARS ON THE CUP CORES.
3. SET SCREW HOLE IS IN LINE WITH THE CENTER OF ONE WINDOW. CLEAR THE BORE OF BURRS.
4. STAMP PART NO. AND REV ON OD NEAR ONE END.
5. CUT FROM 3 OD x 2-1/4 ID TUBE, RACK B3, HEAT T3306. CERTIFICATE MUST SHOW STRESS RELIEF AT
    1,100 °F OR MORE. IF IT DOES NOT, MAKE THE SLEEVE FROM THE 3-1/4 L-80 TYPE BAR LEFT OVER,
    RACK A3 (18-22 HRC, 80 KSI MIN YIELD).
6. SOUR SERVICE: NO WELDING.
1/4-20 UNC-2B THRU ONE WALL, FOR ITEM 11
6X WINDOW .75 x 4.00, EQ SP
CORNER R .25
SECTION AT WINDOWS
60° TYP
FIGUEROA LINER SERVICE, INC.
WILMINGTON, LOS ANGELES, CALIFORNIA
TITLE
BOTTOM SUB
MATERIAL

… (the rest is in the original file)
```

## WT-5\_drawings\_RevA.pdf

[Open the file](output/WT-5_drawings_RevA.pdf) · PDF, 2.3 MB

```
--- page 1 of 7 ---
FIGUEROA LINER SERVICE, INC.
WILMINGTON, LOS ANGELES, CALIFORNIA
TITLE
WT-5 LINER WASH TOOL, ASSEMBLY
MATERIAL
SEE PARTS LIST
DRAWING NO.
WT5-100
REV
A
SHEET
1 OF 7
DRAWN                        2026-08-13
ENGR APPR                        DATE
SCALE  1:3
SIZE B
REV
A
CHANGE
FIRST ISSUE. DEVELOPED FROM WT-7 REV C
DATE
2026-08-13
UNLESS NOTED: DIMENSIONS IN INCHES
.XX  ± .015     .XXX  ± .005
ANGLES ± 1°
MACHINED FINISH 125 µin Ra
BREAK SHARP EDGES .015 MAX
INSIDE CORNERS R .06 MIN
THIRD ANGLE PROJECTION
NOTES
1. FOR 5 IN. 15 LB/FT LINER (4.408 ID). PASSES 18 LB/FT BLANKS (4.276 ID). 2-3/8 EUE 8RD BOX UP.
2. RATED DIFFERENTIAL ACROSS CUPS 1,550 PSI IN 5 IN. 15 LB/FT PIPE. RATED OVERPULL AT TOOL 57,000 LB.
3. WASH RATE 3.1 BBL/MIN (2.5 PER FT OF SPACING). RELIEF VALVE 475 ± 25 PSI WHILE WASHING.
4. LARGEST RIGID OD 3.874. RUN ONLY WHERE A 3.937 GAUGE RING HAS PASSED.
5. CUPS FACE EACH OTHER, LIPS ON THE SPACER SLEEVE. CHECK BEFORE MAKE-UP.
6. GAUGE RINGS: SQUARE FACE TO THE CUP, CHAMFER AWAY FROM THE CUP.
7. SOUR SERVICE. 4140 PARTS 22 HRC MAX. NO 28-32 HRC BAR, NO BLACK ALLOY SCREWS, NO WELDING.
8. ITEMS 9 AND 10 ARE NEW FOR EVERY RUN.
9. MAKE UP TO 450-500 FT-LB, NOT THE WT-7 TORQUE. PROCEDURE AND TESTS: SHEET 2.
10. FISHING: 3-7/8 SLIM HOLE OVERSHOT, 3-1/16 SPIRAL GRAPPLE, ON THE 3.060 TOP SUB.
ITEM
PART NO.
QTY
DESCRIPTION
MATERIAL
SOURCE
1
WT5-101
1
TOP SUB
4140 L-80 TYPE, 18-22 HRC
MAKE 1
2
WT5-102
1
MANDREL
4140 L-80 TYPE, 18-22 HRC
MAKE 1
3
WT5-103
2
GAUGE RING, 3.874 OD
4140 L-80 TYPE, 18-22 HRC
MAKE 2
4
WC-5-15-V
2
WASH CUP, 4.530 OD, 2.250 BORE
FLUOROCARBON 80A ON STEEL CORE, CORE 22 HRC MAX
BUY 4 (2 SPARE)
5
WT5-104
1
SPACER SLEEVE, 15.00 LONG
A519 1026 DOM, STRESS RELIEVED, 92 HRB
MAKE 1
6
WT5-105
1
BOTTOM SUB
4140 L-80 TYPE, 18-22 HRC
MAKE 1
7
WT5-106
1
EQUALIZING PLUG
316 STAINLESS, ANNEALED
MAKE 2 (1 SPARE)
8
AS568-225
2
O-RING, MANDREL NOSE
FLUOROCARBON 75A
STOCK
9
AS568-214
1
O-RING, PLUG
FLUOROCARBON 75A
STOCK
10
1/4-20 x 1/2
3
SHEAR SCREW, GROOVED
BRASS, BATCH SS-31 ONLY, 585 LB ± 8%
STOCK
11
1/4-20 x 1/4
4
SET SCREW, CUP PT (1 SLEEVE, 3 LOCK)
316 STAINLESS
STOCK
PUMP END (UP)
BOTTOM (DOWN)
1
8
3
4
11
5
2
4
3
8
9
10
11
6
7
4 SIDE PORTS, OPEN
AFTER PLUG SHEARS
10.00 NECK
15.00 CUP LIP TO CUP LIP
24.50 STACK
43.25 OVERALL

--- page 2 of 7 ---
FIGUEROA LINER SERVICE, INC.
WILMINGTON, LOS ANGELES, CALIFORNIA
TITLE
WT-5 EQUALIZING PLUG, MAKE-UP AND TEST
MATERIAL
SEE PARTS LIST, SHEET 1
DRAWING NO.
WT5-100
REV
A
SHEET
2 OF 7
DRAWN                        2026-08-13
ENGR APPR                        DATE
SCALE  1:1.5
SIZE B
REV
A
CHANGE
FIRST ISSUE. DEVELOPED FROM WT-7 REV C
DATE
2026-08-13
UNLESS NOTED: DIMENSIONS IN INCHES
.XX  ± .015     .XXX  ± .005
ANGLES ± 1°
MACHINED FINISH 125 µin Ra
BREAK SHARP EDGES .015 MAX
INSIDE CORNERS R .06 MIN
THIRD ANGLE PROJECTION
AS RUN: PLUG HELD BY 3 SHEAR SCREWS
8
11
10
9
7
PACK POCKET WITH GREASE
AFTER SHEAR: SIDE PORTS OPEN, PLUG HELD IN POCKET
FLOW OUT BELOW LOWER CUP, 4 PORTS
SCREW TIPS STAY
IN PLUG GROOVE
VENT Ø.375
MAKE-UP
1. CHECK EVERY 4140 PART WITH THE ROCKWELL TESTER. REJECT OVER 22 HRC. WRITE DOWN PART, HEAT NO. AND READING.
2. PLUG: PACK POCKET WITH GREASE. GREASE BORE AND ITEM 9. PUSH PLUG IN FROM THE THREAD END UNTIL ITS TOP IS 3.70 FROM THE SUB FACE.
3. SHEAR SCREWS: THE SCREW GROOVE MUST SIT ON THE Ø1.250 BORE LINE. MEASURE EACH SCREW: A = GROOVE CENTER TO OUTER END.
    RUN THE SCREW IN UNTIL ITS OUTER END IS (.90 - A) BELOW THE SUB OD, ± .02. HOLD IT THERE AND LOCK WITH ITEM 11. CHECK DEPTH AGAIN.
    TIP MUST CLEAR THE BOTTOM OF THE PLUG GROOVE. DRESS THE TIP IF IT DOES NOT. FILL THE REST OF EACH HOLE WITH GREASE.
4. FIT ITEM 8 BOTH ENDS OF MANDREL. DOPE THREADS, API MODIFIED. RUN BOTTOM SUB ON BY HAND UNTIL THE NOSE BOTTOMS, BACK OFF ONE TURN (.12).
5. STACK FROM THE TOP END: RING (CHAMFER DOWN), CUP (LIP UP), SLEEVE (SET SCREW END UP), CUP (LIP DOWN), RING (CHAMFER UP).
    OIL MANDREL AND CUP BORES. THREAD MUST PASS THE CUPS WITHOUT FORCE.
6. TURN SLEEVE UNTIL THE SET SCREW HOLE IS OVER THE MANDREL SPOT. SET ITEM 11 SNUG, BELOW FLUSH, AND STAKE. ALL 6 PORTS MUST SHOW IN THE WINDOWS.
7. MAKE UP TOP SUB TO 450-500 FT-LB. GRIP TOP SUB ONLY ON THE LAST 1.50 AT THE THREAD END, BOTTOM SUB ONLY ON THE FIRST 3.00. NO TONGS ELSEWHERE.
8. .003 FEELER MUST NOT ENTER AT EITHER SUB FACE. OVERALL 43.25 ± .10.  1.500 DIA x 48 DRIFT ROD MUST DROP 37.8 FROM THE TOP FACE.
9. MAKING UP TUBING: HOLD BACK-UP ON THE TOP SUB. DO NOT PASS TUBING TORQUE THROUGH THE TOOL. DO NOT ROTATE THE STRING IN THE WELL.
TESTS, IN THE 5 IN. 15 LB TEST JOINT, WATER
A. PROOF: LEAVE OUT ITEM 10. FIT 3 ITEM 11 SCREWS WITH .12 OF EACH IN THE PLUG GROOVE, LOCKED BY 3 MORE BEHIND. 1,550 PSI, 10 MIN, NO LEAK.
B. OPENING: FIT 3 NEW ITEM 10. RAISE PRESSURE SLOWLY UNTIL THE PLUG OPENS. RECORD THE PRESSURE. ACCEPT 1,310 TO 1,595 PSI. STOP AT 1,595.
    OUTSIDE THAT RANGE: DO NOT SHIP. CHECK GROOVE POSITION, THEN REPEAT. PLUG MUST BE ON THE POCKET FLOOR AND ALL 4 PORTS CLEAR.
C. REDRESS: NEW ITEMS 9 AND 10, FRESH GREASE. LEAK TEST 500 PSI, 10 MIN. DO NOT GO HIGHER, OR THE SCREWS FOR THE WELL ARE USED UP.
D. CUPS AFTER TEST AND AFTER EACH RUN: REPLACE IF A LIP IS TORN, OR OD IS UNDER 4.47 OR OVER 4.59.
OPENING THE PLUG IN THE WELL
1. BOTH CUPS IN THE 18 LB/FT BLANK JOINTS (HT-23: TOOL AT 3,375 FT). NEVER ACROSS SLOTS OR IN 15 LB/FT PIPE.
2. SHOOT THE ANNULUS LEVEL. WITH BRINE IN THE STRING THE PLUG OPENS AT SURFACE PRESSURE:
        LEVEL 1,612 FT: 595 TO 880 PSI.  800 FT: 945 TO 1,230 PSI.  AT SURFACE: 1,295 TO 1,580 PSI.
3. RAISE THE RELIEF VALVE JUST ABOVE THE HIGHER FIGURE (900 PSI AT STATIC LEVEL). PUMP SLOWLY.
    PRESSURE DROPS SHARPLY WHEN THE PLUG OPENS. STOP THE PUMP. CONFIRM LOW PRESSURE AT 1 BBL/MIN.
4. PULL NOT FASTER THAN 90 FT/MIN IN THE LINER.
3.70 TO PLUG

--- page 3 of 7 ---
FIGUEROA LINER SERVICE, INC.
WILMINGTON, LOS ANGELES, CALIFORNIA
TITLE
TOP SUB
MATERIAL
4140, L-80 TYPE, Q AND DOUBLE TEMPERED, 18-22 HRC, 80 KSI MIN YIELD
DRAWING NO.
WT5-101
REV
A
SHEET
3 OF 7
DRAWN                        2026-08-13
ENGR APPR                        DATE
SCALE  1:1.1
SIZE B
REV
A
CHANGE
FIRST ISSUE. DEVELOPED FROM WT-7 REV C
DATE
2026-08-13
UNLESS NOTED: DIMENSIONS IN INCHES
.XX  ± .015     .XXX  ± .005
ANGLES ± 1°
MACHINED FINISH 125 µin Ra
BREAK SHARP EDGES .015 MAX
INSIDE CORNERS R .06 MIN
THIRD ANGLE PROJECTION
NOTES
1. GAUGE EUE THREAD TO API 5B. COAT THREADS BEFORE STORAGE.
2. WHOLE OD IS THE FISHING NECK. ONE DIAMETER, NO STEP, GROOVE OR UNDERCUT.
3. STAMP PART NO., REV AND HEAT NO. WITH ROUND-NOSE STAMPS ON THE LAST 1.50 AT THE THREAD
    END ONLY. NO STAMPING OR TONG MARKS ON THE TOP 8.50.
4. SEAL BORE TO RUN TRUE TO THREAD WITHIN .005 TIR.
5. SEAL BORE AND LEAD-IN FREE OF BURRS. THE O-RING PASSES OVER THEM.
6. SOUR SERVICE: FINISHED PART 22 HRC MAX. NO WELDING, NO COLD STRAIGHTENING.
7. CUT FROM 3-1/4 BAR, RACK A3, HEAT M22816. NOT FROM THE 28-32 HRC BAR ON RACK A1.
2-3/8 EUE 8RD BOX
API 5B
30° TAPER,
NO STEP
Ø1.562 +.015/-.000 THRU
1-9/16 DRILL
Ø2.095/2.098 SEAL BORE
32 µin Ra
LEAD-IN 20° x .04 DEEP,
32 µin Ra
THREAD RELIEF
Ø2.295/2.305 x .19 WIDE, R .06
2.250-8 STUB ACME-2G BOX
LEAD-IN 30° x .06
THREAD LIMITS, 2.250-8 STUB ACME-2G
FORM
29°, .125 PITCH, INTERNAL
MAJOR Ø
2.262 MIN, 2.282 MAX
PITCH Ø
2.213 / 2.232
MINOR Ø
2.175 / 2.181
Ø3.060/3.050
2.50 EUE BOX
3.37
2.25
10.00

--- page 4 of 7 ---
FIGUEROA LINER SERVICE, INC.
WILMINGTON, LOS ANGELES, CALIFORNIA
TITLE
MANDREL
MATERIAL
4140, L-80 TYPE, Q AND DOUBLE TEMPERED, 18-22 HRC, 80 KSI MIN YIELD
DRAWING NO.
WT5-102
REV
A
SHEET
4 OF 7
DRAWN                        2026-08-13
ENGR APPR                        DATE
SCALE  1:2.25
SIZE B
REV
A
CHANGE
FIRST ISSUE. DEVELOPED FROM WT-7 REV C
DATE
2026-08-13
UNLESS NOTED: DIMENSIONS IN INCHES
.XX  ± .015     .XXX  ± .005
ANGLES ± 1°
MACHINED FINISH 125 µin Ra
BREAK SHARP EDGES .015 MAX
INSIDE CORNERS R .06 MIN
THIRD ANGLE PROJECTION
NOTES
1. ONE BAR ON THE RACK (2-1/2 x 36, RACK A3, HEAT M22816). MILL REORDER IS 5 WEEKS. DRILL THE BORE FIRST,
    THEN TURN THE OD TRUE TO THE BORE. WALL VARIATION .030 MAX.
2. Ø2.247/2.245 TO BE STRAIGHT WITHIN .010 OVER FULL LENGTH. NO COLD STRAIGHTENING.
3. THREAD MAJOR Ø 2.247/2.244 TO PASS THE CUP BORE (2.250 MIN). THREAD RUNS OUT UNDER THE GAUGE RING.
    RUN OUT GRADUALLY. NO UNDERCUT AND NO TOOL MARK AT THE LAST THREAD: THIS IS WHERE THE WT-7 BROKE.
4. DO NOT PUT ALL 6 PORTS ON ONE PLANE. 3 ON A, 3 ON B, TURNED 60°.
5. SPOT IS IN LINE WITH ONE PORT OF PLANE A AND ON THE SIDE OF PLANE A.
6. STAMP PART NO., REV AND HEAT NO. ON UPPER END FACE.
7. SOUR SERVICE: FINISHED PART 22 HRC MAX. NO WELDING.
2.250-8 STUB ACME-2G PIN
BOTH ENDS
SPOT Ø.25 x .06 DEEP, 1 PLACE
FOR ITEM 11 SET SCREW
6X Ø.562 THRU ONE WALL, 3 ON A, 3 ON B
EDGES R .06 OUTSIDE, .03 INSIDE
Ø2.247/2.245, 32 µin Ra
BETWEEN THREADS
A
B
SECTION A-A
SECTION B-B
PORTS 120° APART ON EACH PLANE
GROOVE Ø1.873/1.870, AS568-225
32 µin Ra, CORNERS R .015 MAX
Ø2.090/2.087, 32 µin Ra
.05 x 30°
DETAIL, NOSE AND O-RING GROOVE, BOTH ENDS
ENLARGED 3.2X, NOT FULL SIZE IN THE DXF
THREAD LIMITS, 2.250-8 STUB ACME-2G
FORM
29°, .125 PITCH, EXTERNAL
MAJOR Ø
2.247 / 2.244 (PASSES CUP BORE)
PITCH Ø
2.200 / 2.181
MINOR Ø
2.163 / 2.143
Ø1.562
1.00
3.40 THD
1.00
3.40 THD
1.50
14.75 TO PLANE A
31.00
11.00 TO SPOT
.187/.192
.50

--- page 5 of 7 ---
FIGUEROA LINER SERVICE, INC.
WILMINGTON, LOS ANGELES, CALIFORNIA
TITLE
GAUGE RING AND EQUALIZING PLUG
MATERIAL
SEE EACH PART
DRAWING NO.
WT5-103/106
REV
A
SHEET
5 OF 7
DRAWN                        2026-08-13
ENGR APPR                        DATE
SCALE  1.5:1
SIZE B
REV
A
CHANGE
FIRST ISSUE. DEVELOPED FROM WT-7 REV C
DATE
2026-08-13
UNLESS NOTED: DIMENSIONS IN INCHES
.XX  ± .015     .XXX  ± .005
ANGLES ± 1°
MACHINED FINISH 125 µin Ra
BREAK SHARP EDGES .015 MAX
INSIDE CORNERS R .06 MIN
THIRD ANGLE PROJECTION
NOTES
1. GAUGE RING: 4140 L-80 TYPE, Q AND DOUBLE TEMPERED, 18-22 HRC,
    80 KSI MIN YIELD. 4 IN. BAR, RACK A3, HEAT M22790.
2. RING OD IS THE BACK-UP DIAMETER FOR THE CUP AND THE LARGEST RIGID OD
    OF THE TOOL. 3.874 IS NOT TO BE EXCEEDED.
3. CUP SIDE OF RING: SQUARE, EDGE BREAK .010 MAX. NO CHAMFER.
4. STAMP PART NO. AND REV ON RING OD BEHIND THE CHAMFER. NO RAISED METAL.
5. SOUR SERVICE: RING 22 HRC MAX. NO WELDING.
6. PLUG: 316 STAINLESS, ANNEALED, 30 KSI MIN YIELD, 85 HRB (95 MAX).
    1-1/2 BAR, RACK B1, HEAT S7590. MAKE 2 (1 SPARE).
7. PLUG SHEAR GROOVE: KEEP BOTH OUTER CORNERS SHARP. DEBURR ONLY.
8. PLUG MUST SLIDE THROUGH THE WT5-105 BORE BY HAND, WITHOUT O-RING.
    O-RING END GOES UP, TOWARD THE THREAD.
WT5-103  GAUGE RING   (2 REQD)
WT5-106  EQUALIZING PLUG
.25 x 45°
THIS END ONLY
CUP SIDE,
SQUARE FACE
GROOVE Ø1.030/1.027, AS568-214
32 µin Ra, CORNERS R .015 MAX
SHEAR GROOVE Ø.680/.670
OUTER CORNERS SHARP
.05 x 45°
.05 x 30°
Ø2.252/2.256
Ø3.874/3.869
1.50
Ø1.245/1.243
.25
.90
1.50
.187/.192
.260/.265

--- page 6 of 7 ---
FIGUEROA LINER SERVICE, INC.
WILMINGTON, LOS ANGELES, CALIFORNIA
TITLE
SPACER SLEEVE
MATERIAL
A519 1026 DOM TUBE, STRESS RELIEVED, 65 KSI MIN YIELD, 92 HRB (22 HRC MAX)
DRAWING NO.
WT5-104
REV
A
SHEET
6 OF 7
DRAWN                        2026-08-13
ENGR APPR                        DATE
SCALE  1:1.45
SIZE B
REV
A
CHANGE
FIRST ISSUE. DEVELOPED FROM WT-7 REV C
DATE
2026-08-13
UNLESS NOTED: DIMENSIONS IN INCHES
.XX  ± .015     .XXX  ± .005
ANGLES ± 1°
MACHINED FINISH 125 µin Ra
BREAK SHARP EDGES .015 MAX
INSIDE CORNERS R .06 MIN
THIRD ANGLE PROJECTION
NOTES
1. SLEEVE LENGTH SETS THE CUP SPACING AND SO THE PUMP RATE. DO NOT CHANGE IT.
2. END FACES SQUARE TO BORE WITHIN .005. SLEEVE BEARS ON THE CUP CORES.
3. SET SCREW HOLE IS IN LINE WITH THE CENTER OF ONE WINDOW. CLEAR THE BORE OF BURRS.
4. STAMP PART NO. AND REV ON OD NEAR ONE END.
5. CUT FROM 3 OD x 2-1/4 ID TUBE, RACK B3, HEAT T3306. CERTIFICATE MUST SHOW STRESS RELIEF AT
    1,100 °F OR MORE. IF IT DOES NOT, MAKE THE SLEEVE FROM THE 3-1/4 L-80 TYPE BAR LEFT OVER,
    RACK A3 (18-22 HRC, 80 KSI MIN YIELD).
6. SOUR SERVICE: NO WELDING.
1/4-20 UNC-2B THRU ONE WALL, FOR ITEM 11
6X WINDOW .75 x 4.00, EQ SP
CORNER R .25
SECTION AT WINDOWS
60° TYP
Ø2.310/2.320
Ø2.875/2.865
7.50
15.00 ± .010
4.00
3.00

--- page 7 of 7 ---
FIGUEROA LINER SERVICE, INC.
WILMINGTON, LOS ANGELES, CALIFORNIA
TITLE
BOTTOM SUB
MATERIAL
4140, L-80 TYPE, Q AND DOUBLE TEMPERED, 18-22 HRC, 80 KSI MIN YIELD
DRAWING NO.
WT5-105
REV
A
SHEET
7 OF 7
DRAWN                        2026-08-13
ENGR APPR                        DATE
SCALE  1:1.2
SIZE B
REV
A
CHANGE
FIRST ISSUE. DEVELOPED FROM WT-7 REV C
DATE
2026-08-13
UNLESS NOTED: DIMENSIONS IN INCHES
.XX  ± .015     .XXX  ± .005
ANGLES ± 1°
MACHINED FINISH 125 µin Ra
BREAK SHARP EDGES .015 MAX
INSIDE CORNERS R .06 MIN
THIRD ANGLE PROJECTION
NOTES
1. SEAL BORES Ø2.095 AND Ø1.250 TO RUN TRUE TO THREAD WITHIN .005 TIR.
2. Ø1.250/1.252: DRILL UNDERSIZE AND REAM FULL DEPTH. 1-1/4 DRILL WOULD CUT OVERSIZE AND THE PLUG WOULD LEAK.
3. SHEAR SCREW HOLES: LEAVE THE CORNER AT THE Ø1.250 BORE SHARP. DEBURR ONLY. IT IS THE SHEAR EDGE.
4. LAY OUT THE SCREW HOLES AND SIDE PORTS FROM THE THREAD END FACE.
5. STAMP PART NO., REV AND HEAT NO. ON Ø3.060, ROUND-NOSE STAMPS, MORE THAN .50 FROM ANY HOLE.
6. SOUR SERVICE: FINISHED PART 22 HRC MAX. NO WELDING.
7. CUT FROM 3-1/4 BAR, RACK A3, HEAT M22816. NOT FROM THE 28-32 HRC BAR ON RACK A1.
2.250-8 STUB ACME-2G BOX
LEAD-IN 30° x .06
4X Ø.625 THRU ONE WALL, EQ SP
OUTSIDE EDGES R .06, INSIDE .03 BREAK
3X 1/4-20 UNC-2B THRU ONE WALL
EQ SP, SEE NOTE 3
Ø.375 VENT THRU
SECTION AT 4.600, SCREW HOLES
SECTION AT 5.650, SIDE PORTS
120° APART
90° APART, ONE IN LINE WITH A SCREW HO
BORES
Ø2.095/2.098 SEAL BORE, 2.25 TO 3.37 DEEP, 32 µin Ra, LEAD-IN 20° x .04 AT THREAD END
Ø1.45 x 20° LEAD-IN FROM 3.37 TO 3.65 DEEP, 32 µin Ra, BLEND SMOOTH INTO Ø1.250
Ø1.250/1.252 SEAL BORE, 3.65 TO 7.55 DEEP, REAMED, 32 µin Ra TO 5.30 DEEP
DRILL POINT ALLOWED BELOW 7.55, THEN Ø.375 VENT THRU
THREAD RELIEF Ø2.295/2.305 x .19 WIDE, R .06, FROM 2.06 TO 2.25 DEEP
THREAD LIMITS, 2.250-8 STUB ACME-2G
FORM
29°, .125 PITCH, INTERNAL
MAJOR Ø
2.262 MIN, 2.282 MAX
PITCH Ø
2.213 / 2.232
MINOR Ø
2.175 / 2.181
Ø3.060/3.050
Ø1.75
2.25 TO SHOULDER
3.37
5.650 ± .010
7.55 FULL Ø1.250
8.75
1.00
4.600 ± .010
```
