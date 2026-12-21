HFS-0512 Rev A is ready to circulate, but two open items should close before Ravi releases the board files on September 25. It is 39 pages to HW-STD-014 Rev F, with all sections and appendices and the signatures blank.

**Backlight limit at USB Default: 50%**

| State | Budget at 4.50 V | Source limit | Unallocated |
|---|---|---|---|
| Before configuration | 66.3 mA | 100 mA | 33.7% |
| Default, backlight 50% | 470.1 mA | 500 mA | 6.0% |
| 1.5 A or 3.0 A | 1,416.1 mA | 1,500 mA | 5.6% |
| Suspend, with 1.0 mA port allowance | 2.21 mA | 2.5 mA | 11.8% |

At 60% only 3.8% is left, below the 5% the standard requires.

**Traceability:** of the 49 requirements, 11 are Met, 22 are Verify at DVT, 11 are Open, 1 is Withdrawn and 4 belong to other documents.

**Needs an answer before September 25**
- **OI-10, Hector:** the outline drawing adds only the K45 key for UK. Left Shift, # and Enter also sit in different places on a UK layout. If the board has no footprints for them, the 20 UK units cannot be built correctly.
- **OI-9, Ravi:** at worst tolerance, an overloaded downstream port can push input current to 1,656 mA, while the input eFuse may limit from 1,518 mA. The EVT2 short test passed, but the keyboard load during it was not recorded.

**Other points for approvers**
- **Speaker current (OI-11, Ravi):** the recorded 92 mA is too low for 0.5 W. A corrected figure could take the 1.5 A budget below the 5% margin. The 50% limit is not affected.
- **Mute line in suspend:** the new pull-up would use up the suspend margin if the microphone were left unmuted. I require firmware to hold the line muted in suspend and restore the user's setting on resume, which still carries D8.
- **Section 10:** the fixture limits with ports empty are 66.4 mA before configuration and 1.21 mA in suspend. Brian still needs off-state voltage limits and test-point coordinates from Ravi (OI-12). He also has to set audio and light limits and confirm the S3 list fits in 95 s (OI-15).
- **Firmware (OI-13, OI-14, Emma):** these cover the test UART after the debug lock, the HID report layout and several undefined behaviors.

**Please confirm**
1. Are the owners and dates I proposed for OI-9 to OI-15 acceptable?
2. Do the approvers accept the 11 requirements marked "Derived"? No source states them in those words.
3. Can Gloria supply the current revisions of MD-0512, MD-0512-07 and SRS-2207? The inputs don't give them.

I checked the layout in LibreOffice, not Word. Update the contents table once in Word before you circulate it.

The file is `output/HFS-0512_RevA.docx`.
