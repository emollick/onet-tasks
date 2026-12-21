**HOLD on job 26-0112. Both programs need correcting: there are 8 corrections, 6 in O04417 and 2 in O04418.** I've filled out all three tabs of the check form and red-marked both listings. The `.nc` files are not changed.

| No. | Program / block | Reads | Should read | If run as is |
|---|---|---|---|---|
| 1 | O04417 N355–N375 | Pocket rough pass, 5 blocks | New points are on the redline | Cuts .0045 past the R.312 in all four corners |
| 2 | O04417 N705 | X4.9784 | X4.9874 | Hole C6 is drilled .009 off, Ø.018 position against Ø.014 allowed |
| 3 | O04417 N800 | Z-.81 | Z-.937 | Holes D are only .683 deep at full diameter, and the tap bottoms |
| 4 | O04417 N840 | F6. | F9.2308 | Wrong feed for the 1/2-13 tap: broken tap or torn threads |
| 5 | O04417 N925 | X10. | X10.25 | B2 is reamed at the Rev B location, which scraps the plate |
| 6 | O04417 N9006 | X9.875 | X9.701 | Angled corner comes out 26.6°, not 30° |
| 7 | O04418 header | REV B | REV C | Wrong rev on file; no bad cut |
| 8 | O04418 N215 | H12 | H13 | The c'bore tool runs on the boring head's length: wrong depth, possible crash |

**Denise:** No. 1 is the least serious. The finish path is right, but the rough pass gets there first and puts the corners outside ±.005. It would be your call to accept. I would not run with any of the others.

**Oscar:** I traced both programs against the print, then traced a scratch copy with all 8 fixes, and it came out clean. Send me your edited files for the re-check. Two optional notes for you are in blue on the redlines.

**Pedro:**
- **Offsets:** H and D numbers match the tool list everywhere except No. 8.
- **Op 20 tool lengths:** Set H01, H02 and H13 to the G55 Z0 before you start.
- **Op 20 location:** Indicate the finished bore for G55, because the seal recess has to run within .005 TIR of it.
- **Bearing seat corner:** The tool list gives no corner radius for T2 or the T12 insert. Check that both are .03 or less.

"Checked by" is dated but not signed. Your shop rule needs that signature before anything goes to the machine, so the 6:30 load depends on Oscar's fixes, the re-check and the sign-off.

Files are in output/:
- 26-0112_Program_Check.xlsx
- 26-0112_Redlines.pdf
