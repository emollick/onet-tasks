Heather,

The 1958 mosaic is finished, and the figure for your permit is **7.1 ft RMS at the five check points**, against your 16 ft target. Christine's check points stayed out of the fit. The 15 control points come to 2.2 ft RMS.

**Position**
- **Worst point:** W-22, the south end of the ditch, is off by 13.7 ft, nearly all of it north-south. The other four check points are within about 6 ft.
- **Why W-22 is high:** I measured to where the dark channel visibly stops. Christine's card marks the point about 15 ft short of that, so much of the error is probably how "end of ditch" is defined. I left it in the RMS as measured.
- **Joins:** neighboring prints agree to about 2 ft, a quarter of a pixel. Roads and ditches run straight through every join I checked.

**Tone**
- **Matching:** the prints originally differed by about 20 gray levels at the joins, and now typically differ by about 1. The few joins that cross dark, wet ground are within 2.
- **One assumption:** I also removed a gradual west-to-east darkening, assuming the county road surface was equally bright along its length. Use the grays to compare one area with another, not as absolute brightness.

**Damaged prints**

| Damage | Clean print used |
|---|---|
| Lake glare on 1-05 | 1-06 |
| Water stain on 1-06 | 1-05 |
| "Bull Pasture" grease pencil on 2-12 | 2-11 |
| Torn, creased corner of 2-13 | Neighboring prints |

I also replaced about 65 small spots, mostly dust and hairs, with the same ground from a neighboring print. Nothing was painted in, and Donald's prints and scans are unchanged.

**Watch for these when you trace**

About a third of the area is on only one print, so some white specks and hairs remain there. These fall in marsh and are not features on the ground:
- A curved hair at about E 614,240, N 1,420,240
- A curved hair crossing a marsh edge at about E 634,160, N 1,415,420
- A white speck at about E 614,870, N 1,419,160

The TIFF has your exact limits, 8 ft pixels and EPSG:2236, with no gaps, borders or lettering. The JPEG for Donald is the same picture at full size (3,000 x 2,800). In the CSV, errors are mosaic position minus Christine's survey, and the two RMS rows are at the bottom.

Files are in output/:
- wagner_1958_mosaic.tif
- wagner_1958_mosaic.jpg
- wagner_1958_residuals.csv
