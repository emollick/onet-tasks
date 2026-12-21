Hi Judith,

BMG-34-2114 Rev C is ready for Barbara: the two DXF sheets and a full-size PDF of both. CHECKED and APPROVED are blank for her and for you. I compared every wire on the diagram against the wire list, and they agree.

**What the Corvane manual changed**
- **Power feeder SX1:** replaced. The run is 16.5 ft and the manual stops 22 AWG at 12 ft, so it is now 20 AWG.
- **Breaker CB341:** goes from 5 A to 3 A.
- **Power and ground:** each now splits at a splice near the connector into two 22 AWG pigtails, as the manual requires.
- **Antenna coax SX19:** replaced with RG-400, because the manual doesn't permit RG-58. The run is 7.75 ft against a limit of 8 ft 10 in.
- **Wires kept:** ground, lighting, ident, suppression, encoder power and encoder common meet the manual. They are re-terminated at the transponder end.
- **New wires:** SX20 is GPS position, SX21 is serial altitude and SX22 is air/ground.
- **Wires removed:** SX7 through SX17 (Gray code and strobe) come out.

The transponder settings that depend on the wiring are in a table on sheet 2. Alice's kit covers everything on the drawing.

**Please arrange before she flies**
1. **GPS port 4 is set to OFF.** It must be changed to ADS-B OUT+, or the transponder gets no position. This is in the settings table.
2. **The air/ground signal hasn't been checked with the gear up.** Kenneth found TB5-6 open with weight off the wheels and the gear extended. Please have the crew confirm on jacks that it stays open with the gear retracted. If it goes to ground, the transponder will report "on ground" in flight.
3. **The GPS drawing, BMG-34-2120, needs its own revision.** Port 4 is no longer spare.

**For Barbara**
- I dated DRAWN and the revision entry 2026-04-14, the day the work order opened. Please correct that if you want the issue date.
- The standard gives no designator for the plug at the antenna end of the coax, so it is listed as "AT E341".
- The pigtails show no run length because the survey didn't measure them. Their cut length is the standard 0.5 ft.

Joseph

Files are in output/:
- BMG-34-2114-1_C.dxf
- BMG-34-2114-2_C.dxf
- BMG-34-2114_C.pdf
