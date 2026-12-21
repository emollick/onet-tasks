Heather,

The portal model is ready as one Excel workbook with live formulas. Of the 18 portals we could have built, only one meets every rule from the 13 May meeting.

**The setup, same on all six lanes**
- **Antennas:** HA-9065C at 18 in and 50 in on both posts, 24 in all.
- **Power:** 28.87 dBm into each antenna (34.87 dBm EIRP), inside both FCC limits. Port settings run from 30.00 to 31.25 dBm.
- **Cable:** 15 runs in CL-240 and 9 in CL-400. The CL-400 runs are Lane 3 left low and all of Lanes 4 and 6.
- **Panels:** B, C, E, F and G. Leave A and D open.
- **Read map:** the weakest check points have 6.0 dB with the terry load, at the center of shelves 3 and 5. With the flat load the weakest has 9.7 dB.

**Before anyone orders**
- **Laura:** Lane 5 left high is two pieces joined at the header box. I need the length of each piece before that run can be ordered. It also needs a jack-to-jack coupler, which isn't on the cable data sheet.
- **Omar:** I listed six readers, one for each lane. Take off any you already have.
- **Stephen:** G is the closest call. Without it, a tag in the rewash queue is only 0.8 dB short of waking, against the 3 dB agreed. If the queue moved from 24 ft to about 32 ft from the Lane 6 centerline, G could go.

**What to know about the numbers**
- **No slack in the 6 dB:** we asked for the lowest power that gets it, so the weakest points sit right on it. The model runs at 915 MHz, mid-band. At the top channel those points have 5.9 dB. Raising 14 of the settings by one 0.25 dB step fixes that, with nothing else changing.
- **Between the check points:** dead center at 34 in up, the terry load has 4.2 dB. The tag should still wake, but that is below the 6 dB we set for the check points.
- **Reflections:** the model leaves out reflections off the floor and doors, so test the first lane with a full terry cart before setting the rest.

To try a change, type in the yellow cells. Cable lengths are on the Antenna schedule sheet, and loads are on Inputs and Cart test. The Summary sheet says NOT MET if a change breaks a rule.

The workbook is `output/clean_dock_portal_RF_model.xlsx`.
