# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-04-15\_Harrison\_EHS\_requirements\_WB-3.eml

[Open the file](inputs/2026-04-15_Harrison_EHS_requirements_WB-3.eml) · email, 2 KB

```
From: Rosemary Harrison <rharrison@coburgridgemw.com>
To: Astrid Burke <aburke@coburgridgemw.com>
Cc: Zachary Smith <zsmith@coburgridgemw.com>
Date: Wed, 15 Apr 2026 10:22:00 -0700
Subject: EHS requirements for the KOH spec

Astrid, Zach,

These need to be in PS-031. I walked WB-1, WB-3 and SH-1 with Brian on Monday and this is what we agreed.

PPE
- Hot KOH, loading, looking, unloading, sampling: splash goggles with face shield, neoprene apron, neoprene gauntlets over nitrile, closed shoes with covers.
- Mixing or draining KOH: same, plus a second trained person in the room.
- 1 % HF: splash goggles with face shield, apron, neoprene gauntlets over nitrile. Second trained person in the room. Check that the calcium gluconate gel at WB-1 is in date before you start.
- HCl dip: same PPE as KOH.
- IPA: goggles and nitrile gloves.

KOH
- Cold DI in the tank first, then the 45 % stock, slowly. Never the other way. Heater off until the mix is done.
- The etch gives off hydrogen. WB-3 exhaust has to read in its normal range on PG-2 before wafers go in. No ignition sources at the bench.
- No aluminum anywhere near it.

Keep apart
- HF and HCl stay at WB-1. No acid goes to WB-3. Wafers get their full DI rinse before they cross from one bench to the other.
- IPA stays at SH-1. No IPA at WB-3 when the bath is above room temperature.
- Wafers have to be visibly dry before they go in the oven. No IPA-wet cassettes in there.

Waste
- Spent KOH: heater off, cool below 40 °C, drain to the HDPE carboy marked Waste Potassium Hydroxide, D002. Nothing to the floor or sink drain.
- HF and HCl each have their own HDPE carboy at WB-1. IPA goes in the flammable solvent can at SH-1.

Exposure
- KOH or HCl on skin or in eyes: 15 min at the shower or eyewash, then medical care.
- HF, any contact, even if it does not hurt: rinse 5 min, calcium gluconate gel on skin, call 911, then me. For eyes, rinse 15 min and do not use the gel. Dilute HF may not hurt for hours.
- Spill over 1 L of any of these: clear the room, pull the alarm at the east door, call me at ext. 118.

Rosemary Harrison
EHS Coordinator
Coburg Ridge Microwindows, Inc.
```

## 2026-04-15\_Jones\_PS-031\_document\_number.eml

[Open the file](inputs/2026-04-15_Jones_PS-031_document_number.eml) · email, 2 KB

```
From: Karen Jones <kjones@coburgridgemw.com>
To: Zachary Smith <zsmith@coburgridgemw.com>
Cc: Astrid Burke <aburke@coburgridgemw.com>, Patrick McCoy <pmccoy@coburgridgemw.com>
Date: Wed, 15 Apr 2026 15:47:00 -0700
Subject: PS-031 number and document list

Zach,

Your number is PS-031 Rev A, title "KOH membrane release etch", change request DCR-26-014. Use PS-TMP-01 Rev B. PS-022 Rev C is a good one to look at for how much detail we expect.

Leave the status as DRAFT, the effective date blank and the signature lines empty. I fill those in at release. Approvers are Astrid (process engineering), Patrick (production), Rosemary (EHS) and me (quality).

Documents you will want to call out:

PS-014   LPCVD low-stress nitride deposition
PS-022   Backside nitride window etch (the step before)
PS-035   Cleave, sort and pack (the step after)
PL-KOH   Window parts list, issue 6
WI-104   Ellipsometer, film thickness
WI-109   Optical microscope, critical dimensions
WI-112   Stylus profilometer
WI-118   SEM inspection of windows
F-210    Lot traveler
F-231    Wet bath log
QP-008   Nonconforming material

F-231 already has columns for density, zone temperature, coupon depth, hours since mixing and running silicon total, so no new form is needed. Lot records are kept 7 years.

If you have a question for a reviewer, leave it as a Word comment at that spot.

Karen Jones
Quality and Document Control
Coburg Ridge Microwindows, Inc.
```

## Burke\_KOH\_process\_notes\_2026-04-14.docx

[Open the file](inputs/Burke_KOH_process_notes_2026-04-14.docx) · Word document, 38 KB

**KOH membrane etch on WB-3: process notes for PS-031**

A. Burke, 14 Apr 2026. Run numbers refer to the March workbook.

##### What it covers

100 mm (100) double-side polished wafers with low-stress nitride on both sides, back nitride already opened to PS-022. 200 µm and 381 µm silicon only. We have not run 525 µm on WB-3, so MW-X200-3000 stays out of Rev A.

##### Settings I have decided

- KOH 30.0 wt%, limits ± 1.0 wt%. Check by density with DM-02. Give the operators the density limits, not just wt%.

- 80.0 °C, limits ± 0.5 °C, measured at the cassette with TC-14. The controller display reads higher than the cassette, so give the controller set point too. It is on the Temp map tab.

- After loading, the zone dips. It has to be back inside limits within 10 min.

- Circulator on, FI-1 in its normal range, lid closed.

- 200 µm wafers: every other slot, 12 per cassette at most. 381 µm: every slot, 25 at most. One wafer thickness per load.

- Over-etch 10 min after the last window in the cassette clears. 20 min is the most we allow.

##### Numbers to work out from the March data

- Etch rate: mean of the good runs on a fresh bath at 30 % and 80 °C (bath within 0.1 of each). KB-02 is out, the circulator valve was shut. Limits are ± 5 % of the mean.

- Coupon check before each lot: one nitride-masked coupon, same HF strip and rinse as the wafers, then 30 min in the bath. Five depths, take the mean. Turn the rate limits into a depth in µm so nobody has to divide at the bench.

- First look time, for 200 and 381 µm: 90 % of nominal thickness at the mean rate, rounded down to 5 min. Wafers stay put until then.

- Stop time, for 200 and 381 µm: thickest wafer allowed, at the lowest rate allowed, rounded up to 5 min. If windows are not clear by then something is wrong.

- Silicon limit for the bath: total grams dissolved in 20 L when the rate is down 5 % from the mean. Read it off the Bath life tab, round down to 10 g. Operators add up grams from the parts list. A lot does not start if it would take the bath past the limit.

- Bath age limit is 120 h from mixing. We have no data past that.

- Bath mix for 20.0 L from the 45 % stock, by weight to 0.1 kg. Densities are on the WB-3 sheet.

##### Sequence

> 1\. Incoming check: traveler, supplier thickness (200 ± 10 or 381 ± 15 µm), nitride, opening size, resist gone, no scratches through the nitride. There is no hold time limit after RIE, because the oxide strip comes right before KOH.
>
> 2\. Bath check: level at the line, density, zone temperature, hours, silicon total, coupon depth. All good before wafers get wet.
>
> 3\. Oxide strip at WB-1: 1 % HF, room temperature, 60 s. Openings should shed water when done. If they do not, repeat once. DI overflow rinse 5 min. Nitride loss in this dip is too small to measure. Wafers go into the KOH within 30 min or get stripped again.
>
> 4\. Preheat in the WB-3 side tank, DI at 75 °C ± 5 °C, 5 min. Without it the bath drops 2 °C and takes 20 min to come back.
>
> 5\. KOH. Start the clock when the cassette goes in. Vertical, opened side facing the circulator outlet. Log zone temperature every 30 min.
>
> 6\. From first look time: lift the cassette over the light panel, 60 s at most, and look. Dark = thick silicon. Red or orange glow = a few µm left. Clear = through. Look every 10 min until the first red, then every 5 min. Bubbles in the openings also stop when a window is through. Ignore windows in the 3 mm edge zone.
>
> 7\. When every window is clear, write the time down and start the 10 min over-etch.
>
> 8\. Move straight to the WB-3 rinse tank while wet. DI overflow, 10 min, no spray and no dump rinse. From here on the windows break easily.
>
> 9\. WB-1: HCl dip, 1 part 37 % HCl to 9 parts DI, room temperature, 5 min. Takes off potassium and iron. Then DI overflow 10 min.
>
> 10\. SH-1: two IPA soaks, 5 min each in separate tanks. Lift slowly, about 1 cm/s, wafers vertical. Air dry in the hood 15 min, then vented oven at 80 °C for 10 min. No nitrogen gun, no spin dryer, no vacuum wand on the window area. See the Drying tab.

Between lots: top up with DI to the line at temperature, circulate 15 min, check density again.

##### Inspection

- Intact windows: every wafer on the light table. 90 % or more per wafer. Lower than that, hold the wafer.

- Window size: WI-109, center and 4 edge chips, first and last wafer in the cassette. Limits on the parts list.

- Nitride thickness: WI-104, 5 points on the silicon frame, front side, one wafer from the middle of the cassette. Limits on the parts list.

- Silicon left in corners: WI-118, 5 kV, one window chip from the middle wafer, all four corners. Nothing over 1 µm. The chip is scrap afterwards.

##### When things go wrong

- Density high: add DI in 0.2 L steps. Density low: add 45 % stock in 0.2 kg steps. Circulate 15 min and check again.

- Coupon depth low or high: check temperature, density and FI-1, then run a second coupon. Still out: change the bath if it is low, call me if it is high.

- Zone temperature outside ± 0.5 °C but within ± 2 °C during an etch: correct the set point, log it, carry on. If it went high, start looking 30 min early.

- More than 2 °C out, circulator stopped, or heater tripped for more than 5 min: pull the wafers, rinse, keep them wet in DI, call me.

- Not clear at stop time: pull, rinse, keep wet in DI, hold the lot and call me. Do not keep etching.

- Windows broken at one slot or along one edge: finish the lot, note the slots, check the cassette for damage.

## EQ-WB3\_KOH\_bench\_data\_sheet\_iss2.pdf

[Open the file](inputs/EQ-WB3_KOH_bench_data_sheet_iss2.pdf) · PDF, 38 KB

```
--- page 1 of 2 ---
WB-3 heated KOH bench: equipment data sheet
Coburg Ridge Microwindows, Inc. | EQ-WB3 issue 2, 2 March 2026 | Prepared by Brian Cole, Facilities
Side tank
DI preheat, 12 L
R-1 rinse tank
DI overflow, 15 L
Main KOH tank, 20.0 L
Fill line 20.0 L
Cassette
Heater
TIC-1
TC-14
P
Circulator, V-3, FI-1
Light
panel
Lip exhaust, PG-2
Front view, not to scale
Main tank
Asset
WB-3, serial WP-1187, installed 21 January 2026, Bay 2
Tank
PFA liner in polypropylene shell. Holds one 25-slot PFA cassette for 100 mm wafers, with PFA
handle
Volume
20.0 L at the fill line, filled cold. 22 L is the rim
Heater and controller
3 kW, PFA sheathed. TIC-1 senses beside the heater. 20 °C to 80 °C in 70 min. Allow 30 min to
settle
Cassette probe
TC-14, PFA-sheathed type T, hung in the cassette zone. Reads to 0.1 °C. Calibration due 11
September 2026
Circulator
Magnetic drive pump, valve V-3. Flow on FI-1, normal 7 to 9 L/min. Enters on the left side, leaves
on the right
Exhaust
Lip exhaust. PG-2 normal 0.20 to 0.35 in. w.c. Heater and pump trip below 0.15 in. w.c.
Interlocks
Heater off below 18 L, and above 90 °C on TIC-1
Water loss at 80 °C
0.08 L/h lid closed, 0.6 L/h lid open
Drain
V-5 to carboy. Liquid shall be below 40 °C
Other stations on the bench
Side tank
Polypropylene, 12 L, DI water. Own controller, 30 °C to 80 °C
R-1 rinse tank
DI overflow from below, 4 L/min. No spray bar
Light panel
White LED behind sealed polypropylene window, above the drip deck. For looking at wafers in
the cassette
Materials
Can be used in hot KOH
PFA, PTFE, FEP, natural polypropylene
Keep out of hot KOH
Aluminum, glass and quartz, PVDF, polycarbonate, Viton
Gauges and supplies for this bench
Density meter DM-02
Handheld, 2 mL sample. Display is corrected to 15 °C. Sample shall be below 30 °C when
measured, so cool it in a closed polypropylene tube first. Reads to 0.0001 g/mL

--- page 2 of 2 ---
Scale SC-07
30 kg by 0.01 kg, at the chemical store
KOH stock
45.0 wt% potassium hydroxide in water, semiconductor grade, 4 L HDPE bottles, 5.8 kg net
DI water
18 MΩ·cm, drop at the left of the bench
Density of KOH in water at 15 °C
KOH, wt%
Density, g/mL
KOH, wt%
Density, g/mL
26
1.2489
32
1.3117
28
1.2695
34
1.3331
29
1.2800
40
1.3991
30
1.2905
44
1.4443
31
1.3011
45
1.4558
```

## PL-KOH\_window\_parts\_list\_iss6.xlsx

[Open the file](inputs/PL-KOH_window_parts_list_iss6.xlsx) · Excel workbook, 7 KB

**Sheet: KOH parts**

| Window parts that go through KOH release |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Parts list PL-KOH, issue 6, 8-Apr-2026, J. Ortega. 100 mm wafers, low-stress LPCVD nitride on both sides. One membrane per window, cleave grooves on the same mask layer. |   |   |   |   |   |   |   |   |   |   |   |
| Mask opening = opening in the back nitride after RIE. Si per wafer = mean weight loss per wafer from the March runs, windows plus grooves. |   |   |   |   |   |   |   |   |   |   |   |
| Part | Description | Drawing | Wafer thickness, µm | Thickness tolerance, ± µm | Nitride before KOH, nm | Nitride after KOH, nm | Mask opening, µm (± 3) | Window size after KOH, µm | Chips per wafer | Si removed per wafer, g | Status |
| MW-T20-0250 | TEM, 1 window, 0.25 mm | DWG-1101 C | 200 | 10 | 22.0 ± 1.0 | 20 ± 2 | 525 | 250 ± 20 | 860 | 0.12 | Released |
| MW-T50-0500 | TEM, 1 window, 0.50 mm | DWG-1104 D | 200 | 10 | 52.0 ± 1.5 | 50 ± 3 | 775 | 500 ± 20 | 860 | 0.22 | Released |
| MW-T50-0100-9 | TEM, 3 x 3 windows, 0.10 mm | DWG-1109 A | 200 | 10 | 52.0 ± 1.5 | 50 ± 3 | 375 | 100 ± 20 | 860 | 0.28 | Released |
| MW-X100-1000 | X-ray, 1 window, 1.0 mm | DWG-1202 B | 381 | 15 | 103 ± 2 | 100 ± 5 | 1530 | 1,000 ± 30 | 240 | 0.43 | Released |
| MW-X100-1500 | X-ray, 1 window, 1.5 mm | DWG-1203 B | 381 | 15 | 103 ± 2 | 100 ± 5 | 2030 | 1,500 ± 30 | 240 | 0.75 | Released |
| MW-X200-2000 | X-ray, 1 window, 2.0 mm | DWG-1207 A | 381 | 15 | 203 ± 4 | 200 ± 8 | 2530 | 2,000 ± 30 | 240 | 1.18 | Released |
| MW-X200-3000 | X-ray, 1 window, 3.0 mm | DWG-1210 A | 525 | 20 | 203 ± 4 | 200 ± 8 | 3735 | 3,000 ± 40 | 120 |   | Development. Not run on WB-3 yet |

## PS-022\_RevC\_backside\_nitride\_window\_etch.pdf

[Open the file](inputs/PS-022_RevC_backside_nitride_window_etch.pdf) · PDF, 131 KB

```
--- page 1 of 4 ---
Coburg Ridge Microwindows, Inc.
PS-022  Rev C
Status: RELEASED
Backside nitride window etch process specification
Document no.
Revision
Change request
Effective date
PS-022
C
DCR-26-004
9 Feb 2026
Approval
Name
Signature
Date
Process engineering
Astrid Burke
A. Burke
5 Feb 2026
Production
Patrick McCoy
P. McCoy
6 Feb 2026
EHS
Rosemary Harrison
R. Harrison
6 Feb 2026
Quality
Karen Jones
K. Jones
9 Feb 2026
1  Purpose and scope
This specification controls the reactive ion etch that opens the back nitride on 100 mm window wafers. The 
openings set the size of the windows that KOH later etches through the silicon.
It covers low-stress LPCVD silicon nitride from 20 nm to 200 nm on 200 µm, 381 µm and 525 µm silicon, etched on 
RIE-2. It does not cover lithography (PS-019) or front side patterning.
2  Applicable documents
Number
Title
PS-014
LPCVD low-stress nitride deposition
PS-019
Backside contact lithography
PL-KOH
Window parts list
WI-104
Ellipsometer, film thickness
WI-109
Optical microscope, critical dimensions
WI-112
Stylus profilometer
F-210
Lot traveler
QP-008
Nonconforming material
3  Terms
Back side: the side with the resist pattern, opposite the laser-marked side. Opening: width of the cleared nitride 
square, measured at the nitride edge after resist strip. Recess: depth etched into the silicon under the opening.
4  Equipment and materials

RIE-2 parallel plate etcher with 150 mm quartz carrier and 100 mm pocket ring

Trifluoromethane (CHF3), 99.99 %, and oxygen, 99.995 %

Plasma asher PA-1

Optical microscope OM-3, ellipsometer EL-1, profilometer SP-2

Positive resist remover in tank S-2, solvent hood SH-1

Wafers shall be handled with PTFE-tipped tweezers inside the 3 mm edge zone only.
5  Safety

CHF3 is an asphyxiant. The gas cabinet exhaust alarm shall be clear before the CHF3 valve is opened.
Printed copies are for reference only. Check the revision on the server before use.    Page 1 of 4

--- page 2 of 4 ---
Coburg Ridge Microwindows, Inc.
PS-022  Rev C
Status: RELEASED

The chamber may hold fluorinated residue after venting. Nitrile gloves shall be worn when hands enter the 
chamber.

Resist remover is combustible and irritates skin. Splash goggles, apron and nitrile gloves shall be worn at S-2.
6  Incoming requirements
Characteristic
Requirement
Check
Back resist
1.3 µm ± 0.1 µm, hard baked, no pinholes
Traveler, visual
Front resist
Full coat, no scratches
Visual, each wafer
Nitride thickness
Within "Nitride before KOH" on PL-KOH
Traveler (WI-104)
Hold time after hard bake
72 h maximum
Traveler
7  Process parameters
Parameter
Target
Lower limit
Upper limit
How checked
How often
If out of limits
CHF3 flow
45 sccm
43 sccm
47 sccm
MFC-1 display
Each run
Abort, call 
engineering
O2 flow
5.0 sccm
4.7 sccm
5.3 sccm
MFC-2 display
Each run
Abort, call 
engineering
Pressure
40 mTorr
38 mTorr
42 mTorr
Baratron display
Each run
Abort, call 
engineering
RF power
150 W
145 W
155 W
RF display
Each run
Abort, call 
engineering
DC bias
310 V
280 V
340 V
RIE-2 log
Each run
Finish run, run a 
rate check
Nitride etch rate
38 nm/min
35 nm/min
41 nm/min
Monitor wafer, 60 
s, WI-104
Start of each 
shift
Clean chamber 20 
min, repeat. Still 
out: stop
Table 7-2. Etch time by nitride thickness. Time is nominal thickness at 38 nm/min plus 30 %, rounded to the 
nearest 5 s.
Nitride before etch
Etch time
Longest recess allowed
22 nm
45 s
0.3 µm
52 nm
105 s
0.3 µm
103 nm
210 s
0.3 µm
203 nm
415 s
0.3 µm
8  Procedure
8.1  Setup
8.1.1
Check that the RIE-2 base pressure is below 2 × 10⁻⁵ Torr.
8.1.2
Run recipe CLEAN-O2 for 10 min with the empty carrier.
8.1.3
Run the monitor wafer for 60 s. Measure the nitride before and after at 5 points (WI-104).
8.1.4
Compare the rate with Table 7-1. Write it on F-210.
8.2  Etch
8.2.1
Load one wafer, back side up, flat to the pin.
8.2.2
Select recipe NITOPEN and set the time from Table 7-2.
Printed copies are for reference only. Check the revision on the server before use.    Page 2 of 4

--- page 3 of 4 ---
Coburg Ridge Microwindows, Inc.
PS-022  Rev C
Status: RELEASED
8.2.3
Start the recipe. Read flows, pressure, power and bias 15 s after ignition and record them on F-210.
8.2.4
Unload the wafer. Look for an even gray silicon color in the openings. Any purple, gold or green tint is 
nitride left behind. See section 10.
8.2.5
Repeat for the rest of the lot.
8.3  Resist strip
8.3.1
Ash in PA-1 for 4 min at 200 W, back side up.
8.3.2
Soak in resist remover at S-2, 10 min at 60 °C.
8.3.3
Rinse in DI water for 5 min and spin dry. The wafers are still solid at this step and can be spun.
8.3.4
Place the lot in a clean 25-slot box, laser mark to the front.
9  Inspection and acceptance
Characteristic
Method
Sample
Limits
Opening size
WI-109, 20x, center and 4 edge 
sites
2 wafers per lot
PL-KOH mask opening ± 3 
µm
Silicon recess
WI-112, 3 sites
1 wafer per lot
0.3 µm maximum
Nitride left in openings
Microscope, bright field
Every wafer, 5 fields
None
Scratches through front or 
back nitride
Bright light, visual
Every wafer
None, 3 mm edge zone not 
counted
10  Out-of-control actions
What is seen
What to do
Nitride left in openings
Etch again for 20 % of the Table 7-2 time, one time only. Still there: hold the lot under 
QP-008.
RF or gas fault during etch
Record the elapsed time. Hold the wafer. Call process engineering before any more 
etching.
Opening out of limits
Hold the lot under QP-008. Do not send it to KOH.
Scratch through nitride
Mark the wafer on F-210 and pull it from the lot. KOH will etch a pit at the scratch.
11  Records
F-210: monitor rate, recipe, time, run readings, opening size, recess, wafers pulled. Keep with the lot file for 7 
years.
12  Revision history
Rev
Date
DCR
Change
By
A
14 Aug 2024
DCR-24-019
First release
A. Burke
B
3 Mar 2025
DCR-25-007
Added 200 nm nitride
A. Burke
C
9 Feb 2026
DCR-26-004
Rate limits tightened after chamber rebuild. 525 
µm wafers added.
A. Burke
Printed copies are for reference only. Check the revision on the server before use.    Page 3 of 4

--- page 4 of 4 ---
Coburg Ridge Microwindows, Inc.
PS-022  Rev C
Status: RELEASED
Appendix A  Basis for limits
Parameter
Value in section 7 or 9
Basis (run, calculation, drawing or decision)
Nitride etch rate
38 nm/min, 35 to 41
Mean of runs R2-211 to R2-219, 37.9 nm/min. Limits are ± 
8 %, so the 30 % over-etch still clears the thickest nitride at 
the lowest rate.
Etch time
Table 7-2
Nominal thickness ÷ 38 nm/min × 1.30. Example: 52 ÷ 38 × 
60 × 1.30 = 107 s, set to 105 s.
Flows, pressure, power
Table 7-1
Tool repeatability from R2-211 to R2-219. Engineering 
decision, A. Burke, 28 Jan 2026.
Silicon recess
0.3 µm maximum
Under 0.1 % of wafer thickness for 381 µm. No effect on 
KOH time.
Opening size
± 3 µm
DWG-1101 to DWG-1210, note 4.
Printed copies are for reference only. Check the revision on the server before use.    Page 4 of 4
```

## PS-TMP-01\_RevB\_process\_spec\_template.docx

[Open the file](inputs/PS-TMP-01_RevB_process_spec_template.docx) · Word document, 39 KB

*Template PS-TMP-01 Rev B, 8 Sep 2025, K. Jones. Blue italic text is guidance. Delete it before you send the draft round.*

| **Document no.** | **Revision** | **Change request** | **Effective date**    |
|------------------|--------------|--------------------|-----------------------|
| *PS-XXX*         | *X*          | *DCR-YY-NNN*       | *Blank until release* |

| **Approval**        | **Name** | **Signature** | **Date** |
|---------------------|----------|---------------|----------|
| Process engineering |          |               |          |
| Production          |          |               |          |
| EHS                 |          |               |          |
| Quality             |          |               |          |

#### Writing rules

*• "Shall" marks a requirement. "Should" marks advice. Do not use "must", "will" or "try to" for requirements.*

*• Every controlled parameter gets a target, a lower and upper limit, how it is checked, how often, and what the operator does when it is out. No "approximately" on a controlled parameter.*

*• Give units every time. SI, except where the gauge on the tool reads something else.*

*• One action per step. Say which tool, tank or form. Number steps 8.1, 8.2 and so on so that the traveler can point to them.*

*• Put a warning before the step it applies to, not after.*

*• Every limit shows up in Appendix A with where it came from: run number, calculation, drawing or engineering decision.*

*• Refer to other documents by number. Do not copy their content in.*

#### 1 Purpose and scope

*What the process does, which parts, wafer thicknesses and tools it covers, and what it does not cover.*

#### 2 Applicable documents

*Number and title. Upstream and downstream specs, work instructions, forms.*

#### 3 Terms

*Only terms an operator could get wrong. Say where a temperature or thickness is measured.*

#### 4 Equipment and materials

*Tool asset numbers, fixtures, gauges, chemicals with grade and concentration. List materials that shall not touch the process.*

#### 5 Safety

*Hazards of this process, PPE by task, segregation, waste, what to do after exposure.*

#### 6 Incoming requirements

*Condition of the wafers on arrival, and the hold time from the last step.*

#### 7 Process parameters

*All controlled numbers live here. Section 8 points to this table. Add tables by part or wafer thickness as needed.*

| **Parameter** | **Target** | **Lower limit** | **Upper limit** | **How checked** | **How often** | **If out of limits** |
|---------------|------------|-----------------|-----------------|-----------------|---------------|----------------------|
|               |            |                 |                 |                 |               |                      |
|               |            |                 |                 |                 |               |                      |
|               |            |                 |                 |                 |               |                      |

#### 8 Procedure

*Setup, process, rinse and dry, shutdown. Use second-level headings.*

#### 9 Inspection and acceptance

*Characteristic, method, sample, limits. Limits by part number where they differ.*

#### 10 Out-of-control actions

*What the operator sees, what to do with the lot, who to call. Nonconforming lots go through QP-008.*

#### 11 Records

*What is written down, on which form.*

#### 12 Revision history

| **Rev** | **Date** | **DCR** | **Change** | **By** |
|---------|----------|---------|------------|--------|
|         |          |         |            |        |

#### Appendix A Basis for limits

| **Parameter** | **Value in section 7 or 9** | **Basis (run, calculation, drawing or decision)** |
|---------------|-----------------------------|---------------------------------------------------|
|               |                             |                                                   |
|               |                             |                                                   |
|               |                             |                                                   |

## WB3\_KOH\_characterization\_2026-03.xlsx

[Open the file](inputs/WB3_KOH_characterization_2026-03.xlsx) · Excel workbook, 18 KB

**Sheet: Runs**

| WB-3 KOH bath characterization - run log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Z. Smith / A. Burke, March 2026. Coupon = bare (100) Si with nitride mask, 30 min in the cassette zone before the wafers go in. Depth by stylus profilometer (WI-112), 5 sites. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fresh = first use of a newly mixed bath. Zone temp = probe TC-14 at the cassette, not the controller display. Wafer thickness = mean of the lot. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Bath | Fresh bath? | KOH, wt% | Density at 15 °C, g/mL | Controller set, °C | Zone temp, °C | Coupon 1, µm | Coupon 2, µm | Coupon 3, µm | Coupon 4, µm | Coupon 5, µm | Etch rate, µm/min | Part | Wafers |
| KB-01 | 2026-03-03 | BX-01 | Y | 30.1 | 1.2916 | 76.4 | 75 | 26.7 | 26.6 | 26.8 | 26.5 | 26.8 | 0.8893 |   |   |
| KB-02 | 2026-03-04 | BX-02 | Y | 30 | 1.2905 | 81.5 | 80 | 32.4 | 31.4 | 32.8 | 31.4 | 32.6 | 1.0707 |   |   |
| KB-03 | 2026-03-05 | BX-03 | Y | 30.1 | 1.2916 | 81.5 | 80 | 35.1 | 35.1 | 35.3 | 35.5 | 35.1 | 1.174 | MW-T50-0500 | 12 |
| KB-04 | 2026-03-06 | BX-03 | N | 30.2 | 1.2926 | 81.5 | 80.1 | 35.6 | 35.3 | 35.4 | 35.6 | 35.4 | 1.182 | MW-T20-0250 | 12 |
| KB-05 | 2026-03-10 | BX-04 | Y | 28 | 1.2695 | 81.5 | 80 | 36.6 | 36.3 | 36.4 | 36.5 | 36.4 | 1.2147 | MW-T50-0500 | 4 |
| KB-06 | 2026-03-11 | BX-05 | Y | 32 | 1.3117 | 81.5 | 80 | 34.4 | 34.3 | 34.4 | 34.5 | 34.3 | 1.146 | MW-T50-0500 | 4 |
| KB-07 | 2026-03-12 | BX-06 | Y | 30 | 1.2905 | 81.5 | 80 | 35.5 | 35.5 | 35.8 | 35.5 | 35.6 | 1.186 | MW-X100-1000 | 25 |
| KB-08 | 2026-03-13 | BX-06 | N | 30.3 | 1.2937 | 81.1 | 79.6 | 34.7 | 34.3 | 34.4 | 34.6 | 34.3 | 1.1487 | MW-X100-1500 | 25 |
| KB-09 | 2026-03-17 | BX-07 | Y | 29.9 | 1.2894 | 81.5 | 80 | 35.6 | 35.1 | 35.5 | 35.5 | 35.5 | 1.1813 | MW-T50-0100-9 | 12 |
| KB-10 | 2026-03-18 | BX-08 | Y | 30 | 1.2905 | 86.6 | 85 | 46.5 | 46.7 | 46.9 | 46.5 | 46.6 | 1.5547 | MW-T50-0500 | 4 |
| KB-11 | 2026-03-19 | BX-09 | Y | 30 | 1.2905 | 81.5 | 80 | 35.2 | 35.3 | 35.4 | 35.3 | 35.4 | 1.1773 | MW-X200-2000 | 25 |
| KB-12 | 2026-03-20 | BX-10 | Y | 30.1 | 1.2916 | 81.5 | 80 | 35.4 | 35.4 | 35.8 | 35.4 | 35.5 | 1.1833 | MW-T20-0250 | 12 |
| KB-13 | 2026-03-24 | BX-10 | N | 30.4 | 1.2947 | 80.4 | 78.9 | 33.1 | 33 | 33 | 33.1 | 33.2 | 1.1027 | MW-T50-0500 | 12 |
| KB-14 | 2026-03-25 | BX-11 | Y | 30 | 1.2905 | 81.5 | 80 | 35.6 | 35.4 | 35.3 | 35.3 | 35.3 | 1.1793 | MW-X100-1500 | 25 |
| KB-05, KB-06, KB-01, KB-10 and KB-13 were run off the set conditions on purpose, to see how far the rate moves. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Temp map**

| Controller set point against cassette zone |   |   |   |   |
|---|---|---|---|---|
| 27-Feb-2026, Z. Smith. 20.0 L of 30 % KOH, circulator on, lid closed, 30 min settle at each point. Probe TC-14, cal due 11-Sep-2026. |   |   |   |   |
| Controller set, °C | Front slot, °C | Middle slot, °C | Rear slot, °C | Mean, °C |
| 79 | 77.4 | 77.6 | 77.8 | 77.6 |
| 80 | 78.3 | 78.6 | 78.6 | 78.5 |
| 80.5 | 78.9 | 79 | 79.1 | 79 |
| 81 | 79.4 | 79.6 | 79.5 | 79.5 |
| 81.5 | 79.8 | 80.1 | 80.1 | 80 |
| 82 | 80.3 | 80.5 | 80.7 | 80.5 |
| 83 | 81.4 | 81.5 | 81.6 | 81.5 |
| Recovery after loading, set point 81.5 °C, 25 wafers of 381 µm |   |   |   |   |
| Minutes after loading | From 75 °C DI preheat, middle slot, °C | No preheat, middle slot, °C |   |   |
| 0 | 80.1 | 80.1 |   |   |
| 1 | 79.3 | 78.2 |   |   |
| 2 | 79.2 | 77.9 |   |   |
| 4 | 79.6 | 78.1 |   |   |
| 6 | 79.8 | 78.6 |   |   |
| 10 | 80 | 79.2 |   |   |
| 15 | 80.1 | 79.7 |   |   |
| 20 | 80.1 | 80 |   |   |

**Sheet: Bath life**

| Etch rate against silicon dissolved - bath BX-12, 20.0 L |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Dummy wafers used to load the bath. Si from wafer weight before and after. Held at 80.0 °C zone, topped to the line with DI before each coupon. |   |   |   |   |   |   |   |   |   |   |
| Bath stayed hot the whole time. Stopped at 120 h, so nothing is known past 5 days. |   |   |   |   |   |   |   |   |   |   |
| Date | Hours since mixing | Si dissolved, total, g | KOH, wt% | Coupon 1, µm | Coupon 2, µm | Coupon 3, µm | Coupon 4, µm | Coupon 5, µm | Etch rate, µm/min | Notes |
| 2026-03-26 | 2 | 0 | 30.2 | 35.5 | 35.4 | 35.6 | 35.5 | 35.2 | 1.1813 |   |
| 2026-03-26 | 9 | 24 | 29.9 | 35.1 | 35.2 | 35.1 | 34.9 | 34.9 | 1.168 |   |
| 2026-03-27 | 26 | 47 | 30 | 35 | 34.7 | 34.7 | 34.8 | 34.7 | 1.1593 |   |
| 2026-03-27 | 33 | 71 | 29.8 | 34.3 | 34.3 | 34.4 | 34.4 | 34.5 | 1.146 |   |
| 2026-03-28 | 51 | 96 | 30 | 34.2 | 34.1 | 33.9 | 33.9 | 34 | 1.134 | Liquid slightly tea colored |
| 2026-03-30 | 98 | 118 | 29.8 | 33.5 | 33.9 | 33.9 | 33.7 | 33.7 | 1.1247 |   |
| 2026-03-30 | 105 | 133 | 29.8 | 33.4 | 33.5 | 33.4 | 33.8 | 33.4 | 1.1167 |   |
| 2026-03-31 | 120 | 151 | 30.1 | 33.5 | 33.3 | 33.1 | 33.3 | 33.1 | 1.1087 | Some white solid on the rim, wiped off |

**Sheet: Over-etch**

| Over-etch after the last window clears |   |   |   |   |
|---|---|---|---|---|
| MW-T50-0500, split lot from KB-03 and KB-09 spares, 3 wafers each time. Silicon left in window corners counted by SEM (WI-118), 20 windows per wafer. |   |   |   |   |
| Over-etch, min | Windows looked at | Windows with Si left | Window growth from 0 min, µm | Intact windows, % |
| 0 | 60 | 23 | 0 | 96.9 |
| 5 | 60 | 4 | 0.2 | 96.5 |
| 10 | 60 | 0 | 0.3 | 96.6 |
| 15 | 60 | 0 | 0.5 | 96.2 |
| 20 | 60 | 0 | 0.7 | 96.3 |
| 30 | 60 | 0 | 1 | 94 |

**Sheet: Drying**

| Drying trials |   |   |   |   |
|---|---|---|---|---|
| MW-T50-0500 and MW-X100-1500, 2 wafers of each per method. Intact windows counted on the light table before and after drying. |   |   |   |   |
| Method | Intact before, % | Intact after, %, T50-0500 | Intact after, %, X100-1500 | Notes |
| Spin rinse dryer, 1,200 rpm | 97.9 | 41 | 28.5 | Chips came off along the grooves |
| N2 gun, 20 psi, from water | 98.1 | 73.6 | 66.2 |   |
| Lift from water, air dry | 97.6 | 90.3 | 88.7 | Water marks on the windows |
| Two 5 min IPA soaks, slow lift, air dry 15 min, then 80 °C oven 10 min | 98 | 97.5 | 97.1 | Clean. This is the one we use. |

**Sheet: Nitride loss**

| Nitride thickness before and after KOH |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ellipsometer (WI-104), front side, on the silicon frame, mean of 5 points. Time = total time in KOH including over-etch. |   |   |   |   |   |   |
| Run | Part | Time in KOH, min | Before, nm | After, nm | Loss, nm | Loss rate, nm/h |
| KB-03 | MW-T50-0500 | 183 | 52.1 | 50.5 | 1.6 | 0.5246 |
| KB-04 | MW-T20-0250 | 181 | 21.6 | 20.1 | 1.5 | 0.4972 |
| KB-07 | MW-X100-1000 | 333 | 103.2 | 100.4 | 2.8 | 0.5045 |
| KB-09 | MW-T50-0100-9 | 183 | 52.1 | 50.6 | 1.5 | 0.4918 |
| KB-11 | MW-X200-2000 | 335 | 203 | 200.2 | 2.8 | 0.5015 |
| KB-12 | MW-T20-0250 | 180 | 22 | 20.5 | 1.5 | 0.5 |
| KB-14 | MW-X100-1500 | 337 | 103.3 | 100.4 | 2.9 | 0.5163 |
