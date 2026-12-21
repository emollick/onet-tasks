# Specify a battery-electric crew coach

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › demanding assignment for O\*NET task 19636

> **O\*NET task:** Develop specifications for vehicles powered by alternative fuels or alternative power methods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the battery, drive and charging for an electric commuter coach over a mountain pass, and write its full technical specification. |
|:---|:---|
| Employer (invented) | Picacho Coach & Body Works, Inc., Las Cruces, NM |
| To hand over | Word vehicle specification, Excel sizing workbook and one-page Word memo |
| Time a person needs from scratch | **74 hours** (three estimates: 70, 74, 76) |
| Left for a person after the AI | **55 minutes**, so 98.8% of a person's time is saved (three judges: 49 minutes, 55 minutes, 1 hour 55 minutes) |
| Mistakes that matter | **3**, and 4 harmless slips |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Engineering Work Order EWO-26-0187**
>
> | | |
> |---|---|
> | **Organization** | Picacho Coach & Body Works, Inc., Las Cruces, NM |
> | **Opened** | Friday, 6 February 2026 |
> | **Requested by** | Barbara Johnston, Director of Product Engineering |
> | **Assigned to** | Vehicle Integration |
> | **Customer** | Jornada Range Services, LLC (solicitation JRS-RFP-26-014) |
> | **Required** | Friday, 20 February 2026 |
> | **Priority** | 1 |
>
> **Subject: Vehicle Technical Specification, Model 33E battery-electric crew coach**
>
> Jornada Range Services intends to replace its six Model 33D diesel coaches with battery-electric coaches on the Las Cruces to Post route. We will offer a Model 33E built on the 33D chassis and body. You are requested to select the configuration and prepare the specification for release.
>
> The specification will be attached to our technical proposal, due to the customer on 13 March 2026, and will become part of the contract if we are awarded the work. Purchasing will also use it to place orders with the battery, drive, climate and charging suppliers. It must therefore be complete enough to buy from, build to and test against.
>
> Please deliver the following:
>
> 1. **TS-33E Rev A, Vehicle Technical Specification (Word, .docx).** Follow the document rules and section order of TS-33D Rev F. Include the response to each numbered requirement in JRS-VR-2601.
> 2. **Sizing workbook (Excel, .xlsx).** Show the energy, charging, grade performance, and weight and axle load calculations that support the specification, with working formulas and stated assumptions, so that Mr. Andrews and Mr. Diaz can check them.
> 3. **Release memorandum, one page (Word, .docx), addressed to me.** State the configuration you have specified and why, and anything I must raise with the customer before we submit.
>
> Select from the components in the supplier data package. If you depart from them, give the reason. Pricing is not part of this work order. Mr. Valdez will prepare it from your specification.
>
> All source documents are in the work order folder. The customer and the suppliers are not to be contacted at this stage. Where you must make an assumption, state it in the workbook.
>
> Barbara Johnston  
> Director of Product Engineering

Files that came with it ([all of them as text](inputs-as-text.md)):

- [33D\_Mass\_Properties\_Rev\_H.xlsx](inputs/33D_Mass_Properties_Rev_H.xlsx) · Excel workbook, 14 KB
- [33E\_Auxiliary\_Loads.xlsx](inputs/33E_Auxiliary_Loads.xlsx) · Excel workbook, 6 KB
- [33E\_Supplier\_Data\_Package.pdf](inputs/33E_Supplier_Data_Package.pdf) · PDF, 12 KB
- [CD-0417\_Coastdown\_Report.pdf](inputs/CD-0417_Coastdown_Report.pdf) · PDF, 4 KB
- [Email\_33E\_Configuration\_2026-02-06.eml](inputs/Email_33E_Configuration_2026-02-06.eml) · email, 3 KB
- [JRS-VR-2601\_Vehicle\_Requirements.docx](inputs/JRS-VR-2601_Vehicle_Requirements.docx) · Word document, 40 KB
- [JRS\_Block\_Schedule\_and\_Yard\_Power.xlsx](inputs/JRS_Block_Schedule_and_Yard_Power.xlsx) · Excel workbook, 9 KB
- [Pass\_Weather\_Station\_2025.csv](inputs/Pass_Weather_Station_2025.csv) · CSV table, 353 KB
- [SK-3310\_Battery\_Bay\_Arrangement.pdf](inputs/SK-3310_Battery_Bay_Arrangement.pdf) · PDF, 44 KB
- [TS-33D\_Rev\_F\_Vehicle\_Specification.docx](inputs/TS-33D_Rev_F_Vehicle_Specification.docx) · Word document, 45 KB
- [Trip\_Log\_2025.csv](inputs/Trip_Log_2025.csv) · CSV table, 497 KB
- [US70\_Route\_Profile.csv](inputs/US70_Route_Profile.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [33E\_Release\_Memorandum.docx](output/33E_Release_Memorandum.docx) · Word document, 40 KB
- [33E\_Sizing\_Workbook.xlsx](output/33E_Sizing_Workbook.xlsx) · Excel workbook, 1.6 MB
- [TS-33E\_Rev\_A\_Vehicle\_Specification.docx](output/TS-33E_Rev_A_Vehicle_Specification.docx) · Word document, 58 KB

33E\_Release\_Memorandum.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="33E_Release_Memorandum.docx, page 1" width="300"></a>

TS-33E\_Rev\_A\_Vehicle\_Specification.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="TS-33E_Rev_A_Vehicle_Specification.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> I've prepared the TS-33E Rev A specification, the sizing workbook, and your one-page release memorandum. The coach can carry full loads on every block through year 8. That holds only if JRS accepts four exceptions and installs DC fast charging at its yard.
>
> **Configuration:** six SB-65 packs (390 kWh), HD-350 drive with a 5.57 axle ratio, HP-60R heat pump, BR-120 brake resistor, 150 kW DC inlet at the left rear, and load range H tires. All of it comes from the supplier package. The on-board AC charger is left out.
>
> **Raise with JRS before 13 March**
> - **R-10, overnight charging only:** this is not possible within 33,000 lb. The coaches must also charge at the yard in the existing midday layovers.
> - **R-18, the Level 2 stations they bought:** they supply about two-thirds of what a four-trip coach needs each day. JRS must provide 150 kW DC stations. With load control, these fit the existing electrical service.
> - **R-12, 50 mph over the pass:** we offer 40 mph and calculate 43, about what the diesels do loaded today. The memorandum gives a fallback if they insist on 50.
> - **R-27, one bus per block:** a coach kept on B3 would use up its battery warranty in about 6.3 years, so all six must rotate.
>
> **Thin margins**
> - **Charge:** after two round trips on a 20 F day in year 8, the coach returns with 16.8 percent against the 15 percent limit.
> - **Weight:** the worst load is 250 lb under GVWR.
>
> **Before you sign**
> - **Federal standards list:** I could not check it against the current regulations. It adds several standards that TS-33D does not cite, including rollover and stability control. Ms. Warren needs to confirm it.
> - **Limits I set:** where no source gave a figure, such as some response times, clearances and service times, I used engineering judgment. Mr. Andrews and Mr. Diaz should review those.
> - **Names and open items:** the "Prepared by" and "Checked by" names are blank for you to fill in. I proposed the owners and dates for the twelve open items in Appendix C, so please confirm them.
> - **Pasted values in the workbook:** the what-if tables and the 2025 daily replay are recorded results and will not update. They are labelled as such; the main calculations are live formulas.
>
> Mr. Valdez should price from TS-33E, not his 5 February list. The HD-250 on that list cannot hold the 6 percent grade once its 60-second peak runs out.
>
> Files are in output/:
> - TS-33E_Rev_A_Vehicle_Specification.docx
> - 33E_Sizing_Workbook.xlsx
> - 33E_Release_Memorandum.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **49 minutes**. The design choice, calculations and exceptions are sound. But this becomes a contract, and the customer penalizes overpromising. A few sentences overstate performance, one standard is wrong, and one charging requirement cannot be met by an aged battery.
  - Correct the claim that the climb matches today's: say that in strong west wind the new coach falls well below the diesels' speed, in the customer response and memorandum. (20 minutes)
  - Change the customer's 15 percent charge promise to admit it also falls short at about 105 F in winds above roughly 33 mph. (10 minutes)
  - Replace the car and van rescue sheet standard with the bus and coach one, ISO 17840-2, in the documents list and the firefighter requirement. (7 minutes)
  - State that the 215 kWh charging requirement applies to a new battery, and add a suitable figure for an aged one. (12 minutes)
- **55 minutes** (counts). The design, calculations and customer exceptions are sound and nearly ready. A few contract statements need correcting first, because the customer penalises overpromising and would be held to a wrong standard and an unachievable charging figure.
  - Correct the climb-speed answer (R-12) and memorandum: in strong west wind the loaded coach is slower than today's diesels, which held 37 to 40 mph. (25 minutes)
  - Reword the charging requirement (5.21) to state battery age, with a separate achievable figure for an aged battery, which cannot take 215 kWh from 33 percent. (15 minutes)
  - Tell the customer, in answers R-11 and R-16, that charge can also fall to 13 to 15 percent on very hot days with strong wind. (10 minutes)
  - Replace the car and van rescue-sheet standard with the bus and coach one, ISO 17840-2, in the standards table and requirement 11.6. (5 minutes)
- **1 hour 55 minutes**. The design choice, calculations and exceptions are sound and well explained. But the specification becomes a contract, and a few statements promise too much or cite the wrong standard, to a customer who penalizes overpromising.
  - Tell the customer, in the climb-speed answer and the memorandum, that in strong west wind the loaded coach climbs slower than today's diesels, about 32 against 37 to 40 mph. (25 minutes)
  - Have the compliance lead check the list of federal safety standards against current regulations, since the author could not and it becomes part of the contract. (60 minutes)
  - Correct the promise of 15 percent charge on every return, adding that very hot days with strong wind can also bring an old battery below it. (10 minutes)
  - State that the fast-charging test applies to a new battery, and give a lower figure for an aged one, which cannot hold the energy demanded. (15 minutes)
  - Change the firefighters' rescue sheet standard from the car version to the bus version, in the standards table and the safety equipment requirement. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The customer is told the climb will be about the same as today. In strong west wind the new coach drops to about 32 mph fully loaded, while today's diesels held 37 to 40 mph. Neither the specification nor the memorandum says so. *(reasoning or advice)*
2. The rescue sheet for firefighters is specified to ISO 17840-1, which covers cars and light vans. Buses and coaches come under ISO 17840-2, which is never cited, so the contract calls for the wrong format. *(fact or figure)*
3. The customer response promises at least 15 percent charge on every return and admits a shortfall only on very cold, windy days. The workbook also shows 13 to 15 percent at 105 F in winds of 35 to 40 mph, which the response omits. *(missing)*

Slips that would do no harm:

1. The charging test requires 215 kWh to be added from 33 percent charge without stating battery age. A battery at the end of its warranty has room for only about 188 kWh from there, so the requirement works only for a new one. *(reasoning or advice)*
2. The memorandum says the axle ratio is the only change from the diesel coach's running gear. The tires also change to a heavier load range at higher pressure, and the front axle rating rises, as the same page shows. *(fact or figure)*
3. The workbook says its 0.85 wind factor comes from a standard height rule at mid-body height. That rule gives about 0.77. The value is still supported by the fuel records, so only the stated reason is wrong. *(reasoning or advice)*
4. The memorandum's list of federal standards added since the diesel specification leaves out 571.217a, on bus window glazing, which the new specification does add. *(missing)*

The verdict: The design is sound: battery, drive, charging and weight choices are well supported, and the four exceptions are stated openly. Before it goes out, correct the claim that the climb matches today's, the wrong rescue-sheet standard and the omitted hot-weather charge shortfall.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It picks a buildable configuration, proves it with a live step-by-step route model, and openly states four exceptions with reasons and alternatives. | It picks a configuration that works within weight, proves it with live calculations, and openly tells the customer which four requirements cannot be met. | It picks a build that works in year 8, proves it with live calculations, and openly takes four reasoned exceptions to the customer's requirements. |
| What holds it back | The customer response says the climb matches today's coaches without admitting they were faster in strong wind, and the rescue sheet standard is the wrong part. | The customer response says the climb will match today's coaches without admitting they hold noticeably more speed in strong west wind. | The customer response says climbs will match today's diesels and omits the strong-wind comparison and the hot, windy charge shortfall. |
| Why this grade | It avoids the traps in the salesman's draft, answers all 28 requirements and backs its choices with checkable calculations. The errors are a few sentences and one citation, correctable before submission, and leave the design unchanged. | It avoids the traps in the file: the undersized drive, slow chargers, tire overload and battery warranty limit. The specification can be bought from and tested against. The wrong rescue-sheet standard and two overstated customer answers are quick corrections. | The configuration is sound, the specification can be bought from and tested against, and the hard customer issues are raised plainly. A few sentences and one wrong rescue-sheet standard need correcting before submission, but the design stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the route energy model independently from the route CSV, CD-0417 and the supplier data: 117 kWh per round trip at 20 F and 16.2 percent SOC in year 8, against 116 kWh and 16.8 percent in the work. Agrees.
- Recalculated the workbook in LibreOffice with changed inputs (60 mph cap, rolling resistance up 16 percent, 50 percent recovery, 15 and 40 mph wind, six stops). The pasted what-if values reproduce.
- Checked curb weight, Load A and Load B, axle loads, GAWRs and bay choice against the mass properties file and SK-3310. All correct (32,750 / 12,741 / 20,009 lb).
- Checked climb speed, 20 percent start, motor rpm at 70 mph, descent power and BR-120 capacity. Correct in still air.
- Checked the yard limit (399 less 148 gives 251 kVA) and the charging simulation. Every coach is full, or within 0.3 percent of full, when it unplugs.
- Checked warranty throughput (6.3 years on B3, 120 MWh rotated) and 12-year mileage (524,400). Correct.
- Recomputed trip log and weather statistics: 13 late arrivals, 8 exhaust-brake trips averaging 47 minutes, 43 mph mean slowest speed, 17.9 mph highest wind below 32 F. Correct.
- Compared the workbook's replayed 2025 climb speeds with the diesel log on the same windy afternoons. The 33E is well slower than the present coaches.
- Checked that every numbered requirement has one 'shall' and that all T-coded requirements are closed in section 15. All 143 pass.
- Checked that all 28 JRS requirements are answered and that cited standards suit the vehicle. The ISO 17840 part is wrong.
- Viewed the memo page, all 14 specification pages and the first 8 of 14 workbook page images. The memo is one page, and nothing overlaps or is cut off.

Inspector 2:

- Rebuilt the route energy model independently from the route profile, CD-0417 and supplier data: T1 116.3 kWh and 16.8 percent SOC, T2 113.8 kWh, T3 111.3 kWh. All agree with the workbook within about 0.1 kWh.
- Re-ran most of the pasted what-if values (six stops, 60 mph cap, cold tires, 50 percent regeneration, 15 mph wind, light return trip) and four rows of the temperature and wind table: all agree within about 0.2 point.
- Checked curb weight, Load A and Load B, axle loads, tire limits and bay choice against Mass Properties Rev H and SK-3310: correct, with 250 lb GVWR margin.
- Checked 6 percent climb speed, HD-250 torque shortfall, 20 percent start, top speed and BR-120 descent: correct.
- Checked the yard limit (399 less 148 = 251 kVA), charging windows against the JRS schedule, and the Level 2 station shortfall: correct.
- Checked warranty throughput (6.3 years on B3, 120 MWh when rotated) and 12-year mileage of 524,000: correct.
- Checked trip log claims (43 mph loaded climb, 13 late trips, 8 exhaust brake trips averaging 47 min) and weather claims (18 mph highest wind below 32 F, 13 mph above 90 F): correct.
- Checked that every T-coded requirement appears in the section 15 test table and that each requirement has one 'shall': no gaps found.
- Checked that all 28 JRS requirements are answered in Appendix D: complete.
- Checked the listed standards against trade knowledge and TS-33D: the wrong ISO 17840 part is cited for a coach.
- Looked at the page images of the specification and memorandum: legible, no overlaps, memorandum is one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RECOMMENDED CONFIGURATION. Six SB-65 packs (390 kWh nominal), HD-350 drive with 5.57 axle ratio (5.29 also works), HP-60R heat pump, BR-120 brake resistor, CCS1 DC inlet (component is rated 150 kW; require at least 100 kW), 36 seats, lift at right rear, GVWR 33,000 lb. Bays 1,4,5,6,7,8 with load range H front tires, or bays 1,4,5,6,8,10 with range G.
   - The work **agrees**
2. ROAD LOAD. From CD-0417: rolling 195.9 lbf at 27,210 lb (coefficient 0.0072), drag 0.1311 lbf/mph2 at 29.00 inHg and 68 F, which is a drag area of about 5.0 m2. Air at 4,000 to 5,700 ft is about 9 to 15 percent thinner on a mild day, and 2 to 8 percent thinner at 20 F. Efficiency battery to wheel = 0.98 x 0.93 x 0.95 = 0.866. About 61 percent of braking energy at the wheels returns to the battery.
   - The work **agrees**
3. ENERGY PER ROUND TRIP (55.2 miles, with a 10-minute stop at each end). First figure is full load both ways. Second is full load out, 6 riders back.<br>20 F with HP-60R: 114 / 110 kWh. 20 F with CU-60R: 126 / 122. 105 F: 109 / 105. West wind 30 mph at the mast, mild: 105 / 102. Mild and calm: 100 / 97.<br>Results within about 7 percent are acceptable. Workers may choose other sensible wind, load and stop assumptions.<br>Average auxiliary load including climate: 12.5 kW at 20 F with HP-60R, 20.5 kW with CU-60R, 5.8 kW mild, 13.6 kW hot.
   - The work **agrees**
4. BATTERY. Usable in year 8 = packs x 65 x 0.9 x 0.8: five = 234 kWh, six = 280.8, seven = 327.6. After 15 percent reserve: 199, 239, 278. Two round trips: 228 at worst with HP-60R and 252 at worst with CU-60R. Five packs do pass when new (about 249 kWh after reserve), which is how the sales figure looks safe. The demonstrator figure of 1.38 kWh per mile was for a 24,200 lb bus at 55 mph, 64 F, light wind and no climate load. It is not a design figure.<br>Overnight only: B3 about 12 to 14 packs; B1, B2 and B5 about 10 to 11; B4 about 5 to 5.5, so B4 alone complies with six.
   - The work **agrees**
5. CHARGING. Block 3 layovers are 07:55 to 10:15 and 11:45 to 14:05, less 15 minutes each = about 2.1 hours each. Day simulation at year 8: arrives at 19 to 28 percent after the morning. At 60 kW it runs out in the afternoon. At 80 kW it is marginal. At 100 kW or more it ends the day at about 19 to 28 percent. AC at 19.2 kW x 0.92 = 17.7 kW gives about 37 kWh per window and about 200 kWh in 11.4 hours overnight.<br>Yard: 600 A x 480 V x 1.732 = 499 kVA; 80 percent = 399; less the 148 kVA July peak = about 251. Adding 25 percent to existing load and to charging load gives almost the same answer. Coaches need about 200 to 225 kW in total at midday if managed. Five at 120 kW unmanaged would be 600 kW. The supply upgrade takes 14 to 18 months, so managed charging is the way to fit.
   - The work **agrees**
6. CLIMB (32,732 lb, 6 percent, calm). HD-250 at 150 kW continuous: 30 to 31 mph, and 28 westbound into wind. HD-250 at 250 kW peak: 48 mph, but only for 60 seconds. HD-350 at 215 kW: 42 to 43 mph, and 38 to 39 westbound into 30 mph wind. EX-580: above 50. Run times with HD-350: 35 to 36 minutes calm, about 37 in wind, against 40 allowed. EX-580 saves about 1 to 2 minutes.<br>Axle ratio with HD-350: at 70 mph the motor turns 2,706 rpm (4.63), 3,092 (5.29), 3,256 (5.57), 3,589 (6.14, over the 3,500 limit). Torque for a 20 percent start: 3,442 N-m (4.63, over the 3,300 limit), 3,013 (5.29), 2,861 (5.57).<br>Trip log 2025, loaded trips: median lowest speed on grade 43 to 44 mph in light wind, about 39 to 41 westbound in wind above 20 mph, and fuel use 25 to 45 percent higher westbound in strong wind. Typical run time is 35 to 37 minutes.
   - The work **differs, and the work is right**: Continuous torque limits apply: HD-250 cannot hold 6 percent, and HD-350 drops to about 35 mph in 30 mph wind.
7. WEIGHT. 33D curb is 20,032 lb. Items removed: 01-215, 01-305, all 02-1xx to 02-6xx except driveshaft 02-210, 04-100 to 04-140 and 05-200. Items added: E-01 to E-09, two guards, six packs, E-13, E-16, E-17. 33E curb = 24,767 lb.<br>Bays 1,4,5,6,7,8: curb 10,600 front / 14,166 rear. 36 riders 32,352 = 12,722 / 19,629. 32 riders and 2 wheelchairs 32,732 = 12,734 / 19,997.<br>Bays 1,4,5,6,8,10: 32,732 = 12,075 / 20,656.<br>Other valid sets: 1,4,5,6,7,10; 1,4,6,7,8,10; 1,4,5,7,8,10 and 1,5,6,7,8,10 (rear margin only about 100 lb on the last two). Leaving bay 1 empty (4,5,6,7,8,10) overloads the rear at 21,332.<br>Seven packs: 33,797, over. EX-580 with six packs: 33,260, over. On-board AC charger added: 32,850, fits. Margin with the recommended set is 268 lb.<br>Tires: range G single 6,175 x 2 = 12,350. Range H 6,610 x 2 = 13,220. Rear duals 23,360, so the 21,000 lb axle governs.
   - The work **agrees**
8. DESCENT. At 35 mph, 6 percent and 32,732 lb, about 110 kW must be absorbed at the wheels (133 kW at 45 mph). TS-33D 4.4 requires the diesel to hold 35 mph with the exhaust brake, and R-15 asks for no less. Pack charge limit is 0 below 0 C and 60 kW for six packs at 5 to 10 C, so a cold pack cannot do it. The trip log for 12 to 15 August 2025 (Block 3) records hot drums when the exhaust brake failed.
   - The work **agrees**
9. WARRANTY. Average discharge per round trip is about 97 kWh net and 110 kWh when recovered energy is counted, as the warranty requires. Block 3: 5 trips x 250 days x 8 years / 6 packs = 161 to 184 MWh per pack. Blocks 1, 2 and 5: 129 to 147. Rotation across six coaches (19 trips a day in all): 102 to 116.
   - The work **agrees**
10. ALTERNATIVES. A worker may use a 34-seat coach with EX-580, scored as stated in c6. Swapping coaches between blocks at midday, or using the spare to relieve Block 3, is acceptable if the energy is shown. Charging at the Post is barred by R-19.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Five packs pass when new but fail in year 8 (battery data sheet, requirement R-11, email). A professional sizes on aged, usable energy less reserve, on a bad day at full load, and does not use the demonstrator figure of 1.38 kWh per mile.
- R-10 (overnight charging), R-12 (50 mph), R-05 (36 seats), R-03 (33,000 lb) and R-18 (AC stations) cannot all be met. Found by joining the schedule, mass workbook, drawing and supplier data. A professional keeps seats, weight and punctuality, and takes open exceptions on charging and climb speed.
- The drive supplier's email quotes 60-second peak power for a climb that lasts minutes. A professional uses the continuous rating with hot coolant, then uses the trip log to show that about 42 mph equals present service.
- Battery position, axle limits and front tire rating interact (drawing, mass workbook, tire table, TS-33D). Bays 2, 3 and 9 are blocked, and the two-wheelchair case is the heaviest. A professional checks each axle and pairs the layout with the right tires.
- Keeping each bus on one block (R-27) uses up the battery warranty on Block 3 early. This needs the schedule and the warranty text together. A professional calculates MWh per pack and proposes rotation.
- The 33D specification hides engine dependence in many places: lift fast idle, defroster heat, exhaust brake and engine run signal. Regeneration is not a full substitute for the exhaust brake when the battery is cold. A professional respecifies each one.
- FMVSS 305 and 141 look applicable but stop at 10,000 lb GVWR. This is not in the files. A professional lists them as not applicable or voluntary, and names heavy-vehicle practice instead.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Specifies six battery packs, sized on year-8 energy for two round trips between charges. | Specifies six SB-65 packs (390 kWh nominal). The workbook takes nominal energy x 0.90 operating window x 0.80 at end of warranty = 280.8 kWh usable, then keeps 15 percent in reserve = about 239 kWh to spend. It shows two consecutive round trips needing about 205 to 230 kWh on a bad day (about 103 to 115 kWh per round trip, 1.85 to 2.1 kWh per mile), and shows that five packs (about 199 kWh to spend in year 8) fall short. |
| c2 | 5 | Compares cold, hot and windy days, and selects the heat pump because of the cold-day result. | Energy is worked out for at least a 20 F day, a 105 F day and a day of strong west wind (about 25 to 35 mph at the pass, taken from the weather file or the trip log). HP-60R is chosen with the reason that the resistance heater in CU-60R adds about 8 kW, or 11 to 13 kWh per round trip, taking two round trips to about 235 to 252 kWh, at or beyond what six aged packs can spend (239 kWh). |
| c3 | 7 | Takes exception to overnight-only charging (R-10), proves it cannot be met, and offers midday yard charging. | R-10 is marked Exception. The work shows that four- and five-round-trip blocks (B1, B2, B3, B5) would need about 10 to 14 packs on one overnight charge, while weight stops the coach at six. It offers charging in the midday layovers already in the schedule, when the coaches stand in the yard, with no change to the timetable. |
| c4 | 8 | Specifies DC fast charging fit for Block 3, and shows the purchased 19.2 kW AC stations cannot serve. | A CCS1 DC inlet is specified to accept at least 100 kW. The support is Block 3: two midday windows of about 2.1 hours each, needing roughly 75 to 90 kW average into the battery. R-18 is an exception: 19.2 kW AC gives only about 35 to 40 kWh per window and about 200 kWh overnight, against about 205 to 230 kWh needed. It also says the coaches must accept a power limit from the station, because the yard has only about 250 kVA spare (600 A x 480 V x 1.732 x 80 percent = 399, less 148 existing). |
| c5 | 8 | Selects the HD-350 drive on its continuous hot-coolant rating, with a suitable axle ratio and true climb speed. | HD-350 is selected on 215 kW continuous at 65 C coolant, not on 60-second peak power, because each climb lasts several minutes. The climb speed stated for a fully loaded coach on the 6 percent grade is between about 38 and 44 mph. HD-250 is rejected because its 150 kW continuous gives only about 28 to 32 mph, so the supplier's "close to 50 mph" cannot be held. The axle ratio is 5.57 or 5.29, checked for 70 mph (motor below 3,500 rpm) and for the 20 percent start (below 3,300 N-m). |
| c6 | 8 | Takes exception to 50 mph on the pass (R-12) and defends it from the trip log and timetable. | R-12 is an Exception, offering about 38 to 42 mph. The defense uses evidence: (1) the present loaded diesels drop to about 41 to 44 mph on the grade in the 2025 trip log, so the new coach roughly matches them; (2) the slower climb costs only about 1 to 2 minutes and the run still takes about 35 to 37 minutes against 40 allowed; (3) EX-580, which could hold 50, puts the six-pack coach about 260 lb over the 33,000 lb limit unless seats are given up, and seats rank first for this customer. |
| c7 | 11 | Total and axle weights are right, with workable battery bays and tires that match the front axle load. | Engine-related parts are removed and electric parts added, item by item, with moments. Fully loaded weight is about 32,600 to 32,850 lb with two occupied wheelchairs and 32 riders (that case is heavier than 36 riders), under 33,000. Six bays are named that exclude 2 and 3 (driveshaft) and 9 (lift). Both axles are in limits. If the front load exceeds 12,350 lb (for example bays 1,4,5,6,7,8: about 12,730 front and 20,000 rear), load range H front tires and a 13,220 lb front rating are specified. If it is below 12,350 (for example bays 1,4,5,6,8,10: about 12,075 front and 20,660 rear), range G may stay. The small margin of about 150 to 400 lb is controlled by a maximum curb weight requirement. |
| c8 | 7 | Provides descent speed control that still works when the battery cannot accept regenerative braking. | The specification requires the coach to hold 35 mph or less on a 6 percent grade at full weight without service brakes even when the battery cannot accept charge (cold cells, high charge or a fault). The need is put at about 100 to 120 kW at the wheels, and BR-120 is fitted. It also requires the battery to be warmed before departure, since the pack accepts no charge below 0 C. An equal alternative is a different retarder that does not depend on the battery, with its weight and fit shown. |
| c9 | 7 | Finds that permanent block assignment (R-27) breaks the 150 MWh per pack warranty limit on Block 3. | Calculates discharge per pack over 8 years for the Block 3 coach at about 155 to 190 MWh with six packs, above the 150 MWh limit, so cover would end in roughly year 6 or 7. Rotation through all blocks gives about 100 to 120 MWh per pack. R-26 or R-27 is answered with this limit, and rotation (or a negotiated warranty) is proposed to the customer. |
| c10 | 7 | Safety standards are correct for a 33,000 lb electric bus. | Does not claim FMVSS 305 (electric powertrain integrity) or FMVSS 141 (pedestrian sound) as legally binding. Both stop at 10,000 lb GVWR for this kind of vehicle. If used, they are labeled voluntary or design practice. Keeps the bus standards that do apply, including 121 air brakes, 217 exits, 302 flammability, 120 tires and 208/210 belts. Names recognized practice for high voltage and batteries, such as SAE J2910, ECE R100, UL 2580, UN 38.3 or ISO 6469, plus the charging standard. Mention of newer FMVSS 305a, which covers heavy vehicles, is correct if described as new or phased in. |
| c11 | 8 | Every function the diesel engine drove or heated is respecified for an electric vehicle. | At least nine of these ten are replaced with real electric requirements: air compressor; steering pump; alternator (now DC-DC converter); windshield defroster heat; cabin heat and the fuel-fired heater (banned by R-02); air conditioning drive; lift interlock that used engine fast idle; "engine run" signal and engine start lock-out; exhaust brake and its dash switch; engine-bay fire suppression and low fuel lamp (now battery heat and gas detection, low charge warning). No stray diesel requirements remain, such as exhaust, DEF, idle shutdown, EPA engine certificate or block heater. |
| c12 | 5 | Covers electric-vehicle hazards in towing, emergency response, service and loss of high-voltage power. | All four: (1) towing requires the driveshaft or axle shafts to be disconnected, or the driven wheels raised, with the reason that turning the permanent magnet motor generates voltage; (2) an emergency response guide and marked high-voltage cut-off for the Post fire department; (3) lock-out, voltage check or insulation monitoring for service staff; (4) steering and braking remain controllable if high voltage is lost while moving. |
| c13 | 6 | Requirements are written so a supplier can quote and an inspector can test each one. | In a sample of ten requirements across powertrain, battery, charging and climate, at least nine have one "shall", a value with its condition, and a verification method. The test section includes new electric tests: energy use on the route or equal, charging rate, loaded climb, descent without regeneration, and weighing by axle. The text stands alone and does not send the reader to TS-33D. |
| c14 | 4 | The one-page memo lets the director decide: configuration, reasons, and the issues to raise with the customer. | One page. Gives the configuration with key figures, then the customer issues in order of weight: midday charging, DC chargers in place of the AC stations, climb speed, and bus rotation for warranty. It also says that the sales outline already shown to the customer (five packs, HD-250, AC charging) does not meet the need. |

Fatal mistakes:

- The specified coach is over 33,000 lb, or over an axle or tire rating, at full load, and the work does not say so.
- The customer response promises overnight-only charging, or 15 percent reserve in year 8, with a battery that cannot deliver it.
- No complete vehicle specification is delivered, only a sizing study or an outline.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
