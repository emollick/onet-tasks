Joshua,

The LPT-40 signal channel is designed. The schematic, the whole-board bill of materials and the calculation note are ready for Samantha. By calculation, the design meets every ES-1184 Rev B clause at the CDS-031 limits; nothing has been built or bench-tested.

I checked the drawing's netlist for connection errors and compared its reference designators with the BOM.

**The circuit**
- **Excitation and amplifier:** a REF5050A with an OPA197 buffer supplies the pin. An INA333A amplifies the signal. The INA826A drifts too much to meet 3.5.2.
- **Filter:** 10 Hz, near-Bessel. A Butterworth filter would overshoot about 4.3 % against the 1.5 % limit.
- **Output:** an XTR111A drives an NTF2955. The BSS84 would overheat with the output shorted.

**Results to note**

| Item | Worst case | Limit |
|---|---|---|
| Drift at rated load | 0.36 % of span | 0.5 % |
| Either signal lead open, or the whole cable off | 0.26 mA or less | 3.0 mA |
| Output transistor, shorted at +70 °C | 144 °C | 150 °C |
| Shunt calibration, nominal pin, no load (for Sven Perry) | 16.72 mA expected | – |

**Points needing attention**
1. **Juan Perez:** the output transistor needs 1 in² of copper on its tab, not joined to 0VA. Without it the short-circuit requirement fails. This should go on the board outline due May 22.
2. **Martha Baker:** the output passes 23.0 mA at about 119 % of rated load, so the PLC will read a heavy overload as a broken wire. An open signal lead always reads low on this board, so the PLC could tell the two apart. The customer should be told.
3. **Samantha Lane:** a few values are not in CDS-031 or the parts list, so I assumed them. They are listed in section 5 of the note. The one with least room is the red LED's forward voltage, taken as 1.6 to 2.4 V. The trimmer and pushbutton pin numbers need checking against the makers' drawings before layout.

**BOM:** I read "one line per part number" as covering the whole board. Five of your sheet 2 lines (items 3, 7, 8, 9 and 18) therefore now carry sheet 1 parts and higher quantities. New parts start at item 19. I also added a tab listing the sheet 1 parts by designator.

The schematic and note are dated May 14 with L. Spencer as drawn and prepared. "Checked" is blank for Samantha.

Files are in output/:
- SCH-40-1184_sheet1_signal_RevA.pdf
- BOM-40-1184_RevA.xlsx
- CN-40-1184_RevA.pdf
