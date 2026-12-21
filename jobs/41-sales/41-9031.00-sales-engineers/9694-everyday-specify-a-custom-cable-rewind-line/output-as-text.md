# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EF-12\_Q26-0417\_Lyle\_Creek\_Rewind\_Line.docx

[Open the file](output/EF-12_Q26-0417_Lyle_Creek_Rewind_Line.docx) · Word document, 48 KB

**APPLICATION DATA SHEET**

Winding and reeling machinery. Completed by Sales Engineering and released to Engineering before concept work starts. Add rows where the job needs them. Write N/A where an item does not apply.

Src column: C = stated by customer, K = calculated per ED-07, H = HFW standard or recommendation, O = open (list it in Section 13).

##### 1. Project

[TABLE]

##### 2. Application

[TABLE]

##### 3. Product range

[TABLE]

##### 4. Reels

4.1 Ship reels (take-up)

| **Code** | **Flange dia.** | **Drum dia.** | **Inside trav.** | **Overall width** | **Arbor / pin / pin radius** | **Tare (lb)** | **Max loaded (lb)** | **By P/N** |
|----------|-----------------|---------------|------------------|-------------------|------------------------------|---------------|---------------------|------------|
| R24      | 24              | 12            | 18               | 20.25             | 3.06 / 1.06 / 4.5            | 38            | 158                 | DT-012-P   |
| R30      | 30              | 14            | 18               | 20.50             | 3.06 / 1.06 / 4.5            | 61            | 276                 | DT-024-P   |
| R36      | 36              | 18            | 24               | 27.50             | 3.06 / 1.06 / 6.0            | 114           | 468                 | DT-048-P   |
| R42      | 42              | 22            | 26               | 30.00             | 3.06 / 1.06 / 6.0            | 172           | 690                 | DT-072-P   |
| R48      | 48              | 24            | 30               | 34.50             | 3.06 / 1.06 / 7.5            | 246           | 1,074               | RB-288-D   |
| R54      | 54              | 28            | 32               | 37.00             | 3.06 / 1.06 / 7.5            | 338           | 1,586               | LT-144-A   |

4.2 Master reels (payoff)

| **Code** | **Flange dia.** | **Drum dia.** | **Inside trav.** | **Overall width** | **Arbor / pin / pin radius** | **Tare (lb)** | **Max loaded (lb)** | **By P/N** |
|----------|-----------------|---------------|------------------|-------------------|------------------------------|---------------|---------------------|------------|
| M72      | 72              | 36            | 40               | 46.00             | 5.06 / 1.31 / 10.0           | 790           | 2,950               | DT-048-P   |
| M84      | 84              | 42            | 42               | 48.50             | 5.06 / 1.31 / 10.0           | 1,160         | 4,904               | LT-144-A   |

[TABLE]

##### 5. Take-up duty (calculated, no service factor)

[TABLE]

##### 6. Payoff duty (calculated, no service factor)

[TABLE]

##### 7. Line components

[TABLE]

##### 8. Production duty

| **No.** | **Item**                                                        | **Value**                                                                                                                                                                          | **Src** |
|---------|-----------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| 8.1     | Planned annual footage                                          | 55,250 kft in 2027, this line only.                                                                                                                                                | C       |
| 8.2     | Ship reels per year / master reels per year                     | 13,065 ship reels / 1,740 masters.                                                                                                                                                 | K       |
| 8.3     | Change times: ship reel / master                                | Targets: 3 min / 12 min. Today: about 7 min / 25 min. The 3 min covers cut, tape, full reel out, empty in, tail through slot, start.                                               | C       |
| 8.4     | Acceleration, normal stop, E-stop times                         | 15 s / 15 s / 5 s, at every speed on the list. Never faster than 5 s, the cable jumps off the sheave. From 1,000 fpm the line runs 125 ft in a normal stop and 42 ft in an E-stop. | C, K    |
| 8.5     | Hours needed: running, ship reel changes, master changes, total | Running 1,028.1 h + ramps 54.4 h, ship reel changes 653.3 h, master changes 348.0 h. Total 2,083.8 h per year.                                                                     | K       |
| 8.6     | Hours available                                                 | 2 shifts x 7.0 h x 250 days x 85% = 2,975 h per year.                                                                                                                              | C, K    |
| 8.7     | Loading of the line (%)                                         | 70.0%. The change times carry this: at today's 7 and 25 min the same plan needs 3,331.8 h, 112%.                                                                                   | K       |

##### 9. Reel handling and operation

[TABLE]

##### 10. Site and utilities

[TABLE]

##### 11. Controls and safety

[TABLE]

##### 12. Runoff at HFW

Date and acceptance conditions: Week of November 2, 2026, at HFW. LCC signs off on two full ship reels of each product at list speed, held to 3.7 (tension), 7.5 (winding) and 7.6 (length). LCC sends the masters and three empty reels for each product. The footage to send includes one extra put-up for threading and set-up. RB-432-D cannot be promised by then, so it is not one of the three.

[TABLE]

##### 13. Open items

| **No.** | **Open item**                                                                                             | **Affects**                                              | **Assumed until answered**                                                                                                                                                     | **Who**                    | **Due**                         |
|---------|-----------------------------------------------------------------------------------------------------------|----------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|---------------------------------|
| 1       | RB-432-D put-up is 4,600 ft, not the 5,000 ft Marketing wants. LCC to accept.                             | 4.4, 5, 6, 8                                             | 4,600 ft on R54                                                                                                                                                                | Heather Mendez             | May 1 \*                        |
| 2       | RB-432-D measured OD and weight. Today's figures are from the design sheet.                               | 4.4, 5.3, 5.4, 5.7 to 5.9, 5.11, 6.3, 6.5, 6.6, 7.1, 7.3 | 22.4 mm, 262 lb/kft. 36 in rolls still cover 22.6 mm                                                                                                                           | Heather Mendez             | After trial run, week of Aug 10 |
| 3       | How payoff tension is isolated (capstan or not), and how the payoff is driven.                            | 6, 7.1, 2.2, estimate                                    | Payoff tension = rewind tension. Payoff driven, not brake only (6.8)                                                                                                           | Barbara Torres             | At concept                      |
| 4       | RB-432-D sets the take-up and payoff torque but will not be at runoff.                                    | 12, acceptance                                           | Run the LT-144-A set-up reel first, off the full master, at 130 lbf. That covers the RB-432-D torques, and 600 lbf is allowed. First RB-432-D reels proved at LCC after Jan 11 | Heather Mendez to agree    | May 15 \*                       |
| 5       | Does the 12 ft tail count in the put-up length? On a 1,000 ft reel it is 1.2%, more than the +1% allowed. | 7.6, 7.8, controls                                       | Tail is counted in the put-up                                                                                                                                                  | Heather Mendez             | May 1 \*                        |
| 6       | Which side does the slotted left flange face on the machine, aisle or column side?                        | 7.8, take-up layout, tail holder                         | Aisle side, within operator reach                                                                                                                                              | Heather Mendez             | May 1 \*                        |
| 7       | MES link: OPC UA or flat file.                                                                            | 11.3, controls, estimate                                 | OPC UA, with flat file as a priced option                                                                                                                                      | LCC IT, via Heather Mendez | May 8                           |
| 8       | Label printer and barcode scanner: models, and who supplies them. Zumbach gauge model and output signals. | 7.9, 11.2, 11.3, estimate                                | HFW supplies printer and scanner. Gauge gives a dry contact                                                                                                                    | Heather Mendez             | May 8 \*                        |
| 9       | Copy of the LCC corporate safety spec.                                                                    | 11.5                                                     | Category 3 / PL d, as told to us                                                                                                                                               | Marcus Alexander           | May 1 \*                        |
| 10      | New LCC machine color standard. Comes after our proposal is due.                                          | 11.6, estimate                                           | HFW standard color, yellow guards                                                                                                                                              | Marcus Alexander           | End of May (his estimate)       |
| 11      | Date RW-2 and RW-5 are out and the bay is clear.                                                          | 1.8, installation                                        | Clear by December 21                                                                                                                                                           | Roger Vega                 | At order                        |

All dates 2026. \* = date proposed by HFW, not yet agreed.

##### 14. Release

|                                   | **Name**         | **Signature** | **Date** |
|-----------------------------------|------------------|---------------|----------|
| Sales Engineering                 | Mason Williamson |               |          |
| Engineering, accepted for concept | Barbara Torres   |               |          |

## Winding\_Calcs\_Q26-0417\_Lyle\_Creek.xlsx

[Open the file](output/Winding_Calcs_Q26-0417_Lyle_Creek.xlsx) · Excel workbook, 70 KB

**Sheet: Summary**

| Winding calculations, Lyle Creek Cable cut-to-length rewind line |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Quote Q26-0417. Supports EF-12 Sections 3 to 8. Method: ED-07 Rev 4. No service factor, friction or drive losses. Issued April 22, 2026. |   |   |   |   |   |   |   |   |
| To try a change: edit a yellow cell on Products or Inputs. "Now" recalculates; "Issued" stays as printed on the EF-12; "Change" shows what moved. |   |   |   |   |   |   |   |   |
| EF-12 item | Quantity | Unit | Issued | Now | Change | Governing P/N | Reel | Put-ups at this value |
| Take-up |   |   |   |   |   |   |   |   |
| 5.1 | Max loaded reel weight | lb | 1586 | 1586 | - | LT-144-A | R54 | 1 |
| 5.2 | Reel speed, max at empty drum | rpm | 318.31 | 318.31 | - | DT-006-S | R24 | 8 |
| 5.3 | Reel speed, min at full reel | rpm | 36.8787 | 36.8787 | - | RB-432-D | R54 | 1 |
| 5.4 | Tension torque, max at full reel | lb-ft | 258.938 | 258.938 | - | RB-432-D | R54 | 1 |
| 5.5 | Tension torque, min at empty drum | lb-ft | 4 | 4 | - | TC-002 | R24 | 1 |
| 5.6 | Running HP, max | hp | 1.8182 | 1.8182 | - | RB-432-D | R54 | 1 |
| 5.7 | Corner HP, highest single put-up | hp | 3.3629 | 3.3629 | - | RB-432-D | R54 | 1 |
| 5.8 | Corner HP, envelope | hp | 15.6935 | 15.6935 | - | RB-432-D torque, DT-006-S rpm | R54, R24 |   |
| 5.9 | Reel inertia, max WK² | lb-ft² | 4464.46 | 4464.46 | - | RB-432-D | R54 | 1 |
| 5.10 | Ramp torque, max | lb-ft | 43.2534 | 43.2534 | - | LT-144-A | R54 | 1 |
| 5.11 | Full-reel tension + ramp torque, max | lb-ft | 294.575 | 294.575 | - | RB-432-D | R54 | 1 |
| 5.12 | E-stop inertia torque, max | lb-ft | 129.76 | 129.76 | - | LT-144-A | R54 | 1 |
| Payoff |   |   |   |   |   |   |   |   |
| 6.1 | Max loaded master weight | lb | 4904 | 4904 | - | LT-144-A | M84 | 1 |
| 6.2 | Reel speed, max at empty drum | rpm | 106.103 | 106.103 | - | DT-006-S | M72 | 14 |
| 6.3 | Back-tension torque, max at full master | lb-ft | 392.589 | 392.589 | - | RB-432-D | M84 | 1 |
| 6.4 | Back-tension torque, min at empty drum | lb-ft | 12 | 12 | - | TC-002 | M72 | 1 |
| 6.5 | Reel inertia, max WK² | lb-ft² | 32209.2 | 32209.2 | - | RB-432-D | M84 | 1 |
| 6.6 | E-stop brake torque incl. tension, max | lb-ft | 901.325 | 901.325 | - | RB-432-D | M84 | 1 |
| 6.7 | E-stop inertia torque alone, max | lb-ft | 622.491 | 622.491 | - | LT-072-D | M84 | 1 |
| 6.8 | Ramp torque, max | lb-ft | 207.497 | 207.497 | - | LT-072-D | M84 | 1 |
| 6.8 | Cable pull to ramp a full master if payoff is not driven, max | lbf | 72.6769 | 72.6769 | - | LT-072-D | M84 | 1 |
| 6.8 | Put-ups where that pull exceeds the set tension | of 28 | 21 | 21 | - |   |   |   |
| Line components |   |   |   |   |   |   |   |   |
| 7.1 | Sheave / roll root diameter, min | in | 35.2756 | 35.2756 | - | RB-432-D | R54 | 1 |
| 7.3 | Traverse lead, smallest | in/rev | 0.1946 | 0.1946 | - | TC-002 | R24 | 1 |
| 7.3 | Traverse lead, largest | in/rev | 0.9083 | 0.9083 | - | RB-432-D | R54 | 1 |
| 7.4 | Traverse speed, max | in/min | 104.553 | 104.553 | - | FD-001-D2 | R24 | 1 |
| 4.4 | Put-up of RB-432-D used | ft | 4600 | 4600 | - | RB-432-D | R54 |   |
| Production duty |   |   |   |   |   |   |   |   |
| 8.1 | Planned annual footage | kft | 55250 | 55250 | - |   |   |   |
| 8.2 | Ship reels per year | reels | 13065 | 13065 | - |   |   |   |
| 8.2 | Master reels per year | reels | 1740 | 1740 | - |   |   |   |
| 8.5 | Running | h | 1028.08 | 1028.08 | - |   |   |   |
| 8.5 | Ramps | h | 54.4375 | 54.4375 | - |   |   |   |
| 8.5 | Ship reel changes | h | 653.25 | 653.25 | - |   |   |   |
| 8.5 | Master changes | h | 348 | 348 | - |   |   |   |
| 8.5 | Total hours needed | h | 2083.77 | 2083.77 | - |   |   |   |
| 8.6 | Hours available | h | 2975 | 2975 | - |   |   |   |
| 8.7 | Loading of the line |   | 0.7004 | 0.7004 | - |   |   |   |
| 8.7 | Loading at today's change times |   | 1.1199 | 1.1199 | - |   |   |   |
| Checks |   |   |   |   |   |   |   |   |
| Put-up rows needing attention on Take-up (fit, reel limits, bend, tension) |   |   |   | 0 |   |   |   |   |
| Rows needing attention on Payoff |   |   |   | 0 |   |   |   |   |
| Where more than one put-up ties for the extreme, "Governing P/N" shows the first in list order and the last column gives the count. |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs common to every put-up |   |   |   |
|---|---|---|---|
| Yellow cells with blue type are inputs. Everything else in the workbook is a formula. |   |   |   |
| Input | Value | Unit | Source |
| Winding efficiency | 0.9 |   | ED-07 sec. 3 |
| Flange clearance, minimum (or one cable width if greater) | 1 | in | ED-07 sec. 3 |
| Tare radius of gyration factor (x flange dia.) | 0.35 |   | ED-07 sec. 6 |
| Lead factor (x cable width) | 1.03 |   | ED-07 sec. 8 |
| Ramp time, zero to full speed | 15 | s | Mendez e-mail 15-Apr-2026, item 2 |
| Normal stop time | 15 | s | Mendez e-mail, item 2 |
| E-stop time | 5 | s | Mendez e-mail, item 2 |
| Tension tolerance, steady speed | 0.1 | +/- | Mendez e-mail, item 4 |
| Tension tolerance, ramping | 0.2 | +/- | Mendez e-mail, item 4 |
| Ship reel change, target | 3 | min | Visit notes 8-Apr-2026 |
| Master change, target | 12 | min | Visit notes |
| Ship reel change, today | 7 | min | Visit notes (about) |
| Master change, today | 25 | min | Visit notes (about) |
| Shifts per day | 2 |   | Visit notes |
| Run time per shift after breaks, meetings, handover | 7 | h | Visit notes (about) |
| Working days per year | 250 | d | Visit notes |
| Planning factor for downtime | 0.85 |   | Visit notes, Heather plans at 85% |
| Method notes |   |   |   |
| 1. Formulas, symbols and conventions follow ED-07 Rev 4. Figures are calculated loads: no service factor, friction or drive loss. Arbor, chuck and drive inertia is not in the WK² figures. |   |   |   |
| 2. Product data is PE-0588 Rev C (14-Apr-2026), in mm and lb/kft as Lyle Creek gave it. Reel data is RS-114 Rev F (02-Feb-2026). Nominal sizes and tares are used throughout. |   |   |   |
| 3. BO-024-S and LT-144-DA are obsolete and are not calculated (ED-07 sec. 11 and Mendez e-mail item 1). |   |   |   |
| 4. Flat drop: minor axis is radial (cable height h), major axis is axial (width w). Lead and flange clearance use w, bend checks use the minor axis. |   |   |   |
| 5. Payoff tension is taken equal to the rewind tension (ED-07 sec. 7) until the concept settles how payoff tension is isolated. |   |   |   |
| 6. Ship and master reels per year are each rounded up to whole reels, product by product. Master remnants are ignored (ED-07 sec. 10). |   |   |   |

**Sheet: Reels**

| Reels |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Schedule per RS-114 Rev F (in, lb). Wood and plywood reels vary: tare +/-8%, overall width +/-0.5 in, traverse +/-0.25 in. |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Flange dia. | Drum dia. | Inside traverse | Overall width | Arbor hole | Drive pin hole | Pin hole radius | Tare | Max gross | Max rpm | Material | Use |
| R20 | 20 | 10 | 12 | 14 | 2.06 | 0.69 | 3.5 | 22 | 350 | 450 | Plywood | Spooling dept. only, not on this line |
| R24 | 24 | 12 | 18 | 20.25 | 3.06 | 1.06 | 4.5 | 38 | 600 | 400 | Plywood | Take-up |
| R30 | 30 | 14 | 18 | 20.5 | 3.06 | 1.06 | 4.5 | 61 | 900 | 350 | Plywood | Take-up |
| R36 | 36 | 18 | 24 | 27.5 | 3.06 | 1.06 | 6 | 114 | 1500 | 300 | Wood | Take-up |
| R42 | 42 | 22 | 26 | 30 | 3.06 | 1.06 | 6 | 172 | 2000 | 250 | Wood | Take-up |
| R48 | 48 | 24 | 30 | 34.5 | 3.06 | 1.06 | 7.5 | 246 | 3000 | 250 | Wood | Take-up |
| R54 | 54 | 28 | 32 | 37 | 3.06 | 1.06 | 7.5 | 338 | 4000 | 200 | Wood | Take-up |
| R60 | 60 | 32 | 36 | 41.5 | 3.06 | 1.06 | 9 | 465 | 5000 | 200 | Wood | Wound at jacketing line 3, not on this line |
| M72 | 72 | 36 | 40 | 46 | 5.06 | 1.31 | 10 | 790 | 8000 | 150 | Fab. steel | Payoff |
| M84 | 84 | 42 | 42 | 48.5 | 5.06 | 1.31 | 10 | 1160 | 10000 | 120 | Fab. steel | Payoff |
| Duty by reel size (live) |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Put-ups | Max loaded (lb) | By P/N | Max rpm, empty drum | Max full-reel tension torque (lb-ft) | Envelope HP, this reel size alone | Gear change after this size: low-range HP | Gear change after this size: high-range HP | Larger of the two ranges (HP) |   |   |   |
| R24 | 8 | 158 | DT-012-P | 318.31 | 13.1912 | 0.7995 | 0.7995 | 13.4516 | 13.4516 |   |   |   |
| R30 | 6 | 276 | DT-024-P | 272.837 | 26.6018 | 1.3819 | 1.6123 | 10.4624 | 10.4624 |   |   |   |
| R36 | 3 | 468.24 | DT-048-P | 212.207 | 45.4133 | 1.8349 | 2.7524 | 6.8481 | 6.8481 |   |   |   |
| R42 | 3 | 690.24 | DT-072-P | 138.899 | 77.9161 | 2.0606 | 4.7223 | 6.2774 | 6.2774 |   |   |   |
| R48 | 4 | 1074 | RB-288-D | 127.324 | 182.756 | 4.4305 | 11.0763 | 4.0355 | 11.0763 |   |   |   |
| R54 | 4 | 1586 | LT-144-A | 81.8511 | 258.938 | 4.0355 | n/a | n/a | n/a |   |   |   |
| Code | Put-ups | Max loaded (lb) | By P/N | Max rpm, empty drum | Max full-master back-tension torque (lb-ft) |   |   |   |   |   |   |   |
| M72 | 18 | 2950 | DT-048-P | 106.103 | 127.462 |   |   |   |   |   |   |   |
| M84 | 10 | 4904 | LT-144-A | 72.7565 | 392.589 |   |   |   |   |   |   |   |

**Sheet: Products**

| Products, one row per put-up |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From PE-0588 Rev C. Change speed, tension, put-up or reel here (yellow) and every sheet follows. Purple = put-up calculated on the 432 ribbon sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LCC P/N | Description | OD / minor axis (mm) | Major axis, flat only (mm) | Weight (lb/kft) | Rewind tension (lbf) | Max allowable tension (lbf) | Min bend radius, loaded (x OD) | Min bend radius, unloaded (x OD) | Line speed (fpm) | Put-up (ft) | Ship reel | Master reel | Master length (ft) | 2027 plan (kft) | Height h (in) |
| DT-006-S | 6F tight-buffered distribution, OFNR | 5.1 |   | 15 | 10 | 150 | 20 | 10 | 1000 | 5000 | R24 | M72 | 40000 | 2850 | 0.2008 |
| DT-006-P | 6F tight-buffered distribution, OFNP | 5 |   | 16 | 10 | 150 | 20 | 10 | 1000 | 5000 | R24 | M72 | 40000 | 1900 | 0.1969 |
| DT-012-S | 12F tight-buffered distribution, OFNR | 6.2 |   | 22 | 12 | 220 | 20 | 10 | 1000 | 5000 | R24 | M72 | 40000 | 5600 | 0.2441 |
| DT-012-P | 12F tight-buffered distribution, OFNP | 6.1 |   | 24 | 12 | 220 | 20 | 10 | 1000 | 5000 | R24 | M72 | 40000 | 4700 | 0.2402 |
| DT-012-P1 | 12F tight-buffered distribution, OFNP, 1 kft put-up | 6.1 |   | 24 | 12 | 220 | 20 | 10 | 1000 | 1000 | R24 | M72 | 40000 | 950 | 0.2402 |
| DT-024-S | 24F tight-buffered distribution, OFNR | 8.4 |   | 40 | 18 | 300 | 20 | 10 | 1000 | 5000 | R30 | M72 | 30000 | 3400 | 0.3307 |
| DT-024-P | 24F tight-buffered distribution, OFNP | 8.2 |   | 43 | 18 | 300 | 20 | 10 | 1000 | 5000 | R30 | M72 | 30000 | 2600 | 0.3228 |
| DT-048-P | 48F distribution, subunitized, OFNP | 13.4 |   | 108 | 35 | 500 | 20 | 10 | 800 | 3280 | R36 | M72 | 20000 | 1150 | 0.5276 |
| DT-072-P | 72F distribution, subunitized, OFNP | 16.6 |   | 158 | 50 | 600 | 20 | 10 | 800 | 3280 | R42 | M72 | 13500 | 820 | 0.6535 |
| BO-006-S | 6F breakout, 2.0 mm subunits, OFNR | 8.9 |   | 46 | 20 | 300 | 20 | 10 | 800 | 3000 | R30 | M72 | 25000 | 560 | 0.3504 |
| BO-012-S | 12F breakout, 2.0 mm subunits, OFNR | 12.6 |   | 92 | 30 | 450 | 20 | 10 | 800 | 3000 | R36 | M72 | 20000 | 740 | 0.4961 |
| TC-002 | 2F tactical, polyurethane | 4.8 |   | 14 | 8 | 400 | 10 | 5 | 1000 | 3280 | R24 | M72 | 40000 | 1480 | 0.189 |
| TC-004 | 4F tactical, polyurethane | 5.5 |   | 18 | 10 | 400 | 10 | 5 | 1000 | 3280 | R24 | M72 | 40000 | 2300 | 0.2165 |
| TC-012 | 12F tactical, polyurethane | 7.4 |   | 32 | 15 | 400 | 10 | 5 | 1000 | 3280 | R30 | M72 | 30000 | 980 | 0.2913 |
| FD-001-D | 1F flat drop, dielectric | 4.5 | 8.1 | 24 | 20 | 300 | 20 | 10 | 1000 | 5000 | R30 | M72 | 35000 | 5200 | 0.1772 |
| FD-001-D2 | 1F flat drop, dielectric, 2 kft put-up | 4.5 | 8.1 | 24 | 20 | 300 | 20 | 10 | 1000 | 2000 | R24 | M72 | 35000 | 2400 | 0.1772 |
| FD-002-T | 2F flat drop, toneable (24 AWG tracer) | 4.6 | 9.4 | 33 | 20 | 300 | 20 | 10 | 1000 | 5000 | R36 | M72 | 30000 | 2100 | 0.1811 |
| RD-012-D | 12F round drop, dielectric | 7.9 |   | 35 | 25 | 300 | 20 | 10 | 1000 | 5000 | R30 | M72 | 30000 | 3300 | 0.311 |
| LT-012-D | 12F loose tube, all-dielectric | 10.2 |   | 56 | 50 | 600 | 20 | 10 | 800 | 6000 | R42 | M84 | 36000 | 2600 | 0.4016 |
| LT-024-D | 24F loose tube, all-dielectric | 10.4 |   | 58 | 50 | 600 | 20 | 10 | 800 | 6000 | R42 | M84 | 36000 | 2250 | 0.4094 |
| LT-072-D | 72F loose tube, all-dielectric | 11.4 |   | 72 | 60 | 600 | 20 | 10 | 800 | 6000 | R48 | M84 | 36000 | 1900 | 0.4488 |
| LT-096-D | 96F loose tube, all-dielectric | 13.2 |   | 96 | 70 | 600 | 20 | 10 | 600 | 6000 | R48 | M84 | 30000 | 1080 | 0.5197 |
| LT-144-D | 144F loose tube, all-dielectric | 15.8 |   | 138 | 80 | 600 | 20 | 10 | 600 | 6000 | R54 | M84 | 24000 | 1320 | 0.622 |
| LT-072-A | 72F loose tube, single armor | 13 |   | 122 | 70 | 600 | 20 | 10 | 600 | 6000 | R48 | M84 | 30000 | 960 | 0.5118 |
| LT-096-A | 96F loose tube, single armor | 14.9 |   | 154 | 80 | 600 | 20 | 10 | 600 | 6000 | R54 | M84 | 24000 | 540 | 0.5866 |
| LT-144-A | 144F loose tube, single armor | 17.6 |   | 208 | 90 | 600 | 20 | 10 | 600 | 6000 | R54 | M84 | 18000 | 720 | 0.6929 |
| RB-288-D | 288F ribbon in loose tube, all-dielectric | 19.6 |   | 207 | 100 | 600 | 20 | 10 | 500 | 4000 | R48 | M84 | 16000 | 480 | 0.7717 |
| RB-432-D | 432F ribbon in loose tube, all-dielectric | 22.4 |   | 262 | 120 | 600 | 20 | 10 | 500 | 4600 | R54 | M84 | 14000 | 370 | 0.8819 |
| Total |   |   |   |   |   |   |   |   |   |   |   |   |   | 55250 | agrees with PE-0588 total, 55,250 kft |
| Left out (obsolete) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| BO-024-S | 24F breakout, 2.0 mm subunits, OFNR | Last order Q4 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LT-144-DA | 144F loose tube, double armor | Superseded by LT-144-A, 11/2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Take-up**

| Take-up, one row per put-up |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Full reel and empty drum per ED-07 sec. 3 to 9. Green = governing value in the column. Row check covers fit, reel weight and rpm limits, drum bend, and tension +20% against max allowable. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| (A) | (B) | (C) | (D) | (E) | (F) | (G) | (H) | (I) | (J) | (K) | (L) | (M) | (N) | (O) | (P) |
| P/N | Ship reel | Speed V (fpm) | Tension P (lbf) | Flange F (in) | Drum D (in) | Traverse T (in) | Tare (lb) | Put-up L (ft) | Clearance c (in) | Max capacity (ft) | Put-up / capacity | Build dia. B (in) | Flange left above cable (in) | Fits? | Cable weight (lb) |
| DT-006-S | R24 | 1000 | 10 | 24 | 12 | 18 | 38 | 5000 | 1 | 8941.9 | 0.5592 | 18.2788 | 2.8606 | OK | 75 |
| DT-006-P | R24 | 1000 | 10 | 24 | 12 | 18 | 38 | 5000 | 1 | 9303.15 | 0.5375 | 18.0758 | 2.9621 | OK | 80 |
| DT-012-S | R24 | 1000 | 12 | 24 | 12 | 18 | 38 | 5000 | 1 | 6050.44 | 0.8264 | 20.6148 | 1.6926 | OK | 110 |
| DT-012-P | R24 | 1000 | 12 | 24 | 12 | 18 | 38 | 5000 | 1 | 6250.44 | 0.7999 | 20.3956 | 1.8022 | OK | 120 |
| DT-012-P1 | R24 | 1000 | 12 | 24 | 12 | 18 | 38 | 1000 | 1 | 6250.44 | 0.16 | 14.0853 | 4.9573 | OK | 24 |
| DT-024-S | R30 | 1000 | 18 | 30 | 14 | 18 | 61 | 5000 | 1 | 5700.46 | 0.8771 | 26.6786 | 1.6607 | OK | 200 |
| DT-024-P | R30 | 1000 | 18 | 30 | 14 | 18 | 61 | 5000 | 1 | 5981.92 | 0.8359 | 26.2199 | 1.8901 | OK | 215 |
| DT-048-P | R36 | 800 | 35 | 36 | 18 | 24 | 114 | 3280 | 1 | 4226.14 | 0.7761 | 31.1406 | 2.4297 | OK | 354.24 |
| DT-072-P | R42 | 800 | 50 | 42 | 22 | 26 | 172 | 3280 | 1 | 4001.66 | 0.8197 | 37.3997 | 2.3001 | OK | 518.24 |
| BO-006-S | R30 | 800 | 20 | 30 | 14 | 18 | 61 | 3000 | 1 | 5077.95 | 0.5908 | 23.3106 | 3.3447 | OK | 138 |
| BO-012-S | R36 | 800 | 30 | 36 | 18 | 24 | 114 | 3000 | 1 | 4779.83 | 0.6276 | 29.0894 | 3.4553 | OK | 276 |
| TC-002 | R24 | 1000 | 8 | 24 | 12 | 18 | 38 | 3280 | 1 | 10094.6 | 0.3249 | 15.9523 | 4.0239 | OK | 45.92 |
| TC-004 | R24 | 1000 | 10 | 24 | 12 | 18 | 38 | 3280 | 1 | 7688.55 | 0.4266 | 17.0014 | 3.4993 | OK | 59.04 |
| TC-012 | R30 | 1000 | 15 | 30 | 14 | 18 | 61 | 3280 | 1 | 7345.22 | 0.4465 | 21.4143 | 4.2929 | OK | 104.96 |
| FD-001-D | R30 | 1000 | 20 | 30 | 14 | 18 | 61 | 5000 | 1 | 11035 | 0.4531 | 21.5041 | 4.248 | OK | 120 |
| FD-001-D2 | R24 | 1000 | 20 | 24 | 12 | 18 | 38 | 2000 | 1 | 6380.76 | 0.3134 | 15.8294 | 4.0853 | OK | 48 |
| FD-002-T | R36 | 1000 | 20 | 36 | 18 | 24 | 114 | 5000 | 1 | 17549.6 | 0.2849 | 23.6863 | 6.1568 | OK | 165 |
| RD-012-D | R30 | 1000 | 25 | 30 | 14 | 18 | 61 | 5000 | 1 | 6444.87 | 0.7758 | 25.5378 | 2.2311 | OK | 175 |
| LT-012-D | R42 | 800 | 50 | 42 | 22 | 26 | 172 | 6000 | 1 | 10598.8 | 0.5661 | 33.4032 | 4.2984 | OK | 336 |
| LT-024-D | R42 | 800 | 50 | 42 | 22 | 26 | 172 | 6000 | 1 | 10195.1 | 0.5885 | 33.7756 | 4.1122 | OK | 348 |
| LT-072-D | R48 | 800 | 60 | 48 | 24 | 30 | 246 | 6000 | 1 | 13509.9 | 0.4441 | 35.4957 | 6.2521 | OK | 432 |
| LT-096-D | R48 | 600 | 70 | 48 | 24 | 30 | 246 | 6000 | 1 | 10076.6 | 0.5954 | 38.6391 | 4.6805 | OK | 576 |
| LT-144-D | R54 | 600 | 80 | 54 | 28 | 32 | 338 | 6000 | 1 | 9353.1 | 0.6415 | 44.8963 | 4.5519 | OK | 828 |
| LT-072-A | R48 | 600 | 70 | 48 | 24 | 30 | 246 | 6000 | 1 | 10389 | 0.5775 | 38.2806 | 4.8597 | OK | 732 |
| LT-096-A | R54 | 600 | 80 | 54 | 28 | 32 | 338 | 6000 | 1 | 10517.1 | 0.5705 | 43.3515 | 5.3242 | OK | 924 |
| LT-144-A | R54 | 600 | 90 | 54 | 28 | 32 | 338 | 6000 | 1 | 7537.8 | 0.796 | 48.0864 | 2.9568 | OK | 1248 |
| RB-288-D | R48 | 500 | 100 | 48 | 24 | 30 | 246 | 4000 | 1 | 4570.34 | 0.8752 | 43.8614 | 2.0693 | OK | 828 |
| RB-432-D | R54 | 500 | 120 | 54 | 28 | 32 | 338 | 4600 | 1 | 4653.44 | 0.9885 | 51.7876 | 1.1062 | OK | 1205.2 |

… (more columns in the original file)

**Sheet: Payoff**

| Payoff, one row per put-up |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Full master and empty drum. Payoff tension = rewind tension until the concept settles isolation (ED-07 sec. 7). Columns X to Z are an addition to ED-07 for the payoff drive decision. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| (A) | (B) | (C) | (D) | (E) | (F) | (G) | (H) | (I) | (J) | (K) | (L) | (M) | (N) | (O) | (P) |
| P/N | Master reel | Speed V (fpm) | Back-tension P (lbf) | Flange F (in) | Drum D (in) | Traverse T (in) | Tare (lb) | Master length (ft) | Max capacity (ft) | Build dia. B (in) | Fits? | Cable weight (lb) | Loaded master (lb) | Reel limit (lb) | Reel rpm, empty drum |
| DT-006-S | M72 | 1000 | 10 | 72 | 36 | 40 | 790 | 40000 | 210631 | 44.5019 | OK | 600 | 1390 | 8000 | 106.103 |
| DT-006-P | M72 | 1000 | 10 | 72 | 36 | 40 | 790 | 40000 | 219141 | 44.2023 | OK | 640 | 1430 | 8000 | 106.103 |
| DT-012-S | M72 | 1000 | 12 | 72 | 36 | 40 | 790 | 40000 | 142521 | 48.0364 | OK | 880 | 1670 | 8000 | 106.103 |
| DT-012-P | M72 | 1000 | 12 | 72 | 36 | 40 | 790 | 40000 | 147232 | 47.6983 | OK | 960 | 1750 | 8000 | 106.103 |
| DT-012-P1 | M72 | 1000 | 12 | 72 | 36 | 40 | 790 | 40000 | 147232 | 47.6983 | OK | 960 | 1750 | 8000 | 106.103 |
| DT-024-S | M72 | 1000 | 18 | 72 | 36 | 40 | 790 | 30000 | 77643.4 | 51.8509 | OK | 1200 | 1990 | 8000 | 106.103 |
| DT-024-P | M72 | 1000 | 18 | 72 | 36 | 40 | 790 | 30000 | 81477.1 | 51.2152 | OK | 1290 | 2080 | 8000 | 106.103 |
| DT-048-P | M72 | 800 | 35 | 72 | 36 | 40 | 790 | 20000 | 30510.8 | 60.4851 | OK | 2160 | 2950 | 8000 | 84.8826 |
| DT-072-P | M72 | 800 | 50 | 72 | 36 | 40 | 790 | 13500 | 19881.4 | 61.1818 | OK | 2133 | 2923 | 8000 | 84.8826 |
| BO-006-S | M72 | 800 | 20 | 72 | 36 | 40 | 790 | 25000 | 69164.5 | 50.9774 | OK | 1150 | 1940 | 8000 | 84.8826 |
| BO-012-S | M72 | 800 | 30 | 72 | 36 | 40 | 790 | 20000 | 34508.2 | 58.1789 | OK | 1840 | 2630 | 8000 | 84.8826 |
| TC-002 | M72 | 1000 | 8 | 72 | 36 | 40 | 790 | 40000 | 237783 | 43.615 | OK | 560 | 1350 | 8000 | 106.103 |
| TC-004 | M72 | 1000 | 10 | 72 | 36 | 40 | 790 | 40000 | 181108 | 45.7383 | OK | 720 | 1510 | 8000 | 106.103 |
| TC-012 | M72 | 1000 | 15 | 72 | 36 | 40 | 790 | 30000 | 100046 | 48.7514 | OK | 960 | 1750 | 8000 | 106.103 |
| FD-001-D | M72 | 1000 | 20 | 72 | 36 | 40 | 790 | 35000 | 150302 | 46.2087 | OK | 840 | 1630 | 8000 | 106.103 |
| FD-001-D2 | M72 | 1000 | 20 | 72 | 36 | 40 | 790 | 35000 | 150302 | 46.2087 | OK | 840 | 1630 | 8000 | 106.103 |
| FD-002-T | M72 | 1000 | 20 | 72 | 36 | 40 | 790 | 30000 | 126700 | 46.3611 | OK | 990 | 1780 | 8000 | 106.103 |
| RD-012-D | M72 | 1000 | 25 | 72 | 36 | 40 | 790 | 30000 | 87782.7 | 50.276 | OK | 1050 | 1840 | 8000 | 106.103 |
| LT-012-D | M84 | 800 | 50 | 84 | 42 | 42 | 1160 | 36000 | 76093.8 | 64.1138 | OK | 2016 | 3176 | 10000 | 72.7565 |
| LT-024-D | M84 | 800 | 50 | 84 | 42 | 42 | 1160 | 36000 | 73195.2 | 64.8344 | OK | 2088 | 3248 | 10000 | 72.7565 |
| LT-072-D | M84 | 800 | 60 | 84 | 42 | 42 | 1160 | 36000 | 60917.2 | 68.5215 | OK | 2592 | 3752 | 10000 | 72.7565 |
| LT-096-D | M84 | 600 | 70 | 84 | 42 | 42 | 1160 | 30000 | 45436.2 | 70.9854 | OK | 2880 | 4040 | 10000 | 54.5674 |
| LT-144-D | M84 | 600 | 80 | 84 | 42 | 42 | 1160 | 24000 | 31712.9 | 74.2811 | OK | 3312 | 4472 | 10000 | 54.5674 |
| LT-072-A | M84 | 600 | 70 | 84 | 42 | 42 | 1160 | 30000 | 46845 | 70.2882 | OK | 3660 | 4820 | 10000 | 54.5674 |
| LT-096-A | M84 | 600 | 80 | 84 | 42 | 42 | 1160 | 24000 | 35659.6 | 71.4299 | OK | 3696 | 4856 | 10000 | 54.5674 |
| LT-144-A | M84 | 600 | 90 | 84 | 42 | 42 | 1160 | 18000 | 25557.8 | 72.5069 | OK | 3744 | 4904 | 10000 | 54.5674 |
| RB-288-D | M84 | 500 | 100 | 84 | 42 | 42 | 1160 | 16000 | 20608.1 | 74.9328 | OK | 3312 | 4472 | 10000 | 45.4728 |
| RB-432-D | M84 | 500 | 120 | 84 | 42 | 42 | 1160 | 14000 | 15778.1 | 78.5178 | OK | 3668 | 4828 | 10000 | 45.4728 |

… (more columns in the original file)

**Sheet: Hours**

| Production hours, one row per put-up |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Per ED-07 sec. 10. One ramp time per ship reel covers the speed lost ramping up and down. |   |   |   |   |   |   |   |   |   |   |   |   |
| (A) | (B) | (C) | (D) | (E) | (F) | (G) | (H) | (I) | (J) | (K) | (L) | (M) |
| P/N | 2027 plan (kft) | Speed (fpm) | Put-up (ft) | Master length (ft) | Ship reels / year | Masters / year | Running (h) | Ramps (h) | Ship reel changes (h) | Master changes (h) | Total (h) | Share of total |
| DT-006-S | 2850 | 1000 | 5000 | 40000 | 570 | 72 | 47.5 | 2.375 | 28.5 | 14.4 | 92.775 | 0.0445 |
| DT-006-P | 1900 | 1000 | 5000 | 40000 | 380 | 48 | 31.6667 | 1.5833 | 19 | 9.6 | 61.85 | 0.0297 |
| DT-012-S | 5600 | 1000 | 5000 | 40000 | 1120 | 140 | 93.3333 | 4.6667 | 56 | 28 | 182 | 0.0873 |
| DT-012-P | 4700 | 1000 | 5000 | 40000 | 940 | 118 | 78.3333 | 3.9167 | 47 | 23.6 | 152.85 | 0.0734 |
| DT-012-P1 | 950 | 1000 | 1000 | 40000 | 950 | 24 | 15.8333 | 3.9583 | 47.5 | 4.8 | 72.0917 | 0.0346 |
| DT-024-S | 3400 | 1000 | 5000 | 30000 | 680 | 114 | 56.6667 | 2.8333 | 34 | 22.8 | 116.3 | 0.0558 |
| DT-024-P | 2600 | 1000 | 5000 | 30000 | 520 | 87 | 43.3333 | 2.1667 | 26 | 17.4 | 88.9 | 0.0427 |
| DT-048-P | 1150 | 800 | 3280 | 20000 | 351 | 58 | 23.9583 | 1.4625 | 17.55 | 11.6 | 54.5708 | 0.0262 |
| DT-072-P | 820 | 800 | 3280 | 13500 | 250 | 61 | 17.0833 | 1.0417 | 12.5 | 12.2 | 42.825 | 0.0206 |
| BO-006-S | 560 | 800 | 3000 | 25000 | 187 | 23 | 11.6667 | 0.7792 | 9.35 | 4.6 | 26.3958 | 0.0127 |
| BO-012-S | 740 | 800 | 3000 | 20000 | 247 | 37 | 15.4167 | 1.0292 | 12.35 | 7.4 | 36.1958 | 0.0174 |
| TC-002 | 1480 | 1000 | 3280 | 40000 | 452 | 37 | 24.6667 | 1.8833 | 22.6 | 7.4 | 56.55 | 0.0271 |
| TC-004 | 2300 | 1000 | 3280 | 40000 | 702 | 58 | 38.3333 | 2.925 | 35.1 | 11.6 | 87.9583 | 0.0422 |
| TC-012 | 980 | 1000 | 3280 | 30000 | 299 | 33 | 16.3333 | 1.2458 | 14.95 | 6.6 | 39.1292 | 0.0188 |
| FD-001-D | 5200 | 1000 | 5000 | 35000 | 1040 | 149 | 86.6667 | 4.3333 | 52 | 29.8 | 172.8 | 0.0829 |
| FD-001-D2 | 2400 | 1000 | 2000 | 35000 | 1200 | 69 | 40 | 5 | 60 | 13.8 | 118.8 | 0.057 |
| FD-002-T | 2100 | 1000 | 5000 | 30000 | 420 | 70 | 35 | 1.75 | 21 | 14 | 71.75 | 0.0344 |
| RD-012-D | 3300 | 1000 | 5000 | 30000 | 660 | 110 | 55 | 2.75 | 33 | 22 | 112.75 | 0.0541 |
| LT-012-D | 2600 | 800 | 6000 | 36000 | 434 | 73 | 54.1667 | 1.8083 | 21.7 | 14.6 | 92.275 | 0.0443 |
| LT-024-D | 2250 | 800 | 6000 | 36000 | 375 | 63 | 46.875 | 1.5625 | 18.75 | 12.6 | 79.7875 | 0.0383 |
| LT-072-D | 1900 | 800 | 6000 | 36000 | 317 | 53 | 39.5833 | 1.3208 | 15.85 | 10.6 | 67.3542 | 0.0323 |
| LT-096-D | 1080 | 600 | 6000 | 30000 | 180 | 36 | 30 | 0.75 | 9 | 7.2 | 46.95 | 0.0225 |
| LT-144-D | 1320 | 600 | 6000 | 24000 | 220 | 55 | 36.6667 | 0.9167 | 11 | 11 | 59.5833 | 0.0286 |
| LT-072-A | 960 | 600 | 6000 | 30000 | 160 | 32 | 26.6667 | 0.6667 | 8 | 6.4 | 41.7333 | 0.02 |
| LT-096-A | 540 | 600 | 6000 | 24000 | 90 | 23 | 15 | 0.375 | 4.5 | 4.6 | 24.475 | 0.0117 |
| LT-144-A | 720 | 600 | 6000 | 18000 | 120 | 40 | 20 | 0.5 | 6 | 8 | 34.5 | 0.0166 |
| RB-288-D | 480 | 500 | 4000 | 16000 | 120 | 30 | 16 | 0.5 | 6 | 6 | 28.5 | 0.0137 |
| RB-432-D | 370 | 500 | 4600 | 14000 | 81 | 27 | 12.3333 | 0.3375 | 4.05 | 5.4 | 22.1208 | 0.0106 |
| Total | 55250 |   |   |   | 13065 | 1740 | 1028.08 | 54.4375 | 653.25 | 348 | 2083.77 |   |
| Loading of the line |   |   | At target change times | At today's change times |   |   |   |   |   |   |   |   |
| Ship reel change / master change (min) |   |   | 3 / 12 | 7 / 25 |   |   |   |   |   |   |   |   |
| Hours needed |   |   | 2083.77 | 3331.77 |   |   |   |   |   |   |   |   |
| Hours available (shifts x h x days x 85%) |   |   | 2975 | 2975 |   |   |   |   |   |   |   |   |
| Loading of the line |   |   | 0.7004 | 1.1199 |   |   |   |   |   |   |   |   |
| Ship reel change that would fill the line (min), master change as above |   |   | 7.0929 | 5.3616 |   |   |   |   |   |   |   |   |

**Sheet: 432 ribbon**

| RB-432-D on an R54: what length fits? |   |   |   |
|---|---|---|---|
| Heather's question, e-mail 15-Apr-2026 item 3. OD and weight come from the Products sheet, so a measured value typed there settles this again. |   |   |   |
| Item | Value | Unit | Basis |
| Cable OD | 22.4 | mm | PE-0588 Rev C, preliminary |
| Cable OD | 0.8819 | in |   |
| Reel | R54 |   | Reels sheet |
| Flange F | 54 | in |   |
| Drum D | 28 | in |   |
| Inside traverse T | 32 | in | Nominal; wood reels vary +/-0.25 in |
| Flange clearance c | 1 | in | Greater of 1.0 in and one cable width |
| Largest build B = F - 2c | 52 | in | ED-07 sec. 3 |
| Max capacity | 4653.44 | ft | ED-07 sec. 3 |
| Length Marketing wants | 5000 | ft | Mendez e-mail, item 3 |
| Build dia. at that length | 53.3572 | in | Against the largest build above |
| Does it fit? | No |   | Compare with max capacity |
| Put-up used for the machine | 4600 | ft | Rounded down to 100 ft, per the e-mail. Feeds the Products sheet. |
| Margin to capacity | 53.436 | ft |   |
| OD at which this put-up stops fitting | 22.5297 | mm | Nominal reel. Spec tolerance on OD is +/-0.2 mm. |
| OD at which the length wanted would fit | 21.6098 | mm | For information |
| Put-up that fits (ft), by measured OD and reel traverse |   |   |   |
| Measured OD (mm) | T low: 31.75 in | T nominal: 32.00 in | T high: 32.25 in |
| 22 | 4700 | 4800 | 4800 |
| 22.2 | 4700 | 4700 | 4700 |
| 22.4 | 4600 | 4600 | 4600 |
| 22.5 | 4500 | 4600 | 4600 |
| 22.6 | 4500 | 4500 | 4600 |
| 22.8 | 4400 | 4400 | 4500 |
| As issued: 4,600 ft holds at the design OD. If the trial cable (week of August 10) measures 22.6 mm, inside the +0.2 mm tolerance, the put-up drops to 4,500 ft. |   |   |   |
| Whole put-ups per full master | 3 |   | at 5,000 ft it would be 2 per 14,000 ft master |

**Sheet: Runoff**

| Runoff products, week of November 2, 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| RB-432-D is left out because Heather cannot promise it by then. Column "range" is the extreme over all 28 put-ups, RB-432-D included. |   |   |   |   |   |   |   |   |
| Quantity | TC-002 | Share of range extreme | FD-001-D2 | Share of range extreme | LT-144-A | Share of range extreme | Range extreme, all 28 put-ups | Set by |
| Ship reel | R24 |   | R24 |   | R54 |   |   |   |
| Put-up (ft) | 3280 |   | 2000 |   | 6000 |   |   |   |
| Line speed (fpm) | 1000 | 1 | 1000 | 1 | 600 | 0.6 | 1000 | DT-006-S |
| Tension (lbf) | 8 | 0.0667 | 20 | 0.1667 | 90 | 0.75 | 120 | RB-432-D |
| Tension torque, empty drum (lb-ft), lowest | 4 | 1 | 10 | 0.4 | 105 | 0.0381 | 4 | TC-002 |
| Reel rpm, empty drum | 318.31 | 1 | 318.31 | 1 | 81.8511 | 0.2571 | 318.31 | DT-006-S |
| Traverse speed (in/min) | 61.9576 | 0.5926 | 104.553 | 1 | 58.4172 | 0.5587 | 104.553 | FD-001-D2 |
| Lead (in/rev), finest | 0.1946 | 1 | 0.3285 | 0.5926 | 0.7137 | 0.2727 | 0.1946 | TC-002 |
| Loaded ship reel (lb) | 83.92 | 0.0529 | 86 | 0.0542 | 1586 | 1 | 1586 | LT-144-A |
| Tension torque, full reel (lb-ft) | 5.3174 | 0.0205 | 13.1912 | 0.0509 | 180.324 | 0.6964 | 258.938 | RB-432-D |
| Tension + ramp torque (lb-ft) | 7.1057 | 0.0241 | 15.0224 | 0.051 | 223.577 | 0.759 | 294.575 | RB-432-D |
| Take-up E-stop inertia torque (lb-ft) | 5.3648 | 0.0413 | 5.4937 | 0.0423 | 129.76 | 1 | 129.76 | LT-144-A |
| Loaded master (lb) | 1350 | 0.2753 | 1630 | 0.3324 | 4904 | 1 | 4904 | LT-144-A |
| Payoff E-stop torque incl. tension (lb-ft) | 301.079 | 0.334 | 359.809 | 0.3992 | 883.175 | 0.9799 | 901.325 | RB-432-D |
| Footage |   |   |   |   |   |   |   |   |
| Sign-off reels | 2 |   | 2 |   | 2 |   |   |   |
| Footage on sign-off reels (ft) | 6560 |   | 4000 |   | 12000 |   |   |   |
| Put-ups for threading and set-up | 1 |   | 1 |   | 1 |   |   |   |
| Footage to ask Lyle Creek to send (ft) | 10000 |   | 6000 |   | 18000 |   |   |   |
| Empty ship reels to send | 3 |   | 3 |   | 3 |   |   |   |
| Share of range extreme: 100% (green) means this product sets it. For the two lowest-value rows it is extreme / value. LT-144-A at 18,000 ft is one full standard master, which also proves the payoff at its full load. |   |   |   |   |   |   |   |   |
| Not proved in November: the RB-432-D figures (highest tension, full-reel torque and sheave size). See EF-12 Section 13. |   |   |   |   |   |   |   |   |
