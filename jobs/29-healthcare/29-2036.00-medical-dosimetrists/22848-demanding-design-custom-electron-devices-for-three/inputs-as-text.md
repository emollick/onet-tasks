# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MR-07\_mold\_room\_procedure.pdf

[Open the file](inputs/MR-07_mold_room_procedure.pdf) · PDF, 4 KB

```
Siskiyou Pacific Cancer Network | Eugene, Chambers Street
MR-07 rev 6
Page 1
MR-07 Mold room: electron inserts, lead and bolus
Revision 6, 03/16/2026. Owner T. Lynch, approved M. Wang, PhD. Applies to Unit 2, Chambers Street.
1. What the mold room needs
For every piece we make, one drawing file and one fabrication sheet. We cut what is drawn. We do not scale, offset, round
off or tidy a shape, so the drawing must show the finished size of the piece where it sits.
2. Drawing files
Item
Rule
Format
DXF, R2010 or later, drawn in millimeters at 1:1. One piece per file.
File name
LASTNAME_PIECE.dxf, for example LOPEZ_INSERT.dxf, LOPEZ_LEADMASK.dxf,
LOPEZ_BOLUS_1.dxf. Number bolus layers from the skin up.
Origin
Central axis of the beam at 0,0.
Layers
CUT for every line the cutter or knife follows, as closed polylines. FRAME for the insert frame. CAX
for a small cross. TEXT for patient name, MRN, piece, material, thickness and orientation.
Smallest detail
No inside radius under 3 mm. No strip of metal under 6 mm between two openings.
3. Alloy inserts
Inserts are cut from faced 15 mm blanks on the cutting table. The blank is clamped in its frame with the patient face up.
The operator stands on the side away from the key notch, with +X to the right and +Y away toward the notch. The drawing
opens on the table screen in that same view. In the applicator, the key notch goes to the gantry side. Walls are cut straight,
and drawn dimensions hold at the patient face. Frames for each applicator are in insert_frames.dxf.
4. Lead and aluminum
Flat pieces are cut with shears or a fret saw. We print the drawing full size, stick it print side out to the face that will look at
the beam, and cut round it. Flat pieces are then bent over a wooden form by hand. Sheets can be laminated to reach a
thickness. We stock the sizes on the stock count and nothing between.
5. Wax and acrylic
One dip leaves about 1 mm of wax on every face. One face can be built up further with base-plate wax or self-cure acrylic,
ground to any thickness from 1 mm up. Say on the sheet which face gets what. Any lead that a patient can touch is sealed,
and pieces that go in the mouth are finished smooth with rounded edges.
6. Bolus
Gel sheets are cut with a knife against the printed drawing, stuck print side out on the face toward the beam. Layers are
bonded with vinyl film and marked 1, 2, 3 from the skin. Edges are cut square unless the sheet calls for a bevel. Hollows
can be filled with wax or damp gauze if the sheet says so.
7. Fabrication sheet
One or more pages for each patient. Show each piece with its main dimensions, material, thickness and coating, the order
the layers go on, and how the piece is turned on the patient. Therapists set up from the same sheet, so write it for them
too.
8. Timeline and sign-off
Step
When, for a Monday start
Drawings and sheets to the mold room
Wednesday noon
Cutting and casting
Thursday
Physics measurements on finished pieces
Friday
Physician and physicist signature
Before any piece is cut. A signed order is built as signed; where the
build differs, the order is revised and signed again first.
```

## abebe\_depth\_grid.xlsx

[Open the file](inputs/abebe_depth_grid.xlsx) · Excel workbook, 7 KB

**Sheet: Skin\_to\_pleura**

| ABEBE, Paul   MRN SP-4402217   Left chest wall, en face electron field |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Skin to pleural surface along the beam, water-equivalent mm. Ray-traced from sim CT 2026-07-10 (2 mm slices, shallow free breathing), gantry 35, collimator 0, couch 0. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Grid lies on the skin, 10 mm spacing, origin at field center mark. Same axes as the tracings. Columns are X (mm), rows are Y (mm). No bolus in place. Values to nearest 0.5 mm. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Y \\ X | -100 | -90 | -80 | -70 | -60 | -50 | -40 | -30 | -20 | -10 | 0 | 10 | 20 | 30 | 40 |
| 80 | 8 | 9 | 10.5 | 11.5 | 13.5 | 13.5 | 14.5 | 15.5 | 15 | 15.5 | 16.5 | 17.5 | 19 | 20 | 24.5 |
| 70 | 7.5 | 9.5 | 10.5 | 11.5 | 12.5 | 14.5 | 14.5 | 14 | 14.5 | 16 | 15.5 | 17 | 18.5 | 18.5 | 21.5 |
| 60 | 8 | 9.5 | 11 | 12 | 13 | 14 | 14.5 | 14.5 | 15 | 15 | 15.5 | 16.5 | 17 | 18.5 | 20 |
| 50 | 8 | 8.5 | 10 | 11 | 12 | 13 | 14 | 14 | 15 | 15 | 15.5 | 16.5 | 17 | 18.5 | 19.5 |
| 40 | 8.5 | 9 | 9 | 11 | 11.5 | 12.5 | 13 | 14 | 14 | 15 | 15.5 | 16.5 | 16.5 | 18 | 19 |
| 30 | 8.5 | 9.5 | 10 | 11 | 11 | 12 | 13 | 13 | 14 | 14.5 | 15.5 | 16 | 16.5 | 16.5 | 17.5 |
| 20 | 8.5 | 9 | 9 | 10 | 10 | 11 | 11.5 | 13 | 13.5 | 14.5 | 15.5 | 16.5 | 17 | 16.5 | 17.5 |
| 10 | 9 | 9.5 | 9 | 9 | 10.5 | 10 | 11.5 | 12.5 | 13 | 15 | 15.5 | 16 | 16 | 16.5 | 16 |
| 0 | 9 | 9.5 | 9 | 9 | 9.5 | 10 | 10.5 | 12.5 | 13.5 | 14 | 15 | 15.5 | 15.5 | 15.5 | 15.5 |
| -10 | 8 | 8.5 | 9 | 9 | 9 | 9.5 | 11 | 11.5 | 13 | 14 | 14.5 | 15 | 15.5 | 15.5 | 15.5 |
| -20 | 7.5 | 8 | 8.5 | 9 | 9 | 10 | 10.5 | 11.5 | 12.5 | 14 | 14 | 14.5 | 15 | 15 | 15.5 |
| -30 | 7 | 7.5 | 8.5 | 9 | 9.5 | 9.5 | 11 | 11 | 13 | 12.5 | 13.5 | 14 | 14 | 15 | 15.5 |
| -40 | 6.5 | 7 | 8 | 9 | 9.5 | 10 | 10.5 | 11.5 | 11.5 | 11.5 | 12.5 | 14 | 13.5 | 14.5 | 15.5 |
| -50 | 6.5 | 7 | 9 | 9 | 10 | 10 | 10 | 10.5 | 11.5 | 11 | 11 | 12.5 | 13.5 | 14 | 15.5 |
| -60 | 6 | 6 | 7.5 | 9 | 9 | 9.5 | 10 | 10.5 | 10.5 | 10 | 10.5 | 12 | 13 | 13.5 | 15 |
| -70 | 5.5 | 6.5 | 7.5 | 8.5 | 9.5 | 10.5 | 9.5 | 10.5 | 10 | 10.5 | 11.5 | 11.5 | 12.5 | 13.5 | 15 |
| -80 | 5.5 | 6 | 7.5 | 8 | 9.5 | 9.5 | 10.5 | 9.5 | 10.5 | 10.5 | 11 | 12 | 12.5 | 13.5 | 13.5 |
| SSD to bare skin varies by no more than 6 mm over the outlined area. Rays at X 90 and 100, Y 50 and above pass through the axillary fold. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Exported D. Ferguson / reviewed G. Carlson MD 07/13/26 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

## electron\_data\_book\_unit2.xlsx

[Open the file](inputs/electron_data_book_unit2.xlsx) · Excel workbook, 20 KB

**Sheet: Contents**

- Electron beam data book, 6 / 9 / 12 MeV
- Unit 2 (Eugene, Chambers Street)
- Rev 11, issued 02/06/2026 after annual QA. M. Wang, PhD, DABR
- PDD\_cutouts: central-axis depth dose by circular cutout diameter, SSD 100 cm. Diameter is the projected size at 100 cm.
- PDD\_SSD: central-axis depth dose by SSD, 15x15 applicator. Holds within 1% for any opening larger than 10 cm across.
- Edges: distance from the geometric field edge in to the 90% isodose line, measured on the plane of the skin.
- Applicators: insert frames and limits.
- Beam: energy parameters from the same scans.
- Depths are mm in water from the first surface the beam meets, so bolus counts as depth. SSD is to that same surface.
- All depth doses are % of the maximum on the central axis for that field.
- Extended SSD is commissioned at 105, 110 and 115 cm only. Do not treat at values in between.
- 16 and 20 MeV are in a separate volume. Cutouts under 2 cm are not commissioned.
- For irregular openings use the circle of equal area.

**Sheet: PDD\_cutouts**

| Depth dose (%), SSD 100 cm, circular cutouts. Diode scans 01/24-01/27/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Depth (mm) | 6 MeV<br>2 cm dia | 6 MeV<br>3 cm dia | 6 MeV<br>4 cm dia | 6 MeV<br>5 cm dia | 6 MeV<br>6 cm dia | 6 MeV<br>10x10 open | 9 MeV<br>2 cm dia | 9 MeV<br>3 cm dia | 9 MeV<br>4 cm dia | 9 MeV<br>5 cm dia | 9 MeV<br>6 cm dia | 9 MeV<br>10x10 open | 12 MeV<br>2 cm dia | 12 MeV<br>3 cm dia | 12 MeV<br>4 cm dia |
| 0 | 84.2 | 80.4 | 77.3 | 75.8 | 75.2 | 75 | 88 | 84.8 | 81.9 | 80.6 | 80.1 | 80 | 91.5 | 89.5 | 87.5 |
| 1 | 87.6 | 83 | 79.2 | 77.5 | 76.8 | 76.6 | 90.5 | 86.4 | 83 | 81.8 | 81.5 | 81.4 | 93 | 90.5 | 88.5 |
| 2 | 90.6 | 85.5 | 81.1 | 79.2 | 78.5 | 78.3 | 92.8 | 87.9 | 84.1 | 83.1 | 82.8 | 82.7 | 94.4 | 91.6 | 89.4 |
| 3 | 93.3 | 87.8 | 83.1 | 81.1 | 80.4 | 80.1 | 94.7 | 89.3 | 85.2 | 84.3 | 84.1 | 84 | 95.7 | 92.5 | 90.4 |
| 4 | 95.5 | 89.9 | 85.2 | 83.1 | 82.4 | 82.1 | 96.3 | 90.6 | 86.4 | 85.4 | 85.3 | 85.2 | 96.7 | 93.4 | 91.2 |
| 5 | 97.2 | 91.8 | 87.4 | 85.2 | 84.4 | 84.1 | 97.5 | 91.9 | 87.6 | 86.6 | 86.4 | 86.3 | 97.6 | 94.2 | 92 |
| 6 | 98.7 | 93.7 | 89.9 | 87.6 | 86.7 | 86.4 | 98.4 | 93.2 | 88.9 | 87.7 | 87.5 | 87.3 | 98.3 | 95 | 92.7 |
| 7 | 99.8 | 95.7 | 92.6 | 90.2 | 89.3 | 88.9 | 99.2 | 94.5 | 90.2 | 88.9 | 88.5 | 88.3 | 99.1 | 95.7 | 93.5 |
| 8 | 99.8 | 97.6 | 95.1 | 92.7 | 91.8 | 91.4 | 99.8 | 95.9 | 91.6 | 90 | 89.4 | 89.3 | 99.6 | 96.5 | 94.2 |
| 9 | 98.7 | 99 | 97 | 94.8 | 93.9 | 93.6 | 100 | 97.1 | 92.9 | 91.1 | 90.4 | 90.2 | 100 | 97.3 | 94.8 |
| 10 | 96.8 | 99.9 | 98.4 | 96.6 | 95.9 | 95.7 | 99.7 | 98.3 | 94 | 92.1 | 91.3 | 91.1 | 100 | 98 | 95.4 |
| 11 | 94.3 | 99.8 | 99.5 | 98.4 | 97.9 | 97.8 | 98.7 | 99.2 | 95.1 | 93.2 | 92.3 | 92.1 | 99.7 | 98.7 | 96 |
| 12 | 91.4 | 98.4 | 100 | 99.6 | 99.4 | 99.4 | 97.4 | 99.8 | 96.2 | 94.3 | 93.4 | 93.2 | 99.1 | 99.2 | 96.5 |
| 13 | 88.3 | 96.1 | 99.3 | 100 | 100 | 100 | 95.7 | 100 | 97.4 | 95.5 | 94.5 | 94.4 | 98.4 | 99.6 | 97 |
| 14 | 83.9 | 93.1 | 97.4 | 99 | 99.3 | 99.3 | 93.8 | 99.8 | 98.4 | 96.6 | 95.7 | 95.6 | 97.4 | 99.9 | 97.5 |
| 15 | 79 | 90 | 94.7 | 96.8 | 97.4 | 97.5 | 91.9 | 99.1 | 99.2 | 97.7 | 96.8 | 96.7 | 96.3 | 100 | 98.1 |
| 16 | 73.5 | 86.1 | 91.6 | 93.9 | 94.8 | 95 | 90 | 98.1 | 99.8 | 98.6 | 97.8 | 97.8 | 95.2 | 99.9 | 98.6 |
| 17 | 67.3 | 81 | 88.2 | 90.7 | 91.6 | 91.9 | 88.1 | 96.8 | 100 | 99.3 | 98.7 | 98.7 | 93.9 | 99.6 | 99 |
| 18 | 61 | 75.5 | 83.3 | 86.6 | 88.1 | 88.5 | 86 | 95.2 | 99.8 | 99.8 | 99.4 | 99.4 | 92.6 | 99.1 | 99.4 |
| 19 | 54.7 | 69.1 | 77.7 | 81.2 | 82.9 | 83.5 | 83.7 | 93.6 | 99.2 | 100 | 99.8 | 99.8 | 91.3 | 98.4 | 99.7 |
| 20 | 48.9 | 62.2 | 71.2 | 75 | 76.9 | 77.5 | 81.3 | 91.8 | 98.2 | 99.8 | 100 | 100 | 90 | 97.6 | 99.9 |
| 21 | 42.7 | 55.3 | 64 | 68 | 69.7 | 70.5 | 78.7 | 90 | 97 | 99.1 | 99.8 | 99.8 | 88.7 | 96.7 | 100 |
| 22 | 36 | 48.7 | 56.5 | 60.6 | 61.9 | 62.7 | 76 | 87.9 | 95.5 | 98 | 99.1 | 99.1 | 87.1 | 95.7 | 99.9 |
| 23 | 29.2 | 41.5 | 49.3 | 53 | 53.9 | 54.7 | 73 | 85.3 | 93.8 | 96.7 | 98 | 98 | 85.5 | 94.6 | 99.6 |
| 24 | 22.6 | 33.6 | 41.3 | 45.2 | 45.9 | 46.8 | 70 | 82.4 | 91.9 | 95 | 96.5 | 96.6 | 83.7 | 93.5 | 99 |
| 25 | 16.5 | 25.7 | 32.3 | 36 | 36.6 | 37.6 | 66.8 | 79.4 | 90 | 93.2 | 94.8 | 95 | 81.8 | 92.3 | 98.3 |
| 26 | 11.3 | 18.2 | 23.2 | 26.3 | 26.7 | 27.8 | 63.5 | 76.2 | 87.4 | 91.2 | 92.9 | 93.1 | 80 | 91.2 | 97.5 |
| 27 | 7.1 | 11.7 | 15 | 17.1 | 17.4 | 18.3 | 60.2 | 72.9 | 83.8 | 89 | 90.9 | 91.1 | 78.1 | 90 | 96.5 |
| 28 | 4.5 | 6.8 | 8.4 | 9.6 | 9.7 | 10.4 | 56.8 | 69.4 | 80 | 85.7 | 88.3 | 88.7 | 76.2 | 88.7 | 95.4 |
| 29 | 3.4 | 4 | 4.5 | 4.8 | 4.8 | 5.2 | 53.4 | 65.7 | 76 | 81.7 | 84.5 | 84.9 | 74.2 | 87.3 | 94.3 |
| 30 | 2.6 | 3.1 | 3.3 | 3.3 | 3.3 | 3.5 | 50 | 61.9 | 71.7 | 77.4 | 80 | 80.4 | 72.2 | 85.6 | 93.1 |
| 31 | 1.9 | 2.4 | 2.5 | 2.5 | 2.5 | 2.7 | 46.3 | 58 | 67 | 72.6 | 75.3 | 75.8 | 70.1 | 83.8 | 91.9 |
| 32 | 1.4 | 1.7 | 1.8 | 1.9 | 1.9 | 2 | 42.3 | 54 | 62.2 | 67.5 | 70 | 70.5 | 68 | 81.9 | 90.6 |
| 33 | 1 | 1.3 | 1.3 | 1.4 | 1.4 | 1.5 | 37.9 | 50 | 57.3 | 62 | 64.4 | 64.9 | 65.8 | 80 | 89.4 |
| 34 | 0.8 | 0.9 | 1 | 1 | 1 | 1.1 | 33.3 | 45.5 | 52.4 | 56.5 | 58.6 | 59.2 | 63.7 | 78 | 87.9 |
| 35 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.9 | 28.6 | 40.3 | 47.4 | 51.1 | 52.8 | 53.4 | 61.4 | 75.8 | 86.2 |
| 36 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.9 | 24 | 34.7 | 41.7 | 45.4 | 47.1 | 47.7 | 59.2 | 73.6 | 84.3 |
| 37 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.9 | 19.6 | 28.9 | 35.4 | 38.9 | 40.5 | 41.2 | 56.9 | 71.2 | 82.2 |
| 38 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.9 | 15.5 | 23.1 | 28.8 | 31.9 | 33.3 | 34 | 54.6 | 68.8 | 80 |
| 39 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.9 | 11.8 | 17.6 | 22.4 | 24.9 | 26 | 26.8 | 52.3 | 66.3 | 77.6 |
| 40 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.9 | 8.7 | 12.8 | 16.4 | 18.3 | 19.1 | 19.8 | 50 | 63.7 | 74.9 |
| 41 | 0.7 | 0.7 | 0.7 | 0.8 | 0.8 | 0.8 | 6.2 | 8.7 | 11.3 | 12.5 | 13 | 13.6 | 47.5 | 61 | 72 |
| 42 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.8 | 4.6 | 5.8 | 7.3 | 7.9 | 8.1 | 8.6 | 44.9 | 58.3 | 68.8 |
| 43 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.8 | 3.7 | 4.2 | 4.8 | 5 | 5 | 5.4 | 42 | 55.6 | 65.5 |
| 44 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.8 | 3 | 3.4 | 3.8 | 3.9 | 3.9 | 4.1 | 39 | 52.8 | 62.1 |
| 45 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.8 | 2.3 | 2.7 | 3 | 3.1 | 3.1 | 3.3 | 35.9 | 50 | 58.7 |
| 46 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.8 | 1.8 | 2.1 | 2.4 | 2.4 | 2.4 | 2.6 | 32.7 | 47 | 55.2 |
| 47 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.8 | 1.4 | 1.6 | 1.9 | 1.9 | 1.9 | 2.1 | 29.6 | 43.6 | 51.7 |
| 48 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.8 | 1.2 | 1.3 | 1.5 | 1.5 | 1.5 | 1.7 | 26.4 | 39.9 | 48.2 |
| 49 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.8 | 1.2 | 1.2 | 1.3 | 1.3 | 1.3 | 1.4 | 23.3 | 36 | 44.3 |
| 50 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.8 | 1.2 | 1.2 | 1.3 | 1.3 | 1.3 | 1.4 | 20.3 | 32 | 40 |
| 51 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.8 | 1.2 | 1.2 | 1.3 | 1.3 | 1.3 | 1.4 | 17.4 | 28 | 35.5 |
| 52 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.8 | 1.1 | 1.1 | 1.2 | 1.3 | 1.3 | 1.3 | 14.7 | 24 | 30.8 |
| 53 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.8 | 1.1 | 1.1 | 1.2 | 1.2 | 1.2 | 1.3 | 12.3 | 20.1 | 26.1 |
| 54 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.8 | 1.1 | 1.1 | 1.2 | 1.2 | 1.2 | 1.3 | 10.1 | 16.5 | 21.6 |
| 55 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 1.1 | 1.1 | 1.2 | 1.2 | 1.2 | 1.3 | 8.2 | 13.2 | 17.4 |
| 56 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 1.1 | 1.1 | 1.2 | 1.2 | 1.2 | 1.3 | 6.6 | 10.4 | 13.5 |
| 57 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 1.1 | 1.1 | 1.2 | 1.2 | 1.2 | 1.3 | 5.4 | 8 | 10.2 |

… (13 more rows and more columns in the original file)

**Sheet: PDD\_SSD**

| Depth dose (%), 15x15 applicator, by SSD. Diode scans 01/28/2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Depth (mm) | 6 MeV<br>SSD 100 | 6 MeV<br>SSD 105 | 6 MeV<br>SSD 110 | 6 MeV<br>SSD 115 | 9 MeV<br>SSD 100 | 9 MeV<br>SSD 105 | 9 MeV<br>SSD 110 | 9 MeV<br>SSD 115 | 12 MeV<br>SSD 100 | 12 MeV<br>SSD 105 | 12 MeV<br>SSD 110 | 12 MeV<br>SSD 115 |
| 0 | 75 | 74.2 | 73.3 | 72.5 | 80 | 79.4 | 78.7 | 77.9 | 85.4 | 84.9 | 84.3 | 83.6 |
| 1 | 76.6 | 75.8 | 75 | 74.2 | 81.5 | 81 | 80.4 | 79.5 | 86.6 | 86.1 | 85.6 | 84.9 |
| 2 | 78.2 | 77.5 | 76.7 | 76 | 82.9 | 82.5 | 82.1 | 81 | 87.7 | 87.3 | 86.8 | 86.1 |
| 3 | 80.1 | 79.4 | 78.7 | 77.9 | 84.2 | 83.9 | 83.6 | 82.4 | 88.7 | 88.3 | 87.9 | 87.3 |
| 4 | 82 | 81.3 | 80.7 | 80 | 85.4 | 85.2 | 85 | 83.8 | 89.6 | 89.3 | 88.8 | 88.3 |
| 5 | 84 | 83.4 | 82.8 | 82.1 | 86.6 | 86.4 | 86.2 | 85.1 | 90.4 | 90.1 | 89.7 | 89.2 |
| 6 | 86.3 | 85.7 | 85.2 | 84.5 | 87.7 | 87.5 | 87.3 | 86.3 | 91.1 | 90.8 | 90.4 | 90 |
| 7 | 88.8 | 88.3 | 87.8 | 87.1 | 88.7 | 88.5 | 88.3 | 87.4 | 91.7 | 91.5 | 91.1 | 90.7 |
| 8 | 91.3 | 90.8 | 90.4 | 89.8 | 89.6 | 89.4 | 89.2 | 88.5 | 92.3 | 92.1 | 91.7 | 91.3 |
| 9 | 93.5 | 93.1 | 92.7 | 92.2 | 90.5 | 90.3 | 90.1 | 89.6 | 92.9 | 92.6 | 92.3 | 91.9 |
| 10 | 95.6 | 95.3 | 95 | 94.7 | 91.4 | 91.2 | 91 | 90.6 | 93.4 | 93.1 | 92.8 | 92.5 |
| 11 | 97.7 | 97.6 | 97.4 | 97.2 | 92.4 | 92.2 | 92 | 91.7 | 93.8 | 93.6 | 93.3 | 93 |
| 12 | 99.3 | 99.3 | 99.3 | 99.2 | 93.5 | 93.3 | 93.1 | 92.9 | 94.3 | 94.1 | 93.8 | 93.5 |
| 13 | 100 | 100 | 100 | 100 | 94.6 | 94.5 | 94.3 | 94.1 | 94.8 | 94.6 | 94.3 | 94 |
| 14 | 99.3 | 99.3 | 99.2 | 99.1 | 95.7 | 95.6 | 95.5 | 95.4 | 95.2 | 95.1 | 94.8 | 94.5 |
| 15 | 97.5 | 97.4 | 97.1 | 96.8 | 96.8 | 96.8 | 96.7 | 96.6 | 95.7 | 95.6 | 95.3 | 95.1 |
| 16 | 95 | 94.8 | 94.2 | 93.7 | 97.8 | 97.8 | 97.7 | 97.7 | 96.2 | 96.1 | 95.8 | 95.6 |
| 17 | 91.9 | 91.6 | 91 | 90.3 | 98.7 | 98.7 | 98.6 | 98.6 | 96.7 | 96.6 | 96.4 | 96.2 |
| 18 | 88.5 | 88.1 | 87.3 | 86.5 | 99.4 | 99.4 | 99.4 | 99.3 | 97.2 | 97 | 96.9 | 96.7 |
| 19 | 83.5 | 82.9 | 82.2 | 81.6 | 99.8 | 99.8 | 99.8 | 99.8 | 97.6 | 97.5 | 97.4 | 97.3 |
| 20 | 77.5 | 76.9 | 76.4 | 75.9 | 100 | 100 | 100 | 100 | 98 | 98 | 97.9 | 97.8 |
| 21 | 70.5 | 70 | 69.3 | 69 | 99.8 | 99.7 | 99.7 | 99.7 | 98.5 | 98.4 | 98.3 | 98.2 |
| 22 | 62.7 | 62.4 | 61.6 | 61.4 | 99.1 | 99 | 98.9 | 98.7 | 98.8 | 98.8 | 98.7 | 98.6 |
| 23 | 54.7 | 54.6 | 53.8 | 53.7 | 98 | 97.9 | 97.7 | 97.3 | 99.2 | 99.1 | 99.1 | 99 |
| 24 | 46.8 | 46.8 | 46 | 46.1 | 96.6 | 96.4 | 96.1 | 95.6 | 99.4 | 99.4 | 99.4 | 99.4 |
| 25 | 37.6 | 37.7 | 36.9 | 37 | 95 | 94.7 | 94.2 | 93.5 | 99.7 | 99.7 | 99.6 | 99.6 |
| 26 | 27.8 | 27.8 | 27.2 | 27.3 | 93.1 | 92.7 | 92.2 | 91.3 | 99.9 | 99.8 | 99.8 | 99.8 |
| 27 | 18.3 | 18.4 | 18 | 18 | 91.1 | 90.6 | 90 | 89 | 100 | 100 | 100 | 100 |
| 28 | 10.4 | 10.5 | 10.3 | 10.3 | 88.7 | 88.1 | 87.1 | 85.8 | 100 | 100 | 100 | 100 |
| 29 | 5.2 | 5.2 | 5.2 | 5.2 | 84.9 | 84.3 | 83.3 | 82 | 99.9 | 99.9 | 99.9 | 99.9 |
| 30 | 3.5 | 3.5 | 3.5 | 3.5 | 80.4 | 80 | 79.2 | 77.9 | 99.6 | 99.6 | 99.5 | 99.5 |
| 31 | 2.7 | 2.7 | 2.7 | 2.7 | 75.8 | 75.4 | 74.5 | 73.3 | 99.1 | 99 | 98.9 | 98.8 |
| 32 | 2 | 2 | 2 | 2 | 70.5 | 70.2 | 69.4 | 68.3 | 98.4 | 98.3 | 98.2 | 98 |
| 33 | 1.5 | 1.5 | 1.5 | 1.5 | 64.9 | 64.7 | 64 | 63 | 97.5 | 97.4 | 97.2 | 97 |
| 34 | 1.1 | 1.1 | 1.1 | 1.1 | 59.2 | 59 | 58.3 | 57.6 | 96.5 | 96.4 | 96.2 | 95.8 |
| 35 | 0.9 | 0.9 | 0.9 | 0.9 | 53.4 | 53.4 | 52.7 | 52.1 | 95.4 | 95.2 | 94.9 | 94.5 |
| 36 | 0.9 | 0.9 | 0.9 | 0.9 | 47.7 | 47.7 | 47.1 | 46.6 | 94.2 | 94 | 93.6 | 93.1 |
| 37 | 0.9 | 0.9 | 0.9 | 0.9 | 41.2 | 41.2 | 40.7 | 40.2 | 92.9 | 92.6 | 92.2 | 91.7 |
| 38 | 0.9 | 0.9 | 0.9 | 0.9 | 34 | 34.1 | 33.6 | 33.2 | 91.5 | 91.2 | 90.8 | 90.2 |
| 39 | 0.9 | 0.9 | 0.9 | 0.9 | 26.8 | 26.8 | 26.4 | 26.1 | 90 | 89.7 | 89.1 | 88.4 |
| 40 | 0.9 | 0.9 | 0.9 | 0.9 | 19.8 | 19.8 | 19.6 | 19.3 | 88 | 87.6 | 86.9 | 86 |
| 41 | 0.8 | 0.8 | 0.8 | 0.8 | 13.6 | 13.6 | 13.5 | 13.3 | 85.2 | 84.8 | 84 | 83.3 |
| 42 | 0.8 | 0.8 | 0.8 | 0.8 | 8.6 | 8.6 | 8.6 | 8.5 | 82 | 81.6 | 80.9 | 80.3 |
| 43 | 0.8 | 0.8 | 0.8 | 0.8 | 5.4 | 5.4 | 5.3 | 5.3 | 78.6 | 78.3 | 77.7 | 77 |
| 44 | 0.8 | 0.8 | 0.8 | 0.8 | 4.1 | 4.1 | 4.1 | 4.1 | 74.9 | 74.6 | 73.9 | 73.3 |
| 45 | 0.8 | 0.8 | 0.8 | 0.8 | 3.3 | 3.3 | 3.3 | 3.3 | 70.7 | 70.5 | 69.8 | 69.2 |
| 46 | 0.8 | 0.8 | 0.8 | 0.8 | 2.6 | 2.6 | 2.6 | 2.6 | 66.3 | 66.1 | 65.5 | 64.9 |
| 47 | 0.8 | 0.8 | 0.8 | 0.8 | 2.1 | 2.1 | 2.1 | 2.1 | 61.7 | 61.6 | 61 | 60.5 |
| 48 | 0.8 | 0.8 | 0.8 | 0.8 | 1.7 | 1.7 | 1.7 | 1.7 | 57.1 | 57.1 | 56.5 | 56 |
| 49 | 0.8 | 0.8 | 0.8 | 0.8 | 1.4 | 1.4 | 1.4 | 1.4 | 52.6 | 52.6 | 52.1 | 51.7 |
| 50 | 0.8 | 0.8 | 0.8 | 0.8 | 1.4 | 1.4 | 1.4 | 1.4 | 48.2 | 48.3 | 47.8 | 47.4 |
| 51 | 0.8 | 0.8 | 0.8 | 0.8 | 1.4 | 1.4 | 1.4 | 1.4 | 43.5 | 43.5 | 43.1 | 42.7 |
| 52 | 0.8 | 0.8 | 0.8 | 0.8 | 1.3 | 1.3 | 1.3 | 1.3 | 38.3 | 38.3 | 38 | 37.6 |
| 53 | 0.8 | 0.8 | 0.8 | 0.8 | 1.3 | 1.3 | 1.3 | 1.3 | 32.9 | 33 | 32.6 | 32.3 |
| 54 | 0.8 | 0.8 | 0.8 | 0.8 | 1.3 | 1.3 | 1.3 | 1.3 | 27.5 | 27.6 | 27.3 | 27 |
| 55 | 0.7 | 0.7 | 0.7 | 0.7 | 1.3 | 1.3 | 1.3 | 1.3 | 22.3 | 22.4 | 22.1 | 21.9 |
| 56 | 0.7 | 0.7 | 0.7 | 0.7 | 1.3 | 1.3 | 1.3 | 1.3 | 17.5 | 17.5 | 17.3 | 17.2 |
| 57 | 0.7 | 0.7 | 0.7 | 0.7 | 1.3 | 1.3 | 1.3 | 1.3 | 13.1 | 13.2 | 13.1 | 13 |

… (13 more rows in the original file)

**Sheet: Edges**

| Geometric field edge to 90% isodose line (mm), by depth. Film, 01/30/2026. Openings 2.5 cm and larger |   |   |   |   |   |
|---|---|---|---|---|---|
| 6 MeV, depth (mm) | Insert, SSD 100 | Insert, SSD 105 | Insert, SSD 110 | Insert, SSD 115 | Lead on skin |
| 5 | 7.5 | 9.5 | 12 | 15 | 5 |
| 10 | 9 | 11 | 14 | 17.5 | 6 |
| 15 | 10.5 | 13 | 16 | 20 | 7 |
| 9 MeV, depth (mm) | Insert, SSD 100 | Insert, SSD 105 | Insert, SSD 110 | Insert, SSD 115 | Lead on skin |
| 5 | 6.5 | 8 | 10 | 12.5 | 4.5 |
| 10 | 7.5 | 9 | 11.5 | 14 | 5 |
| 15 | 8.5 | 10.5 | 13 | 16 | 6 |
| 20 | 9.5 | 12 | 14.5 | 18 | 7 |
| 25 | 10.5 | 13.5 | 16 | 20 | 8 |
| 12 MeV, depth (mm) | Insert, SSD 100 | Insert, SSD 105 | Insert, SSD 110 | Insert, SSD 115 | Lead on skin |
| 5 | 5.5 | 7 | 8.5 | 10.5 | 4 |
| 10 | 6.5 | 8 | 10 | 12 | 4.5 |
| 20 | 8 | 10 | 12 | 14.5 | 6 |
| 30 | 10.5 | 13 | 15.5 | 18.5 | 8 |
| 38 | 12.5 | 15 | 18 | 21.5 | 10 |
| Insert: opening in the alloy insert alone defines the field. Lead on skin: a lead sheet lying on the patient defines the field, with the insert opened up behind it. |   |   |   |   |   |
| Field edge here is the projected edge at the first surface. The geometric edge is also close to the 50% line. |   |   |   |   |   |

**Sheet: Applicators**

| Electron applicators and insert frames, Unit 2 |   |   |   |   |   |
|---|---|---|---|---|---|
| Applicator | Nominal field at 100 cm (cm) | Largest opening we can cut in the insert (mm) | Insert frame outside (mm) | Patient face of insert, distance from source (cm) | End of applicator to isocenter (cm) |
| 6x6 | 6 x 6 | 54 x 54 | 84 x 84 | 95 | 5 |
| 10x10 | 10 x 10 | 90 x 90 | 126 x 126 | 95 | 5 |
| 15x15 | 15 x 15 | 138 x 138 | 177 x 177 | 95 | 5 |
| 20x20 | 20 x 20 | 185 x 185 | 228 x 228 | 95 | 5 |
| 25x25 | 25 x 25 | 230 x 230 | 279 x 279 | 95 | 5 |
| Openings are centered limits: half the stated size either side of the central axis. Effective source taken as the nominal source for insert projection. |   |   |   |   |   |

**Sheet: Beam**

| Energy parameters, 15x15 applicator, SSD 100 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Nominal (MeV) | R100 (mm) | R90 (mm) | R80 (mm) | R50 (mm) | Rp (mm) | Mean energy at surface (MeV) | X-ray tail (%) |
| 6 | 13 | 17.6 | 19.6 | 23.6 | 29.6 | 5.5 | 0.9 |
| 9 | 20 | 27.5 | 30.1 | 35.6 | 43.6 | 8.3 | 1.4 |
| 12 | 28 | 39 | 42.6 | 49.6 | 60.1 | 11.6 | 2.2 |

## electron\_orders\_EO-26-3307\_3318\_3319.pdf

[Open the file](inputs/electron_orders_EO-26-3307_3318_3319.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Siskiyou Pacific Cancer Network | Eugene, Chambers Street
Electron treatment orders, start week 07/20/2026
Page 1
Electron treatment order
Patient
MENDEZ, Wayne
MRN / DOB
SP-4471902 / 02/19/1955
Order no.
EO-26-3318
Diagnosis
Squamous cell carcinoma, lower lip, left of midline, cT1 N0. Declined surgery.
Prescription
Dose
50.0 Gy in 20 fractions, 5 per week, to the 90% isodose line
Beam
9 MeV electrons, single anterior field, SSD 100 cm, 6x6 applicator
Start
Monday 07/20/2026
Devices ordered
Insert
Custom alloy insert, shaped to CTV
Bolus
5 mm gel, over the whole field
Shield
Behind the lip, 1/8 in lead, one dip of wax
What the plan has to achieve
1. The CTV from the skin surface to 13 mm deep is inside the 90% isodose line.
2. Gums, lower teeth and tongue are behind the shield.
3. Inner lip mucosa resting on the shield stays at or under 110% of the prescribed dose, backscatter included.
History
No prior radiation. Lesion 22 x 13 mm, CTV adds the abnormal vermilion. Wants to keep his own teeth. Dental
clearance 07/06.
Signed electronically, Lauren Gardner, MD, 07/13/2026 12:48 PM

--- page 2 of 3 ---
Siskiyou Pacific Cancer Network | Eugene, Chambers Street
Electron treatment orders, start week 07/20/2026
Page 2
Electron treatment order
Patient
WOODS, Janice
MRN / DOB
SP-4468350 / 11/03/1957
Order no.
EO-26-3319
Diagnosis
Nodular basal cell carcinoma, left lower eyelid reaching the medial canthus, cT2 N0.
Prescription
Dose
50.0 Gy in 20 fractions, 5 per week, to the 90% isodose line
Beam
6 MeV electrons, single anterior field, SSD 100 cm, 6x6 applicator
Start
Monday 07/20/2026
Devices ordered
Insert
Custom alloy insert, shaped to CTV
Bolus
10 mm gel, over the whole field
Shield
Internal eye shield, left, size per sim
What the plan has to achieve
1. The CTV from the skin surface to 6 mm deep is inside the 90% isodose line.
2. The field edge stays below the taped upper lash line. She has dry eye already and I want the upper lid and
lacrimal gland spared.
3. Left cornea and lens are shielded for every fraction.
History
No prior radiation. Right eye 20/25, left eye 20/60. Seen with oculoplastics 06/29; excision would cost her the lower
canaliculus.
Signed electronically, Lauren Gardner, MD, 07/13/2026 1:15 PM

--- page 3 of 3 ---
Siskiyou Pacific Cancer Network | Eugene, Chambers Street
Electron treatment orders, start week 07/20/2026
Page 3
Electron treatment order
Patient
ABEBE, Paul
MRN / DOB
SP-4402217 / 08/27/1962
Order no.
EO-26-3307
Diagnosis
Invasive ductal carcinoma, left male breast, chest wall recurrence along mastectomy scar,
rT4b N0 M0.
Prescription
Dose
50.0 Gy in 25 fractions, 5 per week, to the 90% isodose line
Beam
12 MeV electrons, single en face field, SSD 100 cm, applicator to fit
Start
Monday 07/20/2026
Devices ordered
Insert
Custom alloy insert, shaped to CTV
Bolus
5 mm gel, flat, over the whole field
Shield
None besides the insert
What the plan has to achieve
1. The CTV, from skin to the pleural surface, is inside the 90% isodose line. Coverage to the pleura comes first.
2. After that, lung dose as low as we can get it. He has very little to spare (FEV1 41% predicted).
3. Skin gets at least 95% of the prescribed dose.
History
No prior radiation. Mastectomy 03/2024, declined radiation then. On tamoxifen. Biopsy of nodule 06/18 positive.
PET 06/24, chest wall only.
Signed electronically, Gregory Carlson, MD, 07/10/2026 4:32 PM
```

## insert\_frames.dxf

[Open the file](inputs/insert_frames.dxf) · CAD drawing (DXF), 40 KB

```
Drawing with 30 objects on the layers 0, Defpoints, FRAME, CAX, TEXT, LIMIT, CUT
Text in the drawing:
6x6 FRAME, CUTTING TABLE VIEW
KEY NOTCH
10x10 FRAME, CUTTING TABLE VIEW
KEY NOTCH
15x15 FRAME, CUTTING TABLE VIEW
KEY NOTCH
20x20 FRAME, CUTTING TABLE VIEW
KEY NOTCH
25x25 FRAME, CUTTING TABLE VIEW
KEY NOTCH
```

## mold\_room\_stock\_2026-07-13.xlsx

[Open the file](inputs/mold_room_stock_2026-07-13.xlsx) · Excel workbook, 8 KB

**Sheet: Sheet\_goods**

| Mold room stock count, Chambers Street, Mon 07/13/26, T. Lynch |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Bin | Material | Form | Thickness (mm) | Sheet size (mm) | Density (g/cc) | On hand | Reorder at | Notes |
| A1 | Lead sheet | Flat, soft | 1.6 | 300 x 300 | 11.35 | 7 | 4 | 1/16 in |
| A2 | Lead sheet | Flat, soft | 3.2 | 300 x 300 | 11.35 | 5 | 3 | 1/8 in |
| A4 | Aluminum sheet | 1100-O, bends by hand | 1.6 | 300 x 300 | 2.7 | 6 | 2 | 1/16 in |
| A5 | Aluminum sheet | 6061-T6, stiff | 3.2 | 300 x 300 | 2.7 | 3 | 2 | 1/8 in, machine shop only |
| B1 | Gel bolus, skin on | Sheet | 5 | 300 x 300 | 1.02 | 8 | 4 |   |
| B2 | Gel bolus, skin on | Sheet | 10 | 300 x 300 | 1.02 | 6 | 3 |   |
| B3 | Gel bolus, no skin | Sheet | 5 | 300 x 300 | 1.02 | 1 | 2 | On order, PO 88-20417, due 07/24 |
| C1 | Dental base-plate wax | Sheet, red | 1.5 | 75 x 150 | 0.93 | 40 | 20 | Dip pot or hand built |
| C2 | Boxing wax | Strip | 3 | 35 x 300 | 0.95 | 12 | 6 |   |
| C3 | Dental acrylic, clear, self-cure | Powder and liquid |   |   | 1.18 | 2 kits | 1 | Can be ground to a thickness |
| D1 | Low-melt alloy, 158 F | Ingot |   |   | 9.4 | 62 kg | 30 kg |   |
| E1 | Thermoplastic, perforated | Sheet | 3.2 | 450 x 600 | 1.1 | 5 | 3 |   |
| E2 | Wet-strength gauze | Roll |   | 100 wide |   | 9 | 4 |   |
| E4 | Vinyl film, medical | Roll | 0.1 | 300 wide |   | 2 | 1 | Wipes clean |

**Sheet: Insert\_blanks**

| Alloy insert blanks, cast and faced |   |   |
|---|---|---|
| Frame | Blank thickness (mm) | On hand |
| 6x6 | 15 | 6 |
| 10x10 | 15 | 9 |
| 15x15 | 15 | 3 |
| 20x20 | 15 | 4 |
| 25x25 | 15 | 1 |

**Sheet: Eye\_shields**

| Internal eye shields, cabinet 3 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Set | Size | Shell (mm, long x short) | Body | Body thickness (mm) | Front face | Inside face | Pieces | Last sterilized | Condition |
| G | S | 22.0 x 20.5 | Lead, gold plated | 1.7 | Gold plate, polished | Polished | 2 | 07/09/26 | Good |
| G | M | 24.0 x 22.5 | Lead, gold plated | 1.7 | Gold plate, polished | Polished | 2 | 07/09/26 | Good |
| G | L | 26.0 x 24.5 | Lead, gold plated | 1.7 | Gold plate, polished | Polished | 2 | 07/09/26 | Good |
| T | S | 22.0 x 20.5 | Tungsten alloy, 17 g/cc | 2 | Aluminum cap, 1.0 mm, removable | Polished, acrylic lined | 2 | 07/13/26 | Cap scratched on one, set aside |
| T | M | 24.0 x 22.5 | Tungsten alloy, 17 g/cc | 2 | Aluminum cap, 1.0 mm, removable | Polished, acrylic lined | 2 | 07/13/26 | Good |
| T | L | 26.0 x 24.5 | Tungsten alloy, 17 g/cc | 2 | Aluminum cap, 1.0 mm, removable | Polished, acrylic lined | 1 | 07/13/26 | Good |
| Suction handles (3) and lubricant with the cabinet. Log each use on the clipboard. |   |   |   |   |   |   |   |   |   |

## sim\_notes\_electrons.docx

[Open the file](inputs/sim_notes_electrons.docx) · Word document, 221 KB

Sims 07/10 and 07/13/2026, all on Unit 2 geometry, all head first supine. Tracings are in target_tracings.csv and the skin-to-pleura grid for Mr. Abebe is in abebe_depth_grid.xlsx. First treatments Monday 07/20.

#### 1. Wayne Mendez, SP-4471902, lower lip

Sim 07/13, 9:10 AM. 71 yo, full lower dentition, partial upper plate (out for treatment). Small mask over forehead and chin cut away at the mouth. Cork bite holds the upper lip up and the jaw steady. He was great about the trial pieces.

(picture)

| **Measured**                     | **Value**                                                                                                                            | **How**                                   |
|----------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------|
| Lip thickness through the lesion | 16 mm                                                                                                                                | Caliper, lip resting on a wax trial piece |
| CTV depth from skin              | 13 mm                                                                                                                                | Ultrasound, Dr. Gardner present           |
| Lip to teeth and gum             | Trial pieces 6 mm: easy. 8 mm: snug, lip lies flat and skin color stays normal. 10 mm: lip stretched and white, he could not hold it | Wax pieces, finished thickness            |
| Sulcus floor                     | 34 mm below the lip margin                                                                                                           | Probe                                     |
| Upper lip edge on cork           | 22 mm above the lower lip margin                                                                                                     | Ruler                                     |
| Width along the sulcus           | X -34 to +40, following the arch (arch radius about 45 mm)                                                                           | Wax strip laid flat                       |
| Applicator clearance             | 6x6 and 10x10 both reach SSD 100                                                                                                     | Dry run                                   |

Zero on the tracing is the lower lip margin in the midline of the mouth. The lesion is on his left. He has no dental gold or bridgework near the field. Gantry 0, couch 0, collimator 0.

#### 2. Janice Woods, SP-4468350, left lower lid and medial canthus

Sim 07/13, 11:00 AM. 68 yo, right eye is her better eye. Chin up, gaze straight ahead. Upper lid taped up; the taped lash line sits at Y = +12.

(picture)

| **Measured**                       | **Value**                                                             | **How**      |
|------------------------------------|-----------------------------------------------------------------------|--------------|
| Lower lid thickness over the globe | 4 mm                                                                  | Ultrasound   |
| CTV depth                          | 6 mm at the canthus, nasal side of the globe. Less over the lid       | Ultrasound   |
| Surface                            | Canthus is a hollow about 2 mm below the lid and the side of the nose | Contact wire |
| Pupil to pupil                     | 63 mm                                                                 | Ruler        |
| Applicator clearance               | 6x6 and 10x10 reach SSD 100, nose clears                              | Dry run      |

Eye shield trial: proparacaine drops, then a size M from the gold set, since the tungsten ones were still in the sterilizer. M covers the limbus all the way round and sits steady. S rode up, L pushed on the canthus. She tolerated it for about 12 minutes. Daughter drives her. Gantry 0, couch 0, collimator 0.

#### 3. Paul Abebe, SP-4402217, left chest wall

Sim 07/10, 1:30 PM. 63 yo, left mastectomy 03/2024, nodules along the scar. Emphysema, on 2 L home oxygen, lies flat for 25 minutes. Breast board at 10 degrees, left arm up. Gantry 35, couch 0, collimator 0, en face to the scar. Arm cannot go further back because of his shoulder.

(picture)

| **Applicator** | **Closest SSD before the corner touches arm or board** |
|----------------|--------------------------------------------------------|
| 10x10          | 102 cm                                                 |
| 15x15          | 107 cm                                                 |
| 20x20          | 113 cm                                                 |
| 25x25          | Not tried                                              |

Measured in quiet breathing with the touch guard armed. The 2 cm finger gap from the safety checklist is already in these numbers. Turning the collimator did not help. SSD to bare skin changes by 6 mm at most over the tracing. Skin is healed and dry, flat along the scar.

## target\_tracings.csv

[Open the file](inputs/target_tracings.csv) · CSV table, 12 KB

| # Siskiyou Pacific Cancer Network - Eugene | Chambers Street. Digitized tracings | exported 2026-07-13 16:42 by D. Ferguson |   |   |   |   |
|---|---|---|---|---|---|---|
| # Units mm | true size on the skin. Origin = field center mark (central axis). Bolus not in place. |   |   |   |   |   |
| # Beam's-eye view from the source | collimator 0 | couch 0 | head first supine. +X = viewer's right. +Y = toward gantry (patient superior). |   |   |   |
| # type: CTV = closed outline in order; REF = single reference point or open line |   |   |   |   |   |   |
| patient | mrn | type | structure | pt | x\_mm | y\_mm |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 1 | -8.9 | 1.2 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 2 | -8.2 | 1.8 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 3 | -7.7 | 2.5 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 4 | -6.7 | 2.5 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 5 | -5.4 | 2.7 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 6 | -4.6 | 2.6 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 7 | -3.1 | 2.8 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 8 | -1.9 | 2.3 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 9 | -0.6 | 2.4 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 10 | 0.5 | 2.1 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 11 | 1.8 | 1.8 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 12 | 2.8 | 2.0 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 13 | 3.8 | 2.0 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 14 | 4.9 | 2.1 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 15 | 6.0 | 1.8 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 16 | 6.8 | 1.7 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 17 | 7.6 | 2.0 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 18 | 8.9 | 2.2 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 19 | 10.0 | 2.1 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 20 | 11.3 | 2.0 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 21 | 12.2 | 1.9 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 22 | 13.4 | 2.2 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 23 | 14.5 | 1.9 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 24 | 15.5 | 1.7 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 25 | 16.5 | 1.2 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 26 | 17.3 | 0.3 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 27 | 18.2 | -0.5 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 28 | 18.4 | -1.5 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 29 | 19.1 | -2.5 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 30 | 19.1 | -3.5 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 31 | 18.6 | -4.2 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 32 | 17.9 | -4.7 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 33 | 16.9 | -5.5 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 34 | 16.1 | -5.8 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 35 | 14.8 | -6.2 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 36 | 13.6 | -6.3 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 37 | 12.1 | -6.6 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 38 | 11.1 | -7.1 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 39 | 10.3 | -7.5 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 40 | 9.1 | -7.7 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 41 | 8.1 | -8.6 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 42 | 7.5 | -8.8 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 43 | 6.6 | -9.5 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 44 | 5.8 | -10.3 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 45 | 5.2 | -11.1 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 46 | 4.4 | -11.8 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 47 | 3.7 | -12.7 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 48 | 3.4 | -13.6 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 49 | 2.1 | -14.3 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 50 | 1.5 | -14.9 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 51 | 0.5 | -15.3 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 52 | -0.3 | -15.8 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 53 | -1.6 | -16.1 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 54 | -2.7 | -15.9 |
| MENDEZ\_W | SP-4471902 | CTV | CTV | 55 | -3.7 | -15.5 |

… (224 more rows in the original file)
