I've finished the structure set, structure log and review packet for CB-26-0417. All 15 template structures are done, plus a pacemaker I added. Dr. Garrett, two things need your decision before Lars starts Monday.

**1. He has a pacemaker.** The CT shows a generator in the left upper chest with a lead into the right ventricle. The sim record says "No" for a cardiac device, but that answer was carried over from April 29, before his June admission for syncope. The generator is 19 cm from the PTV and the lead is just under 3 cm away.
- **I suggest:** correct the record and ask cardiology for the device details, whether he depends on pacing, and a check plan. Hold the first fraction until that is in, but not the planning.

**2. This is a central case, not peripheral.** The tumor is about 4 mm from the heart at end-exhale and rests against it at end-inhale. The PTV overlaps the heart by 2.5 cc.
- **I suggest:** change the directive to Central and prescribe 50 Gy in 5 fractions instead of 54 Gy in 3.

Two smaller questions are in the page-one note: whether to treat in free breathing given the motion, and whether to repeat the April PET/CT.

**Targets**
- **Motion:** the tumor moves 15 mm head to foot, 8 mm left to right and 5 mm front to back.
- **Volumes:** GTV 5.4 cc (yours, unchanged), IGTV 12.6 cc, PTV 35.1 cc.
- **Method:** I built the IGTV from all ten phases, not the MIP, because the liver dome hides the bottom of the tumor's travel on the MIP.

**Please look closely at these**
- **Auto-contours:** every one needed correction. The biggest changes are the heart, left lung, stomach (which now includes his hiatal hernia) and spinal cord.
- **Heart and liver edges:** breathing blurs the border between them near the diaphragm, so that edge is my judgment.
- **GreatVes:** this has a deliberate gap from z 36 to -24, where the right atrium sits between the SVC and IVC.

Vincent, I checked the structure set against Kevin's layout notes, but I haven't loaded it into the planning system. Please do a quick test import before Monday.

Files are in output/:
- CB-26-0417_RS_final.json
- CB-26-0417_structure_log.xlsx
- CB-26-0417_review_packet.pdf
