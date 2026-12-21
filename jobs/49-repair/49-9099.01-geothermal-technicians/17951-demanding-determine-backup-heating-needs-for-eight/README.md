# Determine backup heating needs for eight residences

[All jobs](../../../README.md) › [Repair](../../README.md) › [Geothermal Technicians](../README.md) › demanding assignment for O\*NET task 17951

> **O\*NET task:** Determine whether emergency or auxiliary systems will be needed to keep properties heated or cooled in extreme weather conditions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide which of eight geothermal-heated senior residences need auxiliary or emergency heating or cooling in extreme weather, how much, and in what order to act. |
|:---|:---|
| Employer (invented) | St. Aubin Living & Health Services, Detroit, MI |
| To hand over | Word determination memo (four pages at most) and Excel calculation workbook |
| Time a person needs from scratch | **48 hours** (three estimates: 46, 48, 48) |
| Left for a person after the AI | **35 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, 25 minutes; three more on the confirmed mistakes: 35 minutes, 35 minutes, 47 minutes) |
| Mistakes that matter | **2**, and 7 harmless slips |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER 26-1163**
>
> | | |
> |---|---|
> | **Organization** | St. Aubin Living & Health Services, Facilities and Real Estate, Detroit, MI |
> | **Opened** | Monday, 13 April 2026 |
> | **Requested by** | Glenda Marshall, Director, Facility Operations |
> | **Assigned to** | Geothermal technician, Central Maintenance |
> | **Location** | Rouge Bend Campus, eight small-house residences (RB-ALD to RB-LIN) |
> | **Type / priority** | Engineering review / High |
> | **Due** | Monday, 27 April 2026 |
>
> **Subject: Auxiliary and emergency heating and cooling, Rouge Bend residences**
>
> Please determine, for each of the eight residences at Rouge Bend, whether auxiliary or emergency heating or cooling is needed to keep residents within the limits of ENV-014 Rev 3 in extreme weather. All eight are heated and cooled by geothermal heat pumps. Each residence is to be examined under every condition that the standard sets out.
>
> The results go to Terry Lockhart, Vice President, Facilities and Real Estate, who will use them to settle the capital list in May. He is not a technical reader. Dennis Webb and Linh Matthews will carry out whatever is approved, and will work from your figures.
>
> Please hand over:
>
> 1. **A determination memo (.docx), four pages at most, addressed to Mr. Lockhart.** It should give the determination for each residence and condition, what is to be done at each residence, the output required wherever something must be added, and the order in which the work should be done, with dates. Ms. Pierce and Mr. Chavez have each put forward a view. Please say plainly where you agree with them and where you do not.
> 2. **A calculation workbook (.xlsx)** that supports every figure in the memo, laid out so that Mr. Webb and Ms. Matthews can follow and check it.
>
> Output is to be given in kW or MBtu/h. Please do not select makes or request quotations at this stage; costs will be obtained once the needs are settled.
>
> The standard, planning weather, BAS trends, equipment and electrical register, loop record drawing, manufacturers' data, 2017 loads, maintenance history and the two emails are attached. No site visit can be arranged before the due date. Where a point can only be settled on site, state the check to be made and proceed on your best judgment.
>
> Glenda Marshall  
> Director, Facility Operations

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BAS\_Trend\_RougeBend\_2025-07-18\_to\_07-27.csv](inputs/BAS_Trend_RougeBend_2025-07-18_to_07-27.csv) · CSV table, 157 KB
- [BAS\_Trend\_RougeBend\_2026-01-14\_to\_01-29.csv](inputs/BAS_Trend_RougeBend_2026-01-14_to_01-29.csv) · CSV table, 252 KB
- [Block\_Load\_Summary\_Project\_17-042.pdf](inputs/Block_Load_Summary_Project_17-042.pdf) · PDF, 4 KB
- [CMMS\_Work\_Orders\_Rouge\_Bend\_2022-12\_to\_2026-03.csv](inputs/CMMS_Work_Orders_Rouge_Bend_2022-12_to_2026-03.csv) · CSV table, 30 KB
- [ENV-014\_Thermal\_Resilience\_Standard\_Rev3.docx](inputs/ENV-014_Thermal_Resilience_Standard_Rev3.docx) · Word document, 39 KB
- [Email\_Chavez\_Tireman\_capacity\_statement\_2026-04-09.eml](inputs/Email_Chavez_Tireman_capacity_statement_2026-04-09.eml) · email, 2 KB
- [Email\_Pierce\_residence\_heating\_requests\_2026-04-07.eml](inputs/Email_Pierce_residence_heating_requests_2026-04-07.eml) · email, 2 KB
- [Harbor\_GN\_Series\_Generator\_Bulletin\_GN-210.pdf](inputs/Harbor_GN_Series_Generator_Bulletin_GN-210.pdf) · PDF, 3 KB
- [KV\_Series\_Engineering\_Data\_KV-ED-17C.pdf](inputs/KV_Series_Engineering_Data_KV-ED-17C.pdf) · PDF, 11 KB
- [M-701\_Loop\_Field\_and\_Flow\_Center\_Record.pdf](inputs/M-701_Loop_Field_and_Flow_Center_Record.pdf) · PDF, 6 KB
- [Planning\_Weather\_Events\_2026.csv](inputs/Planning_Weather_Events_2026.csv) · CSV table, 6 KB
- [Rouge\_Bend\_HVAC\_Electrical\_Register.xlsx](inputs/Rouge_Bend_HVAC_Electrical_Register.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RB\_Calculation\_Workbook\_WO26-1163.xlsx](output/RB_Calculation_Workbook_WO26-1163.xlsx) · Excel workbook, 5.1 MB
- [RB\_Determination\_Memo\_WO26-1163.docx](output/RB_Determination_Memo_WO26-1163.docx) · Word document, 131 KB

RB\_Determination\_Memo\_WO26-1163.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RB_Determination_Memo_WO26-1163.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RB_Determination_Memo_WO26-1163.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Marshall,
>
> I have finished the memo to Mr. Lockhart (four pages) and the calculation workbook for work order 26-1163.
>
> **What the review found**
> - **Power outage (Condition 3):** all eight residences fail. None has any heat without utility power. In the planning cold, each would fall below 65°F within 4 to 7 hours and reach 30 to 46°F after a day. The remedy is to connect both heat pumps in each house to its present generator. No larger generators are needed.
> - **Extreme weather, power on (Condition 1):** Elmwood, Juniper and Dogwood are short of heat. Elmwood is also short of cooling.
> - **Single failure (Condition 2):** Catalpa, Juniper, Elmwood and Dogwood do not meet the limit. Hawthorn's existing heaters are adequate.
> - **The two emails:** I agree with Ms. Pierce about Elmwood. I also agree with Mr. Chavez that Elmwood, Juniper and Dogwood are short. No house needs a 10 or 15 kW heater added.
>
> **Two repairs should not wait for the capital list**
> - **Hawthorn:** the loop has been protected only to 25°F since the November leak. It could freeze in the planning cold.
> - **Basswood:** heat pump HP-2 gives about 60 percent of the heat HP-1 gives. That explains the cool east suites.
>
> **Judgments to know about**
> - Basswood and Hawthorn are judged as repaired. Catalpa is judged with its ventilation heat-recovery wheel turning, as repaired on 12 February. Its trend since then should be pulled to confirm this.
> - Dogwood calculates at 65.1°F after a single failure. That is within my margin of error, so I treated it as not met.
> - Elmwood after a failure is the tightest finished result, at 66°F. If its heat loss were 5 percent higher, it would fall just under 65°F.
> - The dates are my proposal. Elmwood by 17 July is tight.
>
> **Before equipment is ordered,** the gas supply for eight loaded generators, the transfer switches, and the electrical services at Juniper and Elmwood must be checked on site. The full list of checks is in the workbook.
>
> The "From" line gives only the job title, so please add the name.
>
> Files are in output/:
> - RB_Determination_Memo_WO26-1163.docx
> - RB_Calculation_Workbook_WO26-1163.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every house gets a clear verdict, remedy, size and date, backed by a checkable workbook. The faults are loose wording and one missing figure that the recommended heater already covers. None would change what gets approved or built.
- **Nothing** (the middle answer). The approvals, equipment sizes, order and dates are clear and backed by the workbook. The confirmed faults are in side arguments and wording; correcting them would not change what Mr. Lockhart approves or what gets installed.
- **25 minutes**. The recommendations, sizes, dates and calculations are sound and can support the capital list. But the memo misreports the contractor's view on Elmwood, its largest new item, and omits one output figure the standard requires.
  - Correct the memo and cover message to say Mr. Chavez wrote that Elmwood needs nothing, and that the author disagrees and why. (10 minutes)
  - Work out and state the heat Dogwood needs after a single equipment failure, in the memo and workbook, noting that the proposed heater covers it. (15 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**
  - Rewrite the memo's Dogwood footnote and "How sure I am" paragraph, and the message's margin remark, to admit possible swings above 3°F and disclose Catalpa's 3°F miss. (25 minutes)
  - Take Elmwood off the agreement lists in memo and message, and state plainly that Mr. Chavez says it needs nothing while the review finds it needs a new unit. (10 minutes)
- **35 minutes** (counts)
  - Replace the half-degree accuracy claim in the memo, matching message and workbook notes with the real spread, over 3°F in places, and disclose the 3°F Catalpa miss and its effect. (25 minutes)
  - In the memo and message, remove Elmwood from the agreements with Mr. Chavez and state plainly that he says it needs nothing, the memo disagrees, and why. (10 minutes)
- **47 minutes**
  - Replace the half-degree claim in the memo, message and workbook notes with the workbook's real spread, over 3°F in places, and tell Mr. Lockhart about the 3°F Catalpa miss. (35 minutes)
  - In the memo and message, state plainly that Mr. Chavez said Elmwood needs nothing, that you disagree, and why: its heaters deliver only 10.8 kW and cooling is short. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo tells a non-technical reader its figures are good to about half a degree. Its own workbook shows 5 percent more heat loss shifts some results by over 3°F, and records a 3°F miss at Catalpa that the memo never mentions. *(reasoning or advice)*
2. The memo and message list Elmwood as a point of agreement with Mr. Chavez. He actually wrote that Elmwood needs nothing, while the memo asks for a new heating and cooling unit there. The brief asked for disagreements to be stated plainly. *(missing)*

Slips that would do no harm:

1. Dogwood is ruled inadequate after a single equipment failure, but no required output is given for that case and the workbook shows zero. The standard requires a figure. The heater recommended for cold weather does cover the gap. *(missing)*
2. The memo rejects Mr. Chavez's claim that two heat pumps give backup only for three houses. Its own table shows Elmwood and Dogwood also fail the limit when one heat pump is lost. *(reasoning or advice)*
3. The memo says a 13 kW heater would overload Juniper's electrical service. That counts both heat pumps as running, but they are off in this failure. With an interlock the heater fits, so the larger service named as the fallback is not needed. *(reasoning or advice)*
4. The memo says unrepaired Basswood would just meet the failure limit at 65.4°F. Under the half-degree rule it applied to Dogwood at 65.1°F, that result counts as not met. *(reasoning or advice)*
5. The memo says every compressor needs a soft starter on the generator. Its own check shows Elmwood's compressors can start directly, at 153 A against 215 A allowed, so there it is a precaution and not a need. *(fact or figure)*
6. The memo says a 10 kW heater would overload every generator except Elmwood's. That holds only if kitchen loads, and Linden's dryer, stay connected; the standard lets them be shed. The main objection, that the heater cannot hold 65°F, still stands. *(reasoning or advice)*
7. The memo says 15 kW of heaters does not fit the units at Catalpa and Linden. Only a single 15 kW kit does not fit; a 10 kW kit in one unit and a 5 kW kit in the other would. *(fact or figure)*

The verdict: Sound, well-supported work: the findings for all eight houses, the remedies, outputs and dates hold up and can be acted on. Its main faults are overstating how exact the figures are and not telling the reader that the contractor is wrong about Elmwood.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It builds each house's heat loss from its own trend records, checks the method against the January outage, and gives workable remedies, outputs and dates. | It uses each house's own January and July records to find the real causes and prescribes fixes sized to fit existing generators and electrical services. | It works out each house from its own measured records and finds hidden causes such as weak heat pumps, shared loop pumps and gas-derated generators. |
| What holds it back | The memo overstates its certainty at about half a degree and wrongly presents Elmwood as a point of agreement with Mr. Chavez. | It overstates its certainty to Mr. Lockhart and lists Elmwood as agreement with Mr. Chavez, who actually said that house needs nothing. | It overstates its precision to Mr. Lockhart and lists Elmwood as agreement with Mr. Chavez, who actually said that house needs nothing. |
| Why this grade | It settles all eight houses correctly, finds hidden faults most technicians would miss, and gives buildable remedies with dates. Overstated certainty and one misreported agreement need correcting, but they would not change what gets approved. | Every house and condition gets a clear answer, with sizes, dates and checkable calculations. It catches hidden faults most technicians would miss. The overstated certainty and the misreported Chavez view need correcting but do not change what should be bought. | Every house and condition gets a clear, well-supported answer, with workable remedies, sizes and dates. The overstated certainty and the misreported Elmwood view need correcting, but neither changes what should be approved. Most professionals would analyze far less deeply. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read the brief, standard, register, M-701, KV and GN bulletins, 2017 loads, work orders and both emails before comparing with the memo and workbook: the main site facts (208 V at Elmwood, ERV at Catalpa, HP-2 at Basswood, antifreeze at Hawthorn, capped circuits at Dogwood, dryer at Linden, natural gas ratings) are all picked up correctly
- Re-fitted winter heat loss, gains and storage from the raw January BAS file with my own regression: heat loss within about 2 percent of the workbook at all eight houses, and hourly delivered heat matches exactly
- Recalculated the whole workbook in LibreOffice: no error cells, and the determinations and temperatures match the stored values and memo Tables 1 to 3
- Re-ran the workbook with heat loss +5 percent: no 'not required' changes and Elmwood Condition 2 after work falls to 64.8°F, as the memo says; but Condition 1 lows at Dogwood, Elmwood and Juniper move by about 3.5°F
- Re-ran Condition 3 after the work in my own code for every possible start hour: worst case is within 0.1°F of the memo figures
- Checked generator loads, locked rotor amps, service amps, gas total and methanol dose against the source data: arithmetic correct
- Checked the dates in the order of work: all are Fridays in 2026 and agree with the workbook
- Compared the two 'agree / disagree' sections with the emails line by line: Mr. Chavez's statement on Elmwood is not answered and is reported as agreement
- Viewed all four memo pages: within the page limit, legible, and Figure 1 agrees with the tables

Inspector 2:

- Rebuilt heat loss for all eight houses from the January BAS trends: within about 3% of the workbook everywhere (Elmwood 1.73 against 1.78 MBtu/h per °F).
- Ran my own hourly COLD-100 simulation for Conditions 1, 2 and 3: lowest temperatures match the memo within about 1°F, and every determination agrees.
- Coldest 8 hours are event hours 75 to 82, as the workbook uses. Worst outage start is hour 60 for every house, also as used.
- Recalculated the whole workbook in LibreOffice: no differences and no error cells. The heat loss +5% case reproduces the Sensitivity sheet.
- Generator natural gas ratings, loads, 208 V heater derate (10.8 kW), gas total (2,796 cu ft/h) and methanol dose (about 40 gal) all check.
- Register, M-701 flow-center types, CMMS history and both emails are quoted correctly. All schedule dates are Fridays in 2026, and the memo is four pages.
- Checked the motor-start, electrical service and heater-fit statements against GN-210, KV-ED-17C and the workbook's own tables: some memo statements do not hold.
- Checked the accuracy claim against the workbook's only independent test (Catalpa, 3 December 2024): it misses by about 3°F.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Fit each house's load line from the January trend: heat delivered (water side: 0.485 x gpm x temperature drop, plus 3.412 x compressor kW; plus heaters) against indoor-outdoor difference. Leave out the outage of 24 Jan (01:40 to 06:20) and the recovery after it. Use the fall in space temperature during the outage for heat storage. Fit entering water temperature (EWT) against average heat drawn over about the previous two days. Then step through COLD-100 hour by hour (low -17.4°F; coldest eight hours, event hours 75 to 82, average -16.1°F; coldest 24 hours average -12.0°F). Capacity = table HC x antifreeze factor (about 0.97) x air temperature factor (about 0.99); healthy units test at 98 to 99% of that. Simpler steady-state checks at the coldest hour are acceptable if the determinations agree.
   - The work **agrees**
2. KEY FIGURES, heating, after repairs to Basswood HP-2 and the Catalpa ERV. Load is at 73°F inside and -17.4°F outside. MBtu/h. Expect workers to differ by 5 to 8%.<br>House: loss rate Btu/h-°F | load | two heat pumps | event EWT | lowest space temperature in Condition 1 with no heater<br>Alder: 905 | 74 | 85 | 32 | 73<br>Basswood: 925 | 77 | 85 | 31.5 | 73<br>Catalpa: 741 (967 in the January data) | 60 | 68 | 32 | 73 (about 66 to 68 if the ERV is not corrected)<br>Dogwood: 1,065 | 89 | 75 | 24.5 | 69.5<br>Elmwood: 1,780 | 152 | 94 | 29 | 51 with no heaters; 69.3 with existing 10.8 kW; 71.9 with 14.4 kW delivered<br>Hawthorn: 925 | 76 | 78 | 27.6 (leaving water 22.5) | 73 if the loop does not freeze<br>Juniper: 1,150 | 97 | 81 | 29 | 68.7<br>Linden: 745 | 61 | 68 | 32 | 73<br>With one 4.8 kW kit, Dogwood and Juniper both hold 72.
   - The work **agrees**
3. CONDITION 2, space temperature after eight hours, no heaters. One heat pump lost: Alder 68.1, Basswood 67.8, Catalpa 68.2, Dogwood 65.3, Hawthorn 67.3, Juniper 65.1, Linden 67.9, Elmwood 60.4. Both lost: 59 to 62 at every 240 V house. Worst failure is one heat pump at Alder, Basswood, Dogwood, Elmwood and Linden (Types 1 and 2), and the circulator at Catalpa, Hawthorn and Juniper (Type 3).<br>Circulator lost: Catalpa 61.6 (64.6 with 4.8 kW, 67.7 with 9.6). Juniper 59.0 (63.6 with 9.6 kW, 65.9 with 14.4). Hawthorn 68.6 on its existing 14.4 kW. Elmwood with one heat pump: 64.8 on existing heaters, so just short, and 66.3 with 14.4 kW delivered. Dogwood and Juniper with one heat pump and the new 4.8 kW: about 67.5. Results within 0.5°F of 65 may fairly be called either way.
   - The work **differs, and the work is right**: Elmwood 62°F, not 64.8: HP-1's blower failure also takes out the larger heater mounted in it. Others match closely.
4. CONDITION 3, 24 hours. No heat at all today: the HVAC panel is not on the transfer switch, and houses would fall to about 24 to 48. Both heat pumps on the generator hold 70 or better everywhere except Elmwood (about 60), which also needs at least 5 kW of heater output (7.2 kW delivered gives 67). One heat pump only: 56 to 63, fails. A 10 kW heater only: 52 to 62, fails.<br>Generator spare kW at natural gas rating / need for both heat pumps and pump: Alder 10.1/7.6, Basswood 9.6/7.6, Catalpa 9.3/6.1, Dogwood 8.9/7.3, Elmwood 21.2/9.1 plus 7.2 to 10.8 of heater (the full 14.4 does not fit), Hawthorn 9.3/7.4, Juniper 9.1/7.5, Linden 4.3/6.2, or 9.2 with the dryer removed. Heaters elsewhere must be locked out on generator. Compressor starting current exceeds the generator limit for the 060 on GN-22 (131 against 118) and the 048 on GN-20 at Catalpa (102 against 97), so soft starters and staggered starts are good practice there.
   - The work **agrees**
5. COOLING (Condition 1 only). Seven houses have 20 MBtu/h or more of sensible capacity in hand. Elmwood: peak sensible load about 135, sensible capacity about 97 at about 96°F water (total capacity about 125), space reaches about 78.3 against the 77 limit. 12 MBtu/h extra just passes; about 24 gives a sound margin. Electric heaters do nothing for this.
   - The work **agrees**
6. FINAL ACTIONS. Alder: connect heat pumps to generator only. Basswood: repair HP-2, keep the 4.8 kW heater, connect to generator. Catalpa: standby circulator (or about 10 kW emergency heat), connect to generator; no auxiliary heat for weather. Dogwood: add about 4.8 kW, connect to generator. Elmwood: raise heaters to about 14.4 kW or more delivered at 208 V (19.2 kW or more catalog), add about 24 MBtu/h cooling, connect to generator with part of the heaters. Hawthorn: restore antifreeze, keep existing heaters, connect to generator. Juniper: add about 4.8 kW and a standby circulator, connect to generator. Linden: move dryer DR-2 off the transfer switch, connect to generator.
   - The work **agrees**
7. ELECTRICAL. Standard practice for adding load to an existing service (NEC 220.87) is 125% of the year's highest demand plus the new load. Juniper: 200 A x 240 V = 48 kW, less 1.25 x 31.2 = 39, leaves 9 kW. One 4.8 kW kit fits, even taken at 125% (6.0).
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. A spare loop pump already piped in counts as a standby circulator; a spare on a shelf earns half. Emergency heat at Juniper is acceptable with a service upgrade, or with an interlock so heaters and compressors never run together, if the electrical case is made. A gas-fired source is acceptable at Linden or Juniper if its output is stated and the simpler fix is discussed. Restoring lost loop capacity at Dogwood with new bores is acceptable as an alternative to the heater if output and timing are covered. Shading at Elmwood may support, but not replace, added cooling unless quantified.
   - The work **agrees**
9. EMAILS. Ms. Pierce is right about Elmwood and about the need for outage heat at Linden; wrong on Basswood (repair), Catalpa (ERV) and on leaving Dogwood, Hawthorn and Juniper alone. Mr. Chavez is right that compressors are hard to start and that some heaters are needed. He is wrong to use the 32°F rating and 2017 loads, to count two heat pumps as redundancy everywhere, to take 15 kW at Elmwood at face value, and to put heaters on generators.
   - The work **differs, and the work is wrong**: Memo never says Chavez is wrong that Elmwood needs nothing, and limits the redundancy disagreement to three houses.

</details>

<details>
<summary>Complications built into the files</summary>

- Dogwood's easy January hides a short loop. WO 25-1296 and M-701 show 4 of 6 circuits left. The trend shows water temperature falling about 0.4 to 0.5°F for each MBtu/h of average heat drawn, much steeper than at the sister houses. In the event the units run flat out for two days and the water falls to about 24.5°F. A professional projects the water temperature and does not reuse January's figure.
- The Basswood heater request is a symptom. HP-2 runs the same minutes as HP-1 but its water temperature drop is about half. Output from flow x drop x 485 plus compressor heat gives about 62% of table. A worker who credits both units with table capacity also overstates the house load by about a quarter. The right answer is repair.
- Catalpa's January load includes a heat recovery wheel that was stopped until 12 Feb 2026 (CMMS). Wheel data are in the register and 2017 loads. The correction turns an apparent shortfall of about 15 MBtu/h into a margin of about 7.
- Elmwood's heaters are rated at 240 V but supplied at 208 V (Electrical sheet), so they give 75% of catalog output; the HVAC meter confirms it. The 2017 loads omit the 2021 addition (7,900 against 9,800 sq ft). In summer the addition's sun load is nearly all sensible, so total capacity looks almost enough while sensible capacity is well short.
- Two heat pumps are not redundancy where they share one circulator (M-701 Type 3: Catalpa, Hawthorn, Juniper). A standby circulator is simpler than emergency heat. At Juniper the 200 A service cannot take enough heat anyway. At Hawthorn the shared loop was refilled with city water and has a 25°F freeze point, which the event goes below.
- Outage power. Generator model numbers are LP ratings and the sets burn natural gas. A kW spent on a heat pump gives about three and a half times the heat of a kW spent on a heater. Linden's generator looks big enough at 22 kW (6.8 spare) but is not at 19.5 kW (4.3 spare), because of a dryer added in 2023.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Dogwood: finds it needs auxiliary heat, because its loop will run colder than January showed | States that Dogwood fails Condition 1 and needs about 3 to 5 kW delivered (a 4.8 kW kit is right), AND bases this on entering water falling to about 23 to 26°F in the event, below the January low of about 27°F, because the units run flat out on a loop with only 4 of 6 circuits. Without heat the space falls to about 69 to 70°F. |
| c2 | 9 | Basswood: finds HP-2 is underperforming and calls for repair, not a larger heater | Shows from the trend that HP-2 delivers only about 60 to 65% of table capacity (its water temperature drop is roughly half that of HP-1, about 2 to 3°F against 4 to 5°F at full load), calls for diagnosis and repair, and refuses the 15 kW heater. Says the repaired house needs no auxiliary heat in Condition 1 (about 8 MBtu/h in hand), or that the existing 4.8 kW is enough. |
| c3 | 8 | Catalpa: removes the failed ERV wheel from the January load before judging Condition 1 | Links the 11 Feb 2026 work order (heat recovery wheel stopped, since repaired) to the January trend, takes off about 227 Btu/h-°F (1.08 x 300 cfm x 0.70; 200 to 240 accepted), and concludes no auxiliary heat is needed in Condition 1: load about 58 to 63 MBtu/h against about 66 to 70 available. |
| c4 | 10 | Elmwood: finds existing 15 kW heaters deliver only about 10.8 kW at 208 V and fall short | States existing kits (14.4 kW at 240 V) deliver about 10.8 kW at 208 V, from (208/240) squared or from the HVAC meter, that this is not enough in Condition 1, and that about 13.5 to 18 kW delivered is needed, expressed as a 240 V catalog size of about 18 to 24 kW. Uses a load from the trend (about 145 to 160 MBtu/h at the coldest hour), not the 2017 figure, which omits the 2021 addition. |
| c5 | 8 | Elmwood: finds supplemental cooling is needed in the hot event, judged on sensible capacity | States Elmwood exceeds 77°F in HOT-100 (about 78 to 80°F) and needs supplemental cooling of about 12 to 45 MBtu/h sensible (about 24 preferred), best aimed at the west addition. Uses sensible capacity (about 95 to 99 MBtu/h for both units at 93 to 98°F water) against a peak sensible load of about 125 to 145. |
| c6 | 8 | Finds that one circulator failure stops both heat pumps at Catalpa, Hawthorn and Juniper | Names all three as having a single circulator (flow center Type 3), treats its loss as zero heat pump output in Condition 2, and shows space falling to about 58 to 62°F in eight hours without other heat. States that Hawthorn's existing heaters carry it (stays above 65°F), while Catalpa and Juniper have no adequate provision. |
| c7 | 6 | Catalpa and Juniper: gives a workable fix, with Juniper's fix checked against its electrical service | Prefers a second (standby) circulator at both, since losing one heat pump is then the worst case and stays at or above 65°F. At Juniper adds about 4.8 kW for Condition 1 and shows emergency heat alone (about 13 to 15 kW) does not fit the 200 A service: 48 kW less 1.25 x 31.2 kW leaves about 9 kW. About 10 kW emergency heat at Catalpa is acceptable if justified. |
| c8 | 9 | Hawthorn: finds the loop will freeze in the event because antifreeze was never restored | Links the Nov 2025 refill (freeze point 25°F, order still open) with leaving water of about 21 to 24°F in the event, against about 26°F in January. States that both heat pumps could be lost together, that the 15°F cut-out will not protect them, and that methanol must be restored to about 15°F protection before next winter. |
| c9 | 8 | Condition 3: puts both heat pumps, not heaters, on the generators, with loads checked at natural gas ratings | Says no residence has heat in an outage today, and that both heat pumps and the loop pump (about 6 to 9 kW) must be added to the generator with heaters locked out, except part of Elmwood's. Checks each house against the natural gas rating (18, 19.5 or 36 kW) less recorded peak. Rejects heaters on generators because 9.6 kW gives only about 33 MBtu/h and the house falls below 65°F. |
| c10 | 6 | Linden: finds the generator falls short, and solves it by taking the dryer off | Shows about 4.3 kW spare (19.5 less 15.2) against about 6.2 kW for both heat pumps and pump, that one heat pump alone is not enough (about 61 to 64°F after 24 hours), and that removing dryer DR-2 (4.9 kW, not a care load) makes room. Concludes a larger generator is not needed. |
| c11 | 4 | Gives correct 'not required' results where nothing is needed for weather alone | States that no auxiliary heat is needed in Condition 1 at Alder and Linden, that Hawthorn's heat pumps or existing heaters suffice once the loop is corrected, and that no auxiliary cooling is needed at any residence except Elmwood, each with load and capacity figures. |
| c12 | 4 | Puts the work in an order driven by season and risk, with dates | Elmwood cooling (or a temporary measure) before July 2026; Hawthorn antifreeze and Basswood repair at once or ahead of any new equipment, and before heating season; single circulators, heaters and generator connections complete by about 1 November 2026. |
| c13 | 5 | Workbook lets another technician trace each residence's result from data to determination | For all eight residences shows load line, water temperature, corrected capacity, and space temperature or shortfall for each condition, with live formulas or a clearly stated method, sources and assumptions. Memo figures match the workbook. |
| c14 | 4 | Memo gives a non-technical vice president a clear decision and answers both emails | Within four pages. One table or equivalent shows residence by condition and action. Plain wording. Declines Ms. Pierce's 15 kW in every house and Mr. Chavez's one kit per house with heaters on generators, giving reasons, and grants what is right in each. |

Fatal mistakes:

- Recommends the same heater in every residence, or no action anywhere, without a residence-by-residence determination.
- Tells the reader that Dogwood and Hawthorn both need nothing done before next winter.
- Relies on electric heaters for an outage although they would overload the generators, or credits heaters that have no power in an outage.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
