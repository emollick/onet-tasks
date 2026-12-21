# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CCES\_Transportation\_Calculation\_Workbook.xlsx

[Open the file](output/CCES_Transportation_Calculation_Workbook.xlsx) · Excel workbook, 104 KB

**Sheet: README**

| CCES transportation calculation workbook, RAI Set E-4 |   |   |
|---|---|---|
| Supports Enclosure 1 (responses to RAI 6.2-1 to 6.2-6) and Environmental Report Section 6.2, Revision 1. Internal file; not submitted. |   |   |
| One sheet (Proprietary\_Cask) contains Tessera proprietary values. Handle the whole file accordingly. To share with anyone not entitled to it, make a values-only copy without that sheet. |   |   |
| Overall check | ALL OK |   |
| Prepared by / date |   |   |
| Checked by / date |   |   |
| Headline results |   |   |
| Quantity | Value | Where |
| Irradiated fuel loading | 8 elements per cask at 5 years cooling | Proprietary\_Cask, Vault |
| Shipments per year | 5.8 unirradiated fuel, 30 irradiated fuel, 14 waste; total 49.8 | Shipments |
| Workers, person-rem/yr | 2.7 through 2056; 3.9 after | Incident\_Free |
| Public, person-rem/yr | 4.0 through 2056; 5.9 after | Incident\_Free |
| Normalized / Table S-4, after 2056 | Workers 5.7x, public 11x, injuries 3.6x, fatalities 2.6x | S4\_Compare |
| Waste classes | RW-1 A, RW-2 B, RW-3 B, RW-4 C, RW-5 GTCC | Waste\_Class |
| How to follow the calculation, in order |   |   |
| Sheet | What it does | Feeds |
| Inputs | All scalar inputs with kind (design data, regulatory limit, CCED judgment, reference) and source | Everything |
| Proprietary\_Cask | Decay heat sets elements per cask; expected dose rates; energy cross-check | Shipments, Accidents |
| Vault | Vault capacity sets cooling time; filling dates; operating period against Richland closure | Inputs (Cool\_yr), Incident\_Free |
| Waste\_Class | 10 CFR 61.55 class by sum of fractions, per stream | Shipments |
| Shipments | Shipments per year; normalization factor | Incident\_Free, Accidents, Individuals |
| Unit\_Factors, State\_Rates, Segments | Contractor data as received, plus segment-by-segment products | Routes |
| Routes | Per-trip totals for each of the five routes | Incident\_Free, Accidents, Individuals |
| Incident\_Free | Collective doses, Case A and Case B, and normalized | S4\_Compare, Dose\_Rate |
| Accidents | Radiological risk; accidents, injuries, fatalities | S4\_Compare |
| Individuals | Maximally exposed individuals | Enclosure 1 |
| S4\_Compare | Comparison with Table S-4 | Enclosure 1 |
| Dose\_Rate, Sensitivity | What changes if an assumption changes | Enclosure 1 |
| Trace | Each number printed in Enclosure 1 against its source cell | Checks |
| Checks | Internal consistency checks | README |
| Conventions |   |   |
| Colors | Blue on yellow = typed input. Black = formula. Green = result carried forward. |   |
| Case A / Case B | Waste destination. A: Richland open, Classes A, B and C go to Richland (through 2056). B: Richland closed, all waste goes to Andrews. GTCC goes to Andrews as a surrogate in both. |   |
| Normalized | Multiplied by (1,100 MWe x 0.80) / (CCES net MWe x capacity factor). RRY = reference reactor-year. |   |
| Test it | Set Cool\_yr to 8 on Inputs: loading goes to 12, shipments to 20, and Checks flags that the vault is too small and that printed numbers no longer match. Set it back to 5. |   |
| Published values | WASH-1238, Table S-4, 10 CFR 61.55, NCRP 160 and ICRP 103 values were entered without access to the source documents. Confirm them in the independent check. |   |
| Independent check | Results were reproduced by a separate script from the source files. A signed independent check has not been done. |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every scalar input, once. Change a yellow cell here and everything downstream recalculates. "Name" is the defined name used in formulas. |   |   |   |   |   |   |
| Name | Parameter | Value | Unit | Kind | Source | Comment |
| Station and fuel (design data) |   |   |   |   |   |   |
| Units | Reactor units | 4 |   | Design data | TRW-CCES-0147 Rev C Sec. 1 |   |
| MWt\_unit | Thermal power per unit | 110 | MWt | Design data | TRW-CCES-0147 Rev C Sec. 1 |   |
| MWe\_net | Net electrical output per unit | 41 | MWe | Design data | TRW-CCES-0147 Rev C Sec. 1 | Rev 0 ER used 40. Net, not the 44 MWe gross |
| CF | Capacity factor, life average | 0.93 |   | Design data | TRW-CCES-0147 Rev C Sec. 1 | Rev 0 ER used 0.92 |
| Core\_elem | Core loading, elements per unit | 270 | elements | Design data | TRW-CCES-0147 Rev C Sec. 1 | Rev 0 ER used 288 |
| Reload\_elem | Reload and discharge, elements per unit per outage | 90 | elements | Design data | TRW-CCES-0147 Rev C Sec. 2 | Rev 0 ER used 96 |
| Refuel\_yr | Refueling interval | 1.5 | years | Design data | TRW-CCES-0147 Rev C Sec. 2 |   |
| Reloads\_life | Reloads per unit in 40 years | 26 |   | Design data | TRW-CCES-0147 Rev C Sec. 2 |   |
| Stagger\_mo | Interval between station discharges | 4.5 | months | Design data | TRW-CCES-0147 Rev C Sec. 1 and 2 |   |
| Life\_yr | Operating license term per unit | 40 | years | Design data | TRW-CCES-0147 Rev C Sec. 1 |   |
| COD1 | Unit 1 first commercial operation | 2033-01-01 | date | Design data | TRW-CCES-0147 Rev C Sec. 1 | Month given as January 2033; first of month assumed |
| Burnup | Average discharge burnup | 120 | GWd/MTU | Design data | TRW-CCES-0147 Rev C Sec. 1 | Rev 0 ER used 111. Maximum element 132 |
| Packages |   |   |   |   |   |   |
| TX3\_elem | Elements per TX-3 package | 3 | elements | Design data | TRW-CCES-0147 Rev C Sec. 4 |   |
| TX3\_CSI | TX-3 criticality safety index | 6.3 |   | Design data | TRW-CCES-0147 Rev C Sec. 4 | Certificate not yet issued |
| TX3\_pos | TX-3 positions on trailer | 30 | packages | Design data | TRW-CCES-0147 Rev C Sec. 4 | Rev 0 ER loading (90 elements) used this limit |
| TX3\_kg | TX-3 gross weight | 410 | kg | Design data | TRW-CCES-0147 Rev C Sec. 4 |   |
| CSI\_limit | Sum of CSI per exclusive-use conveyance | 100 |   | Regulatory limit | 10 CFR 71.59(c)(2) | 50 for non-exclusive use |
| TC12\_pos | TC-12 element positions | 12 | elements | Design data | TRW-CCES-0147 Rev C Sec. 5 | Upper bound on loading, not the loading |
| TC12\_W | TC-12 decay heat limit | 240 | W | Design data | TRW-CCES-0147 Rev C Sec. 5 | Limit sought in certificate application; not yet issued |
| TC12\_minyr | TC-12 minimum cooling | 5 | years | Design data | TRW-CCES-0147 Rev C Sec. 5 | Limit sought in certificate application |
| TC12\_GVW | TC-12 gross vehicle weight | 78600 | lb | Design data | TRW-CCES-0147 Rev C Sec. 5 | Federal interstate limit 80,000 lb |
| Cool\_yr | Cooling time at shipment, selected | 5 | years | CCED judgment | Sheet Vault | Package minimum. Longest average the vault supports is calculated on sheet Vault. Valid range 5 to 15 |
| On-site storage |   |   |   |   |   |   |
| Vault\_pos | Irradiated fuel vault positions | 1560 | elements | Design data | ER Section 3.5.2 | Vault extension is not in the application and is not credited |
| Cell\_pos | Shielded cell capacity for guide sleeve canisters | 50 | canisters | Design data | CCED plant engineering, June 2, 2026 | Approximate. Not described in the ER Rev 0 excerpts; confirm it is in the application design |
| Transport analysis |   |   |   |   |   |   |
| DR\_cask | Dose rate at 2 m, irradiated fuel and waste | 10 | mrem/h | Regulatory limit | 10 CFR 71.47(b)(3) | Base case. Unit factors were run at this value |
| DR\_fresh | Dose rate at 2 m, unirradiated fuel | 0.1 | mrem/h | Design data | TRW-CCES-0147 Rev C Sec. 4 |   |
| Cab\_limit | Dose rate in cab, limit for normally occupied space | 2 | mrem/h | Regulatory limit | 10 CFR 71.47(b)(4) | Crew factor was held at this value |
| Cab\_uncapped | Cab dose rate computed at 10 mrem/h at 2 m, uncapped | 2.9 | mrem/h | Analysis input | LRA 26-031, Read me note 4 |   |
| Cab\_fresh | Cab dose rate, unirradiated fuel | 0.029 | mrem/h | Analysis input | LRA 26-031, Read me note 4 |   |
| Crew\_n | Truck crew | 2 | persons | Analysis input | LRA 26-031, Read me note 4 |   |
| Speed | Average speed, all zones | 88.5 | km/h | Analysis input | LRA 26-031, Read me note 2 |   |
| Stop\_int | Driving time per 30-minute stop | 4 | h | Analysis input | LRA 26-031, Read me note 2 | A part-period at the end does not earn a stop |
| RoundTrip | Distance multiplier for nonradiological impacts | 2 |   | CCED judgment | LRA 26-031, Read me notes 1 and 7 | Truck returns empty. Route file is one way; rates apply loaded or empty |
| Band\_km | Width of population band along route | 1.6 | km | Analysis input | LRA 26-031, Read me note 1 | 800 m each side |
| Reference reactor and Table S-4 |   |   |   |   |   |   |
| Ref\_MWe | Reference LWR electrical output | 1100 | MWe | Reference | WASH-1238 | Published value, entered from general knowledge; confirm against source |
| Ref\_CF | Reference LWR capacity factor | 0.8 |   | Reference | WASH-1238 | As above |
| Ref\_fresh | Reference LWR unirradiated fuel shipments | 6.3 | per year | Reference | WASH-1238 as used in NRC staff EISs | As above. (18 initial + 39 x 6 reload) / 40, as 252 / 40 |
| Ref\_IF | Reference LWR irradiated fuel shipments by truck | 60 | per year | Reference | WASH-1238 | As above |
| Ref\_waste | Reference LWR radioactive waste shipments | 46 | per year | Reference | WASH-1238 | As above |
| S4\_workers | Table S-4 cumulative dose, transport workers | 4 | person-rem/RRY | Reference | 10 CFR 51.52 Table S-4 | As above. RRY = reference reactor-year |
| S4\_public | Table S-4 cumulative dose, general public | 3 | person-rem/RRY | Reference | 10 CFR 51.52 Table S-4 | As above. Taken as one entry for onlookers plus along-route (stricter reading) |
| S4\_injury | Table S-4 nonfatal injuries, common causes | 0.1 | per RRY | Reference | 10 CFR 51.52 Table S-4 | 1 in 10 reactor-years |
| S4\_fatal | Table S-4 fatal injuries, common causes | 0.01 | per RRY | Reference | 10 CFR 51.52 Table S-4 | 1 in 100 reactor-years |
| S4\_heat | Table S-4 heat per irradiated fuel cask | 250000 | Btu/h | Reference | 10 CFR 51.52 Table S-4 | As above |
| S4\_wt | Table S-4 weight per truck | 73000 | lb | Reference | 10 CFR 51.52 Table S-4 | As above |
| Significance yardsticks |   |   |   |   |   |   |
| Lim\_public | Dose limit, individual member of the public | 100 | mrem/yr | Regulatory limit | 10 CFR 20.1301 | Used as a yardstick |
| Lim\_worker | Occupational dose limit | 5000 | mrem/yr | Regulatory limit | 10 CFR 20.1201 | Used as a yardstick |
| Bkg | Natural background, U.S. average | 311 | mrem/yr | Reference | NCRP Report 160 | Published value; confirm against source |
| LCF | Health detriment coefficient | 0.0006 | per person-rem | Reference | ICRP Publication 103 | Published value; confirm against source |
| Waste destination |   |   |   |   |   |   |
| Rich\_last | Last year Richland receives waste | 2056 | year | Analysis input | Facility closure plan, per operator | Received orally by CCED; written confirmation recommended |

**Sheet: Proprietary\_Cask**

| Cask loading: decay heat and expected dose rates |   |   |   |   |   |
|---|---|---|---|---|---|
| TRW-CCES-0147 Rev C, Sections 1 and 5. Derives the irradiated fuel loading used everywhere else. |   |   |   |   |   |
| CONTAINS TESSERA PROPRIETARY INFORMATION, 10 CFR 2.390(a)(4). Do not release or file publicly. |   |   |   |   |   |
| A. Decay heat per element (Table 5-1) and the loading it allows |   |   |   |   |   |
| Cooling, years | Heat, W per element | Elements allowed by heat limit | Loading = min(heat, positions) | Heat in cask, W |   |
| 5 | 28.6 | 8 | 8 | 228.8 |   |
| 6 | 24.9 | 9 | 9 | 224.1 |   |
| 7 | 22.1 | 10 | 10 | 221 |   |
| 8 | 19.8 | 12 | 12 | 237.6 |   |
| 10 | 16.9 | 14 | 12 | 202.8 |   |
| 15 | 13.9 | 17 | 12 | 166.8 |   |
| B. Loading selected for the analysis |   |   |   |   |   |
| Quantity | Selected cooling | At longest average cooling the vault supports |   |   | Comment |
| Cooling, years | 5 | 5.375 |   |   | Vault\_maxyr is on sheet Vault |
| Heat per element, W (linear interpolation) | 28.6 | 27.2125 |   |   |   |
| Elements per cask | 8 | 8 |   |   | Same answer across the whole range the vault allows: the loading is set by heat, not by positions |
| Heat in cask, W | 228.8 | 217.7 |   |   |   |
| Margin to heat limit | 0.0467 | 0.0929 |   |   |   |
| Cooling needed for a ninth element, years (between 5 and 6) | 5.5225 |   |   |   | Longer than the vault supports. Do not quote: it would reveal the decay heat curve |
| C. Expected external dose rates (Table 5-2), calculated, not verified by measurement |   |   |   |   |   |
| Elements in cask | Cooling, years | Expected dose rate at 2 m, mrem/h |   |   |   |
| 8 | 5 | 4.1 |   |   |   |
| 9 | 6 | 3.9 |   |   |   |
| 10 | 7 | 3.8 |   |   |   |
| 12 | 8 | 3.7 |   |   |   |
| 12 | 10 | 3.1 |   |   |   |
| D. RAI 6.2-3(d): results at the expected dose rate. For audit or a withheld enclosure only. |   |   |   |   |   |
| Dose rate at 2 m from cask vehicle, mrem/h | Base case | Expected |   |   |   |
| Dose rate, mrem/h | 10 | 4.1 |   |   |   |
| Cab dose rate, mrem/h | 2 | 1.189 |   |   |   |
| Irradiated fuel: workers, person-rem/yr | 2.5452 | 1.5131 |   |   |   |
| Irradiated fuel: onlookers, person-rem/yr | 3.6898 | 1.5128 |   |   |   |
| Irradiated fuel: along route, person-rem/yr | 0.0914 | 0.0375 |   |   |   |
| Irradiated fuel: public, person-rem/yr | 3.7812 | 1.5503 |   |   |   |
| All shipments: workers, person-rem/yr | 3.9193 | 2.8872 |   |   |   |
| All shipments: public, person-rem/yr | 5.8786 | 3.6477 |   |   |   |
| All shipments, normalized: workers | 22.6134 | 16.6585 |   |   |   |
| All shipments, normalized: public | 33.9181 | 21.0464 |   |   |   |
| E. Cross-check of Rev C data: fuel energy against plant output |   |   |   |   |   |
| Uranium per element, kg | 5.2 |   |   |   |   |
| Energy from discharged fuel, GWd/yr | 149.76 |   |   |   |   |
| Energy from thermal power x capacity factor, GWd/yr | 149.46 |   |   |   |   |
| Ratio | 1.002 |   |   |   |   |
| Ratio near 1 shows the Rev C reload size, burnup, uranium loading, power and capacity factor are mutually consistent. |   |   |   |   |   |

**Sheet: Vault**

| Vault capacity and cooling time |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| How long irradiated fuel can stay on site, and which cask loadings that allows. |   |   |   |   |   |   |
| A. Longest average cooling the vault supports |   |   |   |   |   |   |
| Quantity | Value | Unit |   |   |   |   |
| Vault positions | 1560 | elements |   |   |   |   |
| Reserved for one full-core offload of one unit | 270 | elements |   |   |   |   |
| Available for decay storage | 1290 | elements |   |   |   |   |
| Station discharge, equilibrium | 240 | elements/yr |   |   |   |   |
| Longest average cooling supported | 5.375 | years |   |   |   |   |
| Selected cooling is within vault capacity? | Yes |   |   |   |   |   |
| B. Cask loadings evaluated by Tessera (Rev C Table 5-2, non-proprietary columns) |   |   |   |   |   |   |
| Elements per cask | Cooling needed, years | Positions needed incl. reserve | Positions available | Shortfall | Fits the vault? | Shipments per year |
| 8 | 5 | 1470 | 1560 | 0 | Yes | 30 |
| 9 | 6 | 1710 | 1560 | 150 | No | 26.6667 |
| 10 | 7 | 1950 | 1560 | 390 | No | 24 |
| 12 | 8 | 2190 | 1560 | 630 | No | 20 |
| Only 8 elements at 5 years fits. Twelve elements needs 8 years of cooling and a larger vault, which is not in the application. Positions are the steady-state average (discharge rate x cooling time) plus the reserve. |   |   |   |   |   |   |
| C. Filling sequence if nothing is shipped |   |   |   |   |   |   |
| Station discharge number | Date | Elements in vault | Within available positions? | Age of first batch, years |   |   |
| 1 | 2034-07-01 | 90 | Yes | 0 |   |   |
| 2 | 2034-11-15 | 180 | Yes | 0.375 |   |   |
| 3 | 2035-04-01 | 270 | Yes | 0.75 |   |   |
| 4 | 2035-08-16 | 360 | Yes | 1.125 |   |   |
| 5 | 2035-12-31 | 450 | Yes | 1.5 |   |   |
| 6 | 2036-05-16 | 540 | Yes | 1.875 |   |   |
| 7 | 2036-09-30 | 630 | Yes | 2.25 |   |   |
| 8 | 2037-02-14 | 720 | Yes | 2.625 |   |   |
| 9 | 2037-07-01 | 810 | Yes | 3 |   |   |
| 10 | 2037-11-15 | 900 | Yes | 3.375 |   |   |
| 11 | 2038-04-01 | 990 | Yes | 3.75 |   |   |
| 12 | 2038-08-16 | 1080 | Yes | 4.125 |   |   |
| 13 | 2038-12-31 | 1170 | Yes | 4.5 |   |   |
| 14 | 2039-05-17 | 1260 | Yes | 4.875 |   |   |
| 15 | 2039-10-01 | 1350 | NO | 5.25 |   |   |
| 16 | 2040-02-15 | 1440 | NO | 5.625 |   |   |
| Batches that fit | 14 |   |   |   |   |   |
| Date the next batch has nowhere to go | 2039-10-01 |   |   |   |   |   |
| Age of the first batch then, years | 5.25 |   |   |   |   |   |
| Irradiated fuel must start leaving by this date, or storage must be added. No repository is licensed, and neither a vault extension nor an ISFSI is in the application. |   |   |   |   |   |   |
| End of life: elements in four final cores | 1080 |   |   |   |   |   |
| Observation, not analyzed: final cores enter at 270 per unit instead of 90, 4.5 months apart, so the vault could not take all four while holding about 5 years of discharges. Some final-core fuel would have to stay in the reactor vessels or ship sooner. |   |   |   |   |   |   |
| D. Operating period against the Richland closure date |   |   |   |   |   |   |
| Unit | First operation | End of 40-year term | Years before end of Richland access | Years after |   |   |
| 1 | 2033-01-01 | 2073-01-01 | 24 | 16 |   |   |
| 2 | 2033-05-18 | 2073-05-18 | 23.6249 | 16.3751 |   |   |
| 3 | 2033-10-02 | 2073-10-02 | 23.2498 | 16.7502 |   |   |
| 4 | 2034-02-16 | 2074-02-16 | 22.8747 | 17.1253 |   |   |
| Station total, unit-years |   |   | 93.7495 | 66.2505 |   |   |
| Fraction of operating unit-years with Richland open |   |   | 0.5859 |   |   |   |

**Sheet: Waste\_Class**

| Waste classification under 10 CFR 61.55 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Activity data: CCES Radwaste Estimate Rev B, sheet Activity. Limits: 10 CFR 61.55 Tables 1 and 2 (entered from general knowledge; confirm against the CFR). |   |   |   |   |   |   |   |   |   |   |
| A. Concentrations, Ci/m3 (TRU alpha in nCi/g). 0 = below detection |   |   |   |   |   |   |   |   |   |   |
| Stream | H-3 | C-14 | Co-60 | Ni-59 | Ni-63 | Nb-94 | Sr-90 | Cs-137 | TRU alpha | Activated metal? |
| RW-1 Dry active waste, compacted | 0.9 | 0.006 | 0.12 | 0 | 0.004 | 0 | 0.0005 | 0.015 | 0.3 | No |
| RW-2 Solidified liquid concentrates | 8.5 | 0.05 | 1.1 | 0 | 0.2 | 0 | 0.024 | 0.39 | 2.1 | No |
| RW-3 Helium purification adsorbers | 310 | 0.42 | 0.2 | 0 | 0.05 | 0 | 0.012 | 0.6 | 0.4 | No |
| RW-4 Replaceable graphite reflector blocks | 55 | 2.4 | 38 | 0 | 1.1 | 0 | 0.003 | 0.9 | 1.2 | No |
| RW-5 Control rod guide sleeves, Alloy 800H | 4 | 3.6 | 9400 | 17 | 2600 | 0.31 | 0 | 0 | 0.2 | Yes |
| B. Limits |   |   |   |   |   |   |   |   |   |   |
| Limit | H-3 | C-14 | Co-60 | Ni-59 | Ni-63 | Nb-94 | Sr-90 | Cs-137 | TRU alpha |   |
| Table 1, waste other than activated metal |   | 8 |   |   |   |   |   |   | 100 |   |
| Table 1, activated metal |   | 80 |   | 220 |   | 0.2 |   |   | 100 |   |
| Table 2 col. 1 (Class A), not activated metal | 40 |   | 700 |   | 3.5 |   | 0.04 | 1 |   |   |
| Table 2 col. 1 (Class A), activated metal | 40 |   | 700 |   | 35 |   | 0.04 | 1 |   |   |
| Table 2 col. 2 (Class B), not activated metal |   |   |   |   | 70 |   | 150 | 44 |   |   |
| Table 2 col. 2 (Class B), activated metal |   |   |   |   | 700 |   | 150 | 44 |   |   |
| Table 2 col. 3 (Class C), not activated metal |   |   |   |   | 700 |   | 7000 | 4600 |   |   |
| Table 2 col. 3 (Class C), activated metal |   |   |   |   | 7000 |   | 7000 | 4600 |   |   |
| Blank = the CFR sets no limit in that table or column. H-3 and Co-60 have no Class B or C limit; they can make waste Class B but not higher. Graphite is not metal, so the 8 Ci/m3 limit applies to C-14 in RW-4. |   |   |   |   |   |   |   |   |   |   |
| C. Fractions of the Table 1 limit |   |   |   |   |   |   |   |   |   |   |
| Stream | H-3 | C-14 | Co-60 | Ni-59 | Ni-63 | Nb-94 | Sr-90 | Cs-137 | TRU alpha | Sum of fractions |
| RW-1 Dry active waste, compacted |   | 0.0008 |   |   |   |   |   |   | 0.003 | 0.0037 |
| RW-2 Solidified liquid concentrates |   | 0.0063 |   |   |   |   |   |   | 0.021 | 0.0272 |
| RW-3 Helium purification adsorbers |   | 0.0525 |   |   |   |   |   |   | 0.004 | 0.0565 |
| RW-4 Replaceable graphite reflector blocks |   | 0.3 |   |   |   |   |   |   | 0.012 | 0.312 |
| RW-5 Control rod guide sleeves, Alloy 800H |   | 0.045 |   | 0.0773 |   | 1.55 |   |   | 0.002 | 1.6743 |
| D. Fractions of Table 2, column 1 |   |   |   |   |   |   |   |   |   |   |
| Stream | H-3 | C-14 | Co-60 | Ni-59 | Ni-63 | Nb-94 | Sr-90 | Cs-137 | TRU alpha | Sum of fractions |
| RW-1 Dry active waste, compacted | 0.0225 |   | 0.0002 |   | 0.0011 |   | 0.0125 | 0.015 |   | 0.0513 |
| RW-2 Solidified liquid concentrates | 0.2125 |   | 0.0016 |   | 0.0571 |   | 0.6 | 0.39 |   | 1.2612 |
| RW-3 Helium purification adsorbers | 7.75 |   | 0.0003 |   | 0.0143 |   | 0.3 | 0.6 |   | 8.6646 |
| RW-4 Replaceable graphite reflector blocks | 1.375 |   | 0.0543 |   | 0.3143 |   | 0.075 | 0.9 |   | 2.7186 |
| RW-5 Control rod guide sleeves, Alloy 800H | 0.1 |   | 13.4286 |   | 74.2857 |   | 0 | 0 |   | 87.8143 |
| E. Fractions of Table 2, column 2 |   |   |   |   |   |   |   |   |   |   |
| Stream | H-3 | C-14 | Co-60 | Ni-59 | Ni-63 | Nb-94 | Sr-90 | Cs-137 | TRU alpha | Sum of fractions |
| RW-1 Dry active waste, compacted |   |   |   |   | 0.0001 |   | 0 | 0.0003 |   | 0.0004 |
| RW-2 Solidified liquid concentrates |   |   |   |   | 0.0029 |   | 0.0002 | 0.0089 |   | 0.0119 |
| RW-3 Helium purification adsorbers |   |   |   |   | 0.0007 |   | 0.0001 | 0.0136 |   | 0.0144 |
| RW-4 Replaceable graphite reflector blocks |   |   |   |   | 0.0157 |   | 0 | 0.0205 |   | 0.0362 |
| RW-5 Control rod guide sleeves, Alloy 800H |   |   |   |   | 3.7143 |   | 0 | 0 |   | 3.7143 |
| F. Fractions of Table 2, column 3 |   |   |   |   |   |   |   |   |   |   |
| Stream | H-3 | C-14 | Co-60 | Ni-59 | Ni-63 | Nb-94 | Sr-90 | Cs-137 | TRU alpha | Sum of fractions |
| RW-1 Dry active waste, compacted |   |   |   |   | 0 |   | 0 | 0 |   | 0 |
| RW-2 Solidified liquid concentrates |   |   |   |   | 0.0003 |   | 0 | 0.0001 |   | 0.0004 |
| RW-3 Helium purification adsorbers |   |   |   |   | 0.0001 |   | 0 | 0.0001 |   | 0.0002 |
| RW-4 Replaceable graphite reflector blocks |   |   |   |   | 0.0016 |   | 0 | 0.0002 |   | 0.0018 |
| RW-5 Control rod guide sleeves, Alloy 800H |   |   |   |   | 0.3714 |   | 0 | 0 |   | 0.3714 |
| G. Class |   |   |   |   |   |   |   |   |   |   |
| Stream | Table 1 sum | Table 2 col. 1 sum | Table 2 col. 2 sum | Table 2 col. 3 sum | Class | Controlling basis |   |   |   |   |
| RW-1 Dry active waste, compacted | 0.0037 | 0.0513 | 0.0004 | 0 | A | All sums within Class A |   |   |   |   |
| RW-2 Solidified liquid concentrates | 0.0272 | 1.2612 | 0.0119 | 0.0004 | B | Sum of fractions over 1 in column 1; no single nuclide is over its limit |   |   |   |   |
| RW-3 Helium purification adsorbers | 0.0565 | 8.6646 | 0.0144 | 0.0002 | B | H-3 over the Class A limit |   |   |   |   |
| RW-4 Replaceable graphite reflector blocks | 0.312 | 2.7186 | 0.0362 | 0.0018 | C | C-14 over 0.1 of the Table 1 limit |   |   |   |   |
| RW-5 Control rod guide sleeves, Alloy 800H | 1.6743 | 87.8143 | 3.7143 | 0.3714 | GTCC | Nb-94 over the Table 1 limit |   |   |   |   |
| Logic: 61.55(a)(3) Table 1 (up to 0.1 of limit = Table 2 decides; up to 1 = Class C; over 1 = not generally acceptable for near-surface disposal, i.e. greater than Class C); (a)(4) Table 2; (a)(5) both; (a)(7) sum of fractions. Waste is also classified without averaging over the cask cavity. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Shipments**

| Shipments per year and normalization |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| RAI 6.2-2. Averages over the 40-year license term. |   |   |   |   |   |   |
| A. Unirradiated fuel |   |   |   |   |   |   |
| Quantity | Value | Unit |   |   |   |   |
| Packages allowed by CSI (exclusive use) | 15 | packages |   |   |   |   |
| Packages allowed by trailer positions | 30 | packages |   |   |   |   |
| Packages per truck | 15 | packages |   |   |   |   |
| Elements per truck | 45 | elements |   |   |   |   |
| Sum of CSI on truck | 94.5 |   |   |   |   |   |
| Payload | 6150 | kg |   |   |   |   |
| Initial cores, four units | 1080 | elements |   |   |   |   |
| Reloads, four units, 40 years | 9360 | elements |   |   |   |   |
| Truckloads in 40 years | 232 | shipments |   |   |   |   |
| Average per year | 5.8 | per year |   |   |   |   |
| B. Irradiated fuel |   |   |   |   |   |   |
| Quantity | Value | Unit |   |   |   |   |
| Elements per cask (sheet Proprietary\_Cask) | 8 | elements |   |   |   |   |
| Average discharge, equilibrium | 240 | elements/yr |   |   |   |   |
| Average per year | 30 | per year |   |   |   |   |
| Check: reload discharges only, averaged over 40 years | 29.25 | per year |   |   |   |   |
| Check: reload discharges plus four final cores, averaged over 40 years | 32.625 | per year |   |   |   |   |
| Base case uses the equilibrium rate, which is how the reference reactor's 60 per year is stated. Final cores would ship after the license term. Counting them (row 23) is carried as a sensitivity. |   |   |   |   |   |   |
| C. Radioactive waste (CCES Radwaste Estimate Rev B, sheet Quantities) |   |   |   |   |   |   |
| Stream | Volume, m3/yr | Per truck | Unit | Shipments per year | Class | Limiting factor |
| RW-1 Dry active waste, compacted | 60 | 30 | m3 | 2 | A | Box van volume |
| RW-2 Solidified liquid concentrates | 6.8 | 3.4 | m3 | 2 | B | One liner per shielded cask |
| RW-3 Helium purification adsorbers | 4.5 | 1.5 | m3 | 3 | B | One liner per shielded cask |
| RW-4 Replaceable graphite reflector blocks | 4.08 | 8 | blocks | 6 | C | Basket positions in shielded cask |
| RW-5 Control rod guide sleeves, Alloy 800H | 0.4 | 0.4 | m3 | 1 | GTCC | One canister per shielded cask |
| Total | 75.78 |   |   | 14 |   |   |
| RW-4: blocks per unit per replacement | 72 | blocks |   |   |   |   |
| RW-4: replacement interval | 6 | years |   |   |   |   |
| RW-4: blocks per year, station | 48 | blocks/yr |   |   |   |   |
| RW-4: volume per block | 0.085 | m3 |   |   |   |   |
| RW-5: canisters in 40 years (one a year) | 40 | canisters |   |   |   |   |
| RW-5: fits the shielded cell? | Yes |   |   |   |   |   |
| Classes A, B and C: shipments per year | 13 | per year |   |   |   |   |
| Class B and C: shipments per year | 11 | per year |   |   |   |   |
| GTCC (RW-5): shipments per year, surrogate | 1 | per year |   |   |   |   |
| Class B and C volume | 15.38 | m3/yr |   |   |   |   |
| D. Normalization to the reference reactor |   |   |   |   |   |   |
| Quantity | Value | Unit |   |   |   |   |
| Reference reactor average output | 880 | MWe |   |   |   |   |
| CCES average net output | 152.52 | MWe |   |   |   |   |
| Normalization factor | 5.7697 |   |   |   |   |   |
| Shipment type | CCES, per year | CCES, normalized | Reference reactor | Ratio, normalized to reference |   |   |
| Unirradiated fuel | 5.8 | 33.4645 | 6.3 | 5.3118 |   |   |
| Irradiated fuel | 30 | 173.092 | 60 | 2.8849 |   |   |
| Radioactive waste | 14 | 80.7763 | 46 | 1.756 |   |   |
| Total | 49.8 | 287.333 | 112.3 | 2.5586 |   |   |
| Trucks per day, normalized |   | 0.7872 |   |   |   |   |
| Days between CCES shipments | 7.3293 |   |   |   |   |   |
| Change in output against Rev 0 ER (160 MWe, 0.92) | 1.0361 |   |   |   |   |   |
| Cask heat load limit, Btu/h | 818.88 |   |   |   |   |   |

**Sheet: Unit\_Factors**

| NRC-RADTRAN unit factors |   |   |   |   |
|---|---|---|---|---|
| Copied from LRA workbook 26-031, issue 1, June 5, 2026. No changes. |   |   |   |   |
| A. Incident-free (cask or waste at 10 mrem/h at 2 m; fresh at 0.1 mrem/h) |   |   |   |   |
| Group | Zone | Cask or waste | Fresh | Units |
| Crew (2 persons) | All | 0 | 0 | person-rem per km |
| Off-link residents | Rural | 0 | 0 | person-rem per km per (person/km2) |
| Off-link residents | Suburban | 0 | 0 | person-rem per km per (person/km2) |
| Off-link residents | Urban | 0 | 0 | person-rem per km per (person/km2) |
| On-link, persons in vehicles sharing the route | Rural | 0 | 0 | person-rem per km |
| On-link, persons in vehicles sharing the route | Suburban | 0 | 0 | person-rem per km |
| On-link, persons in vehicles sharing the route | Urban | 0 | 0 | person-rem per km |
| Persons at stops | All | 0.022 | 0.0002 | person-rem per stop |
| B. Individuals, at 10 mrem/h at 2 m |   |   |   |   |
| Individual |   | Dose per event, mrem |   | Geometry and event |
| Resident beside site access road |   | 0.0004 |   | 30 m from road, truck at 24 km/h. One cask or waste shipment passing |
| Person in stopped traffic |   | 9 |   | 1.2 m from vehicle, 30 minutes. One incident |
| Truck stop worker |   | 0.21 |   | 20 m from vehicle, 50 minutes. One stop |
| C. Accident dose-risk factors |   |   |   |   |
| Shipment type |   | Factor |   | Units |
| Irradiated fuel |   | 0 |   | person-rem per accident per element per (person/km2) |
| Radioactive waste, any type |   | 0 |   | person-rem per accident per shipment per (person/km2) |
| Irradiated fuel factor: all severity categories, TR-110 element at 120 GWd/MTU and 5 years cooling, TRISO release fractions, per element in the cask. No run was made for unirradiated fuel. |   |   |   |   |
| D. Checks on the crew factor |   |   |   |   |
| 2 persons x 2 mrem/h / 88.5 km/h, person-rem/km |   | 0 |   |   |
| Ratio to LRA factor |   | 1 |   |   |
| 2 m dose rate below which the cab limit no longer governs, mrem/h |   | 6.8966 |   |   |

**Sheet: State\_Rates**

| Accident, injury and fatality rates, per truck-km |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Copied from LRA workbook 26-031, sheet State rates. 2019-2023 averages. Adjusted rates are used throughout. |   |   |   |   |   |   |   |   |   |
| State | Accidents, reported | Injuries, reported | Fatalities, reported | Accidents, adjusted | Injuries, adjusted | Fatalities, adjusted | Adj/rep accidents | Adj/rep injuries | Adj/rep fatalities |
| AZ | 0 | 0 | 0 | 0 | 0 | 0 | 1.6406 | 1.2025 | 1.5725 |
| CO | 0 | 0 | 0 | 0 | 0 | 0 | 1.6391 | 1.2013 | 1.5738 |
| IA | 0 | 0 | 0 | 0 | 0 | 0 | 1.6394 | 1.1977 | 1.5714 |
| ID | 0 | 0 | 0 | 0 | 0 | 0 | 1.6407 | 1.1993 | 1.5676 |
| IL | 0 | 0 | 0 | 0 | 0 | 0 | 1.6397 | 1.2 | 1.5699 |
| KY | 0 | 0 | 0 | 0 | 0 | 0 | 1.6399 | 1.2007 | 1.5693 |
| MO | 0 | 0 | 0 | 0 | 0 | 0 | 1.6394 | 1.1994 | 1.5674 |
| NE | 0 | 0 | 0 | 0 | 0 | 0 | 1.6388 | 1.1983 | 1.5677 |
| NM | 0 | 0 | 0 | 0 | 0 | 0 | 1.6416 | 1.201 | 1.5671 |
| NV | 0 | 0 | 0 | 0 | 0 | 0 | 1.6395 | 1.2009 | 1.5686 |
| OR | 0 | 0 | 0 | 0 | 0 | 0 | 1.6396 | 1.1981 | 1.5696 |
| TN | 0 | 0 | 0 | 0 | 0 | 0 | 1.6402 | 1.202 | 1.5714 |
| TX | 0 | 0 | 0 | 0 | 0 | 0 | 1.6398 | 1.1995 | 1.5723 |
| UT | 0 | 0 | 0 | 0 | 0 | 0 | 1.6413 | 1.2008 | 1.5669 |
| WA | 0 | 0 | 0 | 0 | 0 | 0 | 1.6398 | 1.2011 | 1.5676 |
| WY | 0 | 0 | 0 | 0 | 0 | 0 | 1.644 | 1.1987 | 1.5735 |
| Reported: LRA compilation of state-reported MCMIS records. Adjusted: multiplied by 1.64 (accidents), 1.20 (injuries) and 1.57 (fatalities) for under-reporting to MCMIS, after Blower and Matteson (2003). |   |   |   |   |   |   |   |   |   |
| Columns H to J confirm the stated multipliers were applied to every State. |   |   |   |   |   |   |   |   |   |
| Use | 1 | 1 = adjusted rates (base case), 0 = reported rates |   |   |   |   |   |   |   |

**Sheet: Segments**

| Route segments |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to I copied from LRA\_route\_segments\_2026-06-04.csv. Columns J onward are per one-way trip of one truck. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Route | Origin | Dest. | Seq | State | Zone | Distance, km | Density, per km2 | Routing | Off-link, cask, person-rem | Off-link, fresh, person-rem | On-link, cask, person-rem | On-link, fresh, person-rem | Accident rate, /km | Injury rate, /km | Fatality rate, /km |
| R01 | OAKR | CCES | 1 | TN | Rural | 214.6 | 18.2 | commercial truck | 0.0001 | 0 | 0.0009 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 1 | TN | Suburban | 88.3 | 341 | commercial truck | 0.0006 | 0 | 0.0011 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 1 | TN | Urban | 9.4 | 2204 | commercial truck | 0 | 0 | 0.0005 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 2 | KY | Rural | 121.8 | 15.7 | commercial truck | 0 | 0 | 0.0005 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 2 | KY | Suburban | 27.5 | 287.4 | commercial truck | 0.0002 | 0 | 0.0004 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 2 | KY | Urban | 0.6 | 1986 | commercial truck | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 3 | IL | Rural | 203.9 | 12.6 | commercial truck | 0.0001 | 0 | 0.0008 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 3 | IL | Suburban | 54.1 | 318.5 | commercial truck | 0.0004 | 0 | 0.0007 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 3 | IL | Urban | 5.2 | 2317 | commercial truck | 0 | 0 | 0.0003 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 4 | MO | Rural | 268.4 | 13.9 | commercial truck | 0.0001 | 0 | 0.0011 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 4 | MO | Suburban | 118.7 | 362.2 | commercial truck | 0.0009 | 0 | 0.0015 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 4 | MO | Urban | 14.8 | 2266 | commercial truck | 0 | 0 | 0.0007 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 5 | IA | Rural | 21.3 | 9.8 | commercial truck | 0 | 0 | 0.0001 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 5 | IA | Suburban | 6 | 241.6 | commercial truck | 0 | 0 | 0.0001 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 6 | NE | Rural | 611.7 | 6.1 | commercial truck | 0.0001 | 0 | 0.0025 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 6 | NE | Suburban | 96.2 | 274.9 | commercial truck | 0.0006 | 0 | 0.0013 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 6 | NE | Urban | 8.1 | 2148 | commercial truck | 0 | 0 | 0.0004 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 7 | WY | Rural | 601.2 | 3 | commercial truck | 0 | 0 | 0.0025 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 7 | WY | Suburban | 42.6 | 312.8 | commercial truck | 0.0003 | 0 | 0.0006 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 7 | WY | Urban | 2.4 | 1893 | commercial truck | 0 | 0 | 0.0001 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 8 | UT | Rural | 72.9 | 9.4 | commercial truck | 0 | 0 | 0.0003 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 8 | UT | Suburban | 34.8 | 296.3 | commercial truck | 0.0002 | 0 | 0.0005 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 8 | UT | Urban | 1.1 | 2021 | commercial truck | 0 | 0 | 0.0001 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 9 | ID | Rural | 352.6 | 10.9 | commercial truck | 0.0001 | 0 | 0.0014 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 9 | ID | Suburban | 84.3 | 331.7 | commercial truck | 0.0006 | 0 | 0.0011 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 9 | ID | Urban | 3.9 | 2095 | commercial truck | 0 | 0 | 0.0002 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 10 | OR | Rural | 302.1 | 5.8 | commercial truck | 0 | 0 | 0.0012 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 10 | OR | Suburban | 32 | 283.5 | commercial truck | 0.0002 | 0 | 0.0004 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 10 | OR | Urban | 0.4 | 1877 | commercial truck | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 11 | WA | Rural | 118.4 | 9.1 | commercial truck | 0 | 0 | 0.0005 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 11 | WA | Suburban | 26.2 | 308.6 | commercial truck | 0.0002 | 0 | 0.0003 | 0 | 0 | 0 | 0 |
| R01 | OAKR | CCES | 11 | WA | Urban | 1.7 | 2012 | commercial truck | 0 | 0 | 0.0001 | 0 | 0 | 0 | 0 |
| R02 | CCES | YMTN | 1 | WA | Rural | 118.4 | 9.1 | HRCQ preferred route | 0 | 0 | 0.0005 | 0 | 0 | 0 | 0 |
| R02 | CCES | YMTN | 1 | WA | Suburban | 26.2 | 308.6 | HRCQ preferred route | 0.0002 | 0 | 0.0003 | 0 | 0 | 0 | 0 |
| R02 | CCES | YMTN | 1 | WA | Urban | 1.7 | 2012 | HRCQ preferred route | 0 | 0 | 0.0001 | 0 | 0 | 0 | 0 |
| R02 | CCES | YMTN | 2 | OR | Rural | 302.1 | 5.8 | HRCQ preferred route | 0 | 0 | 0.0012 | 0 | 0 | 0 | 0 |
| R02 | CCES | YMTN | 2 | OR | Suburban | 32 | 283.5 | HRCQ preferred route | 0.0002 | 0 | 0.0004 | 0 | 0 | 0 | 0 |
| R02 | CCES | YMTN | 2 | OR | Urban | 0.4 | 1877 | HRCQ preferred route | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| R02 | CCES | YMTN | 3 | ID | Rural | 361.5 | 10.7 | HRCQ preferred route | 0.0001 | 0 | 0.0015 | 0 | 0 | 0 | 0 |
| R02 | CCES | YMTN | 3 | ID | Suburban | 85.1 | 331.2 | HRCQ preferred route | 0.0006 | 0 | 0.0011 | 0 | 0 | 0 | 0 |
| R02 | CCES | YMTN | 3 | ID | Urban | 3.9 | 2095 | HRCQ preferred route | 0 | 0 | 0.0002 | 0 | 0 | 0 | 0 |
| R02 | CCES | YMTN | 4 | UT | Rural | 428.7 | 7.5 | HRCQ preferred route | 0.0001 | 0 | 0.0018 | 0 | 0 | 0 | 0 |
| R02 | CCES | YMTN | 4 | UT | Suburban | 166.3 | 402.8 | HRCQ preferred route | 0.0014 | 0 | 0.0022 | 0 | 0 | 0 | 0 |
| R02 | CCES | YMTN | 4 | UT | Urban | 27.6 | 2389 | HRCQ preferred route | 0 | 0 | 0.0014 | 0 | 0 | 0 | 0 |
| R02 | CCES | YMTN | 5 | AZ | Rural | 44.9 | 2.6 | HRCQ preferred route | 0 | 0 | 0.0002 | 0 | 0 | 0 | 0 |
| R02 | CCES | YMTN | 5 | AZ | Suburban | 2.3 | 164 | HRCQ preferred route | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| R02 | CCES | YMTN | 6 | NV | Rural | 214.3 | 2.2 | HRCQ preferred route | 0 | 0 | 0.0009 | 0 | 0 | 0 | 0 |
| R02 | CCES | YMTN | 6 | NV | Suburban | 48.7 | 371.5 | HRCQ preferred route | 0.0004 | 0 | 0.0006 | 0 | 0 | 0 | 0 |
| R02 | CCES | YMTN | 6 | NV | Urban | 12.9 | 2716 | HRCQ preferred route | 0 | 0 | 0.0006 | 0 | 0 | 0 | 0 |
| R03 | CCES | USEW | 1 | WA | Rural | 71.2 | 7.9 | commercial truck | 0 | 0 | 0.0003 | 0 | 0 | 0 | 0 |
| R03 | CCES | USEW | 1 | WA | Suburban | 17.8 | 296.4 | commercial truck | 0.0001 | 0 | 0.0002 | 0 | 0 | 0 | 0 |
| R03 | CCES | USEW | 1 | WA | Urban | 2.3 | 1954 | commercial truck | 0 | 0 | 0.0001 | 0 | 0 | 0 | 0 |
| R04 | CCES | CLIV | 1 | WA | Rural | 118.4 | 9.1 | commercial truck | 0 | 0 | 0.0005 | 0 | 0 | 0 | 0 |
| R04 | CCES | CLIV | 1 | WA | Suburban | 26.2 | 308.6 | commercial truck | 0.0002 | 0 | 0.0003 | 0 | 0 | 0 | 0 |
| R04 | CCES | CLIV | 1 | WA | Urban | 1.7 | 2012 | commercial truck | 0 | 0 | 0.0001 | 0 | 0 | 0 | 0 |
| R04 | CCES | CLIV | 2 | OR | Rural | 302.1 | 5.8 | commercial truck | 0 | 0 | 0.0012 | 0 | 0 | 0 | 0 |
| R04 | CCES | CLIV | 2 | OR | Suburban | 32 | 283.5 | commercial truck | 0.0002 | 0 | 0.0004 | 0 | 0 | 0 | 0 |

… (26 more rows and more columns in the original file)

**Sheet: Routes**

| Route totals |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One-way, per truck. Sums of sheet Segments. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Route | From / to | Distance, km | Driving time, h | Stops | Crew, person-rem | Crew, fresh factor | Off-link, cask | Off-link, fresh | On-link, cask | On-link, fresh | Stops, cask | Stops, fresh | Accidents | Injuries | Fatalities |
| R01 | Oak Ridge, TN to CCES | 3547.2 | 40.0814 | 10 | 0.1603 | 0.0023 | 0.0047 | 0 | 0.0221 | 0.0002 | 0.22 | 0.0022 | 0.0023 | 0.0011 | 0.0001 |
| R02 | CCES to Yucca Mountain, NV | 1877 | 21.209 | 5 | 0.0848 | 0.0012 | 0.003 | 0 | 0.013 | 0.0001 | 0.11 | 0.0011 | 0.0009 | 0.0005 | 0 |
| R03 | CCES to Richland, WA | 91.3 | 1.0316 | 0 | 0.0041 | 0.0001 | 0.0001 | 0 | 0.0006 | 0 | 0 | 0 | 0 | 0 | 0 |
| R04 | CCES to Clive, UT | 1193.5 | 13.4859 | 3 | 0.0539 | 0.0008 | 0.0018 | 0 | 0.0077 | 0.0001 | 0.066 | 0.0007 | 0.0006 | 0.0003 | 0 |
| R05 | CCES to Andrews, TX | 2150 | 24.2938 | 6 | 0.0972 | 0.0014 | 0.0029 | 0 | 0.0139 | 0.0001 | 0.132 | 0.0013 | 0.001 | 0.0006 | 0 |
| Stops: one for every complete 4 hours of driving. Doses are person-rem per one-way loaded trip. Accidents, injuries and fatalities are per one-way trip; the return trip is added on sheet Accidents. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Incident\_Free**

| Incident-free collective doses |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| RAI 6.2-3(a). Person-rem per year. Case A: Richland open (through 2056). Case B: Richland closed (after 2056). |   |   |   |   |   |   |   |   |   |   |
| Shipment | Route | Shipments per year | Crew per shipment | On-link per shipment | Stops per shipment | Off-link per shipment | Workers | Onlookers (on-link + stops) | Along route (off-link) | Public total |
| CASE A. Richland open: Classes A, B and C to Richland |   |   |   |   |   |   |   |   |   |   |
| Unirradiated fuel | R01 | 5.8 | 0.0023 | 0.0002 | 0.0022 | 0 | 0.0136 | 0.014 | 0.0003 | 0.0143 |
| Irradiated fuel | R02 | 30 | 0.0848 | 0.013 | 0.11 | 0.003 | 2.5452 | 3.6898 | 0.0914 | 3.7812 |
| Waste, Classes A, B and C | R03 | 13 | 0.0041 | 0.0006 | 0 | 0.0001 | 0.0536 | 0.0083 | 0.0016 | 0.0099 |
| Waste, GTCC (surrogate destination) | R05 | 1 | 0.0972 | 0.0139 | 0.132 | 0.0029 | 0.0972 | 0.1459 | 0.0029 | 0.1488 |
| Radioactive waste, subtotal |   | 14 |   |   |   |   | 0.1508 | 0.1541 | 0.0046 | 0.1587 |
| Total, CCES |   | 49.8 |   |   |   |   | 2.7096 | 3.858 | 0.0963 | 3.9542 |
| Unirradiated fuel, normalized |   | 33.4645 |   |   |   |   | 0.0783 | 0.081 | 0.0016 | 0.0826 |
| Irradiated fuel, normalized |   | 173.092 |   |   |   |   | 14.6852 | 21.2891 | 0.5275 | 21.8166 |
| Radioactive waste, normalized |   | 80.7763 |   |   |   |   | 0.8702 | 0.8893 | 0.0264 | 0.9157 |
| Total, normalized to reference reactor-year |   | 287.333 |   |   |   |   | 15.6338 | 22.2594 | 0.5555 | 22.8149 |
| CASE B. Richland closed: all waste to Andrews |   |   |   |   |   |   |   |   |   |   |
| Unirradiated fuel | R01 | 5.8 | 0.0023 | 0.0002 | 0.0022 | 0 | 0.0136 | 0.014 | 0.0003 | 0.0143 |
| Irradiated fuel | R02 | 30 | 0.0848 | 0.013 | 0.11 | 0.003 | 2.5452 | 3.6898 | 0.0914 | 3.7812 |
| Waste, Classes A, B and C | R05 | 13 | 0.0972 | 0.0139 | 0.132 | 0.0029 | 1.2633 | 1.8962 | 0.0382 | 1.9343 |
| Waste, GTCC (surrogate destination) | R05 | 1 | 0.0972 | 0.0139 | 0.132 | 0.0029 | 0.0972 | 0.1459 | 0.0029 | 0.1488 |
| Radioactive waste, subtotal |   | 14 |   |   |   |   | 1.3605 | 2.042 | 0.0411 | 2.0831 |
| Total, CCES |   | 49.8 |   |   |   |   | 3.9193 | 5.7458 | 0.1328 | 5.8786 |
| Unirradiated fuel, normalized |   | 33.4645 |   |   |   |   | 0.0783 | 0.081 | 0.0016 | 0.0826 |
| Irradiated fuel, normalized |   | 173.092 |   |   |   |   | 14.6852 | 21.2891 | 0.5275 | 21.8166 |
| Radioactive waste, normalized |   | 80.7763 |   |   |   |   | 7.8498 | 11.7819 | 0.2371 | 12.0189 |
| Total, normalized to reference reactor-year |   | 287.333 |   |   |   |   | 22.6134 | 33.152 | 0.7661 | 33.9181 |
| LICENSE-TERM AVERAGE (weighted by unit-years, sheet Vault) |   |   |   |   |   |   |   |   |   |   |
| Total, CCES |   | 49.8 |   |   |   |   | 3.2105 | 4.6397 | 0.1114 | 4.7511 |
| Total, normalized |   | 287.333 |   |   |   |   | 18.5238 | 26.7696 | 0.6427 | 27.4124 |
| Yardsticks |   |   |   |   |   |   |   |   |   |   |
| Population in 1.6 km band, Yucca Mountain route |   | 407381 |   |   |   |   |   |   |   |   |
| Their natural background dose, person-rem/yr |   | 126695 |   |   |   |   |   |   |   |   |
| Public dose, irradiated fuel, as a fraction of that |   | 0 |   |   |   |   |   |   |   |   |
| Workers plus public, Case B, person-rem/yr |   | 9.7979 |   |   |   |   |   |   |   |   |
| Health detriment per year, Case B |   | 0.0056 |   |   |   |   |   |   |   |   |

**Sheet: Accidents**

| Transportation accidents |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| RAI 6.2-4. Radiological risk uses one-way loaded distance. Nonradiological impacts use the round trip. |   |   |   |   |   |   |   |   |   |   |
| Shipment | Route | Shipments per year | Accidents x density, one way | Elements per cask (or 1) | Dose-risk factor | Radiological risk, person-rem/yr | Round-trip truck-km/yr | Accidents per year | Injuries per year | Fatalities per year |
| CASE A. Richland open |   |   |   |   |   |   |   |   |   |   |
| Unirradiated fuel | R01 | 5.8 | n/a | n/a | n/a | 0 | 41147.5 | 0.027 | 0.0129 | 0.0009 |
| Irradiated fuel | R02 | 30 | 0.1291 | 8 | 0 | 0 | 112620 | 0.0559 | 0.0327 | 0.0023 |
| Waste, Classes A, B and C | R03 | 13 | 0.0044 | 1 | 0 | 0 | 2373.8 | 0.001 | 0.0005 | 0 |
| Waste, GTCC (surrogate destination) | R05 | 1 | 0.1106 | 1 | 0 | 0 | 4300 | 0.002 | 0.0012 | 0.0001 |
| Radioactive waste, subtotal |   | 14 |   |   |   | 0 | 6673.8 | 0.0031 | 0.0018 | 0.0001 |
| Total, CCES |   | 49.8 |   |   |   | 0 | 160441 | 0.086 | 0.0474 | 0.0033 |
| Unirradiated fuel, normalized |   | 33.4645 |   |   |   | 0 | 237410 | 0.156 | 0.0744 | 0.0051 |
| Irradiated fuel, normalized |   | 173.092 |   |   |   | 0.0001 | 649788 | 0.3228 | 0.1888 | 0.0132 |
| Radioactive waste, normalized |   | 80.7763 |   |   |   | 0 | 38506.1 | 0.0177 | 0.0102 | 0.0007 |
| Total, normalized to reference reactor-year |   | 287.333 |   |   |   | 0.0001 | 925704 | 0.4964 | 0.2734 | 0.019 |
| CASE B. Richland closed |   |   |   |   |   |   |   |   |   |   |
| Unirradiated fuel | R01 | 5.8 | n/a | n/a | n/a | 0 | 41147.5 | 0.027 | 0.0129 | 0.0009 |
| Irradiated fuel | R02 | 30 | 0.1291 | 8 | 0 | 0 | 112620 | 0.0559 | 0.0327 | 0.0023 |
| Waste, Classes A, B and C | R05 | 13 | 0.1106 | 1 | 0 | 0 | 55900 | 0.0266 | 0.0159 | 0.0013 |
| Waste, GTCC (surrogate destination) | R05 | 1 | 0.1106 | 1 | 0 | 0 | 4300 | 0.002 | 0.0012 | 0.0001 |
| Radioactive waste, subtotal |   | 14 |   |   |   | 0 | 60200 | 0.0286 | 0.0171 | 0.0014 |
| Total, CCES |   | 49.8 |   |   |   | 0 | 213968 | 0.1116 | 0.0628 | 0.0045 |
| Unirradiated fuel, normalized |   | 33.4645 |   |   |   | 0 | 237410 | 0.156 | 0.0744 | 0.0051 |
| Irradiated fuel, normalized |   | 173.092 |   |   |   | 0.0001 | 649788 | 0.3228 | 0.1888 | 0.0132 |
| Radioactive waste, normalized |   | 80.7763 |   |   |   | 0 | 347338 | 0.1651 | 0.0989 | 0.0079 |
| Total, normalized to reference reactor-year |   | 287.333 |   |   |   | 0.0001 | 1,234,535.91 | 0.6439 | 0.3621 | 0.0262 |
| Years between fatalities, CCES, Case B |   | 220.293 |   |   |   |   |   |   |   |   |
| Unirradiated fuel: no radiological accident run was made. It is low-activity material with no fission product inventory, in Type A fissile packages; its accident risk is treated qualitatively. Rates in use are set by the switch on sheet State\_Rates (1 = adjusted). |   |   |   |   |   |   |   |   |   |   |

… (6 more sheets in the original file: Individuals, S4\_Compare, Dose\_Rate, Sensitivity, Checks, Trace)

## Enclosure\_1\_RAI\_Set\_E-4\_Response.docx

[Open the file](output/Enclosure_1_RAI_Set_E-4_Response.docx) · Word document, 64 KB

**Enclosure 1**

**Response to Request for Additional Information, Set E-4**

Environmental Report Section 6.2, Transportation of Fuel and Wastes  
Coulee Crest Energy Station (CCES), Units 1 through 4, Docket No. 50-0998  
Coulee Crest Energy Development, LLC (CCED) \| June 2026

##### Summary of the response

- CCED no longer relies on 10 CFR 51.52(a) or Table S-4. CCES is not a light-water reactor, and its fuel does not meet the fuel form, enrichment or burnup conditions. A project-specific evaluation replaces ER Section 6.2 in full.

- CCES would average about 50 radiological shipments per year: 5.8 of unirradiated fuel, 30 of irradiated fuel and 14 of radioactive waste. Revision 0 gave 41. The main change is that the irradiated fuel cask carries 8 elements, not 12.

- Collective doses, with external dose rates for irradiated fuel and waste set at the regulatory limit, are 2.7 to 3.9 person-rem per year to workers and 4.0 to 5.9 person-rem per year to the public. Normalized to the reference reactor, they are above the Table S-4 entries. So are the normalized injuries and fatalities.

- Only one of five solid waste streams is Class A. Two are Class B, one is Class C and one is greater than Class C. Clive, Utah, is replaced as the destination.

- CCED concludes that transportation impacts would be SMALL. The conclusion rests on the project-specific results, not on Table S-4.

###### Conventions used in this enclosure

- **Through 2056 and after 2056.** Waste results are given for two periods because the Richland, Washington, disposal facility is expected to stop receiving waste after 2056, while CCES would operate into 2074. The later period has the higher impacts, and the conclusions rest on it.

- **Normalized.** Multiplied by the ratio of the average electrical output of the reference reactor of WASH-1238 to that of CCES. Normalized results are per reference reactor-year.

- **Kinds of assumption.** Each is identified as design data, a regulatory limit, or CCED judgment. “Calculated” marks output of the NRC-RADTRAN runs described in the response to RAI 6.2-3.

- **Sources.** Source lines name the sheet of the supporting calculation workbook. The workbook is not submitted. It is available for NRC audit.

#### Responses

##### RAI 6.2-1. Regulatory basis

[TABLE]

**CCED response**

CCED withdraws the statements that CCES satisfies 10 CFR 51.52(a) and that its transportation impacts are those in Table S-4. Section 51.52 applies to light-water-cooled reactors, and CCES is helium-cooled, so paragraph (a) is not available to it. CCES would not qualify on the individual conditions either.

**Table R1-1. Conditions of 10 CFR 51.52(a)**

| **Condition of 10 CFR 51.52(a)**                                                                        | **CCES (design data)**                                                                   | **Met?**                                |
|---------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|-----------------------------------------|
| Reactor is light-water-cooled (applicability)                                                           | Helium-cooled, graphite-moderated                                                        | **No**                                  |
| \(1\) Core thermal power not above 3,800 MWt                                                            | 110 MWt per unit                                                                         | Yes                                     |
| \(2\) Sintered UO₂ pellets in zircaloy rods, enrichment not above 4 percent                             | UCO coated particles in graphite compacts and blocks, no metallic cladding; 15.5 percent | **No**                                  |
| \(3\) Average irradiation not above 33,000 MWd/MTU; at least 90 days between discharge and shipment     | 120,000 MWd/MTU average; at least 5 years                                                | **No** for irradiation. Yes for cooling |
| \(4\) Radioactive waste other than irradiated fuel is packaged and in solid form                        | Packaged and solid; liquid concentrates are solidified                                   | Yes                                     |
| \(5\) Unirradiated fuel by truck; irradiated fuel by truck, rail or barge; other waste by truck or rail | All by legal-weight truck                                                                | Yes                                     |

*Source: workbook sheet Inputs (design values); 10 CFR 51.52(a).*

The generic finding in NUREG-1437 does not close the gap. It was made for license renewal of light-water reactors, for enrichment up to 5 percent and peak rod burnup up to 62,000 MWd/MTU. CCES is outside it in reactor type, fuel form, enrichment and burnup.

**Regulatory basis now presented.** CCED presents a project-specific evaluation under 10 CFR 51.45 and 51.50(a), as in effect when the application was docketed on November 14, 2025, following Regulatory Guide 4.2, Revision 3. Since 10 CFR 51.52 does not address this reactor type, CCED uses paragraph (b) by analogy for content: a full description and detailed analysis, with values for normal conditions of transport and for accident risk. Those values represent the contribution of transportation to the environmental costs of licensing CCES. Table S-4 is used only for comparison. The evaluation does not rely on NUREG-2249.

**ER changes from this response**

- Section 6.2.1 is replaced. The whole of Section 6.2 is reissued.

- Section 7.3 and Table 10.1-2, row 9, which repeat that Table S-4 bounds the impacts, are revised.

##### RAI 6.2-2. Shipments of fuel and waste

[TABLE]

**CCED response**

**(a) Shipments, loadings and limiting factors**

**Table R2-1. Average annual shipments, four units**

| **Shipment type**                   | **Quantity per year**                                                      | **Loading per truck**         | **What limits the loading**                                                                                                 | **Shipments per year** |
|-------------------------------------|----------------------------------------------------------------------------|-------------------------------|-----------------------------------------------------------------------------------------------------------------------------|------------------------|
| Unirradiated fuel                   | 240 elements at equilibrium; 261 averaged over 40 years with initial cores | 15 TX-3 packages, 45 elements | Criticality safety index: 15 × 6.3 = 94.5 against a limit of 100 (10 CFR 71.59(c)(2)). The trailer has room for 30 packages | 5.8                    |
| Irradiated fuel                     | 240 elements                                                               | 1 TC-12 cask, 8 elements      | Decay heat: 240 W per package. The basket has 12 positions                                                                  | 30                     |
| RW-1 Dry active waste               | 60 m³                                                                      | 30 m³ in boxes                | Box van volume                                                                                                              | 2                      |
| RW-2 Solidified liquid concentrates | 6.8 m³                                                                     | 3.4 m³, 1 liner               | One liner per shielded cask                                                                                                 | 2                      |
| RW-3 Helium purification adsorbers  | 4.5 m³                                                                     | 1.5 m³, 1 liner               | One liner per shielded cask                                                                                                 | 3                      |
| RW-4 Graphite reflector blocks      | 48 blocks (72 per unit every 6 years), 4.1 m³                              | 8 blocks                      | Basket positions in shielded cask                                                                                           | 6                      |
| RW-5 Control rod guide sleeves      | 0.4 m³                                                                     | 0.4 m³, 1 canister            | One canister per shielded cask                                                                                              | 1                      |
| **Radioactive waste, subtotal**     | **76 m³**                                                                  |                               |                                                                                                                             | **14**                 |
| **Total**                           |                                                                            |                               |                                                                                                                             | **50 (49.8)**          |

*Source: workbook sheets Shipments, Vault and Proprietary_Cask (heat check). Element, package and waste quantities are design data.*

**Unirradiated fuel.** The average covers 1,080 elements in four initial cores and 9,360 elements in 26 reloads per unit, or 232 truckloads in 40 years. Revision 0 assumed 90 elements per truck, which is what fits on the trailer. The criticality safety index allows half of that.

**Irradiated fuel.** The TC-12 cask has 12 positions, but at 5 years of cooling 8 elements is the most that meets its 240 W heat limit (design data). The other 4 positions hold graphite dummy blocks. Larger loadings need longer cooling: 9 elements at 6 years, 10 at 7 years and 12 at 8 years. These would need 1,710, 1,950 and 2,190 vault positions, including the reserve for a full-core offload. The vault in the application has 1,560.

The figure of 30 per year is the equilibrium rate, the same basis on which the reference reactor’s 60 per year is stated (CCED judgment). The four final cores would be shipped after the license term. If they were averaged over the 40 years, the rate would be 33 per year. That would raise total doses by less than 10 percent and would not change any conclusion.

**Radioactive waste.** Each stream’s annual volume is divided by its conveyance loading. The guide sleeves (RW-5) have no disposal site today and would be stored on site, as explained under RAI 6.2-5. One shipment per year is still counted so that their impact is included.

**(b) Cooling time of irradiated fuel**

CCED assumes 5 years. This is the minimum cooling time sought in the TC-12 certificate application (design data), and the vault can support it. The vault has 1,560 positions, of which 270 are kept free for a full-core offload of one unit. The remaining 1,290 positions hold 5.4 years of discharges at 240 elements per year.

The analysis assumes that a destination is available when shipments are needed (CCED judgment). With Unit 1 entering operation in January 2033 (design data), the available vault positions would be full in 2039 if no fuel had been shipped. The application does not propose additional storage. If it were needed, it would be subject to separate NRC review.

**(c) Normalization to the reference reactor**

The reference reactor of WASH-1238 is a 1,100 MWe light-water reactor at a capacity factor of 0.80, an average output of 880 MWe. CCES averages 4 × 41 MWe × 0.93 = 152.5 MWe (design data). The normalization factor is 880 / 152.5 = **5.77**.

**Table R2-2. Shipments normalized to the reference reactor**

| **Shipment type** | **CCES, per year** | **CCES, normalized** | **Reference reactor, per year** | **CCES normalized / reference** |
|-------------------|--------------------|----------------------|---------------------------------|---------------------------------|
| Unirradiated fuel | 5.8                | 33                   | 6.3                             | 5.3                             |
| Irradiated fuel   | 30.0               | 173                  | 60                              | 2.9                             |
| Radioactive waste | 14.0               | 81                   | 46                              | 1.8                             |
| **Total**         | **49.8**           | **287**              | **112.3**                       | **2.6**                         |

*Source: workbook sheet Shipments. Values are rounded independently, so columns may not add exactly.*

**ER changes from this response**

- Section 6.2.2 is replaced (new Sections 6.2.2 and 6.2.3).

- Table 3.4-1, Sections 3.5.2, 5.8.3, 6.1 and 7.3, and Table 10.1-2 are revised for element, loading and shipment numbers.

##### RAI 6.2-3. Incident-free radiological impacts

[TABLE]

**CCED response**

**(a) Collective doses**

Doses were calculated with NRC-RADTRAN unit factors (dose per kilometer, per stop and per person along the route) multiplied by the distance and population of each route segment. The assumptions are:

- **External dose rates.** Irradiated fuel and all waste shipments are at 10 mrem/h at 2 m from the vehicle, the limit in 10 CFR 71.47(b)(3) (regulatory limit). Unirradiated fuel is at 0.1 mrem/h at 2 m (design data).

- **Crew.** Two persons, in a cab at 2 mrem/h, the limit in 10 CFR 71.47(b)(4) for a normally occupied space (regulatory limit). For unirradiated fuel the cab is at 0.029 mrem/h (calculated). Dose to crew outside the cab is neglected (CCED judgment).

- **Speed and stops.** 88.5 km/h in all zones, with one 30-minute stop for every complete 4 hours of driving (CCED judgment).

- **Population.** 2020 census density within 800 m on either side of the road, not projected forward (CCED judgment). Along-route dose is proportional to density. Building shielding is included in the factors.

- **Destinations.** Yucca Mountain, Nevada, is a surrogate for a repository, as the staff’s request allows. It implies nothing about the availability of that site. Waste goes to Richland through 2056 and to Andrews, Texas, afterward.

**Table R3-1. Routes**

| **Shipment and route**                                  | **States crossed**                         | **One-way distance, km** | **Driving time, h** | **30-minute stops** | **Persons within 800 m** |
|---------------------------------------------------------|--------------------------------------------|--------------------------|---------------------|---------------------|--------------------------|
| Unirradiated fuel, Oak Ridge, TN, to CCES               | TN, KY, IL, MO, IA, NE, WY, UT, ID, OR, WA | 3,547                    | 40.1                | 10                  | 519,000                  |
| Irradiated fuel, CCES to Yucca Mountain, NV (surrogate) | WA, OR, ID, UT, AZ, NV                     | 1,877                    | 21.2                | 5                   | 407,000                  |
| Waste, CCES to Richland, WA                             | WA                                         | 91                       | 1.0                 | 0                   | 17,000                   |
| Waste, CCES to Andrews, TX                              | WA, OR, ID, UT, CO, NM, TX                 | 2,150                    | 24.3                | 6                   | 362,000                  |

*Source: workbook sheets Segments and Routes. Yucca Mountain and Andrews are routed as for highway route controlled quantities.*

**Table R3-2. Incident-free collective dose, person-rem per year**

| **Shipment type**               | **Workers** | **Onlookers** | **Along route** | **Workers, normalized** | **Onlookers, normalized** | **Along route, normalized** |
|---------------------------------|-------------|---------------|-----------------|-------------------------|---------------------------|-----------------------------|
| Unirradiated fuel               | 0.014       | 0.014         | 0.00028         | 0.078                   | 0.081                     | 0.0016                      |
| Irradiated fuel                 | 2.5         | 3.7           | 0.091           | 15                      | 21                        | 0.53                        |
| Radioactive waste, through 2056 | 0.15        | 0.15          | 0.0046          | 0.87                    | 0.89                      | 0.026                       |
| Radioactive waste, after 2056   | 1.4         | 2.0           | 0.041           | 7.8                     | 12                        | 0.24                        |
| **Total, through 2056**         | **2.7**     | **3.9**       | **0.096**       | **16**                  | **22**                    | **0.56**                    |
| **Total, after 2056**           | **3.9**     | **5.7**       | **0.13**        | **23**                  | **33**                    | **0.77**                    |

*Source: workbook sheet Incident_Free. Onlookers are persons at stops and in vehicles sharing the road. Values are rounded independently, so columns may not add exactly.*

**(b) Comparison with Table S-4**

**Table R3-3. Normalized collective dose and Table S-4, person-rem per reference reactor-year**

| **Exposed group**                          | **Table S-4** | **CCES, through 2056** | **CCES, after 2056** | **Ratio to Table S-4** |
|--------------------------------------------|---------------|------------------------|----------------------|------------------------|
| Transport workers                          | 4             | 16                     | 23                   | 3.9 to 5.7             |
| General public, onlookers plus along route | 3             | 23                     | 34                   | 7.6 to 11              |

*Source: workbook sheet S4_Compare. Table S-4 is read as giving one cumulative dose for the general public.*

The normalized doses are above Table S-4 for both groups and in both periods. CCED does not claim that Table S-4 bounds CCES. Two things explain most of the difference:

- **Method and route length.** The same factors applied to the reference reactor’s 60 irradiated fuel shipments on the Yucca Mountain route give 5.1 person-rem to workers and 7.6 person-rem to the public. These are also above Table S-4.

- **More shipments for the same energy.** CCES makes 2.9 times as many irradiated fuel shipments per unit of electricity as the reference reactor, because each truck carries 8 elements.

**(c) Maximally exposed individuals**

**Table R3-4. Doses to maximally exposed individuals**

| **Individual**                      | **Exposure assumed**                                                                                                             | **Dose per event**                      | **Dose per year through 2056** | **Dose per year after 2056** | **Range in Table S-4** |
|-------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|--------------------------------|------------------------------|------------------------|
| Truck crew member                   | Same person on every shipment of every type. Cab at 2 mrem/h (regulatory limit), 0.029 mrem/h for unirradiated fuel (calculated) | 42 mrem per irradiated fuel trip        | 1.4 rem                        | 2.0 rem                      | 0.01 to 300 mrem       |
| Resident near the site access route | 30 m from the road, truck at 24 km/h, present for every loaded shipment                                                          | 0.00045 mrem per cask or waste shipment | 0.020 mrem                     | 0.020 mrem                   | 0.0001 to 0.06 mrem    |
| Person delayed in traffic           | 1.2 m from the vehicle for 30 minutes                                                                                            | 9.0 mrem per incident                   | One incident assumed           | One incident assumed         | 0.003 to 1.3 mrem      |
| Truck stop worker                   | 20 m from the vehicle for 50 minutes. All shipments that make stops use one truck stop, with the same worker present             | 0.21 mrem per cask or waste stop        | 6.5 mrem                       | 9.3 mrem                     | 0.003 to 1.3 mrem      |

*Source: workbook sheet Individuals. Exposure conditions are CCED judgment unless marked. Table S-4 ranges are per reactor-year; those shown for the last two individuals are for onlookers.*

The crew, stopped-traffic and truck-stop doses are above the top of the Table S-4 ranges. The crew and truck stop results assume that one person is present for every shipment. All are below the dose limits in 10 CFR Part 20, used here as yardsticks: 5 rem per year for workers and 100 mrem per year for members of the public. A crew member who made 7 irradiated fuel trips a year would receive about 300 mrem.

**(d) Expected rather than assumed dose rates**

**Public doses** scale directly with the dose rate at 2 m. Half the dose rate gives half the dose.

**Crew doses** do not. At 10 mrem/h at 2 m the calculated cab dose rate is 2.9 mrem/h, so the analysis holds the cab at the 2 mrem/h limit. Crew dose stays the same until the dose rate at 2 m falls to 6.9 mrem/h, and scales directly below that.

**Table R3-5. Effect of irradiated fuel dose rate, after 2056, person-rem per year**

| **Dose rate at 2 m from the irradiated fuel vehicle (illustrative)** | **Cab dose rate, mrem/h** | **Irradiated fuel: workers** | **Irradiated fuel: public** | **All shipments: workers** | **All shipments: public** |
|----------------------------------------------------------------------|---------------------------|------------------------------|-----------------------------|----------------------------|---------------------------|
| 10 mrem/h (regulatory limit)                                         | 2.0                       | 2.5                          | 3.8                         | 3.9                        | 5.9                       |
| 7.5 mrem/h                                                           | 2.0                       | 2.5                          | 2.8                         | 3.9                        | 4.9                       |
| 5.0 mrem/h                                                           | 1.5                       | 1.8                          | 1.9                         | 3.2                        | 4.0                       |
| 2.5 mrem/h                                                           | 0.73                      | 0.92                         | 0.95                        | 2.3                        | 3.0                       |

*Source: workbook sheet Dose_Rate. The rates below 10 mrem/h are illustrations, not design values. Waste stays at 10 mrem/h and unirradiated fuel at 0.1 mrem/h.*

The cask designer has calculated best-estimate dose rates for the TC-12 at the loading used here. They are proprietary and are not given in this enclosure. The results at those rates are in the calculation workbook and available for audit. CCED does not rely on them, because the shielding has not been verified by measurement. Unirradiated fuel is already at its design dose rate. No expected rates are available for waste packages, so waste stays at the limit.

Expected dose rates would not bring CCES within Table S-4. After 2056, unirradiated fuel and waste alone give normalized doses of 7.9 person-rem to workers and 12 person-rem to the public.

**ER changes from this response**

- Section 6.2.3 is replaced (new Sections 6.2.4, 6.2.5 and 6.2.7).

- Section 7.3 and Table 10.1-2, row 9, now state the calculated doses.

##### RAI 6.2-4. Transportation accidents

[TABLE]

**CCED response**

**(a) Radiological accident risk**

The irradiated fuel inventory was represented directly and was not scaled from light-water reactor fuel. The factor is for one TR-110 element at the average discharge burnup of 120 GWd/MTU and 5 years of cooling (design data), with release fractions for TRISO fuel. It is summed over all accident severity categories and multiplied by 8 elements per cask. Waste shipments use one factor per shipment for all streams (calculated).

Risk is the sum over route segments of accident rate, distance, population density and dose-risk factor. It uses one-way distance, because the return trip is empty, and accident rates adjusted for under-reporting.

**Table R4-1. Radiological accident risk**

| **Shipment type**               | **CCES, person-rem per year** | **Normalized, person-rem per reference reactor-year** |
|---------------------------------|-------------------------------|-------------------------------------------------------|
| Irradiated fuel                 | 1.6 × 10⁻⁵                    | 9.1 × 10⁻⁵                                            |
| Radioactive waste, through 2056 | 3.0 × 10⁻⁸                    | 1.7 × 10⁻⁷                                            |
| Radioactive waste, after 2056   | 2.8 × 10⁻⁷                    | 1.6 × 10⁻⁶                                            |
| **Total, through 2056**         | **1.6 × 10⁻⁵**                | **9.1 × 10⁻⁵**                                        |
| **Total, after 2056**           | **1.6 × 10⁻⁵**                | **9.3 × 10⁻⁵**                                        |

*Source: workbook sheet Accidents. Values are rounded independently, so columns may not add exactly.*

No accident dose was calculated for unirradiated fuel. It contains no fission product inventory and is carried in Type A fissile packages, so its radiological accident risk is negligible beside that of irradiated fuel (CCED judgment). Table S-4 describes the radiological risk of accidents as small, and the CCES result is consistent with that.

**(b) Nonradiological impacts**

These impacts use round-trip distance, because the truck returns empty and can have an accident either way. Accident, injury and fatality rates are State averages for heavy combination trucks on interstate and primary highways, 2019 to 2023, from State-reported records in the Motor Carrier Management Information System (MCMIS). **They have been adjusted for under-reporting** by factors of 1.64 for accidents, 1.20 for injuries and 1.57 for fatalities, after Blower and Matteson (2003).

**Table R4-2. Nonradiological impacts per year**

| **Shipment type**               | **Accidents** | **Injuries** | **Fatalities** | **Accidents, normalized** | **Injuries, normalized** | **Fatalities, normalized** |
|---------------------------------|---------------|--------------|----------------|---------------------------|--------------------------|----------------------------|
| Unirradiated fuel               | 0.027         | 0.013        | 0.00088        | 0.16                      | 0.074                    | 0.0051                     |
| Irradiated fuel                 | 0.056         | 0.033        | 0.0023         | 0.32                      | 0.19                     | 0.013                      |
| Radioactive waste, through 2056 | 0.0031        | 0.0018       | 0.00013        | 0.018                     | 0.010                    | 0.00072                    |
| Radioactive waste, after 2056   | 0.029         | 0.017        | 0.0014         | 0.17                      | 0.099                    | 0.0079                     |
| **Total, through 2056**         | **0.086**     | **0.047**    | **0.0033**     | **0.50**                  | **0.27**                 | **0.019**                  |
| **Total, after 2056**           | **0.11**      | **0.063**    | **0.0045**     | **0.64**                  | **0.36**                 | **0.026**                  |

*Source: workbook sheets State_Rates and Accidents. Normalized values are per reference reactor-year. Values are rounded independently, so columns may not add exactly.*

Table S-4 gives 1 nonfatal injury in 10 reactor-years (0.1 per year) and 1 fatal injury in 100 reactor-years (0.01 per year). It has no entry for number of accidents. The normalized CCES values are 2.7 to 3.6 times the injury entry and 1.9 to 2.6 times the fatality entry. The fatality result would remain above Table S-4 with the unadjusted rates (0.017 per reference reactor-year after 2056). For the station as it would operate, the expected rate is about one traffic fatality in 220 years.

**ER changes from this response**

- Section 6.2.3 is replaced (new Sections 6.2.6 and 6.2.7).

- Table 10.1-2, row 9, is revised to include traffic injuries and fatalities.

##### RAI 6.2-5. Radioactive waste classification and destination

[TABLE]

**CCED response**

**(a) Waste class**

The statement that all solid waste is Class A was incorrect. CCED now has nuclide concentrations for each stream (design data) and has applied 10 CFR 61.55, including the sum-of-fractions rule in paragraph (a)(7). Concentrations are averaged over the waste only, not over the cask cavity.

**Table R5-1. Class of each solid waste stream**

| **Stream**                                 | **m³ per year** | **Class**            | **Basis under 10 CFR 61.55**                                                                                                                          |
|--------------------------------------------|-----------------|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| RW-1 Dry active waste                      | 60              | A                    | Table 1 sum 0.0038 (Class A if 0.1 or less). Table 2 column 1 sum 0.051 (Class A if 1 or less)                                                        |
| RW-2 Solidified liquid concentrates        | 6.8             | B                    | No nuclide is above its own limit, but the column 1 fractions sum to 1.3: Sr-90 0.60, Cs-137 0.39, H-3 0.21, others 0.057 or less. Column 2 sum 0.012 |
| RW-3 Helium purification adsorbers         | 4.5             | B                    | H-3 is 310 Ci/m³ against a Class A limit of 40 (fraction 7.8). H-3 has no Class B or C limit. Table 1 sum 0.057                                       |
| RW-4 Graphite reflector blocks             | 4.1             | C                    | C-14 is 2.4 Ci/m³ against the Table 1 limit of 8 for waste that is not activated metal (fraction 0.30). Table 1 sum 0.31, between 0.1 and 1           |
| RW-5 Control rod guide sleeves, Alloy 800H | 0.4             | Greater than Class C | Activated metal. Nb-94 is 0.31 Ci/m³ against the Table 1 limit of 0.2 (fraction 1.6). Table 1 sum 1.7, above 1                                        |

*Source: workbook sheet Waste_Class. Table 1 and Table 2 are those of 10 CFR 61.55. Tc-99, I-129, Pu-241 and Cm-242 are below 1 percent of their limits in every stream.*

**(b) Destinations**

**Table R5-2. Destination of each stream**

| **Stream** | **Class**            | **Through 2056**                                                      | **After 2056**                                               |
|------------|----------------------|-----------------------------------------------------------------------|--------------------------------------------------------------|
| RW-1       | A                    | Richland, WA                                                          | Another licensed facility. Andrews, TX, is used for analysis |
| RW-2, RW-3 | B                    | Richland, WA                                                          | Andrews, TX                                                  |
| RW-4       | C                    | Richland, WA                                                          | Andrews, TX                                                  |
| RW-5       | Greater than Class C | Stored on site. Shipments are analyzed to Andrews, TX, as a surrogate | Same                                                         |

*Source: workbook sheets Waste_Class, Shipments and Vault (operating period).*

- **Waste class.** Clive, Utah, accepts only Class A waste. It cannot receive RW-2, RW-3 or RW-4, which make up 11 of the 14 annual shipments. Richland and Andrews are licensed for Classes A, B and C.

- **Location of the generator.** Washington is a member of the Northwest Interstate Compact, and the compact region’s disposal facility is at Richland. It is 91 km from the site. CCES is an in-region generator. Use of a facility outside the region would need the approvals of the compacts concerned.

- **Period of operation.** Unit 1 would begin operating in January 2033, and the 40-year term of Unit 4 would end in early 2074. The current closure plan for the Richland facility has it receiving waste through 2056. That covers 59 percent of CCES operating unit-years. For the remainder, CCED assumes Andrews for all waste (CCED judgment). It is the farther of the two other routes evaluated, and it accepts all three classes. Class A waste could instead go to Clive, which is closer.

- **Greater than Class C waste.** RW-5 is not generally acceptable for near-surface disposal (10 CFR 61.55(a)(2)(iv)). Its disposal is a Federal responsibility under the Low-Level Radioactive Waste Policy Amendments Act of 1985, and no licensed facility exists today. CCED would store the sleeves on site in a shielded cell with room for about 50 canisters (design data). One canister per year gives 40 in 40 years. Transport impacts are included by assuming one shipment per year to Andrews, a site the U.S. Department of Energy has evaluated for this waste. This is a surrogate, not a disposal plan.

**ER changes from this response**

- Sections 3.5.4, 6.1 and 6.2.4, Table 1.4-1 (row 14) and Table 10.1-2 (row 10) are revised for waste class and destination.

- Section 3.5.4 no longer says that no waste is stored for more than 12 months. The guide sleeves are an exception.

##### RAI 6.2-6. Significance and consistency

[TABLE]

**CCED response**

**(a) Significance**

CCED concludes that the impacts of transporting fuel and waste for CCES would be **SMALL**, as defined in 10 CFR Part 51, Subpart A, Appendix B, Table B-1. For radiological impacts, that table treats as small those that do not exceed permissible levels in the Commission’s regulations. The conclusion does not depend on Table S-4, several of whose entries are exceeded after normalization. Those entries describe light-water reactor transport as evaluated in the 1970s. They are not limits and do not define significance. The basis is:

- **Individual doses are within permissible levels.** Packages are assumed to be at the external dose rate limits of 10 CFR 71.47, not above them. The nearest resident would receive 0.020 mrem per year and a truck stop worker at most 9.3 mrem per year, against a public limit of 100 mrem per year. A crew member on every shipment would receive 2.0 rem per year, against an occupational limit of 5 rem.

- **Collective doses are very small beside background.** The public dose from irradiated fuel shipments is 3.8 person-rem per year. The 407,000 persons within 800 m of that route receive about 127,000 person-rem per year from natural background (at 311 mrem each). Using 5.7 × 10⁻⁴ health effects per person-rem (ICRP Publication 103), the total dose to workers and public after 2056 corresponds to 0.0056 health effects per year.

- **Accident risk is low.** Radiological accident risk is 1.6 × 10⁻⁵ person-rem per year. Expected traffic fatalities are 0.0045 per year.

- **Traffic is light.** About 50 shipments per year is one about every 7 days.

No mitigation is warranted beyond compliance with NRC and U.S. Department of Transportation requirements for packaging, routing and radiation protection.

**(b) Other ER changes**

The other ER statements and tables that change are listed in “Changes to other ER sections” below, with the text as filed and as revised. CCED reviewed every ER passage that mentions fuel or waste shipments, irradiated fuel discharge, or solid waste disposal.

**ER changes from this response**

- Section 6.2.5 is replaced (new Section 6.2.8).

- The sections and tables listed in “Changes to other ER sections” are revised.

#### Replacement Environmental Report Section 6.2, Revision 1

*The text from here to the end of Section 6.2.9 replaces ER Section 6.2 in full.*

##### 6.2 Transportation of fuel and wastes

###### 6.2.1 Basis for the evaluation

This section evaluates the environmental impacts of transporting unirradiated fuel to the Coulee Crest Energy Station (CCES), and irradiated fuel and radioactive waste from it. It is a project-specific evaluation under 10 CFR 51.45 and 51.50(a), as in effect on November 14, 2025, and follows Regulatory Guide 4.2, Revision 3.

Table S-4 of 10 CFR 51.52 states the transportation impacts of a light-water reactor that meets the conditions of 10 CFR 51.52(a). CCES units are helium-cooled and use coated-particle fuel enriched to 15.5 percent, with an average discharge burnup of 120 GWd/MTU. They do not meet the conditions on fuel form, enrichment and burnup, and the section does not apply to their reactor type. CCED therefore does not rely on 10 CFR 51.52(a) or Table S-4. It provides a full description and detailed analysis of the kind described in 10 CFR 51.52(b), including values for normal conditions of transport and for accident risk. These values represent the contribution of transportation to the environmental costs of licensing CCES. Table S-4 is used for comparison only (Section 6.2.7).

The evaluation does not rely on the generic findings of NUREG-1437 or NUREG-2249.

###### 6.2.2 Fuel, packages and principal assumptions

All shipments are by legal-weight truck, exclusive use. Unirradiated fuel comes from a fabrication facility at Oak Ridge, Tennessee. Each assumption in Table 6.2-1 is design data, a regulatory limit, or CCED judgment.

**Table 6.2-1. Principal assumptions**

| **Assumption**                                  | **Value**                                                                                                                      | **Kind**                                   |
|-------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|
| Station                                         | 4 units, 110 MWt and 41 MWe net each, capacity factor 0.93                                                                     | Design data                                |
| Fuel discharge                                  | 90 elements per unit every 18 months; 240 elements per year for the station                                                    | Design data                                |
| Initial cores and reloads                       | 270 elements per unit initial core; 26 reloads per unit in 40 years                                                            | Design data                                |
| Unirradiated fuel package (TX-3)                | 3 elements; criticality safety index 6.3; 0.1 mrem/h or less at 2 m from the vehicle. Certificate application under NRC review | Design data                                |
| Sum of criticality safety index per truck       | 100, exclusive use (10 CFR 71.59(c)(2))                                                                                        | Regulatory limit                           |

… (the rest is in the original file)

## Note\_to\_Regina\_RAI\_Set\_E-4.docx

[Open the file](output/Note_to_Regina_RAI_Set_E-4.docx) · Word document, 38 KB

**To:** Regina Hart **Subject:** RAI Set E-4, where we ended up **Date:** June 2026

**Where we ended up**

**SMALL holds. “Bounded by Table S-4” does not.** CCES isn’t a light-water reactor, so we can’t use 10 CFR 51.52(a). Scaled to the NRC’s reference reactor, our worker dose is 3.9 to 5.7 times the Table S-4 entry, public dose 7.6 to 11 times, and traffic deaths 1.9 to 2.6 times. SMALL now rests on our own numbers: every individual dose is under the NRC limit, and we expect about one traffic death in 220 years. We go from 41 shipments a year to about 50: 5.8 new fuel, 30 irradiated fuel, 14 waste.

**What Sven should know before he signs**

1.  **Guide sleeves: he has to agree in writing before we file.** They are greater than Class C, and nobody can take them today. The response says we store them in Hiroshi’s shielded cell (40 canisters over plant life, room for about 50). Revision 0 said nothing stays over 12 months. Hiroshi should confirm the cell is in the design we filed.

2.  **The cask carries 8 elements, not Tessera’s 12.** Twelve needs 8 years of cooling, or 2,190 vault positions. We have 1,560, and the vault extension isn’t in the application. Even at 12 we would be above Table S-4.

3.  **The vault fills by October 2039 if no fuel has left,** and there is no repository. The response says so (RAI 6.2-2(b)), because the NRC can work it out. Diane may want to look at that wording. Near the end of plant life the vault also can’t take all four final cores at once. That isn’t in the response.

4.  **Richland closes to waste after 2056; we run to 2074.** I assumed Andrews, Texas, for the rest. The 2056 date came from a phone call, so please get it in writing. He is signing under oath.

5.  **Only dry active waste is Class A.** Two streams are Class B and the graphite is Class C, so Clive can’t take them.

6.  **Both fuel packages are still uncertified.** If the certificates change the heat or criticality limits, the shipment counts change.

**To do before June 29**

- **Tessera:** have Ruben confirm in writing that Enclosure 1 shows nothing proprietary. I left out the expected cask dose rates and explained the effect with example values. If Diane would rather file them in an Enclosure 2, Tessera needs ten working days’ notice, so ask by June 12. The workbook does contain their data.

- **Citations and published values:** I had no access to the regulations, WASH-1238 or the facility licenses. Table S-4, the 61.55 limits, the NUREG-1437 range, the reference reactor figures, what Richland, Clive and Andrews may accept, and the Washington permit name (Table 1.4-1) are from memory. Someone needs to check them against the sources. The workbook also has no signed independent check yet.

- **Rest of the ER:** output is now 41 MWe and 0.93. I only had the transport excerpts, so search the other chapters for 160 MWe and 0.92. The Table S-3 numbers in 6.1 go up by 3.6 percent. Table S-3 is also written for light-water reactors, so expect that question next.

- **Tariq** is away until June 30. If Diane’s review needs new runs, we can’t get them in time.

**Main assumptions**

Irradiated fuel and waste at the 10 mrem/h legal limit; 5 years of cooling; Yucca Mountain as a stand-in destination; trucks return empty; one sleeve shipment a year to Andrews counted, although none can move yet. Irradiated fuel is the steady rate; averaging in the final cores makes it 33 a year.

**For Ryan**

“The sentence can’t stay, and the data room summary should be corrected. You can say: CCED’s updated evaluation concludes that transportation impacts would be SMALL. That rests on a project-specific analysis, not on the NRC’s Table S-4, which is written for light-water reactors. Some of our results, scaled for comparison, are above the Table S-4 values. The NRC has not yet made its own finding.” Please have Diane clear this before he sends it.
