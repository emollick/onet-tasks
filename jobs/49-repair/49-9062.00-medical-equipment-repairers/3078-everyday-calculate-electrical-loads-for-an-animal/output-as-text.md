# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Circuit\_list\_G\_Rivera\_job\_26-004.pdf

[Open the file](output/Circuit_list_G_Rivera_job_26-004.pdf) · PDF, 5 KB

```
Circuit list for Gerald Rivera, electrician
Curtis Bay Veterinary Equipment Service, job 26-004. Wilkens Ridge Animal Hospital, rear wing, Wilkens Ave, Baltimore, MD 21229
Panel LP-2: 208Y/120 V, 3 phase, 100 A main. Wire order Friday 1/16/2026. On site Saturday 1/24/2026. 7 new circuits, 1 re-pull.
Space
Phase
Breaker
Wire, Cu
Ground,
Cu
Run, one
way
Outlet or hardwire
Feeds
Design
load
NEW CIRCUITS FROM LP-2 (mech closet)
16
B
20 A, 1 pole
2 x #12
hot + neutral
#12
28 ft
Hardwire. Use the spare 20 A breaker
already in space 16
Vacuum/scavenge pump, 1/2 HP, 115
V. Mech closet (E40)
12.3 A
17/19
C-A
20 A, 2 pole
2 x #12
2 hots, no neutral
#12
38 ft
New 6-20R, single, at the floor autoclave
position
Floor autoclave, 208 V. Pack (E38).
Nothing else on it
13.5 A
18
C
20 A, 1 pole
2 x #12
hot + neutral
#12
36 ft
New 5-20R, single, beside R16
Tabletop autoclave. Pack (E35).
Nothing else on it
14.9 A
20
A
20 A, 1 pole
2 x #12
hot + neutral
#12
48 ft
New 5-20R, duplex, beside R6
Dental cart. Prep/Dental (E14)
9.2 A
21/23
B-C
30 A, 2 pole
2 x #10
2 hots, no neutral
#10
26 ft
Hardwire
Air compressor, 2 HP, 208 V. Mech
closet (E39)
16.5 A
22
B
20 A, 1 pole
2 x #12
hot + neutral
#12
78 ft
New 5-20R, single, beside R9
ICU cage. Treatment (E20). Nothing
else on it
11.3 A
NEW CIRCUIT FROM THE MDP (basement)
Open
2-pole
position
-
60 A, 2 pole
2 x #4
2 hots, no neutral
#8
95 ft to
disconnect
Hardwire, through a wall disconnect
within sight of the operator position
X-ray generator, 208 V. X-ray room
(E41). Nothing else on it
58.8 A
CHANGE TO AN EXISTING CIRCUIT IN LP-2
8
A
20 A, 1 pole
2 x #10
hot + neutral
#10
74 ft
Re-pull #12 to #10, wire and ground,
whole run, same 1/2 in. EMT. Keep the 20
A breaker and outlets
Treatment outlets R11, R12
16.6 A
• X-ray feed: #4 all the way to the generator terminals. #6 is too small: the maker limits line resistance to 0.10 ohm. #4 is good for up to 21 ft past the disconnect; if it is longer,
call us. 60 A is the maker's breaker size, do not go larger. Check that the breaker and disconnect lugs take #4.
• Stays as it is: circuits 1 to 7, 9 to 12, 13/15 and 14. Every outlet there now stays live on its present circuit, including R6, R9 and R16. Spaces 24 to 30 stay open.
• Breakers to buy: LP-2: three 20 A 1 pole, one 20 A 2 pole, one 30 A 2 pole. MDP: one 60 A 2 pole. Panel make and series are not in our survey, so check both panels
before you order.
• Wire, from the runs above: #12 684 ft, #10 300 ft, #8 95 ft, #4 190 ft. Grounds are included. Nothing added for make-up, waste or the piece past the X-ray disconnect.
• Yours to decide: permit, GFCI, motor disconnects and raceway. R and E numbers are on the floor plan. Wire is copper, 75 °C terminals.
```

## LP-2\_load\_calc\_job\_26-004.xlsx

[Open the file](output/LP-2_load_calc_job_26-004.xlsx) · Excel workbook, 56 KB

**Sheet: Summary**

| Rear wing load calculation, job 26-004 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Wilkens Ridge Animal Hospital, Wilkens Ave, Baltimore, MD 21229. Panel LP-2, 208Y/120 V. Rules: LC-2 rev. 3/3/2025. Survey: 1/8/2026. |   |   |   |   |   |   |
| Can LP-2 carry it? | Yes, once rewired. Heaviest phase is 92.8 A on a 100 A main, 7.2 A left. Failing circuits: 4 as laid out, 0 as wired. |   |   |   |   |   |
| LP-2 phase totals, design amps | Phase A | Phase B | Phase C | Heaviest | Feeder drop | Circuits that fail |
| As laid out (no feed for E38, E39, E40) | 81.3083 | 51.9648 | 69.1792 | 81.3083 | 0.0119 | 4 |
| As we would wire it, everything fed | 92.8 | 91.9648 | 90.0208 | 92.8 | 0.014 | 0 |
| New circuits (7) | Space | Breaker, A | Wire / ground | Design amps | Total drop, % | Why |
| Vacuum/scavenge pump, Mech closet | 16 | 20/1 | #12 / #12 | 12.25 | 0.023 | Motor with no feed. Uses the spare breaker |
| Floor autoclave F-15, Pack | 17/19 | 20/2 | #12 / #12 | 13.5417 | 0.0218 | No feed. Plate says separate circuit |
| Tabletop autoclave M-11, Pack | 18 | 20/1 | #12 / #12 | 14.875 | 0.0281 | Plate says separate circuit. Circuit 11 over 20 A with it |
| Dental cart, Prep/Dental | 20 | 20/1 | #12 / #12 | 9.2 | 0.0286 | Circuit 5 over 20 A with it |
| Air compressor, Mech closet | 21/23 | 30/2 | #10 / #10 | 16.5 | 0.0181 | 208 V motor with no feed |
| ICU cage, Treatment | 22 | 20/1 | #12 / #12 | 11.25 | 0.0372 | Plate says separate circuit. Circuit 7 over 20 A with it |
| X-ray generator, from the MDP | MDP, open 2-pole | 60/2 | #4 / #8 | 58.8462 | 0.087 ohm | OK. Limit 0.10 ohm. #6 would be 0.121 ohm |
| Circuits that fail as laid out | Design amps | Branch drop, % | Result | As wired: design amps | As wired: branch drop, % | Fix |
| Circuit 5, Prep/Dental outlets R5, R6 | 24.1375 | 0.0348 | FAIL | 14.9375 | 0.0202 | Dental cart to new circuit |
| Circuit 7, Treatment outlets R9, R10 | 25 | 0.0515 | FAIL | 13.75 | 0.0283 | ICU cage to new circuit |
| Circuit 8, Treatment outlets R11, R12 | 16.5833 | 0.0357 | FAIL | 16.5833 | 0.0224 | Re-pull at #10 with #10 ground. No new circuit |
| Circuit 11, Pack outlets R16, R17 | 24.0417 | 0.025 | FAIL | 9.1667 | 0.0109 | M-11 autoclave to new circuit |
| Floor autoclave F-15 on this building | Element, ohm | Amps | Watts | Plate watts | Share of plate heat | For the customer |
| 240 V unit on 208 V. Inside its 198-254 V range | 19.2 | 10.8333 | 2253.33 | 3000 | 0.7511 | It works but heats slower: at least 33% longer to heat up |
| Assumptions and limits |   |   |   |   |   |   |
| No diversity, per rule 12: the totals assume everything is on at once. |   |   |   |   |   |   |
| General outlets are the 4 corridor duplexes at 180 VA each. Outlets R1 to R17 carry only the listed equipment. |   |   |   |   |   |   |
| R9 and R16 stay live but empty. Circuit 7 is close to the 3% drop limit, so nothing more should go on R9 or R10. |   |   |   |   |   |   |
| The panel make and series are not in the survey, so check them before breakers are bought. |   |   |   |   |   |   |
| X-ray: the 95 ft run ends at the wall disconnect. The wire from there to the generator also counts toward the limit; see X-ray feed. |   |   |   |   |   |   |
| Changing a value: edit blue cells only. Equipment is on Items, wire and breakers on As wired. The Why, Fix and Change texts do not update. |   |   |   |   |   |   |

**Sheet: Items**

| Amps for every item |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per item. Change the blue cells; every other sheet follows. Type: Plug-in = plate amps or W/VA. Heat = resistance heat at building volts. Motor = Table 2 amps by HP. X-ray = rule 4. Existing = survey figure. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Room | Item | Make / model | Plate rating | Type | Qty | Poles | Plate volts | Plate figure (X-ray: momentary) | Unit | Power factor | X-ray long-time A | Longest run, h | Plate says separate circuit | Supply volts |
| E01 | Surgery | Anesthesia machine w/ ventilator | Corvane VA-2 | 120V 60Hz 1.0A | Plug-in | 1 | 1 | 120 | 1 | A |   |   | 6 |   | 120 |
| E02 | Surgery | Patient monitor, ECG/SpO2/CO2/NIBP | Lumira V10 | 100-240V 50/60Hz 90VA | Plug-in | 1 | 1 | 120 | 90 | VA |   |   | 6 |   | 120 |
| E03 | Surgery | Electrosurgical unit, 120 W | Brandt ES-120V | 120V 60Hz 4.6A max | Plug-in | 1 | 1 | 120 | 4.6 | A |   |   | 0.5 |   | 120 |
| E04 | Surgery | Forced-air warmer | Thermacoat 700 | 120V 60Hz 7.0A | Plug-in | 1 | 1 | 120 | 7 | A |   |   | 6 |   | 120 |
| E05 | Surgery | IV fluid line warmer | Hydrotherm LW | 120V 150W | Plug-in | 1 | 1 | 120 | 150 | W |   |   | 6 |   | 120 |
| E06 | Surgery | Surgery lights, LED, twin head | Astrel S2 | 120V 100W PF 0.90 (each head) | Plug-in | 2 | 1 | 120 | 100 | W | 0.9 |   | 6 |   | 120 |
| E07 | Surgery | Surgical suction pump | Merrow 1630 | 115V 60Hz 4.2A | Plug-in | 1 | 1 | 115 | 4.2 | A |   |   | 2 |   | 120 |
| E08 | Surgery | Surgery table, heated V-top | Dunmore HV-60 | 120V 480W | Plug-in | 1 | 1 | 120 | 480 | W |   |   | 6 |   | 120 |
| E09 | Surgery | IV infusion pumps on pole | Pallas IP-3 | 120V 35VA (each) | Plug-in | 4 | 1 | 120 | 35 | VA |   |   | 6 |   | 120 |
| E10 | Surgery | Endoscopy tower (light source, processor, monitor) | Corvane ET | 120V 60Hz 5.5A | Plug-in | 1 | 1 | 120 | 5.5 | A |   |   | 2 |   | 120 |
| E11 | Prep/Dental | Anesthesia machine w/ ventilator | Corvane VA-2 | 120V 60Hz 1.0A | Plug-in | 1 | 1 | 120 | 1 | A |   |   | 5 |   | 120 |
| E12 | Prep/Dental | Patient monitor, ECG/SpO2/CO2/NIBP | Lumira V10 | 100-240V 50/60Hz 90VA | Plug-in | 1 | 1 | 120 | 90 | VA |   |   | 5 |   | 120 |
| E13 | Prep/Dental | Forced-air warmer | Thermacoat 700 | 120V 60Hz 7.0A | Plug-in | 1 | 1 | 120 | 7 | A |   |   | 5 |   | 120 |
| E14 | Prep/Dental | Dental cart w/ built-in compressor | Iverson DC-4 | 120V 60Hz 9.2A | Plug-in | 1 | 1 | 120 | 9.2 | A |   |   | 2 |   | 120 |
| E15 | Prep/Dental | Wet table, electric lift | Dunmore WL-2 | 120V 60Hz 4.0A | Plug-in | 1 | 1 | 120 | 4 | A |   |   | 0.2 |   | 120 |
| E16 | Prep/Dental | Dental X-ray, wall mount | Halvorsen DX-70 | 120V 60Hz. Momentary 10A, long-time 1A | X-ray | 1 | 1 | 120 | 10 | A |   | 1 | 0.1 |   | 120 |
| E17 | Prep/Dental | Exam light, LED | Astrel E1 | 120V 60VA | Plug-in | 1 | 1 | 120 | 60 | VA |   |   | 5 |   | 120 |
| E18 | Prep/Dental | Dental imaging workstation + monitor | Not recorded | 120V 240VA | Plug-in | 1 | 1 | 120 | 240 | VA |   |   | 8 |   | 120 |
| E19 | Prep/Dental | Fluid/blanket warming cabinet | Thermacoat WC-18 | 120V 60Hz 6.2A | Plug-in | 1 | 1 | 120 | 6.2 | A |   |   | 24 |   | 120 |
| E20 | Treatment | ICU cage unit, oxygen/heat/humidity | Pallas CritiCage 4 | 120V 60Hz 9.0A | Plug-in | 1 | 1 | 120 | 9 | A |   |   | 24 | Yes | 120 |
| E21 | Treatment | Oxygen concentrator, 8 LPM (1 of 2) | Aeris OC-8 | 120V 60Hz 5.2A | Plug-in | 1 | 1 | 120 | 5.2 | A |   |   | 24 |   | 120 |
| E22 | Treatment | Oxygen concentrator, 8 LPM (2 of 2) | Aeris OC-8 | 120V 60Hz 5.2A | Plug-in | 1 | 1 | 120 | 5.2 | A |   |   | 24 |   | 120 |
| E23 | Treatment | Syringe pumps on pole | Pallas SP-1 | 120V 24VA (each) | Plug-in | 3 | 1 | 120 | 24 | VA |   |   | 24 |   | 120 |
| E24 | Treatment | Therapy laser, class 4 | Solenne TL-15 | 120V 60Hz 3.5A | Plug-in | 1 | 1 | 120 | 3.5 | A |   |   | 0.5 |   | 120 |
| E25 | Treatment | Ultrasound cart | Lumira U6 | 100-240V 50/60Hz 400VA | Plug-in | 1 | 1 | 120 | 400 | VA |   |   | 2 |   | 120 |
| E26 | Treatment | Defibrillator on crash cart (charger) | Cardanis D3 | 120V 60Hz 0.8A | Plug-in | 1 | 1 | 120 | 0.8 | A |   |   | 24 |   | 120 |
| E27 | Treatment | Forced-air warmer | Thermacoat 700 | 120V 60Hz 7.0A | Plug-in | 1 | 1 | 120 | 7 | A |   |   | 8 |   | 120 |
| E28 | Lab | Chemistry analyzer | Veritell C20 | 120V 60Hz 2.2A | Plug-in | 1 | 1 | 120 | 2.2 | A |   |   | 9 |   | 120 |
| E29 | Lab | Hematology analyzer | Veritell H5 | 120V 60Hz 1.6A | Plug-in | 1 | 1 | 120 | 1.6 | A |   |   | 9 |   | 120 |
| E30 | Lab | Centrifuge, 8-place | Orrin 408 | 120V 60Hz 3.2A | Plug-in | 1 | 1 | 120 | 3.2 | A |   |   | 0.5 |   | 120 |
| E31 | Lab | Incubator, benchtop | Orrin B12 | 120V 180W | Plug-in | 1 | 1 | 120 | 180 | W |   |   | 24 |   | 120 |
| E32 | Lab | Microscope w/ camera | Not recorded | 120V 48VA | Plug-in | 1 | 1 | 120 | 48 | VA |   |   | 3 |   | 120 |
| E33 | Lab | Lab refrigerator | Norcrest LR-14 | 115V 60Hz 3.8A | Plug-in | 1 | 1 | 115 | 3.8 | A |   |   | 24 |   | 120 |
| E34 | Lab | Vaccine freezer, undercounter | Norcrest VF-5 | 115V 60Hz 2.6A | Plug-in | 1 | 1 | 115 | 2.6 | A |   |   | 24 |   | 120 |
| E35 | Pack | Autoclave, tabletop 11 in. | Steriline M-11 | 120V 60Hz 1425W 11.9A | Plug-in | 1 | 1 | 120 | 11.9 | A |   |   | 5 | Yes | 120 |
| E36 | Pack | Ultrasonic cleaner, heated | Orrin UC-3 | 120V 60Hz 5.0A | Plug-in | 1 | 1 | 120 | 5 | A |   |   | 2 |   | 120 |
| E37 | Pack | Pouch sealer | Seal-Rite 12 | 120V 500W | Plug-in | 1 | 1 | 120 | 500 | W |   |   | 1 |   | 120 |
| E38 | Pack | Autoclave, floor stand 15 in. | Steriline F-15 | 240V 60Hz 1PH 3000W 12.5A, range 198-254V | Heat | 1 | 2 | 240 | 3000 | W |   |   | 4 | Yes | 208 |
| E39 | Mech closet | Air compressor, 2 HP, treatment/dental air | Garrick GA-2 | 2HP 208-230V 1PH, FLA 12.4-11.5 | Motor | 1 | 2 | 208 | 2 | HP |   |   | 2 |   | 208 |
| E40 | Mech closet | Vacuum/scavenge pump, 1/2 HP | Garrick GV-05 | 1/2HP 115V 1PH, FLA 8.6, cont. duty | Motor | 1 | 1 | 115 | 0.5 | HP |   |   | 6 |   | 120 |
| E41 | X-ray | X-ray generator, 20 kW | Halvorsen VX-20 | 208-240V 1PH. 102A momentary, 9A long-time at 240V | X-ray | 1 | 2 | 240 | 102 | A |   | 9 |   | Yes | 208 |
| E42 | Treatment | Doppler, handheld | Solenne HD | 9V battery | Battery | 1 | 1 |   | 0 | A |   |   |   |   | 120 |
| Loads already in LP-2 that stay |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L1 | Surgery/prep/corridor | Lighting | Existing | 780 W LED | Existing | 1 | 1 | 120 | 780 | W |   |   | 10 |   | 120 |
| L3 | Treatment/lab/pack/mech/X-ray | Lighting | Existing | 640 W LED | Existing | 1 | 1 | 120 | 640 | W |   |   | 10 |   | 120 |
| EF-2 | Rear wing | Exhaust fan | Existing | No plate. Clamp 4.1 A | Existing | 1 | 1 | 120 | 4.1 | A |   |   | 10 |   | 120 |
| FC-2 | Rear wing | Fan coil, 208 V | Existing | 6.8 A | Existing | 1 | 2 | 208 | 6.8 | A |   |   | 24 |   | 208 |
| CORR | Corridor | General outlets, 4 duplex | Existing | 180 VA each | Existing | 4 | 1 | 120 | 180 | VA |   |   |   |   | 120 |
| Blank rows for added items |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Design amps on LP-2, items |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Design amps on LP-2, As wired circuits |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Every item lands on a circuit |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: As laid out**

| LP-2 as Bernice has it laid out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every item at the outlet on the plan, on the circuits and wire that are there today. E38, E39 and E40 have no feed yet, so they are listed below the table and are not in the phase totals. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Phase totals | Phase A | Phase B | Phase C | Heaviest | Limit | Margin | Result |
|   |   |   |   |   |   |   |   | Design amps (rule 12) | 81.3083 | 51.9648 | 69.1792 | 81.3083 | 100 | 18.6917 | OK |
|   |   |   |   |   |   |   |   | Running amps (for feeder drop) | 68.5333 | 44.1519 | 65.8167 | 68.5333 |   |   |   |
|   |   |   |   |   |   |   |   | Feeder drop, heaviest phase | 2.4719 | 0.0119 |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Heaviest minus lightest phase, design | 29.3435 |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Circuits that fail | 4 |   |   |   |   |   |   |
| Checks: Breaker = design amps at or below the breaker, and motor breaker sized by rule 3. Drop = 3% branch, 5% with feeder. Separate = nothing shares with an item whose plate says separate. Wire = not below Table 1, ground upsized with the wire. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Space | 2nd space | Phase | Breaker, A | Poles | Wire, AWG Cu | Ground, AWG Cu | Run, ft one way | Feeds | Items on it | No. of items | Continuous at 125%, A | Other loads, A | Design amps | % of breaker | Running amps |
| 1 |   | A | 20 | 1 | 12 | 12 | 52 | Lighting, surgery/prep/corridor | L1 | 1 | 8.125 | 0 | 8.125 | 0.4062 | 6.5 |
| 2 |   | A | 20 | 1 | 12 | 12 | 58 | Surgery outlets R1, R2 | E01, E02, E03, E04, E05 | 5 | 12.5 | 4.6 | 17.1 | 0.855 | 14.6 |
| 3 |   | B | 20 | 1 | 12 | 12 | 60 | Lighting, treatment/lab/pack/mech/X-ray | L3 | 1 | 6.6667 | 0 | 6.6667 | 0.3333 | 5.3333 |
| 4 |   | B | 20 | 1 | 12 | 12 | 50 | Surgery outlets R3, R4 | E06, E07, E08, E09, E10 | 5 | 8.7731 | 9.7 | 18.4731 | 0.9237 | 16.7185 |
| 5 |   | C | 20 | 1 | 12 | 12 | 48 | Prep/Dental outlets R5, R6 | E11, E12, E13, E14, E15 | 5 | 10.9375 | 13.2 | 24.1375 | 1.2069 | 21.95 |
| 6 |   | C | 20 | 1 | 12 | 12 | 42 | Prep/Dental outlets R7, R8 | E16, E17, E18, E19 | 4 | 10.875 | 5 | 15.875 | 0.7937 | 18.7 |
| 7 |   | A | 20 | 1 | 12 | 12 | 78 | Treatment outlets R9, R10 | E20, E21, E22, E23 | 4 | 25 | 0 | 25 | 1.25 | 20 |
| 8 |   | A | 20 | 1 | 12 | 12 | 74 | Treatment outlets R11, R12 | E24, E25, E26, E27 | 4 | 9.75 | 6.8333 | 16.5833 | 0.8292 | 14.6333 |
| 9 |   | B | 20 | 1 | 12 | 12 | 40 | Lab outlets R13, R14 | E28, E29, E30, E31, E32 | 5 | 7.125 | 3.2 | 10.325 | 0.5162 | 8.9 |
| 10 |   | B | 20 | 1 | 12 | 12 | 46 | Lab outlet R15 | E33, E34 | 2 | 8 | 0 | 8 | 0.4 | 6.4 |
| 11 |   | C | 20 | 1 | 12 | 12 | 36 | Pack outlets R16, R17 | E35, E36, E37 | 3 | 14.875 | 9.1667 | 24.0417 | 1.2021 | 21.0667 |
| 12 |   | C | 15 | 1 | 14 | 14 | 44 | Exhaust fan EF-2 | EF-2 | 1 | 5.125 | 0 | 5.125 | 0.3417 | 4.1 |
| 13 | 15 | A-B | 15 | 2 | 14 | 14 | 35 | Fan coil FC-2, 208 V | FC-2 | 1 | 8.5 | 0 | 8.5 | 0.5667 | 6.8 |
| 14 |   | A | 20 | 1 | 12 | 12 | 66 | Corridor outlets, 4 duplex | CORR | 1 | 0 | 6 | 6 | 0.3 | 6 |
| 16 |   | B | 20 | 1 |   |   |   | Spare breaker, nothing on it |   | 0 | 0 | 0 | 0 | 0 | 0 |
| 17-30 |   |   |   |   |   |   |   | Open spaces, no breakers |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Items with no circuit as laid out |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | E38  Autoclave, floor stand 15 in. | Circuit: none | 208 | 13.5417 | design |   |   |   |
|   |   |   |   |   |   |   |   | E39  Air compressor, 2 HP, treatment/dental air | Circuit: none | 208 | 16.5 | design |   |   |   |
|   |   |   |   |   |   |   |   | E40  Vacuum/scavenge pump, 1/2 HP | Circuit: none | 120 | 12.25 | design |   |   |   |
|   |   |   |   |   |   |   |   | E41  X-ray generator, 20 kW | Circuit: MDP | 208 | 58.8462 | design |   |   |   |

… (more columns in the original file)

**Sheet: As wired**

| LP-2 as we would wire it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One new circuit for each load that needs it, one re-pull, all existing outlets stay live. To move an item, change its circuit number on Items. To move a circuit, change Space here and on Items. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Phase totals | Phase A | Phase B | Phase C | Heaviest | Limit | Margin | Result |
|   |   |   |   |   |   |   |   | Design amps (rule 12) | 92.8 | 91.9648 | 90.0208 | 92.8 | 100 | 7.2 | OK |
|   |   |   |   |   |   |   |   | Running amps (for feeder drop) | 79.5667 | 76.1519 | 80.65 | 80.65 |   |   |   |
|   |   |   |   |   |   |   |   | Feeder drop, heaviest phase | 2.909 | 0.014 |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Heaviest minus lightest phase, design | 2.7792 |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Circuits that fail | 0 |   |   |   |   |   |   |
| Checks: Breaker = design amps at or below the breaker, and motor breaker sized by rule 3. Drop = 3% branch, 5% with feeder. Separate = nothing shares with an item whose plate says separate. Wire = not below Table 1, ground upsized with the wire. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Space | 2nd space | Phase | Breaker, A | Poles | Wire, AWG Cu | Ground, AWG Cu | Run, ft one way | Feeds | Items on it | No. of items | Continuous at 125%, A | Other loads, A | Design amps | % of breaker | Running amps |
| 1 |   | A | 20 | 1 | 12 | 12 | 52 | Lighting, surgery/prep/corridor | L1 | 1 | 8.125 | 0 | 8.125 | 0.4062 | 6.5 |
| 2 |   | A | 20 | 1 | 12 | 12 | 58 | Surgery outlets R1, R2 | E01, E02, E03, E04, E05 | 5 | 12.5 | 4.6 | 17.1 | 0.855 | 14.6 |
| 3 |   | B | 20 | 1 | 12 | 12 | 60 | Lighting, treatment/lab/pack/mech/X-ray | L3 | 1 | 6.6667 | 0 | 6.6667 | 0.3333 | 5.3333 |
| 4 |   | B | 20 | 1 | 12 | 12 | 50 | Surgery outlets R3, R4 | E06, E07, E08, E09, E10 | 5 | 8.7731 | 9.7 | 18.4731 | 0.9237 | 16.7185 |
| 5 |   | C | 20 | 1 | 12 | 12 | 48 | Prep/Dental outlets R5, R6 | E11, E12, E13, E15 | 4 | 10.9375 | 4 | 14.9375 | 0.7469 | 12.75 |
| 6 |   | C | 20 | 1 | 12 | 12 | 42 | Prep/Dental outlets R7, R8 | E16, E17, E18, E19 | 4 | 10.875 | 5 | 15.875 | 0.7937 | 18.7 |
| 7 |   | A | 20 | 1 | 12 | 12 | 78 | Treatment outlets R9, R10 | E21, E22, E23 | 3 | 13.75 | 0 | 13.75 | 0.6875 | 11 |
| 8 |   | A | 20 | 1 | 10 | 10 | 74 | Treatment outlets R11, R12 | E24, E25, E26, E27 | 4 | 9.75 | 6.8333 | 16.5833 | 0.8292 | 14.6333 |
| 9 |   | B | 20 | 1 | 12 | 12 | 40 | Lab outlets R13, R14 | E28, E29, E30, E31, E32 | 5 | 7.125 | 3.2 | 10.325 | 0.5162 | 8.9 |
| 10 |   | B | 20 | 1 | 12 | 12 | 46 | Lab outlet R15 | E33, E34 | 2 | 8 | 0 | 8 | 0.4 | 6.4 |
| 11 |   | C | 20 | 1 | 12 | 12 | 36 | Pack outlets R16, R17 | E36, E37 | 2 | 0 | 9.1667 | 9.1667 | 0.4583 | 9.1667 |
| 12 |   | C | 15 | 1 | 14 | 14 | 44 | Exhaust fan EF-2 | EF-2 | 1 | 5.125 | 0 | 5.125 | 0.3417 | 4.1 |
| 13 | 15 | A-B | 15 | 2 | 14 | 14 | 35 | Fan coil FC-2, 208 V | FC-2 | 1 | 8.5 | 0 | 8.5 | 0.5667 | 6.8 |
| 14 |   | A | 20 | 1 | 12 | 12 | 66 | Corridor outlets, 4 duplex | CORR | 1 | 0 | 6 | 6 | 0.3 | 6 |
| 16 |   | B | 20 | 1 | 12 | 12 | 28 | Vacuum/scavenge pump, Mech closet. Hardwire | E40 | 1 | 12.25 | 0 | 12.25 | 0.6125 | 9.8 |
| 17 | 19 | C-A | 20 | 2 | 12 | 12 | 38 | Floor autoclave F-15, Pack. 6-20R | E38 | 1 | 13.5417 | 0 | 13.5417 | 0.6771 | 10.8333 |
| 18 |   | C | 20 | 1 | 12 | 12 | 36 | Tabletop autoclave M-11, Pack. 5-20R beside R16 | E35 | 1 | 14.875 | 0 | 14.875 | 0.7438 | 11.9 |
| 20 |   | A | 20 | 1 | 12 | 12 | 48 | Dental cart, Prep/Dental. 5-20R beside R6 | E14 | 1 | 0 | 9.2 | 9.2 | 0.46 | 9.2 |
| 21 | 23 | B-C | 30 | 2 | 10 | 10 | 26 | Air compressor GA-2, Mech closet. Hardwire | E39 | 1 | 0 | 16.5 | 16.5 | 0.55 | 13.2 |
| 22 |   | B | 20 | 1 | 12 | 12 | 78 | ICU cage, Treatment. 5-20R beside R9 | E20 | 1 | 11.25 | 0 | 11.25 | 0.5625 | 9 |
| 24 |   | C |   |   |   |   |   | Open |   | 0 | 0 | 0 | 0 |   | 0 |
| 25 |   | A |   |   |   |   |   | Open |   | 0 | 0 | 0 | 0 |   | 0 |
| 26 |   | A |   |   |   |   |   | Open |   | 0 | 0 | 0 | 0 |   | 0 |
| 27 |   | B |   |   |   |   |   | Open |   | 0 | 0 | 0 | 0 |   | 0 |
| 28 |   | B |   |   |   |   |   | Open |   | 0 | 0 | 0 | 0 |   | 0 |
| 29 |   | C |   |   |   |   |   | Open |   | 0 | 0 | 0 | 0 |   | 0 |
| 30 |   | C |   |   |   |   |   | Open |   | 0 | 0 | 0 | 0 |   | 0 |

… (more columns in the original file)

**Sheet: X-ray feed**

| X-ray generator feed from the MDP |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Halvorsen VX-20 (E41), site data VX20-SD rev. C. The maker's 0.10 ohm limit replaces the 3% and 5% drop limits (LC-2 rule 9). |   |   |   |   |   |   |
|   |   |   | Every wire size against the limit |   |   |   |
| Line volts | 208 | Survey. Set line tap 1 (208 V) at installation | AWG Cu | Total ohms | Within limit | Not below Table 1 |
| Momentary current at plate volts, A | 102 | Plate, at 240 V | 14 | 0.6246 | FAIL | FAIL |
| Long-time current at plate volts, A | 9 | Data sheet, at 240 V | 12 | 0.4042 | FAIL | FAIL |
| Momentary current at line volts, A | 117.692 | Constant power: plate amps x 240 / line volts | 10 | 0.2636 | FAIL | FAIL |
| Long-time current at line volts, A | 10.3846 | Same scaling | 8 | 0.1758 | FAIL | FAIL |
| Design amps | 58.8462 | Greater of 50% momentary or 100% long-time (rule 4) | 6 | 0.1213 | FAIL | ok |
| Breaker, A, 2 pole | 60 | Maker: 60 A, 2 pole. Do not go larger | 4 | 0.0865 | ok | ok |
| Design amps at or below breaker | OK | Rule 6 | 3 | 0.0746 | ok | ok |
| Supply resistance at the MDP, ohm | 0.028 | Survey 4, measured line to line | 2 | 0.0649 | ok | ok |
| Run, MDP to wall disconnect, ft one way | 95 | Survey 3 | Smallest size that passes both |   |   | 4 |
| Wire past the disconnect to the generator, ft | 0 | Not in the survey. Put it in when known; the limit is at the generator terminals |   |   |   |   |
| Maker's line resistance limit, ohm | 0.1 | Data sheet |   |   |   |   |
| Wire used, AWG Cu | 4 | Generator terminals take #8 to #1 | Main panel check, heaviest phase |   |   |   |
| Total line resistance, ohm | 0.0865 | Supply + both line conductors | 30-day log, A |   |   | 126 |
| Resistance result | OK | Rule 9 | LP-2 as wired, heaviest, A |   |   | 92.8 |
| Normal wire for the breaker, AWG | 6 | Table 1 | X-ray design, A |   |   | 58.8462 |
| Sizes upsized | 1 | Wire used against normal wire. Must not be negative | Total, A |   |   | 277.646 |
| Ground, AWG Cu | 8 | Table 1 ground for the breaker, upsized by the same number (rule 10) | MDP main, A |   |   | 400 |
| Longest total run on this wire, ft one way | 116.883 | MDP to generator terminals | Result |   |   | OK |
| Left for wire past the disconnect, ft | 21.8831 | Beyond this, go up another size | High side: the log may already include the old LP-2 load. |   |   |   |

**Sheet: Tables**

| Tables and site figures |   |   |   |   |   |
|---|---|---|---|---|---|
| From LC-2 rev. 3/3/2025 and the LP-2 survey of 1/8/2026. Blue on yellow = a number you can change. |   |   |   |   |   |
| Site figures and limits | Value | Source |   |   |   |
| Volts, line to neutral | 120 | Survey 1 |   |   |   |
| Volts, line to line | 208 | Survey 1 |   |   |   |
| LP-2 main breaker, A | 100 | Survey 1 |   |   |   |
| Feeder wire, AWG | 3 | Survey 1 |   |   |   |
| Feeder run, one way, ft | 85 | Survey 1 |   |   |   |
| Continuous from this many hours | 3 | LC-2 rule 5 |   |   |   |
| Continuous and motor factor | 1.25 | LC-2 rules 3, 5 |   |   |   |
| Branch drop limit | 0.03 | LC-2 rule 7 |   |   |   |
| Feeder plus branch limit | 0.05 | LC-2 rule 7 |   |   |   |
| Motor breaker limit, x Table 2 amps | 2.5 | LC-2 rule 3 |   |   |   |
| VA per general outlet | 180 | LC-2 rule 13 |   |   |   |
| Table 1. Copper wire |   |   |   |   | Standard breakers, A |
| Size AWG | Ohms per 1000 ft | Ampacity 75 °C | Normal use: breaker up to, A | Ground (Cu) AWG | Size |
| 14 | 3.14 | 20 | 15 | 14 | 15 |
| 12 | 1.98 | 25 | 20 | 12 | 20 |
| 10 | 1.24 | 35 | 30 | 10 | 25 |
| 8 | 0.778 | 50 | 50 | 10 | 30 |
| 6 | 0.491 | 65 | 60 | 10 | 35 |
| 4 | 0.308 | 85 | 80 | 8 | 40 |
| 3 | 0.245 | 100 | 100 | 8 | 45 |
| 2 | 0.194 | 115 | 110 | 6 | 50 |
|   |   |   |   |   | 60 |
|   |   |   |   |   | 70 |
| Table 2. Single-phase motors, full-load amps |   |   |   |   | 80 |
| HP | 115 V | 208 V | 230 V |   | 90 |
| 0.167 | 4.4 | 2.4 | 2.2 |   | 100 |
| 0.25 | 5.8 | 3.2 | 2.9 |   |   |
| 0.333 | 7.2 | 4 | 3.6 |   |   |
| 0.5 | 9.8 | 5.4 | 4.9 |   |   |
| 0.75 | 13.8 | 7.6 | 6.9 |   |   |
| 1 | 16 | 8.8 | 8 |   |   |
| 1.5 | 20 | 11 | 10 |   |   |
| 2 | 24 | 13.2 | 12 |   |   |
| 3 | 34 | 18.7 | 17 |   |   |
| 5 | 56 | 30.8 | 28 |   |   |
