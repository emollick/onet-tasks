Leticia,

WR-3107 rev A is finished: all six sheets, the 11 x 17 PDF and a one-page note. They are dated Friday, January 16.

**Before Floyd cuts on Friday**
- Someone other than the drafter should check sheet 2. CHECKED reads "Pending L. Fuller" on every sheet, because nobody has checked them yet.
- Floyd should measure the plate first. It has to be at least .95 in thick to finish at .930.

**Where two things couldn't both be had**
- **Drive reset:** Ryan wants five 24 V signals to the drive, and the PLC has only four free outputs. I left out RESET. The PLC clears a drive fault by turning ENABLE off and on.
- **Safety relay contacts:** three circuits need a delayed contact and SR1 has two. The brake supply shares one with the first safe-torque-off channel. SR1 still opens the brake supply itself, as Alice required.
- **Panel space:** the drive is too deep to sit behind the HMI. T1, PS1 and FU8 move to make room, and the brake resistor goes outside on the left of the box.
- **Motor mounting:** the motor sits turned 15°. Set square, its bolt holes land on the reducer's. At 45° it hits the gusset.

**Needed before Saturday the 31st**
1. **Alice:** is she satisfied with the shared contact? Is the gate far enough away, given that the carriage takes about half a second to stop from top speed?
2. **Ryan:** who changes the PLC program to match sheet 5 and sets the four drive parameters on sheet 4? One of them (P2-11) must be 100 ms, because at the factory setting the load drops before the brake grips.
3. **Purchasing:** several items aren't on Noah's list. The main ones are 4-conductor cable for the gate switch, and conduit and wire for the brake resistor. The rest are on sheet 6.
4. **Jesse:** three checks at the machine, listed in the note. No record gives the TB1 terminal numbers, so the crew will find each terminal by its old wire number.

Keep E-2217 until someone traces the HMI wiring. It isn't on that drawing or in the walkdown, so sheet 5 says to leave it alone.

The note also covers the smaller decisions and the figures I assumed.

Files are in output/:
- WR-3107-1_revA.dxf
- WR-3107-2_revA.dxf
- WR-3107-3_revA.dxf
- WR-3107-4_revA.dxf
- WR-3107-5_revA.dxf
- WR-3107-6_revA.dxf
- WR-3107_revA.pdf
- WR-3107_cover_note.docx
