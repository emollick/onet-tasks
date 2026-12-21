# Prepare infrared roof images for core sampling: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/19-science/19-4099.03-remote-sensing-technicians/16997-everyday-prepare-infrared-roof-images-for-core/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/19-science/19-4099.03-remote-sensing-technicians/16997-everyday-prepare-infrared-roof-images-for-core/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [26-0147\_B1\_CLASS.tif](output/26-0147_B1_CLASS.tif) · picture, 10 KB
- [26-0147\_B1\_GRAY.tif](output/26-0147_B1_GRAY.tif) · picture, 241 KB
- [26-0147\_B2\_CLASS.tif](output/26-0147_B2_CLASS.tif) · picture, 16 KB
- [26-0147\_B2\_GRAY.tif](output/26-0147_B2_GRAY.tif) · picture, 202 KB
- [26-0147\_B3\_CLASS.tif](output/26-0147_B3_CLASS.tif) · picture, 12 KB
- [26-0147\_B3\_GRAY.tif](output/26-0147_B3_GRAY.tif) · picture, 317 KB
- [26-0147\_B4\_CLASS.tif](output/26-0147_B4_CLASS.tif) · picture, 12 KB
- [26-0147\_B4\_GRAY.tif](output/26-0147_B4_GRAY.tif) · picture, 175 KB
- [26-0147\_B5\_CLASS.tif](output/26-0147_B5_CLASS.tif) · picture, 11 KB
- [26-0147\_B5\_GRAY.tif](output/26-0147_B5_GRAY.tif) · picture, 192 KB
- [26-0147\_IR\_plates.pdf](output/26-0147_IR_plates.pdf) · PDF, 2.7 MB
- [26-0147\_job\_workbook.xlsx](output/26-0147_job_workbook.xlsx) · Excel workbook, 11 KB

## The covering note the AI wrote with it

Lauren,

The display set for 26-0147 is finished: ten GeoTIFFs on the mosaic grid, the five-sheet plate PDF, and the workbook with the Display log filled in for all eight sections.

The gray span is **10 F for the whole job**. 5A sets it: at 9 F it would clip 2.0% at the hot end.

| Section | Dry ref (F) | Watch (sf) | Suspect wet (sf) | Other cause (sf) |
|---|---|---|---|---|
| 1A | 58.6 | 530 | 1,730 | 0 |
| 2A | 54.0 | 430 | 460 | 0 |
| 2B | 60.7 | 480 | 3,380 | 0 |
| 3A | 59.4 | 550 | 1,470 | 100 |
| 4A | 52.6 | 0 | 0 | 0 |
| 4B | 53.5 | 620 | 240 | 0 |
| 5A | 56.9 | 420 | 910 | 0 |
| 5B | 51.9 | 140 | 110 | 610 |

**Moved to Other cause**
- **N1, Bldg 3:** exhaust from EF-2, drifting southwest as Andre noted.
- **N2, Bldg 5:** heat off the 5A block wall, in a strip about 4 ft wide along the whole north edge of 5B.

**Please pass these on to Keith before he cores**
- **Under N1 and N2:** the heat there would hide any wet insulation beneath it. The foot of the 5B wall may be worth a check core.
- **3A coated repair, near the southwest corner:** it is gray (Dry) on the classed image only because it reads cold. Infrared can't judge those 110 sq ft. It is outlined on the plate, but the GeoTIFF on his tablet has no marking.
- **4B:** many boards sit right at the Suspect wet cut-off. A 0.1 F change in the dry reference moves Suspect wet to about 310 or 160 sq ft. The total warm area barely changes, so he should treat the whole patch as the target.
- **2B:** about half the section is warm. I used the cooler of its two temperature humps as dry, per IR-07.

**My choices**
- IR-07 doesn't say where the 0.1 F bins fall, so I centered them on each tenth. Readings exactly on a bin edge go to the even tenth. That decides the dry reference for 1A, 2A and 3A. The other choice moves each by 0.1 F and changes Suspect wet by about 20 to 40 sq ft: 1A 1,750, 2A 420, 3A 1,440. The log records this.
- N tags run through the job rather than restarting on each sheet.
- For Grace, I added a short "What this sheet shows" note, class areas and a key to the unit labels to each plate. The N1, N2, 3A repair and 4B cautions above are on the sheets too. Please read the notes before they go into Keith's report.

I checked the GeoTIFF georeferencing tags against the mosaics and they match. I haven't opened the files in a GIS or tablet app, so Keith should load one before Thursday.

Everything is in `output/`:
- `26-0147_B1_GRAY.tif` through `26-0147_B5_GRAY.tif`
- `26-0147_B1_CLASS.tif` through `26-0147_B5_CLASS.tif`
- `26-0147_IR_plates.pdf`
- `26-0147_job_workbook.xlsx`
