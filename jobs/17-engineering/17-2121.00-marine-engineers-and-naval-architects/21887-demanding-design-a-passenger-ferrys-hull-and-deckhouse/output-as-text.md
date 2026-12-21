# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## M31\_calculations.xlsx

[Open the file](output/M31_calculations.xlsx) · Excel workbook, 154 KB

**Sheet: Summary**

| M31 36-passenger ferry: structural design calculations |   |   |   |   |
|---|---|---|---|---|
| Hull designation M31, Pyramid Cove Ferry Company. Basis: RCM-DS-07 Rev F, PCF-SP-04 Rev 2, M31-GA-01 Rev B, TR-26-118. Frame 0 is the transom; x is forward. |   |   |   |   |
| Choice of hull |   |   |   |   |
|   | M31-A, 10 deg | M31-B, 15 deg | M31-C, 20 deg | Requirement |
| Average of 1/10 highest peaks, 1.0 ft sea, g | 0.9771 | 0.7691 | 0.6461 | At most 0.85 (3.2) |
| Drag at 22 knots with headwind, lb | 2912.44 | 3048.12 | 3309.21 | At most 3,200 lb, two motors at 85 percent (3.1) |
| Thrust margin, lb | 287.56 | 151.879 | -109.209 |   |
| Loaded height at the Owner's minimums, in | 158.128 | 161.571 | 163.388 | At most 162.0 (Cajon) |
| Result | Too rough | Chosen | Too slow, too high | Only B meets all three |
| Principal results |   |   |   |   |
|   | Value | Unit |   | Where |
| Full-load displacement | 22189.2 | lb |   | Weights |
| Longitudinal center of gravity | 189.819 | in |   | Weights |
| Welded structure, weight | 6782.24 | lb |   | Struct\_Wt |
| Welded structure, LCG forward of transom | 211.686 | in |   | Struct\_Wt |
| Welded structure, VCG above baseline | 40.3756 | in |   | Struct\_Wt |
| Draft at x = 187 in. | 22.0998 | in |   | Hydro |
| Trim, bow down positive | 0.2488 | deg |   | Hydro |
| Waterline length | 36.7432 | ft |   | Hydro |
| Design acceleration ncg | 2.1093 | g |   | Loads |
| Greatest bottom pressure on plating | 16.6925 | psi |   | Loads |
| Top of sole plate above baseline | 31 | in |   | Inputs |
| Sole above waterline, lowest point | 8.1837 | in |   | Trailer\_Height |
| Top of roof plate at centerline above baseline | 112.071 | in |   | House |
| Loaded height on trailer | 161.571 | in |   | Trailer\_Height |
| Clearance under 13 ft 6 in. | 0.4293 | in |   | Trailer\_Height |
| Loaded width with fendering | 140.946 | in |   | Trailer\_Height |
| Road weight | 13773.2 | lb |   | Weights |
| Checks failed | 0 |   |   | Checks |
| Assumptions to confirm |   |   |   |   |
| - Correlation allowance 0.0004 and air drag coefficient 0.80 are ordinary values, not measured. Tank\_Rt shows how far they can move before hull B misses 22 knots. |   |   |   |   |
| - Sole covering is taken as 1/8 in. thick. A thicker covering comes straight off the trailer clearance. |   |   |   |   |
| - Collision bulkhead limits (5 to 15 percent of length between perpendiculars) are written from working knowledge of 46 CFR 179.310; the rule was not in the folder. Check the text before the submittal is signed. Frame 12 is 12.9 percent aft. |   |   |   |   |
| - RCM-DS-07 gives no shear allowable; 0.60 Sy over root 3 is used. The 2 g road shock and the 31-in. outboard shaft drop are also assumed. |   |   |   |   |
| - Half the insulation and lining weight is counted on the roof for racking. |   |   |   |   |
| - The low floor at Frame 5 leaves room for the 180-gal tank (Hull sheet). The tank itself is by others. |   |   |   |   |

**Sheet: Checks**

| Register of checks |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Required and provided values are live links. "Use" is the fraction of capacity used. |   |   |   |   |   |   |   |
| Group | Check | Limit | Value | Unit | Use | Result | Reference |
| Hull choice | Hull B, 1/10 peaks in 1.0 ft sea | 0.85 | 0.7691 | g | 0.9049 | Pass | PCF-SP-04 3.2 |
| Hull choice | Hull B, thrust less drag at 22 knots | 0 | 151.879 | lb |   | Pass | PCF-SP-04 3.1 |
| Owner | Sole above full-load waterline, lowest point | 8 | 8.1837 | in | 0.9776 | Pass | PCF-SP-04 4.2 |
| Owner | Collision bulkhead, forward limit 5 percent | 418.873 | 384 | in | 0.9167 | Pass | 46 CFR 179.310 |
| Owner | Collision bulkhead, aft limit 15 percent | 374.781 | 384 | in | 0.976 | Pass | 46 CFR 179.310 |
| Trailer | Road weight | 26000 | 13773.2 | lb | 0.5297 | Pass | Cajon 26-2218 |
| Trailer | Longitudinal on bunk line | 0.8018 | 1.9512 | in3 | 0.4109 | Pass | Cajon letter; 2 g assumed |
| Trailer | Loaded height | 162 | 161.571 | in | 0.9974 | Pass | Cajon 26-2218 |
| Trailer | Loaded width with fendering | 144 | 140.946 | in | 0.9788 | Pass | Cajon 26-2218 |
| Hull | Bottom plating, worst bay | 0.2383 | 0.25 | in | 0.9533 | Pass | DS-07 s.6 |
| Hull | Bottom longitudinals, worst bay | 1.186 | 1.9512 | in3 | 0.6078 | Pass | DS-07 s.7 |
| Hull | Floors, bending at centerline, worst frame | 1 | 0.9126 |   | 0.9126 | Pass | DS-07 s.7 |
| Hull | Floors, bending at y = 40, worst frame | 1 | 0.8585 |   | 0.8585 | Pass | DS-07 s.7 |
| Hull | Floors, shear at chine end, worst frame | 1 | 0.9006 |   | 0.9006 | Pass | Assumed 0.6 Sy/root 3 |
| Hull | Bow ring frame, bottom | 4.674 | 9.0757 | in3 | 0.515 | Pass | DS-07 s.7 |
| Hull | Side plating, worst frame | 0.1862 | 0.188 | in | 0.9906 | Pass | DS-07 s.6 |
| Hull | Side longitudinals | 0.5652 | 0.892 | in3 | 0.6337 | Pass | DS-07 s.7 |
| Hull | Side frames | 1.4728 | 2.8241 | in3 | 0.5215 | Pass | DS-07 s.7 |
| Hull | Transom, plating | 0.188 | 0.25 | in | 0.752 | Pass | DS-07 s.5, 6, 9 |
| Hull | Transom, stiffeners | 0.2708 | 0.892 | in3 | 0.3036 | Pass | DS-07 s.7 |
| Hull | Bulkhead 2, plating | 0.188 | 0.188 | in | 1 | Pass | DS-07 s.5, 6, 9 |
| Hull | Bulkhead 2, stiffeners | 0.2731 | 0.892 | in3 | 0.3062 | Pass | DS-07 s.7 |
| Hull | Bulkheads 4 and 6, plating | 0.188 | 0.188 | in | 1 | Pass | DS-07 s.5, 6, 9 |
| Hull | Bulkheads 4 and 6, stiffeners | 0.1981 | 0.892 | in3 | 0.222 | Pass | DS-07 s.7 |
| Hull | Collision bulkhead 12, plating | 0.188 | 0.188 | in | 1 | Pass | DS-07 s.5, 6, 9 |
| Hull | Collision bulkhead 12, stiffeners | 0.4332 | 0.892 | in3 | 0.4857 | Pass | DS-07 s.7 |
| Hull | Bulkhead 11, below foredeck, plating | 0.188 | 0.188 | in | 1 | Pass | DS-07 s.5, 6, 9 |
| Hull | Bulkhead 11, below foredeck, stiffeners | 0.2591 | 0.892 | in3 | 0.2905 | Pass | DS-07 s.7 |
| Hull | Sole, plating | 0.125 | 0.125 | in | 1 | Pass | DS-07 s.5, 6, 9 |
| Hull | Sole, stiffeners | 0.1006 | 0.8334 | in3 | 0.1207 | Pass | DS-07 s.7 |
| Hull | Sole over fuel space, plating | 0.125 | 0.125 | in | 1 | Pass | DS-07 s.5, 6, 9 |
| Hull | Sole over fuel space, stiffeners | 0.6034 | 0.8334 | in3 | 0.7239 | Pass | DS-07 s.7 |
| Hull | Well deck, plating | 0.188 | 0.188 | in | 1 | Pass | DS-07 s.5, 6, 9 |
| Hull | Well deck, stiffeners | 0.1508 | 0.892 | in3 | 0.1691 | Pass | DS-07 s.7 |
| Hull | Foredeck, plating | 0.188 | 0.188 | in | 1 | Pass | DS-07 s.5, 6, 9 |
| Hull | Foredeck, stiffeners | 0.1077 | 0.892 | in3 | 0.1208 | Pass | DS-07 s.7 |
| Hull | Foredeck beam at Frame 13 | 1.0788 | 1.9024 | in3 | 0.5671 | Pass | DS-07 s.7 |
| Hull | Transom knees | 4.9067 | 17.8625 | in3 | 0.2747 | Pass | DS-07 s.8, loads assumed |
| Hull | Fuel tank envelope | 180 | 225.26 | gal | 0.7991 | Pass | Weights file |
| House | Roof plating | 0.1165 | 0.125 | in | 0.9321 | Pass | DS-07 s.6, 9 |
| House | Roof beams, strength | 1.3086 | 2.5252 | in3 | 0.5182 | Pass | DS-07 s.7 |
| House | Roof beams, deflection | 0.8596 | 0.7852 | in | 0.9134 | Pass | DS-07 s.7 |
| House | Window header | 0.6165 | 0.8445 | in3 | 0.7301 | Pass | DS-07 s.7 |
| House | House side plating | 0.125 | 0.125 | in | 1 | Pass | DS-07 s.6, 9 |
| House | House front plating | 0.188 | 0.188 | in | 1 | Pass | DS-07 s.6, 9 |
| House | House aft plating | 0.125 | 0.125 | in | 1 | Pass | DS-07 s.6, 9 |
| House | Window posts, side pressure | 1.1595 | 1.6979 | in3 | 0.6829 | Pass | DS-07 s.7 |
| House | Front mullions | 1.134 | 1.6979 | in3 | 0.6679 | Pass | DS-07 s.7 |
| House | Aft door posts | 1.2448 | 1.6979 | in3 | 0.7331 | Pass | DS-07 s.7 |
| House | Aft end stiffeners | 0.3682 | 1.3743 | in3 | 0.2679 | Pass | DS-07 s.7 |
| House | A/C carlings | 0.0513 | 0.3317 | in3 | 0.1547 | Pass | DS-07 s.8 |
| House | Window posts, racking | 1.1824 | 1.6979 | in3 | 0.6964 | Pass | DS-07 s.10 |
| House | Side frame under post, racking | 1.2068 | 2.8241 | in3 | 0.4273 | Pass | DS-07 s.10 |
| Material | Least stock left on any item | 0 | 3 | pieces |   | Pass | Stock list 5 Oct 2026 |
| All | Number of failed checks |   | 0 |   |   |   |   |

**Sheet: Inputs**

| Inputs and constants |   |   |   |
|---|---|---|---|
| Blue = typed input with its source. Black = formula. Green = link to another sheet. Units are inches, pounds and psi unless stated. |   |   |   |
| Quantity | Value | Unit | Source |
| Model scale ratio | 8 |   | TR-26-118, section 2 |
| Tank water density | 998.6 | kg/m3 | TR-26-118, section 4 |
| Tank kinematic viscosity | 0 | m2/s | TR-26-118, section 4 |
| Fresh water density at 70 F | 997.97 | kg/m3 | Standard fresh-water property |
| Kinematic viscosity at 70 F | 0 | m2/s | Standard fresh-water property |
| Fresh water at 70 F | 62.3013 | lb/cu ft | Converted |
| Correlation allowance Ca | 0.0004 |   | Assumed: usual value for a small boat with a painted bottom |
| Air density at 70 F | 0.0023 | slug/cu ft | Standard air |
| Air drag coefficient, hull above water and house | 0.8 |   | Assumed: bluff house with square front. Sensitivity is on Tank\_Rt |
| Service speed | 22 | knots | PCF-SP-04, 3.1 |
| Headwind | 10 | knots | PCF-SP-04, 3.1 |
| Owner limits |   |   |   |
| Average of 1/10 highest peaks, 1.0 ft sea | 0.85 | g, max | PCF-SP-04, 3.2 |
| Sole above waterline, shall | 8 | in | PCF-SP-04, 4.2 |
| Sole above waterline, should | 10 | in | PCF-SP-04, 4.2 |
| Aisle headroom, shall | 78 | in | PCF-SP-04, 4.3 |
| Aisle headroom, should | 81 | in | PCF-SP-04, 4.3 |
| Lining thickness | 0.25 | in | PCF-SP-04, 4.3 |
| Window sill above sole | 30 | in | PCF-SP-04, 4.4 |
| Window clear height | 36 | in | PCF-SP-04, 4.4 |
| Window clear width | 60 | in | PCF-SP-04, 4.4 |
| Air conditioner height | 11.5 | in | PCF-SP-04, 4.5 |
| Air conditioner pad | 1 | in | PCF-SP-04, 4.5 |
| Air conditioner weight, each | 98 | lb | PCF-SP-04, 4.5 |
| Carrier limits |   |   |   |
| Loaded height limit | 162 | in | Cajon Heavy Haul quotation 26-2218 |
| Loaded width limit | 144 | in | Cajon Heavy Haul quotation 26-2218 |
| Keel above road | 37 | in | Cajon Heavy Haul quotation 26-2218 |
| Bunk centerline off boat centerline | 30 | in | Cajon Heavy Haul quotation 26-2218 |
| Bunk width | 6 | in | Cajon Heavy Haul quotation 26-2218 |
| Bunk aft end | 24 | in fwd of transom | Cajon Heavy Haul quotation 26-2218 |
| Bunk forward end | 330 | in fwd of transom | Cajon Heavy Haul quotation 26-2218 |
| Maximum boat weight | 26000 | lb | Cajon Heavy Haul quotation 26-2218 |
| Principal choices made in this design |   |   |   |
| Frame spacing | 32 | in | Puts a frame under every window post and at every bulkhead on M31-GA-01 |
| Bottom longitudinal spacing, horizontal | 10 | in | Puts a longitudinal on each trailer bunk centerline, 30 in. off |
| Greatest longitudinal spacing on the plate, bow | 10.9 | in | Longitudinals gathered in forward of Frame 11 |
| Top of sole plate above baseline | 31 | in | Set from the draft below plus 8 in.; checked on Trailer\_Height |
| Sole covering allowance | 0.125 | in | Assumed: covering is in the weights file, thickness is not given |
| Roof beam depth | 2.5 | in | Two EX-L-250-25 back to back |
| Roof camber at centerline | 1.5 | in | Drainage |
| Roof plate | 0.125 | in | Minimum, RCM-DS-07 section 9 |
| Sheer height, transom to Frame 7-1/2 | 57 | in | 3 in. below the model sheer so that the gunwale clears the window sills; the topsides above 28.3 in. are free (TR-26-118, section 2) |
| House side inboard of sheer at each post | 1 | in | Flat window panes between posts stay inside the curved sheer |
| House side lean, gunwale to eave | 2 | in | As M31-GA-01 section |
| Well deck height above baseline | 26.5 | in | 4 in. below the 30-1/2 in. motor mounting height, drains aft |
| As-welded yield, 10-in. gauge (RCM-PQR-31) |   |   |   |
| Coupon | 10-in. yield, ksi | Alloy | Note |
| T-1 | 19.7 | 5086 |   |
| T-2 | 19.4 | 5086 |   |
| T-3 | 20.1 | 5086 |   |
| T-4 | 20.2 | 5086 |   |
| T-5 | 19.6 | 5086 |   |
| T-6 | 19.9 | 5086 |   |
| T-7 | 20.4 | 6061 |   |
| T-8 | 19.8 | 6061 |   |
| T-9 | 20.6 | 6061 |   |

… (17 more rows in the original file)

**Sheet: Tank\_Rt**

| Choice of hull 1: resistance and thrust at full load |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Model resistance is expanded with the ITTC 1957 friction line: residuary coefficient carried over, friction recalculated at full size in 70 F fresh water, plus Ca. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Raw runs are copied from TR-26-118\_data.xlsx. The supplier thrust already has lower-unit drag deducted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| At 22 knots, full load of this design |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hull |   | R at 18.60 kg | R at 21.26 kg | Full displ. lb | Bare hull lb | Air drag lb | Total drag lb | Thrust at 85% lb | Margin lb | Margin % | Meets 3.1 | Drag against B |   |   |   |
| M31-A |   | 2501.47 | 2942.61 | 22189.2 | 2678.98 | 233.462 | 2912.44 | 3200 | 287.56 | 0.0899 | Yes | -0.0445 |   |   |   |
| M31-B |   | 2627.2 | 3093.07 | 22189.2 | 2814.66 | 233.462 | 3048.12 | 3200 | 151.879 | 0.0475 | Yes | 0 |   |   |   |
| M31-C |   | 2871.39 | 3379.25 | 22189.2 | 3075.75 | 233.462 | 3309.21 | 3200 | -109.209 | -0.0341 | NO | 0.0857 |   |   |   |
| Air drag at 22 knots into a 10-knot headwind |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hull above waterline, frontal |   |   |   |   |   | 32.7058 | sq ft | Greatest sheer beam times freeboard |   |   |   |   |   |   |   |
| House frontal |   |   |   |   |   | 50.0785 | sq ft |   |   |   |   |   |   |   |   |
| Air conditioner frontal |   |   |   |   |   | 3.125 | sq ft | One hidden behind the other |   |   |   |   |   |   |   |
| Air speed |   |   |   |   |   | 54.0099 | ft/s |   |   |   |   |   |   |   |   |
| Air drag |   |   |   |   |   | 233.462 | lb |   |   |   |   |   |   |   |   |
| Drag coefficient at which hull B just meets 3.1 |   |   |   |   |   | 1.3204 |   | Sensitivity |   |   |   |   |   |   |   |
| Displacement at which hull B just meets 3.1 |   |   |   |   |   | 23167.5 | lb | Growth allowance = this less the full load |   |   |   |   |   |   |   |
| Margin of hull C with no correlation allowance |   |   |   |   |   | 48.1568 | lb | With Ca = 0 hull C would just make 22 knots, but it is still too high for the road |   |   |   |   |   |   |   |
| Thrust per motor (supplier) and hull B drag over the speed range, calm water, 10-knot headwind |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Speed kn |   | 85% MCR lb | Full throttle lb | B bare hull lb | Air drag lb | Total lb | 2 x 85% lb | Margin lb |   |   |   |   |   |   |   |
| 10 |   | 2460 | 2890 | 1567.81 | 91.1962 | 1659 | 4920 | 3261 |   |   |   |   |   |   |   |
| 12 |   | 2290 | 2700 | 1797.27 | 110.347 | 1907.61 | 4580 | 2672.39 |   |   |   |   |   |   |   |
| 14 |   | 2130 | 2515 | 2042.5 | 131.322 | 2173.82 | 4260 | 2086.18 |   |   |   |   |   |   |   |
| 16 |   | 1985 | 2340 | 2292.29 | 154.122 | 2446.41 | 3970 | 1523.59 |   |   |   |   |   |   |   |
| 18 |   | 1850 | 2180 | 2512.67 | 178.745 | 2691.41 | 3700 | 1008.59 |   |   |   |   |   |   |   |
| 20 |   | 1720 | 2030 | 2681.01 | 205.191 | 2886.2 | 3440 | 553.795 |   |   |   |   |   |   |   |
| 22 |   | 1600 | 1885 | 2814.66 | 233.462 | 3048.12 | 3200 | 151.879 |   |   |   |   |   |   |   |
| 24 |   | 1485 | 1750 | 2896.47 | 263.557 | 3160.02 | 2970 | -190.025 |   |   |   |   |   |   |   |
| 26 |   | 1375 | 1620 | 2959.44 | 295.476 | 3254.92 | 2750 | -504.92 |   |   |   |   |   |   |   |
| All calm-water runs, expanded to full size |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Model | Displ. kg | Speed m/s | Rt N | Wetted m2 | Wetted len. m | Full speed kn | Full displ. lb | Rn model | Cf model | Ct model | Cr | Rn full | Cf full | Ct full |
| 101 | M31-A | 18.6 | 1.819 | 13.39 | 0.6126 | 1.591 | 10.0009 | 20981.8 | 2,748,365.62 | 0.0038 | 0.0132 | 0.0094 | 67,025,998.96 | 0.0022 | 0.012 |
| 102 | M31-A | 18.6 | 2.183 | 15.48 | 0.5792 | 1.505 | 12.0022 | 20981.8 | 3,120,052.23 | 0.0037 | 0.0112 | 0.0075 | 76,090,537.58 | 0.0022 | 0.0101 |
| 103 | M31-A | 18.6 | 2.546 | 17.75 | 0.5414 | 1.406 | 13.998 | 20981.8 | 3,399,502.37 | 0.0037 | 0.0101 | 0.0065 | 82,905,651.56 | 0.0021 | 0.009 |
| 104 | M31-A | 18.6 | 2.91 | 19.95 | 0.502 | 1.304 | 15.9993 | 20981.8 | 3,603,646.72 | 0.0036 | 0.0094 | 0.0058 | 87,884,239.14 | 0.0021 | 0.0083 |
| 105 | M31-A | 18.6 | 3.274 | 22.08 | 0.4649 | 1.208 | 18.0005 | 20981.8 | 3,755,927.83 | 0.0036 | 0.0089 | 0.0053 | 91,598,007.38 | 0.0021 | 0.0078 |
| 106 | M31-A | 18.6 | 3.638 | 23.78 | 0.4333 | 1.126 | 20.0018 | 20981.8 | 3,890,207.03 | 0.0036 | 0.0083 | 0.0047 | 94,872,752.78 | 0.0021 | 0.0072 |
| 107 | M31-A | 18.6 | 4.001 | 25.17 | 0.4083 | 1.061 | 21.9976 | 20981.8 | 4,031,396.96 | 0.0035 | 0.0077 | 0.0042 | 98,316,034.22 | 0.0021 | 0.0067 |
| 108 | M31-A | 18.6 | 4.365 | 26.32 | 0.3892 | 1.011 | 23.9989 | 20981.8 | 4,190,897.44 | 0.0035 | 0.0071 | 0.0036 | 102,205,865.53 | 0.0021 | 0.0061 |
| 109 | M31-A | 18.6 | 4.729 | 27.31 | 0.3746 | 0.973 | 26.0002 | 20981.8 | 4,369,721.75 | 0.0035 | 0.0065 | 0.003 | 106,566,958.55 | 0.0021 | 0.0055 |
| 110 | M31-A | 18.6 | 4.001 | 25.16 | 0.4083 | 1.061 | 21.9976 | 20981.8 | 4,031,396.96 | 0.0035 | 0.0077 | 0.0042 | 98,316,034.22 | 0.0021 | 0.0067 |
| 113 | M31-A | 21.26 | 1.819 | 16.12 | 0.6126 | 1.591 | 10.0009 | 23982.4 | 2,748,365.62 | 0.0038 | 0.0159 | 0.0121 | 67,025,998.96 | 0.0022 | 0.0147 |
| 114 | M31-A | 21.26 | 2.183 | 18.44 | 0.5792 | 1.505 | 12.0022 | 23982.4 | 3,120,052.23 | 0.0037 | 0.0134 | 0.0097 | 76,090,537.58 | 0.0022 | 0.0122 |
| 115 | M31-A | 21.26 | 2.546 | 20.95 | 0.5414 | 1.406 | 13.998 | 23982.4 | 3,399,502.37 | 0.0037 | 0.012 | 0.0083 | 82,905,651.56 | 0.0021 | 0.0108 |
| 116 | M31-A | 21.26 | 2.91 | 23.52 | 0.502 | 1.304 | 15.9993 | 23982.4 | 3,603,646.72 | 0.0036 | 0.0111 | 0.0075 | 87,884,239.14 | 0.0021 | 0.01 |
| 117 | M31-A | 21.26 | 3.274 | 25.81 | 0.4649 | 1.208 | 18.0005 | 23982.4 | 3,755,927.83 | 0.0036 | 0.0104 | 0.0068 | 91,598,007.38 | 0.0021 | 0.0093 |
| 118 | M31-A | 21.26 | 3.638 | 27.81 | 0.4333 | 1.126 | 20.0018 | 23982.4 | 3,890,207.03 | 0.0036 | 0.0097 | 0.0062 | 94,872,752.78 | 0.0021 | 0.0087 |
| 119 | M31-A | 21.26 | 4.001 | 29.06 | 0.4083 | 1.061 | 21.9976 | 23982.4 | 4,031,396.96 | 0.0035 | 0.0089 | 0.0054 | 98,316,034.22 | 0.0021 | 0.0079 |
| 120 | M31-A | 21.26 | 4.365 | 30.16 | 0.3892 | 1.011 | 23.9989 | 23982.4 | 4,190,897.44 | 0.0035 | 0.0081 | 0.0046 | 102,205,865.53 | 0.0021 | 0.0071 |
| 121 | M31-A | 21.26 | 4.729 | 30.93 | 0.3746 | 0.973 | 26.0002 | 23982.4 | 4,369,721.75 | 0.0035 | 0.0074 | 0.0039 | 106,566,958.55 | 0.0021 | 0.0064 |
| 122 | M31-A | 21.26 | 4.001 | 28.94 | 0.4083 | 1.061 | 21.9976 | 23982.4 | 4,031,396.96 | 0.0035 | 0.0089 | 0.0053 | 98,316,034.22 | 0.0021 | 0.0078 |
| 125 | M31-B | 18.6 | 1.819 | 13.79 | 0.6246 | 1.591 | 10.0009 | 20981.8 | 2,748,365.62 | 0.0038 | 0.0134 | 0.0096 | 67,025,998.96 | 0.0022 | 0.0122 |
| 126 | M31-B | 18.6 | 2.183 | 16.01 | 0.5905 | 1.505 | 12.0022 | 20981.8 | 3,120,052.23 | 0.0037 | 0.0114 | 0.0077 | 76,090,537.58 | 0.0022 | 0.0102 |
| 127 | M31-B | 18.6 | 2.546 | 18.39 | 0.552 | 1.406 | 13.998 | 20981.8 | 3,399,502.37 | 0.0037 | 0.0103 | 0.0066 | 82,905,651.56 | 0.0021 | 0.0092 |
| 128 | M31-B | 18.6 | 2.91 | 20.8 | 0.5118 | 1.304 | 15.9993 | 20981.8 | 3,603,646.72 | 0.0036 | 0.0096 | 0.006 | 87,884,239.14 | 0.0021 | 0.0085 |
| 129 | M31-B | 18.6 | 3.274 | 22.99 | 0.474 | 1.208 | 18.0005 | 20981.8 | 3,755,927.83 | 0.0036 | 0.0091 | 0.0055 | 91,598,007.38 | 0.0021 | 0.008 |
| 130 | M31-B | 18.6 | 3.638 | 24.77 | 0.4418 | 1.126 | 20.0018 | 20981.8 | 3,890,207.03 | 0.0036 | 0.0085 | 0.0049 | 94,872,752.78 | 0.0021 | 0.0074 |
| 131 | M31-B | 18.6 | 4.001 | 26.35 | 0.4163 | 1.061 | 21.9976 | 20981.8 | 4,031,396.96 | 0.0035 | 0.0079 | 0.0044 | 98,316,034.22 | 0.0021 | 0.0069 |
| 132 | M31-B | 18.6 | 4.365 | 27.46 | 0.3968 | 1.011 | 23.9989 | 20981.8 | 4,190,897.44 | 0.0035 | 0.0073 | 0.0038 | 102,205,865.53 | 0.0021 | 0.0062 |
| 133 | M31-B | 18.6 | 4.729 | 28.64 | 0.382 | 0.973 | 26.0002 | 20981.8 | 4,369,721.75 | 0.0035 | 0.0067 | 0.0032 | 106,566,958.55 | 0.0021 | 0.0057 |
| 134 | M31-B | 18.6 | 4.001 | 26.3 | 0.4163 | 1.061 | 21.9976 | 20981.8 | 4,031,396.96 | 0.0035 | 0.0079 | 0.0044 | 98,316,034.22 | 0.0021 | 0.0069 |

… (30 more rows and more columns in the original file)

**Sheet: Tank\_Accel**

| Choice of hull 2: head-sea accelerations at the center of gravity |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Accelerations scale 1:1 from model to ship. 38.1 mm = 1.0 ft sea, 76.2 mm = 2.0 ft sea, 4.001 m/s = 22 knots. 19.93 kg = 22,480 lb. |   |   |   |   |   |   |
| The report gives means and "significant" (highest third) values. The contract uses the average of the highest tenth and the standard the highest hundredth, so both are taken here from the 300 listed peaks of each run set. |   |   |   |   |   |   |
| Run set | S01 | S02 | S03 | S04 | S05 | S06 |
| Hull | M31-A | M31-B | M31-C | M31-A | M31-B | M31-C |
| Sea, ft | 1 | 1 | 1 | 2 | 2 | 2 |
| Peaks, no. | 300 | 300 | 300 | 300 | 300 | 300 |
| Mean | 0.2959 | 0.2322 | 0.1955 | 0.4877 | 0.3824 | 0.3228 |
| Highest third | 0.6214 | 0.4874 | 0.4101 | 1.0233 | 0.8021 | 0.6777 |
| Highest 1/10 | 0.9771 | 0.7691 | 0.6461 | 1.6084 | 1.2613 | 1.0609 |
| Highest 1/100 | 1.6557 | 1.286 | 1.089 | 2.6833 | 2.1093 | 1.7963 |
| Largest | 1.961 | 1.467 | 1.283 | 3.095 | 2.522 | 2.081 |
| Owner 3.2 | FAILS | Meets | Meets |   |   |   |
| Encounter | S01 peak g | S02 peak g | S03 peak g | S04 peak g | S05 peak g | S06 peak g |
| 1 | 0.4 | 0.025 | 0.044 | 1.005 | 0.023 | 0.045 |
| 2 | 0.064 | 0.235 | 0.087 | 1.06 | 0.014 | 0.44 |
| 3 | 0.296 | 0.594 | 0.148 | 0.261 | 0.837 | 0.037 |
| 4 | 0.168 | 0.214 | 0.083 | 0.226 | 0.498 | 0.936 |
| 5 | 0.171 | 0.521 | 0.323 | 0.031 | 0.41 | 0.007 |
| 6 | 0.724 | 0.081 | 0.123 | 0.04 | 0.163 | 0.762 |
| 7 | 0.156 | 0.028 | 0.002 | 0.127 | 0.111 | 0.191 |
| 8 | 0.18 | 0.682 | 0.021 | 0.011 | 1.508 | 0.362 |
| 9 | 0.749 | 0.092 | 0.112 | 0.028 | 1.363 | 0.399 |
| 10 | 0.331 | 0.146 | 0.034 | 0.377 | 0.066 | 0.804 |
| 11 | 0.281 | 0.015 | 0.103 | 0.426 | 0.128 | 0.087 |
| 12 | 0.083 | 0.065 | 0.264 | 0.38 | 0.815 | 0.595 |
| 13 | 0.047 | 0.88 | 0.123 | 0.337 | 0.003 | 1.221 |
| 14 | 0.856 | 0.011 | 0.026 | 0.221 | 0.278 | 0.221 |
| 15 | 0.023 | 1.252 | 0.238 | 0.411 | 0.6 | 0.025 |
| 16 | 0.04 | 0.023 | 0.031 | 0.045 | 0.44 | 0.506 |
| 17 | 0.331 | 0.174 | 0.03 | 0.006 | 0.111 | 0.172 |
| 18 | 0.36 | 0.129 | 0.216 | 2.127 | 0.513 | 0.46 |
| 19 | 0.496 | 0.023 | 0.043 | 0.07 | 0.593 | 0.441 |
| 20 | 0.434 | 0.098 | 0.411 | 1.65 | 0.555 | 0.257 |
| 21 | 0.151 | 0.269 | 0.062 | 0.027 | 0.406 | 0.058 |
| 22 | 0.119 | 0.013 | 0.558 | 0.715 | 0.176 | 0.089 |
| 23 | 0.413 | 0.017 | 0.16 | 0.709 | 0.276 | 0.923 |
| 24 | 0.21 | 0.049 | 0.616 | 0.373 | 0.02 | 0.154 |
| 25 | 0.042 | 0.096 | 0.03 | 1.541 | 0.549 | 0.099 |
| 26 | 0 | 0.054 | 0.016 | 1.402 | 0.123 | 0.7 |
| 27 | 0.384 | 0.122 | 0.102 | 0.769 | 0.254 | 0.212 |
| 28 | 0.086 | 0.235 | 0.05 | 0.171 | 1.353 | 0.35 |
| 29 | 1.007 | 0.216 | 0.339 | 0.059 | 0.365 | 0.08 |
| 30 | 0.31 | 0.086 | 0.535 | 0.243 | 0.597 | 0.196 |
| 31 | 0.293 | 0.077 | 0.036 | 0.339 | 0.134 | 0.053 |
| 32 | 0.056 | 0.489 | 0.218 | 0.007 | 0.065 | 0.2 |
| 33 | 0.397 | 0.185 | 0.279 | 0.183 | 0.316 | 1.369 |
| 34 | 0.774 | 0.001 | 0.205 | 0.646 | 0.232 | 0.099 |
| 35 | 0.158 | 0.69 | 0.213 | 0.177 | 0.362 | 0.074 |
| 36 | 1.082 | 0.083 | 0.12 | 0.205 | 0.293 | 0.582 |
| 37 | 0.361 | 0.557 | 0.271 | 0.25 | 0.319 | 0.024 |
| 38 | 0.296 | 0.117 | 0.145 | 0.504 | 0.697 | 0.002 |
| 39 | 0.102 | 0.061 | 0.176 | 0.127 | 0.638 | 0.194 |
| 40 | 0.251 | 0.041 | 0.004 | 0.579 | 0.369 | 0.82 |
| 41 | 0.707 | 0.371 | 0.361 | 0.75 | 0.542 | 0.034 |
| 42 | 0.134 | 0.054 | 0.58 | 0.485 | 0.069 | 0.134 |
| 43 | 0.02 | 0.054 | 0.13 | 0.31 | 0.178 | 0.151 |
| 44 | 0.076 | 0.131 | 0.023 | 0.187 | 0.237 | 0.208 |
| 45 | 0.17 | 0.17 | 0.431 | 0.348 | 0.27 | 0.124 |
| 46 | 0.085 | 0.15 | 0.517 | 0.209 | 0.252 | 0.102 |

… (254 more rows in the original file)

**Sheet: Offsets**

| Lines of hull M31-B at full size, every frame and half station |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Moulded surface is the OUTSIDE of the plating. x is forward of the transom (Frame 0). Heights are above the baseline through the keel. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Aft of station 5 the model is straight, so full-size values are straight-line. Forward of it, a four-point curve passes through every tank station. The stem profile is z = 68 x ((x-320)/160)^3.84, which matches every tank station within 0.02 in. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The sheer is cut down along the same straight side, so the hull below 28.3 in. is exactly the tested form. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model M31-B offsets, mm (TR-26-118 table 3b) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | x | Keel | Chine y | Chine z | Sheer y | Sheer z | Keel curve, full size in | Difference from tank, in |   |   |   |   |   |   |   |
| 0 | 0 | 0 | 181 | 48.5 | 209.5 | 190.5 | 0 | 0 |   |   |   |   |   |   |   |
| 1 | 152.4 | 0 | 182.9 | 49 | 210.7 | 190.5 | 0 | 0 |   |   |   |   |   |   |   |
| 2 | 304.8 | 0 | 184.8 | 49.5 | 211.8 | 190.5 | 0 | 0 |   |   |   |   |   |   |   |
| 3 | 457.2 | 0 | 186.7 | 50 | 212.9 | 190.5 | 0 | 0 |   |   |   |   |   |   |   |
| 4 | 609.6 | 0 | 188.6 | 50.5 | 214 | 190.5 | 0 | 0 |   |   |   |   |   |   |   |
| 5 | 762 | 0 | 190.5 | 51 | 215.2 | 190.5 | 0 | 0 |   |   |   |   |   |   |   |
| 6 | 914.4 | 0 | 187 | 54.2 | 215.6 | 191.5 | 0 | 0 |   |   |   |   |   |   |   |
| 7 | 1066.8 | 0 | 169.6 | 65.7 | 204.7 | 194.6 | 0.0098 | 0.0098 |   |   |   |   |   |   |   |
| 8 | 1219.2 | 6.4 | 130.5 | 86.8 | 170.6 | 199.6 | 2.0157 | -0.0001 |   |   |   |   |   |   |   |
| 8.5 | 1295.4 | 21.7 | 100.9 | 101.2 | 142.4 | 202.9 | 6.847 | 0.0124 |   |   |   |   |   |   |   |
| 9 | 1371.6 | 54.9 | 63.7 | 118.4 | 105.5 | 206.8 | 17.2856 | -0.0057 |   |   |   |   |   |   |   |
| 9.5 | 1447.8 | 115.7 | 18.2 | 138.3 | 59.3 | 211.1 | 36.4315 | -0.0094 |   |   |   |   |   |   |   |
| 10 | 1524 | 215.9 |   |   | 3.2 | 215.9 | 68 | 0 |   |   |   |   |   |   |   |
| chine/stem | 1474.8 |   | 0 | 146.1 |   |   |   |   |   |   |   |   |   |   |   |
| Full-size lines, inches |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Frame | x | Keel z | Chine y | Chine z | Model sheer y | Model sheer z | M31 sheer y | M31 sheer z | Deadrise deg | Bottom girth | Side girth | WL 12 y | WL 24 y | WL 36 y | WL 48 y |
| 0 | 0 | 0 | 57.0079 | 15.2756 | 65.9843 | 60 | 65.3821 | 57 | 15.0004 | 59.019 | 42.5565 | 44.7835 | 58.7589 | 61.1674 | 63.5758 |
| 0.5 | 16 | 0 | 57.2073 | 15.3281 | 66.1039 | 60 | 65.5065 | 57 | 14.9995 | 59.2253 | 42.4903 | 44.7863 | 58.9344 | 61.3242 | 63.7141 |
| 1 | 32 | 0 | 57.4068 | 15.3806 | 66.2236 | 60 | 65.6308 | 57 | 14.9986 | 59.4315 | 42.4242 | 44.7891 | 59.11 | 61.4812 | 63.8524 |
| 1.5 | 48 | 0 | 57.6063 | 15.4331 | 66.3433 | 60 | 65.7552 | 57 | 14.9977 | 59.6378 | 42.3582 | 44.7918 | 59.2858 | 61.6383 | 63.9908 |
| 2 | 64 | 0 | 57.8058 | 15.4856 | 66.463 | 60 | 65.8795 | 57 | 14.9968 | 59.844 | 42.2922 | 44.7946 | 59.4617 | 61.7954 | 64.1292 |
| 2.5 | 80 | 0 | 58.0052 | 15.5381 | 66.5827 | 60 | 66.0039 | 57 | 14.9959 | 60.0503 | 42.2264 | 44.7973 | 59.6377 | 61.9527 | 64.2677 |
| 3 | 96 | 0 | 58.2047 | 15.5906 | 66.7024 | 60 | 66.1283 | 57 | 14.9951 | 60.2566 | 42.1607 | 44.8 | 59.8139 | 62.11 | 64.4062 |
| 3.5 | 112 | 0 | 58.4042 | 15.643 | 66.822 | 60 | 66.2527 | 57 | 14.9942 | 60.4628 | 42.0951 | 44.8027 | 59.9901 | 62.2674 | 64.5447 |
| 4 | 128 | 0 | 58.6037 | 15.6955 | 66.9417 | 60 | 66.3771 | 57 | 14.9934 | 60.6691 | 42.0296 | 44.8054 | 60.1666 | 62.425 | 64.6833 |
| 4.5 | 144 | 0 | 58.8031 | 15.748 | 67.0614 | 60 | 66.5016 | 57 | 14.9925 | 60.8754 | 41.9642 | 44.808 | 60.3431 | 62.5826 | 64.822 |
| 5 | 160 | 0 | 59.0026 | 15.8005 | 67.1811 | 60 | 66.626 | 57 | 14.9917 | 61.0816 | 41.8988 | 44.8106 | 60.5198 | 62.7402 | 64.9607 |
| 5.5 | 176 | 0 | 59.2021 | 15.853 | 67.3008 | 60 | 66.7504 | 57 | 14.9908 | 61.2879 | 41.8336 | 44.8132 | 60.6966 | 62.898 | 65.0994 |
| 6 | 192 | 0 | 59.4016 | 15.9055 | 67.4205 | 60 | 66.8749 | 57 | 14.99 | 61.4942 | 41.7685 | 44.8158 | 60.8736 | 63.0559 | 65.2382 |
| 6.5 | 208 | 0 | 59.601 | 15.958 | 67.5402 | 60 | 66.9994 | 57 | 14.9892 | 61.7004 | 41.7035 | 44.8184 | 61.0507 | 63.2139 | 65.377 |
| 7 | 224 | 0 | 59.8005 | 16.0105 | 67.6598 | 60 | 67.1239 | 57 | 14.9884 | 61.9067 | 41.6386 | 44.821 | 61.228 | 63.3719 | 65.5159 |
| 7.5 | 240 | 0 | 60 | 16.063 | 67.7795 | 60 | 67.2483 | 57 | 14.9876 | 62.113 | 41.5738 | 44.8235 | 61.4053 | 63.5301 | 65.6548 |
| 8 | 256 | 0 | 59.9673 | 16.1338 | 67.9856 | 60.0276 | 67.4331 | 57.0033 | 15.0584 | 62.0998 | 41.5458 | 44.6026 | 61.4043 | 63.5964 | 65.7885 |
| 8.5 | 272 | 0 | 59.6302 | 16.4647 | 68.0739 | 60.1334 | 67.4731 | 57.0261 | 15.4355 | 61.8615 | 41.3127 | 43.4605 | 61.0872 | 63.4075 | 65.7278 |
| 9 | 288 | 0 | 58.8976 | 17.0709 | 67.9055 | 60.315 | 67.2333 | 57.088 | 16.1637 | 61.3217 | 40.8761 | 41.4022 | 60.341 | 62.8406 | 65.3403 |
| 9.5 | 304 | 0 | 57.6786 | 17.9675 | 67.3417 | 60.57 | 66.5793 | 57.2086 | 17.3024 | 60.4124 | 40.2378 | 38.5219 | 59.0469 | 61.7687 | 64.4906 |
| 10 | 320 | 0 | 55.8822 | 19.1698 | 66.2436 | 60.8963 | 65.3773 | 57.4074 | 18.934 | 59.0788 | 39.3988 | 34.9813 | 57.0816 | 60.0614 | 63.0412 |
| 10.5 | 336 | 0.0098 | 53.4173 | 20.6929 | 64.4724 | 61.2913 | 63.4956 | 57.704 | 21.1663 | 57.2818 | 38.3587 | 30.9665 | 54.3179 | 57.5855 | 60.8532 |
| 11 | 352 | 0.1408 | 50.1669 | 22.5597 | 61.8262 | 61.7454 | 60.7469 | 58.1179 | 24.0793 | 54.9484 | 37.0988 | 26.5374 | 50.5955 | 54.1659 | 57.7364 |
| 11.5 | 368 | 0.6678 | 46.0857 | 24.7718 | 58.2767 | 62.2693 | 57.1061 | 58.6687 | 27.6107 | 52.0087 | 35.6433 | 21.6666 | 44.61 | 49.7362 | 53.6375 |
| 12 | 384 | 2.0157 | 41.1024 | 27.3386 | 53.7323 | 62.8661 | 52.4916 | 59.376 | 31.637 | 48.2768 | 34.0016 | 16.2059 | 35.6834 | 44.1815 | 48.4474 |
| 12.5 | 400 | 4.7485 | 35.1426 | 30.2669 | 48.1007 | 63.5388 | 46.8234 | 60.2593 | 35.9849 | 43.4303 | 32.1867 | 9.9864 | 26.5121 | 37.3754 | 42.0489 |
| 13 | 416 | 9.5633 | 28.1509 | 33.5834 | 41.2902 | 64.2971 | 40.0243 | 61.3381 | 40.4728 | 37.0058 | 30.1878 | 2.8557 | 16.9194 | 29.1847 | 34.3183 |
| 13.5 | 432 | 17.2856 | 20.063 | 37.2913 | 33.2283 | 65.1339 | 32.0453 | 62.632 | 44.9181 | 28.3329 | 28.0308 | 0 | 6.7336 | 18.768 | 25.1266 |
| 14 | 448 | 28.8652 | 10.8086 | 41.3649 | 23.8647 | 66.0208 | 22.8796 | 64.1606 | 49.1498 | 16.5248 | 25.7945 | 0 | 0 | 6.1695 | 14.3221 |
| 14.5 | 464 | 45.3733 | 0.3495 | 45.8665 | 13.1432 | 66.9731 | 12.5191 | 65.9434 | 54.6794 | 0.6044 | 23.4773 | 0 | 0 | 0 | 1.6427 |
| 15 | 480 | 68 | 0 | 68 | 1.0079 | 68 | 1.0079 | 68 |   | 0 | 1.0079 | 0 | 0 | 0 | 0 |
| Full-size table of offsets in feet - inches - sixteenths |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Frame | x | Keel z | Chine y | Chine z | Sheer y | Sheer z |   |   |   |   |   |   |   |   |   |
| 0 | 0 | 0-0-0 | 4-9-0 | 1-3-4 | 5-5-6 | 4-9-0 |   |   |   |   |   |   |   |   |   |
| 0.5 | 16 | 0-0-0 | 4-9-3 | 1-3-5 | 5-5-8 | 4-9-0 |   |   |   |   |   |   |   |   |   |
| 1 | 32 | 0-0-0 | 4-9-7 | 1-3-6 | 5-5-10 | 4-9-0 |   |   |   |   |   |   |   |   |   |
| 1.5 | 48 | 0-0-0 | 4-9-10 | 1-3-7 | 5-5-12 | 4-9-0 |   |   |   |   |   |   |   |   |   |
| 2 | 64 | 0-0-0 | 4-9-13 | 1-3-8 | 5-5-14 | 4-9-0 |   |   |   |   |   |   |   |   |   |

… (59 more rows and more columns in the original file)

**Sheet: Hydro**

| Floating position at full load, at rest |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Simpson integration of the hull M31-B sections. The waterline is w(x) = Tm + slope x (x - 187.0). Two correction steps lead to block 3, which is the answer; the residuals show it has closed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The last two blocks repeat the tank drafts at level trim as a check on the lines and the integration. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Displacement |   | 22189.2 |   | lb |   |   |   |   |   |   |   |   |   |   |   |
| LCG |   | 189.819 |   | in |   |   |   |   |   |   |   |   |   |   |   |
| Volume |   | 615445 |   | cu in |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Block | 1 trial |   |   | 2 |   |   | 3 final |   |   | Tank 18.60 |   |   | Tank 21.26 |
|   |   | Tm, in | 22.4 |   |   | 22.1 |   |   | 22.0998 |   |   | 21.4173 |   |   | 23.2126 |
|   |   | Slope | 0.003 |   |   | 0.0043 |   |   | 0.0043 |   |   | 0 |   |   | 0 |
| Frame | x | Simpson | w | half b | half area | w | half b | half area | w | half b | half area | w | half b | half area | w |
| 0 | 0 | 1 | 21.839 | 58.3252 | 813.904 | 21.2882 | 58.2146 | 781.81 | 21.2878 | 58.2146 | 781.786 | 21.4173 | 58.2405 | 789.327 | 23.2126 |
| 0.5 | 16 | 4 | 21.887 | 58.5136 | 817.942 | 21.3577 | 58.4082 | 786.997 | 21.3573 | 58.4081 | 786.974 | 21.4173 | 58.42 | 790.481 | 23.2126 |
| 1 | 32 | 2 | 21.935 | 58.702 | 821.988 | 21.4271 | 58.6016 | 792.202 | 21.4268 | 58.6016 | 792.18 | 21.4173 | 58.5997 | 791.626 | 23.2126 |
| 1.5 | 48 | 4 | 21.983 | 58.8904 | 826.043 | 21.4966 | 58.795 | 797.423 | 21.4962 | 58.7949 | 797.402 | 21.4173 | 58.7795 | 792.762 | 23.2126 |
| 2 | 64 | 2 | 22.031 | 59.0787 | 830.107 | 21.5661 | 58.9883 | 802.661 | 21.5657 | 58.9883 | 802.641 | 21.4173 | 58.9594 | 793.889 | 23.2126 |
| 2.5 | 80 | 4 | 22.079 | 59.2671 | 834.18 | 21.6355 | 59.1815 | 807.915 | 21.6352 | 59.1815 | 807.897 | 21.4173 | 59.1395 | 795.007 | 23.2126 |
| 3 | 96 | 2 | 22.127 | 59.4555 | 838.262 | 21.705 | 59.3747 | 813.187 | 21.7047 | 59.3746 | 813.17 | 21.4173 | 59.3197 | 796.116 | 23.2126 |
| 3.5 | 112 | 4 | 22.175 | 59.6438 | 842.352 | 21.7744 | 59.5678 | 818.476 | 21.7742 | 59.5677 | 818.46 | 21.4173 | 59.5 | 797.216 | 23.2126 |
| 4 | 128 | 2 | 22.223 | 59.8321 | 846.451 | 21.8439 | 59.7608 | 823.782 | 21.8436 | 59.7607 | 823.766 | 21.4173 | 59.6805 | 798.306 | 23.2126 |
| 4.5 | 144 | 4 | 22.271 | 60.0205 | 850.558 | 21.9134 | 59.9537 | 829.104 | 21.9131 | 59.9537 | 829.09 | 21.4173 | 59.8611 | 799.388 | 23.2126 |
| 5 | 160 | 2 | 22.319 | 60.2088 | 854.674 | 21.9828 | 60.1466 | 834.443 | 21.9826 | 60.1465 | 834.43 | 21.4173 | 60.0419 | 800.461 | 23.2126 |
| 5.5 | 176 | 4 | 22.367 | 60.3971 | 858.799 | 22.0523 | 60.3393 | 839.8 | 22.0521 | 60.3393 | 839.788 | 21.4173 | 60.2229 | 801.524 | 23.2126 |
| 6 | 192 | 2 | 22.415 | 60.5854 | 862.933 | 22.1217 | 60.532 | 845.173 | 22.1215 | 60.532 | 845.162 | 21.4173 | 60.4039 | 802.579 | 23.2126 |
| 6.5 | 208 | 4 | 22.463 | 60.7737 | 867.075 | 22.1912 | 60.7247 | 850.563 | 22.191 | 60.7246 | 850.553 | 21.4173 | 60.5852 | 803.624 | 23.2126 |
| 7 | 224 | 2 | 22.511 | 60.9619 | 871.226 | 22.2606 | 60.9172 | 855.97 | 22.2605 | 60.9172 | 855.961 | 21.4173 | 60.7665 | 804.66 | 23.2126 |
| 7.5 | 240 | 4 | 22.559 | 61.1502 | 875.386 | 22.3301 | 61.1097 | 861.394 | 22.33 | 61.1096 | 861.386 | 21.4173 | 60.948 | 805.688 | 23.2126 |
| 8 | 256 | 2 | 22.607 | 61.1498 | 875.76 | 22.3996 | 61.1119 | 863.079 | 22.3995 | 61.1119 | 863.072 | 21.4173 | 60.9325 | 803.14 | 23.2126 |
| 8.5 | 272 | 4 | 22.655 | 60.8272 | 863.731 | 22.469 | 60.7912 | 852.422 | 22.4689 | 60.7912 | 852.417 | 21.4173 | 60.5878 | 788.595 | 23.2126 |
| 9 | 288 | 2 | 22.703 | 60.0708 | 837.74 | 22.5385 | 60.0366 | 827.86 | 22.5384 | 60.0365 | 827.856 | 21.4173 | 59.803 | 760.681 | 23.2126 |
| 9.5 | 304 | 4 | 22.751 | 58.7636 | 796.67 | 22.6079 | 58.7312 | 788.266 | 22.6079 | 58.7311 | 788.263 | 21.4173 | 58.4611 | 718.5 | 23.2126 |
| 10 | 320 | 2 | 22.799 | 56.7834 | 740.067 | 22.6774 | 56.7532 | 733.164 | 22.6774 | 56.7532 | 733.163 | 21.4173 | 56.4403 | 661.848 | 23.2126 |
| 10.5 | 336 | 4 | 22.847 | 54.0039 | 668.115 | 22.7469 | 53.9766 | 662.708 | 22.7468 | 53.9766 | 662.707 | 21.4173 | 53.6146 | 591.185 | 23.2126 |
| 11 | 352 | 2 | 22.895 | 50.2667 | 579.182 | 22.8163 | 50.2433 | 575.227 | 22.8163 | 50.2433 | 575.228 | 21.4173 | 47.6106 | 506.495 | 23.2126 |
| 11.5 | 368 | 4 | 22.943 | 42.5891 | 474.34 | 22.8858 | 42.4797 | 471.906 | 22.8858 | 42.4797 | 471.907 | 21.4173 | 39.6721 | 411.588 | 23.2126 |
| 12 | 384 | 2 | 22.991 | 34.0457 | 357.06 | 22.9552 | 33.9876 | 355.843 | 22.9553 | 33.9877 | 355.845 | 21.4173 | 31.4914 | 305.493 | 23.2126 |
| 12.5 | 400 | 4 | 23.039 | 25.1887 | 230.357 | 23.0247 | 25.169 | 229.997 | 23.0248 | 25.1691 | 229.999 | 21.4173 | 22.9554 | 191.32 | 23.2126 |
| 13 | 416 | 2 | 23.087 | 15.8494 | 107.171 | 23.0941 | 15.8578 | 107.284 | 23.0942 | 15.8579 | 107.286 | 21.4173 | 13.8926 | 82.3412 | 23.2126 |
| 13.5 | 432 | 4 | 23.135 | 5.8661 | 17.1565 | 23.1636 | 5.8948 | 17.3247 | 23.1637 | 5.8949 | 17.3254 | 21.4173 | 4.1435 | 8.5599 | 23.2126 |
| 14 | 448 | 1 | 23.183 | 0 | 0 | 23.2331 | 0 | 0 | 23.2332 | 0 | 0 | 21.4173 | 0 | 0 | 23.2126 |
|   |   | Volume | 628800 |   |   | 615453 |   |   | 615445 |   |   | 582254 |   |   | 665311 |
|   |   | LCB | 188.665 |   |   | 189.818 |   |   | 189.819 |   |   | 185.048 |   |   | 186.348 |
|   |   | Waterplane | 46462.8 |   |   | 46414.2 |   |   | 46414.1 |   |   | 45884.7 |   |   | 46626.3 |
|   |   | Moment | 9,123,314.12 |   |   | 9,115,546.03 |   |   | 9,115,549.01 |   |   | 8,921,339.24 |   |   | 9,158,046.11 |
|   |   | Inertia | 2,397,669,505.54 |   |   | 2,395,790,522.54 |   |   | 2,395,792,451.03 |   |   | 2,322,346,424.25 |   |   | 2,408,179,935.45 |
|   |   | Displ. lb | 22670.7 |   |   | 22189.5 |   |   | 22189.2 |   |   | 20992.6 |   |   | 23987.1 |
|   |   | LCF | 196.357 |   |   | 196.396 |   |   | 196.396 |   |   | 194.43 |   |   | 196.414 |
|   |   | Correct Tm | -0.3 |   |   | -0.0002 |   |   | -0 |   |   |   |   |   |   |
|   |   | Correct slope | 0.0013 |   |   | 0 |   |   | 0 |   |   |   |   |   |   |
|   |   | Tank displ. lb |   |   |   |   |   |   |   |   |   | 20981.8 |   |   | 23982.4 |
|   |   | Error |   |   |   |   |   |   |   |   |   | 0.0005 |   |   | 0.0002 |
| Results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Volume residual |   |   |   |   |   | -0 | cu in | Should be near zero |   |   |   |   |   |   |   |
| Trim, bow down positive |   |   |   |   |   | 0.2488 | deg | At rest |   |   |   |   |   |   |   |
| Waterline height at transom |   |   |   |   |   | 21.2878 | in |   |   |   |   |   |   |   |   |
| Waterline height at forward end of sole, Fr 11 |   |   |   |   |   | 22.8163 | in |   |   |   |   |   |   |   |   |
| Highest waterline along the sole |   |   |   |   |   | 22.8163 | in | Sole runs Fr 2 to Fr 11 |   |   |   |   |   |   |   |
| Forward end of waterline |   |   |   |   |   | 440.918 | in fwd of transom | Stem curve at the waterline. This is the forward perpendicular. |   |   |   |   |   |   |   |
| Waterline length Lw |   |   |   |   |   | 36.7432 | ft | RCM-DS-07 section 2 |   |   |   |   |   |   |   |
| Maximum chine beam Bc |   |   |   |   |   | 10 | ft | Station 5 |   |   |   |   |   |   |   |
| Collision bulkhead, 46 CFR Subchapter T (179.310): 5 to 15 percent of the length between perpendiculars aft of the forward perpendicular |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (4 more rows and more columns in the original file)

**Sheet: Weights**

| Full-load and road weights |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Items are M31\_weights\_less\_structure\_rev4.xlsx, unchanged. Structure is added from Struct\_Wt. |   |   |   |   |   |   |
| Item | Qty | Unit lb | Total lb | x in | Moment lb-in | Note |
| Outboard motors, 250 hp, dressed, with propellers | 2 | 566 | 1132 | -14 | -15848 | Owner furnished |
| Outboard rigging, steering pump, hoses, starting batteries | 1 | 610 | 610 | 30 | 18300 | Batteries on the well deck |
| Diesel genset 8 kW in sound shield, with exhaust | 1 | 515 | 515 | 48 | 24720 | In the well, port |
| Folding wheelchair boarding ramp, with gates | 1 | 265 | 265 | 78 | 20670 |   |
| Gasoline, 180 gal at 6.1 lb | 1 | 1098 | 1098 | 160 | 175680 | Tank full |
| Fuel tank, straps, hoses, fire system | 1 | 192 | 192 | 160 | 30720 |   |
| Passengers, 185 lb each | 36 | 185 | 6660 | 208 | 1385280 | All seated |
| Crew, 185 lb each | 2 | 185 | 370 | 300 | 111000 | One at helm, one at aft door |
| Passenger effects | 36 | 8 | 288 | 208 | 59904 |   |
| Seats with bases | 36 | 26 | 936 | 208 | 194688 |   |
| Rooftop air conditioners, 11.5 in. high | 2 | 98 | 196 | 224 | 43904 | Owner furnished |
| Glazing and window frames | 1 | 742 | 742 | 226 | 167692 |   |
| Insulation, lining panels, sole covering | 1 | 735 | 735 | 222 | 163170 |   |
| Electrical, helm console, navigation | 1 | 418 | 418 | 276 | 115368 |   |
| Anchor gear, rails, bitts | 1 | 296 | 296 | 322 | 95312 |   |
| Safety equipment | 1 | 186 | 186 | 180 | 33480 |   |
| Rubber fendering, 3 in. x 3 in. D section | 1 | 318 | 318 | 214 | 68052 | 3 in. proud of the sheer each side |
| Builder's margin | 1 | 450 | 450 | 187 | 84150 | Fixed by Engineering |
| Total less structure |   |   | 15407 | 180.194 | 2776242 |   |
| Welded structure, with 8 percent |   |   | 6782.24 | 211.686 | 1,435,706.47 |   |
| Full load |   |   | 22189.2 | 189.819 | 4,211,948.47 |   |
| Tank test displacement and LCG, for comparison |   |   | 22482.1 | 186.992 |   |   |
| On the trailer: no passengers, crew, effects or gasoline. Tank, builder's margin and air conditioners stay aboard. |   |   |   |   |   |   |
| Removed for the road |   |   | 8416 |   | 1731864 |   |
| Road weight |   |   | 13773.2 | 180.065 | 2,480,084.47 |   |

**Sheet: Sections**

| Section properties used in the checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each section is plate + near flange + web + far flange. y is measured from the inner face of the plate. Attached plate width is the lesser of 60 t and the spacing (RCM-DS-07 section 7). S is the lesser of the two face values. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Section | Plate b | Plate t | Near fl. b | Near fl. t | Web t (total) | Web h | Far fl. b | Far fl. t | Area | y of NA | I, in4 | S, in3 | Member lb/ft | Member |
| Hull |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bottom longitudinal, 10-in. plate | 10 | 0.25 | 0 | 0 | 0.25 | 2.75 | 2 | 0.25 | 3.6875 | 0.5614 | 4.7582 | 1.9512 | 1.368 | EX-L-320-25 |
| Side longitudinal, 3/16 plate | 11.25 | 0.188 | 0 | 0 | 0.188 | 1.812 | 2 | 0.188 | 2.8317 | 0.2919 | 1.5236 | 0.892 | 0.8256 | EX-L-200-19 |
| Side frame, 4 x 3/16 web, 2 x 1/4 flat | 11.25 | 0.188 | 0 | 0 | 0.188 | 4 | 2 | 0.25 | 3.367 | 1.0002 | 9.1776 | 2.8241 | 1.4423 | PL-5086-188 and EX-FB-200-25 |
| Bow ring frame, 6 x 1/4 web, 3 x 3/8 flat, bottom | 15 | 0.25 | 0 | 0 | 0.25 | 6 | 3 | 0.375 | 6.375 | 1.7243 | 42.2087 | 9.0757 | 3.024 | PL-5086-250 and EX-FB-300-38 |
| Bulkhead stiffener, 3/16 plate | 11.25 | 0.188 | 0 | 0 | 0.188 | 1.812 | 2 | 0.188 | 2.8317 | 0.2919 | 1.5236 | 0.892 | 0.8256 | EX-L-200-19 |
| Frame 11 and 12 stiffener, 3/16 plate | 11.25 | 0.188 | 0 | 0 | 0.188 | 1.812 | 2 | 0.188 | 2.8317 | 0.2919 | 1.5236 | 0.892 | 0.8256 | EX-L-200-19 |
| Sole stringer, 1/8 plate | 7.5 | 0.125 | 0 | 0 | 0.188 | 1.812 | 2 | 0.188 | 1.6542 | 0.5844 | 1.1798 | 0.8334 | 0.8256 | EX-L-200-19 |
| Well and foredeck stringer, 3/16 plate | 11.25 | 0.188 | 0 | 0 | 0.188 | 1.812 | 2 | 0.188 | 2.8317 | 0.2919 | 1.5236 | 0.892 | 0.8256 | EX-L-200-19 |
| Foredeck and well beam, 3/16 plate | 11.25 | 0.188 | 0 | 0 | 0.25 | 2.75 | 2 | 0.25 | 3.3025 | 0.6613 | 4.4491 | 1.9024 | 1.368 | EX-L-320-25 |
| Transom knee, 1/4 plate 16 in. deep, transom plate | 15 | 0.25 | 0 | 0 | 0.25 | 16 | 0 | 0 | 7.75 | 4.0685 | 213.125 | 17.8625 | 4.608 | PL-5086-250 |
| Deckhouse |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Roof beam, two L 2-1/2 x 2 x 1/4, 1/8 plate | 7.5 | 0.125 | 0 | 0 | 0.5 | 2.25 | 4 | 0.25 | 3.0625 | 1.1696 | 3.3595 | 2.5252 | 2.448 | EX-L-250-25, two |
| Post, RT 3 x 2 x 1/4, 3 in. athwartships | 0 | 0 | 2 | 0.25 | 0.5 | 2.5 | 2 | 0.25 | 2.25 | 1.5 | 2.5469 | 1.6979 | 2.592 | EX-RT-321-25 |
| Header, RT 2-1/2 x 1-1/2 x 3/16, on edge, tube only | 0 | 0 | 1.5 | 0.188 | 0.376 | 2.124 | 1.5 | 0.188 | 1.3626 | 1.25 | 1.0556 | 0.8445 | 1.5697 | EX-RT-251-19 |
| Aft bulkhead stiffener, 1/8 plate | 7.5 | 0.125 | 0 | 0 | 0.25 | 2.25 | 2 | 0.25 | 2 | 0.8809 | 2.2252 | 1.3743 | 1.224 | EX-L-250-25 |
| A/C carling, RT 2 x 1 x 1/8 | 0 | 0 | 1 | 0.125 | 0.25 | 1.75 | 1 | 0.125 | 0.6875 | 1 | 0.3317 | 0.3317 | 0.792 | EX-RT-211-12 |
| Roof beam alternatives considered |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T 2-1/2 x 2-1/2 x 1/4 | 7.5 | 0.125 | 0 | 0 | 0.25 | 2.25 | 2.5 | 0.25 | 2.125 | 0.9688 | 2.4885 | 1.6251 | 1.368 | EX-T-250-25 |
| RT 2-1/2 x 1-1/2 x 3/16 | 7.5 | 0.125 | 1.5 | 0.188 | 0.376 | 2.124 | 1.5 | 0.188 | 2.3001 | 0.715 | 2.0136 | 1.1281 | 1.5697 | EX-RT-251-19 |
| T 3 x 3 x 1/4 | 7.5 | 0.125 | 0 | 0 | 0.25 | 2.75 | 3 | 0.25 | 2.375 | 1.2812 | 4.0423 | 2.3519 | 1.656 | EX-T-300-25 |
| M27 pattern, for comparison |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Longitudinal L 3 x 2 x 1/4 at 12 in., 1/4 plate | 12 | 0.25 | 0 | 0 | 0.25 | 2.75 | 2 | 0.25 | 4.1875 | 0.4795 | 4.9683 | 1.9711 | 1.368 | EX-L-320-25 |
| Longitudinal L 3 x 2 x 1/4 at 12 in., 5/16 plate | 12 | 0.3125 | 0 | 0 | 0.25 | 2.75 | 2 | 0.25 | 4.9375 | 0.3639 | 5.3366 | 2.0245 | 1.368 | EX-L-320-25 |

**Sheet: Loads**

| Design acceleration and bottom pressure (RCM-DS-07 sections 3 and 4) |   |   |   |   |   |
|---|---|---|---|---|---|
| Displacement D | 22189.2 | lb | Weights |   |   |
| Waterline length Lw | 36.7432 | ft | Hydro |   |   |
| Chine beam Bc | 10 | ft | Hydro |   |   |
| LCG | 189.819 | in | Weights |   |   |
| Forward end of waterline | 440.918 | in | Hydro |   |   |
| ncg | 2.1093 | g | Highest 1/100, hull B, 2.0 ft sea, 22 knots: Tank\_Accel |   |   |
| Deadrise at LCG | 15 | deg | Offsets |   |   |
| Static factor 10.2 D/(144 Lw Bc) | 4.2776 | psi |   |   |   |
| Frame | x, in | Kv | b(x) used, deg | Actual deadrise | p plating, FD = 1, psi |
| 0 | 0 | 1 | 15.0004 | 15.0004 | 13.3005 |
| 0.5 | 16 | 1 | 14.9995 | 14.9995 | 13.3007 |
| 1 | 32 | 1 | 14.9986 | 14.9986 | 13.3009 |
| 1.5 | 48 | 1 | 14.9977 | 14.9977 | 13.3011 |
| 2 | 64 | 1 | 14.9968 | 14.9968 | 13.3013 |
| 2.5 | 80 | 1 | 14.9959 | 14.9959 | 13.3016 |
| 3 | 96 | 1 | 14.9951 | 14.9951 | 13.3018 |
| 3.5 | 112 | 1 | 14.9942 | 14.9942 | 13.302 |
| 4 | 128 | 1 | 14.9934 | 14.9934 | 13.3022 |
| 4.5 | 144 | 1 | 14.9925 | 14.9925 | 13.3024 |
| 5 | 160 | 1 | 14.9917 | 14.9917 | 13.3026 |
| 5.5 | 176 | 1 | 14.9908 | 14.9908 | 13.3028 |
| 6 | 192 | 1.0087 | 14.99 | 14.99 | 13.3814 |
| 6.5 | 208 | 1.0724 | 14.9892 | 14.9892 | 13.9566 |
| 7 | 224 | 1.1361 | 14.9884 | 14.9884 | 14.5319 |
| 7.5 | 240 | 1.1998 | 14.9876 | 14.9876 | 15.1072 |
| 8 | 256 | 1.2636 | 15.0584 | 15.0584 | 15.662 |
| 8.5 | 272 | 1.3273 | 15.4355 | 15.4355 | 16.1249 |
| 9 | 288 | 1.391 | 16.1637 | 16.1637 | 16.4725 |
| 9.5 | 304 | 1.4547 | 17.3024 | 17.3024 | 16.675 |
| 10 | 320 | 1.5184 | 18.934 | 18.934 | 16.6925 |
| 10.5 | 336 | 1.5822 | 21.1663 | 21.1663 | 16.4733 |
| 11 | 352 | 1.6459 | 24.0793 | 24.0793 | 15.9707 |
| 11.5 | 368 | 1.7096 | 27.6107 | 27.6107 | 15.1856 |
| 12 | 384 | 1.7733 | 30 | 31.637 | 14.7478 |
| 12.5 | 400 | 1.837 | 30 | 35.9849 | 15.1659 |
| 13 | 416 | 1.9008 | 30 | 40.4728 | 15.5841 |
| 13.5 | 432 | 1.9645 | 30 | 44.9181 | 16.0022 |
| 14 | 448 | 2 | 30 | 49.1498 | 16.2353 |

**Sheet: Hull**

| Hull structure: plating, longitudinals, floors, frames, bulkheads |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spacing on the plate is the 10-in. horizontal spacing divided by the cosine of deadrise, so it grows toward the bow. Forward of Frame 11 the longitudinals are gathered in so that it never passes 10.9 in. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bottom plating, 1/4 in. 5086-H116, and bottom longitudinals, L 3 x 2 x 1/4, continuous (k = 12) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bay | p max, psi | Spacing on plate | Panel length | Aspect | Aspect factor | t required | t fitted | Use | Design area sq ft | FD | SM required | SM fitted | Use |   |   |
| 0 to 1 | 13.3009 | 10.3528 | 32 | 3.091 | 0.5 | 0.2021 | 0.25 | 0.8082 | 2.3467 | 0.9861 | 0.9004 | 1.9512 | 0.4614 |   |   |
| 1 to 2 | 13.3013 | 10.3527 | 32 | 3.091 | 0.5 | 0.2021 | 0.25 | 0.8082 | 2.3467 | 0.9861 | 0.9004 | 1.9512 | 0.4614 |   |   |
| 2 to 3 | 13.3018 | 10.3526 | 32 | 3.091 | 0.5 | 0.2021 | 0.25 | 0.8082 | 2.3467 | 0.9861 | 0.9004 | 1.9512 | 0.4614 |   |   |
| 3 to 4 | 13.3022 | 10.3525 | 32 | 3.091 | 0.5 | 0.2021 | 0.25 | 0.8082 | 2.3467 | 0.9861 | 0.9004 | 1.9512 | 0.4615 |   |   |
| 4 to 5 | 13.3026 | 10.3524 | 32 | 3.0911 | 0.5 | 0.2021 | 0.25 | 0.8082 | 2.3467 | 0.9861 | 0.9004 | 1.9512 | 0.4615 |   |   |
| 5 to 6 | 13.3814 | 10.3524 | 32 | 3.0911 | 0.5 | 0.2027 | 0.25 | 0.8106 | 2.3467 | 0.9861 | 0.9058 | 1.9512 | 0.4642 |   |   |
| 6 to 7 | 14.5319 | 10.3523 | 32 | 3.0911 | 0.5 | 0.2112 | 0.25 | 0.8447 | 2.3467 | 0.9861 | 0.9836 | 1.9512 | 0.5041 |   |   |
| 7 to 8 | 15.662 | 10.3556 | 32 | 3.0901 | 0.5 | 0.2193 | 0.25 | 0.8772 | 2.3467 | 0.9861 | 1.0605 | 1.9512 | 0.5435 |   |   |
| 8 to 9 | 16.4725 | 10.4116 | 32 | 3.0735 | 0.5 | 0.2261 | 0.25 | 0.9045 | 2.3467 | 0.9861 | 1.1214 | 1.9512 | 0.5747 |   |   |
| 9 to 10 | 16.6925 | 10.572 | 32 | 3.0269 | 0.5 | 0.2311 | 0.25 | 0.9246 | 2.3493 | 0.986 | 1.1537 | 1.9512 | 0.5913 |   |   |
| 10 to 11 | 16.6925 | 10.9 | 32 | 2.9358 | 0.5 | 0.2383 | 0.25 | 0.9533 | 2.4222 | 0.9831 | 1.186 | 1.9512 | 0.6078 |   |   |
| 11 to 12 | 15.9707 | 10.9 | 32 | 2.9358 | 0.5 | 0.2331 | 0.25 | 0.9324 | 2.4222 | 0.9831 | 1.1347 | 1.9512 | 0.5815 |   |   |
| 12 to 13 | 15.5841 | 10.9 | 32 | 2.9358 | 0.5 | 0.2303 | 0.25 | 0.9211 | 2.4222 | 0.9831 | 1.1073 | 1.9512 | 0.5675 |   |   |
| 13 to 14 | 16.2353 | 10.9 | 32 | 2.9358 | 0.5 | 0.235 | 0.25 | 0.9401 | 2.4222 | 0.9831 | 1.1535 | 1.9512 | 0.5912 |   |   |
| Keel strip | 16.6925 | 10.3528 |   |   |   | 0.2263 | 0.25 | 0.9054 |   |   |   |   |   |   |   |
| The keel bar (4 x 3/8 flat bar on edge) and the chine extrusion bound the first and last panels, which are no wider than the others. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Floors. Span = chine beam; k = 10; pressure p x FD. Flange at zs - 2-1/8 in., under the sole stringers |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Frame | Chine beam | p, psi | Area sq ft | FD | SM required | Web t | Web depth CL | Flange b | Flange t | SM at CL | Use | SM req. y = 40 | SM at y = 40 | Use | Shear psi at y = 50 |
| 1 | 114.814 | 13.3009 | 25.5141 | 0.6205 | 29.9112 | 0.25 | 23.8125 | 2 | 0.25 | 46.6987 | 0.6405 | 15.3892 | 17.9249 | 0.8585 | 5315.33 |
| 3 | 116.409 | 13.3018 | 25.8688 | 0.6183 | 30.6405 | 0.188 | 28.375 | 2 | 0.25 | 51.982 | 0.5894 | 16.1695 | 24.3901 | 0.663 | 4971.54 |
| 5 | 118.005 | 13.3026 | 26.2234 | 0.6161 | 31.3754 | 0.25 | 12 | 6 | 0.375 | 34.38 | 0.9126 | 16.9554 | 34.38 | 0.4932 | 4721 |
| 7 | 119.601 | 14.5319 | 26.578 | 0.6139 | 35.0815 | 0.25 | 28.375 | 2 | 0.25 | 62.3484 | 0.5627 | 19.3855 | 28.7805 | 0.6736 | 4174.94 |
| 8 | 119.935 | 15.662 | 26.6521 | 0.6134 | 37.9923 | 0.25 | 28.375 | 2 | 0.25 | 62.3484 | 0.6094 | 21.0884 | 28.6437 | 0.7362 | 4529.72 |
| 9 | 117.795 | 16.4725 | 26.1767 | 0.6164 | 38.7322 | 0.25 | 28.375 | 2 | 0.25 | 62.3484 | 0.6212 | 20.8675 | 26.5115 | 0.7871 | 5045.63 |
| 10 | 111.764 | 16.6925 | 24.8365 | 0.6248 | 35.8135 | 0.25 | 28.375 | 2 | 0.25 | 62.3484 | 0.5744 | 17.4642 | 21.3805 | 0.8168 | 6052.15 |
| Frame 5 crosses the fuel space, so it is a low floor of constant 12-in. depth that carries the tank; the sole stringers span the 64 in. from bulkhead 4 to bulkhead 6 above it. Bulkheads 2, 4, 6, 11 and 12 act as floors and are deeper. Slots at longitudinals 40 and 50 have collar plates both sides, … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| At y = 40 the moment is reduced parabolically from the centerline value, as for a floor with little fixity at the chine. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bow ring frame 13 and diaphragm 14: each side spans stem bar to chine; k = 10 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Frame | Span | p, psi | Area sq ft | FD | SM required | SM fitted | Use |   |   |   |   |   |   |   |   |
| 13 | 37.0058 | 15.5841 | 8.2235 | 0.7966 | 4.674 | 9.0757 | 0.515 |   |   |   |   |   |   |   |   |
| 14 | 16.5248 | 16.2353 | 3.6722 | 0.9331 | 1.1373 | 9.0757 | 0.1253 |   |   |   |   |   |   |   |   |
| Side shell, 3/16 in., side longitudinals L 2 x 2 x 3/16 (k = 12), side frames 4 x 3/16 web with 2 x 1/4 flat (k = 10) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Frame | Pressure | z line 1 | z line 2 | z line 3 | z gunwale | Widest panel | t required | t fitted | Use | Longl SM req. | Longl SM | Use | Frame span | Frame SM req. | Frame SM |
| 0 | 4 | 23 | 31 | 44.5 | 57 | 13.7692 | 0.1474 | 0.188 | 0.7839 | 0.3652 | 0.892 | 0.4094 | 26.5185 | bulkhead |   |
| 1 | 4 | 23 | 31 | 44.5 | 57 | 13.761 | 0.1473 | 0.188 | 0.7834 | 0.365 | 0.892 | 0.4092 | 26.5027 | 0.7568 | 2.8241 |
| 2 | 4 | 23 | 31 | 44.5 | 57 | 13.7529 | 0.1472 | 0.188 | 0.7829 | 0.3648 | 0.892 | 0.4089 | 26.4871 | bulkhead |   |
| 3 | 4 | 23 | 31 | 44.5 | 57 | 13.7449 | 0.1471 | 0.188 | 0.7825 | 0.3645 | 0.892 | 0.4087 | 26.4717 | 0.755 | 2.8241 |
| 4 | 4 | 23 | 31 | 44.5 | 57 | 13.737 | 0.147 | 0.188 | 0.782 | 0.3643 | 0.892 | 0.4085 | 26.4564 | 0.7541 | 2.8241 |
| 5 | 4 | 23 | 31 | 44.5 | 57 | 13.7292 | 0.1469 | 0.188 | 0.7816 | 0.3641 | 0.892 | 0.4082 | 26.4414 | 0.7533 | 2.8241 |
| 6 | 4 | 23 | 31 | 44.5 | 57 | 13.7214 | 0.1469 | 0.188 | 0.7811 | 0.3639 | 0.892 | 0.408 | 26.4264 | 0.7524 | 2.8241 |
| 7 | 6 | 23 | 31 | 44.5 | 57 | 13.7138 | 0.1798 | 0.188 | 0.9562 | 0.5456 | 0.892 | 0.6117 | 26.4117 | 1.1274 | 2.8241 |
| 8 | 6 | 23 | 31 | 44.5 | 57.0033 | 13.7234 | 0.1799 | 0.188 | 0.9568 | 0.546 | 0.892 | 0.6121 | 26.4336 | 1.1293 | 2.8241 |
| 9 | 6 | 23 | 31 | 44.5 | 57.088 | 13.7898 | 0.1808 | 0.188 | 0.9615 | 0.5486 | 0.892 | 0.615 | 26.648 | 1.1477 | 2.8241 |
| 10 | 6 | 23 | 31 | 44.5 | 57.4074 | 13.91 | 0.1823 | 0.188 | 0.9699 | 0.5534 | 0.892 | 0.6204 | 27.2094 | 1.1965 | 2.8241 |
| 11 | 6 |   | 33.5 | 44.5 | 58.1179 | 14.2079 | 0.1862 | 0.188 | 0.9906 | 0.5652 | 0.892 | 0.6337 | 37.0988 | bulkhead |   |
| 12 | 6 |   | 38.0177 | 48.6969 | 59.376 | 11.3339 | 0.1486 | 0.188 | 0.7902 | 0.4509 | 0.892 | 0.5055 | 34.0016 | bulkhead |   |
| 13 | 6 |   | 42.8349 | 52.0865 | 61.3381 | 10.0626 | 0.1319 | 0.188 | 0.7016 | 0.4003 | 0.892 | 0.4488 | 30.1878 | 1.4728 | 2.8241 |
| Line 2 is the edge of the sole as far as Frame 11. Panels are straight between lines. Pressure is 6.0 psi forward of half the waterline length and 4.0 psi aft. Frame 7 is close to half length, so 6.0 is used there. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Transom, bulkheads, sole, well deck, foredeck |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item |   |   | Pressure psi | Spacing | t required | t fitted | Use | Stiff. span | k | SM required | SM fitted | Use |   |   |   |
| Transom, 1/4 plate |   |   | 4 | 15 | 0.188 | 0.25 | 0.752 | 20.5 | 8 | 0.2708 | 0.892 | 0.3036 |   |   |   |
| Fr 2 watertight, below deck |   |   | 2.0577 | 15 | 0.188 | 0.188 | 1 | 29 | 8 | 0.2731 | 0.892 | 0.3062 |   |   |   |
| Fr 4 and Fr 6 watertight |   |   | 1.1191 | 20 | 0.188 | 0.188 | 1 | 29 | 8 | 0.1981 | 0.892 | 0.222 |   |   |   |
| Fr 12 collision, plating at keel head, stiffener at mean head |   |   | 2.1443 | 12 | 0.188 | 0.188 | 1 | 40 | 8 | 0.4332 | 0.892 | 0.4857 |   |   |   |
| Fr 11 below foredeck, as bulkhead 12 |   |   | 2.0938 | 15 | 0.188 | 0.188 | 1 | 28 | 8 | 0.2591 | 0.892 | 0.2905 |   |   |   |
| Sole, 1/8 5086, stringers at 20 (k = 12) |   |   | 0.7 | 20 | 0.125 | 0.125 | 1 | 32 | 12 | 0.1006 | 0.8334 | 0.1207 |   |   |   |

… (28 more rows and more columns in the original file)

**Sheet: House**

| Deckhouse structure |   |   |   |
|---|---|---|---|
| Geometry |   |   |   |
| Greatest house half-breadth at gunwale | 66.4731 | in | Near Frame 8 |
| Half-breadth at eave | 64.4731 | in |   |
| Roof beam span, eave to eave | 128.946 | in | Intermediate beams rest on the header and eave girder |
| Top of roof plate at centerline | 112.071 | in | Headroom is held at the edge of the 28-in. aisle |
| Eave height, top of roof plate | 110.571 | in |   |
| Roof plating, 1/8 5052-H32 at 32 in., no longitudinal stiffeners |   |   |   |
| Thickness required | 0.1165 | in | 0.21 psi |
| Thickness at 36-in. spacing | 0.1311 | in | 36-in. frames would need more than 1/8 |
| Roof beams, two L 2-1/2 x 2 x 1/4 back to back, simply supported (k = 8) |   |   |   |
| Line load | 6.72 | lb/in |   |
| A/C load on one beam at centerline | 49 | lb | Each unit spans two beams; 1.0 g |
| Bending moment | 15546.4 | lb-in | A/C load taken as a point at midspan |
| SM required | 1.3086 | in3 |   |
| SM fitted | 2.5252 | in3 | Sections |
| Deflection | 0.7852 | in |   |
| Limit, span/150 | 0.8596 | in |   |
| Alternative | Deflection, in | SM, in3 | Result |
| T 2-1/2 x 2-1/2 x 1/4, 2-1/2 in. deep | 1.06 | 1.6251 | Too flexible; loaded height 161.6 in. against 162 |
| RT 2-1/2 x 1-1/2 x 3/16, 2-1/2 in. deep | 1.3101 | 1.1281 | Too flexible; loaded height 161.6 in. against 162 |
| T 3 x 3 x 1/4, 3 in. deep | 0.6526 | 2.3519 | Strong enough; loaded height 162.1 in. against 162 |
| Header over a window: carries the roof beam that lands between posts |   |   |   |
| Beam reaction | 457.759 | lb |   |
| Moment, 64-in. simple span | 7324.14 | lb-in |   |
| SM required | 0.6165 | in3 | Header tube alone; the 12-in. side plate above it is not counted |
| Side and end plating |   |   |   |
| House side, 1/8 5086, 20-in. panel, 0.60 psi | 0.1015 | in | Deepest panel is 13 in. (head to eave) |
| House front, 3/16 5086, 22-in. panel, 1.00 psi | 0.1442 | in |   |
| House aft end, 1/8 5086, 20-in. panel, 0.60 psi | 0.1015 | in |   |
| Posts under side pressure, 0.60 psi on 64 in., gunwale to eave, k = 8 |   |   |   |
| Length | 53.5707 | in |   |
| SM required | 1.1595 | in3 | RT 3 x 2 x 1/4 fitted |
| Front mullions: 1.00 psi on 37 in., foredeck to roof | 1.134 | in3 | RT 3 x 2 x 1/4 fitted |
| Aft door posts: 0.60 psi on 30 in., sole to roof | 1.2448 | in3 | RT 3 x 2 x 1/4 fitted |
| Aft stiffeners: 0.60 psi on 20 in., 54-in. span | 0.3682 | in3 | L 2-1/2 x 2 x 1/4; horizontal rail at gunwale height |
| A/C carling: half a unit at the middle of 32 in., 1 + ncg | 609.429 | lb-in | Two carlings a unit, RT 2 x 1 x 1/8 |
| SM required | 0.0513 | in3 |   |
| Racking (RCM-DS-07 section 10). No help from glazing. |   |   |   |
| Wind area, mid-window to roof | 61.5483 | sq ft | Roof length 268 in. with overhangs |
| Wind load, 25 psf | 1538.71 | lb |   |
| Roof structure | 759.859 | lb | Struct\_Wt, with 8 percent |
| Air conditioners | 196 | lb |   |
| Roof share of insulation and lining | 367.5 | lb | Assumed half of the weights-file item |
| Inertia, 0.5 g | 661.679 | lb |   |
| Total at roof level | 2200.39 | lb |   |
| Share of one inner frame | 550.097 | lb | Tributary length: inner frames 1/4 each, ends 1/8 each |
| Post height, gunwale to underside of beam | 51.0707 | in |   |
| Moment at post base, top taken as pinned | 14046.9 | lb-in | Two posts a frame. Conservative: the bracketed beam joint halves this. |
| SM required | 1.1824 | in3 | As-welded at the base |
| SM required at side frame below the gunwale | 1.2068 | in3 | Post moment carried down in line |
| Sidesway at roof, top pinned | 0.4795 | in | Glazing must take this in its gaskets; about a quarter of it with the bracketed joint |
| Welded racking frames on window centers | Fr 3, 5, 7, 9, 11 |   | Each post stands directly on a hull frame |
| Sheer level check at windows |   |   |   |
| Sill height | 61.125 | in |   |
| Gunwale at Frame 11 | 58.1179 | in | Highest point along the windows |
| House side plate below the window, least | 3.0071 | in | Room for the 3-in. corner radius |

… (4 more sheets in the original file: Struct\_Wt, Trailer\_Height, M27\_Jose, Material)

## M31\_design\_memo.docx

[Open the file](output/M31_design_memo.docx) · Word document, 39 KB

**RUBIDOUX COACH & MARINE, INC. MEMORANDUM**

**To:** Stephen Rogers, President

**From:** Priya Day, Senior Naval Architect

**Cc:** Barbara Fowler; Jose Collins

**Date:** October 16, 2026

**Subject:** M31 ferry: hull and deckhouse design

I chose hull B, the middle of the three tested forms. It is the only one that meets the Owner's ride and speed requirements and also fits under the road height limit. The design meets every "shall" in the specification and every check in our design standard, and all the material is in stock. It falls short of two of the Owner's preferences, the height of the cabin floor and the headroom, because the road limit leaves no room for them. Three margins are thin and are listed at the end.

##### Why hull B

The three hulls differ in how steep the V of the bottom is. A steeper V rides softer but takes more power and floats deeper.

|                                                                        | **Limit**   | **A (10°)**   | **B (15°)**     | **C (20°)**            |
|------------------------------------------------------------------------|-------------|---------------|-----------------|------------------------|
| Ride: vertical acceleration in the usual 1-ft chop                     | 0.85 g      | 0.98 g, fails | 0.77 g          | 0.65 g                 |
| Drag at 22 knots into a 10-knot wind, full load                        | 3,200 lb    | 2,912 lb      | 3,048 lb        | 3,309 lb, fails        |
| Height on the trailer at the Owner's minimum floor height and headroom | 13 ft 6 in. | 13 ft 2 in.   | 13 ft 5-1/2 in. | 13 ft 7-1/2 in., fails |

##### Where we depart from the Owner's preferences

These must be listed in the submittal (specification 6.1). Each meets the contract minimum.

| **Preference**                                       | **What we provide**                                | **Reason**                                                                                      |
|------------------------------------------------------|----------------------------------------------------|-------------------------------------------------------------------------------------------------|
| Cabin floor 10 in. above the waterline (4.2)         | 8.2 in. at the lowest point; minimum is 8          | At 10 in. the load would be 1.4 in. too high for the road, even with the lower headroom.        |
| Headroom 6 ft 9 in. (4.3)                            | 6 ft 6 in., the minimum, for the full cabin length | At 6 ft 9 in. the load would be 2.6 in. too high. The air conditioners must travel on the roof. |
| As little fuel as the other requirements allow (3.3) | Hull B                                             | Hull A would need about 4 percent less thrust, but it fails the ride requirement.               |

The large windows stay as the Owner wants them, 60 by 36 in. with no bar across. Their corners are rounded to a 3-in. radius, which the Owner should see on the drawing.

##### What has changed from the M27

The laboratory found sound metal and sound welds in the M27s. The cracks are fatigue cracks that start at details we drew. The dents come from bottom panels that are too wide for the wave loads forward of amidships.

| **M27 failure**                                            | **M31 change**                                                                                                                                                                                                              |
|------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Bottom plate dented between stiffeners                     | Stiffeners are 10 in. apart instead of 12, and frames 32 in. instead of 36. The plate stays 1/4 in. One stiffener on each side now sits directly over the trailer support, where the M27 pattern would have had bare plate. |
| Stiffeners cracked where they were cut at each cross-frame | Stiffeners run through the frames in one piece.                                                                                                                                                                             |
| Bottom plate cracked at the ends of frame brackets         | There is no bracket. The frame runs all the way to the corner of the hull, so no part ends on bare plate.                                                                                                                   |
| Cabin sides cracked at square window corners               | Corners have a 3-in. radius instead of 1/2 in., and every window post stands directly on a hull frame.                                                                                                                      |

##### Answer to Jose's proposal for the bottom

Jose proposes 5/16-in. plate, 1/4-in. patches under the brackets, the M27 jig unchanged, and stiffeners still cut at the frames. **My answer is no, though he is right about one part of it.** The M27 bottom is too light for its 12-in. panels, and 5/16 plate would cure the dents. It would not cure the cracks:

- **The cut stiffeners would still be overloaded,** by about 25 percent under our standard. Run through in one piece at the new spacing, they work at 61 percent of their limit.

- **The patches move the crack.** They put a new hard edge on the plate. Aaron's report shows the cracked plate was full thickness, and the cracks came back after rewelding with the same bracket.

- **It is too heavy.** It adds about 360 lb, which would put the cabin floor just under the Owner's 8-in. minimum.

- **It is too late.** We have no 5/16 plate, and delivery is nine weeks.

- **The old jig does not fit this boat.** Only one window post in five would land on a frame.

At Jose's own rates the new arrangement costs 163 hours, about \$15,000, on the first boat and about \$9,500 on each later one. Warranty work on the M27s has averaged \$19,200 a boat so far. The weld procedures can stay as they are; I used their tested strengths in the design.

##### Before you sign

- **Road height.** The load stands 5.6 in. over 13 ft, which is 0.4 in. under the limit. The yard must measure it before the boat leaves, and nothing may be added to the roof.

- **Weight.** The boat can gain only about 310 lb beyond the 22,189 lb full load before the floor drops to its 8-in. minimum. The 450-lb builder's margin is already counted. I recommend weighing the hull before the interior goes in.

- **Speed.** At 22 knots and full load the motors have about 5 percent more thrust than the boat needs. That rests on ordinary allowances for wind and for scaling up the model, so it should be proved on trial.

- **Collision bulkhead.** It is 12.9 percent of the waterline length back from the bow. I placed it to the 5 to 15 percent range as I know the Coast Guard rule (46 CFR 179.310). The rule was not in our file, so the text should be checked first.

- **Trailer.** Cajon should shim the front 6 ft of its supports, where the bottom curves up away from them.

- **Cutting.** Jose can order plate today, but no metal may be cut until the Owner accepts the drawings.

Attached: M31_structure (4 sheets) and M31_calculations.

## M31\_structure.dxf

[Open the file](output/M31_structure.dxf) · CAD drawing (DXF), 777 KB

```
Drawing with 2,358 objects on the layers 0, Defpoints, HULL, HOUSE, STRUCT, CUT, SEAM, EQUIP, HIDDEN, CENTER, WATER, DIM, TEXT, BORDER, TABLE, VPORT
Text in the drawing:
DRAWN:                    CHECKED:                    OWNER ACCEPTANCE:
SCALE 1/2 IN. = 1 FT AT 36 X 24 IN.   UNITS: INCHES   MODEL SPACE FULL SIZE
DWG M31-S-01   SHEET 1 OF 4   REV 0   16 OCT 2026
LINES PLAN AND TABLE OF OFFSETS
36-PASSENGER LAKE FERRY, HULL M31, FOR PYRAMID COVE FERRY COMPANY
RUBIDOUX COACH & MARINE, INC., RIVERSIDE, CALIFORNIA
0
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
BASELINE
B 12
B 30
B 48
WL 12
WL 24
WL 36
WL 48
FULL-LOAD WATERLINE AT 22,189 LB: 21.3 IN. AT TRANSOM, 23.2 IN. AT STEM
SHEER
CHINE
CHINE MEETS STEM
AT X = 464.5
PROFILE
0
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
CL
WL 12
WL 24
WL 36
WL 48
HOUSE SIDE AT GUNWALE, STRAIGHT BETWEEN POSTS
SHEER
CHINE
WL 12
HALF-BREADTH PLAN
WL 12
WL 24
WL 36
WL 48
B 12
B 12
B 30
B 30
B 48
B 48
8, 9, 10
11
12
13
14
0 TO 7
DEADRISE 15 DEG, FRAME 0 TO 7-1/2
BODY PLAN
FRAMES 0 TO 7 LEFT, 8 TO 14 RIGHT
TABLE OF OFFSETS, INCHES, TO OUTSIDE OF PLATING
FRAME
X
KEEL HT
CHINE HB
CHINE HT
SHEER HB
SHEER HT
DEADRISE
WL 12
WL 24
WL 36
WL 48
B 12 HT
B 30 HT
B 48 HT
HOUSE HB
0
0
0.00
57.01
15.28
65.38
57.00
15.0
44.78
58.76
61.17
63.58
3.22
8.04
12.86
-
1
32
0.00
57.41
15.38
65.63
57.00
15.0
44.79
59.11
61.48
63.85
3.22
8.04
12.86
-
2
64
0.00
57.81
15.49
65.88
57.00
15.0
44.79
59.46
61.80
64.13
3.21
8.04
12.86
-
3
96
0.00
58.20
15.59
66.13
57.00
15.0
44.80
59.81
62.11
64.41
3.21
8.04
12.86
65.13
4
128
0.00
58.60
15.70
66.38
57.00
15.0
44.81
60.17
62.42
64.68
3.21
8.03
12.86
65.38
5
160
0.00
59.00
15.80
66.63
57.00
15.0
44.81
60.52
62.74
64.96
3.21
8.03
12.85
65.63
6
192
0.00
59.40
15.91
66.87
57.00
15.0
44.82
60.87
63.06
65.24
3.21
8.03
12.85
65.87
7
224
0.00
59.80
16.01
67.12
57.00
15.0
44.82
61.23
63.37
65.52
3.21
8.03
12.85
66.12
8
256
0.00
59.97
16.13
67.43
57.00
15.1
44.60
61.40
63.60
65.79
3.23
8.07
12.91
66.18
9
288
0.00
58.90
17.07
67.23
57.09
16.2
41.40
60.34
62.84
65.34
3.48
8.70
13.91
66.23
10
320
0.00
55.88
19.17
65.38
57.41
18.9
34.98
57.08
60.06
63.04
4.12
10.29
16.47
62.99
10.5
336
0.01
53.42
20.69
63.50
57.70
21.2
30.97
54.32
57.59
60.85
4.66
11.63
18.60
61.37
11
352
0.14
50.17
22.56
60.75
58.12
24.1
26.54
50.60
54.17
57.74
5.50
13.55
21.59
59.75
11.5
368
0.67
46.09
24.77
57.11
58.67
27.6
21.67
44.61
49.74
53.64
6.94
16.36
30.66
-
12
384
2.02
41.10
27.34
52.49
59.38
31.6
16.21
35.68
44.18
48.45
9.41
20.50
46.74
-
12.5
400
4.75
35.14
30.27
46.82
60.26
36.0
9.99
26.51
37.38
42.05
13.46
26.53
-
-
13
416
9.56
28.15
33.58
40.02
61.34
40.5
2.86
16.92
29.18
34.32
19.80
37.91
-
-
13.5
432
17.29
20.06
37.29
32.05
62.63
44.9
-
6.73
18.77
25.13
29.25
58.31
-
-
14
448
28.87
10.81
41.36
22.88
64.16
49.1
-
-
6.17
14.32
43.61
-
-
-
14.5
464
45.37
0.35
45.87
12.52
65.94
-
-
-
-
1.64
-
-
-
-
15
480
68.00
-
-
1.01
68.00
-
-
-
-
-
-
-
-
-
SAME, FEET - INCHES - SIXTEENTHS
FRAME
KEEL HT
CHINE HB
CHINE HT
SHEER HB
SHEER HT
0
0-0-0
4-9-0
1-3-4
5-5-6
4-9-0
1
0-0-0
4-9-7
1-3-6
5-5-10
4-9-0
2
0-0-0
4-9-13
1-3-8
5-5-14
4-9-0
3
0-0-0
4-10-3
1-3-9
5-6-2
4-9-0
4
0-0-0
4-10-10
1-3-11
5-6-6
4-9-0
5
0-0-0
4-11-0
1-3-13
5-6-10
4-9-0
6
0-0-0
4-11-6
1-3-14
5-6-14
4-9-0
7
0-0-0
4-11-13
1-4-0
5-7-2
4-9-0
8
0-0-0
4-11-15
1-4-2
5-7-7
4-9-0
9
0-0-0
4-10-14
1-5-1
5-7-4
4-9-1
10
0-0-0
4-7-14
1-7-3
5-5-6
4-9-7
10.5
0-0-0
4-5-7
1-8-11
5-3-8
4-9-11
11
0-0-2
4-2-3
1-10-9
5-0-12
4-10-2
11.5
0-0-11
3-10-1
2-0-12
4-9-2
4-10-11
12
0-2-0
3-5-2
2-3-5
4-4-8
4-11-6
12.5
0-4-12
2-11-2
2-6-4
3-10-13
5-0-4
13
0-9-9
2-4-2
2-9-9
3-4-0
5-1-5
13.5
1-5-5
1-8-1
3-1-5
2-8-1
5-2-10
14
2-4-14
0-10-13
3-5-6
1-10-14
5-4-3
14.5
3-9-6
0-0-6
3-9-14
1-0-8
5-5-15
15
5-8-0
-
-
0-1-0
5-8-0
NOTES
1. FRAME 0 IS THE TRANSOM. FRAMES AT 32 IN., NUMBERED FORWARD.
2. OFFSETS ARE TO THE OUTSIDE OF THE PLATING.
3. HULL FORM IS M31-B OF TR-26-118, AT FULL SIZE (X 8).
4. SHEER IS 3 IN. BELOW THE MODEL SHEER TO FRAME 7-1/2,
    RISING TO 68 IN. AT THE STEM. THE SIDE IS CUT DOWN
    ALONG ITS OWN LINE. THE HULL BELOW 28 IN. IS AS TESTED.
5. SECTIONS ARE STRAIGHT, KEEL TO CHINE AND CHINE TO SHEER.
6. STEM: HT = 68 X ((X - 320) / 160) ^ 3.84, FRAME 10 TO 15.
7. HOUSE HB IS AT THE GUNWALE. THE SIDE LEANS IN 2 IN. TO THE EAVE.
8. HB = HALF-BREADTH, HT = HEIGHT ABOVE BASELINE.
9. HALF STATIONS 10-1/2 TO 14-1/2 ARE FOR LOFTING ONLY.
10. TOPSIDE TWIST IS UNDER 3.2 DEG ACROSS THE SHEET AT ANY FRAME.
     SHEETS PULL IN COLD. NO FILLER IS NEEDED OR ALLOWED.
11. BOTTOM TWIST REACHES 12 DEG NEAR FRAME 11-1/2. TACK PLATE B2
     FROM AFT FORWARD AND KEEL FIRST.
DRAWN:                    CHECKED:                    OWNER ACCEPTANCE:
SCALE 3/8 IN. = 1 FT AT 36 X 24 IN.   UNITS: INCHES   MODEL SPACE FULL SIZE
DWG M31-S-01   SHEET 2 OF 4   REV 0   16 OCT 2026
STRUCTURAL PROFILE, PLANS AND SHELL PLATING
36-PASSENGER LAKE FERRY, HULL M31, FOR PYRAMID COVE FERRY COMPANY
RUBIDOUX COACH & MARINE, INC., RIVERSIDE, CALIFORNIA
INBOARD STRUCTURAL PROFILE AT CENTERLINE
0
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
FUEL TANK (BY OTHERS)
COLLISION BULKHEAD, FR 12,
12.9 % OF LENGTH AFT OF STEM AT WATERLINE
HOUSE FRONT AND BULKHEAD 11, 3/16
WT BULKHEAD, FR 2
WT BHD, FR 4
WT BHD, FR 6
SOLE 1/8 5086, TOP AT 31 IN. LEVEL FR 2 TO FR 11
WELL DECK 3/16,
26.5 IN.
LOW FLOOR, FR 5
KEEL BAR 4 X 3/8 ON EDGE
FULL FLOORS, FR 1, 3, 7, 8, 9, 10
ROOF BEAMS, FR 3 TO FR 11
A/C ON PADS
SHELL PLATING, STARBOARD SIDE (PORT OPPOSITE HAND)
RED LINES ARE SHELL SEAMS AND BUTTS. DASHED LINES ARE FRAMES AND SIDE LONGITUDINALS BEHIND THE PLATE.
0
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
S1
S2
S3
B1
B2
B3
H1
H2
W1
W2
W3
W4
BUTT, 8 IN. FWD OF FR 5
BUTT, 8 IN. AFT OF FR 12
BUTT, 8 IN. FWD OF FR 7
BUTT, 4 IN.
FWD OF FR 13
HOUSE SIDE BUTT ON POST, FR 9
GATE OPENING 28 IN.,
CORNERS R 3, BOTH SIDES
SIDE LONGLS L 2 X 2 X 3/16
BOTTOM PLAN: FRAMING PORT, SHELL PLATES STARBOARD
0
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
L1
L2
L3
L4
L5
B1
B2
B3
FLOOR 1/4
BHD 3/16
FLOOR 3/16
BHD 3/16
LOW FLOOR 1/4
BHD 3/16
FLOOR 1/4
FLOOR 1/4
FLOOR 1/4
FLOOR 1/4
BHD 3/16
BHD 3/16
RING 1/4
TRAILER BUNKS, 6 IN., CENTERED ON L3 AT 30 IN. (CAJON UNIT 41)
LONGLS L 3 X 2 X 1/4 AT 10 IN.,
CONTINUOUS TO THE CHINE
FORWARD OF FR 11 LONGLS GATHER IN:
NEVER OVER 10.9 IN. ON THE PLATE
KEEL SEAM ON
KEEL BAR
DECK PLAN: PLATING PORT, STRINGERS STARBOARD
0
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
WELL DECK 3/16
K1  SOLE 1/8 5086
K2  SOLE 1/8
K3
K4
FOREDECK 3/16  F1
F2
STRINGERS L 2 X 2 X 3/16
AT 10, 30, 50 OFF CENTER
GATE, PORT AND STARBOARD
64-IN. SPAN
OVER TANK
SHELL AND DECK PLATES (DEVELOPED SIZE, IN., NET)
MARK
QTY
MATERIAL
SIZE
CUT FROM
LOCATION
B1
2
1/4 5086-H116
233 X 62
PL-5086-250-72
FR 0 TO 7 + 8
B2
2
1/4 5086-H116
193 X 63
PL-5086-250-72
FR 7 + 8 TO 13 + 4
B3
2
1/4 5086-H116
57 X 34
FROM TRANSOM SHEET
FR 13 + 4 TO STEM
T
1
1/4 5086-H116
131 X 57
PL-5086-250-72
TRANSOM
S1
2
3/16 5086-H116
169 X 43
PL-5086-188-60
FR 0 TO 5 + 8
S2
2
3/16 5086-H116
210 X 42
PL-5086-188-60
FR 5 + 8 TO 12 - 8
S3
2
3/16 5086-H116
119 X 35
PL-5086-188-60, ONE SHEET
FR 12 - 8 TO STEM
K1-K4
6
1/8 5086-H116
232 AND 56 LONG
PL-5086-125-60
SOLE, SEAMS ON L AT 30
F1, F2
2
3/16 5086-H116
60 X 122, 60 X 84
PL-5086-188-60, ONE SHEET
FOREDECK
H1, H2
4
1/8 5086-H116
192 X 54, 65 X 54
PL-5086-125-60
HOUSE SIDE
R1-R4
4
1/8 5052-H32
70 OR 64 X 131
PL-5052-125-72
ROOF, SHEET 4
SHEETS TO DRAW FROM STOCK
STOCK NO.
SHEETS
ON HAND
FOR
PL-5086-250-72
5
8
B1, B2; TRANSOM + B3
PL-5086-250-60
3
22
FLOORS 1/4, KNEES, RING 13
PL-5086-188-60
10
31
SIDES, BHDS 2, 11, 12, FOREDECK, HOUSE FRONT, FLOOR 3
PL-5086-188-72
2
12
WELL DECK, BHDS 4 AND 6
PL-5086-375-60
1
5
FR 5 FLANGE, MOTOR PADS
PL-5086-125-60
8
26
SOLE, HOUSE SIDES AND AFT END
PL-5052-125-72
4
15
ROOF
MEMBERS (ALL 6061-T6, ALL ON HAND)
MEMBER
SECTION
STOCK NO.
BOTTOM LONGITUDINALS
L 3 X 2 X 1/4
EX-L-320-25
SIDE LONGLS, STRINGERS, BHD STIFFENERS, EAVE
L 2 X 2 X 3/16
EX-L-200-19
GUNWALE
L 4 X 3 X 5/16, 4 IN. INBOARD
EX-L-430-31
CHINE, FR 0 TO FR 12
CHINE EXTRUSION
EX-CHN-110
KEEL AND STEM BAR
FB 4 X 3/8 ON EDGE
EX-FB-400-38
FLOOR AND FRAME FLANGES
FB 2 X 1/4
EX-FB-200-25
RING 13 FLANGE, GATE SILL
FB 3 X 3/8
EX-FB-300-38
HOUSE POSTS, MULLIONS, DOOR POSTS
RT 3 X 2 X 1/4
EX-RT-321-25
WINDOW HEADER
RT 2-1/2 X 1-1/2 X 3/16
EX-RT-251-19
WINDOW SILL, A/C CARLING
RT 2 X 1 X 1/8
EX-RT-211-12
ROOF BEAMS
TWO L 2-1/2 X 2 X 1/4
EX-L-250-25
NOTES
1. PLATE 5086-H116 EXCEPT ROOF 5052-H32. EXTRUSIONS 6061-T6. FILLER ER5356. WELD TO RCM-PQR-31.
2. ALL LONGITUDINALS ARE CONTINUOUS. CUT NO LONGITUDINAL AT A FLOOR, FRAME OR BULKHEAD. SEE DETAIL 1.
3. SHELL BUTTS: FULL PENETRATION, BACK-GOUGED, AT QUARTER-SPAN, NOT ON A FRAME. GRIND BOTTOM BUTTS
    FLUSH OUTSIDE BETWEEN 26 AND 34 IN. OFF CENTER, WHERE THE BUNKS BEAR.
4. WATERTIGHT: BULKHEADS 2, 4, 6, 12 AND THE SOLE AND WELL DECK. TEST BY HOSE, OR BY SOAP AND LOW-PRESSURE AIR.
5. CHINE EXTRUSION IS GOOD FOR 110 TO 150 DEG. THE ANGLE IS 116 DEG AFT AND 141 DEG AT FR 12.
    FORWARD OF FR 12 BUTT THE PLATES ON A 2 X 1/4 BACKING BAR.
6. TRANSVERSE CROSSINGS OF BOTTOM LONGITUDINALS, FR 1 TO FR 14: 126.
7. CARRIER TO PACK THE BUNKS WITH A TAPER FROM FR 8 TO X = 330. THE BOTTOM RISES 3 IN. THERE AT 30 IN. OFF CENTER.
8. SOLE DRAINS AFT AND OUTBOARD THROUGH SCUPPERS AT THE GATES, SILL LEVEL WITH THE SOLE.
9. NO METAL TO BE CUT BEFORE THE OWNER ACCEPTS THE DRAWINGS (PCF-SP-04, 6.1).
DRAWN:                    CHECKED:                    OWNER ACCEPTANCE:
SCALE 1/2 IN. = 1 FT, DETAILS AS MARKED AT 36 X 24 IN.   UNITS: INCHES   MODEL SPACE FULL SIZE
DWG M31-S-01   SHEET 3 OF 4   REV 0   16 OCT 2026
FRAMES, BULKHEADS AND CONNECTION DETAILS
36-PASSENGER LAKE FERRY, HULL M31, FOR PYRAMID COVE FERRY COMPANY
RUBIDOUX COACH & MARINE, INC., RIVERSIDE, CALIFORNIA
TYPICAL FRAME, FR 7 TO 10
LOOKING FORWARD. HOUSE POST AND BEAM AT FR 3, 5, 7, 9, 11; BEAM ONLY AT 4, 6, 8, 10
A/C
6'-6" CLEAR OVER AISLE
POST RT
3 X 2 X 1/4
ROOF BEAM TWO
L 2-1/2 X 2 X 1/4
SIDE FRAME WEB
4 X 3/16 + FB 2 X 1/4
SIDE 3/16
FLOOR 1/4 WEB,
FLANGE FB 2 X 1/4
L 3 X 2 X 1/4 AT 10
BOTTOM 1/4
FR 5, LOW FLOOR IN FUEL SPACE
FR 3 AND FR 1: FULL FLOORS AS TYPICAL; FR 1 TOP AT 24.3, WEB 1/4; FR 3 WEB 3/16
TANK ENVELOPE, 180 GAL (BY OTHERS)
WEB 12 X 1/4,
FLANGE 6 X 3/8
WING 1/4
STRINGERS SPAN 64 IN.
FR 4 TO FR 6
WT BULKHEADS, FR 4 AND FR 6
3/16 PLATE TO THE SOLE. LONGITUDINALS PASS THROUGH FULL COLLARS, DETAIL 1B
STIFFENERS L 2 X 2 X 3/16 AT 20 IN.,
ENDS WELDED TO LONGL AND STRINGER
WATERTIGHT ALL ROUND
WT BULKHEAD, FR 2
3/16 PLATE TO THE GUNWALE. FULL-HEIGHT, WELL SIDE AND LANDING SIDE
STIFFENERS L 2 X 2 X 3/16 AT 10 IN.
WELL DECK, AFT FACE
SOLE, FWD FACE
TRANSOM, FR 0
1/4 PLATE, LOOKING FORWARD
PAD 3/8,
16 X 15
KNEE 1/4, FOUR
WELL DECK
BULKHEAD 11 (HOUSE FRONT ABOVE, SHEET 4)
3/16 PLATE. NOT WATERTIGHT; ACCESS PLATE BOLTED
COLLISION BULKHEAD, FR 12
3/16 PLATE TO THE FOREDECK. NO OPENINGS. X = 384 IN.
HORIZONTAL L 2 X 2
AT MID-HEIGHT
L 2 X 2 X 3/16 AT 12
RING FRAME, FR 13
FR 14 IS A 3/16 DIAPHRAGM WITH ONE 12-IN. HOLE
WEB 6 X 1/4,
FLANGE FB 3 X 3/8
WEB 4 X 3/16,
FB 2 X 1/4
BEAM L 3 X 2 X 1/4
WELDING AND DETAIL NOTES
1. NO BRACKET, STIFFENER OR DOUBLER MAY END ON BARE SHELL PLATE.
    EVERY MEMBER ENDS ON ANOTHER MEMBER.
2. FLOORS, FRAMES AND BULKHEADS TO SHELL: 3/16 DOUBLE FILLET,
    CONTINUOUS. WRAP EVERY END.
3. LONGITUDINALS TO SHELL: 3/16 DOUBLE FILLET, CONTINUOUS FR 5
    TO STEM AND WITHIN 6 IN. OF ANY CROSSING; ELSEWHERE 3 IN.
    IN 6, STAGGERED.
4. STRINGERS AND ROOF BEAMS TO PLATE: 1/8 FILLET, 2 IN 6.
5. SLOTS: SAW OR ROUT, RADIUS 3/4 AT TOP. DEBURR AND ROUND
    EDGES 1/32. NO PLASMA EDGE LEFT AS CUT.
6. DRAIN HOLES R 1-1/2 AT THE KEEL BAR, FULL FLOORS ONLY.
7. DRESS SMOOTH THE FILLET TOES AT SLOTS, FR 2 TO FR 10.
DETAIL 1  LONGITUDINAL THROUGH FLOOR (4 X)
A: COLLARS BOTH SIDES AT L4 AND L5, ONE SIDE ELSEWHERE.   B: WATERTIGHT, FULL COLLAR
A  FR 1, 3, 5, 7 TO 10
WEB OF LONGL WELDED
TO EDGE OF SLOT,
3/16 BOTH SIDES
COLLAR 3/16,
LAPS 1 IN.
R 3/4
B  WT BHD
COLLAR 3/16,
WELDED ALL ROUND,
BOTH SIDES
C  SIDE VIEW
LONGL RUNS
THROUGH.
NEVER CUT.
FLOOR

… (the rest is in the original file)
```

## M31\_structure.pdf

[Open the file](output/M31_structure.pdf) · PDF, 2.4 MB

4 drawn or scanned pages (2,461 KB).
