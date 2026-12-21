# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SDC-4000\_calculations.xlsx

[Open the file](output/SDC-4000_calculations.xlsx) · Excel workbook, 82 KB

**Sheet: Read me**

| SDC-4000 calculation workbook, Model 4000 amphibious floats on the Dunmore D-6 |   |
|---|---|
| Issue 1, June 25, 2026. Backs up SDC-4000, Design Criteria, Model 4000. Basis: 14 CFR part 23 through Amendment 23-62. |   |
| How it works | Inputs are typed once on sheet Inputs or on a data sheet. Everything else is a formula. Key values have names (for example W\_des, nw, P\_keel), so the stress report can call them by name. |
| Colors | Blue type: typed input. Black: formula. Yellow: a number that goes in SDC-4000. Orange: an assumption that is not in the project file. |
| Criteria | The numbers in SDC-4000, linked. |
| Checks | Pass or look. Open this first after any change. |
| Weight | Why 3,880 lb. Section 2. |
| Buoyancy | Every pair of compartments, Rev C and with the bulkhead. Section 3. |
| Speeds | All 25 stall runs, what was used and what was not. Section 2. |
| Water loads | Step, bow, stern, unsymmetrical, take-off. Section 4. |
| Bottom pressure | All 14 frame rows. Section 5. |
| 3400 service | Counts from the service file. Sections 5 and 7. |
| Gear | Drop test, gear loads. Section 6. |
| Cost | Hours and cost by set. Section 9. |
| Schedule | Dates. Section 10. |
| Budget | One-time cost. Section 9. |
| Data sheets | Copied from the project file so the formulas have something to read. |
| Not live | One block only: the strip calculation of trim and heel on sheet Buoyancy. It is marked. |
| Rule text | Part 23 is quoted from the Amendment 23-62 text as we know it. No copy of the rule was in the project file. M. Meyer to check section numbers and constants against her copy before July 2. |

**Sheet: Criteria**

| Criteria, as they stand in SDC-4000 |   |   |   |   |
|---|---|---|---|---|
| Each number is linked to the sheet that works it out. Criteria with no arithmetic behind them are in the document only. |   |   |   |   |
| No. | Criterion | Value | Unit | Source |
| 2.1 | Design weight, take-off and landing, water and land | 3880 | lb | 23.523(a), 23.473(a), 23.751 |
| 2.2 | Installed weight of a set, most | 562 | lb | Company requirement |
| 2.3 | Fuel at 3,880 lb with the Upper Basin load, least | 38.5 | gal | Company requirement |
| 2.4 | Forward center of gravity | 38 | in F.S. | 23.523(b) |
| 2.5 | Aft center of gravity | 47 | in F.S. | 23.523(b) |
| 2.6 | Stall, flaps 40, idle | 39.6 | KCAS | 23.527(b)(3) |
| 2.7 | Stall, flaps 20, idle | 44.6 | KCAS | 23.531, 23.533(b) |
| 2.8 | Touchdown on water, flaps 20, most | 55 | KIAS | Company requirement |
| 3.1 | Net buoyant volume, each float, least | 55.97 | cu ft | 23.751(a)(1) |
| 3.2 | Space open to the water, each float, most | 6.1001 | cu ft | Company requirement |
| 3.3 | Buoyancy left with any two compartments flooded, least | 1940 | lb | 23.751(a)(2) |
| 4.1 | Step landing load factor | 2.76 |   | 23.527(a)(1), 23.525(c) |
| 4.1 | load on each float | 5354.4 | lb | 23.529(a)(1) |
| 4.2 | Bow landing factor | 1.28 |   | 23.527(a)(2) |
| 4.2 | load on each float | 2483.2 | lb | 23.529(a)(2) |
| 4.3 | Stern landing factor | 1.46 |   | 23.527(a)(2) |
| 4.3 | load on each float | 2832.4 | lb | 23.529(a)(3) |
| 4.4 | Unsymmetrical, up load, each float | 4015.8 | lb | 23.529(c) |
| 4.5 | Unsymmetrical, side load, one float | 772.841 | lb | 23.529(c) |
| 4.6 | Take-off inertia factor | 0.92 |   | 23.531 |
| 5.1 | Local pressure at keel, step (all frames on sheet Bottom pressure) | 11.4871 | psi | Company requirement, over 23.533(b) |
| 6.1 | Limit sink speed | 8.6315 | ft/s | 23.473(d) |
| 6.2 | Inertia load factor | 3 |   | 23.473(d), (g) |
| 6.3 | Vertical ground load, each main leg | 4526.67 | lb | 23.473(e), 23.479, 23.481, 23.483 |
| 6.4 | Drag with it, least | 1131.67 | lb | 23.479 |
| 6.5 | Side load, inboard, one main leg | 1940 | lb | 23.485 |
| 6.6 | Side load, outboard, other leg | 1280.4 | lb | 23.485 |
| 6.7 | Braked roll drag, each main leg | 2064.16 | lb | 23.493 |
| 6.9 | Limit free drop | 13.9 | in | 23.725(a) |
| 6.10 | Reserve free drop | 20 | in | 23.727(a), 23.723(b) |
| 6.11 | Static weight on the leg | 1940 | lb | 23.725(b) |
| 6.12 | Nose wheel vertical load, each, to 10 lb | 1040 | lb | 23.499 |
| 6.13 | Nose unit weight for shock absorption, to 10 lb | 870 | lb | 23.725(b), 23.723 |
| 7.1 | Bottom skin | 0.032 | in | Company requirement |
| 7.2 | Stringer spacing forward of sta 210, most | 4 | in | Company requirement |
| 7.3 | Stringer spacing aft of sta 210, most | 3.5 | in | Company requirement |
| 7.9 | Service with no corrosion repair | 1800 | h | Company requirement |
| 9.1 | Average cost per set, first 12, most | 106832 | \$ | Company requirement |
| 9.2 | Average labor per set, first 12, most | 898.491 | h | Company requirement |
| 9.3 | Gross margin, average of 12, least | 0.3 | of price | Company requirement (owners) |
| 9.4 | One-time cost, most | 380000 | \$ | Company requirement (owners) |
| 10.15 | First customer airplane handed over | 2027-05-20 |   | Company requirement |

**Sheet: Checks**

| Checks |   |   |   |
|---|---|---|---|
| Each line must say OK. If an input changes and one of these turns, the criteria document is out of date. |   |   |   |
| Check | Value | Limit | Result |
| Design weight within buoyancy limit, lb | 3880 | 3882.66 | OK |
| Design weight within Harker limit, lb | 3880 | 4000 | OK |
| Mission at worst weights within design weight, lb | 3880 | 3880 | OK |
| Two compartments flooded, buoyancy left, lb | 2065.45 | 1940 | OK |
| Step load factor not under 2.33 | 2.76 | 2.33 | OK |
| Design keel pressure at step not under the rule, psi | 11.4871 | 7.3385 | OK |
| Every frame within the 3400 panel (count over) | 0 | 0 | OK |
| Frame pressures not under the flaps 40 rule value (count under) | 0 | 0 | OK |
| Gear inertia factor not under the expected high side | 3 | 2.963 | OK |
| Gear inertia factor not under 2.67 | 3 | 2.67 | OK |
| Ground reaction factor not under 2.0 | 2.3333 | 2 | OK |
| 3400 drop height rebuilt from the rule, in (off by) | 0.0176 | 0.05 | OK |
| 3400 dropped weight rebuilt from the rule, lb (off by) | 0.1979 | 1 | OK |
| 3400 bottom pressure rebuilt from the rule, psi (off by) | 0.0197 | 0.05 | OK |
| One-time cost within the ceiling, \$ | 377400 | 380000 | OK |
| Margin over 12 sets at the recommended prices | 0.3059 | 0.3 | OK |
| First customer airplane before June 1, 2027 | 2027-05-20 | 2027-05-28 | OK |
| All checks | ALL OK |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Every number typed by hand is here or in a "data" sheet, in blue. Orange cells are assumptions that are not in the project file. Change them here and everything follows. |   |   |   |
| Item | Value | Unit | Source |
| Airplane |   |   |   |
| Wing area | 262 | sq ft | D-6 airplane data issue 2, section 1 |
| Empty weight on wheels, HK-6, s/n 0114 | 2168 | lb | D-6 airplane data, section 2, weighed 2026-03-06 |
| Landing gear removed for floats | 121 | lb | D-6 airplane data, section 2 |
| Customer airplane against s/n 0114, most | 5 | lb | D-6 airplane data, section 2 |
| Harker HS-61 limit on floats | 4000 | lb | D-6 airplane data, section 2 |
| Forward CG limit on floats | 38 | in F.S. | D-6 airplane data, section 3 |
| Aft CG limit on floats | 47 | in F.S. | D-6 airplane data, section 3 |
| Pitch inertia at the reference weight | 3140 | slug-ft2 | D-6 airplane data, section 4 |
| Reference weight for pitch inertia | 4000 | lb | D-6 airplane data, section 4 |
| Standard gravity | 32.174 | ft/s2 | Standard |
| Step, airplane fuselage station | 51 | in F.S. | Drawing 4000-001 Rev C |
| Float center lines apart | 112 | in | Drawing 4000-001 Rev C, note 1 |
| Fuel density | 6 | lb/gal | D-6 airplane data, section 1 |
| Usable fuel, tanks full | 92 | gal | D-6 airplane data, section 1 |
| Upper Basin mission |   |   |   |
| Pilot and survey crew | 4 | people | UBAS letter, June 3, 2026 |
| Each, with what they carry | 190 | lb | UBAS letter |
| Camera and laser rack with operator station | 240 | lb | UBAS letter |
| Anchor, lines, vests, survival bag | 35 | lb | UBAS letter |
| Longest leg, engine start to shutdown | 2.25 | h | UBAS letter, 2 h 15 min |
| Day VFR fuel reserve | 0.5 | h | 14 CFR 91.151(a)(1), 30 minutes |
| Fuel burn | 14 | gal/h | UBAS letter |
| Fuel Upper Basin hoped for at 4,000 lb | 3.5 | h | UBAS letter |
| Top of the touchdown range, flaps 20 | 55 | KIAS | UBAS letter, "50 to 55 on the airspeed indicator" |
| Use per airplane | 600 | h/yr | UBAS letter |
| Period free of corrosion repair and dented bottoms | 3 | yr | UBAS letter |
| Floats |   |   |   |
| Fresh water | 62.4 | lb/cu ft | Standard value. See the warm-water check on sheet Buoyancy |
| Main wheel well open to the water, one float | 8986 | cu in | 3400 gear carryover data, section 2 |
| Nose gear trunk open to the water, one float | 1555 | cu in | 3400 gear carryover data, section 2 |
| Installed weight estimate, set, Rev C | 550 | lb | Hull workbook Rev C, weight estimate |
| Extra bulkhead at sta 84, both floats | 4.6 | lb | Hull workbook Rev C |
| 8 in plug at sta 90, both floats | 22 | lb | Hull workbook Rev C |
| 8 in plug, volume added per float | 4.6 | cu ft | Hull workbook Rev C |
| How close 3400 sets weigh to estimate | 0.015 | fraction | Hull workbook Rev C, last six 3400 sets |
| Hull side and deck skins, set | 118.4 | lb | Hull workbook Rev C |
| Bottom skins 0.032, set | 63 | lb | Hull workbook Rev C |
| 6061 density | 0.098 | lb/cu in | Standard value |
| Installed weight limit we are setting, set | 562 | lb | Company requirement. Chosen on sheet Weight |
| Design weight, take-off and landing, water and land | 3880 | lb | Chosen on sheet Weight. Landing = take-off, cert basis memo 3a |
| Rule constants, Amendment 23-62 |   |   |   |
| C1, 23.527(b)(2) | 0.012 | - | 23.527(b)(2). LM-07 |
| Least step load factor | 2.33 | - | 23.527(b)(2). Not on the LM-07 sheet |
| C\_TO, 23.531(b) | 0.004 | - | 23.531(b). LM-07 |
| C2, 23.533(b)(1) | 0.0021 | - | 23.533(b)(1). LM-07 |
| C3, 23.533(b)(2) | 0.0016 | - | 23.533(b)(2). LM-07 |
| C4 / C1, 23.533(c)(1) | 0.078 | - | 23.533(c)(1). LM-07 |
| Factor of safety | 1.5 | - | 23.303 |
| Wing lift, limit landing | 0.6667 | of weight | 23.473(e), 23.525(d), 23.725(b) |
| 3400 drop test DT-3400-02, March 2017 |   |   |   |
| Airplane weight | 3350 | lb | 3400 gear carryover data, section 3 |
| Wing area, Marlow M-5 | 178 | sq ft | 3400 gear carryover data, section 3 |
| Static weight on the leg | 1675 | lb | 3400 gear carryover data, section 3 |
| Limit free drop | 15.6 | in | 3400 gear carryover data, section 3 |
| Travel used, limit | 10 | in | 3400 gear carryover data, section 3 |
| Dropped weight, limit | 1239 | lb | 3400 gear carryover data, section 3 |

… (28 more rows in the original file)

**Sheet: Weight**

| Design weight |   |   |   |
|---|---|---|---|
| SDC-4000 section 2. Buoyancy sets the top, the mission sets the bottom, and 3,880 lb is what fits between them. |   |   |   |
| Item | Value | Unit | Working |
| Most the Rev C hull can carry, 23.751(a)(1) |   |   |   |
| Moulded volume, one float | 62.1 | cu ft | Surface model, 2026-05-28 |
| Open to the water, one float | 6.1001 | cu ft | Wheel well and nose trunk do not displace water |
| Net buoyant volume, one float | 55.9999 | cu ft |   |
| Buoyancy of one float, submerged | 3494.39 | lb |   |
| Most airplane weight the hull allows | 3882.66 | lb | Each float must have 180% of half the weight |
| Same sum with the open spaces forgotten | 4305.6 | lb | Shows why 4,000 lb looks possible and is not |
| What Upper Basin must lift |   |   |   |
| D-6 with landing gear off | 2047 | lb |   |
| Floats, Rev C with the extra bulkhead | 554.6 | lb | 0.032 in bottom skins kept |
| Crew, rack and boat gear | 1035 | lb |   |
| Fuel for the longest leg and reserve | 38.5 | gal | 2 h 15 min plus 30 min at 14.0 gal/h |
| Same, in pounds | 231 | lb |   |
| Mission weight at the estimate | 3867.6 | lb |   |
| Mission weight, floats at our limit and airplane 5 lb heavy | 3880 | lb | Must not be above the design weight |
| The weight chosen |   |   |   |
| Design weight | 3880 | lb | 3,880 lb: below the buoyancy limit, at the mission weight with everything at its worst |
| Weight on one float | 1940 | lb | 23.525(c), each float is a hull with half the weight |
| Net volume needed, one float | 55.9615 | cu ft |   |
| Net volume to spare | 0.0383 | cu ft |   |
| Float weight growth we can stand | 7.4 | lb |   |
| Same, of the estimate | 0.0133 | % | Past sets came within 1.5% |
| Fuel that fits at 3,880 lb, floats at the estimate | 40.5667 | gal |   |
| Same, in hours at 14.0 gal/h | 2.8976 | h | Against the 3.5 h hoped for |
| Unclaimed margin in the buoyancy |   |   |   |
| Water moved by the skin itself, one float | 0.5356 | cu ft | Moulded volume is to the inside of the skin. We do not claim this |
| Buoyancy weight limit in 86 F lake water (62.16 lb/cu ft), skin counted | 3904.72 | lb | Still above 3,880, so warm water does not upset the answer |
| Weights looked at |   |   |   |
| Choice | 3,740 lb | 3,880 lb | 4,000 lb |
| Airplane weight, lb | 3740 | 3880 | 4000 |
| Net volume needed per float, cu ft | 53.9423 | 55.9615 | 57.6923 |
| Net volume available, cu ft | 55.9999 | 55.9999 | 60.5999 |
| Floats installed, lb | 554.6 | 554.6 | 576.6 |
| Fuel left after crew and rack, gal | 17.2333 | 40.5667 | 56.9 |
| Hours at 14.0 gal/h | 1.231 | 2.8976 | 4.0643 |
| Meets 2 h 15 min plus reserve? | No | Yes | Yes |
| One-time cost, \$ | 362600 | 377400 | 438400 |
| Within \$380,000? | Yes | Yes | No |
| First customer airplane ready | 2027-05-20 | 2027-05-20 | 2027-08-20 |
| 3,740 lb is about where the 2017 drop test still covers the gear (sheet Gear). 4,000 lb needs the plug, the bulkhead and the drop test. |   |   |   |

**Sheet: Buoyancy**

| Buoyancy and flooding, one float |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| SDC-4000 section 3. 23.751(a)(2) and (b). Volumes net of the spaces open to the water. |   |   |   |   |   |   |   |   |
| Rev C as drawn, six compartments |   |   |   |   |   |   |   |   |
| Compartment | 1 | 2 | 3 | 4 | 5 | 6 | Total |   |
| Net volume, cu ft | 5.9001 | 10.6 | 13.4 | 12.2998 | 9.2 | 4.6 | 55.9999 |   |
| Buoyancy left in that float with any two flooded, lb |   |   |   |   |   |   |   |   |
| Flooded | with 1 | with 2 | with 3 | with 4 | with 5 | with 6 |   |   |
| Compartment 1 |   | 2464.79 | 2290.07 | 2358.72 | 2552.15 | 2839.19 |   |   |
| Compartment 2 |   |   | 1996.79 | 2065.45 | 2258.87 | 2545.91 |   |   |
| Compartment 3 |   |   |   | 1890.73 | 2084.15 | 2371.19 |   |   |
| Compartment 4 |   |   |   |   | 2152.81 | 2439.85 |   |   |
| Compartment 5 |   |   |   |   |   | 2633.27 |   |   |
| Compartment 6 |   |   |   |   |   |   |   |   |
| Worst pair, Rev C | 1890.73 | lb |   |   |   |   |   |   |
| Carries half of 3,880 lb? | No |   |   |   |   |   |   |   |
| With the extra bulkhead at station 84, seven compartments |   |   |   |   |   |   |   |   |
| Compartment | 1 | 2 | 3A (66-84) | 3B (84-102) | 4 | 5 | 6 | Total |
| Net volume, cu ft | 5.9001 | 10.6 | 6.6 | 6.8 | 12.2998 | 9.2 | 4.6 | 55.9999 |
| Against the mean of 1, 3A, 3B and 6 | -0.0125 |   | 0.1046 | 0.1381 |   |   | -0.2301 |   |
| 3A and 3B from the kickoff notes, G. Foster. 23.751(b) wants at least four compartments of about equal volume. 1, 3A, 3B and 6 are the four nearest to each other. The rule gives no tolerance. |   |   |   |   |   |   |   |   |
| Buoyancy left in that float with any two flooded, lb |   |   |   |   |   |   |   |   |
| Flooded | with 1 | with 2 | with 3A | with 3B | with 4 | with 5 | with 6 |   |
| Compartment 1 |   | 2464.79 | 2714.39 | 2701.91 | 2358.72 | 2552.15 | 2839.19 |   |
| Compartment 2 |   |   | 2421.11 | 2408.63 | 2065.45 | 2258.87 | 2545.91 |   |
| Compartment 3A |   |   |   | 2658.23 | 2315.05 | 2508.47 | 2795.51 |   |
| Compartment 3B |   |   |   |   | 2302.57 | 2495.99 | 2783.03 |   |
| Compartment 4 |   |   |   |   |   | 2152.81 | 2439.85 |   |
| Compartment 5 |   |   |   |   |   |   | 2633.27 |   |
| Compartment 6 |   |   |   |   |   |   |   |   |
| Worst pair, with the bulkhead | 2065.45 | lb |   |   |   |   |   |   |
| Carries half of 3,880 lb? | Yes |   |   |   |   |   |   |   |
| To spare over half the weight | 0.0647 |   |   |   |   |   |   |   |
| Worst pair at 4,000 lb with the plug and no bulkhead | 1890.73 | lb |   |   |   |   |   |   |
| Will it stay upright? First check on heel, "without capsizing" |   |   |   |   |   |   |   |   |
| Deck above the keel, mid-length | 25.7 | in | Frame sta 102 |   |   |   |   |   |
| Draft of the good float, about | 19 | in | From the strip calculation below |   |   |   |   |   |
| Heel with the flooded float awash | 3.4234 | deg |   |   |   |   |   |   |
| Load on the flooded float at that heel | 2043.43 | lb | CG moves toward the low side |   |   |   |   |   |
| Worst pair against that load | 0.0108 |   | Nothing to spare. This is why the full calculation is open item 1 |   |   |   |   |   |
| Strip calculation of trim and heel - RESULTS PASTED IN, NOT LIVE, NOT FOR THE STRESS REPORT |   |   |   |   |   |   |   |   |
| A quick check made outside this workbook: 1 in strips from the Rev C lines, scaled to the compartment volumes, each pair flooded a little at a time, following the floating position. CG assumed 60 and 70 in above the step keel. No help taken from fuselage, struts or wing. "Floats" = a floating … |   |   |   |   |   |   |   |   |
| Flooded pair | Buoyancy left, lb | Fwd CG, 60 in | Fwd CG, 70 in | Aft CG, 60 in | Aft CG, 70 in |   |   |   |
| 1+2 | 2464.79 | Floats | Floats | Floats | Floats |   |   |   |
| 1+3A | 2714.39 | Floats | Floats | Floats | Floats |   |   |   |
| 1+3B | 2701.91 | Floats | Floats | Floats | Floats |   |   |   |
| 1+4 | 2358.72 | Floats | Floats | Floats | Floats |   |   |   |
| 1+5 | 2552.15 | Floats | Floats | Floats | Not found |   |   |   |
| 1+6 | 2839.19 | Floats | Floats | Floats | Floats |   |   |   |
| 2+3A | 2421.11 | Floats | Floats | Floats | Floats |   |   |   |
| 2+3B | 2408.63 | Floats | Floats | Floats | Floats |   |   |   |
| 2+4 | 2065.45 | Not found | Not found | Not found | Not found |   |   |   |
| 2+5 | 2258.87 | Floats | Floats | Not found | Not found |   |   |   |
| 2+6 | 2545.91 | Floats | Floats | Floats | Floats |   |   |   |
| 3A+3B | 2658.23 | Floats | Floats | Floats | Floats |   |   |   |
| 3A+4 | 2315.05 | Floats | Floats | Not found | Not found |   |   |   |
| 3A+5 | 2508.47 | Floats | Floats | Not found | Not found |   |   |   |
| 3A+6 | 2795.51 | Floats | Floats | Floats | Floats |   |   |   |
| 3B+4 | 2302.57 | Floats | Floats | Not found | Not found |   |   |   |
| 3B+5 | 2495.99 | Floats | Floats | Not found | Not found |   |   |   |
| 3B+6 | 2783.03 | Floats | Floats | Floats | Floats |   |   |   |

… (3 more rows in the original file)

**Sheet: Speeds**

| Stall speeds and touchdown speed |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SDC-4000 section 2. KIAS from the March 2026 runs, changed to KCAS with the HK-6 table, then scaled to 3,880 lb by the square root of weight. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HK-6 airspeed calibration, table 5-2, KCAS |   |   |   |   |   |   |   |   |   |   |   |   |   |
| KIAS | Flaps 40 | Flaps 20 | Flaps 0 |   |   |   |   |   |   |   |   |   |   |
| 25 | 33.2 | 31.8 |   |   |   |   |   |   |   |   |   |   |   |
| 30 | 36.2 | 35 | 34.1 |   |   |   |   |   |   |   |   |   |   |
| 35 | 39.6 | 38.7 | 38 |   |   |   |   |   |   |   |   |   |   |
| 40 | 43.4 | 42.7 | 42.1 |   |   |   |   |   |   |   |   |   |   |
| 45 | 47.4 | 46.9 | 46.4 |   |   |   |   |   |   |   |   |   |   |
| 50 | 51.7 | 51.3 | 50.9 |   |   |   |   |   |   |   |   |   |   |
| 55 | 56.1 | 55.8 | 55.5 |   |   |   |   |   |   |   |   |   |   |
| 60 | 60.7 | 60.5 | 60.2 |   |   |   |   |   |   |   |   |   |   |
| 65 | 65.4 | 65.2 | 65 |   |   |   |   |   |   |   |   |   |   |
| Stall runs, landplane s/n 0114 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flight | Run | Date | Weight, lb | CG, F.S. | Flaps | Power | Entry, kt/s | Stall, KIAS | Table row | Used? | KCAS | KCAS at 3,880 lb | Why not used |
| 1 | 1 | 2026-03-10 | 3778 | 38.1 | 0 | idle | 1 | 51 | 6 | yes | 51.82 | 52.5149 |   |
| 1 | 2 | 2026-03-10 | 3772 | 38.1 | 0 | idle | 1 | 51 | 6 | yes | 51.82 | 52.5566 |   |
| 1 | 3 | 2026-03-10 | 3766 | 38.1 | 20 | idle | 1 | 41.5 | 4 | yes | 43.96 | 44.6204 |   |
| 1 | 4 | 2026-03-10 | 3760 | 38.1 | 20 | idle | 0.8 | 41 | 4 | yes | 43.54 | 44.2293 |   |
| 1 | 5 | 2026-03-10 | 3754 | 38.1 | 40 | idle | 1 | 34 | 2 | yes | 38.92 | 39.5678 |   |
| 1 | 6 | 2026-03-10 | 3750 | 38.1 | 40 | idle | 0.8 | 34 | 2 | yes | 38.92 | 39.5889 |   |
| 1 | 7 | 2026-03-10 | 3745 | 38.1 | 40 | idle | 2.8 | 31 | 2 | no | 36.88 | 37.5388 | Entry too fast, reads low |
| 1 | 8 | 2026-03-10 | 3741 | 38.1 | 20 | 65% | 0.9 | 32.5 | 2 | no | 36.85 | 37.5284 | Power on: slipstream lowers the stall, 23.527(b)(3) |
| 1 | 9 | 2026-03-10 | 3736 | 38.1 | 40 | 65% | 1 | 24 | 0 | no | off table | 0 | Power on: slipstream lowers the stall, 23.527(b)(3) |
| 1 | 10 | 2026-03-10 | 3730 | 38.1 | 40 | 65% | 0.8 | 23.5 | 0 | no | off table | 0 | Power on: slipstream lowers the stall, 23.527(b)(3) |
| 2 | 11 | 2026-03-12 | 3745 | 46.9 | 0 | idle | 1 | 49 | 5 | yes | 50 | 50.8932 |   |
| 2 | 12 | 2026-03-12 | 3740 | 46.9 | 20 | idle | 0.9 | 39.5 | 3 | yes | 42.3 | 43.0844 |   |
| 2 | 13 | 2026-03-12 | 3736 | 46.9 | 20 | idle | 1 | 39.5 | 3 | yes | 42.3 | 43.1075 |   |
| 2 | 14 | 2026-03-12 | 3732 | 46.9 | 40 | idle | 0.9 | 32 | 2 | yes | 37.56 | 38.2975 |   |
| 2 | 15 | 2026-03-12 | 3728 | 46.9 | 40 | idle | 1.1 | 32 | 2 | yes | 37.56 | 38.3181 |   |
| 2 | 16 | 2026-03-12 | 3722 | 46.9 | 40 | 65% | 1 | 22 | 0 | no | off table | 0 | Power on: slipstream lowers the stall, 23.527(b)(3) |
| 3 | 17 | 2026-03-17 | 3462 | 38.2 | 0 | idle | 1 | 48.5 | 5 | yes | 49.55 | 52.4561 |   |
| 3 | 18 | 2026-03-17 | 3457 | 38.2 | 20 | idle | 0.9 | 39 | 3 | yes | 41.9 | 44.3895 |   |
| 3 | 19 | 2026-03-17 | 3453 | 38.2 | 20 | idle | 1 | 39 | 3 | yes | 41.9 | 44.4152 |   |
| 3 | 20 | 2026-03-17 | 3449 | 38.2 | 20 | idle | 3.1 | 36 | 3 | no | 39.5 | 41.8954 | Entry too fast, reads low |
| 3 | 21 | 2026-03-17 | 3443 | 38.2 | 40 | idle | 1 | 31 | 2 | yes | 36.88 | 39.1506 |   |
| 3 | 22 | 2026-03-17 | 3438 | 38.2 | 40 | idle | 1 | 31.5 | 2 | yes | 37.22 | 39.5402 |   |
| 3 | 23 | 2026-03-17 | 3432 | 38.2 | 40 | idle | 0.9 | 31 | 2 | yes | 36.88 | 39.2133 |   |
| 3 | 24 | 2026-03-17 | 3428 | 38.2 | 20 | 65% | 1.1 | 30 | 2 | no | 35 | 37.236 | Power on: slipstream lowers the stall, 23.527(b)(3) |
| 3 | 25 | 2026-03-17 | 3423 | 38.2 | 40 | 65% | 0.8 | 21.5 | 0 | no | off table | 0 | Power on: slipstream lowers the stall, 23.527(b)(3) |
| Design speeds at 3,880 lb |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stall, flaps 40, idle, forward CG: highest good run, to 0.1 kt |   |   |   |   |   |   |   | 39.6 | KCAS | V\_S0 at the flight-manual landing flaps |   |   |   |
| Stall, flaps 20, idle, forward CG: highest good run, to 0.1 kt |   |   |   |   |   |   |   | 44.6 | KCAS | V\_S1, take-off flaps. Also the stall at the flaps Upper Basin lands with |   |   |   |
| Touchdown speed for bottom panels, 55 KIAS at flaps 20 |   |   |   |   |   |   |   | 55.8 | KCAS |   |   |   |   |
| Most that floats moved the stall in Harker's 2019 tests |   |   |   |   |   |   |   | 0.5 | kt | D-6 airplane data, section 6. Our flight test must come in at or under the next line |   |   |   |
| Flight test must show flaps 20 stall no higher than |   |   |   |   |   |   |   | 45.1 | KCAS |   |   |   |   |
| Flight test must show flaps 40 stall no higher than |   |   |   |   |   |   |   | 40.1 | KCAS |   |   |   |   |
| Water loads would rise by this much at that speed |   |   |   |   |   |   |   | 0.0225 |   | Held by a 3% margin on every part sized by 23.527 |   |   |   |
| Touchdown over stall, 4000, flaps 20 |   |   |   |   |   |   |   | 1.2511 |   |   |   |   |   |
| Touchdown over stall, 3400 at 60 KCAS, flaps full |   |   |   |   |   |   |   | 1.25 |   | Same ratio, so flaps 20 stall puts the 4000 where the 3400 has been |   |   |   |
| Touchdown over stall, 4000, if flaps 40 stall were used |   |   |   |   |   |   |   | 1.4091 |   | Outside what the 3400 has shown on a usual landing |   |   |   |

**Sheet: Water loads**

| Water loads, limit |   |   |   |
|---|---|---|---|
| SDC-4000 section 4. 23.521 through 23.531. W in every formula is the weight on one float, 23.525(c). Deadrise is at the keel, straight to 85% of half-beam. |   |   |   |
| Item | Value | Unit | Working |
| Geometry |   |   |   |
| Step, float station | 122 | in | Drawing 4000-001 |
| Forward CG, float station | 109 | in | Float stations run parallel to fuselage stations |
| Aft CG, float station | 118 | in |   |
| Radius of gyration in pitch | 60.3071 | in | Constant with weight, D-6 airplane data section 4 |
| Deadrise at step, forebody | 30 | deg |   |
| Step landing, 23.527(a)(1) |   |   |   |
| tan^(2/3) of deadrise times W^(1/3) | 8.6476 |   |   |
| Step factor, flaps 40 stall, by formula | 2.1761 |   | Below 2.33, so the rule minimum takes over |
| Step factor, flaps 40, rule value | 2.33 |   | 23.527(b)(2). This is the least the FAA can accept |
| C1 that gives it | 0.0128 |   |   |
| Step factor, flaps 20 stall, by formula | 2.7603 |   | Upper Basin lands at flaps 20 |
| DESIGN step load factor | 2.76 |   | The larger |
| Wrong answer if all 3,880 lb is used for W | 1.7272 |   | Shown so nobody repeats it |
| C1 x V^2 carried to bow, stern and frames | 23.8673 |   |   |
| Step load, one float | 5354.4 | lb | At the keel, through the CG, square to the keel line, 23.529(a)(1) |
| Step load, both floats | 10708.8 | lb |   |
| Least step load HS-61 must already cover at 4,000 lb | 9320 | lb | 2.33 x 4,000 |
| Step load, both floats, at the flaps 40 rule value | 9040.4 | lb | Inside the line above |
| Our step load over that | 0.149 |   | Open item 2: P. Martinez to read the HS-61 water load |
| 3400 step load, both floats, same formula | 12969.5 | lb | The weight estimate comes from 3400 parts built for this |
| Bow landing, 23.527(a)(2), 23.529(a)(2) |   |   |   |
| Load station, one-fifth of bow to step | 24.4 | in |   |
| Deadrise there | 39.1778 | deg | Straight line between frames |
| K1 there | 1.2024 |   | LM-07, accepted by the FAA June 4 |
| r\_x, forward CG | 1.4028 |   | Forward CG is nearer the bow, so it gives the larger load |
| DESIGN bow load factor | 1.28 |   |   |
| Bow load, one float | 2483.2 | lb | At the keel, square to the keel line |
| Stern landing, 23.527(a)(2), 23.529(a)(3) |   |   |   |
| Load station, 85% of step to sternpost | 218.9 | in |   |
| Deadrise there | 20.3154 | deg |   |
| K1 there | 0.9605 |   |   |
| r\_x, aft CG | 1.6731 |   | Aft CG is nearer the stern |
| DESIGN stern load factor | 1.46 |   |   |
| Stern load, one float | 2832.4 | lb |   |
| The 0.8 on K1 allowed by 23.527(c) is for the airplane side only. It is not used here. |   |   |   |
| Unsymmetrical step landing, 23.529(c) |   |   |   |
| Up load, each float | 4015.8 | lb |   |
| Side load, one float, inboard | 772.841 | lb | Midway between keel and chine, at the step |
| Take-off, 23.531 |   |   |   |
| DESIGN take-off inertia factor, down, no wing lift | 0.92 |   | Wing and its attachment to the floats |
| What else was checked |   |   |   |
| Step load at 3,000 lb over step load at 3,880 lb | 0.6514 |   | Load goes as V^2 W^(2/3) and V^2 goes as W. Top weight governs, 23.523(a) |
| Deadrise to the chine, keel to chine, at step | 28.1599 | deg | If Figure 1 of Appendix I were read this way |
| Step factor, flaps 40, on that angle | 2.2886 |   | Still under 2.33: the rule minimum would not change |

**Sheet: Bottom pressure**

| Bottom pressures at every frame, limit, psi |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SDC-4000 section 5. 23.533. Bottom is flared from 85% of half-beam. The design local pressure uses how fast the airplane touches down, not how slow it stalls. Ultimate is 1.5 times each number. |   |   |   |   |   |   |   |   |   |   |   |
| C4 | 0.0009 |   | 0.078 x C1 |   |   |   |   |   |   |   |   |
| C4 with C1 raised for the 2.33 minimum, flaps 40 | 0.001 |   |   |   |   |   |   |   |   |   |   |
| Float sta | Deadrise, deg | K2 | Rule, keel 23.533(b) | Rule, flare start | Rule, chine | DESIGN keel | DESIGN flare start, 85% | DESIGN chine | DESIGN frames, keel, chine 23.533(c) | Rule least, 23.533(c), flaps 40 | 3400 panel good for |
| 0 | 50 | 1.15 | 4.0885 | 3.2197 | 3.0712 | 6.3997 | 5.0398 | 4.8073 | 1.7964 | 1.5165 | 13.3 |
| 12 | 44 | 1.14 | 5.0017 | 3.9388 | 3.7571 | 7.8292 | 6.1655 | 5.8811 | 2.1977 | 1.8553 | 13.3 |
| 30 | 37 | 1.11 | 6.2411 | 4.9148 | 4.6881 | 9.7691 | 7.6932 | 7.3383 | 2.7422 | 2.315 | 13.3 |
| 48 | 33 | 1.09 | 7.1115 | 5.6003 | 5.3419 | 11.1316 | 8.7661 | 8.3618 | 3.1247 | 2.6379 | 13.3 |
| 66 | 31 | 1.07 | 7.545 | 5.9417 | 5.6676 | 11.8102 | 9.3005 | 8.8715 | 3.3152 | 2.7987 | 13.3 |
| 84 | 30 | 1.05 | 7.7055 | 6.0681 | 5.7881 | 12.0614 | 9.4984 | 9.0602 | 3.3857 | 2.8582 | 13.3 |
| 102 | 30 | 1.02 | 7.4853 | 5.8947 | 5.6228 | 11.7168 | 9.227 | 8.8013 | 3.289 | 2.7765 | 13.3 |
| 122 fwd | 30 | 1 | 7.3385 | 5.7791 | 5.5125 | 11.4871 | 9.0461 | 8.6288 | 3.2245 | 2.7221 | 13.3 |
| 122 aft | 26 | 0.6 | 5.2122 | 4.1046 | 3.9152 | 8.1586 | 6.4249 | 6.1286 | 2.2902 | 1.9334 | 13.3 |
| 144 | 25 | 0.63 | 5.7242 | 4.5078 | 4.2999 | 8.9602 | 7.0561 | 6.7306 | 2.5152 | 2.1233 | 13.3 |
| 166 | 24 | 0.66 | 6.2807 | 4.9461 | 4.7179 | 9.8313 | 7.7421 | 7.385 | 2.7597 | 2.3297 | 13.3 |
| 188 | 22.5 | 0.69 | 7.0579 | 5.5581 | 5.3017 | 11.0477 | 8.7001 | 8.2988 | 3.1011 | 2.618 | 13.3 |
| 210 | 21 | 0.72 | 7.947 | 6.2583 | 5.9696 | 12.4395 | 9.7961 | 9.3442 | 3.4918 | 2.9478 | 13.3 |
| 236 | 19 | 0.75 | 9.2287 | 7.2676 | 6.9323 | 14.4457 | 11.376 | 10.8512 | 4.055 | 3.4232 | 15.2 |
| Design keel pressure at step, forebody | 11.4871 | psi |   |   |   |   |   |   |   |   |   |
| Highest on the forebody | 12.0614 | psi |   |   |   |   |   |   |   |   |   |
| Highest rule keel pressure, forebody | 7.7055 | psi |   |   |   |   |   |   |   |   |   |
| Every frame within what the 3400 panel is good for? | Yes |   |   |   |   |   |   |   |   |   |   |
| Rule pressure at step, 4000 over 3400 | 0.5518 |   | "Little more than half" |   |   |   |   |   |   |   |   |
| Check: 3400 pressure by the same formula | 13.3197 | psi | Its type file says 13.3 |   |   |   |   |   |   |   |   |
| What the skin can take, scaled from the 3400 panel (0.032 in, stringers 4.0 in) |   |   |   |   |   |   |   |   |   |   |   |
| 0.025 in skin, bending (gauge squared) | 8.1177 | psi |   |   |   |   |   |   |   |   |   |
| 0.025 in skin, stretching (gauge) | 10.3906 | psi | Kinder way to count it. Still short of the design pressure |   |   |   |   |   |   |   |   |
| 0.032 in, stringers 3.5 in, stretching | 15.2 | psi | Covers the sternpost |   |   |   |   |   |   |   |   |
| Touchdown speed that reaches 13.3 psi at sta 84 | 58.5951 | KCAS |   |   |   |   |   |   |   |   |   |
| Chine: the rule uses a second deadrise symbol there. Keel-to-chine is 28.2 deg at the step against 30 at the keel and would raise the rule chine pressure about 8%. The design chine pressure is above that by a wide margin. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 3400 service**

| What the 3400 service file says |   |   |   |
|---|---|---|---|
| SDC-4000 sections 5 and 7. Counts are live on the two 3400 data sheets. The class of each report is ours, in the last column there. |   |   |   |
| Item | Value | Unit | Note |
| What keeps coming back |   |   |   |
| Bottom panels pushed in, nothing struck | 18 | reports |   |
| Wheel well corrosion | 12 | reports |   |
| Position switch full of water | 11 | reports |   |
| Everything else | 12 | reports |   |
| Bottom panels: 0.032 in sets, slow and fast |   |   |   |
| Sets usually touching down at 53 KCAS or less | 7 | sets |   |
| Their water landings | 22813 | landings |   |
| Their bottom panel reports | 0 | reports |   |
| Sets usually touching down at 59 KCAS or more | 9 | sets |   |
| Their water landings | 29732 | landings |   |
| Their bottom panel reports | 18 | reports |   |
| Of those sets, how many had panels pushed in | 9 | sets |   |
| Slowest touchdown in any bottom panel report | 60 | KCAS |   |
| 0.040 in sets, water landings so far | 8205 | landings | No bottom reports. All touch down at 61 KCAS or more |
| Pressure at step, 3400 at 53 KCAS, never hurt | 12.8309 | psi |   |
| Pressure at step, 3400 at the slowest damage report | 16.4441 | psi | Above the 13.3 psi it was designed to |
| Pressure at step, 4000 at 55 KIAS | 11.4871 | psi |   |
| Wheel well joints |   |   |   |
| Sets with dry joints in salt or brackish water | 7 | sets |   |
| Of those, sets with corrosion | 7 | sets | Every one |
| Sets with dry joints in fresh water, with corrosion | 0 | sets |   |
| Soonest first report, hours on floats | 204 | h | Set 34-014 |
| Sealed-joint sets in salt or brackish water | 6 | sets |   |
| Of those, sets with corrosion | 0 | sets |   |
| Most hours on any of them | 448 | h | Against the 1,800 h Upper Basin asked for |
| Hours in three years at 600 h/yr | 1800 | h |   |

**Sheet: Gear**

| Ground loads and shock absorption |   |   |   |
|---|---|---|---|
| SDC-4000 section 6. 23.471 through 23.511, 23.721 through 23.727. |   |   |   |
| Item | Value | Unit | Working |
| Sink speed and drop heights |   |   |   |
| Wing loading | 14.8092 | lb/sq ft |   |
| Limit sink speed | 8.6315 | ft/s | 23.473(d), between 7 and 10 |
| Reserve sink speed | 10.3578 | ft/s | 23.723(b) |
| Limit free drop, by formula | 13.8538 | in | 23.725(a) |
| Limit free drop, test | 13.9 | in | Rounded up |
| Reserve free drop, test | 20 | in | 23.727(a) |
| Static weight on one main leg | 1940 | lb | 23.725(b), nose wheel clear. One leg per side |
| Does the 2017 test cover it? Energy into one leg |   |   |   |
| 2017 limit drop | 31718.4 | in-lb | Dropped weight x (drop + travel) |
| Needed at 3,880 lb, with the same 10.0 in of travel | 33343 | in-lb | From 23.725(b): We(h + d) = W(h + (1 - L)d) |
| Short by | 0.0512 |   | More travel would make it more |
| 2017 reserve drop | 37695.7 | in-lb |   |
| Needed at 3,880 lb | 38701.9 | in-lb | 23.727(b) |
| Short by | 0.0267 |   | And the 2017 leg bent 0.11 in |
| Weight the 2017 limit drop covers: first guess | 3700 | lb | Solved by going round six times |
| round 1 | 3762.13 | lb |   |
| round 2 | 3737.06 | lb |   |
| round 3 | 3747.11 | lb |   |
| round 4 | 3743.07 | lb |   |
| round 5 | 3744.69 | lb |   |
| round 6 | 3744.04 | lb |   |
| Most weight the 2017 limit drop covers | 3744.04 | lb | 135 lb under the design weight |
| Most weight the 2017 reserve drop covers | 3812.46 | lb |   |
| Load factor for the gear |   |   |   |
| Peak load on the leg, 2017 | 4237.75 | lb |   |
| How square the 2017 load curve was | 0.7485 |   |   |
| Factor expected if the leg used no more travel than in 2017 | 2.963 |   | High side. It will use more travel, and the factor will be lower |
| DESIGN inertia load factor at the CG | 3 |   | Selected, 23.473(d). Above the line above, above 2.67 in 23.473(g) |
| DESIGN ground reaction factor | 2.3333 |   | 23.473(e). Above 2.0 in 23.473(g) |
| Limit vertical load, one main leg | 4526.67 | lb |   |
| Over the 2017 peak | 0.0682 |   | The leg must be shown for this with no permanent set |
| First dropped weight, limit | 1383.44 | lb | 23.725(b). Corrected by the lab to the travel measured |
| First dropped weight, reserve | 1220.13 | lb | 23.727(b), starting from 11.8 in |
| Main gear loads, limit, one leg |   |   |   |
| Level and tail-down landing: drag with the peak vertical, least | 1131.67 | lb | 23.479, 23.481 |
| 60% of the vertical on one wheel of the pair | 2716 | lb | 23.511(b) |
| Side load: vertical | 2580.2 | lb | 23.485(b) |
| Side load: inboard, on one side | 1940 | lb | 23.485(c) |
| Side load: outboard, on the other | 1280.4 | lb | 23.485(c) |
| Braked roll: drag | 2064.16 | lb | 23.493, with the vertical of 1.33 |
| Static load on each main tire | 970 | lb | 23.733. Nose wheel clear, four main tires share the airplane |
| Brake energy per main wheel, flaps 40 stall | 67385.4 | ft-lb | 23.735 |
| Same on the 3400 | 85481.3 | ft-lb | The carried-over brakes have done more than this |
| Nose gear, limit, one float (wheel positions are assumed, see Inputs) |   |   |   |
| Static load, forward CG | 460.339 | lb |   |
| Vertical | 1035.76 | lb | 23.499 |
| Aft drag with it | 828.61 | lb | 23.499 |
| Forward load with it | 414.305 | lb | 23.499 |
| Side load with it | 725.034 | lb | 23.499 |
| Drop weight, nose unit, 1.0 g down and 0.33 g forward | 867.246 | lb | 23.725(b) |

**Sheet: Cost**

| Production cost, first 12 sets |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SDC-4000 section 9. Hull hours follow the 3400 hull improvement curve from a new first set. Gear and rig carry on from 3400 set 26. |   |   |   |   |   |   |   |   |   |   |   |
| 3400 hours, with two sets corrected |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Hull, card | Take out | Hull, used | Gear and rig | ln unit | ln hull | Curve says | Off by |   |   | Why |
| 1 | 896 | 0 | 896 | 331 | 0 | 6.7979 | 899.768 | -0.0042 |   |   |   |
| 2 | 765 | 0 | 765 | 298 | 0.6931 | 6.6399 | 766.739 | -0.0023 |   |   |   |
| 3 | 703 | 0 | 703 | 274 | 1.0986 | 6.5554 | 698.237 | 0.0068 |   |   |   |
| 4 | 641 | 0 | 641 | 271 | 1.3863 | 6.463 | 653.379 | -0.0189 |   |   |   |
| 5 | 615 | 0 | 615 | 256 | 1.6094 | 6.4216 | 620.578 | -0.009 |   |   |   |
| 6 | 606 | 0 | 606 | 251 | 1.7918 | 6.4069 | 595.004 | 0.0185 |   |   |   |
| 7 | 581 | 0 | 581 | 245 | 1.9459 | 6.3648 | 574.206 | 0.0118 |   |   |   |
| 8 | 559 | 0 | 559 | 237 | 2.0794 | 6.3261 | 556.778 | 0.004 |   |   |   |
| 9 | 662 | 118 | 544 | 240 | 2.1972 | 6.2989 | 541.845 | 0.004 |   |   | Trailer accident repair, insurance job |
| 10 | 528 | 0 | 528 | 235 | 2.3026 | 6.2691 | 528.827 | -0.0016 |   |   |   |
| 11 | 519 | 0 | 519 | 225 | 2.3979 | 6.2519 | 517.32 | 0.0032 |   |   |   |
| 12 | 511 | 0 | 511 | 227 | 2.4849 | 6.2364 | 507.034 | 0.0078 |   |   |   |
| 13 | 492 | 0 | 492 | 219 | 2.5649 | 6.1985 | 497.753 | -0.0116 |   |   |   |
| 14 | 495 | 0 | 495 | 221 | 2.6391 | 6.2046 | 489.311 | 0.0116 |   |   |   |
| 15 | 580 | 96 | 484 | 222 | 2.7081 | 6.1821 | 481.58 | 0.005 |   |   | Roof failure, drying out and re-priming |
| 16 | 476 | 0 | 476 | 220 | 2.7726 | 6.1654 | 474.46 | 0.0032 |   |   |   |
| 17 | 464 | 0 | 464 | 217 | 2.8332 | 6.1399 | 467.867 | -0.0083 |   |   |   |
| 18 | 459 | 0 | 459 | 216 | 2.8904 | 6.1291 | 461.735 | -0.0059 |   |   |   |
| 19 | 461 | 0 | 461 | 208 | 2.9444 | 6.1334 | 456.008 | 0.0109 |   |   |   |
| 20 | 442 | 0 | 442 | 207 | 2.9957 | 6.0913 | 450.641 | -0.0192 |   |   |   |
| 21 | 451 | 0 | 451 | 207 | 3.0445 | 6.1115 | 445.595 | 0.0121 |   |   |   |
| 22 | 441 | 0 | 441 | 205 | 3.091 | 6.089 | 440.836 | 0.0004 |   |   |   |
| 23 | 434 | 0 | 434 | 204 | 3.1355 | 6.073 | 436.336 | -0.0054 |   |   |   |
| 24 | 427 | 0 | 427 | 204 | 3.1781 | 6.0568 | 432.07 | -0.0117 |   |   |   |
| 25 | 427 | 0 | 427 | 206 | 3.2189 | 6.0568 | 428.018 | -0.0024 |   |   |   |
| 26 | 425 | 0 | 425 | 205 | 3.2581 | 6.0521 | 424.161 | 0.002 |   |   |   |
| Slope of the hull curve |   |   |   |   |   | -0.2308 |   |   |   |   |   |
| First set by the curve |   |   |   |   |   | 899.768 | h | Card says 896 |   |   |   |
| Each time the count doubles, hull hours fall to |   |   |   |   |   | 0.8522 |   |   |   |   |   |
| Fit, r squared |   |   |   |   |   | 0.9975 |   |   |   |   |   |
| First 4000 set, hull |   |   |   |   |   | 1003.52 | h | 1.12 x 896 |   |   |   |
| Gear and rig, each set |   |   |   |   |   | 205.167 | h | Average of the last six 3400 sets. It has stopped falling |   |   |   |
| First 12 sets of the 4000 |   |   |   |   |   |   |   |   |   |   |   |
| Set | Hull, h | Gear and rig, h | Total, h | Labor, \$ | Parts, \$ | Cost, \$ | Price now, \$ | Margin | New price, \$ | Margin |   |
| 1 | 1003.52 | 205.167 | 1208.69 | 94277.6 | 36750 | 131028 | 148500 | 0.1177 | 148500 | 0.1177 |   |
| 2 | 855.152 | 205.167 | 1060.32 | 82704.8 | 36750 | 119455 | 148500 | 0.1956 | 148500 | 0.1956 |   |
| 3 | 778.751 | 205.167 | 983.917 | 76745.5 | 36750 | 113496 | 148500 | 0.2357 | 155000 | 0.2678 |   |
| 4 | 728.72 | 205.167 | 933.886 | 72843.1 | 36750 | 109593 | 148500 | 0.262 | 155000 | 0.2929 |   |
| 5 | 692.137 | 205.167 | 897.303 | 69989.7 | 36750 | 106740 | 148500 | 0.2812 | 155000 | 0.3114 |   |
| 6 | 663.614 | 205.167 | 868.781 | 67764.9 | 36750 | 104515 | 148500 | 0.2962 | 155000 | 0.3257 |   |
| 7 | 640.417 | 205.167 | 845.584 | 65955.6 | 36750 | 102706 | 148500 | 0.3084 | 155000 | 0.3374 |   |
| 8 | 620.98 | 205.167 | 826.147 | 64439.4 | 36750 | 101189 | 148500 | 0.3186 | 155000 | 0.3472 |   |
| 9 | 604.325 | 205.167 | 809.492 | 63140.4 | 36750 | 99890.4 | 148500 | 0.3273 | 155000 | 0.3555 |   |
| 10 | 589.806 | 205.167 | 794.973 | 62007.9 | 36750 | 98757.9 | 148500 | 0.335 | 155000 | 0.3629 |   |
| 11 | 576.972 | 205.167 | 782.139 | 61006.8 | 36750 | 97756.8 | 148500 | 0.3417 | 155000 | 0.3693 |   |
| 12 | 565.5 | 205.167 | 770.667 | 60112 | 36750 | 96862 | 148500 | 0.3477 | 155000 | 0.3751 |   |
| Average | 693.324 | 205.167 | 898.491 | 70082.3 | 36750 | 106832 | 148500 | 0.2806 | 153917 | 0.3059 |   |
| Average cost per set, 12 sets |   |   |   |   |   | 106832 | \$ |   |   |   |   |
| Cost of 12 sets |   |   |   |   |   | 1,281,987.70 | \$ |   |   |   |   |
| Average hours per set |   |   |   |   |   | 898.491 | h |   |   |   |   |
| Margin at \$148,500 for all 12 |   |   |   |   |   | 0.2806 |   | Owners want 30% |   |   |   |
| Short of 30% over the 12 sets |   |   |   |   |   | 34587.7 | \$ |   |   |   |   |
| Margin without the bulkhead |   |   |   |   |   | 0.2883 |   | Leaving it off would not have fixed it |   |   |   |
| Average price that gives 30% |   |   |   |   |   | 152618 | \$ |   |   |   |   |
| Price for sets 3 to 12 that gives 30%, Upper Basin held |   |   |   |   |   | 153441 | \$ |   |   |   |   |
| Margin with sets 3 to 12 at the recommended price |   |   |   |   |   | 0.3059 |   |   |   |   |   |

… (3 more rows in the original file)

… (6 more sheets in the original file: Schedule, Budget, Lines data, Compartments data, 3400 reports data, 3400 fleet data)

## SDC-4000\_Design\_Criteria\_Model\_4000.docx

[Open the file](output/SDC-4000_Design_Criteria_Model_4000.docx) · Word document, 284 KB

Amphibious floats on the Dunmore D-6 with the Harker HK-6 kit. Page one is for Beverly Nguyen and Christian Watson.

**The design weight is 3,880 lb, not 4,000.** It carries Upper Basin's crew, rack and fuel for their longest leg, with the day reserve. The first airplane is planned for **May 20, 2027**, 6 working days before their contract starts. At 4,000 lb the hull needs the 8 in plug: the first airplane would slip to August 20, 2027 and the one-time cost would reach \$438,400.

| **What we are committing to**                        | **Number**                                                                                  |
|------------------------------------------------------|---------------------------------------------------------------------------------------------|
| Weight, take-off and landing, water and land         | **3,880 lb**                                                                                |
| Fuel aboard with four people, the rack and boat gear | **38.5 gal**, 2 h 15 min plus 30 min reserve                                                |
| Water landings the way they fly them                 | Flaps 20, touching down at no more than **55 KIAS**                                         |
| Any two compartments of a float flooded              | That float still has **1,940 lb** of buoyancy, half the airplane. Adds a bulkhead at sta 84 |
| Bottom panels                                        | Built for **11.5 psi** at the step. The rule asks 7.3                                       |
| New drop test of the main gear                       | **September 2026**. The 2017 test stops at about 3,740 lb                                   |
| One-time cost                                        | **\$377,400** of \$380,000. Only \$2,600 is left                                            |
| Average cost per set, first 12                       | **\$106,832**. At \$148,500 that is a 28.1% margin, not 30%                                 |

##### What Christian tells Upper Basin

- **No to 4,000 lb, and no to 3.5 hours of fuel.** The floats are good for 3,880 lb. The job they described fits: pilot, three crew, the 240 lb rack, 35 lb of gear and 38.5 gallons. They keep the fuel stop.

- **The date is May 20, 2027, with 6 working days to spare.** It depends on the FAA taking 28 and 20 working days for its two reviews. Give it as our plan, not a guarantee.

- **Yes to the way they land**, flaps 20 at 50 to 55 on the indicator, and we will show the floats in 18 inches of chop. 55 will be a limit in the flight manual supplement.

- **Corrosion and dents.** We are designing for three years and 1,800 hours with no repair to either. Our sealed wheel well joints are clean so far, but the oldest in salt water has only 448 hours. Do not offer it as a warranty. They must keep up the weekly fresh water rinse.

- **Price stays at \$148,500 for both sets.**

- **Ask Glenda Drummond now where the rack sits in the cabin.** We have no loading for it, and 3,880 lb only works if the center of gravity falls between F.S. 38.0 and 47.0.

##### What has to be settled

- **Christian and the owners, before July 2:** sell sets 3 to 12 at \$155,000. That brings the 12-set margin to 30.6%. Staying at \$148,500 falls \$34,600 short of 30%.

- **Peter, by July 1:** trim and heel with two compartments flooded. A quick check says some aft pairs may sink the stern (section 3). A second bulkhead like the first would take 8 working days and \$6,200. We have 6 and \$2,600.

- **Peter, by July 1:** whether the Harker report covers our water load at the float fittings (section 4).

- **Hold the call to Upper Basin** until both of Peter's answers are in. Either could change what Christian says.

#### 1. Basis and how to read this

The basis is 14 CFR part 23 through Amendment 23-62, as agreed with the FAA on June 4, 2026 and recorded in Margaret Meyer's memo of June 9. Loads are by the formulas in the rule. There are no special conditions, exemptions or equivalent safety findings.

Each criterion has one number, its source, and the way we show it. Loads and pressures are **limit** unless marked. Ultimate is 1.5 times limit (23.303). "Stress report" means analysis Margaret approves. Tests are T1 to T14 in section 8. The working is in SDC-4000_calculations.xlsx, with a sheet for each section.

The rule text was not in the project file. Sections and constants are quoted from knowledge of Amendment 23-62 and agree with LM-07 where LM-07 covers them. Margaret should check them against her copy before signature (open item 8).

|                          | **Name**       | **Signature** | **Date** |
|--------------------------|----------------|---------------|----------|
| Prepared by              |                |               |          |
| Approved, Chief Engineer | Beverly Nguyen |               |          |
| Reviewed, consultant DER | Margaret Meyer |               |          |

#### 2. Design weights, center of gravity and speeds

| **No.** | **Criterion**                                        | **Value**     | **Source**                   | **How we show it**                                        |
|---------|------------------------------------------------------|---------------|------------------------------|-----------------------------------------------------------|
| 2.1     | Design weight: take-off and landing, water and land  | **3,880 lb**  | 23.523(a), 23.473(a), 23.751 | Buoyancy, loads and drop test all at this weight. Placard |
| 2.2     | Installed weight of a set, most                      | **562 lb**    | Company requirement          | T11, weighed                                              |
| 2.3     | Fuel at 3,880 lb with the Upper Basin load, least    | **38.5 gal**  | Company requirement          | T11 and the loading in the flight manual supplement       |
| 2.4     | Forward center of gravity                            | **F.S. 38.0** | 23.523(b)                    | Loads at this limit. T12 stalls                           |
| 2.5     | Aft center of gravity                                | **F.S. 47.0** | 23.523(b)                    | Loads at this limit. T12                                  |
| 2.6     | Stall, flaps 40, idle, 3,880 lb                      | **39.6 KCAS** | 23.527(b)(3)                 | T12, no higher than 40.1                                  |
| 2.7     | Stall, flaps 20, idle, 3,880 lb                      | **44.6 KCAS** | 23.531, 23.533(b)            | T12, no higher than 45.1                                  |
| 2.8     | Touchdown on water, flaps 20, most. Equals 55.8 KCAS | **55 KIAS**   | Company requirement          | Limit in the flight manual supplement. T12                |

##### Why 3,880 lb

**The hull sets the top.** Rev C has 62.1 cu ft moulded in each float. The wheel well (8,986 cu in) and nose trunk (1,555 cu in) are open to the lake and hold up nothing. That leaves 56.0 cu ft, or 3,494 lb. 23.751(a)(1) wants 180% of half the airplane in each float, so the most the airplane can weigh is 2 × 3,494 / 1.8 = **3,882 lb**. Counting the open spaces would give 4,306 lb, which is how 4,000 looked possible.

**The job sets the bottom.** The bare airplane is 2,168 − 121 = 2,047 lb. Floats with the extra bulkhead are 554.6 lb, crew, rack and gear 1,035 lb, and 38.5 gal of fuel 231 lb. That is 3,868 lb. With the floats at the 562 lb limit and the airplane 5 lb heavy it is 3,880.

**There is no slack in this.** The hull has 0.04 cu ft to spare, and the float weight can grow 7.4 lb (1.3%); past sets came within 1.5%. Every pound over 562 comes out of fuel. One margin is real but not claimed: the skin itself displaces 0.54 cu ft per float, because moulded volume stops at its inside face. That also covers warm lake water, which is a little lighter than 62.4 lb/cu ft.

|                          | **3,740 lb**    | **3,880 lb (chosen)**   | **4,000 lb**                   |
|--------------------------|-----------------|-------------------------|--------------------------------|
| Fuel with their load     | 17.2 gal, 1.2 h | **40.6 gal, 2.9 h**     | 56.9 gal, 4.1 h                |
| 2 h 15 min plus reserve? | No              | **Yes**                 | Yes                            |
| Changes needed           | Bulkhead        | **Bulkhead, drop test** | Bulkhead, drop test, 8 in plug |
| One-time cost            | \$362,600       | **\$377,400**           | \$438,400                      |
| First airplane           | May 20, 2027    | **May 20, 2027**        | Aug 20, 2027                   |

##### Why these speeds

We used the March 2026 runs at idle and a slow entry. Left out: runs 7 and 20 were entered at about 3 kt/s and read low, and all 65% power runs, which have slipstream, which 23.527(b)(3) excludes. The rest were changed from KIAS to KCAS with the HK-6 table and scaled to 3,880 lb by the square root of weight. Forward center of gravity gives the highest stall and is used. Runs near 3,760 and 3,450 lb come out within 0.5 kt of each other, so the scaling holds. The airspeed error matters: 34 KIAS is 38.9 KCAS.

The runs were flown on wheels. They still hold because Harker's 2019 tests found straight floats moved the stall by less than 0.5 kt. Our flight test must confirm it, and criterion 4.7 holds a 3% margin to cover that half knot.

#### 3. Buoyancy and flooding

| **No.** | **Criterion**                                                      | **Value**          | **Source**            | **How we show it**                                 |
|---------|--------------------------------------------------------------------|--------------------|-----------------------|----------------------------------------------------|
| 3.1     | Net buoyant volume, each float, least                              | **55.97 cu ft**    | 23.751(a)(1)          | T1 and the Rev C surface model                     |
| 3.2     | Space open to the water, each float, most                          | **6.10 cu ft**     | Company requirement   | T1, filled with water and measured                 |
| 3.3     | Buoyancy left in a float with any two compartments flooded, least  | **1,940 lb**       | 23.751(a)(2)          | Workbook, all 21 pairs. Worst is 2 and 4: 2,065 lb |
| 3.4     | Floats upright with any two flooded, both center of gravity limits | **21 pairs of 21** | 23.751(a)(2)          | Trim and heel calculation, July 1 (open item 1)    |
| 3.5     | Watertight compartments, each float                                | **7**              | 23.751(b), at least 4 | Drawing. T1                                        |
| 3.6     | Leakage per compartment in 24 h afloat, most                       | **1 quart**        | Company requirement   | T13                                                |

**Rev C fails the flooding rule.** With compartments 3 and 4 open the float has 1,891 lb left and needs 1,940. A watertight bulkhead at station 84 splits compartment 3 into 6.6 and 6.8 cu ft. The worst pair becomes 2 and 4, with 2,065 lb, 6.5% over. It costs \$6,200 once, \$1,150 a set, 4.6 lb and 8 working days. We take it. The hatch moves aft.

**Size of compartments.** 23.751(b) wants at least four of about equal volume and gives no tolerance. Compartments 1, 3A, 3B and 6 are 5.9, 6.6, 6.8 and 4.6 cu ft, all within 23% of their mean. The largest, compartment 4, is 22% of the total.

**What buoyancy alone does not prove.** The rule also says "without capsizing". As the flooded side sinks, the center of gravity moves over it and it must carry more than half. With the pair 2 and 4 awash, the float needs about 2,043 lb and has 2,065. A quick strip calculation, with the height of the center of gravity assumed, found no floating position for pairs 2+4, 4+5, 4+6 and 5+6, and trouble with more at aft center of gravity. It takes no credit for the fuselage or struts. It is too rough to design from but too plain to leave out. Peter replaces it by July 1, before signature. If it stands, the remedies are another bulkhead, for which we have neither the days nor the money, or a tighter aft limit.

#### 4. Water loads, landing and take-off

| **No.** | **Criterion**                                          | **Value**    | **Source**                           | **How we show it**                          |
|---------|--------------------------------------------------------|--------------|--------------------------------------|---------------------------------------------|
| 4.1     | Step landing, water reaction load factor               | **2.76**     | 23.527(a)(1), 23.525(c)              | Stress report. T2                           |
|         | load on each float, through the center of gravity      | **5,354 lb** | 23.529(a)(1)                         |                                             |
| 4.2     | Bow landing factor, at sta 24.4                        | **1.28**     | 23.527(a)(2)                         | Stress report. T3                           |
|         | load on each float                                     | **2,483 lb** | 23.529(a)(2)                         |                                             |
| 4.3     | Stern landing factor, at sta 218.9                     | **1.46**     | 23.527(a)(2)                         | Stress report. T3                           |
|         | load on each float                                     | **2,832 lb** | 23.529(a)(3)                         |                                             |
| 4.4     | Unsymmetrical landing: up load at the step, each float | **4,016 lb** | 23.529(c)                            | Stress report. T4                           |
| 4.5     | Unsymmetrical landing: side load, one float, inboard   | **773 lb**   | 23.529(c)                            | Stress report. T4                           |
| 4.6     | Take-off, inertia factor down, no wing lift            | **0.92**     | 23.531                               | Stress report, wing and float attachment    |
| 4.7     | Margin held on every part sized by 4.1 to 4.6, least   | **3%**       | Company requirement                  | Stress report. T2 to T4 loads are raised 3% |
| 4.8     | Wave height shown to be safe                           | **18 in**    | 23.237                               | T12. Top of Upper Basin's range             |
| 4.9     | Crosswind shown to be safe, 90 degrees                 | **10 kt**    | 23.233(a), at least 0.2 V_(S0) = 7.9 | T12                                         |
| 4.10    | Propeller clearance to the water, least                | **18 in**    | 23.925(b)                            | T14                                         |
| 4.11    | Propeller clearance to the ground, least               | **7 in**     | 23.925(a)                            | T14                                         |

Wing lift is two-thirds of the weight in every landing case (23.525(d)). Loads act at the keel, square to the keel line.

##### Working for the step factor

LM-07 gives the formula but not three conditions that go with it.

- **W is half the airplane.** 23.525(c) treats each float as a hull with half the weight, 1,940 lb. Using 3,880 would give 1.73, which is wrong.

- **There is a floor.** At flaps 40: 0.012 × 39.6² / (tan^(2/3) 30° × 1,940^(1/3)) = 18.82 / 8.65 = 2.18. 23.527(b)(2) does not allow a step factor under **2.33**, so C1 rises to 0.0128.

- **V_(S0) is the stall at the flaps used for landing.** The flight manual says 40. Upper Basin lands at 20 and will go on doing so. At flaps 20: 0.012 × 44.6² / 8.65 = **2.76**. That is larger than 2.33, and it is the number we design to.

Their touchdown is 1.25 times the flaps 20 stall. The 3400 fleet touches down at about the same ratio to its landing stall (60 / 48 = 1.25), and its service file shows no strut, keel or fitting damage except from things struck. At flaps 40 the ratio would be 1.41, beyond what the 3400 shows on usual landings. The larger load should not add weight: our estimate comes from 3400 parts, built for 12,970 lb at the step, against 10,710 here.

**One check is still needed on the airplane side.** Harker shows the fittings good at 4,000 lb, which, if worked to the same rule, means at least 2.33 × 4,000 = 9,320 lb of water load. At 2.33 we would be at 9,040 lb, inside that. At 2.76 we are at 10,709 lb, 15% over it. Peter reads HS-61 for the load it used (open item 2).

##### Bow and stern

Factor = 0.012 × 44.6² / (tan^(2/3) β × 1,940^(1/3)) × K1 / (1 + r_(x)²)^(2/3). Here r_(x) is the distance from the center of gravity to the load, over the radius of gyration. K1 and deadrise are read on straight lines between frames.

|                                                | **Station** | **Deadrise** | **K1** | **r_(x)** | **Load factor** |
|------------------------------------------------|-------------|--------------|--------|-----------|-----------------|
| Bow, forward center of gravity (float sta 109) | 24.4        | 39.2°        | 1.202  | 1.403     | **1.28**        |
| Stern, aft center of gravity (float sta 118)   | 218.9       | 20.3°        | 0.961  | 1.673     | **1.46**        |

Float station is fuselage station plus 71. The radius of gyration is 60.3 in, from 3,140 slug-ft² at 4,000 lb, and does not change with weight. The cut of K1 to 0.8 in 23.527(c) is for the airplane side only and is not taken. Lighter weights give smaller loads, so 3,880 lb governs.

#### 5. Bottom pressures

The design local pressure is the rule formula with the touchdown speed, **55.8 KCAS**, in place of the stall. This is a company requirement, 1.57 times the rule. Pressures for frames, keel and chine follow 23.533(c) with C1 V² as in criterion 4.1. All are limit, psi.

| **Float sta** | **Deadrise, deg** | **K2** | **Rule, keel** | **5.1 Design, keel** | **5.2 Design, start of flare** | **5.3 Design, chine** | **5.4 Frames, keel, chine** |
|---------------|-------------------|--------|----------------|----------------------|--------------------------------|-----------------------|-----------------------------|
| 0             | 50.0              | 1.15   | 4.1            | **6.4**              | **5.0**                        | **4.8**               | **1.80**                    |
| 12            | 44.0              | 1.14   | 5.0            | **7.8**              | **6.2**                        | **5.9**               | **2.20**                    |
| 30            | 37.0              | 1.11   | 6.2            | **9.8**              | **7.7**                        | **7.3**               | **2.74**                    |
| 48            | 33.0              | 1.09   | 7.1            | **11.1**             | **8.8**                        | **8.4**               | **3.12**                    |
| 66            | 31.0              | 1.07   | 7.5            | **11.8**             | **9.3**                        | **8.9**               | **3.32**                    |
| 84            | 30.0              | 1.05   | 7.7            | **12.1**             | **9.5**                        | **9.1**               | **3.39**                    |
| 102           | 30.0              | 1.02   | 7.5            | **11.7**             | **9.2**                        | **8.8**               | **3.29**                    |
| 122 fwd       | 30.0              | 1.00   | 7.3            | **11.5**             | **9.0**                        | **8.6**               | **3.22**                    |
| 122 aft       | 26.0              | 0.60   | 5.2            | **8.2**              | **6.4**                        | **6.1**               | **2.29**                    |
| 144           | 25.0              | 0.63   | 5.7            | **9.0**              | **7.1**                        | **6.7**               | **2.52**                    |
| 166           | 24.0              | 0.66   | 6.3            | **9.8**              | **7.7**                        | **7.4**               | **2.76**                    |
| 188           | 22.5              | 0.69   | 7.1            | **11.0**             | **8.7**                        | **8.3**               | **3.10**                    |
| 210           | 21.0              | 0.72   | 7.9            | **12.4**             | **9.8**                        | **9.3**               | **3.49**                    |
| 236           | 19.0              | 0.75   | 9.2            | **14.4**             | **11.4**                       | **10.9**              | **4.05**                    |

| **No.** | **Applies to**                                                                                                        | **Source**                                     | **How we show it**                                                       |
|---------|-----------------------------------------------------------------------------------------------------------------------|------------------------------------------------|--------------------------------------------------------------------------|
| 5.1–5.3 | Bottom skin, stringers and their attachments. Straight line between keel, start of flare (85% of half-beam) and chine | Company requirement, over 23.533(b)(1) and (2) | T5 at the two worst bays. Stress report elsewhere. T12 after 50 landings |
| 5.4     | Frames, keel, keelson, chines. Uniform over the whole bottom at once. Also with half on one side                      | 23.533(c)(1), (2), (3)                         | Stress report. T2                                                        |

**Working, keel at the step.** Rule: 0.00213 × 1.00 × 44.6² / tan 30° = 7.3 psi. Design: 0.00213 × 1.00 × 55.8² / tan 30° = 11.5 psi. The chine uses 0.0016 in place of 0.00213. At the start of flare the pressure is the keel value less 0.25 × 85%. The deadrise is the keel angle, since the bottom is straight to 85%. Measured keel to chine, it is 28.2° at the step, and the rule pressure at the chine would be about 8% higher. The design pressure is well above either.

**Why the rule number is not enough.** The 3400 met its rule pressure, 13.3 psi, and still had 18 reports of bottom panels pushed in with nothing struck. All came from sets that touch down at 59 KCAS or more. At 60 KCAS the same formula gives 16.4 psi, above the 13.3 the bottom was designed to. The 7 sets that usually touch down at 53 or less (12.8 psi) have made 22,813 water landings with none.

(picture: Scatter of bottom panel reports per thousand landings against usual touchdown speed)

Figure 1. The 3400 bottom is hurt by touchdown speed. Source: 3400 service file and fleet list, May 2026.

**Skin: 0.032 in 6061-T6 stays.** The 3400 panel (0.032 in, stringers 4.0 in apart) is good for 13.3 psi, and our worst forebody frame is 12.1 at station 84. Aft of station 210 the pressure climbs to 14.4, so the stringers close up to 3.5 in there. The 13.3 psi reaches the bottom at about 59 KCAS, 3 kt above the limit.

**0.025 in is refused.** It would pass the rule and save 9 lb, but it is good for no more than 10.4 psi. **0.040 in is not needed.** The 3400 went to it because its crews land faster on a flatter bottom, 25° against 30°. Here it would spend 6.5 of the 7.4 lb we have.

(picture: Line chart of design and rule keel pressure by float station with skin capacity)

Figure 2. Local pressure at the keel against what the skin will take. The break is the step.

#### 6. Ground loads and shock absorption

| **No.** | **Criterion**                                          | **Value**     | **Source**                        | **How we show it**                                       |
|---------|--------------------------------------------------------|---------------|-----------------------------------|----------------------------------------------------------|
| 6.1     | Limit sink speed                                       | **8.63 ft/s** | 23.473(d)                         | T6                                                       |
| 6.2     | Inertia load factor at the center of gravity           | **3.00**      | 23.473(d), (g)                    | T6, not exceeded                                         |
| 6.3     | Vertical ground load, each main leg                    | **4,527 lb**  | 23.473(e), 23.479, 23.481, 23.483 | Stress report. T6                                        |
| 6.4     | Drag with it, each main leg, least                     | **1,132 lb**  | 23.479                            | Stress report                                            |
| 6.5     | Side load, inboard, on one main leg                    | **1,940 lb**  | 23.485                            | Stress report, with 2,580 lb vertical                    |
| 6.6     | Side load, outboard, on the other leg at the same time | **1,280 lb**  | 23.485                            | As 6.5                                                   |
| 6.7     | Braked roll drag, each main leg                        | **2,064 lb**  | 23.493                            | Stress report, with 2,580 lb vertical                    |
| 6.8     | Share on one wheel of a main pair                      | **60%**       | 23.511(b)                         | Stress report                                            |
| 6.9     | Limit free drop, main leg                              | **13.9 in**   | 23.725(a)                         | T6                                                       |
| 6.10    | Reserve free drop, main leg                            | **20.0 in**   | 23.727(a), 23.723(b)              | T7                                                       |
| 6.11    | Static weight on the leg for both drops                | **1,940 lb**  | 23.725(b)                         | T6, T7                                                   |
| 6.12    | Nose wheel vertical load, each                         | **1,040 lb**  | 23.499                            | Stress report. Drag 0.8 aft, 0.4 forward, side 0.7 of it |
| 6.13    | Nose unit weight for shock absorption                  | **870 lb**    | 23.725(b), 23.723                 | 3400 nose gear record, or a drop (open item 4)           |

##### The 2017 drop test does not cover this airplane

Gary is right that the drop height comes down, from 15.6 to 13.9 in, since 3.6 × √(3,880 / 262) = 13.85. But each leg now carries 1,940 lb instead of 1,675. What counts is the energy into the leg, W(h + d/3), with the travel d kept at the 10.0 in of 2017.

| **Energy into one leg, in-lb** | **2017 test** | **Needed at 3,880 lb** | **Short by** | **Covers up to** |
|--------------------------------|---------------|------------------------|--------------|------------------|
| Limit drop                     | 31,718        | 33,343                 | 5.1%         | 3,744 lb         |
| Reserve drop                   | 37,696        | 38,702                 | 2.7%         | 3,812 lb         |

23.723(a) lets us go up in weight by analysis from tests on the same gear, but this would run past the energy tested, on a leg that bent 0.11 in on the reserve drop. We spend the \$14,800 and drop it again. It runs September 8 to October 12, when the lab has room, and holds nothing up.

**Load factor.** In 2017 the leg peaked at 2.53 × 1,675 = 4,238 lb. If it used no more travel now, the new energy would give 2.96. It should use more, and give less. We select 3.00, so the ground reaction is 3.00 − 0.667 = 2.33. Both are above the least allowed in 23.473(g), 2.67 and 2.0.

**The risk.** 4,527 lb is 7% more than the leg has been shown to take without set. If it bends on the limit drop, the cure is a stiffer leg or a new oleo charge, and we would know by October 12. Dropping the weight is no cure, as 3,740 lb leaves 17 gallons.

**What does carry over.** Brakes: at 3,880 lb and a 39.6 KCAS stall each main brake takes 67,400 ft-lb, against 85,500 on the 3400 (23.735). Static load on each main tire is 970 lb; the stress report shows the tire rating against it (23.733). The nose figures use wheel positions read off a print that is not to scale. Gary confirms them by July 24.

#### 7. Materials, corrosion protection and equipment

Of 53 reports on the 3400, 41 are three faults that keep coming back: bottom panels (18, section 5), wheel well corrosion (12) and flooded gear switches (11).

| **No.** | **Criterion**                                                                                             | **Value**                   | **Source**                                     | **How we show it**                                          |
|---------|-----------------------------------------------------------------------------------------------------------|-----------------------------|------------------------------------------------|-------------------------------------------------------------|
| 7.1     | Bottom skin, 6061-T6                                                                                      | **0.032 in**                | Company requirement                            | Drawing. T5                                                 |
| 7.2     | Stringer spacing forward of sta 210, most                                                                 | **4.0 in**                  | Company requirement                            | Drawing. T5                                                 |
| 7.3     | Stringer spacing aft of sta 210, most                                                                     | **3.5 in**                  | Company requirement                            | Drawing. T5                                                 |
| 7.4     | Strength values used for single load paths                                                                | **99% with 95% confidence** | 23.613(b)(1)                                   | MMPDS A-basis, stress report                                |
| 7.5     | Fitting factor                                                                                            | **1.15**                    | 23.625(a)                                      | Stress report                                               |
| 7.6     | Casting factor, retract bellcrank 34-655 (A356-T6), with every part inspected by eye, X-ray and penetrant | **1.50**                    | 23.621(c)                                      | Stress report, inspection records                           |
| 7.7     | Faying surfaces and steel fasteners put together with wet sealant, wheel well and below the chine         | **100%**                    | 23.609(a)                                      | Drawing note, shop inspection, T9                           |
| 7.8     | Bare steel touching aluminum                                                                              | **0 places**                | 23.609(a)                                      | Cadmium plate called out on drawings. Conformity inspection |
| 7.9     | Service with no corrosion repair to structure, three years at 600 h                                       | **1,800 h**                 | Company requirement                            | T9. Inspection every 100 h on the first customer airplane   |
| 7.10    | Gear position switch and connector, depth of salt water                                                   | **36 in**                   | 23.1301, 23.1309. Depth is company requirement | T8                                                          |
| 7.11    | Same, time under water                                                                                    | **120 h**                   | 23.1301, 23.1309. Time is company requirement  | T8                                                          |
| 7.12    | Gear position shown to the pilot, switches per set                                                        | **8**                       | 23.729(e)                                      | T10                                                         |
| 7.13    | Gear lowered with the pump dead                                                                           | **5 of 5 tries**            | 23.729(c)                                      | T10, hand pump                                              |

**Corrosion.** All 7 sets built with dry joints and flown from salt or brackish water had wheel well corrosion, the first at 204 hours. No dry set in fresh water did. Upper Basin makes half its landings in the lagoon. Joints have been sealed since set 16, and the 6 sealed sets in salt or brackish water are clean. That is good evidence but young: the most any has flown is 448 hours. T9 therefore runs sealed joints beside dry ones until the dry ones look like the 3400.

**Switches.** P/N 34-712 is qualified to DO-160G Section 10 category R. That is a spray test. Ours sits under water all night on a mooring, and DO-160G Section 10 has no category for that. It is replaced by a switch sealed for immersion. 36 in is deeper than the whole float (32 in at the bow), and 120 hours is five nights afloat without a break. Eight per set.

**The bellcrank** is treated as a critical casting. If one main wheel stays down, the airplane turns over on the water. At 1.50 with full inspection the rule does not ask for static tests of three samples.

#### 8. Tests and what counts as a pass

T1 to T5 are on one static test float, January 12 to February 1, 2027. T2 to T4 loads include the 3% of criterion 4.7.

| **Test**                                   | **What is done**                                                                                                                                                   | **Pass**                                                                                                                           | **For**                        |
|--------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|--------------------------------|
| **T1 Volume and leaks**                    | Fill wheel well and nose trunk with water and measure. Check the hull against Rev C lines. Fill each compartment in turn for 1 h                                   | Open space no more than 6.10 cu ft. Net volume at least 55.97 cu ft. No leak seen                                                  | 23.751                         |
| **T2 Step landing**                        | 5,515 lb limit, 8,273 ultimate                                                                                                                                     | Limit: every gauge returns to within 5% of its limit reading, no buckle left. Ultimate: holds 3 seconds                            | 23.305, 23.307, 23.529         |
| **T3 Bow, stern**                          | Bow 2,558 limit, 3,837 ultimate. Stern 2,917 and 4,376 lb                                                                                                          | As T2                                                                                                                              | As T2                          |
| **T4 Unsymmetrical**                       | Up 4,136 with side 796 limit. 6,204 with 1,194 ultimate, lb                                                                                                        | As T2                                                                                                                              | As T2                          |
| **T5 Bottom panels**                       | Pressure bag. Sta 84–102 at 12.1 psi limit, 18.1 ultimate. Sta 210–236 at 14.5 and 21.7                                                                            | Limit: set no more than 0.010 in between stringers. Ultimate: 3 seconds, no tear                                                   | 23.305, 5.1                    |
| **T6 Limit drop, main leg**                | 13.9 in, 1,940 lb static, lift two-thirds, wheels spun up, concrete. Three drops. Dropped weight from the measured travel, starting at 1,383 lb                    | Inertia factor no more than 3.00. Travel no more than 12.6 in. No permanent set                                                    | 23.723(a), 23.725              |
| **T7 Reserve drop, main leg**              | 20.0 in, lift equal to weight, starting at 1,220 lb. One drop                                                                                                      | Does not fail. It may bend                                                                                                         | 23.723(b), 23.727              |
| **T8 Switch**                              | Three switches with connectors, powered at 28 V, under 36 in of 3.5% salt water for 120 h. Then 100 operations each                                                | Right signal every time. Dry inside when opened                                                                                    | 7.10, 7.11                     |
| **T9 Joints**                              | Six sealed and six dry joints, 6061 with plated steel bolts, dipped in and out of 3.5% salt water for 1,000 h, then opened. Run on if the dry ones show no pitting | Dry joints pitted. Sealed joints: no pitting of the aluminum                                                                       | 7.7, 7.9                       |
| **T10 Gear operation**                     | On jacks, 10 cycles on the power pack, 5 extensions on the hand pump                                                                                               | Locks and shows correctly every time                                                                                               | 23.729(d)                      |
| **T11 Weighing**                           | Every set. Airplane s/n 0114 with the flight set                                                                                                                   | Set no more than 562 lb                                                                                                            | 2.2                            |
| **T12 Water trials, then FAA flight test** | 3,880 lb, both center of gravity limits: stalls, handling, porpoising, spray, crosswind, waves. Include 50 landings at 50 to 55 KIAS, flaps 20, some in 18 in chop | Stall no higher than 40.1 and 45.1 KCAS. No uncontrollable porpoising. No spray damage. Bottom set no more than 0.010 in afterward | 23.231, 23.233, 23.237, 23.239 |
| **T13 Mooring**                            | 24 h afloat at 3,880 lb                                                                                                                                            | No more than 1 quart in any compartment. Switches right                                                                            | 3.6, 7.10                      |
| **T14 Propeller clearance**                | Measured at 3,880 lb, worst center of gravity, afloat and on wheels                                                                                                | 18 in to water, 7 in to ground                                                                                                     | 23.925                         |

The 0.010 in pass mark is a tenth of the shallowest dent in the 3400 file. T8 and T9 are run in our own shop from July, as engineering labor. Only \$2,600 is left for samples and salt tanks. Test plans for T2 to T7 and T12 go to the FAA, and Margaret's approval of strength data follows her memo.

#### 9. Production cost and one-time cost

| **No.** | **Criterion**                         | **Value**     | **Source**                   | **How we show it**                                   |

… (the rest is in the original file)
