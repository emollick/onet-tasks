# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Line2\_design\_memo.docx

[Open the file](output/Line2_design_memo.docx) · Word document, 84 KB

**Line 2 purée pasteurizer: design memo**

**To:** Joseph Vasquez **Copy:** Olga Dubois; Minh Collins, Collins Thermal Process  
**From:** Plant engineering **Date:** August 28, 2026 **Work order:** WO-26-0817

**We do not get to 18 gallons a minute on any product. We do get the whole 2027 plan done, except mamey, with nine Saturdays.** It takes no more modules, no new boiler and no new chiller. Quoted parts come to \$39,146, and Terry still has to price the valves, pipe and wiring.

**Please tell Casa Ybor no on ambient mamey in May.** It is a food safety problem, not a capacity one. Details are below.

| **Product**       | **Runs at**   | **What stops it going faster**                                                      | **2027 hours** | **Saturdays**             |
|-------------------|---------------|-------------------------------------------------------------------------------------|----------------|---------------------------|
| **Strawberry**    | 11.5 gpm      | The boiler. Line 1 is on citrus in the same weeks and takes up to 59% of its steam. | 348            | Feb 20, 27, Mar 6, 13     |
| **Mango**         | 14 gpm        | Pressure. At 18 gpm it needs 163 psig, and the modules are rated for 150.           | 450            | Jul 10, 17, 24, 31, Aug 7 |
| **Guava**         | 14 gpm        | It shares the heaters and coolers, and mango sets how many we can use.              | 90             | Shares July 24 and 31     |
| **Passion fruit** | 16 gpm        | The hot water set from the lot, then the cooling tower.                             | 50             | None                      |
| **Mamey**         | Not on Line 2 | pH 6.1 to 6.5. The process letter stops at 4.50.                                    | 0              | Stays in frozen pails     |

(picture)

**The tight week is July 26.** Mango, guava and the change between them need 41.3 of the 42 hours in a six-day week, and the plan has no allowance for stops. About 45 minutes of downtime puts that week over. The next tightest, July 19, has 1.6 hours to spare.

**Overtime has to be Saturdays, not weekday evenings.** Cleaning starts at 14:30. After 15:00 the boiler and chiller are near their own peaks and cannot carry Line 2 as well.

##### What we build

- **35 of the 44 modules, all in one series path:** 16 on hot water, 16 on tower water, 3 on chilled water. Nine stay as spares. Using all 44 would add pressure that mango cannot afford.

- **One hold tube for everything:** 140 ft of 3 in. tube in seven passes, in the strip Terry left. Nobody changes it between products.

- **40 psig of back pressure at the cooler outlet.** Tower and chilled water are not sterile, and chilled water arrives at 34 psig. If a tube leaks, product goes out and water does not come in.

- **Two cleaning circuits on the skid we have.** Heaters and hold tube run at 102 gpm, coolers and filler line at 75. With Line 1 that is 225 of the 255 minutes Sanitation has. We do not need the booster pump.

##### What we buy

| **From Bay & Gulf, quote Q-60418**                                               | **Cost** |
|----------------------------------------------------------------------------------|----------|
| Pump BG-60                                                                       | \$10,860 |
| Recorder-controller, flow meter, 4 temperature elements, 4 pressure transmitters | \$13,230 |
| Diversion valve and back-pressure valve                                          | \$5,790  |
| Hold tube, connecting tube and bends                                             | \$5,146  |
| Balance tank                                                                     | \$4,120  |
| Total, before freight and tax                                                    | \$39,146 |

**Terry, P-201 will not do it.** It is limited to 120 psi and mango needs about 132. Slowing down barely helps, because thick mango loses little pressure as it slows: P-201 could push only about 8 gpm. Keep it as a shelf spare for the other three products; Minh would have to approve a swap.

##### How we run each product

- **Four locked recipes.** The operator picks the product and the flow comes with it. QA holds the key. If flow goes 3% over, or the hold outlet drops below 203.5 °F, product diverts away from the filler until the line has been sterilized again.

- **Every mango lot gets the 120-second hold.** In Olga's log, 12% of mango lots fall in the 4.21 to 4.50 band, and those days usually have lower-pH lots too. We cannot add acid, because Mangrove Key's spec forbids it.

- **Check mango pH before it is pumped.** Above 4.50 it goes to frozen pails, as now. That was 5 lots of 412.

- **Fill temperature** stays at or under 94 °F at last season's worst hour, inside the 75 to 95 °F window.

- **Never restart a cold line full of mango at run speed.** It would go far past 150 psig. The controls allow only 6 gpm, to reject, until the line is clear and sterilized. Very thick lots (over about 18 °Brix) make the pump slow itself down.

##### For Minh: hold tube

|                                       | **Strawberry** | **Mango**   | **Guava**   | **Passion fruit** |
|---------------------------------------|----------------|-------------|-------------|-------------------|
| **Locked flow / divert above, gpm**   | 11.5 / 11.8    | 14.0 / 14.4 | 14.0 / 14.4 | 16.0 / 16.5       |
| **Required hold**                     | 60 s           | 120 s       | 60 s        | 60 s              |
| **Shortest hold, at the divert flow** | 154 s          | 130 s       | 124 s       | 89 s              |
| **Fastest particle ÷ average**        | 1.48           | 1.45        | 1.53        | 1.86              |

The tube is 2.870 in. inside and 140.2 ft from inlet to outlet element, and runs at 205 °F. The numbers allow for product swelling about 4% as it heats. Flow is limited by a locked drive speed and checked by a magnetic meter. Please confirm the fastest-particle factors. If you want 2.0 instead, mango needs two more passes, and the rack has room. We also need your time and temperature for sterilizing the line, which the letter does not cover.

##### Casa Ybor and the mamey

All 22 mamey lots in the log are between pH 6.1 and 6.5. Above 4.6, botulism can grow in a sealed drum at room temperature. At our 203 °F, making it safe would take about 20 hours. What you can offer is the same frozen product they buy today. Ambient mamey would mean either adding acid, if they will accept it, with a new letter from Minh, or a different low-acid line. I would not give them a date for either.

##### What I need you to decide

1.  **Approve the flows and the nine Saturdays.**

2.  **Release the Bay & Gulf order by Friday, September 25.** The quote runs out the next day. The recorder takes 7 weeks and the first strawberries are January 4.

3.  **Ask Ama for permission now to slide about 20,000 lb of mango from the week of July 26 to the week of August 2.** The plan works without it. It buys 2.7 hours in the week that has almost none.

4.  **Have Olga write to Mangrove Key now.** Their spec wants 90 days' notice and written approval for a process or plant change. The first mango run is May 17, so February 16 is the last day.

5.  **Hold piping of the hold tube until Minh confirms it in writing.**

##### What could change these numbers

Mango pressure comes from Terry and Rebecca's June trial, not the lab report. The lab got an early, underripe lot at 13.2 °Brix; what we pack is near 17 and about 1.8 times thicker. Steam and cooling use last season's busiest hours. The heat transfer figures are the maker's. If they come in 5% low, the hottest July hours put mango right at 95 °F and guava just over, so we would slow down or add spare modules. The full list is on the Assumptions sheet.

## Line2\_design\_workbook.xlsx

[Open the file](output/Line2_design_workbook.xlsx) · Excel workbook, 137 KB

**Sheet: Summary**

| Line 2 purée pasteurizer: design workbook |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| WO-26-0817. Change a yellow cell on the Inputs sheet and every sheet, including this one, updates. |   |   |   |   |   |   |
| Modules:  heating / tower / chilled / spare | 16 / 16 / 3 / 9 | Frame 1: H1–H11.  Frame 2: H12–H16, 6 spare.  Frame 3: T1–T11.  Frame 4: T12–T16, C1–C3, 3 spare. |   |   |   |   |
| Saturdays needed in 2027 | 9 | Weeks 7–10 (strawberry) and 27–31 (mango) at the design flows |   |   |   |   |
| Weeks that do not fit in six days | 0 |   |   |   |   |   |
| Tightest week, and its slack | Wk 30:  0.7 h | Slack is hours left in a six-day week with no stops at all |   |   |   |   |
| Quoted parts | 39146 |   |   |   |   |   |
| How each product runs | Strawberry | Mango | Guava | Passion fruit | Mamey | Limit |
| Flow, gpm | 11.5 | 14 | 14 | 16 | Not on Line 2 | Target 18 |
| Hot water supply, °F | 223.899 | 226.933 | 227.777 | 212.052 | – | 230 maximum |
| Product to filler, worst hour, °F | 90 | 92.8471 | 93.5871 | 90 | – | 75 to 95 |
| Shortest hold at high-flow divert, s | 154.45 | 130.315 | 123.516 | 88.7805 | – | 60; mango 120 |
| Pump discharge, psig | 76.4523 | 132.131 | 95.85 | 50.9455 | – | 135 normal, 150 rated |
| Pump speed, rpm | 75.6774 | 92.129 | 92.129 | 105.29 | – | 200 maximum |
| Boiler at busiest hour | 0.9705 | 0.681 | 0.6868 | 0.8041 | – | 100% |
| HW-2 load, Btu/h | 954521 | 864545 | 878940 | 1,195,915.13 | – | 1,250,000 |
| Tower load, Btu/h | 1,166,022.39 | 1,169,125.97 | 1,174,972.52 | 1,401,507.82 | – | 1,500,000 |
| Chiller at busiest hour, tons | 25.6465 | 37.7421 | 37.7607 | 28.5675 | – | 38.0 |
| Hours in the year | 348.306 | 449.728 | 90.135 | 49.8358 | – |   |
| What holds it below 18 gpm | Boiler, with Line 1 on citrus | 150 psig tube rating | Shares the mango build | HW-2 and tower | pH 6.1 to 6.5 | See the 18 gpm test columns on Thermal and Pressure |
| Live checks | Strawberry | Mango | Guava | Passion fruit | Line | What is checked |
| Hot water and HW-2 | OK | OK | OK | OK |   | Supply temperature and exchanger capacity |
| Boiler | OK | OK | OK | OK |   | Busiest logged hour plus Line 2 |
| Tower and chiller | OK | OK | OK | OK |   | Combined loads |
| Fill temperature | OK | OK | OK | OK |   | 75 to 95 °F at the worst hour |
| Hold time | OK | OK | OK | OK |   | At the high-flow divert point |
| Running pressure | OK | OK | OK | OK |   | Normal run, 135 psig or less |
| Cold push-out pressure | OK | OK | OK | OK |   | 6 gpm, back-pressure valve open |
| Pump | OK | OK | OK | OK |   | Speed, pressure, motor |
| Filler and book U range | OK | OK | OK | OK |   | 10 to 20 gpm |
| Modules |   |   |   |   | OK | 44 owned |
| Cleaning |   |   |   |   | OK | Both circuits, and the evening window |
| Calendar |   |   |   |   | OK | Every week fits in six days |
| Sheets |   |   |   |   |   |   |
| Inputs | Flows, modules, limits, equipment data. Change things here |   |   |   |   |   |
| Rheology | Pumping trial and lab data |   |   |   |   |   |
| Thermal | Heating and cooling, with the 18 gpm test beside it |   |   |   |   |   |
| Hold tube | Length, residence time, tube size choice. This is the sheet for Minh |   |   |   |   |   |
| Pressure | Section by section, heavy and cold mango, P-202 and P-201 |   |   |   |   |   |
| Utilities | Steam, tower, chiller, sterilize warm-up |   |   |   |   |   |
| CIP | Two circuits, schedule |   |   |   |   |   |
| Calendar | 52 weeks, with the 18 gpm case beside it |   |   |   |   |   |
| pH | Letter bands by product, mamey |   |   |   |   |   |
| Parts | Buy list |   |   |   |   |   |
| Assumptions | What was assumed and corrected |   |   |   |   |   |
| Utility log, QA lots | Source data |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Yellow cells are inputs you can change. Everything else in the book is a formula or logged data. |   |   |   |   |   |   |
| Product | Unit | Strawberry | Mango | Guava | Passion fruit | Where it comes from |
| Run settings: one locked flow per product |   |   |   |   |   |   |
| FLOW, locked setting | gpm | 11.5 | 14 | 14 | 16 | Change these to see what happens. Book U values cover 10 to 20 gpm only. |
| Product data |   |   |   |   |   |   |
| Specific gravity |   | 1.03 | 1.07 | 1.04 | 1.055 | Plan rev C, Products sheet |
| Specific heat | Btu/lb·°F | 0.94 | 0.87 | 0.91 | 0.89 | Plan rev C, Products sheet |
| Temperature at Line 2 pump | °F | 38 | 76 | 76 | 50 | Plan rev C; QA log averages agree within 0.1 °F |
| Minimum hold, every particle | s | 60 | 120 | 60 | 60 | CTP-26-118. Mango always runs at band B; see the pH sheet |
| Highest pH allowed at the pump |   | 4.2 | 4.5 | 4.2 | 4.2 | CTP-26-118 band limits |
| U heating at 10 gpm | Btu/h·ft²·°F | 69 | 64 | 64 | 110 | Kestrel data book, section 3 (4-hour fouling already in) |
| U heating at 15 gpm |   | 80 | 74 | 74 | 140 | same |
| U heating at 20 gpm |   | 88 | 82 | 82 | 166 | same |
| U cooling at 10 gpm |   | 55 | 50 | 50 | 93 | same |
| U cooling at 15 gpm |   | 63 | 58 | 58 | 118 | same |
| U cooling at 20 gpm |   | 70 | 64 | 64 | 140 | same |
| Line and equipment | Unit | Value |   |   |   | Where it comes from |
| Module layout |   |   |   |   |   |   |
| Modules on heating |   | 16 |   |   |   | Design choice. Frame 1 (11) + frame 2 (5) |
| Modules on tower water |   | 16 |   |   |   | Design choice. Frame 3 (11) + frame 4 (5) |
| Modules on chilled water |   | 3 |   |   |   | Design choice. Frame 4 (3) |
| Modules owned |   | 44 |   |   |   | Auction lot 417. Left over: see Summary |
| Area per module | ft² | 12.4 |   |   |   | Kestrel data book |
| Product path per module | ft | 21.5 |   |   |   | Kestrel data book, return bend included |
| Product tube inside diameter | in | 2.37 |   |   |   | Kestrel data book; also the 2.5 in connecting tube |
| Corrugation multiplier, laminar |   | 1.2 |   |   |   | Kestrel data book |
| Corrugation multiplier, turbulent |   | 2.2 |   |   |   | Kestrel data book (CIP, water) |
| U derate, 1.00 = book value |   | 1 |   |   |   | Try 0.95 to see what extra fouling does |
| Temperatures |   |   |   |   |   |   |
| Hold tube outlet, operating setpoint | °F | 205 |   |   |   | Letter minimum is 203 °F. 2 °F allows for ±0.5 °F element error and control swing |
| Temperature drop along insulated hold tube | °F | 1 |   |   |   | Assumed; about 0.5 °F calculated for 1 in. insulation |
| Fill temperature target | °F | 90 |   |   |   | Middle of the customer window |
| Fill temperature, low limit | °F | 75 |   |   |   | Plan rev C and RM-214 |
| Fill temperature, high limit | °F | 95 |   |   |   | Plan rev C and RM-214 |
| Hot water, steam |   |   |   |   |   |   |
| Hot water supply, maximum | °F | 230 |   |   |   | Walkdown, HW-2 |
| Hot water circulation | gpm | 80 |   |   |   | Walkdown, HW-2 |
| HW-2 capacity | Btu/h | 1250000 |   |   |   | Walkdown, HW-2 |
| Hot water loop heat loss allowance |   | 0.02 |   |   |   | Assumed, insulated loop |
| Boiler nameplate, from and at 212 °F | lb/h | 2760 |   |   |   | Walkdown, B-1 |
| Enthalpy of steam at 100 psig | Btu/lb | 1189.6 |   |   |   | Steam tables |
| Enthalpy of 190 °F feedwater | Btu/lb | 158.1 |   |   |   | Steam tables |
| Enthalpy of condensate leaving HW-2 (20 psig) | Btu/lb | 228 |   |   |   | Assumed shell pressure for 230 °F water |
| Tower and chilled water |   |   |   |   |   |   |
| Tower water available | gpm | 100 |   |   |   | Walkdown |
| Tower water pressure available (30 to 22 psig) | psi | 8 |   |   |   | Walkdown |
| Allowance for tower piping and valve at 100 gpm | psi | 2 |   |   |   | Assumed, 3 in. pipe |
| Service side loss per module at 100 gpm | psi | 0.35 |   |   |   | Kestrel data book |
| Tower rated heat load | Btu/h | 1500000 |   |   |   | Walkdown, CT-1 |
| Tower load already there (Line 1, compressor) | Btu/h | 550000 |   |   |   | Walkdown, CT-1 |
| Chilled water available | gpm | 40 |   |   |   | Walkdown |
| Chilled water supply | °F | 45 |   |   |   | Walkdown |
| Chilled water supply pressure | psig | 34 |   |   |   | Walkdown. Highest service pressure in the cooler |
| Chiller capacity at 95 °F air | tons | 38 |   |   |   | Walkdown, CH-1 |
| Pressure |   |   |   |   |   |   |
| Back-pressure valve setting at cooler outlet | psig | 40 |   |   |   | Design choice: 6 psi above the chilled water, so a leak goes out, never in |
| Product side rating and relief setting | psig | 150 |   |   |   | Kestrel data book |
| Highest normal running pressure | psig | 135 |   |   |   | Design rule: 90% of the relief setting |
| Pump slows down at | psig | 145 |   |   |   | Design choice |

… (43 more rows in the original file)

**Sheet: Calendar**

| 2027 week by week |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pounds are Ama's plan rev C. Hours follow the flows on the Inputs sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mamey is shown but not run: it is outside the process letter. Wk 22, 24, 26, 33, 34 stay in frozen pails. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Finished lb, plan rev C |   |   |   |   | Hours at design flow |   |   |   |   | Week |   |   |   |
| Wk | Week of | Strawberry | Mango | Guava | Passion fruit | Mamey (not on Line 2) | Strawberry | Mango | Guava | Passion fruit | Changes | Total h | Saturday h | Slack in a 6-day week, h | Week type |
| Year |   | 2064000 | 3370350 | 656550 | 420850 | 49500 | 348.306 | 449.728 | 90.135 | 49.8358 | 9.75 | 947.755 | 27.4474 | 0.7211 | 9 Saturdays |
| 1 | 2027-01-04 | 61900 |   |   |   |   | 10.4458 | 0 | 0 | 0 | 0 | 10.4458 | 0 | 31.5542 | 5 days |
| 2 | 2027-01-11 | 93550 |   |   |   |   | 15.7869 | 0 | 0 | 0 | 0 | 15.7869 | 0 | 26.2131 | 5 days |
| 3 | 2027-01-18 | 128150 |   |   |   |   | 21.6257 | 0 | 0 | 0 | 0 | 21.6257 | 0 | 20.3743 | 5 days |
| 4 | 2027-01-25 | 150800 |   |   |   |   | 25.448 | 0 | 0 | 0 | 0 | 25.448 | 0 | 16.552 | 5 days |
| 5 | 2027-02-01 | 163400 |   |   |   |   | 27.5743 | 0 | 0 | 0 | 0 | 27.5743 | 0 | 14.4257 | 5 days |
| 6 | 2027-02-08 | 158050 |   |   |   |   | 26.6714 | 0 | 0 | 0 | 0 | 26.6714 | 0 | 15.3286 | 5 days |
| 7 | 2027-02-15 | 213700 |   |   |   |   | 36.0625 | 0 | 0 | 0 | 0 | 36.0625 | 1.0625 | 5.9375 | + Saturday |
| 8 | 2027-02-22 | 217300 |   |   |   |   | 36.6701 | 0 | 0 | 0 | 0 | 36.6701 | 1.6701 | 5.3299 | + Saturday |
| 9 | 2027-03-01 | 219950 |   |   |   |   | 37.1172 | 0 | 0 | 0 | 0 | 37.1172 | 2.1172 | 4.8828 | + Saturday |
| 10 | 2027-03-08 | 211600 |   |   |   |   | 35.7082 | 0 | 0 | 0 | 0 | 35.7082 | 0.7082 | 6.2918 | + Saturday |
| 11 | 2027-03-15 | 160200 |   |   |   |   | 27.0342 | 0 | 0 | 0 | 0 | 27.0342 | 0 | 14.9658 | 5 days |
| 12 | 2027-03-22 | 140850 |   |   |   |   | 23.7689 | 0 | 0 | 0 | 0 | 23.7689 | 0 | 18.2311 | 5 days |
| 13 | 2027-03-29 | 96450 |   |   |   |   | 16.2762 | 0 | 0 | 0 | 0 | 16.2762 | 0 | 25.7238 | 5 days |
| 14 | 2027-04-05 | 48100 |   |   |   |   | 8.117 | 0 | 0 | 0 | 0 | 8.117 | 0 | 33.883 | 5 days |
| 15 | 2027-04-12 |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | – |
| 16 | 2027-04-19 |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | – |
| 17 | 2027-04-26 |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | – |
| 18 | 2027-05-03 |   |   |   | 27750 |   | 0 | 0 | 0 | 3.2861 | 0 | 3.2861 | 0 | 38.7139 | 5 days |
| 19 | 2027-05-10 |   |   |   | 36350 |   | 0 | 0 | 0 | 4.3045 | 0 | 4.3045 | 0 | 37.6955 | 5 days |
| 20 | 2027-05-17 |   | 74250 |   |   |   | 0 | 9.9077 | 0 | 0 | 0 | 9.9077 | 0 | 32.0923 | 5 days |
| 21 | 2027-05-24 |   | 117900 |   | 21650 |   | 0 | 15.7322 | 0 | 2.5637 | 0.75 | 19.0459 | 0 | 22.9541 | 5 days |
| 22 | 2027-05-31 |   | 151550 |   |   | 8650 | 0 | 20.2223 | 0 | 0 | 0 | 20.2223 | 0 | 21.7777 | 5 days |
| 23 | 2027-06-07 |   | 176150 |   |   |   | 0 | 23.5049 | 0 | 0 | 0 | 23.5049 | 0 | 18.4951 | 5 days |
| 24 | 2027-06-14 |   | 187800 |   | 19550 | 10900 | 0 | 25.0594 | 0 | 2.3151 | 0.75 | 28.1245 | 0 | 13.8755 | 5 days |
| 25 | 2027-06-21 |   | 204400 |   | 18150 |   | 0 | 27.2744 | 0 | 2.1493 | 0.75 | 30.1737 | 0 | 11.8263 | 5 days |
| 26 | 2027-06-28 |   | 198050 |   |   | 8150 | 0 | 26.4271 | 0 | 0 | 0 | 26.4271 | 0 | 15.5729 | 5 days |
| 27 | 2027-07-05 |   | 286700 |   |   |   | 0 | 38.2563 | 0 | 0 | 0 | 38.2563 | 3.2563 | 3.7437 | + Saturday |
| 28 | 2027-07-12 |   | 292300 |   |   |   | 0 | 39.0035 | 0 | 0 | 0 | 39.0035 | 4.0035 | 2.9965 | + Saturday |
| 29 | 2027-07-19 |   | 257950 | 38300 |   |   | 0 | 34.42 | 5.258 | 0 | 0.75 | 40.428 | 5.428 | 1.572 | + Saturday |
| 30 | 2027-07-26 |   | 261600 | 40950 |   |   | 0 | 34.907 | 5.6219 | 0 | 0.75 | 41.2789 | 6.2789 | 0.7211 | + Saturday |
| 31 | 2027-08-02 |   | 284200 |   |   |   | 0 | 37.9227 | 0 | 0 | 0 | 37.9227 | 2.9227 | 4.0773 | + Saturday |
| 32 | 2027-08-09 |   | 213850 |   |   |   | 0 | 28.5354 | 0 | 0 | 0 | 28.5354 | 0 | 13.4646 | 5 days |
| 33 | 2027-08-16 |   | 196450 | 33850 |   | 9600 | 0 | 26.2136 | 4.6471 | 0 | 0.75 | 31.6107 | 0 | 10.3893 | 5 days |
| 34 | 2027-08-23 |   | 171100 | 46450 |   | 12200 | 0 | 22.831 | 6.3769 | 0 | 0.75 | 29.9579 | 0 | 12.0421 | 5 days |
| 35 | 2027-08-30 |   | 147750 | 58100 |   |   | 0 | 19.7153 | 7.9763 | 0 | 0.75 | 28.4416 | 0 | 13.5584 | 5 days |
| 36 | 2027-09-06 |   | 96350 | 71750 |   |   | 0 | 12.8566 | 9.8503 | 0 | 0.75 | 23.4569 | 0 | 18.5431 | 5 days |
| 37 | 2027-09-13 |   | 52000 | 88350 | 23750 |   | 0 | 6.9387 | 12.1292 | 2.8124 | 1.5 | 23.3803 | 0 | 18.6197 | 5 days |
| 38 | 2027-09-20 |   |   | 94000 |   |   | 0 | 0 | 12.9049 | 0 | 0 | 12.9049 | 0 | 29.0951 | 5 days |
| 39 | 2027-09-27 |   |   | 80650 | 40000 |   | 0 | 0 | 11.0721 | 4.7367 | 0.75 | 16.5588 | 0 | 25.4412 | 5 days |
| 40 | 2027-10-04 |   |   | 60250 |   |   | 0 | 0 | 8.2715 | 0 | 0 | 8.2715 | 0 | 33.7285 | 5 days |
| 41 | 2027-10-11 |   |   | 43900 | 52250 |   | 0 | 0 | 6.0268 | 6.1873 | 0.75 | 12.9641 | 0 | 29.0359 | 5 days |
| 42 | 2027-10-18 |   |   |   | 60900 |   | 0 | 0 | 0 | 7.2116 | 0 | 7.2116 | 0 | 34.7884 | 5 days |
| 43 | 2027-10-25 |   |   |   | 56550 |   | 0 | 0 | 0 | 6.6965 | 0 | 6.6965 | 0 | 35.3035 | 5 days |
| 44 | 2027-11-01 |   |   |   | 38150 |   | 0 | 0 | 0 | 4.5176 | 0 | 4.5176 | 0 | 37.4824 | 5 days |
| 45 | 2027-11-08 |   |   |   | 25800 |   | 0 | 0 | 0 | 3.0552 | 0 | 3.0552 | 0 | 38.9448 | 5 days |
| 46 | 2027-11-15 |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | – |
| 47 | 2027-11-22 |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | – |
| 48 | 2027-11-29 |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | – |
| 49 | 2027-12-06 |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | – |
| 50 | 2027-12-13 |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | – |
| 51 | 2027-12-20 |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | – |
| 52 | 2027-12-27 |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | – |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Thermal**

| Heating and cooling |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Counterflow, hottest and busiest hour of each product's own season. |   |   |   |   |   |   |   |   |   |   |
|   |   | AS DESIGNED (Inputs flows and modules) |   |   |   | TEST: 18 gpm, all 44 modules |   |   |   |   |
|   | Unit | Strawberry | Mango | Guava | Passion fruit | Strawberry | Mango | Guava | Passion fruit | How |
| Flow and layout |   |   |   |   |   |   |   |   |   |   |
| Flow | gpm | 11.5 | 14 | 14 | 16 | 18 | 18 | 18 | 18 | Inputs. Test block uses the 18 gpm target |
| Heating modules |   | 16 | 16 | 16 | 16 | 19 | 19 | 19 | 19 | Test block: 19 / 22 / 3 is what 18 gpm mango needs |
| Tower modules |   | 16 | 16 | 16 | 16 | 22 | 22 | 22 | 22 |   |
| Chilled modules |   | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |   |
| Mass flow | lb/h | 5925.82 | 7494.19 | 7284.08 | 8444.73 | 9275.19 | 9635.39 | 9365.24 | 9500.32 |   |
| Heat capacity flow | Btu/h·°F | 5570.27 | 6519.95 | 6628.51 | 7515.81 | 8718.68 | 8382.79 | 8522.37 | 8455.28 |   |
| Heating with hot water |   |   |   |   |   |   |   |   |   |   |
| Heater outlet | °F | 206 | 206 | 206 | 206 | 206 | 206 | 206 | 206 | Hold outlet setpoint plus hold tube drop |
| Heat into product | Btu/h | 935805 | 847593 | 861706 | 1,172,465.81 | 1,464,738.19 | 1,089,762.93 | 1,107,908.08 | 1,319,024.04 |   |
| U heating | Btu/h·ft²·°F | 72.3 | 72 | 72 | 145.2 | 84.8 | 78.8 | 78.8 | 155.6 | Interpolated in the Kestrel table |
| Hot water heat capacity flow | Btu/h·°F | 38112 | 38112 | 38112 | 38112 | 38112 | 38112 | 38112 | 38112 | Water at 215 °F, 7.94 Btu/gal·°F |
| Exchanger effectiveness |   | 0.9037 | 0.8613 | 0.8565 | 0.9627 | 0.8629 | 0.8557 | 0.8508 | 0.9731 | Counterflow; product side is the smaller stream |
| HOT WATER SUPPLY NEEDED | °F | 223.899 | 226.933 | 227.777 | 212.052 | 232.688 | 227.917 | 228.801 | 210.306 | Must stay at or under 230 °F |
| Hot water return | °F | 199.345 | 204.693 | 205.167 | 181.288 | 194.255 | 199.323 | 199.732 | 175.697 |   |
| Log mean temperature difference | °F | 65.2387 | 59.3353 | 60.3233 | 40.6998 | 73.3143 | 58.699 | 59.6763 | 35.9806 |   |
| Modules needed with water at 230 °F |   | 14.1359 | 15.0028 | 15.2799 | 9.5024 | 19.9547 | 18.1855 | 18.5328 | 10.1447 | Same answer by Q = U·A·LMTD, as a cross-check |
| Load on HW-2, loop loss included | Btu/h | 954521 | 864545 | 878940 | 1,195,915.13 | 1,494,032.96 | 1,111,558.18 | 1,130,066.24 | 1,345,404.52 | Limit 1,250,000 |
| Cooling with tower water |   |   |   |   |   |   |   |   |   |   |
| Highest wet bulb in this product's weeks | °F | 68.7 | 80.8 | 80.8 | 78.6 | 68.7 | 80.8 | 80.8 | 78.6 | Utility log, weekday hours 6:00 to 14:59 |
| Cold water at 50% tower load | °F | 73.256 | 84.36 | 84.36 | 82.34 | 73.256 | 84.36 | 84.36 | 82.34 | Manufacturer table, interpolated for wet bulb |
| Cold water at 75% tower load | °F | 75.13 | 85.92 | 85.92 | 83.94 | 75.13 | 85.92 | 85.92 | 83.94 |   |
| Cold water at 100% tower load | °F | 76.982 | 87.38 | 87.38 | 85.51 | 76.982 | 87.38 | 87.38 | 85.51 |   |
| Tower water flow through the shells | gpm | 100 | 100 | 100 | 100 | 90.4704 | 90.4704 | 90.4704 | 90.4704 | Limited by the 8 psi between supply and return |
| U cooling | Btu/h·ft²·°F | 57.4 | 56.4 | 56.4 | 122.4 | 67.2 | 61.6 | 61.6 | 131.2 |   |
| Exchanger effectiveness, tower |   | 0.8529 | 0.7986 | 0.7931 | 0.9449 | 0.8467 | 0.8349 | 0.8297 | 0.9738 |   |
| Tower water temperature, first guess | °F | 75.13 | 85.92 | 85.92 | 83.94 | 75.13 | 85.92 | 85.92 | 83.94 | Line 2 heat warms the tower, so the temperature is worked out in four passes |
| pass 1 | °F | 75.3373 | 86.0953 | 86.1185 | 85.1321 | 77.0252 | 86.9261 | 86.9597 | 85.7059 |   |
| pass 2 | °F | 75.3325 | 86.0917 | 86.1145 | 85.0966 | 76.9561 | 86.8987 | 86.931 | 85.645 |   |
| pass 3 | °F | 75.3326 | 86.0918 | 86.1146 | 85.0977 | 76.9586 | 86.8995 | 86.9318 | 85.6471 |   |
| pass 4 | °F | 75.3326 | 86.0918 | 86.1146 | 85.0976 | 76.9585 | 86.8994 | 86.9318 | 85.6471 |   |
| Heat to tower | Btu/h | 616022 | 619126 | 624973 | 851508 | 945246 | 826567 | 834880 | 982742 |   |
| Product leaving tower section | °F | 94.4088 | 110.041 | 110.715 | 91.7044 | 96.5838 | 106.397 | 107.037 | 88.7719 |   |
| Tower water return | °F | 87.653 | 98.4743 | 98.614 | 102.128 | 97.8548 | 105.172 | 105.388 | 107.372 |   |
| TOWER LOAD WITH LINE 2 | Btu/h | 1,166,022.39 | 1,169,125.97 | 1,174,972.52 | 1,401,507.82 | 1,495,246.20 | 1,376,566.87 | 1,384,879.52 | 1,532,741.55 | Limit 1,500,000 |
| Finishing with chilled water |   |   |   |   |   |   |   |   |   |   |
| Highest chiller load in this product's weeks | tons | 23.6 | 28.4 | 28.3 | 27.5 | 23.6 | 28.4 | 28.3 | 27.5 | Utility log, weekday hours 6:00 to 14:59. No Line 2 in it |
| Chiller tons left for Line 2 | tons | 14.4 | 9.6 | 9.7 | 10.5 | 14.4 | 9.6 | 9.7 | 10.5 |   |
| Exchanger effectiveness, chilled |   | 0.3063 | 0.2644 | 0.2606 | 0.4241 | 0.2373 | 0.2285 | 0.2252 | 0.4065 | Full 40 gpm |
| Most the chilled modules can take out | tons | 7.0255 | 9.3421 | 9.4607 | 12.4045 | 8.8954 | 9.8025 | 9.9241 | 12.5384 |   |
| Needed to reach the fill target | tons | 2.0465 | 10.889 | 11.4422 | 1.0675 | 4.7835 | 11.4545 | 12.0994 | 0 |   |
| CHILLER TONS USED | tons | 2.0465 | 9.3421 | 9.4607 | 1.0675 | 4.7835 | 9.6 | 9.7 | 0 | Smallest of the three |
| PRODUCT TO FILLER, WORST HOUR | °F | 90 | 92.8471 | 93.5871 | 90 | 90 | 92.6547 | 93.3785 | 88.7719 | Window 75 to 95 °F. Cooler hours are trimmed to 90 °F by the water valves |

**Sheet: Hold tube**

| Hold tube and residence time |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One fixed tube, sized for the product that needs it most. Letter CTP-26-118: 203 °F at the outlet, no credit outside the tube. |   |   |   |   |   |   |   |   |   |   |
|   |   | AS DESIGNED (Inputs flows and modules) |   |   |   | TEST: 18 gpm, all 44 modules |   |   |   |   |
|   | Unit | Strawberry | Mango | Guava | Passion fruit | Strawberry | Mango | Guava | Passion fruit | How |
| Hold time |   |   |   |   |   |   |   |   |   |   |
| Flow at the high-flow divert | gpm | 11.845 | 14.42 | 14.42 | 16.48 | 18.54 | 18.54 | 18.54 | 18.54 | Worst case the line can send to the filler |
| Swell from pump temperature to 205 °F | × | 1.0407 | 1.0378 | 1.0378 | 1.0404 | 1.0407 | 1.0378 | 1.0378 | 1.0404 | Water density ratio. The meter reads cold product; the tube carries hot |
| n |   | 0.32 | 0.29 | 0.36 | 0.75 | 0.32 | 0.29 | 0.36 | 0.75 |   |
| Fastest particle ÷ average speed | × | 1.4848 | 1.4496 | 1.5294 | 1.8571 | 1.4848 | 1.4496 | 1.5294 | 1.8571 | Laminar power-law flow. Passion fruit is near turbulent, where the factor is lower, so this is safe |
| Tube flow area | ft² | 0.0449 | 0.0449 | 0.0449 | 0.0449 | 0.0449 | 0.0449 | 0.0449 | 0.0449 |   |
| Average speed in the tube | ft/s | 0.6113 | 0.7422 | 0.7422 | 0.8503 | 0.9569 | 0.9542 | 0.9542 | 0.9566 |   |
| Length required | ft | 54.4644 | 129.102 | 68.1045 | 94.7505 | 85.2487 | 165.988 | 87.563 | 106.594 | Hold seconds × fastest particle |
| LENGTH BUILT, element to element | ft | 140.2 | 140.2 | 140.2 | 140.2 | 165.988 | 165.988 | 165.988 | 165.988 | Straights plus bend centerlines. Test block uses the longest length required |
| SHORTEST HOLD AT HIGH-FLOW DIVERT | s | 154.45 | 130.315 | 123.516 | 88.7805 | 116.827 | 120 | 113.739 | 93.4319 | Compare with 60 s or 120 s |
| Shortest hold at the locked flow | s | 159.083 | 134.225 | 127.222 | 91.4439 | 120.331 | 123.6 | 117.151 | 96.2349 |   |
| Average hold at the locked flow | s | 236.214 | 194.574 | 194.574 | 169.825 | 178.674 | 179.172 | 179.172 | 178.722 |   |
| Shortest hold if the factor were 2.0 | s | 114.667 | 94.4534 | 94.4534 | 82.4391 | 86.7349 | 86.9767 | 86.9767 | 86.7582 | For Minh: mango would need two more passes on this basis. The rack has room |
| Which tube size for the hold? (mango sets it) |   |   |   |   |   |   |   |   |   |   |
| OD, in | ID, in | Length, ft | Mango loss, psi | CIP gpm for 5 ft/s | Tube and bends, \$ |   |   |   |   | Verdict |
| 2 | 1.87 | 304.098 | 27.7379 | 42.8019 | 5294.2 |   |   |   |   | Too much pressure |
| 2.5 | 2.37 | 189.322 | 11.0873 | 68.7507 | 4168.86 |   |   |   |   | Cleans easily but costs mango about 6 psi it does not have |
| 3 | 2.87 | 129.102 | 5.2856 | 100.819 | 3619.89 |   |   |   |   | USE. Cleans with the pump we have and fits the rack |
| 4 | 3.834 | 72.3424 | 1.7233 | 179.922 | 3410.58 |   |   |   |   | Needs about 180 gpm to clean. The skid stops at 150 |
| How it sits in the rack (strip is 24 ft × 5 ft, 12 ft high) |   |   |   |   |   |   |   |   |   |   |
| Overall length of rack, bends and end fittings | ft | 21.0139 |   |   |   |   |   |   |   | Must be under 24 ft |
| Center to center of passes | in | 9.1673 |   |   |   |   |   |   |   | 180° bend, 1.2 ft on the centerline |
| Width, two tiers side by side (4 + 3 passes) | in | 30.502 |   |   |   |   |   |   |   | Under 60 in.; leaves about 2.5 ft to walk |
| Rise at ¼ in per ft, inlet low, outlet high | in | 33.25 |   |   |   |   |   |   |   | So air clears and the tube drains back |

**Sheet: Pressure**

| Pressure and pump |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each section is averaged over inlet, middle and outlet temperature (Simpson), because hot purée is much thinner than cold. |   |   |   |   |   |   |   |   |   |   |
|   |   | AS DESIGNED (Inputs flows and modules) |   |   |   | TEST: 18 gpm, all 44 modules |   |   |   |   |
|   | Unit | Strawberry | Mango | Guava | Passion fruit | Strawberry | Mango | Guava | Passion fruit | How |
| Friction per foot |   |   |   |   |   |   |   |   |   |   |
| Flow | gpm | 11.5 | 14 | 14 | 16 | 18 | 18 | 18 | 18 |   |
| n |   | 0.32 | 0.29 | 0.36 | 0.75 | 0.32 | 0.29 | 0.36 | 0.75 |   |
| K at 25 °C | Pa·sⁿ | 4.5664 | 14.7779 | 6.5879 | 0.0895 | 4.5664 | 14.7779 | 6.5879 | 0.0895 | Mango from the trial at normal °Brix |
| Temperature factor B | K | 1181.52 | 1420.81 | 1289.51 | 1892.71 | 1181.52 | 1420.81 | 1289.51 | 1892.71 |   |
| psi per ft per unit K, 2.370 in ID |   | 0.0104 | 0.0099 | 0.0128 | 0.0561 | 0.012 | 0.0107 | 0.014 | 0.0613 | Laminar power law, smooth tube |
| Reynolds number at 205 °F |   | 71.0198 | 41.3106 | 64.1688 | 2107.57 | 150.752 | 63.489 | 96.8993 | 2441.87 | Under 2,100 is laminar |
| psi per ft per unit K, hold tube |   | 0.0071 | 0.0069 | 0.0086 | 0.0301 | 0.0082 | 0.0075 | 0.0094 | 0.0329 |   |
| Allowance for turbulence | × | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 3 | Only passion fruit at the hot end. Its losses are tiny either way |
| Temperatures along the line |   |   |   |   |   |   |   |   |   |   |
| Heater, halfway along | °F | 164.025 | 168.638 | 168.159 | 178.427 | 156.873 | 167.448 | 166.955 | 181.635 | From the counterflow profile |
| Tower section, halfway along | °F | 126.186 | 140.584 | 141.331 | 114.611 | 129.077 | 136.618 | 137.405 | 106.41 |   |
| Running pressure, psi |   |   |   |   |   |   |   |   |   |   |
| Heaters | psi | 13.4829 | 34.3194 | 20.7317 | 3.2639 | 18.8945 | 44.0348 | 27.0648 | 4.1822 |   |
| Hold tube | psi | 2.1316 | 5.74 | 3.4502 | 0.3338 | 2.9127 | 7.3096 | 4.4716 | 0.4317 |   |
| Tower section | psi | 13.7699 | 36.036 | 21.6109 | 3.9145 | 21.5215 | 54.6627 | 33.2748 | 6.2922 |   |
| Chilled section | psi | 3.2935 | 9.2206 | 5.3751 | 0.9935 | 3.7725 | 10.074 | 5.9691 | 1.1111 |   |
| Connecting tube | psi | 1.9905 | 4.9616 | 2.8809 | 0.6126 | 2.2973 | 5.3394 | 3.1552 | 0.6715 | Half cold, one fifth hot, the rest at fill temperature |
| Friction, total | psi | 34.6683 | 90.2776 | 54.0487 | 9.1183 | 49.3986 | 121.421 | 73.9356 | 12.6887 |   |
| Back-pressure valve plus lift | psi | 41.784 | 41.8532 | 41.8013 | 41.8273 | 41.784 | 41.8532 | 41.8013 | 41.8273 |   |
| PUMP DISCHARGE, NORMAL RUN | psig | 76.4523 | 132.131 | 95.85 | 50.9455 | 91.1825 | 163.274 | 115.737 | 54.516 | Rating and relief valve 150 psig; we hold normal running to 135 |
| K in the hold tube at 205 °F | Pa·sⁿ | 2.1288 | 5.9028 | 2.8643 | 0.0263 | 2.1288 | 5.9028 | 2.8643 | 0.0263 |   |
| Pressure at hold tube outlet | psig | 59.6435 | 89.0945 | 69.9396 | 46.9803 | 67.9969 | 108.726 | 82.3073 | 49.4992 | Product cannot boil: 205 °F needs less than 0 psig to stay liquid |
| Heavier mango |   |   |   |   |   |   |   |   |   |   |
| Pump discharge, 95th percentile °Brix | psig |   | 142.788 |   |   |   | 177.607 |   |   | Still under the 145 psig slow-down point |
| Pump discharge, heaviest lot on record | psig |   | 152.688 |   |   |   | 190.923 |   |   | Over the rating, so the pump slows itself instead |
| Flow that lot would run at | gpm |   | 10.9262 |   |   |   | 5.0556 |   |   | Slower only makes the hold longer, so it is safe |
| Cold line (data book rule: do not exceed the rating with the line at its coldest) |   |   |   |   |   |   |   |   |   |   |
| Friction if the whole line is at pump temperature | psi | 67.2914 | 153.992 | 88.1223 | 7.1548 | 96.34 | 205.448 | 119.675 | 9.7041 | A line that stopped and went cold |
| Pump discharge, cold, at full flow | psig | 109.075 | 195.845 | 129.923 | 48.9821 | 138.124 | 247.301 | 161.476 | 51.5314 | Mango fails. It may never be started cold at run speed |
| Pump discharge, cold, 6 gpm, back-pressure valve open | psig | 56.4283 | 122.297 | 66.7565 | 5.2559 | 69.5681 | 151.248 | 82.3834 | 6.0844 | Locked push-out speed for clearing a cold line to reject |
| Pump P-202, Bay &amp; Gulf BG-60 |   |   |   |   |   |   |   |   |   |   |
| Speed at the locked flow | rpm | 75.6774 | 92.129 | 92.129 | 105.29 | 118.452 | 118.452 | 118.452 | 118.452 | 2% slip. Limit 200 rpm on seeds and pulp |
| Power | HP | 0.9326 | 1.9623 | 1.4235 | 0.8647 | 1.741 | 3.1176 | 2.2099 | 1.0409 | 5 HP motor |
| Can we use P-201? (120 psi maximum differential) |   |   |   |   |   |   |   |   |   |   |
| Pressure over P-201's limit | psi | 0 | 12.1308 | 0 | 0 | 0 | 43.2738 | 0 | 0 | Zero means it could do that product |
| Flow at which P-201 would be at its limit | gpm | 11.5 | 8.5119 | 14 | 16 |   |   |   |   | Estimate: thick mango barely loses pressure when you slow it down |

**Sheet: Utilities**

| Utility loads |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| What Line 2 adds on top of the busiest logged hour in each product's own weeks. |   |   |   |   |   |   |   |   |   |   |
|   |   | AS DESIGNED (Inputs flows and modules) |   |   |   | TEST: 18 gpm, all 44 modules |   |   |   |   |
|   | Unit | Strawberry | Mango | Guava | Passion fruit | Strawberry | Mango | Guava | Passion fruit | How |
| Steam |   |   |   |   |   |   |   |   |   |   |
| Boiler, real capacity at 100 psig and 190 °F feedwater | lb/h | 2596.25 | 2596.25 | 2596.25 | 2596.25 | 2596.25 | 2596.25 | 2596.25 | 2596.25 | Nameplate 2,760 is "from and at 212 °F". The meter reads actual lb/h |
| Busiest logged hour in these weeks | lb/h | 1527 | 869 | 869 | 844 | 1527 | 869 | 869 | 844 | Utility log, weekday 6:00 to 14:59, Line 1 running |
| Steam left for Line 2 | lb/h | 1069.25 | 1727.25 | 1727.25 | 1752.25 | 1069.25 | 1727.25 | 1727.25 | 1752.25 |   |
| STEAM LINE 2 USES | lb/h | 992.638 | 899.069 | 914.039 | 1243.67 | 1553.69 | 1155.95 | 1175.19 | 1399.13 | HW-2 load ÷ heat given up per lb |
| Boiler at that hour | % | 0.9705 | 0.681 | 0.6868 | 0.8041 | 1.1866 | 0.78 | 0.7874 | 0.864 |   |
| Most flow the boiler allows | gpm | 12.3875 | 26.8961 | 26.4556 | 22.5429 | 12.3875 | 26.8961 | 26.4556 | 22.5429 |   |
| Most flow HW-2 allows | gpm | 15.0599 | 20.2419 | 19.9103 | 16.7236 | 15.0599 | 20.2419 | 19.9103 | 16.7236 |   |
| Cooling |   |   |   |   |   |   |   |   |   |   |
| Tower load | % of rated | 0.7773 | 0.7794 | 0.7833 | 0.9343 | 0.9968 | 0.9177 | 0.9233 | 1.0218 | 0.55 MMBtu/h already there plus Line 2 |
| Tower water temperature with Line 2 on | °F | 75.3326 | 86.0918 | 86.1146 | 85.0976 | 76.9585 | 86.8994 | 86.9318 | 85.6471 | Warmer than the log shows, because Line 2 is not in the log |
| Chiller load, peak hour | tons | 25.6465 | 37.7421 | 37.7607 | 28.5675 | 28.3835 | 38 | 38 | 27.5 | Capacity 38.0 |
| Chilled water temperature rise at 40 gpm | °F | 1.2279 | 5.6053 | 5.6764 | 0.6405 | 2.8701 | 5.76 | 5.82 | 0 |   |
| Water velocity in the new utility pipes |   |   |   |   |   |   |   |   |   |   |
| Tower water, 3 in sch 40 | ft/s | 4.3399 |   |   |   |   |   |   |   | 3 in supply and return; under 7 ft/s |
| Chilled water, 2 in sch 40 | ft/s | 3.8244 |   |   |   |   |   |   |   | 2 in supply and return; under 7 ft/s |
| Hot water, 2½ in sch 40 | ft/s | 5.3609 |   |   |   |   |   |   |   | 2½ in supply and return; under 7 ft/s |
| Steam to HW-2, 1½ in sch 40 | ft/s | 101.341 |   |   |   |   |   |   |   | At HW-2 full capacity; under 130 ft/s |
| Why overtime has to be Saturday and not weekday evenings |   |   |   |   |   |   |   |   |   |   |
| After the shift, 15:00 to 18:59 on weekdays | Unit | Logged peak | + Line 2 | Capacity | Fits? |   |   |   |   |   |
| Steam, strawberry weeks (1 to 14) | lb/h | 2298 | 3290.64 | 2596.25 | No |   |   |   |   | Cleaning uses the steam, and the skid needs the line from 14:30 |
| Chiller, mango weeks (20 to 37) | tons | 35.7 | 45.0421 | 38 | No |   |   |   |   | On Saturdays Line 1 is down and neither limit comes close |
| Morning sterilize, 6:00 to 7:00: can the line get hot in time? |   |   |   |   |   |   |   |   |   |   |
| Heater and cooler tubes and shells, 35 modules | Btu/°F | 445.2 |   |   |   |   |   |   |   | About 106 lb stainless each; cooler shells drained |
| Water in the product path and balance tank | Btu/°F | 2116.26 |   |   |   |   |   |   |   | 25 gal in the tank |
| Hot water in the heater shells and loop | Btu/°F | 1212 |   |   |   |   |   |   |   | 57 lb a module |
| Minutes to go from 70 to 205 °F, summer (HW-2 limits) | min | 24.452 |   |   |   |   |   |   |   | Leaves time to hold at temperature. The time and temperature to hold come from Minh; they are not in CTP-26-118 |
| Minutes, strawberry season (boiler limits) | min | 29.7271 |   |   |   |   |   |   |   | Tight in winter. Keep the hot water loop itself warm overnight |

**Sheet: CIP**

| Cleaning Line 2 with CIP-1 |   |   |   |   |   |
|---|---|---|---|---|---|
| Two circuits. 5 ft/s minimum in every tube, checked with ambient rinse water, which is the hardest to push. |   |   |   |   |   |
|   | Unit | Circuit 1: heaters + hold tube | Circuit 2: coolers + filler line + tank | Test: everything in one circuit | How |
| Flow through the tubes | gpm | 102 | 75 | 102 | Set on the skid VFD at commissioning. The 3 in. hold tube needs 101 gpm |
| Flow to balance tank spray ball, at the same time | gpm | 0 | 20 | 0 | Through P-202 at low speed to the return |
| Modules in series |   | 16 | 19 | 35 |   |
| Hold tube in circuit | ft | 140.2 | 0 | 140.2 |   |
| Connecting tube, 2.5 in | ft | 20 | 20 | 40 |   |
| Velocity in 2.5 in tube and modules | ft/s | 7.4181 | 5.4545 | 7.4181 | 5.0 or more |
| Velocity in 3 in hold tube | ft/s | 5.0586 | – | 5.0586 | 5.0 or more |
| Water viscosity, 70 °F | ft²/s | 0 | 0 | 0 | Put 0.41E-05 for the 170 °F caustic |
| Loss per module | ft | 3.4067 | 1.9617 | 3.4067 | Smooth tube (Haaland) × 2.2 corrugation |
| Modules, total | ft | 54.5077 | 37.2716 | 119.236 |   |
| Hold tube | ft | 4.6365 | 0 | 4.6365 | 15% for bends |
| Connecting tube | ft | 1.4405 | 0.8295 | 2.881 |   |
| Velocity in the run to Bay 3 | ft/s | 7.4181 | 6.909 | 7.4181 |   |
| Run from the skid and back, 200 ft of 2.5 in | ft | 14.4048 | 12.6766 | 14.4048 | Skid sheet |
| Valves and instruments | ft | 10 | 10 | 10 | Skid sheet |
| HEAD NEEDED | ft | 84.9894 | 60.7777 | 151.158 |   |
| HEAD THE SKID GIVES AT THAT FLOW | ft | 92.3 | 97.25 | 92.3 | Skid pump curve |
| Spare head | ft | 7.3106 | 36.4723 | -58.8577 | Negative means it will not reach the flow |
| Liquid to fill the circuit | gal | 176.376 | 159.052 | 274.588 | Solution tank is 200 gal |
| Minutes | min | 75 | 75 | 75 | Skid program, each circuit |
| WORKS? |   | Yes | Yes | No | Velocity, head and tank volume together |
| Evening schedule, Monday to Friday |   |   |   |   |   |
| Circuit |   | Start | Finish |   | Note |
| Line 2, circuit 1: heaters and hold tube |   | 14:30 | 15:45 |   | First, before the mango film dries on |
| Line 2, circuit 2: coolers, filler line, tank |   | 15:45 | 17:00 |   |   |
| Line 1 |   | 17:00 | 18:15 |   | Sanitation can put Line 1 first if that suits the crew |
| Spare |   | 18:15 | 18:45 |   | 30 minutes |
| Minutes used of 255 |   | 225 | 30 |   | Used, then spare |
| Steam to heat the cleaning solutions (worst case: fresh caustic and acid for each circuit) |   |   |   |   |   |
| Steam, one Line 2 circuit | lb | 314.99 |   |   | Two 200 gal tanks: 170 °F caustic, 150 °F acid |
| As an average over 75 minutes | lb/h | 251.992 |   |   |   |
| Steam left, busiest evening hour of the year | lb/h | 289.246 |   |   | Just enough at the single worst hour; more than twice what is needed on an average winter evening |
| Steam left, average winter evening (weeks 1 to 14) | lb/h | 615.889 |   |   |   |
| • One circuit does not work: 102 gpm through 35 corrugated modules needs far more head than the skid has, and 75 gpm is too slow for the hold tube. |   |   |   |   |   |
| • No booster pump is needed, so the \$4,750 booster on the quote is left off. |   |   |   |   |   |
| • City water make-up has to keep up with 102 gpm for the 8-minute rinses. Check this when the circuit is commissioned. |   |   |   |   |   |
| • P-202 is bypassed in circuit 1. It turns slowly in circuit 2 to clean itself while it empties the balance tank. |   |   |   |   |   |

**Sheet: Rheology**

| How thick the product is |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The pumping trial sets the mango numbers. The lab report sets the other three. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pumping trial, June 24 and July 16 (60 ft of 1.870 in ID level tube) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PG-2 zero error, psi |   |   | 1.5 | PG-2 reads 1.5 psi high with the pump off (runs Z1, Z2; Z3 agrees). Added back below. |   |   |   |   |   |   |   |   |   |   |
| Run | Product | Temp, °F | Net lb | Seconds | PG-1, psi | PG-2, psi | Flow, gpm | True loss, psi | K, Pa·sⁿ | Note |   |   |   |   |
| M1 | Mango | 79 | 428 | 364 | 15.5 | 5.6 | 7.9077 | 11.4 | 14.511 | K solved at the lab value of n |   |   |   |   |
| M2 | Mango | 79 | 415 | 231 | 17.6 | 6.1 | 12.0821 | 13 | 14.6335 |   |   |   |   |   |
| M3 | Mango | 80 | 413 | 171 | 18.8 | 6.5 | 16.2427 | 13.8 | 14.2565 |   |   |   |   |   |
| M4 | Mango | 79 | 430 | 241 | 17.3 | 6 | 11.9993 | 12.8 | 14.4371 |   |   |   |   |   |
| M5 | Mango | 124 | 450 | 250 | 12.2 | 4.7 | 12.1054 | 9 | 10.1252 |   |   |   |   |   |
| M6 | Mango | 125 | 448 | 185 | 13.3 | 5.1 | 16.2859 | 9.7 | 10.0132 |   |   |   |   |   |
| G1 | Guava | 77 | 444 | 384 | 9.7 | 4.5 | 8.0003 | 6.7 | 6.5219 | Same lot as the lab sample: trial and lab agree, so the method is sound |   |   |   |   |
| G2 | Guava | 77 | 443 | 251 | 11.3 | 4.9 | 12.212 | 7.9 | 6.6039 |   |   |   |   |   |
| G3 | Guava | 78 | 431 | 183 | 12.4 | 5.2 | 16.296 | 8.7 | 6.5552 |   |   |   |   |   |
| Power law constants used in the design:  shear stress = K · (shear rate)ⁿ |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Strawberry | Mango | Guava | Passion fruit |   | °C | 1/T, 1/K |   |   |   | ln K (helper) |   |   |   |
| Lab K, 25 °C | 4.56 | 8.15 | 6.57 | 0.0895 |   | 25 | 0.0034 |   |   |   | 1.5173 | 2.098 | 1.8825 | -2.4135 |
| Lab K, 50 °C | 3.37 | 5.62 | 4.74 | 0.0547 |   | 50 | 0.0031 |   |   |   | 1.2149 | 1.7263 | 1.556 | -2.9059 |
| Lab K, 80 °C | 2.46 | 3.88 | 3.35 | 0.0333 |   | 80 | 0.0028 |   |   |   | 0.9002 | 1.3558 | 1.209 | -3.4022 |
| Lab °Brix | 8.9 | 13.2 | 9.8 | 14.1 |   |   |   |   |   |   |   |   |   |   |
| n | 0.32 | 0.29 | 0.36 | 0.75 |   |   |   |   |   |   |   |   |   |   |
| Temp. factor B, K | 1181.52 | 1420.81 | 1289.51 | 1892.71 |   |   |   |   |   |   |   |   |   |   |
| K at 25 °C, used | 4.5664 | 14.7779 | 6.5879 | 0.0895 |   |   |   |   |   |   |   |   |   |   |
| K, lab mango as is |   | 8.1418 |   |   |   |   |   |   |   |   |   |   |   |   |
| Brix exponent |   | 2.4125 |   |   |   |   |   |   |   |   |   |   |   |   |
| Trial K ÷ lab K |   | 1.8151 | 0.9985 |   |   |   |   |   |   |   |   |   |   |   |
| Why not the lab mango: it was the first boat, picked green, 13.2 °Brix. What we pack runs 16 to 18.5 °Brix. The trial lot was 16.9. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The real mango is about 1.8 times as thick as the lab sample. Sizing on the lab report would pass at 18 gpm and then lift the relief valve. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The Brix exponent rests on two lots, so treat the heavy-lot pressures as estimates. Checking one 18 °Brix lot this season would firm them up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wall shear in the trial (47 to 98 1/s) covers the running range in the Kestrel tube, so no extrapolation in flow is needed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: pH**

| Acidity: what the process letter lets us run |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Counts are live formulas on the QA lots sheet, January 2024 to August 2026. |   |   |   |   |   |   |   |
| Product | Lots | Lowest pH | Highest pH | 4.20 or below (60 s) | 4.21 to 4.50 (120 s) | Above 4.50 (not allowed) | What we do |
| Strawberry | 337 | 3.21 | 3.64 | 337 | 0 | 0 | 60 s band |
| Mango | 412 | 3.54 | 4.71 | 357 | 50 | 5 | 120 s band for every lot. Check pH before pumping; above 4.50 goes to frozen pails as it does now |
| Guava | 92 | 3.63 | 3.99 | 92 | 0 | 0 | 60 s band |
| Passion fruit | 104 | 2.85 | 3.13 | 104 | 0 | 0 | 60 s band |
| Mamey | 22 | 6.1 | 6.52 | 0 | 0 | 22 | Not on Line 2. Every lot is low-acid |
| Why mango always gets 120 seconds |   |   |   |   |   |   |   |
| • 50 of 412 mango lots (12%) fall in the 4.21 to 4.50 band. They turn up in every month from May to September, and 49 of 258 mango days had at least one. |   |   |   |   |   |   |   |
| • Switching hold times by lot is what Olga does not want, and one tube long enough for the 120 s band covers everything else. |   |   |   |   |   |   |   |
| • We cannot add acid to bring mango down: Mangrove Key RM-214 forbids it, and the spot sales carry the same label. |   |   |   |   |   |   |   |
| Why Line 2 cannot make mamey safe for ambient storage |   |   |   |   |   |   |   |
| Product temp., °F |   | Minutes to equal 3 min at 250 °F |   |   |   |   |   |
| 203 |   | 1225.27 |   |   |   |   |   |
| 225 |   | 73.4531 |   |   |   |   |   |
| • Above pH 4.6, botulinum spores can grow in a sealed drum at room temperature. The usual minimum is 3 minutes at 250 °F or equal (z = 18 °F). |   |   |   |   |   |   |   |
| • 203 °F is our hold temperature. 225 °F is about the hottest we could get with 230 °F water. Neither is practical. |   |   |   |   |   |   |   |
| • Ambient mamey would need a different line and a filed low-acid process, or acid added to the fruit under a new process letter. |   |   |   |   |   |   |   |

**Sheet: Parts**

| What to buy |   |   |   |   |   |
|---|---|---|---|---|---|
| Prices from Bay &amp; Gulf quotation Q-60418, August 12, good for 45 days (to September 26). Freight and tax extra. |   |   |   |   |   |
| Item | Tag | Qty | Unit price | Cost | Why |
| Rotary lobe pump BG-60, 5 HP, for VFD | P-202 | 1 | 10860 | 10860 | P-201 stops at 120 psi; mango needs more |
| Balance tank, 75 gal, covered, spray ball, level | TK-201 | 1 | 4120 | 4120 | About 5 minutes of feed |
| 3.0 in tube, 7 lengths × 20 ft, cut to 19 ft | HT-201 | 140 | 22.4 | 3136 | Hold tube |
| 3.0 in 180° return bends | HT-201 | 6 | 104 | 624 | Hold tube |
| 2.5 in tube, 3 lengths × 20 ft |   | 60 | 17.9 | 1074 | 40 ft connecting tube plus cleaning jumpers |
| 2.5 in 180° return bends |   | 4 | 78 | 312 | Turns in the connecting tube |
| Flow diversion valve, 2.5 in, fail to divert | FDV-201 | 1 | 3480 | 3480 | Keeps short-cooked product from the filler |
| Back-pressure valve, 2.5 in, 15 to 100 psig | BPV-201 | 1 | 2310 | 2310 | Keeps product above the cooling-water pressure |
| Magnetic flow meter, 2.5 in | FE-201 | 1 | 3180 | 3180 | Proves the hold time |
| RTD, dual element | TE-202 to 205 | 4 | 410 | 1640 | Heater out, hold out, cooler out, filler in |
| Pressure transmitter, 0 to 200 psig | PIT-201 to 204 | 4 | 690 | 2760 | Pump, hold tube, cooler out, filler in |
| Recorder-controller, 4 pen | UR-201 | 1 | 5650 | 5650 | Letter: record the critical factors. 7 weeks delivery |
| Quoted parts, total |   |   |   | 39146 |   |
| On the quote but not needed |   |   |   |   |   |
| Centrifugal booster, \$4,750 | The skid cleans both circuits without it |   |   |   |   |
| New relief valve, \$980 | RV-201 came with the lot, set at 150 psig. Have it bench-tested and tagged before start-up |   |   |   |   |
| BG-30 pump, \$7,940 | Would run mango at about 215 rpm against a 250 limit and passion fruit right at it. BG-60 has room and 2.5 in. ports |   |   |   |   |
| BG-130, BG-220 pumps | 150 psi limit, no margin over the relief setting, and more money |   |   |   |   |
| Needed but not on the quote: Terry to price (left blank) |   |   |   |   |   |
| Control valves: hot water steam valve is on HW-2; tower and chilled water valves are new (3 in, 2 in) |   |   |   |   |   |
| Strainers, isolation and drain valves, gauges on the utility side |   |   |   |   |   |
| PIT-501 on the chilled water supply (utility grade) |   |   |   |   |   |
| Product-to-CIP swing elbows with position switches (5), reducers 3.0 × 2.5 (2), two sanitary shut-off valves |   |   |   |   |   |
| Hold tube rack, supports, 1 in. insulation with cover |   |   |   |   |   |
| VFD for P-202, panel, wiring, air supply |   |   |   |   |   |
| Utility pipe: 3 in tower, 2 in chilled, 2½ in hot water, 1½ in steam, 1 in condensate |   |   |   |   |   |
| Total with Terry's prices |   |   |   | 39146 |   |

**Sheet: Assumptions**

| What was assumed, and corrections made to the source data |   |   |   |
|---|---|---|---|
| # | Assumption or correction | Why, and what it changes | Who can confirm |
| 1 | Mango thickness comes from the June 24 trial, not lab report HF-26-0733. | Lab lot was 13.2 °Brix, picked green. We pack 16 to 18.5. Real mango is about 1.8 times thicker. | Rebecca Alvarado |
| 2 | 1.5 psi is added back to every trial pressure loss. | PG-2 read 1.5 psi with the pump off. Guava then matches the lab within 1%. | Terry Rogers |
| 3 | Boiler capacity is 2,596 lb/h, not 2,760. | 2,760 is "from and at 212 °F". Corrected to 100 psig steam and 190 °F feedwater. | Terry Rogers |
| 4 | Utility peaks are the highest weekday hour in each product's own weeks, last season. | Assumes 2027 looks like the log. Citrus ended April 30 and began November 17 in the log. If it overlaps passion fruit, the boiler holds that product to about 14 gpm. | Ama Andrews, Terry Rogers |
| 5 | Tower water is warmer than the log shows. | The log has no Line 2 in it. The manufacturer's table is used at the combined load. | Tower supplier |
| 6 | Hold tube outlet is run at 205 °F, with divert at 203.5 °F. | Letter minimum is 203 °F and the element may be off by 0.5 °F. | Minh Collins |
| 7 | Fastest particle = average × (3n+1)/(n+1), and product swells about 4% when hot. | Standard laminar power-law profile. Minh has to accept it. At a factor of 2.0, mango would need two more passes; the rack has room. | Minh Collins |
| 8 | Cooler outlet is held at 40 psig, 6 psi above the chilled water. | Tower and chilled water are not sterile. If a tube leaks, product goes out, water does not come in. | Minh Collins |
| 9 | Normal running is held to 135 psig. | 90% of the 150 psig relief setting, so the valve does not weep. | Terry Rogers |
| 10 | "Line at its coldest" is read as a line that stopped and cooled to pump temperature. | At 14 gpm cold mango would go well over 150 psig. The controls block that and allow only 6 gpm to reject with the back-pressure valve open. In normal starts the line is already hot from sterilizing. | Kestrel data book, section 5 |
| 11 | Wall-temperature effect on pressure is left out. | It lowers the heater loss and raises the cooler loss by a few percent each; they roughly cancel. | Commissioning data |
| 12 | The 2.5 in. run from the CIP skid to Bay 3 is in place. | The skid sheet describes it. If it is not there, add about 200 ft of 2.5 in. tube. | Terry Rogers |
| 13 | 5 ft/s is the minimum cleaning velocity. | Common sanitary practice; no figure was in the folder. | Olga Dubois |
| 14 | The filler cleans itself or is the last item in circuit 2. | No filler data in the folder. Anything it adds to circuit 2 has over 35 ft of spare head. | Filler builder |
| 15 | The plan's 7 hours a day are fully run, with no stops. | The plan gives no stop allowance. Change "share of production time" on Inputs to test one. | Joseph Vasquez |
| 16 | First and last product of the day balance out. | About 225 gal fills the line at 7:00; the same 225 gal is pushed out after 14:00, inside the half hour in the plan. | Commissioning data |
| 17 | Same five mamey weeks as the plan, all left in frozen pails. | pH 6.10 to 6.52. Outside the letter. Hours on Line 2 are zero. | Olga Dubois |
| 18 | Kestrel U values are used as printed. | They include four hours of fouling; our runs are seven. At 5% less than book, the worst summer hour puts mango at 95 °F and guava just over. Nine spare modules are the fallback, at 2 to 3 psi each on mango. | Commissioning data |

… (2 more sheets in the original file: Utility log, QA lots)

## Line2\_PID.pdf

[Open the file](output/Line2_PID.pdf) · PDF, 59 KB

```
LINE 2 PURÉE PASTEURIZER
PIPING AND INSTRUMENTATION DIAGRAM
Flow is left to right. Not to scale. Heavy black line is product.
TK-201
balance tank
75 gal, covered
spray
HV-206
1½" CIP
City water 1½"
HV-205
air gap
PURÉE from finisher / juice tank, 2½"-P-200
LIT
201
HV-201
P-202
BG-60, 5 HP
SC
202
VFD
M
FE-201
2½"
FIT
201
FIC
201
2
PIT
201
4
SE-1
SE-2
RV-201
150 psig
to drain
2½"-P-201
FRAME 1
H1–H11
FRAME 2
H12–H16 (6 spare)
E-201 HEATER, 16 MODULES
TE
202
TIC
202
HT-201 HOLD TUBE, 3.0" OD, 140 ft
7 passes × 19 ft + 6 bends. Insulated, no heat.
Slope up ¼ in/ft, inlet to outlet
2½×3
3×2½
TE
203
1
dual
PIT
202
3
SE-3
SE-4
FRAME 3
T1–T11
FRAME 4
T12–T16
FRAME 4
C1–C3, 3 spare
E-202 TOWER COOLER, 16 MODULES
E-203 CHILLED, 3
2½"-P-204
TE
204
6
PIT
203
3
BPV-201
40 psig
PIC
203
S
FDV-201
fails to divert
I
1,2,3,5,6,7,8,9
XV-232
XV-231
REJECT
drum
TE
205
PIT
204
5
SE-5
FL-201
2-head
aseptic
filler
10–20 psig
75–95 °F
filler
return
2½"-DV-205 divert: to tank when sterilizing
2½"-DV-205
2½"-CS-601 CIP supply
2½"-CR-602 CIP return
2½"-CR-602
CIP-1 SKID
existing, 2 × 200 gal
pump 7.5 HP
No booster needed
HW-2 (from lot)
HOT WATER SET, 1.25 MMBtu/h
E-301
steam / water
HV-301
STEAM, 100 psig
1½"-ST-301 from B-1
S
strainer
TV-301 FC
T
trap
1"-CN-302 condensate return
P-301, 80 gpm
X-301
TE
301
RV-301, 75 psig max
TIC-202 sets hot
water through TV-301
2½"-HW-303
230 °F max
2½"-HW-304
to P-301
hot water runs against the product
TOWER WATER
30 psig, 100 gpm
TOWER RETURN
22 psig
HV-401
S
strainer
TV-401
FO
TI
401
PI
401
HV-402
TI
402
PI
402
3"-TW-401
3"-TW-402
CHILLED WATER, 45 °F, 40 gpm
34 psig
27 psig
supply
return
HV-501
HV-502
PIT
501
3
TV-501 FC
TI
501
TI
502
2"-CH-501
2"-CH-502
TIC
204
trims TV-501, then TV-401,
to hold 90 °F fill
CONTROL PANEL, UR-201
4-pen recorder-controller. Records hold outlet
temperature, flow, hold tube pressure and
FDV-201 position, every production day.
Four locked recipes. QA holds the key.
The operator picks the product, not the flow.
Instruments with a line through the circle
are panel functions. All others are in the
field. Yellow diamonds are interlocks;
see table 4.
1. INSTRUMENTS AND WIRING
Tag
Where
Type, range, signal
Setting
LIT-201
TK-201
level, 4–20 mA
low-low stops P-202
SC-202
P-202 drive
VFD, 4–20 mA, run/fault
max speed locked by recipe
FIT-201
P-202 discharge
0–30 gpm, 4–20 mA
divert 3% over recipe flow
PIT-201
P-202 discharge
0–200 psig, 4–20 mA
slow 145, stop 148 psig
TE-202
heater outlet
RTD, 50–250 °F
control 206 °F
TE-203 A/B
hold tube outlet
dual RTD, ±0.5 °F
run 205, alarm 204, divert 203.5 °F
PIT-202
hold tube outlet
0–200 psig, 4–20 mA
record; divert under 35 psig
TE-204
cooler outlet
RTD, 30–250 °F
run 90, alarm 75 and 95, divert 100 °F
PIT-203
cooler outlet
0–200 psig, 4–20 mA
control 40 psig
TE-205
filler inlet
RTD, 50–250 °F
proves sterilize temperature
PIT-204
filler inlet
0–200 psig, 4–20 mA
run 10–20, divert over 25 psig
TE-301
hot water supply
RTD, 50–250 °F
high limit 230 °F
PIT-501
chilled supply
0–60 psig, 4–20 mA
compare with PIT-203
ZS-211 to 215
SE-1 to SE-5
5 switches, 24 V
see interlock 7
FDV-201
before filler
solenoid + 2 switches
power or air loss = divert
XV-231, 232
divert line
solenoid + 1 switch ea.
one is always open
TV-301, 401, 501
steam, tower, chilled
4–20 mA positioner
fail closed, open, closed
BPV-201
cooler outlet
air loaded, 4–20 mA
air loss opens it, then I-3 diverts
2. RECIPES (locked)
Product
Flow, gpm
P-202, rpm
Divert over, gpm
Min. hold at divert, s
P-202 disch., psig
Strawberry
11.5
76
11.8
154 (needs 60)
76
Mango
14.0
92
14.4
130 (needs 120)
132
Guava
14.0
92
14.4
124 (needs 60)
96
Passion fruit
16.0
105
16.5
89 (needs 60)
51
3. LINES
Line
Service
Size and material
Rating
P-200 to 204
Product
2½" × 0.065 wall 316L
150 psig
HT-201
Hold tube
3" × 0.065 wall 316L
150 psig
DV-205
Divert
2½" OD 316L
150 psig
CS-601
CIP supply
2½" OD 316L
150 psig
CR-602
CIP return
2½" OD 316L
150 psig
ST-301
Steam
1½" sch 40 steel
150 psig
CN-302
Condensate
1" sch 80 steel
150 psig
HW-303, 304
Hot water, 80 gpm
2½" sch 40 steel
75 psig
TW-401, 402
Tower, 100 gpm
3" sch 40 or PVC
75 psig
CH-501, 502
Chilled, 40 gpm
2" sch 40, insulated
75 psig
5. CLEANING CIRCUITS (75 min each)
Circuit 1, 102 gpm: CS-601, SE-2, H1–H16, HT-201, SE-3, CR-602
Circuit 2, 75 gpm: CS-601, SE-4, T1–T16, C1–C3, BPV-201 (open),
FDV-201, SE-5 and filler, CR-602. At the same time 20 gpm to the
TK-201 spray ball, out through P-202 at low speed and SE-1.
Both ports of FDV-201 are stroked in circuit 2 so DV-205 is cleaned.
5 ft/s minimum everywhere: 101 gpm in the 3" tube, 69 in the 2½".
6. STERILIZING, 6:00 TO 7:00
City water fills TK-201. P-202 circulates it, heated by E-201, through
HT-201, E-202, E-203, BPV-201 and FDV-201, then back by DV-205.
FDV-201 goes forward to the filler when TE-204 and TE-205 hold.
Temperature and time: to come from Collins and the filler builder.
4. INTERLOCKS
No.
If
Then
1
TE-203 (either element) under 203.5 °F
FDV-201 diverts and stays there until the line
is sterilized again and QA resets it
2
FIT-201 over recipe flow + 3%
FDV-201 diverts, same reset
3
PIT-203 less than 2 psi above PIT-501,
or PIT-202 under 35 psig
FDV-201 diverts, same reset. Alarm at 4 psi
above PIT-501
4
PIT-201 at 145 / 148 psig
P-202 slows down / stops. RV-201 lifts at 150
5
PIT-204 over 25 psig, or filler not ready
FDV-201 diverts
6
TE-204 over 100 °F
FDV-201 diverts
7
Any SE-1 to SE-5 not in the RUN position
P-202 will not run product; FDV-201 stays in divert
8
P-202 stops, or power or air is lost
TV-301, TV-501 close; FDV-201 diverts
9
Line not yet sterilized, or cold with
product in it
Recipe flow is blocked. CLEAR mode only:
6 gpm, BPV-201 open, XV-232 to reject
NOTES FOR THE CREW
A. Join product side in series only. Never run modules in parallel.
B. Water enters each bank at the product OUTLET end. Frames drain to the product inlet.
C. TE-203 goes end-on in a tee at the outlet: a 3 in well will not fit across a 3 in tube.
D. Hold time is counted from the rack inlet to TE-203. Do not change a length or pass.
E. Sterilizing: tower and chilled shells valved off, drained and vented, so they cannot trap water.
F. RV-201 came with the lot. Bench-test at 150 psig. No valve between it and H1.
G. XV-232 open in RUN; XV-231 open for sterilizing and for cleaning DV-205.
H. Confirm HW-2 has a relief valve at 75 psig or less (shell rating). Loop runs at 35 psig.
I. Utility side: a drain at each low point, a vent at each high point.
J. Product side drains at SE-2 and SE-4 with the elbows off.
LEGEND
Product
Hot water
Steam, condensate
Tower water
Chilled water
CIP
Divert
Control signal
Hand valve
Control valve
Swing elbow, switched
4
Interlock number
Joined. No dot = no join
FC / FO fails closed / open
SE elbows: one position feeds the line, the other opens
it to CIP. Product and CIP can never be joined at once.
Alafia Fruit Growers Cooperative, Tampa
Line 2 purée pasteurizer, Bay 3
P&ID: balance tank to aseptic filler
Drawing
L2-PID-001
Rev
A, for approval
Work order
WO-26-0817
Date
August 28, 2026
Sheet
1 of 1, 11 × 17
Scale
None
Drawn by
Checked by
Approved, operations
Approved, QA
Hold until Collins Thermal Process confirms the hold
tube by letter (CTP-26-118, section 2).
```
