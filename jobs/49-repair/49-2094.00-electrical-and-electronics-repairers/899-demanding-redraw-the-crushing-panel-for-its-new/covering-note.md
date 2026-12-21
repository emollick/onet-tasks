Anita, I've finished Rev E: the 11-sheet drawing set with its plot, the cutover lists and a one-page memo. It uses only kit and shelf stock. I read the finished drawing file back against the lists, and the addresses, terminals and wire numbers agree.

**Your decision before February 2: PC-4.** The C-4 pull cord has been jumpered out since October 2024, in both the E-stop chain and the PLC input. Rev E takes both jumpers out. The old switch was flooded, so the E-stop relay may not reset until it is replaced. There is one matching switch on the shelf, PCS-2. Please approve the swap.

**What I decided**
- **CR6 and CR7 stay.** SST-1 and VFD-1 each bring their own voltage. Switching them directly would use two of the four output groups, and the rest of the outputs would not fit. The relays also keep the E-stop, and the lube interlock on CR-1, hard-wired.
- **Eight inputs stay on 120 VAC and the rest go to 24 VDC.** The three speed switches, the M7 aux and the four lube skid switches cannot change without parts we don't have or opening JB-3.
- **C-6 is held and wired to the strip.** Its starter drops on E-stop through the spare ESR contact.

**What others need to do**
- **Emeka:** 13 rungs need more than a new address. They are written out on the Rungs tab. The C-2 and C-3 speed switch cables are crossed at the strip, but the program already allows for it, so he should not swap them.
- **Someone to assign:** set the switch under the BCN-1 lens to FLASH. Flashing it from the program would wear out the new output relay in about 4.4 days of flashing.
- **Tyler, before January 15:** measure a module. The Corvane extract gives no height, and the space leaves 6 inches. He should also check that the TB2 rail takes two more terminals.
- **Tyler, January 15:** lock out SST-1 and VFD-1 as well as DS-1. TB2-23 to TB2-26 stay live with DS-1 off.

**Also for you**
- The 29 re-sleeved field cores get new numbers at the strip only. The far ends keep the old ones, because no box is being opened.
- I left DRAWN, CHKD and the Rev E initials blank.
- I dated the set 01/14/2026.
- Wire footage on the Material tab is an estimate.

Files are in /work/output:
- P2-E-100_RevE.dxf
- P2-E-100_RevE.pdf
- PCP-1_cutover_lists.xlsx
- PCP-1_cutover_memo.docx
