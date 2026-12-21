# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-02-24\_Ridgeline\_eval\_units.eml

[Open the file](inputs/2026-02-24_Ridgeline_eval_units.eml) · email, 1 KB

```
From: Victoria Jacobs <victoria.jacobs@whitlock-kessler.com>
To: Carl Barnes <carl.barnes@whitlock-kessler.com>
Cc: Olga Padilla <olga.padilla@whitlock-kessler.com>
Date: Tue, 24 Feb 2026 10:18:44 -0600
Subject: Ridgeline eval units, for your records

Carl, Olga,

Here's the full history on Ridgeline, so it's in one place.

  12 Nov 2025   Video call with Ridgeline Process Systems (Chandler, AZ).
                I showed four slides: block diagram, a VG-310 vs PDG2
                response curve, target specs, timing. No die pictures, and
                I did not say how the two gaps are made.
  29 Jan 2026   Quote Q-26-00418 sent. 12 PDG2 evaluation sensors on TO-8
                headers at $1,450 each, $17,400 total.
   5 Feb 2026   PO 4500318872 received for all 12.
  19 Feb 2026   Shipped, packing slip PS-88127. Invoiced same day.

All of it is under NDA-2025-0311, mutual, effective 11 March 2025, five
years. It says no reverse engineering and no opening of samples.

Nobody else outside has had parts or slides. Norbury Etch in Oregon asked
for samples and I told them after summer.

Victoria

Victoria Jacobs
Product Manager, Vacuum Measurement
Whitlock-Kessler Instruments, Austin
```

## 2026-03-30\_FW\_VSPC\_abstract\_accepted.eml

[Open the file](inputs/2026-03-30_FW_VSPC_abstract_accepted.eml) · email, 2 KB

```
From: Olga Padilla <olga.padilla@whitlock-kessler.com>
To: Carl Barnes <carl.barnes@whitlock-kessler.com>
Cc: Thomas Cruz <thomas.cruz@whitlock-kessler.com>, Eric Fernandez <eric.fernandez@whitlock-kessler.com>
Date: Mon, 30 Mar 2026 08:52:10 -0500
Subject: FW: VSPC 2026 abstract 137 accepted (oral)

We're in. Thomas is giving the talk since I'll be out. The abstract
says how the fins work, so the disclosure should go in before they post.

Olga

-----Original Message-----
From: VSPC 2026 Program Office <program@vspc-symposium.org>
Sent: Friday, March 27, 2026 3:41 PM
To: Olga Padilla
Subject: VSPC 2026 abstract 137 accepted (oral)

Dear Olga Padilla,

Your abstract, number 137, received 2 March 2026, is accepted for oral
presentation at the Vacuum Sensing and Process Control Symposium,
Denver, Colorado, 8-11 June 2026.

  Session:       T3, Pressure and flow
  Talk:          Tuesday 9 June 2026, 10:40 AM
  Withdrawal:    by Friday 24 April 2026, in writing to this office
  Abstracts:     posted on the public symposium web site Monday 4 May 2026

Abstracts are held in confidence by the program committee until posted.

----- Abstract 137 as submitted -----

A Single-Heater MEMS Pirani Gauge with Interleaved Lateral Fins for
Measurement from High Vacuum to Atmosphere

O. Padilla, T. Cruz, E. Fernandez
Whitlock-Kessler Instruments, Austin, TX

MEMS Pirani gauges lose sensitivity near atmosphere because gas
conduction across their tens-of-microns gap saturates. We present a
gauge in which a single heated silicon plate has two gaps: a 50 um gap
over its faces and a lateral gap of about 2 um between fins on the plate
edges and interleaved fins on the surrounding frame. The fins and plate
are formed in one deep reactive ion etch of a cavity SOI device layer.
The large faces provide signal in vacuum, and the fins continue to
respond after the faces saturate. Heater power stays under 35 mW at 1000
Torr. Measured response curves in nitrogen are compared with a
single-gap gauge.
```

## ELN\_export\_dual-gap\_Pirani.pdf

[Open the file](inputs/ELN_export_dual-gap_Pirani.pdf) · PDF, 216 KB

```
--- page 1 of 7 ---
Whitlock-Kessler Instruments   Electronic Lab Notebook export   CONFIDENTIAL
Page 1 of 7   exported 13 Apr 2026
Export ref ELN-X-60331
Pirani: two gaps on one heater
Entry
Author
Created
Project
OP-2024-041
Olga Padilla
14 Oct 2024 10:22
Exploratory (pre P-24117)
Thinking about why VG-310 goes flat above a couple hundred Torr. One 50 µm gap, gas conduction
saturates once the mean free path is well under the gap. VG-310C hides it by handing over to the piezo
diaphragm, and customers see the step at handover (VJ has three complaints on load locks this year).
Making the whole plate gap small does not work. It would pull hundreds of mW at atmosphere.
Idea. Keep the big plate with the big cavity for low pressure. Add a small area at a much smaller gap on the
same plate, same heater, so there is one signal and the two parts just add. Low pressure: everything is free
molecular, gap does not matter, area does, so the plate does the work. High pressure: plate is saturated and
the small-gap part is still moving.
Get the small gap sideways, not up/down. Put fins on the plate edges and matching fins on the frame,
interleaved, all in the device layer. DRIE sets the gap, so it comes from the mask and not from a bond or a
sacrificial layer. If the plate bows or sags the fins slide past each other and the gap stays the same.
Author signature
Witness: read and understood
Olga Padilla, e-signed 14 Oct 2024 16:48
Pamela Kelley, e-signed 15 Oct 2024 09:05

--- page 2 of 7 ---
Whitlock-Kessler Instruments   Electronic Lab Notebook export   CONFIDENTIAL
Page 2 of 7   exported 13 Apr 2026
Export ref ELN-X-60331
Pirani two gaps: transition pressures
Entry
Author
Created
Project
OP-2024-042
Olga Padilla
16 Oct 2024 14:10
Exploratory (pre P-24117)
Rough numbers, N2 near room temp. Gas conductance of a gap: G(p) = Gmax · p / (p + pt), Gmax = kA/d, pt =
k / (Λd). Using k = 0.0262 W/m·K and Λ = 1.1 W/m²·K·Pa (includes accommodation, from VG-310 data).
gap d
pt
comment
50 µm
3.6 Torr
VG-310 today
3 µm
60 Torr
2 µm
89 Torr
DRIE ok in 10 µm Si, 5:1
1.2 µm
149 Torr
aspect ratio about 8:1, try later
Plate 600 × 600 µm, both faces see 50 µm: A = 0.72 mm², Gmax = 377 µW/K. Fins will need only a few
percent of that area. Asked Thomas to look at how much before the drive runs out of power.
Author signature
Witness: read and understood
Olga Padilla, e-signed 16 Oct 2024 17:31
Pamela Kelley, e-signed 17 Oct 2024 08:40

--- page 3 of 7 ---
Whitlock-Kessler Instruments   Electronic Lab Notebook export   CONFIDENTIAL
Page 3 of 7   exported 13 Apr 2026
Export ref ELN-X-60331
Dual gap Pirani: how much fin area
Entry
Author
Created
Project
TC-2024-017
Thomas Cruz
6 Nov 2024 09:14
Exploratory (pre P-24117)
Olga's two-gap plate, sized against the bridge. Plate at frame + 50 °C. Bridge limit 40 mW. Solid + radiation
loss 3.4 µW/K as VG-310. Fin gap 2 µm, fin area counted as facing sidewall only.
The quantity that matters is the split, r = fin facing area / plate area (both faces). Too little and the fin signal
is buried under the saturated plate. Too much and we run out of heater power at the top end.
r
P at 1000 Torr (mW)
S at 760 Torr
0.05 % power error as % of reading, 760
Torr
1 %
23.3
0.023
2.2
2 %
27.6
0.036
1.4
3.3 %
33.3
0.047
1.1
4.8 %
39.7
0.057
0.9
5.5 %
42.8
0.060
0.8
S = d(ln P)/d(ln p). Target is 1.5 % of reading or better at atmosphere, inside 40 mW. So r between about
2 % and 5 %. Same plate all at 2 µm would be 422 mW at 760, no chance.
Pick r = 3.3 %: 40 fins, 30 µm overlap, 10 µm thick, two sides each = 0.024 mm².
The window is my addition to the concept. Olga and I agree this is how the part should be specified, as an
area split and not a fin count.
Author signature
Witness: read and understood
Thomas Cruz, e-signed 6 Nov 2024 15:20
Pamela Kelley, e-signed 7 Nov 2024 10:12

--- page 4 of 7 ---
Whitlock-Kessler Instruments   Electronic Lab Notebook export   CONFIDENTIAL
Page 4 of 7   exported 13 Apr 2026
Export ref ELN-X-60331
Dual gap Pirani: variants
Entry
Author
Created
Project
TC-2024-018
Thomas Cruz
7 Nov 2024 11:02
Exploratory (pre P-24117)
Not for the first mask set, writing them down.
Mixed fin gaps. Half the fins at 2 µm, half at 1.2 µm, same etch. Transition for the 1.2 µm group is about
149 Torr. S at 760 Torr goes from 0.047 to 0.071, and at 2000 Torr from 0.020 to 0.031. Heater power 37.6
mW at 1000 Torr, still inside 40. Good for over-pressure purge.
Fins in slots. Fins do not have to be on the outer edge. Could open slots in the plate and run frame fins in
from below or from a center post. More area in the same die, but eats plate area.
All four edges. Possible if the tethers move to the corners.
None simulated beyond the spreadsheet. None built.
Author signature
Witness: read and understood
Thomas Cruz, e-signed 7 Nov 2024 13:37
Pamela Kelley, e-signed 8 Nov 2024 09:20

--- page 5 of 7 ---
Whitlock-Kessler Instruments   Electronic Lab Notebook export   CONFIDENTIAL
Page 5 of 7   exported 13 Apr 2026
Export ref ELN-X-60331
PDG1 first wafers: does not work
Entry
Author
Created
Project
OP-2025-012
Olga Padilla
12 Mar 2025 15:40
P-24117
PDG1 (lot L2502, ordinary SOI, 3 µm fin gaps, backside release). Eric tested 6 dies. Heater power at 1E-5
Torr is 3 to 5 mW where we expect about 0.17, and barely changes with pressure. So the plate is shorted to
the frame thermally.
SEM of two dies (Svetlana): notching at the foot of the fins where the DRIE landed on the buried oxide, and
oxide stringers left bridging many of the 3 µm gaps. No die in the lot is free of it.
No usable pressure curve from PDG1. Concept not shown yet.
Author signature
Witness: read and understood
Olga Padilla, e-signed 12 Mar 2025 17:55
Pamela Kelley, e-signed 13 Mar 2025 08:31

--- page 6 of 7 ---
Whitlock-Kessler Instruments   Electronic Lab Notebook export   CONFIDENTIAL
Page 6 of 7   exported 13 Apr 2026
Export ref ELN-X-60331
PDG2 plan: go to cavity SOI
Entry
Author
Created
Project
OP-2025-014
Olga Padilla
14 Mar 2025 09:30
P-24117
Fix for the PDG1 bridging. Start from cavity SOI with the 50 µm cavity already under the whole moving area.
The fin etch then breaks through into open cavity. Nothing for it to land on, so no notching and no oxide to
bridge the gaps. The cavity also becomes the lower 50 µm gap, so no backside etch.
Tethers: silicon under the nitride has to go or the solid loss is far too high. Order matters. Etch fins first by
DRIE, then spray coat resist over the fins, open windows only around the tethers, and clear the silicon under
them with XeF2. Resist protects the fin sidewalls so the 2 µm gaps do not grow. Finish with O2 ash, all dry,
no stiction.
Fin gap back to 2 µm drawn as in the original note. Svetlana will run it to this sequence. Cap with 50 µm
recess bonded outside.
Author signature
Witness: read and understood
Olga Padilla, e-signed 14 Mar 2025 12:12
Pamela Kelley, e-signed 14 Mar 2025 15:46

--- page 7 of 7 ---
Whitlock-Kessler Instruments   Electronic Lab Notebook export   CONFIDENTIAL
Page 7 of 7   exported 13 Apr 2026
Export ref ELN-X-60331
PDG2 first working die
Entry
Author
Created
Project
EF-2025-009
Eric Fernandez
22 Sep 2025 13:05
P-24117
Lot L2508, wafer W07, die R3C4, capped, on TO-8 header. First PDG2 die on the stand. N2, heater at frame
+ 50 °C. Quick four-point check, full sweeps later.
p (Torr)
PDG2 W07-R3C4 (mW)
VG-310 310-A1184 (mW)
1E-3
0.183
0.176
1
4.62
4.30
100
26.9
18.4
760
32.6
18.9
PDG2 is still climbing between 100 and 760, VG-310 is flat. Vacuum end is the same on both. Called Olga
and Thomas over to see it. It works.
SEM before capping gave fin gaps near 2.2 µm on this die, 2.0 drawn.
Author signature
Witness: read and understood
Eric Fernandez, e-signed 22 Sep 2025 17:10
Pamela Kelley, e-signed 23 Sep 2025 09:02
```

## IP-F-012\_rev6\_Invention\_Disclosure\_Form.docx

[Open the file](inputs/IP-F-012_rev6_Invention_Disclosure_Form.docx) · Word document, 40 KB

**Invention Disclosure Form**

*One invention per form. Replace or delete the grey text as you fill in each section. Add table rows as needed. Write "none" where a section does not apply.*

#### 1. Reference

| **Disclosure no.**         |     |
|----------------------------|-----|
| **Title**                  |     |
| **Business unit and site** |     |
| **Project no.**            |     |
| **Product(s) it is for**   |     |
| **Manager**                |     |
| **Date of this form**      |     |

#### 2. People

##### 2A. Who thought of it

*Each person who contributed to the idea itself, and which part of it was theirs. Give the record that shows it.*

| **Name and job title** | **What they contributed to the idea** | **Record** |
|------------------------|---------------------------------------|------------|
|                        |                                       |            |
|                        |                                       |            |
|                        |                                       |            |

##### 2B. Who else worked on it

*People who built, tested, drew, supervised or witnessed, but did not add to the idea.*

| **Name and job title** | **What they did** |
|------------------------|-------------------|
|                        |                   |
|                        |                   |
|                        |                   |
|                        |                   |

#### 3. The problem, and how it is handled today

*What goes wrong now, in our products and others. Half a page.*

#### 4. The invention in brief

*150 words or fewer. What it is and why it works.*

#### 5. Full description

*Enough that another engineer in the field could build and use it without asking you anything. Counsel drafts from this section.*

##### 5A. Figures

*Black line drawings on white. No photos, color or shading. Number every part you mention in the text and keep the same number for the same part in all figures. We need at least a plan view, a cross-section, the process sequence and the main test result. Put figures here, one caption each, then a list of part numbers.*

| **Part no.** | **Part** | **Figure(s)** |
|--------------|----------|---------------|
|              |          |               |
|              |          |               |
|              |          |               |

##### 5B. Structure

*Refer to part numbers.*

##### 5C. How it is made

##### 5D. How it works

*Include the governing relation if there is one.*

##### 5E. The version actually built

*Dimensions and materials. Give measured values next to drawn values where you have them.*

| **Item** | **Drawn** | **Measured** |
|----------|-----------|--------------|
|          |           |              |
|          |           |              |
|          |           |              |
|          |           |              |

#### 6. Other ways to do it

*Variations, workable ranges and substitutes, including ones a competitor might use to get around us. Say which have been built and which are on paper.*

| **Variation or range** | **Effect** | **Built or paper** |
|------------------------|------------|--------------------|
|                        |            |                    |
|                        |            |                    |
|                        |            |                    |

#### 7. Results

*Measured results against what we do now. State what was tested, how many, the conditions and the pass/fail or range criterion. Say what did not work.*

| **Measure** | **Current practice** | **Invention** |
|-------------|----------------------|---------------|
|             |                      |               |
|             |                      |               |
|             |                      |               |
|             |                      |               |

#### 8. Closest known work

*For each reference: what it already shows, and what ours has that it does not. Be frank. Then say which is closest and why.*

| **Reference** | **What it shows** | **What ours has that it does not** |
|---------------|-------------------|------------------------------------|
|               |                   |                                    |
|               |                   |                                    |
|               |                   |                                    |
|               |                   |                                    |
|               |                   |                                    |

#### 9. What we should protect

*Numbered features, broadest first, in plain technical words. Not formal claims. Number 1 must still be new over everything in section 8.*

| **No.** | **Feature or combination** | **Why it matters** | **Separates us from** |
|---------|----------------------------|--------------------|-----------------------|
|         |                            |                    |                       |
|         |                            |                    |                       |
|         |                            |                    |                       |
|         |                            |                    |                       |
|         |                            |                    |                       |

#### 10. Key dates

| **Event**                        | **Date** | **Record** |
|----------------------------------|----------|------------|
| First written record of the idea |          |            |
| Later additions to the idea      |          |            |
| First one built                  |          |            |
| First one shown to work          |          |            |

#### 11. Outside the company

##### 11A. Disclosures, offers, sales and samples

*Past and planned. Include anything under NDA.*

| **Date** | **What and to whom** | **Confidential?** | **What it gave away** |
|----------|----------------------|-------------------|-----------------------|
|          |                      |                   |                       |
|          |                      |                   |                       |
|          |                      |                   |                       |
|          |                      |                   |                       |
|          |                      |                   |                       |

##### 11B. Timing

*Next event a filing has to get ahead of, and any one-year date already running in the US. Counsel will confirm.*

#### 12. Funding and outside parties

*Government or customer money, universities, suppliers or foundries who worked on it, and the agreement number.*

#### 13. Value

##### 13A. Use and markets

##### 13B. Could we tell if someone copied it?

*How would we find it in a competitor product?*

#### 14. Attachments

*Records this form relies on.*

#### 15. Signatures

*IP Operations collects these by e-sign after the form is accepted. Leave blank.*

| **Name** | **Signature** | **Date** |
|----------|---------------|----------|
|          |               |          |
|          |               |          |
|          |               |          |

## P-24117\_Gate2\_review\_2026-01-20.pptx

[Open the file](inputs/P-24117_Gate2_review_2026-01-20.pptx) · PowerPoint slides, 95 KB

**Slide 1**

PDG2 dual-gap Pirani: Gate 2 review

Whitlock-Kessler Instruments   Confidential   P-24117 Gate 2   20 Jan 2026   1

Project P-24117, Sensor Development, Austin  
Vacuum Measurement business unit  
Presented by Carl Barnes, 20 January 2026  
Gate 2 ask: release to product design as VG-320

---

**Slide 2**

Why we are doing it

Whitlock-Kessler Instruments   Confidential   P-24117 Gate 2   20 Jan 2026   2

VG-310 (single 50 µm gap) runs out of sensitivity above a few hundred Torr.  
Today VG-310C adds a PZ-12 piezo diaphragm and hands over between 30 and 80 Torr.  
Customers see a step of up to 8 % of reading at handover. Load lock tools trip pump sequences on it.  
Two sensors also means two calibrations, a second feedthrough, and the diaphragm drifts after corrosive purge.  
PDG2 covers vacuum to atmosphere with one die, one heater, one bridge.

---

**Slide 3**

Section through tethers (x = +200 µm)

Whitlock-Kessler Instruments   Confidential   P-24117 Gate 2   20 Jan 2026   3

Not to scale. Plan view: drawing 88-20455 rev B.

---

**Slide 4**

Fin detail and die dimensions

Whitlock-Kessler Instruments   Confidential   P-24117 Gate 2   20 Jan 2026   4

Section across fins, µm, drawn

| Item | Drawn |
|---|---|
| Die | 1.60 × 2.20 mm |
| Plate | 600 × 600 µm, 10 µm device Si |
| Gap above / below plate | 50 µm / 50 µm |
| Plate fins | 40 (20 each on two opposite edges), 8 µm wide, 40 µm long |
| Frame fins | 42 (21 per side), 8 µm wide, 40 µm long |
| Fin gap / overlap / tip clearance | 2 µm / 30 µm / 10 µm |
| Tethers | 4, nitride 1 µm thick, 20 µm wide, 200 µm long |
| Heater | Ti/Pt 10/100 nm, four wire, about 1 kΩ, sealed under 0.3 µm nitride |
| Frame temperature sensor | Pt on frame, same film as heater |
| Gas ports | 6 in cap, 60 µm, over tether area, not over plate |
| Heater set point | frame + 50 °C, constant temperature bridge, 40 mW max |

---

**Slide 5**

Process flow (lot L2508, traveler T-7730)

Whitlock-Kessler Instruments   Confidential   P-24117 Gate 2   20 Jan 2026   5

| Step | What | Notes |
|---|---|---|
| 1 | Start: cavity SOI, 10 µm device layer over 50 µm cavity | 1 µm thermal oxide lines the cavity |
| 2 | LPCVD low-stress nitride, 1 µm | Tether material |
| 3 | Ti/Pt 10/100 nm lift-off, heater and frame sensor | Ti/Pt runs across tethers |
| 4 | PECVD nitride 0.3 µm, open pads, Au on pads and bond ring |   |
| 5 | Pattern nitride: plate, fins, tethers, frame | Cleared in fin gaps and around plate |
| 6 | DRIE 10 µm: plate outline and all fins, one mask | Breaks through into open cavity, no landing layer |
| 7 | Spray coat resist over fins. Open windows around tethers only |   |
| 8 | XeF2: clear silicon under tethers | About 10 µm in from each side |
| 9 | O2 plasma ash, dry release |   |
| 10 | Au-Sn bond of cap wafer (50 µm recess, gas ports) | Outside: Collin Creek Microfab |
| 11 | Laser dice, attach to TO-8 header, wire bond |   |

---

**Slide 6**

Build history

Whitlock-Kessler Instruments   Confidential   P-24117 Gate 2   20 Jan 2026   6

| Lot | Design | Wafers out | Result |
|---|---|---|---|
| L2502 | PDG1: standard SOI, 3 µm fin gap, backside release | Mar 2025 | All tested dies thermally shorted at fins (notching, oxide stringers) |
| L2508 | PDG2: cavity SOI, 2 µm fin gap, front side only | Sep 2025 | Working. W07 and W09 capped. W03 and W05 held uncapped as spares |

Characterization complete Dec 2025 (TP-0417), five PDG2 dies from two wafers against two VG-310 dies. One PDG2 die lost a trace at cap bond.  
Eric's data set is in, numbers not pulled together yet. First look says the top end holds up to 1000 Torr.

---

**Slide 7**

Team

Whitlock-Kessler Instruments   Confidential   P-24117 Gate 2   20 Jan 2026   7

| Name | Role | On this project |
|---|---|---|
| Olga Padilla | Principal MEMS Design Engineer | Device lead |
| Thomas Cruz | Senior MEMS Engineer, modeling | Thermal and bridge budget |
| Svetlana Crawford | Process Integration Engineer | Ran L2502 and L2508 to the travelers, SEM |
| Eric Fernandez | Test Engineer | TP-0417 characterization |
| Pamela Kelley | Staff Engineer, Packaging | Header and wire bond, notebook witness |
| Carl Barnes | Manager, Sensor Development | Sponsor |
| Victoria Jacobs | Product Manager, Vacuum Measurement | VG-320 product plan, customers |

---

**Slide 8**

Funding and outside parties

Whitlock-Kessler Instruments   Confidential   P-24117 Gate 2   20 Jan 2026   8

Internal R&amp;D, cost center 4410. No government or customer money, no university involvement.  
Collin Creek Microfab (Richardson, TX): cap wafers and Au-Sn bonding to our drawings, under services agreement MSA-2231. Section 9 assigns results to Whitlock-Kessler.  
Cavity SOI wafers: bought from Oulanka Silicon Oy to our drawing 88-20417, normal purchase terms.  
All five engineers on the project are Whitlock-Kessler employees in Austin.

---

**Slide 9**

VG-320 plan

Whitlock-Kessler Instruments   Confidential   P-24117 Gate 2   20 Jan 2026   9

VG-320 replaces VG-310C in load lock, transfer and roughing line gauges.  
Forecast 46,000 units a year by FY29. First production shipments planned for Q2 2027.  
Takes out the PZ-12 diaphragm and its feedthrough, about \$31 a gauge.  
Main markets: US, Japan, Korea, Taiwan, Germany, Netherlands.  
Norvik and Hanabira both sell combination gauges into the same tools.  
Evaluation units for Ridgeline Process Systems: Victoria to quote by end of January.

## PDG2\_characterization\_raw.xlsx

[Open the file](inputs/PDG2_characterization_raw.xlsx) · Excel workbook, 33 KB

**Sheet: notes**

- PDG2 characterization - raw data
- Owner: E. Fernandez   Project P-24117   Test stand VTS-3 (Austin, Bldg 2)   Last update 16 Jan 2026
- Test procedure TP-0417 rev C, short version:
- 4.1  Heater held at frame temperature + 50 C by the bridge. Log heater V, I, power, plate temp, frame temp at each pressure.
- 4.2  N2, 1E-5 to 1000 Torr, 8 points per decade, increasing. 1000 Torr is the top of the stand. Reference gauge: spinning rotor below 1E-2, 1 Torr CDG to 1, 1000 Torr CDG above.
- 4.3  Usable range = pressures where S = d(ln P\_heater)/d(ln p) is 0.01 or more. VG-3xx electronics hold heater power to 0.05 % of reading, so pressure error in % of reading = 0.05 / S. At S = 0.01 that is 5 %.
- 4.4  Use conductance (heater power / (T\_plate - T\_frame)) rather than raw power when comparing dies, frame temp moves around a bit.
- Tabs: die\_list / sweeps / orientation / cycling
- Baseline parts are production VG-310 dies (single 50 um gap, same plate size, same tethers) on the same TO-8 header.
- Plots and S curves not done yet. EF

**Sheet: die\_list**

| die\_id | type | wafer | position | fin gap drawn (um) | fin gap SEM 1 (um) | fin gap SEM 2 (um) | fin gap SEM 3 (um) | device layer (um) | cold heater R at 25 C (ohm) | status | remark |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 310-A1184 | VG-310 baseline | - | - |   |   |   |   | 10 | 1012 | tested |   |
| 310-A1190 | VG-310 baseline | - | - |   |   |   |   | 10 | 1008 | tested |   |
| W07-R3C4 | PDG2 | W07 | R3C4 | 2 | 2.16 | 2.19 | 2.18 | 10.1 | 1004 | tested | first working die, see ELN EF-2025-009 |
| W07-R3C5 | PDG2 | W07 | R3C5 | 2 | 2.2 | 2.22 | 2.21 | 10.1 | 1006 | tested | also used for vent cycling |
| W07-R6C2 | PDG2 | W07 | R6C2 | 2 | 2.25 | 2.27 | 2.26 | 10 | 1001 | tested |   |
| W09-R2C7 | PDG2 | W09 | R2C7 | 2 | 2.18 | 2.2 | 2.19 | 9.9 | 1010 | tested |   |
| W09-R5C5 | PDG2 | W09 | R5C5 | 2 | 2.23 | 2.25 | 2.24 | 9.9 |   | no data | S+ trace open after cap bond, not swept |

**Sheet: sweeps**

| die\_id | timestamp | p\_ref (Torr) | ref gauge | V\_heater (V) | I\_heater (mA) | P\_heater (mW) | T\_plate (C) | T\_frame (C) |
|---|---|---|---|---|---|---|---|---|
| 310-A1184 | 2025-11-03 08:40 | 0 | SRG | 0.4461 | 0.3834 | 0.171 | 74.993 | 24.998 |
| 310-A1184 | 2025-11-03 08:43 | 0 | SRG | 0.4462 | 0.3834 | 0.1711 | 75.004 | 25.006 |
| 310-A1184 | 2025-11-03 08:47 | 0 | SRG | 0.4462 | 0.3834 | 0.171 | 75.02 | 25.034 |
| 310-A1184 | 2025-11-03 08:51 | 0 | SRG | 0.4463 | 0.3834 | 0.1711 | 75.031 | 25.038 |
| 310-A1184 | 2025-11-03 08:56 | 0 | SRG | 0.4464 | 0.3835 | 0.1712 | 75.045 | 25.044 |
| 310-A1184 | 2025-11-03 09:00 | 0 | SRG | 0.4464 | 0.3835 | 0.1712 | 75.03 | 25.032 |
| 310-A1184 | 2025-11-03 09:05 | 0.0001 | SRG | 0.4465 | 0.3836 | 0.1713 | 75.023 | 25.022 |
| 310-A1184 | 2025-11-03 09:09 | 0.0001 | SRG | 0.4467 | 0.3838 | 0.1714 | 75.019 | 25.018 |
| 310-A1184 | 2025-11-03 09:13 | 0.0001 | SRG | 0.4468 | 0.3839 | 0.1715 | 75.026 | 25.029 |
| 310-A1184 | 2025-11-03 09:18 | 0.0001 | SRG | 0.4471 | 0.3841 | 0.1717 | 75.039 | 25.035 |
| 310-A1184 | 2025-11-03 09:22 | 0.0002 | SRG | 0.4475 | 0.3844 | 0.172 | 75.053 | 25.034 |
| 310-A1184 | 2025-11-03 09:26 | 0.0002 | SRG | 0.4477 | 0.3846 | 0.1722 | 75.04 | 25.046 |
| 310-A1184 | 2025-11-03 09:30 | 0.0003 | SRG | 0.4484 | 0.3852 | 0.1727 | 75.062 | 25.054 |
| 310-A1184 | 2025-11-03 09:35 | 0.0004 | SRG | 0.449 | 0.3857 | 0.1732 | 75.024 | 25.039 |
| 310-A1184 | 2025-11-03 09:38 | 0.0006 | SRG | 0.45 | 0.3866 | 0.1739 | 75.035 | 25.04 |
| 310-A1184 | 2025-11-03 09:42 | 0.0007 | SRG | 0.4513 | 0.3877 | 0.175 | 75.032 | 25.027 |
| 310-A1184 | 2025-11-03 09:46 | 0.001 | SRG | 0.4529 | 0.3892 | 0.1762 | 75 | 24.992 |
| 310-A1184 | 2025-11-03 09:50 | 0.0014 | SRG | 0.4554 | 0.3913 | 0.1782 | 74.994 | 24.995 |
| 310-A1184 | 2025-11-03 09:54 | 0.0018 | SRG | 0.4582 | 0.3936 | 0.1804 | 75.009 | 24.995 |
| 310-A1184 | 2025-11-03 09:58 | 0.0024 | SRG | 0.4623 | 0.3972 | 0.1836 | 74.967 | 24.968 |
| 310-A1184 | 2025-11-03 10:02 | 0.0032 | SRG | 0.4677 | 0.4019 | 0.188 | 74.961 | 24.959 |
| 310-A1184 | 2025-11-03 10:06 | 0.0042 | SRG | 0.4744 | 0.4077 | 0.1934 | 74.963 | 24.961 |
| 310-A1184 | 2025-11-03 10:10 | 0.0056 | SRG | 0.4834 | 0.4154 | 0.2008 | 74.961 | 24.955 |
| 310-A1184 | 2025-11-03 10:14 | 0.0075 | SRG | 0.4952 | 0.4255 | 0.2107 | 74.963 | 24.956 |
| 310-A1184 | 2025-11-03 10:18 | 0.01 | SRG | 0.5099 | 0.4382 | 0.2235 | 74.941 | 24.935 |
| 310-A1184 | 2025-11-03 10:23 | 0.0132 | CDG-1T | 0.5292 | 0.4548 | 0.2407 | 74.937 | 24.923 |
| 310-A1184 | 2025-11-03 10:26 | 0.0177 | CDG-1T | 0.5545 | 0.4765 | 0.2642 | 74.942 | 24.941 |
| 310-A1184 | 2025-11-03 10:31 | 0.0238 | CDG-1T | 0.5869 | 0.5044 | 0.296 | 74.943 | 24.936 |
| 310-A1184 | 2025-11-03 10:34 | 0.0321 | CDG-1T | 0.6281 | 0.5398 | 0.339 | 74.936 | 24.938 |
| 310-A1184 | 2025-11-03 10:38 | 0.0421 | CDG-1T | 0.6741 | 0.5793 | 0.3905 | 74.954 | 24.953 |
| 310-A1184 | 2025-11-03 10:42 | 0.0561 | CDG-1T | 0.7336 | 0.6304 | 0.4625 | 74.96 | 24.966 |
| 310-A1184 | 2025-11-03 10:46 | 0.0761 | CDG-1T | 0.8105 | 0.6965 | 0.5645 | 74.976 | 24.968 |
| 310-A1184 | 2025-11-03 10:51 | 0.0987 | CDG-1T | 0.8881 | 0.7632 | 0.6778 | 74.935 | 24.936 |
| 310-A1184 | 2025-11-03 10:55 | 0.1323 | CDG-1T | 0.9914 | 0.852 | 0.8446 | 74.93 | 24.926 |
| 310-A1184 | 2025-11-03 10:59 | 0.1801 | CDG-1T | 1.1189 | 0.9616 | 1.076 | 74.923 | 24.94 |
| 310-A1184 | 2025-11-03 11:03 | 0.2387 | CDG-1T | 1.2544 | 1.078 | 1.3523 | 74.949 | 24.953 |
| 310-A1184 | 2025-11-03 11:07 | 0.3162 | CDG-1T | 1.4081 | 1.2102 | 1.704 | 74.934 | 24.946 |
| 310-A1184 | 2025-11-03 11:11 | 0.429 | CDG-1T | 1.5976 | 1.3729 | 2.1932 | 74.956 | 24.958 |
| 310-A1184 | 2025-11-03 11:15 | 0.5596 | CDG-1T | 1.781 | 1.5305 | 2.7259 | 74.957 | 24.947 |
| 310-A1184 | 2025-11-03 11:19 | 0.7586 | CDG-1T | 2.0105 | 1.7278 | 3.4738 | 74.954 | 24.955 |
| 310-A1184 | 2025-11-03 11:22 | 1.011 | CDG-1T | 2.2447 | 1.9291 | 4.3303 | 74.927 | 24.936 |
| 310-A1184 | 2025-11-03 11:26 | 1.338 | CDG-1000T | 2.4863 | 2.1367 | 5.3125 | 74.933 | 24.922 |
| 310-A1184 | 2025-11-03 11:30 | 1.778 | CDG-1000T | 2.7369 | 2.3522 | 6.4377 | 74.929 | 24.938 |
| 310-A1184 | 2025-11-03 11:34 | 2.381 | CDG-1000T | 2.9958 | 2.5745 | 7.7125 | 74.957 | 24.958 |
| 310-A1184 | 2025-11-03 11:38 | 3.191 | CDG-1000T | 3.2493 | 2.7922 | 9.0726 | 74.967 | 24.954 |
| 310-A1184 | 2025-11-03 11:42 | 4.302 | CDG-1000T | 3.4918 | 3.0006 | 10.4776 | 74.963 | 24.957 |
| 310-A1184 | 2025-11-03 11:47 | 5.66 | CDG-1000T | 3.6953 | 3.1755 | 11.7347 | 74.967 | 24.969 |
| 310-A1184 | 2025-11-03 11:50 | 7.431 | CDG-1000T | 3.8761 | 3.3308 | 12.9108 | 74.969 | 24.961 |
| 310-A1184 | 2025-11-03 11:54 | 10.12 | CDG-1000T | 4.0524 | 3.4824 | 14.1121 | 74.957 | 24.964 |
| 310-A1184 | 2025-11-03 11:58 | 13.29 | CDG-1000T | 4.1839 | 3.5953 | 15.0424 | 74.978 | 24.973 |
| 310-A1184 | 2025-11-03 12:01 | 17.65 | CDG-1000T | 4.296 | 3.6915 | 15.8588 | 74.978 | 24.982 |
| 310-A1184 | 2025-11-03 12:05 | 23.61 | CDG-1000T | 4.3887 | 3.7714 | 16.5517 | 74.958 | 24.97 |
| 310-A1184 | 2025-11-03 12:09 | 32.05 | CDG-1000T | 4.4661 | 3.8381 | 17.1414 | 74.948 | 24.963 |
| 310-A1184 | 2025-11-03 12:13 | 43.25 | CDG-1000T | 4.5253 | 3.8888 | 17.5982 | 74.956 | 24.948 |
| 310-A1184 | 2025-11-03 12:17 | 57.01 | CDG-1000T | 4.5666 | 3.9243 | 17.9208 | 74.955 | 24.959 |
| 310-A1184 | 2025-11-03 12:22 | 75.98 | CDG-1000T | 4.6007 | 3.9535 | 18.1889 | 74.974 | 24.971 |
| 310-A1184 | 2025-11-03 12:25 | 99.42 | CDG-1000T | 4.6252 | 3.9747 | 18.3836 | 74.96 | 24.961 |
| 310-A1184 | 2025-11-03 12:30 | 133.3 | CDG-1000T | 4.6452 | 3.9918 | 18.5426 | 74.963 | 24.967 |
| 310-A1184 | 2025-11-03 12:34 | 176.9 | CDG-1000T | 4.6592 | 4.004 | 18.6552 | 74.946 | 24.96 |

… (331 more rows in the original file)

**Sheet: orientation**

| die\_id | date | p\_ref (Torr) | orientation | P\_heater (mW) | T\_plate - T\_frame (C) |
|---|---|---|---|---|---|
| 310-A1184 | 2025-12-02 | 760 | cap up | 18.9467 | 50 |
| 310-A1184 | 2025-12-02 | 760 | cap down | 18.9498 | 50 |
| 310-A1184 | 2025-12-02 | 760 | on edge, pads down | 18.945 | 50 |
| 310-A1184 | 2025-12-02 | 760 | on edge, pads left | 18.9481 | 50 |
| W07-R3C4 | 2025-12-03 | 760 | cap up | 32.6391 | 50 |
| W07-R3C4 | 2025-12-03 | 760 | cap down | 32.6438 | 50 |
| W07-R3C4 | 2025-12-03 | 760 | on edge, pads down | 32.6364 | 50 |
| W07-R3C4 | 2025-12-03 | 760 | on edge, pads left | 32.6411 | 50 |

**Sheet: cycling**

| die\_id | vent/pump cycles (1E-3 to 760 Torr) | P\_heater at 760 Torr (mW) | P\_heater at 1E-3 Torr (mW) | T\_plate - T\_frame (C) |
|---|---|---|---|---|
| W07-R3C5 | 0 | 32.5773 | 0.1862 | 50 |
| W07-R3C5 | 1 | 32.5786 | 0.1862 | 50 |
| W07-R3C5 | 10 | 32.5753 | 0.1862 | 50 |
| W07-R3C5 | 50 | 32.5808 | 0.1862 | 50 |
| W07-R3C5 | 100 | 32.5821 | 0.1862 | 50 |
| W07-R3C5 | 200 | 32.5834 | 0.1862 | 50 |

## PDG2\_die\_layout\_88-20455\_revB.dxf

[Open the file](inputs/PDG2_die_layout_88-20455_revB.dxf) · CAD drawing (DXF), 35 KB

```
Drawing with 47 objects on the layers 0, Defpoints, DEVICE_SI, TETHER_SIN, HEATER_PT, FRAME_RTD, PADS_AU, CAVITY, CAP_PORT, CAP_OUTLINE, BOND_RING, DIE_EDGE, NOTES
Text in the drawing:
F+
F-
T1
T2
S-
S+
PDG2 DIE LAYOUT - PLAN VIEW (CAP SIDE)
DWG 88-20455 REV B   UNITS: MICRONS   DRAWN DIMENSIONS
DEVICE_SI = 10 um Si device layer (plate, fins, frame)
TETHER_SIN = nitride only, Si removed below
CAVITY = 50 um deep recess in handle wafer, below device layer
CAP_PORT = gas ports through cap, 60 um dia, 6 pl
Cap recess (not shown) = 50 um above plate, same outline as CAVITY
Finger detail: 8 um fin / 2 um gap, 30 um overlap, 10 um tip clearance
```

## SR-26-0207\_prior\_art\_search.pdf

[Open the file](inputs/SR-26-0207_prior_art_search.pdf) · PDF, 48 KB

```
--- page 1 of 3 ---
Whitlock-Kessler Instruments   Global IP Operations   SR-26-0207   CONFIDENTIAL
Page 1
Prior art search: dual-gap MEMS Pirani
Prepared by Arthur Flores, IP Search, Global IP Operations. 2 April 2026. Search ref SR-26-0207. For
IDF-2026-0118.
Carl asked for a quick look ahead of the disclosure. I searched on MEMS thermal conductivity gauges with
more than one gap, lateral heat sinks, and interleaved fins near a heater. About 140 families screened, the
five below are the ones worth reading. What I have done is pull the passages. The technical comparison is
for the form, section 8. English text throughout, translated for R4.
Ref
Document
Owner
Published
R1
US 2013/0487216 A1, Micromachined thermal conductivity
vacuum gauge
Whitlock-Kessler Instruments
(ours, covers VG-310)
27 Jun 2013
R2
US 2016/0496133 A1, Wide range vacuum sensor with
plural filaments
Norvik Sensortechnik AG
18 Aug 2016
R3
Aldous and Perrin, "Lateral-gap microbridge Pirani gauges
in surface-micromachined polysilicon", Trans. Microsensor
Technology 9(3), 211-219
University paper
Sep 2014
R4
WO 2019/294407 A1, Vacuum measuring element and
method for manufacturing same
Hanabira Keiki KK
7 Mar 2019
R5
US 2018/0491872 A1, Microhotplate with rapid cool-down
structure
Pallas Microdevices, Inc.
22 Nov 2018
Search covered granted patents, published applications and open literature to 27 March 2026. Unpublished applications (less than
18 months from filing) cannot be seen.

--- page 2 of 3 ---
Whitlock-Kessler Instruments   Global IP Operations   SR-26-0207   CONFIDENTIAL
Page 2
R1 US 2013/0487216 A1
Our own. Application granted, in force. Thermal conductivity gauge used in VG-310.
[0021] A silicon plate 12, preferably 400 to 800 µm on a side, is suspended over a recess in substrate 10 by
silicon nitride tethers 14. A thin film platinum heater 16 on the plate is held at a constant temperature above
the substrate.
[0024] The plate is separated from the substrate, and from cap 20, by a gap of 20 to 100 µm, most
preferably 50 µm, on both faces.
[0031] Above approximately 300 Torr the heater power becomes substantially independent of pressure. In
such cases a second sensor of a different type may be used.
Claim 1. A vacuum gauge comprising a substrate, a plate suspended from the substrate by a plurality of
dielectric tethers, a resistive heater on the plate, and a cap, wherein the plate is spaced from each of the
substrate and the cap by a gap of between 20 and 100 µm.
R2 US 2016/0496133 A1
Norvik. Examination status: granted in EP, pending in US.
[0015] Sensor chip 1 carries a first heated membrane 2 having a gap of 100 µm to the opposing surface and
a second heated membrane 3, thermally separate from the first, having a gap of 3 µm. Each membrane has
its own heating resistor and its own control bridge.
[0018] Below a changeover pressure of about 20 Torr the output is formed from the first membrane. Above
it the output is formed from the second. In a blending region of 10 to 40 Torr the two signals are weighted.
[0022] The narrow gap is obtained by removing a sacrificial oxide layer beneath the second membrane.
R3 Aldous and Perrin (2014)
Journal paper.
p. 212 "Each device is a polysilicon bridge, 2 µm wide and 250 µm long, flanked on both sides by fixed
polysilicon heat sinks at a lateral spacing of 1.0 µm. The bridge is heated by passing current through it. All
parts are patterned in one etch of the structural layer."
p. 215 "The response extends from 0.1 Torr to above 760 Torr. Below 0.1 Torr the gas signal is lost under
conduction along the bridge into the anchors, since the area presented to the gas is small."
p. 218 "Reducing the lateral spacing shifts the curve to higher pressure as expected. Devices with two
spacings were not studied."
R4 WO 2019/294407 A1
Hanabira Keiki. Machine translation checked by a reader. Entered national phase in JP and KR only.
[0019] The single heat generating plate 5 faces lid 8. The inner surface of lid 8 has a step 9, whereby a
central part of the plate faces the lid at a narrow distance D1 and the peripheral part faces the lid at a wide
distance D2. As an example D1 is 8 µm and D2 is 100 µm.
[0020] As both parts belong to the one plate, one heater and one bridge suffice, and the pressure
characteristic is the sum of the characteristics of the narrow and the wide part.
[0023] The central part is 30 % to 50 % of the surface of the plate.
[0027] D1 is determined by the depth of the step and the thickness of the bonding layer. A D1 of less than 5
µm is not preferred, because contact may occur when the plate is warped. The variation of D1 in a wafer was
±1.2 µm.

--- page 3 of 3 ---
Whitlock-Kessler Instruments   Global IP Operations   SR-26-0207   CONFIDENTIAL
Page 3
[0030] By this embodiment the pressure could be measured from 1 × 10-3 Torr to approximately 400 Torr.
R5 US 2018/0491872 A1
Pallas. Gas sensor hotplate, not a pressure device.
[0012] Hotplate 20 is suspended in frame 22 by four arms. Fingers 24 extend from the edge of hotplate 20
and are interleaved with fingers 26 of frame 22, at a spacing of 5 to 15 µm. The fingers are formed with the
hotplate in the device layer of an SOI wafer.
[0014] The fingers increase conduction of heat through the ambient air when the heater is switched off,
shortening the cool-down between measurement pulses from 30 ms to 8 ms.
[0017] The device operates in ambient air at atmospheric pressure. The fingers may cover any number of
edges.
```
