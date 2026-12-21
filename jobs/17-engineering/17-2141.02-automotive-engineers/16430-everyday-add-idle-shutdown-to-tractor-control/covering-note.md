Laura, HTW-CR-0417 Rev G is ready: same workbook, same tabs. The cover shows 2026-10-19, status Proposed, with approvals pending. I ran the timer logic through a quick script for the main park, seat, regen, boom and air cases and it behaved as written; nothing has run on HIL or a truck.

**What's in it**
- **New rows:** 51 ISD rows, plus 8 supporting rows in power mode, engine speed, lighting and alerts. There are 28 new parameters for all three cal sets, 4 alerts, 6 DTCs and 22 interaction lines.
- **Rev F rows:** I walked all of them and changed 14. Those changes stop Caleb's false oil alert, stall event and missing-message codes. The low air warning still works with the key on. The change log has old and new wording, plus why the other rows stay as they are.
- **For Selam:** every timer's start, pause and reset is in the Note column of the Signals tab. Where I picked a number, the rationale starts with "Picked:". Most parameter min, max and step values are also my picks, so please have her and Caleb check them.

**Nathan: each 7.4 clause is traced at the bottom of the Cover. Four need Keystone's agreement:**
- **7.4.1 and 7.4.2 (3 and 2 minutes):**
  - After a filter regen the engine runs 4 minutes, because Tamarack requires it.
  - Cold engine and air building can each hold it for up to 20 minutes, and battery charging for up to 15.
  - Input faults and a dealer service hold also keep it running.
- **7.4.6 (temperature):** if the outside temperature reading is lost, the engine can shut off in extreme weather (decision D6).
- **7.4.8 (lamps for 60 minutes):** the beacon, markers and tails go off sooner if the battery stays below 12.0 V for 60 s.

The 7.4.3 warning is in the cab only, so a driver on the ground may miss it. Setting the brake again restarts the 3 minutes, but it doesn't give back the extension.

**Please look at these on Monday**
1. **DSP-005, the FMVSS 121 low air row:** during a shutdown countdown, a new alert replaces alert 1. It keeps the LOW AIR PRESSURE text and continuous buzzer and adds the countdown. Compliance should see this before release.
2. **Cluster lost:** I keep the engine on, because the driver couldn't be warned.
3. **A/C idle-up speed:** I lowered the maximum setting from 900 to 850 rpm so it stays clear of the 900 rpm cool-down limit. All three sets still use 800.
4. **Older trucks:** any truck built before the January break that gets this software also needs Billy's ECM file. Otherwise two idle timers run at once.

The file is `output/HTW-CR-0417_HT4_VCM_Requirements_RevG.xlsx`.
