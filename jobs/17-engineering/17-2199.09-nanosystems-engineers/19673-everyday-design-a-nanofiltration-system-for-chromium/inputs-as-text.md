# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_Basis\_of\_Design\_SE-2217-BOD-02\_Rev1.docx

[Open the file](inputs/01_Basis_of_Design_SE-2217-BOD-02_Rev1.docx) · Word document, 39 KB

Lindahl Chrome Site, Boise, Idaho  
Prepared for the Lindahl Chrome Site Remediation Trust by Snowbank Environmental, Inc.  
Document SE-2217-BOD-02, Rev. 1, 20 July 2026. Prepared by Marilyn Hill, P.E.

#### 1. Background

Lindahl Chrome & Hydraulics plated hydraulic cylinders at the site from 1958 to 2003. Chromic acid lost from the plating pits, and the PFOS mist suppressant used from the 1980s, reached the shallow aquifer. The plume is hexavalent chromium and PFAS in oxic, hard, sulfate-bearing ground water. The Trust operates a hydraulic containment system under a Consent Order with the Idaho Department of Environmental Quality (DEQ).

The present plant treats 50 gpm from EW-1 by ferrous sulfate reduction, precipitation and ion exchange. Containment of the full plume needs 240 gpm from five wells. The existing chemical plant cannot take that flow. The nanofiltration (NF) system will concentrate the chromium and PFAS so that the existing plant treats only the NF concentrate, and the NF permeate is polished and returned to the aquifer.

#### 2. Battery limits

| **Tie-in** | **Stream**                            | **Condition at tie-in**                       |
|------------|---------------------------------------|-----------------------------------------------|
| TP-1       | NF feed, filtered water from F-102A/B | 240 gpm, 30 psig, after equalization in T-101 |
| TP-2       | NF concentrate to T-301               | 10 psig, 50 gpm maximum                       |
| TP-3       | NF permeate to IX-401A/B              | 20 psig                                       |

The NF system includes everything between these points: chemical feed, cartridge filtration, pumps, membrane skid and instruments. See drawing PFD-100. The Trust has a mobile cleaning skid on lease, so cleaning connections are needed but a cleaning system is not.

#### 3. Design flow and influent

The system runs at a constant 240 gpm. T-101 evens out short well outages. Design pumping rates come from the 2025 capture-zone model.

| **Well**  | **EW-1** | **EW-2** | **EW-3** | **EW-4** | **EW-5** | **Total** |
|-----------|----------|----------|----------|----------|----------|-----------|
| Rate, gpm | 70       | 55       | 45       | 40       | 30       | 240       |

The design influent is the flow-weighted blend of the five wells at these rates, from the results in the monitoring workbook for the four rounds Q3-25 to Q2-26 (three rounds for EW-5):

- Chromium (hexavalent and total), PFOS and PFOA: the highest result at each well in those rounds. Take the higher of a sample and its field duplicate.

- All other parameters: the mean at each well in those rounds. Average a sample with its field duplicate first.

- Results with a U qualifier: use the value shown.

Iron and manganese have stayed low in all wells and need no treatment. PFHxS and PFBS are tracked by the Trust and are handled in the ion exchange design; they carry no NF criterion.

#### 4. NF permeate criteria

Criteria apply to the combined NF permeate at TP-3, at the end of the third year of membrane life.

| **Parameter**          | **Limit** | **Source**                                             |
|------------------------|-----------|--------------------------------------------------------|
| Chromium, total        | 0.10 mg/L | Idaho Ground Water Quality Rule, Consent Order Table 2 |
| PFOS                   | 25 ng/L   | Influent limit of IX-401A/B                            |
| PFOA                   | 10 ng/L   | Influent limit of IX-401A/B                            |
| Nitrate as N           | 10 mg/L   | Consent Order Table 2                                  |
| Sulfate                | 250 mg/L  | Consent Order Table 2                                  |
| Chloride               | 250 mg/L  | Consent Order Table 2                                  |
| Total dissolved solids | 500 mg/L  | Consent Order Table 2                                  |

Discharge limits for PFOS and PFOA at the infiltration gallery are 4.0 ng/L each and are met by IX-401A/B, which is designed by others.

#### 5. Concentrate

T-301 and the equipment after it can accept no more than 50 gpm, with total chromium no higher than 15 mg/L. There is no other outlet for concentrate. Where total chromium in the concentrate is 5.0 mg/L or more, treat the stream as D007 hazardous waste and show double-contained pipe from the skid to T-301.

#### 6. Site conditions and utilities

- Feed temperature: 12.5 to 15.0 deg C. Size pressure and pumps at the low end.

- The system is indoors in the treatment building. The open bay is 24 ft long by 12 ft wide, with 14 ft clear height.

- Power: 480 V, 3 phase, 60 Hz. Pumps are to have variable frequency drives.

- 93 % sulfuric acid is on site for T-301 and can be extended to Area 200 if the NF design needs it.

- Chemical storage: at least 30 days at design flow.

#### 7. Design requirements

- Membrane: Ostrander NX-400, one skid, one train. Standby is not required for the membrane skid.

- Average system flux is not to exceed 13 gfd, the flux at which the pilot was run.

- Use pilot PT-26-04 for specific flux and solute passage. Aging factors are those of the NX-400 design guide.

- Recovery is to be chosen by the designer from the concentrate limit, scale control and the pilot results.

- Carry two operating cases: start-up with new membrane at 15 deg C, and end of year 3 at 12.5 deg C.

- Feed and booster pumps, if any, are sized on the end of year 3 case.

#### 8. Submittal

Two documents go into the 30 percent design package for DEQ:

1.  Process design calculations, Excel workbook with live formulas where practical. Design influent; recovery selection and scale check; pH and chemical feed; array and element count; stage-by-stage flows, pressures, flux and concentrations for both cases; permeate and concentrate quality against Sections 4 and 5; pump duties and motor sizes; cartridge filter size. State the source of each input.

2.  Process flow diagram PFD-200, 11 x 17 PDF. All Area 200 equipment with tag, size and duty; tie-in points; main control valves and instruments; stream table for the end of year 3 case with flow, pressure, TDS, total chromium, PFOS, PFOA, calcium, sulfate, silica and nitrate for each main stream.

## 02\_EW\_Groundwater\_Results\_2025-2026.xlsx

[Open the file](inputs/02_EW_Groundwater_Results_2025-2026.xlsx) · Excel workbook, 45 KB

**Sheet: Results**

| Well | Sample ID | Sample type | Round | Sample date | Lab SDG | Analyte | Result | Units | Qual | RL | Dilution | Method |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 |   | pH (field) | 7.59 | SU |   |   |   | Field |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 |   | Temperature (field) | 13.5 | deg C |   |   |   | Field |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Calcium, dissolved | 141 | mg/L |   | 0.5 | 1 | EPA 200.7 |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Magnesium, dissolved | 37.1 | mg/L |   | 0.5 | 1 | EPA 200.7 |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Sodium, dissolved | 194 | mg/L |   | 1 | 1 | EPA 200.7 |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Potassium, dissolved | 6.28 | mg/L |   | 0.5 | 1 | EPA 200.7 |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Barium, dissolved | 28.6 | ug/L |   | 1 | 1 | EPA 200.8 |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Iron, dissolved | 0.02 | mg/L | U | 0.02 | 1 | EPA 200.7 |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Manganese, dissolved | 0.0065 | mg/L |   | 0.002 | 1 | EPA 200.8 |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Alkalinity, bicarbonate (as HCO3) | 246 | mg/L |   | 5 | 1 | SM 2320B |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Sulfate | 513 | mg/L |   | 5 | 1 | EPA 300.0 |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Chloride | 119 | mg/L |   | 1 | 1 | EPA 300.0 |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Nitrate as N | 6.6 | mg/L |   | 0.1 | 1 | EPA 300.0 |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Fluoride | 0.425 | mg/L |   | 0.1 | 1 | EPA 300.0 |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Silica, dissolved (as SiO2) | 37.1 | mg/L |   | 0.5 | 1 | EPA 200.7 |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Total dissolved solids | 1210 | mg/L |   | 10 | 1 | SM 2540C |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Chromium, hexavalent | 3650 | ug/L | D | 5 | 10 | EPA 218.6 |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Chromium, total dissolved | 3660 | ug/L |   | 2 | 1 | EPA 200.8 |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | PFOS | 969 | ng/L | D | 10 | 5 | EPA 1633 |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | PFOA | 57 | ng/L |   | 2 | 1 | EPA 1633 |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | PFHxS | 96.4 | ng/L |   | 2 | 1 | EPA 1633 |
| EW-1 | EW-1-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | PFBS | 46.1 | ng/L |   | 2 | 1 | EPA 1633 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | Calcium, dissolved | 142 | mg/L |   | 0.5 | 1 | EPA 200.7 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | Magnesium, dissolved | 36.9 | mg/L |   | 0.5 | 1 | EPA 200.7 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | Sodium, dissolved | 193 | mg/L |   | 1 | 1 | EPA 200.7 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | Potassium, dissolved | 6.33 | mg/L |   | 0.5 | 1 | EPA 200.7 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | Barium, dissolved | 29.5 | ug/L |   | 1 | 1 | EPA 200.8 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | Iron, dissolved | 0.02 | mg/L | U | 0.02 | 1 | EPA 200.7 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | Manganese, dissolved | 0.0064 | mg/L |   | 0.002 | 1 | EPA 200.8 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | Alkalinity, bicarbonate (as HCO3) | 235 | mg/L |   | 5 | 1 | SM 2320B |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | Sulfate | 494 | mg/L |   | 5 | 1 | EPA 300.0 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | Chloride | 122 | mg/L |   | 1 | 1 | EPA 300.0 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | Nitrate as N | 6.45 | mg/L |   | 0.1 | 1 | EPA 300.0 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | Fluoride | 0.429 | mg/L |   | 0.1 | 1 | EPA 300.0 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | Silica, dissolved (as SiO2) | 37.4 | mg/L |   | 0.5 | 1 | EPA 200.7 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | Total dissolved solids | 1200 | mg/L |   | 10 | 1 | SM 2540C |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | Chromium, hexavalent | 3540 | ug/L | D | 5 | 10 | EPA 218.6 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | Chromium, total dissolved | 3650 | ug/L |   | 2 | 1 | EPA 200.8 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | PFOS | 956 | ng/L | D | 10 | 5 | EPA 1633 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | PFOA | 54.9 | ng/L |   | 2 | 1 | EPA 1633 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | PFHxS | 96.2 | ng/L |   | 2 | 1 | EPA 1633 |
| EW-1 | EW-1-0325-D | FD | Q1-25 | 2025-03-18 | BAL01873 | PFBS | 46.8 | ng/L |   | 2 | 1 | EPA 1633 |
| EW-2 | EW-2-0325 | N | Q1-25 | 2025-03-18 |   | pH (field) | 7.57 | SU |   |   |   | Field |
| EW-2 | EW-2-0325 | N | Q1-25 | 2025-03-18 |   | Temperature (field) | 13.2 | deg C |   |   |   | Field |
| EW-2 | EW-2-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Calcium, dissolved | 136 | mg/L |   | 0.5 | 1 | EPA 200.7 |
| EW-2 | EW-2-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Magnesium, dissolved | 36.5 | mg/L |   | 0.5 | 1 | EPA 200.7 |
| EW-2 | EW-2-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Sodium, dissolved | 166 | mg/L |   | 1 | 1 | EPA 200.7 |
| EW-2 | EW-2-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Potassium, dissolved | 6.31 | mg/L |   | 0.5 | 1 | EPA 200.7 |
| EW-2 | EW-2-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Barium, dissolved | 28.1 | ug/L |   | 1 | 1 | EPA 200.8 |
| EW-2 | EW-2-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Iron, dissolved | 0.02 | mg/L | U | 0.02 | 1 | EPA 200.7 |
| EW-2 | EW-2-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Manganese, dissolved | 0.0026 | mg/L |   | 0.002 | 1 | EPA 200.8 |
| EW-2 | EW-2-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Alkalinity, bicarbonate (as HCO3) | 248 | mg/L |   | 5 | 1 | SM 2320B |
| EW-2 | EW-2-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Sulfate | 448 | mg/L |   | 5 | 1 | EPA 300.0 |
| EW-2 | EW-2-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Chloride | 107 | mg/L |   | 1 | 1 | EPA 300.0 |
| EW-2 | EW-2-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Nitrate as N | 6.9 | mg/L |   | 0.1 | 1 | EPA 300.0 |
| EW-2 | EW-2-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Fluoride | 0.484 | mg/L |   | 0.1 | 1 | EPA 300.0 |
| EW-2 | EW-2-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Silica, dissolved (as SiO2) | 38.6 | mg/L |   | 0.5 | 1 | EPA 200.7 |
| EW-2 | EW-2-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Total dissolved solids | 1120 | mg/L |   | 10 | 1 | SM 2540C |
| EW-2 | EW-2-0325 | N | Q1-25 | 2025-03-18 | BAL01873 | Chromium, hexavalent | 2450 | ug/L | D | 5 | 10 | EPA 218.6 |

… (679 more rows in the original file)

**Sheet: Notes**

- Lindahl Chrome Site, Boise, ID - extraction well monitoring results, March 2025 to June 2026
- Prepared by Snowbank Environmental, Inc. for the Lindahl Chrome Site Remediation Trust. Exported 7 July 2026.
- Sample type: N = normal sample, FD = field duplicate, EB = equipment blank.
- Qual: U = not detected, value shown is the reporting limit; D = result from a diluted run (RL adjusted).
- EW-5 was drilled in October 2025 and first sampled in round Q4-25.
- Well samples are field filtered (0.45 um) for metals. Units differ by analyte; see Units column.
- VOC scans (EPA 8260D) were non-detect at all wells in every round and are not included in this export.

## 03\_Pilot\_PT-26-04\_Data.xlsx

[Open the file](inputs/03_Pilot_PT-26-04_Data.xlsx) · Excel workbook, 28 KB

**Sheet: Summary**

| Pilot PT-26-04 - NX-400 nanofiltration element, Lindahl Chrome Site, Boise, ID |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ostrander Filtration Corporation, Engineered Membrane Systems, Boise. Field lead: Mark Miller. Data released to the Trust 2 July 2026. |   |   |   |   |   |   |   |   |   |   |   |
| Phase | Purpose | Start | End | System recovery (%) | Feed pH | Antiscalant | Average flux (gfd) | Specific flux, start (gfd/psi at 25 C) | Specific flux, end (gfd/psi at 25 C) | Vessel dP, start (psi) | Vessel dP, end (psi) |
| 1 | Baseline | 2026-05-04 | 2026-05-08 | 50 | 7.6 | AquaHold 2140, 3 mg/L | 13 | 0.357 | 0.356 | 2.3 | 2.3 |
| 2 | Recovery step | 2026-05-09 | 2026-05-14 | 70 | 7.6 | AquaHold 2140, 3 mg/L | 13 | 0.356 | 0.356 | 2.4 | 2.4 |
| 3 | Recovery step | 2026-05-15 | 2026-05-24 | 80 | 7.6 | AquaHold 2140, 3 mg/L | 13 | 0.356 | 0.353 | 2.4 | 2.4 |
| 4 | Recovery step | 2026-05-25 | 2026-05-31 | 85 | 7.6 | AquaHold 2140, 3 mg/L | 13 | 0.354 | 0.298 | 2.4 | 3.1 |
| 5 | Acid trial | 2026-06-03 | 2026-06-06 | 80 | 7 | AquaHold 2140, 3 mg/L | 13 | 0.354 | 0.354 | 2.4 | 2.3 |
| 6 | Acid trial | 2026-06-07 | 2026-06-10 | 80 | 6.6 | AquaHold 2140, 3 mg/L | 12.9 | 0.352 | 0.353 | 2.4 | 2.4 |
| 7 | Confirmation | 2026-06-11 | 2026-06-18 | 80 | 7.6 | AquaHold 2140, 3 mg/L | 13 | 0.352 | 0.35 | 2.3 | 2.3 |
| Unit: one 4-inch vessel holding three NX-4040 elements in series (85 sq ft each, 255 sq ft total), same membrane sheet and feed spacer as NX-400. |   |   |   |   |   |   |   |   |   |   |   |
| Concentrate is recycled to the vessel inlet so that the elements see the concentrations of the chosen system recovery. System recovery = permeate flow / raw feed flow. |   |   |   |   |   |   |   |   |   |   |   |
| Raw feed: water from EW-1 to EW-5, blended in T-101 at the design pumping proportions, through F-102 and a 5 um cartridge. |   |   |   |   |   |   |   |   |   |   |   |
| Permeate samples are composites of all three elements. Vessel feed is sampled downstream of the recycle tee. |   |   |   |   |   |   |   |   |   |   |   |
| Lab samples were taken on the last day of each phase. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Operating log**

| Date | Phase | Raw feed flow (gpm) | Permeate flow (gpm) | Concentrate bleed (gpm) | Recycle flow (gpm) | System recovery (%) | Feed temp (deg C) | Raw feed pH after acid | Vessel feed press. (psig) | Concentrate press. (psig) | Permeate press. (psig) | Raw feed cond. (uS/cm) | Vessel feed cond. (uS/cm) | Permeate cond. (uS/cm) | SDI-15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-05-04 | 1 | 4.61 | 2.3 | 2.31 | 5.39 | 49.9 | 13.3 | 7.58 | 76.5 | 74.2 | 8 | 1565 | 2125 | 372 | 2.2 |
| 2026-05-05 | 1 | 4.61 | 2.31 | 2.3 | 5.39 | 50.1 | 13.6 | 7.62 | 76.1 | 73.8 | 8 | 1569 | 2129 | 362 | 2.5 |
| 2026-05-06 | 1 | 4.58 | 2.29 | 2.29 | 5.42 | 50 | 13.2 | 7.64 | 76.4 | 74 | 8 | 1566 | 2139 | 363 | 2.2 |
| 2026-05-07 | 1 | 4.6 | 2.3 | 2.3 | 5.4 | 50 | 13.1 | 7.57 | 76.8 | 74.4 | 8 | 1565 | 2160 | 371 | 2.1 |
| 2026-05-08 | 1 | 4.6 | 2.3 | 2.3 | 5.4 | 50 | 13.7 | 7.61 | 75.9 | 73.6 | 8 | 1569 | 2163 | 363 | 2.3 |
| 2026-05-09 | 2 | 3.27 | 2.29 | 0.98 | 6.73 | 70 | 13 | 7.57 | 84.8 | 82.4 | 8 | 1583 | 3204 | 493 | 2.2 |
| 2026-05-10 | 2 | 3.28 | 2.29 | 0.99 | 6.72 | 69.8 | 13.6 | 7.59 | 83.8 | 81.4 | 8 | 1561 | 3197 | 487 | 2.3 |
| 2026-05-11 | 2 | 3.31 | 2.32 | 0.99 | 6.69 | 70.1 | 13.1 | 7.62 | 85.3 | 83 | 8 | 1573 | 3208 | 485 | 1.8 |
| 2026-05-12 | 2 | 3.27 | 2.29 | 0.98 | 6.73 | 70 | 13.7 | 7.58 | 83.7 | 81.3 | 8 | 1567 | 3199 | 486 | 2.1 |
| 2026-05-13 | 2 | 3.31 | 2.31 | 1 | 6.69 | 69.8 | 12.9 | 7.6 | 85.6 | 83.3 | 8 | 1567 | 3191 | 489 | 1.8 |
| 2026-05-14 | 2 | 3.28 | 2.3 | 0.98 | 6.72 | 70.1 | 13.4 | 7.63 | 84.4 | 82 | 8 | 1579 | 3215 | 487 | 1.9 |
| 2026-05-15 | 3 | 2.87 | 2.3 | 0.57 | 7.13 | 80.1 | 13.2 | 7.6 | 93.2 | 90.8 | 8 | 1577 | 4350 | 605 | 2.4 |
| 2026-05-16 | 3 | 2.89 | 2.31 | 0.58 | 7.11 | 79.9 | 13.3 | 7.59 | 93.4 | 91.1 | 8 | 1576 | 4337 | 595 | 1.8 |
| 2026-05-17 | 3 | 2.86 | 2.29 | 0.57 | 7.14 | 80.1 | 13.7 | 7.58 | 92.2 | 89.8 | 8 | 1580 | 4342 | 600 | 2.3 |
| 2026-05-18 | 3 | 2.9 | 2.32 | 0.58 | 7.1 | 80 | 13.4 | 7.63 | 93.4 | 91.1 | 8 | 1563 | 4327 | 601 | 1.9 |
| 2026-05-19 | 3 | 2.86 | 2.29 | 0.57 | 7.14 | 80.1 | 13 | 7.63 | 93.5 | 91.1 | 8 | 1579 | 4334 | 596 | 1.7 |
| 2026-05-20 | 3 | 2.87 | 2.29 | 0.58 | 7.13 | 79.8 | 13.6 | 7.63 | 92.6 | 90.2 | 8 | 1574 | 4350 | 597 | 1.7 |
| 2026-05-21 | 3 | 2.86 | 2.29 | 0.57 | 7.14 | 80.1 | 13.1 | 7.58 | 93.3 | 90.9 | 8 | 1573 | 4353 | 602 | 2.1 |
| 2026-05-22 | 3 | 2.88 | 2.3 | 0.58 | 7.12 | 79.9 | 13 | 7.61 | 93.9 | 91.6 | 8 | 1579 | 4318 | 596 | 2.1 |
| 2026-05-23 | 3 | 2.88 | 2.3 | 0.58 | 7.12 | 79.9 | 13 | 7.63 | 94 | 91.7 | 8 | 1583 | 4325 | 604 | 2.4 |
| 2026-05-24 | 3 | 2.86 | 2.29 | 0.57 | 7.14 | 80.1 | 13.1 | 7.62 | 93.5 | 91.1 | 8 | 1578 | 4331 | 601 | 2.4 |
| 2026-05-25 | 4 | 2.7 | 2.3 | 0.4 | 7.3 | 85.2 | 13.5 | 7.59 | 100.5 | 98.1 | 8 | 1563 | 5301 | 679 | 2.2 |
| 2026-05-26 | 4 | 2.71 | 2.31 | 0.4 | 7.29 | 85.2 | 13.6 | 7.64 | 100.6 | 98.3 | 8 | 1579 | 5329 | 677 | 2 |
| 2026-05-27 | 4 | 2.7 | 2.29 | 0.41 | 7.3 | 84.8 | 13 | 7.59 | 101.9 | 99.5 | 8 | 1584 | 5335 | 677 | 1.9 |
| 2026-05-28 | 4 | 2.72 | 2.31 | 0.41 | 7.28 | 84.9 | 13.3 | 7.58 | 103.3 | 100.7 | 8 | 1573 | 5303 | 676 | 1.7 |
| 2026-05-29 | 4 | 2.72 | 2.31 | 0.41 | 7.28 | 84.9 | 13.4 | 7.61 | 105.1 | 102.4 | 8 | 1581 | 5301 | 683 | 1.9 |
| 2026-05-30 | 4 | 2.7 | 2.29 | 0.41 | 7.3 | 84.8 | 13.1 | 7.63 | 108 | 105.1 | 8 | 1574 | 5326 | 677 | 2.1 |
| 2026-05-31 | 4 | 2.73 | 2.32 | 0.41 | 7.27 | 85 | 13.1 | 7.64 | 112 | 108.9 | 8 | 1560 | 5315 | 686 | 2.1 |
| 2026-06-03 | 5 | 2.86 | 2.28 | 0.58 | 7.14 | 79.7 | 13.5 | 7.01 | 92.8 | 90.4 | 8 | 1571 | 4357 | 572 | 2.4 |
| 2026-06-04 | 5 | 2.89 | 2.31 | 0.58 | 7.11 | 79.9 | 13.3 | 7 | 93.8 | 91.5 | 8 | 1561 | 4359 | 573 | 2 |
| 2026-06-05 | 5 | 2.89 | 2.31 | 0.58 | 7.11 | 79.9 | 14 | 6.98 | 92.6 | 90.3 | 8 | 1550 | 4322 | 570 | 2 |
| 2026-06-06 | 5 | 2.88 | 2.31 | 0.57 | 7.12 | 80.2 | 13.3 | 7 | 93.8 | 91.5 | 8 | 1562 | 4356 | 574 | 1.9 |
| 2026-06-07 | 6 | 2.87 | 2.29 | 0.58 | 7.13 | 79.8 | 13.7 | 6.6 | 93.2 | 90.8 | 8 | 1540 | 4377 | 544 | 1.9 |
| 2026-06-08 | 6 | 2.87 | 2.29 | 0.58 | 7.13 | 79.8 | 13.3 | 6.6 | 93.9 | 91.5 | 8 | 1547 | 4381 | 553 | 1.9 |
| 2026-06-09 | 6 | 2.86 | 2.29 | 0.57 | 7.14 | 80.1 | 13.2 | 6.62 | 94 | 91.6 | 8 | 1536 | 4370 | 547 | 2.1 |
| 2026-06-10 | 6 | 2.86 | 2.29 | 0.57 | 7.14 | 80.1 | 13.4 | 6.58 | 93.6 | 91.2 | 8 | 1557 | 4358 | 548 | 1.8 |
| 2026-06-11 | 7 | 2.89 | 2.31 | 0.58 | 7.11 | 79.9 | 13.5 | 7.59 | 93.4 | 91.1 | 8 | 1568 | 4332 | 598 | 1.9 |
| 2026-06-12 | 7 | 2.86 | 2.28 | 0.58 | 7.14 | 79.7 | 13.4 | 7.63 | 93 | 90.6 | 8 | 1562 | 4343 | 603 | 2.3 |
| 2026-06-13 | 7 | 2.87 | 2.3 | 0.57 | 7.13 | 80.1 | 14 | 7.6 | 92.4 | 90 | 8 | 1582 | 4348 | 596 | 2.3 |
| 2026-06-14 | 7 | 2.86 | 2.29 | 0.57 | 7.14 | 80.1 | 14 | 7.57 | 92.3 | 89.9 | 8 | 1580 | 4350 | 595 | 1.9 |
| 2026-06-15 | 7 | 2.89 | 2.31 | 0.58 | 7.11 | 79.9 | 13.5 | 7.57 | 93.6 | 91.3 | 8 | 1569 | 4337 | 601 | 2.4 |
| 2026-06-16 | 7 | 2.9 | 2.32 | 0.58 | 7.1 | 80 | 13.8 | 7.59 | 93.2 | 90.9 | 8 | 1580 | 4317 | 601 | 2.3 |
| 2026-06-17 | 7 | 2.9 | 2.32 | 0.58 | 7.1 | 80 | 13.7 | 7.57 | 93.4 | 91.1 | 8 | 1574 | 4331 | 601 | 2.4 |
| 2026-06-18 | 7 | 2.89 | 2.31 | 0.58 | 7.11 | 79.9 | 13.5 | 7.58 | 93.7 | 91.4 | 8 | 1567 | 4314 | 602 | 2.2 |

… (more columns in the original file)

**Sheet: Lab results**

| Phase | System recovery (%) | Feed pH | Sample date | Port | Analyte | Result | Units | Method |
|---|---|---|---|---|---|---|---|---|
| 1 | 50 | 7.6 | 2026-05-08 | Raw feed | Calcium, dissolved | 128 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Raw feed | Magnesium, dissolved | 36.1 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Raw feed | Sodium, dissolved | 162 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Raw feed | Potassium, dissolved | 5.9 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Raw feed | Barium, dissolved | 28 | ug/L | EPA 200.8 |
| 1 | 50 | 7.6 | 2026-05-08 | Raw feed | Alkalinity, bicarbonate (as HCO3) | 242 | mg/L | SM 2320B |
| 1 | 50 | 7.6 | 2026-05-08 | Raw feed | Sulfate | 420 | mg/L | EPA 300.0 |
| 1 | 50 | 7.6 | 2026-05-08 | Raw feed | Chloride | 105 | mg/L | EPA 300.0 |
| 1 | 50 | 7.6 | 2026-05-08 | Raw feed | Nitrate as N | 7.12 | mg/L | EPA 300.0 |
| 1 | 50 | 7.6 | 2026-05-08 | Raw feed | Silica, dissolved (as SiO2) | 37.9 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Raw feed | Chromium, hexavalent | 2090 | ug/L | EPA 218.6 |
| 1 | 50 | 7.6 | 2026-05-08 | Raw feed | Chromium, total dissolved | 2110 | ug/L | EPA 200.8 |
| 1 | 50 | 7.6 | 2026-05-08 | Raw feed | PFOS | 623 | ng/L | EPA 1633 |
| 1 | 50 | 7.6 | 2026-05-08 | Raw feed | PFOA | 38.1 | ng/L | EPA 1633 |
| 1 | 50 | 7.6 | 2026-05-08 | Vessel feed (S-2) | Calcium, dissolved | 193 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Vessel feed (S-2) | Magnesium, dissolved | 52.8 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Vessel feed (S-2) | Sodium, dissolved | 222 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Vessel feed (S-2) | Potassium, dissolved | 7.93 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Vessel feed (S-2) | Barium, dissolved | 41.7 | ug/L | EPA 200.8 |
| 1 | 50 | 7.6 | 2026-05-08 | Vessel feed (S-2) | Alkalinity, bicarbonate (as HCO3) | 347 | mg/L | SM 2320B |
| 1 | 50 | 7.6 | 2026-05-08 | Vessel feed (S-2) | Sulfate | 647 | mg/L | EPA 300.0 |
| 1 | 50 | 7.6 | 2026-05-08 | Vessel feed (S-2) | Chloride | 134 | mg/L | EPA 300.0 |
| 1 | 50 | 7.6 | 2026-05-08 | Vessel feed (S-2) | Nitrate as N | 7.99 | mg/L | EPA 300.0 |
| 1 | 50 | 7.6 | 2026-05-08 | Vessel feed (S-2) | Silica, dissolved (as SiO2) | 45 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Vessel feed (S-2) | Chromium, hexavalent | 3190 | ug/L | EPA 218.6 |
| 1 | 50 | 7.6 | 2026-05-08 | Vessel feed (S-2) | Chromium, total dissolved | 3220 | ug/L | EPA 200.8 |
| 1 | 50 | 7.6 | 2026-05-08 | Vessel feed (S-2) | PFOS | 1000 | ng/L | EPA 1633 |
| 1 | 50 | 7.6 | 2026-05-08 | Vessel feed (S-2) | PFOA | 58 | ng/L | EPA 1633 |
| 1 | 50 | 7.6 | 2026-05-08 | Permeate (S-3) | Calcium, dissolved | 16 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Permeate (S-3) | Magnesium, dissolved | 3.38 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Permeate (S-3) | Sodium, dissolved | 48.8 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Permeate (S-3) | Potassium, dissolved | 2.58 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Permeate (S-3) | Barium, dissolved | 2.82 | ug/L | EPA 200.8 |
| 1 | 50 | 7.6 | 2026-05-08 | Permeate (S-3) | Alkalinity, bicarbonate (as HCO3) | 57.4 | mg/L | SM 2320B |
| 1 | 50 | 7.6 | 2026-05-08 | Permeate (S-3) | Sulfate | 11.1 | mg/L | EPA 300.0 |
| 1 | 50 | 7.6 | 2026-05-08 | Permeate (S-3) | Chloride | 54.8 | mg/L | EPA 300.0 |
| 1 | 50 | 7.6 | 2026-05-08 | Permeate (S-3) | Nitrate as N | 5.51 | mg/L | EPA 300.0 |
| 1 | 50 | 7.6 | 2026-05-08 | Permeate (S-3) | Silica, dissolved (as SiO2) | 24.5 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Permeate (S-3) | Chromium, hexavalent | 43.7 | ug/L | EPA 218.6 |
| 1 | 50 | 7.6 | 2026-05-08 | Permeate (S-3) | Chromium, total dissolved | 44.5 | ug/L | EPA 200.8 |
| 1 | 50 | 7.6 | 2026-05-08 | Permeate (S-3) | PFOS | 10.4 | ng/L | EPA 1633 |
| 1 | 50 | 7.6 | 2026-05-08 | Permeate (S-3) | PFOA | 1.31 | ng/L | EPA 1633 |
| 1 | 50 | 7.6 | 2026-05-08 | Concentrate (S-4) | Calcium, dissolved | 241 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Concentrate (S-4) | Magnesium, dissolved | 69.2 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Concentrate (S-4) | Sodium, dissolved | 277 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Concentrate (S-4) | Potassium, dissolved | 9.42 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Concentrate (S-4) | Barium, dissolved | 53.3 | ug/L | EPA 200.8 |
| 1 | 50 | 7.6 | 2026-05-08 | Concentrate (S-4) | Alkalinity, bicarbonate (as HCO3) | 430 | mg/L | SM 2320B |
| 1 | 50 | 7.6 | 2026-05-08 | Concentrate (S-4) | Sulfate | 830 | mg/L | EPA 300.0 |
| 1 | 50 | 7.6 | 2026-05-08 | Concentrate (S-4) | Chloride | 155 | mg/L | EPA 300.0 |
| 1 | 50 | 7.6 | 2026-05-08 | Concentrate (S-4) | Nitrate as N | 8.49 | mg/L | EPA 300.0 |
| 1 | 50 | 7.6 | 2026-05-08 | Concentrate (S-4) | Silica, dissolved (as SiO2) | 51 | mg/L | EPA 200.7 |
| 1 | 50 | 7.6 | 2026-05-08 | Concentrate (S-4) | Chromium, hexavalent | 4170 | ug/L | EPA 218.6 |
| 1 | 50 | 7.6 | 2026-05-08 | Concentrate (S-4) | Chromium, total dissolved | 4210 | ug/L | EPA 200.8 |
| 1 | 50 | 7.6 | 2026-05-08 | Concentrate (S-4) | PFOS | 1290 | ng/L | EPA 1633 |
| 1 | 50 | 7.6 | 2026-05-08 | Concentrate (S-4) | PFOA | 76.7 | ng/L | EPA 1633 |
| 2 | 70 | 7.6 | 2026-05-14 | Raw feed | Calcium, dissolved | 131 | mg/L | EPA 200.7 |
| 2 | 70 | 7.6 | 2026-05-14 | Raw feed | Magnesium, dissolved | 36.3 | mg/L | EPA 200.7 |
| 2 | 70 | 7.6 | 2026-05-14 | Raw feed | Sodium, dissolved | 161 | mg/L | EPA 200.7 |

… (333 more rows in the original file)

**Sheet: Field notes**

| Date | By | Note |
|---|---|---|
| 2026-05-04 | MM | Started on raw water, pH as received. Antiscalant pump set to 3 mg/L product. Permeate back pressure 8 psig. |
| 2026-05-09 | MM | Bleed closed in to 70 %. No trouble. |
| 2026-05-15 | MM | 80 %. |
| 2026-05-21 | JC | Cartridge changed, 11 psi across it. Very little on it. |
| 2026-05-24 | MM | End of 80 % run. Pressure and dP flat over the ten days. |
| 2026-05-25 | MM | 85 %. |
| 2026-05-28 | MM | Feed pressure creeping up since yesterday, dP too. |
| 2026-05-31 | MM | Stopped the 85 % run. Pulled the third element: gritty white deposit on the feed spacer at the outlet end. Sent a piece for SEM/EDS. |
| 2026-06-01 | JC | High pH / EDTA clean, two hours at 30 C, then low pH flush. Back on permeate soak overnight. |
| 2026-06-03 | MM | Restarted at 80 %, specific flux recovered to 0.355. Sulfuric acid to feed pH 7.0. |
| 2026-06-07 | MM | Acid up to pH 6.6. |
| 2026-06-11 | MM | Acid off. Confirmation run at 80 %, pH as received. |
| 2026-06-15 | JC | EDS back from the lab: deposit is Ca, S and O, needle habit, i.e. gypsum. Trace Ca carbonate. No Cr, no Si. |
| 2026-06-18 | MM | Final samples. Unit flushed with permeate and shut down. |

## 04\_NX-400\_Product\_Data\_and\_Design\_Guide.pdf

[Open the file](inputs/04_NX-400_Product_Data_and_Design_Guide.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Ostrander Filtration Corporation | NX-TDG-07 Rev. C | March 2026
Page 1
NX-400 Thin-Film Nanocomposite Nanofiltration Element
Product data and system design guide  |  Form NX-TDG-07, Rev. C, March 2026
The NX membrane is an interfacially polymerized polyamide layer carrying dispersed zeolite A nanocrystals (60 to 90 nm)
on a polysulfone support. The surface is negatively charged above about pH 5. Transport of divalent anions and large
organic anions is low; chloride and nitrate pass in part. Typical uses are hardness and sulfate removal, color, metal
oxyanions and perfluoroalkyl acids.
1. Element data
Item
NX-400 (8 x 40 in)
NX-4040 (4 x 40 in)
Active area
400 sq ft
85 sq ft
Feed spacer
31 mil
31 mil
Permeate flow at test conditions
9,200 gpd
1,950 gpd
Stabilized MgSO4 rejection, minimum
98.5 %
98.5 %
Element length / permeate tube ID
40.0 in / 1.125 in
40.0 in / 0.75 in
Test conditions: 2,000 mg/L MgSO4, 70 psig, 25 deg C, pH 7.5, 15 % element recovery. Individual element flow may vary by plus or
minus 15 %.
2. Operating limits
Item
Limit
Maximum feed pressure
600 psig
Maximum temperature
45 deg C
pH, continuous / cleaning (30 min)
3 to 10 / 1 to 12
Maximum feed flow, 8-inch vessel
75 gpm
Maximum pressure drop, per element / per vessel
13 psi / 50 psi
Feed SDI-15
3 preferred, 5 maximum
Free chlorine
below 0.1 mg/L
Iron plus manganese, aerated feed
below 0.05 mg/L
3. System design guidelines, 8-inch elements
Parameter
Well water, SDI below 3
Surface water, MF/UF
Tertiary effluent,
MF/UF
Average system flux, gfd
12 to 16
11 to 14
9 to 12
Maximum lead element flux, gfd
17
16
14
Maximum element recovery, %
17
15
13
Minimum concentrate flow per vessel, gpm
14
15
17
Average flux, stage 1 / stage 2, maximum
1.3
1.3
1.2
Flow factor, end of year 3
0.80
0.75
0.65
Solute passage factor, end of year 3
1.3
1.3
1.4
Elements per vessel: 1 to 7. Typical concentrate staging is 2:1 by vessel count. When the stage flux ratio is above the
limit, use an interstage booster pump or permeate back pressure on stage 1.

--- page 2 of 2 ---
Ostrander Filtration Corporation | NX-TDG-07 Rev. C | March 2026
Page 2
4. Design equations
Use these with US units: flow in gpm, flux in gfd, pressure in psi, concentration in mg/L, temperature in deg C.
Quantity
Relation
Average flux
J = A25 x TCF x FF x NDP
Temperature correction
TCF = exp[ 2640 x ( 1/298 - 1/(273 + t) ) ]
Net driving pressure
NDP = Pfeed - dP/2 - Pperm - ( pifc - piperm ), where fc is the feed/concentrate average for the
element or stage
Osmotic pressure
pi = 0.0085 x TDS, for mixed sulfate/bicarbonate ground water; TDS as the sum of ions with
bicarbonate counted in full, plus silica
Vessel pressure drop, 8-inch
dP = 0.01 x n x q1.7, where n = elements in series and q = average of vessel feed and
concentrate flow, gpm
Concentration polarization factor
beta = exp( 0.7 x element recovery ); keep at or below 1.2; apply to pifc
Solute passage
SP = Cperm / Cfc, where Cfc is the average of feed and concentrate at the element or short
vessel
Passage at a later age
SP(aged) = SP(new) x passage factor
Mean feed-side concentration,
well-rejected solutes
Cfc,avg = Cfeed x ln[ 1/(1 - Y) ] / Y, where Y = fractional recovery
A25 is the specific flux at 25 deg C. Site pilot data should be used in place of catalog values for A25 and SP where they
exist. With solutes that pass in part (chloride, nitrate, silica), the mean-concentration relation overstates the permeate and
a stage-by-stage or element-by-element mass balance is preferred. A pilot vessel run with concentrate recycle sees
near-brine concentrations on every element, so its composite permeate is stronger than that of a staged plant at the same
recovery.
5. Hydraulic allowances for preliminary design
Item
Allowance
Feed pump discharge to stage 1 vessel inlet (piping, valves)
5 psi
Stage 1 concentrate header to stage 2 vessel inlet
3 psi
Permeate piping, vessel to skid edge
3 psi
Cartridge filter, 5 micron, at change-out
15 psi
Cartridge loading
3 to 4 gpm per 10-inch length
Pump efficiency, above 150 gpm / 150 gpm and below
72 % / 62 %
Motor size
next standard size above 1.10 x brake
horsepower
6. Effect of pH on oxyanions
Rejection of weak-acid oxyanions depends on charge. Chromium(VI) is present mainly as chromate, CrO4
2-, above pH 6.5
and as bichromate, HCrO4
-, below it. Expect higher passage of the monovalent form. Verify at the operating pH.
7. Skid arrangement
Vessels are side-ported, 300 psig rated, stacked up to five high. Overall length including piping is 22 ft 6 in with six
elements per vessel and 25 ft 10 in with seven. Provide sample valves on each vessel permeate port, on combined feed,
interstage and concentrate, and cleaning connections for each stage.
Ostrander Filtration Corporation supplies membranes, filters and process systems from 23 plants in 11 countries and employs about
9,400 people. Engineered Membrane Systems is based in Boise, Idaho. The data in this guide are for preliminary design and are not a
warranty.
```

## 05\_Antiscalant\_Technical\_Letter\_KWC-26-0583.pdf

[Open the file](inputs/05_Antiscalant_Technical_Letter_KWC-26-0583.pdf) · PDF, 4 KB

```
Kestrel Water Chemistries | KWC-26-0583
Page 1
Kestrel Water Chemistries
Technical letter  |  AquaHold 2140 membrane antiscalant  |  Ref. KWC-26-0583
9 July 2026
To: Marilyn Hill, P.E., Snowbank Environmental, Inc., Boise, ID
Re: Nanofiltration of extracted ground water, Lindahl Chrome Site
You asked for the use limits of AquaHold 2140 in the planned nanofiltration system. The product is a phosphonate and
polyacrylate blend, free of chromium and compatible with polyamide membranes and with ferrous sulfate chromium
reduction. It was used in your May and June pilot at 3 mg/L.
1. Saturation limits in the final concentrate, with product fed at the dose in Section 2
Scale
Limit
Basis
Calcium carbonate
LSI no higher than +2.5
Langelier index at concentrate pH and temperature
Calcium sulfate (gypsum)
230 % of saturation
100 x ion product / Ksp from table below
Barium sulfate
6,000 % of saturation
100 x ion product / Ksp from table below
Silica
160 mg/L as SiO2
Dissolved, pH 7 to 8.5
Ion product uses molar concentrations (mol/L) of the two ions. Ksp is the conditional value at the ionic strength of the
concentrate, 12 to 15 deg C. Interpolate as needed.
Ionic strength, mol/L
0.050
0.075
0.100
0.125
0.150
0.200
Ksp, CaSO4
1.14e-04
1.43e-04
1.68e-04
1.89e-04
2.08e-04
2.38e-04
Ksp, BaSO4
3.61e-10
4.51e-10
5.30e-10
5.98e-10
6.58e-10
7.52e-10
For concentrate pH, assume dissolved CO2 is the same in feed and concentrate, so that pH rises by the log of the
bicarbonate ratio.
2. Dose
System recovery
Dose, mg/L as product in NF feed
Up to 75 %
2.5
Above 75 % to 82 %
3.0
Above 82 % to 84 %
4.0
Above 84 %
Not recommended on this water
3. Handling
Property
Value
Specific gravity at 20 deg C
1.15
pH, neat
4.8 to 5.6
Freezing point
-4 deg C
Packages
15 gal pail, 55 gal drum, 275 gal tote
Shelf life
24 months
Feed
Neat or diluted to not less than 10 %, ahead of the cartridge filter, through a static mixer
Wetted materials
PVC, CPVC, PVDF, 316 SS
Earl Anderson
Technical Service, Kestrel Water Chemistries
```

## 06\_PFD-100\_Existing\_Treatment\_Plant.pdf

[Open the file](inputs/06_PFD-100_Existing_Treatment_Plant.pdf) · PDF, 5 KB

```
EW-1
70 gpm
EW-2
55 gpm
EW-3
45 gpm
EW-4
40 gpm
EW-5
30 gpm
T-101
EQUALIZATION TANK
30,000 GAL, HDPE
(EXISTING)
P-101A/B
TRANSFER PUMPS
(EXISTING)
F-102
A/B
MULTIMEDIA FILTERS
(EXISTING)
TP-1
240 gpm, 30 psig (DESIGN)
NANOFILTRATION SYSTEM
AREA 200
BY OSTRANDER FILTRATION
SEE PFD-200 (LATER)
TP-3
PERMEATE, 20 psig
IX-401
A/B
PERMEATE POLISHING
ION EXCHANGE
(BY OTHERS)
TO
INFILTRATION
GALLERY
TP-2
CONCENTRATE
50 gpm MAX
T-301
CHROMIUM REDUCTION
FERROUS SULFATE
(EXISTING)
T-302
PRECIPITATION AND
LAMELLA CLARIFIER
(EXISTING)
IX-501
A/B
CONCENTRATE ION
EXCHANGE, PFAS
(EXISTING)
TO CITY SEWER
PERMIT IU-0417
FP-303
FILTER PRESS
(EXISTING)
SOLIDS TO PERMITTED
OFF-SITE DISPOSAL
PRESENT ROUTE, EW-1 ONLY, 50 gpm (TO BE RETIRED)
NOTES
1. AREAS 100, 300 AND 500 ARE EXISTING AND STAY IN SERVICE.
2. FLOWS ARE DESIGN VALUES FOR THE EXPANDED SYSTEM.
3. EQUIPMENT NUMBERS 201 TO 299 ARE RESERVED FOR AREA 200.
4. STREAM NUMBERS 1 TO 19 ARE RESERVED FOR PFD-200.
5. TP = TIE-IN POINT AT BATTERY LIMIT.
LINDAHL CHROME SITE REMEDIATION TRUST - BOISE, IDAHO
PROCESS FLOW DIAGRAM - EXISTING TREATMENT PLANT AND TIE-INS
SNOWBANK ENVIRONMENTAL, INC.
DRAWING PFD-100   REV 2
DRAWN: A. OWENS   CHECKED: M. HILL
14 JUL 2026   SCALE: NONE   11 x 17
```
