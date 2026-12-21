# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AME\_ES-DER-07\_Rev4.pdf

[Open the file](inputs/AME_ES-DER-07_Rev4.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Adirondack & Mohawk Electric Corporation   ES-DER-07 Rev 4
Page 1
Adirondack & Mohawk Electric Corporation
Engineering Standard ES-DER-07, Revision 4
Technical requirements for distributed energy resources from 50 kW to 5 MW on the distribution system. Effective
1 January 2025. Replaces Revision 3 (2021).
1. Application
1.1 This standard applies to every inverter-based facility that receives a new or amended interconnection
agreement on or after the effective date.
1.2 Replacement of an inverter at an existing facility brings that inverter, and the facility's interface protection,
under this standard. Replacement of modules only, with no increase in ac rating, does not.
2. Distribution system
2.1 The 13.2 kV system is three-phase, four-wire, multi-grounded wye. Line-to-ground load and single-phase
laterals are present on all feeders. Surge arresters and customer equipment are applied on the basis that the
system remains effectively grounded.
3. Certified equipment and performance
3.1 Inverters shall be listed to UL 1741 Supplement SB and shall conform to IEEE 1547-2018 as amended by
IEEE 1547a-2020.
3.2 Performance categories are Category B for normal operation and Category III for abnormal operation. The
default trip settings, ride-through and frequency-droop parameters of the standard apply unless the Company's
acceptance letter states a site-specific value.
3.3 The voltage-reactive power function shall be enabled with the default Category B characteristic. Constant
power factor at unity is not accepted as the normal operating mode.
3.4 Enter-service criteria and delay shall be the default values of the standard.
4. Facility interface protection
4.1 Facilities above 500 kW shall have a recloser or breaker with a utility-grade multifunction relay at the point of
common coupling.
4.2 The relay's voltage and frequency elements shall be coordinated with the required performance of the facility.
The customer shall submit a settings file and a time-voltage and time-frequency plot for acceptance.
4.3 Phase and ground overcurrent elements shall coordinate with the Company's upstream device.
5. Interconnection transformer and system grounding
5.1 A facility above 500 kW connected at 13.2 kV shall present an effectively grounded source to the Company's
system and shall remain so whenever it is connected.
5.2 Arrangements that have been accepted are:
Arrangement
Conditions
(a) Grounded-wye primary, delta secondary
Neutral reactor sized so that the facility's ground-fault contribution does not
desensitize the Company's ground relays; sizing calculation submitted
(b) Other step-up winding with a separate
grounding bank on the 13.2 kV side
Grounding bank interlocked so that the facility trips when the bank is out of
service
(c) Grounded-wye primary, grounded-wye
secondary
Only with inverters that are approved by their manufacturer for a grounded
secondary and are shown to be an adequate ground source
5.3 A delta or ungrounded-wye primary without a grounding bank is not accepted.

--- page 2 of 2 ---
Adirondack & Mohawk Electric Corporation   ES-DER-07 Rev 4
Page 2
6. Monitoring and control
6.1 Facilities of 1 MW ac and above shall provide a remote terminal unit with DNP3 communication to the
Company's control center, with telemetry of real power, reactive power, voltage and breaker status, and with
remote trip, remote block of reclosing and an active-power limit.
6.2 Inverters shall have a working local DER communication interface using a protocol recognized by IEEE
1547-2018.
7. Witness test
7.1 The Company will witness the commissioning test. The test plan shall be submitted 20 business days before
the requested date and shall follow IEEE 1547.1-2020.
7.2 The test shall confirm the as-left settings of inverters and relay against the accepted settings file.
8. Harmonics and flicker
8.1 Limits are those of IEEE 1547-2018 at the point of common coupling.
```

## Approved\_Equipment\_Data\_2026-07.pdf

[Open the file](inputs/Approved_Equipment_Data_2026-07.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Corlears Energy Partners LLC   Approved equipment data, 2 July 2026
Page 1
Approved equipment data
Corlears Energy Partners LLC, Engineering Standards. Compiled 2 July 2026 from manufacturers' current data
sheets and installation manuals. For use with EDC-100.
Use
Module
Inverter
Combiner
Ground-mounted, new
M585-BF
PS-2500
CB-24
Rooftop and parking canopy
M440-MF
SI-100
None (strings land on
inverter)
Ground-mounted, existing 1000 V sites
M585-BF (replacement)
CX-1000G (existing)
As existing, or CB-24
1. M585-BF bifacial module, Norvane Solar
Parameter
STC (1000 W/m² front)
BNPI (1000 front + 135 rear)
BSI (1000 front + 300
rear)
Maximum power, Pmax
585 W
648 W
726 W
Open-circuit voltage, Voc
51.5 V
51.7 V
52.0 V
Short-circuit current, Isc
14.55 A
16.1 A
18.0 A
Voltage at Pmax, Vmp
43.3 V
43.4 V
43.4 V
Current at Pmax, Imp
13.51 A
14.94 A
16.73 A
Temperature coefficient of Voc
-0.25 %/°C
Temperature coefficient of Vmp
-0.29 %/°C
Temperature coefficient of Isc
+0.045 %/°C
Bifaciality
80 % ± 5 %
Maximum system voltage
1500 V dc
Maximum series fuse rating
30 A
Listing
UL 61730-1 and UL 61730-2
Leads
12 AWG equivalent (4 mm²) PV Wire, 2000 V, with MX-4 Evo type connectors
From the installation manual, Section 4.2, Electrical configuration. “The electrical ratings at STC are
measured with the rear of the module covered. The BNPI ratings printed on the nameplate shall be used as the
module's rated Isc and Voc when determining conductor ampacity, overcurrent protection, control ratings and
maximum system voltage under the applicable electrical code. The BSI ratings are provided for information on
stress testing and are not intended for circuit design. Where the installed rear irradiance is known to exceed 135
W/m², the designer shall use the higher value.”
Section 4.5. “Connectors of different manufacturers shall not be mated.”

--- page 2 of 3 ---
Corlears Energy Partners LLC   Approved equipment data, 2 July 2026
Page 2
2. M440-MF monofacial module, Norvane Solar
Parameter
STC
Maximum power, Pmax
440 W
Open-circuit voltage, Voc
39.0 V
Short-circuit current, Isc
14.1 A
Voltage at Pmax / current at Pmax
32.8 V / 13.42 A
Temperature coefficient of Voc / Vmp
-0.25 %/°C / -0.29 %/°C
Maximum system voltage
1500 V dc
Maximum series fuse rating
25 A
Listing
UL 61730-1 and UL 61730-2
3. PS-2500 central inverter station, Arvik Power
Item
Data
Rated output
2,500 kVA, 600 V, three-phase, three-wire. Maximum continuous output current 2,406 A
Reactive capability
±1,100 kvar (44 % of rated kVA). Active power is reduced when the sum exceeds 2,500 kVA
DC input
1500 V dc maximum. MPPT range 880 to 1325 V. Up to 24 inputs, each with a positive-pole fuse
of 200 to 400 A supplied to order
DC array configuration
Array is functionally grounded through the inverter. No dc conductor may be connected to ground
in the field. Insulation monitoring before start; residual current monitoring in operation, with trip
and alarm
Transformer requirement
No isolation transformer inside the station. The external transformer's inverter-side winding must
be ungrounded. If a wye winding is used, its neutral must be left unconnected. A grounded neutral
on the inverter side will trip the insulation monitor and can damage the power stage
Grid support
Listed to UL 1741, Supplement SB; IEEE 1547-2018, Category B and Category III
Communications
SunSpec Modbus TCP and DNP3
Ambient range
Standard: -25 to +50 °C. Cold-weather option CW: -40 to +50 °C
4. SI-100 string inverter, Arvik Power
Item
Data
Rated output
100 kVA, 480 V, three-phase. Maximum continuous output current 120 A
DC input
1000 V dc maximum. MPPT range 500 to 850 V. Ten MPPT inputs, two strings on each, 45 A
maximum Isc per MPPT, no backfeed between inputs
Grid support
Listed to UL 1741, Supplement SB; IEEE 1547-2018, Category B and Category III
DC safety
Arc-fault circuit interrupter, UL 1699B. Transmitter for module-level rapid shutdown built in;
receivers are ordered separately
Ambient range
-30 to +60 °C

--- page 3 of 3 ---
Corlears Energy Partners LLC   Approved equipment data, 2 July 2026
Page 3
5. CB-24 combiner box, Merrow Electrical Products
Item
Data
Rated voltage
1500 V dc
Inputs
Up to 24, positive-pole fuseholders for 10 x 85 mm gPV fuses, 15 to 32 A. Unused inputs are
blanked
Output switch
400 A, two-pole load-break, UL 98B. Not listed for 100 % continuous duty: maximum continuous
current 320 A
Output terminals
One per pole, aluminum or copper, 4/0 AWG to 750 kcmil, 75 °C. Two-hole pad for compression
lug
Surge protection
Type 2, 1500 V dc
Options
AF: arc-fault detection and interruption, UL 1699B. GN: ground lug kit
6. CX-1000G central inverter (existing sites only, no longer made)
Item
Data
Rated output
1,000 kW at unity power factor, internal isolation transformer
DC input
1000 V dc maximum. MPPT range 450 to 850 V
DC array configuration
Negative bonded to ground through a 1 A ground-fault fuse inside the inverter
Certification
UL 1741, IEEE 1547-2003
```

## Code\_Editions\_Memo\_2026-06-03.docx

[Open the file](inputs/Code_Editions_Memo_2026-06-03.docx) · Word document, 37 KB

**MEMORANDUM**

**To:** Rebecca Williamson, Director of Engineering Standards

**From:** Olivia Bradley, Permitting and Code Compliance

**Copy:** Jeffrey Sanchez; Homer Hudson

**Date:** June 3, 2026

**Subject:** Electrical code editions in force for our projects

You asked which edition of the National Electrical Code applies to our work. It depends on the State and on the date a complete permit application is filed. The date of design, of issue for construction or of inspection does not matter.

**New York State outside New York City**

The 2025 Uniform Fire Prevention and Building Code took effect on December 31, 2025. It references NFPA 70-2023. Applications filed before that date continue under the 2020 Uniform Code, which references NFPA 70-2017. We have no pipeline work inside New York City, which has its own electrical code.

**New Jersey**

All of our New Jersey applications now filed are under the electrical subcode that adopts NFPA 70-2020. A later edition would reach us only through a future adoption by the State, and would not touch applications already filed.

**Facilities in service**

Neither State requires an existing installation to be brought up to a later edition because the code has changed. An alteration or replacement needs a permit, and the new work follows the edition in force when that application is filed. Parts that are left alone stay as they were approved, provided the new work does not make them unsafe or overloaded.

**What to bear in mind**

- A building department may accept an alternative to a code rule, but only in writing and only for that job. We hold no such rulings for any pipeline project as of today.

- Article and table numbers moved between the 2017, 2020 and 2023 editions. A reference that is right for one project can be wrong for the next.

- Our licensed copies of NFPA 70, IEEE 1547 and the UL standards are single-user and cannot be copied into project files. Cite them by edition and section.

The permit application dates are kept in the pipeline workbook.

O. Bradley

## EDC-100\_Comments\_and\_Deviations.xlsx

[Open the file](inputs/EDC-100_Comments_and_Deviations.xlsx) · Excel workbook, 9 KB

**Sheet: Staff comments**

| EDC-100 Rev 3: staff comments received to 8 July 2026 |   |   |   |
|---|---|---|---|
| Comments are as received. |   |   |   |
| No. | From | Clause | Comment |
| C-01 | H. Hudson | 3.1 | Raise the limit to 1500 V for ground-mounted arrays. We have built that way since 2020 under DV-022. |
| C-02 | H. Hudson | 3.1 | Take 1500 V onto the roofs as well. M440-MF is a 1500 V module, strings get longer and home runs fewer. |
| C-03 | E. Haddad | 3.4 | Make 26 the standard string for all ground sites. Jeffrey approved it under DV-044, the tables are 26 positions and the tracker rows are 3 x 26. One string length on every job. |
| C-04 | E. Haddad | 4.2 | One fuse per string, positive side. Negative fuses only double the failure points. DV-019. |
| C-05 | E. Haddad | 4.3 | Make 30 A the standard fuse for every module so the stores carry one part. |
| C-06 | F. Salazar | 4.4 | CB-24 is priced with all 24 inputs fitted. Please keep 24 strings as the standard so we use what we buy. |
| C-07 | D. Powell | 5.4 | Connectors must be the same make and model, both halves. Most of our connector fires are mixed pairs. |
| C-08 | D. Powell | 5.5 | No more nylon ties. They are brittle in five years. |
| C-09 | D. Powell | 5.6, 5.7 | Ban aluminum dc feeders. We have had ten burned lugs since 2019 and every one was aluminum. Go to copper on all new work. |
| C-10 | E. Haddad | 5.9 | Reduce burial of dc circuits from 30 to 18 inches. Saves about two days of trenching per site. |
| C-11 | H. Hudson | 5.10 | Delete the 1.5 percent dc voltage drop limit. It is not in the code. |
| C-12 | L. Rivera | 6.1 | Reference UL 1741 SB. Utilities reject anything else. |
| C-13 | D. Powell | 8.7, App. B | Keep the point-of-interconnection relay on the present Appendix B values even if the inverter settings change. It is our own relay and a tighter backup protects the equipment. |
| C-14 | E. Haddad | 9.1 | Delete the dc grounding electrode conductor at the inverter. New inverters have no negative ground bar to land it on. |
| C-15 | E. Haddad | 9.2 | Delete the array ring and rods. About \$38,000 of copper per 5 MW site and the piles are already in the ground. |
| C-16 | E. Haddad | 9.5 | Delete 9.5. Upsizing equipment grounds for voltage drop is not required any more. |
| C-17 | E. Haddad | 10.2 | Take rapid shutdown off canopies altogether. The 2023 Code exempts open carports. DV-046 already does this at White Plains. |
| C-18 | O. Bradley | 11.3 | This label confuses inspectors. Please check whether it is still needed. |
| C-19 | H. Hudson | New | Add a clause that our 5 MW sites are designed under NEC Article 691, so the engineer can depart from Article 690 on arc-fault, overcurrent and voltage. |
| C-20 | F. Salazar | 2.1, 2.2 | Replace the edition column with “latest edition” so that we never have to do this again. |
| C-21 | L. Rivera | 6.8 | Remote curtailment is wanted on every A&amp;ME job over 1 MW. The present clause forbids it. |

**Sheet: Deviations**

| Form EDC-F1 deviation register, open and recurring items |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All approved by J. Sanchez, Chief Engineer. |   |   |   |   |   |   |
| No. | Approved | Applies to | Clause | Deviation | Basis stated on form | Requested by |
| DV-019 | 2018-03-12 | All ground sites | 4.2 | Fuse positive conductor only. | Inverter array is not solidly grounded. | E. Haddad |
| DV-022 | 2019-09-04 | Ground sites from S-08 on | 3.1, 4.3, 4.4 | 1500 V dc system, ground-mounted only. | Listed 1500 V equipment; not on or in buildings. | H. Hudson |
| DV-027 | 2020-01-16 | Ground sites from S-08 on | 5.1 | 10 AWG copper, 2000 V PV Wire. | Follows DV-022. | H. Hudson |
| DV-036 | 2022-05-10 | All new sites | 5.5 | Coated stainless clips at 24 inches. | O&amp;M request. | D. Powell |
| DV-038 | 2023-02-21 | S-12, S-13, S-14 | 8.3 | Grounded-wye primary with neutral reactor, delta secondary. | Requested by A&amp;ME; agreed with inverter supplier. | L. Rivera |
| DV-040 | 2023-05-30 | S-12 on | 12.7 | Very-low-frequency withstand test in place of dc high-potential test. | Cable supplier will not warrant cable after a dc test. | D. Powell |
| DV-042 | 2024-02-07 | S-13, S-14 | 9.2 | Omit array ring and rods; bond to driven steel piles. | Cost. Pile embedment 9 ft or more at both sites. | E. Haddad |
| DV-043 | 2025-03-18 | All sites using M585-BF | 4.4, 5.6 | 16 strings per CB-24 combiner with 750 kcmil aluminum feeder. | 16 x 14.55 A x 1.56 = 363 A; feeder 385 A at 75 C. | H. Hudson |
| DV-044 | 2025-08-26 | All 2025 and 2026 ground sites | 3.4 | 26-module strings of M585-BF. | Albany, 99.6 percent dry-bulb -17.6 C: 26 x 51.5 V x 1.1065 = 1482 V. Below 1500 V. | E. Haddad |
| DV-045 | 2025-09-30 | P-2605 | 4.3 | 25 A, 1500 V string fuses. | 14.55 A x 1.56 = 22.7 A, next size 25 A. | H. Hudson |
| DV-046 | 2026-01-20 | P-2610 | 10.2 | Omit rapid shutdown on open canopy. | 2023 Code, 690.12 Exception No. 2. | E. Haddad |

## EDC-100\_Rev3\_Electrical\_Design\_Criteria.docx

[Open the file](inputs/EDC-100_Rev3_Electrical_Design_Criteria.docx) · Word document, 46 KB

**Electrical Design Criteria for Photovoltaic Generating Facilities**

Corlears Energy Partners LLC, 233 Water Street, New York, NY 10038

| **Rev** | **Date**        | **Description**                                       | **Prepared** | **Approved** |
|---------|-----------------|-------------------------------------------------------|--------------|--------------|
| 0       | 4 March 2012    | Issued for use (NEC 2008 basis)                       | D. Powell    | J. Sanchez   |
| 1       | 22 August 2013  | NEC 2011; arc-fault and combiner clauses added        | D. Powell    | J. Sanchez   |
| 2       | 9 February 2015 | Canopy section added; standard block to 325 W module  | H. Hudson    | J. Sanchez   |
| 3       | 17 October 2016 | NEC 2014 references; rapid shutdown; Appendix B added | H. Hudson    | J. Sanchez   |

Clause numbers are permanent. A deleted clause keeps its number and is marked “Not used”; a new clause takes the next free number in its section.

“Shall” marks a requirement. “Should” marks a recommendation that the designer may depart from with a note on the drawings.

#### 1 General

**1.1** This document sets the minimum electrical design requirements for photovoltaic generating facilities owned or operated by Corlears Energy Partners LLC (Corlears). It is issued to design engineers of record, EPC contractors and equipment suppliers as a contract document.

**1.2** The document covers ground-mounted, rooftop and parking canopy facilities up to 5 MW ac, from the module terminals to the utility point of common coupling. Battery energy storage is covered by EDC-200 and is not addressed here.

**1.3** This revision applies to all Corlears facilities. Facilities already in service shall be brought into conformity with it at the next planned outage.

**1.4** Where requirements conflict, the order of precedence is: adopted law and code; the serving utility's interconnection requirements; this document; the equipment manufacturer's recommendations. Manufacturer's instructions that form part of a product listing have the force of code.

**1.5** All work shall comply with NFPA 70, National Electrical Code, 2014 edition.

**1.6** Deviations require written approval by the Chief Engineer on Form EDC-F1 before the affected drawing is issued for construction. Deviations are project-specific and lapse on final completion.

**1.7** Electrical drawings and calculations shall be signed and sealed by a professional engineer licensed in the State in which the facility is located.

**1.8** Temperatures are in degrees Celsius. Conductor sizes are in AWG or kcmil. Dimensions are in inches and feet.

#### 2 Reference standards

**2.1** The editions listed in Table 2-1 form part of this document to the extent referenced.

**Table 2-1 Reference standards**

| **Line** | **Standard**   | **Title**                                                                    | **Edition**           |
|----------|----------------|------------------------------------------------------------------------------|-----------------------|
| 2.1(a)   | NFPA 70        | National Electrical Code                                                     | 2014                  |
| 2.1(b)   | NFPA 70E       | Electrical Safety in the Workplace                                           | 2015                  |
| 2.1(c)   | IEEE 1547      | Interconnecting Distributed Resources with Electric Power Systems            | 2003, with 1547a-2014 |
| 2.1(d)   | IEEE 1547.1    | Conformance Test Procedures                                                  | 2005                  |
| 2.1(e)   | UL 1703        | Flat-Plate Photovoltaic Modules and Panels                                   | 3rd ed.               |
| 2.1(f)   | UL 1741        | Inverters, Converters, Controllers and Interconnection System Equipment      | 2nd ed., 2010         |
| 2.1(g)   | UL 4703        | Photovoltaic Wire                                                            | Current               |
| 2.1(h)   | UL 98B         | Enclosed and Dead-Front Switches for Use in Photovoltaic Systems             | Current               |
| 2.1(i)   | UL 248-19      | Photovoltaic Fuses                                                           | Current               |
| 2.1(j)   | UL 2703        | Mounting Systems, Clamping Devices and Ground Lugs                           | Current               |
| 2.1(k)   | IEEE 1584      | Guide for Performing Arc-Flash Hazard Calculations                           | 2002                  |
| 2.1(l)   | IEEE 519       | Harmonic Control in Electric Power Systems                                   | 1992                  |
| 2.1(m)   | IEC 62446      | Grid Connected PV Systems: Documentation, Commissioning Tests and Inspection | 2009                  |
| 2.1(n)   | IEEE C57.12.34 | Pad-Mounted, Compartmental-Type, Three-Phase Distribution Transformers       | Current               |
| 2.1(o)   | ANSI C84.1     | Voltage Ratings                                                              | 2011                  |

**2.2** A later edition of a listed standard does not apply until it has been adopted by the authority having jurisdiction or by a revision of this document.

**2.3** Equipment shall be listed by a nationally recognized testing laboratory (NRTL) for the application and shall be installed in accordance with its listing.

#### 3 Array and string design

**3.1** The maximum dc system voltage shall not exceed 1000 V at any facility.

**3.2** The site design low temperature is the ASHRAE 99.6 percent heating dry-bulb temperature for the nearest station. It is used for voltage calculations and for the low-temperature rating of equipment.

**3.3** Open-circuit voltage shall be corrected for low temperature using the multipliers of NEC Table 690.7. A multiplier of 1.18 may be used for all New York and New Jersey sites.

**3.4** The standard string is 18 modules in series.

**3.5** The string maximum power voltage at the site design high temperature (ASHRAE 2 percent cooling dry-bulb) plus a 30 degree cell temperature rise shall not fall below the minimum of the inverter MPPT window.

**3.6** All modules in a string shall have the same part number, tilt and azimuth.

**3.7** Modules shall be 72-cell polycrystalline, 325 W nominal, 1000 V, listed to UL 1703 (approved part JX-325P).

**3.8** The maximum current of a PV source circuit is 125 percent of the module short-circuit current at Standard Test Conditions. No allowance is made for rear-side irradiance.

**3.9** The ratio of array dc power at STC to inverter ac power shall be between 1.15 and 1.40 unless an energy study supports another value.

**3.10** Ground coverage ratio and row spacing shall be set so that no more than 3 percent of annual energy is lost to row-to-row shading.

**3.11** Each tracker row or fixed-tilt table shall carry a whole number of strings of equal length.

#### 4 DC overcurrent protection, combiners and disconnects

**4.1** Where three or more strings are connected in parallel, each string shall have its own overcurrent device. Where no more than two strings are in parallel and the inverter cannot backfeed, string overcurrent devices are not required.

**4.2** String fuses shall be provided in both the positive and the negative conductor of every string.

**4.3** String fuses shall be 15 A, 1000 V dc, gPV class.

**4.4** The standard combiner box has 24 fused inputs and a 400 A, 1000 V dc load-break disconnect switch. All 24 inputs may be used.

**4.5** The overcurrent device protecting a combiner output circuit shall be rated not less than 125 percent of the maximum circuit current and shall be the next standard size up.

**4.6** DC disconnects shall open the ungrounded (positive) conductor only. The negative conductor is grounded and shall pass through the enclosure on a solid link.

**4.7** Combiner boxes shall be NEMA 4X, mounted with the operating handle between 36 and 60 inches above finished grade, and shaded from direct afternoon sun where practicable.

**4.8** DC arc-fault circuit protection is required for arrays on or in buildings. It is not required for ground-mounted arrays.

**4.9** Ground-fault protection shall be provided by a 1 A fuse in the inverter bonding the negative conductor to ground. The fuse shall be replaced from site spares when it operates.

**4.10** Switches and fuseholders that are not load-break rated shall be marked DO NOT OPEN UNDER LOAD.

**4.11** A clear working depth of 48 inches shall be kept in front of combiners, dc disconnects and inverters.

**4.12** Terminations shall be made wrench-tight and marked with a paint stripe. A torque record is not required.

#### 5 DC wiring

**5.1** String wiring shall be 12 AWG copper, 1000 V.

**5.2** Exposed single conductors within the array shall be Type PV Wire listed to UL 4703, sunlight resistant and rated 90 degrees C wet.

**5.3** Conductor identification shall be: positive, red; negative, white, as the grounded conductor; equipment ground, green or bare.

**5.4** Plug connectors shall be MC4 or any connector described by its maker as MC4-compatible.

**5.5** String wiring shall be secured to module frames or racking with black ultraviolet-stabilized nylon ties at intervals not exceeding 36 inches.

**5.6** The standard combiner output feeder is 500 kcmil aluminum, one conductor per pole, Type RHW-2/USE-2, 1000 V, direct buried.

**5.7** Aluminum conductors of 1/0 AWG and larger are permitted for dc feeders. Terminations may use mechanical set-screw or compression lugs.

**5.8** Conductor ampacity shall be not less than the larger of (a) 125 percent of the maximum circuit current before adjustment and correction, and (b) the maximum circuit current after adjustment and correction.

**5.9** Direct-buried dc circuits shall have at least 30 inches of cover, with a warning tape 12 inches above the cable.

**5.10** Average dc voltage drop at STC shall not exceed 1.5 percent.

**5.11** Raceways crossing grade changes or exposed for more than 100 feet shall have expansion fittings.

**5.12** PV dc circuits shall not share a raceway, cable tray or junction box with other wiring systems unless separated by a partition.

**5.13** Ampacities are taken from NEC Table 310.15(B)(16). Terminations are evaluated at 75 degrees C.

#### 6 Inverters and grid support

**6.1** Inverters shall be listed to UL 1741 for utility-interactive use and certified to IEEE 1547-2003.

**6.2** Inverters shall operate at unity power factor and shall not actively regulate voltage.

**6.3** Inverters shall cease to energize the utility within the times given in Appendix B.

**6.4** After a trip on voltage or frequency, inverters shall not reconnect until utility voltage and frequency have been within limits for five minutes.

**6.5** Inverters shall detect an unintentional island and cease to energize it within 2 seconds.

**6.6** Ground-mounted facilities shall use 1000 V central inverters with an internal isolation transformer and a negative-grounded array (approved part CX-1000G).

**6.7** Inverters shall be rated for start-up and operation from -20 to +50 degrees C.

**6.8** Inverter data shall be collected over RS-485 for monitoring only. Remote control of inverters is not permitted.

**6.9** Inverters shall be provided with surge protection on the dc and the ac side.

**6.10** Total demand distortion at the point of common coupling shall not exceed 5 percent.

#### 7 AC low-voltage systems

**7.1** Inverter output conductors and overcurrent devices shall be rated not less than 125 percent of the inverter's maximum continuous output current.

**7.2** For load-side connections, the sum of the ratings of the main overcurrent device and all inverter overcurrent devices shall not exceed 120 percent of the busbar rating.

**7.3** A load-side PV breaker shall be at the opposite end of the busbar from the main device and shall be labeled DO NOT RELOCATE.

**7.4** Breakers subject to backfeed shall be identified as suitable for backfeed.

**7.5** Circuit breakers rated or adjustable to 1200 A or more shall have a means of arc-energy reduction. Fused switches of any rating are exempt.

**7.6** Average ac voltage drop from the inverter terminals to the low-voltage side of the step-up transformer or the point of connection shall not exceed 1.5 percent.

**7.7** Equipment interrupting ratings shall be at least 120 percent of the calculated fault current, including the utility and inverter contributions.

**7.8** Supply-side connections shall be made in service-rated equipment, with the overcurrent device within 10 feet of the point of connection.

**7.9** Working space shall comply with NEC 110.26.

#### 8 Transformers, medium voltage and interconnection protection

**8.1** Step-up transformers shall be three-phase pad-mounted units to IEEE C57.12.34, filled with a less-flammable natural ester fluid.

**8.2** The transformer rating in kVA shall be not less than the sum of the connected inverters' rated output in kW at unity power factor.

**8.3** Step-up transformers shall be connected delta on the utility side and grounded-wye on the inverter side. The low-voltage neutral (X0) shall be solidly grounded at the transformer pad.

**8.4** Medium-voltage cable shall be aluminum, TR-XLPE, 133 percent insulation level, with one-third concentric neutral.

**8.5** Medium-voltage ampacities are taken from the tables of NEC 310.60.

**8.6** A recloser with a multifunction relay (27, 59, 81O/U, 50/51, 50N/51N) shall be installed at the point of interconnection of every facility over 500 kW.

**8.7** The point-of-interconnection relay shall be set to the values in Appendix B, or more sensitive, so that it operates before the inverters.

**8.8** A visible-break, lockable disconnect accessible to the utility at all times shall be provided at the point of interconnection.

**8.9** Surge arresters shall be installed at the riser pole and at the open point of each medium-voltage cable run.

**8.10** Medium-voltage cable shall have at least 36 inches of cover.

**8.11** Revenue metering shall follow the serving utility's requirements.

**8.12** Arc-flash labels shall state the Hazard/Risk Category (0 to 4) taken from the task tables of NFPA 70E.

#### 9 Grounding, bonding and surge protection

**9.1** A dc grounding electrode conductor, not smaller than 6 AWG copper, shall be run from the negative ground bar of each inverter to a dedicated driven ground rod.

**9.2** Each array shall have its own electrode system: a bare 2 AWG copper ring around each array block with a driven rod every 100 feet, as required by NEC 690.47(D).

**9.3** Module frames and racking shall be bonded with devices listed to UL 2703 for the module and racking combination used.

**9.4** Equipment grounding conductors shall be sized from NEC Table 250.122.

**9.5** Where ungrounded conductors are increased in size for voltage drop, equipment grounding conductors shall be increased in proportion. This applies to all dc and ac circuits.

**9.6** Equipment grounding conductors smaller than 6 AWG shall be protected from physical damage.

**9.7** Each combiner shall have a Type 2 surge protective device rated for a 1000 V dc system.

**9.8** The grounding system at each medium-voltage equipment pad shall measure 5 ohms or less.

**9.9** Metal fences within 10 feet of medium-voltage equipment shall be bonded to the equipment ground ring.

**9.10** Air terminals are not required. A lightning risk assessment shall be made for sites on ridges or exposed hilltops.

#### 10 Rooftop and canopy facilities

**10.1** Rapid shutdown shall reduce controlled conductors more than 10 feet from the array, or more than 5 feet inside a building, to no more than 30 V and 240 VA within 10 seconds of initiation.

**10.2** Rapid shutdown applies to all rooftop and canopy facilities.

**10.3** The rapid shutdown initiation device shall be at the service disconnect or at another readily accessible location outside the building.

**10.4** For raceways on rooftops the following shall be added to the outdoor ambient temperature: up to 1/2 inch above the roof, 33 degrees C; over 1/2 to 3-1/2 inches, 22 degrees C; over 3-1/2 to 12 inches, 17 degrees C; over 12 to 36 inches, 14 degrees C.

**10.5** PV dc circuits inside a building shall be in metal raceway, Type MC cable or metal enclosures from the point of entry to the first readily accessible disconnect.

**10.6** Array layout shall keep the roof access pathways and setbacks required by the fire code and by the local fire department.

**10.7** Rooftop raceways shall be carried on listed non-penetrating supports at least 3-1/2 inches above the roof surface.

**10.8** Canopy wiring within 8 feet of the driving or walking surface shall be in raceway and shall not be accessible to the public.

#### 11 Labels and documents

**11.1** The PV system disconnect shall be labeled PV SYSTEM DISCONNECT, or equivalent.

**11.2** The dc disconnect label shall state the rated maximum power-point current, the rated maximum power-point voltage, the maximum system voltage and the short-circuit current.

**11.3** Each inverter and dc disconnect shall carry the label: WARNING. ELECTRIC SHOCK HAZARD. IF A GROUND FAULT IS INDICATED, NORMALLY GROUNDED CONDUCTORS MAY BE UNGROUNDED AND ENERGIZED.

**11.4** Exposed raceways and enclosures containing PV dc circuits shall be labeled WARNING: PHOTOVOLTAIC POWER SOURCE at intervals of not more than 10 feet.

**11.5** Disconnects that may be energized from both sides in the open position shall carry a label saying so.

**11.6** Where rapid shutdown is installed, the service disconnect shall carry the label PHOTOVOLTAIC SYSTEM EQUIPPED WITH RAPID SHUTDOWN.

**11.7** As-built drawings, string maps and equipment serial numbers shall be delivered before final completion.

#### 12 Commissioning tests

**12.1** Insulation resistance of each string and dc feeder shall be measured at 1000 V dc and shall be at least 1 megohm.

**12.2** String open-circuit voltages shall agree within 2 percent of the mean of the strings in the same combiner, corrected for irradiance and temperature.

**12.3** A current-voltage curve shall be taken on every string at irradiance of 600 W/m2 or more.

**12.4** Polarity shall be verified at every combiner input before fuses are installed.

**12.5** Infrared scans of terminations shall be made at 600 W/m2 or more within 60 days of commercial operation.

**12.6** The trip test shall show that each inverter and the point-of-interconnection relay trip at 59.3 Hz within 0.16 second and at 88 percent voltage within 2 seconds.

**12.7** Medium-voltage cable shall be given a dc high-potential test at 80 percent of the factory test voltage.

**12.8** Ground resistance shall be measured by the fall-of-potential method of IEEE 81.

**12.9** With the facility at 25 percent output or more, the point-of-interconnection recloser shall be opened and the inverters shown to cease output within 2 seconds.

**12.10** Test instruments used on dc circuits shall be rated CAT III 1000 V.

#### Appendix A Standard 1 MW ground-mount block

Use of the standard block does not relieve the designer of the calculations required by Sections 3 to 5.

| **Line** | **Item**                  | **Standard**                         |
|----------|---------------------------|--------------------------------------|
| A-1      | PV module                 | JX-325P, 325 W                       |
| A-2      | Maximum dc system voltage | 1000 V                               |
| A-3      | Modules per string        | 18                                   |
| A-4      | String fuse, both poles   | 15 A, 1000 V dc                      |
| A-5      | String conductor          | 12 AWG copper, 1000 V                |
| A-6      | Strings per combiner      | 24                                   |
| A-7      | Combiner disconnect       | 400 A, 1000 V dc, single pole        |

… (the rest is in the original file)

## OM\_Incident\_Log\_2019-2026.csv

[Open the file](inputs/OM_Incident_Log_2019-2026.csv) · CSV table, 13 KB

| incident | date | site | site\_name | equipment | description | cause\_entered | action | hours\_offline |
|---|---|---|---|---|---|---|---|---|
| 2019-001 | 2019-03-07 | S-04 | Saranac Road Solar | String connector | Connector pair burned, module lead damaged, row 36. Two different makes mated at home run. | Connector | Pair replaced, string re-tested | 1 |
| 2019-002 | 2019-04-06 | S-04 | Saranac Road Solar | String connector | String open, connector pitted, row 33. Two different makes mated at home run. | Connector | Pair replaced, string re-tested | 2 |
| 2019-003 | 2019-06-05 | S-06 | Vineland Solar | SCADA | Loss of communications to inverter 2. | Cable | Bus re-terminated | 0 |
| 2019-004 | 2019-06-08 | S-03 | Malone Solar | DC feeder termination | Smoke reported from combiner. Output lug melted. Mechanical lug, 500 kcmil Al. | Unknown | Feeder re-terminated | 31 |
| 2019-005 | 2019-09-13 | S-04 | Saranac Road Solar | DC feeder termination | Hot lug found on IR scan, 118 C, feeder to inverter input 7. Mechanical lug, 500 kcmil Al. | Loose connection | Lug replaced, torqued | 31 |
| 2019-006 | 2019-09-27 | S-06 | Vineland Solar | String fuse | String dead, positive fuse open. No fault found on string. | Fuse aged | Fuse replaced | 1 |
| 2020-001 | 2020-01-09 | S-01 | Walton Solar | String wiring | Mower cut string cable at row end. | Mowing | Repaired | 1 |
| 2020-002 | 2020-02-11 | S-03 | Malone Solar | Inverter GFDI | 1 A ground-fault fuse blown, inverter offline. | Abraded conductor | Fault cleared, fuse replaced | 19 |
| 2020-003 | 2020-02-22 | S-04 | Saranac Road Solar | DC feeder termination | Smoke reported from combiner. Output lug melted. Mechanical lug, 500 kcmil Al. | Loose connection | Feeder re-terminated | 9 |
| 2020-004 | 2020-03-20 | S-03 | Malone Solar | String connector | Melted connector pair at row 21. Two different makes mated at home run. | Connector | Pair replaced, string re-tested | 2 |
| 2020-005 | 2020-07-29 | S-04 | Saranac Road Solar | String connector | String open, connector pitted, row 31. Two different makes mated at home run. | Connector | Pair replaced, string re-tested | 2 |
| 2020-006 | 2020-09-24 | S-01 | Walton Solar | DC feeder termination | Set screw loose, lug discolored. Feeder end cut back and re-made. Mechanical lug, 500 kcmil Al. | Unknown | Lug replaced | 22 |
| 2021-001 | 2021-03-11 | S-03 | Malone Solar | DC feeder termination | Lug burned at combiner output, B- pole. Insulation charred 4 in. Mechanical lug, 500 kcmil Al. | Loose connection | Feeder re-terminated | 9 |
| 2021-002 | 2021-03-17 | S-03 | Malone Solar | DC feeder termination | Combiner output lug failed open, arc marks on back plate. Mechanical lug, 500 kcmil Al. | Overheated lug | Lug replaced, torqued | 14 |
| 2021-003 | 2021-06-29 | S-03 | Malone Solar | String connector | String open, connector pitted, row 28. Two different makes mated at home run. | Connector | Both halves replaced | 2 |
| 2021-004 | 2021-08-19 | S-04 | Saranac Road Solar | Inverter GFDI | 1 A ground-fault fuse blown, inverter offline. | Abraded conductor | Fault cleared, fuse replaced | 40 |
| 2021-005 | 2021-11-23 | S-09 | Bath Solar | String wiring | Rodent damage to home run. | Animal | Repaired | 1 |
| 2021-006 | 2021-11-24 | S-06 | Vineland Solar | Inverter GFDI | 1 A ground-fault fuse blown, inverter offline. | Not found | Fault cleared, fuse replaced | 8 |
| 2021-007 | 2021-12-15 | S-02 | Hoosick Solar | String wiring | Nylon ties broken along 18 tables, conductors hanging on ground. | Tie failure | Conductor replaced and re-supported | 1 |
| 2022-001 | 2022-01-11 | S-08 | Cortland Solar | Tracker | Row 66 stalled at 38 degrees. | Controller battery | Battery replaced | 2 |
| 2022-002 | 2022-02-25 | S-01 | Walton Solar | Inverter GFDI | 1 A ground-fault fuse blown, inverter offline. | Water in combiner | Fault cleared, fuse replaced | 8 |
| 2022-003 | 2022-04-03 | S-01 | Walton Solar | String wiring | Brittle ties, home runs sagging at 17 tables after wind. | Tie failure | Conductor replaced and re-supported | 0 |
| 2022-004 | 2022-05-29 | S-09 | Bath Solar | DC feeder termination | Combiner output lug failed open, arc marks on back plate. Mechanical lug, 500 kcmil Al. | Loose connection | Lug replaced, torqued | 6 |
| 2022-005 | 2022-08-01 | S-01 | Walton Solar | String connector | String open, connector pitted, row 13. Two different makes mated at home run. | Connector | Both halves replaced | 3 |
| 2022-006 | 2022-08-20 | S-04 | Saranac Road Solar | Combiner enclosure | Water in enclosure, SPD indicator red. | Conduit entry not sealed | Dried, resealed, SPD replaced | 4 |
| 2022-007 | 2022-08-30 | S-03 | Malone Solar | String wiring | Nylon ties broken along 7 tables, conductors hanging on ground. | Tie failure | Re-supported | 1 |
| 2022-008 | 2022-08-31 | S-06 | Vineland Solar | String wiring | Rodent damage to home run. | Animal | Repaired | 1 |
| 2022-009 | 2022-09-28 | S-10 | Lyons Solar | String wiring | Mower cut string cable at row end. | Mowing | Repaired | 4 |
| 2022-010 | 2022-11-07 | S-07 | Owego Solar | Inverter | Fan failure, derated to 60 percent. | Component | Fan replaced | 12 |
| 2022-011 | 2022-11-10 | S-02 | Hoosick Solar | String wiring | Cable abraded on purlin where ties had failed, 8 tables checked. | Tie failure | Re-tied with stainless clips | 0 |
| 2022-012 | 2022-12-04 | S-08 | Cortland Solar | Inverter | Door switch fault. | Component | Switch adjusted | 4 |
| 2023-001 | 2023-02-02 | S-10 | Lyons Solar | Tracker | Row 13 stalled at -30 degrees. | Controller battery | Battery replaced | 1 |
| 2023-002 | 2023-03-24 | S-05 | Amenia Solar | String fuse | String dead, negative fuse open. No fault found on string. | Fuse aged | Fuse replaced | 1 |
| 2023-003 | 2023-04-22 | S-06 | Vineland Solar | String wiring | Cable abraded on purlin where ties had failed, 8 tables checked. | Tie failure | Re-supported | 0 |
| 2023-004 | 2023-05-22 | S-10 | Lyons Solar | SCADA | Loss of communications to inverter 2. | Cable | Bus re-terminated | 0 |
| 2023-005 | 2023-05-29 | S-07 | Owego Solar | String wiring | Mower cut string cable at row end. | Mowing | Repaired | 2 |
| 2023-006 | 2023-07-06 | S-05 | Amenia Solar | SCADA | Meter data gap, RS-485 bus fault. | Cable | Bus re-terminated | 0 |
| 2023-007 | 2023-07-11 | S-04 | Saranac Road Solar | String connector | Melted connector pair at row 10. Two different makes mated at home run. | Connector | Both halves replaced | 5 |
| 2023-008 | 2023-07-17 | S-02 | Hoosick Solar | Inverter GFDI | 1 A ground-fault fuse blown, inverter offline. | Abraded conductor | Fault cleared, fuse replaced | 27 |
| 2023-009 | 2023-08-24 | S-03 | Malone Solar | Combiner enclosure | Water in enclosure, SPD indicator red. | Conduit entry not sealed | Dried, resealed, SPD replaced | 2 |
| 2023-010 | 2023-09-15 | S-09 | Bath Solar | SCADA | Meter data gap, RS-485 bus fault. | Cable | Bus re-terminated | 0 |
| 2023-011 | 2023-10-28 | S-12 | Batavia Solar | SCADA | Cell modem offline. | Modem | Modem power-cycled | 0 |
| 2023-012 | 2023-10-30 | S-11 | Ogdensburg Solar | Inverter | AC contactor chatter. | Component | Contactor replaced | 12 |
| 2023-013 | 2023-11-06 | S-08 | Cortland Solar | Tracker | Row 137 stalled at 12 degrees. | Motor | Motor replaced | 2 |
| 2023-014 | 2023-11-11 | S-05 | Amenia Solar | String wiring | Brittle ties, home runs sagging at 11 tables after wind. | Tie failure | Re-supported | 0 |
| 2023-015 | 2023-11-24 | S-03 | Malone Solar | String connector | Melted connector pair at row 41. Two different makes mated at home run. | Connector | Both halves replaced | 2 |
| 2024-001 | 2024-01-25 | S-05 | Amenia Solar | String connector | Connector pair burned, module lead damaged, row 25. Same make; pin not fully crimped. | Connector | Pair replaced, string re-tested | 5 |
| 2024-002 | 2024-02-10 | S-01 | Walton Solar | String wiring | Brittle ties, home runs sagging at 15 tables after wind. | Tie failure | Conductor replaced and re-supported | 1 |
| 2024-003 | 2024-02-17 | S-11 | Ogdensburg Solar | Combiner enclosure | Water in enclosure, SPD indicator red. | Conduit entry not sealed | Dried, resealed, SPD replaced | 2 |
| 2024-004 | 2024-04-03 | S-03 | Malone Solar | DC feeder termination | Set screw loose, lug discolored. Feeder end cut back and re-made. Mechanical lug, 500 kcmil Al. | Overheated lug | Lug replaced | 6 |
| 2024-005 | 2024-04-12 | S-11 | Ogdensburg Solar | String connector | Melted connector pair at row 44. Same make; pin not fully crimped. | Connector | Pair replaced, string re-tested | 2 |
| 2024-006 | 2024-04-17 | S-08 | Cortland Solar | SCADA | Meter data gap, RS-485 bus fault. | Cable | Bus re-terminated | 0 |
| 2024-007 | 2024-04-22 | S-02 | Hoosick Solar | String fuse | String dead, negative fuse open. No fault found on string. | Fuse aged | Fuse replaced | 1 |
| 2024-008 | 2024-05-03 | S-05 | Amenia Solar | Inverter GFDI | 1 A ground-fault fuse blown, inverter offline. | Abraded conductor | Fault cleared, fuse replaced | 19 |
| 2024-009 | 2024-06-22 | S-10 | Lyons Solar | Combiner enclosure | Water in enclosure, SPD indicator red. | Conduit entry not sealed | Dried, resealed, SPD replaced | 2 |
| 2024-010 | 2024-06-26 | S-03 | Malone Solar | String wiring | Nylon ties broken along 15 tables, conductors hanging on ground. | Tie failure | Conductor replaced and re-supported | 0 |
| 2024-011 | 2024-07-21 | S-06 | Vineland Solar | MV cable | Elbow failure at transformer pad. | Workmanship | Elbow replaced | 30 |
| 2024-012 | 2024-07-28 | S-01 | Walton Solar | String fuse | String dead, negative fuse open. No fault found on string. | Fuse aged | Fuse replaced | 1 |
| 2024-013 | 2024-09-11 | S-04 | Saranac Road Solar | String wiring | Cable abraded on purlin where ties had failed, 9 tables checked. | Tie failure | Conductor replaced and re-supported | 3 |

… (31 more rows in the original file)

## Pipeline\_and\_Fleet\_2026-07.xlsx

[Open the file](inputs/Pipeline_and_Fleet_2026-07.xlsx) · Excel workbook, 9 KB

**Sheet: Pipeline**

| Project pipeline, July 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Maintained by Engineering Standards. Application date is the date the permit application was, or will be, filed with the building department. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Project | Name | County | State | Type | kW ac | Inverters | Module | Design station | Permit application date | Application status | Design stage | Utility connection | Notes |
| P-2601 | Fort Ann Solar | Washington | NY | Ground, single-axis tracker | 5000 | 2 x PS-2500 | M585-BF | Glens Falls | 2026-04-14 | Filed | 60% design | A&amp;ME distribution, 13.2 kV | Hold points: wetland buffer on east fence. |
| P-2602 | Canton Road Solar | St. Lawrence | NY | Ground, single-axis tracker | 5000 | 2 x PS-2500 | M585-BF | Massena | 2026-09-10 | Planned | 30% design | A&amp;ME distribution, 13.2 kV | Sheep grazing agreement; landowner has gate key. |
| P-2603 | Coxsackie Flats Solar | Greene | NY | Ground, single-axis tracker | 5000 | 2 x PS-2500 | M585-BF | Albany Intl | 2026-05-27 | Filed | 60% design | A&amp;ME distribution, 13.2 kV |   |
| P-2604 | Deerpark Solar | Orange | NY | Ground, single-axis tracker | 2500 | 1 x PS-2500 | M585-BF | Montgomery Orange Co | 2026-06-18 | Filed | 30% design | Other utility; UL 1741 SB and IEEE 1547 default settings confirmed |   |
| P-2605 | Seneca Falls Solar | Seneca | NY | Ground, fixed tilt | 5000 | 2 x PS-2500 | M585-BF | Penn Yan | 2025-11-17 | Filed, permit issued 22 Jan 2026 | Issued for construction; piles driven | Other utility; UL 1741 SB and IEEE 1547 default settings confirmed | 26-position tables and all modules on site. Drawings show strings of 26, 25 A fuses, 16 strings per combiner. Stringing starts 10 Aug 2026. |
| P-2606 | Riverhead Solar | Suffolk | NY | Ground, single-axis tracker | 2500 | 1 x PS-2500 | M585-BF | Islip | 2026-08-20 | Planned | 30% design | Other utility; UL 1741 SB and IEEE 1547 default settings confirmed |   |
| P-2607 | Colonie Warehouse Roof | Albany | NY | Rooftop | 800 | 8 x SI-100 | M440-MF | Albany Intl | 2026-03-02 | Filed | 90% design | A&amp;ME, customer 480 V service | Load-side connection, 2000 A bus. |
| P-2608 | Secaucus Distribution Center Roof | Hudson | NJ | Rooftop | 1200 | 12 x SI-100 | M440-MF | Newark Liberty | 2026-02-11 | Filed | Issued for construction | Other utility; UL 1741 SB and IEEE 1547 default settings confirmed | Supply-side connection. |
| P-2609 | Edison Park-and-Ride Canopy | Middlesex | NJ | Parking canopy, open sided, detached | 1000 | 10 x SI-100 | M440-MF | New Brunswick | 2026-05-06 | Filed | 60% design | Other utility; UL 1741 SB and IEEE 1547 default settings confirmed | Six canopy rows. |
| P-2610 | White Plains Medical Campus Canopy | Westchester | NY | Parking canopy, open sided, detached | 600 | 6 x SI-100 | M440-MF | White Plains | 2025-12-12 | Filed, permit issued 9 Mar 2026 | Issued for construction | Other utility; UL 1741 SB and IEEE 1547 default settings confirmed | See DV-046. |
| P-2611 | Poughkeepsie College Canopy | Dutchess | NY | Parking canopy, open sided, detached | 400 | 4 x SI-100 | M440-MF | Poughkeepsie | 2026-09-24 | Planned | 30% design | Other utility; UL 1741 SB and IEEE 1547 default settings confirmed |   |
| P-2612 | Hoosick Solar, module replacement | Rensselaer | NY | Ground, fixed tilt (in service since 2017) | 2000 | 2 x CX-1000G, existing, to remain | M585-BF | Albany Intl | 2026-08-27 | Planned | Scope approved | A&amp;ME distribution, 13.2 kV | Hail claim. All JX-325P modules replaced with M585-BF. Existing 1000 V inverters stay. Present scope keeps the existing combiners (24 inputs, 15 A fuses) and 12 AWG home runs; strings not yet laid out. |

**Sheet: Fleet in service**

| Ground-mounted facilities in service |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Terminations are the count of aluminum dc feeder lugs, both ends and both poles. |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Name | State | Commercial operation | kW ac | Electrical installer | Max dc voltage (V) | DC feeder lugs | Torque recorded at construction | Aluminum dc feeder terminations | String connectors | String cable support | Inverter |
| S-01 | Walton Solar | NY | 2015-09-30 | 1500 | Valcour Electrical | 1000 | Mechanical | No | 80 | Mixed makes | Nylon | CX-1000G |
| S-02 | Hoosick Solar | NY | 2017-06-28 | 2000 | Hudson Bluff Electric | 1000 | Mechanical | Yes | 80 | Same make | Nylon | CX-1000G |
| S-03 | Malone Solar | NY | 2017-11-15 | 2000 | Tri-Lakes Electric | 1000 | Mechanical | No | 76 | Mixed makes | Nylon | CX-1000G |
| S-04 | Saranac Road Solar | NY | 2018-05-22 | 2000 | Tri-Lakes Electric | 1000 | Mechanical | No | 80 | Mixed makes | Nylon | CX-1000G |
| S-05 | Amenia Solar | NY | 2018-10-03 | 2000 | Hudson Bluff Electric | 1000 | Mechanical | Yes | 84 | Same make | Nylon | CX-1000G |
| S-06 | Vineland Solar | NJ | 2018-12-19 | 3000 | Pinelands Power Constructors | 1000 | Compression | Yes | 116 | Same make | Nylon | CX-1000G |
| S-07 | Owego Solar | NY | 2019-08-14 | 2000 | Hudson Bluff Electric | 1000 | Mechanical | Yes | 80 | Same make | Nylon | CX-1000G |
| S-08 | Cortland Solar | NY | 2020-10-27 | 5000 | Pinelands Power Constructors | 1500 | Compression | Yes | 132 | Same make | Stainless clip | 1500 V central |
| S-09 | Bath Solar | NY | 2021-06-09 | 5000 | Valcour Electrical | 1500 | Mechanical | Yes | 128 | Same make | Stainless clip | 1500 V central |
| S-10 | Lyons Solar | NY | 2021-11-30 | 5000 | Pinelands Power Constructors | 1500 | Compression | Yes | 128 | Same make | Stainless clip | 1500 V central |
| S-11 | Ogdensburg Solar | NY | 2022-09-21 | 5000 | Hudson Bluff Electric | 1500 | Mechanical | Yes | 124 | Same make | Stainless clip | 1500 V central |
| S-12 | Batavia Solar | NY | 2023-07-12 | 5000 | Pinelands Power Constructors | 1500 | Compression | Yes | 136 | Same make | Stainless clip | PS-2500 |
| S-13 | Schoharie Solar | NY | 2024-06-05 | 5000 | Hudson Bluff Electric | 1500 | Compression | Yes | 132 | Same make | Stainless clip | PS-2500 |
| S-14 | Fulton Solar | NY | 2025-05-20 | 5000 | Pinelands Power Constructors | 1500 | Compression | Yes | 132 | Same make | Stainless clip | PS-2500 |

## Salazar\_Tracker\_Row\_Calloffs\_2026-07-07.eml

[Open the file](inputs/Salazar_Tracker_Row_Calloffs_2026-07-07.eml) · email, 1 KB

```
From: Fatima Salazar <fsalazar@corlearsenergy.com>
To: Rebecca Williamson <rwilliamson@corlearsenergy.com>
Cc: Ethan Haddad <ehaddad@corlearsenergy.com>
Date: Tue, 07 Jul 2026 09:42:00 -0400
Subject: Tracker row call-offs under FA-26-03

Rebecca,

For the criteria review, this is where the Palisade Tracker frame agreement (FA-26-03) stands. Call-offs are placed for the five tracker projects, all as 78-module rows (three strings of 26):

  P-2601 Fort Ann         143 rows
  P-2602 Canton Road      143 rows
  P-2603 Coxsackie Flats  143 rows
  P-2604 Deerpark          72 rows
  P-2606 Riverhead         72 rows

Prices delivered:
  78-module row    $21,840
  75-module row    $21,300  (three strings of 25)

Palisade makes both lengths on the same line. We can change row type or quantity on any call-off at no charge up to and including Friday, August 14, 2026. After that date steel is cut and a change costs $1,150 for every row already called off on that project, plus ten weeks.

Each 5 MW project was counted at 6,500 kW dc and each 2.5 MW project at 3,250 kW dc, rounded up to whole rows. A 75-module row carries less, so the count would go up if we used it.

I will leave the call-offs as they are unless Engineering Standards tells me to change them.

Fatima Salazar
Procurement Manager
Corlears Energy Partners LLC
```

## Station\_Design\_Temperatures.csv

[Open the file](inputs/Station_Design_Temperatures.csv) · CSV table, 2 KB

| station | state | elev\_m | heating\_db\_99.6pct\_C | heating\_db\_99pct\_C | extreme\_annual\_db\_mean\_min\_C | extreme\_annual\_db\_mean\_max\_C | min\_db\_5yr\_return\_C | min\_db\_20yr\_return\_C | cooling\_db\_2pct\_C |
|---|---|---|---|---|---|---|---|---|---|
| Albany Intl | NY | 89 | -17.6 | -15.1 | -23.0 | 33.6 | -25.4 | -28.3 | 29.8 |
| Binghamton | NY | 486 | -17.9 | -15.8 | -22.0 | 31.2 | -24.0 | -26.6 | 27.4 |
| Buffalo Niagara | NY | 218 | -15.9 | -13.8 | -20.1 | 31.7 | -22.4 | -25.2 | 28.1 |
| Dansville | NY | 202 | -16.2 | -13.9 | -21.5 | 34.0 | -23.9 | -26.8 | 29.6 |
| Dunkirk | NY | 203 | -14.1 | -12.2 | -18.4 | 31.4 | -20.6 | -23.3 | 27.7 |
| Elmira Corning | NY | 291 | -17.4 | -15.2 | -23.1 | 34.2 | -25.5 | -28.4 | 30.0 |
| Glens Falls | NY | 100 | -21.6 | -18.6 | -27.1 | 33.1 | -29.6 | -32.7 | 29.0 |
| Islip | NY | 30 | -10.9 | -8.9 | -14.6 | 33.2 | -16.5 | -18.8 | 28.9 |
| Jamestown | NY | 525 | -17.5 | -15.3 | -22.6 | 29.9 | -25.0 | -27.9 | 26.4 |
| Massena | NY | 65 | -25.4 | -22.5 | -31.2 | 32.8 | -33.4 | -36.2 | 28.5 |
| Montgomery Orange Co | NY | 111 | -14.6 | -12.5 | -19.8 | 34.1 | -22.0 | -24.7 | 30.2 |
| Monticello | NY | 428 | -17.8 | -15.4 | -22.9 | 31.6 | -25.2 | -28.0 | 27.5 |
| New York JFK | NY | 3 | -9.9 | -8.0 | -13.0 | 34.7 | -14.9 | -17.2 | 29.5 |
| New York LaGuardia | NY | 3 | -9.8 | -7.9 | -12.6 | 36.1 | -14.4 | -16.6 | 31.2 |
| Niagara Falls | NY | 178 | -15.8 | -13.8 | -20.3 | 32.4 | -22.6 | -25.3 | 28.6 |
| Ogdensburg | NY | 91 | -24.1 | -21.4 | -29.9 | 32.2 | -32.2 | -35.0 | 28.1 |
| Penn Yan | NY | 268 | -17.2 | -14.9 | -22.4 | 32.6 | -24.7 | -27.5 | 28.8 |
| Plattsburgh | NY | 71 | -22.8 | -20.2 | -28.2 | 32.5 | -30.4 | -33.1 | 28.3 |
| Poughkeepsie | NY | 48 | -15.9 | -13.6 | -21.3 | 35.0 | -23.6 | -26.4 | 31.0 |
| Rochester | NY | 169 | -15.5 | -13.4 | -20.0 | 33.5 | -22.1 | -24.7 | 29.1 |
| Syracuse Hancock | NY | 125 | -17.5 | -15.0 | -23.4 | 33.5 | -25.8 | -28.8 | 29.3 |
| Utica Rome | NY | 154 | -20.7 | -17.8 | -26.7 | 32.4 | -29.2 | -32.3 | 28.4 |
| Watertown | NY | 97 | -24.2 | -20.9 | -31.6 | 31.6 | -34.1 | -37.2 | 27.8 |
| Wellsville | NY | 647 | -19.5 | -17.2 | -25.2 | 30.1 | -27.6 | -30.5 | 26.5 |
| White Plains | NY | 134 | -12.1 | -10.0 | -15.6 | 34.0 | -17.6 | -20.1 | 29.4 |
| Atlantic City | NJ | 18 | -11.3 | -9.1 | -15.8 | 35.3 | -18.0 | -20.6 | 30.5 |
| Caldwell Essex Co | NJ | 53 | -12.9 | -10.8 | -17.7 | 35.4 | -19.8 | -22.4 | 31.1 |
| Millville | NJ | 21 | -11.9 | -9.8 | -16.4 | 35.4 | -18.5 | -21.1 | 30.9 |
| New Brunswick | NJ | 26 | -12.4 | -10.2 | -16.4 | 35.7 | -18.4 | -20.9 | 31.0 |
| Newark Liberty | NJ | 2 | -11.3 | -9.4 | -14.9 | 36.8 | -16.8 | -19.1 | 32.2 |
| Trenton Mercer | NJ | 56 | -12.0 | -10.0 | -15.9 | 35.1 | -17.9 | -20.3 | 30.8 |
| Teterboro | NJ | 3 | -11.6 | -9.6 | -15.3 | 36.2 | -17.2 | -19.6 | 31.9 |
