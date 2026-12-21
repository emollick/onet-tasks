# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Suite140\_emergency\_power\_memo.docx

[Open the file](output/Suite140_emergency_power_memo.docx) · Word document, 39 KB

Wolf River Community Blood Center

**MEMORANDUM**

**To:** Edward Scott, Facilities Manager

**Copies:** Silvia Kelley, Director, Component Laboratory; Zachary Jenkins, P.E., Tri-Rivers Engineering Group

**From:** Biomedical Engineering

**Date:** March 13, 2026

**Subject:** Suite 140: what will be connected to emergency power

**Emergency power cannot be provided for every item on the register.** I recommend that you approve the assignments below. All stored product, and the equipment needed to finish a full collection day, go on panel EP-3 and generator G-1. The irradiator, three of the five centrifuges and four minor items go on panel NP-4 and will stop when utility power is lost. With this arrangement EP-3 and G-1 are within their ratings on the worst day. Neither has room for anything more.

##### Connected to emergency power (EP-3)

| **Equipment**                                                                                                  | **Reason**                                                                                   |
|----------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| Refrigerators BR-01 to 08; plasma freezers PF-01 to 06; walk-in freezer WIF-1; ultra-low freezers ULT-01 to 06 | Stored product. There is no other place to keep it.                                          |
| UPS-1, feeding platelet incubators PI-01 to 04, workstations, label printers, network switch and EMS-1         | No interruption is allowed. The battery carries them until G-1 starts.                       |
| Blast freezer BF-1                                                                                             | Plasma must be frozen within 8 hours of collection. Limit without power is 2 hours.          |
| Centrifuges CF-01 and CF-02                                                                                    | Two centrifuges finish the largest day on record (24 runs) in 7.0 hours of the 8 hour shift. |
| Extractors CE-1 to 4 and welders TW-1 to 4                                                                     | Needed to process what the centrifuges produce.                                              |

##### Not connected to emergency power (NP-4)

| **Equipment**                                | **Arrangement when utility power is lost**                                                                                        |
|----------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| Irradiator XI-1 and chiller XI-1CH           | 24 hours of irradiated stock, then Shelby Methodist Pavilion under Agreement C-2291 (in force to 12/2027), 20 minutes by courier. |
| Centrifuges CF-03, CF-04, CF-05              | CF-01 and CF-02 do the work. If one of them fails during an outage, a day of record size could not be finished in the shift.      |
| Plasma thawers WB-1 and WB-2                 | Hospitals thaw their own plasma.                                                                                                  |
| Biosafety cabinet BSC-1                      | Work is deferred.                                                                                                                 |
| Laser printer LP-1 (also removed from UPS-1) | Print in Distribution.                                                                                                            |

##### Why the line is drawn here

| **Worst day, suite in full operation** | **Recommended**       | **Everything, as requested** | **Limit** |
|----------------------------------------|-----------------------|------------------------------|-----------|
| EP-3, calculated load                  | 217 A (highest phase) | 308 A (average)              | 225 A     |
| EP-3, pole spaces                      | 49                    | 64                           | 54        |
| G-1, running load                      | 142 kW                | 174 kW                       | 150 kW    |
| G-1, voltage dip when power returns    | 7.8 % with delays set | \-                           | 15 %      |
| NP-4, calculated load                  | 201 A (highest phase) | \-                           | 225 A     |

EP-3 is the tighter limit: a third centrifuge would bring it to 229 A. The G-1 figure is the recorded winter peak plus 25 percent, the summer cooling unit CU-5, and all EP-3 equipment at full load. Eleven units that are on G-1 today and only change panels are counted once. A stricter count, which uses an estimate of their share in the recording, gives 148 kW. That is still within the rating.

##### Required before the equipment is energized

|     | **Action**                                                                                                                                                                                                                                                                                          | **By**       | **When**                      |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|-------------------------------|
| 1   | **Wire and breakers.** Use the circuit schedule in the workbook, not the preliminary sizes on E-201. 29 of the 37 circuits change, mostly \#12 to \#10. UPS-1 becomes \#4 on 70 A, and the WIF-1 condensing unit \#8 on 45 A.                                                                       | Loosahatchie | Before March 16               |
| 2   | **Buy four boost transformers,** 0.5 kVA, 208 to 229 V, one each for ULT-01 to 04. These are 230 V freezers that need at least 207 V. Without a transformer they could receive as little as 195 V, which overheats the compressor and voids the warranty.                                           | Loosahatchie | Before Phase 2, April 25      |
| 3   | **Buy two battery modules,** CP10-EBM, for UPS-1. One module gives 22 minutes when new but about 18 at the end of its life. The technician needs 20.                                                                                                                                                | Biomedical   | Before April 25               |
| 4   | **Set the restart delays** on 14 freezers (workbook, Restart delays sheet). The factory setting is zero. Left at zero, the voltage would dip about 22 percent and the plasma freezers would reset and might not restart. Operators restart CF-01 and CF-02 by hand, 16 minutes after power returns. | Biomedical   | Before each unit is energized |
| 5   | **Written arrangements** for every item on NP-4, as Quality Assurance requires. The irradiator agreement exists; the others must be written.                                                                                                                                                        | Ms. Kelley   | Before April 13               |
| 6   | **Add no other load.** Leave the circuits vacated on EP-2, and the five open spaces on EP-3, switched off and marked. Keep the G-1 tank nearly full: 72 hours at this load uses up to 743 of 800 gallons.                                                                                           | Facilities   | From April 11                 |

I also advise a load bank test of G-1 at about 145 kW before Phase 2. Its highest load in the last 12 monthly tests was 50 kW.

##### Points for Mr. Jenkins to confirm

First, that the eleven relocated units are counted once on G-1. Counted twice, with the 25 percent added, the figure would be 163 kW. Second, that the feeder to NP-4 is sized for its 225 A main. Its size is not in our file, and NP-4 gains about 90 A on each phase. All other assumptions are listed in the workbook.

**Panel assignments approved:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ E. Scott Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

## Suite140\_load\_calculation.xlsx

[Open the file](output/Suite140_load_calculation.xlsx) · Excel workbook, 396 KB

**Sheet: Summary**

| Suite 140 equipment load calculation: results |   |   |   |   |   |
|---|---|---|---|---|---|
| Wolf River Community Blood Center. Tri-Rivers project 26-031. Issued 13 March 2026 for review by Z. Jenkins, P.E. All figures on this sheet are live. |   |   |   |   |   |
| Check | Calculated | Limit | Margin | Result | Where and why |
| EP-3 main and feeder, phase A, A | 217.038 | 225 | 7.9622 | OK | EP-3 sheet. Continuous load at 125 percent |
| EP-3 main and feeder, phase B, A | 214.123 | 225 | 10.8772 | OK | EP-3 sheet. Continuous load at 125 percent |
| EP-3 main and feeder, phase C, A | 215.738 | 225 | 9.2615 | OK | EP-3 sheet. Continuous load at 125 percent |
| EP-3 highest phase, added as phasors, A | 217.178 | 225 | 7.8225 | OK | EP-3 sheet. Check on the method |
| NP-4 main, phase A, A | 196.497 | 225 | 28.5028 | OK | NP-4 sheet. Recorded maximum at 125 percent plus new load |
| NP-4 main, phase B, A | 200.997 | 225 | 24.0028 | OK | NP-4 sheet. Recorded maximum at 125 percent plus new load |
| NP-4 main, phase C, A | 195.497 | 225 | 29.5028 | OK | NP-4 sheet. Recorded maximum at 125 percent plus new load |
| G-1 running load, kW | 142.486 | 150 | 7.5139 | OK | G-1 running sheet. Worst day, cooling season |
| G-1 running load, kVA | 158.472 | 187.5 | 29.028 | OK | G-1 running sheet |
| G-1 highest phase current, A | 462.979 | 520 | 57.0214 | OK | G-1 running sheet |
| G-1 voltage dip when power returns, delays set | 0.0782 | 0.15 | 0.0718 | OK | G-1 starting sheet. Limit set by the plasma freezers |
| Largest branch voltage drop | 0.0239 | 0.03 | 0.0061 | OK | Wire check sheet |
| Largest feeder plus branch voltage drop, EP-3 | 0.0438 | 0.05 | 0.0062 | OK | Circuit schedule |
| UPS-1 output, W | 6270 | 9000 | 2730 | OK | UPS-1 sheet. LP-1 removed |
| UPS-1 run time at end of battery life with two modules, min | 30.6133 | 20 | 10.6133 | OK | UPS-1 sheet. Order two CP10-EBM |
| Centrifuges on emergency power | 2 | 2 | 0 | OK | Centrifuges sheet. Largest day in 7.0 h |
| ULT-01 to 04 lowest inlet voltage with boost, V | 214.989 | 207 | 7.989 | OK | ULT boost sheet |
| Wire, breaker and pole checks that fail | 0 | 0 | 0 | OK | 37 circuits: ampacity, breaker, voltage drop, no pole used twice |
| What would happen if the request were met or the settings left alone |   |   |   |   |   |
| Case | Calculated | Limit | Margin | Result | Meaning |
| Everything on EP-3: average amps | 307.861 | 225 | -82.8606 | NO | Also 64 poles in a 54 space panel |
| Everything on G-1: kW | 173.526 | 150 | -23.5257 | NO | The standby rating has no overload |
| Third centrifuge on EP-3: average amps | 229.33 | 225 | -4.3299 | NO | CF-03 to 05 therefore stay on NP-4 |
| Restart delays left at 0: voltage dip | 0.2184 | 0.15 | -0.0684 | NO | The plasma freezers would reset repeatedly |
| ULT-01 to 04 without boost: lowest inlet voltage, V | 195.445 | 207 | -11.5554 | NO | Overheats stage 2 and voids the warranty |
| Colors: blue = input or choice; black = formula; green = formula from another sheet. To test another arrangement, change Panel and First pole on the Loads sheet. |   |   |   |   |   |
| Start with the Circuit schedule and Restart delays sheets for installation. The other sheets hold the calculation. The two data sheets at the end hold the recordings. |   |   |   |   |   |
| Prepared by: |   |   |   |   |   |
| Reviewed and sealed by: Z. Jenkins, P.E. |   |   |   |   |   |

**Sheet: Circuit schedule**

| Branch circuit schedule, Suite 140 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For breakers and wire. THHN/THWN-2 copper in EMT. Blue = value chosen here; everything else is calculated. Grouped by home run on E-201 Rev 1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | Serves | Home run | Panel | Pole numbers | Breaker A | Breaker poles | Wire, each hot AWG | Neutral AWG | Ground AWG | Length, ft | Design load, A | Branch drop | Feeder + branch | E-201 wire and breaker | Changed? |
| ULT-01 | Ultra-low freezer NV-86E, boost T-1 | HR-1 | EP-3 | 13, 15 | 20 | 2 | 10 | none | 10 | 156 | 10.78 | 0.0172 | 0.037 | #12, 20 A | Wire |
| ULT-02 | Ultra-low freezer NV-86E, boost T-2 | HR-1 | EP-3 | 21, 23 | 20 | 2 | 10 | none | 10 | 164 | 10.78 | 0.0181 | 0.0379 | #12, 20 A | Wire |
| ULT-03 | Ultra-low freezer NV-86E, boost T-3 | HR-1 | EP-3 | 33, 35 | 20 | 2 | 10 | none | 10 | 172 | 10.78 | 0.019 | 0.0388 | #12, 20 A | Wire |
| ULT-04 | Ultra-low freezer NV-86E, boost T-4 | HR-1 | EP-3 | 10, 12 | 20 | 2 | 10 | none | 10 | 180 | 10.78 | 0.0199 | 0.0397 | #12, 20 A | Wire |
| ULT-05 | Ultra-low freezer UF-780 | HR-2 | EP-3 | 17, 19 | 20 | 2 | 10 | none | 10 | 118 | 11 | 0.0133 | 0.0331 | #12, 20 A | Wire |
| ULT-06 | Ultra-low freezer UF-780 | HR-2 | EP-3 | 25, 27 | 20 | 2 | 10 | none | 10 | 126 | 11 | 0.0142 | 0.034 | #12, 20 A | Wire |
| PF-01 | Plasma freezer HP-49 | HR-2 | EP-3 | 2, 4 | 20 | 2 | 10 | none | 10 | 134 | 8.6 | 0.0118 | 0.0316 | #12, 20 A | Wire |
| PF-02 | Plasma freezer HP-49 | HR-2 | EP-3 | 6, 8 | 20 | 2 | 10 | none | 10 | 140 | 8.6 | 0.0123 | 0.0322 | #12, 20 A | Wire |
| PF-03 | Plasma freezer HP-49 | HR-2 | EP-3 | 14, 16 | 20 | 2 | 10 | none | 10 | 146 | 8.6 | 0.0128 | 0.0327 | #12, 20 A | Wire |
| PF-04 | Plasma freezer HP-49 | HR-2 | EP-3 | 18, 20 | 20 | 2 | 10 | none | 10 | 152 | 8.6 | 0.0134 | 0.0332 | #12, 20 A | Wire |
| PF-05 | Plasma freezer HP-49 | HR-2 | EP-3 | 22, 24 | 20 | 2 | 10 | none | 10 | 158 | 8.6 | 0.0139 | 0.0337 | #12, 20 A | Wire |
| PF-06 | Plasma freezer HP-49 | HR-2 | EP-3 | 29, 31 | 20 | 2 | 10 | none | 10 | 164 | 8.6 | 0.0144 | 0.0343 | #12, 20 A | Wire |
| BR-01 | Blood bank refrigerator HB-56 | HR-3 | EP-3 | 26 | 20 | 1 | 10 | #10 | 10 | 96 | 6.8 | 0.0116 | 0.0314 | #12, 20 A | Wire |
| BR-02 | Blood bank refrigerator HB-56 | HR-3 | EP-3 | 28 | 20 | 1 | 10 | #10 | 10 | 104 | 6.8 | 0.0125 | 0.0324 | #12, 20 A | Wire |
| BR-03 | Blood bank refrigerator HB-56 | HR-3 | EP-3 | 30 | 20 | 1 | 10 | #10 | 10 | 112 | 6.8 | 0.0135 | 0.0333 | #12, 20 A | Wire |
| BR-04 | Blood bank refrigerator HB-56 | HR-3 | EP-3 | 32 | 20 | 1 | 10 | #10 | 10 | 120 | 6.8 | 0.0145 | 0.0343 | #12, 20 A | Wire |
| BR-05 | Blood bank refrigerator HB-56 | HR-3 | EP-3 | 36 | 20 | 1 | 10 | #10 | 10 | 128 | 6.8 | 0.0154 | 0.0353 | #12, 20 A | Wire |
| BR-06 | Blood bank refrigerator HB-56 | HR-3 | EP-3 | 38 | 20 | 1 | 10 | #10 | 10 | 136 | 6.8 | 0.0164 | 0.0362 | #12, 20 A | Wire |
| BR-07 | Blood bank refrigerator HB-56 | HR-3 | EP-3 | 42 | 20 | 1 | 10 | #10 | 10 | 144 | 6.8 | 0.0174 | 0.0372 | #12, 20 A | Wire |
| BR-08 | Blood bank refrigerator HB-56 | HR-3 | EP-3 | 48 | 20 | 1 | 10 | #10 | 10 | 152 | 6.8 | 0.0183 | 0.0382 | #12, 20 A | Wire |
| WIF-1C | Walk-in freezer condensing unit TCU-30L | HR-4 | EP-3 | 37, 39, 41 | 45 | 3 | 8 | none | 8 | 190 | 21.5 | 0.0239 | 0.0438 | #10, 30 A | Wire, brk |
| WIF-1E | Walk-in freezer evaporator TEV-72 | HR-5 | EP-3 | 43, 45, 47 | 20 | 3 | 10 | none | 10 | 128 | 15.0111 | 0.0192 | 0.039 | #12, 20 A | Wire |
| BF-1 | Plasma blast freezer TBF-96 | HR-6 | EP-3 | 49, 51, 53 | 30 | 3 | 10 | none | 10 | 92 | 16.5 | 0.0135 | 0.0333 | #10, 30 A | No |
| CF-01 | Floor centrifuge RC-12 | HR-7 | EP-3 | 5, 7 | 30 | 2 | 10 | none | 10 | 64 | 22 | 0.0157 | 0.0355 | #10, 30 A | No |
| CF-02 | Floor centrifuge RC-12 | HR-7 | EP-3 | 9, 11 | 30 | 2 | 10 | none | 10 | 70 | 22 | 0.0172 | 0.037 | #10, 30 A | No |
| CF-03 | Floor centrifuge RC-12 Plus | HR-7 | NP-4 | 20, 22 | 30 | 2 | 10 | none | 10 | 76 | 24 | 0.0203 | see note | #10, 30 A | No |
| CF-04 | Floor centrifuge RC-12 Plus | HR-8 | NP-4 | 28, 30 | 30 | 2 | 10 | none | 10 | 82 | 24 | 0.0219 | see note | #10, 30 A | No |
| CF-05 | Floor centrifuge RC-12 Plus | HR-8 | NP-4 | 24, 26 | 30 | 2 | 10 | none | 10 | 88 | 24 | 0.0236 | see note | #10, 30 A | No |
| XI-1CH | Chiller for irradiator RD-CH9 | HR-8 | NP-4 | 25, 27 | 20 | 2 | 12 | none | 10 | 112 | 9 | 0.0186 | see note | #12, 20 A | No |
| XI-1 | X-ray irradiator RD-3400 | HR-9 | NP-4 | 19, 21, 23 | 40 | 3 | 8 | none | 10 | 110 | 30 | 0.0209 | see note | #8, 40 A | No |
| UPS-1 | Input to Corvale CP10-208 | HR-10 | EP-3 | 1, 3 | 70 | 2 | 4 | none | 6 | 36 | 52 | 0.0057 | 0.0255 | #8, 50 A | Wire, brk |
| BENCH-1 | Process bench: CE-1, CE-2, TW-1, TW-2 | HR-11 | EP-3 | 34 | 20 | 1 | 10 | #10 | 10 | 58 | 9.6 | 0.0108 | 0.0306 | #12, 20 A | Wire |
| BENCH-2 | Process bench: CE-3, CE-4, TW-3, TW-4 | HR-11 | EP-3 | 54 | 20 | 1 | 10 | #10 | 10 | 70 | 9.6 | 0.013 | 0.0328 | #12, 20 A | Wire |
| WB-1 | Plasma thawer TH-8 | HR-11 | NP-4 | 29 | 20 | 1 | 10 | #10 | 10 | 66 | 11.5 | 0.0152 | see note | #12, 20 A | Wire |
| WB-2 | Plasma thawer TH-8 | HR-11 | NP-4 | 31 | 20 | 1 | 10 | #10 | 10 | 72 | 11.5 | 0.0166 | see note | #12, 20 A | Wire |
| BSC-1 | Biosafety cabinet C2-4 | HR-11 | NP-4 | 35 | 20 | 1 | 10 | #10 | 10 | 78 | 9.6 | 0.0145 | see note | #12, 20 A | Wire |
| LP-1 | Laser printer, department | HR-11 | NP-4 | 33 | 20 | 1 | 10 | #10 | 10 | 74 | 8 | 0.0114 | see note | #12, 20 A | Wire |
| 1. Each home run is one conduit. The ground size shown is for one ground per conduit, not less than NEC 250.122, and increased with the wire where it was increased for voltage drop. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Wire in HR-2, HR-3 and HR-11 is #10 because 12 to 16 current-carrying conductors share each conduit: the factor is 50 percent and #12 falls to 15 A. Wire in HR-1, HR-4 and HR-5 is larger for voltage drop. HR-10 is larger because the UPS maker requires 70 A. ULT-01 and ULT-02 alone would pass on … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Feeder + branch is from EDP to the outlet. For NP-4 circuits only the branch drop is shown, because the NP-4 feeder is not in the file. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. EP-3 feeder: 225 A, 3 pole breaker, EDP 8,10,12; 4/0 copper, 165 ft. EP-3 spaces left: 40, 44, 46, 50, 52. They are to stay empty. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. Other items for the contractor to furnish, mount and wire: four boost transformers, T-1 to T-4, one at each of ULT-01 to ULT-04. 0.5 kVA, single phase, 240 V primary, 24 V secondary, connected to raise 208 V to 229 V. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Restart delays**

| Restart delay settings |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Set before first energization, and check after any controller reset or replacement. Blue = setting to enter. |   |   |   |   |   |   |   |   |   |
| Unit | Asset no. | Model | Parameter | Range | Factory | SET TO, min | Compressor starts, min | Starting kVA | Remarks |
| PF-01 | 19901 | Haldane Cold HP-49 | C12 | 0 to 15, 1 min steps | 0 | 1 | 1 | 9.152 |   |
| PF-02 | 19902 | Haldane Cold HP-49 | C12 | 0 to 15, 1 min steps | 0 | 1 | 1 | 9.152 |   |
| PF-03 | 19903 | Haldane Cold HP-49 | C12 | 0 to 15, 1 min steps | 0 | 1 | 1 | 9.152 |   |
| PF-04 | 21134 | Haldane Cold HP-49 | C12 | 0 to 15, 1 min steps | 0 | 2 | 2 | 9.152 |   |
| PF-05 | 21135 | Haldane Cold HP-49 | C12 | 0 to 15, 1 min steps | 0 | 2 | 2 | 9.152 |   |
| PF-06 | 21136 | Haldane Cold HP-49 | C12 | 0 to 15, 1 min steps | 0 | 2 | 2 | 9.152 |   |
| WIF-1 | 21150 | Tindall Refrigeration TCU-30L / TEV-72 | TDR-1 | 0 to 10, continuous | 0 | 4 | 4 | 46.8347 | Set on condensing unit TCU-30L |
| BF-1 | 21151 | Tindall Refrigeration TBF-96 | TDR-1 | 0 to 10, continuous | 0 | 5 | 5 | 36.7472 |   |
| ULT-01 | 20411 | Norvane NV-86E | P31 | 0 to 20, 1 min steps | 0 | 6 | 6 | 10.58 | Stage 2 starts 8 min after stage 1 by itself |
| ULT-02 | 20412 | Norvane NV-86E | P31 | 0 to 20, 1 min steps | 0 | 6 | 6 | 10.58 | Stage 2 starts 8 min after stage 1 by itself |
| ULT-03 | 20413 | Norvane NV-86E | P31 | 0 to 20, 1 min steps | 0 | 7 | 7 | 10.58 | Stage 2 starts 8 min after stage 1 by itself |
| ULT-04 | 20414 | Norvane NV-86E | P31 | 0 to 20, 1 min steps | 0 | 7 | 7 | 10.58 | Stage 2 starts 8 min after stage 1 by itself |
| ULT-05 | 19875 | Kestrel Scientific UF-780 | dEL | 0 to 15, 30 s steps | 0 | 8 | 8 | 10.816 |   |
| ULT-06 | 19876 | Kestrel Scientific UF-780 | dEL | 0 to 15, 30 s steps | 0 | 8 | 8 | 10.816 |   |
| Equipment with no setting |   |   |   |   |   |   |   |   |   |
| Unit |   | Model | Parameter | Remarks |   |   |   |   |   |
| BR-01 to 08 |   | HB-56 | none | Start at once. No setting on this model |   |   |   |   |   |
| CU-5 |   | AHU-5 condensing unit | built in | 3 min, fixed. No setting. Minute 3 is kept clear for it |   |   |   |   |   |
| UPS-1 |   | CP10-208 | none | No inrush; 10 s walk-in. No setting |   |   |   |   |   |
| CF-01, CF-02 |   | RC-12 | none | Operator restarts each one. Wait until minute 16, after the last automatic start |   |   |   |   |   |
| CF-03 to 05, XI-1, XI-1CH |   |   | none | Normal power only. Operator restarts after utility power returns |   |   |   |   |   |
| All units in one group start together. No group starts in the same minute as another, as CU-5, or as a second stage of ULT-01 to 04 (minutes 14 and 15). The full sequence ends at minute 15, well inside the shortest storage limit of 4 hours. The delays also run at each monthly generator test and … |   |   |   |   |   |   |   |   |   |

**Sheet: EP-3**

| Panel EP-3: load by phase |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 208Y/120 V, 3 ph, 4 W, 225 A main, 80 percent rated. Fed from EDP 8,10,12. Continuous load counted at 125 percent. |   |   |   |   |   |   |   |   |   |   |   |   |
| Ckt | Description | Brk A | Connected VA | Calculated VA | Phase | Calculated VA | Connected VA | Brk A | Description | Ckt | Row L | Row R |
| 1 | UPS-1  Input to Corvale CP10-208 | 70 | 3896.57 | 4870.72 | A | 1118 | 894.4 | 20 | PF-01  Plasma freezer HP-49 | 2 | 31 | 7 |
| 3 | UPS-1 |   | 3896.57 | 4870.72 | B | 1118 | 894.4 |   | PF-01 | 4 | 31 | 7 |
| 5 | CF-01  Floor centrifuge RC-12 | 30 | 2288 | 2288 | C | 1118 | 894.4 | 20 | PF-02  Plasma freezer HP-49 | 6 | 24 | 8 |
| 7 | CF-01 |   | 2288 | 2288 | A | 1118 | 894.4 |   | PF-02 | 8 | 24 | 8 |
| 9 | CF-02  Floor centrifuge RC-12 | 30 | 2288 | 2288 | B | 1401.4 | 1121.12 | 20 | ULT-04  Ultra-low freezer NV-86E, boost T-4 | 10 | 25 | 4 |
| 11 | CF-02 |   | 2288 | 2288 | C | 1401.4 | 1121.12 |   | ULT-04 | 12 | 25 | 4 |
| 13 | ULT-01  Ultra-low freezer NV-86E, boost T-1 | 20 | 1121.12 | 1401.4 | A | 1118 | 894.4 | 20 | PF-03  Plasma freezer HP-49 | 14 | 1 | 9 |
| 15 | ULT-01 |   | 1121.12 | 1401.4 | B | 1118 | 894.4 |   | PF-03 | 16 | 1 | 9 |
| 17 | ULT-05  Ultra-low freezer UF-780 | 20 | 1144 | 1430 | C | 1118 | 894.4 | 20 | PF-04  Plasma freezer HP-49 | 18 | 5 | 10 |
| 19 | ULT-05 |   | 1144 | 1430 | A | 1118 | 894.4 |   | PF-04 | 20 | 5 | 10 |
| 21 | ULT-02  Ultra-low freezer NV-86E, boost T-2 | 20 | 1121.12 | 1401.4 | B | 1118 | 894.4 | 20 | PF-05  Plasma freezer HP-49 | 22 | 2 | 11 |
| 23 | ULT-02 |   | 1121.12 | 1401.4 | C | 1118 | 894.4 |   | PF-05 | 24 | 2 | 11 |
| 25 | ULT-06  Ultra-low freezer UF-780 | 20 | 1144 | 1430 | A | 1020 | 816 | 20 | BR-01  Blood bank refrigerator HB-56 | 26 | 6 | 13 |
| 27 | ULT-06 |   | 1144 | 1430 | B | 1020 | 816 | 20 | BR-02  Blood bank refrigerator HB-56 | 28 | 6 | 14 |
| 29 | PF-06  Plasma freezer HP-49 | 20 | 894.4 | 1118 | C | 1020 | 816 | 20 | BR-03  Blood bank refrigerator HB-56 | 30 | 12 | 15 |
| 31 | PF-06 |   | 894.4 | 1118 | A | 1020 | 816 | 20 | BR-04  Blood bank refrigerator HB-56 | 32 | 12 | 16 |
| 33 | ULT-03  Ultra-low freezer NV-86E, boost T-3 | 20 | 1121.12 | 1401.4 | B | 1152 | 1152 | 20 | BENCH-1  Process bench: CE-1, CE-2, TW-1, TW-2 | 34 | 3 | 32 |
| 35 | ULT-03 |   | 1121.12 | 1401.4 | C | 1020 | 816 | 20 | BR-05  Blood bank refrigerator HB-56 | 36 | 3 | 17 |
| 37 | WIF-1C  Walk-in freezer condensing unit TCU-30L | 45 | 2581.91 | 3227.39 | A | 1020 | 816 | 20 | BR-06  Blood bank refrigerator HB-56 | 38 | 21 | 18 |
| 39 | WIF-1C |   | 2581.91 | 3227.39 | B | 0 | 0 |   | Space | 40 | 21 | 0 |
| 41 | WIF-1C |   | 2581.91 | 3227.39 | C | 1020 | 816 | 20 | BR-07  Blood bank refrigerator HB-56 | 42 | 21 | 19 |
| 43 | WIF-1E  Walk-in freezer evaporator TEV-72 | 20 | 216.16 | 270.2 | A | 0 | 0 |   | Space | 44 | 22 | 0 |
| 45 | WIF-1E |   | 216.16 | 270.2 | B | 0 | 0 |   | Space | 46 | 22 | 0 |
| 47 | WIF-1E |   | 216.16 | 270.2 | C | 1020 | 816 | 20 | BR-08  Blood bank refrigerator HB-56 | 48 | 22 | 20 |
| 49 | BF-1  Plasma blast freezer TBF-96 | 30 | 1981.47 | 2476.83 | A | 0 | 0 |   | Space | 50 | 23 | 0 |
| 51 | BF-1 |   | 1981.47 | 2476.83 | B | 0 | 0 |   | Space | 52 | 23 | 0 |
| 53 | BF-1 |   | 1981.47 | 2476.83 | C | 1152 | 1152 | 20 | BENCH-2  Process bench: CE-3, CE-4, TW-3, TW-4 | 54 | 23 | 33 |
| Load by phase |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Phase A | Phase B |   | Phase C | Highest | Limit | Result |   |   |   |
| Connected VA |   |   | 21293.2 | 21243.8 |   | 21856.5 | 21856.5 |   |   |   |   |   |
| Connected amps (VA / 120) |   |   | 177.444 | 177.032 |   | 182.137 | 182.137 |   |   |   |   |   |
| Calculated VA, continuous at 125 percent |   |   | 26044.5 | 25694.7 |   | 25888.6 | 26044.5 |   |   |   |   |   |
| CALCULATED AMPS ON MAIN AND FEEDER |   |   | 217.038 | 214.123 |   | 215.738 | 217.038 | 225 | OK, 8.0 A spare |   |   |   |
| Same, added as phasors (check) |   |   | 209.216 | 217.178 |   | 214.658 | 217.178 | 225 | OK, 7.8 A spare |   |   |   |
| Circuit list total less schedule total, VA (must be 0) |   |   | 0 | 0 |   | 0 |   |   |   |   |   |   |
| Why the line is drawn here |   |   |   |   |   |   |   |   |   |   |   |   |
| Case |   |   | Added VA, calculated | Average amps, all phases |   | Poles used | Limit A | Poles | Result |   |   |   |
| As recommended |   |   | 0 | 215.474 |   | 49 | 225 | 54 | OK |   |   |   |
| Add a third centrifuge (CF-03) |   |   | 4992 | 229.33 |   | 51 | 225 | 54 | NO, cannot be carried |   |   |   |
| Add the irradiator and chiller |   |   | 13148 | 251.969 |   | 54 | 225 | 54 | NO, cannot be carried |   |   |   |
| Everything on the register, as requested |   |   | 33284 | 307.861 |   | 64 | 225 | 54 | NO, cannot be carried |   |   |   |
| EP-3 feeder voltage drop |   |   |   |   |   |   |   |   |   |   |   |   |
| Highest running amps, no 125 percent |   |   | 182.137 |   |   |   |   |   |   |   |   |   |
| Power factor of the running load |   |   | 0.8917 |   |   |   |   |   |   |   |   |   |
| Drop, V (1.732 x A x ft x (R cos + X sin) / 1000) |   |   | 4.1257 |   |   |   |   |   |   |   |   |   |
| Drop, percent of 208 V |   |   | 0.0198 |   |   |   |   |   |   |   |   |   |

**Sheet: NP-4**

| Panel NP-4: load by phase |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 208Y/120 V, 3 ph, 4 W, 225 A main. Normal power only. Existing load from the recording, NEC 220.87. |   |   |   |   |   |   |   |   |   |   |   |   |
| Ckt | Description | Brk A | Connected VA | Calculated VA | Phase | Calculated VA | Connected VA | Brk A | Description | Ckt | Row L | Row R |
| 1 | VAV boxes and controls | 20 | in recording |   | A |   | in recording | 20 | Lighting, north wing | 2 |   |   |
| 3 | VAV boxes and controls |   |   |   | B |   |   |   | Lighting, north wing | 4 |   |   |
| 5 | VAV boxes and controls |   |   |   | C |   |   |   | Lighting, north wing | 6 |   |   |
| 7 | Receptacles, offices 130 to 134 | 20 | in recording |   | A |   | in recording | 20 | Break room refrigerator | 8 |   |   |
| 9 | Receptacles, offices 135 to 137 | 20 | in recording |   | B |   | in recording | 30 | Water heater WH-2 | 10 |   |   |
| 11 | Break room counter | 20 | in recording |   | C |   |   |   | Water heater WH-2 | 12 |   |   |
| 13 | Copy room | 20 | in recording |   | A |   | in recording | 20 | Donor scheduling, receptacles | 14 |   |   |
| 15 | Conference room AV | 20 | in recording |   | B |   | in recording | 20 | Ice maker | 16 |   |   |
| 17 | Donor scheduling, receptacles | 20 | in recording |   | C |   | in recording | 20 | Vending | 18 |   |   |
| 19 | XI-1  X-ray irradiator RD-3400 | 40 | 3602.67 | 3602.67 | A | 2496 | 2496 | 30 | CF-03  Floor centrifuge RC-12 Plus | 20 | 30 | 26 |
| 21 | XI-1 |   | 3602.67 | 3602.67 | B | 2496 | 2496 |   | CF-03 | 22 | 30 | 26 |
| 23 | XI-1 |   | 3602.67 | 3602.67 | C | 2496 | 2496 | 30 | CF-05  Floor centrifuge RC-12 Plus | 24 | 30 | 28 |
| 25 | XI-1CH  Chiller for irradiator RD-CH9 | 20 | 936 | 1170 | A | 2496 | 2496 |   | CF-05 | 26 | 29 | 28 |
| 27 | XI-1CH |   | 936 | 1170 | B | 2496 | 2496 | 30 | CF-04  Floor centrifuge RC-12 Plus | 28 | 29 | 27 |
| 29 | WB-1  Plasma thawer TH-8 | 20 | 1380 | 1380 | C | 2496 | 2496 |   | CF-04 | 30 | 34 | 27 |
| 31 | WB-2  Plasma thawer TH-8 | 20 | 1380 | 1380 | A | 0 | 0 |   | Space | 32 | 35 | 0 |
| 33 | LP-1  Laser printer, department | 20 | 960 | 960 | B | 0 | 0 |   | Space | 34 | 37 | 0 |
| 35 | BSC-1  Biosafety cabinet C2-4 | 20 | 1152 | 1440 | C | 0 | 0 |   | Space | 36 | 36 | 0 |
| 37 | Space |   | 0 | 0 | A | 0 | 0 |   | Space | 38 | 0 | 0 |
| 39 | Space |   | 0 | 0 | B | 0 | 0 |   | Space | 40 | 0 | 0 |
| 41 | Space |   | 0 | 0 | C | 0 | 0 |   | Space | 42 | 0 | 0 |
| Load by phase |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Phase A | Phase B |   | Phase C | Highest | Limit | Result |   |   |   |
| Recorded maximum, 15 min average, A |   |   | 82.9 | 89.3 |   | 80.3 | 89.3 |   |   |   |   |   |
| Existing load at 125 percent, A |   |   | 103.625 | 111.625 |   | 100.375 | 111.625 |   |   |   |   |   |
| New connected VA |   |   | 10910.7 | 10490.7 |   | 11126.7 | 11126.7 |   |   |   |   |   |
| New calculated VA, continuous at 125 percent |   |   | 11144.7 | 10724.7 |   | 11414.7 | 11414.7 |   |   |   |   |   |
| New load, A |   |   | 92.8722 | 89.3722 |   | 95.1222 | 95.1222 |   |   |   |   |   |
| CALCULATED AMPS ON MAIN |   |   | 196.497 | 200.997 |   | 195.497 | 200.997 | 225 | OK, 24.0 A spare |   |   |   |
| Same, new load added as phasors (check) |   |   | 196.343 | 201.136 |   | 194.96 | 201.136 | 225 | OK, 23.9 A spare |   |   |   |
| Each phase uses its own highest 15 minute average, even where the three did not occur together. The recording is 31 days long with no gap (2,976 intervals), which meets the 30 day minimum. The panel lists no cooling equipment, so no summer load is added. The NP-4 feeder size is not in the file; see … |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: G-1 running**

| Generator G-1: running load |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Compared with the standby rating, as the Tri-Rivers basis letter directs. No 125 percent on new load. |   |   |   |   |   |   |   |
| Line | kW | kvar | kVA | Phase A, A | Phase B, A | Phase C, A | Basis |
| 1. Recorded maximum demand on EDP | 77.4 | 37.0254 | 85.8 | 254.7 | 239.3 | 231.3 | Highest 15 min average, 6 Feb 2026, 14:45. kW, kVA and amps peak in the same interval |
| 2. Line 1 at 125 percent | 96.75 | 46.2817 | 107.25 | 318.375 | 299.125 | 289.125 | NEC 220.87(2) |
| 3. Add CU-5, cooling season, full plate load | 8.3654 | 4.9637 | 9.7272 | 27 | 27 | 27 | Disconnect open since 3 Nov 2025, so it is not in the recording. Outage may come at any time of year |
| 4. Add all EP-3 load, full plate load, no diversity | 57.4226 | 27.7134 | 63.7604 | 177.444 | 177.032 | 182.137 | After an outage the freezers run 5 to 9 h without cycling (manuals), so no diversity is taken |
| 5. Less equipment already inside line 2 (moves from EP-2) | -20.0519 | -9.5969 | -22.2301 | -59.84 | -69.3733 | -57.1067 | 11 units that are on G-1 today and only change panels. Counted once. Table below |
| CALCULATED RUNNING LOAD ON G-1 | 142.486 | 69.362 | 158.472 | 462.979 | 433.783 | 441.156 | Worst day: cooling season, collection day, UPS recharging, all freezers pulling down |
| Standby rating | 150 |   | 187.5 | 520 | 520 | 520 | Basis letter item 5: up to the standby rating and not above it |
| Result | OK 95% |   | OK 85% | OK 89% | OK 83% | OK 85% | 7.5 kW spare. No other load may be added to G-1 without a new calculation |
| Checks on the result |   |   |   |   |   |   |   |
| Case | kW |   |   |   |   | Result | Meaning |
| A. Recorded maximum without the 25 percent, plus CU-5 and all EP-3 load, relocated units counted twice | 143.188 |   |   |   |   | OK | The true load on the worst day stays below 150 kW even with this double count |
| B. Recorded share of the 11 units taken out before the 25 percent, then all 11 added back at full plate load | 147.598 |   |   |   |   | OK | A harder test of line 5. Uses an estimated share, below. The result stays under 150 kW while that share is 10.0 kW or more |
| C. Line 2 at 125 percent, with relocated units counted twice | 162.538 |   |   |   |   | NO | Not a valid basis: the 11 units are in the recording already. Shown because the result depends on line 5, so the reviewer should confirm that line |
| D. Recommended load plus a third centrifuge (CF-03) | 147.228 |   |   |   |   | OK | G-1 could carry it. EP-3 could not |
| E. Everything on the register, as requested | 173.526 |   |   |   |   | NO | Above the standby rating, which has no overload allowance |
| Equipment values used above |   |   |   |   |   |   |   |
| Item | Value | Unit |   |   |   |   |   |
| Defrost heater at 208 V: 7.2 kW at 240 V | 5408 | VA |   |   |   |   |   |
| Defrost heater current at 208 V, 3 phase | 15.0111 | A |   |   |   |   |   |
| CU-5: compressor 24.4 A plus condenser fan 2.6 A | 27 | A |   |   |   |   |   |
| CU-5 VA | 9727.2 | VA |   |   |   |   |   |
| Fuel for 72 hours |   |   |   |   |   |   |   |
| Item | Value | Unit |   |   |   |   |   |
| Load as a share of standby rating | 0.9499 |   |   |   |   |   |   |
| Fuel use at that load (between 8.0 at 75 percent and 10.9 at 100 percent) | 10.3189 | gal/h |   |   |   |   |   |
| Fuel for 72 h if that load never falls (worksheet QA-118 event) | 742.962 | gal | OK | of 800 usable |   |   | The tank must be nearly full when the outage begins |
| Relocated units already in the recording | kW | kvar | EP-2 ckt | Phase A, A | Phase B, A | Phase C, A | EP-2 phases |
| ULT-05 | 1.9677 | 1.1676 | 13,15 | 9.5333 | 9.5333 | 0 | A and B |
| ULT-06 | 1.9677 | 1.1676 | 17,19 | 9.5333 | 0 | 9.5333 | C and A |
| PF-01 | 1.5384 | 0.9128 | 8,10 | 7.4533 | 7.4533 | 0 | A and B |
| PF-02 | 1.5384 | 0.9128 | 12,14 | 7.4533 | 0 | 7.4533 | C and A |
| PF-03 | 1.5384 | 0.9128 | 16,18 | 0 | 7.4533 | 7.4533 | B and C |
| BR-01 | 0.7018 | 0.4164 | 24 | 0 | 0 | 6.8 | C |
| BR-02 | 0.7018 | 0.4164 | 26 | 6.8 | 0 | 0 | A |
| BR-03 | 0.7018 | 0.4164 | 28 | 0 | 6.8 | 0 | B |
| BR-04 | 0.7018 | 0.4164 | 30 | 0 | 0 | 6.8 | C |
| CF-01 | 4.3472 | 1.4289 | 21,23 | 0 | 19.0667 | 19.0667 | B and C |
| CF-02 | 4.3472 | 1.4289 | 20,22 | 19.0667 | 19.0667 | 0 | A and B |
| Total | 20.0519 | 9.5969 |   | 59.84 | 69.3733 | 57.1067 | From panel schedule EP-2, 18 Feb 2026 |
| Estimated run time of freezers and refrigerators during the recording | 0.6 |   |   |   |   |   | NV-86E manual: 55 to 65 percent at set point. Taken for all cold units |
| Centrifuge current at speed, A | 13 |   |   |   |   |   | Operator manual: 12 to 14 A |
| Estimated share in the recorded maximum, kW | 11.9521 |   |   |   |   |   | Not measured. Used only in check B |

**Sheet: G-1 starting**

| Generator G-1: starting load when power returns |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All EDP load transfers in one block. Start times come from the Restart delays sheet. |   |   |   |   |   |   |   |   |
| Load | Panel | LRA | At volts | Phase | Qty | Starting kVA | Starts at, min | Source and remarks |
| BR-01 to BR-08 | EP-3 | 34 | 115 | 1 | 8 | 31.28 | 0 | Plate 4. No delay available |
| WIC-1 compressor | EP-2 | 82 | 208 | 3 | 1 | 29.5419 | 0 | Panel schedule: starts on restoration |
| CU-2 compressor | EP-1 | 46 | 208 | 1 | 1 | 9.568 | 0 | Runs all year. No delay is recorded, so start at once is assumed |
| P-3 pump | EP-1 | 45 | 208 | 3 | 1 | 16.212 | 0 | Panel schedule: starts on restoration |
| LR-1, LR-2, LR-3 | EP-1 | 20 | 120 | 1 | 3 | 7.2 | 0 | Panel schedule: start on restoration |
| CU-5 compressor | EP-2 | 128 | 208 | 3 | 1 | 46.1141 | 3 | Built-in 3 min delay. Cooling season |
| PF-01 | EP-3 | 44 | 208 | 1 | 1 | 9.152 | 1 |   |
| PF-02 | EP-3 | 44 | 208 | 1 | 1 | 9.152 | 1 |   |
| PF-03 | EP-3 | 44 | 208 | 1 | 1 | 9.152 | 1 |   |
| PF-04 | EP-3 | 44 | 208 | 1 | 1 | 9.152 | 2 |   |
| PF-05 | EP-3 | 44 | 208 | 1 | 1 | 9.152 | 2 |   |
| PF-06 | EP-3 | 44 | 208 | 1 | 1 | 9.152 | 2 |   |
| WIF-1 | EP-3 | 130 | 208 | 3 | 1 | 46.8347 | 4 |   |
| BF-1 | EP-3 | 102 | 208 | 3 | 1 | 36.7472 | 5 |   |
| ULT-01 stage 1 | EP-3 | 46 | 230 | 1 | 1 | 10.58 | 6 | Plate 1, at 230 V |
| ULT-02 stage 1 | EP-3 | 46 | 230 | 1 | 1 | 10.58 | 6 | Plate 1, at 230 V |
| ULT-03 stage 1 | EP-3 | 46 | 230 | 1 | 1 | 10.58 | 7 | Plate 1, at 230 V |
| ULT-04 stage 1 | EP-3 | 46 | 230 | 1 | 1 | 10.58 | 7 | Plate 1, at 230 V |
| ULT-05 | EP-3 | 52 | 208 | 1 | 1 | 10.816 | 8 |   |
| ULT-06 | EP-3 | 52 | 208 | 1 | 1 | 10.816 | 8 |   |
| ULT-01 stage 2 | EP-3 | 46 | 230 | 1 | 1 | 10.58 | 14 | Manual gives less than stage 1; stage 1 value used |
| ULT-02 stage 2 | EP-3 | 46 | 230 | 1 | 1 | 10.58 | 14 | Manual gives less than stage 1; stage 1 value used |
| ULT-03 stage 2 | EP-3 | 46 | 230 | 1 | 1 | 10.58 | 15 | Manual gives less than stage 1; stage 1 value used |
| ULT-04 stage 2 | EP-3 | 46 | 230 | 1 | 1 | 10.58 | 15 | Manual gives less than stage 1; stage 1 value used |
| Starting step by step |   |   |   |   |   |   |   |   |
| Minute after power returns |   |   |   |   |   | Starting kVA | Voltage dip | Result |
| 0 |   |   |   |   |   | 93.8019 | 0.0782 | OK |
| 1 |   |   |   |   |   | 27.456 | 0.0229 | OK |
| 2 |   |   |   |   |   | 27.456 | 0.0229 | OK |
| 3 |   |   |   |   |   | 46.1141 | 0.0384 | OK |
| 4 |   |   |   |   |   | 46.8347 | 0.039 | OK |
| 5 |   |   |   |   |   | 36.7472 | 0.0306 | OK |
| 6 |   |   |   |   |   | 21.16 | 0.0176 | OK |
| 7 |   |   |   |   |   | 21.16 | 0.0176 | OK |
| 8 |   |   |   |   |   | 21.632 | 0.018 | OK |
| 9 |   |   |   |   |   | 0 | 0 |   |
| 10 |   |   |   |   |   | 0 | 0 |   |
| 11 |   |   |   |   |   | 0 | 0 |   |
| 12 |   |   |   |   |   | 0 | 0 |   |
| 13 |   |   |   |   |   | 0 | 0 |   |
| 14 |   |   |   |   |   | 21.16 | 0.0176 | OK |
| 15 |   |   |   |   |   | 21.16 | 0.0176 | OK |
| 16 |   |   |   |   |   | 0 | 0 |   |
| 17 |   |   |   |   |   | 0 | 0 |   |
| 18 |   |   |   |   |   | 0 | 0 |   |
| 19 |   |   |   |   |   | 0 | 0 |   |
| 20 |   |   |   |   |   | 0 | 0 |   |
| 21 |   |   |   |   |   | 0 | 0 |   |
| 22 |   |   |   |   |   | 0 | 0 |   |
| 23 |   |   |   |   |   | 0 | 0 |   |
| 24 |   |   |   |   |   | 0 | 0 |   |
| 25 |   |   |   |   |   | 0 | 0 |   |
| 26 |   |   |   |   |   | 0 | 0 |   |
| 27 |   |   |   |   |   | 0 | 0 |   |
| 28 |   |   |   |   |   | 0 | 0 |   |
| Sum of steps less sum of loads (must be 0) |   |   |   |   |   | 0 |   |   |
| Results |   |   |   |   |   |   |   |   |

… (6 more rows in the original file)

**Sheet: UPS-1**

| UPS-1: load, input and battery modules |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Corvale CP10-208, data sheet rev 7. |   |   |   |   |   |   |   |   |
| Load on UPS-1 | Qty | W each | V x A each | Total W | VA on L1 | VA on L2 | Keep on UPS? | Remarks |
| Platelet incubators PI-01 to PI-04 | 4 | 940 | 1032 | 3760 | 2064 | 2064 | Y | Worksheet QA-118: no planned interruption |
| BECS workstations WS-1 to WS-8 | 8 | 215 | 228 | 1720 | 912 | 912 | Y |   |
| Label printers LBL-1 to LBL-4 | 4 | 90 | 96 | 360 | 192 | 192 | Y |   |
| Network switch SW-1 | 1 | 180 | 192 | 180 | 192 | 0 | Y |   |
| Environmental monitoring EMS-1 | 1 | 250 | 264 | 250 | 0 | 264 | Y |   |
| Laser printer LP-1 | 1 | 910 | 960 | 0 | 0 | 0 | N | Priority 3. Tolerates 72 h without power. Print in Distribution. To NP-4 |
| Total |   |   |   | 6270 | 3360 | 3432 |   |   |
| Rating |   |   |   | 9000 | 5000 | 5000 |   |   |
| Result |   |   |   | OK 70% | OK 67% | OK 69% |   |   |
| Input |   |   |   |   |   |   |   |   |
| Item | Value | Unit |   |   |   |   |   |   |
| Output load | 6270 | W |   |   |   |   |   |   |
| Efficiency, 50 to 100 percent load | 0.92 |   |   |   |   |   |   |   |
| Battery recharge | 900 | W |   |   |   |   |   |   |
| Input power: output / efficiency + recharge | 7715.22 | W |   |   |   |   |   |   |
| Input power factor | 0.99 |   |   |   |   |   |   |   |
| Input VA | 7793.15 | VA |   |   |   |   |   |   |
| Input current at 208 V | 37.4671 | A |   |   |   |   |   |   |
| Branch circuit: 70 A, 2 pole, as the manufacturer recommends. Wire is sized for the 52 A maximum input current. |   |   |   |   |   |   |   |   |
| Battery run time |   |   |   |   |   |   |   |   |
| Output load, W | Internal | 1 EBM | 2 EBM | 3 EBM |   |   |   |   |
| 4500 | 12 | 34 | 58 | 83 |   |   |   |   |
| 5400 | 9.3 | 27 | 46 | 66 |   |   |   |   |
| 6300 | 7.3 | 22 | 38 | 54 |   |   |   |   |
| 7200 | 5.9 | 18 | 32 | 45 |   |   |   |   |
| 8100 | 4.9 | 15.5 | 27 | 39 |   |   |   |   |
| 9000 | 4.1 | 13 | 23 | 33 |   |   |   |   |
| New batteries at the load above, min (straight line) | 7.3667 | 22.1667 | 38.2667 | 54.4 |   |   |   |   |
| Share of capacity left at end of battery life (assumed) | 0.8 |   |   |   |   |   |   |   |
| End of battery life, min | 5.8933 | 17.7333 | 30.6133 | 43.52 |   |   |   |   |
| Needed: technician reaches G-1, min | 20 |   |   |   |   |   |   |   |
| Result | NO | NO | OK | OK |   |   |   |   |
| MODULES TO ORDER (CP10-EBM) | 2 |   |   |   |   |   |   |   |
| One module runs a little over 20 minutes when new and falls below 20 minutes as it ages. Two modules hold 20 minutes to the end of battery life. With LP-1 left on, two modules would still be needed and one module would be short even when new. |   |   |   |   |   |   |   |   |

**Sheet: ULT boost**

| ULT-01 to ULT-04: supply voltage and boost transformers |   |   |   |
|---|---|---|---|
| Norvane NV-86E needs 207 to 253 V at the inlet with both compressors running. |   |   |   |
| Item | Without boost | With boost | Remarks |
| Boost ratio: 240 V primary, 24 V secondary, connected to add | 1 | 1.1 | Standard 120x240 to 12/24 V transformer, connected as an autotransformer, 208 V in |
| Voltage at nominal 208 V, no wiring drop | 208 | 228.8 |   |
| Highest recorded EDP voltage | 208.5 | 229.35 | Taken with no wiring drop |
| Lowest recorded EDP voltage, any pair | 203.7 | 224.07 |   |
| Feeder drop, V, before boost | 4.1257 | 4.1257 | EP-3 sheet |
| Largest branch drop, V, before boost (ULT-04) | 4.1297 | 4.1297 | Wire check sheet |
| Lowest voltage at the freezer inlet | 195.445 | 214.989 | Lowest recorded, less both drops |
| Lower limit, 230 V less 10 percent | 207 | 207 | Plate 1 and manual section 3.2 |
| Upper limit, 230 V plus 10 percent | 253 | 253 |   |
| Result | NO, below 207 V | OK | The freezer has no internal tap |
| Transformer size and overcurrent protection |   |   |   |
| Item | Value | Unit | Remarks |
| Transformer rating | 500 | VA | One per freezer |
| Output current rating, 24 V winding | 20.8333 | A |   |
| Freezer rated current | 9.8 | A | Plate 1 |
| Input current rating (output VA / 208) | 22.9167 | A |   |
| Largest breaker, 125 percent of input rating | 28.6458 | A | NEC 450.4(A) |
| Circuit breaker used | 20 | A | Plate 1: fuse 20 A maximum |
| Result | OK |   | A 0.25 kVA unit would not suit a 20 A breaker |
| These freezers now run at the Poplar Annex on 120/240 V single phase, so the problem has not appeared before. ULT-05 and ULT-06 are rated 208 to 230 V and need no transformer. |   |   |   |

**Sheet: Centrifuges**

| Centrifuges needed on emergency power |   |   |
|---|---|---|
| From worksheet QA-118, section 3. |   |   |
| Item | Value | Basis |
| Units on the largest collection day | 216 | 18 October 2025, each spun once |
| Units spun a second time | 72 | For platelets |
| Units per run | 12 | Both models |
| Runs needed | 24 | First and second spins counted separately |
| Minutes per run, loading to loading | 35 |   |
| Shift, h | 8 | All runs must finish inside the shift |
| Complete runs per centrifuge in one shift | 13 |   |
| CENTRIFUGES NEEDED | 2 |   |
| Hours with that number | 7 |   |
| Centrifuges on EP-3 | 2 | CF-01 and CF-02: 22 A each, against 24 A for CF-03 to 05. They are on emergency power today, and move in Phase 1 |
| Result | OK |   |
| If one of the two fails during an outage, the other cannot finish the largest day inside the shift. CF-03 to CF-05 run only on normal power. On normal power all five are available, as now. |   |   |

**Sheet: Loads**

| Load on each branch circuit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = input from the plate, manual or drawing, or a choice. To move a circuit, change Panel and First pole here; every sheet follows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | Serves | Plate | Phase | Plate A | Amps used | PF | VA | kW | Contin-uous | How it is used | Panel | First pole | Poles | Factor | Calculated VA |
| ULT-01 | Ultra-low freezer NV-86E, boost T-1 | 1 | 1 | 9.8 | 10.78 | 0.86 | 2242.24 | 1.9283 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 13 | 2 | 1.25 | 2802.8 |
| ULT-02 | Ultra-low freezer NV-86E, boost T-2 | 1 | 1 | 9.8 | 10.78 | 0.86 | 2242.24 | 1.9283 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 21 | 2 | 1.25 | 2802.8 |
| ULT-03 | Ultra-low freezer NV-86E, boost T-3 | 1 | 1 | 9.8 | 10.78 | 0.86 | 2242.24 | 1.9283 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 33 | 2 | 1.25 | 2802.8 |
| ULT-04 | Ultra-low freezer NV-86E, boost T-4 | 1 | 1 | 9.8 | 10.78 | 0.86 | 2242.24 | 1.9283 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 10 | 2 | 1.25 | 2802.8 |
| ULT-05 | Ultra-low freezer UF-780 | 2 | 1 | 11 | 11 | 0.86 | 2288 | 1.9677 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 17 | 2 | 1.25 | 2860 |
| ULT-06 | Ultra-low freezer UF-780 | 2 | 1 | 11 | 11 | 0.86 | 2288 | 1.9677 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 25 | 2 | 1.25 | 2860 |
| PF-01 | Plasma freezer HP-49 | 3 | 1 | 8.6 | 8.6 | 0.86 | 1788.8 | 1.5384 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 2 | 2 | 1.25 | 2236 |
| PF-02 | Plasma freezer HP-49 | 3 | 1 | 8.6 | 8.6 | 0.86 | 1788.8 | 1.5384 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 6 | 2 | 1.25 | 2236 |
| PF-03 | Plasma freezer HP-49 | 3 | 1 | 8.6 | 8.6 | 0.86 | 1788.8 | 1.5384 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 14 | 2 | 1.25 | 2236 |
| PF-04 | Plasma freezer HP-49 | 3 | 1 | 8.6 | 8.6 | 0.86 | 1788.8 | 1.5384 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 18 | 2 | 1.25 | 2236 |
| PF-05 | Plasma freezer HP-49 | 3 | 1 | 8.6 | 8.6 | 0.86 | 1788.8 | 1.5384 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 22 | 2 | 1.25 | 2236 |
| PF-06 | Plasma freezer HP-49 | 3 | 1 | 8.6 | 8.6 | 0.86 | 1788.8 | 1.5384 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 29 | 2 | 1.25 | 2236 |
| BR-01 | Blood bank refrigerator HB-56 | 4 | 1 | 6.8 | 6.8 | 0.86 | 816 | 0.7018 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 26 | 1 | 1.25 | 1020 |
| BR-02 | Blood bank refrigerator HB-56 | 4 | 1 | 6.8 | 6.8 | 0.86 | 816 | 0.7018 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 28 | 1 | 1.25 | 1020 |
| BR-03 | Blood bank refrigerator HB-56 | 4 | 1 | 6.8 | 6.8 | 0.86 | 816 | 0.7018 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 30 | 1 | 1.25 | 1020 |
| BR-04 | Blood bank refrigerator HB-56 | 4 | 1 | 6.8 | 6.8 | 0.86 | 816 | 0.7018 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 32 | 1 | 1.25 | 1020 |
| BR-05 | Blood bank refrigerator HB-56 | 4 | 1 | 6.8 | 6.8 | 0.86 | 816 | 0.7018 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 36 | 1 | 1.25 | 1020 |
| BR-06 | Blood bank refrigerator HB-56 | 4 | 1 | 6.8 | 6.8 | 0.86 | 816 | 0.7018 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 38 | 1 | 1.25 | 1020 |
| BR-07 | Blood bank refrigerator HB-56 | 4 | 1 | 6.8 | 6.8 | 0.86 | 816 | 0.7018 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 42 | 1 | 1.25 | 1020 |
| BR-08 | Blood bank refrigerator HB-56 | 4 | 1 | 6.8 | 6.8 | 0.86 | 816 | 0.7018 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 48 | 1 | 1.25 | 1020 |
| WIF-1C | Walk-in freezer condensing unit TCU-30L | 5 | 3 | 21.5 | 21.5 | 0.86 | 7745.73 | 6.6613 | Y | Storage refrigeration; continuous by basis letter | EP-3 | 37 | 3 | 1.25 | 9682.16 |
| WIF-1E | Walk-in freezer evaporator TEV-72 | 6 | 3 | 1.8 | 1.8 | 0.86 | 648.48 | 0.5577 | Y | Heater and condensing unit are interlocked; larger of the two is counted | EP-3 | 43 | 3 | 1.25 | 810.6 |
| BF-1 | Plasma blast freezer TBF-96 | 7 | 3 | 16.5 | 16.5 | 0.86 | 5944.4 | 5.1122 | Y | Cycles run back to back 11:00 to 19:30, over 3 h | EP-3 | 49 | 3 | 1.25 | 7430.5 |
| CF-01 | Floor centrifuge RC-12 | 8 | 1 | 22 | 22 | 0.95 | 4576 | 4.3472 | N | Plate current for 90 s of each run, then 12 to 14 A | EP-3 | 5 | 2 | 1 | 4576 |
| CF-02 | Floor centrifuge RC-12 | 8 | 1 | 22 | 22 | 0.95 | 4576 | 4.3472 | N | Plate current for 90 s of each run, then 12 to 14 A | EP-3 | 9 | 2 | 1 | 4576 |
| CF-03 | Floor centrifuge RC-12 Plus | 9 | 1 | 24 | 24 | 0.95 | 4992 | 4.7424 | N | Plate current for 90 s of each run, then 12 to 14 A | NP-4 | 20 | 2 | 1 | 4992 |
| CF-04 | Floor centrifuge RC-12 Plus | 9 | 1 | 24 | 24 | 0.95 | 4992 | 4.7424 | N | Plate current for 90 s of each run, then 12 to 14 A | NP-4 | 28 | 2 | 1 | 4992 |
| CF-05 | Floor centrifuge RC-12 Plus | 9 | 1 | 24 | 24 | 0.95 | 4992 | 4.7424 | N | Plate current for 90 s of each run, then 12 to 14 A | NP-4 | 24 | 2 | 1 | 4992 |
| XI-1CH | Chiller for irradiator RD-CH9 | 11 | 1 | 9 | 9 | 0.95 | 1872 | 1.7784 | Y | Runs whenever XI-1 is on; may exceed 3 h | NP-4 | 25 | 2 | 1.25 | 2340 |
| XI-1 | X-ray irradiator RD-3400 | 10 | 3 | 30 | 30 | 0.95 | 10808 | 10.2676 | N | Exposures of 5 min 40 s | NP-4 | 19 | 3 | 1 | 10808 |
| UPS-1 | Input to Corvale CP10-208 | DS | 1 | see UPS-1 | 37.4671 | 0.99 | 7793.15 | 7.7152 | Y | Runs at all times; recharge takes 4 to 6 h | EP-3 | 1 | 2 | 1.25 | 9741.44 |
| BENCH-1 | Process bench: CE-1, CE-2, TW-1, TW-2 | 15, 16 | 1 | 9.6 | 9.6 | 0.95 | 1152 | 1.0944 | N | Short cycles for each unit | EP-3 | 34 | 1 | 1 | 1152 |
| BENCH-2 | Process bench: CE-3, CE-4, TW-3, TW-4 | 15, 16 | 1 | 9.6 | 9.6 | 0.95 | 1152 | 1.0944 | N | Short cycles for each unit | EP-3 | 54 | 1 | 1 | 1152 |
| WB-1 | Plasma thawer TH-8 | 13 | 1 | 11.5 | 11.5 | 1 | 1380 | 1.38 | N | Heater cycles; used for single orders | NP-4 | 29 | 1 | 1 | 1380 |
| WB-2 | Plasma thawer TH-8 | 13 | 1 | 11.5 | 11.5 | 1 | 1380 | 1.38 | N | Heater cycles; used for single orders | NP-4 | 31 | 1 | 1 | 1380 |
| BSC-1 | Biosafety cabinet C2-4 | 14 | 1 | 9.6 | 9.6 | 0.95 | 1152 | 1.0944 | Y | Fan may run more than 3 h | NP-4 | 35 | 1 | 1.25 | 1440 |
| LP-1 | Laser printer, department | 18 | 1 | 8 | 8 | 0.95 | 960 | 0.912 | N | Fuser on only while printing | NP-4 | 33 | 1 | 1 | 960 |
| Total |   |   |   |   |   |   | 96921.5 | 88.4622 |   |   |   |   |   |   | 110912 |
| Amps used: ULT-01 to 04 are plate amps times the boost ratio, because the circuit on the 208 V side carries the larger current. WIF-1E: the panel carries the 1.8 A fans with the condensing unit, or the heater alone, never both. Design A for wire: UPS-1 uses its maximum input current; WIF-1E uses … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Wire check**

| Conductor, breaker and voltage drop checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NEC 110.14(C), 210.19, 210.20, 240.4, 310.15, 310.16 and Article 440. The last columns test the preliminary sizes on E-201. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | Home run | Poles | Wire AWG | Breaker A | Design A | Contin-uous | Min. 75 C amps | 75 C table A | Conduc-tors in conduit | Conduit factor | Ambient factor | Adjusted A | PF for drop | Drop, V | Drop, % |
| ULT-01 | HR-1 | 2 | 10 | 20 | 10.78 | Y | 13.475 | 35 | 8 | 0.7 | 1 | 28 | 0.86 | 3.5791 | 0.0172 |
| ULT-02 | HR-1 | 2 | 10 | 20 | 10.78 | Y | 13.475 | 35 | 8 | 0.7 | 1 | 28 | 0.86 | 3.7627 | 0.0181 |
| ULT-03 | HR-1 | 2 | 10 | 20 | 10.78 | Y | 13.475 | 35 | 8 | 0.7 | 1 | 28 | 0.86 | 3.9462 | 0.019 |
| ULT-04 | HR-1 | 2 | 10 | 20 | 10.78 | Y | 13.475 | 35 | 8 | 0.7 | 1 | 28 | 0.86 | 4.1297 | 0.0199 |
| ULT-05 | HR-2 | 2 | 10 | 20 | 11 | Y | 13.75 | 35 | 16 | 0.5 | 1 | 20 | 0.86 | 2.7625 | 0.0133 |
| ULT-06 | HR-2 | 2 | 10 | 20 | 11 | Y | 13.75 | 35 | 16 | 0.5 | 1 | 20 | 0.86 | 2.9498 | 0.0142 |
| PF-01 | HR-2 | 2 | 10 | 20 | 8.6 | Y | 10.75 | 35 | 16 | 0.5 | 1 | 20 | 0.86 | 2.4526 | 0.0118 |
| PF-02 | HR-2 | 2 | 10 | 20 | 8.6 | Y | 10.75 | 35 | 16 | 0.5 | 1 | 20 | 0.86 | 2.5625 | 0.0123 |
| PF-03 | HR-2 | 2 | 10 | 20 | 8.6 | Y | 10.75 | 35 | 16 | 0.5 | 1 | 20 | 0.86 | 2.6723 | 0.0128 |
| PF-04 | HR-2 | 2 | 10 | 20 | 8.6 | Y | 10.75 | 35 | 16 | 0.5 | 1 | 20 | 0.86 | 2.7821 | 0.0134 |
| PF-05 | HR-2 | 2 | 10 | 20 | 8.6 | Y | 10.75 | 35 | 16 | 0.5 | 1 | 20 | 0.86 | 2.8919 | 0.0139 |
| PF-06 | HR-2 | 2 | 10 | 20 | 8.6 | Y | 10.75 | 35 | 16 | 0.5 | 1 | 20 | 0.86 | 3.0018 | 0.0144 |
| BR-01 | HR-3 | 1 | 10 | 20 | 6.8 | Y | 8.5 | 35 | 16 | 0.5 | 1 | 20 | 0.86 | 1.3894 | 0.0116 |
| BR-02 | HR-3 | 1 | 10 | 20 | 6.8 | Y | 8.5 | 35 | 16 | 0.5 | 1 | 20 | 0.86 | 1.5051 | 0.0125 |
| BR-03 | HR-3 | 1 | 10 | 20 | 6.8 | Y | 8.5 | 35 | 16 | 0.5 | 1 | 20 | 0.86 | 1.6209 | 0.0135 |
| BR-04 | HR-3 | 1 | 10 | 20 | 6.8 | Y | 8.5 | 35 | 16 | 0.5 | 1 | 20 | 0.86 | 1.7367 | 0.0145 |
| BR-05 | HR-3 | 1 | 10 | 20 | 6.8 | Y | 8.5 | 35 | 16 | 0.5 | 1 | 20 | 0.86 | 1.8525 | 0.0154 |
| BR-06 | HR-3 | 1 | 10 | 20 | 6.8 | Y | 8.5 | 35 | 16 | 0.5 | 1 | 20 | 0.86 | 1.9682 | 0.0164 |
| BR-07 | HR-3 | 1 | 10 | 20 | 6.8 | Y | 8.5 | 35 | 16 | 0.5 | 1 | 20 | 0.86 | 2.084 | 0.0174 |
| BR-08 | HR-3 | 1 | 10 | 20 | 6.8 | Y | 8.5 | 35 | 16 | 0.5 | 1 | 20 | 0.86 | 2.1998 | 0.0183 |
| WIF-1C | HR-4 | 3 | 8 | 45 | 21.5 | Y | 26.875 | 50 | 3 | 1 | 0.87 | 47.85 | 0.86 | 4.9809 | 0.0239 |
| WIF-1E | HR-5 | 3 | 10 | 20 | 15.0111 | Y | 18.7639 | 35 | 3 | 1 | 1 | 40 | 1 | 3.9936 | 0.0192 |
| BF-1 | HR-6 | 3 | 10 | 30 | 16.5 | Y | 20.625 | 35 | 3 | 1 | 1 | 40 | 0.86 | 2.7979 | 0.0135 |
| CF-01 | HR-7 | 2 | 10 | 30 | 22 | N | 22 | 35 | 6 | 0.8 | 1 | 32 | 0.95 | 3.2656 | 0.0157 |
| CF-02 | HR-7 | 2 | 10 | 30 | 22 | N | 22 | 35 | 6 | 0.8 | 1 | 32 | 0.95 | 3.5718 | 0.0172 |
| CF-03 | HR-7 | 2 | 10 | 30 | 24 | N | 24 | 35 | 6 | 0.8 | 1 | 32 | 0.95 | 4.2305 | 0.0203 |
| CF-04 | HR-8 | 2 | 10 | 30 | 24 | N | 24 | 35 | 6 | 0.8 | 1 | 32 | 0.95 | 4.5645 | 0.0219 |
| CF-05 | HR-8 | 2 | 10 | 30 | 24 | N | 24 | 35 | 6 | 0.8 | 1 | 32 | 0.95 | 4.8985 | 0.0236 |
| XI-1CH | HR-8 | 2 | 12 | 20 | 9 | Y | 11.25 | 25 | 6 | 0.8 | 1 | 24 | 0.95 | 3.8732 | 0.0186 |
| XI-1 | HR-9 | 3 | 8 | 40 | 30 | N | 30 | 50 | 3 | 1 | 1 | 55 | 0.95 | 4.3514 | 0.0209 |
| UPS-1 | HR-10 | 2 | 4 | 70 | 52 | Y | 65 | 85 | 2 | 1 | 1 | 95 | 0.99 | 1.1807 | 0.0057 |
| BENCH-1 | HR-11 | 1 | 10 | 20 | 9.6 | N | 9.6 | 35 | 12 | 0.5 | 1 | 20 | 0.95 | 1.2914 | 0.0108 |
| BENCH-2 | HR-11 | 1 | 10 | 20 | 9.6 | N | 9.6 | 35 | 12 | 0.5 | 1 | 20 | 0.95 | 1.5586 | 0.013 |
| WB-1 | HR-11 | 1 | 10 | 20 | 11.5 | N | 11.5 | 35 | 12 | 0.5 | 1 | 20 | 1 | 1.8216 | 0.0152 |
| WB-2 | HR-11 | 1 | 10 | 20 | 11.5 | N | 11.5 | 35 | 12 | 0.5 | 1 | 20 | 1 | 1.9872 | 0.0166 |
| BSC-1 | HR-11 | 1 | 10 | 20 | 9.6 | Y | 12 | 35 | 12 | 0.5 | 1 | 20 | 0.95 | 1.7367 | 0.0145 |
| LP-1 | HR-11 | 1 | 10 | 20 | 8 | N | 8 | 35 | 12 | 0.5 | 1 | 20 | 0.95 | 1.3731 | 0.0114 |
| Ampacity: the 75 C table value covers continuous load at 125 percent or the marked MCA, and the adjusted 90 C value covers the load. Breaker: not above the 75 C value, the adjusted value or 240.4(D). WIF-1C and BF-1 are refrigeration equipment under Article 440, where the plate MCA and MOCP govern … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

… (6 more sheets in the original file: Phases, Inputs, Register map, Assumptions, EDP data, NP-4 data)
