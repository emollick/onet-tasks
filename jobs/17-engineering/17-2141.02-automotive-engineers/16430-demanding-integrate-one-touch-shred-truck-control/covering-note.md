Kelly,

The requirement workbook and the two-page memo to Sandra are done. One key can run a whole stop on all three chassis with the hardware already on order. By design, 20 of Olentangy's 24 items are met. The numbers are calculated from our data and the chassis books; no truck has run this yet.

**The workbook** has the six ENG-STD-012 tabs, plus a trace of Olentangy's list, dealer settings and assumptions, and the calculations.
- It holds 127 requirements, with real values for each chassis.
- All 78 of the 4.6 requirements are placed: 23 kept, 34 changed, 10 merged and 11 retired, each with a reason.

**Maxine needs to answer four things in writing before software release:**
1. **Tanabe shredding rate:** 4,104 lb/h instead of 4,200 on the five trucks, at all hours. Going faster would break her 78 dB(A) permit limit. If she refuses, the memo gives a fallback.
2. **Restart after a jam:** the driver holds the lift lever for one second. The shredder does not start because the door closed.
3. **DPF cleaning:** it gets done at the depot the night the message shows.
4. **Tanabe dash cleaning switch:** it needs a written driver rule, because we can't block that switch.

**The only dealer programming** is the three speed presets on the five Tanabes: 900, 1,580 and 1,640 rpm, by mid-February.

**To settle before Austin codes:**
- **Zach:** does the E-stop wiring (drawing E-1107, not in the folder) leave the work lights and the Halvorsen regeneration block powered? Can the spare pins be used without a harness change?
- **Kai:** can hot oil stand 10 minutes in Standby without the cooler fans? I assumed yes.
- **Austin:** check the CAN bit positions I used against SAE J1939-71. That wasn't in the folder either.

**Please raise this with Sandra separately; it isn't in the memo because she is taking that to Maxine.** Trucks running 4.6 today have safety problems:
- On Tanabe, the shredder can run with the parking brake off (the demo log, FS-1314 and FS-1389).
- On any chassis, the display can say OK TO OPEN while the rotor is still turning.
- On any chassis, closing the hopper door can restart the shredder.

I'd act on those now, not wait for this release.

The memo's "From" line is blank for you to fill in.

Files are in output/:
- OTW_Requirement_Set_MRS-28.xlsx
- Memo_Coleman_OneTouch_Work_Mode.docx
