Shirley,

The 2541 project master is at Rev 0, dated 4/15, with SL in the By column and Approved left blank. I changed no drawings. I checked the I/O list against Dmitri's 4/2 tag export point by point, and every tag matches.

**For Kelly**
- **Redlines:** 14 E sheets are RL, with the change numbers in Pending changes: E-100, 101, 104, 105, 106, 107, 109, 110, 111, 112, 114, 115, 116 and 118. E-118 carries six changes. The other E sheets and all P and M sheets are AB.
- **ECN-05:** It landed opposite to the ECN. ES-4 is on RIO 1/11 and GS-3 is on 1/12. She should draw E-114 from the I/O list, not the ECN.
- **FC-12 is new:** The program has a cyclone run request on 3/12 through CR-304, dated 3/31, that is not in Dmitri's commissioning log. I gave it the next FC number. It affects E-111 and E-118.

**Where the machine differs from the paperwork**
- UT-101 is scaled 4.0 to 52.0 in, not the 50 in on the ECN.
- Analog scaling and drive settings are not on the drawings, so FC-07 and FC-08 put no sheet on redlines.

**Questions**
1. Where do the CR-304 contacts land, and whose cable runs to the cyclone starter? Nothing in the files says. Kelly needs this from Dmitri to finish E-111 and E-118.
2. Will the PS-108 jumper be out before the package goes to Rosa on the 24th? Her switch is due 4/22. The workbook shows the jumper as TEMP and open (FC-10, OI-09), so those entries and the I/O row need an update if it is gone.
3. Is the lube float really BOM item 41, the Madison M8000? Dmitri's log calls it "the existing unit." I left the line as it was, but Rosa will order from it.
4. Do you want an FC number for the firmware updates? CPU-1 went from 34.011 to 35.011, RIO-1 from 4.011 to 5.011 and HMI-1 from 12.00 to 13.00, and no change number covers them. I showed the as-left versions on the Network tab with the old ones in the notes, and did not assign a number.

**Open items**
- OI-03 to OI-06 are closed. OI-01 (fault current) and OI-07 (re-torque) stay open.
- OI-08 is new: the slot 1 input card swap. I gave it to P. Richardson, due 5/8, from Dmitri's "week of 5/4."

The layout and 11x17 setup are unchanged. The BOM now prints on two pages because of the six new items.

The file is `output/2541_Project_Master_Rev0.xlsx`.
