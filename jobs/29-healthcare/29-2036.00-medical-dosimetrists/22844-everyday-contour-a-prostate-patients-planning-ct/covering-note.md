@Deborah Tanaka @Timothy Lawson: Joseph Kennedy (TUA-208841) is ready for review. The structure set has all 12 structures, with Deb's prostate and SVs carried over point for point. It's labeled ALL and left UNAPPROVED.

**Targets**

| | Volume | Slices (z, mm) | How it was built |
|---|---|---|---|
| CTV_6000 | 54.2 cc | -25.0 to +32.5 | Prostate plus SVs, stopping 1 cm above your top prostate slice (+22.5) |
| PTV_6000 | 101.6 cc | -30.0 to +37.5 | CTV plus 5 mm, 3 mm posterior, not cropped |

The PTV doesn't touch the rectum on any slice. It overlaps the bladder by 1.9 cc.

**Deb, please check these when you review:**
1. **Rectum top, +85.0:** on +87.5 it stretches forward into the sigmoid. Both slices are side by side on the last PDF page.
2. **Rectum and femur bottom, -55.0:** this is the first slice with clear tuberosity bone, on both sides. There is a faint density on the left at -57.5 that I read as partial volume. If you call it bone, all three structures go down one slice.
3. **SV tips, +35.0 to +42.5:** these are outside the CTV under your 1 cm rule.
4. **Bowel bag, +45.0 to +67.5:** it holds one loop, between the bladder and rectum. The other loops start at about +75, above the 3 cm limit.
5. **Gel bottom, -12.5:** this slice has only a thin, partial-volume crescent on the front of the rectum.

**PDF:** 18 pages. The volume table is first, then the sagittal and coronal, then every other axial from -55.0 to +85.0. CTV_6000 is dashed so your outlines show underneath.

**Tim:** I drew the normals with CT-threshold help and checked them against the scan. I read the DICOM file back and confirmed the slice references, names, colors and PTV margins. I couldn't test an import into the planning system, so please load it before Deb sits down tomorrow night. I also couldn't reach his folder or the channel from here, so both files still need to be dropped in and pinged.

Files are in output/:
- RS_TUA-208841_ALL.dcm
- RS_TUA-208841_review.pdf
