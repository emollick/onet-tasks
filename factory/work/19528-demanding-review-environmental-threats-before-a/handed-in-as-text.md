# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AX\_Environmental\_Register\_NPD-014.xlsx

[Open the file](output/AX_Environmental_Register_NPD-014.xlsx) · Excel workbook, 674 KB

**Sheet: Read me**

| AX switchgear line: environmental threat and opportunity review |   |
|---|---|
| Work order ENG-26-0043. Prepared to NPD-014 rev 6 for Launch Board Gate 4, January 29, 2026. Issued January 22, 2026. |   |
| Sheets |   |
| Register | Every threat and opportunity, scored as planned and with controls |
| Decisions | Release, hold or change by model, class and program; dated actions |
| Claims | The eight draft claims, with final wording |
| Inputs | All changeable inputs, with sources, including the 2025 gas ledger figures. Change a blue cell and the workbook follows, including register quantities, magnitudes and scores |
| Lifetime GHG | Per-unit and program comparison of each AX model with its SG model, by customer class |
| Trade-in, Tracer, FN-4, Seals, SF6 balance, Close-outs, Load, Materials | Supporting calculations |
| Sensitivity | Whether the data center and other conclusions hold if key inputs change, and whether the percentages in claim 4 hold |
| D- sheets | Source data copied from the attachments. Values are unchanged; calculated columns are added |
| Assumptions |   |
| 1. Empty close-out rows | 188 units with no recovery figure count as zero recovered. The remarks say the tanks were empty, open or cut. |
| 2. Losses at part load | Watt loss scales with the square of current from the 600 A test. The survey averages over the ways of a unit, so real losses may be a little higher. |
| 3. Factory loss | 4.2% of gas charged, from the mass balance, replaces the 1.1% in the gas ledger. The 5.2 kg of pilot tracer is charged to AX, not to SG. |
| 4. Tracer | All of every fill reaches the air, because MP-417 vents it and nothing recovers it. The pilot stores issue agrees within about 10%. |
| 5. New tracer | Taken as zero GWP. Whether it can prove the 0.1% limit in Bay 3 has to be shown by test. Costs of the detectors, the third recovery cart and an FN-4 rated recovery cart (if the Bay 3 cart cannot serve) are not estimated, and detector delivery time is not confirmed. |
| 6. Seals | Straight-line fits to temperature-corrected daily readings. Nine faulty sensor days on P-11 are left out. |
| 7. AX-38F gas at end of life | Lost at the same class rates as SF6, as NPD-014 says. Losing all of it adds at most 1.1 t a unit; set the Inputs switch to 1 to see. |
| 8. Trade-in with controls | Utility crews recover 95.6%, counting three tanks found empty, and our crew 98.2%, as in 2022-2025. The saving assumes the gas is still in the tank when the crew arrives: 103 of the 188 empty tanks were recorded as at zero pressure with no cause, and 26 more at zero pressure with the valve removed. … |
| 9. PFAS | Any substance with a fully fluorinated methyl or methylene carbon (the OECD 2021 definition). PTFE, FKM and FN-4 all meet it. The definition is not in the work order folder. |
| 10. Forecast | Taken as given. Pricing and contract terms are not reviewed. |
| 11. Owners and dates | Proposed here. None of the owners has been consulted. |
| Not covered | Shop energy, freight and installation (NPD-014 section 2). Grid electricity is held flat at 0.350 kg CO2e/kWh; the data center result with standard bus depends on it. |

**Sheet: Register**

| Environmental threat and opportunity register, AX switchgear line |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NPD-014 rev 6, Gate 4, January 29, 2026. Reviewed against PD-AX rev D, Launch Plan Draft 3 and MP-417 rev C as written. Quantities are live links to the calculation sheets. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Score = magnitude x likelihood, for the plan as written. Residual = with the control in a released procedure, drawing or order. For opportunities, the first score is the chance the plan delivers the gain and the second is with the action taken. Figures inside the text are as at issue and do not … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Type | Life-cycle stage | Models and customer classes | What happens and why | Evidence | Quantity, t CO2e | Quantity basis | Magni-tude | Likeli-hood | Score | Gate rule (15+) | Control or action | Owner | Due | Resid. magn. |
| Threats |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T1 | Threat | End of life of the SG unit replaced | Trade-in program. All classes; worst for municipal and industrial | The plan pays \$2,400 for a photograph of a nameplate and tells the customer to arrange removal and local disposal. Nothing requires the SF6 to be recovered. On our own records, 2,380 kg of the 8,257 kg at stake would be vented (56,000 t). Leaving our crew out, as the plan does, takes it to about … | Launch plan section 4. SG close-out register, columns H, J and L: municipal recovery 46%, industrial 60%, utility 91%, data center 95%; contractors 48%, salvage dealers 14%, our crew 98%. Sheets Close-outs and Trade-in. | 55929.9 | Class-average loss (NPD-014 section 2). Plan as written: see Trade-in G10 | 5 | 5 | 25 | Control needed | Hold the program and its February 3 announcement. Release it only under a service procedure that says: (1) SF6 is recovered and weighed before the tank is moved or opened; (2) credit is paid on a weigh ticket showing at least 93% of nameplate (every carted removal by a utility crew or ours met this … | Mason Herrera (procedure); Ethan Wilson (program terms) | 2026-02-27 | 3 |
| T2 | Threat | Factory test | AX-15, AX-27, AX-38F. All classes | The leak test fills every AX tank with tracer "T-5", which is 5% SF6, and then vents it through the roof fan. At 1.2 fills a tank that is 0.24 to 0.40 kg of SF6 a unit, or 5.6 to 9.3 t CO2e. That is more than we lose making the SF6 unit it replaces. By 2028 it would vent about 290 kg a year, about … | MP-417 rev C section 3 (stock 40-1177), steps 30, 60 and 70, sections 5 and 7. PD-AX section 2 (tank volumes). Gas ledger, Other movements: 5.2 kg issued for the pilot. Sheet Tracer. | 14032.8 | 597 kg SF6 over 2,080 units | 4 | 5 | 20 | Control needed | Release MP-417 rev D with an SF6-free tracer (helium, or 5% hydrogen in nitrogen) and matching detectors, proven against a calibrated leak at the 0.1% a year limit. The halogen sniffers moved from Bay 2 cannot see either gas. Quarantine stock 40-1177 now. No production tank is leak tested until rev … | Otis Wong | 2026-04-10 | 1 |
| T3 | Threat | Use | AX-15 and AX-27, data center | AX carries current through a longer path, so the standard bus loses more power than the SG unit: 335 W more on AX-15 and 350 W more on AX-27 at 600 A. Data centers run at a steady 457 A, where the extra loss costs about 18 to 19 t a unit over 30 years. They also return SF6 well, so there is little … | ENG-BOM-0912 Loss tests (TR-1107, 1109, 1642, 1648, 1671, 1672). Load survey, data center column. Launch plan section 3: standard bus is the default for all classes. Sheets Load, Lifetime GHG and Sensitivity. | 4734.75 | Excess over SG for 360 units, tracer included. Standard bus alone: 2,470 t | 4 | 5 | 20 | Control needed | AX-15: data center orders ship with heavy bus HB-1 only, set as a released order rule and drawing. HB-1 is factory fitted and cannot be added later. AX-27: hold data center orders until HB-1 passes its 125 kV dielectric test (TR pending, August 2026) and the drawing is released. Ask the laboratory … | Keisha Snyder | 2026-02-20 (AX-15); 2026-09-30 (AX-27) | 4 |
| T4 | Threat | Factory (SG line, existing) | SG-15, SG-27, SG-38. Not caused by AX, but it is the comparison base and continues beside it | The plant reports a 1.1% SF6 loss from a log of noticed events. A mass balance of stock, purchases and shipments gives 4.2% for the SG line (300 kg), and 305 kg for the plant including pilot tracer. 2025 emissions are about 7,170 t CO2e, not 1,880 t. The wrong figure goes into the annual report in … | Gas ledger: Summary, Cylinder receipts (136 x 115 lb), Other movements, Physical inventory, Vent log. A. Flores e-mail, January 8. Sheet SF6 balance. | 13090.3 | 2,750 SG units, 2026-2028, at 4.2% | 4 | 5 | 20 | Control needed | Withdraw the 1.1% figure and file the annual report on the mass balance. Recheck 2024, which was "about the same". Run the balance monthly and find the missing 225 kg at the fill bays, hoses and cylinder store. No AX release depends on this. Residual assumes the loss rate is halved. | Aisha Flores | 2026-02-20 (ledger); 2026-03-31 (monthly balance procedure) | 3 |
| T5 | Threat | Use | AX-15, AX-27. All classes | ECN-0388 would fit seal kit K-214. All ten pilot tanks with K-214 are leaking: 1.1% to 1.4% a year on air models and 2.1% on AX-38F, against a 0.1% limit. All eight K-210 tanks are within it. With K-214 an air model falls to its lockout pressure in about 8 to 11 years and must come out of service. … | Pilot telemetry, corrected to 20 C (sheet Seals). FP-25-06 sections 3 and 4. PD-AX section 2 (minimum functional pressure). ENG-BOM-0912 sheet ECN-0388. Launch plan claim 2 and E. Wilson e-mail ask for release at this meeting. | 7445.9 | Materials if 1,730 units are replaced once. Refilling avoids this but needs an outage and ends "sealed for life" | 3 | 5 | 15 | Control needed | Reject ECN-0388. Keep K-210 on all three models and mark K-214 "not for AX" on the drawings. Reissue FP-25-06 with corrected pressures and conclusions 2 and 3 changed. | Engineering Manager, NPI (ECN); Keisha Snyder (drawings); Nicholas Gray (report) | 2026-01-30 (ECN); 2026-02-13 (report) | 3 |
| T6 | Threat | Materials supply | AX-38F. All classes | The plan says 350 units need 52 kg of FN-4. It applied 5% by mole as if it were by mass. FN-4 is 19% of the mixture by mass, so each unit draws 0.62 kg and the plan needs 216 kg. The allocation is 90 kg, enough for 146 units. Its maker has stopped production and there is nothing for 2028. About 204 … | PD-AX section 2 (mixture, 2.98 kg). MP-417 section 6 (8% purge). Supplier letter PSG-Q-25-2291 (195.0 g/mol, 90 kg, lapses March 31, 2026). Launch plan section 5. Sheet FN-4. | 9172.34 | Saving lost on 204 units at 45 t each | 3 | 5 | 15 | Control needed | Order all 90 kg now. Cap AX-38F at 140 units for delivery through December 31, 2027, which leaves gas for six more for cylinder heels and rework. Take no 2028 orders until a second source is qualified. Limit 38 kV trade-in credits to units we can build (121 for utility, municipal and industrial, … | Kathleen Martinez (order, second source); Ethan Wilson (order cap) | 2026-02-20 (order); 2026-02-27 (cap); 2026-12-18 (second source) | 3 |
| T7 | Threat | Sale | All models. All classes, data center most | Six of the eight draft claims cannot stand for what will ship. Panels print on January 30 and two data center customers plan to put our 99% figure in their own reports. Once published, a false figure spreads through customers' reports and takes years to correct. | Launch plan section 6. E. Wilson e-mail, January 8. Sheet Claims. | Not quantified | It is a matter of truth, not tonnes. The tonnes are in T1 to T6 | 3 | 5 | 15 | Control needed | Print only the wording on sheet Claims, and only when its condition is met. Send data center customers the per-unit figures on sheet Lifetime GHG, not the 99% figure: AX-15 with HB-1 and AX-38F once MP-417 rev D and the HB-1 order rule are released, AX-27 only after HB-1 passes its test and the … | Ethan Wilson | 2026-01-30 | 3 |
| T8 | Threat | End of life of the SG unit replaced | Trade-in program. Municipal, industrial | Arises once T1 is controlled. Our crew has 260 free recovery slots a year with two carts. Trade-ins that need it, data centers left out, are 135, 235 and 340. The 80 left over in 2028 would go back to contractors. With 38 kV credits limited (T6) at least 300 still need our crew in 2028, 40 over the … | M. Herrera e-mail, January 9. Launch plan section 4. Sheet Trade-in, rows 21 to 30. | 7067.58 | 80 units at the contractor loss rate | 3 | 4 | 12 |   | Order a third cart by September 1, 2026 (14 weeks) for service by January 2027, when two carts would be 90% full. This lifts free slots to 410 a year. Accept trade-ins only against a booked slot. The cost of the cart is not estimated; bring a quote to the board by February 27. | Mason Herrera | 2026-09-01 | 3 |
| T9 | Threat | End of life | AX-38F. All classes | There is no reclaimer for used FN-4 in the region, the supplier takes none back, and most small customers own no recovery equipment. The gas in one unit is worth 1.2 t CO2e. FN-4 is also long-lived and is itself a PFAS by the usual definition. | Supplier letter. PD-AX section 6. Launch plan section 3 (two large utilities refuse gas that needs its own cart). MP-417 section 2 (FN-4 fill cart B3-040). M. Herrera e-mail, January 9 (two carts, neither described as FN-4 rated; 14 weeks to buy one). Sheet FN-4. | 419.881 | All gas lost from 350 units | 2 | 4 | 8 |   | Before first shipment, release a service instruction for recovery and storage by our crew with an FN-4 rated cart, have that cart available, and put a take-back notice on the AX-38F nameplate. By February 6, confirm whether the Bay 3 FN-4 fill cart (B3-040) can also recover gas. If it cannot, order … | Mason Herrera (cart, instruction); Ethan Wilson (sales limit) | 2026-02-06 (cart); 2026-02-27 (sales limit); 2026-05-01 (instruction) | 2 |
| T10 | Threat | Development | AX-27, data center | HB-1 takes 14 mm out of the phase spacing on AX-27. If it fails the August test the tank must be redrawn and data centers stay on SG-27. | ENG-BOM-0912 Loss tests. K. Snyder e-mail, January 9. | 1146.23 | Saving forgone on 150 units | 2 | 3 | 6 |   | Start the alternative barrier layout now so that a failure costs weeks, not a new design cycle. | Keisha Snyder | 2026-06-30 | 2 |
| T11 | Threat | End of life of the SG unit replaced | Trade-in program, data center | These SG units are young (about 7 years at close-out) and 95% of their gas is recovered already. Trading them early gains nothing even with full recovery and HB-1, and uses 120 recovery slots. | Close-out register, data center rows. Sheet Trade-in, rows 37 to 46. | 122.171 | 120 units traded early, with controls | 1 | 4 | 4 |   | Leave data center units out of the program. | Ethan Wilson | 2026-02-27 | 1 |
| T12 | Threat | End of life of the SG unit replaced | Trade-in program. All classes | SG units switch in the gas, so old tanks and desiccant can hold toxic by-products. "Local disposal" puts them in untrained hands; 18 tanks were cut open before any gas crew came. | Close-out register, remarks column. SG BOM item 210. | Not quantified | Not a greenhouse gas matter | 2 | 3 | 6 |   | Add handling and disposal of desiccant and opened tanks to the T1 procedure. | Mason Herrera | 2026-02-27 | 2 |
| T13 | Threat | Use (pilot) | Ten pilot units with K-214 | The three AX-38F units reach lockout around 2030 and the seven air units from about 2033. | Sheet Seals. | Not quantified | Under 10 t in all | 1 | 5 | 5 |   | Tell the owners, watch the telemetry and refit or replace before lockout. | Nicholas Gray | 2026-03-31 | 1 |
| T14 | Threat | End of life | All AX models | Cast-resin parts, 92 to 112 kg a unit, go to landfill (about 210 t of solid waste over the program). | PD-AX section 6. Sheet Materials. | Not quantified | Solid waste, inert | 1 | 5 | 5 |   | None now. Note for the next design. | Keisha Snyder | Next revision | 1 |
| T15 | Threat | End of life | All AX models | Seals and guide rings are fluoropolymers (1.7 to 2.1 kg a unit). Solid and contained in use. | BOM items 220 and 230. | Not quantified | Not a greenhouse gas matter | 2 | 2 | 4 |   | Name them in the end-of-life instruction. Make no PFAS-free claim. | Keisha Snyder | 2026-05-01 | 2 |
| T16 | Threat | Use | AX-38F | Rated to -25 C only; air models to -40 C. No effect in our region. | PD-AX section 2. | Not quantified | Trivial here | 1 | 1 | 1 |   | State the limit on the data sheet. | Ethan Wilson | 2026-02-27 | 1 |
| Opportunities |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| O1 | Opportunity | End of life of the SG unit replaced | Trade-in program. Utility, municipal, industrial | With recovery required, the program becomes one of the two largest gains in the launch. On the 1,156 units that can be credited, loss falls from about 2,160 kg to 200 kg (50,700 t to 4,800 t). The saving assumes the gas is still in the tank when the crew arrives. If all 129 tanks recorded at zero … | Close-out register: our crew 98.2%, utility crews 95.6%, counting three tanks found empty. Sheet Trade-in, rows 12, 13 and 48 to 71. | 45901.7 | Upper end. Against 50,700 t that the same 1,156 units would lose at class average; 38 kV limited to 121. Low end about 17,000 t | 5 | 1 | 5 |   | Adopt the T1 control and the T8 cart. Report kilograms recovered to the board every quarter. | Mason Herrera | 2026-02-27 | 5 |
| O2 | Opportunity | Whole life | All models. Utility, municipal, industrial; data center with HB-1 | AX removes 4 to 7 kg of SF6 from each site. With the controls it beats the SG model in every class, by 64% to 94% outside data centers. As planned the gain is about 39,700 t, and that counts 204 AX-38F units that cannot be built. | Sheet Lifetime GHG. | 50361.6 | 1,870 units with controls; AX-27 data center units need a passed test | 5 | 3 | 15 |   | Release as set out on sheet Decisions. Steer early units to municipal and industrial customers, where each saves 37 to 99 t. | Engineering Manager, NPI; Ethan Wilson | 2026-03-02 | 5 |
| O3 | Opportunity | Factory (SG line, existing) | SG line | Bringing the real loss down from 4.2% to the 1.1% now reported would save about 9,600 t over three years and about 410 kg of purchased gas. | Sheet SF6 balance. | 9601.38 | 2,750 SG units | 3 | 1 | 3 |   | Use the T4 monthly balance to find and fix the losses. Report progress in July. | Aisha Flores | 2026-07-31 | 3 |
| O4 | Opportunity | Use | AX-15 (later AX-27), utility, municipal, industrial | HB-1 pays back its copper (0.17 t) in every class. It saves 4.8 t a unit net for industrial, 1.9 t for utility and 1.0 t for municipal. AX-27 would add about 1,070 t after its test. | TR-1671. Sheets Load and Lifetime GHG. | 1984.21 | 870 AX-15 units | 2 | 1 | 2 |   | Quote HB-1 beside the standard bus on every AX-15 industrial and utility enquiry. Pricing is outside this review. | Ethan Wilson | 2026-03-02 | 2 |
| O5 | Opportunity | Sale | AX-38F, municipal and industrial | FN-4 is scarce, and a unit saves 75 to 99 t at municipal and industrial sites against 13 to 25 t elsewhere. | Sheet FN-4, rows 26 to 33. | 954.474 | Against first come, first served | 2 | 1 | 2 |   | Reserve 75 of the 140 units for municipal and industrial customers until June 30, 2027. | Ethan Wilson | 2026-02-27 | 2 |
| O6 | Opportunity | Development | AX-38F | A dry-air 38 kV tank would end the FN-4 supply, recovery and PFAS questions, and reopen the two utilities that refuse the gas. It is at least two years from type test. | PD-AX section 2. K. Snyder e-mail, January 9. | Not quantified | No units in the first three years | 3 | 1 | 3 |   | Bring a funded plan and dates to the board. | Keisha Snyder | 2026-06-30 | 3 |
| O7 | Opportunity | Factory | SG line | Recovered trade-in SF6, up to about 6,800 kg, can replace purchased gas for SG production, nearly a year at the 2025 rate of purchase. It is reuse, not removal. | Gas ledger, Other movements and Cylinder receipts. Sheet Trade-in. | Not quantified | NPD-014 gives no factor for making SF6 | 2 | 1 | 2 |   | Test and log recovered gas by weight; use it before buying new. | Kathleen Martinez | 2026-06-30 | 2 |
| Magnitude is calculated from the quantity on the NPD-014 section 4 tonnage scale, except where a number is typed in blue. T3 is scored 4 while AX is worse than SG, on the second scale ("removes the environmental basis of the product for a class of customer"); on tonnes alone it would be 3. T9 is … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Decisions**

| Release recommendation and dated actions |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Follows NPD-014 section 5. "In place" means in a released procedure, drawing or order. |   |   |   |   |   |   |
| Model or program | Customer class | Recommendation | What the board releases or holds | Condition | Owner | Date |
| AX-15 | Utility, municipal, industrial | Release | Order book from March 2, standard bus, K-210 seals. First shipment after MP-417 rev D. | No production tank is leak tested until MP-417 rev D is released. | Otis Wong | 2026-04-10 |
| AX-15 | Data center | Change | Order book from March 2 with HB-1 only. Standard bus not offered. | Order rule and HB-1 drawing released. MP-417 rev D before first test. | Keisha Snyder | 2026-02-20 |
| AX-27 | Utility, municipal, industrial | Release | As AX-15. | As AX-15. | Otis Wong | 2026-04-10 |
| AX-27 | Data center | Hold | No orders. With the standard bus it is worse than SG-27 even after the tracer is changed. | HB-1 passes 125 kV BIL on AX-27 and the drawing is released. | Keisha Snyder | 2026-09-30 |
| AX-38F | All classes | Change | Order book from March 2 for no more than 140 units, delivered by December 31, 2027. 75 are reserved for municipal and industrial until June 30, 2027. Not offered to the two large utilities that refuse a gas needing its own recovery cart. | 90 kg FN-4 order placed; cap, reserve and the two-utility limit set in order entry; MP-417 rev D; FN-4 recovery instruction released and a rated cart available before first shipment (does not hold the order book). | Kathleen Martinez (gas); Ethan Wilson (cap, sales limit); Mason Herrera (cart, instruction) | 2026-02-20 (gas); 2026-02-27 (cap, limit); 2026-02-06 (cart); 2026-05-01 (instruction) |
| AX-38F | All classes | Hold | Every unit beyond 140, including all 2028 deliveries. | A second FN-4 source is qualified and under contract. | Kathleen Martinez | 2026-12-18 (report) |
| Trade-in | Utility, municipal, industrial | Hold, then release changed | Not announced on February 3. May open on March 2 under the new procedure. | SF6 recovered before the tank is moved. Weigh ticket showing at least 93% of nameplate before credit; no credit for a tank found empty. Our crew, in a booked slot, for every municipal and industrial unit. 38 kV credits only against an AX-38F unit inside the cap (121 for these classes). Third cart … | Mason Herrera; Ethan Wilson | 2026-02-27; cart 2026-09-01 |
| Trade-in | Data center | Remove | Not part of the program. |   | Ethan Wilson | 2026-02-27 |
| ECN-0388 | AX-15, AX-27 | Reject | K-210 stays on all models. Pilot report FP-25-06 reissued with corrected pressures. |   | Engineering Manager, NPI; Nicholas Gray (report) | 2026-01-30; report 2026-02-13 |
| SG line | All | Correct | 2025 gas ledger and annual report; then a monthly SF6 balance to find and fix the losses. Not a condition of any AX release. | Mass balance replaces the vent log. Monthly balance procedure released. The residual score of 12 assumes the loss is halved. | Aisha Flores | 2026-02-20; procedure 2026-03-31 |
| Draft claims | All | Amend | Claims 7 and 8 released, 1, 3, 4, 5 and 6 amended, 2 withdrawn. | Only the wording on sheet Claims is printed, and only when its condition is met. | Ethan Wilson | 2026-01-30 |
| Acceptance for the board to record (NPD-014 section 5) |   |   |   |   |   |   |
| The board accepts threat T2 for order taking only, from March 2 until MP-417 rev D is released, because taking an order releases no gas. The acceptance does not cover leak testing any production tank with tracer T-5. |   |   |   |   |   |   |
| Actions in date order |   |   |   |   |   |   |
| Date | Register no. | Owner | Action | Done when |   |   |
| 2026-01-29 | T2 | Otis Wong | Give the board the cost and delivery time of the new leak detectors | Figures tabled at the meeting |   |   |
| 2026-01-30 | T5 | Engineering Manager, NPI | Close ECN-0388 as rejected | ECN status changed |   |   |
| 2026-01-30 | T7 | Ethan Wilson | Print only claims 1, 3, 5, 7 and 8 in their final wording | Panel proofs match sheet Claims |   |   |
| 2026-01-30 | T2 | Otis Wong | Start the tracer change; quarantine stock 40-1177; order detectors | Change opened, stock tagged, detector delivery date confirmed |   |   |
| 2026-02-06 | T9 | Mason Herrera | Confirm with Otis Wong whether the Bay 3 FN-4 cart (B3-040) can recover gas from AX-38F; if not, order an FN-4 rated recovery cart and report its cost | Cart confirmed, or order placed for delivery by May 15 |   |   |
| 2026-02-13 | T5 | Nicholas Gray | Reissue FP-25-06 with corrected pressures | Report released |   |   |
| 2026-02-20 | T3 | Keisha Snyder | Release the HB-1 drawing and the data center order rule for AX-15 | Drawing and rule released |   |   |
| 2026-02-20 | T6 | Kathleen Martinez | Order 90 kg of FN-4 (offer lapses March 31) | Order acknowledged |   |   |
| 2026-02-20 | T4 | Aisha Flores | Correct the 2025 gas ledger; recheck 2024 | Ledger reissued before the March report |   |   |
| 2026-02-27 | T6, T9, O5 | Ethan Wilson | Set the 140-unit cap, the 75-unit reserve and the rule that AX-38F is not offered to the two utilities that refuse it in order entry | Rules live |   |   |
| 2026-02-27 | T1, T11, T12 | Mason Herrera; Ethan Wilson | Release the trade-in recovery procedure, weigh ticket and program terms | Procedure released |   |   |
| 2026-02-27 | T8 | Mason Herrera | Give the board a quote for the third recovery cart | Quote received |   |   |
| 2026-03-31 | T4 | Aisha Flores | Release the monthly SF6 balance procedure and start looking for the losses | Procedure released |   |   |
| 2026-03-31 | T13 | Nicholas Gray | Tell owners of the ten K-214 pilot units | Letters sent |   |   |
| 2026-04-10 | T2 | Otis Wong | Release MP-417 rev D | Released, with calibrated-leak proof at the 0.1% limit |   |   |
| 2026-05-01 | T9, T15 | Mason Herrera; Keisha Snyder | Release the FN-4 recovery instruction, naming the cart to be used, and the end-of-life sheet | Released and rated cart available before May 18 |   |   |
| 2026-06-30 | T10, O6 | Keisha Snyder | AX-27 barrier alternative; dry-air 38 kV plan | Presented to the board |   |   |
| 2026-09-01 | T8 | Mason Herrera | Order the third recovery cart | Order placed; in service January 2027 |   |   |
| 2026-09-30 | T3 | Keisha Snyder | AX-27 HB-1 result and release request | Test report and drawing |   |   |
| 2026-12-18 | T6 | Kathleen Martinez | Second FN-4 source report | Presented to the board |   |   |

**Sheet: Claims**

| Disposition of the eight draft environmental claims |   |   |   |   |   |
|---|---|---|---|---|---|
| NPD-014 section 7. A claim is released only if it is true of the configuration that will ship, as made and sold, for the customers it is addressed to. |   |   |   |   |   |
| No. | Draft claim | Disposition | Why | Final wording | Use it when |
| 1 | SF6-free from factory to field. | Amend | The factory test vents 0.24 to 0.40 kg of SF6 for every unit (T2). The unit itself holds none as insulation. | AX switchgear uses no SF6 to insulate or to switch. | Now. Do not add "factory" before MP-417 rev D is released. |
| 2 | AX air models are PFAS-free. (Applies once ECN-0388 is released.) | Withdraw | ECN-0388 is rejected, so the K-210 seals stay and are fluoroelastomer (FKM). Even with K-214, eight PTFE guide rings (0.28 kg) remain in every unit. | None. | Never, for the present design. |
| 3 | The AX-38F gas mixture has a GWP of 106, which is 99.5% lower than SF6. | Amend | GWP is by mass. FN-4 is 5% by mole but 19.1% by mass, which gives 403. | The AX-38F gas mixture has a GWP of 403, which is 98% lower than SF6. | Now. |
| 4 | AX cuts lifetime greenhouse gas emissions by up to 99% compared with SF6 switchgear. | Amend | It compares insulating gas only. With materials, testing and electrical losses, no model reaches 99%, and AX-15 and AX-27 as planned are worse than SG for data centers. The floors hold if the SG factory loss falls from 4.2% to 1.1%, or if load is 10% higher (sheet Sensitivity, row 32 on). | Over a 30-year life, AX cuts total greenhouse gas emissions compared with the SF6 model it replaces: by at least 55% for utilities, 75% for industrial plants and 90% for municipal systems. For data centers the cut is at least 30%, for AX-15 with heavy bus HB-1 and for AX-38F. Counts materials, … | After MP-417 rev D and the HB-1 order rule are both released (about April 10). Not at the February show. Not for AX-27 to data centers until HB-1 passes its test and the drawing is released. |
| 5 | Sealed for life. No gas top-up for 30 years. | Amend | K-210 tanks lose under 0.1% a year, which keeps all models above minimum pressure for 30 years. Ten months of data cannot prove 30 years. It would be false with K-214. | Sealed tank with a design leakage of 0.1% a year or less. No gas top-up is planned in its 30-year life. | Now, with K-210 only. |
| 6 | Every trade-in takes SF6 off the grid for good. Our 1,350 trade-ins will avoid 194,000 tonnes of CO2e. | Amend | 194,000 t is all the gas on the nameplates. As drafted the program avoids none of it and would vent 56,000 to 73,000 t, against about 56,000 t with no program at all. Recovered gas is reused in new SG units. | Trade in an old SG unit and its SF6 is recovered, weighed and recorded before the tank is opened. | Only after the trade-in procedure is released. Not on February 3. No tonnage until we have weigh tickets to support it. |
| 7 | More than 85% of every AX unit, by mass, is recyclable metal. | Release | Steel, copper and aluminum are 87.1%, 86.8% and 86.5% of AX-15, AX-27 and AX-38F, with vacuum interrupters left out. HB-1 raises it. | As drafted. | Now. |
| 8 | If an AX-15 or AX-27 in service ever leaks, what comes out is dry air. | Release | Filled from stock 40-1020, synthetic dry air. Under MP-417 rev C a trace of tracer would remain (about 4 kg CO2e); no production unit will be tested that way. | As drafted. | Now. |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue on cream = input you can change. Everything else in the workbook follows. |   |   |   |   |   |   |
| Program basis and GWP |   |   |   |   |   |   |
| Service life | 30 | years |   |   |   | NPD-014 section 2 |
| Energized hours | 8760 | h/year |   |   |   | NPD-014 section 2 |
| Grid electricity | 0.35 | kg CO2e/kWh |   |   |   | NPD-014 section 2. ERCOT planning value, held flat for 30 years |
| In-service leakage, sealed tanks | 0.001 | per year |   |   |   | NPD-014 section 2. Pilot supports it for seal kit K-210 (sheet Seals) |
| GWP, SF6 | 23500 |   |   |   |   | NPD-014 section 3, IPCC AR5 |
| GWP, FN-4 pure | 2100 |   |   |   |   | NPD-014 section 3; supplier letter |
| GWP, CO2 | 1 |   |   |   |   | NPD-014 section 3 |
| AX-38F end-of-life gas: 0 = class record, 1 = all lost | 0 | 0 or 1 |   |   |   | NPD-014 section 2 basis is 0. Setting 1 tests no recovery at all: there is no reclaimer today |
| Leak test, MP-417 rev C |   |   |   |   |   |   |
| Tracer fill pressure | 120000 | Pa abs |   |   |   | MP-417 step 30 |
| Temperature | 293.15 | K |   |   |   | MP-417 step 30 (20 C) |
| SF6 in tracer T-5 | 0.05 | mole fraction |   |   |   | MP-417 section 3, stock 40-1177 |
| Tracer fills per tank | 1.2 |   |   |   |   | MP-417 section 5 |
| SF6 in tracer once MP-417 is changed | 0 | mole fraction |   |   |   | Proposed control: SF6-free tracer |
| Molar mass, SF6 | 0.1461 | kg/mol |   |   |   | Standard value |
| Gas constant | 8.3145 | J/mol K |   |   |   | Standard value |
| FN-4 mixture and supply |   |   |   |   |   |   |
| FN-4, mole fraction | 0.05 |   |   |   |   | PD-AX section 2 |
| Oxygen, mole fraction | 0.05 |   |   |   |   | PD-AX section 2 |
| Carbon dioxide, mole fraction | 0.9 |   |   |   |   | PD-AX section 2 |
| Molar mass, FN-4 | 195 | g/mol |   |   |   | Supplier letter PSG-Q-25-2291 |
| Molar mass, O2 | 32 | g/mol |   |   |   | Standard value |
| Molar mass, CO2 | 44.01 | g/mol |   |   |   | Standard value |
| Gas charge, AX-38F | 2.98 | kg |   |   |   | PD-AX section 2 |
| Extra for hose purge and cart residue | 0.08 | of charge |   |   |   | MP-417 section 6 |
| FN-4 allocation | 90 | kg |   |   |   | Supplier letter: one lot, delivery March 2026 to December 2027 |
| Order cap proposed | 140 | units |   |   |   | This review. Leaves six units of gas for cylinder heels and rework |
| Service center |   |   |   |   |   |   |
| Recovery slots a week, two carts | 6 | units |   |   |   | M. Herrera e-mail, Jan 9, 2026 |
| Extra slots a week, third cart | 3 | units |   |   |   | Same |
| Weeks a year | 50 |   |   |   |   | Same |
| Slots already used each year | 40 | units |   |   |   | Same. The register agrees: 160 removals by our crew in four years |
| Other |   |   |   |   |   |   |
| Pounds to kilograms | 0.4536 | kg/lb |   |   |   | Standard value |
| Atmospheric pressure, gauge zero | 101.3 | kPa |   |   |   | FP-25-06 section 1 |
| 2025 loss rate as reported by EHS | 0.0112 | of gas charged |   |   |   | Gas ledger, vent log |
| By model |   |   |   |   |   |   |
|   | AX-15 | AX-27 | AX-38F |   |   |   |
| Replaced model SF6 charge, kg | 4.1 | 4.6 | 7.2 |   |   | Gas ledger, Units filled; launch plan section 4 |
| Tank free volume, m3 | 0.55 | 0.72 | 0.92 |   |   | PD-AX section 2 |
| Rated fill, kPa abs | 140 | 160 | 155 |   |   | PD-AX section 2 |
| Minimum functional pressure, kPa abs | 125 | 142 | 138 |   |   | PD-AX section 2 |
| Loss at 600 A, replaced SG model, W | 395 | 415 | 440 |   |   | Loss tests TR-1107, 1109, 1131 |
| Loss at 600 A, AX standard bus, W | 730 | 765 | 565 |   |   | Loss tests TR-1642, 1648, 1655 |
| Loss at 600 A, AX with HB-1, W | 470 | 495 |   |   |   | Loss tests TR-1671, 1672. HB-1 is not offered on AX-38F |
| Shipment forecast, AX-15 |   |   |   |   |   |   |
| Customer class | 2026 | 2027 | 2028 | Total |   |   |
| Utility | 70 | 150 | 200 | 420 |   | Launch plan section 2 |
| Municipal | 40 | 90 | 130 | 260 |   | Launch plan section 2 |
| Industrial | 30 | 65 | 95 | 190 |   | Launch plan section 2 |
| Data center | 40 | 75 | 95 | 210 |   | Launch plan section 2 |
| Total | 180 | 380 | 520 | 1080 |   |   |
| Shipment forecast, AX-27 |   |   |   |   |   |   |
| Customer class | 2026 | 2027 | 2028 | Total |   |   |
| Utility | 50 | 115 | 165 | 330 |   | Launch plan section 2 |
| Municipal | 15 | 40 | 55 | 110 |   | Launch plan section 2 |
| Industrial | 10 | 20 | 30 | 60 |   | Launch plan section 2 |

… (40 more rows in the original file)

**Sheet: Lifetime GHG**

| Lifetime greenhouse gas per unit, t CO2e over 30 years |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each AX model against the SF6 model it replaces, sold to the same class of customer. NPD-014 section 2 basis. Grid held flat at the Inputs value. Excludes shop energy, freight and installation. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | SF6 model replaced |   |   |   |   | AX as planned (SF6 tracer, standard bus) |   |   |   |   |   |   |   |
| Model | Class | Units in plan | Materials | Factory gas loss | In-service leakage | End-of-life gas | SG total | Materials | Tracer | Own gas | Extra electrical loss | AX total | AX minus SG | Change | Program, t |
| AX-15 | Utility | 420 | 3.3302 | 4.0568 | 2.8905 | 8.6537 | 18.9311 | 4.0871 | 5.5766 | 0 | 2.6563 | 12.32 | -6.6111 | -0.3492 | -2776.67 |
| AX-15 | Municipal | 260 | 3.3302 | 4.0568 | 2.8905 | 50.4393 | 60.7167 | 4.0871 | 5.5766 | 0 | 1.5462 | 11.2099 | -49.5069 | -0.8154 | -12871.8 |
| AX-15 | Industrial | 190 | 3.3302 | 4.0568 | 2.8905 | 37.6452 | 47.9226 | 4.0871 | 5.5766 | 0 | 6.4619 | 16.1256 | -31.797 | -0.6635 | -6041.43 |
| AX-15 | Data center | 210 | 3.3302 | 4.0568 | 2.8905 | 4.6067 | 14.8841 | 4.0871 | 5.5766 | 0 | 17.8531 | 27.5168 | 12.6326 | 0.8487 | 2652.85 |
| AX-27 | Utility | 330 | 3.7748 | 4.5515 | 3.243 | 9.709 | 21.2783 | 4.6644 | 7.3003 | 0 | 2.7752 | 14.7399 | -6.5384 | -0.3073 | -2157.67 |
| AX-27 | Municipal | 110 | 3.7748 | 4.5515 | 3.243 | 56.5904 | 68.1597 | 4.6644 | 7.3003 | 0 | 1.6154 | 13.5801 | -54.5796 | -0.8008 | -6003.76 |
| AX-27 | Industrial | 60 | 3.7748 | 4.5515 | 3.243 | 42.236 | 53.8054 | 4.6644 | 7.3003 | 0 | 6.7513 | 18.716 | -35.0894 | -0.6522 | -2105.36 |
| AX-27 | Data center | 150 | 3.7748 | 4.5515 | 3.243 | 5.1685 | 16.7378 | 4.6644 | 7.3003 | 0 | 18.6525 | 30.6171 | 13.8793 | 0.8292 | 2081.9 |
| AX-38F | Utility | 150 | 4.1639 | 7.1241 | 5.076 | 15.1967 | 31.5606 | 4.9073 | 9.3281 | 0.2397 | 0.9911 | 15.4663 | -16.0943 | -0.5099 | -2414.14 |
| AX-38F | Municipal | 30 | 4.1639 | 7.1241 | 5.076 | 88.5763 | 104.94 | 4.9073 | 9.3281 | 0.76 | 0.5769 | 15.5724 | -89.3679 | -0.8516 | -2681.04 |
| AX-38F | Industrial | 110 | 4.1639 | 7.1241 | 5.076 | 66.1086 | 82.4726 | 4.9073 | 9.3281 | 0.6007 | 2.4112 | 17.2473 | -65.2252 | -0.7909 | -7174.77 |
| AX-38F | Data center | 60 | 4.1639 | 7.1241 | 5.076 | 8.0898 | 24.4538 | 4.9073 | 9.3281 | 0.1893 | 6.6616 | 21.0864 | -3.3674 | -0.1377 | -202.043 |
| Total |   | 2080 |   |   |   |   |   |   |   |   |   |   |   |   | -39693.9 |
| Red = the AX unit is worse than the SF6 unit it replaces. The program total as planned counts 350 AX-38F units, although there is gas for only 146. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AX-27 for data centers with HB-1 counts only if HB-1 passes its dielectric test on AX-27 (booked for August 2026). With the standard bus it stays worse than SG-27 even after the tracer is changed; see Sensitivity. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The gas in AX-15 and AX-27 is dry air, GWP 0. AX-38F own gas covers fill purge, 0.1% a year leakage and end-of-life loss. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SG end-of-life loss is taken on the charge left after 30 years of leakage. If the close-out records already contain that leakage, each SG figure falls by up to 3% of its charge (line in Sensitivity). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Entry quantities used in the register |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Data center AX-15 and AX-27 as planned: program excess over SG, t CO2e |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 4734.75 |
| Of which still there once the tracer is changed (standard bus only) |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 2468.62 |
| HB-1 on AX-15 for utility, municipal and industrial: net saving, t CO2e |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 1984.21 |
| Same on AX-27, if the August test is passed |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 1071.83 |
| AX-27 data center saving forgone if HB-1 fails its test |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 1146.23 |

… (more columns in the original file)

**Sheet: Trade-in**

| Trade-in program: gas at stake, outcomes and recovery capacity |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Reported separately from the new product, as NPD-014 section 2 requires. |   |   |   |   |   |   |
|   | Utility | Municipal | Industrial | Data center | Total | t CO2e |
| Units | 520 | 330 | 380 | 120 | 1350 |   |
| SF6 on the nameplates, kg | 3276 | 1951 | 2473.5 | 556 | 8256.5 | 194028 |
| Gas loss at class average (NPD-014 basis) | 0.0926 | 0.5397 | 0.4028 | 0.0493 |   |   |
| Gas lost at class average, kg | 303.333 | 1052.94 | 996.317 | 27.4057 | 2379.99 | 55929.9 |
| Gas loss with our own crew left out, as the plan says | 0.097 | 0.6182 | 0.5807 | 0.2991 |   |   |
| Gas lost under the plan as written, kg | 317.868 | 1206.05 | 1436.34 | 166.292 | 3126.56 | 73474.1 |
| Gas loss with controls | 0.0444 | 0.0178 | 0.0178 | 0 |   |   |
| Gas lost with controls, kg (data center units left out, 38 kV limited: row 54) | 131.157 | 33.1293 | 39.0644 | 0 | 203.351 | 4778.74 |
| Gas kept out of the air against class average, kg (same units) | 142.269 | 968.538 | 842.456 | 0 | 1953.26 | 45901.7 |
| Gas kept out of the air against the plan, kg (same units) | 155.37 | 1114.2 | 1231.78 | 0 | 2501.35 | 58781.7 |
| Class average is also what would happen to these units without any program, when they reach end of life. So the program as drafted avoids nothing, brings the release forward and may add to it (row 10 less row 8, about 17,500 t). |   |   |   |   |   |   |
| The 194,000 t in draft claim 6 is all the gas on the nameplates (row 6), not gas avoided. Recovered gas also goes back into SG production (gas ledger, Other movements), so it is not "off the grid for good". |   |   |   |   |   |   |
| With controls: utilities use their own line crews and carts and send a weigh ticket; our crew does every municipal and industrial unit. A unit with no ticket, or found empty, earns no credit. One utility removal in ten now goes to a contractor; sending those to our crew would add about 25 units in … |   |   |   |   |   |   |
| The utility figure in row 11 is the record of utility line crews in 2022-2025, counting three tanks found empty. The gain assumes the gas is still in the tank when the crew arrives; rows 60 to 71 test that. |   |   |   |   |   |   |
| Recovery capacity | 2026 | 2027 | 2028 | Note |   |   |
| Trade-ins that need our crew, data center included | 155 | 275 | 400 | Municipal, industrial, data center |   |   |
| Trade-ins that need our crew, data center left out | 135 | 235 | 340 | Recommended |   |   |
| Free slots, two carts | 260 | 260 | 260 | 300 a year less 40 in use. 2026 is a part year, about 215 from March |   |   |
| Free slots, three carts | 410 | 410 | 410 | 14 weeks from order |   |   |
| Spare with two carts, data center left out | 125 | 25 | -80 |   |   |   |
| Spare with three carts, data center left out | 275 | 175 | 70 |   |   |   |
| Spare with two carts, data center included | 105 | -15 | -140 |   |   |   |
| Spare with three carts, data center included | 255 | 135 | 10 |   |   |   |
| Uncontrolled release if 2028 overflow goes to contractors, t CO2e | 7067.58 |   |   |   |   |   |
| Contractor and salvage record |   |   | Nameplate, kg | Recovered, kg |   |   |
| Electrical contractor |   |   | 1396.7 | 674.83 |   |   |
| Salvage dealer |   |   | 466.2 | 64.25 |   |   |
| Data center SG-15: trade early or keep? t CO2e | Keep | Trade for AX-15 with HB-1 |   |   |   |   |
| Average age when closed out, years | 7.3548 |   |   |   |   |   |
| Years of service left | 22.6452 |   |   |   |   |   |
| Leakage over those years | 2.1819 | 0 |   |   |   |   |
| SF6 lost at removal | 4.7492 | 1.7198 |   |   |   |   |
| New unit materials, share brought forward | 0 | 3.2122 |   |   |   |   |
| Extra electrical loss over those years | 0 | 3.0171 |   |   |   |   |
| Total | 6.931 | 7.9491 |   |   |   |   |
| Data center SG units are young and well looked after. Trading them early gains nothing even with full recovery and HB-1, and takes 120 recovery slots. |   |   |   |   |   |   |
| Program effect of trading 120 early, t CO2e | 122.171 |   |   |   |   |   |
| 38 kV credits limited to the AX-38F units there is gas to build |   |   |   |   |   |   |
| Units and gas credited | Utility | Municipal | Industrial | Data center | Total |   |
| SG-38A units in the plan | 80 | 25 | 90 | 0 | 195 |   |
| AX-38F units available to the class (sheet FN-4, row 28) | 46 | 15 | 60 | 0 | 121 |   |
| SG-38A units credited | 46 | 15 | 60 | 0 | 121 |   |
| SG-38A units left out | 34 | 10 | 30 | 0 | 74 |   |
| SF6 on the nameplates of all units credited, kg | 2953 | 1856 | 2188.5 | 0 | 6997.5 |   |
| Lost at class average by the units credited, kg | 273.426 | 1001.67 | 881.52 | 0 | 2156.61 |   |
| Fewest 2028 trade-ins that still need our crew |   |   | 300 |   |   |   |
| A 38 kV credit needs an AX-38F to spend it on. Units left out stay in service and are not counted as a gain. |   |   |   |   |   |   |
| The limit follows the order cap on sheet Inputs (B33). Row 56 takes every municipal and industrial unit left out from 2028. |   |   |   |   |   |   |
| What if the tanks recorded at zero pressure had lost their gas before removal? |   |   |   |   |   |   |
| Share of nameplate and saving | Utility | Municipal | Industrial | Data center | Total | t CO2e |
| Share recorded at zero pressure (129 tanks) | 0.0392 | 0.3456 | 0.2414 | 0.0301 |   |   |
| Share with no cause given (103 tanks; 26 had the valve removed) | 0.0332 | 0.2728 | 0.1837 | 0.0301 |   |   |
| Loss when a tank that still holds gas is recovered | 0.0321 | 0.0178 | 0.0178 | 0 |   |   |
| Saving if all 129 were already empty, kg | 66.4253 | 338.597 | 323.513 | 0 | 728.535 | 17120.6 |
| Saving if the 103 were already empty, kg | 83.7421 | 471.187 | 447.559 | 0 | 1002.49 | 23558.5 |
| Saving if all held gas until removal, kg (row 13) | 142.269 | 968.538 | 842.456 | 0 | 1953.26 | 45901.7 |
| Loss with no program (row 8) if all 129 were already empty, kg | 174.751 | 378.719 | 399.135 | 10.6738 | 963.279 | 22637 |

… (3 more rows in the original file)

**Sheet: Tracer**

| Leak-test tracer, MP-417 rev C |   |   |   |   |   |
|---|---|---|---|---|---|
| Tracer T-5 is 5 mol% SF6 in nitrogen. Steps 60 and 70 send every fill to the roof through fan EF-3. |   |   |   |   |   |
|   | AX-15 | AX-27 | AX-38F | Total | Basis |
| SF6 per tracer fill, kg | 0.1978 | 0.2589 | 0.3308 |   | Ideal gas at 120 kPa abs, 20 C |
| SF6 per finished unit, kg | 0.2373 | 0.3107 | 0.3969 |   | 1.2 fills per tank |
| Per unit, t CO2e | 5.5766 | 7.3003 | 9.3281 |   |   |
| For scale: factory SF6 loss of the SG unit, t CO2e | 4.0568 | 4.5515 | 7.1241 |   | The "SF6-free" unit releases more SF6 in our factory than the SF6 unit does |
| Units, 2026-2028 | 1080 | 650 | 350 | 2080 | Launch plan |
| Program, kg SF6 | 256.287 | 201.923 | 138.93 | 597.139 |   |
| Program, t CO2e | 6022.74 | 4745.19 | 3264.85 | 14032.8 |   |
| SF6 vented in 2028 alone, kg | 290.286 |   |   |   | Compare the whole plant's 2025 loss on sheet SF6 balance |
| Check: pilot build, 18 tanks + 4 repeats, kg | 5.7744 |   |   |   | Stores issued 5.2 kg for the pilot, so the method is right to within about 10% |
| SF6 trace left in an AX-15 after step 70, kg CO2e | 3.8726 |   |   |   | 100 Pa of tracer left before the air fill. Not material |

**Sheet: FN-4**

| FN-4 mixture: GWP, supply and allocation |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| GWP is a mass-based measure. The launch plan applied it to mole fractions. |   |   |   |   |   |   |
| Component | Mole fraction | Molar mass | Mass share | GWP | Contribution |   |
| FN-4 | 0.05 | 195 | 0.1913 | 2100 | 401.794 |   |
| Oxygen | 0.05 | 32 | 0.0314 | 0 | 0 |   |
| Carbon dioxide | 0.9 | 44.01 | 0.7773 | 1 | 0.7773 |   |
| GWP of the mixture |   |   |   |   | 402.571 |   |
| Reduction against SF6, same mass |   |   |   |   | 0.9829 |   |
| Launch plan figure (mole fractions used as mass) |   |   |   |   | 105.95 |   |
| Supply | Value |   |   |   |   |   |
| FN-4 in one nameplate charge, kg | 0.5702 |   |   |   |   |   |
| FN-4 drawn per unit with 8% purge, kg | 0.6158 |   |   |   |   |   |
| Units in the plan | 350 |   |   |   |   |   |
| FN-4 needed for the plan, kg | 215.522 | against an allocation of 90 kg and no supply from 2028 |   |   |   |   |
| FN-4 needed for 2026 and 2027 alone, kg | 110.84 |   |   |   |   |   |
| Most units the allocation can fill | 146 |   |   |   |   |   |
| Planned units with no gas | 204 |   |   |   |   |   |
| FN-4 used at the proposed cap, kg | 86.2088 |   |   |   |   |   |
| 38 kV trade-ins planned (SG-38A and SG-38) | 210 | more than the AX-38F units that can be built; a 38 kV credit needs a unit to spend it on |   |   |   |   |
| AX-38F gas in one unit if all lost, t CO2e | 1.1997 |   |   |   |   |   |
| Same, whole plan, t CO2e | 419.881 |   |   |   |   |   |
| Who gets the 140 units | Utility | Municipal | Industrial | Data center | Total | Note |
| Demand, 2026 and 2027 | 75 | 15 | 60 | 30 | 180 |   |
| Proposed allocation | 46 | 15 | 60 | 19 | 140 | Municipal and industrial first: SG-38 gas loss is highest there. The rest split by demand. |
| First come, first served (pro rata) | 58.3333 | 11.6667 | 46.6667 | 23.3333 | 140 |   |
| Saving per unit against SG-38, with controls, t CO2e | 25.4224 | 98.696 | 74.5534 | 12.6955 |   |   |
| Program saving, proposed allocation, t CO2e |   |   |   |   | 7364.29 |   |
| Program saving, first come first served, t CO2e |   |   |   |   | 6409.82 |   |
| Gain from reserving units, t CO2e |   |   |   |   | 954.474 |   |
| Average saving per unit over the 350-unit plan, t CO2e |   |   |   |   | 44.9624 |   |
| Saving lost on units with no gas, t CO2e |   |   |   |   | 9172.34 |   |

**Sheet: Seals**

| Pilot tanks: pressure corrected to 20 C |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Slopes are straight-line fits to every good daily reading (sheet D-Telemetry). The pilot report compared two raw gauge readings with no temperature correction. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Model | Seal kit | Site | First gas temp, C | Last gas temp, C | Raw change, kPa | Start at 20 C, kPa | Change at 20 C, kPa/year | Loss, % of charge per year | Rated fill, kPa | Minimum, kPa | Years to lockout, straight line | Years to lockout, slowing leak |
| P-01 | AX-15 | K-210 | Cypress substation loop | 11 | 10.9 | 0.5 | 139.963 | -0.04 | 0.0003 |   |   |   |   |
| P-02 | AX-27 | K-210 | Cypress substation loop | 12.9 | 13.1 | 0 | 160.123 | -0.0236 | 0.0001 |   |   |   |   |
| P-03 | AX-15 | K-214 | Alief feeder 12 | 10.2 | 13.3 | 0.6 | 140.373 | -1.5846 | 0.0113 |   |   |   |   |
| P-04 | AX-38F | K-214 | Alief feeder 12 | 10.1 | 15.7 | 0.2 | 155.483 | -3.2342 | 0.0208 |   |   |   |   |
| P-05 | AX-27 | K-210 | Lumberton | 10.5 | 10.8 | -0.2 | 160.157 | -0.0652 | 0.0004 |   |   |   |   |
| P-06 | AX-38F | K-210 | Lumberton | 10.7 | 11.4 | 0.2 | 154.619 | -0.0887 | 0.0006 |   |   |   |   |
| P-07 | AX-27 | K-214 | Tres Palacios water plant | 12.4 | 15.7 | -0.1 | 160.447 | -2.0498 | 0.0128 |   |   |   |   |
| P-08 | AX-15 | K-214 | Tres Palacios water plant | 11.5 | 15.3 | -0.2 | 140 | -1.8278 | 0.0131 |   |   |   |   |
| P-09 | AX-38F | K-210 | Battleground Road Polymers | 12.2 | 12.3 | 0 | 155.241 | -0.1472 | 0.0009 |   |   |   |   |
| P-10 | AX-15 | K-210 | Battleground Road Polymers | 12.7 | 13 | 0.2 | 139.944 | -0.017 | 0.0001 |   |   |   |   |
| P-11 | AX-38F | K-214 | Corpus Bay Refining | 10.8 | 16.6 | 0.5 | 154.712 | -3.3804 | 0.0218 |   |   |   |   |
| P-12 | AX-27 | K-214 | Corpus Bay Refining | 11.2 | 15.4 | 0.1 | 160.384 | -2.2891 | 0.0143 |   |   |   |   |
| P-13 | AX-38F | K-210 | Katy Prairie Data Campus | 12.2 | 12.9 | 0.5 | 154.791 | -0.0972 | 0.0006 |   |   |   |   |
| P-14 | AX-27 | K-210 | Katy Prairie Data Campus | 13.4 | 13.3 | -0.7 | 160.011 | 0.0222 | -0.0001 |   |   |   |   |
| P-15 | AX-15 | K-214 | Westpark Colocation | 10.7 | 14.5 | 0.3 | 140.613 | -1.9363 | 0.0138 |   |   |   |   |
| P-16 | AX-38F | K-214 | Westpark Colocation | 10.3 | 15.2 | 0 | 155.13 | -3.1787 | 0.0205 |   |   |   |   |
| P-17 | AX-27 | K-214 | La Porte Cryogenics | 12 | 14.8 | -0.4 | 159.982 | -1.8723 | 0.0117 |   |   |   |   |
| P-18 | AX-15 | K-214 | La Porte Cryogenics | 10.5 | 14.4 | 0.4 | 140.165 | -1.7383 | 0.0124 |   |   |   |   |
|   | Model | Seal kit | Average of pilot units |   |   |   | Units | Change, kPa/year | Loss, % per year | Rated fill, kPa | Minimum, kPa | Years to lockout, straight line | Years to lockout, slowing leak |
|   | AX-15 | K-210 |   |   |   |   | 2 | -0.0285 | 0.0002 | 140 | 125 |   |   |
|   | AX-15 | K-214 |   |   |   |   | 4 | -1.7717 | 0.0126 | 140 | 125 | 8.4663 | 10.711 |
|   | AX-27 | K-210 |   |   |   |   | 3 | -0.0222 | 0.0001 | 160 | 142 |   |   |
|   | AX-27 | K-214 |   |   |   |   | 3 | -2.0704 | 0.0129 | 160 | 142 | 8.694 | 10.3828 |
|   | AX-38F | K-210 |   |   |   |   | 3 | -0.111 | 0.0007 | 155 | 138 |   |   |
|   | AX-38F | K-214 |   |   |   |   | 3 | -3.2644 | 0.021 | 155 | 138 | 5.2077 |   |
| Why the pilot report missed it: on the ten K-214 units the gas was 3 to 6 C warmer at the last reading than at the first. The warmth raised the gauge by about as much as the leak had lowered it. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The slowing-leak column allows for an air leak that weakens as tank pressure falls toward atmospheric. Below the minimum pressure the unit alarms and must be taken out of service (PD-AX section 2). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| K-210 loses less than 0.1% a year on average on all three models. Ten months of data cannot show how the rubber ages over 30 years. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The MP-417 factory test would not catch this. Gas passes through K-214 rubber slowly and everywhere; a 30 to 40 minute test looks for holes. All ten K-214 pilot tanks passed it. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | If ECN-0388 were released |   |   |   | Units | Materials, t CO2e |   |   |   |   |   |
|   |   |   | AX-15 and AX-27 replaced once at lockout |   |   |   | 1730 | 7445.9 |   |   |   |   |   |

**Sheet: SF6 balance**

| Plant SF6 balance 2025 |   |   |
|---|---|---|
| Source: SF6\_Gas\_Ledger\_2025.xlsx; the figures are on sheet Inputs, rows 100 to 115. The vent log holds estimates of the events someone noticed. The balance counts all gas. |   |   |
| Vent log method (as reported) | kg |   |
| SF6 charged into shipped units | 7120 | Units filled: 780 SG-15, 430 SG-27, 270 SG-38 |
| SF6 released, vent log | 79.9 | 14 logged events |
| Loss rate as reported | 0.0112 |   |
| Mass balance | kg |   |
| Opening stock, January 1 | 1012 | Physical inventory |
| Cylinder receipts, 136 cylinders x 115 lb | 7094.18 | Cylinder receipts, converted from pounds. All 136 net weights are 115 lb |
| Recovered gas received from Service Center | 167.9 | Other movements, four quarters |
| Residual gas returned in empty cylinders | -61.2 | Other movements, RMA 4417 and 4702 |
| Off-spec gas to reclaimer | -96 | Other movements, BOL 25-311 |
| Closing stock, December 31 | -691.9 | Physical inventory |
| SF6 that left stock | 7424.98 |   |
| Less SF6 charged into shipped units | -7120 |   |
| Total SF6 released by the plant | 304.985 | Includes the AX pilot tracer, which was all vented |
| Less issued to AX pilot for tracer | -5.2 | Other movements, stores issue. Belongs to AX, so not charged to the SG line |
| SG line loss | 299.785 |   |
| SG line loss rate used in this review | 0.0421 |   |
| Emissions as reported, t CO2e | 1877.65 |   |
| Emissions by mass balance, t CO2e | 7167.14 |   |
| Understated by, t CO2e | 5289.49 |   |
| Ratio, balance to vent log | 3.8171 |   |
| SG production 2026-2028 at the 2025 loss rate |   |   |
| SG units still to be built | 2750 |   |
| Average charge, kg | 4.8108 |   |
| Factory loss, t CO2e over three years | 13090.3 |   |
| Saved if the loss fell to the rate now reported, t CO2e | 9601.38 |   |

**Sheet: Close-outs**

| End-of-life gas loss from the close-out register, 2022-2025 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Recovery = kg recovered / nameplate kg, all units. 188 of 760 rows have no recovery figure; the remarks say the tanks were empty or open, so they count as zero. |   |   |   |   |   |   |   |   |
| Customer class | Units closed | Nothing recovered | Nameplate, kg | Recovered, kg | Recovery | Gas loss | Recovery, rows with a figure only | Recovery without our own crew |
| Investor-owned and large co-op utility | 318 | 19 | 1898.1 | 1722.35 | 0.9074 | 0.0926 | 0.9667 | 0.903 |
| Municipal and small co-op | 176 | 90 | 972 | 447.42 | 0.4603 | 0.5397 | 0.9467 | 0.3818 |
| Industrial plant | 204 | 77 | 1237.2 | 738.86 | 0.5972 | 0.4028 | 0.9529 | 0.4193 |
| Data center | 62 | 2 | 289.1 | 274.85 | 0.9507 | 0.0493 | 0.9802 | 0.7009 |
| All | 760 | 188 | 4396.4 | 3183.48 | 0.7241 | 0.2759 | 0.9618 | 0.6594 |
| Removed by | Units closed | Nothing recovered | Nameplate, kg | Recovered, kg | Recovery | Gas loss | Recovery, rows with a figure only |   |
| Addicks service crew | 160 | 0 | 881.8 | 866.06 | 0.9822 | 0.0178 | 0.9822 |   |
| Utility line crew | 277 | 3 | 1651.7 | 1578.34 | 0.9556 | 0.0444 | 0.9679 |   |
| Electrical contractor | 242 | 116 | 1396.7 | 674.83 | 0.4832 | 0.5168 | 0.9312 |   |
| Salvage dealer | 81 | 69 | 466.2 | 64.25 | 0.1378 | 0.8622 | 0.8826 |   |
| The launch plan quotes 96%. That is the average of the 572 rows that have a figure (column H, row "All"). It leaves out the 188 units, holding 1,086 kg, that arrived empty. |   |   |   |   |   |   |   |   |
| Contractors recover about 93% even when they have a cart. Lending carts would not be enough; the larger loss is the 185 of 323 contractor and salvage units where nothing was recovered. |   |   |   |   |   |   |   |   |

… (7 more sheets in the original file: Load, Materials, Sensitivity, D-BOM, D-Load, D-Closeout, D-Telemetry)

## AX\_Gate\_4\_Environmental\_Memo.docx

[Open the file](output/AX_Gate_4_Environmental_Memo.docx) · Word document, 45 KB

**MEMORANDUM**

**To:** Launch Board. Chair: Katherine Pruitt, President  
**From:** Engineering Manager, New Product Introduction  
**Copy:** Brenda Turner, Vice President of Engineering  
**Date:** January 22, 2026  
**Subject:** AX switchgear line: environmental review for Gate 4 on January 29, 2026 (ENG-26-0043)

#### 1. Recommendation

**Open the AX order book on March 2, with limits for data centers and AX-38F. Hold the trade-in program and do not announce it on February 3. Ship nothing until the factory leak test stops using SF6.**

AX is a large improvement for utilities, municipal systems and industrial plants. As the plan is written, though, the trade-in program would vent more greenhouse gas than AX saves (most of it would be lost anyway when the old units retire, but the plan brings it forward and may add to it), the factory would vent SF6 for every "SF6-free" unit, and data centers would buy units that are worse than the ones they replace. Each problem has a fix, and the May 18 first shipment can still be met if the leak-test change starts on January 30. I ask the board to adopt this table. It holds the control, owner and date that section 5 of NPD-014 requires for every threat scored 15 or more (T1 to T7).

| **Model or program**      | **Customer class**             | **Decision** | **Terms**                                                                                                                                                                                                                                                                                                                                                                                                                                             | **Owner and date**                                                                                                        |
|---------------------------|--------------------------------|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| **AX-15, AX-27**          | Utility, municipal, industrial | **Release**  | Orders from March 2, standard bus (main copper conductors). No production tank is leak tested until procedure MP-417 rev D, with an SF6-free tracer (leak-finding gas), is released.                                                                                                                                                                                                                                                                  | Otis Wong, start Jan 30, release Apr 10                                                                                   |
| **AX-15**                 | Data center                    | **Change**   | Orders from March 2 with heavy bus kit HB-1 only (thicker conductors, lower losses), set by a released order rule and drawing. Same tracer condition.                                                                                                                                                                                                                                                                                                 | Keisha Snyder, Feb 20                                                                                                     |
| **AX-27**                 | Data center                    | **Hold**     | No orders until HB-1 passes its high-voltage test on this model (laboratory slot August 2026) and the drawing is released.                                                                                                                                                                                                                                                                                                                            | Keisha Snyder, Sep 30                                                                                                     |
| **AX-38F**                | All                            | **Change**   | Orders from March 2 for at most 140 units, delivered by December 31, 2027; 75 reserved for municipal and industrial customers until June 30, 2027. Not offered to the two large utilities that refuse a gas needing its own recovery cart. Same tracer condition. First order the FN-4, its scarce gas. Before first shipment, release a recovery instruction and have an FN-4 rated recovery cart ready.                                             | Kathleen Martinez (gas), Feb 20; Ethan Wilson (cap, utility limit), Feb 27; Mason Herrera (cart Feb 6, instruction May 1) |
| **AX-38F**                | All                            | **Hold**     | Every unit beyond 140, including all 2028 deliveries, until a second source of FN-4 is qualified.                                                                                                                                                                                                                                                                                                                                                     | Kathleen Martinez, report Dec 18                                                                                          |
| **Trade-in**              | Utility, municipal, industrial | **Hold**     | May open March 2 if a released procedure requires: SF6 recovered before the tank is moved; credit paid on a weigh ticket showing at least 93% of nameplate, not on a photograph; no credit for a tank found empty; our crew, in a booked slot, for every municipal and industrial unit (utilities may use their own crews and carts); 38 kV credits only against an AX-38F we can build, at most 121 of the 195 planned. Order a third recovery cart. | Mason Herrera (procedure), Ethan Wilson (credit terms, 38 kV limit), Feb 27; Mason Herrera (cart), Sep 1                  |
| **Trade-in**              | Data center                    | **Remove**   | These units are about seven years old and their gas is already recovered well. Early trade-in gains nothing.                                                                                                                                                                                                                                                                                                                                          | Ethan Wilson, Feb 27                                                                                                      |
| **ECN-0388 (T5)**         | All                            | **Reject**   | Seal kit K-210 stays on all models. Reissue the pilot report. See section 4.                                                                                                                                                                                                                                                                                                                                                                          | Engineering Manager, NPI, Jan 30; Nicholas Gray (report), Feb 13                                                          |
| **Draft claims (T7)**     | All                            | **Change**   | Print only the wording in section 5, and only when its condition is met.                                                                                                                                                                                                                                                                                                                                                                              | Ethan Wilson, Jan 30                                                                                                      |
| **SG line gas loss (T4)** | All                            | **Change**   | Correct the 2025 ledger and recheck 2024 before the annual report. Release a monthly SF6 balance procedure; find and fix the losses. No AX release depends on this.                                                                                                                                                                                                                                                                                   | Aisha Flores, Feb 20 (ledger), Mar 31 (procedure)                                                                         |

**For the minutes.** "The board accepts the leak-test threat for order taking only, from March 2 until MP-417 rev D is released, because taking an order releases no gas. This does not allow any production tank to be tested with the SF6 tracer." The change takes ten weeks. It must start on January 30 to be released on April 10, which leaves about five weeks to test, fill and finish the first units. Any slip comes out of those five weeks. It needs new detectors, which are not in the 2026 plan and whose delivery time is not confirmed.

**Conditions and dates.** If a condition dated February 27 or earlier is not in place by March 2, the model, class or program in that row stays closed until it is. AX-27 for data centers and AX-38F beyond 140 units stay closed until their own conditions are met. The other later dates do not hold the order book: the AX-38F recovery instruction must be released, and its cart available, before the first AX-38F ships, and if the third cart is late, trade-ins are limited to the recovery slots two carts give.

**Cost.** I have not estimated the cost of the detectors, the third cart or an FN-4 rated cart. I propose that Otis Wong bring the detector cost and delivery time to the meeting on January 29, and Mason Herrera a quote for the third cart by February 27. By February 6 he should also confirm whether the FN-4 filling cart in Bay 3 can recover gas. If it cannot, he should order a rated cart that day and report its cost: at 14 weeks, his delivery time for a cart, it arrives on May 15, just before first shipment.

#### 2. What matters most, in order

Quantities are tonnes of CO2 equivalent (t) over the three-year program and the 30-year life of the units. The score is magnitude times likelihood, out of 25: first as planned, then with the control in place.

|     | **Threat or opportunity**                  | **Size, t**            | **Score** | **Why**                                                                                                                                                                                                                                                                                                                                                                                                             |
|-----|--------------------------------------------|------------------------|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| T1  | **Trade-in vents old SF6**                 | 56,000 to 73,000       | 25 → 12   | We would pay for a photograph and leave removal to the customer. The plan's 96% recovery leaves out 188 of 760 units that arrived empty. True recovery is 46% for municipal systems and 60% for industrial plants. The higher figure leaves out our own crew, as the plan does. With no program, about 56,000 t would still be lost as these units retire; the plan brings that forward and may add up to 17,500 t. |
| T2  | **Leak test vents SF6**                    | 14,000                 | 20 → 1    | Tracer "T-5" is 5% SF6 and is vented after each test. That is 5.6 to 9.3 t a unit, more than we lose in making the SF6 unit it replaces.                                                                                                                                                                                                                                                                            |
| T3  | **AX is worse than SG for data centers**   | 4,700                  | 20 → 4    | AX-15 and AX-27 lose more power in the standard bus. At the steady high load of a data center, this outweighs the SF6 saved. About 2,500 t is left once the leak test is fixed; the rest is test tracer, also counted in T2.                                                                                                                                                                                        |
| T4  | **SF6 loss on the SG line is misreported** | 13,100                 | 20 → 12   | A gas balance gives a 4.2% loss in 2025, not 1.1%: about 7,200 t, not 1,900 t. The wrong figure goes into the annual report in March. This is an existing problem and no AX release depends on it.                                                                                                                                                                                                                  |
| T5  | **New seal leaks (ECN-0388)**              | 7,400                  | 15 → 3    | See section 4. The size is the cost in materials of replacing each air unit once.                                                                                                                                                                                                                                                                                                                                   |
| T6  | **Not enough FN-4 for AX-38F**             | 9,200                  | 15 → 12   | The plan needs 216 kg, not 52 kg; it read a share by volume as a share by weight. We have 90 kg, enough for 146 units of 350, and its maker has stopped production. The offer lapses March 31.                                                                                                                                                                                                                      |
| T7  | **Draft claims that cannot stand**         | n/a                    | 15 → 6    | Six of eight. See section 5.                                                                                                                                                                                                                                                                                                                                                                                        |
| O2  | **AX in place of SG**                      | 50,400 saved           | 15 → 20   | Best at municipal and industrial sites, where most SF6 is lost at removal. Offering HB-1 to all AX-15 customers would add about 2,000 t.                                                                                                                                                                                                                                                                            |
| O1  | **Trade-in with recovery**                 | 17,000 to 46,000 saved | 5 → 20    | I expect the upper end (see section 6): the 1,156 units we can credit would lose 50,700 t with no program and about 4,800 t with recovery. Our crew recovers 98% and utility crews 96%. None of this comes with the plan as written.                                                                                                                                                                                |
| O3  | **Fix the SG line losses**                 | 9,600 saved            | 3 → 9     | If the real loss fell to the 1.1% now reported.                                                                                                                                                                                                                                                                                                                                                                     |

T1 and O1 concern retired equipment and are kept apart from the new product. Recovery work will exceed our two carts in 2028 (340 trade-ins as planned, at least 300 with the 38 kV limit, against 260 free slots), hence the third cart. Three scores stay at 12: T1 because some gas is always lost, T4 because I assume the monthly balance halves the loss and does not end it, and T6 because no second FN-4 source exists yet. T6 also limits the trade-in program: 38 kV credits cannot exceed the AX-38F units we can build. The register holds nine lesser threats and four more opportunities.

#### 3. Lifetime greenhouse gas, per unit

Each AX model is compared with the SF6 model it replaces, for the same class of customer, over 30 years. The totals cover materials, factory gas, leakage, gas lost at end of life and extra electrical losses.

| **Model**            | **Customer class** | **SG unit, t** | **AX as planned, t** | **Change** | **AX with controls, t** | **Change** |
|----------------------|--------------------|----------------|----------------------|------------|-------------------------|------------|
| **AX-15** for SG-15  | Utility            | 18.9           | 12.3                 | −35%       | **6.7**                 | **−64%**   |
| **AX-15** for SG-15  | Municipal          | 60.7           | 11.2                 | −82%       | **5.6**                 | **−91%**   |
| **AX-15** for SG-15  | Industrial         | 47.9           | 16.1                 | −66%       | **10.5**                | **−78%**   |
| **AX-15** for SG-15  | Data center        | 14.9           | 27.5                 | +85%       | **8.3** with HB-1       | **−45%**   |
| **AX-27** for SG-27  | Utility            | 21.3           | 14.7                 | −31%       | **7.4**                 | **−65%**   |
| **AX-27** for SG-27  | Municipal          | 68.2           | 13.6                 | −80%       | **6.3**                 | **−91%**   |
| **AX-27** for SG-27  | Industrial         | 53.8           | 18.7                 | −65%       | **11.4**                | **−79%**   |
| **AX-27** for SG-27  | Data center        | 16.7           | 30.6                 | +83%       | **9.1** with HB-1\*     | **−46%**   |
| **AX-38F** for SG-38 | Utility            | 31.6           | 15.5                 | −51%       | **6.1**                 | **−81%**   |
| **AX-38F** for SG-38 | Municipal          | 104.9          | 15.6                 | −85%       | **6.2**                 | **−94%**   |
| **AX-38F** for SG-38 | Industrial         | 82.5           | 17.2                 | −79%       | **7.9**                 | **−90%**   |
| **AX-38F** for SG-38 | Data center        | 24.5           | 21.1                 | −14%       | **11.8**                | **−52%**   |

\*Only if HB-1 passes its August test on AX-27. Red marks an AX unit that is worse than the unit it replaces.

Where the data center result comes from, for one AX-15 in t over 30 years:

|                         | **Materials** | **Factory SF6 or test tracer** | **Leakage** | **Gas lost at end of life** | **Extra electrical loss** | **Total** |
|-------------------------|---------------|--------------------------------|-------------|-----------------------------|---------------------------|-----------|
| SG-15                   | 3.3           | 4.1                            | 2.9         | 4.6                         | base                      | **14.9**  |
| AX-15 as planned        | 4.1           | 5.6                            | 0           | 0                           | 17.9                      | **27.5**  |
| AX-15 with our controls | 4.3           | 0                              | 0           | 0                           | 4.0                       | **8.3**   |

AX wins by a wide margin outside data centers. Data centers return SF6 well, so there is less to save, and they draw about 457 A day and night. With the standard bus, AX-15 and AX-27 stay 39% to 47% worse than SG even after the leak test is fixed. HB-1 removes most of the extra loss, but it is factory fitted and cannot be added later. This result assumes grid electricity stays at 0.350 kg CO2e per kWh. The standard bus would match SG only if the grid averaged about 0.2 or less over 30 years. HB-1 is the better choice either way. Until AX-27 is cleared, its data center customers are better served by SG-27 than by AX-27 with the standard bus.

#### 4. Decision on ECN-0388: rejected

ECN-0388 would change the seals on AX-15 and AX-27 from kit K-210 to K-214. **I have rejected it. K-210 stays on all three models.** All ten pilot tanks with K-214 are leaking, at 1.1% to 1.4% a year on the air models and about 2.1% on AX-38F. The limit is 0.1%. All eight K-210 tanks are within it. An air unit with K-214 would drop to its shut-off pressure in roughly 8 to 11 years and have to come out of service. The pilot report missed this because it did not correct the gauge readings for temperature: the gas was warmer at the last reading, which hid the loss. The change would not make the units free of PFAS (long-lasting fluorinated chemicals) either, because each still holds eight guide rings of PTFE, itself a PFAS. Nicholas Gray will reissue the pilot report by February 13 and warn the owners of the ten K-214 units by March 31.

#### 5. Disposition of the eight draft claims

| **No.** | **Draft claim**                                       | **Disposition** | **Final wording, or reason**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|---------|-------------------------------------------------------|-----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | SF6-free from factory to field                        | **Amend**       | **"AX switchgear uses no SF6 to insulate or to switch."** The factory leak test uses SF6 today.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 2       | AX air models are PFAS-free                           | **Withdraw**    | The seals and guide rings are fluoropolymers, a kind of PFAS. ECN-0388 would have changed only the seals.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| 3       | GWP of 106, 99.5% lower than SF6                      | **Amend**       | **"The AX-38F gas mixture has a GWP of 403, which is 98% lower than SF6."** FN-4 is 5% of the mixture by volume but 19% by weight, and GWP (global warming potential, the warming effect per kilogram compared with CO2) goes by weight.                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 4       | Cuts lifetime emissions by up to 99%                  | **Amend**       | **"Over a 30-year life, AX cuts total greenhouse gas emissions compared with the SF6 model it replaces: by at least 55% for utilities, 75% for industrial plants and 90% for municipal systems. For data centers the cut is at least 30%, for AX-15 with heavy bus HB-1 and for AX-38F. Counts materials, factory gas, leakage, end-of-life gas and electrical losses at 0.350 kg CO2e per kWh."** These floors are set below the section 3 figures so that they still hold if SF6 loss on the SG line falls from 4.2% to 1.1%, or if load is 10% higher. Use only after MP-417 rev D and the HB-1 order rule are released, about April 10. Not for the February show. |
| 5       | Sealed for life. No top-up for 30 years               | **Amend**       | **"Sealed tank with a design leakage of 0.1% a year or less. No gas top-up is planned in its 30-year life."** Ten months of pilot data support the design but cannot prove 30 years.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 6       | Trade-ins avoid 194,000 tonnes                        | **Amend**       | **"Trade in an old SG unit and its SF6 is recovered, weighed and recorded before the tank is opened."** Use only once the trade-in program is released. 194,000 t is all the gas in the units, not gas avoided, and recovered gas is reused in new SG units.                                                                                                                                                                                                                                                                                                                                                                                                           |
| 7       | More than 85% recyclable metal by mass                | **Release**     | As drafted. The lowest model is 86.5%.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| 8       | If an AX-15 or AX-27 leaks, what comes out is dry air | **Release**     | As drafted.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |

Claims 1, 3, 5, 7 and 8 may be printed on January 30. Once the conditions for claim 4 are met, the two data center customers should receive the section 3 figures for AX-15 with HB-1 and for AX-38F, not the 99% figure. State two bases with them: grid electricity at 0.350 kg CO2e per kWh, and the 2025 SG factory loss of 4.2%. At a 1.1% loss the cut for AX-15 with HB-1 would be 31%, not 45%. Send the AX-27 figure only after HB-1 passes its test and the drawing is released.

#### 6. What this rests on

The sales forecast is taken as given. Units with no recovery figure in our close-out register count as zero recovered, because the remarks say the tanks were empty or open. The 46,000 t trade-in saving assumes the gas is still in the tank when the crew arrives. Of the 188 empty tanks, 129 were recorded at zero pressure: 26 with the valve removed and 103 with no cause given. If all 129 had lost their gas before removal, the saving would be about 17,000 t, and the 56,000 t in T1 would be about 23,000 t. I expect the upper end because our own crew found no empty tank in 160 removals, 87 of them at municipal and industrial sites. The recommendation is the same either way. AX-38F gas is assumed to be lost at the same rates as SF6; losing all of it would add at most 1.1 t a unit. The new leak-test tracer must still be proven in Bay 3 at the 0.1% limit; if that takes longer than planned, it uses up the five weeks before first shipment, and then first shipment slips. The PFAS finding uses the common OECD definition, which is not in the work order file. The owners have not yet been asked to accept these dates. Calculations, evidence and the full register are in AX_Environmental_Register_NPD-014.xlsx.
