I've completed the LC-7 design: the mask file, three solid models, a five-sheet drawing set and a six-page design record. By calculation it meets Dr. Esposito's firm requirements; two of her preferences are not met. Nothing has been tested, and this lot has no trial run.

| | LC-7 |
|---|---|
| Clear field | 24 × 24 µm nominal, never below 20.5 × 20.5 µm |
| Liquid thickness at 5 µL/min | 0.91 µm nominal, 1.17 µm at the widest window we accept (limit 1.2 µm) |
| Wafers | PW-2511-03, -06, -10, -14, -18 and -22, with no substitutes |
| Plates | Three |
| Quantity | 1,380 pairs started, so 700 needs a 51% yield (LC-6 gave 58%) |

**Preferences not met**
- **30 nm film:** it bulges too far and would break the 1.2 µm limit, so the design uses 50 nm.
- **EDS at zero tilt:** silicon blocks the line to the detector. She needs to tilt to alpha = +10°, the most her lines allow, and should expect roughly half the unshadowed count rate.

**Where I depart from the LC-6 close-out report**
- **Window size:** most of the variation came from the pattern being turned relative to the crystal. Taking 8.5 µm off every opening would not fix that. The first plate now finds the crystal direction on each wafer.
- **500 nm gap:** this was the top chip's oxide label sitting on the base chip's rail, not particles. The new top chip has no oxide.
- **Lost corners:** KOH attacked them where the streets cross, not the breaking. The streets now stop short of each crossing.

**For Kwame to settle before buying plates**
1. Are there window measurements from PW-2511-05, the "LC-6 repeat wafer"? I assumed this lot undercuts like LC-6. This is the largest risk, because the window limits have no slack.
2. Would Dr. Esposito rather have EDS at zero tilt? Moving the field about 0.24 mm off the holder's marked axis should allow it, but plates 2 and 3 would change. I kept it on the axis because Halvorsen has not confirmed off-axis use.
3. Is her outlet line 3 m or shorter? Her configuration sheet doesn't say, and I assumed 3 m.

Luis has three points to confirm, listed in section 8 of the record. The four hold points where the lot must stop for a check are in section 5 and on drawing sheet 5. The "prepared by", "drawn" and "checked" boxes are blank for you to fill in.

Files are in output/:
- LC-7_maskset.dxf
- LC-7_top.step
- LC-7_base.step
- LC-7_pair.step
- LC-7_drawings.pdf
- LC-7_design_record.docx
