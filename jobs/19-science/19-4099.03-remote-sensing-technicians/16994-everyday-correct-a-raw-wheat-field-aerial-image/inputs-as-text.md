# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MX5-0317\_calibration\_cert\_PO-25-1184.pdf

[Open the file](inputs/MX5-0317_calibration_cert_PO-25-1184.pdf) · PDF, 42 KB

```
PO-25-1184 · MX5 s/n 0317
Page 1
Pelican Optical Calibration Laboratory
Certificate of Radiometric Calibration
Certificate no.
PO-25-1184
Instrument
MX5 five-band frame camera, s/n 0317, 12 mm lens
Owner
Cache Slough Foods, Inc., Imagery Services, Sacramento, CA
Date of calibration
21 October 2025
Next due
October 2026
Array
2176 x 1728, 3.45 µm. Constants below are for 4 x 4 binning (544 x 432)
Source
1.0 m integrating sphere, NIST-traceable, 5 levels per band
1. Spectral response
Band
Center (nm)
FWHM (nm)
Shape
Blue
480
30
Gaussian, within 2% of measured curve
Green
555
25
Gaussian, within 2% of measured curve
Red
665
20
Gaussian, within 2% of measured curve
RedEdge
715
14
Gaussian, within 2% of measured curve
NIR
840
50
Gaussian, within 2% of measured curve
2. Radiance
L = K · (DN − D) / (G · t · V)
L is spectral radiance at the sensor in W m-2 sr-1 µm-1. D is the dark level in DN, G the gain setting and t the exposure
in ms, all from the image header. V is the vignetting factor in section 3.
Band
K (W m-2 sr-1 µm-1 per DN/ms at gain 1)
Uncertainty (k = 2)
Linearity, 5-95% of range
Blue
0.02486
3.4%
0.4%
Green
0.01712
3.1%
0.3%
Red
0.01539
3.1%
0.3%
RedEdge
0.02168
3.6%
0.5%
NIR
0.01127
3.8%
0.4%
3. Vignetting
V = 1 + k2r2 + k4r4
r is the distance in binned pixels from the optical center (c0, r0). Coordinates run from the upper left corner of the
array, so the center of the first pixel is (0.5, 0.5).
Band
c₀ (col)
r₀ (row)
k₂
k₄
V at r = 300
Blue
268.4
219.2
-2.91 × 10-6
8.60 × 10-12
0.808
Green
273.1
214.7
-2.74 × 10-6
7.40 × 10-12
0.813
Red
274.6
212.9
-2.58 × 10-6
6.30 × 10-12
0.819
RedEdge
270.2
217.5
-2.49 × 10-6
5.80 × 10-12
0.823
NIR
276.0
215.1
-2.36 × 10-6
4.90 × 10-12
0.827
Maximum flat-field residual after correction: 0.6% (Blue, lower right corner). No defective pixels in binned mode.
Calibrated by: R. Ostrander, 21 October 2025
```

## RS-204F\_correction\_sheet.xlsx

[Open the file](inputs/RS-204F_correction_sheet.xlsx) · Excel workbook, 10 KB

**Sheet: Scene**

- Correction sheet: scene
- Cache Slough Foods, Inc. · Imagery Services · RS-204F rev 6 · Fill in the yellow cells
- Field
- Job no.
- Flight date
- Frame and time (PST)
- Camera s/n
- Calibration certificate and date
- Product file name
- Coordinate system
- Grid upper left E, N (m)
- Columns x rows, pixel size
- Corrected by
- Date corrected
- Meets all RS-204 limits (Y/N)
- Released by (supervisor)
- Remarks (points or tarps left out and why, limits missed, anything the user of the image should know)

**Sheet: Radiometric**

| Correction sheet: radiometric |   |   |   |   |   |
|---|---|---|---|---|---|
| Cache Slough Foods, Inc. · Imagery Services · RS-204F rev 6 · Fill in the yellow cells |   |   |   |   |   |
| Camera settings and clipped pixels |   |   |   |   |   |
| Band | Dark level (DN) | Gain | Exposure (ms) | Pixels at 4095 in raw frame |   |
| Blue |   |   |   |   |   |
| Green |   |   |   |   |   |
| Red |   |   |   |   |   |
| RedEdge |   |   |   |   |   |
| NIR |   |   |   |   |   |
| Tarps |   |   |   |   |   |
| Band | Tarp | Pixels sampled | Mean radiance (W m⁻² sr⁻¹ µm⁻¹) | Field reflectance, band-weighted | Used in fit (Y/N) |
| Blue | T04 |   |   |   |   |
| Blue | T12 |   |   |   |   |
| Blue | T24 |   |   |   |   |
| Blue | T48 |   |   |   |   |
| Green | T04 |   |   |   |   |
| Green | T12 |   |   |   |   |
| Green | T24 |   |   |   |   |
| Green | T48 |   |   |   |   |
| Red | T04 |   |   |   |   |
| Red | T12 |   |   |   |   |
| Red | T24 |   |   |   |   |
| Red | T48 |   |   |   |   |
| RedEdge | T04 |   |   |   |   |
| RedEdge | T12 |   |   |   |   |
| RedEdge | T24 |   |   |   |   |
| RedEdge | T48 |   |   |   |   |
| NIR | T04 |   |   |   |   |
| NIR | T12 |   |   |   |   |
| NIR | T24 |   |   |   |   |
| NIR | T48 |   |   |   |   |
| Empirical line: reflectance = gain x radiance + offset |   |   |   |   |   |
| Band | Gain | Offset | R² | Tarps used | Path radiance (−offset/gain) |
| Blue |   |   |   |   |   |
| Green |   |   |   |   |   |
| Red |   |   |   |   |   |
| RedEdge |   |   |   |   |   |
| NIR |   |   |   |   |   |

**Sheet: Geometric**

| Correction sheet: geometric |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Cache Slough Foods, Inc. · Imagery Services · RS-204F rev 6 · Fill in the yellow cells |   |   |   |   |   |   |   |
| Point | Role | Image col | Image row | Residual E (m) | Residual N (m) | Residual, radial (m) | Used in fit (Y/N) |
| G01 | Control |   |   |   |   |   |   |
| G02 | Control |   |   |   |   |   |   |
| G03 | Control |   |   |   |   |   |   |
| G04 | Control |   |   |   |   |   |   |
| G05 | Control |   |   |   |   |   |   |
| G06 | Control |   |   |   |   |   |   |
| G07 | Control |   |   |   |   |   |   |
| G08 | Control |   |   |   |   |   |   |
| G09 | Control |   |   |   |   |   |   |
| C01 | Check |   |   |   |   |   |   |
| C02 | Check |   |   |   |   |   |   |
| C03 | Check |   |   |   |   |   |   |
| C04 | Check |   |   |   |   |   |   |
| Model used |   |   |   |   |   |   |   |
| Control points in fit |   |   |   |   |   |   |   |
| Control RMSE, radial (m) |   |   |   |   |   |   |   |
| Check RMSE, radial (m) |   |   |   |   |   |   |   |
| Largest check residual (m) |   |   |   |   |   |   |   |
| Resampling |   |   |   |   |   |   |   |
| Residual = position from the model minus surveyed position. Radial RMSE = square root of the mean of (E² + N²). |   |   |   |   |   |   |   |

**Sheet: Reflectance check**

| Correction sheet: reflectance check |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Cache Slough Foods, Inc. · Imagery Services · RS-204F rev 6 · Fill in the yellow cells |   |   |   |   |   |   |
| Site | Band | Field reflectance, band-weighted | Image reflectance, 5 x 5 mean | Difference (image − field) | Limit (±) | Within limit (Y/N) |
| V1 | Blue |   |   |   |   |   |
| V1 | Green |   |   |   |   |   |
| V1 | Red |   |   |   |   |   |
| V1 | RedEdge |   |   |   |   |   |
| V1 | NIR |   |   |   |   |   |
| V2 | Blue |   |   |   |   |   |
| V2 | Green |   |   |   |   |   |
| V2 | Red |   |   |   |   |   |
| V2 | RedEdge |   |   |   |   |   |
| V2 | NIR |   |   |   |   |   |
| V3 | Blue |   |   |   |   |   |
| V3 | Green |   |   |   |   |   |
| V3 | Red |   |   |   |   |   |
| V3 | RedEdge |   |   |   |   |   |
| V3 | NIR |   |   |   |   |   |

## RS-204\_airborne\_multispectral\_correction.docx

[Open the file](inputs/RS-204_airborne_multispectral_correction.docx) · Word document, 37 KB

#### RS-204 Airborne multispectral correction standard

Cache Slough Foods, Inc. · Imagery Services · Revision 6, 3 November 2025 · Owner: Anita Torres

##### 1. Scope

Applies to single frames from the MX5 camera flown with ground tarps and surveyed targets. The product is a surface reflectance image that can be laid directly over earlier flights of the same field.

##### 2. Radiometric correction

- Convert DN to at-sensor radiance with the current calibration certificate: dark level, gain, exposure and vignetting.

- Remove the atmosphere and scale to surface reflectance by empirical line, one line per band, in the form reflectance = gain x radiance + offset. Fit by ordinary least squares to every usable tarp.

- Tarp reflectance is the field spectrum weighted by the band response on the certificate.

- Tarp radiance is the mean of the interior pixels. Leave out at least two pixels all round the edge.

- A tarp that is clipped (DN 4095) in a band is not used in that band.

##### 3. Geometric correction

- Image coordinates run from the upper left corner of the image: the center of the first pixel is (0.5, 0.5). Measure targets to 0.2 pixel or better.

- Use the simplest of affine, projective or second-order polynomial that meets the limits in section 5.

- Check points stay out of the fit. A control point with a known field problem may be left out if the sheet says why. Keep at least six.

- Resample once, from the reflectance image, bilinear.

##### 4. Product file

| **Item**       | **Requirement**                                                                          |
|----------------|------------------------------------------------------------------------------------------|
| Format         | GeoTIFF, five bands in one file: Blue, Green, Red, RedEdge, NIR                          |
| Values         | Unsigned 16-bit, reflectance x 10,000, rounded. Negative values written as 0             |
| Nodata         | 65535                                                                                    |
| Clipped pixels | Leave at their computed value. Give the count per band, from the raw frame, on the sheet |
| Grid           | The delivery grid on the flight and field sheet, exactly                                 |
| Name           | field_date_SR_v1.tif, for example WW17_20260114_SR_v1.tif                                |
| Record         | Form RS-204F, filled in and filed with the image as field_date_RS-204F.xlsx              |

##### 5. Limits for release

| **Test**                         | **Limit**                                                                                                                 |
|----------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| Empirical line fit               | R² at least 0.995 in every band                                                                                           |
| Control RMSE (total, radial)     | 0.50 m or less                                                                                                            |
| Check point RMSE (total, radial) | 1.00 m or less, no single point over 1.50 m                                                                               |
| Spectra sites V1-V3              | Image mean of a 5 x 5 pixel window within 0.015 reflectance or 10% of the field value, whichever is larger, in every band |

A frame that misses a limit can still go out if the supervisor agrees and the miss is written in the remarks on the sheet.

## WW17\_20260211\_GNSS\_points.csv

[Open the file](inputs/WW17_20260211_GNSS_points.csv) · CSV table, 2 KB

| # WW-17 ground points | 11 Feb 2026. RTK | base CSF-04 Zamora. A. Moretti |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| # NAD83(2011) / UTM zone 10N (EPSG:6339) | meters. Elevation NAVD88 | GEOID18 |   |   |   |   |   |   |   |
| # rough\_col / rough\_row: J. Hussain | picked on the in-flight viewer | to find the targets by |   |   |   |   |   |   |   |
| point\_id | type | easting\_m | northing\_m | elev\_m | h\_sd\_m | v\_sd\_m | description | rough\_col | rough\_row |
| G01 | control | 597094.371 | 4292811.363 | 15.089 | 0.009 | 0.019 | Center of dirt lane N of canal | 27 | 26 |
| G02 | control | 597314.031 | 4292792.721 | 14.660 | 0.008 | 0.015 | Cover crop N of canal | 262 | 16 |
| G03 | control | 597553.443 | 4292741.845 | 14.526 | 0.008 | 0.015 | Fallow E, 10 m S of canal bank | 512 | 36 |
| G04 | control | 597059.876 | 4292622.453 | 14.736 | 0.007 | 0.016 | Fallow W of lane | 17 | 231 |
| G05 | control | 597305.959 | 4292603.615 | 14.688 | 0.008 | 0.019 | Wheat, center of block | 278 | 214 |
| G06 | control | 597533.186 | 4292580.670 | 14.412 | 0.008 | 0.018 | Fallow E of lane. See field sheet | 520 | 204 |
| G07 | control | 597045.913 | 4292454.550 | 14.703 | 0.010 | 0.013 | Orchard NW corner, tractor turn | 30 | 408 |
| G08 | control | 597270.485 | 4292409.414 | 14.507 | 0.010 | 0.014 | Orchard pump pad, clear of canopy | 274 | 424 |
| G09 | control | 597505.868 | 4292381.981 | 14.274 | 0.009 | 0.019 | Fallow SE, E of yard | 524 | 415 |
| C01 | check | 597182.256 | 4292696.467 | 14.845 | 0.012 | 0.018 | Wheat NW quarter | 140 | 136 |
| C02 | check | 597433.067 | 4292702.723 | 14.526 | 0.007 | 0.014 | Wheat NE quarter | 399 | 93 |
| C03 | check | 597167.473 | 4292540.476 | 14.656 | 0.010 | 0.016 | Wheat SW quarter | 146 | 300 |
| C04 | check | 597431.217 | 4292533.460 | 14.486 | 0.007 | 0.015 | Wheat SE quarter | 424 | 268 |
| T04 | tarp | 597242.046 | 4292492.317 | 14.651 | 0.012 | 0.016 | Center of 4% tarp |   |   |
| T12 | tarp | 597255.854 | 4292492.272 | 14.613 | 0.009 | 0.016 | Center of 12% tarp |   |   |
| T24 | tarp | 597270.517 | 4292492.727 | 14.490 | 0.009 | 0.016 | Center of 24% tarp |   |   |
| T48 | tarp | 597284.171 | 4292492.311 | 14.376 | 0.007 | 0.019 | Center of 48% tarp |   |   |
| V1 | spectra | 597472.128 | 4292441.381 | 14.278 | 0.007 | 0.012 | Gravel yard, swept patch 7 x 7 m |   |   |
| V2 | spectra | 597340.271 | 4292493.238 | 14.503 | 0.008 | 0.015 | Bare headland, E of tarps |   |   |
| V3 | spectra | 597367.804 | 4292657.389 | 14.510 | 0.011 | 0.019 | Wheat in N-rich strip |   |   |

## WW17\_20260211\_L02\_F0142\_raw.hdr

[Open the file](inputs/WW17_20260211_L02_F0142_raw.hdr) · HDR file, 1 KB

```
ENVI
description = {
  WW-17 topdress, line 02, frame 0142. Raw DN, no radiometric or geometric correction.
  Bands co-registered and lens distortion removed on board (MX5 Acquire 4.2.1).}
samples = 544
lines   = 432
bands   = 5
header offset = 0
file type = ENVI Standard
data type = 12
interleave = bsq
byte order = 0
sensor type = MX5 five-band frame camera, s/n 0317
acquisition time = 2026-02-11T19:48:07Z
wavelength units = Nanometers
band names = {Blue, Green, Red, RedEdge, NIR}
wavelength = {480, 555, 665, 715, 840}
fwhm = {30, 25, 20, 14, 50}
binning = 4 x 4
significant bits = 12
saturation dn = 4095
exposure time ms = {0.62, 0.58, 0.50, 0.42, 0.40}
sensor gain = {1, 1, 1, 2, 1}
dark level dn = {66.1, 64.8, 65.3, 71.9, 64.4}
dark level source = {mean of 10 shutter-closed frames, 2026-02-11T19:31Z}
platform heading deg = 8.1
platform altitude agl m = 823
platform pitch roll deg = {not logged, IMU out for service}
```

## WW17\_20260211\_L02\_F0142\_raw.img

[Open the file](inputs/WW17_20260211_L02_F0142_raw.img) · IMG file, 2.2 MB

IMG file (2,295 KB).

## WW17\_20260211\_field\_spectra.csv

[Open the file](inputs/WW17_20260211_field_spectra.csv) · CSV table, 27 KB

| # WW-17 field spectra | 11 Feb 2026 | 11:15-12:10 PST. FieldSpec s/n 18140 | 8 deg foreoptic | nadir at 1.2 m. A. Moretti |   |   |   |
|---|---|---|---|---|---|---|---|
| # Absolute reflectance (0-1). White-reference panel correction already applied. |   |   |   |   |   |   |   |
| # Each column is the mean of all good scans: T04 20 | T12 20 | T24 20 | T48 20 | V1 25 | V2 25 | V3 30 |   |
| wavelength\_nm | T04 | T12 | T24 | T48 | V1 | V2 | V3 |
| 400 | 0.0408 | 0.1186 | 0.2320 | 0.4601 | 0.1599 | 0.0599 | 0.0333 |
| 401 | 0.0408 | 0.1200 | 0.2326 | 0.4616 | 0.1592 | 0.0609 | 0.0334 |
| 402 | 0.0414 | 0.1190 | 0.2333 | 0.4616 | 0.1602 | 0.0607 | 0.0336 |
| 403 | 0.0431 | 0.1200 | 0.2332 | 0.4617 | 0.1610 | 0.0594 | 0.0336 |
| 404 | 0.0410 | 0.1183 | 0.2317 | 0.4625 | 0.1594 | 0.0603 | 0.0338 |
| 405 | 0.0404 | 0.1194 | 0.2332 | 0.4620 | 0.1610 | 0.0615 | 0.0339 |
| 406 | 0.0398 | 0.1196 | 0.2314 | 0.4618 | 0.1608 | 0.0601 | 0.0342 |
| 407 | 0.0413 | 0.1198 | 0.2336 | 0.4627 | 0.1610 | 0.0602 | 0.0336 |
| 408 | 0.0407 | 0.1197 | 0.2329 | 0.4621 | 0.1618 | 0.0617 | 0.0346 |
| 409 | 0.0408 | 0.1200 | 0.2330 | 0.4626 | 0.1602 | 0.0591 | 0.0340 |
| 410 | 0.0402 | 0.1205 | 0.2333 | 0.4619 | 0.1602 | 0.0604 | 0.0342 |
| 411 | 0.0412 | 0.1216 | 0.2326 | 0.4624 | 0.1614 | 0.0613 | 0.0334 |
| 412 | 0.0408 | 0.1208 | 0.2339 | 0.4628 | 0.1609 | 0.0630 | 0.0347 |
| 413 | 0.0398 | 0.1199 | 0.2329 | 0.4630 | 0.1636 | 0.0614 | 0.0355 |
| 414 | 0.0433 | 0.1197 | 0.2339 | 0.4615 | 0.1640 | 0.0612 | 0.0352 |
| 415 | 0.0416 | 0.1197 | 0.2325 | 0.4641 | 0.1617 | 0.0633 | 0.0329 |
| 416 | 0.0396 | 0.1209 | 0.2339 | 0.4626 | 0.1647 | 0.0628 | 0.0348 |
| 417 | 0.0401 | 0.1192 | 0.2339 | 0.4610 | 0.1634 | 0.0636 | 0.0354 |
| 418 | 0.0407 | 0.1185 | 0.2329 | 0.4623 | 0.1650 | 0.0624 | 0.0349 |
| 419 | 0.0401 | 0.1175 | 0.2335 | 0.4621 | 0.1629 | 0.0645 | 0.0337 |
| 420 | 0.0411 | 0.1187 | 0.2337 | 0.4626 | 0.1638 | 0.0638 | 0.0352 |
| 421 | 0.0407 | 0.1179 | 0.2339 | 0.4630 | 0.1639 | 0.0645 | 0.0349 |
| 422 | 0.0408 | 0.1182 | 0.2332 | 0.4629 | 0.1638 | 0.0651 | 0.0344 |
| 423 | 0.0405 | 0.1182 | 0.2333 | 0.4630 | 0.1643 | 0.0650 | 0.0349 |
| 424 | 0.0410 | 0.1196 | 0.2332 | 0.4631 | 0.1644 | 0.0652 | 0.0343 |
| 425 | 0.0409 | 0.1190 | 0.2331 | 0.4632 | 0.1643 | 0.0658 | 0.0346 |
| 426 | 0.0413 | 0.1193 | 0.2331 | 0.4632 | 0.1645 | 0.0652 | 0.0347 |
| 427 | 0.0413 | 0.1189 | 0.2340 | 0.4628 | 0.1644 | 0.0653 | 0.0345 |
| 428 | 0.0417 | 0.1189 | 0.2344 | 0.4634 | 0.1658 | 0.0652 | 0.0344 |
| 429 | 0.0419 | 0.1187 | 0.2341 | 0.4633 | 0.1661 | 0.0658 | 0.0343 |
| 430 | 0.0423 | 0.1188 | 0.2335 | 0.4639 | 0.1658 | 0.0660 | 0.0348 |
| 431 | 0.0416 | 0.1183 | 0.2340 | 0.4639 | 0.1675 | 0.0661 | 0.0348 |
| 432 | 0.0419 | 0.1181 | 0.2335 | 0.4641 | 0.1672 | 0.0665 | 0.0352 |
| 433 | 0.0417 | 0.1183 | 0.2330 | 0.4642 | 0.1676 | 0.0668 | 0.0352 |
| 434 | 0.0412 | 0.1184 | 0.2331 | 0.4646 | 0.1675 | 0.0674 | 0.0352 |
| 435 | 0.0415 | 0.1192 | 0.2328 | 0.4641 | 0.1678 | 0.0677 | 0.0355 |
| 436 | 0.0421 | 0.1194 | 0.2332 | 0.4636 | 0.1680 | 0.0680 | 0.0357 |
| 437 | 0.0415 | 0.1201 | 0.2331 | 0.4639 | 0.1682 | 0.0681 | 0.0365 |
| 438 | 0.0417 | 0.1198 | 0.2331 | 0.4639 | 0.1683 | 0.0683 | 0.0368 |
| 439 | 0.0421 | 0.1196 | 0.2329 | 0.4640 | 0.1690 | 0.0691 | 0.0366 |
| 440 | 0.0421 | 0.1202 | 0.2331 | 0.4640 | 0.1687 | 0.0689 | 0.0361 |
| 441 | 0.0412 | 0.1193 | 0.2336 | 0.4648 | 0.1697 | 0.0693 | 0.0361 |
| 442 | 0.0419 | 0.1198 | 0.2329 | 0.4642 | 0.1701 | 0.0692 | 0.0362 |
| 443 | 0.0418 | 0.1187 | 0.2340 | 0.4644 | 0.1693 | 0.0693 | 0.0355 |
| 444 | 0.0418 | 0.1189 | 0.2335 | 0.4648 | 0.1700 | 0.0698 | 0.0362 |
| 445 | 0.0419 | 0.1192 | 0.2344 | 0.4647 | 0.1703 | 0.0700 | 0.0362 |
| 446 | 0.0420 | 0.1187 | 0.2342 | 0.4651 | 0.1709 | 0.0700 | 0.0363 |
| 447 | 0.0417 | 0.1189 | 0.2347 | 0.4647 | 0.1707 | 0.0699 | 0.0370 |
| 448 | 0.0409 | 0.1198 | 0.2341 | 0.4646 | 0.1712 | 0.0703 | 0.0366 |
| 449 | 0.0411 | 0.1199 | 0.2346 | 0.4656 | 0.1713 | 0.0706 | 0.0366 |
| 450 | 0.0419 | 0.1202 | 0.2339 | 0.4659 | 0.1714 | 0.0704 | 0.0367 |
| 451 | 0.0413 | 0.1193 | 0.2342 | 0.4663 | 0.1713 | 0.0710 | 0.0373 |
| 452 | 0.0418 | 0.1196 | 0.2339 | 0.4663 | 0.1722 | 0.0709 | 0.0376 |
| 453 | 0.0420 | 0.1198 | 0.2340 | 0.4662 | 0.1721 | 0.0718 | 0.0374 |
| 454 | 0.0418 | 0.1193 | 0.2349 | 0.4658 | 0.1724 | 0.0715 | 0.0376 |
| 455 | 0.0420 | 0.1202 | 0.2345 | 0.4660 | 0.1733 | 0.0715 | 0.0380 |

… (465 more rows in the original file)

## WW17\_20260211\_flight\_field\_sheet.pdf

[Open the file](inputs/WW17_20260211_flight_field_sheet.pdf) · PDF, 117 KB

```
--- page 1 of 2 ---
RS-110 · WW-17 · 11 February 2026 · IS-26-0038
Page 1
Imagery Services: flight and field sheet
Cache Slough Foods, Inc. · Form RS-110
Field
WW-17, Zamora Ranch, Yolo County. Winter wheat, 26 ac
Job
IS-26-0038, nitrogen topdress. Requested by Omar Richardson, Agronomy
Flight
Wed 11 February 2026, line 02, frame 0142 at 11:48:07 PST. One frame covers the block
Aircraft
Cessna 182, pilot Dwight Johnson. Heading 008, 2,700 ft AGL
Sun
Elevation 36.5°, azimuth 170°
Sky
No cloud. Light valley haze, visibility about 8 mi, steady from 11:15 to 12:10
Wind
SW 9 kt, gusts 16
Crew
Air: Jesse Hussain. Ground: Astrid Moretti
Delivery grid, same as the 14 January flight
Upper left corner of grid
E 597,080.0   N 4,292,770.0
Size
440 columns x 330 rows
Pixel
1.0 m
System
NAD83(2011) / UTM zone 10N, EPSG:6339
Ground targets
Points
What they are
G01-G09
Control. White vinyl squares, 3.05 m, surveyed at the center nail
C01-C04
Check points. Same vinyl. Keep out of the fit
T04, T12, T24, T48
Reflectance tarps, 10 x 10 m, on the south headland west to east, dark to bright
V1, V2, V3
Spectra sites for checking the result. 7 x 7 m, uniform, no tarp
Notes
G06: gust got under the vinyl. At pickup (12:40) it was lying about 2.5 m NE of its nail. The survey is on the nail. It was
square on the nail when we set it at 10:20, so no telling where it was at 11:48. AM
Green was set a touch long. The histogram on the viewer had T48 and the barn roof hard against 4095 in Green. T48
looked fine in the other four bands. No time for another pass before the airspace slot closed. JH
Tarps swept clean at 11:05. Spectra on all seven sites taken between 11:15 and 12:10. AM
Aircraft IMU is still out for service, so there is no attitude log for this frame. JH

--- page 2 of 2 ---
RS-110 · WW-17 · 11 February 2026 · IS-26-0038
Page 2
Target sketch
WW-17, 11 February 2026. Surveyed positions are in WW17_20260211_GNSS_points.csv.
```
