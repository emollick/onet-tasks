# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RFP\_2026-04\_Part\_4\_Technical\_Specification.docx

[Open the file](output/RFP_2026-04_Part_4_Technical_Specification.docx) · Word document, 382 KB

#### Part 4 Technical Specification

##### 4.1 General

4.1.1 **What this Part covers.** The Design-Builder shall design, furnish, install, test and hand over a complete ground-mounted, fixed-tilt solar electric system at the Owner's water treatment plant, connected to plant account 7-4418-02. This Part sets what the System has to be and what it has to do. A "shall" placed on the System or on any equipment is a requirement on the Design-Builder.

4.1.2 **What is left to the Design-Builder.** Row count and arrangement, tilt within the limits given, string layout, inverter count within the limits given, pile section, racking type, pad type, conduit routes and all brands are the Design-Builder's choice if every requirement of this Part is met.

4.1.3 **Terms used in this Part.** These terms add to those in 1.1.

> \(a\) "Array Area" means the 320 ft x 170 ft area so marked on Sheet C‑1.
>
> \(b\) "Well Protection Zone" means the 100 ft radius around Well 3 shown on Sheet C‑1. "Main Easement" means the 20 ft easement over the 12 in. raw water main where it crosses the Array Area.
>
> \(c\) "Flood Protection Elevation" means elevation 912.5 ft (NAVD 88), which is 2 ft above the base flood elevation.
>
> \(d\) "WW‑1", "MSD", "ATS‑1", "MDP‑1", "LP‑1", "G‑1" and "HH‑2" mean the existing items so marked on Sheets E‑1 and C‑1.
>
> \(e\) "Parallel Generation Disconnect" means the AC disconnect in 4.7.3. "Production Meter" means the Cooperative's meter in 4.7.4. "System Meter" means the Owner's meter in 4.7.5.
>
> \(f\) "Integrator" means Prairie Loop Controls, the Owner's SCADA integrator.
>
> \(g\) "Delivered Energy" means the first-year energy found by 4.2.6.

4.1.4 **Codes and standards.** The Work shall comply with the codes in Table 4‑1, Rider PG‑3 (Exhibit 3), the SCADA Standards (Exhibit 4), the listing and instructions of each product, and the requirements of Shawnee County and the other authorities having jurisdiction. Where two requirements differ, the stricter one applies. Where they cannot both be met, the Design-Builder shall ask the Owner's Engineer in writing before going ahead.

4.1.5 **Design basis.** The design shall use the values in Table 4‑1.

**Table 4‑1 Design basis**

| **Item**                                | **Value**                                                                                                                                                                                                                            |
|-----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Building code and loads                 | 2021 IBC with ASCE 7-16. Array and equipment supports: Risk Category II                                                                                                                                                              |
| Electrical code                         | NFPA 70, 2023 edition (NEC)                                                                                                                                                                                                          |
| Basic wind speed                        | 109 mph (3-second gust), Exposure C                                                                                                                                                                                                  |
| Ground snow load                        | 20 psf                                                                                                                                                                                                                               |
| Seismic                                 | Site Class D, Seismic Design Category B                                                                                                                                                                                              |
| Frost depth                             | 36 in.                                                                                                                                                                                                                               |
| Extreme annual mean minimum temperature | -20°C (for maximum DC voltage)                                                                                                                                                                                                       |
| 2% annual design dry-bulb temperature   | 36°C (for conductor and equipment ratings)                                                                                                                                                                                           |
| Flood zone                              | Zone AE, base flood elevation 910.5 ft (NAVD 88). The Array Area is outside the floodway                                                                                                                                             |
| Existing grade in the Array Area        | About 909.4 to 911.6 ft (Sheet C‑1)                                                                                                                                                                                                  |
| Site elevation                          | About 910 ft. No altitude derating                                                                                                                                                                                                   |
| Soils                                   | Geotechnical Letter Report 26-0387 (Exhibit 2)                                                                                                                                                                                       |
| Electrical service                      | 480Y/277 V, 3-phase, 4-wire, 600 A, from a 300 kVA, 4.2% Z Cooperative transformer (Sheet E‑1)                                                                                                                                       |
| Service life                            | 30 years for modules, racking, foundations, pad, raceways and conductors. Inverters, meters and communications equipment may be replaced during that time and shall be reachable for replacement without removing modules or racking |

4.1.6 **Products.** All equipment shall be new, of current manufacture, and listed or certified for its use by a nationally recognized testing laboratory where a listing exists. Like items shall be the same make and model.

##### 4.2 Size, Output and Guaranteed Energy

4.2.1 **AC size.** The System nameplate shall be not less than 140 kW AC and not more than 150 kW AC. Nameplate means the sum of the real-power ratings, in kW AC, printed on the inverter nameplates. A software or plant-controller limit does not reduce it (Rider PG‑3, 2.2).

4.2.2 **DC size.** The module nameplate total at standard test conditions (STC) shall be not less than 190 kW DC and not more than 200 kW DC.

4.2.3 **Guaranteed Energy.** Each Proposer states its Guaranteed Energy on Form C. The Guaranteed Energy shall be:

> \(a\) not less than 254,912 kWh in the first year, which is 80 percent of the 318,640 kWh billed to plant account 7-4418-02 in the twelve billing months July 2025 through June 2026 (Exhibit 5); and
>
> \(b\) not more than the first-year energy from the Proposer's own model under 4.2.4.

4.2.4 **Energy model.** So that proposals can be compared, every model shall use the inputs in Table 4‑2 and shall report median (P50) first-year energy delivered at WW‑1. The model shall be made in PVsyst or an equal hourly program and the full report attached to Form C. The Design-Builder shall run it again for the final design. A change in the final design does not lower the Guaranteed Energy.

**Table 4‑2 Energy model inputs**

| **Input**                   | **Value to use**                                                                                                                                                                                                                         |
|-----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Weather                     | Typical-year file for Topeka. Multiply its irradiance by one factor so that yearly plane-of-array irradiation, before shading, is 1,742 kWh/m² at 25° tilt facing 180° true. Use that same scaled file for the tilt and azimuth proposed |
| Shading                     | 3-D model of the proposed rows, the fence, and the east hedgerow at 40 ft high, placed as on Sheet C‑1                                                                                                                                   |
| Soiling                     | 2.0%                                                                                                                                                                                                                                     |
| Module quality and mismatch | 1.5% combined                                                                                                                                                                                                                            |
| First-year degradation      | 2.0%                                                                                                                                                                                                                                     |
| DC and AC wiring to WW‑1    | Calculated for the proposed design, within the limits in 4.7.7                                                                                                                                                                           |
| Availability                | 99%                                                                                                                                                                                                                                      |
| Rear-side gain              | None. A bifacial module may be proposed, but its rear-side gain is not counted                                                                                                                                                           |
| Module and inverter data    | Manufacturer's data for the models on Form C                                                                                                                                                                                             |

4.2.5 **Measurement.** The first year is the twelve full calendar months that start on the first day of the month after Substantial Completion. Energy is measured by the System Meter. If the System Meter and the Production Meter differ by more than 1 percent in any month, the Production Meter is used for that month and the Design-Builder shall find and correct the cause.

4.2.6 **Delivered Energy.** Delivered Energy is adjusted for sunlight, up or down, and for hours lost through no fault of the Design-Builder:

> **Delivered Energy = (E + X) × (R / M)**
>
> \(a\) E is the energy delivered less the energy drawn at the meter in the first year, kWh.
>
> \(b\) X is energy added for excused hours under 4.2.7, kWh.
>
> \(c\) R is the yearly plane-of-array irradiation in the final model under 4.2.4, before shading, at the as-built tilt and azimuth, kWh/m².
>
> \(d\) M is the plane-of-array irradiation measured by the weather station in 4.9.5 over the same twelve months, kWh/m².
>
> Example: E = 246,000 kWh, X = 0, R = 1,742 and M = 1,660. Delivered Energy = 246,000 × 1,742 / 1,660 = 258,152 kWh. No other adjustment is made for temperature, snow, soiling or equipment condition.

4.2.7 **Excused hours.** Hours are excused only when the System is off or limited because of a Cooperative outage, voltage at the service meter outside ANSI C84.1 Range A, a written order from the Cooperative or the Owner, or damage the Design-Builder did not cause. For each excused hour, X is the measured irradiation for that hour times the average kWh per kWh/m² of the other hours in that month, less any energy metered in the excused hour.

4.2.8 **Missing data.** If the primary irradiance sensor is out or reads more than 3 percent different from the second sensor over a day, the second sensor is used until the primary is repaired or recalibrated. If both are out, the Owner's Engineer will select a satellite data source for the gap.

4.2.9 **First-year report.** Within 30 days after the first year ends, the Design-Builder shall give the Owner a report with monthly energy, irradiation, excused hours and the Delivered Energy calculation. The Owner will supply its recorded data. A shortfall is handled under 3.6.

##### 4.3 Site and Layout

4.3.1 **Where the System may go.** All modules, piles, fencing, the equipment pad and equipment shall be inside the part of the Array Area shaded in Figure 4‑1. That is the Array Area west of the Main Easement and outside the Well Protection Zone. Only buried conduit and the tie-in equipment at the east wall of the plant may be outside it. Figure 4‑1 is scaled from Sheet C‑1. The Design-Builder shall confirm the lines by survey before layout.

(picture: Site plan showing the buildable part of the Array Area west of the raw water main easement and outside the 100 foot well protection radius)

**Figure 4‑1 Buildable part of the Array Area**

4.3.2 **Well Protection Zone.** There shall be no piles, fence posts, trenching or other excavation, fuel or oil storage, fueling, or weed spray in the Well Protection Zone, during the Work or afterward.

4.3.3 **Raw water mains.** No pile, fence post, pad or structure shall be in the Main Easement, and the fence shall not cross it. The feeder and fiber trench to the plant has to cross the 12 in. main once, between the Array Area and the plant. At that crossing:

> \(a\) all conduits shall cross together, within 30 degrees of square to the main;
>
> \(b\) conduits shall pass above the main with at least 12 in. of clear space (the Owner's records show 4.5 ft of cover; see 3.10 for exposing the main first); and
>
> \(c\) conduit running alongside any raw water main shall stay at least 10 ft from it, measured horizontally.

4.3.4 **Construction traffic over the mains.** Equipment coming from the gravel drive crosses the 12 in. main. The Design-Builder shall use one marked crossing, protected with mats or plates designed by its engineer for the heaviest equipment used, and shall keep equipment and stored material off the mains elsewhere.

4.3.5 **Cooperative line.** No equipment, material storage or crane or pile-driver setup shall be inside the 30 ft easement for the Cooperative's 12.47 kV line.

4.3.6 **Flood elevation.** The bottom of all new electrical equipment, including disconnects, meter bases, inverters, panels, junction boxes, wire connectors and communications equipment, shall be at or above the Flood Protection Elevation. This applies at the plant wall as well as in the Array Area. Buried conductors listed for wet locations, grounding conductors and grounding electrodes may be lower. There shall be no splices below the Flood Protection Elevation.

4.3.7 **Low edge of modules.** The lowest edge of every module shall be at or above the Flood Protection Elevation and at least 30 in. above finished grade directly below it. Whichever is higher governs at each point along the row.

4.3.8 **Clear width for mowing.** The mower is a 72 in. deck behind a 60 hp tractor. There shall be at least 14 ft clear, measured horizontally between the nearest parts of one row and the next. The same 14 ft shall be kept at the ends of rows and between the array, the pad and the fence. No wire, conduit, brace or grounding conductor shall cross these clear widths above ground.

4.3.9 **No hand trimming.** The layout shall let the Owner mow under and between the rows without hand trimming. Where the deck cannot reach, such as around piles, fence posts and the pad, the Design-Builder shall install a crushed-rock mow strip over filter fabric or equal. Wire and conduit under the modules shall be above the low edge of the modules, except where they run down a pile to grade in conduit.

4.3.10 **Orientation.** Rows shall face within 5 degrees of true south at one fixed tilt between 20 and 30 degrees.

4.3.11 **Fence and gate.** One fence shall enclose the array and equipment pad. It shall match the existing plant fence: 6 ft chain link with three strands of barbed wire on top, 7 ft overall, with one 16 ft double gate. Posts shall be embedded at least 5 ft or otherwise designed against frost and clay heave. The fence and gate shall be bonded to the System ground as the NEC requires. The gate shall take the Owner's padlock.

4.3.12 **Space for a future battery.** No battery is included. The Design-Builder shall leave room for one of about 100 kW / 200 kWh:

> \(a\) a clear space on the equipment pad at least 8 ft x 10 ft, designed for a 10,000 lb unit, with 3 ft clear on all sides after the battery is in place and the working space the NEC requires;
>
> \(b\) empty conduits from that space: one 3 in. to the System AC panel, one 3 in. to the east wall of the plant beside WW‑1, and one 2 in. to the communications enclosure, each capped, labeled and with a pull string; and
>
> \(c\) one spare 3-pole space in the System AC panel.

4.3.13 **Grading and restoration.** Finished grade shall drain away from the pad and shall not pond under the array. Excess soil shall be removed from the floodplain. Disturbed ground shall be seeded with grass matching the existing cover, and ruts repaired, before Final Completion. No driveway is required.

##### 4.4 Modules

4.4.1 **Type and certification.** Modules shall be crystalline silicon, one model and one power class throughout, listed to UL 61730 and certified to IEC 61215 and IEC 61730. Power tolerance shall be zero or positive only.

4.4.2 **Hail.** The exact module model shall have passed a hail-impact test with 45 mm ice balls, done by the method of IEC 61215-2, test MQT 17, at the speed and mass that standard gives for 45 mm. The standard 25 mm test does not meet this requirement. The test shall be by a laboratory accredited to ISO/IEC 17025. The laboratory report shall show the module model, glass type and thickness, frame, ice ball size and speed, and the pass result. No module shall be purchased or installed until the Owner has accepted this report.

4.4.3 **Strength.** Module design load ratings, for the clamp or bolt positions used, shall be not less than the calculated wind and snow loads and not less than 3,600 Pa on the front and 1,600 Pa on the back. The test load shall be 1.5 times the design load.

4.4.4 **Records.** The Design-Builder shall give the Owner the factory flash-test result and serial number of every module, and a map showing which serial numbers are in each string.

##### 4.5 Inverters

4.5.1 **Type.** Inverters shall be three-phase string inverters with a 480Y/277 V output that connects without a transformer. They shall be mounted outdoors, inside the array fence. There shall be at least three, sized so that loss of any one leaves at least 60 percent of the AC nameplate in service.

4.5.2 **Certification.** Inverters shall be listed to UL 1741 including Supplement SB and certified to IEEE 1547-2018 and IEEE 1547.1-2020, Category B for voltage regulation and Category II for ride-through (Rider PG‑3, 5.1).

4.5.3 **Performance.** CEC weighted efficiency shall be not less than 97.5 percent. Inverters shall give full rated output at 36°C ambient and shall start and run at -20°C. They shall have DC ground-fault and DC arc-fault detection, a local display or status lights, and an enclosure rated Type 4X or NEMA 3R. They shall be shaded from direct sun or rated for it.

4.5.4 **Isolation.** Each inverter shall have a lockable DC disconnect and its own breaker or lockable AC disconnect, so that one can be serviced while the others run.

##### 4.6 Structures and Foundations

4.6.1 **Loads.** Racking, foundations and the pad shall be designed for dead, wind, snow, seismic, frost, swelling-clay and flood loads under the codes in Table 4‑1. Wind loads shall come from ASCE 7-16 or from a wind-tunnel study that meets ASCE 7-16, Chapter 31. Flood loads shall take standing water at the base flood elevation.

4.6.2 **Racking.** Racking shall be galvanized steel, aluminum or both, listed to UL 2703 for bonding and grounding with the module proposed. Fasteners shall be stainless steel or hot-dip galvanized, and dissimilar metals shall be isolated. Racking shall allow at least 1 in. of vertical adjustment at each pile, during construction and later.

4.6.3 **Piles.** Foundations shall be driven W-section or similar steel piles designed with the soil values in Exhibit 2. The uplift design shall:

> \(a\) apply the larger of swelling-clay uplift and frost uplift as a sustained load, and combine it with wind uplift under the code load combinations;
>
> \(b\) count no skin friction in the top 5 ft, for compression or uplift, and no end bearing;
>
> \(c\) use a factor of safety of 2.0, or 1.5 where the load tests in 4.6.6 confirm the soil values; and
>
> \(d\) use an embedment of at least 10 ft below finished grade, or more where the calculation requires it.

4.6.4 **Expected embedment.** The 10 ft minimum will not be enough. For any pile section, the swelling-clay uplift in Exhibit 2 is 650 psf x 5 ft = 3,250 lb per foot of pile perimeter. The ultimate skin friction that can be counted on a 10 ft pile is 2,850 lb per foot of perimeter, which is less even before a safety factor. Balancing the clay uplift alone, with no wind and no dead load, takes about 14.5 ft at a factor of 1.5 and about 17 ft at 2.0. Refusal on shale was found at 17.2 to 18.5 ft.

4.6.5 **Basis of the price.** The lump sum on Form A shall include piles at the design embedment on Form C, calculated with the Exhibit 2 soil values and a factor of safety of 1.5, and the load tests in 4.6.6. The unit price for added embedment applies only where the load tests show lower soil values than Exhibit 2. The unit price for rock drilling applies only to piles that refuse short of design embedment.

4.6.6 **Pile load tests.** Before production piles are driven, test piles shall be driven at three or more locations spread over the buildable area and tested in tension (ASTM D3689) and laterally (ASTM D3966) to at least 150 percent of the design load, soil uplift included. Piles shall set for seven days before tension testing. Resistance in the top 5 ft shall be kept out of the result by a sleeve or predrilled hole, or subtracted by a method in the test plan. If the tests do not confirm the Exhibit 2 values, the embedment shall be redesigned.

4.6.7 **Piles that refuse short.** The structural drawings shall include a sealed procedure for piles that refuse above design embedment, covering drilling and grouting, added piles or a stronger section. No pile shall be cut off short without written approval of the Design-Builder's structural engineer, copied to the Owner's Engineer.

4.6.8 **Pile records.** The Design-Builder shall record the location, embedment, plumbness, top elevation and driving time of every pile. Damaged galvanizing shall be repaired to ASTM A780.

4.6.9 **Corrosion.** Piles shall be hot-dip galvanized to ASTM A123 and shall have a steel allowance for a 30-year life in soil. The design shall take the zinc as gone after 12 years, followed by 18 years of steel loss at 0.5 mil per year on each exposed face. That is 9 mils per face, or 18 mils off the thickness of each flange and web. The pile shall carry full design load with this steel removed.

4.6.10 **Equipment pad.** The pad shall be reinforced concrete of at least 4,000 psi, air-entrained. It shall rest on at least 24 in. of low volume change material (PI of 15 or less) over scarified and recompacted subgrade, with turned-down edges to frost depth and bearing of not more than 1,500 psf. A pad on piles with a 6 in. void form below it may be used instead. Equipment shall be raised on stands or housekeeping curbs where needed to meet 4.3.6.

4.6.11 **Trenches.** On-site fat clay shall not be used to backfill trenches under pads or drives. Elsewhere it may be used above the bedding. Each trench shall be plugged with clay or flowable fill at the plant wall so the bedding does not carry water to the foundation.

##### 4.7 Electrical

4.7.1 **Tie-in point.** The System shall connect at one point only: the spare line-side lug pads in WW‑1, on the utility side of the MSD and ATS‑1, as a service connection under NEC 705.11. Figure 4‑2 shows the required arrangement. No conductor carrying inverter output shall connect on the load side of the MSD. A connection at MDP‑1, or anywhere on the load side of ATS‑1, would put the System in parallel with G‑1. MDP‑1 also has no room for it: under NEC 705.12 a 600 A bus fed at 600 A can take 120 A from another source, and a 150 kW AC system needs about 226 A.

4.7.2 **Service connection.** Conductors shall land on the existing spare lug pads with compression lugs. Piercing or clamp-on taps are not allowed. Overcurrent protection for these conductors shall be in or directly beside the Parallel Generation Disconnect, within 10 ft of conductor length from WW‑1, rated for service equipment, and sized at not less than 125 percent of the total inverter output current. New equipment at the service shall have a short-circuit rating of not less than 35 kA. Other equipment shall be rated not less than the fault current found in 4.7.13.

(picture: One-line diagram showing the solar system connected at the spare line-side lugs in wireway WW-1, on the utility side of the main service disconnect and transfer switch)

**Figure 4‑2 Required tie-in arrangement**

4.7.3 **Parallel Generation Disconnect.** One gang-operated AC disconnect with visible open blades shall isolate the whole System. It shall lock open with a utility padlock and be marked "PARALLEL GENERATION DISCONNECT". It shall be on or beside the east wall of the plant, outdoors, within 10 ft of the Cooperative's service meter, and reachable at all hours without passing the array fence or any other locked gate or door. The existing plant gate carries a Cooperative lock and is acceptable (Rider PG‑3, 5.4).

4.7.4 **Production Meter.** The Design-Builder shall furnish and install a CT cabinet and meter base acceptable to the Cooperative at the east wall, on the System output ahead of any other load. The Cooperative will furnish the CTs and meter. No load shall be connected between the inverters and the Production Meter. The System shall not take data from the Cooperative's meter (Rider PG‑3, 5.5).

4.7.5 **System Meter.** The Design-Builder shall furnish an Owner-owned meter at the plant end of the feeder, so that feeder losses are counted. It shall meet ANSI C12.20 accuracy class 0.5 or better with CTs to match, read energy both ways, hold its readings through a power loss, and have test switches. The Owner's existing power meter on the load side of the MSD shall stay in service and keep reading plant load only.

4.7.6 **DC circuits.** Open-circuit voltage at -20°C, calculated with the module manufacturer's temperature coefficient, shall not exceed 1,000 V or the inverter's maximum input voltage. No DC conductor shall enter or be fixed to any building. Both halves of every DC connector shall be the same make and model. DC cable shall be listed PV wire, held by metal or UV-rated supports rated for the service life. Plastic cable ties shall not be the only support.

4.7.7 **Voltage drop.** Voltage drop at full rated output shall not exceed 1.5 percent in any DC circuit from modules to inverter, and 1.5 percent from inverter terminals to WW‑1.

4.7.8 **Conductors and raceways.** Conductors on the service connection shall be copper. Aluminum may be used for other AC conductors 1/0 AWG and larger, with compression lugs. Underground conductors shall be in conduit, Schedule 40 PVC or better, with Schedule 80 PVC or galvanized steel where exposed. Cover shall be at least 24 in., with warning tape 12 in. above the conduit. Power and fiber shall be in separate conduits. Conduits entering the plant or any enclosure shall be sealed against water, and outdoor conduits and handholes shall allow for ground movement and groundwater within 3 ft of grade.

4.7.9 **Grounding and bonding.** Module frames, racking, piles, fence, pad steel and enclosures shall be bonded to one System grounding system with its own electrodes at the Array Area. This shall be connected to the existing 4/0 copper ring at the plant. The new service disconnect shall be grounded and bonded as the NEC requires for service equipment. The existing neutral-to-ground bond at the MSD and the neutral arrangement of ATS‑1 and G‑1 shall not be changed.

4.7.10 **Surge protection.** Listed surge protective devices with status indication shall be installed at the Parallel Generation Disconnect, at the System AC panel, on the DC input of each inverter, and on the power and sensor wiring of the communications equipment.

4.7.11 **Power for System controls.** The communications enclosure, its heater and the weather station shall be fed from one 120 V, 20 A circuit in plant panel LP‑1, not from the inverter output. This keeps the data working while the plant is on G‑1. The total load shall not exceed 1 kVA. It is the only System load allowed on the plant side of the MSD.

4.7.12 **Labels.** All labels the NEC requires shall be engraved or UV-stable and fixed with screws or rivets where the enclosure allows. In addition:

> \(a\) a permanent placard at the Cooperative's service meter shall show the location of the Parallel Generation Disconnect and of each power source, including G‑1;
>
> \(b\) the MSD and WW‑1 shall be marked to warn that opening the MSD does not disconnect the System and that WW‑1 is energized from two sources; and
>
> \(c\) every inverter, panel, disconnect, string and conduit end shall carry the name used on the record drawings.

4.7.13 **Electrical studies.** The Design-Builder shall prepare a short-circuit, coordination and arc-flash study covering the new equipment, WW‑1 and the MSD, using fault data from the Cooperative, and shall install the arc-flash labels. The study shall not require a change to the MSD settings without the Owner's written approval.

##### 4.8 Operation with the Cooperative and the Generator

4.8.1 **Generator.** The plant shall run on G‑1 exactly as it does today. The System shall never operate in parallel with G‑1. The Design-Builder shall make no change to G‑1, ATS‑1, their wiring, controls, settings or timing. No control signal between them and the System shall be needed for this requirement to be met.

4.8.2 **Inverter settings.** Volt-VAR and volt-watt functions shall be on, using the IEEE 1547-2018 Category B default curves. All other functions shall be at default unless the Cooperative's approval letter says otherwise. Settings shall be password protected, and a settings report from each inverter shall be given to the Cooperative and the Owner (Rider PG‑3, 5.2).

4.8.3 **Power quality.** Harmonics shall be within the limits of IEEE 1547-2018. The System shall not push voltage at the service meter outside ANSI C84.1 Range A.

4.8.4 **Required response.** The System shall act as shown in Table 4‑3 by itself, with no operator action and with SCADA off line.

**Table 4‑3 Operating conditions and required System response**

| **Condition**                                                               | **What the plant does today**                                         | **What the System shall do**                                                                                                                          |
|-----------------------------------------------------------------------------|-----------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Normal utility power                                                    | Runs on the Cooperative through ATS‑1                                 | Run in parallel with the Cooperative and send any excess to its lines                                                                                 |
| 2\. Utility power lost                                                      | ATS‑1 starts G‑1 after 3 seconds and transfers. The plant runs on G‑1 | Stop energizing the Cooperative's system and WW‑1 within 2 seconds, and stay off                                                                      |
| 3\. Utility power returns while the plant is still on G‑1                   | ATS‑1 waits 15 minutes, then transfers back                           | Stay off until voltage and frequency have been normal for at least 300 seconds. It may then restart, because it is connected only to the utility side |
| 4\. Monthly generator exercise, first Monday, 9 a.m., utility power present | Runs on G‑1 through ATS‑1                                             | Keep running on the utility side, with no effect on G‑1 or ATS‑1                                                                                      |
| 5\. MSD open, utility power present                                         | Runs on G‑1                                                           | Same as condition 4                                                                                                                                   |
| 6\. Parallel Generation Disconnect open                                     | No change                                                             | Be fully isolated from the Cooperative and the plant                                                                                                  |
| 7\. System fault, or gateway or SCADA off line                              | No change                                                             | Continue or shut down safely by itself, with no effect on plant power, pumps or controls                                                              |

4.8.5 **Application to the Cooperative.** The Design-Builder shall prepare Form PG‑3A and its attachments for the Owner's signature and file them under 3.3. No System equipment shall be connected to the service before the Cooperative's written approval. The System shall not run in parallel, except for tests the Cooperative has agreed to, before its written permission to operate.

##### 4.9 SCADA and Monitoring

4.9.1 **Division of work.** The Design-Builder shall supply the meters, sensors, one gateway, its register map, and the fiber to the patch panel in SCADA Room 106. The Integrator will do the PLC program, HMI screens, historian, alarm dialer and the connection to the plant network switch under its own contract. The Design-Builder shall not connect a laptop or any other device to the Owner's SCADA computers or network.

4.9.2 **SCADA Standards.** The System shall meet Exhibit 4. Points that bear most on price are:

> \(a\) one Modbus TCP gateway for the whole System, acting as server (Standards 3 and 4);
>
> \(b\) read-only data. The PLC will send no command to the System (Standard 7);
>
> \(c\) no internet path of any kind from a device on the plant network (Standard 8). Any vendor portal shall use its own cellular modem on a separate network under Standard 9;
>
> \(d\) 60-minute UPS for the gateway and communications equipment (Standard 14); and
>
> \(e\) NEMA 4X, lockable, heated outdoor enclosures (Standard 16).

4.9.3 **Network address.** The Owner will give the successful Proposer the gateway address and other network details after award. The Design-Builder shall not put them in any drawing or file sent to others.

4.9.4 **Fiber.** The Design-Builder shall run single-mode OS2 fiber, at least 6 strands, from the communications enclosure to HH‑2 and through the existing spare 2 in. conduit to a patch panel in SCADA Room 106. A pull string shall be left in the conduit. All strands shall be terminated and tested. Data from the meter and switches at the east wall shall also reach the gateway by fiber. Sensor leads from the array to the pad may be shielded copper up to 100 ft long.

4.9.5 **Weather station.** The weather station shall have:

> \(a\) a primary plane-of-array pyranometer, ISO 9060:2018 Class A, and a second plane-of-array sensor of Class B or better, each with a current calibration certificate and mounted at the array tilt and azimuth, free of shade;
>
> \(b\) ambient temperature and back-of-module temperature sensors; and
>
> \(c\) a wind speed sensor.

4.9.6 **Points.** The gateway shall provide the points in Table 4‑4. INV and nn mean that the point is repeated for each inverter, INV01, INV02 and so on. With three inverters there are 51 tags. Final alarm limits and packed status words shall be shown in the register map. No solar alarm is P1, because loss of the System does not threaten water supply.

**Table 4‑4 Required SCADA points**

[TABLE]

4.9.7 **Owner's data.** The Owner shall be able to see and keep all production data with no subscription, license fee, vendor account or internet connection. The gateway shall store at least 13 months of 15-minute data for every analog and energy point and shall export it locally as CSV files. If a vendor portal is offered, the System and its warranties shall not depend on it.

##### 4.10 Limits on Construction

4.10.1 **Plant shutdowns.** A plant shutdown is any time WW‑1, the MSD, ATS‑1 or MDP‑1 is de-energized for the Work, whether or not the Owner runs the plant on G‑1 during that time. The Design-Builder shall need no more than two plant shutdowns in total, including any for testing. Each shall:

> \(a\) last not more than 4 hours from the opening of the first device to the return of normal utility power;
>
> \(b\) fall entirely between 8 a.m. and 2 p.m. on a weekday that is not a holiday, and not on the first Monday of a month, when G‑1 is exercised;
>
> \(c\) have at least 7 days' written notice to the Owner, and the notice the Cooperative needs to open its transformer; and
>
> \(d\) follow a written plan accepted under 4.12 that lists each step, its time, the people and material on hand, and a back-out point early enough to restore power within the 4 hours.

4.10.2 **Use of the shutdowns.** All work that can be done with the plant running shall be done beforehand. G‑1 and ATS‑1 shall stay ready to run during every shutdown and shall not be locked out. The Owner may put off a shutdown for low storage, high demand, severe weather or a water quality problem, and that shutdown will not count against the two.

4.10.3 **Access to the plant.** Work inside the plant is limited to Electrical Room 104 and SCADA Room 106, for the LP‑1 circuit, the fiber and labels. It shall be by appointment with an Owner escort. The Design-Builder's people shall not enter the filter or chemical areas.


… (the rest is in the original file)
