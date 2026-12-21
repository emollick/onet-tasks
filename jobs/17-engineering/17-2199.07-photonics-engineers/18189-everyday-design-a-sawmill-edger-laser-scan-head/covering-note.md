**To:** Matthew Hudson
**Cc:** Karen Friedman
**Subject:** Job 2231, edger infeed scan head design, drawing 2231-OL-01 Rev 0

Matthew,

The layout drawing and the workbook are attached. The head makes your spec at 320 ft/min with one camera and one Class 3R laser. All parts ship from stock on our January count. The hardware is $6,071 at list against your $7,500.

**Two things are still open, and both are ours to close:**
- **Mount bolt pattern.** I don't have the hole pattern for the MT-ST1 mounts. Bobby can cut steel to the positions on the drawing, but he should not drill for the mounts until we send it.
- **Temperature ratings.** Our stock list doesn't say whether the camera and laser are rated for your 10 to 100 F. We need that from the makers before parts are released Monday.

**For Bobby**

| | Station | Above chain top | Axis |
|---|---|---|---|
| Laser exit face | 12 | 40 in | Straight down |
| Camera pupil (1 in behind its window) | 36 | 36 1/8 in | 35.0° off vertical, looking back upstream |

- Both are on centerline, directly under your two cross-ties.
- The tightest gap from a housing to the envelope is 2 in, on the upstream side of the laser housing. The air purge shrouds are not drawn because I have no size for them.
- In the DXF, 0,0 is station 0 at chain top, full size.

**For Diane**
- The laser is Class 3R, 660 nm visible red, with 50 mW spread across the line.
- The number behind the class is 4.2 mW through a 7 mm opening at 100 mm from the exit. The 3R limit is 5 mW.

**Against your requirements**

| | You need | Design |
|---|---|---|
| Top chain speed at 1/4 in profiles | 320 ft/min | 374 ft/min |
| Across the board | 0.020 in | 0.016 in |
| Thickness repeatability | 0.010 in | 0.0072 in |
| Smear | 1/16 in | 0.021 in |
| Laser against direct sun (our rule) | 5 times | 6.6 times |

- **Sun:** that figure rests on the one sunny reading we took, January 22. It covers sun about 30% stronger.
- **Wet bark:** at the far edges of the scan it passes our signal rule by only about 4%. Leave the lens and exposure as set.

**Karen:** please hold the job 2231 parts today, because there is only one TG-30 calibration target on the shelf. I also need the MT-ST1 hole pattern and the temperature ratings. The drawn and checked boxes on the drawing are blank for signatures.

Minh

Files are in output/:
- 2231-OL-01_Rev0_scan_head_layout.pdf
- 2231-OL-01_Rev0_scan_head_layout.dxf
- 2231_scan_head_parts_and_calcs.xlsx
