# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Area200\_NF\_Process\_Design\_Calculations.xlsx

[Open the file](output/Area200_NF_Process_Design_Calculations.xlsx) · Excel workbook, 297 KB

**Sheet: Summary**

| Area 200 nanofiltration system - process design calculations |   |   |   |   |   |
|---|---|---|---|---|---|
| Lindahl Chrome Site, Boise, Idaho. 30 percent submittal. Companion drawing: PFD-200. Basis: SE-2217-BOD-02 Rev. 1. |   |   |   |   |   |
| A. Design selected |   |   |   |   |   |
| Item | Value | Units |   | Sheet | Reason |
| Recovery | 0.8 |   |   | 4\_Recovery | Floor 79.2 % (50 gpm at T-301). Ceiling 81.25 % (13 gfd with 54 elements). Pilot ran clean at 80 % for 18 days and scaled at 85 %. |
| Permeate / concentrate | 192 / 48 | gpm |   | 4\_Recovery | From 240 gpm feed |
| Operating pH | 7.6 | SU |   | 5\_pH\_Chem | As received, no acid. Acid is not needed for scale and would raise chromium passage above the permeate limit. |
| Antiscalant AquaHold 2140 | 3 | mg/L |   | 5\_pH\_Chem | Supplier dose for 75 to 82 % recovery, as piloted. 0.90 gal/d. |
| Array | 6:3 x 6 | vessels x elements |   | 6\_Array | Least element count at 13 gfd, brine flow above 14 gpm per vessel, skid fits the bay |
| NX-400 elements | 54 |   |   | 6\_Array | Nine vessels, 300 psig, side-ported |
| Average flux | 12.8 | gfd |   | 6\_Array | Limit 13 |
| P-201 feed pump | 240 gpm, 108 psi |   |   | 9\_Pumps\_Filter | Year 3 case |
| P-201 motor | 25 | hp |   | 9\_Pumps\_Filter | Next size above 1.10 x brake horsepower |
| P-202 booster pump | 104 gpm, 20 psi |   |   | 9\_Pumps\_Filter | Year 3 case. Without it the stage flux ratio would exceed 1.3. Start-up needs a little more pressure, so select the pump for 25 psi. |
| P-202 motor | 3 | hp |   | 9\_Pumps\_Filter | Covers both cases |
| F-201 cartridge filter | 18 x 40 in | 5 micron |   | 9\_Pumps\_Filter | 3.3 gpm per 10 in, guide range 3 to 4 |
| B. Results against the Basis of Design |   |   |   |   |   |
| Parameter | Start-up | End of year 3 | Limit | Result | Remark |
| Permeate total chromium, mg/L | 0.0498 | 0.0646 | 0.1 | PASS | Pilot composite was 0.107 at 80 % because of concentrate recycle. See sheet 3, section 3.4. |
| Permeate PFOS, ng/L | 11.5577 | 14.992 | 25 | PASS |   |
| Permeate PFOA, ng/L | 1.5196 | 1.9663 | 10 | PASS |   |
| Permeate nitrate as N, mg/L | 5.995 | 6.8432 | 10 | PASS | Passes the membrane in large part. The feed itself is below the limit. |
| Permeate sulfate, mg/L | 12.327 | 15.9684 | 250 | PASS |   |
| Permeate chloride, mg/L | 59.9739 | 71.8969 | 250 | PASS |   |
| Permeate TDS, mg/L | 269.9 | 330.353 | 500 | PASS | Sum of ions |
| Concentrate flow, gpm | 48 | 48 | 50 | PASS |   |
| Concentrate total chromium, mg/L | 10.2449 | 10.1859 | 15 | PASS | Above 5.0 mg/L: D007. Double-contained pipe from the skid to T-301. |
| Gypsum, % of saturation | 1.688 |   | 2.3 | PASS | Start-up governs. The pilot scaled at 85 % when this was about 229 %. |
| Barium sulfate, % of saturation | 34.6383 |   | 60 | PASS | Start-up governs |
| Silica, mg/L | 83.8421 |   | 160 | PASS | Start-up governs |
| LSI | 1.9911 |   | 2.5 | PASS | Start-up governs, 15 deg C |
| Lead element flux, gfd | 16.7267 | 15.8629 | 17 | PASS | Close to the limit at start-up. Bring new membrane up to flow slowly. |
| All checks on sheet 11\_Checks |   |   |   | PASS |   |
| C. Assumptions and points to confirm |   |   |   |   |   |
| 1. Skid end clearance. The 22 ft 6 in skid leaves 18 in of the 24 ft bay. Elements are 40 in long and load from the end. About 4 ft is needed at one end (door, wall panel or aisle). Snowbank to confirm. |   |   |   |   |   |
| 2. Concentrate load on the existing plant. Total chromium to T-301 is about 2.8 times the present load from EW-1 at 50 gpm, and so is PFOS to IX-501 (section D). The concentrate also leaves the skid above gypsum saturation and will gain sulfate from the ferrous sulfate. BOD Sec. 5 accepts the … |   |   |   |   |   |
| 3. Standby. BOD Sec. 7 waives standby for the skid. P-201, P-202 and F-201 are taken as part of it and have no installed spare. |   |   |   |   |   |
| 4. P-202 is sized on year 3 as BOD Sec. 7 asks, but start-up needs about 4 psi more. The pump should be selected for 25 psi with the VFD. The 3 hp motor covers both. |   |   |   |   |   |
| 5. Static mixer loss of 1 psi and fluoride passage equal to chloride are assumed. Neither changes a selection. |   |   |   |   |   |
| 6. Passage and specific flux are pilot means at 13 gfd and 13 to 14 deg C. Passage is held the same for every element. Pilot phase 4 (scaled) is left out. |   |   |   |   |   |
| 7. The chromium limit applies to the combined permeate. Stage 2 permeate alone reaches about 0.105 mg/L by year 3, so samples from stage 2 vessel ports can read above 0.10 mg/L while the plant is in compliance. |   |   |   |   |   |
| 8. On every stop the skid needs a low-pressure flush with feed water, held to 50 gpm or less at TP-2, because the brine is above gypsum saturation. Set out in the control narrative at 60 percent. |   |   |   |   |   |
| D. Load on the existing concentrate train |   |   |   |   |   |
| Item | Present, EW-1 50 gpm | NF concentrate, year 3 | Ratio | Units | Basis |
| Total chromium | 2.124 | 5.8753 | 2.7662 | lb/d | EW-1 average of the last four rounds |
| PFOS | 288.22 | 797.399 | 2.7666 | mg/d | Same |
| E. Sheets |   |   |   |   |   |
| Inputs | Every typed input with its source |   |   |   |   |
| 2\_Influent | Design influent |   |   |   |   |
| 3\_Pilot | Specific flux and solute passage |   |   |   |   |
| 4\_Recovery | Recovery selection and scale check |   |   |   |   |
| 5\_pH\_Chem | Operating pH and antiscalant |   |   |   |   |
| 6\_Array | Array and element count |   |   |   |   |
| 7\_Pumping | Stage flux balance, booster against back pressure |   |   |   |   |
| 8a\_Startup, 8b\_Year3 | Element-by-element calculation, final pass. Passes 1 to 3 are on 8a\_Iteration and 8b\_Iteration |   |   |   |   |
| 8c\_Stage\_Results | Stage by stage flows, pressures, flux and concentrations, both cases |   |   |   |   |
| 9\_Pumps\_Filter | Pump duties, motors, cartridge filter, control valve |   |   |   |   |
| 10\_Streams | Stream table printed on PFD-200 |   |   |   |   |
| 11\_Checks | Limits, balances and cross-checks |   |   |   |   |
| Data\_EW, Data\_Pilot\_Lab, Data\_Pilot\_Log | Source data, unchanged |   |   |   |   |

**Sheet: Inputs**

| 1. Inputs, with source |   |   |   |   |
|---|---|---|---|---|
| Yellow cells with blue text are typed inputs. Everything else in the workbook is calculated. Green text is a value read from another sheet. |   |   |   |   |
| 1.1 Flow and battery limits |   |   |   |   |
| Item | Name used in formulas | Value | Unit | Source or reason |
| EW-1 design rate | Q\_EW1 | 70 | gpm | BOD-02 Rev. 1, Sec. 3 |
| EW-2 design rate | Q\_EW2 | 55 | gpm | BOD-02 Rev. 1, Sec. 3 |
| EW-3 design rate | Q\_EW3 | 45 | gpm | BOD-02 Rev. 1, Sec. 3 |
| EW-4 design rate | Q\_EW4 | 40 | gpm | BOD-02 Rev. 1, Sec. 3 |
| EW-5 design rate | Q\_EW5 | 30 | gpm | BOD-02 Rev. 1, Sec. 3 |
| NF feed flow | Q\_feed | 240 | gpm | Sum of well rates; equals the 240 gpm of BOD-02 Rev. 1, Sec. 3 |
| Feed pressure at TP-1 | P\_TP1 | 30 | psig | BOD-02 Rev. 1, Sec. 2; PFD-100 |
| Concentrate pressure at TP-2 | P\_TP2 | 10 | psig | BOD-02 Rev. 1, Sec. 2 |
| Permeate pressure at TP-3 | P\_TP3 | 20 | psig | BOD-02 Rev. 1, Sec. 2 |
| Maximum concentrate flow at TP-2 | Qc\_max | 50 | gpm | BOD-02 Rev. 1, Sec. 2 and 5 |
| Maximum total chromium in concentrate | CrC\_max | 15 | mg/L | BOD-02 Rev. 1, Sec. 5 |
| D007 threshold, total chromium | Cr\_D007 | 5 | mg/L | BOD-02 Rev. 1, Sec. 5 |
| 1.2 Permeate criteria (combined permeate at TP-3, end of year 3) |   |   |   |   |
| Item | Name used in formulas | Value | Unit | Source or reason |
| Chromium, total | Lim\_Cr | 0.1 | mg/L | BOD-02 Rev. 1, Sec. 4 |
| PFOS | Lim\_PFOS | 25 | ng/L | BOD-02 Rev. 1, Sec. 4 |
| PFOA | Lim\_PFOA | 10 | ng/L | BOD-02 Rev. 1, Sec. 4 |
| Nitrate as N | Lim\_NO3 | 10 | mg/L | BOD-02 Rev. 1, Sec. 4 |
| Sulfate | Lim\_SO4 | 250 | mg/L | BOD-02 Rev. 1, Sec. 4 |
| Chloride | Lim\_Cl | 250 | mg/L | BOD-02 Rev. 1, Sec. 4 |
| Total dissolved solids | Lim\_TDS | 500 | mg/L | BOD-02 Rev. 1, Sec. 4 |
| 1.3 Design choices (change these to test alternatives) |   |   |   |   |
| Item | Name used in formulas | Value | Unit | Source or reason |
| System recovery | Recov | 0.8 | fraction | Chosen on sheet 4\_Recovery. Use 0.75 to 0.86 so that sheet 4 and the dose table still apply. |
| Stage 1 to stage 2 average flux ratio, both cases | Ratio | 1.2 | - | Chosen on sheet 7\_Pumping. Booster P-202 is adjusted to hold it. |
| Stage 1 vessels | Nv\_1 | 6 | - | Chosen on sheet 6\_Array |
| Stage 2 vessels | Nv\_2 | 3 | - | Chosen on sheet 6\_Array |
| Elements per vessel | Ne | 6 | - | Chosen on sheet 6\_Array. The element sheets are laid out for six; do not change here without relaying them. |
| Feed pH | pH\_op | 7.6 | SU | As received, no acid. Chosen on sheet 5\_pH\_Chem. |
| Cartridges in F-201 | N\_cart | 18 | - | Chosen on sheet 9\_Pumps\_Filter |
| Cartridge length | L\_cart | 40 | in | Standard length |
| 1.4 Operating cases |   |   |   |   |
| Item | Name used in formulas | Value | Unit | Source or reason |
| Feed temperature, start-up case | T\_SU | 15 | deg C | BOD-02 Rev. 1, Sec. 7 |
| Feed temperature, end of year 3 case | T\_Y3 | 12.5 | deg C | BOD-02 Rev. 1, Sec. 6 and 7 |
| Flow factor, new membrane | FF\_SU | 1 | - | New membrane by definition |
| Flow factor, end of year 3 | FF\_Y3 | 0.8 | - | NX-TDG-07 Rev. C, Sec. 3, well water |
| Solute passage factor, new membrane | PF\_SU | 1 | - | New membrane by definition |
| Solute passage factor, end of year 3 | PF\_Y3 | 1.3 | - | NX-TDG-07 Rev. C, Sec. 3, well water |
| 1.5 Element data, limits and guidelines |   |   |   |   |
| Item | Name used in formulas | Value | Unit | Source or reason |
| Active area per element | Area | 400 | sq ft | NX-TDG-07 Rev. C, Sec. 1 |
| Maximum average system flux | J\_max | 13 | gfd | BOD-02 Rev. 1, Sec. 7 (governs over guide range 12 to 16) |
| Maximum lead element flux | Jlead\_max | 17 | gfd | NX-TDG-07 Rev. C, Sec. 3, well water |
| Maximum element recovery | y\_max | 0.17 | fraction | NX-TDG-07 Rev. C, Sec. 3, well water |
| Minimum concentrate flow per vessel | Qcv\_min | 14 | gpm | NX-TDG-07 Rev. C, Sec. 3, well water |
| Maximum feed flow per vessel | Qfv\_max | 75 | gpm | NX-TDG-07 Rev. C, Sec. 2 |
| Maximum stage flux ratio | Ratio\_max | 1.3 | - | NX-TDG-07 Rev. C, Sec. 3 |
| Maximum polarization factor | beta\_max | 1.2 | - | NX-TDG-07 Rev. C, Sec. 4 |
| Maximum pressure drop per element | dPe\_max | 13 | psi | NX-TDG-07 Rev. C, Sec. 2 |
| Maximum pressure drop per vessel | dPv\_max | 50 | psi | NX-TDG-07 Rev. C, Sec. 2 |
| Vessel pressure rating | P\_vessel | 300 | psig | NX-TDG-07 Rev. C, Sec. 7 (element limit is 600 psig) |
| Iron plus manganese limit, aerated feed | FeMn\_max | 0.05 | mg/L | NX-TDG-07 Rev. C, Sec. 2 |
| Skid length, six elements per vessel | Len\_6 | 22.5 | ft | NX-TDG-07 Rev. C, Sec. 7 (22 ft 6 in) |
| Skid length, seven elements per vessel | Len\_7 | 25.8333 | ft | NX-TDG-07 Rev. C, Sec. 7 (25 ft 10 in) |
| Length of open bay | Len\_bay | 24 | ft | BOD-02 Rev. 1, Sec. 6 |

… (60 more rows in the original file)

**Sheet: 2\_Influent**

| 2. Design influent |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Flow-weighted blend of the five wells, rounds Q3-25 to Q2-26 (BOD Sec. 3). Results are read from sheet Data\_EW, which is the monitoring export unchanged. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.1 Value for each round, parameters taken as the mean (sample and field duplicate averaged first) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parameter | Units | EW-1 | EW-1 | EW-1 | EW-1 | EW-2 | EW-2 | EW-2 | EW-2 | EW-3 | EW-3 | EW-3 | EW-3 | EW-4 | EW-4 |
|   |   | Q3-25 | Q4-25 | Q1-26 | Q2-26 | Q3-25 | Q4-25 | Q1-26 | Q2-26 | Q3-25 | Q4-25 | Q1-26 | Q2-26 | Q3-25 | Q4-25 |
| Calcium, dissolved | mg/L | 136 | 142 | 134 | 141 | 122 | 136 | 132 | 125.5 | 123 | 118 | 124 | 121 | 115 | 113 |
| Magnesium, dissolved | mg/L | 37.3 | 38.8 | 38.9 | 36.5 | 36.65 | 37.3 | 35.8 | 39.7 | 33.3 | 33.5 | 33.7 | 33.7 | 33.8 | 34.5 |
| Sodium, dissolved | mg/L | 190 | 175.5 | 182 | 187 | 182.5 | 162 | 157 | 179.5 | 127 | 146 | 136 | 145 | 121 | 111 |
| Potassium, dissolved | mg/L | 6.44 | 6.5 | 6.53 | 6.6 | 6.13 | 6.06 | 6.3 | 6.09 | 5.84 | 5.35 | 5.74 | 5.7 | 5.52 | 5.47 |
| Barium, dissolved | ug/L | 30.7 | 30.75 | 30.5 | 30.8 | 26.4 | 28.4 | 27.7 | 28.95 | 26.6 | 25.3 | 24.5 | 25.8 | 22.4 | 22.7 |
| Alkalinity, bicarbonate (as HCO3) | mg/L | 254 | 250.5 | 254 | 254 | 256.5 | 244 | 242 | 253.5 | 239 | 239 | 241 | 240 | 244 | 234 |
| Sulfate | mg/L | 493 | 489 | 479 | 498 | 440 | 439 | 428 | 465.5 | 352 | 370 | 368 | 366 | 322 | 308 |
| Chloride | mg/L | 111 | 118 | 118 | 118 | 110 | 116 | 106 | 111 | 93.9 | 100 | 97.8 | 97.7 | 90.9 | 91.3 |
| Nitrate as N | mg/L | 6.8 | 6.625 | 6.72 | 6.43 | 7.39 | 7.37 | 7.15 | 7.36 | 7.92 | 8.08 | 7.94 | 8 | 8.13 | 7.91 |
| Fluoride | mg/L | 0.473 | 0.5475 | 0.567 | 0.416 | 0.546 | 0.563 | 0.435 | 0.563 | 0.422 | 0.527 | 0.504 | 0.423 | 0.519 | 0.481 |
| Silica, dissolved (as SiO2) | mg/L | 36.1 | 37.6 | 36.6 | 37.3 | 39.1 | 37.8 | 37.8 | 36.9 | 39.1 | 38.3 | 40.1 | 38 | 40.4 | 41.1 |
| Iron, dissolved | mg/L | 0.0312 | 0.0331 | 0.0298 | 0.0444 | 0.0234 | 0.02 | 0.0221 | 0.02 | 0.02 | 0.0237 | 0.028 | 0.02 | 0.0319 | 0.0419 |
| Manganese, dissolved | mg/L | 0.0021 | 0.0036 | 0.0089 | 0.0049 | 0.0073 | 0.0062 | 0.0034 | 0.002 | 0.002 | 0.0038 | 0.0025 | 0.0073 | 0.0024 | 0.0021 |
| Total dissolved solids | mg/L | 1200 | 1180 | 1190 | 1200 | 1145 | 1100 | 1060 | 1160 | 930 | 940 | 960 | 990 | 890 | 850 |
| pH (field) | SU | 7.52 | 7.51 | 7.55 | 7.5 | 7.59 | 7.59 | 7.6 | 7.64 | 7.6 | 7.61 | 7.66 | 7.62 | 7.71 | 7.66 |
| Temperature (field) | deg C | 13.4 | 13.7 | 13.4 | 13.3 | 13.4 | 13.4 | 13.4 | 13.3 | 13.2 | 13 | 12.7 | 13.5 | 12.8 | 12.7 |
| 2.2 Value for each round, parameters taken as the maximum (higher of sample and field duplicate) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parameter | Units | EW-1 | EW-1 | EW-1 | EW-1 | EW-2 | EW-2 | EW-2 | EW-2 | EW-3 | EW-3 | EW-3 | EW-3 | EW-4 | EW-4 |
|   |   | Q3-25 | Q4-25 | Q1-26 | Q2-26 | Q3-25 | Q4-25 | Q1-26 | Q2-26 | Q3-25 | Q4-25 | Q1-26 | Q2-26 | Q3-25 | Q4-25 |
| Chromium, hexavalent | ug/L | 3710 | 3520 | 3320 | 3380 | 2520 | 2220 | 2320 | 2490 | 919 | 827 | 813 | 845 | 333 | 302 |
| Chromium, total dissolved | ug/L | 3750 | 3580 | 3350 | 3460 | 2570 | 2270 | 2360 | 2540 | 931 | 846 | 828 | 863 | 340 | 304 |
| PFOS | ng/L | 1110 | 1010 | 1020 | 1090 | 795 | 706 | 761 | 780 | 271 | 243 | 265 | 275 | 96.1 | 79.9 |
| PFOA | ng/L | 60.2 | 58.1 | 60.7 | 60.5 | 46.3 | 44.7 | 43.8 | 48.6 | 21.4 | 22.9 | 23.1 | 23.4 | 8.91 | 8.55 |
| n/s = not sampled. EW-5 was first sampled in Q4-25, so it has three rounds. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.3 Well values and flow-weighted blend |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parameter | Units | EW-1 | EW-2 | EW-3 | EW-4 | EW-5 | Blend | Rule |   |   |   |   |   |   |   |
| Design rate | gpm | 70 | 55 | 45 | 40 | 30 | 240 | sum |   |   |   |   |   |   |   |
| Calcium, dissolved | mg/L | 138.25 | 128.875 | 121.5 | 111.75 | 124.667 | 126.846 | mean |   |   |   |   |   |   |   |
| Magnesium, dissolved | mg/L | 37.875 | 37.3625 | 33.55 | 33.3125 | 34.8333 | 35.806 | mean |   |   |   |   |   |   |   |
| Sodium, dissolved | mg/L | 183.625 | 170.25 | 138.5 | 120.25 | 146.667 | 156.917 | mean |   |   |   |   |   |   |   |
| Potassium, dissolved | mg/L | 6.5175 | 6.145 | 5.6575 | 5.5438 | 5.9033 | 6.0318 | mean |   |   |   |   |   |   |   |
| Barium, dissolved | ug/L | 30.6875 | 27.8625 | 25.55 | 23.6625 | 27.5 | 27.5076 | mean |   |   |   |   |   |   |   |
| Alkalinity, bicarbonate (as HCO3) | mg/L | 253.125 | 249 | 239.75 | 238 | 241.333 | 245.677 | mean |   |   |   |   |   |   |   |
| Sulfate | mg/L | 489.75 | 443.125 | 364 | 318 | 403 | 416.018 | mean |   |   |   |   |   |   |   |
| Chloride | mg/L | 116.25 | 110.75 | 97.35 | 89.5625 | 101.467 | 105.15 | mean |   |   |   |   |   |   |   |
| Nitrate as N | mg/L | 6.6437 | 7.3175 | 7.985 | 8.045 | 6.3033 | 7.2406 | mean |   |   |   |   |   |   |   |
| Fluoride | mg/L | 0.5009 | 0.5268 | 0.469 | 0.5246 | 0.5527 | 0.5113 | mean |   |   |   |   |   |   |   |
| Silica, dissolved (as SiO2) | mg/L | 36.9 | 37.9 | 38.875 | 40.225 | 38.7 | 38.2786 | mean |   |   |   |   |   |   |   |
| Iron, dissolved | mg/L | 0.0346 | 0.0214 | 0.0229 | 0.0338 | 0.033 | 0.0291 | mean |   |   |   |   |   |   |   |
| Manganese, dissolved | mg/L | 0.0048 | 0.0047 | 0.0039 | 0.0037 | 0.0055 | 0.0045 | mean |   |   |   |   |   |   |   |
| Total dissolved solids | mg/L | 1192.5 | 1116.25 | 955 | 882.5 | 1010 | 1056.02 | mean |   |   |   |   |   |   |   |
| pH (field) | SU | 7.52 | 7.605 | 7.6225 | 7.67 | 7.6167 | 7.5958 | mean |   |   |   |   |   |   |   |
| Temperature (field) | deg C | 13.45 | 13.375 | 13.1 | 12.825 | 13.1 | 13.2193 | mean |   |   |   |   |   |   |   |
| Chromium, hexavalent | ug/L | 3710 | 2520 | 919 | 334 | 1350 | 2056.31 | max |   |   |   |   |   |   |   |
| Chromium, total dissolved | ug/L | 3750 | 2570 | 931 | 347 | 1390 | 2088.85 | max |   |   |   |   |   |   |   |
| PFOS | ng/L | 1110 | 795 | 275 | 96.1 | 384 | 621.517 | max |   |   |   |   |   |   |   |
| PFOA | ng/L | 60.7 | 48.6 | 23.4 | 8.91 | 33.3 | 38.8767 | max |   |   |   |   |   |   |   |
| 2.4 Design influent used in all later sheets, with ion balance |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parameter | Units | Design value | Formula weight | Charge | meq/L | TDS factor | mg/L as ion | Remark |   |   |   |   |   |   |   |
| Calcium, dissolved | mg/L | 126.846 | 40.078 | 2 | 6.33 | 1 | 126.846 |   |   |   |   |   |   |   |   |
| Magnesium, dissolved | mg/L | 35.806 | 24.305 | 2 | 2.9464 | 1 | 35.806 |   |   |   |   |   |   |   |   |
| Sodium, dissolved | mg/L | 156.917 | 22.99 | 1 | 6.8254 | 1 | 156.917 |   |   |   |   |   |   |   |   |
| Potassium, dissolved | mg/L | 6.0318 | 39.098 | 1 | 0.1543 | 1 | 6.0318 |   |   |   |   |   |   |   |   |
| Barium, dissolved | ug/L | 27.5076 | 137.33 | 2 | 0.0004 | 0.001 | 0.0275 | Reported in ug/L; factor converts to mg/L |   |   |   |   |   |   |   |
| Alkalinity, bicarbonate (as HCO3) | mg/L | 245.677 | 61.017 | -1 | 4.0264 | 1 | 245.677 | Counted in full (guide Sec. 4) |   |   |   |   |   |   |   |

… (17 more rows and more columns in the original file)

**Sheet: 3\_Pilot**

| 3. Pilot PT-26-04: specific flux and solute passage |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Laboratory results are read from sheet Data\_Pilot\_Lab and the operating log from Data\_Pilot\_Log. |   |   |   |   |   |   |   |   |   |   |
| 3.1 Specific flux at 25 deg C |   |   |   |   |   |   |   |   |   |   |
| Phase | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Design | Phases used | Remark |
| System recovery | 50 | 69.9667 | 80 | 84.9714 | 79.925 | 79.95 | 79.95 |   |   |   |
| Feed pH | 7.604 | 7.5983 | 7.61 | 7.6114 | 6.9975 | 6.6 | 7.5875 |   |   |   |
| Average flux, gfd (log) | 12.98 | 12.9667 | 12.96 | 12.9857 | 12.975 | 12.9 | 13 |   |   |   |
| Specific flux, gfd/psi (log) | 0.3572 | 0.3555 | 0.3542 | 0.3336 | 0.354 | 0.3525 | 0.3513 | 0.3541 | 1-3, 5-7 | Phase 4 is left out: the element scaled with gypsum at 85 % |
| Specific flux recalculated, gfd/psi | 0.3571 | 0.3553 | 0.3541 | 0.3335 | 0.3537 | 0.3528 | 0.3513 | 0.354 |   | From permeate flow, area, temperature and NDP. Agrees with the log. |
| Specific flux, last day of phase, gfd/psi | 0.356 | 0.356 | 0.353 | 0.298 | 0.354 | 0.353 | 0.35 |   |   | Flat at 80 % over 18 days in two runs; fell about 16 % in seven days at 85 % |
| 3.2 Solute passage SP = Cperm / average of vessel feed and concentrate (guide Sec. 4, short vessel) |   |   |   |   |   |   |   |   |   |   |
| Analyte | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Design | Phases used | Remark |
| Calcium, dissolved | 0.0737 | 0.0746 | 0.0744 | 0.0744 | 0.0733 | 0.0752 | 0.0744 | 0.0743 | 1-3, 7 |   |
| Magnesium, dissolved | 0.0554 | 0.0536 | 0.0549 | 0.0548 | 0.0539 | 0.054 | 0.0539 | 0.0544 | 1-3, 7 |   |
| Sodium, dissolved | 0.1956 | 0.2 | 0.2 | 0.1992 | 0.1998 | 0.2005 | 0.1988 | 0.1986 | 1-3, 7 |   |
| Potassium, dissolved | 0.2974 | 0.2955 | 0.3004 | 0.3024 | 0.2969 | 0.2992 | 0.2943 | 0.2969 | 1-3, 7 |   |
| Barium, dissolved | 0.0594 | 0.0598 | 0.0604 | 0.0597 | 0.06 | 0.058 | 0.0586 | 0.0595 | 1-3, 7 |   |
| Alkalinity, bicarbonate (as HCO3) | 0.1477 | 0.1508 | 0.1487 | 0.1493 | 0.1527 | 0.1499 | 0.1472 | 0.1486 | 1-3, 7 |   |
| Sulfate | 0.015 | 0.0146 | 0.0151 | 0.0146 | 0.0148 | 0.0149 | 0.0147 | 0.0149 | 1-3, 7 |   |
| Chloride | 0.3792 | 0.3839 | 0.3716 | 0.377 | 0.376 | 0.3794 | 0.3773 | 0.378 | 1-3, 7 |   |
| Nitrate as N | 0.6687 | 0.6652 | 0.6734 | 0.6811 | 0.6814 | 0.6944 | 0.6896 | 0.6742 | 1-3, 7 |   |
| Fluoride | n/m | n/m | n/m | n/m | n/m | n/m | n/m | 0.378 | assumed | Not measured in the pilot. ASSUMED equal to chloride. About 0.5 mg/L in feed, no criterion. |
| Silica, dissolved (as SiO2) | 0.5104 | 0.5049 | 0.5159 | 0.5215 | 0.5037 | 0.5159 | 0.5179 | 0.5123 | 1-3, 7 |   |
| Chromium, hexavalent | 0.0119 | 0.0118 | 0.0119 | 0.0119 | 0.0285 | 0.0473 | 0.0121 | 0.0119 | 1-3, 7 |   |
| Chromium, total dissolved | 0.012 | 0.0119 | 0.0118 | 0.0118 | 0.0283 | 0.047 | 0.012 | 0.0119 | 1-3, 7 | Rises from 1.2 % at pH 7.6 to 2.8 % at 7.0 and 4.7 % at 6.6 |
| PFOS | 0.0091 | 0.0093 | 0.0095 | 0.0091 | 0.0092 | 0.0096 | 0.0092 | 0.0093 | 1-3, 7 |   |
| PFOA | 0.0195 | 0.0201 | 0.0197 | 0.0192 | 0.02 | 0.0201 | 0.0195 | 0.0197 | 1-3, 7 |   |
| Design values are the mean of the phases run at pH as received without scaling. Passage does not change with recovery over 50 to 80 %, so one value per solute is used for every element. |   |   |   |   |   |   |   |   |   |   |
| 3.3 Checks on the pilot data |   |   |   |   |   |   |   |   |   |   |
| Check | 1 | 2 | 3 | 4 | 5 | 6 | 7 |   |   | Remark |
| Chromium mass balance, out / in | 1.0082 | 0.986 | 0.9703 | 1.0088 | 1.0175 | 1.0054 | 1.0154 |   |   | All within 3 % of 1.00 |
| Permeate total chromium, mg/L | 0.0445 | 0.0735 | 0.107 | 0.141 | 0.245 | 0.384 | 0.109 |   |   | The pilot permeate is over 0.10 mg/L at 80 %. See 3.4. |
| Permeate PFOS, ng/L | 10.4 | 17.3 | 26.2 | 33 | 25.3 | 25.6 | 25.4 |   |   |   |
| TDS vessel feed, sum of ions, mg/L | 1691.26 | 2526.71 | 3385.66 | 4170.15 | 3417.33 | 3425.67 | 3406.77 |   |   |   |
| TDS concentrate, mg/L | 2109.56 | 3173.54 | 4318.56 | 5351.2 | 4327.39 | 4327.29 | 4328.81 |   |   |   |
| TDS permeate, mg/L | 243.052 | 327.637 | 398.78 | 455.442 | 384.335 | 367.828 | 399.681 |   |   |   |
| NDP from pressures and osmotic equation, psi | 51.6909 | 52.3018 | 52.987 | 63.3979 | 53.0125 | 52.6044 | 53.0841 |   |   | Guide equations applied to the last day of each phase |
| NDP in the pilot log, psi | 51.7 | 52.3 | 52.9 | 63.6 | 53 | 52.4 | 53.2 |   |   | Supports the 0.0085 factor and the polarization equation on this water |
| 3.4 Why the pilot permeate is stronger than the plant permeate at the same 80 % recovery |   |   |   |   |   |   |   |   |   |   |
| Total chromium | Value | Units |   |   |   |   |   |   |   |   |
| Mean feed-side concentration in the pilot vessel, phase 3 | 9.05 | mg/L |   |   |   |   |   |   |   |   |
| Mean feed-side concentration in the plant, Cf x ln\[1/(1-Y)\]/Y | 4.2024 | mg/L |   |   |   |   |   |   |   |   |
| Pilot permeate, SP x mean | 0.108 | mg/L |   |   |   |   |   |   |   |   |
| Plant permeate, new membrane, SP x mean | 0.0502 | mg/L |   |   |   |   |   |   |   |   |
| Plant permeate, end of year 3, SP x 1.3 x mean | 0.0652 | mg/L |   |   |   |   |   |   |   |   |
| The pilot recycled concentrate, so every element saw water close to final brine (guide Sec. 4, last paragraph). In the staged plant most elements see much weaker water. The pilot gives the passage, not the plant permeate. |   |   |   |   |   |   |   |   |   |   |

**Sheet: 4\_Recovery**

| 4. Recovery selection and scale check |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each column is a trial recovery. Concentrate is for the start-up case (new membrane), which gives the strongest brine. Permeate is for end of year 3, which gives the weakest rejection. The shaded last column is the chosen recovery. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trial recovery | Units | 0.75 | 0.78 | 0.7917 | 0.8 | 0.81 | 0.82 | 0.83 | 0.84 | 0.85 | 0.86 | 0.8 | Relation or source |
| 4.1 Concentrate |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Concentrate flow | gpm | 60 | 52.8 | 50 | 48 | 45.6 | 43.2 | 40.8 | 38.4 | 36 | 33.6 | 48 |   |
| Calcium, dissolved | mg/L | 457.739 | 515.242 | 541.898 | 562.768 | 590.134 | 620.423 | 654.135 | 691.896 | 734.493 | 782.934 | 562.768 | Cc = Cf (1-Y)^(SP-1), staged array, constant SP |
| Magnesium, dissolved | mg/L | 132.816 | 149.881 | 157.806 | 164.017 | 172.168 | 181.199 | 191.262 | 202.546 | 215.292 | 229.805 | 164.017 |   |
| Sodium, dissolved | mg/L | 476.604 | 528.019 | 551.587 | 569.93 | 593.846 | 620.143 | 649.21 | 681.53 | 717.707 | 758.507 | 569.93 |   |
| Potassium, dissolved | mg/L | 15.9863 | 17.4896 | 18.1726 | 18.7018 | 19.3885 | 20.1398 | 20.9656 | 21.8786 | 22.8942 | 24.0321 | 18.7018 |   |
| Barium, dissolved | ug/L | 101.316 | 114.259 | 120.267 | 124.974 | 131.15 | 137.992 | 145.613 | 154.156 | 163.803 | 174.784 | 124.974 |   |
| Alkalinity, bicarbonate (as HCO3) | mg/L | 799.758 | 891.715 | 934.057 | 967.092 | 1010.26 | 1057.85 | 1110.61 | 1169.44 | 1235.49 | 1310.24 | 967.092 |   |
| Sulfate | mg/L | 1630.14 | 1848.92 | 1950.87 | 2030.93 | 2136.19 | 2253.06 | 2383.56 | 2530.25 | 2696.35 | 2885.99 | 2030.93 |   |
| Chloride | mg/L | 249.043 | 269.653 | 278.948 | 286.121 | 295.397 | 305.499 | 316.555 | 328.72 | 342.183 | 357.187 | 286.121 |   |
| Nitrate as N | mg/L | 11.3741 | 11.8578 | 12.0702 | 12.2318 | 12.4379 | 12.6589 | 12.8968 | 13.1541 | 13.4336 | 13.7389 | 12.2318 |   |
| Fluoride | mg/L | 1.2109 | 1.3111 | 1.3563 | 1.3912 | 1.4363 | 1.4854 | 1.5392 | 1.5983 | 1.6638 | 1.7367 | 1.3912 |   |
| Silica, dissolved (as SiO2) | mg/L | 75.2649 | 80.1068 | 82.2641 | 83.9184 | 86.0442 | 88.3434 | 90.8408 | 93.5669 | 96.5589 | 99.8633 | 83.9184 |   |
| Chromium, hexavalent | mg/L | 8.0902 | 9.1794 | 9.6872 | 10.0859 | 10.6102 | 11.1925 | 11.8428 | 12.5738 | 13.4018 | 14.3472 | 10.0859 |   |
| Chromium, total dissolved | mg/L | 8.2183 | 9.3247 | 9.8405 | 10.2455 | 10.7782 | 11.3696 | 12.0302 | 12.7728 | 13.6139 | 14.5743 | 10.2455 |   |
| PFOS | ng/L | 2454.27 | 2785.64 | 2940.14 | 3061.49 | 3221.09 | 3398.33 | 3596.32 | 3818.94 | 4071.1 | 4359.1 | 3061.49 |   |
| PFOA | ng/L | 151.321 | 171.524 | 180.935 | 188.322 | 198.034 | 208.814 | 220.848 | 234.371 | 249.679 | 267.15 | 188.322 |   |
| Ionic strength | mol/L | 0.0891 | 0.1002 | 0.1053 | 0.1093 | 0.1146 | 0.1204 | 0.1269 | 0.1342 | 0.1424 | 0.1517 | 0.1093 | I = 0.5 x sum of c z^2; Ba is in ug/L |
| Ksp CaSO4 at that ionic strength |   | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | Inputs 1.9, interpolated |
| Ksp BaSO4 at that ionic strength |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Inputs 1.9, interpolated |
| Concentrate pH | SU | 8.1126 | 8.1599 | 8.18 | 8.1951 | 8.2141 | 8.2341 | 8.2552 | 8.2776 | 8.3015 | 8.327 | 8.1951 | KWC-26-0583, Sec. 1: pH rises by log of HCO3 ratio |
| Concentrate TDS, sum of ions | mg/L | 3907.06 | 4375.41 | 4592.12 | 4761.64 | 4983.72 | 5229.28 | 5502.33 | 5807.86 | 6152.16 | 6543.29 | 4761.64 |   |
| 4.2 Scale indices against antiscalant limits |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gypsum, % of saturation | % | 1.2337 | 1.4716 | 1.5923 | 1.6884 | 1.8166 | 1.961 | 2.1264 | 2.3202 | 2.5438 | 2.8076 | 1.6884 | Limit 230 % |
| Barium sulfate, % of saturation | % | 25.2642 | 30.1886 | 32.6684 | 34.6444 | 37.2787 | 40.2481 | 43.6599 | 47.6847 | 52.3323 | 57.8245 | 34.6444 | Limit 6,000 % |
| Silica | mg/L | 75.2649 | 80.1068 | 82.2641 | 83.9184 | 86.0442 | 88.3434 | 90.8408 | 93.5669 | 96.5589 | 99.8633 | 83.9184 | Limit 160 mg/L |
| LSI at 15 deg C (governs) | - | 1.7456 | 1.8866 | 1.9467 | 1.9917 | 2.0483 | 2.1079 | 2.1709 | 2.2378 | 2.309 | 2.3851 | 1.9917 | Limit +2.5. pHs = (9.3+A+B)-(C+D), standard Langelier form |
| LSI at 12.5 deg C | - | 1.6959 | 1.8369 | 1.897 | 1.942 | 1.9986 | 2.0582 | 2.1213 | 2.1881 | 2.2593 | 2.3354 | 1.942 |   |
| 4.3 Combined permeate, end of year 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Calcium, dissolved | mg/L | 21.1903 | 22.1204 | 22.5209 | 22.8224 | 23.203 | 23.6062 | 24.0346 | 24.4913 | 24.9799 | 25.5049 | 22.8224 | Cp = Cf \[1-(1-Y)^SP\]/Y, SP aged x 1.3 |
| Magnesium, dissolved | mg/L | 4.4599 | 4.6631 | 4.7507 | 4.8167 | 4.9001 | 4.9886 | 5.0827 | 5.1831 | 5.2907 | 5.4065 | 4.8167 |   |
| Sodium, dissolved | mg/L | 62.9487 | 65.0939 | 66.0076 | 66.6916 | 67.5503 | 68.4542 | 69.4083 | 70.418 | 71.4902 | 72.6328 | 66.6916 |   |
| Potassium, dissolved | mg/L | 3.3327 | 3.4225 | 3.4605 | 3.4888 | 3.5241 | 3.5612 | 3.6001 | 3.641 | 3.6843 | 3.73 | 3.4888 |   |
| Barium, dissolved | ug/L | 3.7306 | 3.8989 | 3.9714 | 4.0261 | 4.0952 | 4.1684 | 4.2463 | 4.3293 | 4.4183 | 4.514 | 4.0261 |   |
| Alkalinity, bicarbonate (as HCO3) | mg/L | 76.9601 | 79.8779 | 81.1261 | 82.0627 | 83.241 | 84.4845 | 85.8004 | 87.1972 | 88.6848 | 90.2753 | 82.0627 |   |
| Sulfate | mg/L | 14.6593 | 15.3764 | 15.6868 | 15.9211 | 16.2177 | 16.5329 | 16.8688 | 17.2283 | 17.6142 | 18.0306 | 15.9211 |   |
| Chloride | mg/L | 69.2626 | 70.7519 | 71.3768 | 71.8409 | 72.4192 | 73.0226 | 73.6536 | 74.315 | 75.0099 | 75.7422 | 71.8409 |   |
| Nitrate as N | mg/L | 6.7899 | 6.8206 | 6.8333 | 6.8425 | 6.8539 | 6.8657 | 6.8778 | 6.8903 | 6.9032 | 6.9166 | 6.8425 |   |
| Fluoride | mg/L | 0.3368 | 0.344 | 0.347 | 0.3493 | 0.3521 | 0.3551 | 0.3581 | 0.3613 | 0.3647 | 0.3683 | 0.3493 |   |
| Silica, dissolved (as SiO2) | mg/L | 30.764 | 31.1717 | 31.3409 | 31.4659 | 31.6209 | 31.7815 | 31.9484 | 32.1221 | 32.3033 | 32.4927 | 31.4659 |   |
| Chromium, hexavalent | mg/L | 0.0584 | 0.0612 | 0.0625 | 0.0634 | 0.0646 | 0.0659 | 0.0672 | 0.0686 | 0.0702 | 0.0719 | 0.0634 |   |
| Chromium, total dissolved | mg/L | 0.0593 | 0.0622 | 0.0635 | 0.0644 | 0.0656 | 0.0669 | 0.0683 | 0.0697 | 0.0713 | 0.073 | 0.0644 |   |
| PFOS | ng/L | 13.7513 | 14.4306 | 14.7247 | 14.9469 | 15.2281 | 15.5271 | 15.8459 | 16.187 | 16.5535 | 16.949 | 14.9469 |   |
| PFOA | ng/L | 1.8064 | 1.894 | 1.9319 | 1.9605 | 1.9967 | 2.0352 | 2.0762 | 2.12 | 2.1671 | 2.2178 | 1.9605 |   |
| TDS, sum of ions | mg/L | 314.105 | 323.155 | 327.009 | 329.895 | 333.517 | 337.33 | 341.355 | 345.616 | 350.142 | 354.966 | 329.895 |   |
| 4.4 Tests |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Concentrate flow at or below 50 gpm |   | FAIL | FAIL | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | BOD-02 Rev. 1, Sec. 5 |
| Concentrate total Cr at or below 15 mg/L |   | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | BOD-02 Rev. 1, Sec. 5 |
| Gypsum |   | PASS | PASS | PASS | PASS | PASS | PASS | PASS | FAIL | FAIL | FAIL | PASS | KWC-26-0583, Sec. 1 |
| Barium sulfate |   | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | KWC-26-0583, Sec. 1 |
| Silica |   | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | KWC-26-0583, Sec. 1 |
| LSI |   | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | KWC-26-0583, Sec. 1 |
| Antiscalant recommended at this recovery |   | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | FAIL | FAIL | PASS | KWC-26-0583, Sec. 2 |
| Average flux at or below 13 gfd, 54 elements |   | PASS | PASS | PASS | PASS | PASS | FAIL | FAIL | FAIL | FAIL | FAIL | PASS | BOD-02 Rev. 1, Sec. 7, array of sheet 6 |
| Stage 2 concentrate at least 14 gpm per vessel |   | PASS | PASS | PASS | PASS | PASS | PASS | FAIL | FAIL | FAIL | FAIL | PASS | NX-TDG-07 Rev. C, Sec. 3 |
| Permeate criteria, all seven |   | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | BOD-02 Rev. 1, Sec. 4 |
| ALL TESTS |   | FAIL | FAIL | PASS | PASS | PASS | FAIL | FAIL | FAIL | FAIL | FAIL | PASS |   |

… (25 more rows in the original file)

**Sheet: 5\_pH\_Chem**

| 5. Operating pH and chemical feed |   |   |   |   |   |
|---|---|---|---|---|---|
| Compares the feed as received with the two acid trials of the pilot, all at the chosen recovery. Decision text on all sheets describes the issued case. |   |   |   |   |   |
| 5.1 pH options |   |   |   |   |   |
| Item | Units | As received | Acid to 7.0 | Acid to 6.6 | Relation or source |
| Feed pH | SU | 7.6 | 7 | 6.6 | Pilot phases 5 and 6 |
| Bicarbonate remaining, share of raw feed | - | 1 | 0.8197 | 0.6475 | Pilot raw feed after acid, against phases 3 and 7 |
| Bicarbonate in feed | mg/L | 245.677 | 201.375 | 159.086 |   |
| Sulfuric acid, as 100 % H2SO4 | mg/L | 0 | 35.606 | 69.5935 | One mole of acid removes two of bicarbonate |
| Sulfuric acid, as 93 % product | lb/d | 0 | 110.418 | 215.817 |   |
| Sulfate in feed | mg/L | 416.018 | 450.891 | 484.179 |   |
| Passage of total chromium, new membrane | % | 0.0119 | 0.0283 | 0.047 | Sheet 3\_Pilot |
| Permeate total chromium, end of year 3 | mg/L | 0.0644 | 0.1502 | 0.2445 | Cp = Cf \[1-(1-Y)^SP\]/Y. Limit 0.10 mg/L |
| Permeate chromium test |   | PASS | FAIL | FAIL |   |
| Concentrate calcium | mg/L | 562.768 | 562.768 | 562.768 |   |
| Concentrate sulfate | mg/L | 2030.93 | 2201.17 | 2363.68 |   |
| Concentrate bicarbonate | mg/L | 967.092 | 792.698 | 626.231 |   |
| Ionic strength of concentrate | mol/L | 0.1093 | 0.1114 | 0.1135 | Sheet 4 value adjusted for the change in sulfate and bicarbonate |
| Gypsum, % of saturation | % | 1.6884 | 1.8116 | 1.927 | Limit 230 %. Acid adds sulfate and makes gypsum worse. |
| LSI of concentrate at 15 deg C | - | 1.9917 | 1.3053 | 0.803 | Limit +2.5. Already met with no acid. |
| Highest passage that still meets 0.10 mg/L in year 3 | % | 0.0187 |   |   | Inverse of the relation above |
| Feed pH at that passage | SU | 7.3537 |   |   | Straight line between pH as received and 7.0 |
| 5.2 Decision: run at the pH as received, about 7.6, with no acid |   |   |   |   |   |
| 1. Acid is not needed. LSI without acid is about +2.0 against a limit of +2.5, and calcium carbonate is the only scale that acid would help.<br>2. Acid would break the permeate limit. Below about pH 7.5 more chromium is bichromate, which passes the membrane more easily. At pH 7.0 the year 3 … |   |   |   |   |   |
| 5.3 Antiscalant feed (AquaHold 2140) |   |   |   |   |   |
| Item | Units | Value |   |   | Relation or source |
| Dose at chosen recovery, as product | mg/L | 3 |   |   | KWC-26-0583, Sec. 2. Same dose as the pilot. |
| Product use | lb/d | 8.6521 |   |   | mg/L x Mgal/d x 8.345 |
| Product use | gal/d | 0.9016 |   |   |   |
| Neat feed rate, P-203 | mL/min | 2.37 |   |   | Feed neat, ahead of F-201 through MX-201 (KWC-26-0583, Sec. 3) |
| Volume for 30 days | gal | 27.047 |   |   | BOD-02 Rev. 1, Sec. 6 |
| Days held by one full 55 gal drum | days | 61.005 |   |   |   |
| Storage selected |   | One 55 gal drum in use plus one spare |   |   | Change drums at 55 gal intervals. The full spare alone always holds more than 30 days. Use of one drum is about two months, inside the 24-month shelf life. |
| Dose spread into feed, sodium or sulfate added | mg/L | negligible |   |   | 3 mg/L of product does not change the TDS balance |

**Sheet: 6\_Array**

| 6. Array and element count |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Trial arrays at the chosen recovery and stage flux ratio. |   |   |   |   |   |   |   |   |
| 6.1 Elements needed |   |   |   |   |   |   |   |   |
| Permeate flow, gpm | 192 | Q\_feed x recovery |   |   |   |   |   |   |
| Area at 13 gfd, sq ft | 21267.7 | BOD Sec. 7 |   |   |   |   |   |   |
| Elements at 400 sq ft | 53.1692 | NX-TDG-07 Sec. 1 |   |   |   |   |   |   |
| Least whole number of elements | 54 |   |   |   |   |   |   |   |
| 6.2 Trial arrays |   |   |   |   |   |   |   |   |
| Array | 5:3 | 6:3 | 5:4 | 7:3 | 6:4 | 7:4, five long | 8:3, five long | 5:3, seven long |
| Stage 1 vessels | 5 | 6 | 5 | 7 | 6 | 7 | 8 | 5 |
| Stage 2 vessels | 3 | 3 | 4 | 3 | 4 | 4 | 3 | 3 |
| Elements per vessel | 6 | 6 | 6 | 6 | 6 | 5 | 5 | 7 |
| Elements, total | 48 | 54 | 54 | 60 | 60 | 55 | 55 | 56 |
| Average flux, gfd | 14.4 | 12.8 | 12.8 | 11.52 | 11.52 | 12.5673 | 12.5673 | 12.3429 |
| Feed per stage 1 vessel, gpm | 48 | 40 | 48 | 34.2857 | 40 | 34.2857 | 30 | 48 |
| Stage 1 permeate, gpm | 128 | 135.529 | 115.2 | 141.474 | 123.429 | 130.065 | 146.286 | 128 |
| Concentrate per stage 1 vessel, gpm | 22.4 | 17.4118 | 24.96 | 14.0752 | 19.4286 | 15.7051 | 11.7143 | 22.4 |
| Concentrate per stage 2 vessel, gpm | 16 | 16 | 12 | 16 | 12 | 12 | 16 | 16 |
| Skid length, ft | 22.5 | 22.5 | 22.5 | 22.5 | 22.5 | 19.1667 | 19.1667 | 25.8333 |
| Flux at or below 13 gfd | FAIL | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| Feed at or below 75 gpm per vessel | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| Stage 1 concentrate at least 14 gpm | PASS | PASS | PASS | PASS | PASS | PASS | FAIL | PASS |
| Stage 2 concentrate at least 14 gpm | PASS | PASS | FAIL | PASS | FAIL | FAIL | PASS | PASS |
| Skid fits the 24 ft bay | PASS | PASS | PASS | PASS | PASS | PASS | PASS | FAIL |
| ALL TESTS | FAIL | PASS | FAIL | PASS | FAIL | FAIL | FAIL | FAIL |
| Five-long skid length is the six-long length less one 40 in element. The guide gives lengths for six and seven only. |   |   |   |   |   |   |   |   |
| 6.3 Decision: 6:3 array, six elements per vessel, nine vessels, 54 elements |   |   |   |   |   |   |   |   |
| 1. 54 is the least number of elements that keeps the flux at or below 13 gfd, and it divides into nine vessels of six.<br>2. 6:3 keeps the concentrate flow per vessel above 14 gpm in both stages. 5:4 and 6:4 do not in stage 2.<br>3. Seven-element vessels make a skid 25 ft 10 in long. The bay is 24 … |   |   |   |   |   |   |   |   |

**Sheet: 7\_Pumping**

| 7. Stage flux balance and pumping arrangement |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Stage-average calculation with the guide equations. It tests the flux ratio and compares the booster pump with permeate back pressure. The chosen case is then worked element by element on sheets 8a and 8b. |   |   |   |   |   |   |   |   |   |   |   |
| 7.1 Common values |   |   |   |   |   |   |   |   |   |   |   |
| Item | Start-up | Year 3 |   |   |   |   |   |   |   |   |   |
| Temperature, deg C | 15 | 12.5 |   |   |   |   |   |   |   |   |   |
| TCF = exp\[2640(1/298-1/(273+t))\] | 0.7352 | 0.6785 |   |   |   |   |   |   |   |   |   |
| Specific flux in service, A25 x TCF x FF, gfd/psi | 0.2603 | 0.1922 |   |   |   |   |   |   |   |   |   |
| Permeate pressure at vessel, psig | 23 | 23 |   |   |   |   |   |   |   |   |   |
| Average flux, stage 2, gfd (at design ratio) | 11.2941 | 11.2941 |   |   |   |   |   |   |   |   |   |
| Average flux, stage 1, gfd (at design ratio) | 13.5529 | 13.5529 |   |   |   |   |   |   |   |   |   |
| P-201 suction, psig = TP-1 - mixer - cartridge | 14 | 14 |   |   |   |   |   |   |   |   |   |
| 7.2 End of year 3, 12.5 deg C |   |   |   |   |   |   |   |   |   |   |   |
| Stage 1 / stage 2 average flux | 1 | 1.1 | 1.2 | 1.3 | 1.4 | 1.5 | 1.6 | 1.8 | 2 | 2.2 | Relation |
| Stage 2 flux, gfd | 12.8 | 12 | 11.2941 | 10.6667 | 10.1053 | 9.6 | 9.1429 | 8.3478 | 7.68 | 7.1111 |   |
| Stage 1 flux, gfd | 12.8 | 13.2 | 13.5529 | 13.8667 | 14.1474 | 14.4 | 14.6286 | 15.0261 | 15.36 | 15.6444 |   |
| Interstage flow, gpm | 112 | 108 | 104.471 | 101.333 | 98.5263 | 96 | 93.7143 | 89.7391 | 86.4 | 83.5556 |   |
| Stage 1 recovery | 0.5333 | 0.55 | 0.5647 | 0.5778 | 0.5895 | 0.6 | 0.6095 | 0.6261 | 0.64 | 0.6519 |   |
| Stage 2 recovery | 0.5714 | 0.5556 | 0.5405 | 0.5263 | 0.5128 | 0.5 | 0.4878 | 0.4651 | 0.4444 | 0.4255 |   |
| TDS leaving stage 1, mg/L | 2193.91 | 2262.06 | 2326.26 | 2386.85 | 2444.13 | 2498.37 | 2549.82 | 2645.15 | 2731.59 | 2810.35 | Sum over ions of Cf (1-y)^(SP-1) |
| TDS leaving stage 2, mg/L | 4519.94 | 4519.94 | 4519.94 | 4519.94 | 4519.94 | 4519.94 | 4519.94 | 4519.94 | 4519.94 | 4519.94 |   |
| TDS of stage 1 permeate, mg/L | 270.147 | 272.682 | 275.002 | 277.134 | 279.101 | 280.923 | 282.614 | 285.66 | 288.329 | 290.687 | Mass balance |
| TDS of stage 2 permeate, mg/L | 449.389 | 455.763 | 461.638 | 467.072 | 472.116 | 476.812 | 481.194 | 489.14 | 496.159 | 502.408 |   |
| Stage 1 mean polarization factor | 1.0871 | 1.0911 | 1.0948 | 1.0982 | 1.1013 | 1.1042 | 1.1069 | 1.1117 | 1.1158 | 1.1195 | At the mean element recovery |
| Stage 1 net osmotic pressure, psi | 13.2357 | 13.5882 | 13.9211 | 14.2361 | 14.5345 | 14.8177 | 15.0869 | 15.5868 | 16.0417 | 16.4572 | Feed/concentrate average for the stage |
| Stage 1 vessel pressure drop, psi | 18.7355 | 18.375 | 18.0593 | 17.7806 | 17.5328 | 17.3109 | 17.1112 | 16.7661 | 16.4785 | 16.2351 |   |
| Stage 1 inlet pressure, psig | 112.198 | 114.451 | 116.462 | 118.27 | 119.905 | 121.391 | 122.75 | 125.146 | 127.194 | 128.968 | NDP + dP/2 + Pperm + osmotic |
| Stage 2 mean polarization factor | 1.0966 | 1.0925 | 1.0888 | 1.0854 | 1.0823 | 1.0794 | 1.0767 | 1.0718 | 1.0675 | 1.0637 | At the mean element recovery |
| Stage 2 net osmotic pressure, psi | 27.4696 | 27.6165 | 27.7569 | 27.8911 | 28.0194 | 28.1421 | 28.2596 | 28.4797 | 28.682 | 28.8684 | Feed/concentrate average for the stage |
| Stage 2 vessel pressure drop, psi | 15.933 | 15.2618 | 14.6795 | 14.1697 | 13.7199 | 13.3202 | 12.9628 | 12.3507 | 11.846 | 11.423 |   |
| Stage 2 inlet pressure, psig | 125.03 | 120.679 | 116.856 | 113.471 | 110.454 | 107.748 | 105.308 | 101.086 | 97.5615 | 94.5766 | NDP + dP/2 + Pperm + osmotic |
| Booster pressure needed, psi | 34.5682 | 27.6035 | 21.4533 | 15.9816 | 11.0815 | 6.6672 | 2.6694 | -4.2934 | -10.1538 | -15.1558 | Stage 2 inlet less what stage 1 leaves |
| P-201 brake hp | 20.0695 | 20.5078 | 20.8989 | 21.2505 | 21.5684 | 21.8576 | 22.1217 | 22.5876 | 22.986 | 23.3309 |   |
| P-202 brake hp | 3.6433 | 2.8053 | 2.109 | 1.524 | 1.0274 | 0.6023 | 0.2354 | 0 | 0 | 0 |   |
| Total brake hp, with booster | 23.7128 | 23.3131 | 23.0079 | 22.7744 | 22.5959 | 22.4599 | 22.3571 | 22.5876 | 22.986 | 23.3309 |   |
| P-201 brake hp, no booster, stage 1 permeate back pressure | 26.7922 | 25.876 | 25.0711 | 24.3585 | 23.7235 | 23.1542 | 22.6409 | 22.5876 | 22.986 | 23.3309 | Stage 1 inlet and permeate pressure both raised by the booster pressure |
| Flux ratio with no booster and no back pressure | 1.6767 |   |   |   |   |   |   |   |   |   | Where the booster row crosses zero. Limit 1.3. |
| At the design ratio: booster brake hp + P-201, hp | 23.0079 |   |   |   |   |   |   |   |   |   |   |
| At the design ratio: back-pressure option, hp | 25.0711 |   |   |   |   |   |   |   |   |   |   |
| At the design ratio: booster pressure, psi | 21.4533 |   |   |   |   |   |   |   |   |   |   |
| 7.3 Start-up, new membrane, 15 deg C |   |   |   |   |   |   |   |   |   |   |   |
| Stage 1 / stage 2 average flux | 1 | 1.1 | 1.2 | 1.3 | 1.4 | 1.5 | 1.6 | 1.8 | 2 | 2.2 | Relation |
| Stage 2 flux, gfd | 12.8 | 12 | 11.2941 | 10.6667 | 10.1053 | 9.6 | 9.1429 | 8.3478 | 7.68 | 7.1111 |   |
| Stage 1 flux, gfd | 12.8 | 13.2 | 13.5529 | 13.8667 | 14.1474 | 14.4 | 14.6286 | 15.0261 | 15.36 | 15.6444 |   |
| Interstage flow, gpm | 112 | 108 | 104.471 | 101.333 | 98.5263 | 96 | 93.7143 | 89.7391 | 86.4 | 83.5556 |   |
| Stage 1 recovery | 0.5333 | 0.55 | 0.5647 | 0.5778 | 0.5895 | 0.6 | 0.6095 | 0.6261 | 0.64 | 0.6519 |   |
| Stage 2 recovery | 0.5714 | 0.5556 | 0.5405 | 0.5263 | 0.5128 | 0.5 | 0.4878 | 0.4651 | 0.4444 | 0.4255 |   |
| TDS leaving stage 1, mg/L | 2257.43 | 2330.28 | 2398.93 | 2463.77 | 2525.09 | 2583.18 | 2638.3 | 2740.5 | 2833.24 | 2917.78 | Sum over ions of Cf (1-y)^(SP-1) |
| TDS leaving stage 2, mg/L | 4761.64 | 4761.64 | 4761.64 | 4761.64 | 4761.64 | 4761.64 | 4761.64 | 4761.64 | 4761.64 | 4761.64 |   |
| TDS of stage 1 permeate, mg/L | 214.565 | 216.87 | 218.983 | 220.926 | 222.72 | 224.382 | 225.927 | 228.711 | 231.152 | 233.312 | Mass balance |
| TDS of stage 2 permeate, mg/L | 379.279 | 385.187 | 390.637 | 395.682 | 400.367 | 404.731 | 408.806 | 416.2 | 422.738 | 428.562 |   |
| Stage 1 mean polarization factor | 1.0871 | 1.0911 | 1.0948 | 1.0982 | 1.1013 | 1.1042 | 1.1069 | 1.1117 | 1.1158 | 1.1195 | At the mean element recovery |
| Stage 1 net osmotic pressure, psi | 14.0016 | 14.3789 | 14.7354 | 15.0728 | 15.3927 | 15.6963 | 15.985 | 16.5214 | 17.0097 | 17.456 | Feed/concentrate average for the stage |
| Stage 1 vessel pressure drop, psi | 18.7355 | 18.375 | 18.0593 | 17.7806 | 17.5328 | 17.3109 | 17.1112 | 16.7661 | 16.4785 | 16.2351 |   |
| Stage 1 inlet pressure, psig | 95.5355 | 97.2689 | 98.8233 | 100.226 | 101.501 | 102.664 | 103.73 | 105.621 | 107.248 | 108.665 | NDP + dP/2 + Pperm + osmotic |
| Stage 2 mean polarization factor | 1.0966 | 1.0925 | 1.0888 | 1.0854 | 1.0823 | 1.0794 | 1.0767 | 1.0718 | 1.0675 | 1.0637 | At the mean element recovery |
| Stage 2 net osmotic pressure, psi | 29.488 | 29.6554 | 29.8151 | 29.9677 | 30.1134 | 30.2526 | 30.3858 | 30.6351 | 30.8639 | 31.0744 | Feed/concentrate average for the stage |
| Stage 2 vessel pressure drop, psi | 15.933 | 15.2618 | 14.6795 | 14.1697 | 13.7199 | 13.3202 | 12.9628 | 12.3507 | 11.846 | 11.423 |   |
| Stage 2 inlet pressure, psig | 109.621 | 106.379 | 103.537 | 101.024 | 98.7887 | 96.7873 | 94.9858 | 91.8752 | 89.2865 | 87.1004 | NDP + dP/2 + Pperm + osmotic |
| Booster pressure needed, psi | 35.8206 | 30.4856 | 25.7728 | 21.5785 | 17.8209 | 14.4346 | 11.3666 | 6.0202 | 1.5168 | -2.3299 | Stage 2 inlet less what stage 1 leaves |
| P-201 brake hp | 16.8291 | 17.1663 | 17.4685 | 17.7414 | 17.9892 | 18.2154 | 18.4229 | 18.7906 | 19.107 | 19.3826 |   |

… (17 more rows in the original file)

**Sheet: 8a\_Startup**

| 8a. Element by element: start-up, new membrane, 15 deg C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1-E1 is the lead element of stage 1. Flows are per vessel. Stage 1 has six vessels in parallel and stage 2 has three. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Final pass |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quantity | Units | Relation | S1-E1 | S1-E2 | S1-E3 | S1-E4 | S1-E5 | S1-E6 | S2-E1 | S2-E2 | S2-E3 | S2-E4 | S2-E5 | S2-E6 |
| Flux, carried in | gfd | previous pass | 16.7266 | 15.2904 | 14.0178 | 12.8571 | 11.7578 | 10.668 | 14.9949 | 13.4386 | 11.9627 | 10.5314 | 9.1218 | 7.7153 |
| Feed flow per vessel | gpm | previous element; S2 = S1 x 6/3 | 40 | 35.3537 | 31.1064 | 27.2126 | 23.6411 | 20.3751 | 34.8235 | 30.6583 | 26.9253 | 23.6024 | 20.677 | 18.1431 |
| Permeate per element | gpm | J x area / 1440 | 4.6463 | 4.2473 | 3.8938 | 3.5714 | 3.266 | 2.9633 | 4.1653 | 3.7329 | 3.323 | 2.9254 | 2.5338 | 2.1431 |
| Concentrate flow | gpm | Qf - Qp | 35.3537 | 31.1064 | 27.2126 | 23.6411 | 20.3751 | 17.4118 | 30.6583 | 26.9253 | 23.6024 | 20.677 | 18.1431 | 16 |
| Element recovery | - | Qp / Qf | 0.1162 | 0.1201 | 0.1252 | 0.1312 | 0.1382 | 0.1454 | 0.1196 | 0.1218 | 0.1234 | 0.1239 | 0.1225 | 0.1181 |
| Polarization factor | - | exp(0.7 y) | 1.0847 | 1.0877 | 1.0916 | 1.0962 | 1.1015 | 1.1072 | 1.0873 | 1.089 | 1.0902 | 1.0906 | 1.0896 | 1.0862 |
| Element pressure drop | psi | 0.01 x q^1.7, n = 1 | 4.7789 | 3.8601 | 3.0912 | 2.449 | 1.916 | 1.4782 | 3.764 | 3.0252 | 2.4224 | 1.9355 | 1.5476 | 1.2441 |
| Pressure lost upstream in stage | psi | sum of dP | 0 | 4.7789 | 8.639 | 11.7302 | 14.1793 | 16.0952 | 0 | 3.764 | 6.7893 | 9.2117 | 11.1472 | 12.6947 |
| Feed side in: Ca | mg/L | design influent, then Cc upstream | 126.846 | 142.204 | 160.088 | 181.181 | 206.377 | 236.82 | 273.896 | 308.171 | 347.52 | 392.577 | 443.725 | 500.796 |
| Feed side in: Mg | mg/L |   | 35.806 | 40.2398 | 45.416 | 51.537 | 58.8688 | 67.7529 | 78.6061 | 88.6672 | 100.247 | 113.542 | 128.674 | 145.602 |
| Feed side in: Na | mg/L |   | 156.917 | 173.231 | 191.933 | 213.633 | 239.115 | 269.35 | 305.477 | 338.294 | 375.37 | 417.138 | 463.779 | 514.976 |
| Feed side in: K | mg/L |   | 6.0318 | 6.5785 | 7.1975 | 7.9065 | 8.7279 | 9.6887 | 10.8194 | 11.8325 | 12.9626 | 14.2195 | 15.6048 | 17.106 |
| Feed side in: Ba | ug/L |   | 27.5076 | 30.8943 | 34.8455 | 39.5148 | 45.1038 | 51.8712 | 60.1319 | 67.7843 | 76.5863 | 86.6847 | 98.1706 | 111.011 |
| Feed side in: HCO3 | mg/L |   | 245.677 | 272.901 | 304.308 | 340.99 | 384.361 | 436.2 | 498.616 | 555.716 | 620.643 | 694.268 | 777.027 | 868.471 |
| Feed side in: SO4 | mg/L |   | 416.018 | 469.827 | 532.961 | 608.009 | 698.393 | 808.548 | 943.939 | 1070.15 | 1216.16 | 1384.66 | 1577.45 | 1794.26 |
| Feed side in: Cl | mg/L |   | 105.15 | 113.537 | 122.936 | 133.589 | 145.793 | 159.901 | 176.3 | 190.824 | 206.859 | 224.504 | 243.745 | 264.373 |
| Feed side in: NO3-N | mg/L |   | 7.2406 | 7.5375 | 7.858 | 8.2075 | 8.5918 | 9.0175 | 9.4904 | 9.892 | 10.3189 | 10.7707 | 11.2446 | 11.7332 |
| Feed side in: F | mg/L |   | 0.5113 | 0.552 | 0.5977 | 0.6495 | 0.7089 | 0.7775 | 0.8572 | 0.9278 | 1.0058 | 1.0916 | 1.1851 | 1.2854 |
| Feed side in: SiO2 | mg/L |   | 38.2786 | 40.6523 | 43.268 | 46.1808 | 49.4566 | 53.1706 | 57.3997 | 61.0752 | 65.0633 | 69.3755 | 73.9951 | 78.8612 |
| Feed side in: Cr(VI) | mg/L |   | 2.0563 | 2.3231 | 2.6363 | 3.0087 | 3.4574 | 4.0044 | 4.6771 | 5.3045 | 6.0305 | 6.8687 | 7.8281 | 8.9074 |
| Feed side in: Cr total | mg/L |   | 2.0889 | 2.3599 | 2.678 | 3.0563 | 3.5121 | 4.0678 | 4.7512 | 5.3884 | 6.126 | 6.9774 | 7.952 | 9.0484 |
| Feed side in: PFOS | ng/L |   | 621.517 | 702.39 | 797.346 | 910.303 | 1046.45 | 1212.51 | 1416.79 | 1607.37 | 1828 | 2082.81 | 2374.56 | 2702.9 |
| Feed side in: PFOA | ng/L |   | 38.8767 | 43.8789 | 49.7444 | 56.7124 | 65.0988 | 75.3123 | 87.8566 | 99.5423 | 113.053 | 128.635 | 146.451 | 166.474 |
| Permeate: Ca | mg/L | SP x Cf(2-y)/\[2(1-y)+SP y\] | 9.9924 | 11.227 | 12.6745 | 14.3937 | 16.4601 | 18.9678 | 21.6177 | 24.3521 | 27.4869 | 31.0599 | 35.0791 | 39.4935 |
| Permeate: Mg | mg/L |   | 2.0692 | 2.3307 | 2.6381 | 3.0041 | 3.4454 | 3.9824 | 4.5515 | 5.1404 | 5.8172 | 6.5907 | 7.463 | 8.4236 |
| Permeate: Na | mg/L |   | 32.7841 | 36.2612 | 40.2733 | 44.9586 | 50.4913 | 57.0812 | 63.9274 | 70.8679 | 78.6973 | 87.4764 | 97.1919 | 107.693 |
| Permeate: K | mg/L |   | 1.8721 | 2.0452 | 2.2423 | 2.4695 | 2.7341 | 3.0446 | 3.3629 | 3.681 | 4.0354 | 4.4277 | 4.8562 | 5.3135 |
| Permeate: Ba | ug/L |   | 1.7381 | 1.9564 | 2.213 | 2.5183 | 2.886 | 3.3333 | 3.8068 | 4.2965 | 4.859 | 5.5014 | 6.2253 | 7.022 |
| Permeate: HCO3 | mg/L |   | 38.5304 | 42.8866 | 47.9457 | 53.8937 | 60.9677 | 69.4569 | 78.337 | 87.4036 | 97.698 | 109.317 | 122.261 | 136.341 |
| Permeate: SO4 | mg/L |   | 6.5826 | 7.4516 | 8.4784 | 9.7077 | 11.1978 | 13.0224 | 14.9664 | 16.9892 | 19.3263 | 22.011 | 25.0546 | 28.4232 |
| Permeate: Cl | mg/L |   | 41.3347 | 44.6966 | 48.4868 | 52.8069 | 57.7802 | 63.5464 | 69.3913 | 75.1675 | 81.5333 | 88.5052 | 96.041 | 104 |
| Permeate: NO3-N | mg/L |   | 4.9818 | 5.19 | 5.4158 | 5.6632 | 5.9363 | 6.2392 | 6.534 | 6.8133 | 7.1095 | 7.4215 | 7.746 | 8.0758 |
| Permeate: F | mg/L |   | 0.201 | 0.2173 | 0.2358 | 0.2568 | 0.2809 | 0.309 | 0.3374 | 0.3655 | 0.3964 | 0.4303 | 0.467 | 0.5057 |
| Permeate: SiO2 | mg/L |   | 20.2174 | 21.4954 | 22.9115 | 24.4966 | 26.287 | 28.3216 | 30.3462 | 32.3092 | 34.4352 | 36.723 | 39.1527 | 41.6749 |
| Permeate: Cr(VI) | mg/L |   | 0.0261 | 0.0296 | 0.0337 | 0.0386 | 0.0445 | 0.0518 | 0.0596 | 0.0677 | 0.077 | 0.0877 | 0.0999 | 0.1134 |
| Permeate: Cr total | mg/L |   | 0.0266 | 0.0301 | 0.0342 | 0.0392 | 0.0452 | 0.0526 | 0.0605 | 0.0687 | 0.0782 | 0.0891 | 0.1015 | 0.1152 |
| Permeate: PFOS | ng/L |   | 6.1462 | 6.9625 | 7.9278 | 9.0842 | 10.4872 | 12.2065 | 14.0397 | 15.9487 | 18.156 | 20.6933 | 23.5721 | 26.7605 |
| Permeate: PFOA | ng/L |   | 0.8144 | 0.9213 | 1.0476 | 1.1987 | 1.3818 | 1.6057 | 1.8442 | 2.0921 | 2.3784 | 2.7071 | 3.0795 | 3.4914 |
| Feed side out: Ca | mg/L | (Cf - y Cp)/(1 - y) | 142.204 | 160.088 | 181.181 | 206.377 | 236.82 | 273.896 | 308.171 | 347.52 | 392.577 | 443.725 | 500.796 | 562.585 |
| Feed side out: Mg | mg/L |   | 40.2398 | 45.416 | 51.537 | 58.8688 | 67.7529 | 78.6061 | 88.6672 | 100.247 | 113.542 | 128.674 | 145.602 | 163.976 |
| Feed side out: Na | mg/L |   | 173.231 | 191.933 | 213.633 | 239.115 | 269.35 | 305.477 | 338.294 | 375.37 | 417.138 | 463.779 | 514.976 | 569.53 |
| Feed side out: K | mg/L |   | 6.5785 | 7.1975 | 7.9065 | 8.7279 | 9.6887 | 10.8194 | 11.8325 | 12.9626 | 14.2195 | 15.6048 | 17.106 | 18.6855 |
| Feed side out: Ba | ug/L |   | 30.8943 | 34.8455 | 39.5148 | 45.1038 | 51.8712 | 60.1319 | 67.7843 | 76.5863 | 86.6847 | 98.1706 | 111.011 | 124.94 |
| Feed side out: HCO3 | mg/L |   | 272.901 | 304.308 | 340.99 | 384.361 | 436.2 | 498.616 | 555.716 | 620.643 | 694.268 | 777.027 | 868.471 | 966.537 |
| Feed side out: SO4 | mg/L |   | 469.827 | 532.961 | 608.009 | 698.393 | 808.548 | 943.939 | 1070.15 | 1216.16 | 1384.66 | 1577.45 | 1794.26 | 2030.78 |
| Feed side out: Cl | mg/L |   | 113.537 | 122.936 | 133.589 | 145.793 | 159.901 | 176.3 | 190.824 | 206.859 | 224.504 | 243.745 | 264.373 | 285.854 |
| Feed side out: NO3-N | mg/L |   | 7.5375 | 7.858 | 8.2075 | 8.5918 | 9.0175 | 9.4904 | 9.892 | 10.3189 | 10.7707 | 11.2446 | 11.7332 | 12.2231 |
| Feed side out: F | mg/L |   | 0.552 | 0.5977 | 0.6495 | 0.7089 | 0.7775 | 0.8572 | 0.9278 | 1.0058 | 1.0916 | 1.1851 | 1.2854 | 1.3899 |
| Feed side out: SiO2 | mg/L |   | 40.6523 | 43.268 | 46.1808 | 49.4566 | 53.1706 | 57.3997 | 61.0752 | 65.0633 | 69.3755 | 73.9951 | 78.8612 | 83.8421 |
| Feed side out: Cr(VI) | mg/L |   | 2.3231 | 2.6363 | 3.0087 | 3.4574 | 4.0044 | 4.6771 | 5.3045 | 6.0305 | 6.8687 | 7.8281 | 8.9074 | 10.0853 |
| Feed side out: Cr total | mg/L |   | 2.3599 | 2.678 | 3.0563 | 3.5121 | 4.0678 | 4.7512 | 5.3884 | 6.126 | 6.9774 | 7.952 | 9.0484 | 10.2449 |
| Feed side out: PFOS | ng/L |   | 702.39 | 797.346 | 910.303 | 1046.45 | 1212.51 | 1416.79 | 1607.37 | 1828 | 2082.81 | 2374.56 | 2702.9 | 3061.35 |
| Feed side out: PFOA | ng/L |   | 43.8789 | 49.7444 | 56.7124 | 65.0988 | 75.3123 | 87.8566 | 99.5423 | 113.053 | 128.635 | 146.451 | 166.474 | 188.305 |
| TDS, feed side in | mg/L | sum of ions plus silica | 1167.9 | 1298.3 | 1449.41 | 1626.76 | 1837.59 | 2091.11 | 2398.42 | 2681.35 | 3005.04 | 3374.47 | 3792.52 | 4257.65 |
| TDS, permeate | mg/L | sum of ions plus silica | 175.697 | 191.654 | 209.938 | 231.145 | 256.025 | 285.47 | 315.899 | 346.592 | 381.074 | 419.596 | 462.084 | 507.878 |
| TDS, feed side out | mg/L | sum of ions plus silica | 1298.3 | 1449.41 | 1626.76 | 1837.59 | 2091.11 | 2398.42 | 2681.35 | 3005.04 | 3374.47 | 3792.52 | 4257.65 | 4759.91 |

… (6 more rows in the original file)

**Sheet: 8b\_Year3**

| 8b. Element by element: end of year 3, 12.5 deg C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1-E1 is the lead element of stage 1. Flows are per vessel. Stage 1 has six vessels in parallel and stage 2 has three. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Final pass |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quantity | Units | Relation | S1-E1 | S1-E2 | S1-E3 | S1-E4 | S1-E5 | S1-E6 | S2-E1 | S2-E2 | S2-E3 | S2-E4 | S2-E5 | S2-E6 |
| Flux, carried in | gfd | previous pass | 15.8629 | 14.8198 | 13.8942 | 13.0501 | 12.2482 | 11.4424 | 13.9175 | 12.8298 | 11.7949 | 10.7799 | 9.754 | 8.6886 |
| Feed flow per vessel | gpm | previous element; S2 = S1 x 6/3 | 40 | 35.5936 | 31.477 | 27.6175 | 23.9925 | 20.5902 | 34.8235 | 30.9575 | 27.3937 | 24.1174 | 21.1229 | 18.4135 |
| Permeate per element | gpm | J x area / 1440 | 4.4064 | 4.1166 | 3.8595 | 3.625 | 3.4023 | 3.1785 | 3.866 | 3.5638 | 3.2764 | 2.9944 | 2.7094 | 2.4135 |
| Concentrate flow | gpm | Qf - Qp | 35.5936 | 31.477 | 27.6175 | 23.9925 | 20.5902 | 17.4118 | 30.9575 | 27.3937 | 24.1174 | 21.1229 | 18.4135 | 16 |
| Element recovery | - | Qp / Qf | 0.1102 | 0.1157 | 0.1226 | 0.1313 | 0.1418 | 0.1544 | 0.111 | 0.1151 | 0.1196 | 0.1242 | 0.1283 | 0.1311 |
| Polarization factor | - | exp(0.7 y) | 1.0802 | 1.0843 | 1.0896 | 1.0962 | 1.1044 | 1.1141 | 1.0808 | 1.0839 | 1.0873 | 1.0908 | 1.0939 | 1.0961 |
| Element pressure drop | psi | 0.01 x q^1.7, n = 1 | 4.8048 | 3.9206 | 3.1614 | 2.5113 | 1.9581 | 1.4925 | 3.7933 | 3.0941 | 2.5031 | 2.0074 | 1.5964 | 1.2609 |
| Pressure lost upstream in stage | psi | sum of dP | 0 | 4.8048 | 8.7254 | 11.8868 | 14.3981 | 16.3562 | 0 | 3.7933 | 6.8874 | 9.3905 | 11.398 | 12.9944 |
| Feed side in: Ca | mg/L | design influent, then Cc upstream | 126.846 | 140.949 | 157.498 | 177.249 | 201.269 | 231.077 | 268.853 | 299.003 | 333.927 | 374.643 | 422.299 | 478.041 |
| Feed side in: Mg | mg/L |   | 35.806 | 39.9071 | 44.7346 | 50.5154 | 57.5701 | 66.3585 | 77.5428 | 86.5017 | 96.9112 | 109.087 | 123.385 | 140.169 |
| Feed side in: Na | mg/L |   | 156.917 | 171.1 | 187.424 | 206.51 | 229.213 | 256.722 | 290.686 | 317.187 | 347.292 | 381.688 | 421.105 | 466.214 |
| Feed side in: K | mg/L |   | 6.0318 | 6.4796 | 6.9871 | 7.5709 | 8.2534 | 9.0649 | 10.0463 | 10.7985 | 11.64 | 12.5861 | 13.6525 | 14.8519 |
| Feed side in: Ba | ug/L |   | 27.5076 | 30.6344 | 34.3122 | 38.7125 | 44.0776 | 50.7546 | 59.2428 | 66.0358 | 73.9224 | 83.1393 | 93.954 | 106.637 |
| Feed side in: HCO3 | mg/L |   | 245.677 | 269.926 | 298.052 | 331.211 | 371.005 | 419.689 | 480.431 | 528.26 | 583.021 | 646.096 | 718.996 | 803.158 |
| Feed side in: SO4 | mg/L |   | 416.018 | 466.464 | 526.215 | 598.235 | 686.747 | 797.853 | 940.433 | 1055.47 | 1189.96 | 1348.28 | 1535.47 | 1756.72 |
| Feed side in: Cl | mg/L |   | 105.15 | 111.575 | 118.764 | 126.925 | 136.329 | 147.338 | 160.429 | 170.315 | 181.234 | 193.351 | 206.821 | 221.758 |
| Feed side in: NO3-N | mg/L |   | 7.2406 | 7.3456 | 7.4579 | 7.5792 | 7.7118 | 7.8586 | 8.0227 | 8.14 | 8.2638 | 8.3946 | 8.533 | 8.6787 |
| Feed side in: F | mg/L |   | 0.5113 | 0.5425 | 0.5775 | 0.6171 | 0.6629 | 0.7164 | 0.78 | 0.8281 | 0.8812 | 0.9401 | 1.0056 | 1.0782 |
| Feed side in: SiO2 | mg/L |   | 38.2786 | 39.7989 | 41.465 | 43.3145 | 45.3959 | 47.7708 | 50.5168 | 52.5399 | 54.7283 | 57.1044 | 59.6865 | 62.4832 |
| Feed side in: Cr(VI) | mg/L |   | 2.0563 | 2.3067 | 2.6034 | 2.9612 | 3.4011 | 3.9537 | 4.6632 | 5.2359 | 5.9059 | 6.6949 | 7.6282 | 8.732 |
| Feed side in: Cr total | mg/L |   | 2.0889 | 2.3432 | 2.6446 | 3.008 | 3.4549 | 4.0162 | 4.737 | 5.3188 | 5.9993 | 6.8008 | 7.7489 | 8.8702 |
| Feed side in: PFOS | ng/L |   | 621.517 | 697.472 | 787.517 | 896.151 | 1029.8 | 1197.73 | 1413.5 | 1587.76 | 1791.66 | 2031.93 | 2316.26 | 2652.67 |
| Feed side in: PFOA | ng/L |   | 38.8767 | 43.5589 | 49.1005 | 55.7748 | 63.9704 | 74.2485 | 87.4247 | 98.046 | 110.454 | 125.05 | 142.293 | 162.656 |
| Permeate: Ca | mg/L | SP x Cf(2-y)/\[2(1-y)+SP y\] | 12.9295 | 14.4094 | 16.1621 | 18.2754 | 20.8742 | 24.1373 | 27.4169 | 30.5587 | 34.2108 | 38.4775 | 43.4697 | 49.2836 |
| Permeate: Mg | mg/L |   | 2.6782 | 2.994 | 3.3693 | 3.8233 | 4.3837 | 5.0902 | 5.8027 | 6.4879 | 7.2868 | 8.2232 | 9.3227 | 10.6077 |
| Permeate: Na | mg/L |   | 42.3443 | 46.2826 | 50.8537 | 56.2482 | 62.7302 | 70.6659 | 78.4715 | 85.7789 | 94.1055 | 103.634 | 114.546 | 126.975 |
| Permeate: K | mg/L |   | 2.4147 | 2.599 | 2.8096 | 3.054 | 3.3423 | 3.6884 | 4.023 | 4.3305 | 4.6755 | 5.0639 | 5.5012 | 5.9907 |
| Permeate: Ba | ug/L |   | 2.2494 | 2.5127 | 2.8252 | 3.203 | 3.6689 | 4.2556 | 4.8468 | 5.4148 | 6.0765 | 6.8515 | 7.7606 | 8.8221 |
| Permeate: HCO3 | mg/L |   | 49.8021 | 54.861 | 60.7805 | 67.8271 | 76.3733 | 86.9427 | 97.4296 | 107.339 | 118.721 | 131.854 | 147.025 | 164.46 |
| Permeate: SO4 | mg/L |   | 8.5249 | 9.5894 | 10.8623 | 12.413 | 14.3414 | 16.792 | 19.2806 | 21.691 | 24.5196 | 27.8573 | 31.8028 | 36.4469 |
| Permeate: Cl | mg/L |   | 53.253 | 56.5983 | 60.3702 | 64.686 | 69.7018 | 75.6237 | 81.2695 | 86.3816 | 92.042 | 98.3292 | 105.309 | 113.01 |
| Permeate: NO3-N | mg/L |   | 6.3923 | 6.4875 | 6.5898 | 6.7011 | 6.8236 | 6.9598 | 7.0831 | 7.1888 | 7.3004 | 7.4184 | 7.5429 | 7.6732 |
| Permeate: F | mg/L |   | 0.2589 | 0.2752 | 0.2935 | 0.3145 | 0.3389 | 0.3677 | 0.3951 | 0.42 | 0.4475 | 0.4781 | 0.512 | 0.5495 |
| Permeate: SiO2 | mg/L |   | 25.9985 | 27.0595 | 28.2301 | 29.539 | 31.0229 | 32.7281 | 34.3161 | 35.7185 | 37.2384 | 38.8894 | 40.6804 | 42.6099 |
| Permeate: Cr(VI) | mg/L |   | 0.0339 | 0.0381 | 0.0432 | 0.0494 | 0.0571 | 0.0669 | 0.0768 | 0.0865 | 0.0978 | 0.1111 | 0.1269 | 0.1456 |
| Permeate: Cr total | mg/L |   | 0.0344 | 0.0387 | 0.0439 | 0.0501 | 0.058 | 0.0679 | 0.078 | 0.0878 | 0.0993 | 0.1129 | 0.129 | 0.1479 |
| Permeate: PFOS | ng/L |   | 7.9604 | 8.9623 | 10.1614 | 11.6236 | 13.4437 | 15.7594 | 18.1133 | 20.3956 | 23.0763 | 26.2424 | 29.9887 | 34.4026 |
| Permeate: PFOA | ng/L |   | 1.0546 | 1.1854 | 1.3417 | 1.5319 | 1.7683 | 2.0683 | 2.3728 | 2.6674 | 3.0129 | 3.4202 | 3.9013 | 4.4671 |
| Feed side out: Ca | mg/L | (Cf - y Cp)/(1 - y) | 140.949 | 157.498 | 177.249 | 201.269 | 231.077 | 268.853 | 299.003 | 333.927 | 374.643 | 422.299 | 478.041 | 542.717 |
| Feed side out: Mg | mg/L |   | 39.9071 | 44.7346 | 50.5154 | 57.5701 | 66.3585 | 77.5428 | 86.5017 | 96.9112 | 109.087 | 123.385 | 140.169 | 159.712 |
| Feed side out: Na | mg/L |   | 171.1 | 187.424 | 206.51 | 229.213 | 256.722 | 290.686 | 317.187 | 347.292 | 381.688 | 421.105 | 466.214 | 517.386 |
| Feed side out: K | mg/L |   | 6.4796 | 6.9871 | 7.5709 | 8.2534 | 9.0649 | 10.0463 | 10.7985 | 11.64 | 12.5861 | 13.6525 | 14.8519 | 16.1885 |
| Feed side out: Ba | ug/L |   | 30.6344 | 34.3122 | 38.7125 | 44.0776 | 50.7546 | 59.2428 | 66.0358 | 73.9224 | 83.1393 | 93.954 | 106.637 | 121.392 |
| Feed side out: HCO3 | mg/L |   | 269.926 | 298.052 | 331.211 | 371.005 | 419.689 | 480.431 | 528.26 | 583.021 | 646.096 | 718.996 | 803.158 | 899.502 |
| Feed side out: SO4 | mg/L |   | 466.464 | 526.215 | 598.235 | 686.747 | 797.853 | 940.433 | 1055.47 | 1189.96 | 1348.28 | 1535.47 | 1756.72 | 2016.22 |
| Feed side out: Cl | mg/L |   | 111.575 | 118.764 | 126.925 | 136.329 | 147.338 | 160.429 | 170.315 | 181.234 | 193.351 | 206.821 | 221.758 | 238.162 |
| Feed side out: NO3-N | mg/L |   | 7.3456 | 7.4579 | 7.5792 | 7.7118 | 7.8586 | 8.0227 | 8.14 | 8.2638 | 8.3946 | 8.533 | 8.6787 | 8.8304 |
| Feed side out: F | mg/L |   | 0.5425 | 0.5775 | 0.6171 | 0.6629 | 0.7164 | 0.78 | 0.8281 | 0.8812 | 0.9401 | 1.0056 | 1.0782 | 1.158 |
| Feed side out: SiO2 | mg/L |   | 39.7989 | 41.465 | 43.3145 | 45.3959 | 47.7708 | 50.5168 | 52.5399 | 54.7283 | 57.1044 | 59.6865 | 62.4832 | 65.481 |
| Feed side out: Cr(VI) | mg/L |   | 2.3067 | 2.6034 | 2.9612 | 3.4011 | 3.9537 | 4.6632 | 5.2359 | 5.9059 | 6.6949 | 7.6282 | 8.732 | 10.0272 |
| Feed side out: Cr total | mg/L |   | 2.3432 | 2.6446 | 3.008 | 3.4549 | 4.0162 | 4.737 | 5.3188 | 5.9993 | 6.8008 | 7.7489 | 8.8702 | 10.1859 |
| Feed side out: PFOS | ng/L |   | 697.472 | 787.517 | 896.151 | 1029.8 | 1197.73 | 1413.5 | 1587.76 | 1791.66 | 2031.93 | 2316.26 | 2652.67 | 3047.62 |
| Feed side out: PFOA | ng/L |   | 43.5589 | 49.1005 | 55.7748 | 63.9704 | 74.2485 | 87.4247 | 98.046 | 110.454 | 125.05 | 142.293 | 162.656 | 186.518 |
| TDS, feed side in | mg/L | sum of ions plus silica | 1167.9 | 1284.44 | 1420.57 | 1582.34 | 1778.21 | 2020.25 | 2325.69 | 2568.68 | 2849.42 | 3175.96 | 3557.3 | 4002.48 |
| TDS, permeate | mg/L | sum of ions plus silica | 226.579 | 243.474 | 263.002 | 285.958 | 313.446 | 346.998 | 379.936 | 410.727 | 445.787 | 485.901 | 531.85 | 584.234 |
| TDS, feed side out | mg/L | sum of ions plus silica | 1284.44 | 1420.57 | 1582.34 | 1778.21 | 2020.25 | 2325.69 | 2568.68 | 2849.42 | 3175.96 | 3557.3 | 4002.48 | 4518.1 |

… (6 more rows in the original file)

**Sheet: 8c\_Stage\_Results**

| 8c. Stage by stage results and water quality, both cases |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Summed from the final pass on sheets 8a and 8b. |   |   |   |   |   |   |   |   |   |
| Item | Units | Start-up stage 1 | Start-up stage 2 | Start-up system | Year 3 stage 1 | Year 3 stage 2 | Year 3 system | Limit | Limit source |
| Hydraulics |   |   |   |   |   |   |   |   |   |
| Vessels | - | 6 | 3 | 9 | 6 | 3 | 9 |   |   |
| Elements | - | 36 | 18 | 54 | 36 | 18 | 54 |   |   |
| Feed flow | gpm | 240 | 104.471 | 240 | 240 | 104.471 | 240 |   |   |
| Permeate flow | gpm | 135.529 | 56.4706 | 192 | 135.529 | 56.4706 | 192 |   |   |
| Concentrate flow | gpm | 104.471 | 48 | 48 | 104.471 | 48 | 48 | 50 | BOD-02 Rev. 1, Sec. 5 (system) |
| Recovery | - | 0.5647 | 0.5405 | 0.8 | 0.5647 | 0.5405 | 0.8 |   |   |
| Average flux | gfd | 13.5529 | 11.2941 | 12.8 | 13.5529 | 11.2941 | 12.8 | 13 | BOD-02 Rev. 1, Sec. 7 (system) |
| Lead element flux | gfd | 16.7267 | 14.9972 | 16.7267 | 15.8629 | 13.9181 | 15.8629 | 17 | NX-TDG-07 Rev. C, Sec. 3 |
| Stage 1 / stage 2 flux ratio | - |   |   | 1.2 |   |   | 1.2 | 1.3 | NX-TDG-07 Rev. C, Sec. 3 |
| Highest element recovery | - | 0.1454 | 0.1239 | 0.1454 | 0.1544 | 0.1311 | 0.1544 | 0.17 | NX-TDG-07 Rev. C, Sec. 3 |
| Highest polarization factor | - | 1.1072 | 1.0906 | 1.1072 | 1.1141 | 1.0961 | 1.1141 | 1.2 | NX-TDG-07 Rev. C, Sec. 4 |
| Feed per vessel | gpm | 40 | 34.8235 | 40 | 40 | 34.8235 | 40 | 75 | NX-TDG-07 Rev. C, Sec. 2 |
| Concentrate per vessel | gpm | 17.4118 | 16 | 16 | 17.4118 | 16 | 16 | 14 | NX-TDG-07 Rev. C, Sec. 3 (minimum) |
| Vessel inlet pressure | psig | 99.5141 | 103.277 | 103.277 | 117.264 | 116.56 | 117.264 | 300 | NX-TDG-07 Rev. C, Sec. 7 |
| Vessel pressure drop | psi | 17.5734 | 13.9388 | 17.5734 | 17.8487 | 14.2553 | 17.8487 | 50 | NX-TDG-07 Rev. C, Sec. 2 |
| Highest element pressure drop | psi | 4.7789 | 3.764 | 4.7789 | 4.8048 | 3.7933 | 4.8048 | 13 | NX-TDG-07 Rev. C, Sec. 2 |
| Concentrate pressure leaving stage | psig | 81.9407 | 89.3383 | 89.3383 | 99.4149 | 102.305 | 102.305 |   |   |
| Permeate pressure at vessel | psig | 23 | 23 | 23 | 23 | 23 | 23 |   |   |
| Mean net driving pressure | psi | 52.0582 | 43.3818 |   | 70.5114 | 58.7595 |   |   |   |
| Mean net osmotic pressure | psi | 13.7543 | 28.466 |   | 12.9029 | 26.2022 |   |   |   |
| Closure: largest flux change, last pass | gfd | 0.001 | 0.0082 | 0.0082 | 0.0003 | 0.0018 | 0.0018 | 0.05 | Set here; 0.4 % of design flux |
| Feed to stage |   |   |   |   |   |   |   |   |   |
| Calcium, dissolved | mg/L | 126.846 | 273.896 | 126.846 | 126.846 | 268.853 | 126.846 |   |   |
| Magnesium, dissolved | mg/L | 35.806 | 78.6061 | 35.806 | 35.806 | 77.5428 | 35.806 |   |   |
| Sodium, dissolved | mg/L | 156.917 | 305.477 | 156.917 | 156.917 | 290.686 | 156.917 |   |   |
| Potassium, dissolved | mg/L | 6.0318 | 10.8194 | 6.0318 | 6.0318 | 10.0463 | 6.0318 |   |   |
| Barium, dissolved | ug/L | 27.5076 | 60.1319 | 27.5076 | 27.5076 | 59.2428 | 27.5076 |   |   |
| Alkalinity, bicarbonate (as HCO3) | mg/L | 245.677 | 498.616 | 245.677 | 245.677 | 480.431 | 245.677 |   |   |
| Sulfate | mg/L | 416.018 | 943.939 | 416.018 | 416.018 | 940.433 | 416.018 |   |   |
| Chloride | mg/L | 105.15 | 176.3 | 105.15 | 105.15 | 160.429 | 105.15 |   |   |
| Nitrate as N | mg/L | 7.2406 | 9.4904 | 7.2406 | 7.2406 | 8.0227 | 7.2406 |   |   |
| Fluoride | mg/L | 0.5113 | 0.8572 | 0.5113 | 0.5113 | 0.78 | 0.5113 |   |   |
| Silica, dissolved (as SiO2) | mg/L | 38.2786 | 57.3997 | 38.2786 | 38.2786 | 50.5168 | 38.2786 |   |   |
| Chromium, hexavalent | mg/L | 2.0563 | 4.6771 | 2.0563 | 2.0563 | 4.6632 | 2.0563 |   |   |
| Chromium, total dissolved | mg/L | 2.0889 | 4.7512 | 2.0889 | 2.0889 | 4.737 | 2.0889 |   |   |
| PFOS | ng/L | 621.517 | 1416.79 | 621.517 | 621.517 | 1413.5 | 621.517 |   |   |
| PFOA | ng/L | 38.8767 | 87.8566 | 38.8767 | 38.8767 | 87.4247 | 38.8767 |   |   |
| TDS, sum of ions | mg/L | 1167.9 | 2398.42 | 1167.9 | 1167.9 | 2325.69 | 1167.9 |   |   |
| Permeate |   |   |   |   |   |   |   |   |   |
| Calcium, dissolved | mg/L | 13.4954 | 28.5107 | 17.9117 | 17.3832 | 36.0681 | 22.8787 |   |   |
| Magnesium, dissolved | mg/L | 2.8142 | 6.0414 | 3.7634 | 3.6339 | 7.6985 | 4.8294 |   |   |
| Sodium, dissolved | mg/L | 42.4016 | 81.0315 | 53.7634 | 53.8031 | 97.9905 | 66.7994 |   |   |
| Potassium, dissolved | mg/L | 2.3414 | 4.1333 | 2.8684 | 2.9373 | 4.8254 | 3.4926 |   |   |
| Barium, dissolved | ug/L | 2.3596 | 5.0447 | 3.1493 | 3.0449 | 6.4164 | 4.0365 |   |   |
| Alkalinity, bicarbonate (as HCO3) | mg/L | 50.7031 | 100.884 | 65.4622 | 64.7209 | 124.221 | 82.2209 |   |   |
| Sulfate | mg/L | 9.079 | 20.1221 | 12.327 | 11.7816 | 26.0166 | 15.9684 | 250 | BOD-02 Rev. 1, Sec. 4 |
| Chloride | mg/L | 50.3054 | 83.1784 | 59.9739 | 62.5389 | 94.3562 | 71.8969 | 250 | BOD-02 Rev. 1, Sec. 4 |
| Nitrate as N | mg/L | 5.5065 | 7.1676 | 5.995 | 6.6378 | 7.3361 | 6.8432 | 10 | BOD-02 Rev. 1, Sec. 4 |
| Fluoride | mg/L | 0.2446 | 0.4044 | 0.2916 | 0.3041 | 0.4588 | 0.3496 |   |   |
| Silica, dissolved (as SiO2) | mg/L | 23.5395 | 34.9237 | 26.8878 | 28.8451 | 37.7973 | 31.4781 |   |   |
| Chromium, hexavalent | mg/L | 0.0361 | 0.0802 | 0.0491 | 0.0469 | 0.1038 | 0.0636 |   |   |
| Chromium, total dissolved | mg/L | 0.0367 | 0.0814 | 0.0498 | 0.0476 | 0.1054 | 0.0646 | 0.1 | BOD-02 Rev. 1, Sec. 4 |
| PFOS | ng/L | 8.4941 | 18.9104 | 11.5577 | 11.0303 | 24.5003 | 14.992 | 25 | BOD-02 Rev. 1, Sec. 4 |
| PFOA | ng/L | 1.1213 | 2.4756 | 1.5196 | 1.4542 | 3.1951 | 1.9663 | 10 | BOD-02 Rev. 1, Sec. 4 |
| TDS, sum of ions | mg/L | 219.383 | 391.142 | 269.9 | 275.439 | 462.145 | 330.353 | 500 | BOD-02 Rev. 1, Sec. 4 |
| Concentrate leaving stage |   |   |   |   |   |   |   |   |   |

… (16 more rows in the original file)

**Sheet: 9\_Pumps\_Filter**

| 9. Pumps, motors, cartridge filter and control valve |   |   |   |   |
|---|---|---|---|---|
| Pumps are sized on the end of year 3 case (BOD Sec. 7). Start-up is checked against that size. |   |   |   |   |
| 9.1 P-201 NF feed pump, one, VFD |   |   |   |   |
| Item | Units | Year 3 | Start-up | Relation or source |
| Flow | gpm | 240 | 240 |   |
| Suction pressure | psig | 14 | 14 | TP-1 less static mixer less cartridge filter at change-out |
| Stage 1 vessel inlet pressure | psig | 117.264 | 99.5141 | Sheet 8c |
| Discharge pressure | psig | 122.264 | 104.514 | Vessel inlet + 5 psi (NX-TDG-07 Rev. C, Sec. 5) |
| Pressure rise | psi | 108.264 | 90.5141 |   |
| Pressure rise | ft | 250.089 | 209.088 |   |
| Brake horsepower | hp | 21.0548 | 17.6029 | gpm x psi / (1714 x 0.72) |
| 1.10 x brake horsepower | hp | 23.1602 | 19.3632 |   |
| Motor | hp | 25 | 20 | Next standard size above. Buy the year 3 size. |
| 9.2 P-202 interstage booster pump, one, VFD |   |   |   |   |
| Item | Units | Year 3 | Start-up | Relation or source |
| Flow | gpm | 104.471 | 104.471 | Sheet 8c |
| Suction pressure | psig | 96.4149 | 78.9407 | Stage 1 concentrate less the 3 psi interstage allowance, all taken on the suction side |
| Discharge pressure = stage 2 vessel inlet | psig | 116.56 | 103.277 | Sheet 8c |
| Pressure rise | psi | 20.1454 | 24.3365 | Higher at start-up than at year 3 |
| Pressure rise | ft | 46.5358 | 56.2174 |   |
| Brake horsepower | hp | 1.9805 | 2.3925 | gpm x psi / (1714 x 0.62) |
| 1.10 x brake horsepower | hp | 2.1785 | 2.6317 |   |
| Motor | hp | 3 | 3 | The year 3 motor also covers start-up |
| Pump selection point, pressure rise | psi | 25 |   | Higher of the two cases, rounded up to 5 psi. The VFD brings it down to the year 3 duty. |
| 1.10 x brake horsepower at the selection point | hp | 2.7035 |   | Below the motor size above |
| 9.3 F-201 cartridge filter, 5 micron, one housing |   |   |   |   |
| Item | Units | Year 3 | Start-up | Relation or source |
| Ten-inch lengths needed at 4 and at 3 gpm each | - | 60 | 80 | NX-TDG-07 Rev. C, Sec. 5. Left column 4 gpm, right column 3 gpm. |
| Cartridges of chosen length, least and most | - | 15 | 20 | Range 15 to 20 cartridges, 40 in long |
| Cartridges selected | - | 18 |   | Between the two ends. The pilot cartridge loaded very little. |
| Loading | gpm/10 in | 3.3333 |   | Guide range 3 to 4 |
| Pressure drop at change-out | psi | 15 |   | NX-TDG-07 Rev. C, Sec. 5 |
| 9.4 FV-204 concentrate flow control valve |   |   |   |   |
| Item | Units | Year 3 | Start-up | Relation or source |
| Flow | gpm | 48 | 48 |   |
| Upstream pressure | psig | 102.305 | 89.3383 | Stage 2 outlet |
| Downstream pressure at TP-2 | psig | 10 | 10 | BOD-02 Rev. 1, Sec. 2. Pipe friction to TP-2 is left in the valve drop at this stage. |
| Valve pressure drop | psi | 92.3049 | 79.3383 |   |
| Flow coefficient Cv | - | 4.9961 | 5.3889 | Q/sqrt(dP), specific gravity 1.0 |
| 9.5 P-203 antiscalant metering pump |   |   |   |   |
| Item | Units | Year 3 | Start-up | Relation or source |
| Feed rate, neat product | mL/min | 2.37 | 2.37 | Sheet 5\_pH\_Chem |
| Discharge pressure | psig | 30 | 30 | Injection ahead of MX-201. Fractional hp, paced by FIT-201. |
| 9.6 Electrical load |   |   |   |   |
| Item | Units | Year 3 | Start-up | Relation or source |
| Shaft power, P-201 plus P-202 | hp | 23.0352 | 19.9954 |   |
| Power drawn | kW | 19.086 | 16.5673 | Motor efficiency assumed 90 %, VFD loss not included |
| Connected motor load | hp | 28 |   |   |
| Energy per 1,000 gal of feed | kWh | 1.3254 | 1.1505 |   |
| No installed spare pumps are shown. BOD Sec. 7 waives standby for the membrane skid, and P-201 and P-202 are part of that skid. T-101 (30,000 gal) holds 125 minutes of flow if it starts empty, which covers a cartridge change. A shelf spare for each pump is recommended. Confirm with Snowbank. |   |   |   |   |

… (7 more sheets in the original file: 10\_Streams, 11\_Checks, 8a\_Iteration, 8b\_Iteration, Data\_EW, Data\_Pilot\_Lab, Data\_Pilot\_Log)

## PFD-200\_NF\_Process\_Flow\_Diagram.pdf

[Open the file](output/PFD-200_NF_Process_Flow_Diagram.pdf) · PDF, 13 KB

```
NF-201 MEMBRANE SKID, 6:3 ARRAY, 54 NX-400 ELEMENTS, 22 FT 6 IN LONG
TP-1
FILTERED WATER FROM
F-102A/B (PFD-100)
240 gpm, 30 psig
1
FIT
201
AIT
206
TIT
207
pH
S
MX-201
STATIC MIXER
F-201
CARTRIDGE FILTER
5 MICRON
PDI
208
3
PIT
209
PALL TRIP
VFD
P-201
NF FEED PUMP
4
PIT
210
PAHH TRIP
FIC
201
FEED FLOW SET POINT 240 gpm
T-201
ANTISCALANT DRUM
AQUAHOLD 2140
P-203
METERING PUMP
PACED BY FIT-201
2
NF-201 STAGE 1
6 VESSELS x 6 ELEMENTS
S
CC
5
S
CC
VFD
P-202
INTERSTAGE
BOOSTER PUMP
6
CC
PIT
212
NF-201 STAGE 2
3 VESSELS x 6 ELEMENTS
CC
10
FIT
204
S
FV-204
FIC
204
XV-216
FLUSH BYPASS
PDIT
211
PDIT
213
11
TP-2
NF CONCENTRATE TO T-301 (PFD-100)
D007 HAZARDOUS WASTE, 10 psig, 50 gpm MAX
DOUBLE-
CONTAINED
PIPE, SKID
TO T-301
7
FIT
202
8
FIT
203
S
S
FFIC
202
STAGE FLUX RATIO 1.20
CIT
205
S
PSV-214
9
TP-3
PERMEATE TO IX-401A/B
(PFD-100), 20 psig
CC
AREA 200 NANOFILTRATION SYSTEM
240 gpm FEED, 80 % RECOVERY, pH AS RECEIVED (ABOUT 7.6), NO ACID
STREAM TABLE, END OF YEAR 3 CASE, 12.5 deg C
STREAM NUMBER
1
NF FEED
AT TP-1
2
ANTI-
SCALANT
3
FILTERED
FEED
4
P-201
DISCHARGE
5
STAGE 1
CONC.
6
STAGE 2
FEED
7
STAGE 1
PERMEATE
8
STAGE 2
PERMEATE
9
COMBINED
PERMEATE
AT TP-3
10
STAGE 2
CONC.
11
NF CONC.
AT TP-2
(D007)
Flow
gpm
240.0
0.90 gal/d
240.0
240.0
104.5
104.5
135.5
56.5
192.0
48.0
48.0
Pressure
psig
30
30
14
122
99
117
23
23
20
102
10
TDS
mg/L
1,168
-
1,168
1,168
2,326
2,326
275
462
330
4,518
4,518
Total chromium
mg/L
2.09
-
2.09
2.09
4.74
4.74
0.048
0.105
0.065
10.19
10.19
PFOS
ng/L
622
-
622
622
1,413
1,413
11.0
24.5
15.0
3,048
3,048
PFOA
ng/L
38.9
-
38.9
38.9
87.4
87.4
1.5
3.2
2.0
186.5
186.5
Calcium
mg/L
127
-
127
127
269
269
17.4
36.1
22.9
543
543
Sulfate
mg/L
416
-
416
416
940
940
11.8
26.0
16.0
2,016
2,016
Silica as SiO2
mg/L
38.3
-
38.3
38.3
50.5
50.5
28.8
37.8
31.5
65.5
65.5
Nitrate as N
mg/L
7.2
-
7.2
7.2
8.0
8.0
6.6
7.3
6.8
8.8
8.8
NOTES
1. VALUES ARE FROM THE PROCESS DESIGN CALCULATIONS WORKBOOK, SHEET 10. PRESSURES ARE GAUGE, WITH F-201 AT CHANGE-OUT.
2. TDS IS THE SUM OF IONS PLUS SILICA, BICARBONATE COUNTED IN FULL.
3. START-UP CASE (NEW MEMBRANE, 15 deg C): P-201 DISCHARGE 105 psig, P-202 RISE 24 psi, SAME FLOWS.
4. STREAM 11 CARRIES MORE THAN 5.0 mg/L TOTAL CHROMIUM. TREAT AS D007. DOUBLE-CONTAINED PIPE FROM SKID TO T-301.
5. FIC-204 HOLDS 48 gpm. ALARMS AT 45 AND 50 gpm (81.25 AND 79.2 % RECOVERY).
6. FFIC-202 SETS P-202 SPEED TO HOLD THE STAGE FLUX RATIO (GUIDE LIMIT 1.3).
7. LOW pH ALARM ON AIT-206 AT 7.4. CHROMIUM PASSAGE RISES AS pH FALLS.
8. ON EVERY STOP, FLUSH WITH FEED WATER THROUGH XV-216, 50 gpm MAX AT TP-2.
9. CC = CLEANING CONNECTION FOR THE LEASED MOBILE CLEANING SKID. S = SAMPLE VALVE.
    EACH VESSEL PERMEATE PORT ALSO HAS A SAMPLE VALVE.
10. SKID LEAVES 18 in OF THE 24 ft BAY. ELEMENT LOADING SPACE TO BE CONFIRMED.
EQUIPMENT LIST   (VESSELS RATED 300 psig)
TAG
ITEM
SIZE
DUTY
MX-201
STATIC MIXER
IN-LINE, 1 psi MAX
240 gpm
F-201
CARTRIDGE FILTER
18 x 40 in, 5 micron
240 gpm, 3.3 gpm PER 10 in
P-201
NF FEED PUMP
25 hp, VFD
240 gpm, 108 psi (250 ft)
NF-201
STAGE 1
6 VESSELS, 36 NX-400
135.5 gpm PERM., 13.6 gfd
NF-201
STAGE 2
3 VESSELS, 18 NX-400
56.5 gpm PERM., 11.3 gfd
P-202
BOOSTER PUMP
3 hp, VFD, SELECT 25 psi
104.5 gpm, 20 psi (47 ft)
T-201
ANTISCALANT DRUM
55 gal + 1 SPARE
3.0 mg/L, 61 DAYS PER DRUM
P-203
METERING PUMP
FRACTIONAL hp
2.4 mL/min NEAT, 30 psig
LINDAHL CHROME SITE REMEDIATION TRUST - BOISE, IDAHO
PROCESS FLOW DIAGRAM - AREA 200 NANOFILTRATION SYSTEM
OSTRANDER FILTRATION CORPORATION
DRAWING PFD-200   REV A
30 PERCENT SUBMITTAL
AUG 2026  SCALE: NONE  11 x 17
DRAWN:                          CHECKED:
NOT FOR CONSTRUCTION
LEGEND
PROCESS LINE
CONTROL SIGNAL
DOUBLE-CONTAINED PIPE
TP
TIE-IN POINT, BATTERY LIMIT
#
STREAM NUMBER
PALL/PAHH LOW-LOW / HIGH-HIGH PRESSURE
CC
CLEANING CONNECTION
S
SAMPLE VALVE
```
