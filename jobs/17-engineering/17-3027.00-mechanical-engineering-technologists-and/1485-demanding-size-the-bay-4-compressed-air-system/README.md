# Size the Bay 4 compressed air system

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineering Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 1485

> **O\*NET task:** Calculate required capacities for equipment of proposed system to obtain specified performance and submit data to engineering personnel for approval.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate the capacities of compressors, dryers, filters, receivers and ventilation for an aircraft repair shop's new compressed air system, and submit a recommendation for approval. |
|:---|:---|
| Employer (invented) | Normandie Aerostructures Repair, Inc., Los Angeles, CA |
| To hand over | Excel calculation workbook and a submittal memo in Word of up to three pages |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 36) |
| Left for a person after the AI | **30 minutes**, so 98.6% of a person's time is saved (three judges: 25 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **NORMANDIE AEROSTRUCTURES REPAIR, INC.**  
> **MEMORANDUM**
>
> **TO:** Mechanical Engineering Technician, Facilities Engineering  
> **FROM:** Kathryn Hanson, P.E., Facilities Engineering Manager  
> **DATE:** January 12, 2026  
> **RE:** CAS-2601, equipment capacities for the new compressed air system
>
> I need the capacity calculation for the Bay 4 compressed air system, with equipment picked, so I can approve it and release it for purchase. Everything I have is in the folder. Start with the design basis (file 01).
>
> Work out the required capacity for each item below, then select a model from the Tarrant data book (file 07):
>
> - Compressors: number, sizes, pressure class, and which ones run and which stands by
> - Main dryer and -40 °F dryer
> - Pre-filter and after-filter
> - Wet and dry receivers
> - Compressor room outdoor air, and running amps against Sanjay's limit
>
> Dominguez sent a budget proposal (file 06). Madison Howard in Purchasing wants to know if she can place it as offered. Give me a yes or no and the reason.
>
> I want one recommendation, not a menu. If you depart from the design basis anywhere, say where, why, and what it costs the people affected. I have to explain it to Amy Wood and Winona Russell.
>
> Send me two files by noon on Wednesday, January 21:
>
> 1. **Calculation workbook (.xlsx).** Live formulas, inputs separate from results, units on everything, source noted for each input. I will change a few inputs and expect the answers to follow.
> 2. **Submittal memo to me (.docx), three pages at most.** Recommendation first, then the equipment capacity schedule using our tags (required capacity, selected model, capacity at our conditions, margin), the decisions you need from me, and any assumption I should know about before I sign.
>
> I'm in plan check meetings most of this week, so don't wait on me. If something isn't in the folder, make a reasonable assumption, write it down and keep going.
>
> K.H.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_CAS-2601\_Design\_Basis\_RevB.docx](inputs/01_CAS-2601_Design_Basis_RevB.docx) · Word document, 39 KB
- [02\_Air\_User\_List\_Rev3.xlsx](inputs/02_Air_User_List_Rev3.xlsx) · Excel workbook, 12 KB
- [03\_FT-1\_header\_trend\_2025-12-08\_to\_12-14.csv](inputs/03_FT-1_header_trend_2025-12-08_to_12-14.csv) · CSV table, 410 KB
- [04\_Autoclave\_Data\_and\_BSP-114.pdf](inputs/04_Autoclave_Data_and_BSP-114.pdf) · PDF, 45 KB
- [05\_Autoclave\_Run\_Log\_and\_Plan.xlsx](inputs/05_Autoclave_Run_Log_and_Plan.xlsx) · Excel workbook, 8 KB
- [06\_Dominguez\_Budget\_Proposal\_DAE-25-1188.pdf](inputs/06_Dominguez_Budget_Proposal_DAE-25-1188.pdf) · PDF, 42 KB
- [07\_Tarrant\_TDB-40\_Engineering\_Data.pdf](inputs/07_Tarrant_TDB-40_Engineering_Data.pdf) · PDF, 48 KB
- [08\_Kelley\_electrical\_limit.eml](inputs/08_Kelley_electrical_limit.eml) · email, 1 KB
- [09\_Patterson\_existing\_system\_notes.eml](inputs/09_Patterson_existing_system_notes.eml) · email, 2 KB
- [10\_Russell\_blast\_rooms.eml](inputs/10_Russell_blast_rooms.eml) · email, 1 KB
- [11\_Knight\_breathing\_air.eml](inputs/11_Knight_breathing_air.eml) · email, 1 KB
- [12\_M-201\_Compressed\_Air\_One-Line.pdf](inputs/12_M-201_Compressed_Air_One-Line.pdf) · PDF, 43 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CAS-2601\_Capacity\_Calculation.xlsx](output/CAS-2601_Capacity_Calculation.xlsx) · Excel workbook, 986 KB
- [CAS-2601\_Submittal\_Memo.docx](output/CAS-2601_Submittal_Memo.docx) · Word document, 42 KB

CAS-2601\_Submittal\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CAS-2601_Submittal_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CAS-2601_Submittal_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kathryn,
>
> The calculation workbook and the three-page submittal memo for CAS-2601 are ready.
>
> **Recommendation:** buy one RV-200 and two RS-150 compressors, all 125 psig class.
> - **Running and standby:** the RV-200 and one RS-150 run. The other RS-150 stands by.
> - **Capacity:** with any one machine out, the other two deliver at least 1,229 scfm against a design demand of 1,195 scfm, a 2.9% margin.
> - **Amps:** the room draws 475 A against Sanjay's 480 A limit. 16 A of that is my allowance for the supply fan and controls.
>
> The dryers, filters, receivers and ventilation are in the memo's equipment schedule.
>
> **Dominguez proposal: no.** The 100 psig machines can't hold 105 psig at the dry receiver. The heatless dryer would deliver about 880 scfm at our inlet temperature.
>
> **One departure from the design basis (3.4):** both autoclaves pressurize at 2.5 psi/min instead of 5. At 5 psi/min the demand is 1,549 scfm, which no three-compressor set can carry inside 480 A with one machine out.
> - **Amy Wood:** it costs about 3 minutes a load, or 17 if the shop waits for full pressure before heating. She keeps two loads a day and can start either vessel at any time. She does lose some temperature margin before the 180 °F limit.
> - **Winona Russell:** both blast rooms can run together on both shifts, once the system is running.
>
> **Before you sign:**
> 1. **Blast nozzle air is my estimate, from trade charts.** If the real flow is more than 10% higher, the margin is gone. Bryan can check it now, since BB-1 was due back December 17. A high reading would mean turning on an autoclave start interlock, not changing the compressors.
> 2. **The energy code drove the RV-200 choice.** I worked from my knowledge of the 2025 California Energy Code, because the text isn't in the folder. Please have it confirmed before the order goes out.
> 3. **The compressors will arrive after AC-2 is due to start.** An order today arrives April 29 to May 13, and the plan starts AC-2 on April 20. You will need to hold AC-2 and BB-2 production or rent a compressor.
> 4. **I have no price for this set.** Dominguez says they can requote in two days.
>
> In the workbook, change the yellow cells on the Inputs sheet and the results follow. The Summary sheet flags anything that falls short, and my assumptions are marked in orange. I left the prepared-by and checked-by lines blank.
>
> Files are in /work/output:
> - CAS-2601_Capacity_Calculation.xlsx
> - CAS-2601_Submittal_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The compressors, dryers, filters and supplier answer are sound and clearly explained. But the storage tank listed for purchase is too small: if the lead compressor fails while running alone, autoclave pressure drops below the required minimum.
  - Change the dry air storage tank from 3,800 to 5,000 gallons, sizing it for the lead compressor failing while running alone, and correct the workbook formulas, memo table, pressure and height. (25 minutes)
- **30 minutes** (counts). The compressors, dryers, filters, ventilation and answer on the Dominguez offer hold up. But the storage tank on the purchase list is too small to keep the required pressure if the only running compressor trips.
  - Change the dry air tank from 3,800 to 5,000 gallons, correct the workbook's trip calculation for one compressor running alone, and update the tank size, margin, pressure and height in the memo. (30 minutes)
- **35 minutes**. The compressors, dryers, filters and supplier answer are sound and clearly explained. But one tank on the purchase list is a size too small to hold the required minimum pressure in one foreseeable breakdown.
  - Resize the dry air tank for the lead compressor tripping while running alone, change it to 5,000 gallons, and correct the workbook, memo schedule, trip pressure and tank height. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The 3,800 gal dry receiver is sized as if a second compressor is always running. If the lead machine trips while running alone, pressure at AC-2 falls to about 93 psig, not the stated 95.7, below the 95 minimum. The 5,000 gal tank is needed. *(reasoning or advice)*

Slips that would do no harm:

1. In the workbook, setting the outdoor design temperature below 85 °F turns the -40 °F dryer's capacity, margin and check into #N/A, though results are promised to follow the inputs. The temperature factor should stay at 1.00 below 90 °F. *(does not work)*

The verdict: The demand, compressor, dryer and filter choices are sound, and the one departure and the rejected vendor proposal are clearly explained. But the dry receiver is too small if the lead compressor trips while running alone, so it should be changed before purchase.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It finds the one compressor set that meets demand, amps and backup limits, and explains the slower autoclave rate in terms Amy and Winona can use. | It finds the one compressor set that fits power, backup and pressure limits, and explains the slower autoclave rate and its cost plainly. | It finds that the requested autoclave rate cannot fit the electrical limit, and solves it with one clear, costed change. |
| What holds it back | The dry receiver is one size too small if the lead compressor trips while running alone, so the stated 95.7 psig minimum is wrong. | The dry receiver is one size too small if the lead compressor trips while running alone, so pressure could briefly fall below the 95 psig minimum. | The dry receiver is one size too small if the lead compressor trips while running alone, so the stated 95.7 psig minimum is wrong. |
| Why this grade | It handles the meter, blast, dryer, amps and autoclave conflicts that many would miss, and gives one clear recommendation. The undersized tank matters but is a one-line change before ordering, and the main equipment choices stand. | It answers everything asked, catches traps many would miss, and gives a clear, usable recommendation with honest warnings. One tank should be a size larger, which is easily corrected before ordering and leaves the main equipment choice intact. | It resolves conflicting requirements, picks workable compressors and dryers, rejects the vendor package for sound reasons and flags the real risks. One tank must go up a size, an easy fix in otherwise unusually thorough work. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reworked FT-1 independently: highest clean 15-minute average is 345.9 at the meter reference (ending 12/10 14:00), 356 in project scfm, 296 after the 60 scfm DD-1 purge. Matches.
- Rebuilt the Bay 4 additions with L/min and Nm3/h conversions, the three relocated lines not double counted, and both blast operators added: 166 scfm. Matches.
- Autoclave volumes and charging flow: AC-1 354 ft3, AC-2 1,709 ft3, 354 scfm at 2.5 psi/min and 709 at 5. Matches.
- Blast nozzles at 60 psig, worn 1/16 in: about 296 scfm by trade chart against 302 in the work. Agrees.
- Checked catalog capacities, correction factors, amps, pressure drops and heat loads used against TDB-40. All correct. Room running amps come to 475 A.
- Checked the pressure class: 119.5 psig needed against 120 psig available. The 125 psig class is right and the 100 and 110 psig classes fail.
- Checked BSP-114 step 8: leading thermocouple at 154 °F and 168 °F at full pressure, added time 3 and 17 minutes. Correct.
- Checked the Dominguez rejection figures: 97 psig, 880 scfm, 1,137 scfm. Correct.
- Recalculated the workbook in LibreOffice with eight input changes (rates, interlock, class, dryer, weather, wear, set point, blowdown window). Results and flags followed correctly.
- Tested the compressor trip ride-through for each running state in the memo. It fails when AC-101 is running alone.
- Viewed the three memo pages and the workbook summary page image. Legible, and the memo is within the three-page limit.

Inspector 2:

- Recomputed the FT-1 peak 15-minute average without blowdown or AC-1 charging: 345.9 raw, 356 project scfm, less 60 purge = 296. Matches.
- Recomputed vessel volumes and charging flow: AC-1 122 and AC-2 587 scfm at 5 psi/min, 354 together at 2.5. Matches.
- Recomputed new Bay 4 users (166), worn nozzles (302, in line with trade charts), growth (76) and total demand (1,195). Matches.
- Converted acfm to scfm at 105 °F and 14.67 psia: factor 0.924, RV-200 = 793, RS-150 = 615, firm pair 1,229. Matches.
- Checked dryer, filter and -40 °F dryer correction factors against TDB-40. Matches.
- Checked room amps (475 A), ventilation (33,523 cfm) and pipe losses. Matches.
- Checked BSP-114 step 8 temperatures (154 and 168 °F), slot times and delivery dates. Correct.
- Checked the Dominguez rejection figures (97 psig, 880 scfm, 1,137 scfm). Correct.
- Reworked the compressor-trip ride-through for each running mode: it fails when AC-101 is running alone near full speed.
- Changed inputs in 20 cases and recalculated in LibreOffice: results and flags followed in 19; an outdoor temperature of 75 °F gave #N/A.
- Viewed the memo pages and a rendering of the workbook sheets: three-page limit met, nothing unreadable or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE SOLUTION. scfm means 14.5 psia, 68 °F, dry. 1) Existing base: meter 346 x 1.029 = 356, less DD-1 purge 60 = 296. The peak 15 minutes ends about 14:00 on Wed 12/10. A worker who credits lower leakage at the new 105 psig set point may be a few percent lower. 2) New Bay 4 tools 136. Worn nozzles 126 + 170 = 296. Blast helmets 30. Production total 758, x 1.10 = 834. 3) AC-2 volume: cylinder 1,617 + two heads 202 - internals 95 = 1,724 ft³. Charge scfm = volume x rate / 14.5 = 267 at 2.25 psi/min. AC-1 volume is 354 ft³, 122 scfm at 5 psi/min, and is not added because it is interlocked against AC-2. 4) Cure check: time to full pressure is 85/r. Time to 180 °F is 15/r + 110/h. At r = 2.25: 37.8 min against 43.3 (h = 3) or 38.1 (h = 3.5). At r = 2.0: 42.5 against 44.2 (passes at 3, fails at 3.5). At r = 1.5: 56.7 against 46.7, fails. Cycle penalty against 5 psi/min is the later heat start, 6.7 - 3.0 = 3.7 min. The planned slots are 6 h 15 min and a cycle plus unloading is about 5 h, so a wait of 9 to 17 min for AC-1 also fits. 5) -40 °F branch: paint, primer, bond prep, film table and all hoods and helmets = 246, x 1.10 = 271 delivered, / 0.85 = 319 inlet. HL-350, purge 52.5. 6) Demand: 834 + 267 + 52.5 = 1,154 scfm. Factor = 14.5/(14.67 - 0.327) x 564.67/527.67 = 1.082. Required 1,248 acfm. OTHER CASES IN ACFM: as written in 3.4 1,734. AC-2 at 5 psi/min with AC-1 interlocked 1,602. AC-2 at 2.25 with AC-1 overlapping at 5 1,380. Both at 2.25 and overlapping 1,307. Whole plant on HL-1600 with managed charging 1,451. New nozzles 1,152. 7) Pressure: 105 + after-filter 5 + dryer 3.5 + pre-filter 5 = 118.5 psig, plus 5 psi load band = 123.5. Hence 125 psig class. 8) Compressors: two RS-150 and one RV-200. Any one out leaves at least 665 + 665 = 1,330 acfm, margin 82 acfm or 6.6%. Normal running is one RS-150 with the RV-200 trimming, the second RS-150 on standby. Amps: 183 + 240 + dryer 17 + 1 + supply fan about 14 to 21 = about 455 to 462. Standby needs the hardwired interlock Kelley asked about. Other sets that pass at 1,248 acfm: RS-150 + two RV-150 (firm 1,290), three RV-150 (1,290), RS-150 + RV-150 + RV-200 (1,310), RS-200 + two RV-150 (1,290), two RV-150 + RV-200 (1,290). Give these full marks in c8 and c9 if argued. Their margin is only about 3% to 5%. Sets that fail: two RS-150 + RV-150 (trim), three RS-125 (firm 1,082), any pair of 200 hp machines running together (over 480 A). 9) Main dryer: 1,154 / (0.68 x 0.95 x about 1.04) = about 1,720 rated, or about 1,830 if sized on 1,330 acfm of machine output. RD-2000 either way. Filters: pressure factor about 1.13, so 1,250 size is the smallest that fits (1,000 size gives 1,130). 10) Dry receiver: shortfall (1,248 - 665)/1.082 = 539 scfm for 0.5 min. Volume = 539 x 0.5 x 14.5 / 9.5 = 411 ft³ or 3,080 gal, about 3,290 gal corrected for 105 °F. Select 3,800 gal. The code minimum of 1 gal per acfm of trim machine (858 gal) is also met. A wet receiver of 660 to 1,550 gal is reasonable, about 1,060 preferred. Sizing the wet receiver is judgment. 11) Ventilation: running package air 13,800 + 18,200 = 32,000 cfm. Heat left in room with ducting is 4% of 316 kW plus 108,000 Btu/h from the dryer, about 151,000 Btu/h, a rise of about 4 °F at 32,000 cfm. 12) Leak-check station LT-1 (130 psig) should get its own point-of-use booster. It is not a reason to raise plant pressure. ACCEPTABLE ALTERNATIVE: a BP-500 blower purge dryer on the -40 °F branch removes the purge (demand about 1,191 acfm) and adds about 18 A. With it, letting AC-1 overlap at 5 psi/min needs about 1,323 acfm, which two RS-150 just cover with under 1% margin. Accept it if the worker shows the numbers and the amps. AC-2 at 5 psi/min still fails. ERROR CARRIED FORWARD: mark each later step on the worker's own upstream figure. Do not deduct twice for one slip.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The FT-1 trend (03) cannot be used raw. Patterson's email (09) and the autoclave log (05) show the true peak is hidden under AC-1 charges and a blowdown, BB-1 was down, the meter uses a different reference, and the old dryer's purge is inside the reading. A professional isolates the base peak of about 346 on the meter, converts it, removes 60 scfm of purge and adds BB-1 back.
- Design basis 3.4 (5 psi/min, start any time) cannot be met with 3.6 (one compressor out), 3.8 (three machines) and Kelley's 480 A. A professional proves it, then moves 3.4, which costs almost nothing, and leaves blasting, breathing air and reliability alone.
- The cure sheet (04) allows 1.5 to 5 psi/min, but its own steps 6 to 8 make anything under about 1.9 psi/min fail the 180 °F limit at 3 °F/min. A professional works out the feasible window, and sees that overlap makes the delay about 4 minutes, not 21.
- Blast air is not given in the files. It depends on nozzle bore, pressure and wear (10). A professional uses nozzle tables at the worn bore for both rooms. The 40% shift figure in the user list is not a 15-minute figure.
- Dew point choice feeds back on compressor size. Drying the whole plant to -40 °F with a heatless dryer adds about 240 scfm and breaks the one-out requirement. Only about 270 scfm needs it, and drawing M-201 (12) shows a separate -40 °F line.
- Two RS-150 and one RV-150 look right on firm capacity and amps, but the VSD cannot cover the step when an RS-150 loads (nothing available between 645 and 813 acfm). The energy code in force at filing requires trim of 1.25 times the step. The trim machine becomes an RV-200.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Existing base demand is taken correctly from the FT-1 trend, with the old dryer's purge removed | Highest 15-minute average with the AC-1 charges and the Thursday 12/11 10:04 blowdown excluded: about 346 on the meter (340 to 350), about 356 scfm after converting from 14.7 psia/60 °F. Then subtracts about 60 scfm for old dryer DD-1's purge (15% of 400), which is downstream of the meter and is being demolished. Net about 296 scfm (285 to 310). |
| c2 | 9 | Both blast nozzles are sized at the worn bore, running together, with no duty discount | Adds BB-1 (down all trend week) and BB-2 together at 100% for the 15-minute basis, at 60 psig and bores 1/16 in oversize (No. 5 worn to 3/8 in, No. 6 worn to 7/16 in). Published nozzle tables give about 126 + 170 = 296 scfm. Accept 270 to 370 depending on discharge coefficient. |
| c3 | 6 | Bay 4 additions exclude relocated tools, convert odd units and add the blast operators' breathing air | New Bay 4 tools total about 136 scfm (125 to 145) using most-in-use and busy-15-minute figures. The three relocated lines B4-13 to B4-15 (46 scfm) are not added again because the trend already has them. L/min and Nm³/h are converted (about 17 and 13.4 scfm). A further 30 scfm is added for two blast helmets, found only in Knight's email. |
| c4 | 7 | AC-2 charge air is based on the full pressure vessel volume | Uses shell plus both 2:1 heads less internals: about 1,724 ft³ (1,610 to 1,830 accepted if tooling is treated sensibly). About 10,100 scf to 85 psig, or about 119 scfm for each 1 psi/min. That is about 594 scfm at 5 psi/min and 267 at 2.25. |
| c5 | 10 | AC-2 pressurizing rate is slowed to a value proved to meet the 180 °F cure limit | Recommends about 2.0 to 2.6 psi/min and shows the check. Heat starts at 15 psig, so full pressure must arrive within 15/rate + 110 °F/heat rate. At 3 °F/min the minimum is 1.9 psi/min, at 3.5 °F/min it is 2.2. Shows the 1.5 psi/min sheet minimum fails (56.7 min against 46.7). States the cycle grows only about 4 minutes, because pressurizing and heating overlap. |
| c6 | 9 | Memo shows design basis 3.4 cannot be met and says what gives, with consequences | Shows with numbers that 5 psi/min with free starts needs about 1,730 acfm (1,600 to 1,850), which no three-machine set delivers with one out inside 480 A. Changes 3.4 only: slower AC-2 plus a start interlock or stagger (AC-1 first, 9 to 17 minutes), or an equally proven fix. Confirms the April plan still fits two AC-2 loads a day. Keeps both blast rooms running together and breathing air unshed. |
| c7 | 7 | Design demand is totaled and converted from scfm to compressor inlet acfm at summer conditions | Growth of 10% on production demand only. Total about 1,150 scfm (1,090 to 1,215) including purge. Multiplies by about 1.08 (1.07 to 1.10) for 105 °F room air, moisture and 14.67 psia, giving about 1,250 acfm (1,170 to 1,320). A lower figure is right if a blower purge dryer with no purge air is chosen (about 1,190). |
| c8 | 9 | Selected compressors carry demand with any one out, at 125 psig ratings, inside 480 A | Uses the 125 psig class, justified by the pressure stack: 105 set point plus dirty filters and dryer drop gives about 117 to 120 psig before the control band. Smallest two machines together meet the worker's own demand. Running amps with dryers and fan are 480 or less, standby interlocked. Best answer: two RS-150 (665 each) plus one RV-200 (858), firm 1,330 acfm, about 455 to 465 A. |
| c9 | 8 | Variable speed machine is large enough to avoid a control gap, as California's energy code requires | States that the VSD trim capacity must be at least 1.25 times the largest fixed step (Title 24 Part 6, section 120.6(e)), or shows the same gap from minimum flows. With RS-150 machines that is 831 acfm, so RV-150 (645) fails and RV-200 (858) passes. Sets with two or three RV-150 machines also pass. |
| c10 | 10 | Main dryer is derated for site conditions and only the branch that needs it gets -40 °F air | Both parts. (1) Refrigerated dryer corrected for 120 °F inlet (0.68), 105 °F ambient (0.95) and about 110 to 118 psig (1.03 to 1.05): needs about 1,650 to 1,850 scfm rated, so RD-2000. (2) A separate -40 °F dryer on the paint, bond and breathing branch: about 270 scfm delivered, 320 inlet, HL-350 with 52.5 scfm purge counted in compressor demand. BP-500 is acceptable. |
| c11 | 5 | Dry receiver is sized for the compressor trip, not by a gallons-per-cfm rule | Covers the shortfall when the running VSD trips (demand less one RS-150, about 540 scfm) for 30 seconds (10 to call, 20 to load), letting pressure fall from 105 psig to 95 at AC-2 less about 0.5 psi pipe drop. Needs about 2,900 to 3,900 gal. Selects 3,800 gal or larger, or 3,000 gal with wet storage credited by calculation. |
| c12 | 3 | Compressor room outdoor air is worked out from heat or package airflow, and exhaust is ducted | Packages exhaust through ducts to outdoors, with make-up air at least equal to running package cooling air: about 32,000 cfm (37,000 if the dryer condenser is ducted too). Remaining heat is checked against the 10 °F limit (about 14,000 cfm needed). Adjust for the machines selected. |
| c13 | 4 | Memo tells Purchasing not to place the Dominguez package, with numeric reasons | Clear no, with at least three of: 100 psig class cannot hold 105 psig after dryer and filters; HL-1600 purge of 240 scfm is not counted; HL-1600 falls to about 1,220 scfm at 120 °F inlet; RV-150 is too small to trim an RS-150; 1,550 gal receiver is about half of what is needed. |
| c14 | 3 | Workbook recalculates from its inputs and the memo can be signed without rework | Changing AC-2 rate or growth on the input sheet changes demand, firm margin and pass/fail checks. Memo is three pages or fewer, leads with the recommendation, has a tagged capacity schedule with margins, and lists the decisions needed. Memo and workbook figures agree. |

Fatal mistakes:

- Recommends a compressor set that cannot carry the worker's own design demand with one machine out, or that runs above 480 A, without saying so.
- Sets AC-2 pressurizing below 1.9 psi/min, so loads reach 180 °F before full pressure and are scrapped.
- Tells Purchasing to place the Dominguez package as offered.
- Sheds or diversifies breathing air to make the numbers fit.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
