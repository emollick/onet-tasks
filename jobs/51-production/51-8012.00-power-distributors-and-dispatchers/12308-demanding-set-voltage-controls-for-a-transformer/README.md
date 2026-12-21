# Set voltage controls for a transformer outage

[All jobs](../../../README.md) › [Production](../../README.md) › [Power Distributors and Dispatchers](../README.md) › demanding assignment for O\*NET task 12308

> **O\*NET task:** Calculate load estimates or equipment requirements to determine required control settings.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Estimate an industrial power system's load during a transformer outage and decide the voltage control, capacitor and alarm settings that will carry it. |
|:---|:---|
| Employer (invented) | Duck Creek Industrial Power, LLC, Toledo, OH |
| To hand over | Completed settings order (Word), supporting Excel workbook, and memo of up to two pages (Word) |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **30 minutes**, so 98.1% of a person's time is saved (three judges: 25 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Notes of Operations Meeting**
>
> **Duck Creek Industrial Power, LLC**  
> Tuesday, 21 July 2026, 10:00, Front Street office, Toledo  
> **Present:** Marilyn Hicks, Heather Wallace, Matthew Murphy, Mark Hoffman, Jennifer Mendez. Bradley Tidwell by telephone.  
> **Notes by:** Heather Wallace
>
> **1. T-W overhaul.** The West Station transformer is released to the contractor from Monday 3 August to Friday 14 August. The whole system will be carried by T-E, with the West side fed back through TS-7. Mr. Tidwell's switching order is complete and is not reopened.
>
> **2. Settings during the outage.** Ms. Hicks noted that the controls in the field are set for the normal arrangement. One set of settings will be entered by Mr. Hoffman for the period and then left alone.
>
> **3. Interruptible customers.** Mr. Arnold has asked whether he will be called. Ms. Hicks wishes to give him a definite answer, with the reason for it.
>
> **Action item: Mr. Murphy, due Friday 24 July, 12:00**
>
> Please estimate the load the system must carry during the outage, and determine the control settings required for it: the T-E load tap changer, regulator VR-2, the switched capacitor banks, and the SCADA load alarms. Please also determine what use, if any, is to be made of interruptible load.
>
> Please hand over:
>
> 1. **Settings order** on form SO-4, completed and ready for signature (Word, .docx). Mr. Hoffman will work from it at the equipment, so it should stand on its own.
> 2. **Supporting workbook** (Excel, .xlsx) with the load estimate and the voltage and loading results behind the settings, laid out so that Mr. Tidwell can follow and check them.
> 3. **Memorandum to Ms. Hicks** (Word, .docx, no more than two pages) giving the expected loading, the settings and why they were chosen, the alternatives rejected, the answer for Mr. Arnold, and what would cause the plan to be changed during the outage.
>
> Operating Standard OS-12 applies. The drawing, system data, hourly records, log, equipment data and correspondence are in the folder.
>
> **Next meeting:** Monday 27 July, 09:00. The order will be signed there.
>
> *H. Wallace, Operations Supervisor*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_One-line\_DCIP-E-101\_RevF.pdf](inputs/01_One-line_DCIP-E-101_RevF.pdf) · PDF, 49 KB
- [02\_System\_Data\_Book\_2026-07.xlsx](inputs/02_System_Data_Book_2026-07.xlsx) · Excel workbook, 12 KB
- [03\_SCADA\_hourly\_2025-2026.csv](inputs/03_SCADA_hourly_2025-2026.csv) · CSV table, 259 KB
- [04\_Operating\_Log\_extract.xlsx](inputs/04_Operating_Log_extract.xlsx) · Excel workbook, 7 KB
- [05\_Equipment\_Data\_and\_As-Found\_Settings.pdf](inputs/05_Equipment_Data_and_As-Found_Settings.pdf) · PDF, 7 KB
- [06\_KVR-7\_Control\_Manual\_extract.pdf](inputs/06_KVR-7_Control_Manual_extract.pdf) · PDF, 4 KB
- [07\_Operating\_Standard\_OS-12.docx](inputs/07_Operating_Standard_OS-12.docx) · Word document, 37 KB
- [08\_T-W\_overhaul\_dates.eml](inputs/08_T-W_overhaul_dates.eml) · email, 1 KB
- [09\_Rider\_IS\_Interruptible\_Service.docx](inputs/09_Rider_IS_Interruptible_Service.docx) · Word document, 37 KB
- [10\_Truck\_charging\_yard\_service.eml](inputs/10_Truck_charging_yard_service.eml) · email, 1 KB
- [11\_Customer\_notes\_for\_August.eml](inputs/11_Customer_notes_for_August.eml) · email, 2 KB
- [12\_Form\_SO-4\_Settings\_Order\_blank.docx](inputs/12_Form_SO-4_Settings_Order_blank.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_to\_M\_Hicks\_T-W\_Outage.docx](output/Memo_to_M_Hicks_T-W_Outage.docx) · Word document, 124 KB
- [SO4-26-011\_Settings\_Order.docx](output/SO4-26-011_Settings_Order.docx) · Word document, 40 KB
- [Workbook\_T-W\_Outage\_Load\_and\_Voltage.xlsx](output/Workbook_T-W_Outage_Load_and_Voltage.xlsx) · Excel workbook, 917 KB

Memo\_to\_M\_Hicks\_T-W\_Outage.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_M_Hicks_T-W_Outage.docx, page 1" width="300"></a>

SO4-26-011\_Settings\_Order.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SO4-26-011_Settings_Order.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> I've prepared the settings order on Form SO-4, the supporting workbook and the two-page memorandum to Ms. Hicks. T-E can carry the whole system at 97 F with no solar, and one set of settings keeps every service inside Range A. Mr. Arnold does not need to be called.
>
> | | Heaviest (weekday from 10 Aug, 15:00, 97 F, no solar) | Limit | Alarm set to |
> |---|---|---|---|
> | T-E | 12.3 MVA | 14.0 MVA | 13.0 MVA |
> | 52-E2 | 427 A | 480 A relay pickup | 450 A |
> | VR-2 | 327 A | 350 A | 340 A |
>
> **Settings**
> - **T-E:** 121.0 V, R 6, X 2, 30 s.
> - **VR-2:** Locked Reverse, 120.0 V, R 3, X 2, 45 s, limit switches at 8 steps each way. Bi-directional mode was rejected because Sunday solar reverses the flow and would run VR-2 to its limit.
> - **C-W2:** latched closed by hand.
> - **C-E2:** unchanged.
>
> The voltage margins are thin at the worst hour: 0.3 V at Hensler (low) and 0.2 V at Lakefront (high). On an ordinary weekday they are over a volt. I checked the workbook against a separate load flow and the two agree.
>
> **To settle before Monday's signing**
> 1. **Mr. Tidwell, VR-2 rating:** the 350 A rests on the IEEE C57.15 figure of 160% at ±5% range. The KVR-7 manual points to that standard, but it is not in the folder and I quoted it from memory.
> 2. **Mr. Tidwell, 52-E2:** after a trip, the returning load may exceed the 480 A pickup. He should confirm that it is to be restored in parts.
> 3. **Mr. Tidwell, switching order:** I had only the end state of SO-26-031. The SO-4 work steps are tied to its start and finish and should be checked against his sequence.
> 4. **Ms. Mendez:** if the solar plant trips on a hot afternoon, Buckeye will see a dip of about 4 V for around a minute. Their heaters may trip, so they should be told.
>
> **My assumptions**
> - The heaviest case takes no solar, because the plant can trip.
> - Mr. Arnold gave no figure for his full blast cells. There is room for about 300 kW above his usual load at the worst hour.
> - I entered M. Murphy as preparer, from the action item, and dated the order and memorandum 24 July 2026. Change either if wrong. Signatures are left blank.
>
> Files are in output/:
> - SO4-26-011_Settings_Order.docx
> - Workbook_T-W_Outage_Load_and_Voltage.xlsx
> - Memo_to_M_Hicks_T-W_Outage.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The settings, loads and no-call answer hold up and are well explained. But following the return steps on a Friday evening could give Buckeye low voltage, and the customer promise goes further than what was tested.
  - In the settings order, make the return to normal wait for light load, or set a load limit, before the West voltage regulator is parked at neutral. (15 minutes)
  - Reword the reply to Mr. Arnold so it promises only the load tested, his usual plus about 300 kW, or first ask him for his full freezer load. (10 minutes)
- **30 minutes** (counts). The loads, settings and no-call decision are sound and well supported. But following the return steps at the planned hour would give Buckeye low voltage, and the customer promise goes further than what was tested. Both are short wording fixes.
  - In the settings order, add a time or load limit before the West voltage regulator is set to neutral for the return to normal, so Buckeye's voltage stays above minimum. (20 minutes)
  - Reword the promise to Mr. Arnold so it covers only his usual load plus about 300 kW, or get his full blast-cell load and check it fits. (10 minutes)
- **35 minutes**. The load estimate, settings and no-call decision hold up. But the technician's return steps could leave a voltage-sensitive customer below the minimum, and the wording for Mr. Arnold promises more than was tested. Both are short text fixes.
  - Rewrite the return-to-normal steps so the West voltage regulator is parked at neutral only at light load, not at 18:00 Friday, when Buckeye's voltage would fall too low. (20 minutes)
  - Change the promise to Mr. Arnold: ask him for his full freezer load, or limit the wording to his usual load plus about 300 kW. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. For the return to normal, planned for Friday 18:00, the order parks the West side's voltage regulator at neutral with no time or load limit. Buckeye would get about 115 to 116 V against a 117 V minimum. It should wait for light load, as step 12 warns. *(reasoning or advice)*
2. The wording for Mr. Arnold promises the equipment will carry his "full load" on the hottest day. Only his usual load was tested, with room for about 300 kW more. He should be asked for his blast-cell load, or the promise limited. *(reasoning or advice)*

Slips that would do no harm:

1. The order's 05:00 readings, the first Mr. Hoffman will check after switching, have no matching case in the workbook, so Mr. Tidwell cannot trace them. The figures themselves are about right. *(missing)*
2. The workbook says the 126.0 V limit on raising the East transformer's voltage lies outside the working range. At the heaviest load the working range reaches about 126.3 V, so the limit is inside it. This has no practical effect. *(fact or figure)*
3. The workbook's settings sheet says the East transformer will carry twice its normal current. Its own loads show about three times, as the memo correctly says. *(fact or figure)*

The verdict: The load estimate, control settings and decision not to call Mr. Arnold are sound and hold up when recalculated. However, the steps for returning to normal could leave Buckeye's voltage too low on a Friday evening, and the promise to Mr. Arnold goes beyond what was tested.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the one workable set of controls, including locked reverse mode and a shortened regulator range, and proves it in a live, traceable workbook. | It finds settings that really work: Locked Reverse, a shortened regulator range for more current, and a hand-closed capacitor, all backed by a traceable workbook. | It finds the right settings, including Locked Reverse and the shortened regulator range, and backs them with a live, traceable load and voltage calculation. |
| What holds it back | The return-to-normal steps leave the West regulator at neutral on a Friday evening with no load limit, so Buckeye's voltage could fall below minimum. | The return-to-normal steps leave the West regulator at neutral on a Friday evening with no load limit, so Buckeye could fall below its minimum voltage. | The return-to-normal step parks the West regulator at neutral on a Friday evening with no load limit, risking low voltage at Buckeye. |
| Why this grade | The settings are right, avoid traps many engineers would fall into, and give Mr. Arnold a firm answer. The return step and the "full load" promise each need a one-line correction before signing; the plan itself stands. | It avoids the traps most would fall into, such as hidden solar load and reversed power flow, and gives usable orders and a clear answer. The return step and the promise to Mr. Arnold need small corrections before signing. | The core settings are right, avoid traps many practitioners would miss, and give Mr. Arnold a reasoned answer. The return step and the "full load" promise need correcting, but each is a one-line fix before Monday's signing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted the hourly records (2026 hours only, solar added back, meter outage and W23 transfer left out): 97 F at 15:00 gives E1 2,505, E2 1,245, W1 gross 4,798, W2 2,157 kW, the same as the workbook
- Wrote a separate load flow for the outage arrangement: heaviest 12.29 MVA, 426.7 A, 326.7 A; lightest 0.34 MVA, 32.7 A, 50.1 A, +845 kW. All match
- Checked Range A margins at all four band-edge combinations: lowest 0.30 V (Hensler), highest 0.18 V (Lakefront). These match and all pass
- Reran the recorded hours from May to July 2026 through the outage arrangement: 10.61 MVA, 361 A and 265 A maximum, 123 hours over 219 A on 23 of 52 days, reverse flow on 13 of 26 weekend and holiday days. All match
- Reran 99, 102 and 103 F, Arnold +300 and +400 kW, loss of each capacitor bank, and a solar trip. All match the memo and the Checks sheet
- Checked the rejected alternatives (T-E as found, VR-2 at neutral, bi-directional at its limit, Arnold called). The figures are right
- Checked Locked Reverse mode, LDC sign, the 160% rating at 5% range, the capacitor sensor logic and time-delay coordination against the manual and equipment data. All right
- Checked as-found and restored settings, dates, Rider IS terms and calls used (4 of 6) against inputs/. All right
- Tested the order of work for the return switching with VR-2 at neutral. The West side falls below Range A on an afternoon or early evening
- Looked at the page images: the memo is two pages, the SO-4 is complete, and nothing overlaps or is unreadable

Inspector 2:

- Rebuilt the load estimate from the SCADA file (2026 weekdays, solar added back, meter outage, TS-7 transfers and holidays left out): 97 F, 15:00 loads by feeder agree with the workbook.
- Wrote a separate load flow from the line data: T-E 12.29 MVA, 52-E2 427 A, VR-2 327 A, Hensler 0.3 V and Lakefront 0.2 V margins all reproduced.
- Lightest case (Sunday, 70 F, 2,250 kW solar): 0.34 MVA and +845 kW through VR-2 reproduced. Reverse flow on 13 of 26 weekend and holiday days confirmed.
- VR-2 mode, the side it regulates, the L/R tap sense and the C-W2 sensor polarity checked against the KVR-7 manual and Equipment Data: Locked Reverse and C-W2 latched closed are right.
- IEEE C57.15 reduced-range ratings (110/120/135/160%) are right. 4/0 section W2-3 carries 311 A against 340 A, and stays under its rating at the 340 A VR-2 alarm.
- Sensitivity claims (102 F, Arnold +300/+400 kW, loss of each capacitor bank, loss of solar) recalculated: all agree.
- Rider IS terms, calls used (4 of 6), notice times, Tri-Rivers and Rios dates and loads, and as-found settings checked against inputs: correct.
- Ran the arrangement with VR-2 at neutral at the planned return time (Friday about 18:00): voltage on W1 falls below Range A.
- Looked at both memo pages and SO-4 pages 1 and 2: readable, the memo is within two pages, and the form is complete.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All voltages are on a 120 V base. LOAD, 97 F weekday at 15:00: W1 gross 4,800 kW, W2 2,160 kW, West total 6,950 kW (fit on 2026 weekdays: 1,292 + 58.4 x daily maximum F). E1 2,500 kW, E2 1,250 kW. Charging yard adds 480 kW at pole W24. Customer 2113 (about 440 kW at W23) and the yard are fed before VR-2, so VR-2 feeds about 6,510 kW of load plus losses. Reactive load is about 0.42 of kW, less 600 kvar at each of three banks. RESULT AT PEAK with recommended settings: T-E 11.7 MW, 3.7 Mvar, 12.3 MVA, 544 A (rating 14.0 MVA); 52-E2 423 to 427 A (conductor 530 A, relay 480 A); VR-2 6.69 MW, 324 A mid-band and 327 A at the bottom of the band; 4/0 line beyond VR-2 about 308 to 312 A (rating 340 A). LIGHTEST, sunny Sunday midday: West gross about 1,600 kW less 2,236 kW solar; VR-2 about 735 kW from West to East, 45 A; T-E about 0.3 MW. RECOMMENDED SETTINGS: T-E bandcenter 121.0, bandwidth 2.0, delay 30 s (45 is fine), R 6, X 3, block raise about 127. VR-2 Locked Reverse, reverse bandcenter 121.5, bandwidth 2.0, delay 60 to 75 s, reverse R 3, X 1, limit switches 8R/8L. In reverse feed, boost toward the West is at the lower (L) positions, so the 8L switch is the one reached at peak. C-W2 MANUAL closed. C-E2 unchanged on VAR. Alarms about T-E 13.3 MVA, 52-E2 450 A, VR-2 340 A. No planned interruption. VOLTAGES at peak, mid-band (bottom of band in brackets): East Bus 125.5 (124.5), E11 125.1, E23 120.0 (119.0), W23 118.5 (117.5), VR-2 output 124.5 (123.4), W21 121.7 (120.6), W13 119.2 (118.1). Sunday mid-band (top of band): East Bus 121.0 (122.0), E23 122.0 (123.0), W21 121.4 (122.4), W13 122.0 (123.0). At 1112 the top of band gives 123.0 x 1.025 - 1 = 125.1 V, inside 126. ALTERNATIVES: (a) As-found T-E settings: 127.6 V bus at peak, 128.6 at top of band, so 1011 is over 126. (b) Flat 124.5 V: 1112 reaches about 128.6 V on Sunday. Flat 122 V: W23 falls to 113.7 V at peak. (c) Limits at 10 steps allow 219 x 1.35 = 296 A. Taking 700 kW off Arnold brings VR-2 to about 287 A, so it works electrically, but 296 A is passed at West gross of about 6,380 kW, or about 87 F, and about 8 hours on a 97 F day with solar lost. Four weekdays in 4 to 15 August 2025 reached 87 F. Calls used in 2026: 4 of 6. Dorr is on E1 and takes nothing off VR-2. (d) Limits at 12 steps allow 263 A, too little even with Arnold off. (e) 8 steps allows 219 x 1.6 = 350 A, not reached until West gross is about 7,400 kW. RESERVE: call Arnold with 90 minutes notice if VR-2 kW plus solar kW is heading above about 7,000 to 7,300 kW, or if C-W2 is lost in hot weather (VR-2 337 A, W23 116.9 V). Any clear trigger of this kind is acceptable. T-W cannot be returned quickly, since the contractor needs five days. ACCEPTABLE VARIATIONS: any T-E and VR-2 numbers that pass the sums in c7 and c8; a margin above the load estimate if stated; results a few tenths of a volt or a few amps different because of method. The formulas in c7 and c8 use the currents above, so a marker need not rerun the load flow.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Solar hides load. The W1 meter is net of a 2,250 kW solar plant (file 03). A professional adds it back for the peak, because cloud can remove it in minutes, and notices that three of the hottest June days have a dead solar meter (file 04).
- Regulator rating depends on tap range. File 05 gives only 219 A at plus or minus 10%. The 110/120/135/160% ratings at 8.75/7.5/6.25/5% range are professional knowledge (IEEE C57.15). The common reply is to interrupt customers. The better one is to give up tap range, then make up the voltage at T-E.
- Back-feed plus weekend solar. Drawing sheet 2, the hourly data and the manual must be put together. Back-feed suggests Bi-directional mode, but on sunny Sundays power flows the other way while the strong source stays in the East. Only Locked Reverse is right.
- C-W2 sensor reads backwards. The drawing and file 05 show the sensor on the West side of the bank. With the feed reversed, VAR control opens the bank at peak. That adds about 10 A to VR-2 and drops voltage at W23 just below 117 V. It must come off VAR control.
- One set of settings for a 12.3 MVA peak and a 1 MVA Sunday. The bus must be near 125.5 V at peak but no more than about 122 V on Sunday, because of +2.5% transformer taps at 1112 and 2102. Only recalculated line drop compensation does both. The as-found values overshoot because T-E current more than doubles.
- Time delay order changes. T-E becomes upstream of VR-2, so it must act first. As-found delays (T-E 60 s, VR-2 45 s) would make the two controls hunt.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | West side design-day load is about 6,950 kW, with solar output added back. | West load (feeders W1 plus W2 plus the solar meter, same hour) on a 97 F weekday is stated between 6,700 and 7,200 kW, before the new truck charging yard. Reached from 2026 weekdays, with the unusable days dealt with: 17 to 19 June (solar meter stuck at zero) and 7 to 9 July (customer 2113 moved to feeder E2). East load is about 3,750 kW (3,600 to 3,900). |
| c2 | 7 | Design flow through regulator VR-2 is about 327 A, and T-E about 12.3 MVA. | VR-2 carries 6.4 to 7.0 MW and 312 to 342 A at the design peak, flowing from East to West. T-E carries 11.9 to 12.9 MVA. The charging yard is counted at 480 kW (not 1,440), and on the East side of VR-2, so it is not in the VR-2 flow. The stamping plant shutdown is not deducted, since it ends 7 August. No credit is taken for solar at the peak. |
| c3 | 7 | Finds that power through VR-2 reverses on sunny weekends during the outage. | The lightest case is a sunny Sunday around 11:00 to 15:00 with solar near 2,200 kW. It shows net flow at VR-2 from West to East of about 500 to 900 kW (expected about 650 to 750 kW, 35 to 50 A). This is carried into the choice of settings. |
| c4 | 12 | Sets VR-2 limit switches at 8R and 8L (plus or minus 5%), giving a 350 A rating. | Limit switches set at 8 and 8. Explains that the 219 A nameplate rating applies at full plus or minus 10% range, and that the industry standard allows 160% at plus or minus 5%, which is about 350 A and covers the roughly 327 A peak. Shows voltage is still acceptable with only 5% (6 V) of boost. |
| c5 | 10 | Sets VR-2 mode to Locked Reverse, and explains why Bi-directional is unsafe. | Mode is Locked Reverse. Gives the reason: the strong source is now always on the L (East) side, but weekend solar turns the power around. Bi-directional mode would then try to regulate the strong side and run to its tap limit, pushing West voltage far out of range (about 128 to 130 V, or about 115 V the other way). |
| c6 | 8 | Takes capacitor C-W2 off VAR control and keeps it closed at heavy load. | C-W2 is set to MANUAL latched closed, or to TIME with the bank closed at least from 09:00 to 20:00 on weekdays. Reason given: its current sensor is on the West Station side, so with the feed reversed it reads backwards (about 1,900 kvar leading at peak) and would open the bank just when it is needed. C-E2 may stay on VAR, because its feed direction is unchanged. |
| c7 | 11 | T-E settings give about 125 to 126.5 V at peak and 122 V or less on Sundays. | Work out bus voltage = bandcenter + (R x 518 + X x 166)/800 at peak, and bandcenter + (R x 15 - X x 40)/800 on a sunny Sunday. Full points if the peak result is 124.9 to 126.5 V and the Sunday result is 122.0 V or less. Example: bandcenter 121.0, R 6, X 3 gives 125.5 and 121.0. Others that pass: 121.5/5/3, 120.5/7/3, 120/8/0. |
| c8 | 7 | VR-2 reverse settings ask for at least 123.3 V at peak and at most 122.4 V on Sundays. | Entered as reverse settings acting on the S side. Work out target = bandcenter + (R x 298 + X x 76)/250 at peak, and bandcenter - (R x 34 + X x 31)/250 on a sunny Sunday. Peak 123.3 to 126.5 V and Sunday 122.4 V or less earns all points. Example: 121.5, R 3, X 1 gives 125.4 and 121.0. Notes that VR-2 sits on its limit at peak, so T-E settings govern West voltage then. |
| c9 | 6 | Voltage is judged against the right limits at the critical customers. | Uses 117 to 126 V (97.5% to 105%) for the two primary metered customers, 1011 and 2014, and 114 to 126 V at secondary services after the 3 V or 1 V allowance. Includes the +2.5% transformer taps at 1112 and 2102. Checks the bottom and top of the band. Results show pole W13 near 118 V and W23 near 117.5 V at the worst case, all within limits. |
| c10 | 5 | T-E time delay is made shorter than VR-2's by at least 15 seconds. | The control nearest the source acts first. In the outage that is T-E, then VR-2. Example: T-E 30 or 45 s and VR-2 60 to 90 s; leaving T-E at 60 s with VR-2 at 75 s or more also passes. Says the as-found or factory values (60 s against 45 s or 30 s) are the wrong way round. |
| c11 | 7 | Tells Mr. Arnold no interruption is planned, with the correct reasons. | No calls are planned because settings alone carry the design peak. Explains why interruption is the poorer plan: a 10-step limit (296 A) is exceeded at about 87 F and above for about 8 hours on the design day if solar drops out. The rider allows 4 hours a call and only 2 calls remain this year. Says Dorr does not help VR-2. Keeps Arnold as a reserve for a defined event. |
| c12 | 5 | Alarms sit between expected load and limits, and the load watch includes solar. | T-E alarm about 12.8 to 13.8 MVA, 52-E2 about 435 to 470 A (expected 427, relay pickup 480), VR-2 about 330 to 348 A. The order or memo also says VR-2 amps alone can mislead: full sun hides about 90 A that returns in minutes if clouds arrive, against a 90 minute call notice. So the watch or call level uses VR-2 kW plus solar kW. |
| c13 | 3 | The order of work keeps VR-2 from being put in Locked Reverse too early. | VR-2 and T-E controls are in MANUAL during the transfer. The limit switches are set before the West load passes through VR-2. Locked Reverse in automatic starts only once T-W is disconnected and the feed is from the East. For restoration, as-found settings are put back in the opposite order, including limits and C-W2. |
| c14 | 4 | A technician could work from the order alone, and an engineer could follow the workbook. | Every blank on form SO-4 is filled with one exact value or mode, and values match in all three files. The workbook shows load estimate, pole-by-pole voltages and device loadings for the heaviest and lightest cases, with working formulas or stated method and inputs. The memo fits two pages and leads with the decision. |

Fatal mistakes:

- VR-2 is ordered to Bi-directional, Co-generation or Locked Forward for the outage, so it can run away or will not support the West side.
- VR-2 is planned above the rating for its range: about 327 A with limit switches at 10 steps or more and no load reduction, or with no mention of the 219 A rating.
- T-E settings put customers outside Range A by more than 2 V at the heaviest or lightest load.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
