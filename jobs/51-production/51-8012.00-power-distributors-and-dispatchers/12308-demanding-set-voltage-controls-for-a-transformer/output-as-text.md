# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_to\_M\_Hicks\_T-W\_Outage.docx

[Open the file](output/Memo_to_M_Hicks_T-W_Outage.docx) · Word document, 124 KB

#### Memorandum

**To:** Marilyn Hicks, General Manager **From:** Matthew Murphy **Date:** 24 July 2026  
**Copies:** H. Wallace, B. Tidwell, M. Hoffman  
**Subject:** Loads and settings for the T-W outage, 3 to 14 August (order SO4-26-011)

The East transformer can carry the whole system, even on a 97 F day with no solar. One set of settings keeps every customer within Range A voltage from the heaviest hour to the lightest. **Mr. Arnold will not be called.** I ask you to sign order SO4-26-011 on Monday.

##### Expected loading

|                                 | **Heaviest** | **Limit**                 | **Ordinary sunny weekday, 83 F** | **Lightest**   |
|---------------------------------|--------------|---------------------------|----------------------------------|----------------|
| Transformer T-E                 | 12.3 MVA     | 14.0 MVA (65 C, all fans) | 8.7 MVA                          | 0.3 MVA        |
| Breaker 52-E2                   | 427 A        | 480 A (relay pickup)      | 284 A                            | 33 A           |
| Regulator VR-2, toward the West | 327 A        | 350 A (as it will be set) | 194 A                            | 50 A, reversed |

The heaviest hour is 15:00 on a 97 F weekday from 10 August, when Tri-Rivers is back at work, with the truck yard at its 480 kW cap. In the first week the highest figure is 11.5 MVA. I have assumed no solar: the plant at Glass City is a single unit that can trip. It also hides about 2 MW of load from our W1 meter at times, and I have added that back. The lightest hour is a cool, bright Sunday, when solar exceeds the West load and power runs back through VR-2 toward the East.

##### Settings, and why

| **Device**          | **Set to (as found)**                                    | **Reason**                                                                                                                                 |
|---------------------|----------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| T-E tap changer     | 121.0 V, R 6, X 2, 30 s (123.0 V, R 6, X 4, 60 s)        | It now carries about three times its usual load. The old settings would put Lakefront up to 2 V over the limit.                            |
| VR-2 control        | Locked Reverse, 120.0 V, R 3, X 2, 45 s (Locked Forward) | It must hold the West side, now its far side, whichever way power flows. It waits 15 s longer than T-E so the two do not chase each other. |
| VR-2 limit switches | 8 steps each way (16)                                    | Shortening its range from ±10% to ±5% raises its rating from 219 A to 350 A. Five per cent is enough for the voltage.                      |
| Capacitor C-W2      | Closed by hand (automatic)                               | Its current sensor is now on the wrong side of the bank and would hold it open just when it is needed.                                     |
| Capacitor C-E2      | No change                                                | Its sensor still sees the supply side.                                                                                                     |
| Alarms              | T-E 13.0 MVA, 52-E2 450 A, VR-2 340 A (11.0, 360, 200)   | Quiet at expected load; they sound before a limit or a relay trip.                                                                         |

Margins are thin at the very worst hour: 0.3 V at Hensler (low) and 0.2 V at Lakefront (high). They are a volt or more on an ordinary weekday. Buckeye asked for steady voltage; its line stays between 117.8 and 121.4 V, against a minimum of 117.

##### Alternatives rejected

• **Leave VR-2 as found, or use one of its idle modes.** It stops regulating. The far West end would be about 6 V below the limit.

• **VR-2 in bi-directional mode.** It looks like the natural choice, but when Sunday solar reverses the flow it tries to regulate the East side, which it cannot move, and runs to its limit. West voltage would reach about 130 V. Power would have reversed on half the weekend and holiday days since May.

• **VR-2 at a ±6.25% range (296 A).** Enough with some solar, not without it.

• **One flat voltage at T-E.** Too low at Hensler when heavy or too high at Millrace when light.

• **Interruptible load in place of the shorter range.** At ±10% we would need 108 A off VR-2. A call on Mr. Arnold gives 39 A, for 4 of the 13 hours, and only two calls are left this year.

##### The answer for Mr. Arnold

(picture)

*Current in VR-2 on a 97 F weekday from 10 August*

The answer is no. VR-2 is the device his load bears on, and it has room for the hottest day without him. OS-12 allows interruptible load in a plan only where settings alone will not serve. Suggested words, to reach him by Monday 27 July as he asked:

> “We will not call you for the transformer work between 3 and 16 August, and you can leave your product where it is. We have set the equipment that feeds the West side to carry your full load on the hottest day we plan for. A call could come only from a failure of equipment or an emergency at our 69 kV supplier, as at any time of the year.”

If a failure did force a call, I recommend no more than one in the period, since he says he can ride through one. He gave no figure for the full blast cells. There is room for about 300 kW above his usual load at the worst hour.

##### What would change the plan

| **If this happens**                                | **Then**                                                                                                                                           |
|----------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| VR-2 alarm (340 A), or a forecast of 100 F or more | Ms. Wallace reviews the day's loading. By calculation the settings hold to 102 F.                                                                  |
| A fan stage fails on T-E                           | Its 14.0 MVA rating no longer applies (10.0 MVA with no fans). Reduce load; Arnold (700 kW) and Dorr (450 kW, 6 hours' notice) come into question. |
| C-W1, C-W2 or C-E2 is lost                         | Repair the same day. On a 97 F day without solar, voltage would be up to 0.5 V low at Hensler or Buckeye.                                          |
| T-E tap changer reaches 16 raise                   | The 69 kV supply is low (below about 68.5 kV). Call the supplier.                                                                                  |
| T-E or line E2 trips                               | T-E: the whole system is out. E2: that line and the whole West side are out. T-W cannot help; until the 12th it needs five days to return.         |
| The contractor runs past 16 August                 | Nothing changes. The settings suit any August weekday.                                                                                             |

##### To settle before Monday

**Mr. Tidwell:** 52-E2 will carry up to 427 A against a 480 A pickup. After a trip, the returning load may exceed the pickup, so it should be restored in parts. I ask him to confirm this, and the 350 A rating for VR-2, which comes from IEEE C57.15 and not from our own papers.

**Ms. Mendez:** if the solar plant trips on a hot afternoon, Buckeye's voltage will drop about 4 V, to 114 to 116 V, for around a minute until the regulators act. Their heaters may trip. No setting prevents this, and they should be told.

## SO4-26-011\_Settings\_Order.docx

[Open the file](output/SO4-26-011_Settings_Order.docx) · Word document, 40 KB

#### Form SO-4: Settings Order

Duck Creek Industrial Power, LLC

| Order no.      | SO4-26-011                                                           | Prepared by   | M. Murphy                                                                                     |
|----------------|----------------------------------------------------------------------|---------------|-----------------------------------------------------------------------------------------------|
| Arrangement    | T-W out of service, DCIP-E-101 sheet 2                               | Date prepared | 24 July 2026                                                                                  |
| In effect from | Completion of switching order SO-26-031, before 06:00 Mon 3 Aug 2026 | In effect to  | Return to the normal arrangement: planned Fri 14 Aug, 18:00. Sat 15 and Sun 16 Aug in reserve |

##### A. Load basis

| **Quantity**                | **Heaviest**                               | **Lightest**                        |
|-----------------------------|--------------------------------------------|-------------------------------------|
| Day type, hour, temperature | Weekday from 10 Aug, 15:00, 97 F, no solar | Sunday 9 Aug, 13:00, 70 F, full sun |
| T-E, MVA                    | 12.3                                       | 0.3                                 |
| 52-E2, A                    | 427                                        | 33                                  |
| VR-2, A and signed kW       | 327 A, -6,690 kW (East to West)            | 50 A, +845 kW (West to East)        |

##### B. Settings

| **Device**         | **Setting**                           | **As found**          | **Set to**                                                                              |
|--------------------|---------------------------------------|-----------------------|-----------------------------------------------------------------------------------------|
| T-E LTC (VC-20)    | Bandcenter, V / bandwidth, V          | 123.0 / 2.0           | **121.0 / 2.0**                                                                         |
|                    | Time delay, s                         | 60                    | **30**                                                                                  |
|                    | LDC R, V / X, V                       | 6 / 4                 | **6 / 2**                                                                               |
|                    | Block raise, V / block lower, V       | 128.0 / 114.0         | **126.0 / 119.0**                                                                       |
| VR-2 (KVR-7)       | Operating mode                        | Locked Forward        | **Locked Reverse**                                                                      |
|                    | Active bandcenter, V / bandwidth, V   | 121.5 / 2.0 (fwd)     | **120.0 / 2.0 (rev)**                                                                   |
|                    | Active time delay, s                  | 45 (fwd)              | **45 (rev)**                                                                            |
|                    | Active LDC R, V / X, V                | 3 / 2 (fwd)           | **3 / 2 (rev)**                                                                         |
|                    | Limit switches, raise / lower         | 16R / 16L             | **8R / 8L, all three cans**                                                             |
| C-W2 (CAP-40)      | Mode and set points                   | VAR, +400 / -350 kvar | **MANUAL, latched CLOSED**                                                              |
| C-E2 (CAP-40)      | Mode and set points                   | VAR, +280 / -420 kvar | **No change: VAR, +280 / -420 kvar**                                                    |
| SCADA alarms       | T-E, MVA                              | 11.0                  | **13.0**                                                                                |
|                    | 52-E2, A                              | 360                   | **450**                                                                                 |
|                    | VR-2, A                               | 200                   | **340**                                                                                 |
| Interruptible load | When to call, whom, quantity measured | none                  | **No call. VR-2 amps are the quantity watched: 327 A expected at most, 350 A allowed.** |

##### C. Order of work

When each setting is entered relative to the switching, and how as-found settings are restored:

**Before SO-26-031 starts (T-W still feeding the West side)**

1\. At T-E, VR-2, C-W2 and C-E2, check every setting against the "As found" column. Write down the tap positions and counter readings. If a setting differs, stop and call H. Wallace.

2\. **SCADA alarms.** Operations enters the three new alarm values.

3\. **T-E LTC.** Put in MANUAL. Enter bandcenter, bandwidth, time delay, R, X and the two block values. Read them back. Return to AUTO; these settings also suit the normal East load.

4\. **C-W2.** Put in MANUAL and latch CLOSED. If the bank has just opened, wait 5 minutes before closing it. Check that all three phases are in.

5\. **VR-2, tap.** Put all three controls in MANUAL. Run all three cans to neutral. Do this first: the taps may stand beyond step 8 (the drag hands showed 10R in June).

6\. **VR-2, limit switches.** At each can set the raise limit to 8 and the lower limit to 8. Reset the drag hands.

7\. **VR-2, control.** Check that both the S-side and the L-side voltage read, and that they agree within about 1 V at neutral. In the reverse column enter 120.0, 2.0, 45 s, R 3, X 2. Leave the forward column and the voltage limits (127.0 / 114.0) as they are. Set the mode to Locked Reverse.

8\. **Leave VR-2 in MANUAL at neutral.**

**Do not put VR-2 in AUTO on Locked Reverse while T-W still feeds it. It would try to change a voltage it cannot move and would run to its limit.**

**During SO-26-031**

9\. VR-2 stays in MANUAL at neutral throughout. Put the T-E LTC in MANUAL for any step that ties the two stations together.

**As soon as SO-26-031 is complete**

10\. Confirm 52-TW open and TS-7 closed. Do not judge by the sign of VR-2 kW: it is normally negative, but on a sunny weekend it can be positive.

11\. T-E LTC to AUTO. Wait until it stops tapping.

12\. VR-2 to AUTO, all three cans. Do this before 06:00 on a weekday. At neutral, the far end of W1 falls below limits as the morning load comes on.

13\. C-E2: no work. Confirm it is on VAR at +280 / -420, 60 s.

14\. Compare the readings with the table below. Report to H. Wallace and enter in the log.

**Readings to expect (120 V base; settled, after time delays)**

| **Reading**           | **Weekday, 05:00 (3 Aug, after switching)** | **Weekday 15:00, 83 F, sunny (from 10 Aug)** | **Heaviest**   | **Lightest**   |
|-----------------------|---------------------------------------------|----------------------------------------------|----------------|----------------|
| T-E, MVA              | 5.1                                         | 8.7                                          | 12.3           | 0.3            |
| 52-E2, A              | 170 to 175                                  | 280                                          | 427            | 33             |
| VR-2, A               | 135                                         | 190 to 195                                   | 327            | 50             |
| VR-2, kW              | -2,900                                      | -3,960                                       | -6,690         | +845           |
| East Bus, V           | 121.8 to 123.8                              | 123.1 to 125.0                               | 124.3 to 126.3 | 120.0 to 122.0 |
| VR-2 S side (West), V | 120.6 to 122.6                              | 121.7 to 123.6                               | 123.2 to 125.3 | 118.3 to 120.3 |
| VR-2 tap              | 1L                                          | 4L                                           | 8L             | 4R             |

L positions raise the West side while it is fed from the East. The "tap at limit" flag at 8L is normal on a very hot afternoon.

**During the period**

15\. Settings are not changed for day, night or weather. If an alarm comes in, call H. Wallace. **Never open the VR-2 limit switches beyond 8**: at wider range its rating falls from 350 A to as little as 219 A.

**Going back to the normal arrangement**

16\. Before the return switching starts: VR-2 to MANUAL, all three cans to neutral. Leave it there until the switching is complete. T-E LTC in MANUAL for any step that ties the stations.

17\. When 52-TW is closed, TS-7 is open and T-W carries the West side: set the VR-2 mode to Locked Forward. Check forward 121.5 / 2.0, 45 s, R 3, X 2. Restore the reverse column to 120.0 / 2.0, 30 s, R 0, X 0. Set the limit switches to 16R / 16L on all three cans. Then AUTO.

18\. T-E LTC: MANUAL; restore 123.0 / 2.0, 60 s, R 6, X 4, block 128.0 / 114.0; AUTO.

19\. C-W2: back to VAR, close +400, open -350 kvar, 60 s.

20\. SCADA alarms: back to T-E 11.0 MVA, 52-E2 360 A, VR-2 200 A.

21\. Check the T-W control after the overhaul: 123.0 / 2.0, 30 s, R 4, X 3, block 128.0 / 114.0. Log the time all settings are restored.

##### D. Release

| **Prepared** | **Reviewed (relays)** | **Approved** | **Entered in field** |
|--------------|-----------------------|--------------|----------------------|
| M. Murphy    | B. Tidwell            | M. Hicks     | M. Hoffman           |

Signature and date in each box. This order changes no relay setting.

## Workbook\_T-W\_Outage\_Load\_and\_Voltage.xlsx

[Open the file](output/Workbook_T-W_Outage_Load_and_Voltage.xlsx) · Excel workbook, 917 KB

**Sheet: Summary**

| Settings and loads for the T-W outage, August 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Supports settings order SO4-26-011 and the memorandum to Ms. Hicks. All values on this sheet are read from the sheets behind it. |   |   |   |   |   |   |
| 1. Expected loading |   |   |   |   |   |   |
| Case | T-E, MVA | 52-E2, A | VR-2, A | VR-2, kW on SCADA | Through VR-2 | Meaning |
| Heaviest: weekday from 10 Aug, 15:00, 97 F, no solar | 12.29 | 426.673 | 326.648 | -6686.09 | East to West | Planning basis. Highest value of each quantity. |
| Same, lowest solar on record for a hot day (725 kW) | 11.4488 | 389.881 | 290.145 | -5919.99 | East to West | 14 August 2025, 15:00 |
| Same, sunny (1,840 kW) | 10.2003 | 334.857 | 235.787 | -4755.47 | East to West |   |
| First week, Tri-Rivers shut, 97 F, no solar | 11.4746 | 391.557 | 291.416 | -6034.1 | East to West | 3 to 7 August |
| Ordinary sunny August weekday, 83 F | 8.6952 | 283.745 | 194.287 | -3959.64 | East to West | What will be seen most afternoons from 10 August |
| Sunday 03:00, 70 F | 2.5815 | 92.1162 | 76.0982 | -1511.59 | East to West | Lightest without solar |
| Lightest: Sunday 9 Aug, 13:00, 70 F, full sun | 0.3428 | 32.7007 | 50.0765 | 845.184 | West to East | Solar feeds back through VR-2 toward East Station |
| 2. Settings |   |   |   |   |   |   |
| Device | As found | For the outage |   |   |   | Reason |
| T-E bandcenter / bandwidth, V | 123.0 / 2.0 | 121.0 / 2.0 |   |   |   | Keeps W23 above 117 V at the heaviest load and Lakefront under 126 V. |
| T-E time delay, s | 60 | 30 |   |   |   | T-E now feeds VR-2 and must act first. |
| T-E LDC R / X, V | 6 / 4 | 6 / 2 |   |   |   | Bus rises with load; a flat setting cannot serve both ends. |
| T-E block raise / lower, V | 128.0 / 114.0 | 126.0 / 119.0 |   |   |   | Back-stop just outside the working range. |
| VR-2 mode | Locked Forward | Locked Reverse |   |   |   | Works whichever way power flows. |
| VR-2 active bandcenter / bandwidth, V | 121.5 / 2.0 | 120.0 / 2.0 |   |   |   | Regulates the West side. |
| VR-2 active time delay, s | 45 | 45 |   |   |   | 15 s behind T-E. |
| VR-2 active LDC R / X, V | 3 / 2 | 3 / 2 |   |   |   | Covers the drop to Buckeye. |
| VR-2 limit switches | 16R / 16L | 8R / 8L |   |   |   | ±5% range raises the rating to 350 A. |
| C-W2 | VAR +400 / -350 | MANUAL, closed |   |   |   | Its sensor now sees the West load from the wrong side and would hold the bank open. |
| C-E2 | VAR +280 / -420 | No change |   |   |   | Its sensor is still on the supply side of the bank. |
| Alarms: T-E, MVA / 52-E2, A / VR-2, A | 11.0 / 360 / 200 | 13.0 / 450 / 340 |   |   |   | Above expected load, below limit or relay pickup. |
| Interruptible load | none | No call |   |   |   | Settings alone serve (OS-12, 5.3). |
| 3. Service voltage against Range A |   |   |   |   |   |   |
| Case | Smallest margin above minimum, V | Smallest margin below maximum, V | Buckeye W13, lowest, V | Buckeye W13, highest, V | Range A? | Note |
| Heaviest, no solar | 0.2959 | 0.1792 | 117.835 | 120.131 | Yes | Lowest: Hensler at W23, 114.3 V. Highest: Lakefront at E11, 125.8 V. This is the tightest case. |
| Heaviest, lowest solar on record | 0.5768 | 0.469 | 118.19 | 120.204 | Yes |   |
| First week, no solar | 0.8499 | 0.4623 | 118.191 | 120.206 | Yes |   |
| Ordinary August weekday | 1.4279 | 1.3516 | 118.428 | 120.443 | Yes |   |
| Lightest, full sun | 2.3903 | 1.1598 | 119.39 | 121.394 | Yes |   |
| Sunday night | 2.0229 | 1.3653 | 119.023 | 121.032 | Yes |   |
| 4. Alternatives rejected |   |   |   |   |   |   |
| Alternative | Smallest margin above minimum, V | Smallest margin below maximum, V | VR-2, A | Range A? |   | Why rejected |
| T-E left as found | 1.0216 | -2.1163 | 319.833 | NO |   | East customers go over 126 V, at heaviest and at lightest load |
| VR-2 in Reverse Idle, Neutral Idle or left Locked Forward (shown at neutral) | -5.5866 | 0.1617 | 329.918 | NO |   | West side 4 to 6 V too low; nothing corrects it |
| VR-2 Bi-directional | -1.0071 | -12.6318 | 61.1955 | NO |   | Sunday solar turns it to regulate the East side, which it cannot move; it runs to a limit |
| C-W2 left on VAR | -0.3853 | 0.106 | 337.507 | NO |   | Bank opens under load; W23 and Buckeye fall below minimum |
| VR-2 reverse column as shipped (LDC 0 / 0) | -3.5899 | 0.1692 | 328.898 | NO |   | Far end of W1 too low |
| T-E at a flat 125.0 V | -0.0839 | -2.9219 | 327.882 | NO |   | Too low at W23 when heavy, too high at E23 when light |
| Arnold called at the peak | 0.8789 | 0.4942 | 287.271 | Yes |   | Works, but is not needed. VR-2 still needs reduced range |
| How to follow the calculation: Load fit (load against temperature) &gt; Hourly (which hour) &gt; Load cases (load at each pole) &gt; Voltage (flows, controls, voltages) &gt; Loading (limits and alarms). Settings holds every setting; changing one there updates all sheets. |   |   |   |   |   |   |

**Sheet: Settings**

| Settings used in the calculation |   |   |   |   |
|---|---|---|---|---|
| Blue = typed input. Change a blue number in column D and every result follows. |   |   |   |   |
| Setting | Unit | As found | For the outage | Reason |
| T-E LTC bandcenter | V | 123 | 121 | With R 6 and X 2 this keeps W23 above 117 V and Lakefront below 126 V at the heaviest load. At 123.0 the East customers go over 126 V. |
| T-E LTC bandwidth, total | V | 2 | 2 | OS-12, 3.4 |
| T-E LDC R | V | 6 | 6 | Unchanged. Raises the bus about 4.3 V at the heaviest load and almost nothing on a Sunday. |
| T-E LDC X | V | 4 | 2 | Reduced: as found, with twice the normal current, it over-raises the bus. |
| T-E time delay | s | 60 | 30 | T-E now feeds VR-2, so it must act first. 30 s is what T-W has in the normal arrangement. |
| T-E block raise above | V | 128 | 126 | No raise once the bus is at 126 V. Does not act inside the band. |
| T-E block lower below | V | 114 | 119 | No lower once the bus is under 119 V. Does not act inside the band. |
| VR-2 mode |   | Locked Forward | Locked Reverse | Regulates the S (West) bushing whichever way power flows. Solar turns the flow round on sunny weekends. |
| VR-2 active bandcenter | V | 121.5 (fwd) | 120 | Reverse column as shipped, unchanged. |
| VR-2 active bandwidth, total | V | 2 | 2 | OS-12, 3.4 |
| VR-2 active LDC R | V | 3 (fwd) | 3 | As shipped 0. Needed for the drop to pole W13 (Buckeye). |
| VR-2 active LDC X | V | 2 (fwd) | 2 | As shipped 0. |
| VR-2 active time delay | s | 45 (fwd) | 45 | As shipped 30. Must be longer than T-E. |
| VR-2 limit switches, raise and lower | steps | 16 | 8 | ±5% range, which allows 160% of 219 A = 350 A. See Loading. |
| C-W2 closed in heavy cases (1 = closed) |   | VAR | 1 | MANUAL, latched closed. Its current sensor now sees the West load from the wrong side. |
| C-W2 closed in light cases (1 = closed) |   | VAR | 1 | Latched closed all the time. |
| C-E2 closed in heavy cases (1 = closed) |   | VAR | 1 | VAR +280 / -420 unchanged; the calculated kvar at CS-CE2 shows it closes. See Voltage, row "kvar at CS-CE2". |
| C-E2 closed in light cases (1 = closed) |   | VAR | 0 | VAR unchanged; it opens itself on leading kvar at weekends. |
| System constants |   |   |   |   |
| Nominal line voltage | kV |   | 12.47 |   |
| Volts on the line per volt on the 120 V base |   |   | 59.9963 | Phase to neutral |
| T-E CT primary | A |   | 800 | Equipment Data 2 |
| VR-2 CT primary | A |   | 250 | Equipment Data 3 |
| Capacitor bank size | kvar |   | 600 | at nominal voltage |
| Secondary drop allowed, design load | V |   | 3 | OS-12, 3.2 |
| Secondary drop allowed, light load | V |   | 1 | OS-12, 3.2 |
| Range A, secondary service, minimum | V |   | 114 | ANSI C84.1 |
| Range A, primary service, minimum | V |   | 117 | ANSI C84.1: 97.5% of nominal above 600 V (12,160 V) |
| Range A maximum, both | V |   | 126 | ANSI C84.1 (13,090 V on the line) |

**Sheet: Voltage**

| Voltage and loading with the proposed settings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each column is one load case with each control at one edge of its band (OS-12, 3.3). Results first; the working and two trial passes are below. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | H1 low | H1 high | H1 low/high | H1 high/low | H2 low | H2 high | H3 low | H3 high | H4 low | H4 high | T low | T high | L1 low |
| Case |   |   | H1 | H1 | H1 | H1 | H2 | H2 | H3 | H3 | H4 | H4 | T | T | L1 |
| What is tested |   |   | Heaviest. Second week, no solar | Heaviest. Second week, no solar | Mixed band edges | Mixed band edges | As H1, lowest solar on record | As H1, lowest solar on record | As H1, sunny | As H1, sunny | First week, Tri-Rivers shut, no solar | First week, Tri-Rivers shut, no solar | Ordinary August weekday, sunny | Ordinary August weekday, sunny | Lightest. Sunday 9 Aug, 70 F, full sun |
| T-E at: -1 bottom of band, +1 top |   |   | -1 | 1 | -1 | 1 | -1 | 1 | -1 | 1 | -1 | 1 | -1 | 1 | -1 |
| VR-2 at: -1 bottom of band, +1 top |   |   | -1 | 1 | 1 | -1 | -1 | 1 | -1 | 1 | -1 | 1 | -1 | 1 | -1 |
| T-E bandcenter, V |   |   | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 |
| T-E LDC R, V |   |   | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| T-E LDC X, V |   |   | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| VR-2: 1 regulates West side, 0 tap held |   |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| VR-2 bandcenter, V |   |   | 120 | 120 | 120 | 120 | 120 | 120 | 120 | 120 | 120 | 120 | 120 | 120 | 120 |
| VR-2 LDC R, V |   |   | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| VR-2 LDC X, V |   |   | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| VR-2 limit, steps each way |   |   | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| VR-2 tap if held (+ raises West side) |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C-W2 closed |   |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| C-E2 closed |   |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| C-W1 closed |   |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Secondary drop, V |   |   | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2.709 | 2.709 | 1 |
| Results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-E load, MVA |   |   | 12.29 | 12.2392 | 12.29 | 12.2628 | 11.4488 | 11.4061 | 10.2003 | 10.1632 | 11.4746 | 11.4339 | 8.6952 | 8.6649 | 0.3428 |
| T-E load, A |   |   | 549.167 | 538.607 | 549.167 | 539.61 | 512.76 | 503.057 | 458.426 | 449.739 | 513.883 | 504.259 | 392.438 | 385.005 | 15.8693 |
| Feeder breaker 52-E2, A |   |   | 426.673 | 418.142 | 426.673 | 419.074 | 389.881 | 382.205 | 334.857 | 328.213 | 391.557 | 383.981 | 283.745 | 278.163 | 32.7007 |
| VR-2, A |   |   | 326.648 | 319.931 | 326.648 | 320.919 | 290.145 | 284.264 | 235.787 | 230.907 | 291.416 | 285.63 | 194.287 | 190.264 | 50.0765 |
| VR-2, kW as SCADA shows it (S to L is +) |   |   | -6686.09 | -6679.2 | -6686.09 | -6685.48 | -5919.99 | -5915.27 | -4755.47 | -4752.37 | -6034.1 | -6029.27 | -3959.64 | -3957.48 | 845.184 |
| VR-2 tap, steps (+ raises West side; = L position) |   |   | 8 | 7.9129 | 8 | 5.3405 | 7.3332 | 6.9383 | 5.8482 | 5.5167 | 6.8697 | 6.4919 | 4.3412 | 4.07 | -3.6065 |
| East Bus, V |   |   | 124.341 | 126.257 | 124.341 | 126.266 | 124.054 | 125.977 | 123.624 | 125.555 | 124.061 | 125.983 | 123.102 | 125.043 | 120.005 |
| VR-2 L bushing, V |   |   | 117.296 | 119.421 | 117.296 | 119.367 | 117.577 | 119.686 | 117.962 | 120.059 | 117.85 | 119.954 | 118.468 | 120.553 | 121.009 |
| VR-2 S bushing, V |   |   | 123.161 | 125.327 | 123.161 | 123.352 | 122.966 | 124.876 | 122.274 | 124.198 | 122.91 | 124.821 | 121.683 | 123.619 | 118.281 |
| West Bus, V |   |   | 119.617 | 121.868 | 119.617 | 119.815 | 119.782 | 121.761 | 119.622 | 121.605 | 119.832 | 121.81 | 119.497 | 121.485 | 118.961 |
| kvar at CS-CE2 (C-E2 closes above +280, opens below -420) |   |   | 2022.32 | 1935.37 | 2022.32 | 1987.2 | 1907.31 | 1831.1 | 1771.88 | 1700.59 | 1618.96 | 1542.59 | 1311.1 | 1243.04 | -579.344 |
| kvar at CS-CW2 (West Station to bank is +) |   |   | -1887.1 | -1857.79 | -1887.1 | -1884.61 | -1840.36 | -1815.94 | -1788.96 | -1766.17 | -1551.09 | -1526.41 | -1493.15 | -1471.19 | 171.604 |
| Voltage at each service, 120 V base | Min | Max |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1011 Lakefront, E11 (primary) | 117 | 126 | 123.89 | 125.813 | 123.89 | 125.821 | 123.601 | 125.531 | 123.17 | 125.108 | 123.608 | 125.538 | 122.701 | 124.648 | 119.906 |
| 1014, 1016 at E12 | 114 | 126 | 120.409 | 122.339 | 120.409 | 122.348 | 120.119 | 122.057 | 119.686 | 121.632 | 120.126 | 122.064 | 119.565 | 121.519 | 118.801 |
| 1019, 1022 at E13 | 114 | 126 | 120.079 | 122.015 | 120.079 | 122.023 | 119.789 | 121.732 | 119.355 | 121.306 | 119.796 | 121.738 | 119.273 | 121.231 | 118.728 |
| 1103 Harbor Light, E21 | 114 | 126 | 119.695 | 121.662 | 119.695 | 121.657 | 119.539 | 121.507 | 119.296 | 121.268 | 119.6 | 121.568 | 119.31 | 121.286 | 119.19 |
| 1107, 1108 at E22 | 114 | 126 | 117.5 | 119.536 | 117.5 | 119.511 | 117.525 | 119.555 | 117.543 | 119.57 | 117.669 | 119.697 | 117.888 | 119.911 | 119.492 |
| 1112 Millrace, E23 (+2.5% tap) | 114 | 126 | 118.705 | 120.842 | 118.705 | 120.801 | 118.871 | 120.996 | 119.091 | 121.208 | 119.087 | 121.209 | 119.688 | 121.796 | 122.772 |
| 2116 Rios Drayage, W24 | 114 | 126 | 115.131 | 117.232 | 115.131 | 117.187 | 115.342 | 117.43 | 115.626 | 117.704 | 115.578 | 117.662 | 116.3 | 118.368 | 119.857 |
| 2113 Hensler, W23 | 114 | 126 | 114.296 | 116.421 | 114.296 | 116.367 | 114.577 | 116.686 | 114.962 | 117.059 | 114.85 | 116.954 | 115.759 | 117.844 | 120.009 |
| 2107, 2110 at W22 | 114 | 126 | 118.812 | 121.013 | 118.812 | 119.006 | 118.744 | 120.683 | 118.239 | 120.188 | 118.725 | 120.664 | 118.123 | 120.082 | 117.552 |
| 2102 Fallen Timbers, W21 (+2.5% tap) | 114 | 126 | 120.414 | 122.702 | 120.414 | 120.615 | 120.488 | 122.501 | 120.182 | 122.203 | 120.511 | 122.523 | 120.241 | 122.268 | 120.746 |
| 2104 Paragon, W21 | 114 | 126 | 117.404 | 119.636 | 117.404 | 117.6 | 117.476 | 119.44 | 117.178 | 119.149 | 117.498 | 119.462 | 117.242 | 119.219 | 117.777 |
| 2003, 2005, 2006 at W11 | 114 | 126 | 115.783 | 118.055 | 115.783 | 115.984 | 116.033 | 118.028 | 115.997 | 117.995 | 116.136 | 118.13 | 116.276 | 118.276 | 118.15 |
| 2009, 2010 at W12 | 114 | 126 | 115.25 | 117.538 | 115.25 | 115.451 | 115.603 | 117.611 | 115.722 | 117.731 | 115.605 | 117.613 | 116.083 | 118.093 | 118.477 |
| 2014 Buckeye, W13 (primary) | 117 | 126 | 117.835 | 120.131 | 117.835 | 118.037 | 118.19 | 120.204 | 118.309 | 120.324 | 118.191 | 120.206 | 118.428 | 120.443 | 119.39 |
| Smallest margin above minimum, V |   |   | 0.2959 | 2.4213 | 0.2959 | 1.0371 | 0.5768 | 2.6858 | 0.9621 | 3.0589 | 0.8499 | 2.9543 | 1.4279 | 3.4432 | 2.3903 |
| Smallest margin below maximum, V |   |   | 2.1104 | 0.1874 | 2.1104 | 0.1792 | 2.3991 | 0.469 | 2.8304 | 0.8918 | 2.3922 | 0.4623 | 3.2988 | 1.3516 | 3.2278 |
| Range A |   |   | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Working, last pass |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Capacitor kvar at E22 |   |   | 605.018 | 625.583 | 605.018 | 625.34 | 605.255 | 625.792 | 605.439 | 625.951 | 606.698 | 627.235 | 605.981 | 626.476 | 0 |
| Capacitor kvar at W22 |   |   | 618.315 | 640.804 | 618.315 | 620.231 | 617.571 | 637.391 | 612.449 | 632.303 | 617.371 | 637.196 | 608.352 | 628.229 | 585.603 |
| Capacitor kvar at W12 |   |   | 582.702 | 605.398 | 582.702 | 584.617 | 586.117 | 606.13 | 587.292 | 607.329 | 586.13 | 606.149 | 587.986 | 608.044 | 594.785 |
| W1-3 kW at W13 |   |   | 1408.05 | 1408.05 | 1408.05 | 1408.05 | 1408.05 | 1408.05 | 1408.05 | 1408.05 | 1408.05 | 1408.05 | 1242.9 | 1242.9 | 323.002 |
| W1-3 kvar at W13 |   |   | 600.004 | 600.004 | 600.004 | 600.004 | 600.004 | 600.004 | 600.004 | 600.004 | 600.004 | 600.004 | 529.839 | 529.839 | 116.13 |
| W1-3 A |   |   | 72.1609 | 70.786 | 72.1609 | 72.0418 | 71.9489 | 70.7429 | 71.8764 | 70.6726 | 71.9481 | 70.7418 | 63.3863 | 62.3257 | 15.9731 |
| W1-3 kW at supply end |   |   | 1411.17 | 1411.06 | 1411.17 | 1411.16 | 1411.16 | 1411.05 | 1411.15 | 1411.05 | 1411.16 | 1411.05 | 1245.31 | 1245.23 | 323.155 |
| W1-3 kvar at supply end |   |   | 606.404 | 606.163 | 606.404 | 606.383 | 606.367 | 606.155 | 606.354 | 606.143 | 606.367 | 606.155 | 534.778 | 534.614 | 116.444 |

… (296 more rows and more columns in the original file)

**Sheet: Loading**

| Equipment limits, alarm settings and tap changer range |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Heaviest = largest value in any column of sheet Voltage. |   |   |   |   |   |   |
| 1. Loading against limits |   |   |   |   |   |   |
| Equipment | Heaviest | Limit | Percent of limit | Alarm as found | Alarm set to | Basis of limit and alarm |
| T-E, MVA | 12.29 | 14 | 0.8779 | 11 | 13 | 65 C rating with all fans (OS-12, 4.1). Alarm about 1 MVA either side. |
| Breaker 52-E2, A | 426.673 | 480 | 0.8889 | 360 | 450 | Phase relay pickup 480 A. Line 336.4 ACSR is 530 A. Alarm above expected load, below pickup. |
| VR-2, A (±5% range) | 326.648 | 350.4 | 0.9322 | 200 | 340 | 219 A x 160%. No relay protects VR-2, so the alarm is the only warning. |
| Breaker 52-TE, A | 549.167 | 900 | 0.6102 | - | - | Relay pickup 900 A |
| Breaker 52-W2, A (feeds West Bus) | 234.176 | 480 | 0.4879 | 360 | 360 | Unchanged; load is less than the alarm |
| Breaker 52-W1, A | 234.175 | 480 | 0.4879 | 360 | 360 | Unchanged |
| Line W2-3, 4/0, A | 311.091 | 340 | 0.915 | - | - | Summer rating 340 A. W2-3 is the most heavily loaded 4/0 section. |
| TS-7 and TIE-7, A | 372.332 | 530 | 0.7025 | - | - | 336.4 ACSR 530 A; switch 900 A |
| 2. VR-2: load allowed at each limit switch position |   |   |   |   |   |   |
| Limit switch, steps each way | Range | Load allowed, A | Percent of 219 A | Carries H1? | Carries H2? | Note |
| 16 | 0.1 | 219 | 1 | No | No | As found |
| 14 | 0.0875 | 240.9 | 1.1 | No | No |   |
| 12 | 0.075 | 262.8 | 1.2 | No | No |   |
| 10 | 0.0625 | 295.65 | 1.35 | No | Yes | Too small without solar |
| 8 | 0.05 | 350.4 | 1.6 | Yes | Yes | Chosen |
| Percentages: standard ratings at reduced range for single-phase step regulators, IEEE C57.15 (upper cap 668 A). Quoted from the standard, which is not in the folder; confirm at review. |   |   |   |   |   |   |
| 3. T-E tap changer: is there enough range? |   |   |   |   |   |   |
| Quantity | H1 low | H1 high | L1 low | L1 high |   | Note |
| 69 kV supply, kV | 68.5 | 68.5 | 70.8 | 70.8 |   | Lowest and highest of the past year |
| Bus voltage needed, V | 124.341 | 126.257 | 120.005 | 122 |   | From Voltage |
| Load, kW | 11704.5 | 11683.9 | 121.443 | 121.342 |   |   |
| Load, kvar | 3748.07 | 3644.77 | -320.536 | -360.718 |   |   |
| T-E R, per unit on 10 MVA | 0.0044 | 0.0044 | 0.0044 | 0.0044 |   | 8.0%, X/R 18 |
| T-E X, per unit on 10 MVA | 0.0799 | 0.0799 | 0.0799 | 0.0799 |   |   |
| Voltage needed ahead of the impedance, per unit | 1.0737 | 1.0882 | 0.9975 | 1.0139 |   |   |
| Ratio above nominal | 0.0816 | 0.0962 | -0.0278 | -0.0119 |   |   |
| Tap steps of 5/8% (limit 16) | 13.0534 | 15.3891 | -4.452 | -1.9021 |   |   |
| At the heaviest load and the lowest 69 kV supply of the past year T-E is within about one step of the end of its range. A lower supply voltage on such a day would lower the bus. |   |   |   |   |   |   |
| 4. Could interruptible load take the place of the limit switch setting? |   |   |   |   |   |   |
| VR-2 reduction needed to stay at ±10% range (219 A), A | 107.648 |   |   |   |   |   |
| Reduction from one call on Arnold (700 kW), A | 39.3772 |   |   |   |   |   |
| Calls left in 2026 (6 allowed, 4 used) | 2 |   |   |   |   |   |
| Hours above 219 A on the design day, no solar | 13 |   |   |   |   |   |
| Hours in one call, at most | 4 |   |   |   |   |   |
| No. One call is about a third of what would be needed, for a third of the hours, on two days out of ten working days. The limit switch setting carries the whole load without any call. |   |   |   |   |   |   |

**Sheet: Alternatives**

| What other settings would do |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same calculation as Voltage. Yellow cells are the settings changed from the proposal. A red "NO" is the reason the alternative was rejected. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | A1 low | A1 high | A1 light | A2 low | A2 high | A3 8L | A3 16L | A3 8R | A4 low | A4 high | A5 low | A5 high | A6 heavy |
| Case |   |   | H1 | H1 | L1 | H1 | H1 | L1 | L1 | L1 | H1 | H1 | H1 | H1 | H1 |
| What is tested |   |   | T-E left as found (123.0, R6, X4) | T-E left as found, heaviest | T-E left as found, lightest | VR-2 stops at neutral (Reverse Idle, Neutral Idle or Locked Forward) | Same, top of band | Bi-directional: solar flow turns it to the L side, it runs to the limit (8L) | Same with limit left at 16L | Same, run the other way (8R) | C-W2 left on VAR: it opens and stays open | Same, top of band | VR-2 reverse LDC left as shipped, 0 / 0 | Same, top of band | T-E flat, 125.0 V, no LDC: heaviest |
| T-E at: -1 bottom of band, +1 top |   |   | -1 | 1 | 1 | -1 | 1 | 1 | 1 | -1 | -1 | 1 | -1 | 1 | -1 |
| VR-2 at: -1 bottom of band, +1 top |   |   | -1 | 1 | 1 | -1 | 1 | 1 | 1 | -1 | -1 | 1 | -1 | 1 | -1 |
| T-E bandcenter, V |   |   | 123 | 123 | 123 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 125 |
| T-E LDC R, V |   |   | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 0 |
| T-E LDC X, V |   |   | 4 | 4 | 4 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0 |
| VR-2: 1 regulates West side, 0 tap held |   |   | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 |
| VR-2 bandcenter, V |   |   | 120 | 120 | 120 | 120 | 120 | 120 | 120 | 120 | 120 | 120 | 120 | 120 | 120 |
| VR-2 LDC R, V |   |   | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 3 |
| VR-2 LDC X, V |   |   | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0 | 0 | 2 |
| VR-2 limit, steps each way |   |   | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| VR-2 tap if held (+ raises West side) |   |   | 0 | 0 | 0 | 0 | 0 | 8 | 16 | -8 | 0 | 0 | 0 | 0 | 0 |
| C-W2 closed |   |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 1 |
| C-E2 closed |   |   | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 |
| C-W1 closed |   |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Secondary drop, V |   |   | 3 | 3 | 1 | 3 | 3 | 1 | 1 | 1 | 3 | 3 | 3 | 3 | 3 |
| Results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-E load, MVA |   |   | 12.2582 | 12.2121 | 0.381 | 12.3666 | 12.3134 | 0.5636 | 0.6999 | 0.2818 | 12.5345 | 12.4852 | 12.3424 | 12.2916 | 12.2994 |
| T-E load, A |   |   | 537.784 | 527.839 | 17.0762 | 552.472 | 541.764 | 25.6701 | 31.881 | 13.048 | 559.731 | 549.083 | 551.423 | 540.835 | 551.084 |
| Feeder breaker 52-E2, A |   |   | 417.625 | 409.613 | 33.0761 | 429.782 | 421.083 | 40.7298 | 46.2771 | 30.4151 | 436.56 | 427.865 | 428.797 | 420.218 | 428.228 |
| VR-2, A |   |   | 319.833 | 313.538 | 49.6539 | 329.918 | 323.032 | 56.4175 | 61.1955 | 48.2056 | 337.507 | 330.671 | 328.898 | 322.131 | 327.882 |
| VR-2, kW as SCADA shows it (S to L is +) |   |   | -6685.53 | -6679.46 | 845.377 | -6707.7 | -6699.65 | 846.051 | 846.353 | 844.817 | -6691.95 | -6684.65 | -6700.63 | -6693.43 | -6687.4 |
| VR-2 tap, steps (+ raises West side; = L position) |   |   | 4.7553 | 4.42 | -5.9998 | 0 | 0 | 8 | 16 | -8 | 8 | 8 | 2.4853 | 2.2757 | 8 |
| East Bus, V |   |   | 126.648 | 128.553 | 123.96 | 124.368 | 126.283 | 121.979 | 121.963 | 120.013 | 124.422 | 126.338 | 124.359 | 126.275 | 124 |
| VR-2 L bushing, V |   |   | 119.777 | 121.875 | 124.976 | 117.128 | 119.256 | 123.221 | 123.359 | 120.942 | 116.615 | 118.731 | 117.18 | 119.303 | 116.916 |
| VR-2 S bushing, V |   |   | 123.337 | 125.241 | 120.289 | 117.128 | 119.256 | 129.382 | 135.695 | 114.895 | 122.445 | 124.668 | 119 | 121 | 122.762 |
| West Bus, V |   |   | 119.8 | 121.779 | 120.973 | 113.332 | 115.552 | 130.084 | 136.411 | 115.569 | 118.753 | 121.061 | 115.285 | 117.369 | 119.202 |
| kvar at CS-CE2 (C-E2 closes above +280, opens below -420) |   |   | 1981.6 | 1901.86 | -619.969 | 2179.95 | 2093.94 | -810.416 | -950.335 | -512.79 | 2677.85 | 2611.95 | 2131.46 | 2048.73 | 2038.16 |
| kvar at CS-CW2 (West Station to bank is +) |   |   | -1884.81 | -1858.95 | 192.189 | -1969.09 | -1940.11 | 289.277 | 360.531 | 137.657 | -1898.39 | -1868.3 | -1943.77 | -1916.55 | -1892.51 |
| Voltage at each service, 120 V base | Min | Max |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1011 Lakefront, E11 (primary) | 117 | 126 | 126.205 | 128.116 | 123.864 | 123.916 | 125.838 | 121.882 | 121.866 | 119.914 | 123.97 | 125.894 | 123.908 | 125.831 | 123.547 |
| 1014, 1016 at E12 | 114 | 126 | 122.733 | 124.652 | 122.763 | 120.436 | 122.365 | 120.778 | 120.763 | 118.809 | 120.49 | 122.421 | 120.427 | 122.358 | 120.065 |
| 1019, 1022 at E13 | 114 | 126 | 122.41 | 124.333 | 122.691 | 120.106 | 122.041 | 120.706 | 120.69 | 118.735 | 120.161 | 122.097 | 120.098 | 122.033 | 119.735 |
| 1103 Harbor Light, E21 | 114 | 126 | 122.047 | 123.998 | 123.148 | 119.681 | 121.647 | 121.216 | 121.233 | 119.182 | 119.615 | 121.58 | 119.685 | 121.651 | 119.345 |
| 1107, 1108 at E22 | 114 | 126 | 119.91 | 121.926 | 123.454 | 117.424 | 119.461 | 121.592 | 121.657 | 119.46 | 117.182 | 119.214 | 117.448 | 119.483 | 117.136 |
| 1112 Millrace, E23 (+2.5% tap) | 114 | 126 | 121.216 | 123.328 | 126.837 | 118.578 | 120.717 | 124.985 | 125.091 | 122.721 | 118.185 | 120.315 | 118.617 | 120.752 | 118.323 |
| 2116 Rios Drayage, W24 | 114 | 126 | 117.594 | 119.669 | 123.823 | 114.989 | 117.093 | 122.037 | 122.155 | 119.8 | 114.553 | 116.647 | 115.033 | 117.133 | 114.755 |
| 2113 Hensler, W23 | 114 | 126 | 116.777 | 118.875 | 123.976 | 114.128 | 116.256 | 122.221 | 122.359 | 119.942 | 113.615 | 115.731 | 114.18 | 116.303 | 113.916 |
| 2107, 2110 at W22 | 114 | 126 | 118.991 | 120.926 | 119.563 | 112.677 | 114.842 | 128.67 | 134.994 | 114.16 | 117.968 | 120.224 | 114.582 | 116.616 | 118.407 |
| 2102 Fallen Timbers, W21 (+2.5% tap) | 114 | 126 | 120.6 | 122.612 | 122.809 | 114.028 | 116.283 | 132.147 | 138.632 | 117.269 | 119.536 | 121.882 | 116.012 | 118.129 | 119.992 |
| 2104 Paragon, W21 | 114 | 126 | 117.585 | 119.548 | 119.789 | 111.174 | 113.373 | 128.9 | 135.226 | 114.384 | 116.547 | 118.836 | 113.109 | 115.174 | 116.993 |
| 2003, 2005, 2006 at W11 | 114 | 126 | 115.968 | 117.965 | 120.163 | 109.435 | 111.678 | 129.28 | 135.612 | 114.755 | 114.912 | 117.241 | 111.409 | 113.513 | 115.365 |
| 2009, 2010 at W12 | 114 | 126 | 115.436 | 117.448 | 120.491 | 108.852 | 111.113 | 129.61 | 135.943 | 115.082 | 114.371 | 116.718 | 110.841 | 112.963 | 114.828 |
| 2014 Buckeye, W13 (primary) | 117 | 126 | 118.022 | 120.04 | 121.405 | 111.413 | 113.683 | 130.53 | 136.868 | 115.993 | 116.953 | 119.308 | 113.41 | 115.539 | 117.411 |
| Smallest margin above minimum, V |   |   | 1.0216 | 3.0403 | 4.4053 | -5.5866 | -3.317 | 4.8817 | 4.8661 | -1.0071 | -0.3853 | 1.7309 | -3.5899 | -1.4607 | -0.0839 |
| Smallest margin below maximum, V |   |   | -0.205 | -2.1163 | -0.8366 | 2.0839 | 0.1617 | -6.1474 | -12.6318 | 3.2793 | 2.0298 | 0.106 | 2.0923 | 0.1692 | 2.4529 |
| Range A |   |   | NO | NO | NO | NO | NO | NO | NO | NO | NO | Yes | NO | NO | NO |
| Working, last pass |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Capacitor kvar at E22 |   |   | 629.4 | 650.179 | 0 | 604.305 | 624.884 | 0 | 0 | 0 | 601.831 | 622.319 | 604.491 | 625.057 | 601.399 |
| Capacitor kvar at W22 |   |   | 620.08 | 639.904 | 605.644 | 557.692 | 578.716 | 700.534 | 770.457 | 552.609 | 0 | 0 | 576.067 | 596.169 | 614.222 |
| Capacitor kvar at W12 |   |   | 584.464 | 604.488 | 615.002 | 521.478 | 542.718 | 710.696 | 781.207 | 561.516 | 574.069 | 597.215 | 540.009 | 560.315 | 578.563 |
| W1-3 kW at W13 |   |   | 1408.05 | 1408.05 | 323.002 | 1408.05 | 1408.05 | 323.002 | 323.002 | 323.002 | 1408.05 | 1408.05 | 1408.05 | 1408.05 | 1408.05 |
| W1-3 kvar at W13 |   |   | 600.004 | 600.004 | 116.13 | 600.004 | 600.004 | 116.13 | 116.13 | 116.13 | 600.004 | 600.004 | 600.004 | 600.004 | 600.004 |
| W1-3 A |   |   | 72.0513 | 70.8396 | 15.708 | 76.3111 | 74.7913 | 14.6108 | 13.9351 | 16.4402 | 72.7053 | 71.2726 | 74.9802 | 73.5988 | 72.4204 |
| W1-3 kW at supply end |   |   | 1411.16 | 1411.06 | 323.15 | 1411.54 | 1411.41 | 323.13 | 323.119 | 323.164 | 1411.22 | 1411.1 | 1411.42 | 1411.3 | 1411.2 |
| W1-3 kvar at supply end |   |   | 606.385 | 606.172 | 116.433 | 607.162 | 606.879 | 116.392 | 116.369 | 116.462 | 606.501 | 606.248 | 606.914 | 606.662 | 606.451 |

… (296 more rows and more columns in the original file)

**Sheet: Hourly**

| The design day hour by hour |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 97 F weekday in the second week, Tri-Rivers running. Used to find the heaviest hour and to show how long VR-2 is loaded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hour | E1, kW | E2, kW | W1 gross, kW | W2, kW | Rios, kW | Total, no solar, kW | Solar, lowest seen, kW | Solar, highest seen, kW | Through VR-2, no solar, kW | VR-2, A, no solar | VR-2, A, lowest solar | VR-2, A, highest solar | kvar through VR-2 | ±10% range, A | ±6.25% range, A |
| 0 | 1253.53 | 621.14 | 2399.79 | 1073.16 | 0 | 5347.62 | 0 | 0 | 3252.72 | 157.603 | 157.603 | 157.603 | 124.538 | 219 | 295.65 |
| 1 | 1199.75 | 599.794 | 2308.32 | 1032.17 | 0 | 5140.04 | 0 | 0 | 3128.67 | 151.403 | 151.403 | 151.403 | 71.9316 | 219 | 295.65 |
| 2 | 1173.12 | 585.128 | 2260.02 | 1012.2 | 0 | 5030.46 | 0 | 0 | 3064.49 | 148.212 | 148.212 | 148.212 | 46.5465 | 219 | 295.65 |
| 3 | 1176.97 | 585.365 | 2260.18 | 1008.78 | 0 | 5031.29 | 0 | 0 | 3061.94 | 148.113 | 148.113 | 148.113 | 51.7101 | 219 | 295.65 |
| 4 | 1226.17 | 609.338 | 2348.42 | 1054.12 | 0 | 5238.05 | 0 | 0 | 3186.22 | 154.28 | 154.28 | 154.28 | 97.0281 | 219 | 295.65 |
| 5 | 1377.56 | 684.158 | 2639.46 | 1180.69 | 0 | 5881.87 | 0 | 0 | 3577.85 | 173.877 | 173.877 | 173.877 | 251.855 | 219 | 295.65 |
| 6 | 1653.78 | 822.193 | 3168.8 | 1423.26 | 0 | 7068.04 | 6 | 20 | 4299.98 | 210.385 | 210.108 | 209.462 | 545.958 | 219 | 295.65 |
| 7 | 1954.81 | 973.604 | 3747.38 | 1676.52 | 0 | 8352.31 | 115 | 391 | 5079.84 | 250.176 | 244.907 | 232.285 | 870.317 | 219 | 295.65 |
| 8 | 2154.39 | 1066.2 | 4128.15 | 1851.07 | 0 | 9199.81 | 250 | 833 | 5599.35 | 276.595 | 265.183 | 238.685 | 1067 | 219 | 295.65 |
| 9 | 2276.88 | 1131.16 | 4388.39 | 1959.51 | 0 | 9755.94 | 364 | 1297 | 5945.77 | 294.411 | 277.844 | 235.704 | 1214.2 | 219 | 295.65 |
| 10 | 2364.1 | 1173.12 | 4546.6 | 2032.82 | 0 | 10116.6 | 443 | 1666 | 6162.24 | 305.509 | 285.38 | 230.399 | 1301.87 | 219 | 295.65 |
| 11 | 2413.05 | 1200.6 | 4640.15 | 2072.74 | 0 | 10326.5 | 607 | 2234 | 6287.53 | 312.015 | 284.485 | 211.904 | 1359.62 | 219 | 295.65 |
| 12 | 2420.53 | 1196.85 | 4630.38 | 2080.39 | 0 | 10328.2 | 701 | 2243 | 6283.83 | 311.69 | 279.896 | 211.117 | 1346.06 | 219 | 295.65 |
| 13 | 2463.75 | 1224.22 | 4732.23 | 2112.67 | 0 | 10532.9 | 789 | 2237 | 6411.35 | 318.224 | 282.48 | 217.967 | 1396.94 | 219 | 295.65 |
| 14 | 2489.53 | 1237.1 | 4776.13 | 2138.87 | 240 | 10881.6 | 737 | 2244 | 6476.06 | 321.672 | 288.299 | 221.193 | 1434.16 | 219 | 295.65 |
| 15 | 2504.82 | 1245.05 | 4798.08 | 2156.58 | 480 | 11184.5 | 725 | 2177 | 6512.09 | 323.558 | 290.737 | 226.048 | 1451.93 | 219 | 295.65 |
| 16 | 2456.6 | 1221.92 | 4708.44 | 2113.72 | 480 | 10980.7 | 547 | 1824 | 6388.38 | 317.149 | 292.341 | 235.127 | 1396.77 | 219 | 295.65 |
| 17 | 2326.79 | 1158.86 | 4467.64 | 2000.28 | 480 | 10433.6 | 358 | 1440 | 6057.42 | 300.191 | 283.911 | 235.136 | 1264.57 | 219 | 295.65 |
| 18 | 2052.28 | 1021.14 | 3926.89 | 1766.78 | 480 | 9247.1 | 257 | 964 | 5331.1 | 263.019 | 251.273 | 219.13 | 972.484 | 219 | 295.65 |
| 19 | 1827.57 | 906.677 | 3498.75 | 1575.82 | 240 | 8048.82 | 139 | 547 | 4751.18 | 233.306 | 226.919 | 208.218 | 725.945 | 219 | 295.65 |
| 20 | 1678.9 | 834.183 | 3206.33 | 1441.54 | 240 | 7400.95 | 36 | 108 | 4352.04 | 213.066 | 211.406 | 208.088 | 571.572 | 219 | 295.65 |
| 21 | 1552.64 | 772.395 | 2979.24 | 1334.31 | 240 | 6878.58 | 0 | 0 | 4039.72 | 197.185 | 197.185 | 197.185 | 439.481 | 219 | 295.65 |
| 22 | 1426.1 | 708.63 | 2728.55 | 1225.46 | 0 | 6088.74 | 0 | 0 | 3702.52 | 180.17 | 180.17 | 180.17 | 305.054 | 219 | 295.65 |
| 23 | 1327.97 | 659.196 | 2547.26 | 1140.07 | 0 | 5674.48 | 0 | 0 | 3453.36 | 167.666 | 167.666 | 167.666 | 208.377 | 219 | 295.65 |
| Heaviest total |   |   |   |   |   | 11184.5 |   |   |   |   |   |   |   |   |   |
| at hour |   |   |   |   |   | 15 |   |   |   |   |   |   |   |   |   |
| VR-2 amps here are approximate (line at 118.5 V, losses 2.7% and 250 kvar). The exact figures at 15:00 are on sheet Voltage. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Solar lowest and highest: each hour, weekdays with a maximum of 88 F or more, June 2025 to July 2026, hours with the meter out left out. The lowest at 12:00-19:00 all fell on 14 August 2025. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Load cases**

| Loads at each pole for each case |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Feeder totals come from Load fit; poles by share (Customers). Blue rows define the case. |   |   |   |   |   |   |   |   |   |
| Case | H1 | H2 | H3 | H4 | T | L1 | L2 | H1A | H1+ |
| Description | Heaviest. Second week, no solar | As H1, lowest solar on record | As H1, sunny | First week, Tri-Rivers shut, no solar | Ordinary August weekday, sunny | Lightest. Sunday 9 Aug, 70 F, full sun | Sunday night, 70 F | H1 with Arnold called | H1 with all loads 3% higher |
| Day type | WD | WD | WD | WD | WD | SUN | SUN | WD | WD |
| Hour beginning | 15 | 15 | 15 | 15 | 15 | 13 | 3 | 15 | 15 |
| Day maximum, F | 97 | 97 | 97 | 97 | 83 | 70 | 70 | 97 | 97 |
| Solar, kW | 0 | 725 | 1840 | 0 | 1840 | 2250 | 0 | 0 | 0 |
| Tri-Rivers running (1) or shut down to 60 kW (0) | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 1 |
| Rios Drayage, kW | 480 | 480 | 480 | 480 | 480 | 0 | 0 | 480 | 480 |
| Change at Arnold, kW | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -700 | 0 |
| Load multiplier | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1.03 |
| Feeder totals from Load fit |   |   |   |   |   |   |   |   |   |
| E1 kW | 2504.82 | 2504.82 | 2504.82 | 2504.82 | 2203.14 | 575.24 | 623.782 | 2504.82 | 2579.96 |
| E1 kvar | 1129.18 | 1129.18 | 1129.18 | 1129.18 | 994.481 | 219.091 | 236.13 | 1129.18 | 1163.05 |
| E2 kW | 1245.05 | 1245.05 | 1245.05 | 1245.05 | 1098.86 | 286.845 | 309.282 | 1245.05 | 1282.4 |
| E2 kvar | 526.17 | 526.17 | 526.17 | 526.17 | 465.363 | 103.622 | 109.898 | 526.17 | 541.955 |
| W1 gross kW | 4798.08 | 4798.08 | 4798.08 | 4798.08 | 4235.32 | 1100.66 | 1186.88 | 4798.08 | 4942.02 |
| W1 kvar | 1944.58 | 1944.58 | 1944.58 | 1944.58 | 1717.17 | 376.37 | 402.858 | 1944.58 | 2002.91 |
| W2 kW | 2156.58 | 2156.58 | 2156.58 | 2156.58 | 1896.71 | 490.229 | 531.708 | 2156.58 | 2221.28 |
| W2 kvar | 909.576 | 909.576 | 909.576 | 909.576 | 798.522 | 171.48 | 187.799 | 909.576 | 936.864 |
| kW at each pole (solar netted at W12) |   |   |   |   |   |   |   |   |   |
| E11 kW | 910.157 | 910.157 | 910.157 | 910.157 | 800.538 | 209.02 | 226.659 | 910.157 | 937.461 |
| E12 kW | 926.207 | 926.207 | 926.207 | 926.207 | 814.656 | 212.706 | 230.656 | 926.207 | 953.993 |
| E13 kW | 668.455 | 668.455 | 668.455 | 668.455 | 587.947 | 153.513 | 166.467 | 668.455 | 688.509 |
| E21 kW | 500.507 | 500.507 | 500.507 | 500.507 | 441.74 | 115.311 | 124.331 | 500.507 | 515.522 |
| E22 kW | 399.066 | 399.066 | 399.066 | 399.066 | 352.21 | 91.9403 | 99.132 | 399.066 | 411.038 |
| E23 kW | 345.474 | 345.474 | 345.474 | 345.474 | 304.91 | 79.5934 | 85.8193 | 345.474 | 355.839 |
| W24 kW | 480 | 480 | 480 | 480 | 480 | 0 | 0 | 480 | 480 |
| W23 kW | 442.571 | 442.571 | 442.571 | 442.571 | 389.242 | 100.604 | 109.117 | 442.571 | 455.848 |
| W22 kW | 855.573 | 855.573 | 855.573 | 855.573 | 752.478 | 194.487 | 210.943 | 855.573 | 881.24 |
| W21 kW | 858.435 | 858.435 | 858.435 | 858.435 | 754.995 | 195.137 | 211.649 | 858.435 | 884.188 |
| W11 kW | 1995.13 | 1995.13 | 1995.13 | 1378.81 | 1761.13 | 362.532 | 386.229 | 1295.13 | 2054.98 |
| W12 kW | 1394.9 | 669.9 | -445.1 | 1394.9 | -608.705 | -1930.01 | 345.05 | 1394.9 | 1436.75 |
| W13 kW | 1408.05 | 1408.05 | 1408.05 | 1408.05 | 1242.9 | 323.002 | 348.303 | 1408.05 | 1450.29 |
| Total, kW | 11184.5 | 10459.5 | 9344.53 | 10568.2 | 8074.04 | 107.833 | 2544.35 | 10484.5 | 11505.7 |
| kvar at each pole (before capacitors) |   |   |   |   |   |   |   |   |   |
| E11 kvar | 413.68 | 413.68 | 413.68 | 413.68 | 364.333 | 80.2652 | 86.5074 | 413.68 | 426.091 |
| E12 kvar | 438.93 | 438.93 | 438.93 | 438.93 | 386.571 | 85.1643 | 91.7875 | 438.93 | 452.098 |
| E13 kvar | 276.567 | 276.567 | 276.567 | 276.567 | 243.577 | 53.6616 | 57.8349 | 276.567 | 284.865 |
| E21 kvar | 180.978 | 180.978 | 180.978 | 180.978 | 160.063 | 35.6409 | 37.7999 | 180.978 | 186.407 |
| E22 kvar | 188.381 | 188.381 | 188.381 | 188.381 | 166.611 | 37.0989 | 39.3462 | 188.381 | 194.032 |
| E23 kvar | 156.812 | 156.812 | 156.812 | 156.812 | 138.69 | 30.8818 | 32.7525 | 156.812 | 161.516 |
| W24 kvar | 97.4682 | 97.4682 | 97.4682 | 97.4682 | 97.4682 | 0 | 0 | 97.4682 | 97.4682 |
| W23 kvar | 202.221 | 202.221 | 202.221 | 202.221 | 177.531 | 38.1242 | 41.7524 | 202.221 | 208.287 |
| W22 kvar | 349.419 | 349.419 | 349.419 | 349.419 | 306.757 | 65.8751 | 72.1443 | 349.419 | 359.902 |
| W21 kvar | 357.937 | 357.937 | 357.937 | 357.937 | 314.234 | 67.4808 | 73.9029 | 357.937 | 368.675 |
| W11 kvar | 863.802 | 863.802 | 863.802 | 565.21 | 762.788 | 132.831 | 140.134 | 565.603 | 889.716 |
| W12 kvar | 480.769 | 480.769 | 480.769 | 480.769 | 424.548 | 93.0523 | 99.6009 | 480.769 | 495.192 |
| W13 kvar | 600.004 | 600.004 | 600.004 | 600.004 | 529.839 | 116.13 | 124.303 | 600.004 | 618.005 |
| Total, kvar | 4606.97 | 4606.97 | 4606.97 | 4308.38 | 4073.01 | 836.206 | 897.865 | 4308.77 | 4742.25 |
| Secondary drop used, V (OS-12, 3.2) | 3 | 3 | 3 | 3 | 2.709 | 1 | 1 | 3 | 3 |
| Solar at zero in H1: the plant is one interconnection and can trip or cloud over at any hour, and it cannot be called on. OS-12 asks for the heaviest load that can be expected. |   |   |   |   |   |   |   |   |   |
| Tri-Rivers shuts down 27 July to 7 August and starts again Monday 10 August, so H1 can only occur from 10 August. L1 uses Sunday 9 August (or the 2nd). |   |   |   |   |   |   |   |   |   |
| Solar is at unity power factor. No load is added for growth. Case T uses 1,840 kW, about the middle value for 15:00 on hot days, and a drop between 1.0 and 3.0 V in proportion to load. |   |   |   |   |   |   |   |   |   |

**Sheet: Load fit**

| Load by hour against the day's highest temperature |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For each hour: straight line through the 2026 hours marked 1 on sheet SCADA. Load = intercept + slope x day maximum temperature. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Design maximum temperature, F (OS-12, 2.1) |   |   |   |   |   | 97 |   |   |   |   |   |   |   |   |   |
| Weekdays (Monday to Friday, holidays left out) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hour | E1 kW<br>slope | E1 kvar<br>slope | E2 kW<br>slope | E2 kvar<br>slope | W1 gross kW<br>slope | W1 kvar<br>slope | W2 kW<br>slope | W2 kvar<br>slope | E1 kW<br>intercept | E1 kvar<br>intercept | E2 kW<br>intercept | E2 kvar<br>intercept | W1 gross kW<br>intercept | W1 kvar<br>intercept | W2 kW<br>intercept |
| 0 | 10.7469 | 4.9415 | 5.1576 | 2.1544 | 20.2832 | 8.2552 | 9.0119 | 3.8828 | 211.082 | 87.7156 | 120.851 | 54.495 | 432.32 | 171.766 | 199 |
| 1 | 10.133 | 4.5381 | 5.093 | 2.1578 | 19.597 | 7.9889 | 8.8016 | 3.7659 | 216.855 | 101.57 | 105.768 | 45.6084 | 407.41 | 158.908 | 178.416 |
| 2 | 9.8405 | 4.5109 | 4.8611 | 2.0124 | 19.1886 | 7.8186 | 8.6574 | 3.6542 | 218.591 | 91.5955 | 113.604 | 52.2276 | 398.728 | 157.44 | 172.423 |
| 3 | 10.0226 | 4.5338 | 4.8931 | 2.0964 | 19.1739 | 7.9692 | 8.5298 | 3.7291 | 204.782 | 91.4234 | 110.73 | 45.7894 | 400.317 | 146.416 | 181.387 |
| 4 | 10.419 | 4.8341 | 5.0817 | 2.1476 | 19.6007 | 8.0479 | 8.9945 | 3.8664 | 215.523 | 86.84 | 116.417 | 49.912 | 447.156 | 171.146 | 181.655 |
| 5 | 11.7516 | 5.3818 | 5.6998 | 2.4222 | 22.2165 | 8.919 | 9.9918 | 4.1055 | 237.657 | 101.181 | 131.281 | 55.7713 | 484.454 | 201.959 | 211.486 |
| 6 | 14.2535 | 6.4883 | 6.9237 | 2.9302 | 26.8973 | 10.6628 | 12.2239 | 5.1327 | 271.193 | 117.505 | 150.589 | 64.7037 | 559.759 | 245.716 | 237.548 |
| 7 | 16.7442 | 7.5293 | 8.2599 | 3.6401 | 31.5975 | 12.9559 | 14.2314 | 6.0329 | 330.615 | 151.026 | 172.398 | 62.7618 | 682.422 | 264.615 | 296.073 |
| 8 | 18.3466 | 8.4595 | 8.7642 | 3.6479 | 34.8807 | 13.6709 | 15.8645 | 6.5266 | 374.773 | 154.916 | 216.07 | 97.7348 | 744.72 | 338.006 | 312.209 |
| 9 | 19.3032 | 8.8805 | 9.4088 | 3.9669 | 37.5063 | 15.1175 | 16.8131 | 6.931 | 404.471 | 167.782 | 218.504 | 95.1695 | 750.276 | 307.866 | 328.639 |
| 10 | 19.9959 | 9.1935 | 9.7156 | 4.1563 | 38.5186 | 15.3061 | 17.2399 | 7.2812 | 424.501 | 177.064 | 230.707 | 95.331 | 810.295 | 351.817 | 360.548 |
| 11 | 20.4893 | 9.2151 | 10.0102 | 4.273 | 39.3612 | 16.1168 | 17.4126 | 7.2898 | 425.586 | 195.389 | 229.612 | 94.9308 | 822.115 | 318.005 | 383.72 |
| 12 | 20.8284 | 9.2493 | 9.8141 | 4.1369 | 39.0693 | 15.5487 | 17.8694 | 7.5969 | 400.183 | 193.23 | 244.888 | 106.048 | 840.655 | 357.748 | 347.058 |
| 13 | 20.9652 | 9.2245 | 10.2196 | 4.4258 | 39.6954 | 15.6293 | 17.7484 | 7.335 | 430.128 | 212.665 | 232.918 | 91.7069 | 881.777 | 391.598 | 391.084 |
| 14 | 21.1203 | 9.3493 | 10.2589 | 4.3218 | 40.1295 | 16.0837 | 18.1967 | 7.7192 | 440.855 | 214.714 | 241.993 | 105.046 | 883.567 | 373.382 | 373.791 |
| 15 | 21.5483 | 9.6212 | 10.4419 | 4.3433 | 40.1969 | 16.2429 | 18.5618 | 7.9325 | 414.629 | 195.923 | 232.18 | 104.866 | 898.983 | 369.016 | 356.088 |
| 16 | 20.6921 | 9.3641 | 10.0698 | 4.2512 | 38.999 | 15.7528 | 17.7509 | 7.2984 | 449.464 | 202.223 | 245.154 | 106.55 | 925.534 | 379.172 | 391.88 |
| 17 | 19.7677 | 8.8188 | 9.7147 | 4.1736 | 37.6418 | 15.355 | 16.9999 | 7.1073 | 409.327 | 192.356 | 216.532 | 88.3736 | 816.385 | 321.477 | 351.284 |
| 18 | 17.4833 | 7.6365 | 8.6124 | 3.654 | 32.6689 | 13.4666 | 15.0982 | 6.3447 | 356.408 | 181.732 | 185.737 | 80.0318 | 758.004 | 290.004 | 302.259 |
| 19 | 15.6041 | 6.9761 | 7.4674 | 3.108 | 29.1478 | 11.7773 | 13.6458 | 5.5882 | 313.981 | 147.266 | 182.336 | 82.1338 | 671.412 | 270.074 | 252.18 |
| 20 | 14.399 | 6.5152 | 6.9427 | 2.9535 | 26.5255 | 10.8226 | 12.3182 | 5.1731 | 282.195 | 126.913 | 160.739 | 67.2983 | 633.362 | 250.242 | 246.674 |
| 21 | 13.3194 | 6.1182 | 6.4739 | 2.7483 | 25.189 | 10.0534 | 11.3022 | 4.7885 | 260.655 | 109.627 | 144.423 | 61.2397 | 535.904 | 227.175 | 237.994 |
| 22 | 12.0744 | 5.3966 | 5.935 | 2.4947 | 22.6622 | 9.1311 | 10.3829 | 4.3886 | 254.888 | 120.809 | 132.932 | 57.9808 | 530.317 | 218.004 | 218.317 |
| 23 | 11.4334 | 5.1222 | 5.4831 | 2.3151 | 21.5816 | 8.838 | 9.7438 | 4.1052 | 218.93 | 101.477 | 127.333 | 55.2465 | 453.842 | 177.681 | 194.917 |
| Sundays |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hour | E1 kW<br>slope | E1 kvar<br>slope | E2 kW<br>slope | E2 kvar<br>slope | W1 gross kW<br>slope | W1 kvar<br>slope | W2 kW<br>slope | W2 kvar<br>slope | E1 kW<br>intercept | E1 kvar<br>intercept | E2 kW<br>intercept | E2 kvar<br>intercept | W1 gross kW<br>intercept | W1 kvar<br>intercept | W2 kW<br>intercept |
| 0 | 2.4662 | 1.0133 | 1.3954 | 0.4562 | 6.3865 | 1.8106 | 2.8066 | 1.0265 | 497.554 | 183.014 | 233.338 | 86.5275 | 813.052 | 306.582 | 369.236 |
| 1 | 2.5705 | 0.9061 | 1.4731 | 0.5012 | 5.4706 | 1.5987 | 2.4988 | 0.9263 | 467.493 | 181.973 | 216.336 | 78.3997 | 840.37 | 307.307 | 374.263 |
| 2 | 3.152 | 1.0636 | 1.4309 | 0.5346 | 5.4574 | 1.8067 | 2.6577 | 1.0356 | 407.678 | 165.379 | 215.232 | 74.7174 | 821.681 | 282.724 | 352.969 |
| 3 | 2.6081 | 1.0591 | 1.3065 | 0.5017 | 5.1386 | 1.585 | 2.2342 | 0.781 | 441.214 | 161.995 | 217.831 | 74.7777 | 827.18 | 291.907 | 375.317 |
| 4 | 2.7038 | 0.9155 | 1.2599 | 0.5988 | 4.4611 | 1.4973 | 2.7138 | 1.236 | 432.014 | 172.887 | 221.491 | 67.129 | 873.38 | 298.053 | 337.537 |
| 5 | 3.0252 | 1.1319 | 1.2106 | 0.436 | 5.2941 | 2.1603 | 2.5386 | 0.892 | 407.803 | 156.212 | 225.299 | 79.8151 | 813.072 | 248.344 | 351.893 |
| 6 | 2.5793 | 0.9975 | 1.3055 | 0.4384 | 5.2565 | 1.7538 | 2.3353 | 0.8455 | 419.363 | 158.204 | 206.074 | 75.2055 | 770.602 | 262.655 | 346.924 |
| 7 | 2.2826 | 0.8886 | 1.207 | 0.3572 | 5.4166 | 1.7257 | 2.2107 | 0.7669 | 430.336 | 160.632 | 208.339 | 80.8306 | 735.462 | 258.08 | 348.042 |
| 8 | 2.5405 | 0.8886 | 1.2285 | 0.5446 | 5.1045 | 1.5912 | 2.1697 | 0.6849 | 398.155 | 157.965 | 201.519 | 63.0735 | 738.336 | 261.572 | 342.841 |
| 9 | 2.237 | 0.7577 | 1.2374 | 0.4859 | 5.3493 | 2.1682 | 2.3897 | 0.6913 | 424.169 | 167.752 | 200.971 | 68.3013 | 721.217 | 216.541 | 322.96 |
| 10 | 2.5082 | 0.9522 | 1.211 | 0.4454 | 5.1167 | 1.69 | 2.2807 | 0.7817 | 402.511 | 153.185 | 203.094 | 71.3126 | 734.602 | 254.205 | 333.324 |
| 11 | 2.3356 | 0.6731 | 1.1327 | 0.3732 | 4.6102 | 1.4328 | 2.2917 | 0.8543 | 414.738 | 174.98 | 208.404 | 77.621 | 777.377 | 275.578 | 331.519 |
| 12 | 2.4439 | 0.9006 | 1.2343 | 0.3346 | 4.5692 | 1.4999 | 2.3375 | 0.7592 | 404.932 | 155.667 | 200.222 | 79.3945 | 780.51 | 269.758 | 329.5 |
| 13 | 2.493 | 0.8881 | 1.2925 | 0.3059 | 4.6272 | 1.5124 | 2.3195 | 0.8908 | 400.726 | 156.921 | 196.366 | 82.2102 | 776.757 | 270.504 | 327.864 |
| 14 | 2.3401 | 0.7009 | 1.3136 | 0.4396 | 5.098 | 1.4726 | 2.034 | 0.9411 | 416.454 | 172.659 | 193.418 | 71.2757 | 740.774 | 272.541 | 352.514 |
| 15 | 2.4329 | 0.6645 | 1.3808 | 0.553 | 4.6558 | 1.4965 | 2.6247 | 0.8917 | 419.986 | 178.842 | 194.765 | 64.2315 | 799.794 | 280.028 | 314.966 |
| 16 | 2.3128 | 1.0049 | 1.4234 | 0.4778 | 5.4691 | 2.1697 | 2.0721 | 0.747 | 439.738 | 157.106 | 197.163 | 72.5408 | 752.986 | 230.925 | 368.862 |
| 17 | 2.3279 | 0.6887 | 1.1339 | 0.4269 | 5.5068 | 1.6785 | 2.3485 | 0.8956 | 437.689 | 181.143 | 220.141 | 76.4651 | 750.872 | 270.048 | 347.113 |
| 18 | 2.5144 | 0.7942 | 1.299 | 0.5053 | 5.2117 | 1.9 | 2.1982 | 0.9078 | 435.509 | 178.152 | 213.095 | 72.6549 | 795.461 | 258.301 | 367.795 |
| 19 | 2.3955 | 0.8881 | 1.3916 | 0.4897 | 5.5828 | 1.9892 | 2.3178 | 0.7115 | 456.247 | 174.087 | 211.063 | 76.1593 | 787.839 | 262.206 | 369.416 |
| 20 | 2.7754 | 0.9723 | 1.2724 | 0.3768 | 6.0761 | 1.7439 | 2.546 | 0.9476 | 436.994 | 173.314 | 226.654 | 86.3315 | 772.375 | 289.947 | 360.462 |
| 21 | 2.5093 | 0.809 | 1.2571 | 0.513 | 5.4667 | 1.8096 | 2.5837 | 0.9833 | 471.747 | 191.039 | 233.972 | 78.6208 | 841.428 | 288.659 | 367.765 |
| 22 | 2.6927 | 1.0109 | 1.3048 | 0.4682 | 6.3788 | 2.4142 | 2.6438 | 1.0243 | 480.568 | 184.874 | 239.966 | 85.396 | 810.169 | 255.825 | 382.755 |
| 23 | 2.9749 | 1.1792 | 1.4508 | 0.6173 | 5.228 | 1.8274 | 3.0554 | 0.8977 | 479.689 | 177.411 | 241.714 | 78.1432 | 952.482 | 318.898 | 368.705 |
| Scatter about the line, 15:00 weekday (standard error, kW) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | E1 kW | E1 kvar | E2 kW | E2 kvar | W1 gross kW | W1 kvar | W2 kW | W2 kvar |   |   |   |   |   |   |   |
|   | 24.3244 | 13.3867 | 13.0955 | 7.0329 | 49.2708 | 20.3708 | 23.3598 | 12.4583 |   |   |   |   |   |   |   |
| Test of the line outside its own data: 23 June 2025, 96.4 F, 15:00. Feeder E1 recorded (customers unchanged since): |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Recorded | 2490 | From line | 2491.89 | kW |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Customers**

| Sharing of feeder load among poles |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each feeder total is shared in proportion to June 2026 billing demand (kW) and the kvar that goes with it. |   |   |   |   |   |   |   |   |   |   |
| Account | Customer | Pole | Feeder | June 2026 demand, kW | Power factor | kvar | DETC boost | Share of feeder kW | Share of feeder kvar | Metering |
| 1011 | Lakefront Tempered Glass | E11 | E1 | 964 | 0.91 | 439.211 | 0 | 0.3634 | 0.3664 | Primary |
| 1014 | Dorr Galvanizing | E12 | E1 | 664 | 0.9 | 321.59 | 0 | 0.2503 | 0.2682 | Secondary |
| 1016 | Corrigan Pattern &amp; Foundry Supply | E12 | E1 | 317 | 0.91 | 144.429 | 0 | 0.1195 | 0.1205 | Secondary |
| 1019 | Great Black Swamp Coatings | E13 | E1 | 449 | 0.92 | 191.273 | 0 | 0.1692 | 0.1595 | Secondary |
| 1022 | Northwest Tool Crib | E13 | E1 | 259 | 0.93 | 102.363 | 0 | 0.0976 | 0.0854 | Secondary |
| 1103 | Harbor Light Bakery | E21 | E2 | 523 | 0.94 | 189.824 | 0 | 0.402 | 0.344 | Secondary |
| 1107 | Summit Corrugated | E22 | E2 | 283 | 0.91 | 128.939 | 0 | 0.2175 | 0.2336 | Secondary |
| 1108 | Ironbound Fabricators | E22 | E2 | 134 | 0.89 | 68.6502 | 0 | 0.103 | 0.1244 | Secondary |
| 1112 | Millrace Plastics | E23 | E2 | 361 | 0.91 | 164.476 | 0.025 | 0.2775 | 0.298 | Secondary |
| 2003 | Arnold Cold Storage | W11 | W1 | 968 | 0.92 | 412.366 | 0 | 0.1895 | 0.1993 | Secondary |
| 2005 | Tri-Rivers Stamping | W11 | W1 | 720 | 0.9 | 348.712 | 0 | 0.141 | 0.1685 | Secondary |
| 2006 | Maumee Bay Linen Service | W11 | W1 | 436 | 0.94 | 158.247 | 0 | 0.0854 | 0.0765 | Secondary |
| 2009 | Glass City Logistics (gross of solar) | W12 | W1 | 797 | 0.95 | 261.961 | 0 | 0.156 | 0.1266 | Secondary |
| 2010 | Keeler Beverage Distributing | W12 | W1 | 688 | 0.94 | 249.711 | 0 | 0.1347 | 0.1207 | Secondary |
| 2014 | Buckeye Precision Forge | W13 | W1 | 1499 | 0.92 | 638.571 | 0 | 0.2935 | 0.3086 | Primary |
| 2102 | Fallen Timbers Machine | W21 | W2 | 513 | 0.91 | 233.73 | 0.025 | 0.2269 | 0.2458 | Secondary |
| 2104 | Paragon Label &amp; Film | W21 | W2 | 387 | 0.94 | 140.462 | 0 | 0.1712 | 0.1477 | Secondary |
| 2107 | Erie Marsh Produce | W22 | W2 | 547 | 0.93 | 216.188 | 0 | 0.2419 | 0.2274 | Secondary |
| 2110 | Swan Works Assembly | W22 | W2 | 350 | 0.92 | 149.099 | 0 | 0.1548 | 0.1568 | Secondary |
| 2113 | Hensler Pump &amp; Seal | W23 | W2 | 464 | 0.91 | 211.405 | 0 | 0.2052 | 0.2223 | Secondary |
| Not in the table: 2105 Paxton Extrusion, closed 21 Nov 2025. 2116 Rios Drayage (W24), new on 3 Aug 2026, is entered by itself in Load cases at 480 kW, 0.98 power factor. |   |   |   |   |   |   |   |   |   |   |
| Check on pole W23: when it was carried from E2 on 7-9 July 2026, E2 rose and W2 fell by about 430 to 450 kW at 15:00. The share above gives 443 kW at 97 F. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Network**

| Line sections in the outage arrangement |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From System Data Book, sheets Line sections and Conductor. Listed outward from the East Bus. |   |   |   |   |   |   |   |   |   |
| Section | Supply end | Far end | Conductor | Length, ft | R, ohm/mi | X, ohm/mi | R, ohm | X, ohm | Rating, A |
| E1-1 | EB | E11 | 336.4 ACSR 26/7 | 2150 | 0.306 | 0.627 | 0.1246 | 0.2553 | 530 |
| E1-2 | E11 | E12 | 336.4 ACSR 26/7 | 3600 | 0.306 | 0.627 | 0.2086 | 0.4275 | 530 |
| E1-3 | E12 | E13 | 4/0 ACSR 6/1 | 3900 | 0.592 | 0.712 | 0.4373 | 0.5259 | 340 |
| E2-1 | EB | E21 | 336.4 ACSR 26/7 | 2650 | 0.306 | 0.627 | 0.1536 | 0.3147 | 530 |
| E2-2 | E21 | E22 | 336.4 ACSR 26/7 | 3850 | 0.306 | 0.627 | 0.2231 | 0.4572 | 530 |
| E2-3 | E22 | E23 | 336.4 ACSR 26/7 | 3050 | 0.306 | 0.627 | 0.1768 | 0.3622 | 530 |
| TIE-7 | E23 | W24 | 336.4 ACSR 26/7 | 1120 | 0.306 | 0.627 | 0.0649 | 0.133 | 530 |
| W2-4 | W24 | W23 | 336.4 ACSR 26/7 | 1650 | 0.306 | 0.627 | 0.0956 | 0.1959 | 530 |
| VR-2 | W23 | VR-2 S | regulator | - | - | - | - | - | - |
| W2-3 | VR-2 S | W22 | 4/0 ACSR 6/1 | 1840 | 0.592 | 0.712 | 0.2063 | 0.2481 | 340 |
| W2-2 | W22 | W21 | 4/0 ACSR 6/1 | 2060 | 0.592 | 0.712 | 0.231 | 0.2778 | 340 |
| W2-1 | W21 | WB | 4/0 ACSR 6/1 | 1380 | 0.592 | 0.712 | 0.1547 | 0.1861 | 340 |
| W1-1 | WB | W11 | 336.4 ACSR 26/7 | 2400 | 0.306 | 0.627 | 0.1391 | 0.285 | 530 |
| W1-2 | W11 | W12 | 336.4 ACSR 26/7 | 3050 | 0.306 | 0.627 | 0.1768 | 0.3622 | 530 |
| W1-3 | W12 | W13 | 336.4 ACSR 26/7 | 3450 | 0.306 | 0.627 | 0.1999 | 0.4097 | 530 |
| VR-2: series impedance neglected. VR-2 stands one span from W23, so its L bushing is taken as pole W23. |   |   |   |   |   |   |   |   |   |

**Sheet: SCADA**

| Hourly records and how they were cleaned |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to M: file 03 as exported. Columns N to U: formulas. Columns V to X: 1 = hour used in the load fit, 0 = left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| timestamp | OAT\_F | E1\_kW | E1\_kvar | E2\_kW | E2\_kvar | CE2\_closed | W1\_kW | W1\_kvar | W2\_kW | W2\_kvar | CW2\_closed | PV2009\_kW | Hour | Day type | Day max, F |
| 2025-06-01 | 56.5 | 643 | 240 | 318 | 112 | 0 | 1128 | -221 | 607 | 214 | 0 | 0 | 0 | SUN | 69.7 |
| 2025-06-01 01:00 | 54.7 | 626 | 239 | 310 | 110 | 0 | 1091 | -229 | 583 | 206 | 0 | 0 | 1 | SUN | 69.7 |
| 2025-06-01 02:00 | 53.3 | 618 | 234 | 302 | 109 | 0 | 1076 | -230 | 571 | 201 | 0 | 0 | 2 | SUN | 69.7 |
| 2025-06-01 03:00 | 52.4 | 602 | 226 | 296 | 105 | 0 | 1047 | -244 | 565 | 199 | 0 | 0 | 3 | SUN | 69.7 |
| 2025-06-01 04:00 | 52.1 | 599 | 225 | 298 | 105 | 0 | 1039 | -249 | 562 | 197 | 0 | 0 | 4 | SUN | 69.7 |
| 2025-06-01 05:00 | 52.4 | 604 | 227 | 300 | 107 | 0 | 1051 | -241 | 568 | 202 | 0 | 0 | 5 | SUN | 69.7 |
| 2025-06-01 06:00 | 53.3 | 576 | 218 | 288 | 103 | 0 | 993 | -254 | 547 | 191 | 0 | 16 | 6 | SUN | 69.7 |
| 2025-06-01 07:00 | 54.7 | 569 | 217 | 280 | 100 | 0 | 708 | -260 | 535 | 190 | 0 | 294 | 7 | SUN | 69.7 |
| 2025-06-01 08:00 | 56.5 | 559 | 214 | 277 | 99 | 0 | 141 | -262 | 526 | 183 | 0 | 842 | 8 | SUN | 69.7 |
| 2025-06-01 09:00 | 58.6 | 555 | 211 | 275 | 98 | 0 | -10 | -274 | 518 | 183 | 0 | 984 | 9 | SUN | 69.7 |
| 2025-06-01 10:00 | 60.9 | 556 | 210 | 276 | 99 | 0 | -369 | -267 | 522 | 182 | 0 | 1346 | 10 | SUN | 69.7 |
| 2025-06-01 11:00 | 63.2 | 557 | 210 | 275 | 98 | 0 | -1201 | -262 | 530 | 189 | 0 | 2179 | 11 | SUN | 69.7 |
| 2025-06-01 12:00 | 65.3 | 559 | 213 | 280 | 101 | 0 | -400 | -272 | 527 | 187 | 0 | 1373 | 12 | SUN | 69.7 |
| 2025-06-01 13:00 | 67.2 | 562 | 218 | 277 | 98 | 0 | -974 | -269 | 524 | 187 | 0 | 1954 | 13 | SUN | 69.7 |
| 2025-06-01 14:00 | 68.6 | 552 | 210 | 277 | 98 | 0 | -773 | -268 | 529 | 190 | 0 | 1744 | 14 | SUN | 69.7 |
| 2025-06-01 15:00 | 69.4 | 568 | 215 | 283 | 103 | 0 | -729 | -255 | 540 | 193 | 0 | 1724 | 15 | SUN | 69.7 |
| 2025-06-01 16:00 | 69.7 | 581 | 222 | 291 | 104 | 0 | -441 | -255 | 539 | 192 | 0 | 1453 | 16 | SUN | 69.7 |
| 2025-06-01 17:00 | 69.4 | 578 | 220 | 287 | 103 | 0 | 45 | -255 | 548 | 191 | 0 | 979 | 17 | SUN | 69.7 |
| 2025-06-01 18:00 | 68.6 | 595 | 223 | 291 | 105 | 0 | 89 | -256 | 555 | 196 | 0 | 943 | 18 | SUN | 69.7 |
| 2025-06-01 19:00 | 67.2 | 604 | 232 | 299 | 107 | 0 | 574 | -243 | 565 | 196 | 0 | 470 | 19 | SUN | 69.7 |
| 2025-06-01 20:00 | 65.3 | 621 | 240 | 304 | 107 | 0 | 958 | -233 | 573 | 200 | 0 | 108 | 20 | SUN | 69.7 |
| 2025-06-01 21:00 | 63.2 | 622 | 234 | 308 | 109 | 0 | 1091 | -229 | 583 | 206 | 0 | 0 | 21 | SUN | 69.7 |
| 2025-06-01 22:00 | 60.9 | 647 | 245 | 317 | 112 | 0 | 1138 | -211 | 602 | 210 | 0 | 0 | 22 | SUN | 69.7 |
| 2025-06-01 23:00 | 58.6 | 667 | 249 | 329 | 118 | 0 | 1165 | -202 | 631 | 226 | 0 | 0 | 23 | SUN | 69.7 |
| 2025-06-02 | 60.9 | 1013 | 463 | 494 | 210 | 0 | 1747 | 113 | 942 | 397 | 0 | 0 | 0 | WD | 76.2 |
| 2025-06-02 01:00 | 58.8 | 972 | 445 | 475 | 203 | 0 | 1656 | 64 | 912 | 381 | 0 | 0 | 1 | WD | 76.2 |
| 2025-06-02 02:00 | 57.1 | 946 | 430 | 466 | 199 | 0 | 1627 | 61 | 893 | 380 | 0 | 0 | 2 | WD | 76.2 |
| 2025-06-02 03:00 | 56.1 | 944 | 424 | 464 | 197 | 0 | 1624 | 58 | 883 | 369 | 0 | 0 | 3 | WD | 76.2 |
| 2025-06-02 04:00 | 55.8 | 985 | 444 | 487 | 205 | 0 | 1695 | 84 | 919 | 385 | 0 | 0 | 4 | WD | 76.2 |
| 2025-06-02 05:00 | 56.1 | 1115 | 501 | 550 | 237 | 0 | 1899 | 172 | 1032 | 432 | 0 | 0 | 5 | WD | 76.2 |
| 2025-06-02 06:00 | 57.1 | 1346 | 614 | 652 | 277 | 0 | 2297 | 320 | 1247 | 528 | 0 | 15 | 6 | WD | 76.2 |
| 2025-06-02 07:00 | 58.8 | 1587 | 720 | 777 | 330 | 0 | 2358 | 489 | 1470 | 619 | 0 | 369 | 7 | WD | 76.2 |
| 2025-06-02 08:00 | 60.9 | 1754 | 783 | 853 | 356 | 0 | 2153 | 622 | 1617 | 83 | 1 | 846 | 8 | WD | 76.2 |
| 2025-06-02 09:00 | 63.3 | 1825 | 820 | 900 | 382 | 0 | 1889 | 693 | 1730 | 124 | 1 | 1280 | 9 | WD | 76.2 |
| 2025-06-02 10:00 | 66 | 1928 | 868 | 946 | 405 | 0 | 1595 | 728 | 1788 | 147 | 1 | 1689 | 10 | WD | 76.2 |
| 2025-06-02 11:00 | 68.6 | 1961 | 892 | 958 | 408 | 0 | 1766 | 774 | 1813 | 161 | 1 | 1607 | 11 | WD | 76.2 |
| 2025-06-02 12:00 | 71.1 | 1956 | 882 | 954 | 403 | 0 | 1472 | 769 | 1820 | 170 | 1 | 1882 | 12 | WD | 76.2 |
| 2025-06-02 13:00 | 73.2 | 1965 | 889 | 979 | 414 | 0 | 1322 | 797 | 1843 | 174 | 1 | 2095 | 13 | WD | 76.2 |
| 2025-06-02 14:00 | 74.8 | 2022 | 907 | 986 | 417 | 0 | 1367 | 796 | 1865 | 186 | 1 | 2081 | 14 | WD | 76.2 |
| 2025-06-02 15:00 | 75.8 | 2032 | 935 | 994 | 416 | 0 | 1531 | 817 | 1871 | 189 | 1 | 1940 | 15 | WD | 76.2 |
| 2025-06-02 16:00 | 76.2 | 1991 | 885 | 976 | 416 | 0 | 1749 | 777 | 1861 | 181 | 1 | 1690 | 16 | WD | 76.2 |
| 2025-06-02 17:00 | 75.8 | 1864 | 853 | 926 | 386 | 0 | 1794 | 704 | 1751 | 131 | 1 | 1437 | 17 | WD | 76.2 |
| 2025-06-02 18:00 | 74.8 | 1666 | 759 | 806 | 340 | 0 | 2033 | 555 | 1542 | 53 | 1 | 819 | 18 | WD | 76.2 |
| 2025-06-02 19:00 | 73.2 | 1487 | 669 | 726 | 311 | 0 | 2048 | 441 | 1371 | -24 | 1 | 505 | 19 | WD | 76.2 |
| 2025-06-02 20:00 | 71.1 | 1342 | 608 | 660 | 281 | 0 | 2237 | 331 | 1255 | -65 | 1 | 92 | 20 | WD | 76.2 |
| 2025-06-02 21:00 | 68.6 | 1248 | 559 | 615 | 260 | 0 | 2164 | 282 | 1167 | -106 | 1 | 0 | 21 | WD | 76.2 |
| 2025-06-02 22:00 | 66 | 1146 | 528 | 566 | 237 | 0 | 1996 | 199 | 1076 | -152 | 1 | 0 | 22 | WD | 76.2 |
| 2025-06-02 23:00 | 63.3 | 1058 | 476 | 522 | 225 | 0 | 1840 | 141 | 1000 | -181 | 1 | 0 | 23 | WD | 76.2 |
| 2025-06-03 | 60.4 | 987 | 441 | 481 | 206 | 0 | 1686 | 86 | 925 | 384 | 0 | 0 | 0 | WD | 72.5 |
| 2025-06-03 01:00 | 58.7 | 947 | 429 | 459 | 198 | 0 | 1613 | 52 | 875 | 368 | 0 | 0 | 1 | WD | 72.5 |
| 2025-06-03 02:00 | 57.4 | 934 | 424 | 447 | 192 | 0 | 1577 | 37 | 861 | 365 | 0 | 0 | 2 | WD | 72.5 |
| 2025-06-03 03:00 | 56.6 | 933 | 424 | 454 | 194 | 0 | 1573 | 35 | 861 | 362 | 0 | 0 | 3 | WD | 72.5 |
| 2025-06-03 04:00 | 56.3 | 973 | 438 | 470 | 200 | 0 | 1646 | 62 | 898 | 381 | 0 | 0 | 4 | WD | 72.5 |
| 2025-06-03 05:00 | 56.6 | 1089 | 488 | 524 | 220 | 0 | 1844 | 155 | 1003 | 428 | 0 | 0 | 5 | WD | 72.5 |
| 2025-06-03 06:00 | 57.4 | 1306 | 595 | 629 | 263 | 0 | 2189 | 283 | 1198 | 486 | 0 | 18 | 6 | WD | 72.5 |
| 2025-06-03 07:00 | 58.7 | 1542 | 685 | 743 | 312 | 0 | 2288 | 450 | 1440 | 607 | 0 | 318 | 7 | WD | 72.5 |
| 2025-06-03 08:00 | 60.4 | 1706 | 768 | 820 | 351 | 0 | 2237 | 562 | 1576 | 661 | 0 | 634 | 8 | WD | 72.5 |

… (4,071 more rows and more columns in the original file)

**Sheet: Checks**

| Checks on the calculation |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| An independent load flow (phasor, iterated to convergence, written separately) was run on the same cases and on the recorded hours. |   |   |   |   |   |   |   |   |
| 1. Workbook against independent load flow |   |   |   |   |   |   |   |   |
| Case | T-E, MVA: workbook | T-E, MVA: independent | VR-2, A: workbook | VR-2, A: independent | W23, V: workbook | W23, V: independent | W13, V: workbook | W13, V: independent |
| H1 low | 12.29 | 12.287 | 326.648 | 326.667 | 117.296 | 117.294 | 117.835 | 117.833 |
| H1 high | 12.2392 | 12.236 | 319.931 | 319.924 | 119.421 | 119.42 | 120.131 | 120.131 |
| H2 low | 11.4488 | 11.446 | 290.145 | 290.146 | 117.577 | 117.576 | 118.19 | 118.19 |
| T high | 8.6649 | 8.664 | 190.264 | 190.262 | 120.553 | 120.552 | 120.443 | 120.443 |
| L1 low | 0.3428 | 0.341 | 50.0765 | 50.025 | 121.009 | 121.007 | 119.39 | 119.39 |
| L1 high | 0.3806 | 0.379 | 50.4316 | 50.379 | 123.032 | 123.03 | 121.394 | 121.393 |
| L2 low | 2.5815 | 2.581 | 76.0982 | 76.055 | 120.505 | 120.503 | 119.023 | 119.022 |
| Blue figures were typed in from the independent program with the settings of this order. They do not change if the settings are changed. |   |   |   |   |   |   |   |   |
| 2. All recorded hours, 1 May to 19 July 2026, carried through the outage arrangement |   |   |   |   |   |   |   |   |
| Recorded load and recorded solar, Rios Drayage added, Tri-Rivers both running and shut, every combination of band edges, C-E2 in either state its control allows. Independent program, values typed in. |   |   |   |   |   |   |   |   |
| Weekday hours / weekend and holiday hours tested | 1187 / 624 |   |   |   |   |   |   |   |
| Smallest margin above Range A minimum, V | 0.9298 |   |   |   |   |   |   |   |
| Smallest margin below Range A maximum, V | 0.7191 |   |   |   |   |   |   |   |
| Highest T-E load, MVA | 10.6064 |   |   |   |   |   |   |   |
| Highest 52-E2 current, A | 361.301 |   |   |   |   |   |   |   |
| Highest VR-2 current, A | 265.069 |   |   |   |   |   |   |   |
| Lowest / highest voltage at Buckeye, V | 118.2 / 121.4 |   |   |   |   |   |   |   |
| Weekday hours with VR-2 above 219 A (its rating at ±10% range) | 123 of 1187, on 23 of 52 days |   |   |   |   |   |   |   |
| Weekend and holiday hours with power flowing West to East through VR-2 | 79 of 624, on 13 of 26 days |   |   |   |   |   |   |   |
| 3. How much above the estimate can the plan stand? (heaviest case, no solar, independent program) |   |   |   |   |   |   |   |   |
| Change | Low margin, V | High margin, V | VR-2, A | 52-E2, A | T-E, MVA | Within limits? |   |   |
| 99 F | 0.21 | 0.12 | 333 | 434 | 12.51 | Yes |   |   |
| 102 F | 0.08 | 0.02 | 342 | 446 | 12.85 | Yes; VR-2 alarm will sound |   |   |
| 103 F | 0.04 | -0.02 | 346 | 450 | 12.97 | No, Lakefront just over 126 V |   |   |
| Arnold 300 kW above his share of the estimate | 0.03 | 0.05 | 344 |   |   | Yes; VR-2 alarm will sound |   |   |
| Arnold 400 kW above | -0.06 | 0.01 | 350 |   |   | No, Hensler just under 114 V |   |   |
| 4. Sudden loss of the solar plant (heaviest case, 1,840 kW to zero, all taps where they were) |   |   |   |   |   |   |   |   |
| Position in band | Buckeye before, V | Just after, V | After the controls act, V |   |   |   |   |   |
| Low edge | 118.3 | 114.3 | 117.8 |   |   |   |   |   |
| Middle | 119.3 | 115.3 | 119 |   |   |   |   |   |
| High edge | 120.3 | 116.4 | 120.1 |   |   |   |   |   |
| Range A covers steady voltage. The dip lasts until T-E (30 s) and VR-2 (45 s) have acted, of the order of a minute. No setting prevents it. |   |   |   |   |   |   |   |   |

… (1 more sheets in the original file: Notes)
