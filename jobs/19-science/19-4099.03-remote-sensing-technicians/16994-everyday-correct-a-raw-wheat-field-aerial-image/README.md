# Correct a raw wheat-field aerial image

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Technicians](../README.md) › everyday assignment for O\*NET task 16994

> **O\*NET task:** Correct raw data for errors due to factors such as skew or atmospheric variation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn one raw five-band aerial frame of a wheat field into a haze-corrected, straightened reflectance image on a set map grid, and complete its correction sheet. |
|:---|:---|
| Employer (invented) | Cache Slough Foods, Inc., Sacramento, CA |
| To hand over | Five-band GeoTIFF image and completed Excel correction sheet |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Anita Torres <anita.torres@cachesloughfoods.com>  
> **To:** Willie Patterson <willie.patterson@cachesloughfoods.com>  
> **Cc:** Omar Richardson <omar.richardson@cachesloughfoods.com>  
> **Date:** Thursday, February 12, 2026, 8:14 AM  
> **Subject:** WW-17 frame from yesterday, needs correcting by Friday afternoon
>
> Good morning Willie,
>
> Jesse and Astrid got WW-17 yesterday in the one good window we had all week, so a big thank you to them. Could you take the raw frame through to surface reflectance for me?
>
> Omar is setting the nitrogen topdress rates for that block from it. He'll run his own index and compare it with the January 14 image, so it has to be true reflectance and sit on the same grid as January.
>
> What I need back:
>
> 1. The corrected image, one five-band GeoTIFF: haze and lens falloff taken out, scaled to reflectance, and straightened onto the delivery grid.
> 2. The RS-204F correction sheet for it, filled in (Excel). Leave the "Released by" line for me.
>
> Everything is in the folder: the raw frame and its header, the camera certificate, Astrid's survey points and field spectra, the flight and field sheet, our RS-204 standard and a blank RS-204F. File names and limits are in RS-204.
>
> Do read the notes on the flight and field sheet before you start. They had some trouble with one of the ground targets, and the green exposure ran long. If either one changes what you use, put it in the remarks so Omar can see it too.
>
> The aircraft's IMU is still in the shop, so you'll be straightening this one from the ground targets alone. Jesse's pixel picks are only rough, just enough to find each target.
>
> Friday by 3:00 would be perfect. We're closed Monday for the holiday and the applicator is booked for Tuesday morning, so Omar will be working on it over the weekend.
>
> Thank you so much, I really appreciate it.
>
> Anita
>
> Anita Torres  
> Imagery Services Supervisor  
> Cache Slough Foods, Inc., Sacramento

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MX5-0317\_calibration\_cert\_PO-25-1184.pdf](inputs/MX5-0317_calibration_cert_PO-25-1184.pdf) · PDF, 42 KB
- [RS-204F\_correction\_sheet.xlsx](inputs/RS-204F_correction_sheet.xlsx) · Excel workbook, 10 KB
- [RS-204\_airborne\_multispectral\_correction.docx](inputs/RS-204_airborne_multispectral_correction.docx) · Word document, 37 KB
- [WW17\_20260211\_GNSS\_points.csv](inputs/WW17_20260211_GNSS_points.csv) · CSV table, 2 KB
- [WW17\_20260211\_L02\_F0142\_raw.hdr](inputs/WW17_20260211_L02_F0142_raw.hdr) · HDR file, 1 KB
- [WW17\_20260211\_L02\_F0142\_raw.img](inputs/WW17_20260211_L02_F0142_raw.img) · IMG file, 2.2 MB
- [WW17\_20260211\_field\_spectra.csv](inputs/WW17_20260211_field_spectra.csv) · CSV table, 27 KB
- [WW17\_20260211\_flight\_field\_sheet.pdf](inputs/WW17_20260211_flight_field_sheet.pdf) · PDF, 117 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WW17\_20260211\_RS-204F.xlsx](output/WW17_20260211_RS-204F.xlsx) · Excel workbook, 14 KB
- [WW17\_20260211\_SR\_v1.tif](output/WW17_20260211_SR_v1.tif) · picture, 1.4 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Anita,
>
> The WW-17 image is corrected and on the January delivery grid. The RS-204F is filled in, with "Released by" left for you. The frame meets every RS-204 limit.
>
> | Test | Result | Limit |
> |---|---|---|
> | Empirical line R², lowest band | 0.99998 | 0.995 |
> | Control RMSE, 8 points | 0.13 m | 0.50 m |
> | Check point RMSE | 0.18 m | 1.00 m |
> | Largest check point residual | 0.24 m (C02) | 1.50 m |
> | Spectra sites V1–V3, five bands each | 15 of 15 pass | 0.015 or 10% |
>
> **Both field notes changed what I used:**
> - **G06 is left out of the fit.** The vinyl had already moved when the frame was taken, and it sits 2.9 m northeast of its nail. With it in, control RMSE is 0.81 m, which fails.
> - **T48 is left out in Green only.** Every pixel sampled on it is clipped, so Green is fitted to the other three tarps. All the wheat falls within the range those three cover. T48 is fine in the other four bands.
>
> **For Omar, before he sets rates:**
> - **Mask the white targets.** G05 and C01–C04 sit in the wheat, so leave out about 5 m around each. No crop pixels are clipped in any band.
> - **Small offsets at the spectra sites.** V1 reads about 4% low and V3, in the N-rich strip, about 4% high, by nearly the same share in every band. NDVI at all three sites still agrees with Astrid's field spectra within 0.004.
> - **Check the overlay on January.** The January 14 image wasn't in the folder, so I used the grid on the flight sheet and couldn't lay one over the other. A quick look at the canal and lane edges will confirm the match.
>
> **For you, before you release it:**
> - **V1 window:** V1 is 1.4 m from the south edge of the grid, so one row of its 5 x 5 check window falls just outside the delivered image. Using only the pixels inside changes the result by about 0.001, and it still passes.
> - **Sign-off lines:** I entered Willie Patterson as "Corrected by", dated February 12. Please change either if that's not right.
>
> All of this is in the remarks on the sheet, except the sign-off entries.
>
> Files are in output/:
> - WW17_20260211_SR_v1.tif
> - WW17_20260211_RS-204F.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the image from the raw frame and it matched. It sits on the right grid, passes every limit, and flags both field problems. The one misstatement, a tiny rounding difference at a gravel test patch, changes no decision.
- **Nothing** (counts). Redoing the correction from the raw frame gave the same image, on the right grid and within every limit. Both field problems were handled and explained. The one slip, a tiny rounding claim in a remark, affects no decision.
- **Nothing**. I rebuilt the image from the raw frame and it matched exactly. The grid is right, every limit passes, and both field problems are handled and explained. The one slip, a rounding-size figure in a remark, changes nothing.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Remark 5 says using only the 20 gravel-yard (V1) pixels inside the delivered image changes no band by more than 0.001. RedEdge changes by about 0.0012 and NIR by just over 0.001. Every band still passes comfortably. *(fact or figure)*

The verdict: The corrected image and sheet are sound: recalculating from the raw frame reproduces the image, every limit is met, and the remarks explain the shifted target and overexposed green tarp. The only flaw is a harmless rounding slip in one remark.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The corrected image is right and on the exact January grid, with both field problems handled properly and explained in the remarks. | The image is correct and on the exact delivery grid, with the shifted target and the overexposed green tarp both properly excluded and explained. | It drops the wind-moved target and the overexposed tarp only where each is bad, and explains both with measured evidence. |
| What holds it back | One remark slightly understates how much two bands change at the gravel-yard check site, which affects nothing in use. | The remarks are dense, and one slightly understates how much two bands change at the gravel-yard check site. | One remark slightly understates how much the gravel-yard check changes when only pixels inside the image are used. |
| Why this grade | I rebuilt the image from the raw frame and it matched almost exactly. The displaced target and overexposed tarp were left out correctly, every limit passes, and the remarks give Omar practical warnings most technicians would omit. | The image and form are ready to use and meet every company limit. Both field problems were handled correctly, and the remarks give the agronomist useful warnings. The only slip is a trivial rounding claim. | The image sits exactly on the required grid, passes every limit and is ready to use. Both field problems were handled correctly, and the remarks warn Omar about things many technicians would miss. The only slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating the image from the raw frame gave almost identical values. It sits on the requested grid and meets every limit. The form is complete, and both field problems were handled properly and explained.
- **Nothing** (counts). Recalculating from the raw frame reproduced the image and its accuracy figures. It sits on the requested grid and passes every limit. Both field problems were handled properly and explained. Only the supervisor's own release signature remains, as she asked.
- **Nothing**. I rebuilt the image from the raw frame using the sheet's values and it matched exactly. It sits on the requested grid and passes every company limit. Both field problems were handled correctly and explained.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The corrected image and its correction sheet are sound: recalculating from the raw frame reproduces the delivered pixels almost exactly, on the required grid and within every limit. The moved target and overexposed green tarp are handled properly and explained. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The corrected image reproduces almost exactly from the raw frame, sits on the right grid, and passes every limit with both field problems handled correctly. | The delivered image reproduces exactly from the raw frame, and both field problems are handled correctly and explained with measured evidence. | The corrected image is right on the specified grid, and an independent recalculation from the raw frame reproduced it almost exactly. |
| What holds it back | The sheet holds pasted values rather than formulas, and the roughly 4% offsets at two spectra sites are reported without explaining a cause. | The sheet holds pasted values rather than live formulas, and the remarks are dense for an agronomist to read. | The sheet holds typed-in results rather than live formulas, and the remarks are dense for someone skimming before setting rates. |
| Why this grade | I rebuilt the image independently and it matched. The shifted target and overexposed tarp were left out for stated reasons, the form is complete, and the agronomist gets practical warnings many technicians would omit. | The image is correct, on the exact grid, and passes every limit. The moved target and overexposed tarp were handled properly, and the user gets practical warnings many technicians would leave out. | The image and form are correct and ready to use. Both field problems were handled properly and explained with evidence, and the agronomist gets practical warnings that many technicians would not have thought to give. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the radiance step from the certificate and header constants (dark level, gain, exposure, vignetting): V at r = 300 matches the certificate in all five bands.
- Counted pixels at 4095 in the raw frame: 75 / 571 / 96 / 100 / 6, same as the sheet.
- Recomputed the band-weighted reflectance for the four tarps and V1-V3 from the field spectra: all values match the sheet.
- Re-sampled the tarps independently: mean radiances agree within about 0.1%. T48 is fully clipped in Green and unclipped in the other four bands, so the tarp choice is right.
- Refitted the empirical lines: gains, offsets and R² agree, and every R² is above 0.9999.
- Measured all 13 targets independently: every pick agrees within about 0.15 pixel, inside the 0.2 pixel rule.
- Refitted the projective model from the submitted picks: control RMSE 0.128 m, check RMSE 0.181 m, largest check residual 0.244 m at C02. All match the sheet.
- Checked the G06 claim: it sits 2.9 m NE of its nail, and including it gives a control RMSE of 0.81 m. Both are as stated.
- Checked the affine claim: control 2.13 m and check 1.21 m, so it fails the limits and projective is the simplest model that passes.
- Regenerated the whole product with one bilinear resample from the submitted coefficients: it matches the delivered TIFF to within 1 count in every band.
- Checked the GeoTIFF: 440 x 330, five bands in the right order, uint16, 1.0 m pixels, upper left corner 597080 / 4292770, EPSG:6339, nodata 65535, correct file name. The frame covers the full grid.
- Recomputed the V1-V3 5 x 5 means: all 15 match the sheet and pass. NDVI agrees with the field spectra within 0.003.
- Checked the V1 edge remark: one window row does fall off the grid. Using the 20 inside pixels shifts bands by 0.0007 to 0.0012, about 0.001 as stated, and all still pass.
- Mapped the clipped pixels onto the delivery grid: they fall only on T48 (Green) and the vinyl targets. Wheat Green is 0.06 to 0.10, inside the range of the three tarps used.
- Compared the form with the blank RS-204F: all labels are intact, every field is filled, and 'Released by' is left blank as asked.
- Looked at all four sheet page images and a render of the TIFF: everything is readable, and the features match the target sketch.

Inspector 2:

- Rebuilt the product from the raw frame with the sheet's gains, offsets and target picks: all 440 x 330 x 5 pixels match the delivered TIFF exactly
- GeoTIFF tags: five-band uint16, upper left 597080/4292770, 1.0 m pixels, EPSG:6339, nodata 65535, band names in order; all match RS-204 and the delivery grid
- Dark level, gain, exposure, K and vignetting terms match the header and certificate; raw clipped counts 75/571/96/100/6 confirmed
- Band-weighted tarp and site reflectances recomputed from the field spectra with the Gaussian responses: all match
- Tarp radiances re-sampled with my own interior windows: within about 0.2% of the sheet; R2 is 0.99998 or better in every band; T48 is fully clipped in Green only
- Targets re-measured by sub-pixel fit: all picks within 0.1 pixel of the sheet
- Projective fit on 8 controls from the sheet's picks: control RMSE 0.128 m, check RMSE 0.181 m, largest check residual 0.244 m at C02; all match
- G06 sits 2.9 m NE of its nail; including it gives control RMSE 0.81 m; the affine fit misses at 2.13 m; all as stated
- V1-V3 5 x 5 windows read from the TIFF: V2 and V3 match the sheet; V1 matches once the row just outside the grid is added; 15 of 15 pass
- V1 using only the 20 pixels inside the image: shifts by 0.0007 to 0.0012, which is 0.001 as rounded, and still passes
- NDVI at V1-V3 is within 0.003 of the field spectra, inside the stated 0.004
- Clipped pixels mapped to the ground: on the grid they fall only on T48 (Green) and the vinyl targets; none in the crop; wheat Green peaks near 0.10, well below 0.23
- Form fields, file names, remarks and blank Released-by line checked against the brief and RS-204; page images are readable

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The corrected five-band image and the RS-204F sheet are complete and consistent. Reflectance, control, check-point and spectra results meet the RS-204 limits, and both field-sheet problems are handled and explained. It can be used as delivered.
- **Muse Ember (Meta): nothing**. Image and sheet reproduce exactly from the inputs and meet all RS-204 limits; both field-note exclusions and the edge, clipping and masking warnings are disclosed, with release left for Anita as requested.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Empirical line (reflectance = gain x radiance + offset), after dark level, gain, exposure and vignetting per the certificate: Blue 0.00368 / -0.035; Green 0.00384 / -0.023; Red 0.00441 / -0.014; RedEdge 0.00521 / -0.012; NIR 0.00647 / -0.007. R2 is above 0.999 in every band. Implied path radiance (-offset/gain) is about 9.5, 6.1, 3.2, 2.3 and 1.2 W m-2 sr-1 um-1. Small differences come from which interior tarp pixels are sampled.
   - The work **agrees**
2. The 48% tarp is clipped at DN 4095 in Green, as the field sheet notes, so the Green line is fitted to T04, T12 and T24 only. The other four bands use all four tarps. Keeping T48 in Green would give about 0.00405 / -0.031 instead.
   - The work **agrees**
3. Pixels at DN 4095 in the raw frame: Blue 75, Green 571, Red 96, RedEdge 100, NIR 6 (direct count from the .img file).
   - The work **agrees**
4. Band-weighted tarp reflectance from the field spectra (Gaussian center and FWHM), Blue/Green/Red/RedEdge/NIR: T04 0.042/0.043/0.044/0.045/0.049; T12 0.120/0.119/0.121/0.123/0.125; T24 0.235/0.234/0.232/0.237/0.242; T48 0.470/0.472/0.470/0.471/0.475.
   - The work **agrees**
5. Control point G06 is left out: its vinyl had blown off the surveyed nail, and it lies about 2.9 m northeast of the surveyed position in the image. Keeping it puts the projective control RMSE at about 0.8 m, over the 0.50 m limit.
   - The work **agrees**
6. The geometric model is projective on the 8 remaining control points: control RMSE about 0.13 m, check RMSE about 0.18 m, largest check residual about 0.26 m. Affine fails (control about 2.1 m, check about 1.2 m, largest 1.7 m). Second-order polynomial also passes but is not the simplest model that does. RMSE up to about 0.3 m is reasonable with hand-measured targets.
   - The work **agrees**
7. Reflectance at the spectra sites, image against field, Blue/Green/Red/RedEdge/NIR: V1 0.173/0.199/0.235/0.248/0.263 against 0.180/0.207/0.244/0.256/0.273; V2 0.081/0.109/0.162/0.182/0.214 against 0.080/0.108/0.160/0.180/0.212; V3 0.042/0.079/0.069/0.184/0.361 against 0.041/0.076/0.067/0.177/0.348. All 15 are within limits, so the frame meets RS-204. Without the vignetting correction V1 fails in every band.
   - The work **agrees**
8. Product file WW17\_20260211\_SR\_v1.tif: 440 columns x 330 rows, 1.0 m pixels, upper left corner E 597080.0 N 4292770.0, EPSG:6339, five bands, unsigned 16-bit reflectance x 10,000, nodata 65535. The raw frame covers the whole grid, so no pixel should be nodata. The sheet is WW17\_20260211\_RS-204F.xlsx with Released by left blank.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
