# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HCI\_Meter\_Schedule.xlsx

[Open the file](output/HCI_Meter_Schedule.xlsx) · Excel workbook, 1.1 MB

**Sheet: Meter Schedule**

|   |   |   | Meter Schedule, Flow Metering Upgrade Phase 1 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   |   |   | Howards Creek Ingredients LLC, Winchester, KY.  Answer to HCI-URS-0417 Rev 2 and HCI-IL-0417 Rev C.  For the review on December 1, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Service | Meter | Model code | Meter size | HCI line | Where it goes | Lowest flow | Highest flow | Units | Accuracy at lowest flow | Accuracy at highest flow | URS limit (R-03) | Loss at highest flow, with reducers | HCI loss limit | Loss unit |
| FT-101 | Plant steam main | Vortex, RV70 | RV70-060-F-MV-150 | 6 in. | 8 in. | Tagged run in the boiler house, after FE-101 is removed. 8 x 6 in. concentric reducer at each end of the 6 in. run. | 2190 | 28000 | lb/h | Zero below 2,420; ±2.00% from there up | 2 | 2 | 1.3484 | 3 | psi |
| FT-112 | Condensate return | Clamp-on ultrasonic, RU20 | RU20-020-00-PV-00-D | 2 in. | 2 in. | Tagged run on P-112 discharge, strapped to the outside of the pipe. | 45 | 45 | gpm | 1 | 1 | 2 | 0 | 5 | psi |
| FT-205 | RO/EDI water to T-206 | Coriolis, RC90H | RC90H-200-T-00-D | 2 in. | 3 in. | Tagged location, EDI skid outlet. | 12 | 70 | gpm | 0.3797 | 0.1 | 0.5 | 1.9105 | 6 | psi |
| FT-210 | 95 DE liquid dextrose | Coriolis, RC90H | RC90H-200-T-00-D | 2 in. | 3 in. | Tagged location, P-210 discharge, in the vertical rise. | 8 | 40 | gpm | 0.4219 | 0.1 | 0.5 | 9.7941 | 15 | psi |
| FT-214 | Recovered ethanol | Coriolis, RC90H | RC90H-150-T-D1-D | 1-1/2 in. | 2 in. | Tagged location, 2 ft from P-214, inside the Division 1 area, upstream of LV-214. | 10 | 45 | gpm | 0.2492 | 0.1 | 0.5 | 1.99 | 7 | psi |
| FT-220 | Sterile air to F-301/F-302 | Thermal mass, RT30 | RT30-040-TC-FC-00-AIR-1000-D | 4 in. tee, insertion probe | 4 in. | MOVED: upstream of check valve CV-219, in the 48 in. straight run that never sees steam. | 150 | 900 | scfm | 1.6667 | 1.1111 | 2 | 0.1209 | 0.5 | psi |
| FT-226 | Broth harvest transfer | Magnetic, RM40H | RM40H-040-P-1-D | 4 in. | 4 in. | MOVED: from P-226 suction to P-226 discharge, in the 5 ft vertical rise to the filtration mezzanine. | 60 | 180 | gpm | ±0.50% volume; mass not offered | ±0.50% volume; mass not offered | 0.5 | 0 | 5 | psi |
| FT-305 | CIP supply header | Coriolis, RC90H | RC90H-200-T-00-D | 2 in. | 2-1/2 in. | Tagged location, CIP skid supply, vertical with upward flow. | 75 | 110 | gpm | 0.1 | 0.1 | 2 | 4.1308 | 5 | psi |
| FT-401 | Digester biogas | None offered | None | None | 4 in. | No meter at this tag in Phase 1. | 25 | 110 | scfm | No offer | No offer | 2 | n/a | 0.5 | in. WC |
| FT-410 | Wastewater to City sewer | Magnetic, RM40 (two meters, summed) | RM40-040-T-2-GR-D on LS-1, plus FT-410B on the cooling tower blowdown: RM40-010-T-2-GR-A (provisional) | 4 in.; FT-410B 1 in. (provisional) | 8 in. gravity; 4 in. force main | MOVED: from the gravity line to the vertical 4 in. force main at lift station LS-1. FT-410B goes where CT-BD-1 is now. | 14 | 234 | gpm | 0.5 | 0.5 | 2 | 0 | n/a | n/a |
| FT-502 | Chilled glycol, energy | Clamp-on ultrasonic, RU20, with matched RTD pair | RU20-080-E2-PV-00-D | 8 in. | 8 in. | Tagged supply header, strapped to the pipe. RTDs go in the two spare thermowells beside TI-501 and TI-502. | 880 | 880 | gpm | ±1.00% volume; energy ±5.4% at 1.9°F | ±1.00% volume; energy ±1.8% at 6.9°F | 2 | 0 | n/a | n/a |
| How to read it.  'Our answer' is for the measurement itself: accuracy, loss, location and use. 'Exceptions that come with it' lists the general requirements this tag also departs from; each is answered on the sheet URS Answers. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Accuracy is % of rate, Rothbury data book FB-26 (June 2026), at the flows shown. FT-205, 210, 214, 305: mass. FT-101: mass, saturated steam. FT-220: standard volume. FT-112, 410: volume. FT-226: volume including the gas carried in the broth. FT-502: volume; energy is ±5.4% at the smallest and ±1.8% … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FT-101 lowest flow: HCI-IL-0417 gives 6,000 lb/h. That is the low-flow cut-off of FE-101 (4% of DP span), not the lowest flow. 2,190 lb/h is our estimate from the B-1 gas meter: see Calc FT-101. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FT-410 lowest flow is blowdown alone with LS-1 stopped. Pipe, pump and fluid data are HCI's. Loss includes an allowance for reducers, or the conditioner plate at FT-220. Loss at FT-210 is at the coldest start seen on the site walk; at 130°F it is 3.0 psi. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every number in columns H to P is a live link to the calculation sheets that follow. No prices or delivery are given here; the commercial offer comes separately. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: URS Answers**

| Answers to R-01 through R-14 |   |   |   |   |   |
|---|---|---|---|---|---|
| HCI-URS-0417 Rev 2, section 3. Answers use the four terms in section 4. |   |   |   |   |   |
| No. | Requirement | Our answer | Tags concerned | Statement | Agreement needed from |
| R-01 | One supplier, one transmitter family | Exception | FT-401 | Ten of eleven points, all with the RX2 transmitter: same menus, software, electronics module and display. FT-401 is not offered. | H. Papadakis, T. King |
| R-02 | Magnetic meters preferred at liquid points | Exception | FT-112, 205, 210, 214, 305, 502 | Magnetic at FT-226 and FT-410. Another principle at six liquid points, with the reason given for each on the Meter Schedule and in the presentation. | H. Papadakis |
| R-03 | Installed accuracy: A ±0.5%, B ±2.0%, C ±2.0% of rate | Exception | FT-226, FT-401 | Met at nine tags, with a stated condition at FT-101 (2,420 lb/h and above), 112, 214, 220 and 410. FT-226: ±0.5% on volume, not on mass. FT-401: no offer. FT-502 volume ±1.0%; see R-04 for energy. | G. Petrov, T. King, L. Reynolds |
| R-04 | FT-101 density corrected; FT-502 energy within ±3.0% | Exception | FT-502 | FT-101: comply. Density is computed from the built-in temperature sensor on saturated steam, which follows header pressure. FT-502: ±3.0% is met at a supply/return difference of 3.6°F or more, 72% of hours last year. | L. Reynolds |
| R-05 | Meters line size; no reducers | Exception | FT-101, 205, 210, 214, 305 | Five meters are smaller than the line, because no line-size meter meets accuracy, minimum flow or straight run there. None is on a pump suction. Loss with reducers is inside HCI's limit at each. | H. Papadakis |
| R-06 | Permanent loss within the instrument list limit, including start of shift | Comply with condition | FT-210 | Met at every tag offered, reducers and conditioner included. FT-210 condition: 90°F or warmer at 40 gpm, or a start at 25 gpm or less. At the 96°F start seen on the site walk the loss is 9.8 psi against 15. | H. Papadakis |
| R-07 | Straight run met at the location offered | Comply with condition | FT-112, 220, 226, 410 | Met at every location offered. Three tags are moved to get it, or to suit the fluid: FT-220, FT-226, FT-410. FT-112 has 4.9 in. to spare and the transducer footprint is to be confirmed. FT-410B run to be confirmed. | H. Papadakis |
| R-08 | 316L hygienic at product contact and FT-220; 3-A at FT-205, 210, 226, 305 | Comply | FT-205, 210, 214, 220, 226, 305 | RC90H and RM40H carry 3-A 28-06 and are cleanable in place. FT-214 is the hygienic 316L tri-clamp version. FT-220 uses the 316L tri-clamp tee. | None needed |
| R-09 | Approval for the area where the meter is installed | Comply with condition | FT-214, FT-410 | FT-214 is in Division 1 (2 ft from the P-214 seal): offered with Class I Div 1 Groups C and D, T4. All others are offered for ordinary locations. HCI to confirm the LS-1 wet well is not classified; Class I Div 2 (option N2) is available if it is. | D. Green |
| R-10 | Two-wire, 24 V DC, 4-20 mA HART | Exception | All but FT-101 | All have 4-20 mA with HART 7. Only FT-101 is two-wire. Nine tags need a separate 24 V DC supply pair. FT-410B is offered for 120 V AC so that PS-2 stays below 80%. | H. Papadakis with D. Green |
| R-11 | Glycol loop not drained, not hot-tapped | Comply | FT-502 | Clamp-on transducers outside the pipe, RTDs in the two spare thermowells. Nothing is cut or drained. | None needed |
| R-12 | NIST-traceable certificate, wetted or inserted sensors | Comply | FT-101, 205, 210, 214, 220, 226, 305, 410 | Supplied for each of these eight tags and for FT-410B. FT-112 and FT-502 have no wetted flow sensor; their transducers are matched in pairs on a calibration stand. | None needed |
| R-13 | In-place verification | Exception | FT-101, 112, 220, 502 | Full sensor and electronics check with stored report at six tags: FT-205, 210, 214, 226, 305, 410. Limited at four: FT-101 electronics only; FT-112 and FT-502 signal diagnostics only; FT-220 zero-flow check only, factory return for calibration. | H. Papadakis with D. Green |
| R-14 | NEMA 4X, suitable for washdown | Comply | All offered | RX2 enclosure is NEMA 4X / IP67. We will specify the 316L enclosure in the Fermentation and Media Prep washdown areas. | None needed |
| Count | Comply | 4 |   |   |   |
|   | Comply with condition | 3 |   |   |   |
|   | Exception | 7 |   |   |   |
|   | No offer | 0 |   |   |   |
| URS section 4: HCI can agree deviations from R-02, R-05 and R-10 at the meeting. Deviations from R-03 and R-04 need the person who uses the number. Names beside R-01, R-06, R-07, R-09 and R-13 are our suggestion. |   |   |   |   |   |

**Sheet: Tag by Requirement**

| Every tag against every requirement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C = comply.  CC = comply with condition.  E = exception.  N = no offer.  - = requirement does not apply to this tag. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Service | R-01 | R-02 | R-03 | R-04 | R-05 | R-06 | R-07 | R-08 | R-09 | R-10 | R-11 | R-12 | R-13 | R-14 |
| FT-101 | Plant steam main | C | - | CC | C | E | C | C | - | C | C | - | C | E | C |
| FT-112 | Condensate return | C | E | CC | - | C | C | CC | - | C | E | - | - | E | C |
| FT-205 | RO/EDI water to T-206 | C | E | C | - | E | C | C | C | C | E | - | C | C | C |
| FT-210 | 95 DE liquid dextrose | C | E | C | - | E | CC | C | C | C | E | - | C | C | C |
| FT-214 | Recovered ethanol | C | E | CC | - | E | C | C | C | C | E | - | C | C | C |
| FT-220 | Sterile air to F-301/F-302 | C | - | CC | - | C | C | C | C | C | E | - | C | E | C |
| FT-226 | Broth harvest transfer | C | C | E | - | C | C | C | C | C | E | - | C | C | C |
| FT-305 | CIP supply header | C | E | C | - | E | C | C | C | C | E | - | C | C | C |
| FT-401 | Digester biogas | N | - | N | - | - | - | - | - | - | - | - | - | - | - |
| FT-410 | Wastewater to City sewer | C | C | CC | - | C | C | CC | - | CC | E | - | C | C | C |
| FT-502 | Chilled glycol, energy | C | E | C | E | C | C | C | - | C | E | C | - | E | C |
| FT-214, R-03: the condition is at least 6 psig and at most 165°F at 45 gpm.  FT-205, R-03: accuracy is met; the condition on the schedule is about use (make-up only, not batch addition). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FT-410, R-05: the meter is line size in the 4 in. force main. FT-410, R-09: HCI to confirm the LS-1 wet well area is not classified.  FT-502, R-03: volume ±1.0%; energy is R-04. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R-07 is marked C where a tag has been moved and the new location meets it (FT-220, FT-226). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Agree and Settle**

| What we ask HCI to agree on December 1, and what stays open |   |   |   |   |
|---|---|---|---|---|
| For HCI to mark up in the meeting. |   |   |   |   |
| To agree today |   |   |   |   |
| No. | Statement | URS | Who can agree | Agreed? (initials) |
| 1 | Six liquid points use a meter that is not magnetic: FT-112, 205, 210, 214, 305, 502 | R-02 | Harold |   |
| 2 | Five meters are smaller than the line, none on a pump suction: FT-101, 205, 210, 214, 305 | R-05 | Harold |   |
| 3 | Only FT-101 is two-wire; nine tags get a 24 V DC supply pair, FT-410B gets 120 V AC | R-10 | Harold, Dylan |   |
| 4 | Three tags move: FT-220 before CV-219, FT-226 after P-226, FT-410 to the LS-1 force main | R-07 | Harold |   |
| 5 | Full in-place verification at six tags; limited at FT-101, 112, 220 and 502 | R-13 | Harold, Dylan |   |
| 6 | FT-101 reads zero below 2,420 lb/h, about 35 hours in the year | R-03 | Lauren |   |
| 7 | FT-502 energy is within ±3.0% only at 3.6°F difference or more | R-04 | Lauren |   |
| 8 | FT-226 gives ±0.5% on volume; ±0.5% on broth mass is not offered | R-03 | Guadalupe |   |
| 9 | FT-401 gets no meter in Phase 1 and the present estimate stays | R-01, R-03 | Harold, Theresa |   |
| Still to settle |   |   |   |   |
| Item | Subject |   | Who | Settle by (HCI to fill in) |
| A | FT-226: broth gas before transfer: stand trial: cup SG every 15 minutes after air-off. At 0.99 or higher on every batch, mass at ±0.5% can be looked at again. |   | Guadalupe |   |
| B | FT-205: batch addition of water: where a meter can go on the T-206 outlet to media prep, and its flow range. |   | Guadalupe |   |
| C | FT-210: cold starts: heat trace repair, and syrup temperature at the meter after a weekend. |   | Harold |   |
| D | FT-410B: blowdown meter: blowdown line size, material and flow range; any other stream into the 8 in. line. |   | Theresa, Tates Creek |   |
| E | FT-410: area at LS-1: written confirmation that the wet well area is not classified. |   | Dylan |   |
| F | FT-220: aeration control: whether both fermenters run on this header at once; proof that CV-219 holds during SIP. |   | Guadalupe |   |
| G | FT-101 and FT-502: the split: how each plant total is divided between departments; neither meter measures a share. |   | Lauren, Harold |   |
| H | Drawings and Rothbury confirmations: RC90H lengths, RU20 footprint, RC90H with Div 1 approval, RM40H volume figure with gas in the broth. |   | Tates Creek |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue cells are copied from the source named beside them. Everything else in this workbook is calculated from them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Service | Fluid | Line size (in.) | Pipe ID (in.) | Units | Min | Normal | Max | Temp (°F) | Press. at meter (psig) | SG, or density (lb/ft³) | Viscosity (cP) | Max loss allowed | Loss unit | URS class |
| FT-101 | Plant steam main | Saturated steam | 8 | 7.981 | lb/h | 6000 | 9700 | 28000 | 353 | 125 | 0.311 | 0.015 | 3 | psi | B |
| FT-112 | Condensate return | Steam condensate | 2 | 1.939 | gpm | 45 | 45 | 45 | 200 | 25 | 0.963 | 0.3 | 5 | psi | B |
| FT-205 | RO/EDI water to T-206 | Purified water | 3 | 2.87 | gpm | 12 | 45 | 70 | 72 | 40 | 1 | 0.95 | 6 | psi | A |
| FT-210 | Liquid dextrose | 95 DE dextrose, 71% DS | 3 | 2.87 | gpm | 8 | 25 | 40 | 130 | 55 | 1.35 | 62 | 15 | psi | A |
| FT-214 | Recovered ethanol | Ethanol, 190 proof | 2 | 2.157 | gpm | 10 | 30 | 45 | 165 | 6 | 0.77 | 0.44 | 7 | psi | A |
| FT-220 | Sterile air to F-301/F-302 | Compressed air, dried, oil-free | 4 | 4.26 | scfm | 150 | 600 | 900 | 95 | 35 | 0.24 | 0.019 | 0.5 | psi | B |
| FT-226 | Broth harvest transfer | Fermentation broth, unfiltered | 4 | 3.834 | gpm | 60 | 120 | 180 | 90 | 3 | 1.045 | 60 | 5 | psi | A |
| FT-305 | CIP supply header | CIP solutions, see recipe | 2.5 | 2.37 | gpm | 75 | 95 | 110 | 185 | 45 | 1.02 | 0.4 | 5 | psi | B |
| FT-401 | Digester biogas | Biogas, water-saturated | 4 | 4.26 | scfm | 25 | 70 | 110 | 98 | 0.3613 | 0.064 | 0.013 | 0.5 | in. WC | C |
| FT-410 | Wastewater to City sewer | Neutralized wastewater | 8 | 7.89 | gpm | 0 | 234 | 234 | 85 | 0 | 1 | 0.8 | n/a | n/a | C |
| FT-502 | Chilled glycol supply | 35% propylene glycol | 8 | 7.981 | gpm | 880 | 880 | 880 | 36 | 48 | 1.03 | 5.5 | n/a | n/a | B |
| Source: HCI-IL-0417 Rev C; limits by class from HCI-URS-0417 Rev 2, R-03. FT-305 SG is the top of the stated range, 1.00 to 1.02. FT-401 pressure is 10 in. WC converted to psi. FT-101 minimum of 6,000 lb/h is not a true minimum: see Calc FT-101. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Constants and site readings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Name | Value | Unit | Source |   |   |   |   |   |   |   |   |   |   |   |   |
| Plant barometric pressure | 14.2 | psia | HCI-IL-0417 Notes, note 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| Water, weight per gallon | 8.34 | lb/gal | Standard value; matches PDS-D95-71 (11.26 lb/gal at SG 1.35) |   |   |   |   |   |   |   |   |   |   |   |   |
| Velocity constant | 0.4085 | ft/s per gpm/in.² | V = 0.4085 x gpm / ID² |   |   |   |   |   |   |   |   |   |   |   |   |
| Air at 60°F, 14.7 psia | 0.0763 | lb/ft³ | Ideal gas, molecular weight 28.96 |   |   |   |   |   |   |   |   |   |   |   |   |
| FE-101 full scale flow | 30000 | lb/h | Site walk SW-2611-03 |   |   |   |   |   |   |   |   |   |   |   |   |
| FE-101 low-flow cut-off, share of DP span | 0.04 | fraction | Site walk SW-2611-03 |   |   |   |   |   |   |   |   |   |   |   |   |
| FT-101 straight length after removal of FE-101 | 182 | in. | Site walk SW-2611-03 (15 ft 2 in.) |   |   |   |   |   |   |   |   |   |   |   |   |
| P-226 discharge | 32 | psig | Site walk SW-2611-03 |   |   |   |   |   |   |   |   |   |   |   |   |
| P-226 suction, tagged spool | 3 | psig | Site walk SW-2611-03 |   |   |   |   |   |   |   |   |   |   |   |   |
| LS-1 pumping rate | 220 | gpm | Site walk SW-2611-03 |   |   |   |   |   |   |   |   |   |   |   |   |
| LS-1 run time between visits | 5.4 | h in 24 h | Site walk SW-2611-03 |   |   |   |   |   |   |   |   |   |   |   |   |
| LS-1 force main ID, 4 in. sch 80 PVC | 3.786 | in. | Site walk SW-2611-03 |   |   |   |   |   |   |   |   |   |   |   |   |
| CT-BD-1 reading, 11/4, 9:10 | 3418200 | gal | Site walk SW-2611-03 |   |   |   |   |   |   |   |   |   |   |   |   |
| CT-BD-1 reading, 11/5, 9:20 | 3438500 | gal | Site walk SW-2611-03 |   |   |   |   |   |   |   |   |   |   |   |   |
| Minutes between the two readings | 1450 | min | 24 h 10 min |   |   |   |   |   |   |   |   |   |   |   |   |
| Syrup temperature at FT-210, first transfer of the day | 96 | °F | Site walk SW-2611-03 |   |   |   |   |   |   |   |   |   |   |   |   |
| PS-2 rating | 10 | A | Site walk SW-2611-03 |   |   |   |   |   |   |   |   |   |   |   |   |
| PS-2 in use | 3.1 | A | Site walk SW-2611-03 |   |   |   |   |   |   |   |   |   |   |   |   |
| HCI loading limit | 0.8 | fraction | Site walk SW-2611-03 |   |   |   |   |   |   |   |   |   |   |   |   |
| CIP supply tube ID, 2-1/2 in. | 2.37 | in. | HCI-IL-0417 Rev C |   |   |   |   |   |   |   |   |   |   |   |   |
| Dextrose viscosity, supplier sheet PDS-D95-71 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Temperature (°F) | Viscosity (cP) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 80 | 500 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 90 | 300 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 100 | 190 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 110 | 125 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 120 | 87 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 130 | 62 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 140 | 46 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rothbury RC90 / RC90H size data, FB-26 page 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Size (in.) | Max flow (lb/min) | Zero stability (lb/min) | C, low-viscosity loss | Tubes, n | Tube ID, d (in.) | Tube length, L (ft) | End connection ID (in.), assumed |   |   |   |   |   |   |   |   |
| 1 | 500 | 0.06 | 0.0095 | 2 | 0.42 | 4 | 0.87 |   |   |   |   |   |   |   |   |
| 1.5 | 1100 | 0.16 | 0.0023 | 2 | 0.65 | 5 | 1.37 |   |   |   |   |   |   |   |   |
| 2 | 2000 | 0.38 | 0.0008 | 2 | 0.95 | 6 | 1.87 |   |   |   |   |   |   |   |   |
| 3 | 5000 | 1 | 0.0001 | 2 | 1.55 | 7.5 | 2.87 |   |   |   |   |   |   |   |   |
| End connection ID is our assumption (standard sanitary tube of the meter size). FB-26 does not give it. It is used only for the reducer allowance. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rothbury RV70 bore and length, FB-26 page 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Size (in.) | Bore (in.) | Body length (in.) | Reducer length (in.) |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 | 2.067 | 6.9 | 3.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 | 3.068 | 7.9 | 4 |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 | 4.026 | 7.5 | 5.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| 6 | 6.065 | 8.5 | 6 |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 | 7.981 | 9.5 | 7 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Calc Coriolis**

| Calculation: Coriolis size, accuracy and pressure loss |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Method: Rothbury FB-26 page 4. Reducer allowance is ours: standard loss coefficients for square-edged fittings, which is the pessimistic case. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Accuracy = larger of 0.10% and zero stability / mass flow x 100.   Mass flow = gpm x 8.34 x SG. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loss = larger of C x SG x Q^1.8 and 2.73e-4 x viscosity x L x (Q/n) / d^4. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reducers, turbulent (pipe Re of 2,500 and above): K = 0.5(1-b) + (1-b)², b = (end ID / pipe ID)², on velocity in the end connection. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reducers, laminar (Hooper, 1988): inlet K = (1.2 + 160/Re) x ((D/d)^4 - 1) on pipe velocity; outlet K = 2(1 - (d/D)^4) on end velocity. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Case | Size (in.) | Min flow (gpm) | Max flow (gpm) | SG | Viscosity (cP) | Pipe ID (in.) | Mass, min (lb/min) | Mass, max (lb/min) | Accuracy at min (±%) | Accuracy at max (±%) | Accuracy limit (±%) | Loss, low-viscosity (psi) | Loss, viscous (psi) | Meter loss (psi) |
| FT-205 | Normal | 1.5 | 12 | 70 | 1 | 0.95 | 2.87 | 100.08 | 583.8 | 0.1599 | 0.1 | 0.5 | 4.7891 | 0.2543 | 4.7891 |
| FT-205 | Normal | 2 | 12 | 70 | 1 | 0.95 | 2.87 | 100.08 | 583.8 | 0.3797 | 0.1 | 0.5 | 1.632 | 0.0669 | 1.632 |
| FT-205 | Normal | 3 | 12 | 70 | 1 | 0.95 | 2.87 | 100.08 | 583.8 | 0.9992 | 0.1713 | 0.5 | 0.3136 | 0.0118 | 0.3136 |
| FT-210 | Normal, 130°F | 1.5 | 8 | 40 | 1.35 | 62 | 2.87 | 90.072 | 450.36 | 0.1776 | 0.1 | 0.5 | 2.3611 | 9.482 | 9.482 |
| FT-210 | Normal, 130°F | 2 | 8 | 40 | 1.35 | 62 | 2.87 | 90.072 | 450.36 | 0.4219 | 0.1 | 0.5 | 0.8046 | 2.4937 | 2.4937 |
| FT-210 | Normal, 130°F | 3 | 8 | 40 | 1.35 | 62 | 2.87 | 90.072 | 450.36 | 1.1102 | 0.222 | 0.5 | 0.1546 | 0.4399 | 0.4399 |
| FT-210 | Start of shift, 96°F | 1.5 | 8 | 40 | 1.35 | 228.087 | 2.87 | 90.072 | 450.36 | 0.1776 | 0.1 | 0.5 | 2.3611 | 34.8827 | 34.8827 |
| FT-210 | Start of shift, 96°F | 2 | 8 | 40 | 1.35 | 228.087 | 2.87 | 90.072 | 450.36 | 0.4219 | 0.1 | 0.5 | 0.8046 | 9.1738 | 9.1738 |
| FT-210 | Start of shift, 96°F | 3 | 8 | 40 | 1.35 | 228.087 | 2.87 | 90.072 | 450.36 | 1.1102 | 0.222 | 0.5 | 0.1546 | 1.6182 | 1.6182 |
| FT-210 | 90°F, full speed | 2 | 8 | 40 | 1.35 | 300 | 2.87 | 90.072 | 450.36 | 0.4219 | 0.1 | 0.5 | 0.8046 | 12.0662 | 12.0662 |
| FT-210 | 80°F, full speed | 2 | 8 | 40 | 1.35 | 500 | 2.87 | 90.072 | 450.36 | 0.4219 | 0.1 | 0.5 | 0.8046 | 20.1103 | 20.1103 |
| FT-210 | 80°F, 25 gpm start | 2 | 8 | 25 | 1.35 | 500 | 2.87 | 90.072 | 281.475 | 0.4219 | 0.135 | 0.5 | 0.3453 | 12.569 | 12.569 |
| FT-214 | Normal | 1 | 10 | 45 | 0.77 | 0.44 | 2.157 | 64.218 | 288.981 | 0.1 | 0.1 | 0.5 | 6.8818 | 0.3474 | 6.8818 |
| FT-214 | Normal | 1.5 | 10 | 45 | 0.77 | 0.44 | 2.157 | 64.218 | 288.981 | 0.2492 | 0.1 | 0.5 | 1.6648 | 0.0757 | 1.6648 |
| FT-214 | Normal | 2 | 10 | 45 | 0.77 | 0.44 | 2.157 | 64.218 | 288.981 | 0.5917 | 0.1315 | 0.5 | 0.5673 | 0.0199 | 0.5673 |
| FT-305 | All steps | 1.5 | 75 | 110 | 1.02 | 0.4 | 2.37 | 625.5 | 935.748 | 0.1 | 0.1 | 2 | 11.02 | 0.1682 | 11.02 |
| FT-305 | All steps | 2 | 75 | 110 | 1.02 | 0.4 | 2.37 | 625.5 | 935.748 | 0.1 | 0.1 | 2 | 3.7553 | 0.0442 | 3.7553 |
| FT-226 | If gas is below 2% only (not offered today) | 3 | 60 | 180 | 1.045 | 60 | 3.834 | 522.918 | 1568.75 | 0.1912 | 0.1 | 0.5 | 1.794 | 1.9155 | 1.9155 |
| FT-205 and FT-305 use the same 2 in. meter as FT-210, so three tags share one model. FT-305: a 3 in. meter is larger than the 2-1/2 in. line and was not considered. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FT-205: 1-1/2 in. fails on loss only because of the reducer allowance.  FT-305 minimum mass uses SG 1.00 (water), maximum uses 1.02. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FT-210: total loss (meter and reducers) against syrup temperature, at 40 gpm |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Temperature (°F) | Viscosity (cP) | 1-1/2 in. (psi) | 2 in. (psi) | 3 in. (psi) | Limit (psi) |   |   |   |   |   |   |   |   |   |   |
| 80 | 500 | 79.4361 | 20.8497 | 3.5473 | 15 |   |   |   |   |   |   |   |   |   |   |
| 90 | 300 | 48.4975 | 12.718 | 2.1284 | 15 |   |   |   |   |   |   |   |   |   |   |
| 96 | 228.087 | 37.373 | 9.7941 | 1.6182 | 15 |   |   |   |   |   |   |   |   |   |   |
| 100 | 190 | 31.4812 | 8.2456 | 1.348 | 15 |   |   |   |   |   |   |   |   |   |   |
| 110 | 125 | 21.4262 | 5.6028 | 0.8868 | 15 |   |   |   |   |   |   |   |   |   |   |
| 120 | 87 | 15.5478 | 4.0578 | 0.6172 | 15 |   |   |   |   |   |   |   |   |   |   |
| 130 | 62 | 11.6805 | 3.0413 | 0.4399 | 15 |   |   |   |   |   |   |   |   |   |   |
| 140 | 46 | 9.2054 | 2.3908 | 0.3264 | 15 |   |   |   |   |   |   |   |   |   |   |
| 96°F is the first-transfer temperature read on the site walk. Viscosity between table points is interpolated on its logarithm. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FT-214: keeping the ethanol from flashing (FB-26: outlet static pressure above vapor pressure by at least 3 x meter loss) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | 1 in. | 1-1/2 in. | 2 in. | Note |   |   |   |   |   |   |   |   |   |   |   |
| Pressure ahead of meter (psia) | 20.2 | 20.2 | 20.2 | 6 psig at the gauge + 14.2 |   |   |   |   |   |   |   |   |   |   |   |
| Meter loss at 45 gpm (psi) | 6.8818 | 1.6648 | 0.5673 |   |   |   |   |   |   |   |   |   |   |   |   |
| Outlet static pressure, after reducers (psia) | 9.8948 | 18.21 | 19.6061 |   |   |   |   |   |   |   |   |   |   |   |   |
| Vapor pressure at 165°F (psia) | 12.4162 | 12.4162 | 12.4162 | Pure ethanol by Antoine (A 8.20417, B 1642.89, C 230.3; mmHg, °C) + 1% for the 190 proof mixture. Our calculation: HCI to confirm |   |   |   |   |   |   |   |   |   |   |   |
| Margin available (psi) | -2.5214 | 5.7938 | 7.1899 |   |   |   |   |   |   |   |   |   |   |   |   |
| Margin required, 3 x meter loss (psi) | 20.6455 | 4.9943 | 1.7019 |   |   |   |   |   |   |   |   |   |   |   |   |
| Margin met? | NO | yes | yes |   |   |   |   |   |   |   |   |   |   |   |   |
| Highest temperature that still meets it at 6 psig (°F) | n/a | 167.762 | 181.605 |   |   |   |   |   |   |   |   |   |   |   |   |
| Lowest flow for ±0.5% (gpm) | 1.8686 | 4.983 | 11.8347 | Zero stability / 0.5% / (8.34 x SG) |   |   |   |   |   |   |   |   |   |   |   |
| FT-305: velocity in the 2-1/2 in. supply tube |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CIP step | Flow (gpm) | Tube velocity (ft/s) | At least 5 ft/s? | Source of water |   |   |   |   |   |   |   |   |   |   |   |
| 1 Pre-rinse | 95 | 6.9091 | yes | City water |   |   |   |   |   |   |   |   |   |   |   |
| 2 Wash, 2% caustic | 110 | 8 | yes | T-321 |   |   |   |   |   |   |   |   |   |   |   |
| 3 Rinse | 95 | 6.9091 | yes | City water |   |   |   |   |   |   |   |   |   |   |   |
| 4 Acid, 0.8% nitric | 95 | 6.9091 | yes | T-322 |   |   |   |   |   |   |   |   |   |   |   |
| 5 Final rinse | 75 | 5.4545 | yes | T-206, purified water |   |   |   |   |   |   |   |   |   |   |   |
| Flow that gives 5 ft/s (gpm) | 68.7503 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Calc FT-101**

| Calculation: FT-101 plant steam |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Vortex limits and loss: Rothbury FB-26 page 3. Lowest flow: estimated from the B-1 gas meter, because FI-101 cannot see it. |   |   |   |   |   |   |
| 1. Meter size |   |   |   |   |   |   |
| Size (in.) | 8 | 6 | 4 | 3 | Unit | Note |
| Bore | 7.981 | 6.065 | 4.026 | 3.068 | in. |   |
| Bore area | 0.3474 | 0.2006 | 0.0884 | 0.0513 | ft² |   |
| Minimum measurable velocity, √(36/density) | 10.759 | 10.759 | 10.759 | 10.759 | ft/s |   |
| Lowest flow the meter reads | 4184.81 | 2416.7 | 1064.9 | 618.404 | lb/h | The cut-off moves with the square root of density: about ±3% over the pressures recorded. |
| Pipe Re at that flow (needs 20,000) | 220575 | 167622 | 111269 | 84792 |   |   |
| Velocity at 28,000 lb/h (limit 250) | 71.9868 | 124.654 | 282.892 | 487.144 | ft/s |   |
| Meter loss at 28,000 lb/h | 0.382 | 1.1453 | 5.8986 | 17.4913 | psi |   |
| Reducer loss, both ends | 0 | 0.2031 | 2.4921 | 9.1713 | psi | Standard loss coefficients, square-edged (pessimistic) |
| Total loss (limit 3) | 0.382 | 1.3484 | 8.3908 | 26.6626 | psi |   |
| Straight length needed, with body and reducers | 209.025 | 172.125 | 119.15 | 92.6 | in. | 20D upstream + 5D downstream of the meter bore. For 4 and 3 in. two-step reducers may be longer. |
| Straight length available | 182 | 182 | 182 | 182 | in. |   |
| Velocity and loss met? | yes | yes | NO | NO |   |   |
| Fits the straight run? | NO | yes | yes | yes |   | 6 in. is the only size that passes every line |
| Lowest flow reached last year, estimated below | 2191.25 | 2191.25 | 2191.25 | 2191.25 | lb/h |   |
| Firing hours last year below what it reads | 1224 | 35 | 0 | 0 | h |   |
| 2. What FI-101 cannot see, and the steam estimate from boiler gas |   |   |   |   |   |   |
| FE-101 cut-off flow: 30,000 x √0.04 | 6000 | lb/h. This is the 6,000 lb/h 'minimum' in the instrument list |   |   |   |   |
| Firing hours with data | 8699 | h. FQ-B1 above zero |   |   |   |   |
| Firing hours in which FI-101 read zero | 1851 | h |   |   |   |   |
| Share of firing hours | 0.2128 |   |   |   |   |   |
| Highest gas flow at which FI-101 still read zero | 9100 | scfh. The fit uses only hours above this, so the cut-off does not bias it |   |   |   |   |
| Slope of steam against gas | 0.8358 | lb per scf |   |   |   |   |
| Intercept | -1318.92 | lb/h |   |   |   |   |
| R² of the fit | 0.9943 |   |   |   |   |   |
| Lowest gas flow while firing | 4200 | scfh |   |   |   |   |
| Lowest steam flow, estimated | 2191.25 | lb/h. An estimate: it extends the fit below the range in which FI-101 reads |   |   |   |   |
| Steam estimated in the hours FI-101 read zero | 6,953,399.29 | lb, full year |   |   |   |   |
| Same, May to September, as share of estimated steam | 0.1636 |   |   |   |   |   |
| 3. Month by month |   |   |   |   |   |   |
| Month | Firing hours | FI-101 zero while firing (h) | Below 6 in. RV70 cut-off (h), estimated | Steam estimated from gas (lb) | Of which FI-101 read zero (lb) | Share missed |
| 2025-11-01 | 720 | 104 | 0 | 7,050,470.24 | 498173 | 0.0707 |
| 2025-12-01 | 739 | 10 | 0 | 9,594,853.49 | 56094.9 | 0.0058 |
| 2026-01-01 | 744 | 7 | 0 | 10,125,063.82 | 36566.9 | 0.0036 |
| 2026-02-01 | 672 | 30 | 0 | 8,553,030.48 | 153408 | 0.0179 |
| 2026-03-01 | 744 | 96 | 0 | 7,893,683.73 | 422475 | 0.0535 |
| 2026-04-01 | 706 | 133 | 4 | 6,889,665.79 | 542581 | 0.0788 |
| 2026-05-01 | 741 | 238 | 9 | 5,790,787.77 | 809853 | 0.1399 |
| 2026-06-01 | 720 | 261 | 1 | 5,426,349.14 | 941320 | 0.1735 |
| 2026-07-01 | 712 | 245 | 12 | 5,220,523.72 | 828702 | 0.1587 |
| 2026-08-01 | 737 | 276 | 7 | 5,380,108.58 | 913764 | 0.1698 |
| 2026-09-01 | 720 | 261 | 2 | 5,460,782.22 | 968733 | 0.1774 |
| 2026-10-01 | 744 | 190 | 0 | 6,753,464.31 | 781730 | 0.1158 |
| Year | 8699 | 1851 | 35 | 84,138,783.28 | 6,953,399.29 | 0.0826 |
| 4. FI-101 against boiler gas, in bands of 1,000 scfh |   |   |   |   |   |   |
| Gas band from (scfh) | Band center (scfh) | Hours | FI-101 average (lb/h) | Estimated from gas (lb/h) |   |   |
| 4000 | 4500 | 408 | 0 | 2625.93 |   |   |
| 5000 | 5500 | 688 | 0 | 3149.21 |   |   |
| 6000 | 6500 | 220 | 0 | 4064.86 |   |   |
| 7000 | 7500 | 281 | 0 | 4908.2 |   |   |
| 8000 | 8500 | 295 | 912.136 | 5726.35 |   |   |
| 9000 | 9500 | 361 | 6554.16 | 6616.58 |   |   |
| 10000 | 10500 | 574 | 7456.99 | 7457.09 |   |   |
| 11000 | 11500 | 638 | 8233.84 | 8246.93 |   |   |
| 12000 | 12500 | 696 | 9087.59 | 9084.42 |   |   |
| 13000 | 13500 | 708 | 9918.25 | 9916.19 |   |   |
| 14000 | 14500 | 727 | 10739.2 | 10739.3 |   |   |

… (9 more rows in the original file)

**Sheet: Calc FT-226**

| Calculation: FT-226 gas in the harvest broth |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Gas share from HCI QC cup and bench SG, corrected to line pressure by Boyle's law. Temperature effect on SG and dissolved gas are ignored. |   |   |   |   |   |   |   |
| Gas volume share in the cup = 1 - cup SG / bench SG (at 14.2 psia).  At line pressure: gas/liquid ratio x 14.2 / (gauge + 14.2). |   |   |   |   |   |   |   |
| Batch | Harvest date | Cup SG | Bench SG | Gas in cup (% vol) | Gas at P-226 suction, 3 psig (% vol) | Gas at P-226 discharge, 32 psig (% vol) | Below 2% at discharge? |
| B26-142 | 2026-07-06 | 0.94 | 1.048 | 10.3053 | 8.6636 | 3.4109 | NO |
| B26-143 | 2026-07-12 | 0.968 | 1.039 | 6.8335 | 5.7097 | 2.2047 | NO |
| B26-145 | 2026-07-18 | 0.931 | 1.042 | 10.6526 | 8.9611 | 3.535 | NO |
| B26-148 | 2026-07-24 | 0.949 | 1.042 | 8.9251 | 7.485 | 2.924 | NO |
| B26-149 | 2026-07-31 | 0.972 | 1.047 | 7.1633 | 5.9887 | 2.3167 | NO |
| B26-151 | 2026-08-06 | 0.98 | 1.047 | 6.3992 | 5.3427 | 2.0581 | NO |
| B26-154 | 2026-08-12 | 0.942 | 1.049 | 10.2002 | 8.5736 | 3.3735 | NO |
| B26-155 | 2026-08-19 | 0.964 | 1.049 | 8.103 | 6.7855 | 2.6386 | NO |
| B26-157 | 2026-08-25 | 0.955 | 1.045 | 8.6124 | 7.2187 | 2.815 | NO |
| B26-160 | 2026-08-31 | 0.98 | 1.05 | 6.6667 | 5.5686 | 2.1483 | NO |
| B26-161 | 2026-09-07 | 0.95 | 1.046 | 9.1778 | 7.7003 | 3.0124 | NO |
| B26-163 | 2026-09-13 | 0.946 | 1.044 | 9.387 | 7.8787 | 3.0858 | NO |
| B26-166 | 2026-09-19 | 0.961 | 1.051 | 8.5633 | 7.1769 | 2.798 | NO |
| B26-167 | 2026-09-25 | 0.962 | 1.04 | 7.5 | 6.2739 | 2.4315 | NO |
| B26-169 | 2026-10-02 | 0.959 | 1.044 | 8.1418 | 6.8185 | 2.652 | NO |
| B26-172 | 2026-10-08 | 0.966 | 1.039 | 7.026 | 5.8725 | 2.27 | NO |
| B26-173 | 2026-10-14 | 0.941 | 1.048 | 10.2099 | 8.582 | 3.3769 | NO |
| B26-175 | 2026-10-21 | 0.961 | 1.05 | 8.4762 | 7.1028 | 2.7677 | NO |
| Average |   | 0.9571 | 1.0456 | 8.4635 | 7.0946 | 2.7677 |   |
| Lowest |   | 0.931 | 1.039 | 6.3992 | 5.3427 | 2.0581 |   |
| Highest |   | 0.98 | 1.051 | 10.6526 | 8.9611 | 3.535 |   |
| Batches below 2% |   |   |   |   |   |   | 0 |
| What this means for the meter |   |   |   |   |   |   |   |
| Velocity at 60 gpm in 4 in. tube (ft/s) | 1.6674 | ±0.5% of rate applies at 1.5 ft/s and above (FB-26 page 2) |   |   |   |   |   |
| Velocity at 180 gpm (ft/s) | 5.0022 |   |   |   |   |   |   |
| Magnetic meter accuracy at 60 gpm (±% of volume rate) | 0.5 |   |   |   |   |   |   |
| Magnetic meter accuracy at 180 gpm (±% of volume rate) | 0.5 |   |   |   |   |   |   |
| Largest departure of one batch from the average gas correction (% of volume) | 0.7673 | If HCI uses one average correction for all batches |   |   |   |   |   |
| Estimated error on mass, errors added (±%) | 1.2673 | Our estimate, not a Rothbury specification. Bench SG error not included |   |   |   |   |   |
| Mass read too high if bench SG is used with no gas correction, at discharge (%) | 2.8465 | Average batch |   |   |   |   |   |
| Same, at the tagged suction location (%) | 7.6364 | Average batch |   |   |   |   |   |
| Cup SG at which gas at the discharge falls to 2.0%, bench SG 1.045 | 0.9799 |   |   |   |   |   |   |
| Gas at the discharge if cup SG is 0.99 (% vol) | 1.6789 | Trial target. A 3 in. RC90H would then be inside its data sheet: see Calc Coriolis |   |   |   |   |   |

**Sheet: Calc FT-502**

| Calculation: FT-502 chilled glycol energy |   |   |   |   |
|---|---|---|---|---|
| Energy error combines the flow error and the error in the temperature difference. FB-26 page 5: flow ±1.0% with PV; matched RTD pair E2 ±0.10°F. |   |   |   |   |
| Velocity at 880 gpm (ft/s) | 5.6437 | Needs 1 ft/s or more |   |   |
| Flow accuracy, option PV (±%) | 1 | Wall and diameter measured at site |   |   |
| RTD pair E2, difference (±°F) | 0.1 | Option E1 is ±0.25°F |   |   |
| RTD pair E1, difference (±°F) | 0.25 | For comparison |   |   |
| Energy limit, R-04 (±%) | 3 |   |   |   |
| Smallest difference that meets it, E2 (°F) | 3.5355 | Errors combined as root-sum-square, independent sources |   |   |
| Same, rounded up to 0.1°F | 3.6 |   |   |   |
| Same, if the two errors simply add (°F) | 5 | Worst case |   |   |
| Hours with data | 8745 |   |   |   |
| Hours at or above the 3.6°F threshold | 6295 |   |   |   |
| Share of hours within ±3.0% | 0.7198 |   |   |   |
| Share of hours if errors simply add | 0.0971 | Worst case |   |   |
| Smallest difference recorded (°F) | 1.9 |   |   |   |
| Energy error there (±%) | 5.3573 |   |   |   |
| Largest difference recorded (°F) | 6.9 |   |   |   |
| Energy error there (±%) | 1.7608 |   |   |   |
| Year average difference (°F) | 3.9967 | Design is 46 - 36 = 10°F |   |   |
| Share of hours within ±3.0% with E1 instead | 0 | Why E2 is chosen |   |   |
| Not included: any error in the glycol concentration entered at set-up. Flow is constant, so the load is set by the temperature difference. |   |   |   |   |
| Monthly totals |   |   |   |   |
| Month | Average difference (°F) | Energy error, root-sum-square (±%) | Energy error, errors added (±%) | Share of hours within ±3.0% |
| 2025-11-01 | 3.7547 | 2.8449 | 3.6633 | 0.5917 |
| 2025-12-01 | 3.5685 | 2.9754 | 3.8023 | 0.5115 |
| 2026-01-01 | 3.5706 | 2.9739 | 3.8007 | 0.5067 |
| 2026-02-01 | 3.5991 | 2.9529 | 3.7785 | 0.497 |
| 2026-03-01 | 3.8179 | 2.8037 | 3.6193 | 0.6492 |
| 2026-04-01 | 3.8976 | 2.7537 | 3.5657 | 0.7181 |
| 2026-05-01 | 4.1741 | 2.5961 | 3.3957 | 0.8219 |
| 2026-06-01 | 4.4317 | 2.4681 | 3.2565 | 0.9208 |
| 2026-07-01 | 4.5004 | 2.4367 | 3.222 | 0.9301 |
| 2026-08-01 | 4.3563 | 2.5039 | 3.2955 | 0.8969 |
| 2026-09-01 | 4.2753 | 2.5438 | 3.339 | 0.8542 |
| 2026-10-01 | 3.9887 | 2.6992 | 3.5071 | 0.7258 |
| Hours by temperature difference |   |   |   |   |
| From (°F) | Up to (°F) | Share of hours | Error at low end (±%) | Error at high end (±%) |
| 1.5 | 2.5 | 0.0154 | 6.7412 | 4.1231 |
| 2.6 | 3 | 0.0816 | 3.974 | 3.4801 |
| 3.1 | 3.5 | 0.1831 | 3.3773 | 3.0271 |
| 3.6 | 4 | 0.2471 | 2.9523 | 2.6926 |
| 4.1 | 4.5 | 0.2415 | 2.6361 | 2.4369 |
| 4.6 | 5 | 0.1591 | 2.3929 | 2.2361 |
| 5.1 | 7 | 0.0722 | 2.2011 | 1.7438 |
| Total |   | 1 |   |   |

**Sheet: Calc Other Tags**

| Calculation: FT-112, FT-220, FT-401, FT-410 |   |   |   |
|---|---|---|---|
| FT-112 condensate, RU20 clamp-on |   |   |   |
| Velocity at 45 gpm (ft/s) | 4.8893 | ±1.0% of rate applies at 1 ft/s and above with option PV (FB-26 page 5) |   |
| Accuracy (±% of rate) | 1 | P-112 is on/off, so 45 gpm is both the lowest and the highest flow |   |
| Alternative checked: 2 in. RV70 vortex, straight length needed (in.) | 58.575 | 34 in. available, so vortex does not fit |   |
| FT-220 sterile air, RT30 thermal |   |   |   |
| Calibrated full scale (scfm) | 1000 | Selected at order; above the 900 scfm maximum |   |
| Accuracy at 150 scfm (±% of rate) | 1.6667 | ±(1.0% of rate + 0.1% of full scale), FB-26 page 5 |   |
| Accuracy at 900 scfm (±% of rate) | 1.1111 |   |   |
| Velocity at 900 scfm, line conditions (ft/s) | 48.179 |   |   |
| Conditioner plate loss at 900 scfm (psi) | 0.1209 | FB-26: about 0.12 psi at 48 ft/s in air at 35 psig, varies with density x velocity² |   |
| SIP steam temperature at 30 psig (°F) | 273 | Steam tables at 44.2 psia. Sensor limit is 250°F |   |
| Run needed without conditioner plate, 15D + 5D (in.) | 85.2 | Available upstream of CV-219: 48 in. |   |
| FT-401 biogas: why no meter is offered |   |   |   |
| Average methane, 25 weekly samples (mol %) | 61.636 |   |   |
| Lowest | 54.6 |   |   |
| Highest | 68.3 |   |   |
| Thermal meter reading shift at the lowest (% of rate) | -4.2216 | 0.6% of rate per 1 mol % methane, FB-26 page 5, calibrated at the average |   |
| Thermal meter reading shift at the highest (% of rate) | 3.9984 | On top of ±(1.0% + 0.1% of full scale), and for dry gas only. This gas is saturated and running with water |   |
| Vortex: lowest velocity it reads (ft/s) | 23.7171 | FB-26 page 3 |   |
| Vortex 4 in.: velocity at 110 scfm (ft/s) | 22.4664 | Below what it reads, so it would show zero at every flow |   |
| Vortex 3 in.: velocity at 110 scfm (ft/s) | 38.6875 |   |   |
| Vortex 3 in.: velocity at 25 scfm (ft/s) | 8.7926 | Below what it reads |   |
| Vortex 3 in.: loss at 110 scfm (in. WC) | 0.6283 | Limit 0.5 in. WC, before reducers |   |
| FT-410 sewer: two streams |   |   |   |
| Force main velocity at 220 gpm (ft/s) | 6.2698 | ±0.5% of rate at 1.5 ft/s and above, FB-26 page 2 |   |
| RM40 accuracy (±% of rate) | 0.5 |   |   |
| Cooling tower blowdown, average (gpm) | 14 | CT-BD-1, two readings one day apart; the turbine has no calibration sticker |   |
| LS-1 + blowdown (gpm) | 234 | Matches the 234 gpm in the instrument list |   |
| LS-1 volume in 24 h (gal) | 71280 |   |   |
| Blowdown volume in 24 h (gal) | 20160 |   |   |
| Blowdown share of the discharge | 0.2205 | One day's readings. The share will change with season |   |
| If CT-BD-1 stays: largest error it may have for a ±2.0% total (±%) | 7.3036 | Not known today, so a new calibrated meter is proposed |   |
| FT-410B, 1 in.: velocity at average blowdown (ft/s) | 5.719 | 1.0 in. bore assumed; line size, material and range to be confirmed |   |
| Accuracy on the sum with two RM40s (±% of rate) | 0.5 | Both at ±0.5%, so the sum is ±0.5%, if FT-410B runs at 1.5 ft/s or more |   |
| Digester gas samples, HCI outside lab, dry basis |   |   |   |
| Sample | Date | CH4 (mol %) | Shift from average (% of rate) |
| DG-018 | 2026-05-06 | 62.5 | 0.5184 |
| DG-019 | 2026-05-13 | 62.3 | 0.3984 |
| DG-020 | 2026-05-20 | 62.8 | 0.6984 |
| DG-021 | 2026-05-27 | 58 | -2.1816 |
| DG-022 | 2026-06-03 | 59.5 | -1.2816 |
| DG-023 | 2026-06-10 | 54.7 | -4.1616 |
| DG-024 | 2026-06-17 | 54.6 | -4.2216 |
| DG-025 | 2026-06-24 | 58.2 | -2.0616 |
| DG-026 | 2026-07-01 | 60.4 | -0.7416 |
| DG-027 | 2026-07-08 | 60.3 | -0.8016 |
| DG-028 | 2026-07-15 | 57.5 | -2.4816 |
| DG-029 | 2026-07-22 | 57.8 | -2.3016 |
| DG-030 | 2026-07-29 | 60.4 | -0.7416 |
| DG-031 | 2026-08-05 | 64 | 1.4184 |
| DG-032 | 2026-08-12 | 61.6 | -0.0216 |
| DG-033 | 2026-08-19 | 59.1 | -1.5216 |
| DG-034 | 2026-08-26 | 60.7 | -0.5616 |
| DG-035 | 2026-09-02 | 66.3 | 2.7984 |
| DG-036 | 2026-09-09 | 68.1 | 3.8784 |
| DG-037 | 2026-09-16 | 68.3 | 3.9984 |
| DG-038 | 2026-09-23 | 67.9 | 3.7584 |
| DG-039 | 2026-09-30 | 66.1 | 2.6784 |
| DG-040 | 2026-10-07 | 65.8 | 2.4984 |

… (7 more rows in the original file)

**Sheet: Calc Run and Power**

| Calculation: straight run, power and inputs |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Straight run in pipe diameters from FB-26. Available lengths from site walk SW-2611-03. |   |   |   |   |   |   |   |   |   |
| Tag | Diameter used (in.) | Upstream (D) | Downstream (D) | Body and reducers (in.) | Needed (in.) | Available (in.) | To spare (in.) | Met? | Note |
| FT-101 | 6.065 | 20 | 5 | 20.5 | 172.125 | 182 | 9.875 | yes | 6 in. run between two 8 x 6 reducers |
| FT-112 | 1.939 | 10 | 5 | 0 | 29.085 | 34 | 4.915 | yes | Transducer footprint is not in FB-26 and must fit in what is to spare |
| FT-205 | none | 0 | 0 | tbc | none | 20 | n/a | yes | No straight run required. Body length is not in FB-26: to be confirmed by drawing |
| FT-210 | none | 0 | 0 | tbc | none | 72 | n/a | yes | No straight run required. 6 ft vertical rise |
| FT-214 | none | 0 | 0 | tbc | none | n/a | n/a | yes | No straight run required. Body length to be confirmed by drawing |
| FT-220 | 4.26 | 5 | 3 | 0 | 34.08 | 48 | 13.92 | yes | With conditioner plate FC, upstream of CV-219 |
| FT-226 | 3.834 | 5 | 2 | 9.8 | 36.638 | 60 | 23.362 | yes | Flanged 4 in. body length used; the hygienic length is to be confirmed by drawing. The tagged spool is 14 in. long |
| FT-305 | none | 0 | 0 | tbc | none | 48 | n/a | yes | No straight run required. 4 ft vertical |
| FT-410 | 3.786 | 5 | 2 | 9.8 | 36.302 | 76 | 39.698 | yes | LS-1 force main, vertical |
| FT-502 | 7.981 | 10 | 5 | 0 | 119.715 | 132 | 12.285 | yes | 11 ft between elbows |
| 24 V DC supply PS-2 and analog inputs |   |   |   |   |   |   |   |   |   |
| Meter | Wiring | Power (W) | From PS-2? (1 = yes) | Current (A) | Analog inputs | In-place verification (FB-26 page 1) |   |   |   |
| FT-101 | 2-wire, loop powered | 0 | 1 | 0.02 | 1 | Electronics only |   |   |   |
| FT-112 | 4-wire, 24 V DC | 8 | 1 | 0.3333 | 1 | Signal diagnostics only |   |   |   |
| FT-205 | 4-wire, 24 V DC | 12 | 1 | 0.5 | 1 | Sensor and electronics, report stored |   |   |   |
| FT-210 | 4-wire, 24 V DC | 12 | 1 | 0.5 | 1 | Sensor and electronics, report stored |   |   |   |
| FT-214 | 4-wire, 24 V DC | 12 | 1 | 0.5 | 1 | Sensor and electronics, report stored |   |   |   |
| FT-220 | 4-wire, 24 V DC | 10 | 1 | 0.4167 | 1 | Zero-flow check only |   |   |   |
| FT-226 | 4-wire, 24 V DC | 15 | 1 | 0.625 | 1 | Sensor and electronics, report stored |   |   |   |
| FT-305 | 4-wire, 24 V DC | 12 | 1 | 0.5 | 1 | Sensor and electronics, report stored |   |   |   |
| FT-410 | 4-wire, 24 V DC | 15 | 1 | 0.625 | 1 | Sensor and electronics, report stored |   |   |   |
| FT-502 | 4-wire, 24 V DC | 8 | 1 | 0.3333 | 1 | Signal diagnostics only |   |   |   |
| FT-410B | 4-wire, 120 V AC | 15 | 0 | 0 | 1 | Sensor and electronics, report stored |   |   |   |
| New load on PS-2 (W, without the FT-101 loop) | 104 |   |   |   |   |   |   |   |   |
| New current on PS-2 (A) | 4.3533 |   |   |   |   |   |   |   |   |
| PS-2 total (A) | 7.4533 |   |   |   |   |   |   |   |   |
| PS-2 loading | 0.7453 |   |   |   |   |   |   |   |   |
| Within HCI's 80%? | yes |   |   |   |   |   |   |   |   |
| Loading if FT-410B were also on PS-2 | 0.8078 |   |   |   |   |   |   |   |   |
| Analog inputs used (11 free) | 11 |   |   |   |   |   |   |   |   |
| The FT-101 loop is counted at 20 mA. Steady consumption from FB-26; start-up current is not published. |   |   |   |   |   |   |   |   |   |

**Sheet: Historian**

| HCI historian, hourly averages, November 2025 to October 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to F are HCI's file. Columns G to L are calculated. 'No Data' rows are left as received. |   |   |   |   |   |   |   |   |   |   |   |
| Time | FI-101 steam (lb/h) | PI-101 (psig) | FQ-B1 boiler gas (scfh) | TI-501 supply (°F) | TI-502 return (°F) | B-1 firing? (1 = yes) | FI-101 zero while firing | Gas, hours used in fit | Steam, hours used in fit | Steam estimated from gas (lb/h) | Return minus supply (°F) |
| 2025-11-01 | 10820 | 123.5 | 14200 | 36.2 | 39.8 | 1 | 0 | 14200 | 10820 | 10548.8 | 3.6 |
| 2025-11-01 01:00 | 12010 | 122.8 | 15500 | 36.5 | 39.9 | 1 | 0 | 15500 | 12010 | 11635.3 | 3.4 |
| 2025-11-01 02:00 | 12160 | 123 | 16600 | 36.6 | 40.3 | 1 | 0 | 16600 | 12160 | 12554.6 | 3.7 |
| 2025-11-01 03:00 | 11380 | 123.6 | 14900 | 36.4 | 39.9 | 1 | 0 | 14900 | 11380 | 11133.8 | 3.5 |
| 2025-11-01 04:00 | 11190 | 123 | 15000 | 36 | 39.6 | 1 | 0 | 15000 | 11190 | 11217.4 | 3.6 |
| 2025-11-01 05:00 | 11070 | 122.9 | 14400 | 35.9 | 39.6 | 1 | 0 | 14400 | 11070 | 10715.9 | 3.7 |
| 2025-11-01 06:00 | 6510 | 123.1 | 9500 | 36.1 | 39.3 | 1 | 0 | 9500 | 6510 | 6620.75 | 3.2 |
| 2025-11-01 07:00 | 6020 | 125.1 | 8700 | 36.2 | 39.6 | 1 | 0 |   |   | 5952.15 | 3.4 |
| 2025-11-01 08:00 | 0 | 125.3 | 7500 | 35.8 | 39.1 | 1 | 1 |   |   | 4949.24 | 3.3 |
| 2025-11-01 09:00 | 0 | 125 | 7100 | 36 | 39.3 | 1 | 1 |   |   | 4614.94 | 3.3 |
| 2025-11-01 10:00 | 0 | 124.4 | 6800 | 36 | 39 | 1 | 1 |   |   | 4364.21 | 3 |
| 2025-11-01 11:00 | 0 | 124.3 | 6200 | 36.1 | 39.5 | 1 | 1 |   |   | 3862.76 | 3.4 |
| 2025-11-01 12:00 | 0 | 124.4 | 6700 | 36.2 | 39.6 | 1 | 1 |   |   | 4280.64 | 3.4 |
| 2025-11-01 13:00 | 0 | 124 | 6100 | 35.9 | 39.5 | 1 | 1 |   |   | 3779.18 | 3.6 |
| 2025-11-01 14:00 | 0 | 123.1 | 6100 | 36 | 39.8 | 1 | 1 |   |   | 3779.18 | 3.8 |
| 2025-11-01 15:00 | 0 | 122.3 | 6400 | 36.2 | 40.3 | 1 | 1 |   |   | 4029.91 | 4.1 |
| 2025-11-01 16:00 | 0 | 123.9 | 6700 | 36.1 | 40.1 | 1 | 1 |   |   | 4280.64 | 4 |
| 2025-11-01 17:00 | 0 | 123.2 | 6600 | 36.2 | 40.2 | 1 | 1 |   |   | 4197.06 | 4 |
| 2025-11-01 18:00 | 0 | 124.4 | 6700 | 36.2 | 40.2 | 1 | 1 |   |   | 4280.64 | 4 |
| 2025-11-01 19:00 | 0 | 124.9 | 7700 | 36.2 | 39.9 | 1 | 1 |   |   | 5116.39 | 3.7 |
| 2025-11-01 20:00 | 0 | 123.9 | 7900 | 36.2 | 40.2 | 1 | 1 |   |   | 5283.54 | 4 |
| 2025-11-01 21:00 | 0 | 125.5 | 8200 | 36.5 | 40.4 | 1 | 1 |   |   | 5534.27 | 3.9 |
| 2025-11-01 22:00 | 6180 | 126 | 9000 | 36 | 39.7 | 1 | 0 |   |   | 6202.87 | 3.7 |
| 2025-11-01 23:00 | 7170 | 125.2 | 10200 | 36.2 | 39.4 | 1 | 0 | 10200 | 7170 | 7205.78 | 3.2 |
| 2025-11-02 | 7200 | 123.3 | 10300 | 36.4 | 39.8 | 1 | 0 | 10300 | 7200 | 7289.35 | 3.4 |
| 2025-11-02 01:00 | 6990 | 123.3 | 10100 | 36.3 | 40 | 1 | 0 | 10100 | 6990 | 7122.2 | 3.7 |
| 2025-11-02 02:00 | 6850 | 124.4 | 9800 | 36.2 | 39.5 | 1 | 0 | 9800 | 6850 | 6871.48 | 3.3 |
| 2025-11-02 03:00 | 7190 | 124.5 | 10500 | 36.4 | 39.8 | 1 | 0 | 10500 | 7190 | 7456.5 | 3.4 |
| 2025-11-02 04:00 | 6810 | 125.3 | 9800 | 36.3 | 39.2 | 1 | 0 | 9800 | 6810 | 6871.48 | 2.9 |
| 2025-11-02 05:00 | 6450 | 124.6 | 9400 | 35.9 | 38.9 | 1 | 0 | 9400 | 6450 | 6537.17 | 3 |
| 2025-11-02 06:00 | 6160 | 124.5 | 9100 | 36.2 | 39.5 | 1 | 0 |   |   | 6286.45 | 3.3 |
| 2025-11-02 07:00 | 0 | 125.6 | 8600 | 36.5 | 40 | 1 | 1 |   |   | 5868.57 | 3.5 |
| 2025-11-02 08:00 | 0 | 125.3 | 9100 | 36.7 | 40.3 | 1 | 1 |   |   | 6286.45 | 3.6 |
| 2025-11-02 09:00 | 0 | 124.1 | 8600 | 37 | 40.9 | 1 | 1 |   |   | 5868.57 | 3.9 |
| 2025-11-02 10:00 | 0 | 123.9 | 8300 | 37 | 41.1 | 1 | 1 |   |   | 5617.84 | 4.1 |
| 2025-11-02 11:00 | 0 | 123.3 | 7200 | 37 | 41.2 | 1 | 1 |   |   | 4698.51 | 4.2 |
| 2025-11-02 12:00 | 0 | 124.9 | 6600 | 37.1 | 40.8 | 1 | 1 |   |   | 4197.06 | 3.7 |
| 2025-11-02 13:00 | 0 | 123.5 | 7000 | 36.5 | 40.2 | 1 | 1 |   |   | 4531.36 | 3.7 |
| 2025-11-02 14:00 | 0 | 124.6 | 6300 | 36.4 | 40.1 | 1 | 1 |   |   | 3946.34 | 3.7 |
| 2025-11-02 15:00 | 0 | 125.6 | 5800 | 36.7 | 40.4 | 1 | 1 |   |   | 3528.46 | 3.7 |
| 2025-11-02 16:00 | 0 | 124 | 5600 | 36.6 | 40 | 1 | 1 |   |   | 3361.31 | 3.4 |
| 2025-11-02 17:00 | 0 | 125.5 | 5900 | 36.7 | 40.3 | 1 | 1 |   |   | 3612.03 | 3.6 |
| 2025-11-02 18:00 | 0 | 125.6 | 5800 | 36.4 | 40.3 | 1 | 1 |   |   | 3528.46 | 3.9 |
| 2025-11-02 19:00 | 0 | 125.1 | 6600 | 36.5 | 40.4 | 1 | 1 |   |   | 4197.06 | 3.9 |
| 2025-11-02 20:00 | 0 | 125.8 | 7200 | 36.5 | 40 | 1 | 1 |   |   | 4698.51 | 3.5 |
| 2025-11-02 21:00 | 0 | 125.7 | 7200 | 36 | 39.1 | 1 | 1 |   |   | 4698.51 | 3.1 |
| 2025-11-02 22:00 | 0 | 124.2 | 8000 | 35.9 | 38.6 | 1 | 1 |   |   | 5367.12 | 2.7 |
| 2025-11-02 23:00 | 6150 | 124.1 | 8900 | 36.1 | 39 | 1 | 0 |   |   | 6119.3 | 2.9 |
| 2025-11-03 | 6330 | 125 | 9200 | 36.1 | 39.2 | 1 | 0 | 9200 | 6330 | 6370.02 | 3.1 |
| 2025-11-03 01:00 | 6900 | 123.6 | 9700 | 36 | 39.2 | 1 | 0 | 9700 | 6900 | 6787.9 | 3.2 |
| 2025-11-03 02:00 | 7060 | 123.3 | 10100 | 36.1 | 39.3 | 1 | 0 | 10100 | 7060 | 7122.2 | 3.2 |
| 2025-11-03 03:00 | 7270 | 123.1 | 10500 | 36.1 | 39.2 | 1 | 0 | 10500 | 7270 | 7456.5 | 3.1 |
| 2025-11-03 04:00 | 7170 | 126 | 10200 | 36.1 | 39.2 | 1 | 0 | 10200 | 7170 | 7205.78 | 3.1 |
| 2025-11-03 05:00 | 15820 | 124.9 | 20200 | 36.4 | 39.7 | 1 | 0 | 20200 | 15820 | 15563.3 | 3.3 |
| 2025-11-03 06:00 | 15000 | 124.6 | 19400 | 36.7 | 40.5 | 1 | 0 | 19400 | 15000 | 14894.7 | 3.8 |
| 2025-11-03 07:00 | 15250 | 124.3 | 19800 | 36.2 | 40.1 | 1 | 0 | 19800 | 15250 | 15229 | 3.9 |
| 2025-11-03 08:00 | 15610 | 124.6 | 20300 | 36.3 | 40.2 | 1 | 0 | 20300 | 15610 | 15646.9 | 3.9 |

… (8,703 more rows in the original file)

## HCI\_Technical\_Presentation.pptx

[Open the file](output/HCI_Technical_Presentation.pptx) · PowerPoint slides, 160 KB

**Slide 1**

Ten of your eleven flow points can carry a meter you can rely on. On the biogas we offer none, and we will show you why.

Flow Metering Upgrade, Phase 1. Our answer to HCI-URS-0417 Rev 2. Technical review, Winchester, KY.

Howards Creek Ingredients  \|  December 1, 2026

1

The problem  
Steam: FI-101 read zero in 1,851 of 8,699 firing hours last year.  
Broth: 7% gas by volume where FT-226 is tagged.  
Water, dextrose, ethanol and condensate: each defeats a magnetic meter in its own way.

What we recommend  
Ten tags metered with one transmitter family.  
Magnetic meters at two liquid tags; another principle at six, with the reason for each.  
Three tags moved to a better place in the line.

What we ask today  
Nine agreements, each with the name of the person who can give it.  
Eight open items, each with an owner.  
You keep the meter schedule and every calculation behind it.

*Speaker notes:* TIME: 1 minute<br>SAY<br>Good morning. You gave us eleven tags. We can put a meter you can rely on at ten of them. On the biogas we have nothing we would ask Theresa to sign for, so we make no offer there, and I will show the reason.<br>Most of what decides these meters is not in the instrument list. It is in your historian, your lab sheet and what Gary saw with Dylan on November 4 and 5. The steam meter reads zero for a fifth of the hours the boiler is firing. The broth is carrying gas where FT-226 is tagged.<br>We will go through the lines, say where a number holds and where it does not, and finish with nine things we ask you to agree today and eight that stay open. The meter schedule in front of you has every figure and the calculation behind it.<br>MOST LIKELY QUESTION<br>Harold: Are you going to tell me why this is not all magnetic meters?<br>ANSWER<br>Yes, on the third slide, line by line. Two of the eight liquid lines do get a magnetic meter.

---

**Slide 2**

Each of HCI's ten metered lines gets the principle its fluid allows; the biogas at FT-401 gets no offer

Howards Creek Ingredients  \|  December 1, 2026

2

Source: Rothbury FB-26; meter schedule, sheet Meter Schedule. FT-101 lowest flow (2,190 lb/h) is estimated from the B-1 gas meter. FT-502 volume is ±1.0% at all times.

| Tag | Service | Meter and size | Where it goes | Accuracy at lowest flow | At highest flow | Our answer |
|---|---|---|---|---|---|---|
| FT-101 | Plant steam main | Vortex, 6 in. | Boiler house, as tagged | Zero; ±2.00% from 2,420 | ±2.00% at 28,000 lb/h | Comply with condition |
| FT-112 | Condensate return | Clamp-on ultrasonic, 2 in. | Tagged run, on the pipe | ±1.00% at 45 gpm | ±1.00% at 45 gpm | Comply with condition |
| FT-205 | RO/EDI water to T-206 | Coriolis, 2 in. | EDI skid outlet, as tagged | ±0.38% at 12 gpm | ±0.10% at 70 gpm | Comply with condition |
| FT-210 | 95 DE liquid dextrose | Coriolis, 2 in. | P-210 riser, as tagged | ±0.42% at 8 gpm | ±0.10% at 40 gpm | Comply with condition |
| FT-214 | Recovered ethanol | Coriolis, 1-1/2 in., Div 1 | 2 ft from P-214, as tagged | ±0.25% at 10 gpm | ±0.10% at 45 gpm | Comply with condition |
| FT-220 | Sterile air to F-301/F-302 | Thermal mass, 4 in. | Moved: before CV-219 | ±1.67% at 150 scfm | ±1.11% at 900 scfm | Comply with condition |
| FT-226 | Broth harvest transfer | Magnetic, 4 in. | Moved: riser after P-226 | ±0.50% vol. at 60 gpm | ±0.50% vol. at 180 gpm | Exception |
| FT-305 | CIP supply header | Coriolis, 2 in. | CIP skid supply, as tagged | ±0.10% at 75 gpm | ±0.10% at 110 gpm | Comply |
| FT-401 | Digester biogas | None | None | No offer | No offer | No offer |
| FT-410 | Wastewater to City sewer | Magnetic, 4 in. + blowdown | Moved: LS-1 force main | ±0.50% at 14 gpm | ±0.50% at 234 gpm | Comply with condition |
| FT-502 | Chilled glycol, energy | Clamp-on, 8 in. + RTD pair | Supply header, on the pipe | ±5.4% energy at 1.9°F | ±1.8% energy at 6.9°F | Exception |

*Speaker notes:* TIME: 2 minutes<br>SAY<br>This is the whole answer on one page. The accuracy columns are at your own lowest and highest flow, not at a reference flow.<br>The last column is our answer on the measurement itself. One tag complies outright, FT-305. Seven comply with a condition, and I will state each one. Two are exceptions: the broth, where you asked for mass and we offer volume, and the glycol energy at light load. One is no offer.<br>There are also general requirements we depart from, such as line size and two-wire. Those are on the schedule against each tag and I will take them one at a time.<br>Three tags move: the sterile air, the broth and the sewer.<br>Note FT-101. The list gives a lowest flow of 6,000 pounds an hour. We believe the true figure is about 2,190. I will come to that.<br>MOST LIKELY QUESTION<br>Guadalupe: Your URS answer for FT-205 is a condition, but the accuracy passes. Why?<br>ANSWER<br>The accuracy passes at every flow. The condition is about use. FT-205 measures water going into T-206, and the URS says batch additions to the media tanks will be taken from it. They cannot be, because T-206 sits in between and also feeds CIP. I have a slide on it.

---

**Slide 3**

Two of HCI's eight liquid lines suit a magnetic meter; each of the other six has its own reason against one

Howards Creek Ingredients  \|  December 1, 2026

3

Source: Rothbury FB-26 page 2 (minimum 5 µS/cm); site walk SW-2611-03; supplier sheet PDS-D95-71; HCI-IL-0417 Rev C. Calculation: Calc Other Tags.

| Tag | What is in the line | Magnetic? | The reason | What we recommend |
|---|---|---|---|---|
| FT-226 | Broth, unfiltered | Yes | Reads broth volume in a full, pressurized 4 in. riser | Magnetic, hygienic |
| FT-410 | Wastewater, 2,800 µS/cm | Yes | Conductive, and the LS-1 force main is full whenever a pump runs | Magnetic, two meters |
| FT-112 | Condensate, 4 to 11 µS/cm | No | October log falls below the minimum of 5 µS/cm | Clamp-on ultrasonic |
| FT-205 | EDI water, 0.06 µS/cm | No | 79 times below the minimum; a magnetic meter reads nothing | Coriolis |
| FT-210 | Dextrose, 0.03% ash | No | HCI needs mass, this gives volume; 3 in. is ±1.9% at 8 gpm | Coriolis |
| FT-214 | Ethanol, 190 proof | No | Tag is in Division 1; RM40 has no Division 1 approval | Coriolis, Division 1 |
| FT-305 | CIP, five steps | No | Step 5 is T-206 purified water: a gap in QA's record | Coriolis |
| FT-502 | 35% glycol | No | Fluid would suit, but a spool means draining the loop (R-11) | Clamp-on ultrasonic |

We ask Harold to agree six liquid points without a magnetic meter (R-02).

*Speaker notes:* TIME: 2 minutes<br>SAY<br>Harold, you said that if we put something else on a liquid line, we should show why for that line. Here are all eight.<br>Two get a magnetic meter. On the broth it is the right choice, and I will say more. On the sewer it is the right choice once it is in the force main.<br>Condensate: the boiler chemical contractor logged 4 to 11 microsiemens in October. The magnetic meter needs at least 5. It would work some days.<br>EDI water reads 15.8 megohm on your own panel. That is 0.06 microsiemens, 79 times under the minimum.<br>Dextrose: you want mass. A magnetic meter gives volume, and at 8 gallons a minute in a 3-inch line it would be plus or minus 1.9 percent.<br>Ethanol: the tag is 2 feet from the pump seal, in Division 1, and the RM40 is not approved there.<br>CIP: four of the five steps would read. The fifth is T-206 water, and would not.<br>Glycol: the fluid would be fine. The problem is that you would have to cut the loop.<br>MOST LIKELY QUESTION<br>Harold: Are these other meters going to need nursing?<br>ANSWER<br>None of them has moving parts. The four Coriolis meters and both magnetic meters check their own sensor and electronics in place, without stopping flow. The clamp-ons need the pipe wall measured once at the start. The thermal probe is the one that has to go back to the factory for calibration.<br>IF PRESSED<br>Dextrose conductivity: the supplier sheet gives 0.03 percent ash but no conductivity, so we do not claim it is below 5. The case for FT-210 rests on mass and on low-flow accuracy.

---

**Slide 4**

Five meters are smaller than HCI's pipe; none is on a pump suction, and each stays inside HCI's loss limit

Howards Creek Ingredients  \|  December 1, 2026

4

Source: Rothbury FB-26 pages 3 and 4; meter schedule, sheets Calc Coriolis and Calc FT-101. Loss includes our allowance for square-edged reducers.

| Tag | HCI line | Meter | Why line size does not work | Loss at highest flow | HCI limit |
|---|---|---|---|---|---|
| FT-101 | 8 in. | 6 in. | 8 in. needs 209 in. of straight length; 182 in. is there. It also reads zero below 4,185 lb/h | 1.3 psi | 3 psi |
| FT-205 | 3 in. | 2 in. | 3 in. is ±1.0% at 12 gpm, against a limit of ±0.5% | 1.9 psi | 6 psi |
| FT-210 | 3 in. | 2 in. | 3 in. is ±1.1% at 8 gpm, against a limit of ±0.5% | 9.8 psi at 96°F | 15 psi |
| FT-214 | 2 in. | 1-1/2 in. | 2 in. is ±0.6% at 10 gpm, against a limit of ±0.5% | 2.0 psi | 7 psi |
| FT-305 | 2-1/2 in. | 2 in. | Rothbury has no 2-1/2 in. Coriolis; 3 in. would be larger than the line | 4.1 psi | 5 psi |

Harold's rule protects the pump suction, and so do we. Four of the five sit on a pump or skid discharge; FT-101 is on steam.  
FT-226 is the one tag that was on a suction. We move it to the discharge, at full 4 in. line size with no loss.  
We ask Harold to agree five meters below line size (R-05).

*Speaker notes:* TIME: 2 minutes<br>SAY<br>Harold, this is your line-size rule, and five of our meters break it. I know where the rule came from: a contractor put reducers on a pump suction. None of these five is on a suction. Four are on a pump or skid discharge and one is on steam.<br>In each case the line-size meter fails something you asked for. On steam an 8-inch meter needs 209 inches of straight pipe and there are 182. On water, dextrose and ethanol the line-size Coriolis misses half a percent at your lowest flow. On CIP, Rothbury has no two-and-a-half-inch size.<br>The right-hand columns are what it costs in pressure, reducers included, against your own limits. The tightest is CIP at 4.1 psi of 5.<br>And FT-226, which was tagged on a suction, moves to the discharge and stays at full 4-inch bore.<br>We ask you to agree these five.<br>MOST LIKELY QUESTION<br>Harold: How did you work out the reducer loss?<br>ANSWER<br>With standard loss coefficients for square-edged fittings, which is the pessimistic case. A normal tapered reducer loses less. The formulas are on the Calc Coriolis sheet. The meter loss itself is Rothbury's published formula. The end bore of the Coriolis is our assumption and is marked as one.<br>IF PRESSED<br>FT-205 in 1-1/2 in.: 4.8 psi in the meter and 6.3 with our reducer allowance, against 6. The 2 in. is 1.9 and is the same model as FT-210 and FT-305.

---

**Slide 5**

FT-101: a 6 in. vortex meter sees the low summer steam flow that today's meter records as zero

Howards Creek Ingredients  \|  December 1, 2026

5

Source: HCI historian, FI-101 and FQ-B1; site walk SW-2611-03; Rothbury FB-26 page 3; sheet Calc FT-101. Hours below 2,420 lb/h are estimated from B-1 gas.

(chart)

Why 6 in. vortex  
The list's 6,000 lb/h minimum is FE-101's cut-off. We estimate the boiler ran down to 2,190.  
6 in. reads ±2.0% of mass from 2,420 to 28,000 lb/h, and fits the run: 172 of 182 in.  
Lauren: lean on it when  
flow is above 2,420 lb/h. Below that it reads zero, about 35 hours last year.  
It does not  
measure each department's share. It settles the plant total only.

*Speaker notes:* TIME: 2 minutes<br>SAY<br>Lauren, this one is for you. The gray bars are hours in each month when the boiler was firing and FI-101 showed zero: 1,851 hours in the year, and more than 230 every month from May to September.<br>The reason is simple. The present meter is switched off below 4 percent of its signal, and that works out to 6,000 pounds an hour. Three quarters of those hours fall on a Saturday or Sunday. So the 6,000 in the instrument list is where the meter stops, not where the steam stops.<br>We used the boiler's gas meter to estimate what was there. The lowest was about 2,190 pounds an hour.<br>The 6-inch vortex reads down to 2,420. By the same estimate it would have read zero for about 35 hours last year. Above 2,420 it is plus or minus 2 percent of mass, corrected for density from its own temperature sensor.<br>One thing it will not do. It tells you what the plant used. It does not tell you what each department used. The split still needs a basis all three accept, and that is on the open list.<br>MOST LIKELY QUESTION<br>Lauren: Can I use this number in July?<br>ANSWER<br>Yes. In July last year about 12 of 712 firing hours would have been below what it reads. For those hours use the boiler gas figure and mark them as estimated.<br>IF PRESSED<br>The ±2.0% equals the Class B limit, with no margin. It is for saturated steam with the full straight run: 172 of 182 inches. A 4-inch meter would read lower, but at 28,000 lb/h it exceeds the 250 ft/s limit and your 3 psi. The gas estimate is an extrapolation below 6,000 lb/h; see Appendix 5.

---

**Slide 6**

FT-205 and FT-305: T-206 purified water is also the final CIP rinse, and a Coriolis meter reads it in both places

Howards Creek Ingredients  \|  December 1, 2026

6

Source: Site walk SW-2611-03 (EDI 15.8 MΩ·cm, CIP recipe); HCI-IL-0417 Rev C; Rothbury FB-26 page 4; sheet Calc Coriolis.

EDI skid

FT-205

T-206  
8,000 gal

Media tanks

No meter here today

CIP skid

FT-305

To header

FT-205: RC90H, 2 in., EDI outlet  
±0.38% at 12 gpm, ±0.10% at 70 gpm. Class A asks ±0.5%.  
Reads water going INTO T-206. Good for the water balance.  
Batch addition cannot come from it: T-206 also feeds CIP. That needs a meter on the outlet to media prep.

FT-305: RC90H, 2 in., CIP supply  
±0.10% at 75 gpm and at 110 gpm, in all five steps. No gap in the final rinse.  
5 ft/s in the 2-1/2 in. tube is 68.8 gpm. The final rinse, 75 gpm, runs at 5.5 ft/s.  
Density on the same meter helps QA tell caustic from water.

*Speaker notes:* TIME: 2 minutes<br>SAY<br>These two tags share the same water. The EDI skid fills T-206. T-206 feeds media prep, and it also supplies step 5 of CIP, the final rinse.<br>A magnetic meter cannot see that water. The Coriolis does not care about conductivity.<br>Guadalupe, FT-205 is inside half a percent from 12 to 70 gallons a minute. It is right for the water balance. But it cannot give you the batch addition to the media tanks. It sees water going into T-206, not water coming out. For that you need a meter on the outlet to media prep. There is no tag for it and no flow data, so we list it as open and have not guessed.<br>FT-305 gives QA a record through all five steps. Five feet a second in your supply tube is 68.8 gallons a minute. Your slowest step is 75, which is 5.5 feet a second. So there is room, but not much, and the meter can alarm on it.<br>MOST LIKELY QUESTION<br>Guadalupe: Will the same model we use on FT-205 do for the new outlet point?<br>ANSWER<br>Quite possibly, but I do not want to say yes without a flow range, a line size and a location. Give us those and we will size it the same way as the others.<br>IF PRESSED<br>Both tags and FT-210 use the same model, RC90H-200-T-00-D. FT-305 loss is 4.1 psi of 5 at 110 gpm.

---

**Slide 7**

FT-210 and FT-214: cold syrup and near-boiling ethanol each leave only one Coriolis size that works

Howards Creek Ingredients  \|  December 1, 2026

7

Source: Rothbury FB-26 page 4; supplier sheet PDS-D95-71; site walk SW-2611-03; sheet Calc Coriolis. Ethanol vapor pressure is our calculation (12.4 psia at 165°F).

(chart)

FT-214: ethanol at 165°F and 6 psig, 45 gpm

|   | 1 in. | 1-1/2 in. | 2 in. |
|---|---|---|---|
| Accuracy at 10 gpm (limit ±0.5%) | ±0.10% | ±0.25% | ±0.59% |
| Loss with reducers (limit 7 psi) | 10.3 psi | 2.0 psi | 0.6 psi |
| Margin above vapor pressure | none | 5.8 psi | 7.2 psi |
| Margin needed, 3 x meter loss | 20.6 psi | 5.0 psi | 1.7 psi |
| Works? | No: flashes | Yes | No: accuracy |

±0.42% of mass at 8 gpm, ±0.10% at 40. 3 in. is ±1.1% at 8 gpm.  
Condition: 90°F or warmer at 40 gpm, or start at 25 gpm or less, until the heat trace is repaired.

Approved for Division 1, so it stays where it is tagged. Density gives a strength trend, not an assay.  
Condition: hold 6 psig or more and 165°F or less at 45 gpm. At 6 psig the margin is gone near 168°F.

*Speaker notes:* TIME: 2 minutes<br>SAY<br>Two lines where only one size works.<br>Dextrose, on the left. Gary measured 96 degrees at the meter at ten to six in the morning with the pump already at 40 gallons a minute. At 96 the syrup is nearly four times as thick as at 130. A one-and-a-half-inch meter would lose 37 psi. The 2-inch loses 9.8 against your 15. The 3-inch loses almost nothing but misses half a percent at 8 gallons a minute.<br>The condition: 90 degrees or warmer at full speed. After a cold weekend, start the pump at 25 gallons a minute or less. When the heat trace is fixed, the condition goes away.<br>Ethanol, on the right. It comes straight off the condenser at 165 degrees, close to boiling. If it flashes in the meter, the reading is lost. The 1-inch makes it flash. The 2-inch misses half a percent at 10 gallons a minute. The one-and-a-half-inch passes both, with 5.8 psi of margin where it needs 5.0.<br>That is a narrow pass. The line has to hold 6 psig and 165 degrees.<br>MOST LIKELY QUESTION<br>Guadalupe: What happens if the condenser runs warm and we see 170 degrees?<br>ANSWER<br>At 6 psig and full flow the margin runs out near 168 degrees. Above that the accuracy is not specified. At lower flow or higher pressure there is more room. We suggest an alarm on temperature and low pressure at that point.<br>IF PRESSED<br>Vapor pressure is our calculation from the published Antoine constants for ethanol, plus 1 percent for 190 proof. Please check it against your own column data. Below 80°F the supplier gives no syrup viscosity, so we make no statement there.

---

**Slide 8**

FT-226: we offer ±0.5% on broth volume, not on mass, because gas stays in the broth even after P-226

Howards Creek Ingredients  \|  December 1, 2026

8

Source: HCI QC lab, 18 batches, July to October 2026; site walk SW-2611-03; Rothbury FB-26 pages 2 and 4; sheet Calc FT-226. Gas scaled to line pressure by Boyle's law.

(chart)

At the discharge all 18 batches run 2.1 to 3.5% gas. None is below 2%, so we cannot put a Coriolis mass figure in front of you.

What we recommend  
RM40H magnetic, 4 in., in the vertical riser after P-226. Full bore, no reducers, 3-A.  
±0.5% of volume, gas included, at 60 and at 180 gpm. Rothbury to confirm it in writing with gas present (item H).  
Guadalupe: how far to trust the mass  
Volume x bench SG reads 2.8% high on average here, and 7.6% at the tagged spot. Correct for it.  
With one average correction we estimate ±1.3% on mass. That is our arithmetic, not a Rothbury figure.  
The way toward ±0.5%  
Let the broth stand before transfer. If the cup SG reaches 0.99 on every batch, a 3 in. Coriolis comes inside its data sheet.

*Speaker notes:* TIME: 3 minutes<br>SAY<br>Guadalupe, this is the one you care about, and it is the one where we cannot give you what you asked for.<br>Your lab weighs a cup straight from the sample valve and then weighs the same broth after it has stood two hours. The difference is gas: 8.5 percent by volume on average. At the tagged spot, at 3 psig, it is still 7.1 percent. After P-226, at 32 psig, it is squeezed to 2.8. But a Coriolis is only specified up to 2 percent, and not one of your 18 batches gets there.<br>So we recommend a 4-inch magnetic meter after the pump. It gives half a percent on volume, gas included, and it keeps reading.<br>For mass you multiply by the bench gravity and take off the gas. If you skip the gas, you will read about 2.8 percent high here. At the tagged spot it would be 7.6. With one average correction we estimate plus or minus 1.3 percent on mass. That is our arithmetic, not a Rothbury number, and I would not want it quoted as one.<br>There may be a way to half a percent. You transfer as soon as the air is off. If the broth stands first and the cup comes up to 0.99 on every batch, a 3-inch Coriolis is back inside its data sheet. That is a trial only you can judge.<br>MOST LIKELY QUESTION<br>Guadalupe: Is this gas where my missing 3 percent goes?<br>ANSWER<br>I cannot tell you that. I can tell you that a volume reading times bench gravity, with no gas correction, overstates mass by an amount in that range. It is worth checking how T-230 mass is worked out today.<br>IF PRESSED<br>The data sheet sets no gas limit for the magnetic meter. Open item H is Rothbury's written confirmation of the volume figure with 2 to 3.5 percent gas. Check its status before the meeting. The gas correction needs the cup SG, the bench SG and the pressure at the meter. The lab already takes both SGs. The ±1.3% does not include bench SG error. Gas may escape before the cup is weighed, so the true figure could be higher.

---

**Slide 9**

FT-112 and FT-502: two clamp-on meters; the glycol energy figure weakens when supply and return are close

Howards Creek Ingredients  \|  December 1, 2026

9

Source: HCI historian TI-501 and TI-502, 8,745 hours; Rothbury FB-26 page 5; sheet Calc FT-502. Flow and temperature errors combined as root-sum-square.

(chart)

Amber: energy error above ±3.0%, 28% of hours.  Teal: within ±3.0%, 72% of hours.

FT-502: glycol, RU20 with matched RTDs  
Nothing is cut or drained. The RTDs use the two spare thermowells.  
Lauren: each month's total is ±2.4 to ±3.0%, weakest in winter. A single hour at 2.5°F is ±4.1%.  
It gives the plant total, not each department's share.  
R-04 is an exception: the loop was built for 10°F and runs at 4.0°F.  
FT-112: condensate, RU20  
±1.0% at 45 gpm, the only flow P-112 gives. Class B asks ±2.0%.  
Needs 29.1 of the 34 in. straight run. We measure the pipe wall at both tags first.

*Speaker notes:* TIME: 2 minutes<br>SAY<br>Two clamp-on meters. Nothing is cut and nothing is drained.<br>Lauren, the glycol. The energy figure is flow times the temperature difference between supply and return. The flow is constant and we have it to 1 percent. The weak part is the temperature. The loop was designed for a 10 degree difference. Last year it averaged 4. The matched sensor pair is good to a tenth of a degree, and a tenth of a degree out of 4 is already 2.5 percent.<br>So: when the difference is 3.6 degrees or more, the reading is within 3 percent. That was 72 percent of the hours last year. Below that it is not. At the lowest hour we found, 1.9 degrees, it is 5.4.<br>For a month's total, it is 2.4 percent in July and 3.0 in December and January. So lean on summer more than winter. And as with steam, it is the plant total and not the split.<br>The condensate is simpler. One flow, 45 gallons a minute, plus or minus 1 percent.<br>MOST LIKELY QUESTION<br>Lauren: If two departments argue over 2 percent in January, does this settle it?<br>ANSWER<br>No. In January the total itself is good to about 3 percent, so a 2 percent argument is inside the error. In July you are at about 2.4.<br>IF PRESSED<br>These figures combine the two errors as root-sum-square, which assumes they are independent. If both were at their limits in the same direction, you would need 5.0°F, and only 10 percent of hours had that. Appendix 6 has both. Gary and Dylan ice-bathed TI-501 and TI-502 and they agreed within 0.1°F, so the historian difference is trustworthy.

---

**Slide 10**

The thermal meter suits the sterile air once it is moved before CV-219; on the biogas no Rothbury meter holds ±2%

Howards Creek Ingredients  \|  December 1, 2026

10

Source: Site walk SW-2611-03; HCI digester gas samples DG-018 to DG-042; Rothbury FB-26 pages 3 and 5; sheet Calc Other Tags.

FT-220: sterile air, RT30 thermal

FT-220

CV-219

FLT-221

SIP steam, 273°F

tagged

48 in. straight, no steam

to F-301/302

SIP steam reaches the tagged spot before every batch. The sensor limit is 250°F.  
±1.67% at 150 scfm, ±1.11% at 900. Class B asks ±2.0%.  
Fits with a conditioner plate: 34 of 48 in., loss 0.12 of 0.5 psi.  
Condition: CV-219 must hold against SIP steam. It reads total air; it cannot split F-301 from F-302.

FT-401: biogas, no offer

| Meter | What stops it at FT-401 |
|---|---|
| Thermal | Needs clean, dry gas. This gas is saturated, with water running down the pipe. |
| Thermal, gas dried | Methane moved from 54.6 to 68.3%. That alone shifts the reading -4.2 to +4.0%. |
| Vortex, 4 in. | Reads zero below 23.7 ft/s. At 110 scfm the gas moves at 22.5 ft/s. |
| Vortex, 3 in. | Loses 0.63 in. WC against a limit of 0.5, and reads zero at 25 scfm. |
| Other types | For liquids or dense gas only. |

Theresa: keep the loading estimate the state accepts. We will not put your signature under a ±2% we cannot support.

*Speaker notes:* TIME: 2 minutes<br>SAY<br>The same thermal meter, right on one line and wrong on the other.<br>On the sterile air, the tagged spot is after the filter, and you steam that section at about 273 degrees before every batch. The sensor is limited to 250. Move it upstream of check valve CV-219 and it never sees steam. There are 48 inches of straight pipe. With a conditioner plate we need 34. It is 1.67 percent at 150 scfm and 1.11 at 900. It depends on CV-219 holding, so we ask for proof of that. And it reads the total to both fermenters.<br>Theresa, the biogas. The thermal meter needs clean dry gas. Gary drained a quart of water from the drip leg and saw it running down the pipe. Even if you dried it, the methane moved from 54.6 to 68.3 percent in 25 weeks, and that alone moves the reading by 4 percent either way. The vortex cannot see gas this slow. A smaller one loses more pressure than your digester can spare.<br>So we make no offer. Please keep your present estimate.<br>MOST LIKELY QUESTION<br>Theresa: What would it take to measure it?<br>ANSWER<br>Dry gas, a steady or continuously measured methane figure, and a pressure loss under half an inch of water. Nothing in the Rothbury book does that on this line. I would sooner tell you so today than have you find it in an audit.<br>IF PRESSED<br>Boiler firing on biogas is planned for 2027. If a gas knock-out and dryer are part of that project, the question can be asked again with new gas data. Today's answer does not depend on it.

---

**Slide 11**

FT-410: the sewer figure is whole only if the LS-1 force main and the cooling tower blowdown are both metered

Howards Creek Ingredients  \|  December 1, 2026

11

Source: Site walk SW-2611-03 (LS-1 rate and run time, CT-BD-1 readings 11/4 and 11/5); Rothbury FB-26 page 2; sheet Calc Other Tags. One day of readings.

LS-1  
wet well

FT-410

4 in. riser, 220 gpm, full when LS-1 runs

Cooling tower

FT-410B

replaces turbine CT-BD-1, 14 gpm average

MH-3, City

Tagged port: 8 in. pipe, 3 in. of water. A magnetic meter needs it full.

What we recommend  
FT-410: RM40, 4 in., on the force main. ±0.5% at 220 gpm.  
FT-410B: a second RM40 on the blowdown. Add the two in the control system: 14 to 234 gpm, ±0.5% against ±2.0%.

Why both  
The force main alone misses about 22% of the discharge: 20,160 of 91,440 gal that day.  
Condition: FT-410B size stays provisional until we have its line size, material and flow range.

*Speaker notes:* TIME: 1.5 minutes<br>SAY<br>Theresa, you said the sewer figure has to be everything that reaches MH-3. At the sample port the pipe has 3 inches of water in it, so no magnetic meter will work there. The lift station riser is full whenever a pump runs, so FT-410 goes there.<br>But that is not everything. The cooling tower blowdown joins downstream. On the day of the visit it was 20,160 gallons, 22 percent of the total, through a turbine with no calibration sticker. So we propose a second small magnetic meter in its place, and the control system adds the two.<br>The 220 from the pumps and 14 from the tower add up to the 234 in your list.<br>The second meter's size is provisional. We have not measured that line.<br>MOST LIKELY QUESTION<br>Theresa: Can we keep the turbine that is there?<br>ANSWER<br>Only if it is proven. For the total to stay within 2 percent, the turbine could be off by no more than about 7 percent. Nobody knows today whether it is. I would not sign on it.<br>IF PRESSED<br>Also ask whether any other drain enters the 8 in. line before MH-3. We saw none on the site walk, but HCI's drawings should confirm it. Dylan: please confirm the wet well area is not classified. If it is, the Division 2 version exists.

---

**Slide 12**

For Dylan: one menu to learn, one electronics module to stock, and a 24 V DC power pair to pull to nine tags

Howards Creek Ingredients  \|  December 1, 2026

12

Source: Rothbury FB-26 page 1; site walk SW-2611-03 (PS-2, MP-4); sheet Calc Run and Power. FT-101 loop counted at 20 mA.

| Meter | Tags | What to wire | Power, each | Check without removing it (R-13) |
|---|---|---|---|---|
| Vortex RV70 | FT-101 | Two-wire loop | On the loop | Electronics only |
| Coriolis RC90H | FT-205, 210, 214, 305 | Signal pair + 24 V DC pair | 12 W | Full: sensor and electronics, report stored |
| Magnetic RM40, RM40H | FT-226, FT-410 | Signal pair + 24 V DC pair | 15 W | Full: sensor and electronics, report stored |
| Magnetic RM40 | FT-410B | Signal pair + 120 V AC | 15 W | Full: sensor and electronics, report stored |
| Clamp-on RU20 | FT-112, FT-502 | Signal pair + 24 V DC pair | 8 W | Signal diagnostics only |
| Thermal RT30 | FT-220 | Signal pair + 24 V DC pair | 10 W | Zero-flow check; factory for calibration |

Learn  
One RX2 transmitter, one set of menus, one software package, Rothbury Link.

Stock  
One electronics module and one display fit all. Only the front-end card differs, one kind per principle.

Wire  
PS-2 goes to 7.5 A of 10, 74.5%. With FT-410B on it too, 80.8%, past your 80%. So FT-410B is on 120 V AC. All 11 free inputs are used.

*Speaker notes:* TIME: 1.5 minutes<br>SAY<br>Dylan, you asked what to learn, stock and wire.<br>Learn: one transmitter on all of them, the same menus and the same software.<br>Stock: one electronics module and one display fit every meter. The front-end card is different for each principle.<br>Wire: here is the part you asked to hear before pulling cable. Only the steam meter is two-wire. The other nine tags need a 24-volt power pair as well as the signal pair.<br>We checked PS-2. It goes to 7.5 amps of 10, so 74.5 percent, under your 80. If the blowdown meter went on it too, it would be 80.8. That is why FT-410B is on 120 volts. It also takes the last of your eleven free inputs.<br>In-place checking is complete at six tags and limited at four. They are marked in red.<br>MOST LIKELY QUESTION<br>Dylan: What about inrush when PS-2 comes up?<br>ANSWER<br>Rothbury publishes steady consumption, not start-up current. I will ask for it. The figures here are steady load only.<br>IF PRESSED<br>This is R-10 and R-13. Both are exceptions. FT-401 uses no input, so FT-410B takes its place in the count.

---

**Slide 13**

We ask for nine agreements before we leave; Harold can give most of them, and the users of the numbers the rest

Howards Creek Ingredients  \|  December 1, 2026

13

Source: HCI-URS-0417 Rev 2, section 4. The same list is in the meter schedule, sheet Agree and Settle, with room for initials.

| No. | We ask HCI to agree that | URS | Who can agree | Agreed |
|---|---|---|---|---|
| 1 | Six liquid points use a meter that is not magnetic: FT-112, 205, 210, 214, 305, 502 | R-02 | Harold |   |
| 2 | Five meters are smaller than the line, none on a pump suction: FT-101, 205, 210, 214, 305 | R-05 | Harold |   |
| 3 | Only FT-101 is two-wire; nine tags get a 24 V DC supply pair, FT-410B gets 120 V AC | R-10 | Harold, Dylan |   |
| 4 | Three tags move: FT-220 before CV-219, FT-226 after P-226, FT-410 to the LS-1 force main | R-07 | Harold |   |
| 5 | Full in-place verification at six tags; limited at FT-101, 112, 220 and 502 | R-13 | Harold, Dylan |   |
| 6 | FT-101 reads zero below 2,420 lb/h, about 35 hours in the year | R-03 | Lauren |   |
| 7 | FT-502 energy is within ±3.0% only at 3.6°F difference or more | R-04 | Lauren |   |
| 8 | FT-226 gives ±0.5% on volume; ±0.5% on broth mass is not offered | R-03 | Guadalupe |   |
| 9 | FT-401 gets no meter in Phase 1 and the present estimate stays | R-01, R-03 | Harold, Theresa |   |

*Speaker notes:* TIME: 5 minutes, with the group<br>SAY<br>Harold, you said you need to write down what we agree on the spot. Here it is, and the same list is in the schedule with room for initials.<br>One to three are yours under section 4 of the URS: the six meters that are not magnetic, the five that are below line size, and four-wire power. Four is the three new locations. Five is the limited in-place checking.<br>Six and seven are Lauren's, because she uses the numbers. Eight is Guadalupe's. Nine is Theresa's and yours.<br>May I take them in order? Harold, number one.<br>(Stop after each. Write down yes, no, or yes with a change. If one is not agreed, move it to the next slide and go on.)<br>MOST LIKELY QUESTION<br>Harold: If I agree number two, am I agreeing to any reducer anywhere?<br>ANSWER<br>No. Only to these five meters at these five places, at the sizes shown. Any other reducer comes back to you.

---

**Slide 14**

Eight HCI items stay open; we ask for a date against each one now, so that none is left to find out later

Howards Creek Ingredients  \|  December 1, 2026

14

Source: Meter schedule, sheet Agree and Settle. Dates are for HCI and Tates Creek to fill in at the meeting.

|   | Open item | What is needed to close it | Who | Date |
|---|---|---|---|---|
| A | FT-226: broth gas before transfer | Stand trial: cup SG every 15 minutes after air-off. At 0.99 or higher on every batch, mass at ±0.5% can be looked at again | Guadalupe |   |
| B | FT-205: batch addition of water | Where a meter can go on the T-206 outlet to media prep, and its flow range | Guadalupe |   |
| C | FT-210: cold starts | Heat trace repair, and syrup temperature at the meter after a weekend | Harold |   |
| D | FT-410B: blowdown meter | Blowdown line size, material and flow range; any other stream into the 8 in. line | Theresa, Tates Creek |   |
| E | FT-410: area at LS-1 | Written confirmation that the wet well area is not classified | Dylan |   |
| F | FT-220: aeration control | Whether both fermenters run on this header at once; proof that CV-219 holds during SIP | Guadalupe |   |
| G | FT-101 and FT-502: the split | How each plant total is divided between departments; neither meter measures a share | Lauren, Harold |   |
| H | Drawings and Rothbury confirmations | RC90H lengths, RU20 footprint, RC90H with Div 1 approval, RM40H volume figure with gas in the broth | Tates Creek |   |

*Speaker notes:* TIME: 2 minutes, with the group<br>SAY<br>These are the eight we cannot close today. Each has a name. What I would like from you is a date beside each, and I will write it in.<br>The three that matter most to the selection: the broth stand trial, the blowdown line data, and the T-206 outlet.<br>Item H is ours. We owe you certified drawings and written confirmation from Rothbury on four points before anyone cuts pipe.<br>Thank you. We will take your questions.<br>MOST LIKELY QUESTION<br>Harold: Which of these could change what you recommended today?<br>ANSWER<br>A, D and E. A could change the broth meter from magnetic to Coriolis. D sets the size of FT-410B. E could change the approval on FT-410. The others set conditions or add a point; they do not change a meter.

---

**Slide 15**

Appendix 1. HCI's R-01 to R-14: four comply, three with a condition, seven exceptions, all stated here

Howards Creek Ingredients  \|  December 1, 2026

15

Source: HCI-URS-0417 Rev 2, section 3; meter schedule, sheet URS Answers.

| No. | Requirement | Our answer | Statement (full text on the sheet) |
|---|---|---|---|
| R-01 | One supplier, one family | Exception | Ten of eleven points, all on the RX2 transmitter. FT-401 is not offered. |
| R-02 | Magnetic at liquid points | Exception | Magnetic at FT-226 and FT-410. Another principle at FT-112, 205, 210, 214, 305 and 502, with a reason for each. |
| R-03 | Installed accuracy by class | Exception | Met at nine tags, five with a condition. FT-226: ±0.5% on volume, not on mass. FT-401: no offer. |
| R-04 | FT-101 density, FT-502 ±3.0% | Exception | FT-101 complies. FT-502 is within ±3.0% at 3.6°F difference or more, 72% of hours last year. |
| R-05 | Line size, no reducers | Exception | FT-101, 205, 210, 214 and 305 are below line size. None is on a pump suction. Loss is inside HCI's limit at each. |
| R-06 | Loss limit, start of shift too | Comply with condition | Met at every tag offered. FT-210: 90°F or warmer at 40 gpm, or start at 25 gpm or less. |
| R-07 | Straight run | Comply with condition | Met at each location offered; FT-220, FT-226 and FT-410 are moved. FT-112 fit and FT-410B run to be confirmed. |
| R-08 | 316L hygienic, 3-A | Comply | RC90H and RM40H carry 3-A 28-06, 316L, cleanable in place. FT-220 uses the 316L tri-clamp tee. |
| R-09 | Area approval | Comply with condition | FT-214: Class I Div 1 Groups C and D. Others: ordinary locations. HCI to confirm the LS-1 wet well is not classified. |
| R-10 | Two-wire, 24 V DC, HART | Exception | All have 4-20 mA with HART. Only FT-101 is two-wire. Nine tags need a 24 V DC pair; FT-410B is on 120 V AC. |
| R-11 | Glycol loop stays in service | Comply | Clamp-on, with RTDs in the two spare thermowells. No cut, no drain, no hot tap. |
| R-12 | NIST certificate | Comply | Supplied for all eight tags with a wetted or inserted sensor, and for FT-410B. The two clamp-on tags have none. |
| R-13 | In-place verification | Exception | Full at FT-205, 210, 214, 226, 305, 410. Limited at FT-101 (electronics), FT-112 and 502 (signal), FT-220 (zero flow). |
| R-14 | NEMA 4X, washdown | Comply | RX2 is NEMA 4X / IP67. 316L enclosure in the Fermentation and Media Prep washdown areas. |

*Speaker notes:* TIME: Appendix. Use only if asked<br>SAY<br>This is our answer to every numbered requirement in your own four terms. Four comply, three comply with a condition, seven are exceptions. Nothing is held back for later.<br>MOST LIKELY QUESTION<br>Harold: Seven exceptions is a lot. Which one matters most?<br>ANSWER<br>R-03 on the broth. The others change how a meter is installed or wired. That one changes what Guadalupe can do with the number.

---

**Slide 16**

Appendix 2. Where each accuracy figure for HCI's lowest and highest flow comes from

Howards Creek Ingredients  \|  December 1, 2026

16

Source: Rothbury FB-26, pages as shown; HCI-IL-0417 Rev C; sheets Calc Coriolis, Calc FT-101, Calc FT-226, Calc FT-502, Calc Other Tags.

| Tag | Lowest flow | Highest flow | Rothbury rule | FB-26 | At lowest | At highest | URS limit |
|---|---|---|---|---|---|---|---|
| FT-101 | 2,190 lb/h (est.) | 28,000 lb/h | ±2.0% mass with MV; zero below √(36/density) = 10.8 ft/s, 2,420 lb/h | p. 3 | Zero | ±2.00% | ±2.0% |
| FT-112 | 45 gpm | 45 gpm | ±1.0% at 1 ft/s and above with PV; runs at 4.89 ft/s | p. 5 | ±1.00% | ±1.00% | ±2.0% |
| FT-205 | 12 gpm, 100 lb/min | 70 gpm | Larger of ±0.10% and 0.38 lb/min ÷ mass flow | p. 4 | ±0.38% | ±0.10% | ±0.5% |
| FT-210 | 8 gpm, 90 lb/min | 40 gpm | Larger of ±0.10% and 0.38 lb/min ÷ mass flow | p. 4 | ±0.42% | ±0.10% | ±0.5% |
| FT-214 | 10 gpm, 64 lb/min | 45 gpm | Larger of ±0.10% and 0.16 lb/min ÷ mass flow | p. 4 | ±0.25% | ±0.10% | ±0.5% |
| FT-220 | 150 scfm | 900 scfm | ±(1.0% of rate + 0.1% of 1,000 scfm full scale) | p. 5 | ±1.67% | ±1.11% | ±2.0% |
| FT-226 | 60 gpm | 180 gpm | ±0.5% at 1.5 ft/s and above; runs at 1.67 and 5.00 ft/s. Volume with gas | p. 2 | ±0.50% | ±0.50% | ±0.5% mass |

… (the rest is in the original file)

## Note\_to\_Lisa\_Webb.docx

[Open the file](output/Note_to_Lisa_Webb.docx) · Word document, 63 KB

(picture)

**To:** Lisa Webb **Date:** November 20, 2026 **Subject:** Howards Creek, December 1: selection and what to expect. Internal, not for HCI.

None of Rothbury's eleven lines goes forward unchanged. Debra worked without the site walk or the historian and checked flow range only. Six tags change principle, two change size, two keep the meter but move, and the biogas gets no offer. Please do not lead with "mags on every liquid": it fails at six of the eight.

##### What I chose differently, and why

| **Tag**         | **Rothbury**     | **Mine**             | **Why**                                                                                                          |
|-----------------|------------------|----------------------|------------------------------------------------------------------------------------------------------------------|
| **FT-101**      | RV70 8 in.       | RV70 6 in.           | 8 in. reads zero below 4,185 lb/h and needs 209 in. of run; there are 182. 6 in. reads from 2,420.               |
| **FT-112**      | RM40 2 in.       | RU20 clamp-on        | Condensate is 4 to 11 µS/cm; the mag needs 5.                                                                    |
| **FT-205, 305** | RM40H            | RC90H 2 in.          | T-206 water is 0.06 µS/cm. A mag reads nothing at FT-205 or in the final CIP rinse.                              |
| **FT-210**      | RM40H 3 in.      | RC90H 2 in.          | HCI needs mass. The mag is ±1.9% at 8 gpm. 2 in. is the only size that passes cold start and low flow.           |
| **FT-214**      | RM40 2 in.       | RC90H 1-1/2 in., D1  | The tag is in Division 1; RM40 has no Division 1 approval.                                                       |
| **FT-220**      | RT30 as tagged   | RT30 before CV-219   | SIP steam is about 273°F at the tag; the sensor limit is 250°F.                                                  |
| **FT-226**      | RM40H at suction | RM40H at discharge   | 7.1% gas at the suction, 2.8% after the pump. Still over the 2% Coriolis limit, so volume only, no mass promise. |
| **FT-401**      | RT30 at ±1%      | No offer             | Wet gas; methane swings 54.6 to 68.3%, which alone moves the reading about 4% either way.                        |
| **FT-410**      | RM40 8 in.       | RM40 4 in. + FT-410B | The gravity line is part full. LS-1 alone misses the tower blowdown, 22% of the total.                           |
| **FT-502**      | RM40 8 in.       | RU20 + matched RTDs  | The loop cannot be drained, and R-04 asks for energy.                                                            |

##### What to be ready for in the room

- **Guadalupe, broth.** She asked for ±0.5% on mass and will not get it. Our ±1.3% is our own estimate; do not let it become a promise. The stand trial is the way forward. She also prepared the list, so be gentle on two points: the 6,000 lb/h steam minimum is the old meter's cut-off, and FT-205 cannot give batch addition.

- **Lauren, the split.** FT-101 and FT-502 give plant totals, not department shares. Glycol is within ±3.0% for 72% of hours, and only with root-sum-square. If both errors add, it is 10% of hours. If she or Guadalupe asks, say so at once.

- **Theresa, biogas.** Hold at no offer, even if someone says other plants run RT30s on digesters.

- **Harold, seven exceptions.** We state every one. He can agree R-02, R-05 and R-10 on the spot; R-03 and R-04 belong to the users.

- **Dylan, wiring.** Nine tags are four-wire. PS-2 ends at 74.5% of rating. Rothbury's list would have put it near 90%.

- **Thin margins.** FT-101 is ±2.0% against a ±2.0% limit. FT-214 has 5.8 psi of margin where it needs 5.0. FT-112 has 4.9 in. of run to spare.

- **The arithmetic.** Three inputs are ours, not Rothbury's, and are labeled so: reducer losses (square-edged, pessimistic), ethanol vapor pressure, and low steam flow estimated from the B-1 gas meter. Guadalupe will go to those first.

##### What I need from you before December 1

- **Debra, in writing:** RC90H lengths; RC90H with D1; RU20 transducer footprint; RM40H volume accuracy with 2 to 3.5% gas (FB-26 is silent). If she cannot confirm the last, the FT-226 slide changes.

- **Anna:** the offer covers ten tags but eleven meters, with FT-410B provisional, and nothing for FT-401. A T-206 outlet meter may follow.
