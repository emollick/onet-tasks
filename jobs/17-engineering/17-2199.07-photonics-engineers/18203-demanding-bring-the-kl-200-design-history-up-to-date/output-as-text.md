# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KL-200\_Design\_History\_Rev\_C\_to\_J.docx

[Open the file](output/KL-200_Design_History_Rev_C_to_J.docx) · Word document, 166 KB

Henry Fork Photonics, Inc. \| DHF-0200 \| 23 October 2026, from records to 9 October 2026 \| Compiled by Arthur Tran

#### Statement on the design

[TABLE]

#### 1 Where the design stands

The KL-200 puts a green line on panels to show where the saw will cut. From Rev C to Rev J it went from red to green, gained a clearer window, a stronger lens bond, a narrower and brighter fan, a plastic housing and a new driver board. Each change had a sound reason, and the line today is bright and straight.

The trouble is in what was carried from one change to the next. The laser class of every revision since D rests on one scan from 2022, made with the meter set to the wrong wavelength. Corrected, that scan still passes for the units it was done on. The units built since with the 75° lens come out over the Class 2 limit. The plastic housing also runs hotter than its test report says, which cuts the calculated life below the requirement.

Both can be fixed with parts we already know: turn the output down from 16.0 to 12.5 mW and go back to the aluminium housing. The driver board also needs a shutdown that does not depend on its firmware. Together these would be Rev K. Until it is tested, Rev J should not ship. These results are calculated from existing data, and the direct tests are planned for December, when the laboratory is next free.

#### 2 How the KL-200 got from C to J

Rev C was released on 18 June 2021: a 638 nm red diode, a 90° Powell lens (the part that spreads the beam into a line), 8 mW total output and a machined aluminium housing. It met all 15 requirements of PS-200 issue 3 by test. The table lists every released change since. All part numbers are in the workbook.

Table 1. Released revisions

[TABLE]

Three other papers belong to this period. Deviation DEV-24-003 (28 March 2024; Romero, Matthews, Cox) let 64 units be built with the 75° lens and labelled F. ECO-26-007 (9 February 2026; Crabtree acting, Matthews) changed the label from vinyl to polyester with no change of revision. ECO-24-027, a moulded cable in place of the M12 connector, was cancelled and never built.

**Rev D, green.** The new diode was tested for class, optics and life. Class came out at 0.64 mW against 1.0 mW, which looked comfortable and became the basis for everything after it. Output stability over temperature was not repeated with the green diode until Rev J.

**Rev E, coated window.** The second line was cured. Because the engine trim stayed the same, 7 % more light came out. Class was scaled on paper to 0.69 mW. The window transmission report behind it, TR-23-015, can no longer be found, but output measured on Rev G agrees with the figure used.

**Rev F, epoxy bond.** The acrylate on the shelf was used up first, so the first three lots labelled F have the old bond. The drift test, TR-24-003, then took five units labelled F from stock, and three of them were acrylate. This matters for requirement R-10 (section 4.3).

**Rev G, 75° lens.** The last order date for the 90° lens passed in February 2024, and no other source was found. The 75° lens fits the same cell. The optical tests were repeated and passed. The class was again scaled on paper, to 0.82 mW, and not measured.

**Rev H, moulded housing.** Dust, water and vibration were tested and passed. Case temperature was read after one hour, as the procedure for the aluminium housing says. EMC and drift were judged not to be affected and were not tested.

**Rev J, new board.** Output, wavelength and stability were tested on five Rev J units and passed. EMC was tested on the new board in an aluminium body. Class was scaled down to 0.77 mW for the lower output. The old board shut the laser off in hardware if the monitor signal was lost; on the new one the firmware does it, and no fault test is on file.

#### 3 Which serial numbers are which

Production is numbered 00101 to 02590 without gaps; 00061 to 00100 were Rev C pilot units. Inside F and G the letter on the label does not always say what is in the unit. Go by serial number.

Table 2. Serial numbers by label and by build (shipped to 9 October 2026)

| **Label** | **First to last S/N** | **Built** | **Shipped** | **To Burkemont** | **What is in the unit**                                |
|-----------|-----------------------|-----------|-------------|------------------|--------------------------------------------------------|
| **C**     | 00061–00550           | 490       | 438\*       | 200\*            | 638 nm red, 90° lens                                   |
| **D**     | 00551–00822           | 272       | 262         | 125              | 520 nm green, plain window                             |
| **E**     | 00823–01140           | 318       | 313         | 171              | Coated window                                          |
| **F**     | 01141–01246           | 106       | 101         | 63               | Acrylate bond: **same as Rev E**                       |
|           | 01247–01400           | 154       | 148         | 61               | Epoxy bond, 90° lens: the only units to released Rev F |
|           | 01401–01464           | 64        | 64          | 64               | Epoxy bond, **75° lens** (DEV-24-003): same as Rev G   |
| **G**     | 01465–01554           | 90        | 82          | 28               | 75° lens                                               |
|           | 01555–01590           | 36        | 36          | 36               | **90° lens**, last of stock: same as Rev F             |
|           | 01591–01884           | 294       | 290         | 137              | 75° lens                                               |
| **H**     | 01885–02190           | 306       | 299         | 131              | Moulded housing                                        |
| **J**     | 02191–02590           | 400       | 335         | 157              | PCA-0412 board; 54 units still on hand                 |

\* Not counting the 40 pilot units, whose destination is not in the records held. Burkemont's first lot starts at 00131. Units sold through distribution may also have reached Burkemont.

The 75° lens is in 1,154 units, of which 1,070 have shipped, 517 of them to Burkemont. The moulded housing is in 706 units, 634 shipped, 288 to Burkemont.

#### 4 The four findings

##### 4.1 Laser class (R-04, and the label, R-15)

Class 2 allows 1.0 mW through a 7 mm aperture held 100 mm from the projector. The detector used in 2022 reads differently at each wavelength, so its console must be told which one it is seeing. The raw file from TR-22-047 shows it was set to 635 nm, for the old red diode, while the light was 520 nm. By the detector's calibration certificate every class reading is therefore low by a factor of 1.400 (0.4186 / 0.2990 A/W). The 0.64 mW in the report was 0.90 mW.

The 75° lens brought a second error. It was assumed to raise the reading by 90/75, or 1.20. A Powell lens puts more light at the ends of the line than in the middle, and the 75° lens does so more strongly. Our own incoming inspection profiles show the peak goes up by 1.30.

(picture)

Figure 1. Highest power in the class aperture, as written at the time and corrected

A second route gives the same answer without using that detector: the lens profiles put 7.3 % of the light in the aperture, and 7.3 % of 16.0 mW is 1.17 mW. The excess is at the two ends of the line close to the projector, and the reading falls below 1.0 mW at about 13 cm. That says something about the hazard. It does not change the class, which is set at 100 mm, or the fact that the label is wrong.

Rev D passes at 0.90 mW. Rev E and the 90° lens units labelled F and G pass at 0.96 mW, but trim tolerance and meter uncertainty together could take a unit to 1.01 mW, so two of them should be measured.

Single faults are a separate gap. The old board's results do not apply to PCA-0412, where the firmware alone holds the current down and the output stage can deliver 160 mA. A unit at 16.0 mW is already over the limit, and even at 12.5 mW a rise of about 10 % would pass it.

##### 4.2 Life (R-11)

Diode life depends on case temperature. TR-25-006 took the rise in the moulded housing as 15 K, read at 60 minutes. The logger ran for five hours, and the raw file shows the rise settling at 21.3 K.

(picture)

Figure 2. Diode case rise in the moulded housing, S/N 01885

At 40 °C ambient the case is then at 61 °C. By the method in the life test report, TR-23-008, the median life is about 13,900 h, against 30,800 h in aluminium and 20,000 h required. The life test itself is sound: 12 diodes, 3,000 h, no failures, extrapolated. Rev J drives the diode slightly less than Rev H, but there is no data to say how much that helps.

##### 4.3 Drift with temperature (R-10)

Only two units with today's epoxy bond have been tested. They moved 1.31 and 1.42 mm against a limit of 1.5 mm; the three acrylate units in the same test moved 0.71 to 0.78 mm. The new bond holds the lens in the heat but lets the line move about twice as far. Two units passed, narrowly, in aluminium. None has been tested in the moulded housing.

##### 4.4 EMC (R-14)

The new board passed with 2.4 dB to spare at its tightest point, 168 MHz. The test sample was in the aluminium body, bonded to the saw frame. Plastic does not screen the board in the same way, so the result does not cover the units we ship. Rev H, with the old board, has the same gap.

#### 5 Rev J against PS-200 issue 6

V means tested on Rev J. C means carried forward from an earlier build, with the reason. O means open.

Table 3. Trace for the units shipped today

| **Requirement**                  |       | **Evidence and what was tested**               | **Result**            | **Applies to Rev J because**                  |
|----------------------------------|-------|------------------------------------------------|-----------------------|-----------------------------------------------|
| R-01 Wavelength 515–530 nm       | V     | TR-25-038, five Rev J                          | 519.6–521.9 nm        | Tested at 23 and 45 °C                        |
| R-02 Output 16.0 ±1.5 mW         | V     | TR-25-038, five Rev J                          | 15.9–16.2 mW          | Tested. The limit has to come down for R-04   |
| R-03 Stability ±5 %              | V     | TR-25-038, five Rev J                          | +1.2 / -2.1 %         | Tested                                        |
| R-04 Class 2, with single faults | **O** | TR-22-047 corrected, five Rev D; lens profiles | 1.17 mW; limit 1.0    | **Not met by calculation.** Faults not tested |
| R-05 Width ≤ 1.5 mm              | C     | TR-24-022, five Rev G                          | 1.28–1.32 mm          | Same optics, set before housing               |
| R-06 Straightness ≤ 1.0 mm       | C     | TR-24-022, five Rev G                          | 0.5–0.7 mm            | Same lens, cell and bond                      |
| R-07 Uniformity ≥ 0.65           | C     | TR-24-022, five Rev G                          | 0.83–0.84             | Same lens                                     |
| R-08 Length ≥ 4.5 m              | C     | TR-24-022, five Rev G                          | 4.59–4.61 m           | Same lens                                     |
| R-09 Illuminance ≥ 850 lx        | C     | TR-24-022, five Rev G, scaled                  | 1,164–1,199 lx        | Same optics, scaled to 16.0 mW                |
| R-10 Drift ≤ 1.5 mm              | **O** | TR-24-003, two epoxy units in aluminium        | 1.31, 1.42 mm         | **Not shown** in the moulded housing          |
| R-11 Life ≥ 20,000 h at 40 °C    | **O** | TR-23-008, 12 diodes; TR-25-006 raw log        | 13,900 h              | **Not met by calculation**                    |
| R-12 IP65                        | C     | TR-25-006, two Rev H                           | Pass                  | Same housing, seals, connector                |
| R-13 Vibration 2 g               | C     | TR-25-006, three Rev H                         | ≤ 0.2 mm; limit 0.5   | Same housing and mounting                     |
| R-14 EMC                         | **O** | TR-25-031, one sample in aluminium             | Pass, 2.4 dB          | **Not shown** in the moulded housing          |
| R-15 Label matches class         | **O** | Label 40-0117 r3                               | Says Class 2, \< 1 mW | **Not true** while R-04 is open               |

Burkemont's BMS-4471 limits for class, line, drift, life, IP65, vibration and EMC match or are covered by the lines above, so the open items are the same for both specifications.

#### 6 What should happen next

**Stop first.** Hold Rev J shipments, including the 54 units on hand. Withdraw draft ECO-26-014, which would raise output to 18.5 mW for a brighter line and put 1.35 mW in the aperture.

**Fix: Rev K, three changes in one order.**

- **Trim to 12.5 mW ±3 % after the window**, and cut R-02 to 12.5 ±0.4 mW. With every tolerance added, a unit then puts at most 0.97 mW in the aperture and gives at least 863 lx. The usable range is only 12.3 to 12.8 mW. The other ways out are closed: the 90° lens is no longer made, and Burkemont does not accept Class 3R. The cost is brightness, about 920 lx where Rev J gives about 1,180.

- **Return to the aluminium housing, 10-2087.** It runs at a 9 K rise (30,800 h), it is still an active part, and it is the body the new board passed EMC in. Keeping the plastic would mean adding a heat path and screening, then repeating every housing test.

- **Add a hardware shutdown to the driver board**, PCA-0412 r4. With about 10 % between normal output and the limit, firmware alone is too thin a guard. If the present board passes every fault test in December, Rev K can ship on it while r4 follows.

**Then test Rev K** before any unit ships: class scan with the console at 520 nm, single faults, settled case temperature, and drift on ten epoxy units. The plan is for release at the end of January 2027 if all pass, with Burkemont's written agreement first.

**Units in the field.** Exchange them at the plant, because output and class must be measured after a retrim. F and G units with the 75° lens need the retrim; H units need the retrim and housing; J units need the full Rev K build.

Table 4. Open items. Owners are proposed and have not yet accepted; numbers follow the workbook

| **No.**        | **Action**                                                                                                                                                                                         | **Owner**                   | **Target**                          |
|----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|-------------------------------------|
| 4              | Hold Rev J and the 54 units on hand; rework them to Rev K                                                                                                                                          | J. Cox                      | 23 Oct 2026                         |
| 14             | Withdraw ECO-26-014 and tell Burkemont's product team                                                                                                                                              | H. Crabtree; O. Holmes      | 30 Oct                              |
| 6              | Decide on notice to FDA and customers for 1,070 shipped units; plan the exchange                                                                                                                   | M. Gonzales, with O. Holmes | Notices 30 Oct; plan 6 Nov          |
| 13             | Supplement the FDA product report, which still describes the 638 nm, 8 mW, 90° unit of 2021                                                                                                        | M. Gonzales                 | 6 Nov                               |
| 8              | Order 100 housings 10-2087 (4 weeks): 54 for rework, the rest for new build; confirm settled temperature with the new board                                                                        | J. Cox; A. Huang buys       | Order 26 Oct; test Dec              |
| 18             | Find a current calibration certificate for power head PM-04, or send it out. The last one ran out in March 2023                                                                                    | R. Matthews                 | 28 Oct                              |
| 15             | Review ECO-23-040 for Quality. Sign as a late review with the date it is signed; leave the 2023 record as it is                                                                                    | R. Matthews                 | 30 Oct                              |
| 17, 21         | List what Burkemont agreed to in writing: none found for DEV-24-003, the 90° lens lot or the changes D to J. Tell customers about the 106 acrylate units labelled F; exchange any whose line turns | R. Matthews                 | 3 Nov                               |
| 11             | Draft the Rev K order and hold one design review across all five open requirements                                                                                                                 | A. Tran                     | 20 Nov                              |
| 5, 7           | Trim and class scan; failure analysis, fault tests and board r4                                                                                                                                    | H. Crabtree                 | Design 20 Nov; tests first Dec slot |
| 9, 10          | Drift on ten Rev K units and two H or J; EMC again if r4 is fitted                                                                                                                                 | H. Crabtree                 | Dec; EMC Jan 2027                   |
| 12             | Keep the label wording, true again at 12.5 mW; check the manual                                                                                                                                    | M. Gonzales                 | With Rev K                          |
| 16, 19, 20, 22 | Measure window transmission again; change both temperature procedures to wait until settled; scan two 90° lens units; stability on two Rev H units                                                 | H. Crabtree                 | Procedures 20 Nov; rest Dec         |

#### 7 Gaps in the record

These are listed as found. Nothing has been added to an original record.

- TR-23-015, window transmission, cannot be found.

- ECO-23-040 was released without a Quality signature.

- The failure table, FM-200, stops at the old board. No design review minutes were found after March 2021.

- The 2021 reports TR-21-019, -022, -025 and -027, the manual, work instructions, returns and full EMC laboratory report were not in the papers this was compiled from. They are cited from other records.

- The corrected figures here are calculations. They are set out in the workbook and need an independent check and a record number.

## KL-200\_DHF\_to\_Rev\_J.xlsx

[Open the file](output/KL-200_DHF_to_Rev_J.xlsx) · Excel workbook, 55 KB

**Sheet: Cover**

| KL-200 laser line projector: Design History File |   |
|---|---|
| File number | DHF-0200 |
| Covers | Rev A to Rev C |
| Last updated | 2021-07-02, S. Romero |
| Released revision at last update | Rev C, released 2021-06-18 under ECO-21-009 |
| Specification at last update | PS-200 issue 3 |
| Statement | I have reviewed this file. The KL-200 at Rev C meets PS-200 issue 3, and each requirement is supported by the records listed here. |
| Signed | S. Romero, Engineering, 2021-07-02 |
| How this file is kept (from QP-07-04) | 1. One line per change, requirement and document. Add lines; do not write over or delete earlier ones. Corrections are added as a new line with date and initials.<br>2. A record is listed as it was issued. Later comments on a record go in the remarks column, dated.<br>3. Trace codes: V = verified … |
| Update 2026-10-23 | The lines above are the Rev C cover as signed in 2021. The lines below carry it on. |
| Covers | Rev A to Rev J |
| Last updated | 2026-10-23, A. Tran. Records to 2026-10-09. |
| Released revision at last update | Rev J, released 2025-10-20 under ECO-25-033 |
| Specification at last update | PS-200 issue 6, 2025-10-17 |
| Statement | I have reviewed the design history file DHF-0200 for the KL-200, Rev C to Rev J, against the records listed in it. The released design is Rev J (ECO-25-033, 20 October 2025) and the specification is PS-200 issue 6. I joined the company in February 2026; for earlier work I rely on the … |
| Signed | (not signed)                              O. Holmes, Engineering. Date: |
| Sheets added in this update | Trace by rev: code for each requirement at each revision.<br>Serials and Lots: serial numbers by revision and by what is in the unit.<br>Calculations: corrected laser class, trim and life, with live formulas. |
| How it was brought up to date | Lines added below the earlier ones; nothing written over. New columns were added to the right of the old ones. Remarks on records are dated and initialled. V, C and O are used as in note 3 above. |

**Sheet: Changes**

| Rev | Change order | Released | First S/N | What changed | Why | Requirements touched | Evidence | Approvals | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| A | none (prototype) | 2020-03-16 | 00001 | First working build. 638 nm diode 22-0638-1, 90° Powell lens 30-0190, uncoated window 31-0040, machined 6061 housing, driver PCA-0287 r2. | New product, project charter PC-19-11. Replace bought-in line lasers on furniture panel saws. | All | Lab notebook HF-NB-118, pp. 4–61 | S. Romero | 12 units, 00001–00012. Not sold. |
| B | ECO-20-022 | 2020-11-09 | 00013 | Driver PCA-0287 r2 to r4 (monitor-photodiode comparator added). M12 connector in place of terminal block. Gasket 60-0044 added. | No shutdown on loss of monitor signal in Rev A. Rev A leaked at the cable entry. | R-04, R-12, R-14 | HF-NB-118 pp. 70–95; DR-20-03 minutes | S. Romero; R. Matthews; J. Cox | 48 units, 00013–00060. Field trial at two shops. |
| C | ECO-21-009 | 2021-06-18 | 00061 | PCA-0287 r4 to r5 (fuse F1 rating). Lens cell tolerance tightened. Labels 40-0117 r2. Trim 8.7 mW at engine, WI-231 r3. | Single-fault review DR-21-02. Line rotated between units in field trial. | R-04, R-06, R-10, R-15 | TR-21-014, -019, -022, -025, -027 | S. Romero; R. Matthews; J. Cox; M. Gonzales | 40 pilot units, 00061–00100. Production from 00101. |
| D | ECO-22-031 | 2022-09-30 | 00551 | 638 nm diode 22-0638-1 replaced by 520 nm diode 22-0520-2. Collimator set point moved 0.11 mm. Engine trim 8.7 to 17.4 mW (16.0 mW after the window). Label 40-0117 r3, WI-231 r4, PS-200 iss 4. | Red line could not be seen on stained walnut, cherry and dark leather. Three OEM accounts asked for green; Burkemont made it a condition of the 2023 saw programme. | R-01, R-02, R-09 (limits changed); R-04, R-05, R-07, R-08, R-11, R-15 | TR-22-047, TR-23-008 | S. Romero; R. Matthews; J. Cox; M. Gonzales | 2026-10-23 AT: TR-22-047 class readings are low by a factor of 1.400. The console was set to 635 nm, not 520 nm. Corrected maximum 0.90 mW, not 0.64. Still Class 2. See Calculations part 1.<br>2026-10-23 AT: R-03 was not retested with the green diode and no reason was written. The agency filing … |
| E | ECO-23-012 | 2023-04-24 | 00823 | Uncoated window 31-0040 replaced by 31-0042, same glass, AR-coated both sides. T 0.92 to 0.985 at 520 nm. Engine trim not changed, so output goes up 16.0 to 17.1 mW. | Second faint line about 9 mm off the main line at 3 m, from reflections between the window faces. RMA-23-004, -007, -011. | R-02, R-04 | TR-23-015 (window transmission); calculation in the ECO | S. Romero; R. Matthews; J. Cox; M. Gonzales | 2026-10-23 AT: TR-23-015 cannot be found. Output of 17.0 to 17.2 mW in TR-24-022 from the same 17.4 mW engine trim supports T near 0.985.<br>2026-10-23 AT: Class figure as issued 0.69 mW; corrected 0.96 mW. Under the limit, with less in hand than trim tolerance and meter uncertainty together (open … |
| F | ECO-23-040 | 2023-11-20 | 01247 (label F from 01141) | Powell lens bond changed from UV acrylate 71-0015 to two-part epoxy 71-0022, cured 4 h at 65 °C. WI-218 r6. | Lens creep on saws in hot unheated buildings. Two units came back with the line rotated more than 1° (RMA-23-019, -022). Acrylate softens above about 50 °C. | R-06, R-10 | TR-24-003 | S. Romero 2023-11-16; J. Cox 2023-11-20; M. Gonzales 2023-11-17. Quality: not signed | 2026-10-23 AT: No Quality signature or date on the released record. Listed as found (open item 15).<br>2026-10-23 AT: S/N 01141 to 01246 (lots KL23031 to KL24033) are labelled F but have the acrylate bond. They are Rev E build.<br>2026-10-23 AT: Three of the five units in TR-24-003 were acrylate. … |
| F | DEV-24-003 (deviation) | 2024-03-28 | 01401 | 75° lens 30-0175 allowed in place of 30-0190 for up to 64 units, built and labelled F. | 30-0190 short; two Burkemont lots due in April. | R-04, R-08 | Draft ECO-24-018 | S. Romero; R. Matthews; J. Cox | 2026-10-23 AT: Used on S/N 01401 to 01464, 64 units, lots KL24039 and KL24040, all to Burkemont. Agreed "by phone"; no written agreement found (open item 17). No Compliance signature. Line about 4.6 m against the 5.8 m then in PS-200 iss 4. |
| G | ECO-24-018 | 2024-06-10 | 01401 (label G from 01465) | 90° Powell lens 30-0190 replaced by 75° lens 30-0175. PS-200 iss 5: R-08 5.8 m to 4.5 m. | As written: brighter line; the saws do not use the outer part of the fan. | R-04, R-07, R-08, R-09 | TR-24-022; laser class by calculation in the ECO | S. Romero; R. Matthews; J. Cox; M. Gonzales | 2026-10-23 AT: The ECO does not say that the supplier had ended the 90° lens (last orders 2024-02-15). That was what forced the date.<br>2026-10-23 AT: S/N 01555 to 01590 (lot KL24044, 36 units, Burkemont) are labelled G but have the 90° lens.<br>2026-10-23 AT: Class figure as issued 0.82 mW; … |
| — | ECO-24-027 |   | none | M12 connector to moulded pigtail. CANCELLED 2024-11-04. | Unit cost. | R-12 | none | S. Romero (cancelled) | 2026-10-23 AT: Never built. Listed so that the number is accounted for. |
| H | ECO-25-009 | 2025-04-21 | 01885 | Machined 6061 housing 10-2087 replaced by PBT 30 % glass moulding 10-2231. WI-218 r7. 10-2087 stays active for service. | Unit cost. | R-10, R-11, R-12, R-13, R-14 | TR-25-006 | S. Romero; R. Matthews; J. Cox; M. Gonzales | 2026-10-23 AT: TR-25-006 read case temperature at 60 min, before it had settled. The raw log settles at 21.3 K over ambient, not 15 K. Life at 40 °C is then about 13,900 h, under R-11.<br>2026-10-23 AT: ECO says EMC "none" and boresight "none". Neither was tested in the moulded … |
| J | ECO-25-033 | 2025-10-20 | 02191 | Driver PCA-0287 r5 replaced by PCA-0412 r3 with firmware FW-412 v1.3. Final trim moved from the engine to the finished unit: 16.0 mW ±3 % after the window. WI-231 r5, PS-200 iss 6. | Comparator U7 on PCA-0287 obsolete. Trim at the window takes out window and lens spread. | R-02, R-03, R-04, R-14 | TR-25-031, TR-25-038; laser class by calculation in the ECO | H. Crabtree (acting); R. Matthews; J. Cox; M. Gonzales | 2026-10-23 AT: Class figure as issued 0.77 mW; corrected 1.17 mW, over the limit.<br>2026-10-23 AT: Loss of monitor signal is now handled by firmware only. No single-fault test on PCA-0412; FM-200 r2 covers PCA-0287 only. The output stage can deliver 160 mA.<br>2026-10-23 AT: TR-25-031 was run in … |
| J | ECO-26-007 | 2026-02-09 | not recorded (rolling) | Label 40-0117 r3 printed on polyester in place of vinyl. Text unchanged. No change of revision. | Vinyl labels lift when wiped with naphtha. | R-15 | none | H. Crabtree (acting); R. Matthews | 2026-10-23 AT: Build log does not show which lot first had the polyester label. |
| K (draft) | ECO-26-014 |   | none | DRAFT, not released. Window trim 16.0 to 18.5 mW. | Brighter line on walnut and smoked oak. | R-02, R-04, R-11 | none | none | 2026-10-23 AT: Would put 1.35 mW in the class aperture. Recommended: withdraw (open item 14). |

**Sheet: Configuration**

| Item | Rev A | Rev B | Rev C | Rev D | Rev E | Rev F (as released) | Rev G | Rev H | Rev J (current) | As built: label F, S/N 01141–01246 | As built: label F, S/N 01401–01464 | As built: label G, S/N 01555–01590 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Laser diode | 22-0638-1 | 22-0638-1 | 22-0638-1 | 22-0520-2 | 22-0520-2 | 22-0520-2 | 22-0520-2 | 22-0520-2 | 22-0520-2 | 22-0520-2 | 22-0520-2 | 22-0520-2 |
| Collimator | 30-0112 | 30-0112 | 30-0112 | 30-0112 | 30-0112 | 30-0112 | 30-0112 | 30-0112 | 30-0112 | 30-0112 | 30-0112 | 30-0112 |
| Powell lens | 30-0190 | 30-0190 | 30-0190 | 30-0190 | 30-0190 | 30-0190 | 30-0175 | 30-0175 | 30-0175 | 30-0190 | 30-0175 (DEV-24-003) | 30-0190 (not 30-0175) |
| Lens adhesive | 71-0015 | 71-0015 | 71-0015 | 71-0015 | 71-0015 | 71-0022 | 71-0022 | 71-0022 | 71-0022 | 71-0015 (not 71-0022) | 71-0022 | 71-0022 |
| Exit window | 31-0040 | 31-0040 | 31-0040 | 31-0040 | 31-0042 | 31-0042 | 31-0042 | 31-0042 | 31-0042 | 31-0042 | 31-0042 | 31-0042 |
| Housing | 10-2081 | 10-2085 | 10-2087 | 10-2087 | 10-2087 | 10-2087 | 10-2087 | 10-2231 | 10-2231 | 10-2087 | 10-2087 | 10-2087 |
| Gasket | none | 60-0044 | 60-0044 | 60-0044 | 60-0044 | 60-0044 | 60-0044 | 60-0044 | 60-0044 | 60-0044 | 60-0044 | 60-0044 |
| Connector | terminal block | 50-0120 | 50-0120 | 50-0120 | 50-0120 | 50-0120 | 50-0120 | 50-0120 | 50-0120 | 50-0120 | 50-0120 | 50-0120 |
| Driver board | PCA-0287 r2 | PCA-0287 r4 | PCA-0287 r5 | PCA-0287 r5 | PCA-0287 r5 | PCA-0287 r5 | PCA-0287 r5 | PCA-0287 r5 | PCA-0412 r3 | PCA-0287 r5 | PCA-0287 r5 | PCA-0287 r5 |
| Trim instruction | bench | WI-231 r2 | WI-231 r3 (8.7 mW at engine) | WI-231 r4 (17.4 mW at engine) | WI-231 r4 (17.4 mW at engine) | WI-231 r4 (17.4 mW at engine) | WI-231 r4 (17.4 mW at engine) | WI-231 r4 (17.4 mW at engine) | WI-231 r5 (16.0 mW at window) | WI-231 r4 (17.4 mW at engine) | WI-231 r4 (17.4 mW at engine) | WI-231 r4 (17.4 mW at engine) |
| Assembly instruction | none | WI-218 r3 | WI-218 r5 | WI-218 r5 | WI-218 r5 | WI-218 r6 | WI-218 r6 | WI-218 r7 | WI-218 r7 | WI-218 (acrylate build; issue not recorded) | WI-218 r6 | WI-218 r6 |
| Label | none | 40-0117 r1 | 40-0117 r2 | 40-0117 r3 | 40-0117 r3 | 40-0117 r3 | 40-0117 r3 | 40-0117 r3 | 40-0117 r3 (polyester from 2026) | 40-0117 r3 | 40-0117 r3 | 40-0117 r3 |
| Specification | PS-200 iss 1 | PS-200 iss 2 | PS-200 iss 3 | PS-200 iss 4 | PS-200 iss 4 | PS-200 iss 4 | PS-200 iss 5 | PS-200 iss 5 | PS-200 iss 6 | PS-200 iss 4 | PS-200 iss 4 | PS-200 iss 5 |
| Firmware | none | none | none | none | none | none | none | none | FW-412 v1.3 | none | none | none |
| User manual | not in folder | not in folder | UM-200 r2 | UM-200 r3 (from BOM) | UM-200 r3 (from BOM) | UM-200 r3 (from BOM) | UM-200 r3 (from BOM) | UM-200 r3 (from BOM) | UM-200 r3 (from BOM) | UM-200 r3 (from BOM) | UM-200 r3 (from BOM) | UM-200 r3 (from BOM) |
| Output after window | not in folder | not in folder | 8.0 mW, TR-21-014 | 16.0 mW, TR-22-047 | 17.1 mW, calculated | 17.1 mW, calculated | 17.1 mW, TR-24-022 | 17.1 mW, calculated | 16.0 mW, TR-25-038 | 17.1 mW, calculated | 17.1 mW, calculated | 17.1 mW, calculated |
| S/N on label | 00001–00012 | 00013–00060 | 00061–00550 | 00551–00822 | 00823–01140 | 01141–01464 | 01465–01884 | 01885–02190 | 02191–02590 |   |   |   |
| Shaded = changed from the revision before (as-built columns: differs from the released revision). Rows 15 to 18 and columns E to M added 2026-10-23 AT. All other BOM lines are the same from C to J. The BOM shows 71-0022 for all of Rev F; the build log shows otherwise. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Trace**

| Req. | Requirement (PS-200 iss 3) | Code at Rev C | Evidence | Configuration tested | Result | Remarks |   |   |
|---|---|---|---|---|---|---|---|---|
| R-01 | Wavelength 630 to 645 nm | V | TR-21-019 | Rev C, 00071 | 637.8 nm |   |   |   |
| R-02 | Total output 8.0 ±1.0 mW | V | TR-21-014 | Rev C, 00071/74/80 | 7.9 to 8.1 mW |   |   |   |
| R-03 | Output change ≤ ±5 % over 5 to 45 °C | V | TR-21-019 | Rev C, 00071/74 | +1.8 % / -2.6 % |   |   |   |
| R-04 | Laser Class 2, including single faults | V | TR-21-014 | Rev C, 00071/74/80 | 0.45 mW max at Condition 3 |   |   |   |
| R-05 | Line width ≤ 1.5 mm at 3 m | V | TR-21-019 | Rev C, 00071 | 1.36 mm |   |   |   |
| R-06 | Straightness ≤ 1.0 mm | V | TR-21-019 | Rev C, 00071 | 0.7 mm |   |   |   |
| R-07 | Uniformity ≥ 0.65, middle 80 % | V | TR-21-019 | Rev C, 00071 | 0.87 |   |   |   |
| R-08 | Line length ≥ 5.8 m at 3 m | V | TR-21-019 | Rev C, 00071 | 5.99 m |   |   |   |
| R-09 | Illuminance ≥ 120 lx at 3 m | V | TR-21-019 | Rev C, 00071 | 134 lx |   |   |   |
| R-10 | Boresight drift ≤ 1.5 mm at 3 m, 5 to 45 °C | V | TR-21-022 | Rev C, 00074/77/80/83/86 | 0.66 to 0.79 mm |   |   |   |
| R-11 | Median life ≥ 20,000 h at 40 °C ambient | V | TR-21-019, supplier life data | Rev C, 00071 | 41,000 h | Case rise 9 K |   |   |
| R-12 | IP65 | V | TR-21-027 | Rev C, 00088/89 | Pass |   |   |   |
| R-13 | Vibration 10 to 500 Hz, 2 g | V | TR-21-027 | Rev C, 00074/88 | Pass |   |   |   |
| R-14 | EMC, IEC 61000-6-2 and -6-4 | V | TR-21-025 | Rev C, 00091 | Pass, 7 dB margin |   |   |   |
| R-15 | Labels and user information match laser class and output | V | Label 40-0117 r2, manual UM-200 r2 | Rev C | Checked 2021-06-15 |   |   |   |
| Rev J, entered 2026-10-23 AT. V 3, C 7, O 5. The lines above are the Rev C trace as Sanjay Romero left it. |   |   |   |   |   |   |   |   |
| Req. | Requirement (PS-200 iss 6) | Code at Rev J | Evidence | Configuration tested | Result | Remarks | Applies to units shipped today? | BMS-4471 iss 3 |
| R-01 | Wavelength 515 to 530 nm, 5 to 45 °C | V | TR-25-038 | Rev J, 02191–02195 | 519.6 to 521.9 nm | Read at 23 and 45 °C. The 5 °C value is not in the report; at the measured 0.06 nm/K it would be about 518.5 nm. | Yes | Line: green |
| R-02 | Total output 16.0 ±1.5 mW after the window | V | TR-25-038 | Rev J, 02191–02195 | 15.9 to 16.2 mW | Meets R-02, but 16.0 mW is too much for R-04. The limit itself has to change (open item 5). | Yes | No figure set |
| R-03 | Output change ≤ ±5 %, 5 to 45 °C, referred to 23 °C | V | TR-25-038 | Rev J, 02191–02195 | +1.2 % / -2.1 % |   | Yes | Not listed |
| R-04 | Laser Class 2, normal use and any reasonably foreseeable single fault, every unit | O | TR-22-047 corrected; lens profiles IP-30-01; calculation | Rev D, 00551–00555 (90° lens, PCA-0287) | 1.17 mW calculated. Limit 1.0 mW | Not met by calculation. Never scanned with the 75° lens. ECO-25-033 says 0.77 mW, which carries the 635 nm setting error and the 90/75 scaling error. Faults: PCA-0412 not tested; PCA-0287 results (TR-21-014, TR-22-047) do not carry across. Open items 4 to 7. | No | Laser class: Class 2 or lower |
| R-05 | Line width ≤ 1.5 mm at 3 m | C | TR-24-022 | Rev G, 01466–01470 | 1.28 to 1.32 mm | Same diode, collimator, lens and window. The engine is focused and tested before it goes in the housing. | Yes | Line: ≤ 1.5 mm |
| R-06 | Straightness ≤ 1.0 mm at 3 m | C | TR-24-022 | Rev G, 01466–01470 | 0.5 to 0.7 mm | Same lens, cell and bond. | Yes | Not listed |
| R-07 | Uniformity ≥ 0.65, middle 80 % | C | TR-24-022 | Rev G, 01466–01470 | 0.83 to 0.84 | Same lens. A ratio, so not affected by output. | Yes | Not listed |
| R-08 | Line length ≥ 4.5 m at 3 m | C | TR-24-022 | Rev G, 01466–01470 | 4.59 to 4.61 m | Same lens, so same fan. | Yes | Line: ≥ 4.5 m |
| R-09 | Illuminance ≥ 850 lx at 3 m, line centre | C | TR-24-022, scaled to 16.0 mW | Rev G, 01466–01470, at 17.0 to 17.2 mW | 1,251 to 1,274 lx as tested; 1,164 to 1,199 lx at 16.0 mW | Same optics; scaled by output. At the proposed 12.5 mW it would be 909 to 937 lx. | Yes | Line: ≥ 850 lx at 3 m |
| R-10 | Boresight drift ≤ 1.5 mm at 3 m, 5 to 45 °C | O | TR-24-003 | Label F in aluminium housing: 01249 and 01262 epoxy; 01158, 01190, 01221 acrylate | Epoxy 1.31 and 1.42 mm. Acrylate 0.74, 0.71, 0.78 mm | Only two units had today's bond, with 0.08 mm in hand. Never tested in the moulded housing; "bosses in the same places" (ECO-25-009) says nothing about movement with temperature. Open item 10. | Not shown | Drift: ≤ 1.5 mm |
| R-11 | Median life ≥ 20,000 h at 40 °C ambient | O | TR-23-008; TR-25-006 raw log; calculation | 12 diodes at 17.4 mW, 70 °C case; case rise on Rev H 01885, 01886 | About 13,900 h calculated (21.3 K rise) | Not met by calculation. TR-25-006 took 15 K at 60 min; the log settles at 21.3 and 20.9 K. ECO-25-033 carried the life result forward. Rev J runs about 7 % lower diode output and 2.5 % lower input power than H; small gain, no data to credit it. Open item 8. | No | Life: 20,000 h at 40 °C |
| R-12 | IP65 | C | TR-25-006 | Rev H, 01887 and 01888 | Pass | Same housing, gasket, connector, window and seal. | Yes | Environment: IP65 |
| R-13 | Vibration 10 to 500 Hz, 2 g; line moves ≤ 0.5 mm at 3 m | C | TR-25-006 | Rev H, 01885–01887 | ≤ 0.2 mm | Same housing, bond and board mounting. | Yes | Environment: 10–500 Hz, 2 g |
| R-14 | EMC, IEC 61000-6-2 and -6-4 | O | TR-25-031 | Sample EMC-1: PCA-0412 r3 in aluminium body 10-2087 | Pass; 2.4 dB under the emission limit at 168 MHz | The metal body was bonded to the saw frame. Rev J ships in plastic, which does not screen, so the result does not carry across. Rev H has the same gap with PCA-0287. Open item 9. | Not shown | Environment: EMC |
| R-15 | Labels and user information match laser class and output | O | Label 40-0117 r3 | Label text in PS-200 iss 6 section 3 | Label says Class 2, &lt; 1 mW in 7 mm at 100 mm | Not true of a unit that puts 1.17 mW in that aperture. UM-200 r3 is in the BOM but not in the folder, so not checked. Open item 12. | No | Laser class |

**Sheet: Trace by rev**

| Req. | Limit and how it moved | Rev C (PS-200 iss 3) | Rev D (iss 4) | Rev E (iss 4) | Rev F (iss 4) | Rev G (iss 5) | Rev H (iss 5) | Rev J (iss 6) |
|---|---|---|---|---|---|---|---|---|
| R-01 | C: 630–645 nm. D on: 515–530 nm | V. TR-21-019 | V. TR-22-047, 23 °C only | C. TR-22-047. Same diode | C. TR-22-047. Same diode | C. TR-22-047. Same diode | C. TR-22-047. Same diode | V. TR-25-038 |
| R-02 | C: 8.0 ±1.0 mW. D on: 16.0 ±1.5 mW. J: measured after window | V. TR-21-014 | V. TR-22-047, 15.9–16.1 mW | C. Calculated 17.1 mW; never measured. Top of trim tolerance is 17.7 mW, over 17.5 | C. As Rev E | V. TR-24-022, 17.0–17.2 mW | C. TR-24-022. Same engine and trim | V. TR-25-038, 15.9–16.2 mW |
| R-03 | ±5 %, 5–45 °C | V. TR-21-019 | O. Not tested with the green diode; no reason written | O. As D | O. As D | O. As D | O. As D | V. TR-25-038 |
| R-04 | Class 2 incl. single faults | V. TR-21-014, 0.45 mW | V. TR-22-047. Issued 0.64, corrected 0.90 mW. Faults tested | C. TR-22-047 × window. Issued 0.69, corrected 0.96 mW. Thin | C. As E, 0.96 mW, with 90° lens. O for 01401–01464 (75° lens): 1.25 mW | O. Issued 0.82, corrected 1.25 mW. Over limit. (C for 01555–01590, 90° lens: 0.96 mW) | O. As G, 1.25 mW. Over limit | O. Issued 0.77, corrected 1.17 mW. Over limit. Faults not tested |
| R-05 | ≤ 1.5 mm at 3 m | V. TR-21-019 | V. TR-22-047, 1.27–1.33 mm | C. TR-22-047. Window only changed | C. TR-22-047. Lens set before cure as before | V. TR-24-022, 1.28–1.32 mm | C. TR-24-022. Engine unchanged | C. TR-24-022. Optics unchanged |
| R-06 | ≤ 1.0 mm at 3 m | V. TR-21-019 | V. TR-22-047, 0.5–0.8 mm | C. TR-22-047 | C. TR-22-047. Acrylate lots can still creep when hot | V. TR-24-022, 0.5–0.7 mm | C. TR-24-022 | C. TR-24-022 |
| R-07 | ≥ 0.65, middle 80 % | V. TR-21-019 | V. TR-22-047, 0.87–0.89 | C. TR-22-047. Same lens | C. TR-22-047. (01401–01464: as G) | V. TR-24-022, 0.83–0.84 | C. TR-24-022. Same lens | C. TR-24-022. Same lens |
| R-08 | C to F: ≥ 5.8 m. G on: ≥ 4.5 m | V. TR-21-019 | V. TR-22-047, 5.97–6.01 m | C. TR-22-047. Same lens | C. TR-22-047. 01401–01464 about 4.6 m, under DEV-24-003 | V. TR-24-022, 4.59–4.61 m. (01555–01590 about 6.0 m) | C. TR-24-022. Same lens | C. TR-24-022. Same lens |
| R-09 | C: ≥ 120 lx. D on: ≥ 850 lx | V. TR-21-019 | V. TR-22-047, 1,050–1,080 lx | C. TR-22-047. 7 % more light | C. As E | V. TR-24-022, 1,251–1,274 lx | C. TR-24-022. Same output | C. TR-24-022 scaled, 1,164–1,199 lx |
| R-10 | ≤ 1.5 mm at 3 m, 5–45 °C | V. TR-21-022, 0.66–0.79 mm | C. TR-21-022. Mounts and bond unchanged | C. TR-21-022. Mounts and bond unchanged | V, thin. TR-24-003, two epoxy units, 1.31 and 1.42 mm. Acrylate lots 0.71–0.78 mm | C, thin. TR-24-003, two epoxy units. Same cell and bond | O. Not tested in moulded housing | O. Not tested in moulded housing |
| R-11 | ≥ 20,000 h at 40 °C | V. TR-21-019 and supplier data | V. TR-23-008, 30,800 h at 9 K rise | C. TR-23-008. Same diode and drive | C. TR-23-008 | C. TR-23-008. Aluminium housing, 9 K | O. About 13,900 h at 21.3 K rise. Under limit | O. As H. Under limit |
| R-12 | IP65 | V. TR-21-027 | C. TR-21-027. Seals unchanged | C. TR-21-027. Same glass size and seal | C. TR-21-027. Seals unchanged | C. TR-21-027. Seals unchanged | V. TR-25-006 | C. TR-25-006. Same enclosure |
| R-13 | 10–500 Hz, 2 g. Line ≤ 0.5 mm | V. TR-21-027 | C. TR-21-027. Mounts unchanged | C. TR-21-027 | C. TR-21-027. Stiffer bond; epoxy later passed in TR-25-006 | C. TR-21-027. As F | V. TR-25-006, ≤ 0.2 mm | C. TR-25-006. Same mounting |
| R-14 | IEC 61000-6-2 and -6-4 | V. TR-21-025, 7 dB | C. TR-21-025. Board and housing unchanged | C. TR-21-025 | C. TR-21-025 | C. TR-21-025 | O. Not tested in plastic housing | O. TR-25-031 was in aluminium |
| R-15 | Match class and output | V. Checked 2021-06-15 | C. Label r3; corrected reading agrees with the text. UM-200 r3 not seen | C. As D | C. As D. O for 01401–01464 | O. Label says &lt; 1 mW in the aperture. (C for 01555–01590) | O. As G | O. As G |
| V verified by test on this configuration. C carried forward, with the reason. O open (shaded). Sheet added 2026-10-23 AT. TR-21-019, -022, -025 and -027 are cited from the Rev C trace; the reports were not in the folder this was worked from. |   |   |   |   |   |   |   |   |

**Sheet: Serials**

| Part 1. By revision on the label |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rev on label | First S/N | Last S/N | Qty built | First unit built to the change | Units inside it differ? |   |   |   |   |   |   |   |   |   |   |
| C | 00061 | 00550 | 490 | 00061 | No. 00061–00100 were pilot units (Rev C line in Changes); production from 00101. |   |   |   |   |   |   |   |   |   |   |
| D | 00551 | 00822 | 272 | 00551 | No |   |   |   |   |   |   |   |   |   |   |
| E | 00823 | 01140 | 318 | 00823 | No |   |   |   |   |   |   |   |   |   |   |
| F | 01141 | 01464 | 324 | 01247 | Yes, three builds: acrylate bond 01141–01246; epoxy bond, 90° lens 01247–01400; epoxy bond, 75° lens 01401–01464 |   |   |   |   |   |   |   |   |   |   |
| G | 01465 | 01884 | 420 | 01401 (labelled F) | Yes: 01555–01590 have the 90° lens; the rest have the 75° lens |   |   |   |   |   |   |   |   |   |   |
| H | 01885 | 02190 | 306 | 01885 | No |   |   |   |   |   |   |   |   |   |   |
| J | 02191 | 02590 | 400 | 02191 | No. Label material went from vinyl to polyester during 2026; lot not recorded. |   |   |   |   |   |   |   |   |   |   |
| Part 2. By what is actually in the unit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group (see Lots) | First S/N | Last S/N | Qty built | Build | Powell lens | Lens adhesive | Window | Housing | Driver | Trim | Shipped | Of which Burkemont | On hand | To eng. | Scrapped |
| C pilot | 00061 | 00100 | 40 | Rev C | 30-0190 | 71-0015 | 31-0040 | 10-2087 | PCA-0287 | WI-231 r3 | not recorded | not recorded | 0 | not recorded | not recorded |
| C | 00101 | 00550 | 450 | Rev C | 30-0190 | 71-0015 | 31-0040 | 10-2087 | PCA-0287 | WI-231 r3 | 438 | 200 | 0 | 5 | 7 |
| D | 00551 | 00822 | 272 | Rev D | 30-0190 | 71-0015 | 31-0040 | 10-2087 | PCA-0287 | WI-231 r4 | 262 | 125 | 0 | 5 | 5 |
| E | 00823 | 01140 | 318 | Rev E | 30-0190 | 71-0015 | 31-0042 | 10-2087 | PCA-0287 | WI-231 r4 | 313 | 171 | 0 | 0 | 5 |
| F-1 | 01141 | 01246 | 106 | Rev E, labelled F | 30-0190 | 71-0015 | 31-0042 | 10-2087 | PCA-0287 | WI-231 r4 | 101 | 63 | 0 | 3 | 2 |
| F-2 | 01247 | 01400 | 154 | Rev F | 30-0190 | 71-0022 | 31-0042 | 10-2087 | PCA-0287 | WI-231 r4 | 148 | 61 | 0 | 2 | 4 |
| F-3 | 01401 | 01464 | 64 | Rev G, labelled F | 30-0175 | 71-0022 | 31-0042 | 10-2087 | PCA-0287 | WI-231 r4 | 64 | 64 | 0 | 0 | 0 |
| G-1 | 01465 | 01554 | 90 | Rev G | 30-0175 | 71-0022 | 31-0042 | 10-2087 | PCA-0287 | WI-231 r4 | 82 | 28 | 0 | 5 | 3 |
| G-2 | 01555 | 01590 | 36 | Rev F, labelled G | 30-0190 | 71-0022 | 31-0042 | 10-2087 | PCA-0287 | WI-231 r4 | 36 | 36 | 0 | 0 | 0 |
| G-3 | 01591 | 01884 | 294 | Rev G | 30-0175 | 71-0022 | 31-0042 | 10-2087 | PCA-0287 | WI-231 r4 | 290 | 137 | 0 | 0 | 4 |
| H | 01885 | 02190 | 306 | Rev H | 30-0175 | 71-0022 | 31-0042 | 10-2231 | PCA-0287 | WI-231 r4 | 299 | 131 | 0 | 4 | 3 |
| J | 02191 | 02590 | 400 | Rev J | 30-0175 | 71-0022 | 31-0042 | 10-2231 | PCA-0412 | WI-231 r5 | 335 | 157 | 54 | 5 | 6 |
| Total |   |   | 2530 |   |   |   |   |   |   |   | 2368 | 1173 | 54 | 29 | 39 |
| 75° lens units |   |   | 1154 |   |   |   |   |   |   |   | 1070 | 517 | 54 | 14 | 16 |
| Moulded housing units |   |   | 706 |   |   |   |   |   |   |   | 634 | 288 | 54 | 9 | 9 |
| Sheet added 2026-10-23 AT, for item 1 of Burkemont SQ-26-118. Units sold through stock and distribution may also have reached Burkemont; the build log does not show it. The serial number on a unit, not the revision letter, tells you what is in it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Lots**

| Lot | Build date | Rev on label | Group | Qty | First S/N | Last S/N | Diode | Powell lens | Window | Lens adhesive | Housing | Driver | Trim | To eng. | Scrapped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KL21001 | 2021-07-12 | C | C | 30 | 00101 | 00130 | 22-0638-1 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r3 | 5 | 0 |
| KL21002 | 2021-08-11 | C | C | 40 | 00131 | 00170 | 22-0638-1 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r3 | 0 | 1 |
| KL21003 | 2021-09-13 | C | C | 24 | 00171 | 00194 | 22-0638-1 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r3 | 0 | 0 |
| KL21004 | 2021-10-11 | C | C | 30 | 00195 | 00224 | 22-0638-1 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r3 | 0 | 2 |
| KL21005 | 2021-11-10 | C | C | 30 | 00225 | 00254 | 22-0638-1 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r3 | 0 | 0 |
| KL21006 | 2021-12-13 | C | C | 24 | 00255 | 00278 | 22-0638-1 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r3 | 0 | 0 |
| KL22007 | 2022-01-11 | C | C | 36 | 00279 | 00314 | 22-0638-1 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r3 | 0 | 0 |
| KL22008 | 2022-02-10 | C | C | 30 | 00315 | 00344 | 22-0638-1 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r3 | 0 | 2 |
| KL22009 | 2022-03-11 | C | C | 24 | 00345 | 00368 | 22-0638-1 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r3 | 0 | 0 |
| KL22010 | 2022-04-11 | C | C | 30 | 00369 | 00398 | 22-0638-1 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r3 | 0 | 1 |
| KL22011 | 2022-05-09 | C | C | 36 | 00399 | 00434 | 22-0638-1 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r3 | 0 | 1 |
| KL22012 | 2022-06-07 | C | C | 40 | 00435 | 00474 | 22-0638-1 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r3 | 0 | 0 |
| KL22013 | 2022-07-11 | C | C | 40 | 00475 | 00514 | 22-0638-1 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r3 | 0 | 0 |
| KL22014 | 2022-08-08 | C | C | 36 | 00515 | 00550 | 22-0638-1 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r3 | 0 | 0 |
| KL22015 | 2022-10-18 | D | D | 36 | 00551 | 00586 | 22-0520-2 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 5 | 0 |
| KL22016 | 2022-11-14 | D | D | 24 | 00587 | 00610 | 22-0520-2 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL22017 | 2022-12-06 | D | D | 40 | 00611 | 00650 | 22-0520-2 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 2 |
| KL23018 | 2023-01-02 | D | D | 36 | 00651 | 00686 | 22-0520-2 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 2 |
| KL23019 | 2023-01-27 | D | D | 24 | 00687 | 00710 | 22-0520-2 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL23020 | 2023-02-20 | D | D | 36 | 00711 | 00746 | 22-0520-2 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL23021 | 2023-03-17 | D | D | 36 | 00747 | 00782 | 22-0520-2 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 1 |
| KL23022 | 2023-04-13 | D | D | 40 | 00783 | 00822 | 22-0520-2 | 30-0190 | 31-0040 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL23023 | 2023-05-11 | E | E | 48 | 00823 | 00870 | 22-0520-2 | 30-0190 | 31-0042 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 1 |
| KL23024 | 2023-06-02 | E | E | 48 | 00871 | 00918 | 22-0520-2 | 30-0190 | 31-0042 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL23025 | 2023-06-27 | E | E | 30 | 00919 | 00948 | 22-0520-2 | 30-0190 | 31-0042 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL23026 | 2023-07-24 | E | E | 48 | 00949 | 00996 | 22-0520-2 | 30-0190 | 31-0042 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL23027 | 2023-08-17 | E | E | 30 | 00997 | 01026 | 22-0520-2 | 30-0190 | 31-0042 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL23028 | 2023-09-11 | E | E | 30 | 01027 | 01056 | 22-0520-2 | 30-0190 | 31-0042 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 2 |
| KL23029 | 2023-10-09 | E | E | 36 | 01057 | 01092 | 22-0520-2 | 30-0190 | 31-0042 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 2 |
| KL23030 | 2023-10-30 | E | E | 48 | 01093 | 01140 | 22-0520-2 | 30-0190 | 31-0042 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL23031 | 2023-11-28 | F | F-1 | 36 | 01141 | 01176 | 22-0520-2 | 30-0190 | 31-0042 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 1 | 1 |
| KL23032 | 2023-12-18 | F | F-1 | 30 | 01177 | 01206 | 22-0520-2 | 30-0190 | 31-0042 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 1 | 0 |
| KL24033 | 2024-01-04 | F | F-1 | 40 | 01207 | 01246 | 22-0520-2 | 30-0190 | 31-0042 | 71-0015 | 10-2087 | PCA-0287 | WI-231 r4 | 1 | 1 |
| KL24034 | 2024-01-17 | F | F-2 | 40 | 01247 | 01286 | 22-0520-2 | 30-0190 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 2 | 0 |
| KL24035 | 2024-01-30 | F | F-2 | 36 | 01287 | 01322 | 22-0520-2 | 30-0190 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL24036 | 2024-02-16 | F | F-2 | 24 | 01323 | 01346 | 22-0520-2 | 30-0190 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 1 |
| KL24037 | 2024-03-04 | F | F-2 | 24 | 01347 | 01370 | 22-0520-2 | 30-0190 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 2 |
| KL24038 | 2024-03-19 | F | F-2 | 30 | 01371 | 01400 | 22-0520-2 | 30-0190 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 1 |
| KL24039 | 2024-04-03 | F | F-3 | 40 | 01401 | 01440 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL24040 | 2024-04-22 | F | F-3 | 24 | 01441 | 01464 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL24041 | 2024-06-26 | G | G-1 | 30 | 01465 | 01494 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 5 | 1 |
| KL24042 | 2024-07-15 | G | G-1 | 30 | 01495 | 01524 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 2 |
| KL24043 | 2024-08-06 | G | G-1 | 30 | 01525 | 01554 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL24044 | 2024-08-26 | G | G-2 | 36 | 01555 | 01590 | 22-0520-2 | 30-0190 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL24045 | 2024-09-18 | G | G-3 | 48 | 01591 | 01638 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 2 |
| KL24046 | 2024-10-07 | G | G-3 | 24 | 01639 | 01662 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL24047 | 2024-10-28 | G | G-3 | 48 | 01663 | 01710 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 1 |
| KL24048 | 2024-11-21 | G | G-3 | 36 | 01711 | 01746 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL24049 | 2024-12-12 | G | G-3 | 48 | 01747 | 01794 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL25050 | 2025-01-02 | G | G-3 | 30 | 01795 | 01824 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL25051 | 2025-01-20 | G | G-3 | 36 | 01825 | 01860 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 1 |
| KL25052 | 2025-02-10 | G | G-3 | 24 | 01861 | 01884 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2087 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL25053 | 2025-04-09 | H | H | 36 | 01885 | 01920 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2231 | PCA-0287 | WI-231 r4 | 4 | 0 |
| KL25054 | 2025-04-28 | H | H | 36 | 01921 | 01956 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2231 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL25055 | 2025-05-22 | H | H | 30 | 01957 | 01986 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2231 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL25056 | 2025-06-09 | H | H | 48 | 01987 | 02034 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2231 | PCA-0287 | WI-231 r4 | 0 | 1 |
| KL25057 | 2025-07-03 | H | H | 48 | 02035 | 02082 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2231 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL25058 | 2025-07-21 | H | H | 30 | 02083 | 02112 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2231 | PCA-0287 | WI-231 r4 | 0 | 0 |
| KL25059 | 2025-08-11 | H | H | 24 | 02113 | 02136 | 22-0520-2 | 30-0175 | 31-0042 | 71-0022 | 10-2231 | PCA-0287 | WI-231 r4 | 0 | 0 |

… (17 more rows and more columns in the original file)

**Sheet: Documents**

| Document | Title | Issue / date | Where kept | Remarks |
|---|---|---|---|---|
| PC-19-11 | Project charter, KL-200 | 2019-11-04 | Doc control |   |
| PS-200 | Product specification | iss 1 2020-02; iss 2 2020-10; iss 3 2021-06-04 | Doc control |   |
| HF-NB-118 | Laboratory notebook, S. Romero | 2019-12 to 2021-02 | Engineering safe |   |
| DR-20-03 | Design review minutes, Rev A to B | 2020-10-14 | Doc control |   |
| DR-21-02 | Design review minutes, single faults | 2021-03-18 | Doc control |   |
| FM-200 | Failure modes table | r2, 2021-04-30 | Doc control | Covers PCA-0287 |
| ECO-20-022 | Change order, Rev A to B | 2020-11-09 | Doc control |   |
| ECO-21-009 | Change order, Rev B to C | 2021-06-18 | Doc control |   |
| TR-21-014 | Laser classification, Rev C | 2021-05-27 | Binder |   |
| TR-21-019 | Optical, thermal and life, Rev C | 2021-06-02 | Doc control |   |
| TR-21-022 | Boresight drift, Rev C | 2021-06-04 | Doc control |   |
| TR-21-025 | EMC, Rev C | 2021-06-09 | Doc control |   |
| TR-21-027 | IP65 and vibration, Rev C | 2021-06-11 | Doc control |   |
| WI-218 | Assembly instruction | r5, 2021-06-14 | Doc control |   |
| WI-231 | Trim and final test | r3, 2021-06-14 | Doc control |   |
| 40-0117 | Product label | r2, 2021-06-15 | Doc control |   |
| UM-200 | User manual | r2, 2021-06-15 | Doc control |   |
| CDRH product report | KL-200, 638 nm, 8 mW total, Class II, 90° line | Sent 2021-05-31; accession letter 2021-06-21 | Compliance |   |
| PS-200 | Product specification | iss 4 2022-09-26; iss 5 2024-06-05; iss 6 2025-10-17 | Doc control | 2026-10-23 AT: Issue 6 read. Issues 4 and 5 from its issue history and the ECOs. |
| ECO-22-031 | Change order, Rev C to D | 2022-09-30 | ECO file |   |
| ECO-23-012 | Change order, Rev D to E | 2023-04-24 | ECO file | 2026-10-23 AT: Class figure superseded, see Calculations. |
| ECO-23-040 | Change order, Rev E to F | 2023-11-20 | ECO file | 2026-10-23 AT: No Quality signature or date. Listed as issued (open item 15). |
| DEV-24-003 | Deviation permit, 30-0175 in Rev F | 2024-03-28 | ECO file | 2026-10-23 AT: Closed by ECO-24-018, 2024-06-10. 64 of 64 used. |
| ECO-24-018 | Change order, Rev F to G | 2024-06-10 | ECO file | 2026-10-23 AT: Class figure superseded, see Calculations. |
| ECO-24-027 | Change order, pigtail | Cancelled 2024-11-04 | ECO file |   |
| ECO-25-009 | Change order, Rev G to H | 2025-04-21 | ECO file | 2026-10-23 AT: Life, EMC and boresight reasons do not hold, see Trace. |
| ECO-25-033 | Change order, Rev H to J | 2025-10-20 | ECO file | 2026-10-23 AT: Class and life reasons do not hold, see Trace. |
| ECO-26-007 | Change order, label stock | 2026-02-09 | ECO file |   |
| ECO-26-014 | Change order, Rev J to K, 18.5 mW | DRAFT 2026-09-28 | ECO file | 2026-10-23 AT: Not released. Recommended: withdraw (open item 14). |
| TR-22-047 | Laser class and optical, Rev D | 2022-10-25 | Binder | 2026-10-23 AT: Class readings low by 1.400: console on 635 nm. Total output (thermopile) and section 4 not affected. Report not altered; a correction needs its own record. |
| TR-22-047\_scan\_raw.csv | Raw data, class scan | Exported 2022-10-21 | H. Crabtree | 2026-10-23 AT: Header shows "wavelength 635 nm". |
| TR-23-008 | Life test, diode 22-0520-2 | 2023-04-12 | Binder | 2026-10-23 AT: No failures in 3,000 h; medians are extrapolated. Valid where the case rise is 9 K, not in the moulded housing. |
| TR-23-015 | Window transmission, 31-0042 | cited in ECO-23-012 | NOT FOUND | 2026-10-23 AT: Not in the binder or with document control. The last known copy was on a former engineer's laptop. Open item 16. |
| TR-24-003 | Boresight drift, Rev F | 2024-01-26 | Binder | 2026-10-23 AT: 01158, 01190 and 01221 are acrylate units by the build log, so only 01249 and 01262 test the epoxy bond. |
| TR-24-022 | Optical performance, Rev G | 2024-07-03 | Binder | 2026-10-23 AT: Laser class not measured. |
| TR-25-006 | Moulded housing: temperature, IP65, vibration | 2025-04-17 | Binder | 2026-10-23 AT: Temperature read at 60 min, not settled. IP65 and vibration stand. |
| TR-25-006\_thermocouple\_log.csv | Raw data, case temperature, 0 to 300 min | 2025-04-14 | H. Crabtree | 2026-10-23 AT: Last 30 min: 21.3 K (01885) and 20.9 K (01886) over ambient. |
| TR-25-031 | EMC, PCA-0412 | 2025-09-12 | Binder | 2026-10-23 AT: Tested in 10-2087, not 10-2231. Lab job BM-25-338; the full lab report was not in the folder. |
| TR-25-038 | Output and stability, Rev J | 2025-11-05 | Binder |   |
| Powell\_lens\_incoming\_profiles.csv | Incoming inspection IP-30-01, 3 × 30-0190, 3 × 30-0175 | undated; lots K2207, K2309, K2402, K2508 | H. Crabtree | 2026-10-23 AT: Used in Calculations parts 2 and 3. |
| UOC-22-1193 | Calibration certificate, power head PM-04 | 2022-03-09; due 2023-03-08 | Supplied 2026-10 | 2026-10-23 AT: In date for the 2022 scan. No later certificate in the folder (open item 18). |
| KL-200\_BOM\_all\_revs.csv | Bill of materials, Rev C to J | Rev J from 2025-10-20 | Supplied 2026-10 |   |
| KL-200\_build\_log.xlsx | Build log, lots KL21001 to KL26074 | to 2026-09-04 | Manufacturing | 2026-10-23 AT: Source for Serials and Lots. |
| WI-218 | Assembly instruction | r6 (ECO-23-040); r7 (ECO-25-009) | Not in folder | 2026-10-23 AT: Cited from the ECOs. |
| WI-231 | Trim and final test | r4 (ECO-22-031); r5 (ECO-25-033) | Not in folder | 2026-10-23 AT: Cited from the ECOs. r6 is draft only. |
| 40-0117 | Product label | r3, 2022; polyester from 2026-02-09 | Doc control | 2026-10-23 AT: Text quoted in PS-200 iss 6 section 3. |
| UM-200 | User manual | r3 | Not in folder | 2026-10-23 AT: Listed in the BOM from Rev D. No release record seen. |
| PCA-0412 / FW-412 | Driver board r3 / firmware v1.3 | ECO-25-033 | Not in folder | 2026-10-23 AT: No schematic, code review or failure table seen. |
| FM-200 | Failure modes table | r2, 2021-04-30 | Not in folder | 2026-10-23 AT: Covers PCA-0287 only. Not extended to PCA-0412. |
| TP-109, TP-118 | Drift and case temperature procedures | cited in TR-24-003, TR-25-006 | Not in folder | 2026-10-23 AT: Soak times set for the aluminium housing (open item 19). |
| RMA-23-004, -007, -011, -019, -022 | Returns behind ECO-23-012 and ECO-23-040 | 2023 | Not in folder | 2026-10-23 AT: Cited from the ECOs. |
| Design reviews after DR-21-02 | none found |   | Not in folder | 2026-10-23 AT: No design review minutes for Rev D to J were in the folder. |
| CDRH product report | KL-200, 638 nm, 8 mW total, Class II, 90° line | 2021-05-31 | Compliance | 2026-10-23 AT: No supplement found for 520 nm, 16 mW, the 75° lens or PCA-0412. The 2024 annual report listed the product as before (open item 13). |
| SQ-26-118 | Burkemont audit request; quotes BMS-4471 iss 3 | 2026-09-28 | Supplied 2026-10 | 2026-10-23 AT: BMS-4471 itself was not in the folder. |
| KL-200 mailbox export | Shared mailbox, 14 messages | 2022-10-25 to 2026-10-09 | Internal | 2026-10-23 AT: Source for the lens end of life, the acrylate run-out and the 90° lenses found in 2024. |

**Sheet: Open items**

| No. | Raised | Item | Owner | Closed | How closed | Planned action (proposed 2026-10-23) | Target | Why this choice |
|---|---|---|---|---|---|---|---|---|
| 1 | 2020-10-14 | No shutdown on loss of monitor signal | S. Romero | 2020-11-09 | ECO-20-022 |   |   |   |
| 2 | 2021-03-18 | Fuse F1 does not open on shorted output transistor | S. Romero | 2021-06-18 | ECO-21-009, TR-21-014 section 3 |   |   |   |
| 3 | 2021-03-18 | Add green version? | S. Romero |   | Product decision, not part of Rev C |   |   |   |
| 3 | 2021-03-18 | Item 3, closing line: add green version | S. Romero | 2022-09-30 | ECO-22-031, Rev D. Line added so the original is not written over. |   |   |   |
| 4 | 2026-10-23 | 54 finished Rev J units on hand (and work in progress) calculate over the Class 2 limit. | J. Cox |   |   | Hold. No Rev J unit ships and nothing is retrimmed to 18.5 mW. Release the hold only when items 5, 7 and 12 close; rework the 54 to Rev K. | 2026-10-23 | Shipping more units adds to a problem we already know about. |
| 5 | 2026-10-23 | R-04 normal use: 1.17 mW in the class aperture against 1.0 mW at 16.0 mW total output. | H. Crabtree |   |   | Rev K: trim to 12.5 mW ±3 % after the window and cut R-02 to 12.5 ±0.4 mW. Then scan five units with the console on 520 nm; a second person checks the set-up. | First December lab slot | 12.5 mW keeps both limits with all tolerances added: at most 0.97 mW in the aperture, at least 863 lx at 3 m. The 90° lens is no longer made, and Burkemont does not accept Class 3R. |
| 6 | 2026-10-23 | 1,070 shipped units with the 75° lens calculate over the Class 2 limit (517 to Burkemont). Label F 01401–01464, G except 01555–01590, all H and J. | M. Gonzales, with O. Holmes |   |   | Decide on notice to FDA (21 CFR 1003) and to customers with counsel. Then correct by exchange: retrim F and G units; retrim and rehouse H units; J units as Rev K. | Notices 2026-10-30; exchange plan 2026-11-06 | Exchange at the plant, not adjustment on site: output and class have to be measured after the trim. |
| 7 | 2026-10-23 | R-04 single fault: PCA-0412 has no hardware shutdown. Firmware alone stops the diode. Output stage can deliver 160 mA. Not tested, not in FM-200. | H. Crabtree |   |   | Add a shutdown that works without the processor (PCA-0412 r4). Extend FM-200. Test r3 and r4: monitor open, processor stopped, output stage full on, 30 V supply. | FM-200 and r4 design 2026-11-20; r3 test first December slot | At 12.5 mW a rise of about 10 % passes the limit, so a firmware-only guard leaves too little room. If r3 passes every fault in December, Rev K can ship on r3 while r4 follows. |
| 8 | 2026-10-23 | R-11: life about 13,900 h at 40 °C in the moulded housing. | J. Cox; A. Huang to buy |   |   | Rev K: return to aluminium housing 10-2087. Order 100 now (4 weeks): 54 for rework, the rest for new build. Confirm settled case rise with PCA-0412, 5 h run. | Order 2026-10-26; test December | 9 K rise gives 30,800 h. It is an active part, and it is also the body the EMC test was done in. A heat spreader in the moulding would need a new design and every housing test again. |
| 9 | 2026-10-23 | R-14: no EMC test in the moulded housing (H and J). Rev J margin was 2.4 dB in aluminium. | H. Crabtree |   |   | With 10-2087, TR-25-031 covers PCA-0412 r3. Retest at Brushy Mountain if r4 is fitted. | With r4, January 2027 | Returning to the tested body closes the gap for new units without a new test. |
| 10 | 2026-10-23 | R-10: two epoxy units, 1.31 and 1.42 mm, limit 1.5. None in the moulded housing. | H. Crabtree |   |   | Drift test on ten epoxy units in the Rev K build, plus two Rev H or J units. Check the bond by lot number first. If the spread reaches 1.5 mm, rework the cure before release. | December | Two units cannot show what the rest do, and the bond has about doubled the drift. |
| 11 | 2026-10-23 | Rev K needs one change order and one design review that take items 5, 7 to 10 and 12 together. | A. Tran |   |   | Draft the ECO and hold the review. Send to Burkemont for written agreement before release. | Draft 2026-11-20; release after tests pass, target end January 2027 | Each past change was judged alone and passed on the last one's figure. That is how the class and life errors carried through. |
| 12 | 2026-10-23 | R-15: label and (if the same) manual say Class 2, &lt; 1 mW in the aperture. | M. Gonzales |   |   | Keep the r3 wording; it becomes true at 12.5 mW. Check UM-200 r3 for the output figure. | With Rev K | Relabelling as Class 3R would break Burkemont's specification. |
| 13 | 2026-10-23 | CDRH product report still describes 638 nm, 8 mW, 90° (May 2021). Left open in ECO-22-031. | M. Gonzales |   |   | File a supplement for Rev D to J and one for Rev K, with corrected figures. | 2026-11-06 for D to J | Goes with item 6; the two must give the same figures. |
| 14 | 2026-10-23 | ECO-26-014, draft: raise trim to 18.5 mW, due for release 2026-10-30. | H. Crabtree to withdraw; O. Holmes to confirm |   |   | Withdraw. Tell Burkemont's product team that the line will get dimmer, not brighter: about 920 lx at the line centre against about 1,180 now. | 2026-10-30 | 1.35 mW in the class aperture. |
| 15 | 2026-10-23 | ECO-23-040 released without a Quality signature. | R. Matthews |   |   | Review the change now. If accepted, add a late review line signed with the date it is signed. The 2023 record stays as it is. | 2026-10-30 | The file must show what was signed at the time. |
| 16 | 2026-10-23 | TR-23-015 (window transmission) cannot be found. | H. Crabtree |   |   | Measure five 31-0042 and two 31-0040 windows and issue under a new number. Keep TR-23-015 listed as not found. | December | A short bench job. Output readings already support the figure. |
| 17 | 2026-10-23 | No written Burkemont agreement found for DEV-24-003 (64 units), the 90° lens lot (36 units) or any change from D to J. BMS-4471 asks for it in writing. | R. Matthews |   |   | Search sales and quality files. Give Burkemont a list of what is and is not on file before the audit. | 2026-11-03 | Better from us than found on the day. |
| 18 | 2026-10-23 | PM-04 calibration ran out 2023-03-08. No later certificate in the folder. | R. Matthews |   |   | Find the current certificate or send PM-04 out now. Also check certificates for PT-02 and SP-01. | 2026-10-28 | The December scan cannot be used without it. |
| 19 | 2026-10-23 | TP-118 reads case temperature at 60 min, and TP-109 soaks for one hour. Both set for aluminium; the moulded housing takes about 4 h to settle. | H. Crabtree |   |   | Change both to "until the reading moves less than 0.2 K in 30 min". | 2026-11-20 | Works for any housing. |
| 20 | 2026-10-23 | Rev E, label F with 90° lens, and G lot KL24044: corrected 0.96 mW. Trim tolerance and meter uncertainty together reach 1.01 mW. | H. Crabtree |   |   | Scan two units from this group in the same December slot. Include them in item 6 if either is over. | December | By calculation they are inside the limit; one direct measurement settles it. |
| 21 | 2026-10-23 | 106 units labelled F have the acrylate bond (01141–01246; 101 shipped, 63 to Burkemont). | R. Matthews |   |   | Correct the serial record (done here) and tell customers. Exchange any unit whose line turns. No recall. | With item 17 | Same build as Rev E; drift was good. The risk is slow creep in hot buildings, which shows as a tilted line. |
| 22 | 2026-10-23 | R-03 never tested on Rev D to H (green diode with PCA-0287). | H. Crabtree |   |   | Add the two Rev H units from item 10 to a chamber run at 5, 23 and 45 °C if any are to hand. | December, low priority | Not in current build. Rev J passed with more than half the limit in hand. |

**Sheet: Calculations**

| Entered 2026-10-23 AT. Blue = figure from a record; black = calculated. These are calculations from existing data, not tests. They need checking and a record number before they are cited outside this file. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 1. TR-22-047 class readings, corrected for the console wavelength setting |   |   |   |   |   |   |   |
| PM-04 responsivity at 635 nm (A/W) | 0.4186 |   |   |   |   |   | UOC-22-1193. The raw file header shows this setting. |
| PM-04 responsivity at 520 nm (A/W) | 0.299 |   |   |   |   |   | UOC-22-1193. The wavelength actually measured. |
| Correction factor | 1.4 |   |   |   |   |   | The console divides photocurrent by the responsivity it is set to. |
| Rev D unit | Total output, PT-02 (mW) | Max as recorded (mW) | At angle (°) | Corrected max (mW) | Per mW of output |   |   |
| 00551 | 15.9 | 0.636 | -41 | 0.8904 | 0.056 |   | Thermopile PT-02 does not depend on the wavelength setting. |
| 00552 | 16 | 0.6386 | -41 | 0.894 | 0.0559 |   |   |
| 00553 | 15.9 | 0.6375 | -41 | 0.8925 | 0.0561 |   |   |
| 00554 | 16.1 | 0.6446 | 41 | 0.9024 | 0.0561 |   |   |
| 00555 | 16 | 0.6421 | 41 | 0.8989 | 0.0562 |   |   |
| Mean | 15.98 | 0.6398 |   | 0.8957 | 0.056 |   |   |
| 2. Share of the light that falls in 7 mm at 100 mm (4.01° of fan), from the measured lens profiles |   |   |   |   |   |   |   |
| Lens | Piece 1 | Piece 2 | Piece 3 | Mean |   |   |   |
| 30-0190, 90° (K2207, K2207, K2309) | 0.0561 | 0.0563 | 0.0561 | 0.0562 |   |   | Largest 4.01° share of each trace in Powell\_lens\_incoming\_profiles.csv. |
| 30-0175, 75° (K2402, K2402, K2508) | 0.0729 | 0.073 | 0.0732 | 0.073 |   |   |   |
| Ratio, 75° to 90° | 1.3004 |   |   |   |   |   | ECO-24-018 used 90/75 = 1.20. That is right for the average, not for the peaks at the ends of the fan. |
| Check: 90° share against Rev D, corrected | 0.0562 | 0.056 | -0.0022 |   |   |   | Two separate routes (lens profile, thermopile total; corrected scan) agree. |
| 3. Highest power in the class aperture, by build. Limit 1.0 mW (Condition 3, C6 = 1) |   |   |   |   |   |   |   |
| Build | Output after window (mW) | Lens factor | Aperture max (mW) | As issued (mW) | Against 1.0 mW | Class 2 limit | Source of output |
| Rev D | 16.008 | 1 | 0.8972 | 0.64 | -0.1028 | under | 17.4 mW engine trim × 0.92; measured 15.9 to 16.1 |
| Rev E; F with 90° lens; G lot KL24044 | 17.139 | 1 | 0.9606 | 0.69 | -0.0394 | under | 17.4 × 0.985 |
| Rev G and H; F with 75° lens | 17.139 | 1.3004 | 1.2492 | 0.82 | 0.2492 | OVER | 17.4 × 0.985; G measured 17.0 to 17.2 |
| Rev J | 16 | 1.3004 | 1.1662 | 0.77 | 0.1662 | OVER | Trim at window; measured 15.9 to 16.2 |
| Draft ECO-26-014, 18.5 mW | 18.5 | 1.3004 | 1.3484 | 0.89 | 0.3484 | OVER | Draft trim |
| Proposed Rev K, 12.5 mW | 12.5 | 1.3004 | 0.9111 |   | -0.0889 | under | Proposed trim |
| Rev E with trim +3 % and meter +2 % |   |   | 1.0092 |   | 0.0092 | OVER | Why 0.96 mW is thin. Trim tolerance WI-231; meter uncertainty UOC-22-1193. |
| Output at which a 75° unit reaches 1.0 mW | 13.72 |   |   |   |   |   | mW after the window, before any tolerance. |
| 4. Proposed trim, 12.5 mW: both limits with every tolerance added |   |   |   |   |   |   |   |
|   | Value |   |   |   |   |   | Source |
| Highest aperture share, 75° (per mW) | 0.0733 |   |   |   |   |   | Worst unit and worst lens |
| Lowest illuminance per mW (lx) | 72.7326 |   |   |   |   |   | TR-24-022, S/N 01468 |
| Trim tolerance | 0.03 |   |   |   |   |   | WI-231 |
| Rise in output when cold | 0.012 |   |   |   |   |   | TR-25-038, +1.2 % at 5 °C |
| Fall in output when hot | 0.021 |   |   |   |   |   | TR-25-038, -2.1 % at 45 °C |
| Meter uncertainty | 0.02 |   |   |   |   |   | UOC-22-1193, at 520 nm |
| Highest trim that keeps Class 2 (mW) | 12.8327 |   |   |   |   |   |   |
| Lowest trim that keeps 850 lx (mW) | 12.3065 |   |   |   |   |   | SP-01 uncertainty is not in the folder and is not included. |
| Chosen trim (mW) | 12.5 |   |   |   |   |   | Near the middle. Nominal: about 9 % in hand on class and 8 % on illuminance. |
| At chosen trim: highest in aperture (mW) | 0.9741 |   |   |   |   |   |   |
| At chosen trim: lowest illuminance (lx) | 863.363 |   |   |   |   |   |   |
| At chosen trim: nominal illuminance (lx) | 922.547 |   |   |   |   |   | TR-24-022, five units |
| Rev J today, 16.0 mW: nominal illuminance (lx) | 1180.86 |   |   |   |   |   |   |
| 5. Median life at 40 °C ambient (R-11, 20,000 h) |   |   |   |   |   |   |   |
| Median at 70 °C case (h) | 8200 |   |   |   |   |   | TR-23-008, extrapolated |
| Activation energy (eV) | 0.6 |   |   |   |   |   | TR-23-008, from the diode supplier |
| Boltzmann constant (eV/K) | 0.0001 |   |   |   |   |   |   |
| Housing | Case rise (K) | Case at 40 °C | Acceleration | Median life (h) | Against 20,000 h |   | Source of rise |
| Aluminium 10-2087 | 9 | 49 | 3.7535 | 30778.5 | 0.5389 |   | TR-21-019; checked on S/N 00553 |
| Moulded, as reported at 60 min | 15 | 55 | 2.5282 | 20731.1 | 0.0366 |   | TR-25-006 |
| Moulded, settled, S/N 01885 | 21.3 | 61.3 | 1.6952 | 13900.9 | -0.305 |   | Raw log, mean of 271 to 300 min |
| Moulded, settled, S/N 01886 | 20.9 | 60.9 | 1.738 | 14251.7 | -0.2874 |   | Raw log, mean of 271 to 300 min |
| Highest case rise that gives 20,000 h (K) | 15.5562 |   |   |   |   |   |   |
